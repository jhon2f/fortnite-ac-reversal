# Devirtualized pseudocode — chain bdll_180409ce7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180409ce7` |
| seed | `0xc7b4575d3a32cac4` |
| insns_emulated | `4000` |
| expected_insns | `2208` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1517096e31bd7d7b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2027 |
| raw mem_writes | 5503 |
| stmts after lifting | 4150 |
| constant-only writes before fold | 1973 |
| constant-only writes after fold  | 1973 |
| byte-stores coalesced | 212 |
| stmts killed by DCE | 1465 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.38 |

## Final register state (meta.final_regs)

```
   rax = 0x1517096e31bd6ff7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1517096e31bd7d7d
```

## CSE common sub-expressions

```
    t1 = (v2920 ^ v2918)
    t2 = (v2922 * v2918)
    t3 = (v2933 >> 0x3c)
    t4 = (v2942 >> 0x16)
    t5 = zext<?>(v2953)
    t6 = (v2946 >> (zext<64>(extract<7:0>(v2935)) & 0x3f))
    t7 = (v2956 ^ v2929)
    t8 = (v2963 * v2918)
    t9 = (v2978 ^ v2976)
   t10 = (v2982 * v2976)
   t11 = (v2993 >> 0x3c)
   t12 = (v3002 >> 0x16)
   t13 = zext<?>(v3013)
   t14 = (v3006 >> (zext<64>(extract<7:0>(v2995)) & 0x3f))
   t15 = (v3016 ^ v2989)
   t16 = (v3023 * v2976)
   t17 = (v3030 ^ v2974)
   t18 = (v3043 ^ v3034)
   t19 = (v3054 ^ v3052)
   t20 = (v3069 * v3052)
   t21 = (v3080 >> 0x3c)
   t22 = (v3089 >> 0x16)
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
   t34 = (v3192 >> 0x16)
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
   t47 = (v5561 >> 0x16)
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
   t59 = (v6095 - v5796)
   t60 = (v6324 - v5796)
   t61 = (v6326 - v6124)
   t62 = (v6406 + v6334)
   t63 = (v6097 - v6120)
   t64 = (v6791 - v5796)
   t65 = (v6793 - v6801)
   t66 = (v6827 + v6819)
   t67 = (v5796 + v3241)
   t68 = (v6837 + v6801)
   t69 = (v6869 + v6861)
   t70 = (v6937 - v6716)
   t71 = (v6992 + v6716)
   t72 = (v7015 - v7017)
   t73 = (v7079 + v7017)
   t74 = zext<?>(v7104)
   t75 = zext<?>(v7107)
   t76 = zext<?>(v7115)
   t77 = zext<?>(v7118)
   t78 = zext<?>(v7126)
   t79 = zext<?>(v7135)
   t80 = zext<?>(v7138)
   t81 = zext<?>(v7146)
   t82 = zext<?>(v7155)
   t83 = zext<?>(v7158)
   t84 = zext<?>(v7167)
   t85 = (v7175 >> 0x1c)
   t86 = zext<?>(v7184)
   t87 = zext<?>(v7187)
   t88 = (v7195 >> 0x1b)
   t89 = zext<?>(v7204)
   t90 = concat(0x0, (((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v7237)
   t92 = zext<?>(v7248)
   t93 = zext<?>(v7257)
   t94 = (v7258 << 0x1c)
   t95 = (v7168 | v7268)
   t96 = zext<?>(v7282)
   t97 = (v7290 >> 0x38)
   t98 = (v7299 >> 0x37)
   t99 = concat(extract<63:8>(v7301), (extract<7:0>(v7301) & 0x42))
  t100 = zext<?>(v7315)
  t101 = concat(extract<63:8>(v7283), (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v7333)
  t103 = zext<?>(v7342)
  t104 = concat(extract<63:8>(v7343), ((v7356 == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, ((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)))
  t106 = concat(0x0, (((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)))
  t107 = concat(0x0, ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42)))
  t108 = concat(extract<63:8>(v7292), (extract<7:0>(v7292) + zext<?>(v7383)))
  t109 = concat(extract<63:8>(v7292), ((extract<7:0>(v7292) + zext<?>(v7383)) - ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42))))
  t110 = concat(extract<63:8>(v7292), (((extract<7:0>(v7292) + zext<?>(v7383)) - ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42))) + 0x21))
  t111 = zext<?>(v7414)
  t112 = (v7415 << 0x38)
  t113 = (v7275 & v7424)
  t114 = (v7426 | v7417)
  t115 = (v7444 - v7433)
  t116 = (v7459 + v7451)
  t117 = (v7477 - v7433)
  t118 = (v7471 + v7433)
  t119 = (v7479 - v7471)
  t120 = (v7506 + v7487)
  t121 = (v7518 + v3343)
  t122 = (v7520 - v7530)
  t123 = (v7556 + v7542)
  t124 = (v7583 - v7574)
  t125 = (v7593 + v7585)
  t126 = (v7609 + v7603)
  t127 = (v7625 - v6935)
  t128 = (v7635 + v6935)
  t129 = (v7658 * v7660)
  t130 = (v7680 >> 0x1c)
  t131 = zext<?>(v7689)
  t132 = zext<?>(v7694)
  t133 = zext<?>(v7704)
  t134 = zext<?>(v7707)
  t135 = zext<?>(v7717)
  t136 = zext<?>(v7726)
  t137 = zext<?>(v7734)
  t138 = (v7718 << 0x1c)
  t139 = zext<?>(v7749)
  t140 = zext<?>(v7752)
  t141 = (v7753 | v7742)
  t142 = zext<?>(v7767)
  t143 = (v7678 >> 0x38)
  t144 = zext<?>(v7782)
  t145 = concat(extract<63:8>(v7790), (extract<7:0>(v7782) & extract<7:0>(v7775)))
  t146 = concat(extract<63:8>(v7783), ((extract<7:0>(v7782) + extract<7:0>(v7775)) + zext<?>(v7801)))
  t147 = concat(extract<63:8>(v7783), (((extract<7:0>(v7782) + extract<7:0>(v7775)) + zext<?>(v7801)) - ((extract<7:0>(v7782) & extract<7:0>(v7775)) + zext<?>(v7817))))
  t148 = (v7760 & v7929)
  t149 = zext<?>(v7939)
  t150 = (v7940 << 0x38)
  t151 = (v7931 | v7942)
  t152 = (v7956 * v7958)
  t153 = (v7958 - v7949)
  t154 = (v7960 - v7949)
  t155 = (v7976 - v7972)
  t156 = (v7998 + v7949)
  t157 = (v8142 + v8144)
  t158 = (v8148 - v8146)
  t159 = (v8144 + v8167)
  t160 = (v8179 - v8171)
  t161 = (v8191 + v8181)
  t162 = (v8167 + v8146)
  t163 = (v6784 - v8221)
  t164 = (v8237 - v8213)
  t165 = (v8259 + v8251)
  t166 = (v8277 + v8269)
  t167 = (v8385 * v3259)
  t168 = (v8391 + v8387)
  t169 = (v8387 - v8401)
  t170 = (v8405 + v8413)
  t171 = (v8405 - v8417)
  t172 = (v8429 + v8421)
  t173 = (v8413 + v8443)
  t174 = (v8471 + v8463)
  t175 = (v8401 + v3283)
  t176 = (v8485 + v8417)
  t177 = (v8525 + v8517)
  t178 = (v8527 + v7825)
  t179 = (v8838 * v8797)
  t180 = (v8846 ^ v8844)
  t181 = (v8850 * v8844)
  t182 = (v8861 >> 0x3c)
  t183 = (v8870 >> 0x34)
  t184 = zext<?>(v8881)
  t185 = (v8874 >> (zext<64>(extract<7:0>(v8863)) & 0x3f))
  t186 = (v8884 ^ v8857)
  t187 = (v8891 * v8844)
  t188 = (v8906 ^ v8904)
  t189 = (v8910 * v8904)
  t190 = (v8921 >> 0x3c)
  t191 = (v8930 >> 0x34)
  t192 = zext<?>(v8941)
  t193 = (v8934 >> (zext<64>(extract<7:0>(v8923)) & 0x3f))
  t194 = (v8944 ^ v8917)
  t195 = (v8951 * v8904)
  t196 = (v8958 ^ v8902)
  t197 = (v8969 ^ v8962)
  t198 = (v8991 ^ v8989)
  t199 = (v9004 * v8989)
  t200 = (v9015 >> 0x3c)
  t201 = (v9024 >> 0x34)
  t202 = zext<?>(v9042)
  t203 = (v9035 >> (zext<64>(extract<7:0>(v9017)) & 0x3f))
  t204 = (v9045 ^ v9011)
  t205 = (v9052 * v8989)
  t206 = (v9059 ^ v8902)
  t207 = (v9081 ^ v9063)
  t208 = (v9103 ^ v9101)
  t209 = (v9105 * v9101)
  t210 = (v9116 >> 0x3c)
  t211 = (v9125 >> 0x34)
  t212 = zext<?>(v9136)
  t213 = (v9129 >> (zext<64>(extract<7:0>(v9118)) & 0x3f))
  t214 = (v9139 ^ v9112)
  t215 = (v9146 * v9101)
  t216 = (v9153 ^ v8902)
  t217 = (v9184 ^ v9177)
  t218 = concat(0x0, ((v9198 == 1) ? 0x1 : 0x0))
  t219 = (v9217 ^ v9215)
  t220 = (v9221 * v9215)
  t221 = (v9232 >> 0x3c)
  t222 = (v9258 >> 0x20)
  t223 = zext<?>(v9269)
  t224 = (v9262 >> (zext<64>(extract<7:0>(v9234)) & 0x3f))
  t225 = (v9281 ^ v9279)
  t226 = (v9283 * v9279)
  t227 = (v9294 >> 0x3c)
  t228 = (v9303 >> 0x20)
  t229 = zext<?>(v9314)
  t230 = (v9307 >> (zext<64>(extract<7:0>(v9296)) & 0x3f))
  t231 = (v9272 ^ v9228)
  t232 = (v9324 * v9215)
  t233 = (v9317 ^ v9290)
  t234 = (v9335 * v9279)
  t235 = (v9342 ^ v9331)
  t236 = (v9359 ^ v9355)
  t237 = (v9361 * v9355)
  t238 = (v9372 >> 0x3c)
  t239 = (v9381 >> 0x20)
  t240 = zext<?>(v9398)
  t241 = (v9391 >> (zext<64>(extract<7:0>(v9374)) & 0x3f))
  t242 = (v9408 ^ v9346)
  t243 = (v9401 ^ v9368)
  t244 = (v9417 * v9355)
  t245 = (v9424 ^ v9353)
  t246 = (v9448 ^ v9428)
  t247 = (v9450 | v9410)
  t248 = concat(extract<63:8>(v9353), ((v9508 == 1) ? 0x1 : 0x0))
  t249 = (v9514 ^ v9512)
  t250 = (v9529 * v9512)
  t251 = (v9540 >> 0x3c)
  t252 = (v9549 >> 0x20)
  t253 = zext<?>(v9560)
  t254 = (v9553 >> (zext<64>(extract<7:0>(v9542)) & 0x3f))
  t255 = (v9563 ^ v9536)
  t256 = (v9570 * v9512)
  t257 = concat(extract<63:8>(v9353), (((v9508 == 1) ? 0x1 : 0x0) & 0x1))
  t258 = (v9577 ^ v9435)
  t259 = concat(0x0, ((v9603 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v9610)
  t261 = zext<?>(v9613)
  t262 = (v9632 | v8971)
  t263 = (v9656 * v9654)
  t264 = (v9673 + v9658)
  t265 = (v9720 | v9707)
  t266 = (v9193 | v9634)
  t267 = concat(0x0, ((v9745 == 0) ? 0x1 : 0x0))
  t268 = concat(0x0, (((v9745 == 0) ? 0x1 : 0x0) & 0x92))
  t269 = zext<?>(v9764)
  t270 = (v9765 | v9722)
  t271 = (v9785 * v9767)
  t272 = (v9791 + v9787)
  t273 = (v9793 * v2054)
  t274 = (v9516 - v9984)
  t275 = (v9654 ^ v10415)
  t276 = (v10419 * v10415)
  t277 = (v10430 >> 0x3c)
  t278 = (v10454 >> 0x10)
  t279 = zext<?>(v10465)
  t280 = (v10458 >> (zext<64>(extract<7:0>(v10432)) & 0x3f))
  t281 = (v10468 ^ v10426)
  t282 = (v10475 * v10415)
  t283 = (v10488 ^ v10486)
  t284 = (v10490 * v10486)
  t285 = (v10501 >> 0x3c)
  t286 = (v10510 >> 0x10)
  t287 = zext<?>(v10521)
  t288 = (v10514 >> (zext<64>(extract<7:0>(v10503)) & 0x3f))
  t289 = (v10524 ^ v10497)
  t290 = (v10531 * v10486)
  t291 = (v10482 ^ v10538)
  t292 = (v10549 + v10542)
  t293 = (v10561 ^ v10559)
  t294 = (v10563 * v10559)
  t295 = (v10574 >> 0x3c)
  t296 = (v10583 >> 0x10)
  t297 = zext<?>(v10594)
  t298 = (v10587 >> (zext<64>(extract<7:0>(v10576)) & 0x3f))
  t299 = (v10597 ^ v10570)
  t300 = (v10604 * v10559)
  t301 = (v10611 ^ v10538)
  t302 = (v10622 ^ v10615)
  t303 = (v10633 ^ v10631)
  t304 = (v10646 * v10631)
  t305 = (v10657 >> 0x3c)
  t306 = (v10666 >> 0x10)
  t307 = zext<?>(v10677)
  t308 = (v10670 >> (zext<64>(extract<7:0>(v10659)) & 0x3f))
  t309 = (v10680 ^ v10653)
  t310 = (v10687 * v10631)
  t311 = (v10694 ^ v10538)
  t312 = (v10705 ^ v10698)
  t313 = (v10707 | v10624)
  t314 = concat(0x0, ((v10726 == 1) ? 0x1 : 0x0))
  t315 = (v10732 ^ v10730)
  t316 = (v10734 * v10730)
  t317 = (v10745 >> 0x3c)
  t318 = (v10754 >> 0x10)
  t319 = zext<?>(v10765)
  t320 = (v10758 >> (zext<64>(extract<7:0>(v10747)) & 0x3f))
  t321 = (v10768 ^ v10741)
  t322 = (v10775 * v10730)
  t323 = (v10782 ^ v10538)
  t324 = concat(0x0, ((v10808 == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v10812)
  t326 = (v10813 * v10551)
  t327 = (v11053 - v10896)
  t328 = (v11063 + v10896)
  t329 = (v11232 - v11239)
  t330 = (v11255 + v11247)
  t331 = (v11301 - v11280)
  t332 = concat(0x0, ((v11325 == 1) ? 0x1 : 0x0))
  t333 = concat(0x0, (((v11325 == 1) ? 0x1 : 0x0) & 0x1))
  t334 = (v11338 ^ v11336)
  t335 = (v11340 * v11336)
  t336 = (v11351 >> 0x3c)
  t337 = (v11360 >> 0x34)
  t338 = zext<?>(v11371)
  t339 = (v11364 >> (zext<64>(extract<7:0>(v11353)) & 0x3f))
  t340 = zext<?>(v11382)
  t341 = zext<?>(v11387)
  t342 = (v11374 ^ v11347)
  t343 = (v11395 * v11336)
  t344 = (v11402 ^ v8902)
  t345 = (v11406 - v11280)
  t346 = (v11413 - v11313)
  t347 = (v11429 + v11421)
  t348 = (v11441 ^ v11439)
  t349 = (v11443 * v11439)
  t350 = (v11454 >> 0x3c)
  t351 = concat(extract<63:8>(v11450), 0x20)
  t352 = (v11463 >> 0x20)
  t353 = zext<?>(v11476)
  t354 = (v11469 >> (zext<64>(extract<7:0>(v11456)) & 0x3f))
  t355 = (v11479 ^ v11465)
  t356 = (v11486 * v11439)
  t357 = (v11493 ^ v9353)
  t358 = (v11431 * v11388)
  t359 = (v11313 + v11515)
  t360 = (v11519 + v11280)
  t361 = (v11529 - v11280)
  t362 = (v11531 - v11313)
  t363 = (v11539 - v11515)
  t364 = (v11555 - v11521)
  t365 = (v11547 - v11565)
  t366 = (v11577 + v11569)
  t367 = (v11521 + v9841)
  t368 = (v11587 + v11565)
  t369 = (v11603 + v11595)
  t370 = (v11579 * v9614)
  t371 = (v11605 + v11613)
  t372 = (v11649 * v9675)
  t373 = (v11660 * v10417)
  t374 = (v11677 + v9919)
  t375 = (v11679 - v11656)
  t376 = (v11656 + v11662)
  t377 = (v11687 * v11703)
  t378 = (v11705 + v11695)
  t379 = concat(extract<63:8>(v11695), 0x0)
  t380 = concat(extract<63:8>(v11695), 0x92)
  t381 = (v11802 - v11822)
  t382 = (v11794 - v11822)
  t383 = (v11850 * v11647)
  t384 = (v11826 + v11852)
  t385 = (v11842 - v11852)
  t386 = (v11864 * v11703)
  t387 = (v11872 + v11856)
  t388 = (v11897 - v11895)
  t389 = (v11917 - v11924)
  t390 = (v11940 + v11932)
  t391 = (v11899 - v11965)
  t392 = zext<?>(v11983)
  t393 = (v11984 - v11924)
  t394 = (v11986 - v11950)
  t395 = (v11950 + v11924)
  t396 = (v11973 * v11647)
  t397 = (v11994 - v12012)
  t398 = (v12002 + v12012)
  t399 = (v12016 * v11703)
  t400 = (v12024 + v12032)
  t401 = (v12055 - v12057)
  t402 = (v12071 | v11703)
  t403 = (v12087 | v12010)
  t404 = (v12094 * v12059)
  t405 = (v12114 + v12057)
  t406 = (v12137 * v11981)
  t407 = zext<?>(v12150)
  t408 = zext<?>(v12153)
  t409 = (v12162 - v12154)
  t410 = (v12172 | v12101)
  t411 = (v12179 * v12164)
  t412 = (v12186 + v12154)
  t413 = (v12209 * v11981)
  t414 = (v12211 * v12215)
  t415 = (v12217 + v12139)
  t416 = (v12240 * v12215)
  t417 = (v12246 + v12242)
  t418 = (v12256 * v8797)
  t419 = (v12258 * v12215)
  t420 = (v12266 + v8908)
  t421 = (v12248 * v9919)
  t422 = (v12989 * v12010)
  t423 = (v12973 + v12991)
  t424 = (v13027 & v13025)
  t425 = (v13367 >> 0x21)
  t426 = zext<?>(v13376)
  t427 = (v13397 * v13029)
  t428 = zext<?>(v13415)
  t429 = zext<?>(v13420)
  t430 = (v13421 << 0x21)
  t431 = (v13429 + v13404)
  t432 = zext<?>(v13444)
  t433 = zext<?>(v13447)
  t434 = (v13455 >> 0x18)
  t435 = concat(0x0, ((v13475 == 1) ? 0x1 : 0x0))
  t436 = zext<?>(v13483)
  t437 = zext<?>(v13494)
  t438 = zext<?>(v13497)
  t439 = (v13495 << 0x18)
  t440 = (v13448 | v13505)
  t441 = (v13457 >> 0x30)
  t442 = concat(0x0, ((v13538 == 1) ? 0x1 : 0x0))
  t443 = zext<?>(v13542)
  t444 = concat(0x0, ((v13559 == 1) ? 0x1 : 0x0))
  t445 = zext<?>(v13699)
  t446 = zext<?>(v13707)
  t447 = zext<?>(v13716)
  t448 = (v13512 & v13381)
  t449 = (v13717 << 0x30)
  t450 = (v13732 + v13740)
  t451 = (v13747 - v12967)
  t452 = (v13755 - v13763)
  t453 = (v12981 - v13763)
  t454 = (v13787 + v13783)
  t455 = (v13773 - v13783)
  t456 = (v13797 * v13805)
  t457 = (v13807 + v13789)
  t458 = (v13892 * v13900)
  t459 = (v13900 | v13876)
  t460 = (v13913 - v13915)
  t461 = (v13931 - v13915)
  t462 = (v13941 * v13906)
  t463 = (v13953 + v13949)
  t464 = (v13955 - v13949)
  t465 = (v13971 * v9722)
  t466 = (v13979 + v13963)
  t467 = (v14002 + v9841)
  t468 = (v14004 + v11497)
  t469 = (v13882 - v13902)
  t470 = (v14039 + v14031)
  t471 = (v14031 - v14049)
  t472 = (v14061 + v14053)
  t473 = (v14063 * v13805)
  t474 = (v14083 + v13902)
  t475 = (v14091 + v14049)
  t476 = (v14099 + v14071)
  t477 = (v14115 + v14107)
  t478 = (v14117 + v13567)
  t479 = extract<63:56>(v2059)
  t480 = extract<55:48>(v2059)
  t481 = extract<47:40>(v2059)
  t482 = extract<39:32>(v2059)
  t483 = extract<31:24>(v2059)
  t484 = extract<23:16>(v2059)
  t485 = extract<15:8>(v2059)
  t486 = extract<63:56>(v2050)
  t487 = extract<55:48>(v2050)
  t488 = extract<47:40>(v2050)
  t489 = extract<39:32>(v2050)
  t490 = extract<31:24>(v2050)
  t491 = extract<23:16>(v2050)
  t492 = extract<15:8>(v2050)
  t493 = extract<63:56>(v2056)
  t494 = extract<55:48>(v2056)
  t495 = extract<47:40>(v2056)
  t496 = extract<39:32>(v2056)
  t497 = extract<31:24>(v2056)
  t498 = extract<23:16>(v2056)
  t499 = extract<15:8>(v2056)
  t500 = extract<63:56>(v2048)
  t501 = extract<55:48>(v2048)
  t502 = extract<47:40>(v2048)
  t503 = extract<39:32>(v2048)
  t504 = extract<31:24>(v2048)
  t505 = extract<23:16>(v2048)
  t506 = extract<15:8>(v2048)
  t507 = extract<63:56>(v2049)
  t508 = extract<55:48>(v2049)
  t509 = extract<47:40>(v2049)
  t510 = extract<39:32>(v2049)
  t511 = extract<31:24>(v2049)
  t512 = extract<23:16>(v2049)
  t513 = extract<15:8>(v2049)
  t514 = extract<63:56>(v2055)
  t515 = extract<55:48>(v2055)
  t516 = extract<47:40>(v2055)
  t517 = extract<39:32>(v2055)
  t518 = extract<31:24>(v2055)
  t519 = extract<23:16>(v2055)
  t520 = extract<15:8>(v2055)
  t521 = extract<63:56>(v2054)
  t522 = extract<55:48>(v2054)
  t523 = extract<47:40>(v2054)
  t524 = extract<39:32>(v2054)
  t525 = extract<31:24>(v2054)
  t526 = extract<23:16>(v2054)
  t527 = extract<15:8>(v2054)
  t528 = extract<63:56>(v2051)
  t529 = extract<55:48>(v2051)
  t530 = extract<47:40>(v2051)
  t531 = extract<39:32>(v2051)
  t532 = extract<31:24>(v2051)
  t533 = extract<23:16>(v2051)
  t534 = extract<15:8>(v2051)
  t535 = extract<63:56>(v2247)
  t536 = extract<55:48>(v2247)
  t537 = extract<47:40>(v2247)
  t538 = extract<39:32>(v2247)
  t539 = extract<31:24>(v2247)
  t540 = extract<23:16>(v2247)
  t541 = extract<15:8>(v2247)
  t542 = extract<63:56>(v2058)
  t543 = extract<55:48>(v2058)
  t544 = extract<47:40>(v2058)
  t545 = extract<39:32>(v2058)
  t546 = extract<31:24>(v2058)
  t547 = extract<23:16>(v2058)
  t548 = extract<15:8>(v2058)
  t549 = extract<63:56>(v2053)
  t550 = extract<55:48>(v2053)
  t551 = extract<47:40>(v2053)
  t552 = extract<39:32>(v2053)
  t553 = extract<31:24>(v2053)
  t554 = extract<23:16>(v2053)
  t555 = extract<15:8>(v2053)
  t556 = extract<63:56>(v2057)
  t557 = extract<55:48>(v2057)
  t558 = extract<47:40>(v2057)
  t559 = extract<39:32>(v2057)
  t560 = extract<31:24>(v2057)
  t561 = extract<23:16>(v2057)
  t562 = extract<15:8>(v2057)
  t563 = extract<31:0>(v2935)
  t564 = extract<31:0>(v2995)
  t565 = extract<63:56>(v2980)
  t566 = extract<55:48>(v2980)
  t567 = extract<47:40>(v2980)
  t568 = extract<39:32>(v2980)
  t569 = extract<31:24>(v2980)
  t570 = extract<23:16>(v2980)
  t571 = extract<15:8>(v2980)
  t572 = extract<31:0>(v3082)
  t573 = extract<63:56>(v3041)
  t574 = extract<55:48>(v3041)
  t575 = extract<47:40>(v3041)
  t576 = extract<39:32>(v3041)
  t577 = extract<31:24>(v3041)
  t578 = extract<23:16>(v3041)
  t579 = extract<15:8>(v3041)
  t580 = extract<31:0>(v3185)
  t581 = (v3224 - v3231)
  t582 = (extract<31:0>(v3256) & extract<31:0>(v3166))
  t583 = extract<63:56>(v3259)
  t584 = extract<55:48>(v3259)
  t585 = extract<47:40>(v3259)
  t586 = extract<39:32>(v3259)
  t587 = extract<31:24>(v3258)
  t588 = extract<23:16>(v3258)
  t589 = extract<15:8>(v3258)
  t590 = extract<63:56>(v3283)
  t591 = extract<55:48>(v3283)
  t592 = extract<47:40>(v3283)
  t593 = extract<39:32>(v3283)
  t594 = extract<31:24>(v3283)
  t595 = extract<23:16>(v3283)
  t596 = extract<15:8>(v3283)
  t597 = extract<63:56>(v3304)
  t598 = extract<55:48>(v3304)
  t599 = extract<47:40>(v3304)
  t600 = extract<39:32>(v3304)
  t601 = extract<31:24>(v3304)
  t602 = extract<23:16>(v3304)
  t603 = extract<15:8>(v3304)
  t604 = extract<63:56>(v3317)
  t605 = extract<55:48>(v3317)
  t606 = extract<47:40>(v3317)
  t607 = extract<39:32>(v3317)
  t608 = extract<31:24>(v3317)
  t609 = extract<23:16>(v3317)
  t610 = extract<15:8>(v3317)
  t611 = extract<63:56>(v3330)
  t612 = extract<55:48>(v3330)
  t613 = extract<47:40>(v3330)
  t614 = extract<39:32>(v3330)
  t615 = extract<31:24>(v3330)
  t616 = extract<23:16>(v3330)
  t617 = extract<15:8>(v3330)
  t618 = extract<63:56>(v3343)
  t619 = extract<55:48>(v3343)
  t620 = extract<47:40>(v3343)
  t621 = extract<39:32>(v3343)
  t622 = extract<31:24>(v3343)
  t623 = extract<23:16>(v3343)
  t624 = extract<15:8>(v3343)
  t625 = extract<63:56>(v3360)
  t626 = extract<55:48>(v3360)
  t627 = extract<47:40>(v3360)
  t628 = extract<39:32>(v3360)
  t629 = extract<31:24>(v3360)
  t630 = extract<23:16>(v3360)
  t631 = extract<15:8>(v3360)
  t632 = extract<63:56>(v3386)
  t633 = extract<55:48>(v3386)
  t634 = extract<47:40>(v3386)
  t635 = extract<39:32>(v3386)
  t636 = extract<31:24>(v3386)
  t637 = extract<23:16>(v3386)
  t638 = extract<15:8>(v3386)
  t639 = extract<63:56>(v3399)
  t640 = extract<55:48>(v3399)
  t641 = extract<47:40>(v3399)
  t642 = extract<39:32>(v3399)
  t643 = extract<31:24>(v3399)
  t644 = extract<23:16>(v3399)
  t645 = extract<15:8>(v3399)
  t646 = extract<63:56>(v3356)
  t647 = extract<55:48>(v3356)
  t648 = extract<47:40>(v3356)
  t649 = extract<39:32>(v3356)
  t650 = extract<31:24>(v3356)
  t651 = extract<23:16>(v3356)
  t652 = extract<15:8>(v3356)
  t653 = extract<63:56>(v3358)
  t654 = extract<55:48>(v3358)
  t655 = extract<47:40>(v3358)
  t656 = extract<39:32>(v3358)
  t657 = extract<31:24>(v3358)
  t658 = extract<23:16>(v3358)
  t659 = extract<15:8>(v3358)
  t660 = extract<63:56>(v3425)
  t661 = extract<55:48>(v3425)
  t662 = extract<47:40>(v3425)
  t663 = extract<39:32>(v3425)
  t664 = extract<31:24>(v3425)
  t665 = extract<23:16>(v3425)
  t666 = extract<15:8>(v3425)
  t667 = extract<63:56>(v3887)
  t668 = extract<55:48>(v3887)
  t669 = extract<47:40>(v3887)
  t670 = extract<39:32>(v3887)
  t671 = extract<31:24>(v3887)
  t672 = extract<23:16>(v3887)
  t673 = extract<15:8>(v3887)
  t674 = extract<31:0>(v5554)
  t675 = extract<63:56>(v5597)
  t676 = extract<55:48>(v5597)
  t677 = extract<47:40>(v5597)
  t678 = extract<39:32>(v5597)
  t679 = extract<31:24>(v5597)
  t680 = extract<23:16>(v5597)
  t681 = extract<15:8>(v5597)
  t682 = extract<63:56>(v6120)
  t683 = extract<55:48>(v6120)
  t684 = extract<47:40>(v6120)
  t685 = extract<39:32>(v6120)
  t686 = extract<31:24>(v6120)
  t687 = extract<23:16>(v6120)
  t688 = extract<15:8>(v6120)
  t689 = extract<63:56>(v6885)
  t690 = extract<55:48>(v6885)
  t691 = extract<47:40>(v6885)
  t692 = extract<39:32>(v6885)
  t693 = extract<31:24>(v6885)
  t694 = extract<23:16>(v6885)
  t695 = extract<15:8>(v6885)
  t696 = extract<63:56>(v6996)
  t697 = extract<55:48>(v6996)
  t698 = extract<47:40>(v6996)
  t699 = extract<39:32>(v6996)
  t700 = extract<31:24>(v6996)
  t701 = extract<23:16>(v6996)
  t702 = extract<15:8>(v6996)
  t703 = extract<63:56>(v7083)
  t704 = extract<55:48>(v7083)
  t705 = extract<47:40>(v7083)
  t706 = extract<39:32>(v7083)
  t707 = extract<31:24>(v7083)
  t708 = extract<23:16>(v7083)
  t709 = extract<15:8>(v7083)
  t710 = extract<31:0>(v6935)
  t711 = (v7104 & 0xfffffff)
  t712 = (v7115 & 0x772cde5)
  t713 = (v7118 + v7118)
  t714 = extract<31:0>((0xf72cde5 + v6935))
  t715 = (v7135 & 0xfffffff)
  t716 = -(v7126)
  t717 = extract<31:0>((v6935 + v7147))
  t718 = (v7155 + 0xf72cde5)
  t719 = (v7158 & 0xfffffff)
  t720 = extract<31:0>(v7177)
  t721 = (v7184 & 0xfffffff)
  t722 = (extract<31:0>(v7197) & 0x430af87)
  t723 = (v7167 - v7138)
  t724 = (v7138 - v7107)
  t725 = ((extract<31:0>(v7177) + 0x21857c3) + zext<?>(v7231))
  t726 = (v7237 - v7204)
  t727 = (v7248 - extract<31:0>(v7227))
  t728 = (v7257 & 0xfffffff)
  t729 = (v7237 & 0xfffffff)
  t730 = (v7282 - v7315)
  t731 = (v7204 + extract<31:0>(v7227))
  t732 = -(v7333)
  t733 = (v7342 & 0xfffffff)
  t734 = (v7315 - v7187)
  t735 = (((extract<7:0>(v7292) + zext<?>(v7383)) - ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42))) + 0x21)
  t736 = zext<?>(v7413)
  t737 = extract<63:56>(v7639)
  t738 = extract<55:48>(v7639)
  t739 = extract<47:40>(v7639)
  t740 = extract<39:32>(v7639)
  t741 = extract<31:24>(v7639)
  t742 = extract<23:16>(v7639)
  t743 = extract<15:8>(v7639)
  t744 = extract<31:0>(v7581)
  t745 = (v7689 << 0x17)
  t746 = extract<31:0>((v7695 + v7682))
  t747 = (v7694 & extract<31:0>(v7682))
  t748 = (v7704 - v7707)
  t749 = (v7704 & 0xfffffff)
  t750 = (0xfffffff & v7717)
  t751 = extract<31:0>(v7678)
  t752 = (v7749 & 0xfffffff)
  t753 = (v7694 & 0xf800000)
  t754 = (extract<31:0>(v7692) >> 0x5)
  t755 = (v7726 - v7767)
  t756 = (v7726 - v7734)
  t757 = extract<63:56>(v7825)
  t758 = extract<55:48>(v7825)
  t759 = extract<47:40>(v7825)
  t760 = extract<39:32>(v7825)
  t761 = extract<31:24>(v7825)
  t762 = extract<23:16>(v7825)
  t763 = extract<15:8>(v7825)
  t764 = extract<63:56>(v7838)
  t765 = extract<55:48>(v7838)
  t766 = extract<47:40>(v7838)
  t767 = extract<39:32>(v7838)
  t768 = extract<31:24>(v7838)
  t769 = extract<23:16>(v7838)
  t770 = extract<15:8>(v7838)
  t771 = extract<63:56>(v7851)
  t772 = extract<55:48>(v7851)
  t773 = extract<47:40>(v7851)
  t774 = extract<39:32>(v7851)
  t775 = extract<31:24>(v7851)
  t776 = extract<23:16>(v7851)
  t777 = extract<15:8>(v7851)
  t778 = extract<63:56>(v7510)
  t779 = extract<55:48>(v7510)
  t780 = extract<47:40>(v7510)
  t781 = extract<39:32>(v7510)
  t782 = extract<31:24>(v7510)
  t783 = extract<23:16>(v7510)
  t784 = extract<15:8>(v7510)
  t785 = extract<63:56>(v7564)
  t786 = extract<55:48>(v7564)
  t787 = extract<47:40>(v7564)
  t788 = extract<39:32>(v7564)
  t789 = extract<31:24>(v7564)
  t790 = extract<23:16>(v7564)
  t791 = extract<15:8>(v7564)
  t792 = extract<63:56>(v7617)
  t793 = extract<55:48>(v7617)
  t794 = extract<47:40>(v7617)
  t795 = extract<39:32>(v7617)
  t796 = extract<31:24>(v7617)
  t797 = extract<23:16>(v7617)
  t798 = extract<15:8>(v7617)
  t799 = extract<63:56>(v7897)
  t800 = extract<55:48>(v7897)
  t801 = extract<47:40>(v7897)
  t802 = extract<39:32>(v7897)
  t803 = extract<31:24>(v7897)
  t804 = extract<23:16>(v7897)
  t805 = extract<15:8>(v7897)
  t806 = extract<63:56>(v7670)
  t807 = extract<55:48>(v7670)
  t808 = extract<47:40>(v7670)
  t809 = extract<39:32>(v7670)
  t810 = extract<31:24>(v7670)
  t811 = extract<23:16>(v7670)
  t812 = extract<15:8>(v7670)
  t813 = (((extract<7:0>(v7782) + extract<7:0>(v7775)) + zext<?>(v7801)) - ((extract<7:0>(v7782) & extract<7:0>(v7775)) + zext<?>(v7817)))
  t814 = zext<?>(v7938)
  t815 = extract<63:56>(v8006)
  t816 = extract<55:48>(v8006)
  t817 = extract<47:40>(v8006)
  t818 = extract<39:32>(v8006)
  t819 = extract<31:24>(v8006)
  t820 = extract<23:16>(v8006)
  t821 = extract<15:8>(v8006)
  t822 = extract<63:56>(v8291)
  t823 = extract<55:48>(v8291)
  t824 = extract<47:40>(v8291)
  t825 = extract<39:32>(v8291)
  t826 = extract<31:24>(v8291)
  t827 = extract<23:16>(v8291)
  t828 = extract<15:8>(v8291)
  t829 = extract<63:56>(v8551)
  t830 = extract<55:48>(v8551)
  t831 = extract<47:40>(v8551)
  t832 = extract<39:32>(v8551)
  t833 = extract<31:24>(v8551)
  t834 = extract<23:16>(v8551)
  t835 = extract<15:8>(v8551)
  t836 = extract<63:56>(v8797)
  t837 = extract<55:48>(v8797)
  t838 = extract<47:40>(v8797)
  t839 = extract<39:32>(v8797)
  t840 = extract<31:24>(v8797)
  t841 = extract<23:16>(v8797)
  t842 = extract<15:8>(v8797)
  t843 = extract<31:0>(v8863)
  t844 = extract<31:0>(v8923)
  t845 = extract<63:56>(v8971)
  t846 = extract<55:48>(v8971)
  t847 = extract<47:40>(v8971)
  t848 = extract<39:32>(v8971)
  t849 = extract<31:24>(v8971)
  t850 = extract<23:16>(v8971)
  t851 = extract<15:8>(v8971)
  t852 = extract<63:56>(v8908)
  t853 = extract<55:48>(v8908)
  t854 = extract<47:40>(v8908)
  t855 = extract<39:32>(v8908)
  t856 = extract<31:24>(v8908)
  t857 = extract<23:16>(v8908)
  t858 = extract<15:8>(v8908)
  t859 = extract<31:0>(v9017)
  t860 = extract<63:56>(v8902)
  t861 = extract<55:48>(v8902)
  t862 = extract<47:40>(v8902)
  t863 = extract<39:32>(v8902)
  t864 = extract<31:24>(v8902)
  t865 = extract<23:16>(v8902)
  t866 = extract<15:8>(v8902)
  t867 = extract<63:56>(v9083)
  t868 = extract<55:48>(v9083)
  t869 = extract<47:40>(v9083)
  t870 = extract<39:32>(v9083)
  t871 = extract<31:24>(v9083)
  t872 = extract<23:16>(v9083)
  t873 = extract<15:8>(v9083)
  t874 = extract<31:0>(v9118)
  t875 = extract<31:0>(v9234)
  t876 = extract<31:0>(v9296)
  t877 = extract<31:0>(v9374)
  t878 = extract<63:56>(v9353)
  t879 = extract<55:48>(v9353)
  t880 = extract<47:40>(v9353)
  t881 = extract<39:32>(v9353)
  t882 = extract<31:24>(v9353)
  t883 = extract<23:16>(v9353)
  t884 = extract<15:8>(v9353)
  t885 = extract<63:56>(v9357)
  t886 = extract<55:48>(v9357)
  t887 = extract<47:40>(v9357)
  t888 = extract<39:32>(v9357)
  t889 = extract<31:24>(v9357)
  t890 = extract<23:16>(v9357)
  t891 = extract<15:8>(v9357)
  t892 = extract<31:0>(v9542)
  t893 = (v9588 - v9595)
  t894 = (((v9508 == 1) ? 0x1 : 0x0) & 0x1)
  t895 = zext<?>(v9609)
  t896 = (extract<31:0>(v9607) & v9610)
  t897 = extract<63:56>(v9614)
  t898 = extract<55:48>(v9614)
  t899 = extract<47:40>(v9614)
  t900 = extract<39:32>(v9614)
  t901 = extract<31:24>(v9613)
  t902 = extract<23:16>(v9613)
  t903 = extract<15:8>(v9613)
  t904 = extract<63:56>(v9634)
  t905 = extract<55:48>(v9634)
  t906 = extract<47:40>(v9634)
  t907 = extract<39:32>(v9634)
  t908 = extract<31:24>(v9634)
  t909 = extract<23:16>(v9634)
  t910 = extract<15:8>(v9634)
  t911 = extract<63:56>(v9658)
  t912 = extract<55:48>(v9658)
  t913 = extract<47:40>(v9658)
  t914 = extract<39:32>(v9658)
  t915 = extract<31:24>(v9658)
  t916 = extract<23:16>(v9658)
  t917 = extract<15:8>(v9658)
  t918 = extract<63:56>(v9675)
  t919 = extract<55:48>(v9675)
  t920 = extract<47:40>(v9675)
  t921 = extract<39:32>(v9675)
  t922 = extract<31:24>(v9675)
  t923 = extract<23:16>(v9675)
  t924 = extract<15:8>(v9675)
  t925 = extract<63:56>(v9722)
  t926 = extract<55:48>(v9722)
  t927 = extract<47:40>(v9722)
  t928 = extract<39:32>(v9722)
  t929 = extract<31:24>(v9722)
  t930 = extract<23:16>(v9722)
  t931 = extract<15:8>(v9722)
  t932 = (((v9745 == 0) ? 0x1 : 0x0) & 0x92)
  t933 = zext<?>(v9763)
  t934 = extract<63:56>(v9767)
  t935 = extract<55:48>(v9767)
  t936 = extract<47:40>(v9767)
  t937 = extract<39:32>(v9767)
  t938 = extract<31:24>(v9767)
  t939 = extract<23:16>(v9767)
  t940 = extract<15:8>(v9767)
  t941 = extract<63:56>(v9801)
  t942 = extract<55:48>(v9801)
  t943 = extract<47:40>(v9801)
  t944 = extract<39:32>(v9801)
  t945 = extract<31:24>(v9801)
  t946 = extract<23:16>(v9801)
  t947 = extract<15:8>(v9801)
  t948 = extract<63:56>(v9841)
  t949 = extract<55:48>(v9841)
  t950 = extract<47:40>(v9841)
  t951 = extract<39:32>(v9841)
  t952 = extract<31:24>(v9841)
  t953 = extract<23:16>(v9841)
  t954 = extract<15:8>(v9841)
  t955 = extract<63:56>(v9854)
  t956 = extract<55:48>(v9854)
  t957 = extract<47:40>(v9854)
  t958 = extract<39:32>(v9854)
  t959 = extract<31:24>(v9854)
  t960 = extract<23:16>(v9854)
  t961 = extract<15:8>(v9854)
  t962 = extract<63:56>(v9867)
  t963 = extract<55:48>(v9867)
  t964 = extract<47:40>(v9867)
  t965 = extract<39:32>(v9867)
  t966 = extract<31:24>(v9867)
  t967 = extract<23:16>(v9867)
  t968 = extract<15:8>(v9867)
  t969 = extract<63:56>(v9880)
  t970 = extract<55:48>(v9880)
  t971 = extract<47:40>(v9880)
  t972 = extract<39:32>(v9880)
  t973 = extract<31:24>(v9880)
  t974 = extract<23:16>(v9880)
  t975 = extract<15:8>(v9880)
  t976 = extract<63:56>(v9893)
  t977 = extract<55:48>(v9893)
  t978 = extract<47:40>(v9893)
  t979 = extract<39:32>(v9893)
  t980 = extract<31:24>(v9893)
  t981 = extract<23:16>(v9893)
  t982 = extract<15:8>(v9893)
  t983 = extract<63:56>(v9906)
  t984 = extract<55:48>(v9906)
  t985 = extract<47:40>(v9906)
  t986 = extract<39:32>(v9906)
  t987 = extract<31:24>(v9906)
  t988 = extract<23:16>(v9906)
  t989 = extract<15:8>(v9906)
  t990 = extract<63:56>(v9919)
  t991 = extract<55:48>(v9919)
  t992 = extract<47:40>(v9919)
  t993 = extract<39:32>(v9919)
  t994 = extract<31:24>(v9919)
  t995 = extract<23:16>(v9919)
  t996 = extract<15:8>(v9919)
  t997 = extract<63:56>(v9932)
  t998 = extract<55:48>(v9932)
  t999 = extract<47:40>(v9932)
  t1000 = extract<39:32>(v9932)
  t1001 = extract<31:24>(v9932)
  t1002 = extract<23:16>(v9932)
  t1003 = extract<15:8>(v9932)
  t1004 = extract<63:56>(v9958)
  t1005 = extract<55:48>(v9958)
  t1006 = extract<47:40>(v9958)
  t1007 = extract<39:32>(v9958)
  t1008 = extract<31:24>(v9958)
  t1009 = extract<23:16>(v9958)
  t1010 = extract<15:8>(v9958)
  t1011 = extract<31:0>(v10432)
  t1012 = extract<31:0>(v10503)
  t1013 = extract<31:0>(v10576)
  t1014 = extract<63:56>(v10417)
  t1015 = extract<55:48>(v10417)
  t1016 = extract<47:40>(v10417)
  t1017 = extract<39:32>(v10417)
  t1018 = extract<31:24>(v10417)
  t1019 = extract<23:16>(v10417)
  t1020 = extract<15:8>(v10417)
  t1021 = extract<31:0>(v10659)
  t1022 = extract<31:0>(v10747)
  t1023 = (v10786 - v10793)
  t1024 = (extract<31:0>(v10810) & extract<31:0>(v10728))
  t1025 = extract<31:0>(v11353)
  t1026 = (((v11325 == 1) ? 0x1 : 0x0) & 0x1)
  t1027 = zext<?>(v11381)
  t1028 = (extract<31:0>(v11385) & v11382)
  t1029 = extract<31:0>(v11456)
  t1030 = extract<63:56>(v11497)
  t1031 = extract<55:48>(v11497)
  t1032 = extract<47:40>(v11497)
  t1033 = extract<39:32>(v11497)
  t1034 = extract<31:24>(v11497)
  t1035 = extract<23:16>(v11497)
  t1036 = extract<15:8>(v11497)
  t1037 = extract<63:56>(v11617)
  t1038 = extract<55:48>(v11617)
  t1039 = extract<47:40>(v11617)
  t1040 = extract<39:32>(v11617)
  t1041 = extract<31:24>(v11617)
  t1042 = extract<23:16>(v11617)
  t1043 = extract<15:8>(v11617)
  t1044 = extract<63:56>(v11662)
  t1045 = extract<55:48>(v11662)
  t1046 = extract<47:40>(v11662)
  t1047 = extract<39:32>(v11662)
  t1048 = extract<31:24>(v11662)
  t1049 = extract<23:16>(v11662)
  t1050 = extract<15:8>(v11662)
  t1051 = extract<63:56>(v11709)
  t1052 = extract<55:48>(v11709)
  t1053 = extract<47:40>(v11709)
  t1054 = extract<39:32>(v11709)
  t1055 = extract<31:24>(v11709)
  t1056 = extract<23:16>(v11709)
  t1057 = extract<15:8>(v11709)
  t1058 = extract<63:56>(v11876)
  t1059 = extract<55:48>(v11876)
  t1060 = extract<47:40>(v11876)
  t1061 = extract<39:32>(v11876)
  t1062 = extract<31:24>(v11876)
  t1063 = extract<23:16>(v11876)
  t1064 = extract<15:8>(v11876)
  t1065 = extract<31:0>(v11981)
  t1066 = extract<63:56>(v12036)
  t1067 = extract<55:48>(v12036)
  t1068 = extract<47:40>(v12036)
  t1069 = extract<39:32>(v12036)
  t1070 = extract<31:24>(v12036)
  t1071 = extract<23:16>(v12036)
  t1072 = extract<15:8>(v12036)
  t1073 = extract<63:56>(v12010)
  t1074 = extract<55:48>(v12010)
  t1075 = extract<47:40>(v12010)
  t1076 = extract<39:32>(v12010)
  t1077 = extract<31:24>(v11387)
  t1078 = extract<23:16>(v11387)
  t1079 = extract<15:8>(v11387)
  t1080 = extract<63:56>(v12118)
  t1081 = extract<55:48>(v12118)
  t1082 = extract<47:40>(v12118)
  t1083 = extract<39:32>(v12118)
  t1084 = extract<31:24>(v12118)
  t1085 = extract<23:16>(v12118)
  t1086 = extract<15:8>(v12118)
  t1087 = extract<31:0>((v12139 + v12143))
  t1088 = (v12150 + 0xedbe6bf1)
  t1089 = extract<63:56>(v12190)
  t1090 = extract<55:48>(v12190)
  t1091 = extract<47:40>(v12190)
  t1092 = extract<39:32>(v12190)
  t1093 = extract<31:24>(v12190)
  t1094 = extract<23:16>(v12190)
  t1095 = extract<15:8>(v12190)
  t1096 = extract<63:56>(v12221)
  t1097 = extract<55:48>(v12221)
  t1098 = extract<47:40>(v12221)
  t1099 = extract<39:32>(v12221)
  t1100 = extract<31:24>(v12221)
  t1101 = extract<23:16>(v12221)
  t1102 = extract<15:8>(v12221)
  t1103 = extract<63:56>(v12335)
  t1104 = extract<55:48>(v12335)
  t1105 = extract<47:40>(v12335)
  t1106 = extract<39:32>(v12335)
  t1107 = extract<31:24>(v12335)
  t1108 = extract<23:16>(v12335)
  t1109 = extract<15:8>(v12335)
  t1110 = extract<63:56>(v12354)
  t1111 = extract<55:48>(v12354)
  t1112 = extract<47:40>(v12354)
  t1113 = extract<39:32>(v12354)
  t1114 = extract<31:24>(v12354)
  t1115 = extract<23:16>(v12354)
  t1116 = extract<15:8>(v12354)
  t1117 = extract<63:56>(v12991)
  t1118 = extract<55:48>(v12991)
  t1119 = extract<47:40>(v12991)
  t1120 = extract<39:32>(v12991)
  t1121 = extract<31:24>(v12991)
  t1122 = extract<23:16>(v12991)
  t1123 = extract<15:8>(v12991)
  t1124 = extract<63:56>(v13006)
  t1125 = extract<55:48>(v13006)
  t1126 = extract<47:40>(v13006)
  t1127 = extract<39:32>(v13006)
  t1128 = extract<31:24>(v13006)
  t1129 = extract<23:16>(v13006)
  t1130 = extract<15:8>(v13006)
  t1131 = extract<63:56>(v13029)
  t1132 = extract<55:48>(v13029)
  t1133 = extract<47:40>(v13029)
  t1134 = extract<39:32>(v13029)
  t1135 = extract<31:24>(v13029)
  t1136 = extract<23:16>(v13029)
  t1137 = extract<15:8>(v13029)
  t1138 = extract<63:56>(v13298)
  t1139 = extract<55:48>(v13298)
  t1140 = extract<47:40>(v13298)
  t1141 = extract<39:32>(v13298)
  t1142 = extract<31:24>(v13298)
  t1143 = extract<23:16>(v13298)
  t1144 = extract<15:8>(v13298)
  t1145 = (extract<31:0>(v13369) * 0xe85a48c7)
  t1146 = (extract<31:0>(v13365) * 0xed36d60)
  t1147 = (v13415 + v13376)
  t1148 = extract<31:0>((0xffffffffffbd6ff7 + v13436))
  t1149 = (v13444 & 0xffffff)
  t1150 = (v13447 - 0xbd6ff7)
  t1151 = (extract<31:0>(v13459) + extract<31:0>(v13481))
  t1152 = extract<31:0>((v13484 + v13492))
  t1153 = (0xffffff & v13494)
  t1154 = (v13483 & 0xffffff)
  t1155 = (extract<31:0>(v13540) & extract<31:0>(v13481))
  t1156 = (v13497 - 0x96e31)
  t1157 = extract<63:56>(v13567)
  t1158 = extract<55:48>(v13567)
  t1159 = extract<47:40>(v13567)
  t1160 = extract<39:32>(v13567)
  t1161 = extract<31:24>(v13567)
  t1162 = extract<23:16>(v13567)
  t1163 = extract<15:8>(v13567)
  t1164 = extract<63:56>(v13580)
  t1165 = extract<55:48>(v13580)
  t1166 = extract<47:40>(v13580)
  t1167 = extract<39:32>(v13580)
  t1168 = extract<31:24>(v13580)
  t1169 = extract<23:16>(v13580)
  t1170 = extract<15:8>(v13580)
  t1171 = extract<63:56>(v13593)
  t1172 = extract<55:48>(v13593)
  t1173 = extract<47:40>(v13593)
  t1174 = extract<39:32>(v13593)
  t1175 = extract<31:24>(v13593)
  t1176 = extract<23:16>(v13593)
  t1177 = extract<15:8>(v13593)
  t1178 = extract<63:56>(v13606)
  t1179 = extract<55:48>(v13606)
  t1180 = extract<47:40>(v13606)
  t1181 = extract<39:32>(v13606)
  t1182 = extract<31:24>(v13606)
  t1183 = extract<23:16>(v13606)
  t1184 = extract<15:8>(v13606)
  t1185 = extract<63:56>(v13619)
  t1186 = extract<55:48>(v13619)
  t1187 = extract<47:40>(v13619)
  t1188 = extract<39:32>(v13619)
  t1189 = extract<31:24>(v13619)
  t1190 = extract<23:16>(v13619)
  t1191 = extract<15:8>(v13619)
  t1192 = extract<63:56>(v13632)
  t1193 = extract<55:48>(v13632)
  t1194 = extract<47:40>(v13632)
  t1195 = extract<39:32>(v13632)
  t1196 = extract<31:24>(v13632)
  t1197 = extract<23:16>(v13632)
  t1198 = extract<15:8>(v13632)
  t1199 = extract<63:56>(v13645)
  t1200 = extract<55:48>(v13645)
  t1201 = extract<47:40>(v13645)
  t1202 = extract<39:32>(v13645)
  t1203 = extract<31:24>(v13645)
  t1204 = extract<23:16>(v13645)
  t1205 = extract<15:8>(v13645)
  t1206 = extract<63:56>(v13658)
  t1207 = extract<55:48>(v13658)
  t1208 = extract<47:40>(v13658)
  t1209 = extract<39:32>(v13658)
  t1210 = extract<31:24>(v13658)
  t1211 = extract<23:16>(v13658)
  t1212 = extract<15:8>(v13658)
  t1213 = extract<63:56>(v13671)
  t1214 = extract<55:48>(v13671)
  t1215 = extract<47:40>(v13671)
  t1216 = extract<39:32>(v13671)
  t1217 = extract<31:24>(v13671)
  t1218 = extract<23:16>(v13671)
  t1219 = extract<15:8>(v13671)
  t1220 = extract<63:56>(v13684)
  t1221 = extract<55:48>(v13684)
  t1222 = extract<47:40>(v13684)
  t1223 = extract<39:32>(v13684)
  t1224 = extract<31:24>(v13684)
  t1225 = extract<23:16>(v13684)
  t1226 = extract<15:8>(v13684)
  t1227 = (extract<31:0>(v13697) | v13542)
  t1228 = (v13699 + extract<31:0>(v13519))
  t1229 = (v13707 + 0x1517)
  t1230 = extract<63:56>(v13811)
  t1231 = extract<55:48>(v13811)
  t1232 = extract<47:40>(v13811)
  t1233 = extract<39:32>(v13811)
  t1234 = extract<31:24>(v13811)
  t1235 = extract<23:16>(v13811)
  t1236 = extract<15:8>(v13811)
  t1237 = extract<63:56>(v13983)
  t1238 = extract<55:48>(v13983)
  t1239 = extract<47:40>(v13983)
  t1240 = extract<39:32>(v13983)
  t1241 = extract<31:24>(v13983)
  t1242 = extract<23:16>(v13983)
  t1243 = extract<15:8>(v13983)
  t1244 = extract<63:56>(v14012)
  t1245 = extract<55:48>(v14012)
  t1246 = extract<47:40>(v14012)
  t1247 = extract<39:32>(v14012)
  t1248 = extract<31:24>(v14012)
  t1249 = extract<23:16>(v14012)
  t1250 = extract<15:8>(v14012)
  t1251 = extract<7:0>(v14213)
  t1252 = (0x2 * extract<7:0>(v14213))
  t1253 = (0x3 * extract<7:0>(v14213))
  t1254 = (0x4 * extract<7:0>(v14213))
  t1255 = (0x5 * extract<7:0>(v14213))
  t1256 = (0x6 * extract<7:0>(v14213))
  t1257 = (0x7 * extract<7:0>(v14213))
  t1258 = (0x8 * extract<7:0>(v14213))
  t1259 = (0x9 * extract<7:0>(v14213))
  t1260 = (0xa * extract<7:0>(v14213))
  t1261 = (0xb * extract<7:0>(v14213))
  t1262 = (0xc * extract<7:0>(v14213))
  t1263 = (0xd * extract<7:0>(v14213))
  t1264 = (0xe * extract<7:0>(v14213))
  t1265 = (0xf * extract<7:0>(v14213))
  t1266 = (0x10 * extract<7:0>(v14213))
  t1267 = (0x11 * extract<7:0>(v14213))
  t1268 = (0x12 * extract<7:0>(v14213))
  t1269 = (0x13 * extract<7:0>(v14213))
  t1270 = (0x14 * extract<7:0>(v14213))
  t1271 = (0x15 * extract<7:0>(v14213))
  t1272 = (0x16 * extract<7:0>(v14213))
  t1273 = (0x17 * extract<7:0>(v14213))
  t1274 = (0x18 * extract<7:0>(v14213))
  t1275 = (0x19 * extract<7:0>(v14213))
  t1276 = (0x1a * extract<7:0>(v14213))
  t1277 = (0x1b * extract<7:0>(v14213))
  t1278 = (0x1c * extract<7:0>(v14213))
  t1279 = (0x1d * extract<7:0>(v14213))
  t1280 = (0x1e * extract<7:0>(v14213))
  t1281 = (0x1f * extract<7:0>(v14213))
  t1282 = (0x20 * extract<7:0>(v14213))
  t1283 = (0x21 * extract<7:0>(v14213))
  t1284 = (0x22 * extract<7:0>(v14213))
  t1285 = (0x23 * extract<7:0>(v14213))
  t1286 = (0x24 * extract<7:0>(v14213))
  t1287 = (0x25 * extract<7:0>(v14213))
  t1288 = (0x26 * extract<7:0>(v14213))
  t1289 = (0x27 * extract<7:0>(v14213))
  t1290 = (0x28 * extract<7:0>(v14213))
  t1291 = (0x29 * extract<7:0>(v14213))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808d8da9: mov rax, qword ptr [r12]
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

    // 0x180de6e2f: mov r10, qword ptr [rbp - 0x38]
    r10 = v2853;

    // 0x180de6e36: sub rbx, rax
    rbx = v4403;

    // 0x180de6e39: mov rdi, qword ptr [rbp - 8]
    rdi = v2792;

    // 0x180de6e40: add r11, rax
    r11 = v4421;

    // 0x180de6e54: imul rbx, rax
    rbx = v4411;

    // 0x180de6e7b: mov rdx, rcx
    rdx = v4503;

    // 0x180de6e8b: mov rax, rdi
    rax = v4419;

    // 0x180de6eac: mov r9, rdx
    r9 = v4505;

    // 0x180de6f01: add rax, rdx
    rax = v4633;

    // 0x180de6f04: imul rax, qword ptr [rbp - 0x20]
    rax = v4645;

    // 0x180de6f0d: mov rdx, r10
    rdx = v4401;

    // 0x180de6f23: imul rsi, r15
    rsi = v4671;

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

    // 0x180de70d4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2853;

    // 0x180de70db: sub rcx, rdx
    rcx = v5304;

    // 0x180de70de: mov r10, qword ptr [rbp - 8]
    r10 = v2792;

    // 0x180de70e5: add rax, rdx
    rax = v5322;

    // 0x180de70e8: mov r8, qword ptr [rbp - 0x80]
    r8 = v4457;

    // 0x180de70ec: imul rcx, r8
    rcx = v5312;

    // 0x180de712d: mov rdx, rdi
    rdx = v5292;

    // 0x180de7137: sub rax, rcx
    rax = v5405;

    // 0x180de713d: add r11, rcx
    r11 = v5421;

    // 0x180de7140: imul rax, r8
    rax = v5413;

    // 0x180de7161: mov rcx, rdx
    rcx = v5399;

    // 0x180de716e: sub rax, rcx
    rax = v5478;

    // 0x180de7171: imul rax, r8
    rax = v5490;

    // 0x180de7178: add rdi, rcx
    rdi = v5502;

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

    // 0x180de726a: add rsi, rcx
    rsi = v5764;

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
    rdi = t59;

    // 0x180de7372: mov r11, rdi
    r11 = v6097;

    // 0x180de7375: imul r11, r9
    r11 = v6118;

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
    r11 = t60;

    // 0x180de741b: sub r11, r14
    r11 = t61;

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
    rdi = t63;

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
    rax = t64;

    // 0x180de75a3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6120;

    // 0x180de75a7: sub rax, rdx
    rax = t65;

    // 0x180de75aa: sub rax, r8
    rax = v6803;

    // 0x180de75ad: sub rax, rdi
    rax = v6811;

    // 0x180de75ba: add rcx, rax
    rcx = t66;

    // 0x180de75bd: add rsi, qword ptr [rbp - 0xb8]
    rsi = t67;

    // 0x180de75c4: add rsi, rdx
    rsi = t68;

    // 0x180de75c7: add rsi, r8
    rsi = v6845;

    // 0x180de75ca: add rsi, rdi
    rsi = v6853;

    // 0x180de75d7: add rax, rsi
    rax = t69;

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
    rax = t70;

    // 0x180de7619: mov r9, r8
    r9 = v6928;

    // 0x180de761c: or r8, r15
    r8 = v6949;

    // 0x180de761f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5689;

    // 0x180de7623: or r8, rdx
    r8 = v6958;

    // 0x180de762a: or r8, rdi
    r8 = v6967;

    // 0x180de762d: imul rax, r8
    rax = v6939;

    // 0x180de7631: add rax, r12
    rax = t71;

    // 0x180de7638: mov rax, qword ptr [rbp - 0x98]
    rax = v3304;

    // 0x180de763f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3343;

    // 0x180de7646: sub rax, rcx
    rax = t72;

    // 0x180de7649: or r9, rsi
    r9 = v6915;

    // 0x180de764c: or r9, rdx
    r9 = v7027;

    // 0x180de764f: mov rdx, r9
    rdx = v7034;

    // 0x180de765a: or rdx, rdi
    rdx = v7043;

    // 0x180de7661: imul rax, rdx
    rax = v7019;

    // 0x180de7665: add rax, rcx
    rax = t73;

    // 0x180de7675: mov esi, r14d
    rsi = t74;

    // 0x180de7678: and esi, r12d
    rsi = t75;

    // 0x180de767b: mov ecx, r14d
    rcx = t76;

    // 0x180de767e: and ecx, 0x772cde5
    rcx = t77;

    // 0x180de7684: add ecx, ecx
    rcx = t78;

    // 0x180de7686: lea eax, [r14 + 0xf72cde5]
    rax = t79;

    // 0x180de768d: and eax, r12d
    rax = t80;

    // 0x180de7690: neg ecx
    rcx = t81;

    // 0x180de7692: lea edi, [r14 + rcx]
    rdi = t82;

    // 0x180de7696: add edi, 0xf72cde5
    rdi = t83;

    // 0x180de769c: and edi, r12d
    rdi = t84;

    // 0x180de769f: mov r10, r14
    r10 = v6935;

    // 0x180de76a2: shr r10, 0x1c
    r10 = t85;

    // 0x180de76a6: mov r11d, r10d
    r11 = t86;

    // 0x180de76a9: and r11d, r12d
    r11 = t87;

    // 0x180de76ac: mov rcx, r14
    rcx = v6935;

    // 0x180de76af: shr rcx, 0x1b
    rcx = t88;

    // 0x180de76b3: and ecx, 0x430af87
    rcx = t89;

    // 0x180de76bd: seta dl
    rdx = t90;

    // 0x180de76c2: adc r10d, 0x21857c3
    r10 = t91;

    // 0x180de76c9: mov eax, r10d
    rax = t91;

    // 0x180de76cc: sub eax, ecx
    rax = t92;

    // 0x180de76ce: sub eax, edx
    rax = t93;

    // 0x180de76d0: mov ebx, eax
    rbx = t93;

    // 0x180de76d2: shl rax, 0x1c
    rax = t94;

    // 0x180de76d6: or rdi, rax
    rdi = t95;

    // 0x180de76d9: and ebx, r12d
    rbx = t96;

    // 0x180de76dc: mov rax, r14
    rax = v6935;

    // 0x180de76df: shr rax, 0x38
    rax = t97;

    // 0x180de76e3: mov rsi, r14
    rsi = v6935;

    // 0x180de76e6: shr rsi, 0x37
    rsi = t98;

    // 0x180de76ea: and sil, 0x42
    rsi = t99;

    // 0x180de76ee: and r10d, r12d
    r10 = t100;

    // 0x180de76f4: seta bl
    rbx = t101;

    // 0x180de76f7: add ecx, edx
    rcx = t102;

    // 0x180de76f9: neg ecx
    rcx = t103;

    // 0x180de7701: sete cl
    rcx = t104;

    // 0x180de7704: and dl, cl
    rdx = t105;

    // 0x180de7706: or dl, bl
    rdx = t106;

    // 0x180de7708: or dl, sil
    rdx = t107;

    // 0x180de770e: adc al, 0
    rax = t108;

    // 0x180de7710: sub al, dl
    rax = t109;

    // 0x180de7712: add al, 0x21
    rax = t110;

    // 0x180de7714: movzx eax, al
    rax = t111;

    // 0x180de7717: shl rax, 0x38
    rax = t112;

    // 0x180de7725: and rdi, rcx
    rdi = t113;

    // 0x180de7728: or rdi, rax
    rdi = t114;

    // 0x180de7735: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2796;

    // 0x180de773f: sub rax, rdi
    rax = t115;

    // 0x180de774c: add rcx, rax
    rcx = t116;

    // 0x180de774f: mov rdx, qword ptr [rbp - 8]
    rdx = v5667;

    // 0x180de7753: imul rcx, rdx
    rcx = v7461;

    // 0x180de7757: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3330;

    // 0x180de775e: mov r10, rbx
    r10 = v7475;

    // 0x180de7761: sub r10, rdi
    r10 = t117;

    // 0x180de7764: lea rax, [rcx + rdi]
    rax = t118;

    // 0x180de7768: sub r10, rcx
    r10 = t119;

    // 0x180de776b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6883;

    // 0x180de776f: or r9, rdi
    r9 = v7034;

    // 0x180de7772: imul r10, r9
    r10 = v7489;

    // 0x180de7776: add r10, rax
    r10 = t120;

    // 0x180de7779: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6044;

    // 0x180de777d: add rcx, qword ptr [rbp - 0xa8]
    rcx = t121;

    // 0x180de7784: mov rax, qword ptr [rbp - 0x68]
    rax = v6063;

    // 0x180de7788: imul rax, rdx
    rax = v7528;

    // 0x180de778c: sub rcx, rax
    rcx = t122;

    // 0x180de778f: imul rcx, r9
    rcx = v7534;

    // 0x180de77a4: add r11, rcx
    r11 = t123;

    // 0x180de77b4: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2980;

    // 0x180de77bb: mov rdx, r9
    rdx = v7581;

    // 0x180de77be: sub rdx, rcx
    rdx = t124;

    // 0x180de77cb: add rsi, rdx
    rsi = t125;

    // 0x180de77ce: imul rsi, r8
    rsi = v7595;

    // 0x180de77df: add rdx, rsi
    rdx = t126;

    // 0x180de77e2: mov rax, qword ptr [rbp - 0xa0]
    rax = v3373;

    // 0x180de77e9: sub rax, r14
    rax = t127;

    // 0x180de77ec: imul rax, qword ptr [rbp - 0x30]
    rax = v7627;

    // 0x180de77f1: add rax, r14
    rax = t128;

    // 0x180de7805: mov rax, qword ptr [rbp - 0xe8]
    rax = v3386;

    // 0x180de780c: imul r8, rax
    r8 = t129;

    // 0x180de7814: add r8, rax
    r8 = v7660;

    // 0x180de7817: mov rax, rbx
    rax = v7475;

    // 0x180de781a: mov rsi, rbx
    rsi = v7475;

    // 0x180de781d: shr rsi, 0x1c
    rsi = t130;

    // 0x180de7821: mov edi, r9d
    rdi = t131;

    // 0x180de7824: mov r14, r9
    r14 = v7581;

    // 0x180de7827: shl edi, 0x17
    rdi = t132;

    // 0x180de782a: mov ecx, edi
    rcx = t132;

    // 0x180de782c: lea r9d, [rdi + rsi]
    r9 = t133;

    // 0x180de7830: and edi, esi
    rdi = t134;

    // 0x180de7832: mov ebx, r9d
    rbx = t133;

    // 0x180de7835: sub r9d, edi
    r9 = t135;

    // 0x180de7838: and ebx, r12d
    rbx = t136;

    // 0x180de783b: and r12d, r9d
    r12 = t137;

    // 0x180de783e: shl r9, 0x1c
    r9 = t138;

    // 0x180de7842: mov esi, eax
    rsi = t139;

    // 0x180de7844: and esi, 0xfffffff
    rsi = t140;

    // 0x180de784a: or rsi, r9
    rsi = t141;

    // 0x180de784d: and ecx, 0xf800000
    rcx = t142;

    // 0x180de7853: shr rax, 0x38
    rax = t143;

    // 0x180de7857: shr r14d, 5
    r14 = t144;

    // 0x180de785b: mov edi, r14d
    rdi = t144;

    // 0x180de785e: and dil, al
    rdi = t145;

    // 0x180de7863: adc r14b, al
    r14 = t146;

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
    r14 = t147;

    // 0x180de78c6: and rsi, rax
    rsi = t148;

    // 0x180de78c9: movzx eax, r14b
    rax = t149;

    // 0x180de78cd: shl rax, 0x38
    rax = t150;

    // 0x180de78d1: or rsi, rax
    rsi = t151;

    // 0x180de78de: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3399;

    // 0x180de78e5: imul rax, rcx
    rax = t152;

    // 0x180de78e9: sub rcx, rsi
    rcx = t153;

    // 0x180de78ec: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7964;

    // 0x180de78f1: sub rax, rsi
    rax = t154;

    // 0x180de78f4: sub rax, rcx
    rax = t155;

    // 0x180de78f7: mov r11, qword ptr [rbp - 0x28]
    r11 = v6883;

    // 0x180de78ff: add rax, rcx
    rax = v7972;

    // 0x180de7902: add rax, rsi
    rax = t156;

    // 0x180de790d: mov rax, qword ptr [rbp - 0x58]
    rax = v3412;

    // 0x180de7911: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4819;

    // 0x180de791b: mov r8, qword ptr [rbp - 0x40]
    r8 = v6233;

    // 0x180de791f: or r15, r8
    r15 = v6949;

    // 0x180de7922: mov r14, qword ptr [rbp - 0x10]
    r14 = v5689;

    // 0x180de7926: or r15, r14
    r15 = v8039;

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
    rcx = t157;

    // 0x180de798f: sub rax, rcx
    rax = t158;

    // 0x180de7992: mov r15, qword ptr [rbp - 0x38]
    r15 = v6105;

    // 0x180de7996: or r14, r15
    r14 = v8158;

    // 0x180de7999: imul rax, r14
    rax = v8150;

    // 0x180de799d: add rdx, rax
    rdx = t159;

    // 0x180de79a0: mov r9, qword ptr [rbp - 0x78]
    r9 = v6306;

    // 0x180de79a4: sub r9, rdx
    r9 = t160;

    // 0x180de79a7: mov rdi, rdx
    rdi = v8171;

    // 0x180de79b4: add rdx, r9
    rdx = t161;

    // 0x180de79b7: add rax, rcx
    rax = t162;

    // 0x180de79be: add rax, rdx
    rax = v8201;

    // 0x180de79c1: add rdx, rdi
    rdx = v8189;

    // 0x180de79c4: sub r13, rdx
    r13 = t163;

    // 0x180de79d1: sub rcx, rax
    rcx = t164;

    // 0x180de79d8: sub r13, rcx
    r13 = v8229;

    // 0x180de79e5: add rdx, r13
    rdx = t165;

    // 0x180de79e8: add rcx, rax
    rcx = v8213;

    // 0x180de79f5: add rax, rcx
    rax = t166;

    // 0x180de79fc: add rax, rdx
    rax = v8279;

    // 0x180de7a11: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5718;

    // 0x180de7a1b: imul rax, r15
    rax = v8314;

    // 0x180de7a43: add rdx, rcx
    rdx = v8354;

    // 0x180de7a58: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t167;

    // 0x180de7a6a: add rax, rcx
    rax = t168;

    // 0x180de7a6d: imul rax, qword ptr [rbp - 8]
    rax = v8393;

    // 0x180de7a72: sub rcx, rax
    rcx = t169;

    // 0x180de7a7f: lea rsi, [rcx + rdx]
    rsi = t170;

    // 0x180de7a83: imul rsi, r14
    rsi = v8415;

    // 0x180de7a87: sub rcx, rsi
    rcx = t171;

    // 0x180de7a94: add rdi, rcx
    rdi = t172;

    // 0x180de7a9b: sub rcx, rdi
    rcx = v8421;

    // 0x180de7a9e: add rdx, rcx
    rdx = t173;

    // 0x180de7aa5: sub rcx, rdx
    rcx = v8443;

    // 0x180de7ab2: add r8, rcx
    r8 = t174;

    // 0x180de7ab9: add rax, qword ptr [rbp - 0x100]
    rax = t175;

    // 0x180de7ac0: add rax, rsi
    rax = t176;

    // 0x180de7ac3: add rax, rdi
    rax = v8493;

    // 0x180de7ac6: add rax, rdx
    rax = v8501;

    // 0x180de7ac9: add rax, r8
    rax = v8509;

    // 0x180de7ad6: add rcx, rax
    rcx = t177;

    // 0x180de7ad9: add rcx, rbx
    rcx = t178;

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
    rdx = t179;

    // 0x180c21a3e: mov rsi, rdx
    rsi = v8840;

    // 0x180c21a41: mov r8, rdx
    r8 = v8840;

    // 0x180c21a44: xor rsi, rax
    rsi = t180;

    // 0x180c21a47: imul rsi, rax
    rsi = t181;

    // 0x180c21a4b: mov rdx, rsi
    rdx = v8857;

    // 0x180c21a4e: shr rdx, 0x3c
    rdx = t182;

    // 0x180c21a52: mov r9, rsi
    r9 = v8857;

    // 0x180c21a58: shr r9, cl
    r9 = t183;

    // 0x180c21a5b: mov ecx, edx
    rcx = t184;

    // 0x180c21a5d: shr r9, cl
    r9 = t185;

    // 0x180c21a60: xor r9, rsi
    r9 = t186;

    // 0x180c21a63: imul r9, rax
    r9 = t187;

    // 0x180c21a67: mov r10, r9
    r10 = v8898;

    // 0x180c21a74: mov rsi, r8
    rsi = v8848;

    // 0x180c21a77: mov r9, r8
    r9 = v8848;

    // 0x180c21a7a: xor rsi, rax
    rsi = t188;

    // 0x180c21a7d: imul rsi, rax
    rsi = t189;

    // 0x180c21a81: mov rdx, rsi
    rdx = v8917;

    // 0x180c21a84: shr rdx, 0x3c
    rdx = t190;

    // 0x180c21a88: mov r8, rsi
    r8 = v8917;

    // 0x180c21a8e: shr r8, cl
    r8 = t191;

    // 0x180c21a91: mov ecx, edx
    rcx = t192;

    // 0x180c21a93: shr r8, cl
    r8 = t193;

    // 0x180c21a96: xor r8, rsi
    r8 = t194;

    // 0x180c21a99: imul r8, rax
    r8 = t195;

    // 0x180c21a9d: xor r8, r10
    r8 = t196;

    // 0x180c21aaa: xor rax, r8
    rax = t197;

    // 0x180c21abb: mov rsi, r9
    rsi = v8908;

    // 0x180c21ac5: xor rsi, rax
    rsi = t198;

    // 0x180c21ac8: imul rsi, rax
    rsi = t199;

    // 0x180c21acc: mov rdx, rsi
    rdx = v9011;

    // 0x180c21acf: shr rdx, 0x3c
    rdx = t200;

    // 0x180c21ad3: mov r8, rsi
    r8 = v9011;

    // 0x180c21add: shr r8, cl
    r8 = t201;

    // 0x180c21ae0: mov ecx, edx
    rcx = t202;

    // 0x180c21ae2: shr r8, cl
    r8 = t203;

    // 0x180c21ae5: xor r8, rsi
    r8 = t204;

    // 0x180c21ae8: imul r8, rax
    r8 = t205;

    // 0x180c21aec: xor r8, r10
    r8 = t206;

    // 0x180c21b00: xor rax, r8
    rax = t207;

    // 0x180c21b11: mov rsi, r9
    rsi = v8908;

    // 0x180c21b14: xor rsi, rax
    rsi = t208;

    // 0x180c21b17: imul rsi, rax
    rsi = t209;

    // 0x180c21b1b: mov rdx, rsi
    rdx = v9112;

    // 0x180c21b1e: shr rdx, 0x3c
    rdx = t210;

    // 0x180c21b22: mov r15, rsi
    r15 = v9112;

    // 0x180c21b28: shr r15, cl
    r15 = t211;

    // 0x180c21b2b: mov ecx, edx
    rcx = t212;

    // 0x180c21b2d: shr r15, cl
    r15 = t213;

    // 0x180c21b30: xor r15, rsi
    r15 = t214;

    // 0x180c21b33: imul r15, rax
    r15 = t215;

    // 0x180c21b40: xor r15, r10
    r15 = t216;

    // 0x180c21b4f: xor r11, r15
    r11 = t217;

    // 0x180c21b52: sete al
    rax = t218;

    // 0x180c21b59: mov rcx, qword ptr [r13 + 8]
    rcx = v7838;

    // 0x180c21b67: mov r15, rcx
    r15 = v9213;

    // 0x180c21b6a: mov rbx, rcx
    rbx = v9213;

    // 0x180c21b6d: xor r15, r8
    r15 = t219;

    // 0x180c21b70: imul r15, r8
    r15 = t220;

    // 0x180c21b74: mov rsi, r15
    rsi = v9228;

    // 0x180c21b77: shr rsi, 0x3c
    rsi = t221;

    // 0x180c21b81: mov rdx, r15
    rdx = v9228;

    // 0x180c21b86: shr rdx, cl
    rdx = t222;

    // 0x180c21b89: mov ecx, esi
    rcx = t223;

    // 0x180c21b8b: shr rdx, cl
    rdx = t224;

    // 0x180c21b98: mov rsi, rbx
    rsi = v9219;

    // 0x180c21b9b: xor rsi, r14
    rsi = t225;

    // 0x180c21b9e: imul rsi, r14
    rsi = t226;

    // 0x180c21ba2: mov r9, rsi
    r9 = v9290;

    // 0x180c21ba5: shr r9, 0x3c
    r9 = t227;

    // 0x180c21ba9: mov r13, rsi
    r13 = v9290;

    // 0x180c21bae: shr r13, cl
    r13 = t228;

    // 0x180c21bb1: mov ecx, r9d
    rcx = t229;

    // 0x180c21bb4: shr r13, cl
    r13 = t230;

    // 0x180c21bb7: xor rdx, r15
    rdx = t231;

    // 0x180c21bba: imul rdx, r8
    rdx = t232;

    // 0x180c21bbe: xor r13, rsi
    r13 = t233;

    // 0x180c21bc1: imul r13, r14
    r13 = t234;

    // 0x180c21bc5: xor r13, rdx
    r13 = t235;

    // 0x180c21bc8: mov r15, rdx
    r15 = v9331;

    // 0x180c21bd5: mov rdx, rbx
    rdx = v9219;

    // 0x180c21bd8: mov r9, rbx
    r9 = v9219;

    // 0x180c21bdb: xor r9, r8
    r9 = t236;

    // 0x180c21bde: imul r9, r8
    r9 = t237;

    // 0x180c21be2: mov rsi, r9
    rsi = v9368;

    // 0x180c21be5: shr rsi, 0x3c
    rsi = t238;

    // 0x180c21be9: mov r14, r9
    r14 = v9368;

    // 0x180c21bf3: shr r14, cl
    r14 = t239;

    // 0x180c21bf6: mov ecx, esi
    rcx = t240;

    // 0x180c21bf8: shr r14, cl
    r14 = t241;

    // 0x180c21c05: xor rcx, r13
    rcx = t242;

    // 0x180c21c08: xor r14, r9
    r14 = t243;

    // 0x180c21c0b: imul r14, r8
    r14 = t244;

    // 0x180c21c0f: xor r14, r15
    r14 = t245;

    // 0x180c21c12: mov r8, r15
    r8 = v9353;

    // 0x180c21c26: xor rsi, r14
    rsi = t246;

    // 0x180c21c3d: mov rdi, r12
    rdi = v8678;

    // 0x180c21c4a: or rsi, rcx
    rsi = t247;

    // 0x180c21c4d: sete r15b
    r15 = t248;

    // 0x180c21c5b: mov r14, rdx
    r14 = v9357;

    // 0x180c21c5e: mov r12, rdx
    r12 = v9357;

    // 0x180c21c68: xor r14, r9
    r14 = t249;

    // 0x180c21c6b: imul r14, r9
    r14 = t250;

    // 0x180c21c6f: mov rsi, r14
    rsi = v9536;

    // 0x180c21c72: shr rsi, 0x3c
    rsi = t251;

    // 0x180c21c76: mov r13, r14
    r13 = v9536;

    // 0x180c21c7b: shr r13, cl
    r13 = t252;

    // 0x180c21c7e: mov ecx, esi
    rcx = t253;

    // 0x180c21c80: shr r13, cl
    r13 = t254;

    // 0x180c21c83: xor r13, r14
    r13 = t255;

    // 0x180c21c86: imul r13, r9
    r13 = t256;

    // 0x180c21c8a: and r15b, dil
    r15 = t257;

    // 0x180c21c8d: xor r13, r8
    r13 = t258;

    // 0x180c21ca2: sete dl
    rdx = t259;

    // 0x180c21ca5: movzx ecx, r15b
    rcx = t260;

    // 0x180c21ca9: and edx, ecx
    rdx = t261;

    // 0x180c21cb2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9083;

    // 0x180c21cb6: or rsi, qword ptr [rbp - 0x28]
    rsi = t262;

    // 0x180c21cbe: mov r8, qword ptr [rbp - 0xf0]
    r8 = v8642;

    // 0x180c21cc5: mov r14, qword ptr [r8 + 0x178]
    r14 = v2057;

    // 0x180c21cd6: imul rdi, r14
    rdi = t263;

    // 0x180c21cde: mov rcx, qword ptr [r8 + 0x38]
    rcx = v7851;

    // 0x180c21ce2: add rcx, rdi
    rcx = t264;

    // 0x180c21cfd: mov rcx, rdx
    rcx = v9614;

    // 0x180c21d00: or rcx, rax
    rcx = t265;

    // 0x180c21d0a: or r11, rsi
    r11 = t266;

    // 0x180c21d0d: setne al
    rax = t267;

    // 0x180c21d10: or al, bl
    rax = t267;

    // 0x180c21d12: and al, r10b
    rax = t268;

    // 0x180c21d15: movzx edx, al
    rdx = t269;

    // 0x180c21d18: or rdx, rcx
    rdx = t270;

    // 0x180c21d2c: imul rax, rdx
    rax = t271;

    // 0x180c21d3a: add rcx, rax
    rcx = t272;

    // 0x180c21d3d: imul rcx, qword ptr [r8 + 0xb8]
    rcx = t273;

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
    r12 = t274;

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
    r14 = t275;

    // 0x180c21f4f: imul r14, rax
    r14 = t276;

    // 0x180c21f53: mov rsi, r14
    rsi = v10426;

    // 0x180c21f56: shr rsi, 0x3c
    rsi = t277;

    // 0x180c21f60: mov r9, r14
    r9 = v10426;

    // 0x180c21f65: shr r9, cl
    r9 = t278;

    // 0x180c21f68: mov ecx, esi
    rcx = t279;

    // 0x180c21f6a: shr r9, cl
    r9 = t280;

    // 0x180c21f6d: xor r9, r14
    r9 = t281;

    // 0x180c21f70: imul r9, rax
    r9 = t282;

    // 0x180c21f7e: mov r15, rdx
    r15 = v10417;

    // 0x180c21f81: xor r15, r14
    r15 = t283;

    // 0x180c21f84: imul r15, r14
    r15 = t284;

    // 0x180c21f88: mov rsi, r15
    rsi = v10497;

    // 0x180c21f8b: shr rsi, 0x3c
    rsi = t285;

    // 0x180c21f8f: mov rax, r15
    rax = v10497;

    // 0x180c21f94: shr rax, cl
    rax = t286;

    // 0x180c21f97: mov ecx, esi
    rcx = t287;

    // 0x180c21f99: shr rax, cl
    rax = t288;

    // 0x180c21f9c: xor rax, r15
    rax = t289;

    // 0x180c21f9f: imul rax, r14
    rax = t290;

    // 0x180c21fa3: xor r9, rax
    r9 = t291;

    // 0x180c21fb0: add r12, r9
    r12 = t292;

    // 0x180c21fbd: mov r14, rdx
    r14 = v10417;

    // 0x180c21fc0: xor r14, r9
    r14 = t293;

    // 0x180c21fc3: imul r14, r9
    r14 = t294;

    // 0x180c21fc7: mov rsi, r14
    rsi = v10570;

    // 0x180c21fca: shr rsi, 0x3c
    rsi = t295;

    // 0x180c21fce: mov r15, r14
    r15 = v10570;

    // 0x180c21fd3: shr r15, cl
    r15 = t296;

    // 0x180c21fd6: mov ecx, esi
    rcx = t297;

    // 0x180c21fd8: shr r15, cl
    r15 = t298;

    // 0x180c21fdb: xor r15, r14
    r15 = t299;

    // 0x180c21fde: imul r15, r9
    r15 = t300;

    // 0x180c21fe2: xor r15, rax
    r15 = t301;

    // 0x180c21fef: xor r9, r15
    r9 = t302;

    // 0x180c21ffc: mov r15, rdx
    r15 = v10417;

    // 0x180c22006: xor r15, r14
    r15 = t303;

    // 0x180c22009: imul r15, r14
    r15 = t304;

    // 0x180c2200d: mov rsi, r15
    rsi = v10653;

    // 0x180c22010: shr rsi, 0x3c
    rsi = t305;

    // 0x180c22014: mov r13, r15
    r13 = v10653;

    // 0x180c22019: shr r13, cl
    r13 = t306;

    // 0x180c2201c: mov ecx, esi
    rcx = t307;

    // 0x180c2201e: shr r13, cl
    r13 = t308;

    // 0x180c22021: xor r13, r15
    r13 = t309;

    // 0x180c22024: imul r13, r14
    r13 = t310;

    // 0x180c22028: xor r13, rax
    r13 = t311;

    // 0x180c22035: xor rcx, r13
    rcx = t312;

    // 0x180c2203b: or rcx, r9
    rcx = t313;

    // 0x180c2203e: sete r14b
    r14 = t314;

    // 0x180c2204c: mov r15, rdx
    r15 = v10417;

    // 0x180c2204f: xor r15, r9
    r15 = t315;

    // 0x180c22052: imul r15, r9
    r15 = t316;

    // 0x180c22056: mov rsi, r15
    rsi = v10741;

    // 0x180c22059: shr rsi, 0x3c
    rsi = t317;

    // 0x180c2205d: mov r13, r15
    r13 = v10741;

    // 0x180c22062: shr r13, cl
    r13 = t318;

    // 0x180c22065: mov ecx, esi
    rcx = t319;

    // 0x180c22067: shr r13, cl
    r13 = t320;

    // 0x180c2206a: xor r13, r15
    r13 = t321;

    // 0x180c2206d: imul r13, r9
    r13 = t322;

    // 0x180c22071: xor r13, rax
    r13 = t323;

    // 0x180c22084: sete r9b
    r9 = t324;

    // 0x180c22088: and r9d, r14d
    r9 = t325;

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
    r9 = t326;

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
    r12 = t327;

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
    r12 = t328;

    // 0x180c22202: sub rdi, r12
    rdi = t329;

    // 0x180c2220f: add r8, rdi
    r8 = t330;

    // 0x180c2221a: add r8, r12
    r8 = v11239;

    // 0x180c2221d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8578;

    // 0x180c22223: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8627;

    // 0x180c22233: sub r9, r8
    r9 = t331;

    // 0x180c22239: imul r9, rax
    r9 = v11303;

    // 0x180c2223d: mov r12, rax
    r12 = v11311;

    // 0x180c22245: sete al
    rax = t332;

    // 0x180c22248: and al, cl
    rax = t333;

    // 0x180c22254: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8908;

    // 0x180c2225b: xor rdi, rdx
    rdi = t334;

    // 0x180c2225e: imul rdi, rdx
    rdi = t335;

    // 0x180c22262: mov rsi, rdi
    rsi = v11347;

    // 0x180c22265: shr rsi, 0x3c
    rsi = t336;

    // 0x180c22269: mov r10, rdi
    r10 = v11347;

    // 0x180c2226f: shr r10, cl
    r10 = t337;

    // 0x180c22272: mov ecx, esi
    rcx = t338;

    // 0x180c22274: shr r10, cl
    r10 = t339;

    // 0x180c22277: movzx eax, al
    rax = t340;

    // 0x180c2227a: mov r15, qword ptr [rbp - 0x58]
    r15 = v9200;

    // 0x180c2227e: and r15d, eax
    r15 = t341;

    // 0x180c22281: xor r10, rdi
    r10 = t342;

    // 0x180c22284: imul r10, rdx
    r10 = t343;

    // 0x180c22288: xor r10, qword ptr [rbp - 0xa0]
    r10 = t344;

    // 0x180c2228f: sub r10, r8
    r10 = t345;

    // 0x180c22292: sub r10, r9
    r10 = t346;

    // 0x180c2229f: add rsi, r10
    rsi = t347;

    // 0x180c222ac: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9357;

    // 0x180c222b3: xor rcx, rdx
    rcx = t348;

    // 0x180c222b6: imul rcx, rdx
    rcx = t349;

    // 0x180c222ba: mov rax, rcx
    rax = v11450;

    // 0x180c222bd: shr rax, 0x3c
    rax = t350;

    // 0x180c222c1: mov r10, rcx
    r10 = v11450;

    // 0x180c222c4: mov rdi, rcx
    rdi = v11450;

    // 0x180c222c7: mov cl, byte ptr [rbp - 0x70]
    rcx = t351;

    // 0x180c222ca: shr r10, cl
    r10 = t352;

    // 0x180c222cd: mov ecx, eax
    rcx = t353;

    // 0x180c222cf: shr r10, cl
    r10 = t354;

    // 0x180c222d2: xor r10, rdi
    r10 = t355;

    // 0x180c222d5: imul r10, rdx
    r10 = t356;

    // 0x180c222d9: xor r10, qword ptr [rbp - 0x128]
    r10 = t357;

    // 0x180c222e4: imul rsi, r15
    rsi = t358;

    // 0x180c222e8: lea rax, [r9 + rsi]
    rax = t359;

    // 0x180c222ec: add rax, r8
    rax = t360;

    // 0x180c222ef: mov rcx, r10
    rcx = v11497;

    // 0x180c222f2: sub rcx, r8
    rcx = t361;

    // 0x180c222f5: sub rcx, r9
    rcx = t362;

    // 0x180c222f8: sub rcx, rsi
    rcx = t363;

    // 0x180c22305: sub rdx, rax
    rdx = t364;

    // 0x180c22308: imul rdx, qword ptr [rbp - 0xf8]
    rdx = v11557;

    // 0x180c22310: sub rcx, rdx
    rcx = t365;

    // 0x180c2231d: add rsi, rcx
    rsi = t366;

    // 0x180c22320: add rax, qword ptr [rbp - 0x108]
    rax = t367;

    // 0x180c22327: add rax, rdx
    rax = t368;

    // 0x180c22334: add rcx, rax
    rcx = t369;

    // 0x180c22337: imul rsi, qword ptr [rbp - 0x100]
    rsi = t370;

    // 0x180c2233f: add rcx, rsi
    rcx = t371;

    // 0x180c2234f: mov rax, r15
    rax = v11388;

    // 0x180c22352: mov r8, r15
    r8 = v11388;

    // 0x180c22355: or rax, r11
    rax = v11645;

    // 0x180c22358: imul rax, qword ptr [rbp - 0x80]
    rax = t372;

    // 0x180c22367: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t373;

    // 0x180c22373: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9658;

    // 0x180c22377: add rcx, qword ptr [rbp - 0xd0]
    rcx = t374;

    // 0x180c2237e: sub rcx, rax
    rcx = t375;

    // 0x180c22381: add rax, rdx
    rax = t376;

    // 0x180c22384: mov r10, qword ptr [rbp - 0xe0]
    r10 = v9722;

    // 0x180c2238b: imul rcx, r10
    rcx = t377;

    // 0x180c2238f: add rcx, rax
    rcx = t378;

    // 0x180c22396: mov al, byte ptr [rbp - 0x68]
    rax = t379;

    // 0x180c22399: or al, byte ptr [rbp - 0x88]
    rax = t380;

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
    rdx = t381;

    // 0x180c223e6: sub rsi, rcx
    rsi = t382;

    // 0x180c223e9: mov rcx, rdx
    rcx = v11834;

    // 0x180c223ec: imul rcx, r8
    rcx = t383;

    // 0x180c223f0: add rax, rcx
    rax = t384;

    // 0x180c223f3: sub rsi, rcx
    rsi = t385;

    // 0x180c223f6: imul rsi, r10
    rsi = t386;

    // 0x180c223fa: add rsi, rax
    rsi = t387;

    // 0x180c22404: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9932;

    // 0x180c22408: mov r12, qword ptr [rbp - 0x90]
    r12 = v9867;

    // 0x180c2240f: sub r12, rdx
    r12 = t388;

    // 0x180c22412: mov rax, r9
    rax = v11765;

    // 0x180c22423: mov rdi, rbx
    rdi = v11288;

    // 0x180c22429: add rdx, rax
    rdx = v11895;

    // 0x180c2242c: sub rcx, rdx
    rcx = t389;

    // 0x180c22439: add rbx, rcx
    rbx = t390;

    // 0x180c2243c: imul rbx, r14
    rbx = v11942;

    // 0x180c22444: add rax, rbx
    rax = v11950;

    // 0x180c22447: sub r12, rax
    r12 = t391;

    // 0x180c2244a: mov r9, qword ptr [rbp - 0x98]
    r9 = v9906;

    // 0x180c22451: mov eax, r9d
    rax = t392;

    // 0x180c22454: sub rax, rdx
    rax = t393;

    // 0x180c22457: sub rax, rbx
    rax = t394;

    // 0x180c2245a: add rbx, rdx
    rbx = t395;

    // 0x180c2245d: mov rcx, r8
    rcx = v11647;

    // 0x180c22460: imul r12, r8
    r12 = t396;

    // 0x180c22464: sub rax, r12
    rax = t397;

    // 0x180c22467: add rbx, r12
    rbx = t398;

    // 0x180c2246a: imul rax, r10
    rax = t399;

    // 0x180c2246e: add rbx, rax
    rbx = t400;

    // 0x180c22478: mov rax, r15
    rax = v11782;

    // 0x180c2247b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9958;

    // 0x180c22482: sub rax, r8
    rax = t401;

    // 0x180c22485: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9159;

    // 0x180c22489: mov r15, rdx
    r15 = v12067;

    // 0x180c2248c: or r15, r14
    r15 = v12069;

    // 0x180c2248f: or r15, r10
    r15 = t402;

    // 0x180c22492: mov rbx, qword ptr [rbp - 0x40]
    rbx = v11172;

    // 0x180c22496: or r15, rbx
    r15 = v12078;

    // 0x180c22499: or r15, rcx
    r15 = t403;

    // 0x180c2249c: mov r14, rcx
    r14 = v12010;

    // 0x180c224a3: imul r15, rax
    r15 = t404;

    // 0x180c224a7: add r15, r8
    r15 = t405;

    // 0x180c224bb: imul rax, r9
    rax = t406;

    // 0x180c224c5: lea ecx, [rax + rdi]
    rcx = t407;

    // 0x180c224c8: add ecx, 0xedbe6bf1
    rcx = t408;

    // 0x180c224ce: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9893;

    // 0x180c224d5: sub r8, rcx
    r8 = t409;

    // 0x180c224d8: or r11, r10
    r11 = v11703;

    // 0x180c224db: or r11, r14
    r11 = t410;

    // 0x180c224de: imul r11, r8
    r11 = t411;

    // 0x180c224e2: add r11, rcx
    r11 = t412;

    // 0x180c224f3: imul rdi, r9
    rdi = t413;

    // 0x180c224f7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9767;

    // 0x180c224fe: imul rdi, rcx
    rdi = t414;

    // 0x180c22502: add rdi, rax
    rdi = t415;

    // 0x180c22516: imul rax, rcx
    rax = t416;

    // 0x180c22524: add rsi, rax
    rsi = t417;

    // 0x180c22531: imul rax, qword ptr [rbp - 0xc8]
    rax = t418;

    // 0x180c22539: imul rax, rcx
    rax = t419;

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
    rdi = t420;

    // 0x180c22589: imul rsi, qword ptr [rbp - 0xd0]
    rsi = t421;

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
    rcx = t422;

    // 0x180c2273f: add rax, rcx
    rax = t423;

    // 0x180c22750: mov rax, qword ptr [rbp - 0x30]
    rax = v9932;

    // 0x180c22754: and rax, rsi
    rax = t424;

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
    rax = t425;

    // 0x180c22834: imul eax, edi
    rax = t426;

    // 0x180c2284a: imul rsi, qword ptr [rbp - 0x78]
    rsi = t427;

    // 0x180c22853: imul ecx, edi
    rcx = t428;

    // 0x180c22856: add ecx, eax
    rcx = t429;

    // 0x180c22858: shl rcx, 0x21
    rcx = t430;

    // 0x180c2285c: add rcx, rsi
    rcx = t431;

    // 0x180c2285f: lea edx, [rcx - 0x429009]
    rdx = t432;

    // 0x180c22865: and edx, ebx
    rdx = t433;

    // 0x180c22867: mov rax, rcx
    rax = v13436;

    // 0x180c2286a: mov r9, rcx
    r9 = v13436;

    // 0x180c2286d: shr rax, 0x18
    rax = t434;

    // 0x180c22879: setb cl
    rcx = t435;

    // 0x180c2287c: add eax, ecx
    rax = t436;

    // 0x180c22883: lea edi, [rax + rsi]
    rdi = t437;

    // 0x180c22886: and ebx, edi
    rbx = t438;

    // 0x180c22888: shl rdi, 0x18
    rdi = t439;

    // 0x180c2288c: or rdx, rdi
    rdx = t440;

    // 0x180c2288f: shr r9, 0x30
    r9 = t441;

    // 0x180c2289a: sete dil
    rdi = t442;

    // 0x180c2289e: and edi, ecx
    rdi = t443;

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
    rax = t444;

    // 0x180c2292e: or eax, edi
    rax = t445;

    // 0x180c22930: add eax, r9d
    rax = t446;

    // 0x180c22933: add eax, 0x1517
    rax = t447;

    // 0x180c22938: and rdx, r11
    rdx = t448;

    // 0x180c2293b: add rdx, qword ptr [rbp - 0x98]
    rdx = v13725;

    // 0x180c22942: shl rax, 0x30
    rax = t449;

    // 0x180c22946: add rdx, rax
    rdx = t450;

    // 0x180c22949: sub rdx, r8
    rdx = t451;

    // 0x180c2294c: mov rax, qword ptr [rbp - 0x80]
    rax = v12991;

    // 0x180c22950: sub rdx, rax
    rdx = t452;

    // 0x180c22953: sub r14, rax
    r14 = t453;

    // 0x180c22956: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9707;

    // 0x180c2295d: imul rdx, rdi
    rdx = v13765;

    // 0x180c22961: mov rax, qword ptr [rbp - 0x10]
    rax = v13006;

    // 0x180c22965: add rax, rdx
    rax = t454;

    // 0x180c22968: sub r14, rdx
    r14 = t455;

    // 0x180c2296b: mov r8, qword ptr [rbp - 0x100]
    r8 = v9614;

    // 0x180c22972: imul r14, r8
    r14 = t456;

    // 0x180c22976: add r14, rax
    r14 = t457;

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
    rdx = t458;

    // 0x180c229d9: or rsi, r9
    rsi = t459;

    // 0x180c229dc: mov r9, qword ptr [rbp - 0xe8]
    r9 = v10417;

    // 0x180c229e3: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9919;

    // 0x180c229ea: sub r9, r10
    r9 = t460;

    // 0x180c229ed: mov r15, qword ptr [rbp - 0xa0]
    r15 = v11756;

    // 0x180c229f8: mov r14, qword ptr [rbp - 0x38]
    r14 = v11662;

    // 0x180c229fc: sub r14, r10
    r14 = t461;

    // 0x180c229ff: sub r14, r15
    r14 = v13933;

    // 0x180c22a02: imul r14, rsi
    r14 = t462;

    // 0x180c22a06: lea rsi, [r15 + r10]
    rsi = v13915;

    // 0x180c22a0a: sub r9, r15
    r9 = v13917;

    // 0x180c22a0d: add rsi, r14
    rsi = t463;

    // 0x180c22a10: sub r9, r14
    r9 = t464;

    // 0x180c22a13: imul r9, qword ptr [rbp - 0xe0]
    r9 = t465;

    // 0x180c22a1b: add r9, rsi
    r9 = t466;

    // 0x180c22a30: add rsi, qword ptr [rbp - 0x108]
    rsi = t467;

    // 0x180c22a37: add rsi, qword ptr [rbp - 0x48]
    rsi = t468;

    // 0x180c22a43: sub r11, rdx
    r11 = t469;

    // 0x180c22a50: add rsi, r11
    rsi = t470;

    // 0x180c22a53: imul rsi, rdi
    rsi = v14041;

    // 0x180c22a57: sub r11, rsi
    r11 = t471;

    // 0x180c22a64: add rdi, r11
    rdi = t472;

    // 0x180c22a67: imul rdi, r8
    rdi = t473;

    // 0x180c22a6b: add rax, qword ptr [rbp - 0x140]
    rax = v9822;

    // 0x180c22a75: add rax, rdx
    rax = t474;

    // 0x180c22a78: add rax, rsi
    rax = t475;

    // 0x180c22a7b: add rax, rdi
    rax = t476;

    // 0x180c22a88: add rcx, rax
    rcx = t477;

    // 0x180c22a8b: add rcx, rbx
    rcx = t478;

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
    *(uint8_t*)0x7fff001fee4f = t479;
    *(uint8_t*)0x7fff001fee4e = t480;
    *(uint8_t*)0x7fff001fee4d = t481;
    *(uint8_t*)0x7fff001fee4c = t482;
    *(uint8_t*)0x7fff001fee4b = t483;
    *(uint8_t*)0x7fff001fee4a = t484;
    *(uint8_t*)0x7fff001fee49 = t485;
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
    *(uint8_t*)0x7fff001fee7f = t486;
    *(uint8_t*)0x7fff001fee7e = t487;
    *(uint8_t*)0x7fff001fee7d = t488;
    *(uint8_t*)0x7fff001fee7c = t489;
    *(uint8_t*)0x7fff001fee7b = t490;
    *(uint8_t*)0x7fff001fee7a = t491;
    *(uint8_t*)0x7fff001fee79 = t492;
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
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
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
    *(uint8_t*)0x7fff001feebf = t500;
    *(uint8_t*)0x7fff001feebe = t501;
    *(uint8_t*)0x7fff001feebd = t502;
    *(uint8_t*)0x7fff001feebc = t503;
    *(uint8_t*)0x7fff001feebb = t504;
    *(uint8_t*)0x7fff001feeba = t505;
    *(uint8_t*)0x7fff001feeb9 = t506;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t507;
    *(uint8_t*)0x7fff001feec6 = t508;
    *(uint8_t*)0x7fff001feec5 = t509;
    *(uint8_t*)0x7fff001feec4 = t510;
    *(uint8_t*)0x7fff001feec3 = t511;
    *(uint8_t*)0x7fff001feec2 = t512;
    *(uint8_t*)0x7fff001feec1 = t513;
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
    *(uint8_t*)0x7fff001feee7 = t514;
    *(uint8_t*)0x7fff001feee6 = t515;
    *(uint8_t*)0x7fff001feee5 = t516;
    *(uint8_t*)0x7fff001feee4 = t517;
    *(uint8_t*)0x7fff001feee3 = t518;
    *(uint8_t*)0x7fff001feee2 = t519;
    *(uint8_t*)0x7fff001feee1 = t520;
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
    *(uint8_t*)0x7fff001feeff = t521;
    *(uint8_t*)0x7fff001feefe = t522;
    *(uint8_t*)0x7fff001feefd = t523;
    *(uint8_t*)0x7fff001feefc = t524;
    *(uint8_t*)0x7fff001feefb = t525;
    *(uint8_t*)0x7fff001feefa = t526;
    *(uint8_t*)0x7fff001feef9 = t527;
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
    *(uint8_t*)0x7fff001fef0f = t528;
    *(uint8_t*)0x7fff001fef0e = t529;
    *(uint8_t*)0x7fff001fef0d = t530;
    *(uint8_t*)0x7fff001fef0c = t531;
    *(uint8_t*)0x7fff001fef0b = t532;
    *(uint8_t*)0x7fff001fef0a = t533;
    *(uint8_t*)0x7fff001fef09 = t534;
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
    *(uint8_t*)0x7fff001fef37 = t535;
    *(uint8_t*)0x7fff001fef36 = t536;
    *(uint8_t*)0x7fff001fef35 = t537;
    *(uint8_t*)0x7fff001fef34 = t538;
    *(uint8_t*)0x7fff001fef33 = t539;
    *(uint8_t*)0x7fff001fef32 = t540;
    *(uint8_t*)0x7fff001fef31 = t541;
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
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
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
    *(uint8_t*)0x7fff001fef7f = t549;
    *(uint8_t*)0x7fff001fef7e = t550;
    *(uint8_t*)0x7fff001fef7d = t551;
    *(uint8_t*)0x7fff001fef7c = t552;
    *(uint8_t*)0x7fff001fef7b = t553;
    *(uint8_t*)0x7fff001fef7a = t554;
    *(uint8_t*)0x7fff001fef79 = t555;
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
    *(uint8_t*)0x7fff001fefbf = t556;
    *(uint8_t*)0x7fff001fefbe = t557;
    *(uint8_t*)0x7fff001fefbd = t558;
    *(uint8_t*)0x7fff001fefbc = t559;
    *(uint8_t*)0x7fff001fefbb = t560;
    *(uint8_t*)0x7fff001fefba = t561;
    *(uint8_t*)0x7fff001fefb9 = t562;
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

    // 0x180409cfe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808d8dba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808d8dcb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180de6873: push rbp
    *(uint8_t*)0x7fff001fee37 = t556;
    *(uint8_t*)0x7fff001fee36 = t557;
    *(uint8_t*)0x7fff001fee35 = t558;
    *(uint8_t*)0x7fff001fee34 = t559;
    *(uint8_t*)0x7fff001fee33 = t560;
    *(uint8_t*)0x7fff001fee32 = t561;
    *(uint8_t*)0x7fff001fee31 = t562;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180de68ad: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x526700b24f4008db;

    // 0x180de68c1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x526700b24f4008dc;

    // 0x180de68cf: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x180de691f: mov ecx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x180de6954: mov ecx, edx
    *(bytes<0>*)<sym> = t564;

    // 0x180de6983: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t565;
    *(uint8_t*)0x7fff001fed86 = t566;
    *(uint8_t*)0x7fff001fed85 = t567;
    *(uint8_t*)0x7fff001fed84 = t568;
    *(uint8_t*)0x7fff001fed83 = t569;
    *(uint8_t*)0x7fff001fed82 = t570;
    *(uint8_t*)0x7fff001fed81 = t571;
    *(uint64_t*)0x7fff001fed80 = v2980;

    // 0x180de69a6: mov ecx, edx
    *(bytes<0>*)<sym> = t572;

    // 0x180de69b5: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t573;
    *(uint8_t*)0x7fff001fee1e = t574;
    *(uint8_t*)0x7fff001fee1d = t575;
    *(uint8_t*)0x7fff001fee1c = t576;
    *(uint8_t*)0x7fff001fee1b = t577;
    *(uint8_t*)0x7fff001fee1a = t578;
    *(uint8_t*)0x7fff001fee19 = t579;
    *(uint64_t*)0x7fff001fee18 = v3041;

    // 0x180de69f2: mov ecx, edx
    *(bytes<0>*)<sym> = t580;

    // 0x180de6a0b: cmp r9, rcx
    *(bytes<0>*)<sym> = t581;

    // 0x180de6a12: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3241;

    // 0x180de6a21: and edx, esi
    *(bytes<0>*)<sym> = t582;

    // 0x180de6a23: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t583;
    *(uint8_t*)0x7fff001fed76 = t584;
    *(uint8_t*)0x7fff001fed75 = t585;
    *(uint8_t*)0x7fff001fed74 = t586;
    *(uint8_t*)0x7fff001fed73 = t587;
    *(uint8_t*)0x7fff001fed72 = t588;
    *(uint8_t*)0x7fff001fed71 = t589;
    *(uint64_t*)0x7fff001fed70 = v3259;

    // 0x180de6a3d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t590;
    *(uint8_t*)0x7fff001fed36 = t591;
    *(uint8_t*)0x7fff001fed35 = t592;
    *(uint8_t*)0x7fff001fed34 = t593;
    *(uint8_t*)0x7fff001fed33 = t594;
    *(uint8_t*)0x7fff001fed32 = t595;
    *(uint8_t*)0x7fff001fed31 = t596;
    *(uint64_t*)0x7fff001fed30 = v3283;

    // 0x180de6a52: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t597;
    *(uint8_t*)0x7fff001fed9e = t598;
    *(uint8_t*)0x7fff001fed9d = t599;
    *(uint8_t*)0x7fff001fed9c = t600;
    *(uint8_t*)0x7fff001fed9b = t601;
    *(uint8_t*)0x7fff001fed9a = t602;
    *(uint8_t*)0x7fff001fed99 = t603;
    *(uint64_t*)0x7fff001fed98 = v3304;

    // 0x180de6a5e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t604;
    *(uint8_t*)0x7fff001fed56 = t605;
    *(uint8_t*)0x7fff001fed55 = t606;
    *(uint8_t*)0x7fff001fed54 = t607;
    *(uint8_t*)0x7fff001fed53 = t608;
    *(uint8_t*)0x7fff001fed52 = t609;
    *(uint8_t*)0x7fff001fed51 = t610;
    *(uint64_t*)0x7fff001fed50 = v3317;

    // 0x180de6a6a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t611;
    *(uint8_t*)0x7fff001fed46 = t612;
    *(uint8_t*)0x7fff001fed45 = t613;
    *(uint8_t*)0x7fff001fed44 = t614;
    *(uint8_t*)0x7fff001fed43 = t615;
    *(uint8_t*)0x7fff001fed42 = t616;
    *(uint8_t*)0x7fff001fed41 = t617;
    *(uint64_t*)0x7fff001fed40 = v3330;

    // 0x180de6a79: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t618;
    *(uint8_t*)0x7fff001fed8e = t619;
    *(uint8_t*)0x7fff001fed8d = t620;
    *(uint8_t*)0x7fff001fed8c = t621;
    *(uint8_t*)0x7fff001fed8b = t622;
    *(uint8_t*)0x7fff001fed8a = t623;
    *(uint8_t*)0x7fff001fed89 = t624;
    *(uint64_t*)0x7fff001fed88 = v3343;

    // 0x180de6a98: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t625;
    *(uint8_t*)0x7fff001fee26 = t626;
    *(uint8_t*)0x7fff001fee25 = t627;
    *(uint8_t*)0x7fff001fee24 = t628;
    *(uint8_t*)0x7fff001fee23 = t629;
    *(uint8_t*)0x7fff001fee22 = t630;
    *(uint8_t*)0x7fff001fee21 = t631;
    *(uint64_t*)0x7fff001fee20 = v3360;

    // 0x180de6aa4: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3373;

    // 0x180de6ab3: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t632;
    *(uint8_t*)0x7fff001fed4e = t633;
    *(uint8_t*)0x7fff001fed4d = t634;
    *(uint8_t*)0x7fff001fed4c = t635;
    *(uint8_t*)0x7fff001fed4b = t636;
    *(uint8_t*)0x7fff001fed4a = t637;
    *(uint8_t*)0x7fff001fed49 = t638;
    *(uint64_t*)0x7fff001fed48 = v3386;

    // 0x180de6ac2: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t639;
    *(uint8_t*)0x7fff001fed3e = t640;
    *(uint8_t*)0x7fff001fed3d = t641;
    *(uint8_t*)0x7fff001fed3c = t642;
    *(uint8_t*)0x7fff001fed3b = t643;
    *(uint8_t*)0x7fff001fed3a = t644;
    *(uint8_t*)0x7fff001fed39 = t645;
    *(uint64_t*)0x7fff001fed38 = v3399;

    // 0x180de6ad1: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x180de6ae7: mov qword ptr [r8 + rax], rsi
    *(uint8_t*)0x7fff001fed27 = t646;
    *(uint8_t*)0x7fff001fed26 = t647;
    *(uint8_t*)0x7fff001fed25 = t648;
    *(uint8_t*)0x7fff001fed24 = t649;
    *(uint8_t*)0x7fff001fed23 = t650;
    *(uint8_t*)0x7fff001fed22 = t651;
    *(uint8_t*)0x7fff001fed21 = t652;
    *(uint64_t*)0x7fff001fed20 = v3356;

    // 0x180de6b23: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fed27 = t653;
    *(uint8_t*)0x7fff001fed26 = t654;
    *(uint8_t*)0x7fff001fed25 = t655;
    *(uint8_t*)0x7fff001fed24 = t656;
    *(uint8_t*)0x7fff001fed23 = t657;
    *(uint8_t*)0x7fff001fed22 = t658;
    *(uint8_t*)0x7fff001fed21 = t659;
    *(uint64_t*)0x7fff001fed20 = v3358;

    // 0x180de6b5b: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fed27 = t639;
    *(uint8_t*)0x7fff001fed26 = t640;
    *(uint8_t*)0x7fff001fed25 = t641;
    *(uint8_t*)0x7fff001fed24 = t642;
    *(uint8_t*)0x7fff001fed23 = t643;
    *(uint8_t*)0x7fff001fed22 = t644;
    *(uint8_t*)0x7fff001fed21 = t645;
    *(uint64_t*)0x7fff001fed20 = v3399;

    // 0x180de6b93: mov qword ptr [rsi + rax], r11
    *(uint64_t*)0x7fff001fed20 = v3373;

    // 0x180de6bcb: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001fed27 = t632;
    *(uint8_t*)0x7fff001fed26 = t633;
    *(uint8_t*)0x7fff001fed25 = t634;
    *(uint8_t*)0x7fff001fed24 = t635;
    *(uint8_t*)0x7fff001fed23 = t636;
    *(uint8_t*)0x7fff001fed22 = t637;
    *(uint8_t*)0x7fff001fed21 = t638;
    *(uint64_t*)0x7fff001fed20 = v3386;

    // 0x180de6c03: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fed27 = t597;
    *(uint8_t*)0x7fff001fed26 = t598;
    *(uint8_t*)0x7fff001fed25 = t599;
    *(uint8_t*)0x7fff001fed24 = t600;
    *(uint8_t*)0x7fff001fed23 = t601;
    *(uint8_t*)0x7fff001fed22 = t602;
    *(uint8_t*)0x7fff001fed21 = t603;
    *(uint64_t*)0x7fff001fed20 = v3304;

    // 0x180de6c3b: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fed27 = t660;
    *(uint8_t*)0x7fff001fed26 = t661;
    *(uint8_t*)0x7fff001fed25 = t662;
    *(uint8_t*)0x7fff001fed24 = t663;
    *(uint8_t*)0x7fff001fed23 = t664;
    *(uint8_t*)0x7fff001fed22 = t665;
    *(uint8_t*)0x7fff001fed21 = t666;
    *(uint64_t*)0x7fff001fed20 = v3425;

    // 0x180de6c4c: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2853;

    // 0x180de6c63: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x180de6c7f: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed27 = t667;
    *(uint8_t*)0x7fff001fed26 = t668;
    *(uint8_t*)0x7fff001fed25 = t669;
    *(uint8_t*)0x7fff001fed24 = t670;
    *(uint8_t*)0x7fff001fed23 = t671;
    *(uint8_t*)0x7fff001fed22 = t672;
    *(uint8_t*)0x7fff001fed21 = t673;
    *(uint64_t*)0x7fff001fed20 = v3887;

    // 0x180de6cef: movups xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x180de6d4f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4050;

    // 0x180de6d7e: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4110;

    // 0x180de6dfb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7fa6f952dd289c02;

    // 0x180de6e08: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4345;

    // 0x180de6e13: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4241;

    // 0x180de6e28: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x226eb93513776d8;

    // 0x180de6e49: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v4399;

    // 0x180de6e50: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4457;

    // 0x180de6e75: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf71b9b0eb33be116;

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
    *(uint64_t*)0x7fff001fed20 = v5250;

    // 0x180de710c: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed20 = 0xa0ee0602;

    // 0x180de717e: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5518;

    // 0x180de71ad: mov ecx, esi
    *(bytes<0>*)<sym> = t674;

    // 0x180de71ce: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t675;
    *(uint8_t*)0x7fff001fedb6 = t676;
    *(uint8_t*)0x7fff001fedb5 = t677;
    *(uint8_t*)0x7fff001fedb4 = t678;
    *(uint8_t*)0x7fff001fedb3 = t679;
    *(uint8_t*)0x7fff001fedb2 = t680;
    *(uint8_t*)0x7fff001fedb1 = t681;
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
    *(uint8_t*)0x7fff001fee1f = t682;
    *(uint8_t*)0x7fff001fee1e = t683;
    *(uint8_t*)0x7fff001fee1d = t684;
    *(uint8_t*)0x7fff001fee1c = t685;
    *(uint8_t*)0x7fff001fee1b = t686;
    *(uint8_t*)0x7fff001fee1a = t687;
    *(uint8_t*)0x7fff001fee19 = t688;
    *(uint64_t*)0x7fff001fee18 = v6120;

    // 0x180de73c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9d1fcee47a9af0c2;

    // 0x180de73db: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v6233;

    // 0x180de7411: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v6306;

    // 0x180de74fe: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6600;

    // 0x180de754d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2c8fc25a1025aee9;

    // 0x180de75e4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t689;
    *(uint8_t*)0x7fff001fedee = t690;
    *(uint8_t*)0x7fff001feded = t691;
    *(uint8_t*)0x7fff001fedec = t692;
    *(uint8_t*)0x7fff001fedeb = t693;
    *(uint8_t*)0x7fff001fedea = t694;
    *(uint8_t*)0x7fff001fede9 = t695;
    *(uint64_t*)0x7fff001fede8 = v6885;

    // 0x180de7626: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6883;

    // 0x180de7634: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t696;
    *(uint8_t*)0x7fff001fee1e = t697;
    *(uint8_t*)0x7fff001fee1d = t698;
    *(uint8_t*)0x7fff001fee1c = t699;
    *(uint8_t*)0x7fff001fee1b = t700;
    *(uint8_t*)0x7fff001fee1a = t701;
    *(uint8_t*)0x7fff001fee19 = t702;
    *(uint64_t*)0x7fff001fee18 = v6996;

    // 0x180de7656: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7043;

    // 0x180de765d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7061;

    // 0x180de7668: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t703;
    *(uint8_t*)0x7fff001fed9e = t704;
    *(uint8_t*)0x7fff001fed9d = t705;
    *(uint8_t*)0x7fff001fed9c = t706;
    *(uint8_t*)0x7fff001fed9b = t707;
    *(uint8_t*)0x7fff001fed9a = t708;
    *(uint8_t*)0x7fff001fed99 = t709;
    *(uint64_t*)0x7fff001fed98 = v7083;

    // 0x180de7675: mov esi, r14d
    *(bytes<0>*)<sym> = t710;

    // 0x180de7678: and esi, r12d
    *(bytes<0>*)<sym> = t711;

    // 0x180de767b: mov ecx, r14d
    *(bytes<0>*)<sym> = t710;

    // 0x180de767e: and ecx, 0x772cde5
    *(bytes<0>*)<sym> = t712;

    // 0x180de7684: add ecx, ecx
    *(bytes<0>*)<sym> = t713;

    // 0x180de7686: lea eax, [r14 + 0xf72cde5]
    *(bytes<0>*)<sym> = t714;

    // 0x180de768d: and eax, r12d
    *(bytes<0>*)<sym> = t715;

    // 0x180de7690: neg ecx
    *(bytes<0>*)<sym> = t716;

    // 0x180de7692: lea edi, [r14 + rcx]
    *(bytes<0>*)<sym> = t717;

    // 0x180de7696: add edi, 0xf72cde5
    *(bytes<0>*)<sym> = t718;

    // 0x180de769c: and edi, r12d
    *(bytes<0>*)<sym> = t719;

    // 0x180de76a6: mov r11d, r10d
    *(bytes<0>*)<sym> = t720;

    // 0x180de76a9: and r11d, r12d
    *(bytes<0>*)<sym> = t721;

    // 0x180de76b3: and ecx, 0x430af87
    *(bytes<0>*)<sym> = t722;

    // 0x180de76bb: cmp edi, eax
    *(bytes<0>*)<sym> = t723;

    // 0x180de76c0: cmp eax, esi
    *(bytes<0>*)<sym> = t724;

    // 0x180de76c2: adc r10d, 0x21857c3
    *(bytes<0>*)<sym> = t725;

    // 0x180de76cc: sub eax, ecx
    *(bytes<0>*)<sym> = t726;

    // 0x180de76ce: sub eax, edx
    *(bytes<0>*)<sym> = t727;

    // 0x180de76d9: and ebx, r12d
    *(bytes<0>*)<sym> = t728;

    // 0x180de76ee: and r10d, r12d
    *(bytes<0>*)<sym> = t729;

    // 0x180de76f1: cmp ebx, r10d
    *(bytes<0>*)<sym> = t730;

    // 0x180de76f7: add ecx, edx
    *(bytes<0>*)<sym> = t731;

    // 0x180de76f9: neg ecx
    *(bytes<0>*)<sym> = t732;

    // 0x180de76fb: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t733;

    // 0x180de770b: cmp r10d, r11d
    *(bytes<0>*)<sym> = t734;

    // 0x180de7714: movzx eax, al
    *(bytes<0>*)<sym> = t735;
    *(bytes<0>*)<sym> = t736;

    // 0x180de77f4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t737;
    *(uint8_t*)0x7fff001fed96 = t738;
    *(uint8_t*)0x7fff001fed95 = t739;
    *(uint8_t*)0x7fff001fed94 = t740;
    *(uint8_t*)0x7fff001fed93 = t741;
    *(uint8_t*)0x7fff001fed92 = t742;
    *(uint8_t*)0x7fff001fed91 = t743;
    *(uint64_t*)0x7fff001fed90 = v7639;

    // 0x180de7821: mov edi, r9d
    *(bytes<0>*)<sym> = t744;

    // 0x180de7827: shl edi, 0x17
    *(bytes<0>*)<sym> = t745;

    // 0x180de782c: lea r9d, [rdi + rsi]
    *(bytes<0>*)<sym> = t746;

    // 0x180de7830: and edi, esi
    *(bytes<0>*)<sym> = t747;

    // 0x180de7835: sub r9d, edi
    *(bytes<0>*)<sym> = t748;

    // 0x180de7838: and ebx, r12d
    *(bytes<0>*)<sym> = t749;

    // 0x180de783b: and r12d, r9d
    *(bytes<0>*)<sym> = t750;

    // 0x180de7842: mov esi, eax
    *(bytes<0>*)<sym> = t751;

    // 0x180de7844: and esi, 0xfffffff
    *(bytes<0>*)<sym> = t752;

    // 0x180de784d: and ecx, 0xf800000
    *(bytes<0>*)<sym> = t753;

    // 0x180de7857: shr r14d, 5
    *(bytes<0>*)<sym> = t754;

    // 0x180de7861: cmp ebx, ecx
    *(bytes<0>*)<sym> = t755;

    // 0x180de7866: cmp ebx, r12d
    *(bytes<0>*)<sym> = t756;

    // 0x180de7874: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t757;
    *(uint8_t*)0x7fff001fee46 = t758;
    *(uint8_t*)0x7fff001fee45 = t759;
    *(uint8_t*)0x7fff001fee44 = t760;
    *(uint8_t*)0x7fff001fee43 = t761;
    *(uint8_t*)0x7fff001fee42 = t762;
    *(uint8_t*)0x7fff001fee41 = t763;
    *(uint64_t*)0x7fff001fee40 = v7825;

    // 0x180de787f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t764;
    *(uint8_t*)0x7fff001fee4e = t765;
    *(uint8_t*)0x7fff001fee4d = t766;
    *(uint8_t*)0x7fff001fee4c = t767;
    *(uint8_t*)0x7fff001fee4b = t768;
    *(uint8_t*)0x7fff001fee4a = t769;
    *(uint8_t*)0x7fff001fee49 = t770;
    *(uint64_t*)0x7fff001fee48 = v7838;

    // 0x180de7888: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t771;
    *(uint8_t*)0x7fff001fee7e = t772;
    *(uint8_t*)0x7fff001fee7d = t773;
    *(uint8_t*)0x7fff001fee7c = t774;
    *(uint8_t*)0x7fff001fee7b = t775;
    *(uint8_t*)0x7fff001fee7a = t776;
    *(uint8_t*)0x7fff001fee79 = t777;
    *(uint64_t*)0x7fff001fee78 = v7851;

    // 0x180de788d: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t778;
    *(uint8_t*)0x7fff001feebe = t779;
    *(uint8_t*)0x7fff001feebd = t780;
    *(uint8_t*)0x7fff001feebc = t781;
    *(uint8_t*)0x7fff001feebb = t782;
    *(uint8_t*)0x7fff001feeba = t783;
    *(uint8_t*)0x7fff001feeb9 = t784;
    *(uint64_t*)0x7fff001feeb8 = v7510;

    // 0x180de7892: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t785;
    *(uint8_t*)0x7fff001feec6 = t786;
    *(uint8_t*)0x7fff001feec5 = t787;
    *(uint8_t*)0x7fff001feec4 = t788;
    *(uint8_t*)0x7fff001feec3 = t789;
    *(uint8_t*)0x7fff001feec2 = t790;
    *(uint8_t*)0x7fff001feec1 = t791;
    *(uint64_t*)0x7fff001feec0 = v7564;

    // 0x180de789a: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t792;
    *(uint8_t*)0x7fff001fef0e = t793;
    *(uint8_t*)0x7fff001fef0d = t794;
    *(uint8_t*)0x7fff001fef0c = t795;
    *(uint8_t*)0x7fff001fef0b = t796;
    *(uint8_t*)0x7fff001fef0a = t797;
    *(uint8_t*)0x7fff001fef09 = t798;
    *(uint64_t*)0x7fff001fef08 = v7617;

    // 0x180de78a9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t799;
    *(uint8_t*)0x7fff001fef3e = t800;
    *(uint8_t*)0x7fff001fef3d = t801;
    *(uint8_t*)0x7fff001fef3c = t802;
    *(uint8_t*)0x7fff001fef3b = t803;
    *(uint8_t*)0x7fff001fef3a = t804;
    *(uint8_t*)0x7fff001fef39 = t805;
    *(uint64_t*)0x7fff001fef38 = v7897;

    // 0x180de78b4: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t806;
    *(uint8_t*)0x7fff001fef66 = t807;
    *(uint8_t*)0x7fff001fef65 = t808;
    *(uint8_t*)0x7fff001fef64 = t809;
    *(uint8_t*)0x7fff001fef63 = t810;
    *(uint8_t*)0x7fff001fef62 = t811;
    *(uint8_t*)0x7fff001fef61 = t812;
    *(uint64_t*)0x7fff001fef60 = v7670;

    // 0x180de78c9: movzx eax, r14b
    *(bytes<0>*)<sym> = t813;
    *(bytes<0>*)<sym> = t814;

    // 0x180de7905: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t815;
    *(uint8_t*)0x7fff001fef7e = t816;
    *(uint8_t*)0x7fff001fef7d = t817;
    *(uint8_t*)0x7fff001fef7c = t818;
    *(uint8_t*)0x7fff001fef7b = t819;
    *(uint8_t*)0x7fff001fef7a = t820;
    *(uint8_t*)0x7fff001fef79 = t821;
    *(uint64_t*)0x7fff001fef78 = v8006;

    // 0x180de796e: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8123;

    // 0x180de79ff: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t822;
    *(uint8_t*)0x7fff001fefde = t823;
    *(uint8_t*)0x7fff001fefdd = t824;
    *(uint8_t*)0x7fff001fefdc = t825;
    *(uint8_t*)0x7fff001fefdb = t826;
    *(uint8_t*)0x7fff001fefda = t827;
    *(uint8_t*)0x7fff001fefd9 = t828;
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
    *(uint8_t*)0x7fff001fee37 = t829;
    *(uint8_t*)0x7fff001fee36 = t830;
    *(uint8_t*)0x7fff001fee35 = t831;
    *(uint8_t*)0x7fff001fee34 = t832;
    *(uint8_t*)0x7fff001fee33 = t833;
    *(uint8_t*)0x7fff001fee32 = t834;
    *(uint8_t*)0x7fff001fee31 = t835;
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
    *(uint8_t*)0x7fff001fed6f = t836;
    *(uint8_t*)0x7fff001fed6e = t837;
    *(uint8_t*)0x7fff001fed6d = t838;
    *(uint8_t*)0x7fff001fed6c = t839;
    *(uint8_t*)0x7fff001fed6b = t840;
    *(uint8_t*)0x7fff001fed6a = t841;
    *(uint8_t*)0x7fff001fed69 = t842;
    *(uint64_t*)0x7fff001fed68 = v8797;

    // 0x180c21a22: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8823;

    // 0x180c21a5b: mov ecx, edx
    *(bytes<0>*)<sym> = t843;

    // 0x180c21a91: mov ecx, edx
    *(bytes<0>*)<sym> = t844;

    // 0x180c21aad: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t845;
    *(uint8_t*)0x7fff001fee0e = t846;
    *(uint8_t*)0x7fff001fee0d = t847;
    *(uint8_t*)0x7fff001fee0c = t848;
    *(uint8_t*)0x7fff001fee0b = t849;
    *(uint8_t*)0x7fff001fee0a = t850;
    *(uint8_t*)0x7fff001fee09 = t851;
    *(uint64_t*)0x7fff001fee08 = v8971;

    // 0x180c21abe: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t852;
    *(uint8_t*)0x7fff001fed5e = t853;
    *(uint8_t*)0x7fff001fed5d = t854;
    *(uint8_t*)0x7fff001fed5c = t855;
    *(uint8_t*)0x7fff001fed5b = t856;
    *(uint8_t*)0x7fff001fed5a = t857;
    *(uint8_t*)0x7fff001fed59 = t858;
    *(uint64_t*)0x7fff001fed58 = v8908;

    // 0x180c21ad9: mov dword ptr [rbp - 0x48], r14d
    *(uint32_t*)0x7fff001fede8 = 0x8799f134;

    // 0x180c21ae0: mov ecx, edx
    *(bytes<0>*)<sym> = t859;

    // 0x180c21aef: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t860;
    *(uint8_t*)0x7fff001fed96 = t861;
    *(uint8_t*)0x7fff001fed95 = t862;
    *(uint8_t*)0x7fff001fed94 = t863;
    *(uint8_t*)0x7fff001fed93 = t864;
    *(uint8_t*)0x7fff001fed92 = t865;
    *(uint8_t*)0x7fff001fed91 = t866;
    *(uint64_t*)0x7fff001fed90 = v8902;

    // 0x180c21b03: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t867;
    *(uint8_t*)0x7fff001fee26 = t868;
    *(uint8_t*)0x7fff001fee25 = t869;
    *(uint8_t*)0x7fff001fee24 = t870;
    *(uint8_t*)0x7fff001fee23 = t871;
    *(uint8_t*)0x7fff001fee22 = t872;
    *(uint8_t*)0x7fff001fee21 = t873;
    *(uint64_t*)0x7fff001fee20 = v9083;

    // 0x180c21b2b: mov ecx, edx
    *(bytes<0>*)<sym> = t874;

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
    *(bytes<0>*)<sym> = t875;

    // 0x180c21bb1: mov ecx, r9d
    *(bytes<0>*)<sym> = t876;

    // 0x180c21bf6: mov ecx, esi
    *(bytes<0>*)<sym> = t877;

    // 0x180c21c15: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t878;
    *(uint8_t*)0x7fff001fed0e = t879;
    *(uint8_t*)0x7fff001fed0d = t880;
    *(uint8_t*)0x7fff001fed0c = t881;
    *(uint8_t*)0x7fff001fed0b = t882;
    *(uint8_t*)0x7fff001fed0a = t883;
    *(uint8_t*)0x7fff001fed09 = t884;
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
    *(uint8_t*)0x7fff001fed17 = t885;
    *(uint8_t*)0x7fff001fed16 = t886;
    *(uint8_t*)0x7fff001fed15 = t887;
    *(uint8_t*)0x7fff001fed14 = t888;
    *(uint8_t*)0x7fff001fed13 = t889;
    *(uint8_t*)0x7fff001fed12 = t890;
    *(uint8_t*)0x7fff001fed11 = t891;
    *(uint64_t*)0x7fff001fed10 = v9357;

    // 0x180c21c7e: mov ecx, esi
    *(bytes<0>*)<sym> = t892;

    // 0x180c21c9a: cmp r13, rcx
    *(bytes<0>*)<sym> = t893;

    // 0x180c21ca5: movzx ecx, r15b
    *(bytes<0>*)<sym> = t894;
    *(bytes<0>*)<sym> = t895;

    // 0x180c21ca9: and edx, ecx
    *(bytes<0>*)<sym> = t896;

    // 0x180c21cab: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t897;
    *(uint8_t*)0x7fff001fed36 = t898;
    *(uint8_t*)0x7fff001fed35 = t899;
    *(uint8_t*)0x7fff001fed34 = t900;
    *(uint8_t*)0x7fff001fed33 = t901;
    *(uint8_t*)0x7fff001fed32 = t902;
    *(uint8_t*)0x7fff001fed31 = t903;
    *(uint64_t*)0x7fff001fed30 = v9614;

    // 0x180c21cba: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t904;
    *(uint8_t*)0x7fff001fee26 = t905;
    *(uint8_t*)0x7fff001fee25 = t906;
    *(uint8_t*)0x7fff001fee24 = t907;
    *(uint8_t*)0x7fff001fee23 = t908;
    *(uint8_t*)0x7fff001fee22 = t909;
    *(uint8_t*)0x7fff001fee21 = t910;
    *(uint64_t*)0x7fff001fee20 = v9634;

    // 0x180c21cda: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t911;
    *(uint8_t*)0x7fff001fee0e = t912;
    *(uint8_t*)0x7fff001fee0d = t913;
    *(uint8_t*)0x7fff001fee0c = t914;
    *(uint8_t*)0x7fff001fee0b = t915;
    *(uint8_t*)0x7fff001fee0a = t916;
    *(uint8_t*)0x7fff001fee09 = t917;
    *(uint64_t*)0x7fff001fee08 = v9658;

    // 0x180c21ce5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t918;
    *(uint8_t*)0x7fff001fedb6 = t919;
    *(uint8_t*)0x7fff001fedb5 = t920;
    *(uint8_t*)0x7fff001fedb4 = t921;
    *(uint8_t*)0x7fff001fedb3 = t922;
    *(uint8_t*)0x7fff001fedb2 = t923;
    *(uint8_t*)0x7fff001fedb1 = t924;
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
    *(uint8_t*)0x7fff001fed57 = t925;
    *(uint8_t*)0x7fff001fed56 = t926;
    *(uint8_t*)0x7fff001fed55 = t927;
    *(uint8_t*)0x7fff001fed54 = t928;
    *(uint8_t*)0x7fff001fed53 = t929;
    *(uint8_t*)0x7fff001fed52 = t930;
    *(uint8_t*)0x7fff001fed51 = t931;
    *(uint64_t*)0x7fff001fed50 = v9722;

    // 0x180c21d15: movzx edx, al
    *(bytes<0>*)<sym> = t932;
    *(bytes<0>*)<sym> = t933;

    // 0x180c21d1b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t934;
    *(uint8_t*)0x7fff001fed7e = t935;
    *(uint8_t*)0x7fff001fed7d = t936;
    *(uint8_t*)0x7fff001fed7c = t937;
    *(uint8_t*)0x7fff001fed7b = t938;
    *(uint8_t*)0x7fff001fed7a = t939;
    *(uint8_t*)0x7fff001fed79 = t940;
    *(uint64_t*)0x7fff001fed78 = v9767;

    // 0x180c21d45: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t941;
    *(uint8_t*)0x7fff001fecfe = t942;
    *(uint8_t*)0x7fff001fecfd = t943;
    *(uint8_t*)0x7fff001fecfc = t944;
    *(uint8_t*)0x7fff001fecfb = t945;
    *(uint8_t*)0x7fff001fecfa = t946;
    *(uint8_t*)0x7fff001fecf9 = t947;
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
    *(uint8_t*)0x7fff001fed2f = t948;
    *(uint8_t*)0x7fff001fed2e = t949;
    *(uint8_t*)0x7fff001fed2d = t950;
    *(uint8_t*)0x7fff001fed2c = t951;
    *(uint8_t*)0x7fff001fed2b = t952;
    *(uint8_t*)0x7fff001fed2a = t953;
    *(uint8_t*)0x7fff001fed29 = t954;
    *(uint64_t*)0x7fff001fed28 = v9841;

    // 0x180c21d74: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t955;
    *(uint8_t*)0x7fff001fed06 = t956;
    *(uint8_t*)0x7fff001fed05 = t957;
    *(uint8_t*)0x7fff001fed04 = t958;
    *(uint8_t*)0x7fff001fed03 = t959;
    *(uint8_t*)0x7fff001fed02 = t960;
    *(uint8_t*)0x7fff001fed01 = t961;
    *(uint64_t*)0x7fff001fed00 = v9854;

    // 0x180c21d82: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t962;
    *(uint8_t*)0x7fff001feda6 = t963;
    *(uint8_t*)0x7fff001feda5 = t964;
    *(uint8_t*)0x7fff001feda4 = t965;
    *(uint8_t*)0x7fff001feda3 = t966;
    *(uint8_t*)0x7fff001feda2 = t967;
    *(uint8_t*)0x7fff001feda1 = t968;
    *(uint64_t*)0x7fff001feda0 = v9867;

    // 0x180c21d90: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t969;
    *(uint8_t*)0x7fff001fedbe = t970;
    *(uint8_t*)0x7fff001fedbd = t971;
    *(uint8_t*)0x7fff001fedbc = t972;
    *(uint8_t*)0x7fff001fedbb = t973;
    *(uint8_t*)0x7fff001fedba = t974;
    *(uint8_t*)0x7fff001fedb9 = t975;
    *(uint64_t*)0x7fff001fedb8 = v9880;

    // 0x180c21d9b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t976;
    *(uint8_t*)0x7fff001fed86 = t977;
    *(uint8_t*)0x7fff001fed85 = t978;
    *(uint8_t*)0x7fff001fed84 = t979;
    *(uint8_t*)0x7fff001fed83 = t980;
    *(uint8_t*)0x7fff001fed82 = t981;
    *(uint8_t*)0x7fff001fed81 = t982;
    *(uint64_t*)0x7fff001fed80 = v9893;

    // 0x180c21da9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t983;
    *(uint8_t*)0x7fff001fed9e = t984;
    *(uint8_t*)0x7fff001fed9d = t985;
    *(uint8_t*)0x7fff001fed9c = t986;
    *(uint8_t*)0x7fff001fed9b = t987;
    *(uint8_t*)0x7fff001fed9a = t988;
    *(uint8_t*)0x7fff001fed99 = t989;
    *(uint64_t*)0x7fff001fed98 = v9906;

    // 0x180c21db7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t990;
    *(uint8_t*)0x7fff001fed66 = t991;
    *(uint8_t*)0x7fff001fed65 = t992;
    *(uint8_t*)0x7fff001fed64 = t993;
    *(uint8_t*)0x7fff001fed63 = t994;
    *(uint8_t*)0x7fff001fed62 = t995;
    *(uint8_t*)0x7fff001fed61 = t996;
    *(uint64_t*)0x7fff001fed60 = v9919;

    // 0x180c21dc5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t997;
    *(uint8_t*)0x7fff001fee06 = t998;
    *(uint8_t*)0x7fff001fee05 = t999;
    *(uint8_t*)0x7fff001fee04 = t1000;
    *(uint8_t*)0x7fff001fee03 = t1001;
    *(uint8_t*)0x7fff001fee02 = t1002;
    *(uint8_t*)0x7fff001fee01 = t1003;
    *(uint64_t*)0x7fff001fee00 = v9932;

    // 0x180c21dd0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9945;

    // 0x180c21ddb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1004;
    *(uint8_t*)0x7fff001fed8e = t1005;
    *(uint8_t*)0x7fff001fed8d = t1006;
    *(uint8_t*)0x7fff001fed8c = t1007;
    *(uint8_t*)0x7fff001fed8b = t1008;
    *(uint8_t*)0x7fff001fed8a = t1009;
    *(uint8_t*)0x7fff001fed89 = t1010;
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
    *(bytes<0>*)<sym> = t1011;

    // 0x180c21f97: mov ecx, esi
    *(bytes<0>*)<sym> = t1012;

    // 0x180c21fd6: mov ecx, esi
    *(bytes<0>*)<sym> = t1013;

    // 0x180c21fff: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t1014;
    *(uint8_t*)0x7fff001fed4e = t1015;
    *(uint8_t*)0x7fff001fed4d = t1016;
    *(uint8_t*)0x7fff001fed4c = t1017;
    *(uint8_t*)0x7fff001fed4b = t1018;
    *(uint8_t*)0x7fff001fed4a = t1019;
    *(uint8_t*)0x7fff001fed49 = t1020;
    *(uint64_t*)0x7fff001fed48 = v10417;

    // 0x180c2201c: mov ecx, esi
    *(bytes<0>*)<sym> = t1021;

    // 0x180c22065: mov ecx, esi
    *(bytes<0>*)<sym> = t1022;

    // 0x180c22081: cmp r13, rax
    *(bytes<0>*)<sym> = t1023;

    // 0x180c22088: and r9d, r14d
    *(bytes<0>*)<sym> = t1024;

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
    *(bytes<0>*)<sym> = t1025;

    // 0x180c22277: movzx eax, al
    *(bytes<0>*)<sym> = t1026;
    *(bytes<0>*)<sym> = t1027;

    // 0x180c2227e: and r15d, eax
    *(bytes<0>*)<sym> = t1028;

    // 0x180c222cd: mov ecx, eax
    *(bytes<0>*)<sym> = t1029;

    // 0x180c222e0: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t1030;
    *(uint8_t*)0x7fff001fedee = t1031;
    *(uint8_t*)0x7fff001feded = t1032;
    *(uint8_t*)0x7fff001fedec = t1033;
    *(uint8_t*)0x7fff001fedeb = t1034;
    *(uint8_t*)0x7fff001fedea = t1035;
    *(uint8_t*)0x7fff001fede9 = t1036;
    *(uint64_t*)0x7fff001fede8 = v11497;

    // 0x180c22342: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1037;
    *(uint8_t*)0x7fff001fedc6 = t1038;
    *(uint8_t*)0x7fff001fedc5 = t1039;
    *(uint8_t*)0x7fff001fedc4 = t1040;
    *(uint8_t*)0x7fff001fedc3 = t1041;
    *(uint8_t*)0x7fff001fedc2 = t1042;
    *(uint8_t*)0x7fff001fedc1 = t1043;
    *(uint64_t*)0x7fff001fedc0 = v11617;

    // 0x180c2236f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1044;
    *(uint8_t*)0x7fff001fedfe = t1045;
    *(uint8_t*)0x7fff001fedfd = t1046;
    *(uint8_t*)0x7fff001fedfc = t1047;
    *(uint8_t*)0x7fff001fedfb = t1048;
    *(uint8_t*)0x7fff001fedfa = t1049;
    *(uint8_t*)0x7fff001fedf9 = t1050;
    *(uint64_t*)0x7fff001fedf8 = v11662;

    // 0x180c22392: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1051;
    *(uint8_t*)0x7fff001fee0e = t1052;
    *(uint8_t*)0x7fff001fee0d = t1053;
    *(uint8_t*)0x7fff001fee0c = t1054;
    *(uint8_t*)0x7fff001fee0b = t1055;
    *(uint8_t*)0x7fff001fee0a = t1056;
    *(uint8_t*)0x7fff001fee09 = t1057;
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
    *(uint8_t*)0x7fff001fedaf = t1058;
    *(uint8_t*)0x7fff001fedae = t1059;
    *(uint8_t*)0x7fff001fedad = t1060;
    *(uint8_t*)0x7fff001fedac = t1061;
    *(uint8_t*)0x7fff001fedab = t1062;
    *(uint8_t*)0x7fff001fedaa = t1063;
    *(uint8_t*)0x7fff001feda9 = t1064;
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
    *(bytes<0>*)<sym> = t1065;

    // 0x180c22471: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t1066;
    *(uint8_t*)0x7fff001feda6 = t1067;
    *(uint8_t*)0x7fff001feda5 = t1068;
    *(uint8_t*)0x7fff001feda4 = t1069;
    *(uint8_t*)0x7fff001feda3 = t1070;
    *(uint8_t*)0x7fff001feda2 = t1071;
    *(uint8_t*)0x7fff001feda1 = t1072;
    *(uint64_t*)0x7fff001feda0 = v12036;

    // 0x180c2249f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1073;
    *(uint8_t*)0x7fff001fedde = t1074;
    *(uint8_t*)0x7fff001feddd = t1075;
    *(uint8_t*)0x7fff001feddc = t1076;
    *(uint8_t*)0x7fff001feddb = t1077;
    *(uint8_t*)0x7fff001fedda = t1078;
    *(uint8_t*)0x7fff001fedd9 = t1079;
    *(uint64_t*)0x7fff001fedd8 = v12010;

    // 0x180c224aa: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t1080;
    *(uint8_t*)0x7fff001fed8e = t1081;
    *(uint8_t*)0x7fff001fed8d = t1082;
    *(uint8_t*)0x7fff001fed8c = t1083;
    *(uint8_t*)0x7fff001fed8b = t1084;
    *(uint8_t*)0x7fff001fed8a = t1085;
    *(uint8_t*)0x7fff001fed89 = t1086;
    *(uint64_t*)0x7fff001fed88 = v12118;

    // 0x180c224c5: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t1087;

    // 0x180c224c8: add ecx, 0xedbe6bf1
    *(bytes<0>*)<sym> = t1088;

    // 0x180c224e5: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t1089;
    *(uint8_t*)0x7fff001fee16 = t1090;
    *(uint8_t*)0x7fff001fee15 = t1091;
    *(uint8_t*)0x7fff001fee14 = t1092;
    *(uint8_t*)0x7fff001fee13 = t1093;
    *(uint8_t*)0x7fff001fee12 = t1094;
    *(uint8_t*)0x7fff001fee11 = t1095;
    *(uint64_t*)0x7fff001fee10 = v12190;

    // 0x180c22505: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t1096;
    *(uint8_t*)0x7fff001fed86 = t1097;
    *(uint8_t*)0x7fff001fed85 = t1098;
    *(uint8_t*)0x7fff001fed84 = t1099;
    *(uint8_t*)0x7fff001fed83 = t1100;
    *(uint8_t*)0x7fff001fed82 = t1101;
    *(uint8_t*)0x7fff001fed81 = t1102;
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
    *(uint8_t*)0x7fff001fede7 = t1103;
    *(uint8_t*)0x7fff001fede6 = t1104;
    *(uint8_t*)0x7fff001fede5 = t1105;
    *(uint8_t*)0x7fff001fede4 = t1106;
    *(uint8_t*)0x7fff001fede3 = t1107;
    *(uint8_t*)0x7fff001fede2 = t1108;
    *(uint8_t*)0x7fff001fede1 = t1109;
    *(uint64_t*)0x7fff001fede0 = v12335;

    // 0x180c22591: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t1110;
    *(uint8_t*)0x7fff001fed6e = t1111;
    *(uint8_t*)0x7fff001fed6d = t1112;
    *(uint8_t*)0x7fff001fed6c = t1113;
    *(uint8_t*)0x7fff001fed6b = t1114;
    *(uint8_t*)0x7fff001fed6a = t1115;
    *(uint8_t*)0x7fff001fed69 = t1116;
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
    *(uint8_t*)0x7fff001fedb7 = t1117;
    *(uint8_t*)0x7fff001fedb6 = t1118;
    *(uint8_t*)0x7fff001fedb5 = t1119;
    *(uint8_t*)0x7fff001fedb4 = t1120;
    *(uint8_t*)0x7fff001fedb3 = t1121;
    *(uint8_t*)0x7fff001fedb2 = t1122;
    *(uint8_t*)0x7fff001fedb1 = t1123;
    *(uint64_t*)0x7fff001fedb0 = v12991;

    // 0x180c22742: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1124;
    *(uint8_t*)0x7fff001fee26 = t1125;
    *(uint8_t*)0x7fff001fee25 = t1126;
    *(uint8_t*)0x7fff001fee24 = t1127;
    *(uint8_t*)0x7fff001fee23 = t1128;
    *(uint8_t*)0x7fff001fee22 = t1129;
    *(uint8_t*)0x7fff001fee21 = t1130;
    *(uint64_t*)0x7fff001fee20 = v13006;

    // 0x180c22757: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t1131;
    *(uint8_t*)0x7fff001fedbe = t1132;
    *(uint8_t*)0x7fff001fedbd = t1133;
    *(uint8_t*)0x7fff001fedbc = t1134;
    *(uint8_t*)0x7fff001fedbb = t1135;
    *(uint8_t*)0x7fff001fedba = t1136;
    *(uint8_t*)0x7fff001fedb9 = t1137;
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
    *(uint8_t*)0x7fff001fecef = t1138;
    *(uint8_t*)0x7fff001fecee = t1139;
    *(uint8_t*)0x7fff001feced = t1140;
    *(uint8_t*)0x7fff001fecec = t1141;
    *(uint8_t*)0x7fff001feceb = t1142;
    *(uint8_t*)0x7fff001fecea = t1143;
    *(uint8_t*)0x7fff001fece9 = t1144;
    *(uint64_t*)0x7fff001fece8 = v13298;

    // 0x180c22813: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0xdac1e8;

    // 0x180c22834: imul eax, edi
    *(bytes<0>*)<sym> = t1145;

    // 0x180c22853: imul ecx, edi
    *(bytes<0>*)<sym> = t1146;

    // 0x180c22856: add ecx, eax
    *(bytes<0>*)<sym> = t1147;

    // 0x180c2285f: lea edx, [rcx - 0x429009]
    *(bytes<0>*)<sym> = t1148;

    // 0x180c22865: and edx, ebx
    *(bytes<0>*)<sym> = t1149;

    // 0x180c22873: cmp edx, 0xbd6ff7
    *(bytes<0>*)<sym> = t1150;

    // 0x180c2287c: add eax, ecx
    *(bytes<0>*)<sym> = t1151;

    // 0x180c22883: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t1152;

    // 0x180c22886: and ebx, edi
    *(bytes<0>*)<sym> = t1153;

    // 0x180c22895: test eax, 0xffffff
    *(bytes<0>*)<sym> = t1154;

    // 0x180c2289e: and edi, ecx
    *(bytes<0>*)<sym> = t1155;

    // 0x180c228a2: cmp ebx, esi
    *(bytes<0>*)<sym> = t1156;

    // 0x180c228af: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t1157;
    *(uint8_t*)0x7fff001fee46 = t1158;
    *(uint8_t*)0x7fff001fee45 = t1159;
    *(uint8_t*)0x7fff001fee44 = t1160;
    *(uint8_t*)0x7fff001fee43 = t1161;
    *(uint8_t*)0x7fff001fee42 = t1162;
    *(uint8_t*)0x7fff001fee41 = t1163;
    *(uint64_t*)0x7fff001fee40 = v13567;

    // 0x180c228b7: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1164;
    *(uint8_t*)0x7fff001fee7e = t1165;
    *(uint8_t*)0x7fff001fee7d = t1166;
    *(uint8_t*)0x7fff001fee7c = t1167;
    *(uint8_t*)0x7fff001fee7b = t1168;
    *(uint8_t*)0x7fff001fee7a = t1169;
    *(uint8_t*)0x7fff001fee79 = t1170;
    *(uint64_t*)0x7fff001fee78 = v13580;

    // 0x180c228c3: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t1171;
    *(uint8_t*)0x7fff001feebe = t1172;
    *(uint8_t*)0x7fff001feebd = t1173;
    *(uint8_t*)0x7fff001feebc = t1174;
    *(uint8_t*)0x7fff001feebb = t1175;
    *(uint8_t*)0x7fff001feeba = t1176;
    *(uint8_t*)0x7fff001feeb9 = t1177;
    *(uint64_t*)0x7fff001feeb8 = v13593;

    // 0x180c228cf: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1178;
    *(uint8_t*)0x7fff001feec6 = t1179;
    *(uint8_t*)0x7fff001feec5 = t1180;
    *(uint8_t*)0x7fff001feec4 = t1181;
    *(uint8_t*)0x7fff001feec3 = t1182;
    *(uint8_t*)0x7fff001feec2 = t1183;
    *(uint8_t*)0x7fff001feec1 = t1184;
    *(uint64_t*)0x7fff001feec0 = v13606;

    // 0x180c228de: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t1185;
    *(uint8_t*)0x7fff001feee6 = t1186;
    *(uint8_t*)0x7fff001feee5 = t1187;
    *(uint8_t*)0x7fff001feee4 = t1188;
    *(uint8_t*)0x7fff001feee3 = t1189;
    *(uint8_t*)0x7fff001feee2 = t1190;
    *(uint8_t*)0x7fff001feee1 = t1191;
    *(uint64_t*)0x7fff001feee0 = v13619;

    // 0x180c228ed: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t1192;
    *(uint8_t*)0x7fff001feefe = t1193;
    *(uint8_t*)0x7fff001feefd = t1194;
    *(uint8_t*)0x7fff001feefc = t1195;
    *(uint8_t*)0x7fff001feefb = t1196;
    *(uint8_t*)0x7fff001feefa = t1197;
    *(uint8_t*)0x7fff001feef9 = t1198;
    *(uint64_t*)0x7fff001feef8 = v13632;

    // 0x180c228f9: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t1199;
    *(uint8_t*)0x7fff001fef0e = t1200;
    *(uint8_t*)0x7fff001fef0d = t1201;
    *(uint8_t*)0x7fff001fef0c = t1202;
    *(uint8_t*)0x7fff001fef0b = t1203;
    *(uint8_t*)0x7fff001fef0a = t1204;
    *(uint8_t*)0x7fff001fef09 = t1205;
    *(uint64_t*)0x7fff001fef08 = v13645;

    // 0x180c22908: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1206;
    *(uint8_t*)0x7fff001fef36 = t1207;
    *(uint8_t*)0x7fff001fef35 = t1208;
    *(uint8_t*)0x7fff001fef34 = t1209;
    *(uint8_t*)0x7fff001fef33 = t1210;
    *(uint8_t*)0x7fff001fef32 = t1211;
    *(uint8_t*)0x7fff001fef31 = t1212;
    *(uint64_t*)0x7fff001fef30 = v13658;

    // 0x180c22917: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1213;
    *(uint8_t*)0x7fff001fef3e = t1214;
    *(uint8_t*)0x7fff001fef3d = t1215;
    *(uint8_t*)0x7fff001fef3c = t1216;
    *(uint8_t*)0x7fff001fef3b = t1217;
    *(uint8_t*)0x7fff001fef3a = t1218;
    *(uint8_t*)0x7fff001fef39 = t1219;
    *(uint64_t*)0x7fff001fef38 = v13671;

    // 0x180c22923: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1220;
    *(uint8_t*)0x7fff001fef66 = t1221;
    *(uint8_t*)0x7fff001fef65 = t1222;
    *(uint8_t*)0x7fff001fef64 = t1223;
    *(uint8_t*)0x7fff001fef63 = t1224;
    *(uint8_t*)0x7fff001fef62 = t1225;
    *(uint8_t*)0x7fff001fef61 = t1226;
    *(uint64_t*)0x7fff001fef60 = v13684;

    // 0x180c2292e: or eax, edi
    *(bytes<0>*)<sym> = t1227;

    // 0x180c22930: add eax, r9d
    *(bytes<0>*)<sym> = t1228;

    // 0x180c22933: add eax, 0x1517
    *(bytes<0>*)<sym> = t1229;

    // 0x180c22979: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t1230;
    *(uint8_t*)0x7fff001fefb6 = t1231;
    *(uint8_t*)0x7fff001fefb5 = t1232;
    *(uint8_t*)0x7fff001fefb4 = t1233;
    *(uint8_t*)0x7fff001fefb3 = t1234;
    *(uint8_t*)0x7fff001fefb2 = t1235;
    *(uint8_t*)0x7fff001fefb1 = t1236;
    *(uint64_t*)0x7fff001fefb0 = v13811;

    // 0x180c22a1e: mov qword ptr [r12 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t1237;
    *(uint8_t*)0x7fff001fefbe = t1238;
    *(uint8_t*)0x7fff001fefbd = t1239;
    *(uint8_t*)0x7fff001fefbc = t1240;
    *(uint8_t*)0x7fff001fefbb = t1241;
    *(uint8_t*)0x7fff001fefba = t1242;
    *(uint8_t*)0x7fff001fefb9 = t1243;
    *(uint64_t*)0x7fff001fefb8 = v13983;

    // 0x180c22a3b: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1244;
    *(uint8_t*)0x7fff001fefde = t1245;
    *(uint8_t*)0x7fff001fefdd = t1246;
    *(uint8_t*)0x7fff001fefdc = t1247;
    *(uint8_t*)0x7fff001fefdb = t1248;
    *(uint8_t*)0x7fff001fefda = t1249;
    *(uint8_t*)0x7fff001fefd9 = t1250;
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
    *(uint8_t*)0x1517096e31bd6ff7 = t1251;
    *(uint8_t*)0x1517096e31bd6ff7 = t1251;

    // 0x1517096e31bd6ff9: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1252;
    *(uint8_t*)0x1517096e31bd6ff7 = t1252;

    // 0x1517096e31bd6ffb: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1253;
    *(uint8_t*)0x1517096e31bd6ff7 = t1253;

    // 0x1517096e31bd6ffd: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1254;
    *(uint8_t*)0x1517096e31bd6ff7 = t1254;

    // 0x1517096e31bd6fff: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1255;
    *(uint8_t*)0x1517096e31bd6ff7 = t1255;

    // 0x1517096e31bd7001: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1256;
    *(uint8_t*)0x1517096e31bd6ff7 = t1256;

    // 0x1517096e31bd7003: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1257;
    *(uint8_t*)0x1517096e31bd6ff7 = t1257;

    // 0x1517096e31bd7005: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1258;
    *(uint8_t*)0x1517096e31bd6ff7 = t1258;

    // 0x1517096e31bd7007: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1259;
    *(uint8_t*)0x1517096e31bd6ff7 = t1259;

    // 0x1517096e31bd7009: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1260;
    *(uint8_t*)0x1517096e31bd6ff7 = t1260;

    // 0x1517096e31bd700b: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1261;
    *(uint8_t*)0x1517096e31bd6ff7 = t1261;

    // 0x1517096e31bd700d: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1262;
    *(uint8_t*)0x1517096e31bd6ff7 = t1262;

    // 0x1517096e31bd700f: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1263;
    *(uint8_t*)0x1517096e31bd6ff7 = t1263;

    // 0x1517096e31bd7011: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1264;
    *(uint8_t*)0x1517096e31bd6ff7 = t1264;

    // 0x1517096e31bd7013: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1265;
    *(uint8_t*)0x1517096e31bd6ff7 = t1265;

    // 0x1517096e31bd7015: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1266;
    *(uint8_t*)0x1517096e31bd6ff7 = t1266;

    // 0x1517096e31bd7017: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1267;
    *(uint8_t*)0x1517096e31bd6ff7 = t1267;

    // 0x1517096e31bd7019: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1268;
    *(uint8_t*)0x1517096e31bd6ff7 = t1268;

    // 0x1517096e31bd701b: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1269;
    *(uint8_t*)0x1517096e31bd6ff7 = t1269;

    // 0x1517096e31bd701d: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1270;
    *(uint8_t*)0x1517096e31bd6ff7 = t1270;

    // 0x1517096e31bd701f: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1271;
    *(uint8_t*)0x1517096e31bd6ff7 = t1271;

    // 0x1517096e31bd7021: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1272;
    *(uint8_t*)0x1517096e31bd6ff7 = t1272;

    // 0x1517096e31bd7023: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1273;
    *(uint8_t*)0x1517096e31bd6ff7 = t1273;

    // 0x1517096e31bd7025: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1274;
    *(uint8_t*)0x1517096e31bd6ff7 = t1274;

    // 0x1517096e31bd7027: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1275;
    *(uint8_t*)0x1517096e31bd6ff7 = t1275;

    // 0x1517096e31bd7029: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1276;
    *(uint8_t*)0x1517096e31bd6ff7 = t1276;

    // 0x1517096e31bd702b: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1277;
    *(uint8_t*)0x1517096e31bd6ff7 = t1277;

    // 0x1517096e31bd702d: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1278;
    *(uint8_t*)0x1517096e31bd6ff7 = t1278;

    // 0x1517096e31bd702f: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1279;
    *(uint8_t*)0x1517096e31bd6ff7 = t1279;

    // 0x1517096e31bd7031: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1280;
    *(uint8_t*)0x1517096e31bd6ff7 = t1280;

    // 0x1517096e31bd7033: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1281;
    *(uint8_t*)0x1517096e31bd6ff7 = t1281;

    // 0x1517096e31bd7035: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1282;
    *(uint8_t*)0x1517096e31bd6ff7 = t1282;

    // 0x1517096e31bd7037: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1283;
    *(uint8_t*)0x1517096e31bd6ff7 = t1283;

    // 0x1517096e31bd7039: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1284;
    *(uint8_t*)0x1517096e31bd6ff7 = t1284;

    // 0x1517096e31bd703b: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1285;
    *(uint8_t*)0x1517096e31bd6ff7 = t1285;

    // 0x1517096e31bd703d: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1286;
    *(uint8_t*)0x1517096e31bd6ff7 = t1286;

    // 0x1517096e31bd703f: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1287;
    *(uint8_t*)0x1517096e31bd6ff7 = t1287;

    // 0x1517096e31bd7041: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1288;
    *(uint8_t*)0x1517096e31bd6ff7 = t1288;

    // 0x1517096e31bd7043: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1289;
    *(uint8_t*)0x1517096e31bd6ff7 = t1289;

    // 0x1517096e31bd7045: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1290;
    *(uint8_t*)0x1517096e31bd6ff7 = t1290;

    // 0x1517096e31bd7047: add byte ptr [rax], al
    *(uint8_t*)0x1517096e31bd6ff7 = t1291;
    *(uint8_t*)0x1517096e31bd6ff7 = t1291;
```
