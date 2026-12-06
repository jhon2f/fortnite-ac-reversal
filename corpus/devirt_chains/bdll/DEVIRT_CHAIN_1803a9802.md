# Devirtualized pseudocode — chain bdll_1803a9802

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a9802` |
| seed | `0x798bc750289b7d51` |
| insns_emulated | `4477` |
| expected_insns | `2208` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1517096e31bd8135` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2027 |
| raw mem_writes | 6457 |
| stmts after lifting | 4150 |
| constant-only writes before fold | 1983 |
| constant-only writes after fold  | 1983 |
| byte-stores coalesced | 212 |
| stmts killed by DCE | 1475 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x1517096e31bd6ff7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1517096e31bd8137
```

## CSE common sub-expressions

```
    t1 = (v2920 ^ v2918)
    t2 = (v2922 * v2918)
    t3 = (v2933 >> 0x3c)
    t4 = (v2942 >> 0x18)
    t5 = zext<?>(v2953)
    t6 = (v2946 >> (zext<64>(extract<7:0>(v2935)) & 0x3f))
    t7 = (v2956 ^ v2929)
    t8 = (v2963 * v2918)
    t9 = (v2978 ^ v2976)
   t10 = (v2982 * v2976)
   t11 = (v2993 >> 0x3c)
   t12 = (v3002 >> 0x18)
   t13 = zext<?>(v3013)
   t14 = (v3006 >> (zext<64>(extract<7:0>(v2995)) & 0x3f))
   t15 = (v3016 ^ v2989)
   t16 = (v3023 * v2976)
   t17 = (v3030 ^ v2974)
   t18 = (v3043 ^ v3034)
   t19 = (v3054 ^ v3052)
   t20 = (v3069 * v3052)
   t21 = (v3080 >> 0x3c)
   t22 = (v3089 >> 0x18)
   t23 = zext<?>(v3104)
   t24 = (v3097 >> (zext<64>(extract<7:0>(v3082)) & 0x3f))
   t25 = (v3107 ^ v3076)
   t26 = (v3114 * v3052)
   t27 = (v3121 ^ v3041)
   t28 = (v3143 ^ v3125)
   t29 = (v3145 | v3045)
   t30 = concat(0x0, ((v3164 == 1) ? 0x1 : 0x0))
   t31 = (v3170 ^ v3168)
   t32 = (v3172 * v3168)
   t33 = (v3183 >> 0x3c)
   t34 = (v3192 >> 0x18)
   t35 = zext<?>(v3203)
   t36 = (v3196 >> (zext<64>(extract<7:0>(v3185)) & 0x3f))
   t37 = (v3206 ^ v3179)
   t38 = (v3213 * v3168)
   t39 = (v3220 ^ v3041)
   t40 = concat(0x0, ((v3239 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3258)
   t42 = (v3277 * v3259)
   t43 = (v3279 + v2234)
   t44 = (v5539 ^ v5537)
   t45 = (v5541 * v5537)
   t46 = (v5552 >> 0x3c)
   t47 = (v5561 >> 0x18)
   t48 = zext<?>(v5572)
   t49 = (v5565 >> (zext<64>(extract<7:0>(v5554)) & 0x3f))
   t50 = (v5575 ^ v5548)
   t51 = (v5586 * v5537)
   t52 = (v5593 ^ v3041)
   t53 = (v5736 + v5604)
   t54 = (v5738 * v3259)
   t55 = (v5750 - v5746)
   t56 = (v5760 + v5746)
   t57 = (v5772 - v5764)
   t58 = (v5782 + v5774)
   t59 = (v5792 + v5764)
   t60 = (v6095 - v5796)
   t61 = (v6324 - v5796)
   t62 = (v6406 + v6334)
   t63 = (v6791 - v5796)
   t64 = (v6827 + v6819)
   t65 = (v5796 + v3241)
   t66 = (v6869 + v6861)
   t67 = (v6937 - v6716)
   t68 = (v6992 + v6716)
   t69 = (v7015 - v7017)
   t70 = (v7079 + v7017)
   t71 = zext<?>(v7104)
   t72 = zext<?>(v7107)
   t73 = zext<?>(v7115)
   t74 = zext<?>(v7118)
   t75 = zext<?>(v7126)
   t76 = zext<?>(v7135)
   t77 = zext<?>(v7138)
   t78 = zext<?>(v7146)
   t79 = zext<?>(v7155)
   t80 = zext<?>(v7158)
   t81 = zext<?>(v7167)
   t82 = (v7175 >> 0x1c)
   t83 = zext<?>(v7184)
   t84 = zext<?>(v7187)
   t85 = (v7195 >> 0x1b)
   t86 = zext<?>(v7204)
   t87 = concat(0x0, (((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v7237)
   t89 = zext<?>(v7248)
   t90 = zext<?>(v7257)
   t91 = (v7258 << 0x1c)
   t92 = (v7168 | v7268)
   t93 = zext<?>(v7282)
   t94 = (v7290 >> 0x38)
   t95 = (v7299 >> 0x37)
   t96 = concat(extract<63:8>(v7301), (extract<7:0>(v7301) & 0x42))
   t97 = zext<?>(v7315)
   t98 = concat(extract<63:8>(v7283), (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v7333)
  t100 = zext<?>(v7342)
  t101 = concat(extract<63:8>(v7343), ((v7356 == 1) ? 0x1 : 0x0))
  t102 = concat(0x0, ((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, (((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)))
  t104 = concat(0x0, ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42)))
  t105 = concat(extract<63:8>(v7292), (extract<7:0>(v7292) + zext<?>(v7383)))
  t106 = concat(extract<63:8>(v7292), ((extract<7:0>(v7292) + zext<?>(v7383)) - ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42))))
  t107 = concat(extract<63:8>(v7292), (((extract<7:0>(v7292) + zext<?>(v7383)) - ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42))) + 0x21))
  t108 = zext<?>(v7414)
  t109 = (v7415 << 0x38)
  t110 = (v7275 & v7424)
  t111 = (v7426 | v7417)
  t112 = (v7444 - v7433)
  t113 = (v7459 + v7451)
  t114 = (v7477 - v7433)
  t115 = (v7471 + v7433)
  t116 = (v7479 - v7471)
  t117 = (v7506 + v7487)
  t118 = (v7518 + v3343)
  t119 = (v7520 - v7530)
  t120 = (v7556 + v7542)
  t121 = (v7583 - v7574)
  t122 = (v7593 + v7585)
  t123 = (v7609 + v7603)
  t124 = (v7625 - v6935)
  t125 = (v7635 + v6935)
  t126 = (v7658 * v7660)
  t127 = (v7680 >> 0x1c)
  t128 = zext<?>(v7689)
  t129 = zext<?>(v7694)
  t130 = zext<?>(v7704)
  t131 = zext<?>(v7707)
  t132 = zext<?>(v7717)
  t133 = zext<?>(v7726)
  t134 = zext<?>(v7734)
  t135 = (v7718 << 0x1c)
  t136 = zext<?>(v7749)
  t137 = zext<?>(v7752)
  t138 = (v7753 | v7742)
  t139 = zext<?>(v7767)
  t140 = (v7678 >> 0x38)
  t141 = zext<?>(v7782)
  t142 = concat(extract<63:8>(v7790), (extract<7:0>(v7782) & extract<7:0>(v7775)))
  t143 = concat(extract<63:8>(v7783), ((extract<7:0>(v7782) + extract<7:0>(v7775)) + zext<?>(v7801)))
  t144 = concat(extract<63:8>(v7783), (((extract<7:0>(v7782) + extract<7:0>(v7775)) + zext<?>(v7801)) - ((extract<7:0>(v7782) & extract<7:0>(v7775)) + zext<?>(v7817))))
  t145 = (v7760 & v7929)
  t146 = zext<?>(v7939)
  t147 = (v7940 << 0x38)
  t148 = (v7931 | v7942)
  t149 = (v7956 * v7958)
  t150 = (v7958 - v7949)
  t151 = (v7960 - v7949)
  t152 = (v7976 - v7972)
  t153 = (v7998 + v7949)
  t154 = (v8142 + v8144)
  t155 = (v8148 - v8146)
  t156 = (v8144 + v8167)
  t157 = (v8179 - v8171)
  t158 = (v8191 + v8181)
  t159 = (v8167 + v8146)
  t160 = (v6784 - v8221)
  t161 = (v8237 - v8213)
  t162 = (v8259 + v8251)
  t163 = (v8277 + v8269)
  t164 = (v8385 * v3259)
  t165 = (v8391 + v8387)
  t166 = (v8387 - v8401)
  t167 = (v8405 + v8413)
  t168 = (v8405 - v8417)
  t169 = (v8429 + v8421)
  t170 = (v8413 + v8443)
  t171 = (v8471 + v8463)
  t172 = (v8401 + v3283)
  t173 = (v8485 + v8417)
  t174 = (v8525 + v8517)
  t175 = (v8527 + v7825)
  t176 = (v8838 * v8797)
  t177 = (v8846 ^ v8844)
  t178 = (v8850 * v8844)
  t179 = (v8861 >> 0x3c)
  t180 = (v8870 >> 0x34)
  t181 = zext<?>(v8881)
  t182 = (v8874 >> (zext<64>(extract<7:0>(v8863)) & 0x3f))
  t183 = (v8884 ^ v8857)
  t184 = (v8891 * v8844)
  t185 = (v8906 ^ v8904)
  t186 = (v8910 * v8904)
  t187 = (v8921 >> 0x3c)
  t188 = (v8930 >> 0x34)
  t189 = zext<?>(v8941)
  t190 = (v8934 >> (zext<64>(extract<7:0>(v8923)) & 0x3f))
  t191 = (v8944 ^ v8917)
  t192 = (v8951 * v8904)
  t193 = (v8958 ^ v8902)
  t194 = (v8969 ^ v8962)
  t195 = (v8991 ^ v8989)
  t196 = (v9004 * v8989)
  t197 = (v9015 >> 0x3c)
  t198 = (v9024 >> 0x34)
  t199 = zext<?>(v9042)
  t200 = (v9035 >> (zext<64>(extract<7:0>(v9017)) & 0x3f))
  t201 = (v9045 ^ v9011)
  t202 = (v9052 * v8989)
  t203 = (v9059 ^ v8902)
  t204 = (v9081 ^ v9063)
  t205 = (v9103 ^ v9101)
  t206 = (v9105 * v9101)
  t207 = (v9116 >> 0x3c)
  t208 = (v9125 >> 0x34)
  t209 = zext<?>(v9136)
  t210 = (v9129 >> (zext<64>(extract<7:0>(v9118)) & 0x3f))
  t211 = (v9139 ^ v9112)
  t212 = (v9146 * v9101)
  t213 = (v9153 ^ v8902)
  t214 = (v9184 ^ v9177)
  t215 = concat(0x0, ((v9198 == 1) ? 0x1 : 0x0))
  t216 = (v9217 ^ v9215)
  t217 = (v9221 * v9215)
  t218 = (v9232 >> 0x3c)
  t219 = (v9258 >> 0x20)
  t220 = zext<?>(v9269)
  t221 = (v9262 >> (zext<64>(extract<7:0>(v9234)) & 0x3f))
  t222 = (v9281 ^ v9279)
  t223 = (v9283 * v9279)
  t224 = (v9294 >> 0x3c)
  t225 = (v9303 >> 0x20)
  t226 = zext<?>(v9314)
  t227 = (v9307 >> (zext<64>(extract<7:0>(v9296)) & 0x3f))
  t228 = (v9272 ^ v9228)
  t229 = (v9324 * v9215)
  t230 = (v9317 ^ v9290)
  t231 = (v9335 * v9279)
  t232 = (v9342 ^ v9331)
  t233 = (v9359 ^ v9355)
  t234 = (v9361 * v9355)
  t235 = (v9372 >> 0x3c)
  t236 = (v9381 >> 0x20)
  t237 = zext<?>(v9398)
  t238 = (v9391 >> (zext<64>(extract<7:0>(v9374)) & 0x3f))
  t239 = (v9408 ^ v9346)
  t240 = (v9401 ^ v9368)
  t241 = (v9417 * v9355)
  t242 = (v9424 ^ v9353)
  t243 = (v9448 ^ v9428)
  t244 = (v9450 | v9410)
  t245 = concat(extract<63:8>(v9353), ((v9508 == 1) ? 0x1 : 0x0))
  t246 = (v9514 ^ v9512)
  t247 = (v9529 * v9512)
  t248 = (v9540 >> 0x3c)
  t249 = (v9549 >> 0x20)
  t250 = zext<?>(v9560)
  t251 = (v9553 >> (zext<64>(extract<7:0>(v9542)) & 0x3f))
  t252 = (v9563 ^ v9536)
  t253 = (v9570 * v9512)
  t254 = concat(extract<63:8>(v9353), (((v9508 == 1) ? 0x1 : 0x0) & 0x1))
  t255 = (v9577 ^ v9435)
  t256 = concat(0x0, ((v9603 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v9610)
  t258 = zext<?>(v9613)
  t259 = (v9632 | v8971)
  t260 = (v9656 * v9654)
  t261 = (v9673 + v9658)
  t262 = (v9720 | v9707)
  t263 = (v9193 | v9634)
  t264 = concat(0x0, ((v9745 == 0) ? 0x1 : 0x0))
  t265 = concat(0x0, (((v9745 == 0) ? 0x1 : 0x0) & 0x92))
  t266 = zext<?>(v9764)
  t267 = (v9765 | v9722)
  t268 = (v9785 * v9767)
  t269 = (v9791 + v9787)
  t270 = (v9793 * v2054)
  t271 = (v9516 - v9984)
  t272 = (v9654 ^ v10415)
  t273 = (v10419 * v10415)
  t274 = (v10430 >> 0x3c)
  t275 = (v10454 >> 0x10)
  t276 = zext<?>(v10465)
  t277 = (v10458 >> (zext<64>(extract<7:0>(v10432)) & 0x3f))
  t278 = (v10468 ^ v10426)
  t279 = (v10475 * v10415)
  t280 = (v10488 ^ v10486)
  t281 = (v10490 * v10486)
  t282 = (v10501 >> 0x3c)
  t283 = (v10510 >> 0x10)
  t284 = zext<?>(v10521)
  t285 = (v10514 >> (zext<64>(extract<7:0>(v10503)) & 0x3f))
  t286 = (v10524 ^ v10497)
  t287 = (v10531 * v10486)
  t288 = (v10482 ^ v10538)
  t289 = (v10549 + v10542)
  t290 = (v10561 ^ v10559)
  t291 = (v10563 * v10559)
  t292 = (v10574 >> 0x3c)
  t293 = (v10583 >> 0x10)
  t294 = zext<?>(v10594)
  t295 = (v10587 >> (zext<64>(extract<7:0>(v10576)) & 0x3f))
  t296 = (v10597 ^ v10570)
  t297 = (v10604 * v10559)
  t298 = (v10611 ^ v10538)
  t299 = (v10622 ^ v10615)
  t300 = (v10633 ^ v10631)
  t301 = (v10646 * v10631)
  t302 = (v10657 >> 0x3c)
  t303 = (v10666 >> 0x10)
  t304 = zext<?>(v10677)
  t305 = (v10670 >> (zext<64>(extract<7:0>(v10659)) & 0x3f))
  t306 = (v10680 ^ v10653)
  t307 = (v10687 * v10631)
  t308 = (v10694 ^ v10538)
  t309 = (v10705 ^ v10698)
  t310 = (v10707 | v10624)
  t311 = concat(0x0, ((v10726 == 1) ? 0x1 : 0x0))
  t312 = (v10732 ^ v10730)
  t313 = (v10734 * v10730)
  t314 = (v10745 >> 0x3c)
  t315 = (v10754 >> 0x10)
  t316 = zext<?>(v10765)
  t317 = (v10758 >> (zext<64>(extract<7:0>(v10747)) & 0x3f))
  t318 = (v10768 ^ v10741)
  t319 = (v10775 * v10730)
  t320 = (v10782 ^ v10538)
  t321 = concat(0x0, ((v10808 == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v10812)
  t323 = (v10813 * v10551)
  t324 = (v11053 - v10896)
  t325 = (v11063 + v10896)
  t326 = (v11232 - v11239)
  t327 = (v11255 + v11247)
  t328 = (v11301 - v11280)
  t329 = concat(0x0, ((v11325 == 1) ? 0x1 : 0x0))
  t330 = concat(0x0, (((v11325 == 1) ? 0x1 : 0x0) & 0x1))
  t331 = (v11338 ^ v11336)
  t332 = (v11340 * v11336)
  t333 = (v11351 >> 0x3c)
  t334 = (v11360 >> 0x34)
  t335 = zext<?>(v11371)
  t336 = (v11364 >> (zext<64>(extract<7:0>(v11353)) & 0x3f))
  t337 = zext<?>(v11382)
  t338 = zext<?>(v11387)
  t339 = (v11374 ^ v11347)
  t340 = (v11395 * v11336)
  t341 = (v11402 ^ v8902)
  t342 = (v11406 - v11280)
  t343 = (v11413 - v11313)
  t344 = (v11429 + v11421)
  t345 = (v11441 ^ v11439)
  t346 = (v11443 * v11439)
  t347 = (v11454 >> 0x3c)
  t348 = concat(extract<63:8>(v11450), 0x20)
  t349 = (v11463 >> 0x20)
  t350 = zext<?>(v11476)
  t351 = (v11469 >> (zext<64>(extract<7:0>(v11456)) & 0x3f))
  t352 = (v11479 ^ v11465)
  t353 = (v11486 * v11439)
  t354 = (v11493 ^ v9353)
  t355 = (v11431 * v11388)
  t356 = (v11313 + v11515)
  t357 = (v11519 + v11280)
  t358 = (v11529 - v11280)
  t359 = (v11531 - v11313)
  t360 = (v11539 - v11515)
  t361 = (v11555 - v11521)
  t362 = (v11547 - v11565)
  t363 = (v11577 + v11569)
  t364 = (v11521 + v9841)
  t365 = (v11587 + v11565)
  t366 = (v11603 + v11595)
  t367 = (v11579 * v9614)
  t368 = (v11605 + v11613)
  t369 = (v11649 * v9675)
  t370 = (v11660 * v10417)
  t371 = (v11677 + v9919)
  t372 = (v11679 - v11656)
  t373 = (v11656 + v11662)
  t374 = (v11687 * v11703)
  t375 = (v11705 + v11695)
  t376 = concat(extract<63:8>(v11695), 0x0)
  t377 = concat(extract<63:8>(v11695), 0x92)
  t378 = (v11802 - v11822)
  t379 = (v11794 - v11822)
  t380 = (v11850 * v11647)
  t381 = (v11826 + v11852)
  t382 = (v11842 - v11852)
  t383 = (v11864 * v11703)
  t384 = (v11872 + v11856)
  t385 = (v11897 - v11895)
  t386 = (v11917 - v11924)
  t387 = (v11940 + v11932)
  t388 = (v11899 - v11965)
  t389 = zext<?>(v11983)
  t390 = (v11984 - v11924)
  t391 = (v11986 - v11950)
  t392 = (v11950 + v11924)
  t393 = (v11973 * v11647)
  t394 = (v11994 - v12012)
  t395 = (v12002 + v12012)
  t396 = (v12016 * v11703)
  t397 = (v12024 + v12032)
  t398 = (v12055 - v12057)
  t399 = (v12071 | v11703)
  t400 = (v12087 | v12010)
  t401 = (v12094 * v12059)
  t402 = (v12114 + v12057)
  t403 = (v12137 * v11981)
  t404 = zext<?>(v12150)
  t405 = zext<?>(v12153)
  t406 = (v12162 - v12154)
  t407 = (v12172 | v12101)
  t408 = (v12179 * v12164)
  t409 = (v12186 + v12154)
  t410 = (v12209 * v11981)
  t411 = (v12211 * v12215)
  t412 = (v12217 + v12139)
  t413 = (v12240 * v12215)
  t414 = (v12246 + v12242)
  t415 = (v12256 * v8797)
  t416 = (v12258 * v12215)
  t417 = (v12266 + v8908)
  t418 = (v12248 * v9919)
  t419 = (v12989 * v12010)
  t420 = (v12973 + v12991)
  t421 = (v13027 & v13025)
  t422 = (v13367 >> 0x21)
  t423 = zext<?>(v13376)
  t424 = (v13397 * v13029)
  t425 = zext<?>(v13415)
  t426 = zext<?>(v13420)
  t427 = (v13421 << 0x21)
  t428 = (v13429 + v13404)
  t429 = zext<?>(v13444)
  t430 = zext<?>(v13447)
  t431 = (v13455 >> 0x18)
  t432 = concat(0x0, ((v13475 == 1) ? 0x1 : 0x0))
  t433 = zext<?>(v13483)
  t434 = zext<?>(v13494)
  t435 = zext<?>(v13497)
  t436 = (v13495 << 0x18)
  t437 = (v13448 | v13505)
  t438 = (v13457 >> 0x30)
  t439 = concat(0x0, ((v13538 == 1) ? 0x1 : 0x0))
  t440 = zext<?>(v13542)
  t441 = concat(0x0, ((v13559 == 1) ? 0x1 : 0x0))
  t442 = zext<?>(v13699)
  t443 = zext<?>(v13707)
  t444 = zext<?>(v13716)
  t445 = (v13512 & v13381)
  t446 = (v13717 << 0x30)
  t447 = (v13732 + v13740)
  t448 = (v13747 - v12967)
  t449 = (v13755 - v13763)
  t450 = (v12981 - v13763)
  t451 = (v13787 + v13783)
  t452 = (v13773 - v13783)
  t453 = (v13797 * v13805)
  t454 = (v13807 + v13789)
  t455 = (v13892 * v13900)
  t456 = (v13900 | v13876)
  t457 = (v13913 - v13915)
  t458 = (v13931 - v13915)
  t459 = (v13941 * v13906)
  t460 = (v13953 + v13949)
  t461 = (v13955 - v13949)
  t462 = (v13971 * v9722)
  t463 = (v13979 + v13963)
  t464 = (v14002 + v9841)
  t465 = (v14004 + v11497)
  t466 = (v13882 - v13902)
  t467 = (v14039 + v14031)
  t468 = (v14031 - v14049)
  t469 = (v14061 + v14053)
  t470 = (v14063 * v13805)
  t471 = (v14083 + v13902)
  t472 = (v14091 + v14049)
  t473 = (v14099 + v14071)
  t474 = (v14115 + v14107)
  t475 = (v14117 + v13567)
  t476 = extract<63:56>(v2059)
  t477 = extract<55:48>(v2059)
  t478 = extract<47:40>(v2059)
  t479 = extract<39:32>(v2059)
  t480 = extract<31:24>(v2059)
  t481 = extract<23:16>(v2059)
  t482 = extract<15:8>(v2059)
  t483 = extract<63:56>(v2050)
  t484 = extract<55:48>(v2050)
  t485 = extract<47:40>(v2050)
  t486 = extract<39:32>(v2050)
  t487 = extract<31:24>(v2050)
  t488 = extract<23:16>(v2050)
  t489 = extract<15:8>(v2050)
  t490 = extract<63:56>(v2056)
  t491 = extract<55:48>(v2056)
  t492 = extract<47:40>(v2056)
  t493 = extract<39:32>(v2056)
  t494 = extract<31:24>(v2056)
  t495 = extract<23:16>(v2056)
  t496 = extract<15:8>(v2056)
  t497 = extract<63:56>(v2048)
  t498 = extract<55:48>(v2048)
  t499 = extract<47:40>(v2048)
  t500 = extract<39:32>(v2048)
  t501 = extract<31:24>(v2048)
  t502 = extract<23:16>(v2048)
  t503 = extract<15:8>(v2048)
  t504 = extract<63:56>(v2049)
  t505 = extract<55:48>(v2049)
  t506 = extract<47:40>(v2049)
  t507 = extract<39:32>(v2049)
  t508 = extract<31:24>(v2049)
  t509 = extract<23:16>(v2049)
  t510 = extract<15:8>(v2049)
  t511 = extract<63:56>(v2055)
  t512 = extract<55:48>(v2055)
  t513 = extract<47:40>(v2055)
  t514 = extract<39:32>(v2055)
  t515 = extract<31:24>(v2055)
  t516 = extract<23:16>(v2055)
  t517 = extract<15:8>(v2055)
  t518 = extract<63:56>(v2054)
  t519 = extract<55:48>(v2054)
  t520 = extract<47:40>(v2054)
  t521 = extract<39:32>(v2054)
  t522 = extract<31:24>(v2054)
  t523 = extract<23:16>(v2054)
  t524 = extract<15:8>(v2054)
  t525 = extract<63:56>(v2051)
  t526 = extract<55:48>(v2051)
  t527 = extract<47:40>(v2051)
  t528 = extract<39:32>(v2051)
  t529 = extract<31:24>(v2051)
  t530 = extract<23:16>(v2051)
  t531 = extract<15:8>(v2051)
  t532 = extract<63:56>(v2247)
  t533 = extract<55:48>(v2247)
  t534 = extract<47:40>(v2247)
  t535 = extract<39:32>(v2247)
  t536 = extract<31:24>(v2247)
  t537 = extract<23:16>(v2247)
  t538 = extract<15:8>(v2247)
  t539 = extract<63:56>(v2058)
  t540 = extract<55:48>(v2058)
  t541 = extract<47:40>(v2058)
  t542 = extract<39:32>(v2058)
  t543 = extract<31:24>(v2058)
  t544 = extract<23:16>(v2058)
  t545 = extract<15:8>(v2058)
  t546 = extract<63:56>(v2053)
  t547 = extract<55:48>(v2053)
  t548 = extract<47:40>(v2053)
  t549 = extract<39:32>(v2053)
  t550 = extract<31:24>(v2053)
  t551 = extract<23:16>(v2053)
  t552 = extract<15:8>(v2053)
  t553 = extract<63:56>(v2057)
  t554 = extract<55:48>(v2057)
  t555 = extract<47:40>(v2057)
  t556 = extract<39:32>(v2057)
  t557 = extract<31:24>(v2057)
  t558 = extract<23:16>(v2057)
  t559 = extract<15:8>(v2057)
  t560 = extract<31:0>(v2935)
  t561 = extract<31:0>(v2995)
  t562 = extract<63:56>(v2980)
  t563 = extract<55:48>(v2980)
  t564 = extract<47:40>(v2980)
  t565 = extract<39:32>(v2980)
  t566 = extract<31:24>(v2980)
  t567 = extract<23:16>(v2980)
  t568 = extract<15:8>(v2980)
  t569 = extract<31:0>(v3082)
  t570 = extract<63:56>(v3041)
  t571 = extract<55:48>(v3041)
  t572 = extract<47:40>(v3041)
  t573 = extract<39:32>(v3041)
  t574 = extract<31:24>(v3041)
  t575 = extract<23:16>(v3041)
  t576 = extract<15:8>(v3041)
  t577 = extract<31:0>(v3185)
  t578 = (v3224 - v3231)
  t579 = (extract<31:0>(v3256) & extract<31:0>(v3166))
  t580 = extract<63:56>(v3259)
  t581 = extract<55:48>(v3259)
  t582 = extract<47:40>(v3259)
  t583 = extract<39:32>(v3259)
  t584 = extract<31:24>(v3258)
  t585 = extract<23:16>(v3258)
  t586 = extract<15:8>(v3258)
  t587 = extract<63:56>(v3283)
  t588 = extract<55:48>(v3283)
  t589 = extract<47:40>(v3283)
  t590 = extract<39:32>(v3283)
  t591 = extract<31:24>(v3283)
  t592 = extract<23:16>(v3283)
  t593 = extract<15:8>(v3283)
  t594 = extract<63:56>(v3304)
  t595 = extract<55:48>(v3304)
  t596 = extract<47:40>(v3304)
  t597 = extract<39:32>(v3304)
  t598 = extract<31:24>(v3304)
  t599 = extract<23:16>(v3304)
  t600 = extract<15:8>(v3304)
  t601 = extract<63:56>(v3317)
  t602 = extract<55:48>(v3317)
  t603 = extract<47:40>(v3317)
  t604 = extract<39:32>(v3317)
  t605 = extract<31:24>(v3317)
  t606 = extract<23:16>(v3317)
  t607 = extract<15:8>(v3317)
  t608 = extract<63:56>(v3330)
  t609 = extract<55:48>(v3330)
  t610 = extract<47:40>(v3330)
  t611 = extract<39:32>(v3330)
  t612 = extract<31:24>(v3330)
  t613 = extract<23:16>(v3330)
  t614 = extract<15:8>(v3330)
  t615 = extract<63:56>(v3343)
  t616 = extract<55:48>(v3343)
  t617 = extract<47:40>(v3343)
  t618 = extract<39:32>(v3343)
  t619 = extract<31:24>(v3343)
  t620 = extract<23:16>(v3343)
  t621 = extract<15:8>(v3343)
  t622 = extract<63:56>(v3360)
  t623 = extract<55:48>(v3360)
  t624 = extract<47:40>(v3360)
  t625 = extract<39:32>(v3360)
  t626 = extract<31:24>(v3360)
  t627 = extract<23:16>(v3360)
  t628 = extract<15:8>(v3360)
  t629 = extract<63:56>(v3386)
  t630 = extract<55:48>(v3386)
  t631 = extract<47:40>(v3386)
  t632 = extract<39:32>(v3386)
  t633 = extract<31:24>(v3386)
  t634 = extract<23:16>(v3386)
  t635 = extract<15:8>(v3386)
  t636 = extract<63:56>(v3399)
  t637 = extract<55:48>(v3399)
  t638 = extract<47:40>(v3399)
  t639 = extract<39:32>(v3399)
  t640 = extract<31:24>(v3399)
  t641 = extract<23:16>(v3399)
  t642 = extract<15:8>(v3399)
  t643 = extract<63:56>(v3356)
  t644 = extract<55:48>(v3356)
  t645 = extract<47:40>(v3356)
  t646 = extract<39:32>(v3356)
  t647 = extract<31:24>(v3356)
  t648 = extract<23:16>(v3356)
  t649 = extract<15:8>(v3356)
  t650 = extract<63:56>(v3358)
  t651 = extract<55:48>(v3358)
  t652 = extract<47:40>(v3358)
  t653 = extract<39:32>(v3358)
  t654 = extract<31:24>(v3358)
  t655 = extract<23:16>(v3358)
  t656 = extract<15:8>(v3358)
  t657 = extract<63:56>(v3425)
  t658 = extract<55:48>(v3425)
  t659 = extract<47:40>(v3425)
  t660 = extract<39:32>(v3425)
  t661 = extract<31:24>(v3425)
  t662 = extract<23:16>(v3425)
  t663 = extract<15:8>(v3425)
  t664 = extract<63:56>(v3887)
  t665 = extract<55:48>(v3887)
  t666 = extract<47:40>(v3887)
  t667 = extract<39:32>(v3887)
  t668 = extract<31:24>(v3887)
  t669 = extract<23:16>(v3887)
  t670 = extract<15:8>(v3887)
  t671 = extract<31:0>(v5554)
  t672 = extract<63:56>(v5597)
  t673 = extract<55:48>(v5597)
  t674 = extract<47:40>(v5597)
  t675 = extract<39:32>(v5597)
  t676 = extract<31:24>(v5597)
  t677 = extract<23:16>(v5597)
  t678 = extract<15:8>(v5597)
  t679 = extract<63:56>(v6885)
  t680 = extract<55:48>(v6885)
  t681 = extract<47:40>(v6885)
  t682 = extract<39:32>(v6885)
  t683 = extract<31:24>(v6885)
  t684 = extract<23:16>(v6885)
  t685 = extract<15:8>(v6885)
  t686 = extract<63:56>(v6996)
  t687 = extract<55:48>(v6996)
  t688 = extract<47:40>(v6996)
  t689 = extract<39:32>(v6996)
  t690 = extract<31:24>(v6996)
  t691 = extract<23:16>(v6996)
  t692 = extract<15:8>(v6996)
  t693 = extract<63:56>(v7083)
  t694 = extract<55:48>(v7083)
  t695 = extract<47:40>(v7083)
  t696 = extract<39:32>(v7083)
  t697 = extract<31:24>(v7083)
  t698 = extract<23:16>(v7083)
  t699 = extract<15:8>(v7083)
  t700 = extract<31:0>(v6935)
  t701 = (v7104 & 0xfffffff)
  t702 = (v7115 & 0x772cde5)
  t703 = (v7118 + v7118)
  t704 = extract<31:0>((0xf72cde5 + v6935))
  t705 = (v7135 & 0xfffffff)
  t706 = -(v7126)
  t707 = extract<31:0>((v6935 + v7147))
  t708 = (v7155 + 0xf72cde5)
  t709 = (v7158 & 0xfffffff)
  t710 = extract<31:0>(v7177)
  t711 = (v7184 & 0xfffffff)
  t712 = (extract<31:0>(v7197) & 0x430af87)
  t713 = (v7167 - v7138)
  t714 = (v7138 - v7107)
  t715 = ((extract<31:0>(v7177) + 0x21857c3) + zext<?>(v7231))
  t716 = (v7237 - v7204)
  t717 = (v7248 - extract<31:0>(v7227))
  t718 = (v7257 & 0xfffffff)
  t719 = (v7237 & 0xfffffff)
  t720 = (v7282 - v7315)
  t721 = (v7204 + extract<31:0>(v7227))
  t722 = -(v7333)
  t723 = (v7342 & 0xfffffff)
  t724 = (v7315 - v7187)
  t725 = (((extract<7:0>(v7292) + zext<?>(v7383)) - ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42))) + 0x21)
  t726 = zext<?>(v7413)
  t727 = extract<63:56>(v7639)
  t728 = extract<55:48>(v7639)
  t729 = extract<47:40>(v7639)
  t730 = extract<39:32>(v7639)
  t731 = extract<31:24>(v7639)
  t732 = extract<23:16>(v7639)
  t733 = extract<15:8>(v7639)
  t734 = extract<31:0>(v7581)
  t735 = (v7689 << 0x17)
  t736 = extract<31:0>((v7695 + v7682))
  t737 = (v7694 & extract<31:0>(v7682))
  t738 = (v7704 - v7707)
  t739 = (v7704 & 0xfffffff)
  t740 = (0xfffffff & v7717)
  t741 = extract<31:0>(v7678)
  t742 = (v7749 & 0xfffffff)
  t743 = (v7694 & 0xf800000)
  t744 = (extract<31:0>(v7692) >> 0x5)
  t745 = (v7726 - v7767)
  t746 = (v7726 - v7734)
  t747 = extract<63:56>(v7825)
  t748 = extract<55:48>(v7825)
  t749 = extract<47:40>(v7825)
  t750 = extract<39:32>(v7825)
  t751 = extract<31:24>(v7825)
  t752 = extract<23:16>(v7825)
  t753 = extract<15:8>(v7825)
  t754 = extract<63:56>(v7838)
  t755 = extract<55:48>(v7838)
  t756 = extract<47:40>(v7838)
  t757 = extract<39:32>(v7838)
  t758 = extract<31:24>(v7838)
  t759 = extract<23:16>(v7838)
  t760 = extract<15:8>(v7838)
  t761 = extract<63:56>(v7851)
  t762 = extract<55:48>(v7851)
  t763 = extract<47:40>(v7851)
  t764 = extract<39:32>(v7851)
  t765 = extract<31:24>(v7851)
  t766 = extract<23:16>(v7851)
  t767 = extract<15:8>(v7851)
  t768 = extract<63:56>(v7510)
  t769 = extract<55:48>(v7510)
  t770 = extract<47:40>(v7510)
  t771 = extract<39:32>(v7510)
  t772 = extract<31:24>(v7510)
  t773 = extract<23:16>(v7510)
  t774 = extract<15:8>(v7510)
  t775 = extract<63:56>(v7564)
  t776 = extract<55:48>(v7564)
  t777 = extract<47:40>(v7564)
  t778 = extract<39:32>(v7564)
  t779 = extract<31:24>(v7564)
  t780 = extract<23:16>(v7564)
  t781 = extract<15:8>(v7564)
  t782 = extract<63:56>(v7617)
  t783 = extract<55:48>(v7617)
  t784 = extract<47:40>(v7617)
  t785 = extract<39:32>(v7617)
  t786 = extract<31:24>(v7617)
  t787 = extract<23:16>(v7617)
  t788 = extract<15:8>(v7617)
  t789 = extract<63:56>(v7897)
  t790 = extract<55:48>(v7897)
  t791 = extract<47:40>(v7897)
  t792 = extract<39:32>(v7897)
  t793 = extract<31:24>(v7897)
  t794 = extract<23:16>(v7897)
  t795 = extract<15:8>(v7897)
  t796 = extract<63:56>(v7670)
  t797 = extract<55:48>(v7670)
  t798 = extract<47:40>(v7670)
  t799 = extract<39:32>(v7670)
  t800 = extract<31:24>(v7670)
  t801 = extract<23:16>(v7670)
  t802 = extract<15:8>(v7670)
  t803 = (((extract<7:0>(v7782) + extract<7:0>(v7775)) + zext<?>(v7801)) - ((extract<7:0>(v7782) & extract<7:0>(v7775)) + zext<?>(v7817)))
  t804 = zext<?>(v7938)
  t805 = extract<63:56>(v8006)
  t806 = extract<55:48>(v8006)
  t807 = extract<47:40>(v8006)
  t808 = extract<39:32>(v8006)
  t809 = extract<31:24>(v8006)
  t810 = extract<23:16>(v8006)
  t811 = extract<15:8>(v8006)
  t812 = extract<63:56>(v8291)
  t813 = extract<55:48>(v8291)
  t814 = extract<47:40>(v8291)
  t815 = extract<39:32>(v8291)
  t816 = extract<31:24>(v8291)
  t817 = extract<23:16>(v8291)
  t818 = extract<15:8>(v8291)
  t819 = extract<63:56>(v8551)
  t820 = extract<55:48>(v8551)
  t821 = extract<47:40>(v8551)
  t822 = extract<39:32>(v8551)
  t823 = extract<31:24>(v8551)
  t824 = extract<23:16>(v8551)
  t825 = extract<15:8>(v8551)
  t826 = extract<63:56>(v8797)
  t827 = extract<55:48>(v8797)
  t828 = extract<47:40>(v8797)
  t829 = extract<39:32>(v8797)
  t830 = extract<31:24>(v8797)
  t831 = extract<23:16>(v8797)
  t832 = extract<15:8>(v8797)
  t833 = extract<31:0>(v8863)
  t834 = extract<31:0>(v8923)
  t835 = extract<63:56>(v8971)
  t836 = extract<55:48>(v8971)
  t837 = extract<47:40>(v8971)
  t838 = extract<39:32>(v8971)
  t839 = extract<31:24>(v8971)
  t840 = extract<23:16>(v8971)
  t841 = extract<15:8>(v8971)
  t842 = extract<63:56>(v8908)
  t843 = extract<55:48>(v8908)
  t844 = extract<47:40>(v8908)
  t845 = extract<39:32>(v8908)
  t846 = extract<31:24>(v8908)
  t847 = extract<23:16>(v8908)
  t848 = extract<15:8>(v8908)
  t849 = extract<31:0>(v9017)
  t850 = extract<63:56>(v8902)
  t851 = extract<55:48>(v8902)
  t852 = extract<47:40>(v8902)
  t853 = extract<39:32>(v8902)
  t854 = extract<31:24>(v8902)
  t855 = extract<23:16>(v8902)
  t856 = extract<15:8>(v8902)
  t857 = extract<63:56>(v9083)
  t858 = extract<55:48>(v9083)
  t859 = extract<47:40>(v9083)
  t860 = extract<39:32>(v9083)
  t861 = extract<31:24>(v9083)
  t862 = extract<23:16>(v9083)
  t863 = extract<15:8>(v9083)
  t864 = extract<31:0>(v9118)
  t865 = extract<31:0>(v9234)
  t866 = extract<31:0>(v9296)
  t867 = extract<31:0>(v9374)
  t868 = extract<63:56>(v9353)
  t869 = extract<55:48>(v9353)
  t870 = extract<47:40>(v9353)
  t871 = extract<39:32>(v9353)
  t872 = extract<31:24>(v9353)
  t873 = extract<23:16>(v9353)
  t874 = extract<15:8>(v9353)
  t875 = extract<63:56>(v9357)
  t876 = extract<55:48>(v9357)
  t877 = extract<47:40>(v9357)
  t878 = extract<39:32>(v9357)
  t879 = extract<31:24>(v9357)
  t880 = extract<23:16>(v9357)
  t881 = extract<15:8>(v9357)
  t882 = extract<31:0>(v9542)
  t883 = (v9588 - v9595)
  t884 = (((v9508 == 1) ? 0x1 : 0x0) & 0x1)
  t885 = zext<?>(v9609)
  t886 = (extract<31:0>(v9607) & v9610)
  t887 = extract<63:56>(v9614)
  t888 = extract<55:48>(v9614)
  t889 = extract<47:40>(v9614)
  t890 = extract<39:32>(v9614)
  t891 = extract<31:24>(v9613)
  t892 = extract<23:16>(v9613)
  t893 = extract<15:8>(v9613)
  t894 = extract<63:56>(v9634)
  t895 = extract<55:48>(v9634)
  t896 = extract<47:40>(v9634)
  t897 = extract<39:32>(v9634)
  t898 = extract<31:24>(v9634)
  t899 = extract<23:16>(v9634)
  t900 = extract<15:8>(v9634)
  t901 = extract<63:56>(v9658)
  t902 = extract<55:48>(v9658)
  t903 = extract<47:40>(v9658)
  t904 = extract<39:32>(v9658)
  t905 = extract<31:24>(v9658)
  t906 = extract<23:16>(v9658)
  t907 = extract<15:8>(v9658)
  t908 = extract<63:56>(v9675)
  t909 = extract<55:48>(v9675)
  t910 = extract<47:40>(v9675)
  t911 = extract<39:32>(v9675)
  t912 = extract<31:24>(v9675)
  t913 = extract<23:16>(v9675)
  t914 = extract<15:8>(v9675)
  t915 = extract<63:56>(v9722)
  t916 = extract<55:48>(v9722)
  t917 = extract<47:40>(v9722)
  t918 = extract<39:32>(v9722)
  t919 = extract<31:24>(v9722)
  t920 = extract<23:16>(v9722)
  t921 = extract<15:8>(v9722)
  t922 = (((v9745 == 0) ? 0x1 : 0x0) & 0x92)
  t923 = zext<?>(v9763)
  t924 = extract<63:56>(v9767)
  t925 = extract<55:48>(v9767)
  t926 = extract<47:40>(v9767)
  t927 = extract<39:32>(v9767)
  t928 = extract<31:24>(v9767)
  t929 = extract<23:16>(v9767)
  t930 = extract<15:8>(v9767)
  t931 = extract<63:56>(v9801)
  t932 = extract<55:48>(v9801)
  t933 = extract<47:40>(v9801)
  t934 = extract<39:32>(v9801)
  t935 = extract<31:24>(v9801)
  t936 = extract<23:16>(v9801)
  t937 = extract<15:8>(v9801)
  t938 = extract<63:56>(v9841)
  t939 = extract<55:48>(v9841)
  t940 = extract<47:40>(v9841)
  t941 = extract<39:32>(v9841)
  t942 = extract<31:24>(v9841)
  t943 = extract<23:16>(v9841)
  t944 = extract<15:8>(v9841)
  t945 = extract<63:56>(v9854)
  t946 = extract<55:48>(v9854)
  t947 = extract<47:40>(v9854)
  t948 = extract<39:32>(v9854)
  t949 = extract<31:24>(v9854)
  t950 = extract<23:16>(v9854)
  t951 = extract<15:8>(v9854)
  t952 = extract<63:56>(v9867)
  t953 = extract<55:48>(v9867)
  t954 = extract<47:40>(v9867)
  t955 = extract<39:32>(v9867)
  t956 = extract<31:24>(v9867)
  t957 = extract<23:16>(v9867)
  t958 = extract<15:8>(v9867)
  t959 = extract<63:56>(v9880)
  t960 = extract<55:48>(v9880)
  t961 = extract<47:40>(v9880)
  t962 = extract<39:32>(v9880)
  t963 = extract<31:24>(v9880)
  t964 = extract<23:16>(v9880)
  t965 = extract<15:8>(v9880)
  t966 = extract<63:56>(v9893)
  t967 = extract<55:48>(v9893)
  t968 = extract<47:40>(v9893)
  t969 = extract<39:32>(v9893)
  t970 = extract<31:24>(v9893)
  t971 = extract<23:16>(v9893)
  t972 = extract<15:8>(v9893)
  t973 = extract<63:56>(v9906)
  t974 = extract<55:48>(v9906)
  t975 = extract<47:40>(v9906)
  t976 = extract<39:32>(v9906)
  t977 = extract<31:24>(v9906)
  t978 = extract<23:16>(v9906)
  t979 = extract<15:8>(v9906)
  t980 = extract<63:56>(v9919)
  t981 = extract<55:48>(v9919)
  t982 = extract<47:40>(v9919)
  t983 = extract<39:32>(v9919)
  t984 = extract<31:24>(v9919)
  t985 = extract<23:16>(v9919)
  t986 = extract<15:8>(v9919)
  t987 = extract<63:56>(v9932)
  t988 = extract<55:48>(v9932)
  t989 = extract<47:40>(v9932)
  t990 = extract<39:32>(v9932)
  t991 = extract<31:24>(v9932)
  t992 = extract<23:16>(v9932)
  t993 = extract<15:8>(v9932)
  t994 = extract<63:56>(v9958)
  t995 = extract<55:48>(v9958)
  t996 = extract<47:40>(v9958)
  t997 = extract<39:32>(v9958)
  t998 = extract<31:24>(v9958)
  t999 = extract<23:16>(v9958)
  t1000 = extract<15:8>(v9958)
  t1001 = extract<31:0>(v10432)
  t1002 = extract<31:0>(v10503)
  t1003 = extract<31:0>(v10576)
  t1004 = extract<63:56>(v10417)
  t1005 = extract<55:48>(v10417)
  t1006 = extract<47:40>(v10417)
  t1007 = extract<39:32>(v10417)
  t1008 = extract<31:24>(v10417)
  t1009 = extract<23:16>(v10417)
  t1010 = extract<15:8>(v10417)
  t1011 = extract<31:0>(v10659)
  t1012 = extract<31:0>(v10747)
  t1013 = (v10786 - v10793)
  t1014 = (extract<31:0>(v10810) & extract<31:0>(v10728))
  t1015 = extract<31:0>(v11353)
  t1016 = (((v11325 == 1) ? 0x1 : 0x0) & 0x1)
  t1017 = zext<?>(v11381)
  t1018 = (extract<31:0>(v11385) & v11382)
  t1019 = extract<31:0>(v11456)
  t1020 = extract<63:56>(v11497)
  t1021 = extract<55:48>(v11497)
  t1022 = extract<47:40>(v11497)
  t1023 = extract<39:32>(v11497)
  t1024 = extract<31:24>(v11497)
  t1025 = extract<23:16>(v11497)
  t1026 = extract<15:8>(v11497)
  t1027 = extract<63:56>(v11617)
  t1028 = extract<55:48>(v11617)
  t1029 = extract<47:40>(v11617)
  t1030 = extract<39:32>(v11617)
  t1031 = extract<31:24>(v11617)
  t1032 = extract<23:16>(v11617)
  t1033 = extract<15:8>(v11617)
  t1034 = extract<63:56>(v11662)
  t1035 = extract<55:48>(v11662)
  t1036 = extract<47:40>(v11662)
  t1037 = extract<39:32>(v11662)
  t1038 = extract<31:24>(v11662)
  t1039 = extract<23:16>(v11662)
  t1040 = extract<15:8>(v11662)
  t1041 = extract<63:56>(v11709)
  t1042 = extract<55:48>(v11709)
  t1043 = extract<47:40>(v11709)
  t1044 = extract<39:32>(v11709)
  t1045 = extract<31:24>(v11709)
  t1046 = extract<23:16>(v11709)
  t1047 = extract<15:8>(v11709)
  t1048 = extract<63:56>(v11876)
  t1049 = extract<55:48>(v11876)
  t1050 = extract<47:40>(v11876)
  t1051 = extract<39:32>(v11876)
  t1052 = extract<31:24>(v11876)
  t1053 = extract<23:16>(v11876)
  t1054 = extract<15:8>(v11876)
  t1055 = extract<31:0>(v11981)
  t1056 = extract<63:56>(v12036)
  t1057 = extract<55:48>(v12036)
  t1058 = extract<47:40>(v12036)
  t1059 = extract<39:32>(v12036)
  t1060 = extract<31:24>(v12036)
  t1061 = extract<23:16>(v12036)
  t1062 = extract<15:8>(v12036)
  t1063 = extract<63:56>(v12010)
  t1064 = extract<55:48>(v12010)
  t1065 = extract<47:40>(v12010)
  t1066 = extract<39:32>(v12010)
  t1067 = extract<31:24>(v11387)
  t1068 = extract<23:16>(v11387)
  t1069 = extract<15:8>(v11387)
  t1070 = extract<63:56>(v12118)
  t1071 = extract<55:48>(v12118)
  t1072 = extract<47:40>(v12118)
  t1073 = extract<39:32>(v12118)
  t1074 = extract<31:24>(v12118)
  t1075 = extract<23:16>(v12118)
  t1076 = extract<15:8>(v12118)
  t1077 = extract<31:0>((v12139 + v12143))
  t1078 = (v12150 + 0xedbe6bf1)
  t1079 = extract<63:56>(v12190)
  t1080 = extract<55:48>(v12190)
  t1081 = extract<47:40>(v12190)
  t1082 = extract<39:32>(v12190)
  t1083 = extract<31:24>(v12190)
  t1084 = extract<23:16>(v12190)
  t1085 = extract<15:8>(v12190)
  t1086 = extract<63:56>(v12221)
  t1087 = extract<55:48>(v12221)
  t1088 = extract<47:40>(v12221)
  t1089 = extract<39:32>(v12221)
  t1090 = extract<31:24>(v12221)
  t1091 = extract<23:16>(v12221)
  t1092 = extract<15:8>(v12221)
  t1093 = extract<63:56>(v12335)
  t1094 = extract<55:48>(v12335)
  t1095 = extract<47:40>(v12335)
  t1096 = extract<39:32>(v12335)
  t1097 = extract<31:24>(v12335)
  t1098 = extract<23:16>(v12335)
  t1099 = extract<15:8>(v12335)
  t1100 = extract<63:56>(v12354)
  t1101 = extract<55:48>(v12354)
  t1102 = extract<47:40>(v12354)
  t1103 = extract<39:32>(v12354)
  t1104 = extract<31:24>(v12354)
  t1105 = extract<23:16>(v12354)
  t1106 = extract<15:8>(v12354)
  t1107 = extract<63:56>(v12991)
  t1108 = extract<55:48>(v12991)
  t1109 = extract<47:40>(v12991)
  t1110 = extract<39:32>(v12991)
  t1111 = extract<31:24>(v12991)
  t1112 = extract<23:16>(v12991)
  t1113 = extract<15:8>(v12991)
  t1114 = extract<63:56>(v13006)
  t1115 = extract<55:48>(v13006)
  t1116 = extract<47:40>(v13006)
  t1117 = extract<39:32>(v13006)
  t1118 = extract<31:24>(v13006)
  t1119 = extract<23:16>(v13006)
  t1120 = extract<15:8>(v13006)
  t1121 = extract<63:56>(v13029)
  t1122 = extract<55:48>(v13029)
  t1123 = extract<47:40>(v13029)
  t1124 = extract<39:32>(v13029)
  t1125 = extract<31:24>(v13029)
  t1126 = extract<23:16>(v13029)
  t1127 = extract<15:8>(v13029)
  t1128 = extract<63:56>(v13298)
  t1129 = extract<55:48>(v13298)
  t1130 = extract<47:40>(v13298)
  t1131 = extract<39:32>(v13298)
  t1132 = extract<31:24>(v13298)
  t1133 = extract<23:16>(v13298)
  t1134 = extract<15:8>(v13298)
  t1135 = (extract<31:0>(v13369) * 0xe85a48c7)
  t1136 = (extract<31:0>(v13365) * 0xed36d60)
  t1137 = (v13415 + v13376)
  t1138 = extract<31:0>((0xffffffffffbd6ff7 + v13436))
  t1139 = (v13444 & 0xffffff)
  t1140 = (v13447 - 0xbd6ff7)
  t1141 = (extract<31:0>(v13459) + extract<31:0>(v13481))
  t1142 = extract<31:0>((v13484 + v13492))
  t1143 = (0xffffff & v13494)
  t1144 = (v13483 & 0xffffff)
  t1145 = (extract<31:0>(v13540) & extract<31:0>(v13481))
  t1146 = (v13497 - 0x96e31)
  t1147 = extract<63:56>(v13567)
  t1148 = extract<55:48>(v13567)
  t1149 = extract<47:40>(v13567)
  t1150 = extract<39:32>(v13567)
  t1151 = extract<31:24>(v13567)
  t1152 = extract<23:16>(v13567)
  t1153 = extract<15:8>(v13567)
  t1154 = extract<63:56>(v13580)
  t1155 = extract<55:48>(v13580)
  t1156 = extract<47:40>(v13580)
  t1157 = extract<39:32>(v13580)
  t1158 = extract<31:24>(v13580)
  t1159 = extract<23:16>(v13580)
  t1160 = extract<15:8>(v13580)
  t1161 = extract<63:56>(v13593)
  t1162 = extract<55:48>(v13593)
  t1163 = extract<47:40>(v13593)
  t1164 = extract<39:32>(v13593)
  t1165 = extract<31:24>(v13593)
  t1166 = extract<23:16>(v13593)
  t1167 = extract<15:8>(v13593)
  t1168 = extract<63:56>(v13606)
  t1169 = extract<55:48>(v13606)
  t1170 = extract<47:40>(v13606)
  t1171 = extract<39:32>(v13606)
  t1172 = extract<31:24>(v13606)
  t1173 = extract<23:16>(v13606)
  t1174 = extract<15:8>(v13606)
  t1175 = extract<63:56>(v13619)
  t1176 = extract<55:48>(v13619)
  t1177 = extract<47:40>(v13619)
  t1178 = extract<39:32>(v13619)
  t1179 = extract<31:24>(v13619)
  t1180 = extract<23:16>(v13619)
  t1181 = extract<15:8>(v13619)
  t1182 = extract<63:56>(v13632)
  t1183 = extract<55:48>(v13632)
  t1184 = extract<47:40>(v13632)
  t1185 = extract<39:32>(v13632)
  t1186 = extract<31:24>(v13632)
  t1187 = extract<23:16>(v13632)
  t1188 = extract<15:8>(v13632)
  t1189 = extract<63:56>(v13645)
  t1190 = extract<55:48>(v13645)
  t1191 = extract<47:40>(v13645)
  t1192 = extract<39:32>(v13645)
  t1193 = extract<31:24>(v13645)
  t1194 = extract<23:16>(v13645)
  t1195 = extract<15:8>(v13645)
  t1196 = extract<63:56>(v13658)
  t1197 = extract<55:48>(v13658)
  t1198 = extract<47:40>(v13658)
  t1199 = extract<39:32>(v13658)
  t1200 = extract<31:24>(v13658)
  t1201 = extract<23:16>(v13658)
  t1202 = extract<15:8>(v13658)
  t1203 = extract<63:56>(v13671)
  t1204 = extract<55:48>(v13671)
  t1205 = extract<47:40>(v13671)
  t1206 = extract<39:32>(v13671)
  t1207 = extract<31:24>(v13671)
  t1208 = extract<23:16>(v13671)
  t1209 = extract<15:8>(v13671)
  t1210 = extract<63:56>(v13684)
  t1211 = extract<55:48>(v13684)
  t1212 = extract<47:40>(v13684)
  t1213 = extract<39:32>(v13684)
  t1214 = extract<31:24>(v13684)
  t1215 = extract<23:16>(v13684)
  t1216 = extract<15:8>(v13684)
  t1217 = (extract<31:0>(v13697) | v13542)
  t1218 = (v13699 + extract<31:0>(v13519))
  t1219 = (v13707 + 0x1517)
  t1220 = extract<63:56>(v13811)
  t1221 = extract<55:48>(v13811)
  t1222 = extract<47:40>(v13811)
  t1223 = extract<39:32>(v13811)
  t1224 = extract<31:24>(v13811)
  t1225 = extract<23:16>(v13811)
  t1226 = extract<15:8>(v13811)
  t1227 = extract<63:56>(v13983)
  t1228 = extract<55:48>(v13983)
  t1229 = extract<47:40>(v13983)
  t1230 = extract<39:32>(v13983)
  t1231 = extract<31:24>(v13983)
  t1232 = extract<23:16>(v13983)
  t1233 = extract<15:8>(v13983)
  t1234 = extract<63:56>(v14012)
  t1235 = extract<55:48>(v14012)
  t1236 = extract<47:40>(v14012)
  t1237 = extract<39:32>(v14012)
  t1238 = extract<31:24>(v14012)
  t1239 = extract<23:16>(v14012)
  t1240 = extract<15:8>(v14012)
  t1241 = extract<7:0>(v14213)
  t1242 = (0x2 * extract<7:0>(v14213))
  t1243 = (0x3 * extract<7:0>(v14213))
  t1244 = (0x4 * extract<7:0>(v14213))
  t1245 = (0x5 * extract<7:0>(v14213))
  t1246 = (0x6 * extract<7:0>(v14213))
  t1247 = (0x7 * extract<7:0>(v14213))
  t1248 = (0x8 * extract<7:0>(v14213))
  t1249 = (0x9 * extract<7:0>(v14213))
  t1250 = (0xa * extract<7:0>(v14213))
  t1251 = (0xb * extract<7:0>(v14213))
  t1252 = (0xc * extract<7:0>(v14213))
  t1253 = (0xd * extract<7:0>(v14213))
  t1254 = (0xe * extract<7:0>(v14213))
  t1255 = (0xf * extract<7:0>(v14213))
  t1256 = (0x10 * extract<7:0>(v14213))
  t1257 = (0x11 * extract<7:0>(v14213))
  t1258 = (0x12 * extract<7:0>(v14213))
  t1259 = (0x13 * extract<7:0>(v14213))
  t1260 = (0x14 * extract<7:0>(v14213))
  t1261 = (0x15 * extract<7:0>(v14213))
  t1262 = (0x16 * extract<7:0>(v14213))
  t1263 = (0x17 * extract<7:0>(v14213))
  t1264 = (0x18 * extract<7:0>(v14213))
  t1265 = (0x19 * extract<7:0>(v14213))
  t1266 = (0x1a * extract<7:0>(v14213))
  t1267 = (0x1b * extract<7:0>(v14213))
  t1268 = (0x1c * extract<7:0>(v14213))
  t1269 = (0x1d * extract<7:0>(v14213))
  t1270 = (0x1e * extract<7:0>(v14213))
  t1271 = (0x1f * extract<7:0>(v14213))
  t1272 = (0x20 * extract<7:0>(v14213))
  t1273 = (0x21 * extract<7:0>(v14213))
  t1274 = (0x22 * extract<7:0>(v14213))
  t1275 = (0x23 * extract<7:0>(v14213))
  t1276 = (0x24 * extract<7:0>(v14213))
  t1277 = (0x25 * extract<7:0>(v14213))
  t1278 = (0x26 * extract<7:0>(v14213))
  t1279 = (0x27 * extract<7:0>(v14213))
  t1280 = (0x28 * extract<7:0>(v14213))
  t1281 = (0x29 * extract<7:0>(v14213))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181747b23: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180de6874: mov rbp, rsp
    rbp = v2770;

    // 0x180de687e: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180de6886: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x180de688e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180de68d6: mov rcx, r15
    rcx = v2853;

    // 0x180de68e9: imul rdx, r14
    rdx = v2873;

    // 0x180de6906: mov rdi, r8
    rdi = v2794;

    // 0x180de6909: xor rdi, rsi
    rdi = t1;

    // 0x180de690c: imul rdi, rsi
    rdi = t2;

    // 0x180de6910: mov rdx, rdi
    rdx = v2929;

    // 0x180de6913: shr rdx, 0x3c
    rdx = t3;

    // 0x180de6917: mov r9, rdi
    r9 = v2929;

    // 0x180de691c: shr r9, cl
    r9 = t4;

    // 0x180de691f: mov ecx, edx
    rcx = t5;

    // 0x180de6921: shr r9, cl
    r9 = t6;

    // 0x180de6924: xor r9, rdi
    r9 = t7;

    // 0x180de6927: imul r9, rsi
    r9 = t8;

    // 0x180de692b: mov r10, r9
    r10 = v2970;

    // 0x180de6938: mov rdi, r8
    rdi = v2794;

    // 0x180de693b: mov r9, r8
    r9 = v2794;

    // 0x180de693e: xor rdi, rsi
    rdi = t9;

    // 0x180de6941: imul rdi, rsi
    rdi = t10;

    // 0x180de6945: mov rdx, rdi
    rdx = v2989;

    // 0x180de6948: shr rdx, 0x3c
    rdx = t11;

    // 0x180de694c: mov r8, rdi
    r8 = v2989;

    // 0x180de6951: shr r8, cl
    r8 = t12;

    // 0x180de6954: mov ecx, edx
    rcx = t13;

    // 0x180de6956: shr r8, cl
    r8 = t14;

    // 0x180de6959: xor r8, rdi
    r8 = t15;

    // 0x180de695c: imul r8, rsi
    r8 = t16;

    // 0x180de6960: xor r8, r10
    r8 = t17;

    // 0x180de6963: mov r11, r10
    r11 = v2974;

    // 0x180de6970: xor rdi, r8
    rdi = t18;

    // 0x180de697d: mov r8, r9
    r8 = v2980;

    // 0x180de6980: mov r10, r9
    r10 = v2980;

    // 0x180de698a: xor r8, rsi
    r8 = t19;

    // 0x180de698d: imul r8, rsi
    r8 = t20;

    // 0x180de6991: mov rdx, r8
    rdx = v3076;

    // 0x180de6994: shr rdx, 0x3c
    rdx = t21;

    // 0x180de6998: mov r9, r8
    r9 = v3076;

    // 0x180de69a3: shr r9, cl
    r9 = t22;

    // 0x180de69a6: mov ecx, edx
    rcx = t23;

    // 0x180de69a8: shr r9, cl
    r9 = t24;

    // 0x180de69ab: xor r9, r8
    r9 = t25;

    // 0x180de69ae: imul r9, rsi
    r9 = t26;

    // 0x180de69b2: xor r9, r11
    r9 = t27;

    // 0x180de69c3: xor rcx, r9
    rcx = t28;

    // 0x180de69c8: or rcx, rdi
    rcx = t29;

    // 0x180de69cb: sete sil
    rsi = t30;

    // 0x180de69d9: mov r8, r10
    r8 = v3056;

    // 0x180de69dc: xor r8, rdi
    r8 = t31;

    // 0x180de69df: imul r8, rdi
    r8 = t32;

    // 0x180de69e3: mov rdx, r8
    rdx = v3179;

    // 0x180de69e6: shr rdx, 0x3c
    rdx = t33;

    // 0x180de69ea: mov r9, r8
    r9 = v3179;

    // 0x180de69ef: shr r9, cl
    r9 = t34;

    // 0x180de69f2: mov ecx, edx
    rcx = t35;

    // 0x180de69f4: shr r9, cl
    r9 = t36;

    // 0x180de69f7: xor r9, r8
    r9 = t37;

    // 0x180de69fa: imul r9, rdi
    r9 = t38;

    // 0x180de69fe: xor r9, r11
    r9 = t39;

    // 0x180de6a0e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180de6a1e: sete dl
    rdx = t40;

    // 0x180de6a21: and edx, esi
    rdx = t41;

    // 0x180de6a34: imul rcx, rdx
    rcx = t42;

    // 0x180de6a38: add rcx, qword ptr [r12 + 0x50]
    rcx = t43;

    // 0x180de6a4d: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x180de6a59: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180de6a65: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180de6a71: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180de6a80: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180de6a88: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180de6a90: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180de6aab: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x180de6aba: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180de6ac9: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180de6ad5: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180de6af8: mov rsi, r15
    rsi = v2853;

    // 0x180de6b0b: imul r8, r14
    r8 = v3461;

    // 0x180de6b0f: mov rcx, qword ptr [rbp - 8]
    rcx = v2792;

    // 0x180de6b34: mov rsi, r15
    rsi = v2853;

    // 0x180de6b47: imul rdi, r14
    rdi = v3525;

    // 0x180de6b6c: mov rsi, r15
    rsi = v2853;

    // 0x180de6b7f: imul rdi, r14
    rdi = v3587;

    // 0x180de6ba4: mov rsi, r15
    rsi = v2853;

    // 0x180de6bb7: imul rdi, r14
    rdi = v3649;

    // 0x180de6bdc: mov rsi, r15
    rsi = v2853;

    // 0x180de6bef: imul rdi, r14
    rdi = v3711;

    // 0x180de6c14: mov rsi, r15
    rsi = v2853;

    // 0x180de6c27: imul rdi, r14
    rdi = v3773;

    // 0x180de6c50: mov rdx, r15
    rdx = v2853;

    // 0x180de6c67: imul rsi, r14
    rsi = v3846;

    // 0x180de6c7b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3360;

    // 0x180de6ca0: imul rdx, r14
    rdx = v3919;

    // 0x180de6ca7: mov r14, rcx
    r14 = v3473;

    // 0x180de6cbb: mov r8, rcx
    r8 = v3949;

    // 0x180de6cbe: mov r9, rcx
    r9 = v3949;

    // 0x180de6cc1: xor r8, rdi
    r8 = v3951;

    // 0x180de6cc8: mov rsi, r8
    rsi = v3964;

    // 0x180de6cd8: mov rdx, r8
    rdx = v3964;

    // 0x180de6d04: mov rdi, r9
    rdi = v3955;

    // 0x180de6d07: mov r10, r9
    r10 = v3955;

    // 0x180de6d0a: xor rdi, rax
    rdi = v4046;

    // 0x180de6d11: mov rsi, rdi
    rsi = v4059;

    // 0x180de6d18: mov r8, rdi
    r8 = v4059;

    // 0x180de6d2f: mov r9, r8
    r9 = v4099;

    // 0x180de6d49: mov rdi, r10
    rdi = v4050;

    // 0x180de6d4c: mov r15, r10
    r15 = v4050;

    // 0x180de6d53: xor rdi, rdx
    rdi = v4121;

    // 0x180de6d5a: mov rsi, rdi
    rsi = v4145;

    // 0x180de6d61: mov r8, rdi
    r8 = v4145;

    // 0x180de6da6: mov r14, rdx
    r14 = v4233;

    // 0x180de6db8: or rcx, rax
    rcx = v4114;

    // 0x180de6dc8: mov rdi, r15
    rdi = v4125;

    // 0x180de6dcb: xor rdi, rax
    rdi = v4269;

    // 0x180de6dd2: mov rsi, rdi
    rsi = v4280;

    // 0x180de6dd9: mov r8, rdi
    r8 = v4280;

    // 0x180de6e10: mov r8, r14
    r8 = v4241;

    // 0x180de6e17: imul rax, rcx
    rax = v4363;

    // 0x180de6e2f: mov r10, qword ptr [rbp - 0x38]
    r10 = v2853;

    // 0x180de6e39: mov rdi, qword ptr [rbp - 8]
    rdi = v2792;

    // 0x180de6e58: add r11, rbx
    r11 = v4429;

    // 0x180de6e7b: mov rdx, rcx
    rdx = v4503;

    // 0x180de6e8b: mov rax, rdi
    rax = v4419;

    // 0x180de6eac: mov r9, rdx
    r9 = v4505;

    // 0x180de6efc: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4595;

    // 0x180de6f04: imul rax, qword ptr [rbp - 0x20]
    rax = v4645;

    // 0x180de6f0d: mov rdx, r10
    rdx = v4401;

    // 0x180de6f27: sub r11, rsi
    r11 = v4679;

    // 0x180de6f3d: add r14, rsi
    r14 = v4717;

    // 0x180de6f44: add r14, rcx
    r14 = v4725;

    // 0x180de6f51: mov rsi, rbx
    rsi = v4484;

    // 0x180de6f54: mov rcx, rbx
    rcx = v4484;

    // 0x180de6f6e: mov r9, rax
    r9 = v4769;

    // 0x180de6f83: or rsi, rdx
    rsi = v4760;

    // 0x180de6f8d: mov r15, qword ptr [rbp - 0x40]
    r15 = v4050;

    // 0x180de6f94: mov r8, qword ptr [rbp - 0x28]
    r8 = v4563;

    // 0x180de6f9f: mov rdx, r15
    rdx = v4837;

    // 0x180de6fc6: imul r15, qword ptr [rbp - 0x20]
    r15 = v4902;

    // 0x180de7008: mov rax, qword ptr [rbp - 0x58]
    rax = v3412;

    // 0x180de7011: mov rax, qword ptr [rbp - 0x28]
    rax = v4563;

    // 0x180de705b: mov r9, qword ptr [rbp - 0x58]
    r9 = v3412;

    // 0x180de705f: mov rax, r9
    rax = v5181;

    // 0x180de706c: or rcx, rax
    rcx = v5185;

    // 0x180de708a: add rbx, rcx
    rbx = v5212;

    // 0x180de7092: add rax, rbx
    rax = v5230;

    // 0x180de70ad: mov r13, qword ptr [rbp - 0x90]
    r13 = v2796;

    // 0x180de70c4: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4241;

    // 0x180de70cc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4345;

    // 0x180de70d0: imul rdx, rbx
    rdx = v5294;

    // 0x180de70d4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2853;

    // 0x180de70de: mov r10, qword ptr [rbp - 8]
    r10 = v2792;

    // 0x180de70e8: mov r8, qword ptr [rbp - 0x80]
    r8 = v4457;

    // 0x180de70f0: add rax, rcx
    rax = v5330;

    // 0x180de712d: mov rdx, rdi
    rdx = v5292;

    // 0x180de7130: imul rcx, rbx
    rcx = v5397;

    // 0x180de7144: add r11, rax
    r11 = v5429;

    // 0x180de7161: mov rcx, rdx
    rcx = v5399;

    // 0x180de716a: imul rcx, rbx
    rcx = v5470;

    // 0x180de717b: add rdi, rax
    rdi = v5510;

    // 0x180de718c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2980;

    // 0x180de7193: xor rdx, rax
    rdx = t44;

    // 0x180de7196: imul rdx, rax
    rdx = t45;

    // 0x180de719a: mov rsi, rdx
    rsi = v5548;

    // 0x180de719d: shr rsi, 0x3c
    rsi = t46;

    // 0x180de71a1: mov rdi, rdx
    rdi = v5548;

    // 0x180de71aa: shr rdi, cl
    rdi = t47;

    // 0x180de71ad: mov ecx, esi
    rcx = t48;

    // 0x180de71af: shr rdi, cl
    rdi = t49;

    // 0x180de71c0: xor rdi, rdx
    rdi = t50;

    // 0x180de71c3: imul rdi, rax
    rdi = t51;

    // 0x180de71c7: xor rdi, qword ptr [rbp - 0x18]
    rdi = t52;

    // 0x180de71cb: mov r8, rdi
    r8 = v5597;

    // 0x180de71dc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4050;

    // 0x180de71e0: xor rcx, rdx
    rcx = v5617;

    // 0x180de71e7: mov rax, rcx
    rax = v5628;

    // 0x180de71ee: mov rsi, rcx
    rsi = v5628;

    // 0x180de71f1: mov r11, rcx
    r11 = v5628;

    // 0x180de7202: mov rax, qword ptr [rbp - 0x20]
    rax = v2838;

    // 0x180de7208: mov r10, rcx
    r10 = v5667;

    // 0x180de720f: mov rdi, rbx
    rdi = v5296;

    // 0x180de7234: add rax, r8
    rax = t53;

    // 0x180de7237: imul rax, qword ptr [rbp - 0xc0]
    rax = t54;

    // 0x180de7249: sub rcx, rax
    rcx = t55;

    // 0x180de724c: imul rcx, r10
    rcx = v5752;

    // 0x180de7250: add rcx, rax
    rcx = t56;

    // 0x180de7253: mov rax, rsi
    rax = v5718;

    // 0x180de7256: sub rax, rcx
    rax = t57;

    // 0x180de7263: add rsi, rax
    rsi = t58;

    // 0x180de7266: imul rsi, rdi
    rsi = v5784;

    // 0x180de726a: add rsi, rcx
    rsi = t59;

    // 0x180de7277: mov rbx, r9
    rbx = v5181;

    // 0x180de727a: xor r9, rdi
    r9 = v5804;

    // 0x180de7281: mov rdx, r9
    rdx = v5815;

    // 0x180de728f: mov r8, r9
    r8 = v5815;

    // 0x180de72a9: mov r11, rbx
    r11 = v5806;

    // 0x180de72ac: xor r11, r10
    r11 = v5872;

    // 0x180de72b3: mov rdx, r11
    rdx = v5883;

    // 0x180de72ba: mov r9, r11
    r9 = v5883;

    // 0x180de72df: mov r10, rbx
    r10 = v5806;

    // 0x180de72e2: mov r15, rbx
    r15 = v5806;

    // 0x180de72e5: xor r10, rdi
    r10 = v5938;

    // 0x180de72ec: mov rdx, r10
    rdx = v5951;

    // 0x180de72f3: mov r11, r10
    r11 = v5951;

    // 0x180de732e: mov rdi, r13
    rdi = v5273;

    // 0x180de7350: mov r10, qword ptr [rbp - 0x78]
    r10 = v4399;

    // 0x180de735a: mov r12, r13
    r12 = v5273;

    // 0x180de7367: sub rdi, rsi
    rdi = t60;

    // 0x180de7372: mov r11, rdi
    r11 = v6097;

    // 0x180de7379: mov r14, r11
    r14 = v6120;

    // 0x180de7393: mov r11, r15
    r11 = v5942;

    // 0x180de7396: mov r10, r15
    r10 = v5942;

    // 0x180de7399: xor r11, r9
    r11 = v6153;

    // 0x180de73a0: mov rdx, r11
    rdx = v6166;

    // 0x180de73a7: mov r15, r11
    r15 = v6166;

    // 0x180de73e9: mov r11, r10
    r11 = v6157;

    // 0x180de73ec: xor r11, r9
    r11 = v6251;

    // 0x180de73f3: mov rdx, r11
    rdx = v6262;

    // 0x180de73fa: mov r10, r11
    r10 = v6262;

    // 0x180de7415: mov r11, r10
    r11 = v6306;

    // 0x180de7418: sub r11, rsi
    r11 = t61;

    // 0x180de741b: sub r11, r14
    r11 = v6326;

    // 0x180de7428: mov r10, qword ptr [rbp - 0x28]
    r10 = v4563;

    // 0x180de742c: mov r15, r10
    r15 = v6344;

    // 0x180de742f: xor r15, rbx
    r15 = v6342;

    // 0x180de7436: mov rdx, r15
    rdx = v6355;

    // 0x180de7440: mov r14, r12
    r14 = v6093;

    // 0x180de7447: mov r9, r15
    r9 = v6355;

    // 0x180de745e: add r8, r11
    r8 = t62;

    // 0x180de7472: mov rbx, r10
    rbx = v6344;

    // 0x180de7475: xor rbx, r11
    rbx = v6427;

    // 0x180de747c: mov rdx, rbx
    rdx = v6438;

    // 0x180de7483: mov r15, rbx
    r15 = v6438;

    // 0x180de74b1: mov r15, r10
    r15 = v6344;

    // 0x180de74b4: xor r15, rbx
    r15 = v6498;

    // 0x180de74bb: mov rdx, r15
    rdx = v6509;

    // 0x180de74c2: mov r12, r15
    r12 = v6509;

    // 0x180de74ed: mov r13, qword ptr [rbp - 0x48]
    r13 = v4505;

    // 0x180de74f4: sub rdi, qword ptr [rbp - 0x18]
    rdi = v6097;

    // 0x180de74f8: sub rdi, r8
    rdi = v6584;

    // 0x180de7516: mov r15, r10
    r15 = v6344;

    // 0x180de7519: xor r15, r11
    r15 = v6626;

    // 0x180de7520: mov rdx, r15
    rdx = v6637;

    // 0x180de7527: mov r12, r15
    r12 = v6637;

    // 0x180de755a: mov r11, qword ptr [rbp - 0x30]
    r11 = v5518;

    // 0x180de7565: mov r15, rdx
    r15 = v6718;

    // 0x180de7572: xor r10, r11
    r10 = v6722;

    // 0x180de7579: mov rdx, r10
    rdx = v6731;

    // 0x180de7580: mov r13, r10
    r13 = v6731;

    // 0x180de759d: mov rax, r13
    rax = v6784;

    // 0x180de75a0: sub rax, rsi
    rax = t63;

    // 0x180de75a3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6120;

    // 0x180de75a7: sub rax, rdx
    rax = v6793;

    // 0x180de75aa: sub rax, r8
    rax = v6803;

    // 0x180de75ad: sub rax, rdi
    rax = v6811;

    // 0x180de75ba: add rcx, rax
    rcx = t64;

    // 0x180de75bd: add rsi, qword ptr [rbp - 0xb8]
    rsi = t65;

    // 0x180de75c4: add rsi, rdx
    rsi = v6837;

    // 0x180de75c7: add rsi, r8
    rsi = v6845;

    // 0x180de75ca: add rsi, rdi
    rsi = v6853;

    // 0x180de75d7: add rax, rsi
    rax = t66;

    // 0x180de75de: mov rdi, r15
    rdi = v6766;

    // 0x180de75e1: add rax, rcx
    rax = v6871;

    // 0x180de75e8: mov rax, qword ptr [rbp - 0x90]
    rax = v2796;

    // 0x180de75f4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6105;

    // 0x180de75fc: mov r8, qword ptr [rbp - 0x40]
    r8 = v6233;

    // 0x180de7600: or r8, qword ptr [rbp - 0x20]
    r8 = v6600;

    // 0x180de7604: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3317;

    // 0x180de760b: mov rax, r14
    rax = v6935;

    // 0x180de760e: sub rax, r12
    rax = t67;

    // 0x180de7619: mov r9, r8
    r9 = v6928;

    // 0x180de761c: or r8, r15
    r8 = v6949;

    // 0x180de761f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5689;

    // 0x180de7623: or r8, rdx
    r8 = v6965;

    // 0x180de762a: or r8, rdi
    r8 = v6967;

    // 0x180de762d: imul rax, r8
    rax = v6939;

    // 0x180de7631: add rax, r12
    rax = t68;

    // 0x180de7638: mov rax, qword ptr [rbp - 0x98]
    rax = v3304;

    // 0x180de763f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3343;

    // 0x180de7646: sub rax, rcx
    rax = t69;

    // 0x180de7649: or r9, rsi
    r9 = v6915;

    // 0x180de764c: or r9, rdx
    r9 = v6965;

    // 0x180de764f: mov rdx, r9
    rdx = v7034;

    // 0x180de765a: or rdx, rdi
    rdx = v7043;

    // 0x180de7661: imul rax, rdx
    rax = v7019;

    // 0x180de7665: add rax, rcx
    rax = t70;

    // 0x180de7675: mov esi, r14d
    rsi = t71;

    // 0x180de7678: and esi, r12d
    rsi = t72;

    // 0x180de767b: mov ecx, r14d
    rcx = t73;

    // 0x180de767e: and ecx, 0x772cde5
    rcx = t74;

    // 0x180de7684: add ecx, ecx
    rcx = t75;

    // 0x180de7686: lea eax, [r14 + 0xf72cde5]
    rax = t76;

    // 0x180de768d: and eax, r12d
    rax = t77;

    // 0x180de7690: neg ecx
    rcx = t78;

    // 0x180de7692: lea edi, [r14 + rcx]
    rdi = t79;

    // 0x180de7696: add edi, 0xf72cde5
    rdi = t80;

    // 0x180de769c: and edi, r12d
    rdi = t81;

    // 0x180de769f: mov r10, r14
    r10 = v6935;

    // 0x180de76a2: shr r10, 0x1c
    r10 = t82;

    // 0x180de76a6: mov r11d, r10d
    r11 = t83;

    // 0x180de76a9: and r11d, r12d
    r11 = t84;

    // 0x180de76ac: mov rcx, r14
    rcx = v6935;

    // 0x180de76af: shr rcx, 0x1b
    rcx = t85;

    // 0x180de76b3: and ecx, 0x430af87
    rcx = t86;

    // 0x180de76bd: seta dl
    rdx = t87;

    // 0x180de76c2: adc r10d, 0x21857c3
    r10 = t88;

    // 0x180de76c9: mov eax, r10d
    rax = t88;

    // 0x180de76cc: sub eax, ecx
    rax = t89;

    // 0x180de76ce: sub eax, edx
    rax = t90;

    // 0x180de76d0: mov ebx, eax
    rbx = t90;

    // 0x180de76d2: shl rax, 0x1c
    rax = t91;

    // 0x180de76d6: or rdi, rax
    rdi = t92;

    // 0x180de76d9: and ebx, r12d
    rbx = t93;

    // 0x180de76dc: mov rax, r14
    rax = v6935;

    // 0x180de76df: shr rax, 0x38
    rax = t94;

    // 0x180de76e3: mov rsi, r14
    rsi = v6935;

    // 0x180de76e6: shr rsi, 0x37
    rsi = t95;

    // 0x180de76ea: and sil, 0x42
    rsi = t96;

    // 0x180de76ee: and r10d, r12d
    r10 = t97;

    // 0x180de76f4: seta bl
    rbx = t98;

    // 0x180de76f7: add ecx, edx
    rcx = t99;

    // 0x180de76f9: neg ecx
    rcx = t100;

    // 0x180de7701: sete cl
    rcx = t101;

    // 0x180de7704: and dl, cl
    rdx = t102;

    // 0x180de7706: or dl, bl
    rdx = t103;

    // 0x180de7708: or dl, sil
    rdx = t104;

    // 0x180de770e: adc al, 0
    rax = t105;

    // 0x180de7710: sub al, dl
    rax = t106;

    // 0x180de7712: add al, 0x21
    rax = t107;

    // 0x180de7714: movzx eax, al
    rax = t108;

    // 0x180de7717: shl rax, 0x38
    rax = t109;

    // 0x180de7725: and rdi, rcx
    rdi = t110;

    // 0x180de7728: or rdi, rax
    rdi = t111;

    // 0x180de7735: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2796;

    // 0x180de773f: sub rax, rdi
    rax = t112;

    // 0x180de774c: add rcx, rax
    rcx = t113;

    // 0x180de774f: mov rdx, qword ptr [rbp - 8]
    rdx = v5667;

    // 0x180de7753: imul rcx, rdx
    rcx = v7461;

    // 0x180de7757: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3330;

    // 0x180de775e: mov r10, rbx
    r10 = v7475;

    // 0x180de7761: sub r10, rdi
    r10 = t114;

    // 0x180de7764: lea rax, [rcx + rdi]
    rax = t115;

    // 0x180de7768: sub r10, rcx
    r10 = t116;

    // 0x180de776b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6883;

    // 0x180de776f: or r9, rdi
    r9 = v7034;

    // 0x180de7772: imul r10, r9
    r10 = v7489;

    // 0x180de7776: add r10, rax
    r10 = t117;

    // 0x180de7779: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6044;

    // 0x180de777d: add rcx, qword ptr [rbp - 0xa8]
    rcx = t118;

    // 0x180de7784: mov rax, qword ptr [rbp - 0x68]
    rax = v6063;

    // 0x180de7788: imul rax, rdx
    rax = v7528;

    // 0x180de778c: sub rcx, rax
    rcx = t119;

    // 0x180de778f: imul rcx, r9
    rcx = v7534;

    // 0x180de77a4: add r11, rcx
    r11 = t120;

    // 0x180de77b4: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2980;

    // 0x180de77bb: mov rdx, r9
    rdx = v7581;

    // 0x180de77be: sub rdx, rcx
    rdx = t121;

    // 0x180de77cb: add rsi, rdx
    rsi = t122;

    // 0x180de77ce: imul rsi, r8
    rsi = v7595;

    // 0x180de77df: add rdx, rsi
    rdx = t123;

    // 0x180de77e2: mov rax, qword ptr [rbp - 0xa0]
    rax = v3373;

    // 0x180de77e9: sub rax, r14
    rax = t124;

    // 0x180de77ec: imul rax, qword ptr [rbp - 0x30]
    rax = v7627;

    // 0x180de77f1: add rax, r14
    rax = t125;

    // 0x180de7805: mov rax, qword ptr [rbp - 0xe8]
    rax = v3386;

    // 0x180de780c: imul r8, rax
    r8 = t126;

    // 0x180de7814: add r8, rax
    r8 = v7660;

    // 0x180de7817: mov rax, rbx
    rax = v7475;

    // 0x180de781a: mov rsi, rbx
    rsi = v7475;

    // 0x180de781d: shr rsi, 0x1c
    rsi = t127;

    // 0x180de7821: mov edi, r9d
    rdi = t128;

    // 0x180de7824: mov r14, r9
    r14 = v7581;

    // 0x180de7827: shl edi, 0x17
    rdi = t129;

    // 0x180de782a: mov ecx, edi
    rcx = t129;

    // 0x180de782c: lea r9d, [rdi + rsi]
    r9 = t130;

    // 0x180de7830: and edi, esi
    rdi = t131;

    // 0x180de7832: mov ebx, r9d
    rbx = t130;

    // 0x180de7835: sub r9d, edi
    r9 = t132;

    // 0x180de7838: and ebx, r12d
    rbx = t133;

    // 0x180de783b: and r12d, r9d
    r12 = t134;

    // 0x180de783e: shl r9, 0x1c
    r9 = t135;

    // 0x180de7842: mov esi, eax
    rsi = t136;

    // 0x180de7844: and esi, 0xfffffff
    rsi = t137;

    // 0x180de784a: or rsi, r9
    rsi = t138;

    // 0x180de784d: and ecx, 0xf800000
    rcx = t139;

    // 0x180de7853: shr rax, 0x38
    rax = t140;

    // 0x180de7857: shr r14d, 5
    r14 = t141;

    // 0x180de785b: mov edi, r14d
    rdi = t141;

    // 0x180de785e: and dil, al
    rdi = t142;

    // 0x180de7863: adc r14b, al
    r14 = t143;

    // 0x180de7869: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x180de7870: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6885;

    // 0x180de7878: mov rax, qword ptr [rbp - 0x98]
    rax = v7083;

    // 0x180de7884: mov rax, qword ptr [rbp - 0x18]
    rax = v6996;

    // 0x180de78a2: mov rax, qword ptr [rbp - 0xa0]
    rax = v7639;

    // 0x180de78b1: sbb r14b, dil
    r14 = t144;

    // 0x180de78c6: and rsi, rax
    rsi = t145;

    // 0x180de78c9: movzx eax, r14b
    rax = t146;

    // 0x180de78cd: shl rax, 0x38
    rax = t147;

    // 0x180de78d1: or rsi, rax
    rsi = t148;

    // 0x180de78de: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3399;

    // 0x180de78e5: imul rax, rcx
    rax = t149;

    // 0x180de78e9: sub rcx, rsi
    rcx = t150;

    // 0x180de78ec: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7964;

    // 0x180de78f1: sub rax, rsi
    rax = t151;

    // 0x180de78f4: sub rax, rcx
    rax = t152;

    // 0x180de78f7: mov r11, qword ptr [rbp - 0x28]
    r11 = v6883;

    // 0x180de78ff: add rax, rcx
    rax = v7972;

    // 0x180de7902: add rax, rsi
    rax = t153;

    // 0x180de790d: mov rax, qword ptr [rbp - 0x58]
    rax = v3412;

    // 0x180de7911: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4819;

    // 0x180de791b: mov r8, qword ptr [rbp - 0x40]
    r8 = v6233;

    // 0x180de791f: or r15, r8
    r15 = v8037;

    // 0x180de7922: mov r14, qword ptr [rbp - 0x10]
    r14 = v5689;

    // 0x180de7926: or r15, r14
    r15 = v8046;

    // 0x180de7929: imul r15, rax
    r15 = v8029;

    // 0x180de793a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5194;

    // 0x180de7953: sub rax, r15
    rax = v8071;

    // 0x180de7956: mov r10, qword ptr [rbp - 0x20]
    r10 = v6600;

    // 0x180de795e: sub rcx, r15
    rcx = v8077;

    // 0x180de7961: add r15, rax
    r15 = v8091;

    // 0x180de7964: sub rcx, rax
    rcx = v8095;

    // 0x180de796b: add rcx, r15
    rcx = v8103;

    // 0x180de7976: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3241;

    // 0x180de797d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5597;

    // 0x180de7981: lea rcx, [rsi + rdx]
    rcx = t154;

    // 0x180de798f: sub rax, rcx
    rax = t155;

    // 0x180de7992: mov r15, qword ptr [rbp - 0x38]
    r15 = v6105;

    // 0x180de7996: or r14, r15
    r14 = v8046;

    // 0x180de7999: imul rax, r14
    rax = v8150;

    // 0x180de799d: add rdx, rax
    rdx = t156;

    // 0x180de79a0: mov r9, qword ptr [rbp - 0x78]
    r9 = v6306;

    // 0x180de79a4: sub r9, rdx
    r9 = t157;

    // 0x180de79a7: mov rdi, rdx
    rdi = v8171;

    // 0x180de79b4: add rdx, r9
    rdx = t158;

    // 0x180de79b7: add rax, rcx
    rax = t159;

    // 0x180de79be: add rax, rdx
    rax = v8201;

    // 0x180de79c1: add rdx, rdi
    rdx = v8189;

    // 0x180de79c4: sub r13, rdx
    r13 = t160;

    // 0x180de79d1: sub rcx, rax
    rcx = t161;

    // 0x180de79d8: sub r13, rcx
    r13 = v8229;

    // 0x180de79e5: add rdx, r13
    rdx = t162;

    // 0x180de79e8: add rcx, rax
    rcx = v8213;

    // 0x180de79f5: add rax, rcx
    rax = t163;

    // 0x180de79fc: add rax, rdx
    rax = v8279;

    // 0x180de7a11: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5718;

    // 0x180de7a1f: add rax, rcx
    rax = v8312;

    // 0x180de7a43: add rdx, rcx
    rdx = v8354;

    // 0x180de7a58: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t164;

    // 0x180de7a6a: add rax, rcx
    rax = t165;

    // 0x180de7a6d: imul rax, qword ptr [rbp - 8]
    rax = v8393;

    // 0x180de7a72: sub rcx, rax
    rcx = t166;

    // 0x180de7a7f: lea rsi, [rcx + rdx]
    rsi = t167;

    // 0x180de7a83: imul rsi, r14
    rsi = v8415;

    // 0x180de7a87: sub rcx, rsi
    rcx = t168;

    // 0x180de7a94: add rdi, rcx
    rdi = t169;

    // 0x180de7a9b: sub rcx, rdi
    rcx = v8421;

    // 0x180de7a9e: add rdx, rcx
    rdx = t170;

    // 0x180de7aa5: sub rcx, rdx
    rcx = v8443;

    // 0x180de7ab2: add r8, rcx
    r8 = t171;

    // 0x180de7ab9: add rax, qword ptr [rbp - 0x100]
    rax = t172;

    // 0x180de7ac0: add rax, rsi
    rax = t173;

    // 0x180de7ac3: add rax, rdi
    rax = v8493;

    // 0x180de7ac6: add rax, rdx
    rax = v8501;

    // 0x180de7ac9: add rax, r8
    rax = v8509;

    // 0x180de7ad6: add rcx, rax
    rcx = t174;

    // 0x180de7ad9: add rcx, rbx
    rcx = t175;

    // 0x180de7ae3: pop rbp
    rbp = v2057;

    // 0x180c21939: mov rbp, rsp
    rbp = v8556;

    // 0x180c21943: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v8366;

    // 0x180c2196a: mov rsi, rcx
    rsi = v8606;

    // 0x180c21983: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180c2198b: mov r9, r12
    r9 = v7823;

    // 0x180c219ab: mov r12, rsi
    r12 = v8608;

    // 0x180c219d6: imul rcx, rsi
    rcx = v8724;

    // 0x180c21a04: mov rax, qword ptr [r9 + 0x120]
    rax = v7670;

    // 0x180c21a0b: mov r13, r9
    r13 = v8642;

    // 0x180c21a1f: mov r11, rdx
    r11 = v8823;

    // 0x180c21a30: imul rdx, rax
    rdx = t176;

    // 0x180c21a3e: mov rsi, rdx
    rsi = v8840;

    // 0x180c21a41: mov r8, rdx
    r8 = v8840;

    // 0x180c21a44: xor rsi, rax
    rsi = t177;

    // 0x180c21a47: imul rsi, rax
    rsi = t178;

    // 0x180c21a4b: mov rdx, rsi
    rdx = v8857;

    // 0x180c21a4e: shr rdx, 0x3c
    rdx = t179;

    // 0x180c21a52: mov r9, rsi
    r9 = v8857;

    // 0x180c21a58: shr r9, cl
    r9 = t180;

    // 0x180c21a5b: mov ecx, edx
    rcx = t181;

    // 0x180c21a5d: shr r9, cl
    r9 = t182;

    // 0x180c21a60: xor r9, rsi
    r9 = t183;

    // 0x180c21a63: imul r9, rax
    r9 = t184;

    // 0x180c21a67: mov r10, r9
    r10 = v8898;

    // 0x180c21a74: mov rsi, r8
    rsi = v8848;

    // 0x180c21a77: mov r9, r8
    r9 = v8848;

    // 0x180c21a7a: xor rsi, rax
    rsi = t185;

    // 0x180c21a7d: imul rsi, rax
    rsi = t186;

    // 0x180c21a81: mov rdx, rsi
    rdx = v8917;

    // 0x180c21a84: shr rdx, 0x3c
    rdx = t187;

    // 0x180c21a88: mov r8, rsi
    r8 = v8917;

    // 0x180c21a8e: shr r8, cl
    r8 = t188;

    // 0x180c21a91: mov ecx, edx
    rcx = t189;

    // 0x180c21a93: shr r8, cl
    r8 = t190;

    // 0x180c21a96: xor r8, rsi
    r8 = t191;

    // 0x180c21a99: imul r8, rax
    r8 = t192;

    // 0x180c21a9d: xor r8, r10
    r8 = t193;

    // 0x180c21aaa: xor rax, r8
    rax = t194;

    // 0x180c21abb: mov rsi, r9
    rsi = v8908;

    // 0x180c21ac5: xor rsi, rax
    rsi = t195;

    // 0x180c21ac8: imul rsi, rax
    rsi = t196;

    // 0x180c21acc: mov rdx, rsi
    rdx = v9011;

    // 0x180c21acf: shr rdx, 0x3c
    rdx = t197;

    // 0x180c21ad3: mov r8, rsi
    r8 = v9011;

    // 0x180c21add: shr r8, cl
    r8 = t198;

    // 0x180c21ae0: mov ecx, edx
    rcx = t199;

    // 0x180c21ae2: shr r8, cl
    r8 = t200;

    // 0x180c21ae5: xor r8, rsi
    r8 = t201;

    // 0x180c21ae8: imul r8, rax
    r8 = t202;

    // 0x180c21aec: xor r8, r10
    r8 = t203;

    // 0x180c21b00: xor rax, r8
    rax = t204;

    // 0x180c21b11: mov rsi, r9
    rsi = v8908;

    // 0x180c21b14: xor rsi, rax
    rsi = t205;

    // 0x180c21b17: imul rsi, rax
    rsi = t206;

    // 0x180c21b1b: mov rdx, rsi
    rdx = v9112;

    // 0x180c21b1e: shr rdx, 0x3c
    rdx = t207;

    // 0x180c21b22: mov r15, rsi
    r15 = v9112;

    // 0x180c21b28: shr r15, cl
    r15 = t208;

    // 0x180c21b2b: mov ecx, edx
    rcx = t209;

    // 0x180c21b2d: shr r15, cl
    r15 = t210;

    // 0x180c21b30: xor r15, rsi
    r15 = t211;

    // 0x180c21b33: imul r15, rax
    r15 = t212;

    // 0x180c21b40: xor r15, r10
    r15 = t213;

    // 0x180c21b4f: xor r11, r15
    r11 = t214;

    // 0x180c21b52: sete al
    rax = t215;

    // 0x180c21b59: mov rcx, qword ptr [r13 + 8]
    rcx = v7838;

    // 0x180c21b67: mov r15, rcx
    r15 = v9213;

    // 0x180c21b6a: mov rbx, rcx
    rbx = v9213;

    // 0x180c21b6d: xor r15, r8
    r15 = t216;

    // 0x180c21b70: imul r15, r8
    r15 = t217;

    // 0x180c21b74: mov rsi, r15
    rsi = v9228;

    // 0x180c21b77: shr rsi, 0x3c
    rsi = t218;

    // 0x180c21b81: mov rdx, r15
    rdx = v9228;

    // 0x180c21b86: shr rdx, cl
    rdx = t219;

    // 0x180c21b89: mov ecx, esi
    rcx = t220;

    // 0x180c21b8b: shr rdx, cl
    rdx = t221;

    // 0x180c21b98: mov rsi, rbx
    rsi = v9219;

    // 0x180c21b9b: xor rsi, r14
    rsi = t222;

    // 0x180c21b9e: imul rsi, r14
    rsi = t223;

    // 0x180c21ba2: mov r9, rsi
    r9 = v9290;

    // 0x180c21ba5: shr r9, 0x3c
    r9 = t224;

    // 0x180c21ba9: mov r13, rsi
    r13 = v9290;

    // 0x180c21bae: shr r13, cl
    r13 = t225;

    // 0x180c21bb1: mov ecx, r9d
    rcx = t226;

    // 0x180c21bb4: shr r13, cl
    r13 = t227;

    // 0x180c21bb7: xor rdx, r15
    rdx = t228;

    // 0x180c21bba: imul rdx, r8
    rdx = t229;

    // 0x180c21bbe: xor r13, rsi
    r13 = t230;

    // 0x180c21bc1: imul r13, r14
    r13 = t231;

    // 0x180c21bc5: xor r13, rdx
    r13 = t232;

    // 0x180c21bc8: mov r15, rdx
    r15 = v9331;

    // 0x180c21bd5: mov rdx, rbx
    rdx = v9219;

    // 0x180c21bd8: mov r9, rbx
    r9 = v9219;

    // 0x180c21bdb: xor r9, r8
    r9 = t233;

    // 0x180c21bde: imul r9, r8
    r9 = t234;

    // 0x180c21be2: mov rsi, r9
    rsi = v9368;

    // 0x180c21be5: shr rsi, 0x3c
    rsi = t235;

    // 0x180c21be9: mov r14, r9
    r14 = v9368;

    // 0x180c21bf3: shr r14, cl
    r14 = t236;

    // 0x180c21bf6: mov ecx, esi
    rcx = t237;

    // 0x180c21bf8: shr r14, cl
    r14 = t238;

    // 0x180c21c05: xor rcx, r13
    rcx = t239;

    // 0x180c21c08: xor r14, r9
    r14 = t240;

    // 0x180c21c0b: imul r14, r8
    r14 = t241;

    // 0x180c21c0f: xor r14, r15
    r14 = t242;

    // 0x180c21c12: mov r8, r15
    r8 = v9353;

    // 0x180c21c26: xor rsi, r14
    rsi = t243;

    // 0x180c21c3d: mov rdi, r12
    rdi = v8678;

    // 0x180c21c4a: or rsi, rcx
    rsi = t244;

    // 0x180c21c4d: sete r15b
    r15 = t245;

    // 0x180c21c5b: mov r14, rdx
    r14 = v9357;

    // 0x180c21c5e: mov r12, rdx
    r12 = v9357;

    // 0x180c21c68: xor r14, r9
    r14 = t246;

    // 0x180c21c6b: imul r14, r9
    r14 = t247;

    // 0x180c21c6f: mov rsi, r14
    rsi = v9536;

    // 0x180c21c72: shr rsi, 0x3c
    rsi = t248;

    // 0x180c21c76: mov r13, r14
    r13 = v9536;

    // 0x180c21c7b: shr r13, cl
    r13 = t249;

    // 0x180c21c7e: mov ecx, esi
    rcx = t250;

    // 0x180c21c80: shr r13, cl
    r13 = t251;

    // 0x180c21c83: xor r13, r14
    r13 = t252;

    // 0x180c21c86: imul r13, r9
    r13 = t253;

    // 0x180c21c8a: and r15b, dil
    r15 = t254;

    // 0x180c21c8d: xor r13, r8
    r13 = t255;

    // 0x180c21ca2: sete dl
    rdx = t256;

    // 0x180c21ca5: movzx ecx, r15b
    rcx = t257;

    // 0x180c21ca9: and edx, ecx
    rdx = t258;

    // 0x180c21cb2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9083;

    // 0x180c21cb6: or rsi, qword ptr [rbp - 0x28]
    rsi = t259;

    // 0x180c21cbe: mov r8, qword ptr [rbp - 0xf0]
    r8 = v8642;

    // 0x180c21cc5: mov r14, qword ptr [r8 + 0x178]
    r14 = v2057;

    // 0x180c21cd6: imul rdi, r14
    rdi = t260;

    // 0x180c21cde: mov rcx, qword ptr [r8 + 0x38]
    rcx = v7851;

    // 0x180c21ce2: add rcx, rdi
    rcx = t261;

    // 0x180c21cfd: mov rcx, rdx
    rcx = v9614;

    // 0x180c21d00: or rcx, rax
    rcx = t262;

    // 0x180c21d0a: or r11, rsi
    r11 = t263;

    // 0x180c21d0d: setne al
    rax = t264;

    // 0x180c21d10: or al, bl
    rax = t264;

    // 0x180c21d12: and al, r10b
    rax = t265;

    // 0x180c21d15: movzx edx, al
    rdx = t266;

    // 0x180c21d18: or rdx, rcx
    rdx = t267;

    // 0x180c21d2c: imul rax, rdx
    rax = t268;

    // 0x180c21d3a: add rcx, rax
    rcx = t269;

    // 0x180c21d3d: imul rcx, qword ptr [r8 + 0xb8]
    rcx = t270;

    // 0x180c21d56: imul rax, qword ptr [rbp - 0x60]
    rax = v9816;

    // 0x180c21d66: mov rax, qword ptr [r8]
    rax = v7825;

    // 0x180c21d70: mov rax, qword ptr [r8 + 0x78]
    rax = v7510;

    // 0x180c21d7b: mov rax, qword ptr [r8 + 0x80]
    rax = v7564;

    // 0x180c21d89: mov rax, qword ptr [r8 + 0xa0]
    rax = v2055;

    // 0x180c21d94: mov rax, qword ptr [r8 + 0xc8]
    rax = v7617;

    // 0x180c21da2: mov rax, qword ptr [r8 + 0xf0]
    rax = v2247;

    // 0x180c21db0: mov rax, qword ptr [r8 + 0xf8]
    rax = v7897;

    // 0x180c21dbe: mov rax, qword ptr [r8 + 0x138]
    rax = v8006;

    // 0x180c21dc9: mov rax, qword ptr [r8 + 0x170]
    rax = v8123;

    // 0x180c21dd4: mov rax, qword ptr [r8 + 0x198]
    rax = v8291;

    // 0x180c21def: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8744;

    // 0x180c21dfd: sub r12, rdx
    r12 = t271;

    // 0x180c21e00: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8627;

    // 0x180c21e04: imul r12, rdi
    r12 = v9986;

    // 0x180c21e12: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8578;

    // 0x180c21e2a: mov r15, qword ptr [rbp - 0x118]
    r15 = v8640;

    // 0x180c21e31: mov rsi, r15
    rsi = v10025;

    // 0x180c21e4b: imul r11, qword ptr [rbp - 0x18]
    r11 = v10047;

    // 0x180c21e61: mov r8, rax
    r8 = v10055;

    // 0x180c21e7b: or r8, rsi
    r8 = v10082;

    // 0x180c21e80: mov rsi, rax
    rsi = v10055;

    // 0x180c21ea5: add r8, rcx
    r8 = v10189;

    // 0x180c21ea8: imul r8, rdi
    r8 = v10197;

    // 0x180c21eba: mov r10, rax
    r10 = v10055;

    // 0x180c21ed4: or r10, rsi
    r10 = v10222;

    // 0x180c21efb: add r10, rax
    r10 = v10327;

    // 0x180c21f01: imul r10, qword ptr [rbp - 0x110]
    r10 = v10343;

    // 0x180c21f16: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8695;

    // 0x180c21f2a: imul rax, qword ptr [rbp - 0xc0]
    rax = v10376;

    // 0x180c21f49: mov rdx, r14
    rdx = v9654;

    // 0x180c21f4c: xor r14, rax
    r14 = t272;

    // 0x180c21f4f: imul r14, rax
    r14 = t273;

    // 0x180c21f53: mov rsi, r14
    rsi = v10426;

    // 0x180c21f56: shr rsi, 0x3c
    rsi = t274;

    // 0x180c21f60: mov r9, r14
    r9 = v10426;

    // 0x180c21f65: shr r9, cl
    r9 = t275;

    // 0x180c21f68: mov ecx, esi
    rcx = t276;

    // 0x180c21f6a: shr r9, cl
    r9 = t277;

    // 0x180c21f6d: xor r9, r14
    r9 = t278;

    // 0x180c21f70: imul r9, rax
    r9 = t279;

    // 0x180c21f7e: mov r15, rdx
    r15 = v10417;

    // 0x180c21f81: xor r15, r14
    r15 = t280;

    // 0x180c21f84: imul r15, r14
    r15 = t281;

    // 0x180c21f88: mov rsi, r15
    rsi = v10497;

    // 0x180c21f8b: shr rsi, 0x3c
    rsi = t282;

    // 0x180c21f8f: mov rax, r15
    rax = v10497;

    // 0x180c21f94: shr rax, cl
    rax = t283;

    // 0x180c21f97: mov ecx, esi
    rcx = t284;

    // 0x180c21f99: shr rax, cl
    rax = t285;

    // 0x180c21f9c: xor rax, r15
    rax = t286;

    // 0x180c21f9f: imul rax, r14
    rax = t287;

    // 0x180c21fa3: xor r9, rax
    r9 = t288;

    // 0x180c21fb0: add r12, r9
    r12 = t289;

    // 0x180c21fbd: mov r14, rdx
    r14 = v10417;

    // 0x180c21fc0: xor r14, r9
    r14 = t290;

    // 0x180c21fc3: imul r14, r9
    r14 = t291;

    // 0x180c21fc7: mov rsi, r14
    rsi = v10570;

    // 0x180c21fca: shr rsi, 0x3c
    rsi = t292;

    // 0x180c21fce: mov r15, r14
    r15 = v10570;

    // 0x180c21fd3: shr r15, cl
    r15 = t293;

    // 0x180c21fd6: mov ecx, esi
    rcx = t294;

    // 0x180c21fd8: shr r15, cl
    r15 = t295;

    // 0x180c21fdb: xor r15, r14
    r15 = t296;

    // 0x180c21fde: imul r15, r9
    r15 = t297;

    // 0x180c21fe2: xor r15, rax
    r15 = t298;

    // 0x180c21fef: xor r9, r15
    r9 = t299;

    // 0x180c21ffc: mov r15, rdx
    r15 = v10417;

    // 0x180c22006: xor r15, r14
    r15 = t300;

    // 0x180c22009: imul r15, r14
    r15 = t301;

    // 0x180c2200d: mov rsi, r15
    rsi = v10653;

    // 0x180c22010: shr rsi, 0x3c
    rsi = t302;

    // 0x180c22014: mov r13, r15
    r13 = v10653;

    // 0x180c22019: shr r13, cl
    r13 = t303;

    // 0x180c2201c: mov ecx, esi
    rcx = t304;

    // 0x180c2201e: shr r13, cl
    r13 = t305;

    // 0x180c22021: xor r13, r15
    r13 = t306;

    // 0x180c22024: imul r13, r14
    r13 = t307;

    // 0x180c22028: xor r13, rax
    r13 = t308;

    // 0x180c22035: xor rcx, r13
    rcx = t309;

    // 0x180c2203b: or rcx, r9
    rcx = t310;

    // 0x180c2203e: sete r14b
    r14 = t311;

    // 0x180c2204c: mov r15, rdx
    r15 = v10417;

    // 0x180c2204f: xor r15, r9
    r15 = t312;

    // 0x180c22052: imul r15, r9
    r15 = t313;

    // 0x180c22056: mov rsi, r15
    rsi = v10741;

    // 0x180c22059: shr rsi, 0x3c
    rsi = t314;

    // 0x180c2205d: mov r13, r15
    r13 = v10741;

    // 0x180c22062: shr r13, cl
    r13 = t315;

    // 0x180c22065: mov ecx, esi
    rcx = t316;

    // 0x180c22067: shr r13, cl
    r13 = t317;

    // 0x180c2206a: xor r13, r15
    r13 = t318;

    // 0x180c2206d: imul r13, r9
    r13 = t319;

    // 0x180c22071: xor r13, rax
    r13 = t320;

    // 0x180c22084: sete r9b
    r9 = t321;

    // 0x180c22088: and r9d, r14d
    r9 = t322;

    // 0x180c220a7: mov rsi, rax
    rsi = v10829;

    // 0x180c220aa: xor rsi, rdi
    rsi = v10833;

    // 0x180c220b1: mov r15, rsi
    r15 = v10844;

    // 0x180c220b8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8578;

    // 0x180c220c4: mov r14, rsi
    r14 = v10844;

    // 0x180c220cf: shr r14, cl
    r14 = v10880;

    // 0x180c220d2: imul r9, r12
    r9 = t323;

    // 0x180c220e0: mov r12, rax
    r12 = v10829;

    // 0x180c220e3: xor r12, rdx
    r12 = v10900;

    // 0x180c220ea: mov r13, r12
    r13 = v10911;

    // 0x180c220f1: mov r15, r12
    r15 = v10911;

    // 0x180c22106: xor r15, r12
    r15 = v10911;

    // 0x180c2211a: mov rdi, rax
    rdi = v10829;

    // 0x180c2211d: xor rdi, rdx
    rdi = v10973;

    // 0x180c22124: mov rsi, rdi
    rsi = v10984;

    // 0x180c2212b: mov r12, rdi
    r12 = v10984;

    // 0x180c22166: sub r12, r9
    r12 = t324;

    // 0x180c22169: imul r12, qword ptr [rbp - 0x60]
    r12 = v11055;

    // 0x180c2217e: mov r14, rax
    r14 = v10829;

    // 0x180c22181: xor r14, rdi
    r14 = v11076;

    // 0x180c22188: mov rsi, r14
    rsi = v11087;

    // 0x180c2218f: mov r13, r14
    r13 = v11087;

    // 0x180c221a3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8823;

    // 0x180c221da: xor rax, rdx
    rax = v11179;

    // 0x180c221e1: mov rsi, rax
    rsi = v11188;

    // 0x180c221e8: mov rdi, rax
    rdi = v11188;

    // 0x180c221ff: add r12, r9
    r12 = t325;

    // 0x180c22202: sub rdi, r12
    rdi = t326;

    // 0x180c2220f: add r8, rdi
    r8 = t327;

    // 0x180c2221a: add r8, r12
    r8 = v11239;

    // 0x180c2221d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8578;

    // 0x180c22223: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8627;

    // 0x180c22233: sub r9, r8
    r9 = t328;

    // 0x180c22239: imul r9, rax
    r9 = v11303;

    // 0x180c2223d: mov r12, rax
    r12 = v11311;

    // 0x180c22245: sete al
    rax = t329;

    // 0x180c22248: and al, cl
    rax = t330;

    // 0x180c22254: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8908;

    // 0x180c2225b: xor rdi, rdx
    rdi = t331;

    // 0x180c2225e: imul rdi, rdx
    rdi = t332;

    // 0x180c22262: mov rsi, rdi
    rsi = v11347;

    // 0x180c22265: shr rsi, 0x3c
    rsi = t333;

    // 0x180c22269: mov r10, rdi
    r10 = v11347;

    // 0x180c2226f: shr r10, cl
    r10 = t334;

    // 0x180c22272: mov ecx, esi
    rcx = t335;

    // 0x180c22274: shr r10, cl
    r10 = t336;

    // 0x180c22277: movzx eax, al
    rax = t337;

    // 0x180c2227a: mov r15, qword ptr [rbp - 0x58]
    r15 = v9200;

    // 0x180c2227e: and r15d, eax
    r15 = t338;

    // 0x180c22281: xor r10, rdi
    r10 = t339;

    // 0x180c22284: imul r10, rdx
    r10 = t340;

    // 0x180c22288: xor r10, qword ptr [rbp - 0xa0]
    r10 = t341;

    // 0x180c2228f: sub r10, r8
    r10 = t342;

    // 0x180c22292: sub r10, r9
    r10 = t343;

    // 0x180c2229f: add rsi, r10
    rsi = t344;

    // 0x180c222ac: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9357;

    // 0x180c222b3: xor rcx, rdx
    rcx = t345;

    // 0x180c222b6: imul rcx, rdx
    rcx = t346;

    // 0x180c222ba: mov rax, rcx
    rax = v11450;

    // 0x180c222bd: shr rax, 0x3c
    rax = t347;

    // 0x180c222c1: mov r10, rcx
    r10 = v11450;

    // 0x180c222c4: mov rdi, rcx
    rdi = v11450;

    // 0x180c222c7: mov cl, byte ptr [rbp - 0x70]
    rcx = t348;

    // 0x180c222ca: shr r10, cl
    r10 = t349;

    // 0x180c222cd: mov ecx, eax
    rcx = t350;

    // 0x180c222cf: shr r10, cl
    r10 = t351;

    // 0x180c222d2: xor r10, rdi
    r10 = t352;

    // 0x180c222d5: imul r10, rdx
    r10 = t353;

    // 0x180c222d9: xor r10, qword ptr [rbp - 0x128]
    r10 = t354;

    // 0x180c222e4: imul rsi, r15
    rsi = t355;

    // 0x180c222e8: lea rax, [r9 + rsi]
    rax = t356;

    // 0x180c222ec: add rax, r8
    rax = t357;

    // 0x180c222ef: mov rcx, r10
    rcx = v11497;

    // 0x180c222f2: sub rcx, r8
    rcx = t358;

    // 0x180c222f5: sub rcx, r9
    rcx = t359;

    // 0x180c222f8: sub rcx, rsi
    rcx = t360;

    // 0x180c22305: sub rdx, rax
    rdx = t361;

    // 0x180c22308: imul rdx, qword ptr [rbp - 0xf8]
    rdx = v11557;

    // 0x180c22310: sub rcx, rdx
    rcx = t362;

    // 0x180c2231d: add rsi, rcx
    rsi = t363;

    // 0x180c22320: add rax, qword ptr [rbp - 0x108]
    rax = t364;

    // 0x180c22327: add rax, rdx
    rax = t365;

    // 0x180c22334: add rcx, rax
    rcx = t366;

    // 0x180c22337: imul rsi, qword ptr [rbp - 0x100]
    rsi = t367;

    // 0x180c2233f: add rcx, rsi
    rcx = t368;

    // 0x180c2234f: mov rax, r15
    rax = v11388;

    // 0x180c22352: mov r8, r15
    r8 = v11388;

    // 0x180c22355: or rax, r11
    rax = v11645;

    // 0x180c22358: imul rax, qword ptr [rbp - 0x80]
    rax = t369;

    // 0x180c22367: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t370;

    // 0x180c22373: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9658;

    // 0x180c22377: add rcx, qword ptr [rbp - 0xd0]
    rcx = t371;

    // 0x180c2237e: sub rcx, rax
    rcx = t372;

    // 0x180c22381: add rax, rdx
    rax = t373;

    // 0x180c22384: mov r10, qword ptr [rbp - 0xe0]
    r10 = v9722;

    // 0x180c2238b: imul rcx, r10
    rcx = t374;

    // 0x180c2238f: add rcx, rax
    rcx = t375;

    // 0x180c22396: mov al, byte ptr [rbp - 0x68]
    rax = t376;

    // 0x180c22399: or al, byte ptr [rbp - 0x88]
    rax = t377;

    // 0x180c2239f: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9854;

    // 0x180c223a6: sub rdx, r13
    rdx = v11737;

    // 0x180c223af: or rcx, r14
    rcx = v11172;

    // 0x180c223b2: mov rax, rcx
    rax = v11756;

    // 0x180c223b5: mov r9, rcx
    r9 = v11756;

    // 0x180c223c3: mov r15, qword ptr [rbp - 0x78]
    r15 = v9880;

    // 0x180c223c7: mov rsi, r15
    rsi = v11782;

    // 0x180c223ca: sub rsi, r13
    rsi = v11784;

    // 0x180c223cd: sub rsi, rax
    rsi = v11786;

    // 0x180c223d0: sub rdx, rax
    rdx = v11739;

    // 0x180c223d3: add rax, r13
    rax = v11166;

    // 0x180c223d6: mov rcx, rsi
    rcx = v11794;

    // 0x180c223d9: mov r14, r12
    r14 = v11317;

    // 0x180c223dc: imul rcx, r12
    rcx = v11818;

    // 0x180c223e0: add rax, rcx
    rax = v11822;

    // 0x180c223e3: sub rdx, rcx
    rdx = t378;

    // 0x180c223e6: sub rsi, rcx
    rsi = t379;

    // 0x180c223e9: mov rcx, rdx
    rcx = v11834;

    // 0x180c223ec: imul rcx, r8
    rcx = t380;

    // 0x180c223f0: add rax, rcx
    rax = t381;

    // 0x180c223f3: sub rsi, rcx
    rsi = t382;

    // 0x180c223f6: imul rsi, r10
    rsi = t383;

    // 0x180c223fa: add rsi, rax
    rsi = t384;

    // 0x180c22404: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9932;

    // 0x180c22408: mov r12, qword ptr [rbp - 0x90]
    r12 = v9867;

    // 0x180c2240f: sub r12, rdx
    r12 = t385;

    // 0x180c22412: mov rax, r9
    rax = v11765;

    // 0x180c22423: mov rdi, rbx
    rdi = v11288;

    // 0x180c22429: add rdx, rax
    rdx = v11895;

    // 0x180c2242c: sub rcx, rdx
    rcx = t386;

    // 0x180c22439: add rbx, rcx
    rbx = t387;

    // 0x180c2243c: imul rbx, r14
    rbx = v11942;

    // 0x180c22444: add rax, rbx
    rax = v11950;

    // 0x180c22447: sub r12, rax
    r12 = t388;

    // 0x180c2244a: mov r9, qword ptr [rbp - 0x98]
    r9 = v9906;

    // 0x180c22451: mov eax, r9d
    rax = t389;

    // 0x180c22454: sub rax, rdx
    rax = t390;

    // 0x180c22457: sub rax, rbx
    rax = t391;

    // 0x180c2245a: add rbx, rdx
    rbx = t392;

    // 0x180c2245d: mov rcx, r8
    rcx = v11647;

    // 0x180c22460: imul r12, r8
    r12 = t393;

    // 0x180c22464: sub rax, r12
    rax = t394;

    // 0x180c22467: add rbx, r12
    rbx = t395;

    // 0x180c2246a: imul rax, r10
    rax = t396;

    // 0x180c2246e: add rbx, rax
    rbx = t397;

    // 0x180c22478: mov rax, r15
    rax = v11782;

    // 0x180c2247b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9958;

    // 0x180c22482: sub rax, r8
    rax = t398;

    // 0x180c22485: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9159;

    // 0x180c22489: mov r15, rdx
    r15 = v12067;

    // 0x180c2248c: or r15, r14
    r15 = v12069;

    // 0x180c2248f: or r15, r10
    r15 = t399;

    // 0x180c22492: mov rbx, qword ptr [rbp - 0x40]
    rbx = v11172;

    // 0x180c22496: or r15, rbx
    r15 = v12078;

    // 0x180c22499: or r15, rcx
    r15 = t400;

    // 0x180c2249c: mov r14, rcx
    r14 = v12010;

    // 0x180c224a3: imul r15, rax
    r15 = t401;

    // 0x180c224a7: add r15, r8
    r15 = t402;

    // 0x180c224bb: imul rax, r9
    rax = t403;

    // 0x180c224c5: lea ecx, [rax + rdi]
    rcx = t404;

    // 0x180c224c8: add ecx, 0xedbe6bf1
    rcx = t405;

    // 0x180c224ce: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9893;

    // 0x180c224d5: sub r8, rcx
    r8 = t406;

    // 0x180c224d8: or r11, r10
    r11 = v11703;

    // 0x180c224db: or r11, r14
    r11 = t407;

    // 0x180c224de: imul r11, r8
    r11 = t408;

    // 0x180c224e2: add r11, rcx
    r11 = t409;

    // 0x180c224f3: imul rdi, r9
    rdi = t410;

    // 0x180c224f7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9767;

    // 0x180c224fe: imul rdi, rcx
    rdi = t411;

    // 0x180c22502: add rdi, rax
    rdi = t412;

    // 0x180c22516: imul rax, rcx
    rax = t413;

    // 0x180c22524: add rsi, rax
    rsi = t414;

    // 0x180c22531: imul rax, qword ptr [rbp - 0xc8]
    rax = t415;

    // 0x180c22539: imul rax, rcx
    rax = t416;

    // 0x180c2253d: mov rdi, rax
    rdi = v12262;

    // 0x180c22540: mov rax, rbx
    rax = v12085;

    // 0x180c22543: or rax, rdx
    rax = v12067;

    // 0x180c22546: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9945;

    // 0x180c2256a: add rdx, rcx
    rdx = v12277;

    // 0x180c22571: mov r15, r14
    r15 = v12291;

    // 0x180c22574: sub r15, rcx
    r15 = v12314;

    // 0x180c2257e: add rdi, qword ptr [rbp - 0xd8]
    rdi = t417;

    // 0x180c22589: imul rsi, qword ptr [rbp - 0xd0]
    rsi = t418;

    // 0x180c225d4: mov rax, r13
    rax = v11166;

    // 0x180c225e4: mov r9, r13
    r9 = v11166;

    // 0x180c2261a: mov rdi, r13
    rdi = v11166;

    // 0x180c22621: mov r11, r13
    r11 = v11166;

    // 0x180c22696: mov rax, rcx
    rax = v12728;

    // 0x180c2269c: mov rdi, rax
    rdi = v12739;

    // 0x180c226b3: mov rax, rsi
    rax = v12721;

    // 0x180c226cb: mov rdi, rax
    rdi = v12767;

    // 0x180c2271e: add r8, r15
    r8 = v12937;

    // 0x180c22724: imul r8, qword ptr [rbp - 0x18]
    r8 = v12959;

    // 0x180c22729: mov rax, qword ptr [rbp - 0x10]
    rax = v12295;

    // 0x180c2272d: add rax, r8
    rax = v12967;

    // 0x180c22733: mov rcx, r14
    rcx = v12981;

    // 0x180c22736: imul rcx, qword ptr [rbp - 0x58]
    rcx = t419;

    // 0x180c2273f: add rax, rcx
    rax = t420;

    // 0x180c22750: mov rax, qword ptr [rbp - 0x30]
    rax = v9932;

    // 0x180c22754: and rax, rsi
    rax = t421;

    // 0x180c2278a: mov r11, r13
    r11 = v11166;

    // 0x180c227c1: mov r10, r13
    r10 = v11166;

    // 0x180c227fc: mov r11, qword ptr [rbp - 0xc0]
    r11 = v10396;

    // 0x180c22803: mov r15, qword ptr [rbp - 0xd8]
    r15 = v8908;

    // 0x180c22829: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9932;

    // 0x180c2282d: mov rax, rcx
    rax = v13365;

    // 0x180c22830: shr rax, 0x21
    rax = t422;

    // 0x180c22834: imul eax, edi
    rax = t423;

    // 0x180c2284a: imul rsi, qword ptr [rbp - 0x78]
    rsi = t424;

    // 0x180c22853: imul ecx, edi
    rcx = t425;

    // 0x180c22856: add ecx, eax
    rcx = t426;

    // 0x180c22858: shl rcx, 0x21
    rcx = t427;

    // 0x180c2285c: add rcx, rsi
    rcx = t428;

    // 0x180c2285f: lea edx, [rcx - 0x429009]
    rdx = t429;

    // 0x180c22865: and edx, ebx
    rdx = t430;

    // 0x180c22867: mov rax, rcx
    rax = v13436;

    // 0x180c2286a: mov r9, rcx
    r9 = v13436;

    // 0x180c2286d: shr rax, 0x18
    rax = t431;

    // 0x180c22879: setb cl
    rcx = t432;

    // 0x180c2287c: add eax, ecx
    rax = t433;

    // 0x180c22883: lea edi, [rax + rsi]
    rdi = t434;

    // 0x180c22886: and ebx, edi
    rbx = t435;

    // 0x180c22888: shl rdi, 0x18
    rdi = t436;

    // 0x180c2288c: or rdx, rdi
    rdx = t437;

    // 0x180c2288f: shr r9, 0x30
    r9 = t438;

    // 0x180c2289a: sete dil
    rdi = t439;

    // 0x180c2289e: and edi, ecx
    rdi = t440;

    // 0x180c228a4: mov r12, qword ptr [rbp - 0xf0]
    r12 = v8642;

    // 0x180c228ab: mov rbx, qword ptr [rbp - 0x70]
    rbx = v11617;

    // 0x180c228b3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11709;

    // 0x180c228bc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11876;

    // 0x180c228c8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12036;

    // 0x180c228d7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12118;

    // 0x180c228e6: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9801;

    // 0x180c228f5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12190;

    // 0x180c22901: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12221;

    // 0x180c22910: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v12354;

    // 0x180c2291f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12335;

    // 0x180c2292b: setb al
    rax = t441;

    // 0x180c2292e: or eax, edi
    rax = t442;

    // 0x180c22930: add eax, r9d
    rax = t443;

    // 0x180c22933: add eax, 0x1517
    rax = t444;

    // 0x180c22938: and rdx, r11
    rdx = t445;

    // 0x180c2293b: add rdx, qword ptr [rbp - 0x98]
    rdx = v13725;

    // 0x180c22942: shl rax, 0x30
    rax = t446;

    // 0x180c22946: add rdx, rax
    rdx = t447;

    // 0x180c22949: sub rdx, r8
    rdx = t448;

    // 0x180c2294c: mov rax, qword ptr [rbp - 0x80]
    rax = v12991;

    // 0x180c22950: sub rdx, rax
    rdx = t449;

    // 0x180c22953: sub r14, rax
    r14 = t450;

    // 0x180c22956: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9707;

    // 0x180c2295d: imul rdx, rdi
    rdx = v13765;

    // 0x180c22961: mov rax, qword ptr [rbp - 0x10]
    rax = v13006;

    // 0x180c22965: add rax, rdx
    rax = t451;

    // 0x180c22968: sub r14, rdx
    r14 = t452;

    // 0x180c2296b: mov r8, qword ptr [rbp - 0x100]
    r8 = v9614;

    // 0x180c22972: imul r14, r8
    r14 = t453;

    // 0x180c22976: add r14, rax
    r14 = t454;

    // 0x180c22992: imul r11, qword ptr [rbp - 0x60]
    r11 = v13832;

    // 0x180c229a9: sub r11, rax
    r11 = v13840;

    // 0x180c229b9: mov r9, qword ptr [rbp - 0x18]
    r9 = v11820;

    // 0x180c229bd: imul rcx, r9
    rcx = v13868;

    // 0x180c229d1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v12010;

    // 0x180c229d5: imul rdx, rsi
    rdx = t455;

    // 0x180c229d9: or rsi, r9
    rsi = t456;

    // 0x180c229dc: mov r9, qword ptr [rbp - 0xe8]
    r9 = v10417;

    // 0x180c229e3: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9919;

    // 0x180c229ea: sub r9, r10
    r9 = t457;

    // 0x180c229ed: mov r15, qword ptr [rbp - 0xa0]
    r15 = v11756;

    // 0x180c229f8: mov r14, qword ptr [rbp - 0x38]
    r14 = v11662;

    // 0x180c229fc: sub r14, r10
    r14 = t458;

    // 0x180c229ff: sub r14, r15
    r14 = v13933;

    // 0x180c22a02: imul r14, rsi
    r14 = t459;

    // 0x180c22a06: lea rsi, [r15 + r10]
    rsi = v13915;

    // 0x180c22a0a: sub r9, r15
    r9 = v13917;

    // 0x180c22a0d: add rsi, r14
    rsi = t460;

    // 0x180c22a10: sub r9, r14
    r9 = t461;

    // 0x180c22a13: imul r9, qword ptr [rbp - 0xe0]
    r9 = t462;

    // 0x180c22a1b: add r9, rsi
    r9 = t463;

    // 0x180c22a30: add rsi, qword ptr [rbp - 0x108]
    rsi = t464;

    // 0x180c22a37: add rsi, qword ptr [rbp - 0x48]
    rsi = t465;

    // 0x180c22a43: sub r11, rdx
    r11 = t466;

    // 0x180c22a50: add rsi, r11
    rsi = t467;

    // 0x180c22a53: imul rsi, rdi
    rsi = v14041;

    // 0x180c22a57: sub r11, rsi
    r11 = t468;

    // 0x180c22a64: add rdi, r11
    rdi = t469;

    // 0x180c22a67: imul rdi, r8
    rdi = t470;

    // 0x180c22a6b: add rax, qword ptr [rbp - 0x140]
    rax = v9822;

    // 0x180c22a75: add rax, rdx
    rax = t471;

    // 0x180c22a78: add rax, rsi
    rax = t472;

    // 0x180c22a7b: add rax, rdi
    rax = t473;

    // 0x180c22a88: add rcx, rax
    rcx = t474;

    // 0x180c22a8b: add rcx, rbx
    rcx = t475;

    // 0x180c22a95: pop rbp
    rbp = v8551;

    // 0x1803cac96: mov rsp, r12
    rsp = v13565;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7838;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13580;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13593;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13606;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13619;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13632;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13645;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13658;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13671;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13684;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8006;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13811;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13983;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803caca6: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t476;
    *(uint8_t*)0x7fff001fee4e = t477;
    *(uint8_t*)0x7fff001fee4d = t478;
    *(uint8_t*)0x7fff001fee4c = t479;
    *(uint8_t*)0x7fff001fee4b = t480;
    *(uint8_t*)0x7fff001fee4a = t481;
    *(uint8_t*)0x7fff001fee49 = t482;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t483;
    *(uint8_t*)0x7fff001fee7e = t484;
    *(uint8_t*)0x7fff001fee7d = t485;
    *(uint8_t*)0x7fff001fee7c = t486;
    *(uint8_t*)0x7fff001fee7b = t487;
    *(uint8_t*)0x7fff001fee7a = t488;
    *(uint8_t*)0x7fff001fee79 = t489;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t490;
    *(uint8_t*)0x7fff001fee26 = t491;
    *(uint8_t*)0x7fff001fee25 = t492;
    *(uint8_t*)0x7fff001fee24 = t493;
    *(uint8_t*)0x7fff001fee23 = t494;
    *(uint8_t*)0x7fff001fee22 = t495;
    *(uint8_t*)0x7fff001fee21 = t496;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t497;
    *(uint8_t*)0x7fff001feebe = t498;
    *(uint8_t*)0x7fff001feebd = t499;
    *(uint8_t*)0x7fff001feebc = t500;
    *(uint8_t*)0x7fff001feebb = t501;
    *(uint8_t*)0x7fff001feeba = t502;
    *(uint8_t*)0x7fff001feeb9 = t503;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t504;
    *(uint8_t*)0x7fff001feec6 = t505;
    *(uint8_t*)0x7fff001feec5 = t506;
    *(uint8_t*)0x7fff001feec4 = t507;
    *(uint8_t*)0x7fff001feec3 = t508;
    *(uint8_t*)0x7fff001feec2 = t509;
    *(uint8_t*)0x7fff001feec1 = t510;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t511;
    *(uint8_t*)0x7fff001feee6 = t512;
    *(uint8_t*)0x7fff001feee5 = t513;
    *(uint8_t*)0x7fff001feee4 = t514;
    *(uint8_t*)0x7fff001feee3 = t515;
    *(uint8_t*)0x7fff001feee2 = t516;
    *(uint8_t*)0x7fff001feee1 = t517;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t518;
    *(uint8_t*)0x7fff001feefe = t519;
    *(uint8_t*)0x7fff001feefd = t520;
    *(uint8_t*)0x7fff001feefc = t521;
    *(uint8_t*)0x7fff001feefb = t522;
    *(uint8_t*)0x7fff001feefa = t523;
    *(uint8_t*)0x7fff001feef9 = t524;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t525;
    *(uint8_t*)0x7fff001fef0e = t526;
    *(uint8_t*)0x7fff001fef0d = t527;
    *(uint8_t*)0x7fff001fef0c = t528;
    *(uint8_t*)0x7fff001fef0b = t529;
    *(uint8_t*)0x7fff001fef0a = t530;
    *(uint8_t*)0x7fff001fef09 = t531;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t532;
    *(uint8_t*)0x7fff001fef36 = t533;
    *(uint8_t*)0x7fff001fef35 = t534;
    *(uint8_t*)0x7fff001fef34 = t535;
    *(uint8_t*)0x7fff001fef33 = t536;
    *(uint8_t*)0x7fff001fef32 = t537;
    *(uint8_t*)0x7fff001fef31 = t538;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t539;
    *(uint8_t*)0x7fff001fef66 = t540;
    *(uint8_t*)0x7fff001fef65 = t541;
    *(uint8_t*)0x7fff001fef64 = t542;
    *(uint8_t*)0x7fff001fef63 = t543;
    *(uint8_t*)0x7fff001fef62 = t544;
    *(uint8_t*)0x7fff001fef61 = t545;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t546;
    *(uint8_t*)0x7fff001fef7e = t547;
    *(uint8_t*)0x7fff001fef7d = t548;
    *(uint8_t*)0x7fff001fef7c = t549;
    *(uint8_t*)0x7fff001fef7b = t550;
    *(uint8_t*)0x7fff001fef7a = t551;
    *(uint8_t*)0x7fff001fef79 = t552;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t553;
    *(uint8_t*)0x7fff001fefbe = t554;
    *(uint8_t*)0x7fff001fefbd = t555;
    *(uint8_t*)0x7fff001fefbc = t556;
    *(uint8_t*)0x7fff001fefbb = t557;
    *(uint8_t*)0x7fff001fefba = t558;
    *(uint8_t*)0x7fff001fefb9 = t559;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803a9819: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181747b34: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181747b45: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180de6873: push rbp
    *(uint8_t*)0x7fff001fee37 = t553;
    *(uint8_t*)0x7fff001fee36 = t554;
    *(uint8_t*)0x7fff001fee35 = t555;
    *(uint8_t*)0x7fff001fee34 = t556;
    *(uint8_t*)0x7fff001fee33 = t557;
    *(uint8_t*)0x7fff001fee32 = t558;
    *(uint8_t*)0x7fff001fee31 = t559;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180de68ad: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1e20f9b9b02e0ad9;

    // 0x180de68c1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1e20f9b9b02e0ada;

    // 0x180de68cf: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x180de691f: mov ecx, edx
    *(bytes<0>*)<sym> = t560;

    // 0x180de6954: mov ecx, edx
    *(bytes<0>*)<sym> = t561;

    // 0x180de6983: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t562;
    *(uint8_t*)0x7fff001fed86 = t563;
    *(uint8_t*)0x7fff001fed85 = t564;
    *(uint8_t*)0x7fff001fed84 = t565;
    *(uint8_t*)0x7fff001fed83 = t566;
    *(uint8_t*)0x7fff001fed82 = t567;
    *(uint8_t*)0x7fff001fed81 = t568;
    *(uint64_t*)0x7fff001fed80 = v2980;

    // 0x180de69a6: mov ecx, edx
    *(bytes<0>*)<sym> = t569;

    // 0x180de69b5: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t570;
    *(uint8_t*)0x7fff001fee1e = t571;
    *(uint8_t*)0x7fff001fee1d = t572;
    *(uint8_t*)0x7fff001fee1c = t573;
    *(uint8_t*)0x7fff001fee1b = t574;
    *(uint8_t*)0x7fff001fee1a = t575;
    *(uint8_t*)0x7fff001fee19 = t576;
    *(uint64_t*)0x7fff001fee18 = v3041;

    // 0x180de69f2: mov ecx, edx
    *(bytes<0>*)<sym> = t577;

    // 0x180de6a0b: cmp r9, rcx
    *(bytes<0>*)<sym> = t578;

    // 0x180de6a12: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3241;

    // 0x180de6a21: and edx, esi
    *(bytes<0>*)<sym> = t579;

    // 0x180de6a23: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t580;
    *(uint8_t*)0x7fff001fed76 = t581;
    *(uint8_t*)0x7fff001fed75 = t582;
    *(uint8_t*)0x7fff001fed74 = t583;
    *(uint8_t*)0x7fff001fed73 = t584;
    *(uint8_t*)0x7fff001fed72 = t585;
    *(uint8_t*)0x7fff001fed71 = t586;
    *(uint64_t*)0x7fff001fed70 = v3259;

    // 0x180de6a3d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t587;
    *(uint8_t*)0x7fff001fed36 = t588;
    *(uint8_t*)0x7fff001fed35 = t589;
    *(uint8_t*)0x7fff001fed34 = t590;
    *(uint8_t*)0x7fff001fed33 = t591;
    *(uint8_t*)0x7fff001fed32 = t592;
    *(uint8_t*)0x7fff001fed31 = t593;
    *(uint64_t*)0x7fff001fed30 = v3283;

    // 0x180de6a52: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t594;
    *(uint8_t*)0x7fff001fed9e = t595;
    *(uint8_t*)0x7fff001fed9d = t596;
    *(uint8_t*)0x7fff001fed9c = t597;
    *(uint8_t*)0x7fff001fed9b = t598;
    *(uint8_t*)0x7fff001fed9a = t599;
    *(uint8_t*)0x7fff001fed99 = t600;
    *(uint64_t*)0x7fff001fed98 = v3304;

    // 0x180de6a5e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t601;
    *(uint8_t*)0x7fff001fed56 = t602;
    *(uint8_t*)0x7fff001fed55 = t603;
    *(uint8_t*)0x7fff001fed54 = t604;
    *(uint8_t*)0x7fff001fed53 = t605;
    *(uint8_t*)0x7fff001fed52 = t606;
    *(uint8_t*)0x7fff001fed51 = t607;
    *(uint64_t*)0x7fff001fed50 = v3317;

    // 0x180de6a6a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t608;
    *(uint8_t*)0x7fff001fed46 = t609;
    *(uint8_t*)0x7fff001fed45 = t610;
    *(uint8_t*)0x7fff001fed44 = t611;
    *(uint8_t*)0x7fff001fed43 = t612;
    *(uint8_t*)0x7fff001fed42 = t613;
    *(uint8_t*)0x7fff001fed41 = t614;
    *(uint64_t*)0x7fff001fed40 = v3330;

    // 0x180de6a79: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t615;
    *(uint8_t*)0x7fff001fed8e = t616;
    *(uint8_t*)0x7fff001fed8d = t617;
    *(uint8_t*)0x7fff001fed8c = t618;
    *(uint8_t*)0x7fff001fed8b = t619;
    *(uint8_t*)0x7fff001fed8a = t620;
    *(uint8_t*)0x7fff001fed89 = t621;
    *(uint64_t*)0x7fff001fed88 = v3343;

    // 0x180de6a98: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t622;
    *(uint8_t*)0x7fff001fee26 = t623;
    *(uint8_t*)0x7fff001fee25 = t624;
    *(uint8_t*)0x7fff001fee24 = t625;
    *(uint8_t*)0x7fff001fee23 = t626;
    *(uint8_t*)0x7fff001fee22 = t627;
    *(uint8_t*)0x7fff001fee21 = t628;
    *(uint64_t*)0x7fff001fee20 = v3360;

    // 0x180de6aa4: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3373;

    // 0x180de6ab3: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t629;
    *(uint8_t*)0x7fff001fed4e = t630;
    *(uint8_t*)0x7fff001fed4d = t631;
    *(uint8_t*)0x7fff001fed4c = t632;
    *(uint8_t*)0x7fff001fed4b = t633;
    *(uint8_t*)0x7fff001fed4a = t634;
    *(uint8_t*)0x7fff001fed49 = t635;
    *(uint64_t*)0x7fff001fed48 = v3386;

    // 0x180de6ac2: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t636;
    *(uint8_t*)0x7fff001fed3e = t637;
    *(uint8_t*)0x7fff001fed3d = t638;
    *(uint8_t*)0x7fff001fed3c = t639;
    *(uint8_t*)0x7fff001fed3b = t640;
    *(uint8_t*)0x7fff001fed3a = t641;
    *(uint8_t*)0x7fff001fed39 = t642;
    *(uint64_t*)0x7fff001fed38 = v3399;

    // 0x180de6ad1: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x180de6ae7: mov qword ptr [r8 + rax], rsi
    *(uint8_t*)0x7fff001fed27 = t643;
    *(uint8_t*)0x7fff001fed26 = t644;
    *(uint8_t*)0x7fff001fed25 = t645;
    *(uint8_t*)0x7fff001fed24 = t646;
    *(uint8_t*)0x7fff001fed23 = t647;
    *(uint8_t*)0x7fff001fed22 = t648;
    *(uint8_t*)0x7fff001fed21 = t649;
    *(uint64_t*)0x7fff001fed20 = v3356;

    // 0x180de6b23: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fed27 = t650;
    *(uint8_t*)0x7fff001fed26 = t651;
    *(uint8_t*)0x7fff001fed25 = t652;
    *(uint8_t*)0x7fff001fed24 = t653;
    *(uint8_t*)0x7fff001fed23 = t654;
    *(uint8_t*)0x7fff001fed22 = t655;
    *(uint8_t*)0x7fff001fed21 = t656;
    *(uint64_t*)0x7fff001fed20 = v3358;

    // 0x180de6b5b: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fed27 = t636;
    *(uint8_t*)0x7fff001fed26 = t637;
    *(uint8_t*)0x7fff001fed25 = t638;
    *(uint8_t*)0x7fff001fed24 = t639;
    *(uint8_t*)0x7fff001fed23 = t640;
    *(uint8_t*)0x7fff001fed22 = t641;
    *(uint8_t*)0x7fff001fed21 = t642;
    *(uint64_t*)0x7fff001fed20 = v3399;

    // 0x180de6b93: mov qword ptr [rsi + rax], r11
    *(uint64_t*)0x7fff001fed20 = v3373;

    // 0x180de6bcb: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001fed27 = t629;
    *(uint8_t*)0x7fff001fed26 = t630;
    *(uint8_t*)0x7fff001fed25 = t631;
    *(uint8_t*)0x7fff001fed24 = t632;
    *(uint8_t*)0x7fff001fed23 = t633;
    *(uint8_t*)0x7fff001fed22 = t634;
    *(uint8_t*)0x7fff001fed21 = t635;
    *(uint64_t*)0x7fff001fed20 = v3386;

    // 0x180de6c03: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fed27 = t594;
    *(uint8_t*)0x7fff001fed26 = t595;
    *(uint8_t*)0x7fff001fed25 = t596;
    *(uint8_t*)0x7fff001fed24 = t597;
    *(uint8_t*)0x7fff001fed23 = t598;
    *(uint8_t*)0x7fff001fed22 = t599;
    *(uint8_t*)0x7fff001fed21 = t600;
    *(uint64_t*)0x7fff001fed20 = v3304;

    // 0x180de6c3b: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fed27 = t657;
    *(uint8_t*)0x7fff001fed26 = t658;
    *(uint8_t*)0x7fff001fed25 = t659;
    *(uint8_t*)0x7fff001fed24 = t660;
    *(uint8_t*)0x7fff001fed23 = t661;
    *(uint8_t*)0x7fff001fed22 = t662;
    *(uint8_t*)0x7fff001fed21 = t663;
    *(uint64_t*)0x7fff001fed20 = v3425;

    // 0x180de6c4c: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2853;

    // 0x180de6c63: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x180de6c7f: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed27 = t664;
    *(uint8_t*)0x7fff001fed26 = t665;
    *(uint8_t*)0x7fff001fed25 = t666;
    *(uint8_t*)0x7fff001fed24 = t667;
    *(uint8_t*)0x7fff001fed23 = t668;
    *(uint8_t*)0x7fff001fed22 = t669;
    *(uint8_t*)0x7fff001fed21 = t670;
    *(uint64_t*)0x7fff001fed20 = v3887;

    // 0x180de6cef: movups xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x180de6d4f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4050;

    // 0x180de6d7e: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4110;

    // 0x180de6dfb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de6e08: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4345;

    // 0x180de6e13: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4241;

    // 0x180de6e28: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcde0e49ab22578d6;

    // 0x180de6e49: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v4399;

    // 0x180de6e50: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4457;

    // 0x180de6e75: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc2d594161429e314;

    // 0x180de6eaf: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4505;

    // 0x180de6eb7: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4563;

    // 0x180de6ee5: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v2796;

    // 0x180de6f71: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4769;

    // 0x180de6f79: cmp rdx, rcx
    *(bytes<0>*)<sym> = v4760;

    // 0x180de6f86: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v4819;

    // 0x180de6fde: test dil, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180de6fe6: cmp al, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x180de6fe9: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x180de701f: cmp r11b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de7024: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de7038: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de7043: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de706f: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5194;

    // 0x180de709f: mov qword ptr [rcx + r14], rax
    *(uint64_t*)0x7fff001fed18 = v5250;

    // 0x180de710c: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed18 = 0x40000000;

    // 0x180de717e: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5518;

    // 0x180de71ad: mov ecx, esi
    *(bytes<0>*)<sym> = t671;

    // 0x180de71ce: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t672;
    *(uint8_t*)0x7fff001fedb6 = t673;
    *(uint8_t*)0x7fff001fedb5 = t674;
    *(uint8_t*)0x7fff001fedb4 = t675;
    *(uint8_t*)0x7fff001fedb3 = t676;
    *(uint8_t*)0x7fff001fedb2 = t677;
    *(uint8_t*)0x7fff001fedb1 = t678;
    *(uint64_t*)0x7fff001fedb0 = v5597;

    // 0x180de720b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5667;

    // 0x180de7214: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5689;

    // 0x180de7223: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5718;

    // 0x180de7334: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v6024;

    // 0x180de7345: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v6044;

    // 0x180de734c: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v6063;

    // 0x180de736e: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6105;

    // 0x180de737c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6120;

    // 0x180de73c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe3b98702a745c3eb;

    // 0x180de73db: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v6233;

    // 0x180de7411: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v6306;

    // 0x180de74fe: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6600;

    // 0x180de754d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7b2d405b7767336d;

    // 0x180de75e4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t679;
    *(uint8_t*)0x7fff001fedee = t680;
    *(uint8_t*)0x7fff001feded = t681;
    *(uint8_t*)0x7fff001fedec = t682;
    *(uint8_t*)0x7fff001fedeb = t683;
    *(uint8_t*)0x7fff001fedea = t684;
    *(uint8_t*)0x7fff001fede9 = t685;
    *(uint64_t*)0x7fff001fede8 = v6885;

    // 0x180de7626: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6883;

    // 0x180de7634: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t686;
    *(uint8_t*)0x7fff001fee1e = t687;
    *(uint8_t*)0x7fff001fee1d = t688;
    *(uint8_t*)0x7fff001fee1c = t689;
    *(uint8_t*)0x7fff001fee1b = t690;
    *(uint8_t*)0x7fff001fee1a = t691;
    *(uint8_t*)0x7fff001fee19 = t692;
    *(uint64_t*)0x7fff001fee18 = v6996;

    // 0x180de7656: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7043;

    // 0x180de765d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7061;

    // 0x180de7668: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t693;
    *(uint8_t*)0x7fff001fed9e = t694;
    *(uint8_t*)0x7fff001fed9d = t695;
    *(uint8_t*)0x7fff001fed9c = t696;
    *(uint8_t*)0x7fff001fed9b = t697;
    *(uint8_t*)0x7fff001fed9a = t698;
    *(uint8_t*)0x7fff001fed99 = t699;
    *(uint64_t*)0x7fff001fed98 = v7083;

    // 0x180de7675: mov esi, r14d
    *(bytes<0>*)<sym> = t700;

    // 0x180de7678: and esi, r12d
    *(bytes<0>*)<sym> = t701;

    // 0x180de767b: mov ecx, r14d
    *(bytes<0>*)<sym> = t700;

    // 0x180de767e: and ecx, 0x772cde5
    *(bytes<0>*)<sym> = t702;

    // 0x180de7684: add ecx, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x180de7686: lea eax, [r14 + 0xf72cde5]
    *(bytes<0>*)<sym> = t704;

    // 0x180de768d: and eax, r12d
    *(bytes<0>*)<sym> = t705;

    // 0x180de7690: neg ecx
    *(bytes<0>*)<sym> = t706;

    // 0x180de7692: lea edi, [r14 + rcx]
    *(bytes<0>*)<sym> = t707;

    // 0x180de7696: add edi, 0xf72cde5
    *(bytes<0>*)<sym> = t708;

    // 0x180de769c: and edi, r12d
    *(bytes<0>*)<sym> = t709;

    // 0x180de76a6: mov r11d, r10d
    *(bytes<0>*)<sym> = t710;

    // 0x180de76a9: and r11d, r12d
    *(bytes<0>*)<sym> = t711;

    // 0x180de76b3: and ecx, 0x430af87
    *(bytes<0>*)<sym> = t712;

    // 0x180de76bb: cmp edi, eax
    *(bytes<0>*)<sym> = t713;

    // 0x180de76c0: cmp eax, esi
    *(bytes<0>*)<sym> = t714;

    // 0x180de76c2: adc r10d, 0x21857c3
    *(bytes<0>*)<sym> = t715;

    // 0x180de76cc: sub eax, ecx
    *(bytes<0>*)<sym> = t716;

    // 0x180de76ce: sub eax, edx
    *(bytes<0>*)<sym> = t717;

    // 0x180de76d9: and ebx, r12d
    *(bytes<0>*)<sym> = t718;

    // 0x180de76ee: and r10d, r12d
    *(bytes<0>*)<sym> = t719;

    // 0x180de76f1: cmp ebx, r10d
    *(bytes<0>*)<sym> = t720;

    // 0x180de76f7: add ecx, edx
    *(bytes<0>*)<sym> = t721;

    // 0x180de76f9: neg ecx
    *(bytes<0>*)<sym> = t722;

    // 0x180de76fb: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t723;

    // 0x180de770b: cmp r10d, r11d
    *(bytes<0>*)<sym> = t724;

    // 0x180de7714: movzx eax, al
    *(bytes<0>*)<sym> = t725;
    *(bytes<0>*)<sym> = t726;

    // 0x180de77f4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t727;
    *(uint8_t*)0x7fff001fed96 = t728;
    *(uint8_t*)0x7fff001fed95 = t729;
    *(uint8_t*)0x7fff001fed94 = t730;
    *(uint8_t*)0x7fff001fed93 = t731;
    *(uint8_t*)0x7fff001fed92 = t732;
    *(uint8_t*)0x7fff001fed91 = t733;
    *(uint64_t*)0x7fff001fed90 = v7639;

    // 0x180de7821: mov edi, r9d
    *(bytes<0>*)<sym> = t734;

    // 0x180de7827: shl edi, 0x17
    *(bytes<0>*)<sym> = t735;

    // 0x180de782c: lea r9d, [rdi + rsi]
    *(bytes<0>*)<sym> = t736;

    // 0x180de7830: and edi, esi
    *(bytes<0>*)<sym> = t737;

    // 0x180de7835: sub r9d, edi
    *(bytes<0>*)<sym> = t738;

    // 0x180de7838: and ebx, r12d
    *(bytes<0>*)<sym> = t739;

    // 0x180de783b: and r12d, r9d
    *(bytes<0>*)<sym> = t740;

    // 0x180de7842: mov esi, eax
    *(bytes<0>*)<sym> = t741;

    // 0x180de7844: and esi, 0xfffffff
    *(bytes<0>*)<sym> = t742;

    // 0x180de784d: and ecx, 0xf800000
    *(bytes<0>*)<sym> = t743;

    // 0x180de7857: shr r14d, 5
    *(bytes<0>*)<sym> = t744;

    // 0x180de7861: cmp ebx, ecx
    *(bytes<0>*)<sym> = t745;

    // 0x180de7866: cmp ebx, r12d
    *(bytes<0>*)<sym> = t746;

    // 0x180de7874: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t747;
    *(uint8_t*)0x7fff001fee46 = t748;
    *(uint8_t*)0x7fff001fee45 = t749;
    *(uint8_t*)0x7fff001fee44 = t750;
    *(uint8_t*)0x7fff001fee43 = t751;
    *(uint8_t*)0x7fff001fee42 = t752;
    *(uint8_t*)0x7fff001fee41 = t753;
    *(uint64_t*)0x7fff001fee40 = v7825;

    // 0x180de787f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t754;
    *(uint8_t*)0x7fff001fee4e = t755;
    *(uint8_t*)0x7fff001fee4d = t756;
    *(uint8_t*)0x7fff001fee4c = t757;
    *(uint8_t*)0x7fff001fee4b = t758;
    *(uint8_t*)0x7fff001fee4a = t759;
    *(uint8_t*)0x7fff001fee49 = t760;
    *(uint64_t*)0x7fff001fee48 = v7838;

    // 0x180de7888: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t761;
    *(uint8_t*)0x7fff001fee7e = t762;
    *(uint8_t*)0x7fff001fee7d = t763;
    *(uint8_t*)0x7fff001fee7c = t764;
    *(uint8_t*)0x7fff001fee7b = t765;
    *(uint8_t*)0x7fff001fee7a = t766;
    *(uint8_t*)0x7fff001fee79 = t767;
    *(uint64_t*)0x7fff001fee78 = v7851;

    // 0x180de788d: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t768;
    *(uint8_t*)0x7fff001feebe = t769;
    *(uint8_t*)0x7fff001feebd = t770;
    *(uint8_t*)0x7fff001feebc = t771;
    *(uint8_t*)0x7fff001feebb = t772;
    *(uint8_t*)0x7fff001feeba = t773;
    *(uint8_t*)0x7fff001feeb9 = t774;
    *(uint64_t*)0x7fff001feeb8 = v7510;

    // 0x180de7892: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t775;
    *(uint8_t*)0x7fff001feec6 = t776;
    *(uint8_t*)0x7fff001feec5 = t777;
    *(uint8_t*)0x7fff001feec4 = t778;
    *(uint8_t*)0x7fff001feec3 = t779;
    *(uint8_t*)0x7fff001feec2 = t780;
    *(uint8_t*)0x7fff001feec1 = t781;
    *(uint64_t*)0x7fff001feec0 = v7564;

    // 0x180de789a: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t782;
    *(uint8_t*)0x7fff001fef0e = t783;
    *(uint8_t*)0x7fff001fef0d = t784;
    *(uint8_t*)0x7fff001fef0c = t785;
    *(uint8_t*)0x7fff001fef0b = t786;
    *(uint8_t*)0x7fff001fef0a = t787;
    *(uint8_t*)0x7fff001fef09 = t788;
    *(uint64_t*)0x7fff001fef08 = v7617;

    // 0x180de78a9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t789;
    *(uint8_t*)0x7fff001fef3e = t790;
    *(uint8_t*)0x7fff001fef3d = t791;
    *(uint8_t*)0x7fff001fef3c = t792;
    *(uint8_t*)0x7fff001fef3b = t793;
    *(uint8_t*)0x7fff001fef3a = t794;
    *(uint8_t*)0x7fff001fef39 = t795;
    *(uint64_t*)0x7fff001fef38 = v7897;

    // 0x180de78b4: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t796;
    *(uint8_t*)0x7fff001fef66 = t797;
    *(uint8_t*)0x7fff001fef65 = t798;
    *(uint8_t*)0x7fff001fef64 = t799;
    *(uint8_t*)0x7fff001fef63 = t800;
    *(uint8_t*)0x7fff001fef62 = t801;
    *(uint8_t*)0x7fff001fef61 = t802;
    *(uint64_t*)0x7fff001fef60 = v7670;

    // 0x180de78c9: movzx eax, r14b
    *(bytes<0>*)<sym> = t803;
    *(bytes<0>*)<sym> = t804;

    // 0x180de7905: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t805;
    *(uint8_t*)0x7fff001fef7e = t806;
    *(uint8_t*)0x7fff001fef7d = t807;
    *(uint8_t*)0x7fff001fef7c = t808;
    *(uint8_t*)0x7fff001fef7b = t809;
    *(uint8_t*)0x7fff001fef7a = t810;
    *(uint8_t*)0x7fff001fef79 = t811;
    *(uint64_t*)0x7fff001fef78 = v8006;

    // 0x180de796e: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8123;

    // 0x180de79ff: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t812;
    *(uint8_t*)0x7fff001fefde = t813;
    *(uint8_t*)0x7fff001fefdd = t814;
    *(uint8_t*)0x7fff001fefdc = t815;
    *(uint8_t*)0x7fff001fefdb = t816;
    *(uint8_t*)0x7fff001fefda = t817;
    *(uint8_t*)0x7fff001fefd9 = t818;
    *(uint64_t*)0x7fff001fefd8 = v8291;

    // 0x180de7a46: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xeb;
    *(uint8_t*)0x7fff001fefe6 = 0xb7;
    *(uint8_t*)0x7fff001fefe5 = 0xc6;
    *(uint8_t*)0x7fff001fefe4 = 0xfa;
    *(uint8_t*)0x7fff001fefe3 = 0xa9;
    *(uint8_t*)0x7fff001fefe2 = 0x54;
    *(uint8_t*)0x7fff001fefe1 = 0x13;
    *(uint64_t*)0x7fff001fefe0 = v8366;

    // 0x180c21938: push rbp
    *(uint8_t*)0x7fff001fee37 = t819;
    *(uint8_t*)0x7fff001fee36 = t820;
    *(uint8_t*)0x7fff001fee35 = t821;
    *(uint8_t*)0x7fff001fee34 = t822;
    *(uint8_t*)0x7fff001fee33 = t823;
    *(uint8_t*)0x7fff001fee32 = t824;
    *(uint8_t*)0x7fff001fee31 = t825;
    *(uint64_t*)0x7fff001fee30 = v8551;

    // 0x180c21964: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x15f91e4d8f004edc;

    // 0x180c21979: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x57bb327118f4a87c;

    // 0x180c2197f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8627;

    // 0x180c2198e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v8640;

    // 0x180c2199f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x57bb327118f4a87b;

    // 0x180c219b1: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v8680;

    // 0x180c219c2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8695;

    // 0x180c219e0: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xe2;
    *(uint8_t*)0x7fff001fedce = 0x6;
    *(uint8_t*)0x7fff001fedcd = 0x5c;
    *(uint8_t*)0x7fff001fedcc = 0x2c;
    *(uint8_t*)0x7fff001fedcb = 0xba;
    *(uint8_t*)0x7fff001fedca = 0xbd;
    *(uint8_t*)0x7fff001fedc9 = 0xdb;
    *(uint64_t*)0x7fff001fedc8 = v8744;

    // 0x180c21a01: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xab097e26f98a6448;

    // 0x180c21a0e: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v8642;

    // 0x180c21a15: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t826;
    *(uint8_t*)0x7fff001fed6e = t827;
    *(uint8_t*)0x7fff001fed6d = t828;
    *(uint8_t*)0x7fff001fed6c = t829;
    *(uint8_t*)0x7fff001fed6b = t830;
    *(uint8_t*)0x7fff001fed6a = t831;
    *(uint8_t*)0x7fff001fed69 = t832;
    *(uint64_t*)0x7fff001fed68 = v8797;

    // 0x180c21a22: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8823;

    // 0x180c21a5b: mov ecx, edx
    *(bytes<0>*)<sym> = t833;

    // 0x180c21a91: mov ecx, edx
    *(bytes<0>*)<sym> = t834;

    // 0x180c21aad: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t835;
    *(uint8_t*)0x7fff001fee0e = t836;
    *(uint8_t*)0x7fff001fee0d = t837;
    *(uint8_t*)0x7fff001fee0c = t838;
    *(uint8_t*)0x7fff001fee0b = t839;
    *(uint8_t*)0x7fff001fee0a = t840;
    *(uint8_t*)0x7fff001fee09 = t841;
    *(uint64_t*)0x7fff001fee08 = v8971;

    // 0x180c21abe: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t842;
    *(uint8_t*)0x7fff001fed5e = t843;
    *(uint8_t*)0x7fff001fed5d = t844;
    *(uint8_t*)0x7fff001fed5c = t845;
    *(uint8_t*)0x7fff001fed5b = t846;
    *(uint8_t*)0x7fff001fed5a = t847;
    *(uint8_t*)0x7fff001fed59 = t848;
    *(uint64_t*)0x7fff001fed58 = v8908;

    // 0x180c21ad9: mov dword ptr [rbp - 0x48], r14d
    *(uint32_t*)0x7fff001fede8 = 0x8799f134;

    // 0x180c21ae0: mov ecx, edx
    *(bytes<0>*)<sym> = t849;

    // 0x180c21aef: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t850;
    *(uint8_t*)0x7fff001fed96 = t851;
    *(uint8_t*)0x7fff001fed95 = t852;
    *(uint8_t*)0x7fff001fed94 = t853;
    *(uint8_t*)0x7fff001fed93 = t854;
    *(uint8_t*)0x7fff001fed92 = t855;
    *(uint8_t*)0x7fff001fed91 = t856;
    *(uint64_t*)0x7fff001fed90 = v8902;

    // 0x180c21b03: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t857;
    *(uint8_t*)0x7fff001fee26 = t858;
    *(uint8_t*)0x7fff001fee25 = t859;
    *(uint8_t*)0x7fff001fee24 = t860;
    *(uint8_t*)0x7fff001fee23 = t861;
    *(uint8_t*)0x7fff001fee22 = t862;
    *(uint8_t*)0x7fff001fee21 = t863;
    *(uint64_t*)0x7fff001fee20 = v9083;

    // 0x180c21b2b: mov ecx, edx
    *(bytes<0>*)<sym> = t864;

    // 0x180c21b3c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9159;

    // 0x180c21b55: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9200;

    // 0x180c21b89: mov ecx, esi
    *(bytes<0>*)<sym> = t865;

    // 0x180c21bb1: mov ecx, r9d
    *(bytes<0>*)<sym> = t866;

    // 0x180c21bf6: mov ecx, esi
    *(bytes<0>*)<sym> = t867;

    // 0x180c21c15: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t868;
    *(uint8_t*)0x7fff001fed0e = t869;
    *(uint8_t*)0x7fff001fed0d = t870;
    *(uint8_t*)0x7fff001fed0c = t871;
    *(uint8_t*)0x7fff001fed0b = t872;
    *(uint8_t*)0x7fff001fed0a = t873;
    *(uint8_t*)0x7fff001fed09 = t874;
    *(uint64_t*)0x7fff001fed08 = v9353;

    // 0x180c21c29: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8578;

    // 0x180c21c40: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8678;

    // 0x180c21c61: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t875;
    *(uint8_t*)0x7fff001fed16 = t876;
    *(uint8_t*)0x7fff001fed15 = t877;
    *(uint8_t*)0x7fff001fed14 = t878;
    *(uint8_t*)0x7fff001fed13 = t879;
    *(uint8_t*)0x7fff001fed12 = t880;
    *(uint8_t*)0x7fff001fed11 = t881;
    *(uint64_t*)0x7fff001fed10 = v9357;

    // 0x180c21c7e: mov ecx, esi
    *(bytes<0>*)<sym> = t882;

    // 0x180c21c9a: cmp r13, rcx
    *(bytes<0>*)<sym> = t883;

    // 0x180c21ca5: movzx ecx, r15b
    *(bytes<0>*)<sym> = t884;
    *(bytes<0>*)<sym> = t885;

    // 0x180c21ca9: and edx, ecx
    *(bytes<0>*)<sym> = t886;

    // 0x180c21cab: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t887;
    *(uint8_t*)0x7fff001fed36 = t888;
    *(uint8_t*)0x7fff001fed35 = t889;
    *(uint8_t*)0x7fff001fed34 = t890;
    *(uint8_t*)0x7fff001fed33 = t891;
    *(uint8_t*)0x7fff001fed32 = t892;
    *(uint8_t*)0x7fff001fed31 = t893;
    *(uint64_t*)0x7fff001fed30 = v9614;

    // 0x180c21cba: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t894;
    *(uint8_t*)0x7fff001fee26 = t895;
    *(uint8_t*)0x7fff001fee25 = t896;
    *(uint8_t*)0x7fff001fee24 = t897;
    *(uint8_t*)0x7fff001fee23 = t898;
    *(uint8_t*)0x7fff001fee22 = t899;
    *(uint8_t*)0x7fff001fee21 = t900;
    *(uint64_t*)0x7fff001fee20 = v9634;

    // 0x180c21cda: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t901;
    *(uint8_t*)0x7fff001fee0e = t902;
    *(uint8_t*)0x7fff001fee0d = t903;
    *(uint8_t*)0x7fff001fee0c = t904;
    *(uint8_t*)0x7fff001fee0b = t905;
    *(uint8_t*)0x7fff001fee0a = t906;
    *(uint8_t*)0x7fff001fee09 = t907;
    *(uint64_t*)0x7fff001fee08 = v9658;

    // 0x180c21ce5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t908;
    *(uint8_t*)0x7fff001fedb6 = t909;
    *(uint8_t*)0x7fff001fedb5 = t910;
    *(uint8_t*)0x7fff001fedb4 = t911;
    *(uint8_t*)0x7fff001fedb3 = t912;
    *(uint8_t*)0x7fff001fedb2 = t913;
    *(uint8_t*)0x7fff001fedb1 = t914;
    *(uint64_t*)0x7fff001fedb0 = v9675;

    // 0x180c21cef: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x92;

    // 0x180c21cf6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9707;

    // 0x180c21d03: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t915;
    *(uint8_t*)0x7fff001fed56 = t916;
    *(uint8_t*)0x7fff001fed55 = t917;
    *(uint8_t*)0x7fff001fed54 = t918;
    *(uint8_t*)0x7fff001fed53 = t919;
    *(uint8_t*)0x7fff001fed52 = t920;
    *(uint8_t*)0x7fff001fed51 = t921;
    *(uint64_t*)0x7fff001fed50 = v9722;

    // 0x180c21d15: movzx edx, al
    *(bytes<0>*)<sym> = t922;
    *(bytes<0>*)<sym> = t923;

    // 0x180c21d1b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t924;
    *(uint8_t*)0x7fff001fed7e = t925;
    *(uint8_t*)0x7fff001fed7d = t926;
    *(uint8_t*)0x7fff001fed7c = t927;
    *(uint8_t*)0x7fff001fed7b = t928;
    *(uint8_t*)0x7fff001fed7a = t929;
    *(uint8_t*)0x7fff001fed79 = t930;
    *(uint64_t*)0x7fff001fed78 = v9767;

    // 0x180c21d45: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t931;
    *(uint8_t*)0x7fff001fecfe = t932;
    *(uint8_t*)0x7fff001fecfd = t933;
    *(uint8_t*)0x7fff001fecfc = t934;
    *(uint8_t*)0x7fff001fecfb = t935;
    *(uint8_t*)0x7fff001fecfa = t936;
    *(uint8_t*)0x7fff001fecf9 = t937;
    *(uint64_t*)0x7fff001fecf8 = v9801;

    // 0x180c21d5f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xc7;
    *(uint8_t*)0x7fff001fecf6 = 0xf7;
    *(uint8_t*)0x7fff001fecf5 = 0x2e;
    *(uint8_t*)0x7fff001fecf4 = 0x6f;
    *(uint8_t*)0x7fff001fecf3 = 0x53;
    *(uint8_t*)0x7fff001fecf2 = 0x9c;
    *(uint8_t*)0x7fff001fecf1 = 0xc7;
    *(uint64_t*)0x7fff001fecf0 = v9822;

    // 0x180c21d69: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t938;
    *(uint8_t*)0x7fff001fed2e = t939;
    *(uint8_t*)0x7fff001fed2d = t940;
    *(uint8_t*)0x7fff001fed2c = t941;
    *(uint8_t*)0x7fff001fed2b = t942;
    *(uint8_t*)0x7fff001fed2a = t943;
    *(uint8_t*)0x7fff001fed29 = t944;
    *(uint64_t*)0x7fff001fed28 = v9841;

    // 0x180c21d74: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t945;
    *(uint8_t*)0x7fff001fed06 = t946;
    *(uint8_t*)0x7fff001fed05 = t947;
    *(uint8_t*)0x7fff001fed04 = t948;
    *(uint8_t*)0x7fff001fed03 = t949;
    *(uint8_t*)0x7fff001fed02 = t950;
    *(uint8_t*)0x7fff001fed01 = t951;
    *(uint64_t*)0x7fff001fed00 = v9854;

    // 0x180c21d82: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t952;
    *(uint8_t*)0x7fff001feda6 = t953;
    *(uint8_t*)0x7fff001feda5 = t954;
    *(uint8_t*)0x7fff001feda4 = t955;
    *(uint8_t*)0x7fff001feda3 = t956;
    *(uint8_t*)0x7fff001feda2 = t957;
    *(uint8_t*)0x7fff001feda1 = t958;
    *(uint64_t*)0x7fff001feda0 = v9867;

    // 0x180c21d90: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t959;
    *(uint8_t*)0x7fff001fedbe = t960;
    *(uint8_t*)0x7fff001fedbd = t961;
    *(uint8_t*)0x7fff001fedbc = t962;
    *(uint8_t*)0x7fff001fedbb = t963;
    *(uint8_t*)0x7fff001fedba = t964;
    *(uint8_t*)0x7fff001fedb9 = t965;
    *(uint64_t*)0x7fff001fedb8 = v9880;

    // 0x180c21d9b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t966;
    *(uint8_t*)0x7fff001fed86 = t967;
    *(uint8_t*)0x7fff001fed85 = t968;
    *(uint8_t*)0x7fff001fed84 = t969;
    *(uint8_t*)0x7fff001fed83 = t970;
    *(uint8_t*)0x7fff001fed82 = t971;
    *(uint8_t*)0x7fff001fed81 = t972;
    *(uint64_t*)0x7fff001fed80 = v9893;

    // 0x180c21da9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t973;
    *(uint8_t*)0x7fff001fed9e = t974;
    *(uint8_t*)0x7fff001fed9d = t975;
    *(uint8_t*)0x7fff001fed9c = t976;
    *(uint8_t*)0x7fff001fed9b = t977;
    *(uint8_t*)0x7fff001fed9a = t978;
    *(uint8_t*)0x7fff001fed99 = t979;
    *(uint64_t*)0x7fff001fed98 = v9906;

    // 0x180c21db7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t980;
    *(uint8_t*)0x7fff001fed66 = t981;
    *(uint8_t*)0x7fff001fed65 = t982;
    *(uint8_t*)0x7fff001fed64 = t983;
    *(uint8_t*)0x7fff001fed63 = t984;
    *(uint8_t*)0x7fff001fed62 = t985;
    *(uint8_t*)0x7fff001fed61 = t986;
    *(uint64_t*)0x7fff001fed60 = v9919;

    // 0x180c21dc5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t987;
    *(uint8_t*)0x7fff001fee06 = t988;
    *(uint8_t*)0x7fff001fee05 = t989;
    *(uint8_t*)0x7fff001fee04 = t990;
    *(uint8_t*)0x7fff001fee03 = t991;
    *(uint8_t*)0x7fff001fee02 = t992;
    *(uint8_t*)0x7fff001fee01 = t993;
    *(uint64_t*)0x7fff001fee00 = v9932;

    // 0x180c21dd0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9945;

    // 0x180c21ddb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t994;
    *(uint8_t*)0x7fff001fed8e = t995;
    *(uint8_t*)0x7fff001fed8d = t996;
    *(uint8_t*)0x7fff001fed8c = t997;
    *(uint8_t*)0x7fff001fed8b = t998;
    *(uint8_t*)0x7fff001fed8a = t999;
    *(uint8_t*)0x7fff001fed89 = t1000;
    *(uint64_t*)0x7fff001fed88 = v9958;

    // 0x180c21df3: mov dword ptr [rax + rdx], ecx
    *(uint32_t*)0x7fff001fece8 = 0x8799f134;

    // 0x180c21e16: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xab097e26f98a6447;

    // 0x180c21e6e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x38;

    // 0x180c21e87: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c21ec7: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180c21edd: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c21f38: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x53;
    *(uint8_t*)0x7fff001fed76 = 0x3c;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x49;
    *(uint8_t*)0x7fff001fed73 = 0x91;
    *(uint8_t*)0x7fff001fed72 = 0xe5;
    *(uint8_t*)0x7fff001fed71 = 0xb7;
    *(uint64_t*)0x7fff001fed70 = v10396;

    // 0x180c21f68: mov ecx, esi
    *(bytes<0>*)<sym> = t1001;

    // 0x180c21f97: mov ecx, esi
    *(bytes<0>*)<sym> = t1002;

    // 0x180c21fd6: mov ecx, esi
    *(bytes<0>*)<sym> = t1003;

    // 0x180c21fff: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t1004;
    *(uint8_t*)0x7fff001fed4e = t1005;
    *(uint8_t*)0x7fff001fed4d = t1006;
    *(uint8_t*)0x7fff001fed4c = t1007;
    *(uint8_t*)0x7fff001fed4b = t1008;
    *(uint8_t*)0x7fff001fed4a = t1009;
    *(uint8_t*)0x7fff001fed49 = t1010;
    *(uint64_t*)0x7fff001fed48 = v10417;

    // 0x180c2201c: mov ecx, esi
    *(bytes<0>*)<sym> = t1011;

    // 0x180c22065: mov ecx, esi
    *(bytes<0>*)<sym> = t1012;

    // 0x180c22081: cmp r13, rax
    *(bytes<0>*)<sym> = t1013;

    // 0x180c22088: and r9d, r14d
    *(bytes<0>*)<sym> = t1014;

    // 0x180c221ba: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd4ce4d2a5e6194f5;

    // 0x180c22216: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11172;

    // 0x180c22240: cmp qword ptr [rbp - 0x10], 0
    *(bytes<0>*)<sym> = v9634;

    // 0x180c22272: mov ecx, esi
    *(bytes<0>*)<sym> = t1015;

    // 0x180c22277: movzx eax, al
    *(bytes<0>*)<sym> = t1016;
    *(bytes<0>*)<sym> = t1017;

    // 0x180c2227e: and r15d, eax
    *(bytes<0>*)<sym> = t1018;

    // 0x180c222cd: mov ecx, eax
    *(bytes<0>*)<sym> = t1019;

    // 0x180c222e0: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t1020;
    *(uint8_t*)0x7fff001fedee = t1021;
    *(uint8_t*)0x7fff001feded = t1022;
    *(uint8_t*)0x7fff001fedec = t1023;
    *(uint8_t*)0x7fff001fedeb = t1024;
    *(uint8_t*)0x7fff001fedea = t1025;
    *(uint8_t*)0x7fff001fede9 = t1026;
    *(uint64_t*)0x7fff001fede8 = v11497;

    // 0x180c22342: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1027;
    *(uint8_t*)0x7fff001fedc6 = t1028;
    *(uint8_t*)0x7fff001fedc5 = t1029;
    *(uint8_t*)0x7fff001fedc4 = t1030;
    *(uint8_t*)0x7fff001fedc3 = t1031;
    *(uint8_t*)0x7fff001fedc2 = t1032;
    *(uint8_t*)0x7fff001fedc1 = t1033;
    *(uint64_t*)0x7fff001fedc0 = v11617;

    // 0x180c2236f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1034;
    *(uint8_t*)0x7fff001fedfe = t1035;
    *(uint8_t*)0x7fff001fedfd = t1036;
    *(uint8_t*)0x7fff001fedfc = t1037;
    *(uint8_t*)0x7fff001fedfb = t1038;
    *(uint8_t*)0x7fff001fedfa = t1039;
    *(uint8_t*)0x7fff001fedf9 = t1040;
    *(uint64_t*)0x7fff001fedf8 = v11662;

    // 0x180c22392: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1041;
    *(uint8_t*)0x7fff001fee0e = t1042;
    *(uint8_t*)0x7fff001fee0d = t1043;
    *(uint8_t*)0x7fff001fee0c = t1044;
    *(uint8_t*)0x7fff001fee0b = t1045;
    *(uint8_t*)0x7fff001fee0a = t1046;
    *(uint8_t*)0x7fff001fee09 = t1047;
    *(uint64_t*)0x7fff001fee08 = v11709;

    // 0x180c223b8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11756;

    // 0x180c223fd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t1048;
    *(uint8_t*)0x7fff001fedae = t1049;
    *(uint8_t*)0x7fff001fedad = t1050;
    *(uint8_t*)0x7fff001fedac = t1051;
    *(uint8_t*)0x7fff001fedab = t1052;
    *(uint8_t*)0x7fff001fedaa = t1053;
    *(uint8_t*)0x7fff001feda9 = t1054;
    *(uint64_t*)0x7fff001feda8 = v11876;

    // 0x180c22440: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11820;

    // 0x180c22451: mov eax, r9d
    *(bytes<0>*)<sym> = t1055;

    // 0x180c22471: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t1056;
    *(uint8_t*)0x7fff001feda6 = t1057;
    *(uint8_t*)0x7fff001feda5 = t1058;
    *(uint8_t*)0x7fff001feda4 = t1059;
    *(uint8_t*)0x7fff001feda3 = t1060;
    *(uint8_t*)0x7fff001feda2 = t1061;
    *(uint8_t*)0x7fff001feda1 = t1062;
    *(uint64_t*)0x7fff001feda0 = v12036;

    // 0x180c2249f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1063;
    *(uint8_t*)0x7fff001fedde = t1064;
    *(uint8_t*)0x7fff001feddd = t1065;
    *(uint8_t*)0x7fff001feddc = t1066;
    *(uint8_t*)0x7fff001feddb = t1067;
    *(uint8_t*)0x7fff001fedda = t1068;
    *(uint8_t*)0x7fff001fedd9 = t1069;
    *(uint64_t*)0x7fff001fedd8 = v12010;

    // 0x180c224aa: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t1070;
    *(uint8_t*)0x7fff001fed8e = t1071;
    *(uint8_t*)0x7fff001fed8d = t1072;
    *(uint8_t*)0x7fff001fed8c = t1073;
    *(uint8_t*)0x7fff001fed8b = t1074;
    *(uint8_t*)0x7fff001fed8a = t1075;
    *(uint8_t*)0x7fff001fed89 = t1076;
    *(uint64_t*)0x7fff001fed88 = v12118;

    // 0x180c224c5: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t1077;

    // 0x180c224c8: add ecx, 0xedbe6bf1
    *(bytes<0>*)<sym> = t1078;

    // 0x180c224e5: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t1079;
    *(uint8_t*)0x7fff001fee16 = t1080;
    *(uint8_t*)0x7fff001fee15 = t1081;
    *(uint8_t*)0x7fff001fee14 = t1082;
    *(uint8_t*)0x7fff001fee13 = t1083;
    *(uint8_t*)0x7fff001fee12 = t1084;
    *(uint8_t*)0x7fff001fee11 = t1085;
    *(uint64_t*)0x7fff001fee10 = v12190;

    // 0x180c22505: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t1086;
    *(uint8_t*)0x7fff001fed86 = t1087;
    *(uint8_t*)0x7fff001fed85 = t1088;
    *(uint8_t*)0x7fff001fed84 = t1089;
    *(uint8_t*)0x7fff001fed83 = t1090;
    *(uint8_t*)0x7fff001fed82 = t1091;
    *(uint8_t*)0x7fff001fed81 = t1092;
    *(uint64_t*)0x7fff001fed80 = v12221;

    // 0x180c2256d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12295;

    // 0x180c22577: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12316;

    // 0x180c22585: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t1093;
    *(uint8_t*)0x7fff001fede6 = t1094;
    *(uint8_t*)0x7fff001fede5 = t1095;
    *(uint8_t*)0x7fff001fede4 = t1096;
    *(uint8_t*)0x7fff001fede3 = t1097;
    *(uint8_t*)0x7fff001fede2 = t1098;
    *(uint8_t*)0x7fff001fede1 = t1099;
    *(uint64_t*)0x7fff001fede0 = v12335;

    // 0x180c22591: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t1100;
    *(uint8_t*)0x7fff001fed6e = t1101;
    *(uint8_t*)0x7fff001fed6d = t1102;
    *(uint8_t*)0x7fff001fed6c = t1103;
    *(uint8_t*)0x7fff001fed6b = t1104;
    *(uint8_t*)0x7fff001fed6a = t1105;
    *(uint8_t*)0x7fff001fed69 = t1106;
    *(uint64_t*)0x7fff001fed68 = v12354;

    // 0x180c225ac: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180c225f7: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c225fe: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x1222380;

    // 0x180c22634: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c22644: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c22658: cmp eax, edx
    *(bytes<0>*)<sym> = 0x1ef0fc1;

    // 0x180c226d4: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xff326380;

    // 0x180c226fb: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1d602b6;

    // 0x180c22708: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffd602b6;

    // 0x180c2273b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t1107;
    *(uint8_t*)0x7fff001fedb6 = t1108;
    *(uint8_t*)0x7fff001fedb5 = t1109;
    *(uint8_t*)0x7fff001fedb4 = t1110;
    *(uint8_t*)0x7fff001fedb3 = t1111;
    *(uint8_t*)0x7fff001fedb2 = t1112;
    *(uint8_t*)0x7fff001fedb1 = t1113;
    *(uint64_t*)0x7fff001fedb0 = v12991;

    // 0x180c22742: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1114;
    *(uint8_t*)0x7fff001fee26 = t1115;
    *(uint8_t*)0x7fff001fee25 = t1116;
    *(uint8_t*)0x7fff001fee24 = t1117;
    *(uint8_t*)0x7fff001fee23 = t1118;
    *(uint8_t*)0x7fff001fee22 = t1119;
    *(uint8_t*)0x7fff001fee21 = t1120;
    *(uint64_t*)0x7fff001fee20 = v13006;

    // 0x180c22757: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t1121;
    *(uint8_t*)0x7fff001fedbe = t1122;
    *(uint8_t*)0x7fff001fedbd = t1123;
    *(uint8_t*)0x7fff001fedbc = t1124;
    *(uint8_t*)0x7fff001fedbb = t1125;
    *(uint8_t*)0x7fff001fedba = t1126;
    *(uint8_t*)0x7fff001fedb9 = t1127;
    *(uint64_t*)0x7fff001fedb8 = v13029;

    // 0x180c2279a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2279f: cmp ecx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x5a48c7;

    // 0x180c227de: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c227ec: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2280a: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001fecef = t1128;
    *(uint8_t*)0x7fff001fecee = t1129;
    *(uint8_t*)0x7fff001feced = t1130;
    *(uint8_t*)0x7fff001fecec = t1131;
    *(uint8_t*)0x7fff001feceb = t1132;
    *(uint8_t*)0x7fff001fecea = t1133;
    *(uint8_t*)0x7fff001fece9 = t1134;
    *(uint64_t*)0x7fff001fece8 = v13298;

    // 0x180c22813: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0xdac1e8;

    // 0x180c22834: imul eax, edi
    *(bytes<0>*)<sym> = t1135;

    // 0x180c22853: imul ecx, edi
    *(bytes<0>*)<sym> = t1136;

    // 0x180c22856: add ecx, eax
    *(bytes<0>*)<sym> = t1137;

    // 0x180c2285f: lea edx, [rcx - 0x429009]
    *(bytes<0>*)<sym> = t1138;

    // 0x180c22865: and edx, ebx
    *(bytes<0>*)<sym> = t1139;

    // 0x180c22873: cmp edx, 0xbd6ff7
    *(bytes<0>*)<sym> = t1140;

    // 0x180c2287c: add eax, ecx
    *(bytes<0>*)<sym> = t1141;

    // 0x180c22883: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t1142;

    // 0x180c22886: and ebx, edi
    *(bytes<0>*)<sym> = t1143;

    // 0x180c22895: test eax, 0xffffff
    *(bytes<0>*)<sym> = t1144;

    // 0x180c2289e: and edi, ecx
    *(bytes<0>*)<sym> = t1145;

    // 0x180c228a2: cmp ebx, esi
    *(bytes<0>*)<sym> = t1146;

    // 0x180c228af: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t1147;
    *(uint8_t*)0x7fff001fee46 = t1148;
    *(uint8_t*)0x7fff001fee45 = t1149;
    *(uint8_t*)0x7fff001fee44 = t1150;
    *(uint8_t*)0x7fff001fee43 = t1151;
    *(uint8_t*)0x7fff001fee42 = t1152;
    *(uint8_t*)0x7fff001fee41 = t1153;
    *(uint64_t*)0x7fff001fee40 = v13567;

    // 0x180c228b7: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1154;
    *(uint8_t*)0x7fff001fee7e = t1155;
    *(uint8_t*)0x7fff001fee7d = t1156;
    *(uint8_t*)0x7fff001fee7c = t1157;
    *(uint8_t*)0x7fff001fee7b = t1158;
    *(uint8_t*)0x7fff001fee7a = t1159;
    *(uint8_t*)0x7fff001fee79 = t1160;
    *(uint64_t*)0x7fff001fee78 = v13580;

    // 0x180c228c3: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t1161;
    *(uint8_t*)0x7fff001feebe = t1162;
    *(uint8_t*)0x7fff001feebd = t1163;
    *(uint8_t*)0x7fff001feebc = t1164;
    *(uint8_t*)0x7fff001feebb = t1165;
    *(uint8_t*)0x7fff001feeba = t1166;
    *(uint8_t*)0x7fff001feeb9 = t1167;
    *(uint64_t*)0x7fff001feeb8 = v13593;

    // 0x180c228cf: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1168;
    *(uint8_t*)0x7fff001feec6 = t1169;
    *(uint8_t*)0x7fff001feec5 = t1170;
    *(uint8_t*)0x7fff001feec4 = t1171;
    *(uint8_t*)0x7fff001feec3 = t1172;
    *(uint8_t*)0x7fff001feec2 = t1173;
    *(uint8_t*)0x7fff001feec1 = t1174;
    *(uint64_t*)0x7fff001feec0 = v13606;

    // 0x180c228de: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t1175;
    *(uint8_t*)0x7fff001feee6 = t1176;
    *(uint8_t*)0x7fff001feee5 = t1177;
    *(uint8_t*)0x7fff001feee4 = t1178;
    *(uint8_t*)0x7fff001feee3 = t1179;
    *(uint8_t*)0x7fff001feee2 = t1180;
    *(uint8_t*)0x7fff001feee1 = t1181;
    *(uint64_t*)0x7fff001feee0 = v13619;

    // 0x180c228ed: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t1182;
    *(uint8_t*)0x7fff001feefe = t1183;
    *(uint8_t*)0x7fff001feefd = t1184;
    *(uint8_t*)0x7fff001feefc = t1185;
    *(uint8_t*)0x7fff001feefb = t1186;
    *(uint8_t*)0x7fff001feefa = t1187;
    *(uint8_t*)0x7fff001feef9 = t1188;
    *(uint64_t*)0x7fff001feef8 = v13632;

    // 0x180c228f9: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t1189;
    *(uint8_t*)0x7fff001fef0e = t1190;
    *(uint8_t*)0x7fff001fef0d = t1191;
    *(uint8_t*)0x7fff001fef0c = t1192;
    *(uint8_t*)0x7fff001fef0b = t1193;
    *(uint8_t*)0x7fff001fef0a = t1194;
    *(uint8_t*)0x7fff001fef09 = t1195;
    *(uint64_t*)0x7fff001fef08 = v13645;

    // 0x180c22908: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1196;
    *(uint8_t*)0x7fff001fef36 = t1197;
    *(uint8_t*)0x7fff001fef35 = t1198;
    *(uint8_t*)0x7fff001fef34 = t1199;
    *(uint8_t*)0x7fff001fef33 = t1200;
    *(uint8_t*)0x7fff001fef32 = t1201;
    *(uint8_t*)0x7fff001fef31 = t1202;
    *(uint64_t*)0x7fff001fef30 = v13658;

    // 0x180c22917: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1203;
    *(uint8_t*)0x7fff001fef3e = t1204;
    *(uint8_t*)0x7fff001fef3d = t1205;
    *(uint8_t*)0x7fff001fef3c = t1206;
    *(uint8_t*)0x7fff001fef3b = t1207;
    *(uint8_t*)0x7fff001fef3a = t1208;
    *(uint8_t*)0x7fff001fef39 = t1209;
    *(uint64_t*)0x7fff001fef38 = v13671;

    // 0x180c22923: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1210;
    *(uint8_t*)0x7fff001fef66 = t1211;
    *(uint8_t*)0x7fff001fef65 = t1212;
    *(uint8_t*)0x7fff001fef64 = t1213;
    *(uint8_t*)0x7fff001fef63 = t1214;
    *(uint8_t*)0x7fff001fef62 = t1215;
    *(uint8_t*)0x7fff001fef61 = t1216;
    *(uint64_t*)0x7fff001fef60 = v13684;

    // 0x180c2292e: or eax, edi
    *(bytes<0>*)<sym> = t1217;

    // 0x180c22930: add eax, r9d
    *(bytes<0>*)<sym> = t1218;

    // 0x180c22933: add eax, 0x1517
    *(bytes<0>*)<sym> = t1219;

    // 0x180c22979: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t1220;
    *(uint8_t*)0x7fff001fefb6 = t1221;
    *(uint8_t*)0x7fff001fefb5 = t1222;
    *(uint8_t*)0x7fff001fefb4 = t1223;
    *(uint8_t*)0x7fff001fefb3 = t1224;
    *(uint8_t*)0x7fff001fefb2 = t1225;
    *(uint8_t*)0x7fff001fefb1 = t1226;
    *(uint64_t*)0x7fff001fefb0 = v13811;

    // 0x180c22a1e: mov qword ptr [r12 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t1227;
    *(uint8_t*)0x7fff001fefbe = t1228;
    *(uint8_t*)0x7fff001fefbd = t1229;
    *(uint8_t*)0x7fff001fefbc = t1230;
    *(uint8_t*)0x7fff001fefbb = t1231;
    *(uint8_t*)0x7fff001fefba = t1232;
    *(uint8_t*)0x7fff001fefb9 = t1233;
    *(uint64_t*)0x7fff001fefb8 = v13983;

    // 0x180c22a3b: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1234;
    *(uint8_t*)0x7fff001fefde = t1235;
    *(uint8_t*)0x7fff001fefdd = t1236;
    *(uint8_t*)0x7fff001fefdc = t1237;
    *(uint8_t*)0x7fff001fefdb = t1238;
    *(uint8_t*)0x7fff001fefda = t1239;
    *(uint8_t*)0x7fff001fefd9 = t1240;
    *(uint64_t*)0x7fff001fefd8 = v14012;

    // 0x1803cac99: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x1803cac9e;

    // 0x1803caca6: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x1803caca8;

    // 0x1517096e31bd6ff7: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1241;
    *(uint8_t*)0x1517096e31bd6ff7 = t1241;

    // 0x1517096e31bd6ff9: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1242;
    *(uint8_t*)0x1517096e31bd6ff7 = t1242;

    // 0x1517096e31bd6ffb: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1243;
    *(uint8_t*)0x1517096e31bd6ff7 = t1243;

    // 0x1517096e31bd6ffd: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1244;
    *(uint8_t*)0x1517096e31bd6ff7 = t1244;

    // 0x1517096e31bd6fff: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1245;
    *(uint8_t*)0x1517096e31bd6ff7 = t1245;

    // 0x1517096e31bd7001: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1246;
    *(uint8_t*)0x1517096e31bd6ff7 = t1246;

    // 0x1517096e31bd7003: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1247;
    *(uint8_t*)0x1517096e31bd6ff7 = t1247;

    // 0x1517096e31bd7005: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1248;
    *(uint8_t*)0x1517096e31bd6ff7 = t1248;

    // 0x1517096e31bd7007: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1249;
    *(uint8_t*)0x1517096e31bd6ff7 = t1249;

    // 0x1517096e31bd7009: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1250;
    *(uint8_t*)0x1517096e31bd6ff7 = t1250;

    // 0x1517096e31bd700b: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1251;
    *(uint8_t*)0x1517096e31bd6ff7 = t1251;

    // 0x1517096e31bd700d: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1252;
    *(uint8_t*)0x1517096e31bd6ff7 = t1252;

    // 0x1517096e31bd700f: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1253;
    *(uint8_t*)0x1517096e31bd6ff7 = t1253;

    // 0x1517096e31bd7011: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1254;
    *(uint8_t*)0x1517096e31bd6ff7 = t1254;

    // 0x1517096e31bd7013: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1255;
    *(uint8_t*)0x1517096e31bd6ff7 = t1255;

    // 0x1517096e31bd7015: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1256;
    *(uint8_t*)0x1517096e31bd6ff7 = t1256;

    // 0x1517096e31bd7017: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1257;
    *(uint8_t*)0x1517096e31bd6ff7 = t1257;

    // 0x1517096e31bd7019: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1258;
    *(uint8_t*)0x1517096e31bd6ff7 = t1258;

    // 0x1517096e31bd701b: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1259;
    *(uint8_t*)0x1517096e31bd6ff7 = t1259;

    // 0x1517096e31bd701d: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1260;
    *(uint8_t*)0x1517096e31bd6ff7 = t1260;

    // 0x1517096e31bd701f: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1261;
    *(uint8_t*)0x1517096e31bd6ff7 = t1261;

    // 0x1517096e31bd7021: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1262;
    *(uint8_t*)0x1517096e31bd6ff7 = t1262;

    // 0x1517096e31bd7023: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1263;
    *(uint8_t*)0x1517096e31bd6ff7 = t1263;

    // 0x1517096e31bd7025: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1264;
    *(uint8_t*)0x1517096e31bd6ff7 = t1264;

    // 0x1517096e31bd7027: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1265;
    *(uint8_t*)0x1517096e31bd6ff7 = t1265;

    // 0x1517096e31bd7029: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1266;
    *(uint8_t*)0x1517096e31bd6ff7 = t1266;

    // 0x1517096e31bd702b: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1267;
    *(uint8_t*)0x1517096e31bd6ff7 = t1267;

    // 0x1517096e31bd702d: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1268;
    *(uint8_t*)0x1517096e31bd6ff7 = t1268;

    // 0x1517096e31bd702f: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1269;
    *(uint8_t*)0x1517096e31bd6ff7 = t1269;

    // 0x1517096e31bd7031: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1270;
    *(uint8_t*)0x1517096e31bd6ff7 = t1270;

    // 0x1517096e31bd7033: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1271;
    *(uint8_t*)0x1517096e31bd6ff7 = t1271;

    // 0x1517096e31bd7035: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1272;
    *(uint8_t*)0x1517096e31bd6ff7 = t1272;

    // 0x1517096e31bd7037: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1273;
    *(uint8_t*)0x1517096e31bd6ff7 = t1273;

    // 0x1517096e31bd7039: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1274;
    *(uint8_t*)0x1517096e31bd6ff7 = t1274;

    // 0x1517096e31bd703b: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1275;
    *(uint8_t*)0x1517096e31bd6ff7 = t1275;

    // 0x1517096e31bd703d: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1276;
    *(uint8_t*)0x1517096e31bd6ff7 = t1276;

    // 0x1517096e31bd703f: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1277;
    *(uint8_t*)0x1517096e31bd6ff7 = t1277;

    // 0x1517096e31bd7041: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1278;
    *(uint8_t*)0x1517096e31bd6ff7 = t1278;

    // 0x1517096e31bd7043: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1279;
    *(uint8_t*)0x1517096e31bd6ff7 = t1279;

    // 0x1517096e31bd7045: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1280;
    *(uint8_t*)0x1517096e31bd6ff7 = t1280;

    // 0x1517096e31bd7047: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1281;
    *(uint8_t*)0x1517096e31bd6ff7 = t1281;
```
