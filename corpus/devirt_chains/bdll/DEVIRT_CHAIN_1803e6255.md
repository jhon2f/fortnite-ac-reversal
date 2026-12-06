# Devirtualized pseudocode — chain bdll_1803e6255

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e6255` |
| seed | `0x88717d36ba3dec1e` |
| insns_emulated | `4000` |
| expected_insns | `2208` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8292ba29dc4fec43` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2071 |
| raw mem_writes | 5463 |
| stmts after lifting | 7534 |
| constant-only writes before fold | 5483 |
| constant-only writes after fold  | 5483 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 4914 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8292ba29dc4fec45
```

## CSE common sub-expressions

```
    t1 = (v2920 ^ v2918)
    t2 = (v2922 * v2918)
    t3 = (v2933 >> 0x3c)
    t4 = (v2942 >> 0x8)
    t5 = zext<?>(v2953)
    t6 = (v2946 >> (zext<64>(extract<7:0>(v2935)) & 0x3f))
    t7 = (v2956 ^ v2929)
    t8 = (v2963 * v2918)
    t9 = (v2978 ^ v2976)
   t10 = (v2982 * v2976)
   t11 = (v2993 >> 0x3c)
   t12 = (v3002 >> 0x8)
   t13 = zext<?>(v3013)
   t14 = (v3006 >> (zext<64>(extract<7:0>(v2995)) & 0x3f))
   t15 = (v3016 ^ v2989)
   t16 = (v3023 * v2976)
   t17 = (v3030 ^ v2974)
   t18 = (v3043 ^ v3034)
   t19 = (v3054 ^ v3052)
   t20 = (v3069 * v3052)
   t21 = (v3080 >> 0x3c)
   t22 = (v3089 >> 0x8)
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
   t34 = (v3192 >> 0x8)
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
   t47 = (v5561 >> 0x8)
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
   t66 = (v6811 - v6613)
   t67 = (v6827 + v6819)
   t68 = (v5796 + v3241)
   t69 = (v6837 + v6801)
   t70 = (v6853 + v6613)
   t71 = (v6869 + v6861)
   t72 = (v6937 - v6716)
   t73 = (v6992 + v6716)
   t74 = (v7015 - v7017)
   t75 = (v7079 + v7017)
   t76 = zext<?>(v7104)
   t77 = zext<?>(v7107)
   t78 = zext<?>(v7115)
   t79 = zext<?>(v7118)
   t80 = zext<?>(v7126)
   t81 = zext<?>(v7135)
   t82 = zext<?>(v7138)
   t83 = zext<?>(v7146)
   t84 = zext<?>(v7155)
   t85 = zext<?>(v7158)
   t86 = zext<?>(v7167)
   t87 = (v7175 >> 0x1c)
   t88 = zext<?>(v7184)
   t89 = zext<?>(v7187)
   t90 = (v7195 >> 0x1b)
   t91 = zext<?>(v7204)
   t92 = concat(0x0, (((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v7237)
   t94 = zext<?>(v7248)
   t95 = zext<?>(v7257)
   t96 = (v7258 << 0x1c)
   t97 = (v7168 | v7268)
   t98 = zext<?>(v7282)
   t99 = (v7290 >> 0x38)
  t100 = (v7299 >> 0x37)
  t101 = concat(extract<63:8>(v7301), (extract<7:0>(v7301) & 0x42))
  t102 = zext<?>(v7315)
  t103 = concat(extract<63:8>(v7283), (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v7333)
  t105 = zext<?>(v7342)
  t106 = concat(extract<63:8>(v7343), ((v7356 == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, ((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)))
  t108 = concat(0x0, (((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)))
  t109 = concat(0x0, ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42)))
  t110 = concat(extract<63:8>(v7292), (extract<7:0>(v7292) + zext<?>(v7383)))
  t111 = concat(extract<63:8>(v7292), ((extract<7:0>(v7292) + zext<?>(v7383)) - ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42))))
  t112 = concat(extract<63:8>(v7292), (((extract<7:0>(v7292) + zext<?>(v7383)) - ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42))) + 0x21))
  t113 = zext<?>(v7414)
  t114 = (v7415 << 0x38)
  t115 = (v7275 & v7424)
  t116 = (v7426 | v7417)
  t117 = (v7444 - v7433)
  t118 = (v7459 + v7451)
  t119 = (v7477 - v7433)
  t120 = (v7471 + v7433)
  t121 = (v7479 - v7471)
  t122 = (v7506 + v7487)
  t123 = (v7518 + v3343)
  t124 = (v7520 - v7530)
  t125 = (v7556 + v7542)
  t126 = (v7583 - v7574)
  t127 = (v7593 + v7585)
  t128 = (v7609 + v7603)
  t129 = (v7625 - v6935)
  t130 = (v7635 + v6935)
  t131 = (v7658 * v7660)
  t132 = (v7680 >> 0x1c)
  t133 = zext<?>(v7689)
  t134 = zext<?>(v7694)
  t135 = zext<?>(v7704)
  t136 = zext<?>(v7707)
  t137 = zext<?>(v7717)
  t138 = zext<?>(v7726)
  t139 = zext<?>(v7734)
  t140 = (v7718 << 0x1c)
  t141 = zext<?>(v7749)
  t142 = zext<?>(v7752)
  t143 = (v7753 | v7742)
  t144 = zext<?>(v7767)
  t145 = (v7678 >> 0x38)
  t146 = zext<?>(v7782)
  t147 = concat(extract<63:8>(v7790), (extract<7:0>(v7782) & extract<7:0>(v7775)))
  t148 = concat(extract<63:8>(v7783), ((extract<7:0>(v7782) + extract<7:0>(v7775)) + zext<?>(v7801)))
  t149 = concat(extract<63:8>(v7783), (((extract<7:0>(v7782) + extract<7:0>(v7775)) + zext<?>(v7801)) - ((extract<7:0>(v7782) & extract<7:0>(v7775)) + zext<?>(v7817))))
  t150 = (v7760 & v7929)
  t151 = zext<?>(v7939)
  t152 = (v7940 << 0x38)
  t153 = (v7931 | v7942)
  t154 = (v7956 * v7958)
  t155 = (v7958 - v7949)
  t156 = (v7960 - v7949)
  t157 = (v7976 - v7972)
  t158 = (v7998 + v7949)
  t159 = (v8142 + v8144)
  t160 = (v8148 - v8146)
  t161 = (v8144 + v8167)
  t162 = (v8179 - v8171)
  t163 = (v8191 + v8181)
  t164 = (v8167 + v8146)
  t165 = (v6784 - v8221)
  t166 = (v8237 - v8213)
  t167 = (v8229 - v8247)
  t168 = (v8259 + v8251)
  t169 = (v8247 + v8213)
  t170 = (v8277 + v8269)
  t171 = (v8385 * v3259)
  t172 = (v8391 + v8387)
  t173 = (v8387 - v8401)
  t174 = (v8405 + v8413)
  t175 = (v8405 - v8417)
  t176 = (v8429 + v8421)
  t177 = (v8413 + v8443)
  t178 = (v8443 - v8459)
  t179 = (v8471 + v8463)
  t180 = (v8401 + v3283)
  t181 = (v8485 + v8417)
  t182 = (v8501 + v8459)
  t183 = (v8525 + v8517)
  t184 = (v8527 + v7825)
  t185 = (v8838 * v8797)
  t186 = (v8846 ^ v8844)
  t187 = (v8850 * v8844)
  t188 = (v8861 >> 0x3c)
  t189 = (v8870 >> 0x8)
  t190 = zext<?>(v8881)
  t191 = (v8874 >> (zext<64>(extract<7:0>(v8863)) & 0x3f))
  t192 = (v8884 ^ v8857)
  t193 = (v8891 * v8844)
  t194 = (v8906 ^ v8904)
  t195 = (v8910 * v8904)
  t196 = (v8921 >> 0x3c)
  t197 = (v8930 >> 0x8)
  t198 = zext<?>(v8941)
  t199 = (v8934 >> (zext<64>(extract<7:0>(v8923)) & 0x3f))
  t200 = (v8944 ^ v8917)
  t201 = (v8951 * v8904)
  t202 = (v8958 ^ v8902)
  t203 = (v8969 ^ v8962)
  t204 = (v8991 ^ v8989)
  t205 = (v9004 * v8989)
  t206 = (v9015 >> 0x3c)
  t207 = (v9024 >> 0x8)
  t208 = zext<?>(v9042)
  t209 = (v9035 >> (zext<64>(extract<7:0>(v9017)) & 0x3f))
  t210 = (v9045 ^ v9011)
  t211 = (v9052 * v8989)
  t212 = (v9059 ^ v8902)
  t213 = (v9081 ^ v9063)
  t214 = (v9103 ^ v9101)
  t215 = (v9105 * v9101)
  t216 = (v9116 >> 0x3c)
  t217 = (v9125 >> 0x8)
  t218 = zext<?>(v9136)
  t219 = (v9129 >> (zext<64>(extract<7:0>(v9118)) & 0x3f))
  t220 = (v9139 ^ v9112)
  t221 = (v9146 * v9101)
  t222 = (v9153 ^ v8902)
  t223 = (v9184 ^ v9177)
  t224 = concat(0x0, ((v9198 == 1) ? 0x1 : 0x0))
  t225 = (v9217 ^ v9215)
  t226 = (v9221 * v9215)
  t227 = (v9232 >> 0x3c)
  t228 = (v9258 >> 0xc)
  t229 = zext<?>(v9269)
  t230 = (v9262 >> (zext<64>(extract<7:0>(v9234)) & 0x3f))
  t231 = (v9281 ^ v9279)
  t232 = (v9283 * v9279)
  t233 = (v9294 >> 0x3c)
  t234 = (v9303 >> 0xc)
  t235 = zext<?>(v9314)
  t236 = (v9307 >> (zext<64>(extract<7:0>(v9296)) & 0x3f))
  t237 = (v9272 ^ v9228)
  t238 = (v9324 * v9215)
  t239 = (v9317 ^ v9290)
  t240 = (v9335 * v9279)
  t241 = (v9342 ^ v9331)
  t242 = (v9359 ^ v9355)
  t243 = (v9361 * v9355)
  t244 = (v9372 >> 0x3c)
  t245 = (v9381 >> 0xc)
  t246 = zext<?>(v9398)
  t247 = (v9391 >> (zext<64>(extract<7:0>(v9374)) & 0x3f))
  t248 = (v9408 ^ v9346)
  t249 = (v9401 ^ v9368)
  t250 = (v9417 * v9355)
  t251 = (v9424 ^ v9353)
  t252 = (v9448 ^ v9428)
  t253 = (v9450 | v9410)
  t254 = concat(extract<63:8>(v9353), ((v9508 == 1) ? 0x1 : 0x0))
  t255 = (v9514 ^ v9512)
  t256 = (v9529 * v9512)
  t257 = (v9540 >> 0x3c)
  t258 = (v9549 >> 0xc)
  t259 = zext<?>(v9560)
  t260 = (v9553 >> (zext<64>(extract<7:0>(v9542)) & 0x3f))
  t261 = (v9563 ^ v9536)
  t262 = (v9570 * v9512)
  t263 = concat(extract<63:8>(v9353), 0x0)
  t264 = (v9577 ^ v9435)
  t265 = concat(0x0, ((v9603 == 1) ? 0x1 : 0x0))
  t266 = (v9629 | v8971)
  t267 = (v9653 * v9651)
  t268 = (v9670 + v9655)
  t269 = (v9193 | v9631)
  t270 = concat(0x0, ((v9742 == 0) ? 0x1 : 0x0))
  t271 = concat(0x0, (((v9742 == 0) ? 0x1 : 0x0) | 0x1))
  t272 = concat(0x0, ((((v9742 == 0) ? 0x1 : 0x0) | 0x1) & 0x7f))
  t273 = zext<?>(v9761)
  t274 = (v9782 * v9764)
  t275 = (v9788 + v9784)
  t276 = (v9790 * v2054)
  t277 = (v9516 - v9981)
  t278 = (v9651 ^ v10412)
  t279 = (v10416 * v10412)
  t280 = (v10427 >> 0x3c)
  t281 = (v10451 >> 0x3c)
  t282 = zext<?>(v10462)
  t283 = (v10455 >> (zext<64>(extract<7:0>(v10429)) & 0x3f))
  t284 = (v10465 ^ v10423)
  t285 = (v10472 * v10412)
  t286 = (v10485 ^ v10483)
  t287 = (v10487 * v10483)
  t288 = (v10498 >> 0x3c)
  t289 = (v10507 >> 0x3c)
  t290 = zext<?>(v10518)
  t291 = (v10511 >> (zext<64>(extract<7:0>(v10500)) & 0x3f))
  t292 = (v10521 ^ v10494)
  t293 = (v10528 * v10483)
  t294 = (v10479 ^ v10535)
  t295 = (v10546 + v10539)
  t296 = (v10558 ^ v10556)
  t297 = (v10560 * v10556)
  t298 = (v10571 >> 0x3c)
  t299 = (v10580 >> 0x3c)
  t300 = zext<?>(v10591)
  t301 = (v10584 >> (zext<64>(extract<7:0>(v10573)) & 0x3f))
  t302 = (v10594 ^ v10567)
  t303 = (v10601 * v10556)
  t304 = (v10608 ^ v10535)
  t305 = (v10619 ^ v10612)
  t306 = (v10630 ^ v10628)
  t307 = (v10643 * v10628)
  t308 = (v10654 >> 0x3c)
  t309 = (v10663 >> 0x3c)
  t310 = zext<?>(v10674)
  t311 = (v10667 >> (zext<64>(extract<7:0>(v10656)) & 0x3f))
  t312 = (v10677 ^ v10650)
  t313 = (v10684 * v10628)
  t314 = (v10691 ^ v10535)
  t315 = (v10702 ^ v10695)
  t316 = (v10704 | v10621)
  t317 = concat(0x0, ((v10723 == 1) ? 0x1 : 0x0))
  t318 = (v10729 ^ v10727)
  t319 = (v10731 * v10727)
  t320 = (v10742 >> 0x3c)
  t321 = (v10751 >> 0x3c)
  t322 = zext<?>(v10762)
  t323 = (v10755 >> (zext<64>(extract<7:0>(v10744)) & 0x3f))
  t324 = (v10765 ^ v10738)
  t325 = (v10772 * v10727)
  t326 = (v10779 ^ v10535)
  t327 = concat(0x0, ((v10805 == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v10809)
  t329 = (v10810 * v10548)
  t330 = (v11050 - v10893)
  t331 = (v11060 + v10893)
  t332 = (v11229 - v11236)
  t333 = (v11252 + v11244)
  t334 = (v11298 - v11277)
  t335 = concat(0x0, ((v11322 == 1) ? 0x1 : 0x0))
  t336 = (v11335 ^ v11333)
  t337 = (v11337 * v11333)
  t338 = (v11348 >> 0x3c)
  t339 = (v11357 >> 0x8)
  t340 = zext<?>(v11368)
  t341 = (v11361 >> (zext<64>(extract<7:0>(v11350)) & 0x3f))
  t342 = (v11371 ^ v11344)
  t343 = (v11389 * v11333)
  t344 = (v11396 ^ v8902)
  t345 = (v11400 - v11277)
  t346 = (v11423 + v11415)
  t347 = (v11435 ^ v11433)
  t348 = (v11437 * v11433)
  t349 = (v11448 >> 0x3c)
  t350 = concat(extract<63:8>(v11444), 0x4c)
  t351 = (v11457 >> 0xc)
  t352 = zext<?>(v11470)
  t353 = (v11463 >> (zext<64>(extract<7:0>(v11450)) & 0x3f))
  t354 = (v11473 ^ v11459)
  t355 = (v11480 * v11433)
  t356 = (v11487 ^ v9353)
  t357 = (v11523 - v11277)
  t358 = (v11549 - v11515)
  t359 = (v11571 + v11563)
  t360 = (v11515 + v9838)
  t361 = (v11597 + v11589)
  t362 = (v11654 * v10414)
  t363 = (v11671 + v9916)
  t364 = (v11673 - v11650)
  t365 = (v11650 + v11656)
  t366 = concat(extract<63:8>(v11689), 0x0)
  t367 = concat(extract<63:8>(v11689), 0x7e)
  t368 = (v11891 - v11889)
  t369 = (v11911 - v11918)
  t370 = (v11934 + v11926)
  t371 = zext<?>(v11977)
  t372 = (v11978 - v11918)
  t373 = (v12049 - v12051)
  t374 = (v12108 + v12051)
  t375 = (v12131 * v11975)
  t376 = zext<?>(v12144)
  t377 = zext<?>(v12147)
  t378 = (v12156 - v12148)
  t379 = (v12180 + v12148)
  t380 = (v12203 * v11975)
  t381 = (v12205 * v12209)
  t382 = (v12211 + v12133)
  t383 = (v12234 * v12209)
  t384 = (v12240 + v12236)
  t385 = (v12250 * v8797)
  t386 = (v12252 * v12209)
  t387 = (v12260 + v8908)
  t388 = (v12242 * v9916)
  t389 = (v13021 & v13019)
  t390 = (v13361 >> 0x21)
  t391 = zext<?>(v13370)
  t392 = (v13391 * v13023)
  t393 = zext<?>(v13409)
  t394 = zext<?>(v13414)
  t395 = (v13415 << 0x21)
  t396 = (v13423 + v13398)
  t397 = zext<?>(v13438)
  t398 = zext<?>(v13441)
  t399 = (v13449 >> 0x18)
  t400 = concat(0x0, ((v13469 == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v13477)
  t402 = zext<?>(v13488)
  t403 = zext<?>(v13491)
  t404 = (v13489 << 0x18)
  t405 = (v13442 | v13499)
  t406 = (v13451 >> 0x30)
  t407 = concat(0x0, ((v13532 == 1) ? 0x1 : 0x0))
  t408 = zext<?>(v13536)
  t409 = concat(0x0, ((v13553 == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v13693)
  t411 = zext<?>(v13701)
  t412 = zext<?>(v13710)
  t413 = (v13506 & v13375)
  t414 = (v13711 << 0x30)
  t415 = (v13726 + v13734)
  t416 = (v13907 - v13909)
  t417 = (v13925 - v13909)
  t418 = (v13996 + v9838)
  t419 = (v13998 + v11491)
  t420 = (v14111 + v13561)
  t421 = extract<63:56>(v2059)
  t422 = extract<55:48>(v2059)
  t423 = extract<47:40>(v2059)
  t424 = extract<39:32>(v2059)
  t425 = extract<31:24>(v2059)
  t426 = extract<23:16>(v2059)
  t427 = extract<15:8>(v2059)
  t428 = extract<63:56>(v2050)
  t429 = extract<55:48>(v2050)
  t430 = extract<47:40>(v2050)
  t431 = extract<39:32>(v2050)
  t432 = extract<31:24>(v2050)
  t433 = extract<23:16>(v2050)
  t434 = extract<15:8>(v2050)
  t435 = extract<63:56>(v2056)
  t436 = extract<55:48>(v2056)
  t437 = extract<47:40>(v2056)
  t438 = extract<39:32>(v2056)
  t439 = extract<31:24>(v2056)
  t440 = extract<23:16>(v2056)
  t441 = extract<15:8>(v2056)
  t442 = extract<63:56>(v2048)
  t443 = extract<55:48>(v2048)
  t444 = extract<47:40>(v2048)
  t445 = extract<39:32>(v2048)
  t446 = extract<31:24>(v2048)
  t447 = extract<23:16>(v2048)
  t448 = extract<15:8>(v2048)
  t449 = extract<63:56>(v2049)
  t450 = extract<55:48>(v2049)
  t451 = extract<47:40>(v2049)
  t452 = extract<39:32>(v2049)
  t453 = extract<31:24>(v2049)
  t454 = extract<23:16>(v2049)
  t455 = extract<15:8>(v2049)
  t456 = extract<63:56>(v2055)
  t457 = extract<55:48>(v2055)
  t458 = extract<47:40>(v2055)
  t459 = extract<39:32>(v2055)
  t460 = extract<31:24>(v2055)
  t461 = extract<23:16>(v2055)
  t462 = extract<15:8>(v2055)
  t463 = extract<63:56>(v2054)
  t464 = extract<55:48>(v2054)
  t465 = extract<47:40>(v2054)
  t466 = extract<39:32>(v2054)
  t467 = extract<31:24>(v2054)
  t468 = extract<23:16>(v2054)
  t469 = extract<15:8>(v2054)
  t470 = extract<63:56>(v2051)
  t471 = extract<55:48>(v2051)
  t472 = extract<47:40>(v2051)
  t473 = extract<39:32>(v2051)
  t474 = extract<31:24>(v2051)
  t475 = extract<23:16>(v2051)
  t476 = extract<15:8>(v2051)
  t477 = extract<63:56>(v2247)
  t478 = extract<55:48>(v2247)
  t479 = extract<47:40>(v2247)
  t480 = extract<39:32>(v2247)
  t481 = extract<31:24>(v2247)
  t482 = extract<23:16>(v2247)
  t483 = extract<15:8>(v2247)
  t484 = extract<63:56>(v2058)
  t485 = extract<55:48>(v2058)
  t486 = extract<47:40>(v2058)
  t487 = extract<39:32>(v2058)
  t488 = extract<31:24>(v2058)
  t489 = extract<23:16>(v2058)
  t490 = extract<15:8>(v2058)
  t491 = extract<63:56>(v2053)
  t492 = extract<55:48>(v2053)
  t493 = extract<47:40>(v2053)
  t494 = extract<39:32>(v2053)
  t495 = extract<31:24>(v2053)
  t496 = extract<23:16>(v2053)
  t497 = extract<15:8>(v2053)
  t498 = extract<63:56>(v2057)
  t499 = extract<55:48>(v2057)
  t500 = extract<47:40>(v2057)
  t501 = extract<39:32>(v2057)
  t502 = extract<31:24>(v2057)
  t503 = extract<23:16>(v2057)
  t504 = extract<15:8>(v2057)
  t505 = extract<31:0>(v2935)
  t506 = extract<31:0>(v2995)
  t507 = extract<63:56>(v2980)
  t508 = extract<55:48>(v2980)
  t509 = extract<47:40>(v2980)
  t510 = extract<39:32>(v2980)
  t511 = extract<31:24>(v2980)
  t512 = extract<23:16>(v2980)
  t513 = extract<15:8>(v2980)
  t514 = extract<31:0>(v3082)
  t515 = extract<63:56>(v3041)
  t516 = extract<55:48>(v3041)
  t517 = extract<47:40>(v3041)
  t518 = extract<39:32>(v3041)
  t519 = extract<31:24>(v3041)
  t520 = extract<23:16>(v3041)
  t521 = extract<15:8>(v3041)
  t522 = extract<31:0>(v3185)
  t523 = (v3224 - v3231)
  t524 = (extract<31:0>(v3256) & extract<31:0>(v3166))
  t525 = extract<63:56>(v3259)
  t526 = extract<55:48>(v3259)
  t527 = extract<47:40>(v3259)
  t528 = extract<39:32>(v3259)
  t529 = extract<31:24>(v3258)
  t530 = extract<23:16>(v3258)
  t531 = extract<15:8>(v3258)
  t532 = extract<63:56>(v3283)
  t533 = extract<55:48>(v3283)
  t534 = extract<47:40>(v3283)
  t535 = extract<39:32>(v3283)
  t536 = extract<31:24>(v3283)
  t537 = extract<23:16>(v3283)
  t538 = extract<15:8>(v3283)
  t539 = extract<63:56>(v3304)
  t540 = extract<55:48>(v3304)
  t541 = extract<47:40>(v3304)
  t542 = extract<39:32>(v3304)
  t543 = extract<31:24>(v3304)
  t544 = extract<23:16>(v3304)
  t545 = extract<15:8>(v3304)
  t546 = extract<63:56>(v3317)
  t547 = extract<55:48>(v3317)
  t548 = extract<47:40>(v3317)
  t549 = extract<39:32>(v3317)
  t550 = extract<31:24>(v3317)
  t551 = extract<23:16>(v3317)
  t552 = extract<15:8>(v3317)
  t553 = extract<63:56>(v3330)
  t554 = extract<55:48>(v3330)
  t555 = extract<47:40>(v3330)
  t556 = extract<39:32>(v3330)
  t557 = extract<31:24>(v3330)
  t558 = extract<23:16>(v3330)
  t559 = extract<15:8>(v3330)
  t560 = extract<63:56>(v3343)
  t561 = extract<55:48>(v3343)
  t562 = extract<47:40>(v3343)
  t563 = extract<39:32>(v3343)
  t564 = extract<31:24>(v3343)
  t565 = extract<23:16>(v3343)
  t566 = extract<15:8>(v3343)
  t567 = extract<63:56>(v3360)
  t568 = extract<55:48>(v3360)
  t569 = extract<47:40>(v3360)
  t570 = extract<39:32>(v3360)
  t571 = extract<31:24>(v3360)
  t572 = extract<23:16>(v3360)
  t573 = extract<15:8>(v3360)
  t574 = extract<63:56>(v3386)
  t575 = extract<55:48>(v3386)
  t576 = extract<47:40>(v3386)
  t577 = extract<39:32>(v3386)
  t578 = extract<31:24>(v3386)
  t579 = extract<23:16>(v3386)
  t580 = extract<15:8>(v3386)
  t581 = extract<63:56>(v3399)
  t582 = extract<55:48>(v3399)
  t583 = extract<47:40>(v3399)
  t584 = extract<39:32>(v3399)
  t585 = extract<31:24>(v3399)
  t586 = extract<23:16>(v3399)
  t587 = extract<15:8>(v3399)
  t588 = extract<63:56>(v3356)
  t589 = extract<55:48>(v3356)
  t590 = extract<47:40>(v3356)
  t591 = extract<39:32>(v3356)
  t592 = extract<31:24>(v3356)
  t593 = extract<23:16>(v3356)
  t594 = extract<15:8>(v3356)
  t595 = extract<63:56>(v3358)
  t596 = extract<55:48>(v3358)
  t597 = extract<47:40>(v3358)
  t598 = extract<39:32>(v3358)
  t599 = extract<31:24>(v3358)
  t600 = extract<23:16>(v3358)
  t601 = extract<15:8>(v3358)
  t602 = extract<63:56>(v3425)
  t603 = extract<55:48>(v3425)
  t604 = extract<47:40>(v3425)
  t605 = extract<39:32>(v3425)
  t606 = extract<31:24>(v3425)
  t607 = extract<23:16>(v3425)
  t608 = extract<15:8>(v3425)
  t609 = extract<63:56>(v3887)
  t610 = extract<55:48>(v3887)
  t611 = extract<47:40>(v3887)
  t612 = extract<39:32>(v3887)
  t613 = extract<31:24>(v3887)
  t614 = extract<23:16>(v3887)
  t615 = extract<15:8>(v3887)
  t616 = extract<31:0>(v5554)
  t617 = extract<63:56>(v5597)
  t618 = extract<55:48>(v5597)
  t619 = extract<47:40>(v5597)
  t620 = extract<39:32>(v5597)
  t621 = extract<31:24>(v5597)
  t622 = extract<23:16>(v5597)
  t623 = extract<15:8>(v5597)
  t624 = extract<63:56>(v6120)
  t625 = extract<55:48>(v6120)
  t626 = extract<47:40>(v6120)
  t627 = extract<39:32>(v6120)
  t628 = extract<31:24>(v6120)
  t629 = extract<23:16>(v6120)
  t630 = extract<15:8>(v6120)
  t631 = extract<63:56>(v6885)
  t632 = extract<55:48>(v6885)
  t633 = extract<47:40>(v6885)
  t634 = extract<39:32>(v6885)
  t635 = extract<31:24>(v6885)
  t636 = extract<23:16>(v6885)
  t637 = extract<15:8>(v6885)
  t638 = extract<63:56>(v6996)
  t639 = extract<55:48>(v6996)
  t640 = extract<47:40>(v6996)
  t641 = extract<39:32>(v6996)
  t642 = extract<31:24>(v6996)
  t643 = extract<23:16>(v6996)
  t644 = extract<15:8>(v6996)
  t645 = extract<63:56>(v7083)
  t646 = extract<55:48>(v7083)
  t647 = extract<47:40>(v7083)
  t648 = extract<39:32>(v7083)
  t649 = extract<31:24>(v7083)
  t650 = extract<23:16>(v7083)
  t651 = extract<15:8>(v7083)
  t652 = extract<31:0>(v6935)
  t653 = (v7104 & 0xfffffff)
  t654 = (v7115 & 0x772cde5)
  t655 = (v7118 + v7118)
  t656 = extract<31:0>((0xf72cde5 + v6935))
  t657 = (v7135 & 0xfffffff)
  t658 = -(v7126)
  t659 = extract<31:0>((v6935 + v7147))
  t660 = (v7155 + 0xf72cde5)
  t661 = (v7158 & 0xfffffff)
  t662 = extract<31:0>(v7177)
  t663 = (v7184 & 0xfffffff)
  t664 = (extract<31:0>(v7197) & 0x430af87)
  t665 = (v7167 - v7138)
  t666 = (v7138 - v7107)
  t667 = ((extract<31:0>(v7177) + 0x21857c3) + zext<?>(v7231))
  t668 = (v7237 - v7204)
  t669 = (v7248 - extract<31:0>(v7227))
  t670 = (v7257 & 0xfffffff)
  t671 = (v7237 & 0xfffffff)
  t672 = (v7282 - v7315)
  t673 = (v7204 + extract<31:0>(v7227))
  t674 = -(v7333)
  t675 = (v7342 & 0xfffffff)
  t676 = (v7315 - v7187)
  t677 = (((extract<7:0>(v7292) + zext<?>(v7383)) - ((((((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0) & ((v7356 == 1) ? 0x1 : 0x0)) | (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7301) & 0x42))) + 0x21)
  t678 = zext<?>(v7413)
  t679 = extract<63:56>(v7639)
  t680 = extract<55:48>(v7639)
  t681 = extract<47:40>(v7639)
  t682 = extract<39:32>(v7639)
  t683 = extract<31:24>(v7639)
  t684 = extract<23:16>(v7639)
  t685 = extract<15:8>(v7639)
  t686 = extract<31:0>(v7581)
  t687 = (v7689 << 0x17)
  t688 = extract<31:0>((v7695 + v7682))
  t689 = (v7694 & extract<31:0>(v7682))
  t690 = (v7704 - v7707)
  t691 = (v7704 & 0xfffffff)
  t692 = (0xfffffff & v7717)
  t693 = extract<31:0>(v7678)
  t694 = (v7749 & 0xfffffff)
  t695 = (v7694 & 0xf800000)
  t696 = (extract<31:0>(v7692) >> 0x5)
  t697 = (v7726 - v7767)
  t698 = (v7726 - v7734)
  t699 = extract<63:56>(v7825)
  t700 = extract<55:48>(v7825)
  t701 = extract<47:40>(v7825)
  t702 = extract<39:32>(v7825)
  t703 = extract<31:24>(v7825)
  t704 = extract<23:16>(v7825)
  t705 = extract<15:8>(v7825)
  t706 = extract<63:56>(v7838)
  t707 = extract<55:48>(v7838)
  t708 = extract<47:40>(v7838)
  t709 = extract<39:32>(v7838)
  t710 = extract<31:24>(v7838)
  t711 = extract<23:16>(v7838)
  t712 = extract<15:8>(v7838)
  t713 = extract<63:56>(v7851)
  t714 = extract<55:48>(v7851)
  t715 = extract<47:40>(v7851)
  t716 = extract<39:32>(v7851)
  t717 = extract<31:24>(v7851)
  t718 = extract<23:16>(v7851)
  t719 = extract<15:8>(v7851)
  t720 = extract<63:56>(v7510)
  t721 = extract<55:48>(v7510)
  t722 = extract<47:40>(v7510)
  t723 = extract<39:32>(v7510)
  t724 = extract<31:24>(v7510)
  t725 = extract<23:16>(v7510)
  t726 = extract<15:8>(v7510)
  t727 = extract<63:56>(v7564)
  t728 = extract<55:48>(v7564)
  t729 = extract<47:40>(v7564)
  t730 = extract<39:32>(v7564)
  t731 = extract<31:24>(v7564)
  t732 = extract<23:16>(v7564)
  t733 = extract<15:8>(v7564)
  t734 = extract<63:56>(v7617)
  t735 = extract<55:48>(v7617)
  t736 = extract<47:40>(v7617)
  t737 = extract<39:32>(v7617)
  t738 = extract<31:24>(v7617)
  t739 = extract<23:16>(v7617)
  t740 = extract<15:8>(v7617)
  t741 = extract<63:56>(v7897)
  t742 = extract<55:48>(v7897)
  t743 = extract<47:40>(v7897)
  t744 = extract<39:32>(v7897)
  t745 = extract<31:24>(v7897)
  t746 = extract<23:16>(v7897)
  t747 = extract<15:8>(v7897)
  t748 = extract<63:56>(v7670)
  t749 = extract<55:48>(v7670)
  t750 = extract<47:40>(v7670)
  t751 = extract<39:32>(v7670)
  t752 = extract<31:24>(v7670)
  t753 = extract<23:16>(v7670)
  t754 = extract<15:8>(v7670)
  t755 = (((extract<7:0>(v7782) + extract<7:0>(v7775)) + zext<?>(v7801)) - ((extract<7:0>(v7782) & extract<7:0>(v7775)) + zext<?>(v7817)))
  t756 = zext<?>(v7938)
  t757 = extract<63:56>(v8006)
  t758 = extract<55:48>(v8006)
  t759 = extract<47:40>(v8006)
  t760 = extract<39:32>(v8006)
  t761 = extract<31:24>(v8006)
  t762 = extract<23:16>(v8006)
  t763 = extract<15:8>(v8006)
  t764 = extract<63:56>(v8291)
  t765 = extract<55:48>(v8291)
  t766 = extract<47:40>(v8291)
  t767 = extract<39:32>(v8291)
  t768 = extract<31:24>(v8291)
  t769 = extract<23:16>(v8291)
  t770 = extract<15:8>(v8291)
  t771 = extract<63:56>(v8551)
  t772 = extract<55:48>(v8551)
  t773 = extract<47:40>(v8551)
  t774 = extract<39:32>(v8551)
  t775 = extract<31:24>(v8551)
  t776 = extract<23:16>(v8551)
  t777 = extract<15:8>(v8551)
  t778 = extract<63:56>(v8797)
  t779 = extract<55:48>(v8797)
  t780 = extract<47:40>(v8797)
  t781 = extract<39:32>(v8797)
  t782 = extract<31:24>(v8797)
  t783 = extract<23:16>(v8797)
  t784 = extract<15:8>(v8797)
  t785 = extract<31:0>(v8863)
  t786 = extract<31:0>(v8923)
  t787 = extract<63:56>(v8971)
  t788 = extract<55:48>(v8971)
  t789 = extract<47:40>(v8971)
  t790 = extract<39:32>(v8971)
  t791 = extract<31:24>(v8971)
  t792 = extract<23:16>(v8971)
  t793 = extract<15:8>(v8971)
  t794 = extract<63:56>(v8908)
  t795 = extract<55:48>(v8908)
  t796 = extract<47:40>(v8908)
  t797 = extract<39:32>(v8908)
  t798 = extract<31:24>(v8908)
  t799 = extract<23:16>(v8908)
  t800 = extract<15:8>(v8908)
  t801 = extract<31:0>(v9017)
  t802 = extract<63:56>(v8902)
  t803 = extract<55:48>(v8902)
  t804 = extract<47:40>(v8902)
  t805 = extract<39:32>(v8902)
  t806 = extract<31:24>(v8902)
  t807 = extract<23:16>(v8902)
  t808 = extract<15:8>(v8902)
  t809 = extract<63:56>(v9083)
  t810 = extract<55:48>(v9083)
  t811 = extract<47:40>(v9083)
  t812 = extract<39:32>(v9083)
  t813 = extract<31:24>(v9083)
  t814 = extract<23:16>(v9083)
  t815 = extract<15:8>(v9083)
  t816 = extract<31:0>(v9118)
  t817 = extract<31:0>(v9234)
  t818 = extract<31:0>(v9296)
  t819 = extract<31:0>(v9374)
  t820 = extract<63:56>(v9353)
  t821 = extract<55:48>(v9353)
  t822 = extract<47:40>(v9353)
  t823 = extract<39:32>(v9353)
  t824 = extract<31:24>(v9353)
  t825 = extract<23:16>(v9353)
  t826 = extract<15:8>(v9353)
  t827 = extract<63:56>(v9357)
  t828 = extract<55:48>(v9357)
  t829 = extract<47:40>(v9357)
  t830 = extract<39:32>(v9357)
  t831 = extract<31:24>(v9357)
  t832 = extract<23:16>(v9357)
  t833 = extract<15:8>(v9357)
  t834 = extract<31:0>(v9542)
  t835 = (v9588 - v9595)
  t836 = extract<63:56>(v9631)
  t837 = extract<55:48>(v9631)
  t838 = extract<47:40>(v9631)
  t839 = extract<39:32>(v9631)
  t840 = extract<31:24>(v9631)
  t841 = extract<23:16>(v9631)
  t842 = extract<15:8>(v9631)
  t843 = extract<63:56>(v9655)
  t844 = extract<55:48>(v9655)
  t845 = extract<47:40>(v9655)
  t846 = extract<39:32>(v9655)
  t847 = extract<31:24>(v9655)
  t848 = extract<23:16>(v9655)
  t849 = extract<15:8>(v9655)
  t850 = extract<63:56>(v9672)
  t851 = extract<55:48>(v9672)
  t852 = extract<47:40>(v9672)
  t853 = extract<39:32>(v9672)
  t854 = extract<31:24>(v9672)
  t855 = extract<23:16>(v9672)
  t856 = extract<15:8>(v9672)
  t857 = ((((v9742 == 0) ? 0x1 : 0x0) | 0x1) & 0x7f)
  t858 = zext<?>(v9760)
  t859 = extract<63:56>(v9764)
  t860 = extract<55:48>(v9764)
  t861 = extract<47:40>(v9764)
  t862 = extract<39:32>(v9764)
  t863 = extract<31:24>(v9761)
  t864 = extract<23:16>(v9761)
  t865 = extract<15:8>(v9761)
  t866 = extract<63:56>(v9798)
  t867 = extract<55:48>(v9798)
  t868 = extract<47:40>(v9798)
  t869 = extract<39:32>(v9798)
  t870 = extract<31:24>(v9798)
  t871 = extract<23:16>(v9798)
  t872 = extract<15:8>(v9798)
  t873 = extract<63:56>(v9838)
  t874 = extract<55:48>(v9838)
  t875 = extract<47:40>(v9838)
  t876 = extract<39:32>(v9838)
  t877 = extract<31:24>(v9838)
  t878 = extract<23:16>(v9838)
  t879 = extract<15:8>(v9838)
  t880 = extract<63:56>(v9851)
  t881 = extract<55:48>(v9851)
  t882 = extract<47:40>(v9851)
  t883 = extract<39:32>(v9851)
  t884 = extract<31:24>(v9851)
  t885 = extract<23:16>(v9851)
  t886 = extract<15:8>(v9851)
  t887 = extract<63:56>(v9864)
  t888 = extract<55:48>(v9864)
  t889 = extract<47:40>(v9864)
  t890 = extract<39:32>(v9864)
  t891 = extract<31:24>(v9864)
  t892 = extract<23:16>(v9864)
  t893 = extract<15:8>(v9864)
  t894 = extract<63:56>(v9877)
  t895 = extract<55:48>(v9877)
  t896 = extract<47:40>(v9877)
  t897 = extract<39:32>(v9877)
  t898 = extract<31:24>(v9877)
  t899 = extract<23:16>(v9877)
  t900 = extract<15:8>(v9877)
  t901 = extract<63:56>(v9890)
  t902 = extract<55:48>(v9890)
  t903 = extract<47:40>(v9890)
  t904 = extract<39:32>(v9890)
  t905 = extract<31:24>(v9890)
  t906 = extract<23:16>(v9890)
  t907 = extract<15:8>(v9890)
  t908 = extract<63:56>(v9903)
  t909 = extract<55:48>(v9903)
  t910 = extract<47:40>(v9903)
  t911 = extract<39:32>(v9903)
  t912 = extract<31:24>(v9903)
  t913 = extract<23:16>(v9903)
  t914 = extract<15:8>(v9903)
  t915 = extract<63:56>(v9916)
  t916 = extract<55:48>(v9916)
  t917 = extract<47:40>(v9916)
  t918 = extract<39:32>(v9916)
  t919 = extract<31:24>(v9916)
  t920 = extract<23:16>(v9916)
  t921 = extract<15:8>(v9916)
  t922 = extract<63:56>(v9929)
  t923 = extract<55:48>(v9929)
  t924 = extract<47:40>(v9929)
  t925 = extract<39:32>(v9929)
  t926 = extract<31:24>(v9929)
  t927 = extract<23:16>(v9929)
  t928 = extract<15:8>(v9929)
  t929 = extract<63:56>(v9955)
  t930 = extract<55:48>(v9955)
  t931 = extract<47:40>(v9955)
  t932 = extract<39:32>(v9955)
  t933 = extract<31:24>(v9955)
  t934 = extract<23:16>(v9955)
  t935 = extract<15:8>(v9955)
  t936 = extract<31:0>(v10429)
  t937 = extract<31:0>(v10500)
  t938 = extract<31:0>(v10573)
  t939 = extract<63:56>(v10414)
  t940 = extract<55:48>(v10414)
  t941 = extract<47:40>(v10414)
  t942 = extract<39:32>(v10414)
  t943 = extract<31:24>(v10414)
  t944 = extract<23:16>(v10414)
  t945 = extract<15:8>(v10414)
  t946 = extract<31:0>(v10656)
  t947 = extract<31:0>(v10744)
  t948 = (v10783 - v10790)
  t949 = (extract<31:0>(v10807) & extract<31:0>(v10725))
  t950 = extract<31:0>(v11350)
  t951 = extract<31:0>(v11450)
  t952 = extract<63:56>(v11491)
  t953 = extract<55:48>(v11491)
  t954 = extract<47:40>(v11491)
  t955 = extract<39:32>(v11491)
  t956 = extract<31:24>(v11491)
  t957 = extract<23:16>(v11491)
  t958 = extract<15:8>(v11491)
  t959 = extract<63:56>(v11611)
  t960 = extract<55:48>(v11611)
  t961 = extract<47:40>(v11611)
  t962 = extract<39:32>(v11611)
  t963 = extract<31:24>(v11611)
  t964 = extract<23:16>(v11611)
  t965 = extract<15:8>(v11611)
  t966 = extract<63:56>(v11656)
  t967 = extract<55:48>(v11656)
  t968 = extract<47:40>(v11656)
  t969 = extract<39:32>(v11656)
  t970 = extract<31:24>(v11656)
  t971 = extract<23:16>(v11656)
  t972 = extract<15:8>(v11656)
  t973 = extract<63:56>(v11703)
  t974 = extract<55:48>(v11703)
  t975 = extract<47:40>(v11703)
  t976 = extract<39:32>(v11703)
  t977 = extract<31:24>(v11703)
  t978 = extract<23:16>(v11703)
  t979 = extract<15:8>(v11703)
  t980 = extract<31:0>(v11975)
  t981 = extract<63:56>(v12030)
  t982 = extract<55:48>(v12030)
  t983 = extract<47:40>(v12030)
  t984 = extract<39:32>(v12030)
  t985 = extract<31:24>(v12030)
  t986 = extract<23:16>(v12030)
  t987 = extract<15:8>(v12030)
  t988 = extract<63:56>(v12112)
  t989 = extract<55:48>(v12112)
  t990 = extract<47:40>(v12112)
  t991 = extract<39:32>(v12112)
  t992 = extract<31:24>(v12112)
  t993 = extract<23:16>(v12112)
  t994 = extract<15:8>(v12112)
  t995 = extract<31:0>((v12133 + v12137))
  t996 = (v12144 + 0xedbe6bf1)
  t997 = extract<63:56>(v12184)
  t998 = extract<55:48>(v12184)
  t999 = extract<47:40>(v12184)
  t1000 = extract<39:32>(v12184)
  t1001 = extract<31:24>(v12184)
  t1002 = extract<23:16>(v12184)
  t1003 = extract<15:8>(v12184)
  t1004 = extract<63:56>(v12215)
  t1005 = extract<55:48>(v12215)
  t1006 = extract<47:40>(v12215)
  t1007 = extract<39:32>(v12215)
  t1008 = extract<31:24>(v12215)
  t1009 = extract<23:16>(v12215)
  t1010 = extract<15:8>(v12215)
  t1011 = extract<63:56>(v12329)
  t1012 = extract<55:48>(v12329)
  t1013 = extract<47:40>(v12329)
  t1014 = extract<39:32>(v12329)
  t1015 = extract<31:24>(v12329)
  t1016 = extract<23:16>(v12329)
  t1017 = extract<15:8>(v12329)
  t1018 = extract<63:56>(v12348)
  t1019 = extract<55:48>(v12348)
  t1020 = extract<47:40>(v12348)
  t1021 = extract<39:32>(v12348)
  t1022 = extract<31:24>(v12348)
  t1023 = extract<23:16>(v12348)
  t1024 = extract<15:8>(v12348)
  t1025 = extract<63:56>(v13023)
  t1026 = extract<55:48>(v13023)
  t1027 = extract<47:40>(v13023)
  t1028 = extract<39:32>(v13023)
  t1029 = extract<31:24>(v13023)
  t1030 = extract<23:16>(v13023)
  t1031 = extract<15:8>(v13023)
  t1032 = extract<63:56>(v13292)
  t1033 = extract<55:48>(v13292)
  t1034 = extract<47:40>(v13292)
  t1035 = extract<39:32>(v13292)
  t1036 = extract<31:24>(v13292)
  t1037 = extract<23:16>(v13292)
  t1038 = extract<15:8>(v13292)
  t1039 = (extract<31:0>(v13363) * 0xe85a48c7)
  t1040 = (extract<31:0>(v13359) * 0xed36d60)
  t1041 = (v13409 + v13370)
  t1042 = extract<31:0>((0xffffffffffbd6ff7 + v13430))
  t1043 = (v13438 & 0xffffff)
  t1044 = (v13441 - 0xbd6ff7)
  t1045 = (extract<31:0>(v13453) + extract<31:0>(v13475))
  t1046 = extract<31:0>((v13478 + v13486))
  t1047 = (0xffffff & v13488)
  t1048 = (v13477 & 0xffffff)
  t1049 = (extract<31:0>(v13534) & extract<31:0>(v13475))
  t1050 = (v13491 - 0x96e31)
  t1051 = extract<63:56>(v13561)
  t1052 = extract<55:48>(v13561)
  t1053 = extract<47:40>(v13561)
  t1054 = extract<39:32>(v13561)
  t1055 = extract<31:24>(v13561)
  t1056 = extract<23:16>(v13561)
  t1057 = extract<15:8>(v13561)
  t1058 = extract<63:56>(v13574)
  t1059 = extract<55:48>(v13574)
  t1060 = extract<47:40>(v13574)
  t1061 = extract<39:32>(v13574)
  t1062 = extract<31:24>(v13574)
  t1063 = extract<23:16>(v13574)
  t1064 = extract<15:8>(v13574)
  t1065 = extract<63:56>(v13600)
  t1066 = extract<55:48>(v13600)
  t1067 = extract<47:40>(v13600)
  t1068 = extract<39:32>(v13600)
  t1069 = extract<31:24>(v13600)
  t1070 = extract<23:16>(v13600)
  t1071 = extract<15:8>(v13600)
  t1072 = extract<63:56>(v13613)
  t1073 = extract<55:48>(v13613)
  t1074 = extract<47:40>(v13613)
  t1075 = extract<39:32>(v13613)
  t1076 = extract<31:24>(v13613)
  t1077 = extract<23:16>(v13613)
  t1078 = extract<15:8>(v13613)
  t1079 = extract<63:56>(v13626)
  t1080 = extract<55:48>(v13626)
  t1081 = extract<47:40>(v13626)
  t1082 = extract<39:32>(v13626)
  t1083 = extract<31:24>(v13626)
  t1084 = extract<23:16>(v13626)
  t1085 = extract<15:8>(v13626)
  t1086 = extract<63:56>(v13639)
  t1087 = extract<55:48>(v13639)
  t1088 = extract<47:40>(v13639)
  t1089 = extract<39:32>(v13639)
  t1090 = extract<31:24>(v13639)
  t1091 = extract<23:16>(v13639)
  t1092 = extract<15:8>(v13639)
  t1093 = extract<63:56>(v13652)
  t1094 = extract<55:48>(v13652)
  t1095 = extract<47:40>(v13652)
  t1096 = extract<39:32>(v13652)
  t1097 = extract<31:24>(v13652)
  t1098 = extract<23:16>(v13652)
  t1099 = extract<15:8>(v13652)
  t1100 = extract<63:56>(v13665)
  t1101 = extract<55:48>(v13665)
  t1102 = extract<47:40>(v13665)
  t1103 = extract<39:32>(v13665)
  t1104 = extract<31:24>(v13665)
  t1105 = extract<23:16>(v13665)
  t1106 = extract<15:8>(v13665)
  t1107 = extract<63:56>(v13678)
  t1108 = extract<55:48>(v13678)
  t1109 = extract<47:40>(v13678)
  t1110 = extract<39:32>(v13678)
  t1111 = extract<31:24>(v13678)
  t1112 = extract<23:16>(v13678)
  t1113 = extract<15:8>(v13678)
  t1114 = (extract<31:0>(v13691) | v13536)
  t1115 = (v13693 + extract<31:0>(v13513))
  t1116 = (v13701 + 0x1517)
  t1117 = extract<63:56>(v13977)
  t1118 = extract<55:48>(v13977)
  t1119 = extract<47:40>(v13977)
  t1120 = extract<39:32>(v13977)
  t1121 = extract<31:24>(v13977)
  t1122 = extract<23:16>(v13977)
  t1123 = extract<15:8>(v13977)
  t1124 = extract<63:56>(v14006)
  t1125 = extract<55:48>(v14006)
  t1126 = extract<47:40>(v14006)
  t1127 = extract<39:32>(v14006)
  t1128 = extract<31:24>(v14006)
  t1129 = extract<23:16>(v14006)
  t1130 = extract<15:8>(v14006)
  t1131 = extract<63:56>(v14179)
  t1132 = extract<55:48>(v14179)
  t1133 = extract<47:40>(v14179)
  t1134 = extract<39:32>(v14179)
  t1135 = extract<31:24>(v14179)
  t1136 = extract<23:16>(v14179)
  t1137 = extract<15:8>(v14179)
  t1138 = extract<63:56>(v14195)
  t1139 = extract<55:48>(v14195)
  t1140 = extract<47:40>(v14195)
  t1141 = extract<39:32>(v14195)
  t1142 = extract<31:24>(v14195)
  t1143 = extract<23:16>(v14195)
  t1144 = extract<15:8>(v14195)
  t1145 = extract<63:56>(v14153)
  t1146 = extract<55:48>(v14153)
  t1147 = extract<47:40>(v14153)
  t1148 = extract<39:32>(v14153)
  t1149 = extract<31:24>(v14153)
  t1150 = extract<23:16>(v14153)
  t1151 = extract<15:8>(v14153)
  t1152 = extract<63:56>(v14209)
  t1153 = extract<55:48>(v14209)
  t1154 = extract<47:40>(v14209)
  t1155 = extract<39:32>(v14209)
  t1156 = extract<31:24>(v14209)
  t1157 = extract<23:16>(v14209)
  t1158 = extract<15:8>(v14209)
  t1159 = extract<63:56>(v14187)
  t1160 = extract<55:48>(v14187)
  t1161 = extract<47:40>(v14187)
  t1162 = extract<39:32>(v14187)
  t1163 = extract<31:24>(v14187)
  t1164 = extract<23:16>(v14187)
  t1165 = extract<15:8>(v14187)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e8015b: mov rax, qword ptr [r12]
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

    // 0x180de6ea8: imul rcx, rdx
    rcx = v4538;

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

    // 0x180de6f40: imul rcx, r9
    rcx = v4701;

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

    // 0x180de708d: imul rbx, qword ptr [rbp - 0x48]
    rbx = v5238;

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

    // 0x180de7502: imul rdi, rdx
    rdi = v6592;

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
    rax = t66;

    // 0x180de75ba: add rcx, rax
    rcx = t67;

    // 0x180de75bd: add rsi, qword ptr [rbp - 0xb8]
    rsi = t68;

    // 0x180de75c4: add rsi, rdx
    rsi = t69;

    // 0x180de75c7: add rsi, r8
    rsi = v6845;

    // 0x180de75ca: add rsi, rdi
    rsi = t70;

    // 0x180de75d7: add rax, rsi
    rax = t71;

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
    rax = t72;

    // 0x180de7619: mov r9, r8
    r9 = v6928;

    // 0x180de761f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5689;

    // 0x180de7623: or r8, rdx
    r8 = v6958;

    // 0x180de762a: or r8, rdi
    r8 = v6967;

    // 0x180de762d: imul rax, r8
    rax = v6939;

    // 0x180de7631: add rax, r12
    rax = t73;

    // 0x180de7638: mov rax, qword ptr [rbp - 0x98]
    rax = v3304;

    // 0x180de763f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3343;

    // 0x180de7646: sub rax, rcx
    rax = t74;

    // 0x180de764c: or r9, rdx
    r9 = v7027;

    // 0x180de764f: mov rdx, r9
    rdx = v7034;

    // 0x180de765a: or rdx, rdi
    rdx = v7043;

    // 0x180de7661: imul rax, rdx
    rax = v7019;

    // 0x180de7665: add rax, rcx
    rax = t75;

    // 0x180de7675: mov esi, r14d
    rsi = t76;

    // 0x180de7678: and esi, r12d
    rsi = t77;

    // 0x180de767b: mov ecx, r14d
    rcx = t78;

    // 0x180de767e: and ecx, 0x772cde5
    rcx = t79;

    // 0x180de7684: add ecx, ecx
    rcx = t80;

    // 0x180de7686: lea eax, [r14 + 0xf72cde5]
    rax = t81;

    // 0x180de768d: and eax, r12d
    rax = t82;

    // 0x180de7690: neg ecx
    rcx = t83;

    // 0x180de7692: lea edi, [r14 + rcx]
    rdi = t84;

    // 0x180de7696: add edi, 0xf72cde5
    rdi = t85;

    // 0x180de769c: and edi, r12d
    rdi = t86;

    // 0x180de769f: mov r10, r14
    r10 = v6935;

    // 0x180de76a2: shr r10, 0x1c
    r10 = t87;

    // 0x180de76a6: mov r11d, r10d
    r11 = t88;

    // 0x180de76a9: and r11d, r12d
    r11 = t89;

    // 0x180de76ac: mov rcx, r14
    rcx = v6935;

    // 0x180de76af: shr rcx, 0x1b
    rcx = t90;

    // 0x180de76b3: and ecx, 0x430af87
    rcx = t91;

    // 0x180de76bd: seta dl
    rdx = t92;

    // 0x180de76c2: adc r10d, 0x21857c3
    r10 = t93;

    // 0x180de76c9: mov eax, r10d
    rax = t93;

    // 0x180de76cc: sub eax, ecx
    rax = t94;

    // 0x180de76ce: sub eax, edx
    rax = t95;

    // 0x180de76d0: mov ebx, eax
    rbx = t95;

    // 0x180de76d2: shl rax, 0x1c
    rax = t96;

    // 0x180de76d6: or rdi, rax
    rdi = t97;

    // 0x180de76d9: and ebx, r12d
    rbx = t98;

    // 0x180de76dc: mov rax, r14
    rax = v6935;

    // 0x180de76df: shr rax, 0x38
    rax = t99;

    // 0x180de76e3: mov rsi, r14
    rsi = v6935;

    // 0x180de76e6: shr rsi, 0x37
    rsi = t100;

    // 0x180de76ea: and sil, 0x42
    rsi = t101;

    // 0x180de76ee: and r10d, r12d
    r10 = t102;

    // 0x180de76f4: seta bl
    rbx = t103;

    // 0x180de76f7: add ecx, edx
    rcx = t104;

    // 0x180de76f9: neg ecx
    rcx = t105;

    // 0x180de7701: sete cl
    rcx = t106;

    // 0x180de7704: and dl, cl
    rdx = t107;

    // 0x180de7706: or dl, bl
    rdx = t108;

    // 0x180de7708: or dl, sil
    rdx = t109;

    // 0x180de770e: adc al, 0
    rax = t110;

    // 0x180de7710: sub al, dl
    rax = t111;

    // 0x180de7712: add al, 0x21
    rax = t112;

    // 0x180de7714: movzx eax, al
    rax = t113;

    // 0x180de7717: shl rax, 0x38
    rax = t114;

    // 0x180de7725: and rdi, rcx
    rdi = t115;

    // 0x180de7728: or rdi, rax
    rdi = t116;

    // 0x180de7735: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2796;

    // 0x180de773f: sub rax, rdi
    rax = t117;

    // 0x180de774c: add rcx, rax
    rcx = t118;

    // 0x180de774f: mov rdx, qword ptr [rbp - 8]
    rdx = v5667;

    // 0x180de7753: imul rcx, rdx
    rcx = v7461;

    // 0x180de7757: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3330;

    // 0x180de775e: mov r10, rbx
    r10 = v7475;

    // 0x180de7761: sub r10, rdi
    r10 = t119;

    // 0x180de7764: lea rax, [rcx + rdi]
    rax = t120;

    // 0x180de7768: sub r10, rcx
    r10 = t121;

    // 0x180de776b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6883;

    // 0x180de776f: or r9, rdi
    r9 = v7034;

    // 0x180de7772: imul r10, r9
    r10 = v7489;

    // 0x180de7776: add r10, rax
    r10 = t122;

    // 0x180de7779: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6044;

    // 0x180de777d: add rcx, qword ptr [rbp - 0xa8]
    rcx = t123;

    // 0x180de7784: mov rax, qword ptr [rbp - 0x68]
    rax = v6063;

    // 0x180de7788: imul rax, rdx
    rax = v7528;

    // 0x180de778c: sub rcx, rax
    rcx = t124;

    // 0x180de778f: imul rcx, r9
    rcx = v7534;

    // 0x180de77a4: add r11, rcx
    r11 = t125;

    // 0x180de77b4: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2980;

    // 0x180de77bb: mov rdx, r9
    rdx = v7581;

    // 0x180de77be: sub rdx, rcx
    rdx = t126;

    // 0x180de77cb: add rsi, rdx
    rsi = t127;

    // 0x180de77ce: imul rsi, r8
    rsi = v7595;

    // 0x180de77df: add rdx, rsi
    rdx = t128;

    // 0x180de77e2: mov rax, qword ptr [rbp - 0xa0]
    rax = v3373;

    // 0x180de77e9: sub rax, r14
    rax = t129;

    // 0x180de77ec: imul rax, qword ptr [rbp - 0x30]
    rax = v7627;

    // 0x180de77f1: add rax, r14
    rax = t130;

    // 0x180de7805: mov rax, qword ptr [rbp - 0xe8]
    rax = v3386;

    // 0x180de780c: imul r8, rax
    r8 = t131;

    // 0x180de7814: add r8, rax
    r8 = v7660;

    // 0x180de7817: mov rax, rbx
    rax = v7475;

    // 0x180de781a: mov rsi, rbx
    rsi = v7475;

    // 0x180de781d: shr rsi, 0x1c
    rsi = t132;

    // 0x180de7821: mov edi, r9d
    rdi = t133;

    // 0x180de7824: mov r14, r9
    r14 = v7581;

    // 0x180de7827: shl edi, 0x17
    rdi = t134;

    // 0x180de782a: mov ecx, edi
    rcx = t134;

    // 0x180de782c: lea r9d, [rdi + rsi]
    r9 = t135;

    // 0x180de7830: and edi, esi
    rdi = t136;

    // 0x180de7832: mov ebx, r9d
    rbx = t135;

    // 0x180de7835: sub r9d, edi
    r9 = t137;

    // 0x180de7838: and ebx, r12d
    rbx = t138;

    // 0x180de783b: and r12d, r9d
    r12 = t139;

    // 0x180de783e: shl r9, 0x1c
    r9 = t140;

    // 0x180de7842: mov esi, eax
    rsi = t141;

    // 0x180de7844: and esi, 0xfffffff
    rsi = t142;

    // 0x180de784a: or rsi, r9
    rsi = t143;

    // 0x180de784d: and ecx, 0xf800000
    rcx = t144;

    // 0x180de7853: shr rax, 0x38
    rax = t145;

    // 0x180de7857: shr r14d, 5
    r14 = t146;

    // 0x180de785b: mov edi, r14d
    rdi = t146;

    // 0x180de785e: and dil, al
    rdi = t147;

    // 0x180de7863: adc r14b, al
    r14 = t148;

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
    r14 = t149;

    // 0x180de78c6: and rsi, rax
    rsi = t150;

    // 0x180de78c9: movzx eax, r14b
    rax = t151;

    // 0x180de78cd: shl rax, 0x38
    rax = t152;

    // 0x180de78d1: or rsi, rax
    rsi = t153;

    // 0x180de78de: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3399;

    // 0x180de78e5: imul rax, rcx
    rax = t154;

    // 0x180de78e9: sub rcx, rsi
    rcx = t155;

    // 0x180de78ec: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7964;

    // 0x180de78f1: sub rax, rsi
    rax = t156;

    // 0x180de78f4: sub rax, rcx
    rax = t157;

    // 0x180de78f7: mov r11, qword ptr [rbp - 0x28]
    r11 = v6883;

    // 0x180de78ff: add rax, rcx
    rax = v7972;

    // 0x180de7902: add rax, rsi
    rax = t158;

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
    rcx = t159;

    // 0x180de798f: sub rax, rcx
    rax = t160;

    // 0x180de7992: mov r15, qword ptr [rbp - 0x38]
    r15 = v6105;

    // 0x180de7996: or r14, r15
    r14 = v8158;

    // 0x180de7999: imul rax, r14
    rax = v8150;

    // 0x180de799d: add rdx, rax
    rdx = t161;

    // 0x180de79a0: mov r9, qword ptr [rbp - 0x78]
    r9 = v6306;

    // 0x180de79a4: sub r9, rdx
    r9 = t162;

    // 0x180de79a7: mov rdi, rdx
    rdi = v8171;

    // 0x180de79b4: add rdx, r9
    rdx = t163;

    // 0x180de79b7: add rax, rcx
    rax = t164;

    // 0x180de79be: add rax, rdx
    rax = v8201;

    // 0x180de79c1: add rdx, rdi
    rdx = v8189;

    // 0x180de79c4: sub r13, rdx
    r13 = t165;

    // 0x180de79d1: sub rcx, rax
    rcx = t166;

    // 0x180de79d4: imul rcx, r10
    rcx = v8239;

    // 0x180de79d8: sub r13, rcx
    r13 = t167;

    // 0x180de79e5: add rdx, r13
    rdx = t168;

    // 0x180de79e8: add rcx, rax
    rcx = t169;

    // 0x180de79f5: add rax, rcx
    rax = t170;

    // 0x180de79fc: add rax, rdx
    rax = v8279;

    // 0x180de7a11: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5718;

    // 0x180de7a1b: imul rax, r15
    rax = v8314;

    // 0x180de7a3f: imul rcx, r10
    rcx = v8336;

    // 0x180de7a58: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t171;

    // 0x180de7a6a: add rax, rcx
    rax = t172;

    // 0x180de7a6d: imul rax, qword ptr [rbp - 8]
    rax = v8393;

    // 0x180de7a72: sub rcx, rax
    rcx = t173;

    // 0x180de7a7f: lea rsi, [rcx + rdx]
    rsi = t174;

    // 0x180de7a83: imul rsi, r14
    rsi = v8415;

    // 0x180de7a87: sub rcx, rsi
    rcx = t175;

    // 0x180de7a94: add rdi, rcx
    rdi = t176;

    // 0x180de7a9b: sub rcx, rdi
    rcx = v8421;

    // 0x180de7a9e: add rdx, rcx
    rdx = t177;

    // 0x180de7aa1: imul rdx, r10
    rdx = v8451;

    // 0x180de7aa5: sub rcx, rdx
    rcx = t178;

    // 0x180de7ab2: add r8, rcx
    r8 = t179;

    // 0x180de7ab9: add rax, qword ptr [rbp - 0x100]
    rax = t180;

    // 0x180de7ac0: add rax, rsi
    rax = t181;

    // 0x180de7ac3: add rax, rdi
    rax = v8493;

    // 0x180de7ac6: add rax, rdx
    rax = t182;

    // 0x180de7ac9: add rax, r8
    rax = v8509;

    // 0x180de7ad6: add rcx, rax
    rcx = t183;

    // 0x180de7ad9: add rcx, rbx
    rcx = t184;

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
    rdx = t185;

    // 0x180c21a3e: mov rsi, rdx
    rsi = v8840;

    // 0x180c21a41: mov r8, rdx
    r8 = v8840;

    // 0x180c21a44: xor rsi, rax
    rsi = t186;

    // 0x180c21a47: imul rsi, rax
    rsi = t187;

    // 0x180c21a4b: mov rdx, rsi
    rdx = v8857;

    // 0x180c21a4e: shr rdx, 0x3c
    rdx = t188;

    // 0x180c21a52: mov r9, rsi
    r9 = v8857;

    // 0x180c21a58: shr r9, cl
    r9 = t189;

    // 0x180c21a5b: mov ecx, edx
    rcx = t190;

    // 0x180c21a5d: shr r9, cl
    r9 = t191;

    // 0x180c21a60: xor r9, rsi
    r9 = t192;

    // 0x180c21a63: imul r9, rax
    r9 = t193;

    // 0x180c21a67: mov r10, r9
    r10 = v8898;

    // 0x180c21a74: mov rsi, r8
    rsi = v8848;

    // 0x180c21a77: mov r9, r8
    r9 = v8848;

    // 0x180c21a7a: xor rsi, rax
    rsi = t194;

    // 0x180c21a7d: imul rsi, rax
    rsi = t195;

    // 0x180c21a81: mov rdx, rsi
    rdx = v8917;

    // 0x180c21a84: shr rdx, 0x3c
    rdx = t196;

    // 0x180c21a88: mov r8, rsi
    r8 = v8917;

    // 0x180c21a8e: shr r8, cl
    r8 = t197;

    // 0x180c21a91: mov ecx, edx
    rcx = t198;

    // 0x180c21a93: shr r8, cl
    r8 = t199;

    // 0x180c21a96: xor r8, rsi
    r8 = t200;

    // 0x180c21a99: imul r8, rax
    r8 = t201;

    // 0x180c21a9d: xor r8, r10
    r8 = t202;

    // 0x180c21aaa: xor rax, r8
    rax = t203;

    // 0x180c21abb: mov rsi, r9
    rsi = v8908;

    // 0x180c21ac5: xor rsi, rax
    rsi = t204;

    // 0x180c21ac8: imul rsi, rax
    rsi = t205;

    // 0x180c21acc: mov rdx, rsi
    rdx = v9011;

    // 0x180c21acf: shr rdx, 0x3c
    rdx = t206;

    // 0x180c21ad3: mov r8, rsi
    r8 = v9011;

    // 0x180c21add: shr r8, cl
    r8 = t207;

    // 0x180c21ae0: mov ecx, edx
    rcx = t208;

    // 0x180c21ae2: shr r8, cl
    r8 = t209;

    // 0x180c21ae5: xor r8, rsi
    r8 = t210;

    // 0x180c21ae8: imul r8, rax
    r8 = t211;

    // 0x180c21aec: xor r8, r10
    r8 = t212;

    // 0x180c21b00: xor rax, r8
    rax = t213;

    // 0x180c21b11: mov rsi, r9
    rsi = v8908;

    // 0x180c21b14: xor rsi, rax
    rsi = t214;

    // 0x180c21b17: imul rsi, rax
    rsi = t215;

    // 0x180c21b1b: mov rdx, rsi
    rdx = v9112;

    // 0x180c21b1e: shr rdx, 0x3c
    rdx = t216;

    // 0x180c21b22: mov r15, rsi
    r15 = v9112;

    // 0x180c21b28: shr r15, cl
    r15 = t217;

    // 0x180c21b2b: mov ecx, edx
    rcx = t218;

    // 0x180c21b2d: shr r15, cl
    r15 = t219;

    // 0x180c21b30: xor r15, rsi
    r15 = t220;

    // 0x180c21b33: imul r15, rax
    r15 = t221;

    // 0x180c21b40: xor r15, r10
    r15 = t222;

    // 0x180c21b4f: xor r11, r15
    r11 = t223;

    // 0x180c21b52: sete al
    rax = t224;

    // 0x180c21b59: mov rcx, qword ptr [r13 + 8]
    rcx = v7838;

    // 0x180c21b67: mov r15, rcx
    r15 = v9213;

    // 0x180c21b6a: mov rbx, rcx
    rbx = v9213;

    // 0x180c21b6d: xor r15, r8
    r15 = t225;

    // 0x180c21b70: imul r15, r8
    r15 = t226;

    // 0x180c21b74: mov rsi, r15
    rsi = v9228;

    // 0x180c21b77: shr rsi, 0x3c
    rsi = t227;

    // 0x180c21b81: mov rdx, r15
    rdx = v9228;

    // 0x180c21b86: shr rdx, cl
    rdx = t228;

    // 0x180c21b89: mov ecx, esi
    rcx = t229;

    // 0x180c21b8b: shr rdx, cl
    rdx = t230;

    // 0x180c21b98: mov rsi, rbx
    rsi = v9219;

    // 0x180c21b9b: xor rsi, r14
    rsi = t231;

    // 0x180c21b9e: imul rsi, r14
    rsi = t232;

    // 0x180c21ba2: mov r9, rsi
    r9 = v9290;

    // 0x180c21ba5: shr r9, 0x3c
    r9 = t233;

    // 0x180c21ba9: mov r13, rsi
    r13 = v9290;

    // 0x180c21bae: shr r13, cl
    r13 = t234;

    // 0x180c21bb1: mov ecx, r9d
    rcx = t235;

    // 0x180c21bb4: shr r13, cl
    r13 = t236;

    // 0x180c21bb7: xor rdx, r15
    rdx = t237;

    // 0x180c21bba: imul rdx, r8
    rdx = t238;

    // 0x180c21bbe: xor r13, rsi
    r13 = t239;

    // 0x180c21bc1: imul r13, r14
    r13 = t240;

    // 0x180c21bc5: xor r13, rdx
    r13 = t241;

    // 0x180c21bc8: mov r15, rdx
    r15 = v9331;

    // 0x180c21bd5: mov rdx, rbx
    rdx = v9219;

    // 0x180c21bd8: mov r9, rbx
    r9 = v9219;

    // 0x180c21bdb: xor r9, r8
    r9 = t242;

    // 0x180c21bde: imul r9, r8
    r9 = t243;

    // 0x180c21be2: mov rsi, r9
    rsi = v9368;

    // 0x180c21be5: shr rsi, 0x3c
    rsi = t244;

    // 0x180c21be9: mov r14, r9
    r14 = v9368;

    // 0x180c21bf3: shr r14, cl
    r14 = t245;

    // 0x180c21bf6: mov ecx, esi
    rcx = t246;

    // 0x180c21bf8: shr r14, cl
    r14 = t247;

    // 0x180c21c05: xor rcx, r13
    rcx = t248;

    // 0x180c21c08: xor r14, r9
    r14 = t249;

    // 0x180c21c0b: imul r14, r8
    r14 = t250;

    // 0x180c21c0f: xor r14, r15
    r14 = t251;

    // 0x180c21c12: mov r8, r15
    r8 = v9353;

    // 0x180c21c26: xor rsi, r14
    rsi = t252;

    // 0x180c21c3d: mov rdi, r12
    rdi = v8678;

    // 0x180c21c4a: or rsi, rcx
    rsi = t253;

    // 0x180c21c4d: sete r15b
    r15 = t254;

    // 0x180c21c5b: mov r14, rdx
    r14 = v9357;

    // 0x180c21c5e: mov r12, rdx
    r12 = v9357;

    // 0x180c21c68: xor r14, r9
    r14 = t255;

    // 0x180c21c6b: imul r14, r9
    r14 = t256;

    // 0x180c21c6f: mov rsi, r14
    rsi = v9536;

    // 0x180c21c72: shr rsi, 0x3c
    rsi = t257;

    // 0x180c21c76: mov r13, r14
    r13 = v9536;

    // 0x180c21c7b: shr r13, cl
    r13 = t258;

    // 0x180c21c7e: mov ecx, esi
    rcx = t259;

    // 0x180c21c80: shr r13, cl
    r13 = t260;

    // 0x180c21c83: xor r13, r14
    r13 = t261;

    // 0x180c21c86: imul r13, r9
    r13 = t262;

    // 0x180c21c8a: and r15b, dil
    r15 = t263;

    // 0x180c21c8d: xor r13, r8
    r13 = t264;

    // 0x180c21ca2: sete dl
    rdx = t265;

    // 0x180c21cb2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9083;

    // 0x180c21cb6: or rsi, qword ptr [rbp - 0x28]
    rsi = t266;

    // 0x180c21cbe: mov r8, qword ptr [rbp - 0xf0]
    r8 = v8642;

    // 0x180c21cc5: mov r14, qword ptr [r8 + 0x178]
    r14 = v2057;

    // 0x180c21cd6: imul rdi, r14
    rdi = t267;

    // 0x180c21cde: mov rcx, qword ptr [r8 + 0x38]
    rcx = v7851;

    // 0x180c21ce2: add rcx, rdi
    rcx = t268;

    // 0x180c21cfd: mov rcx, rdx
    rcx = v9611;

    // 0x180c21d00: or rcx, rax
    rcx = v9704;

    // 0x180c21d0a: or r11, rsi
    r11 = t269;

    // 0x180c21d0d: setne al
    rax = t270;

    // 0x180c21d10: or al, bl
    rax = t271;

    // 0x180c21d12: and al, r10b
    rax = t272;

    // 0x180c21d15: movzx edx, al
    rdx = t273;

    // 0x180c21d18: or rdx, rcx
    rdx = v9762;

    // 0x180c21d2c: imul rax, rdx
    rax = t274;

    // 0x180c21d3a: add rcx, rax
    rcx = t275;

    // 0x180c21d3d: imul rcx, qword ptr [r8 + 0xb8]
    rcx = t276;

    // 0x180c21d56: imul rax, qword ptr [rbp - 0x60]
    rax = v9813;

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
    r12 = t277;

    // 0x180c21e00: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8627;

    // 0x180c21e12: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8578;

    // 0x180c21e2a: mov r15, qword ptr [rbp - 0x118]
    r15 = v8640;

    // 0x180c21e31: mov rsi, r15
    rsi = v10022;

    // 0x180c21e4b: imul r11, qword ptr [rbp - 0x18]
    r11 = v10044;

    // 0x180c21e61: mov r8, rax
    r8 = v10052;

    // 0x180c21e80: mov rsi, rax
    rsi = v10052;

    // 0x180c21ea5: add r8, rcx
    r8 = v10186;

    // 0x180c21eba: mov r10, rax
    r10 = v10052;

    // 0x180c21efb: add r10, rax
    r10 = v10324;

    // 0x180c21efe: sub r10, r8
    r10 = v10332;

    // 0x180c21f16: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8695;

    // 0x180c21f2a: imul rax, qword ptr [rbp - 0xc0]
    rax = v10373;

    // 0x180c21f49: mov rdx, r14
    rdx = v9651;

    // 0x180c21f4c: xor r14, rax
    r14 = t278;

    // 0x180c21f4f: imul r14, rax
    r14 = t279;

    // 0x180c21f53: mov rsi, r14
    rsi = v10423;

    // 0x180c21f56: shr rsi, 0x3c
    rsi = t280;

    // 0x180c21f60: mov r9, r14
    r9 = v10423;

    // 0x180c21f65: shr r9, cl
    r9 = t281;

    // 0x180c21f68: mov ecx, esi
    rcx = t282;

    // 0x180c21f6a: shr r9, cl
    r9 = t283;

    // 0x180c21f6d: xor r9, r14
    r9 = t284;

    // 0x180c21f70: imul r9, rax
    r9 = t285;

    // 0x180c21f7e: mov r15, rdx
    r15 = v10414;

    // 0x180c21f81: xor r15, r14
    r15 = t286;

    // 0x180c21f84: imul r15, r14
    r15 = t287;

    // 0x180c21f88: mov rsi, r15
    rsi = v10494;

    // 0x180c21f8b: shr rsi, 0x3c
    rsi = t288;

    // 0x180c21f8f: mov rax, r15
    rax = v10494;

    // 0x180c21f94: shr rax, cl
    rax = t289;

    // 0x180c21f97: mov ecx, esi
    rcx = t290;

    // 0x180c21f99: shr rax, cl
    rax = t291;

    // 0x180c21f9c: xor rax, r15
    rax = t292;

    // 0x180c21f9f: imul rax, r14
    rax = t293;

    // 0x180c21fa3: xor r9, rax
    r9 = t294;

    // 0x180c21fb0: add r12, r9
    r12 = t295;

    // 0x180c21fbd: mov r14, rdx
    r14 = v10414;

    // 0x180c21fc0: xor r14, r9
    r14 = t296;

    // 0x180c21fc3: imul r14, r9
    r14 = t297;

    // 0x180c21fc7: mov rsi, r14
    rsi = v10567;

    // 0x180c21fca: shr rsi, 0x3c
    rsi = t298;

    // 0x180c21fce: mov r15, r14
    r15 = v10567;

    // 0x180c21fd3: shr r15, cl
    r15 = t299;

    // 0x180c21fd6: mov ecx, esi
    rcx = t300;

    // 0x180c21fd8: shr r15, cl
    r15 = t301;

    // 0x180c21fdb: xor r15, r14
    r15 = t302;

    // 0x180c21fde: imul r15, r9
    r15 = t303;

    // 0x180c21fe2: xor r15, rax
    r15 = t304;

    // 0x180c21fef: xor r9, r15
    r9 = t305;

    // 0x180c21ffc: mov r15, rdx
    r15 = v10414;

    // 0x180c22006: xor r15, r14
    r15 = t306;

    // 0x180c22009: imul r15, r14
    r15 = t307;

    // 0x180c2200d: mov rsi, r15
    rsi = v10650;

    // 0x180c22010: shr rsi, 0x3c
    rsi = t308;

    // 0x180c22014: mov r13, r15
    r13 = v10650;

    // 0x180c22019: shr r13, cl
    r13 = t309;

    // 0x180c2201c: mov ecx, esi
    rcx = t310;

    // 0x180c2201e: shr r13, cl
    r13 = t311;

    // 0x180c22021: xor r13, r15
    r13 = t312;

    // 0x180c22024: imul r13, r14
    r13 = t313;

    // 0x180c22028: xor r13, rax
    r13 = t314;

    // 0x180c22035: xor rcx, r13
    rcx = t315;

    // 0x180c2203b: or rcx, r9
    rcx = t316;

    // 0x180c2203e: sete r14b
    r14 = t317;

    // 0x180c2204c: mov r15, rdx
    r15 = v10414;

    // 0x180c2204f: xor r15, r9
    r15 = t318;

    // 0x180c22052: imul r15, r9
    r15 = t319;

    // 0x180c22056: mov rsi, r15
    rsi = v10738;

    // 0x180c22059: shr rsi, 0x3c
    rsi = t320;

    // 0x180c2205d: mov r13, r15
    r13 = v10738;

    // 0x180c22062: shr r13, cl
    r13 = t321;

    // 0x180c22065: mov ecx, esi
    rcx = t322;

    // 0x180c22067: shr r13, cl
    r13 = t323;

    // 0x180c2206a: xor r13, r15
    r13 = t324;

    // 0x180c2206d: imul r13, r9
    r13 = t325;

    // 0x180c22071: xor r13, rax
    r13 = t326;

    // 0x180c22084: sete r9b
    r9 = t327;

    // 0x180c22088: and r9d, r14d
    r9 = t328;

    // 0x180c220a7: mov rsi, rax
    rsi = v10826;

    // 0x180c220aa: xor rsi, rdi
    rsi = v10830;

    // 0x180c220b1: mov r15, rsi
    r15 = v10841;

    // 0x180c220b8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8578;

    // 0x180c220c4: mov r14, rsi
    r14 = v10841;

    // 0x180c220cf: shr r14, cl
    r14 = v10877;

    // 0x180c220d2: imul r9, r12
    r9 = t329;

    // 0x180c220e0: mov r12, rax
    r12 = v10826;

    // 0x180c220e3: xor r12, rdx
    r12 = v10897;

    // 0x180c220ea: mov r13, r12
    r13 = v10908;

    // 0x180c220f1: mov r15, r12
    r15 = v10908;

    // 0x180c2211a: mov rdi, rax
    rdi = v10826;

    // 0x180c2211d: xor rdi, rdx
    rdi = v10970;

    // 0x180c22124: mov rsi, rdi
    rsi = v10981;

    // 0x180c2212b: mov r12, rdi
    r12 = v10981;

    // 0x180c22166: sub r12, r9
    r12 = t330;

    // 0x180c22169: imul r12, qword ptr [rbp - 0x60]
    r12 = v11052;

    // 0x180c2217e: mov r14, rax
    r14 = v10826;

    // 0x180c22181: xor r14, rdi
    r14 = v11073;

    // 0x180c22188: mov rsi, r14
    rsi = v11084;

    // 0x180c2218f: mov r13, r14
    r13 = v11084;

    // 0x180c221a3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8823;

    // 0x180c221bd: lea rcx, [r11 + r8]
    rcx = v10058;

    // 0x180c221da: xor rax, rdx
    rax = v11176;

    // 0x180c221e1: mov rsi, rax
    rsi = v11185;

    // 0x180c221e8: mov rdi, rax
    rdi = v11185;

    // 0x180c221ff: add r12, r9
    r12 = t331;

    // 0x180c22202: sub rdi, r12
    rdi = t332;

    // 0x180c2220f: add r8, rdi
    r8 = t333;

    // 0x180c2221a: add r8, r12
    r8 = v11236;

    // 0x180c2221d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8578;

    // 0x180c22223: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8627;

    // 0x180c22233: sub r9, r8
    r9 = t334;

    // 0x180c2223d: mov r12, rax
    r12 = v11308;

    // 0x180c22245: sete al
    rax = t335;

    // 0x180c22254: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8908;

    // 0x180c2225b: xor rdi, rdx
    rdi = t336;

    // 0x180c2225e: imul rdi, rdx
    rdi = t337;

    // 0x180c22262: mov rsi, rdi
    rsi = v11344;

    // 0x180c22265: shr rsi, 0x3c
    rsi = t338;

    // 0x180c22269: mov r10, rdi
    r10 = v11344;

    // 0x180c2226f: shr r10, cl
    r10 = t339;

    // 0x180c22272: mov ecx, esi
    rcx = t340;

    // 0x180c22274: shr r10, cl
    r10 = t341;

    // 0x180c2227a: mov r15, qword ptr [rbp - 0x58]
    r15 = v9200;

    // 0x180c22281: xor r10, rdi
    r10 = t342;

    // 0x180c22284: imul r10, rdx
    r10 = t343;

    // 0x180c22288: xor r10, qword ptr [rbp - 0xa0]
    r10 = t344;

    // 0x180c2228f: sub r10, r8
    r10 = t345;

    // 0x180c22292: sub r10, r9
    r10 = v11407;

    // 0x180c2229f: add rsi, r10
    rsi = t346;

    // 0x180c222ac: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9357;

    // 0x180c222b3: xor rcx, rdx
    rcx = t347;

    // 0x180c222b6: imul rcx, rdx
    rcx = t348;

    // 0x180c222ba: mov rax, rcx
    rax = v11444;

    // 0x180c222bd: shr rax, 0x3c
    rax = t349;

    // 0x180c222c1: mov r10, rcx
    r10 = v11444;

    // 0x180c222c4: mov rdi, rcx
    rdi = v11444;

    // 0x180c222c7: mov cl, byte ptr [rbp - 0x70]
    rcx = t350;

    // 0x180c222ca: shr r10, cl
    r10 = t351;

    // 0x180c222cd: mov ecx, eax
    rcx = t352;

    // 0x180c222cf: shr r10, cl
    r10 = t353;

    // 0x180c222d2: xor r10, rdi
    r10 = t354;

    // 0x180c222d5: imul r10, rdx
    r10 = t355;

    // 0x180c222d9: xor r10, qword ptr [rbp - 0x128]
    r10 = t356;

    // 0x180c222ec: add rax, r8
    rax = v11277;

    // 0x180c222ef: mov rcx, r10
    rcx = v11491;

    // 0x180c222f2: sub rcx, r8
    rcx = t357;

    // 0x180c222f5: sub rcx, r9
    rcx = v11525;

    // 0x180c222f8: sub rcx, rsi
    rcx = v11533;

    // 0x180c22305: sub rdx, rax
    rdx = t358;

    // 0x180c22310: sub rcx, rdx
    rcx = v11541;

    // 0x180c2231d: add rsi, rcx
    rsi = t359;

    // 0x180c22320: add rax, qword ptr [rbp - 0x108]
    rax = t360;

    // 0x180c22327: add rax, rdx
    rax = v11581;

    // 0x180c22334: add rcx, rax
    rcx = t361;

    // 0x180c2233f: add rcx, rsi
    rcx = v11599;

    // 0x180c2234f: mov rax, r15
    rax = v11382;

    // 0x180c22352: mov r8, r15
    r8 = v11382;

    // 0x180c22355: or rax, r11
    rax = v11632;

    // 0x180c22358: imul rax, qword ptr [rbp - 0x80]
    rax = v9672;

    // 0x180c22367: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t362;

    // 0x180c22373: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9655;

    // 0x180c22377: add rcx, qword ptr [rbp - 0xd0]
    rcx = t363;

    // 0x180c2237e: sub rcx, rax
    rcx = t364;

    // 0x180c22381: add rax, rdx
    rax = t365;

    // 0x180c22384: mov r10, qword ptr [rbp - 0xe0]
    r10 = v9719;

    // 0x180c2238f: add rcx, rax
    rcx = v11689;

    // 0x180c22396: mov al, byte ptr [rbp - 0x68]
    rax = t366;

    // 0x180c22399: or al, byte ptr [rbp - 0x88]
    rax = t367;

    // 0x180c2239f: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9851;

    // 0x180c223a6: sub rdx, r13
    rdx = v11731;

    // 0x180c223af: or rcx, r14
    rcx = v11169;

    // 0x180c223b2: mov rax, rcx
    rax = v11750;

    // 0x180c223b5: mov r9, rcx
    r9 = v11750;

    // 0x180c223c3: mov r15, qword ptr [rbp - 0x78]
    r15 = v9877;

    // 0x180c223c7: mov rsi, r15
    rsi = v11776;

    // 0x180c223ca: sub rsi, r13
    rsi = v11778;

    // 0x180c223cd: sub rsi, rax
    rsi = v11780;

    // 0x180c223d0: sub rdx, rax
    rdx = v11733;

    // 0x180c223d3: add rax, r13
    rax = v11163;

    // 0x180c223d6: mov rcx, rsi
    rcx = v11788;

    // 0x180c223d9: mov r14, r12
    r14 = v11314;

    // 0x180c223e0: add rax, rcx
    rax = v11816;

    // 0x180c223e3: sub rdx, rcx
    rdx = v11796;

    // 0x180c223e6: sub rsi, rcx
    rsi = v11788;

    // 0x180c223e9: mov rcx, rdx
    rcx = v11828;

    // 0x180c223f0: add rax, rcx
    rax = v11846;

    // 0x180c223f3: sub rsi, rcx
    rsi = v11836;

    // 0x180c223fa: add rsi, rax
    rsi = v11850;

    // 0x180c22404: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9929;

    // 0x180c22408: mov r12, qword ptr [rbp - 0x90]
    r12 = v9864;

    // 0x180c2240f: sub r12, rdx
    r12 = t368;

    // 0x180c22412: mov rax, r9
    rax = v11759;

    // 0x180c22423: mov rdi, rbx
    rdi = v11285;

    // 0x180c22429: add rdx, rax
    rdx = v11889;

    // 0x180c2242c: sub rcx, rdx
    rcx = t369;

    // 0x180c22439: add rbx, rcx
    rbx = t370;

    // 0x180c22444: add rax, rbx
    rax = v11944;

    // 0x180c22447: sub r12, rax
    r12 = v11893;

    // 0x180c2244a: mov r9, qword ptr [rbp - 0x98]
    r9 = v9903;

    // 0x180c22451: mov eax, r9d
    rax = t371;

    // 0x180c22454: sub rax, rdx
    rax = t372;

    // 0x180c22457: sub rax, rbx
    rax = v11980;

    // 0x180c2245a: add rbx, rdx
    rbx = v11918;

    // 0x180c2245d: mov rcx, r8
    rcx = v11641;

    // 0x180c22464: sub rax, r12
    rax = v11988;

    // 0x180c22467: add rbx, r12
    rbx = v11996;

    // 0x180c2246e: add rbx, rax
    rbx = v12018;

    // 0x180c22478: mov rax, r15
    rax = v11776;

    // 0x180c2247b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9955;

    // 0x180c22482: sub rax, r8
    rax = t373;

    // 0x180c22485: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9159;

    // 0x180c22489: mov r15, rdx
    r15 = v12061;

    // 0x180c2248c: or r15, r14
    r15 = v12063;

    // 0x180c2248f: or r15, r10
    r15 = v12065;

    // 0x180c22492: mov rbx, qword ptr [rbp - 0x40]
    rbx = v11169;

    // 0x180c22496: or r15, rbx
    r15 = v12072;

    // 0x180c22499: or r15, rcx
    r15 = v12081;

    // 0x180c2249c: mov r14, rcx
    r14 = v12004;

    // 0x180c224a3: imul r15, rax
    r15 = v12053;

    // 0x180c224a7: add r15, r8
    r15 = t374;

    // 0x180c224bb: imul rax, r9
    rax = t375;

    // 0x180c224c5: lea ecx, [rax + rdi]
    rcx = t376;

    // 0x180c224c8: add ecx, 0xedbe6bf1
    rcx = t377;

    // 0x180c224ce: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9890;

    // 0x180c224d5: sub r8, rcx
    r8 = t378;

    // 0x180c224d8: or r11, r10
    r11 = v11632;

    // 0x180c224db: or r11, r14
    r11 = v12166;

    // 0x180c224de: imul r11, r8
    r11 = v12158;

    // 0x180c224e2: add r11, rcx
    r11 = t379;

    // 0x180c224f3: imul rdi, r9
    rdi = t380;

    // 0x180c224f7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9764;

    // 0x180c224fe: imul rdi, rcx
    rdi = t381;

    // 0x180c22502: add rdi, rax
    rdi = t382;

    // 0x180c22516: imul rax, rcx
    rax = t383;

    // 0x180c22524: add rsi, rax
    rsi = t384;

    // 0x180c22531: imul rax, qword ptr [rbp - 0xc8]
    rax = t385;

    // 0x180c22539: imul rax, rcx
    rax = t386;

    // 0x180c2253d: mov rdi, rax
    rdi = v12256;

    // 0x180c22540: mov rax, rbx
    rax = v12079;

    // 0x180c22543: or rax, rdx
    rax = v12061;

    // 0x180c22546: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9942;

    // 0x180c2256a: add rdx, rcx
    rdx = v12271;

    // 0x180c22571: mov r15, r14
    r15 = v12285;

    // 0x180c22574: sub r15, rcx
    r15 = v12308;

    // 0x180c2257e: add rdi, qword ptr [rbp - 0xd8]
    rdi = t387;

    // 0x180c22589: imul rsi, qword ptr [rbp - 0xd0]
    rsi = t388;

    // 0x180c225d4: mov rax, r13
    rax = v11163;

    // 0x180c225e4: mov r9, r13
    r9 = v11163;

    // 0x180c2261a: mov rdi, r13
    rdi = v11163;

    // 0x180c22621: mov r11, r13
    r11 = v11163;

    // 0x180c22696: mov rax, rcx
    rax = v12722;

    // 0x180c2269c: mov rdi, rax
    rdi = v12733;

    // 0x180c226b3: mov rax, rsi
    rax = v12715;

    // 0x180c226cb: mov rdi, rax
    rdi = v12761;

    // 0x180c2271e: add r8, r15
    r8 = v12931;

    // 0x180c22729: mov rax, qword ptr [rbp - 0x10]
    rax = v12289;

    // 0x180c2272d: add rax, r8
    rax = v12961;

    // 0x180c22730: sub r14, r8
    r14 = v12285;

    // 0x180c22733: mov rcx, r14
    rcx = v12975;

    // 0x180c2273f: add rax, rcx
    rax = v12985;

    // 0x180c22750: mov rax, qword ptr [rbp - 0x30]
    rax = v9929;

    // 0x180c22754: and rax, rsi
    rax = t389;

    // 0x180c2278a: mov r11, r13
    r11 = v11163;

    // 0x180c227c1: mov r10, r13
    r10 = v11163;

    // 0x180c227fc: mov r11, qword ptr [rbp - 0xc0]
    r11 = v10393;

    // 0x180c22803: mov r15, qword ptr [rbp - 0xd8]
    r15 = v8908;

    // 0x180c22829: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9929;

    // 0x180c2282d: mov rax, rcx
    rax = v13359;

    // 0x180c22830: shr rax, 0x21
    rax = t390;

    // 0x180c22834: imul eax, edi
    rax = t391;

    // 0x180c2284a: imul rsi, qword ptr [rbp - 0x78]
    rsi = t392;

    // 0x180c22853: imul ecx, edi
    rcx = t393;

    // 0x180c22856: add ecx, eax
    rcx = t394;

    // 0x180c22858: shl rcx, 0x21
    rcx = t395;

    // 0x180c2285c: add rcx, rsi
    rcx = t396;

    // 0x180c2285f: lea edx, [rcx - 0x429009]
    rdx = t397;

    // 0x180c22865: and edx, ebx
    rdx = t398;

    // 0x180c22867: mov rax, rcx
    rax = v13430;

    // 0x180c2286a: mov r9, rcx
    r9 = v13430;

    // 0x180c2286d: shr rax, 0x18
    rax = t399;

    // 0x180c22879: setb cl
    rcx = t400;

    // 0x180c2287c: add eax, ecx
    rax = t401;

    // 0x180c22883: lea edi, [rax + rsi]
    rdi = t402;

    // 0x180c22886: and ebx, edi
    rbx = t403;

    // 0x180c22888: shl rdi, 0x18
    rdi = t404;

    // 0x180c2288c: or rdx, rdi
    rdx = t405;

    // 0x180c2288f: shr r9, 0x30
    r9 = t406;

    // 0x180c2289a: sete dil
    rdi = t407;

    // 0x180c2289e: and edi, ecx
    rdi = t408;

    // 0x180c228a4: mov r12, qword ptr [rbp - 0xf0]
    r12 = v8642;

    // 0x180c228ab: mov rbx, qword ptr [rbp - 0x70]
    rbx = v11611;

    // 0x180c228b3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11703;

    // 0x180c228bc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11870;

    // 0x180c228c8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12030;

    // 0x180c228d7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12112;

    // 0x180c228e6: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9798;

    // 0x180c228f5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12184;

    // 0x180c22901: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12215;

    // 0x180c22910: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v12348;

    // 0x180c2291f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12329;

    // 0x180c2292b: setb al
    rax = t409;

    // 0x180c2292e: or eax, edi
    rax = t410;

    // 0x180c22930: add eax, r9d
    rax = t411;

    // 0x180c22933: add eax, 0x1517
    rax = t412;

    // 0x180c22938: and rdx, r11
    rdx = t413;

    // 0x180c2293b: add rdx, qword ptr [rbp - 0x98]
    rdx = v13719;

    // 0x180c22942: shl rax, 0x30
    rax = t414;

    // 0x180c22946: add rdx, rax
    rdx = t415;

    // 0x180c22949: sub rdx, r8
    rdx = v13741;

    // 0x180c2294c: mov rax, qword ptr [rbp - 0x80]
    rax = v12985;

    // 0x180c22950: sub rdx, rax
    rdx = v13749;

    // 0x180c22953: sub r14, rax
    r14 = v12975;

    // 0x180c22956: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9704;

    // 0x180c22961: mov rax, qword ptr [rbp - 0x10]
    rax = v13000;

    // 0x180c22965: add rax, rdx
    rax = v13777;

    // 0x180c22968: sub r14, rdx
    r14 = v13767;

    // 0x180c2296b: mov r8, qword ptr [rbp - 0x100]
    r8 = v9611;

    // 0x180c22976: add r14, rax
    r14 = v13783;

    // 0x180c22992: imul r11, qword ptr [rbp - 0x60]
    r11 = v13826;

    // 0x180c229a9: sub r11, rax
    r11 = v13834;

    // 0x180c229b9: mov r9, qword ptr [rbp - 0x18]
    r9 = v11814;

    // 0x180c229c1: sub r11, rcx
    r11 = v13852;

    // 0x180c229d1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v12004;

    // 0x180c229d9: or rsi, r9
    rsi = v13870;

    // 0x180c229dc: mov r9, qword ptr [rbp - 0xe8]
    r9 = v10414;

    // 0x180c229e3: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9916;

    // 0x180c229ea: sub r9, r10
    r9 = t416;

    // 0x180c229ed: mov r15, qword ptr [rbp - 0xa0]
    r15 = v11750;

    // 0x180c229f8: mov r14, qword ptr [rbp - 0x38]
    r14 = v11656;

    // 0x180c229fc: sub r14, r10
    r14 = t417;

    // 0x180c229ff: sub r14, r15
    r14 = v13927;

    // 0x180c22a06: lea rsi, [r15 + r10]
    rsi = v13909;

    // 0x180c22a0a: sub r9, r15
    r9 = v13911;

    // 0x180c22a0d: add rsi, r14
    rsi = v13947;

    // 0x180c22a10: sub r9, r14
    r9 = v13949;

    // 0x180c22a1b: add r9, rsi
    r9 = v13957;

    // 0x180c22a30: add rsi, qword ptr [rbp - 0x108]
    rsi = t418;

    // 0x180c22a37: add rsi, qword ptr [rbp - 0x48]
    rsi = t419;

    // 0x180c22a43: sub r11, rdx
    r11 = v13876;

    // 0x180c22a57: sub r11, rsi
    r11 = v14025;

    // 0x180c22a6b: add rax, qword ptr [rbp - 0x140]
    rax = v9819;

    // 0x180c22a72: add rax, rcx
    rax = v14069;

    // 0x180c22a75: add rax, rdx
    rax = v14077;

    // 0x180c22a78: add rax, rsi
    rax = v14085;

    // 0x180c22a7b: add rax, rdi
    rax = v14093;

    // 0x180c22a8b: add rcx, rbx
    rcx = t420;

    // 0x180c22a95: pop rbp
    rbp = v8551;

    // 0x1803abaf8: mov rsp, r12
    rsp = v13559;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7838;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13574;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13587;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13600;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13613;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13626;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13639;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13652;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13665;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13678;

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
    rax = v13805;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13977;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v14167;

    // 0x18019f210: mov r8, rcx
    r8 = v14167;

    // 0x18019f217: mov r14, r8
    r14 = v14305;

    // 0x18019f21e: mov rcx, r8
    rcx = v14305;

    // 0x18019f228: mov rsi, rdx
    rsi = v14169;

    // 0x18019f22b: xor r14, r8
    r14 = v14327;

    // 0x18019f232: xor r14, rdi
    r14 = v14343;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f2a1: xor r8, rdi
    r8 = v14414;

    // 0x18019f2a4: xor r8, rax
    r8 = v14416;

    // 0x18019f2b1: imul rax, r14
    rax = 0x0;

    // 0x18019f2bc: sub r9, rax
    r9 = v14436;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t421;
    *(uint8_t*)0x7fff001fee4e = t422;
    *(uint8_t*)0x7fff001fee4d = t423;
    *(uint8_t*)0x7fff001fee4c = t424;
    *(uint8_t*)0x7fff001fee4b = t425;
    *(uint8_t*)0x7fff001fee4a = t426;
    *(uint8_t*)0x7fff001fee49 = t427;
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
    *(uint8_t*)0x7fff001fee7f = t428;
    *(uint8_t*)0x7fff001fee7e = t429;
    *(uint8_t*)0x7fff001fee7d = t430;
    *(uint8_t*)0x7fff001fee7c = t431;
    *(uint8_t*)0x7fff001fee7b = t432;
    *(uint8_t*)0x7fff001fee7a = t433;
    *(uint8_t*)0x7fff001fee79 = t434;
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
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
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
    *(uint8_t*)0x7fff001feebf = t442;
    *(uint8_t*)0x7fff001feebe = t443;
    *(uint8_t*)0x7fff001feebd = t444;
    *(uint8_t*)0x7fff001feebc = t445;
    *(uint8_t*)0x7fff001feebb = t446;
    *(uint8_t*)0x7fff001feeba = t447;
    *(uint8_t*)0x7fff001feeb9 = t448;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t449;
    *(uint8_t*)0x7fff001feec6 = t450;
    *(uint8_t*)0x7fff001feec5 = t451;
    *(uint8_t*)0x7fff001feec4 = t452;
    *(uint8_t*)0x7fff001feec3 = t453;
    *(uint8_t*)0x7fff001feec2 = t454;
    *(uint8_t*)0x7fff001feec1 = t455;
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
    *(uint8_t*)0x7fff001feee7 = t456;
    *(uint8_t*)0x7fff001feee6 = t457;
    *(uint8_t*)0x7fff001feee5 = t458;
    *(uint8_t*)0x7fff001feee4 = t459;
    *(uint8_t*)0x7fff001feee3 = t460;
    *(uint8_t*)0x7fff001feee2 = t461;
    *(uint8_t*)0x7fff001feee1 = t462;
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
    *(uint8_t*)0x7fff001feeff = t463;
    *(uint8_t*)0x7fff001feefe = t464;
    *(uint8_t*)0x7fff001feefd = t465;
    *(uint8_t*)0x7fff001feefc = t466;
    *(uint8_t*)0x7fff001feefb = t467;
    *(uint8_t*)0x7fff001feefa = t468;
    *(uint8_t*)0x7fff001feef9 = t469;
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
    *(uint8_t*)0x7fff001fef0f = t470;
    *(uint8_t*)0x7fff001fef0e = t471;
    *(uint8_t*)0x7fff001fef0d = t472;
    *(uint8_t*)0x7fff001fef0c = t473;
    *(uint8_t*)0x7fff001fef0b = t474;
    *(uint8_t*)0x7fff001fef0a = t475;
    *(uint8_t*)0x7fff001fef09 = t476;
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
    *(uint8_t*)0x7fff001fef37 = t477;
    *(uint8_t*)0x7fff001fef36 = t478;
    *(uint8_t*)0x7fff001fef35 = t479;
    *(uint8_t*)0x7fff001fef34 = t480;
    *(uint8_t*)0x7fff001fef33 = t481;
    *(uint8_t*)0x7fff001fef32 = t482;
    *(uint8_t*)0x7fff001fef31 = t483;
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
    *(uint8_t*)0x7fff001fef67 = t484;
    *(uint8_t*)0x7fff001fef66 = t485;
    *(uint8_t*)0x7fff001fef65 = t486;
    *(uint8_t*)0x7fff001fef64 = t487;
    *(uint8_t*)0x7fff001fef63 = t488;
    *(uint8_t*)0x7fff001fef62 = t489;
    *(uint8_t*)0x7fff001fef61 = t490;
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
    *(uint8_t*)0x7fff001fef7f = t491;
    *(uint8_t*)0x7fff001fef7e = t492;
    *(uint8_t*)0x7fff001fef7d = t493;
    *(uint8_t*)0x7fff001fef7c = t494;
    *(uint8_t*)0x7fff001fef7b = t495;
    *(uint8_t*)0x7fff001fef7a = t496;
    *(uint8_t*)0x7fff001fef79 = t497;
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
    *(uint8_t*)0x7fff001fefbf = t498;
    *(uint8_t*)0x7fff001fefbe = t499;
    *(uint8_t*)0x7fff001fefbd = t500;
    *(uint8_t*)0x7fff001fefbc = t501;
    *(uint8_t*)0x7fff001fefbb = t502;
    *(uint8_t*)0x7fff001fefba = t503;
    *(uint8_t*)0x7fff001fefb9 = t504;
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

    // 0x1803e626c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e8016c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e8017d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180de6873: push rbp
    *(uint8_t*)0x7fff001fee37 = t498;
    *(uint8_t*)0x7fff001fee36 = t499;
    *(uint8_t*)0x7fff001fee35 = t500;
    *(uint8_t*)0x7fff001fee34 = t501;
    *(uint8_t*)0x7fff001fee33 = t502;
    *(uint8_t*)0x7fff001fee32 = t503;
    *(uint8_t*)0x7fff001fee31 = t504;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180de68ad: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5cf28d6276173fc9;

    // 0x180de68c1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5cf28d6276173fca;

    // 0x180de68cf: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x180de691f: mov ecx, edx
    *(bytes<0>*)<sym> = t505;

    // 0x180de6954: mov ecx, edx
    *(bytes<0>*)<sym> = t506;

    // 0x180de6983: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t507;
    *(uint8_t*)0x7fff001fed86 = t508;
    *(uint8_t*)0x7fff001fed85 = t509;
    *(uint8_t*)0x7fff001fed84 = t510;
    *(uint8_t*)0x7fff001fed83 = t511;
    *(uint8_t*)0x7fff001fed82 = t512;
    *(uint8_t*)0x7fff001fed81 = t513;
    *(uint64_t*)0x7fff001fed80 = v2980;

    // 0x180de69a6: mov ecx, edx
    *(bytes<0>*)<sym> = t514;

    // 0x180de69b5: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t515;
    *(uint8_t*)0x7fff001fee1e = t516;
    *(uint8_t*)0x7fff001fee1d = t517;
    *(uint8_t*)0x7fff001fee1c = t518;
    *(uint8_t*)0x7fff001fee1b = t519;
    *(uint8_t*)0x7fff001fee1a = t520;
    *(uint8_t*)0x7fff001fee19 = t521;
    *(uint64_t*)0x7fff001fee18 = v3041;

    // 0x180de69f2: mov ecx, edx
    *(bytes<0>*)<sym> = t522;

    // 0x180de6a0b: cmp r9, rcx
    *(bytes<0>*)<sym> = t523;

    // 0x180de6a12: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3241;

    // 0x180de6a21: and edx, esi
    *(bytes<0>*)<sym> = t524;

    // 0x180de6a23: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t525;
    *(uint8_t*)0x7fff001fed76 = t526;
    *(uint8_t*)0x7fff001fed75 = t527;
    *(uint8_t*)0x7fff001fed74 = t528;
    *(uint8_t*)0x7fff001fed73 = t529;
    *(uint8_t*)0x7fff001fed72 = t530;
    *(uint8_t*)0x7fff001fed71 = t531;
    *(uint64_t*)0x7fff001fed70 = v3259;

    // 0x180de6a3d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t532;
    *(uint8_t*)0x7fff001fed36 = t533;
    *(uint8_t*)0x7fff001fed35 = t534;
    *(uint8_t*)0x7fff001fed34 = t535;
    *(uint8_t*)0x7fff001fed33 = t536;
    *(uint8_t*)0x7fff001fed32 = t537;
    *(uint8_t*)0x7fff001fed31 = t538;
    *(uint64_t*)0x7fff001fed30 = v3283;

    // 0x180de6a52: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t539;
    *(uint8_t*)0x7fff001fed9e = t540;
    *(uint8_t*)0x7fff001fed9d = t541;
    *(uint8_t*)0x7fff001fed9c = t542;
    *(uint8_t*)0x7fff001fed9b = t543;
    *(uint8_t*)0x7fff001fed9a = t544;
    *(uint8_t*)0x7fff001fed99 = t545;
    *(uint64_t*)0x7fff001fed98 = v3304;

    // 0x180de6a5e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t546;
    *(uint8_t*)0x7fff001fed56 = t547;
    *(uint8_t*)0x7fff001fed55 = t548;
    *(uint8_t*)0x7fff001fed54 = t549;
    *(uint8_t*)0x7fff001fed53 = t550;
    *(uint8_t*)0x7fff001fed52 = t551;
    *(uint8_t*)0x7fff001fed51 = t552;
    *(uint64_t*)0x7fff001fed50 = v3317;

    // 0x180de6a6a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t553;
    *(uint8_t*)0x7fff001fed46 = t554;
    *(uint8_t*)0x7fff001fed45 = t555;
    *(uint8_t*)0x7fff001fed44 = t556;
    *(uint8_t*)0x7fff001fed43 = t557;
    *(uint8_t*)0x7fff001fed42 = t558;
    *(uint8_t*)0x7fff001fed41 = t559;
    *(uint64_t*)0x7fff001fed40 = v3330;

    // 0x180de6a79: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t560;
    *(uint8_t*)0x7fff001fed8e = t561;
    *(uint8_t*)0x7fff001fed8d = t562;
    *(uint8_t*)0x7fff001fed8c = t563;
    *(uint8_t*)0x7fff001fed8b = t564;
    *(uint8_t*)0x7fff001fed8a = t565;
    *(uint8_t*)0x7fff001fed89 = t566;
    *(uint64_t*)0x7fff001fed88 = v3343;

    // 0x180de6a98: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t567;
    *(uint8_t*)0x7fff001fee26 = t568;
    *(uint8_t*)0x7fff001fee25 = t569;
    *(uint8_t*)0x7fff001fee24 = t570;
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee22 = t572;
    *(uint8_t*)0x7fff001fee21 = t573;
    *(uint64_t*)0x7fff001fee20 = v3360;

    // 0x180de6aa4: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3373;

    // 0x180de6ab3: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t574;
    *(uint8_t*)0x7fff001fed4e = t575;
    *(uint8_t*)0x7fff001fed4d = t576;
    *(uint8_t*)0x7fff001fed4c = t577;
    *(uint8_t*)0x7fff001fed4b = t578;
    *(uint8_t*)0x7fff001fed4a = t579;
    *(uint8_t*)0x7fff001fed49 = t580;
    *(uint64_t*)0x7fff001fed48 = v3386;

    // 0x180de6ac2: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t581;
    *(uint8_t*)0x7fff001fed3e = t582;
    *(uint8_t*)0x7fff001fed3d = t583;
    *(uint8_t*)0x7fff001fed3c = t584;
    *(uint8_t*)0x7fff001fed3b = t585;
    *(uint8_t*)0x7fff001fed3a = t586;
    *(uint8_t*)0x7fff001fed39 = t587;
    *(uint64_t*)0x7fff001fed38 = v3399;

    // 0x180de6ad1: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x180de6ae7: mov qword ptr [r8 + rax], rsi
    *(uint8_t*)0x7fff001fed27 = t588;
    *(uint8_t*)0x7fff001fed26 = t589;
    *(uint8_t*)0x7fff001fed25 = t590;
    *(uint8_t*)0x7fff001fed24 = t591;
    *(uint8_t*)0x7fff001fed23 = t592;
    *(uint8_t*)0x7fff001fed22 = t593;
    *(uint8_t*)0x7fff001fed21 = t594;
    *(uint64_t*)0x7fff001fed20 = v3356;

    // 0x180de6b23: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fed27 = t595;
    *(uint8_t*)0x7fff001fed26 = t596;
    *(uint8_t*)0x7fff001fed25 = t597;
    *(uint8_t*)0x7fff001fed24 = t598;
    *(uint8_t*)0x7fff001fed23 = t599;
    *(uint8_t*)0x7fff001fed22 = t600;
    *(uint8_t*)0x7fff001fed21 = t601;
    *(uint64_t*)0x7fff001fed20 = v3358;

    // 0x180de6b5b: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fed27 = t581;
    *(uint8_t*)0x7fff001fed26 = t582;
    *(uint8_t*)0x7fff001fed25 = t583;
    *(uint8_t*)0x7fff001fed24 = t584;
    *(uint8_t*)0x7fff001fed23 = t585;
    *(uint8_t*)0x7fff001fed22 = t586;
    *(uint8_t*)0x7fff001fed21 = t587;
    *(uint64_t*)0x7fff001fed20 = v3399;

    // 0x180de6b93: mov qword ptr [rsi + rax], r11
    *(uint64_t*)0x7fff001fed20 = v3373;

    // 0x180de6bcb: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001fed27 = t574;
    *(uint8_t*)0x7fff001fed26 = t575;
    *(uint8_t*)0x7fff001fed25 = t576;
    *(uint8_t*)0x7fff001fed24 = t577;
    *(uint8_t*)0x7fff001fed23 = t578;
    *(uint8_t*)0x7fff001fed22 = t579;
    *(uint8_t*)0x7fff001fed21 = t580;
    *(uint64_t*)0x7fff001fed20 = v3386;

    // 0x180de6c03: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fed27 = t539;
    *(uint8_t*)0x7fff001fed26 = t540;
    *(uint8_t*)0x7fff001fed25 = t541;
    *(uint8_t*)0x7fff001fed24 = t542;
    *(uint8_t*)0x7fff001fed23 = t543;
    *(uint8_t*)0x7fff001fed22 = t544;
    *(uint8_t*)0x7fff001fed21 = t545;
    *(uint64_t*)0x7fff001fed20 = v3304;

    // 0x180de6c3b: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fed27 = t602;
    *(uint8_t*)0x7fff001fed26 = t603;
    *(uint8_t*)0x7fff001fed25 = t604;
    *(uint8_t*)0x7fff001fed24 = t605;
    *(uint8_t*)0x7fff001fed23 = t606;
    *(uint8_t*)0x7fff001fed22 = t607;
    *(uint8_t*)0x7fff001fed21 = t608;
    *(uint64_t*)0x7fff001fed20 = v3425;

    // 0x180de6c4c: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2853;

    // 0x180de6c63: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x180de6c7f: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed27 = t609;
    *(uint8_t*)0x7fff001fed26 = t610;
    *(uint8_t*)0x7fff001fed25 = t611;
    *(uint8_t*)0x7fff001fed24 = t612;
    *(uint8_t*)0x7fff001fed23 = t613;
    *(uint8_t*)0x7fff001fed22 = t614;
    *(uint8_t*)0x7fff001fed21 = t615;
    *(uint64_t*)0x7fff001fed20 = v3887;

    // 0x180de6cef: movups xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x180de6d4f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4050;

    // 0x180de6d7e: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4110;

    // 0x180de6dfb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x305f96004a3a86a0;

    // 0x180de6e08: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4345;

    // 0x180de6e13: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4241;

    // 0x180de6e28: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcb27843780eadc6;

    // 0x180de6e49: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v4399;

    // 0x180de6e50: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4457;

    // 0x180de6e75: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1a727beda131804;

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
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v5250;

    // 0x180de710c: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed20 = 0xf1e70d10;

    // 0x180de717e: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5518;

    // 0x180de71ad: mov ecx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x180de71ce: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t617;
    *(uint8_t*)0x7fff001fedb6 = t618;
    *(uint8_t*)0x7fff001fedb5 = t619;
    *(uint8_t*)0x7fff001fedb4 = t620;
    *(uint8_t*)0x7fff001fedb3 = t621;
    *(uint8_t*)0x7fff001fedb2 = t622;
    *(uint8_t*)0x7fff001fedb1 = t623;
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
    *(uint8_t*)0x7fff001fee1f = t624;
    *(uint8_t*)0x7fff001fee1e = t625;
    *(uint8_t*)0x7fff001fee1d = t626;
    *(uint8_t*)0x7fff001fee1c = t627;
    *(uint8_t*)0x7fff001fee1b = t628;
    *(uint8_t*)0x7fff001fee1a = t629;
    *(uint8_t*)0x7fff001fee19 = t630;
    *(uint64_t*)0x7fff001fee18 = v6120;

    // 0x180de73c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x56db4e9496879da9;

    // 0x180de73db: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v6233;

    // 0x180de7411: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v6306;

    // 0x180de74fe: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6600;

    // 0x180de754d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3274983f4eca9657;

    // 0x180de75e4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t631;
    *(uint8_t*)0x7fff001fedee = t632;
    *(uint8_t*)0x7fff001feded = t633;
    *(uint8_t*)0x7fff001fedec = t634;
    *(uint8_t*)0x7fff001fedeb = t635;
    *(uint8_t*)0x7fff001fedea = t636;
    *(uint8_t*)0x7fff001fede9 = t637;
    *(uint64_t*)0x7fff001fede8 = v6885;

    // 0x180de7626: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6883;

    // 0x180de7634: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t638;
    *(uint8_t*)0x7fff001fee1e = t639;
    *(uint8_t*)0x7fff001fee1d = t640;
    *(uint8_t*)0x7fff001fee1c = t641;
    *(uint8_t*)0x7fff001fee1b = t642;
    *(uint8_t*)0x7fff001fee1a = t643;
    *(uint8_t*)0x7fff001fee19 = t644;
    *(uint64_t*)0x7fff001fee18 = v6996;

    // 0x180de7656: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7043;

    // 0x180de765d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7061;

    // 0x180de7668: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t645;
    *(uint8_t*)0x7fff001fed9e = t646;
    *(uint8_t*)0x7fff001fed9d = t647;
    *(uint8_t*)0x7fff001fed9c = t648;
    *(uint8_t*)0x7fff001fed9b = t649;
    *(uint8_t*)0x7fff001fed9a = t650;
    *(uint8_t*)0x7fff001fed99 = t651;
    *(uint64_t*)0x7fff001fed98 = v7083;

    // 0x180de7675: mov esi, r14d
    *(bytes<0>*)<sym> = t652;

    // 0x180de7678: and esi, r12d
    *(bytes<0>*)<sym> = t653;

    // 0x180de767b: mov ecx, r14d
    *(bytes<0>*)<sym> = t652;

    // 0x180de767e: and ecx, 0x772cde5
    *(bytes<0>*)<sym> = t654;

    // 0x180de7684: add ecx, ecx
    *(bytes<0>*)<sym> = t655;

    // 0x180de7686: lea eax, [r14 + 0xf72cde5]
    *(bytes<0>*)<sym> = t656;

    // 0x180de768d: and eax, r12d
    *(bytes<0>*)<sym> = t657;

    // 0x180de7690: neg ecx
    *(bytes<0>*)<sym> = t658;

    // 0x180de7692: lea edi, [r14 + rcx]
    *(bytes<0>*)<sym> = t659;

    // 0x180de7696: add edi, 0xf72cde5
    *(bytes<0>*)<sym> = t660;

    // 0x180de769c: and edi, r12d
    *(bytes<0>*)<sym> = t661;

    // 0x180de76a6: mov r11d, r10d
    *(bytes<0>*)<sym> = t662;

    // 0x180de76a9: and r11d, r12d
    *(bytes<0>*)<sym> = t663;

    // 0x180de76b3: and ecx, 0x430af87
    *(bytes<0>*)<sym> = t664;

    // 0x180de76bb: cmp edi, eax
    *(bytes<0>*)<sym> = t665;

    // 0x180de76c0: cmp eax, esi
    *(bytes<0>*)<sym> = t666;

    // 0x180de76c2: adc r10d, 0x21857c3
    *(bytes<0>*)<sym> = t667;

    // 0x180de76cc: sub eax, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x180de76ce: sub eax, edx
    *(bytes<0>*)<sym> = t669;

    // 0x180de76d9: and ebx, r12d
    *(bytes<0>*)<sym> = t670;

    // 0x180de76ee: and r10d, r12d
    *(bytes<0>*)<sym> = t671;

    // 0x180de76f1: cmp ebx, r10d
    *(bytes<0>*)<sym> = t672;

    // 0x180de76f7: add ecx, edx
    *(bytes<0>*)<sym> = t673;

    // 0x180de76f9: neg ecx
    *(bytes<0>*)<sym> = t674;

    // 0x180de76fb: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t675;

    // 0x180de770b: cmp r10d, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x180de7714: movzx eax, al
    *(bytes<0>*)<sym> = t677;
    *(bytes<0>*)<sym> = t678;

    // 0x180de77f4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t679;
    *(uint8_t*)0x7fff001fed96 = t680;
    *(uint8_t*)0x7fff001fed95 = t681;
    *(uint8_t*)0x7fff001fed94 = t682;
    *(uint8_t*)0x7fff001fed93 = t683;
    *(uint8_t*)0x7fff001fed92 = t684;
    *(uint8_t*)0x7fff001fed91 = t685;
    *(uint64_t*)0x7fff001fed90 = v7639;

    // 0x180de7821: mov edi, r9d
    *(bytes<0>*)<sym> = t686;

    // 0x180de7827: shl edi, 0x17
    *(bytes<0>*)<sym> = t687;

    // 0x180de782c: lea r9d, [rdi + rsi]
    *(bytes<0>*)<sym> = t688;

    // 0x180de7830: and edi, esi
    *(bytes<0>*)<sym> = t689;

    // 0x180de7835: sub r9d, edi
    *(bytes<0>*)<sym> = t690;

    // 0x180de7838: and ebx, r12d
    *(bytes<0>*)<sym> = t691;

    // 0x180de783b: and r12d, r9d
    *(bytes<0>*)<sym> = t692;

    // 0x180de7842: mov esi, eax
    *(bytes<0>*)<sym> = t693;

    // 0x180de7844: and esi, 0xfffffff
    *(bytes<0>*)<sym> = t694;

    // 0x180de784d: and ecx, 0xf800000
    *(bytes<0>*)<sym> = t695;

    // 0x180de7857: shr r14d, 5
    *(bytes<0>*)<sym> = t696;

    // 0x180de7861: cmp ebx, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x180de7866: cmp ebx, r12d
    *(bytes<0>*)<sym> = t698;

    // 0x180de7874: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t699;
    *(uint8_t*)0x7fff001fee46 = t700;
    *(uint8_t*)0x7fff001fee45 = t701;
    *(uint8_t*)0x7fff001fee44 = t702;
    *(uint8_t*)0x7fff001fee43 = t703;
    *(uint8_t*)0x7fff001fee42 = t704;
    *(uint8_t*)0x7fff001fee41 = t705;
    *(uint64_t*)0x7fff001fee40 = v7825;

    // 0x180de787f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t706;
    *(uint8_t*)0x7fff001fee4e = t707;
    *(uint8_t*)0x7fff001fee4d = t708;
    *(uint8_t*)0x7fff001fee4c = t709;
    *(uint8_t*)0x7fff001fee4b = t710;
    *(uint8_t*)0x7fff001fee4a = t711;
    *(uint8_t*)0x7fff001fee49 = t712;
    *(uint64_t*)0x7fff001fee48 = v7838;

    // 0x180de7888: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t713;
    *(uint8_t*)0x7fff001fee7e = t714;
    *(uint8_t*)0x7fff001fee7d = t715;
    *(uint8_t*)0x7fff001fee7c = t716;
    *(uint8_t*)0x7fff001fee7b = t717;
    *(uint8_t*)0x7fff001fee7a = t718;
    *(uint8_t*)0x7fff001fee79 = t719;
    *(uint64_t*)0x7fff001fee78 = v7851;

    // 0x180de788d: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t720;
    *(uint8_t*)0x7fff001feebe = t721;
    *(uint8_t*)0x7fff001feebd = t722;
    *(uint8_t*)0x7fff001feebc = t723;
    *(uint8_t*)0x7fff001feebb = t724;
    *(uint8_t*)0x7fff001feeba = t725;
    *(uint8_t*)0x7fff001feeb9 = t726;
    *(uint64_t*)0x7fff001feeb8 = v7510;

    // 0x180de7892: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t727;
    *(uint8_t*)0x7fff001feec6 = t728;
    *(uint8_t*)0x7fff001feec5 = t729;
    *(uint8_t*)0x7fff001feec4 = t730;
    *(uint8_t*)0x7fff001feec3 = t731;
    *(uint8_t*)0x7fff001feec2 = t732;
    *(uint8_t*)0x7fff001feec1 = t733;
    *(uint64_t*)0x7fff001feec0 = v7564;

    // 0x180de789a: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t734;
    *(uint8_t*)0x7fff001fef0e = t735;
    *(uint8_t*)0x7fff001fef0d = t736;
    *(uint8_t*)0x7fff001fef0c = t737;
    *(uint8_t*)0x7fff001fef0b = t738;
    *(uint8_t*)0x7fff001fef0a = t739;
    *(uint8_t*)0x7fff001fef09 = t740;
    *(uint64_t*)0x7fff001fef08 = v7617;

    // 0x180de78a9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t741;
    *(uint8_t*)0x7fff001fef3e = t742;
    *(uint8_t*)0x7fff001fef3d = t743;
    *(uint8_t*)0x7fff001fef3c = t744;
    *(uint8_t*)0x7fff001fef3b = t745;
    *(uint8_t*)0x7fff001fef3a = t746;
    *(uint8_t*)0x7fff001fef39 = t747;
    *(uint64_t*)0x7fff001fef38 = v7897;

    // 0x180de78b4: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t748;
    *(uint8_t*)0x7fff001fef66 = t749;
    *(uint8_t*)0x7fff001fef65 = t750;
    *(uint8_t*)0x7fff001fef64 = t751;
    *(uint8_t*)0x7fff001fef63 = t752;
    *(uint8_t*)0x7fff001fef62 = t753;
    *(uint8_t*)0x7fff001fef61 = t754;
    *(uint64_t*)0x7fff001fef60 = v7670;

    // 0x180de78c9: movzx eax, r14b
    *(bytes<0>*)<sym> = t755;
    *(bytes<0>*)<sym> = t756;

    // 0x180de7905: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t757;
    *(uint8_t*)0x7fff001fef7e = t758;
    *(uint8_t*)0x7fff001fef7d = t759;
    *(uint8_t*)0x7fff001fef7c = t760;
    *(uint8_t*)0x7fff001fef7b = t761;
    *(uint8_t*)0x7fff001fef7a = t762;
    *(uint8_t*)0x7fff001fef79 = t763;
    *(uint64_t*)0x7fff001fef78 = v8006;

    // 0x180de796e: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8123;

    // 0x180de79ff: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t764;
    *(uint8_t*)0x7fff001fefde = t765;
    *(uint8_t*)0x7fff001fefdd = t766;
    *(uint8_t*)0x7fff001fefdc = t767;
    *(uint8_t*)0x7fff001fefdb = t768;
    *(uint8_t*)0x7fff001fefda = t769;
    *(uint8_t*)0x7fff001fefd9 = t770;
    *(uint64_t*)0x7fff001fefd8 = v8291;

    // 0x180de7a46: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8366;

    // 0x180c21938: push rbp
    *(uint8_t*)0x7fff001fee37 = t771;
    *(uint8_t*)0x7fff001fee36 = t772;
    *(uint8_t*)0x7fff001fee35 = t773;
    *(uint8_t*)0x7fff001fee34 = t774;
    *(uint8_t*)0x7fff001fee33 = t775;
    *(uint8_t*)0x7fff001fee32 = t776;
    *(uint8_t*)0x7fff001fee31 = t777;
    *(uint64_t*)0x7fff001fee30 = v8551;

    // 0x180c21964: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xafd55511012b02c8;

    // 0x180c21979: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf19769348b1f5c68;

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
    *(bytes<0>*)<sym> = 0xf19769348b1f5c67;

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
    *(bytes<0>*)<sym> = 0x44e5b4ea6bb51834;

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
    *(uint8_t*)0x7fff001fed6f = t778;
    *(uint8_t*)0x7fff001fed6e = t779;
    *(uint8_t*)0x7fff001fed6d = t780;
    *(uint8_t*)0x7fff001fed6c = t781;
    *(uint8_t*)0x7fff001fed6b = t782;
    *(uint8_t*)0x7fff001fed6a = t783;
    *(uint8_t*)0x7fff001fed69 = t784;
    *(uint64_t*)0x7fff001fed68 = v8797;

    // 0x180c21a22: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8823;

    // 0x180c21a5b: mov ecx, edx
    *(bytes<0>*)<sym> = t785;

    // 0x180c21a91: mov ecx, edx
    *(bytes<0>*)<sym> = t786;

    // 0x180c21aad: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t787;
    *(uint8_t*)0x7fff001fee0e = t788;
    *(uint8_t*)0x7fff001fee0d = t789;
    *(uint8_t*)0x7fff001fee0c = t790;
    *(uint8_t*)0x7fff001fee0b = t791;
    *(uint8_t*)0x7fff001fee0a = t792;
    *(uint8_t*)0x7fff001fee09 = t793;
    *(uint64_t*)0x7fff001fee08 = v8971;

    // 0x180c21abe: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t794;
    *(uint8_t*)0x7fff001fed5e = t795;
    *(uint8_t*)0x7fff001fed5d = t796;
    *(uint8_t*)0x7fff001fed5c = t797;
    *(uint8_t*)0x7fff001fed5b = t798;
    *(uint8_t*)0x7fff001fed5a = t799;
    *(uint8_t*)0x7fff001fed59 = t800;
    *(uint64_t*)0x7fff001fed58 = v8908;

    // 0x180c21ad9: mov dword ptr [rbp - 0x48], r14d
    *(uint32_t*)0x7fff001fede8 = 0xd96fa4c8;

    // 0x180c21ae0: mov ecx, edx
    *(bytes<0>*)<sym> = t801;

    // 0x180c21aef: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t802;
    *(uint8_t*)0x7fff001fed96 = t803;
    *(uint8_t*)0x7fff001fed95 = t804;
    *(uint8_t*)0x7fff001fed94 = t805;
    *(uint8_t*)0x7fff001fed93 = t806;
    *(uint8_t*)0x7fff001fed92 = t807;
    *(uint8_t*)0x7fff001fed91 = t808;
    *(uint64_t*)0x7fff001fed90 = v8902;

    // 0x180c21b03: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t809;
    *(uint8_t*)0x7fff001fee26 = t810;
    *(uint8_t*)0x7fff001fee25 = t811;
    *(uint8_t*)0x7fff001fee24 = t812;
    *(uint8_t*)0x7fff001fee23 = t813;
    *(uint8_t*)0x7fff001fee22 = t814;
    *(uint8_t*)0x7fff001fee21 = t815;
    *(uint64_t*)0x7fff001fee20 = v9083;

    // 0x180c21b2b: mov ecx, edx
    *(bytes<0>*)<sym> = t816;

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
    *(bytes<0>*)<sym> = t817;

    // 0x180c21bb1: mov ecx, r9d
    *(bytes<0>*)<sym> = t818;

    // 0x180c21bf6: mov ecx, esi
    *(bytes<0>*)<sym> = t819;

    // 0x180c21c15: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t820;
    *(uint8_t*)0x7fff001fed0e = t821;
    *(uint8_t*)0x7fff001fed0d = t822;
    *(uint8_t*)0x7fff001fed0c = t823;
    *(uint8_t*)0x7fff001fed0b = t824;
    *(uint8_t*)0x7fff001fed0a = t825;
    *(uint8_t*)0x7fff001fed09 = t826;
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
    *(uint8_t*)0x7fff001fed17 = t827;
    *(uint8_t*)0x7fff001fed16 = t828;
    *(uint8_t*)0x7fff001fed15 = t829;
    *(uint8_t*)0x7fff001fed14 = t830;
    *(uint8_t*)0x7fff001fed13 = t831;
    *(uint8_t*)0x7fff001fed12 = t832;
    *(uint8_t*)0x7fff001fed11 = t833;
    *(uint64_t*)0x7fff001fed10 = v9357;

    // 0x180c21c7e: mov ecx, esi
    *(bytes<0>*)<sym> = t834;

    // 0x180c21c9a: cmp r13, rcx
    *(bytes<0>*)<sym> = t835;

    // 0x180c21cab: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9611;

    // 0x180c21cba: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t836;
    *(uint8_t*)0x7fff001fee26 = t837;
    *(uint8_t*)0x7fff001fee25 = t838;
    *(uint8_t*)0x7fff001fee24 = t839;
    *(uint8_t*)0x7fff001fee23 = t840;
    *(uint8_t*)0x7fff001fee22 = t841;
    *(uint8_t*)0x7fff001fee21 = t842;
    *(uint64_t*)0x7fff001fee20 = v9631;

    // 0x180c21cda: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t843;
    *(uint8_t*)0x7fff001fee0e = t844;
    *(uint8_t*)0x7fff001fee0d = t845;
    *(uint8_t*)0x7fff001fee0c = t846;
    *(uint8_t*)0x7fff001fee0b = t847;
    *(uint8_t*)0x7fff001fee0a = t848;
    *(uint8_t*)0x7fff001fee09 = t849;
    *(uint64_t*)0x7fff001fee08 = v9655;

    // 0x180c21ce5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t850;
    *(uint8_t*)0x7fff001fedb6 = t851;
    *(uint8_t*)0x7fff001fedb5 = t852;
    *(uint8_t*)0x7fff001fedb4 = t853;
    *(uint8_t*)0x7fff001fedb3 = t854;
    *(uint8_t*)0x7fff001fedb2 = t855;
    *(uint8_t*)0x7fff001fedb1 = t856;
    *(uint64_t*)0x7fff001fedb0 = v9672;

    // 0x180c21cef: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x7f;

    // 0x180c21cf6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9704;

    // 0x180c21d03: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9719;

    // 0x180c21d15: movzx edx, al
    *(bytes<0>*)<sym> = t857;
    *(bytes<0>*)<sym> = t858;

    // 0x180c21d1b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t859;
    *(uint8_t*)0x7fff001fed7e = t860;
    *(uint8_t*)0x7fff001fed7d = t861;
    *(uint8_t*)0x7fff001fed7c = t862;
    *(uint8_t*)0x7fff001fed7b = t863;
    *(uint8_t*)0x7fff001fed7a = t864;
    *(uint8_t*)0x7fff001fed79 = t865;
    *(uint64_t*)0x7fff001fed78 = v9764;

    // 0x180c21d45: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t866;
    *(uint8_t*)0x7fff001fecfe = t867;
    *(uint8_t*)0x7fff001fecfd = t868;
    *(uint8_t*)0x7fff001fecfc = t869;
    *(uint8_t*)0x7fff001fecfb = t870;
    *(uint8_t*)0x7fff001fecfa = t871;
    *(uint8_t*)0x7fff001fecf9 = t872;
    *(uint64_t*)0x7fff001fecf8 = v9798;

    // 0x180c21d5f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xc7;
    *(uint8_t*)0x7fff001fecf6 = 0xf7;
    *(uint8_t*)0x7fff001fecf5 = 0x2e;
    *(uint8_t*)0x7fff001fecf4 = 0x6f;
    *(uint8_t*)0x7fff001fecf3 = 0x53;
    *(uint8_t*)0x7fff001fecf2 = 0x9c;
    *(uint8_t*)0x7fff001fecf1 = 0xc7;
    *(uint64_t*)0x7fff001fecf0 = v9819;

    // 0x180c21d69: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t873;
    *(uint8_t*)0x7fff001fed2e = t874;
    *(uint8_t*)0x7fff001fed2d = t875;
    *(uint8_t*)0x7fff001fed2c = t876;
    *(uint8_t*)0x7fff001fed2b = t877;
    *(uint8_t*)0x7fff001fed2a = t878;
    *(uint8_t*)0x7fff001fed29 = t879;
    *(uint64_t*)0x7fff001fed28 = v9838;

    // 0x180c21d74: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t880;
    *(uint8_t*)0x7fff001fed06 = t881;
    *(uint8_t*)0x7fff001fed05 = t882;
    *(uint8_t*)0x7fff001fed04 = t883;
    *(uint8_t*)0x7fff001fed03 = t884;
    *(uint8_t*)0x7fff001fed02 = t885;
    *(uint8_t*)0x7fff001fed01 = t886;
    *(uint64_t*)0x7fff001fed00 = v9851;

    // 0x180c21d82: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t887;
    *(uint8_t*)0x7fff001feda6 = t888;
    *(uint8_t*)0x7fff001feda5 = t889;
    *(uint8_t*)0x7fff001feda4 = t890;
    *(uint8_t*)0x7fff001feda3 = t891;
    *(uint8_t*)0x7fff001feda2 = t892;
    *(uint8_t*)0x7fff001feda1 = t893;
    *(uint64_t*)0x7fff001feda0 = v9864;

    // 0x180c21d90: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t894;
    *(uint8_t*)0x7fff001fedbe = t895;
    *(uint8_t*)0x7fff001fedbd = t896;
    *(uint8_t*)0x7fff001fedbc = t897;
    *(uint8_t*)0x7fff001fedbb = t898;
    *(uint8_t*)0x7fff001fedba = t899;
    *(uint8_t*)0x7fff001fedb9 = t900;
    *(uint64_t*)0x7fff001fedb8 = v9877;

    // 0x180c21d9b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t901;
    *(uint8_t*)0x7fff001fed86 = t902;
    *(uint8_t*)0x7fff001fed85 = t903;
    *(uint8_t*)0x7fff001fed84 = t904;
    *(uint8_t*)0x7fff001fed83 = t905;
    *(uint8_t*)0x7fff001fed82 = t906;
    *(uint8_t*)0x7fff001fed81 = t907;
    *(uint64_t*)0x7fff001fed80 = v9890;

    // 0x180c21da9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t908;
    *(uint8_t*)0x7fff001fed9e = t909;
    *(uint8_t*)0x7fff001fed9d = t910;
    *(uint8_t*)0x7fff001fed9c = t911;
    *(uint8_t*)0x7fff001fed9b = t912;
    *(uint8_t*)0x7fff001fed9a = t913;
    *(uint8_t*)0x7fff001fed99 = t914;
    *(uint64_t*)0x7fff001fed98 = v9903;

    // 0x180c21db7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t915;
    *(uint8_t*)0x7fff001fed66 = t916;
    *(uint8_t*)0x7fff001fed65 = t917;
    *(uint8_t*)0x7fff001fed64 = t918;
    *(uint8_t*)0x7fff001fed63 = t919;
    *(uint8_t*)0x7fff001fed62 = t920;
    *(uint8_t*)0x7fff001fed61 = t921;
    *(uint64_t*)0x7fff001fed60 = v9916;

    // 0x180c21dc5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t922;
    *(uint8_t*)0x7fff001fee06 = t923;
    *(uint8_t*)0x7fff001fee05 = t924;
    *(uint8_t*)0x7fff001fee04 = t925;
    *(uint8_t*)0x7fff001fee03 = t926;
    *(uint8_t*)0x7fff001fee02 = t927;
    *(uint8_t*)0x7fff001fee01 = t928;
    *(uint64_t*)0x7fff001fee00 = v9929;

    // 0x180c21dd0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9942;

    // 0x180c21ddb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t929;
    *(uint8_t*)0x7fff001fed8e = t930;
    *(uint8_t*)0x7fff001fed8d = t931;
    *(uint8_t*)0x7fff001fed8c = t932;
    *(uint8_t*)0x7fff001fed8b = t933;
    *(uint8_t*)0x7fff001fed8a = t934;
    *(uint8_t*)0x7fff001fed89 = t935;
    *(uint64_t*)0x7fff001fed88 = v9955;

    // 0x180c21df3: mov dword ptr [rax + rdx], ecx
    *(uint32_t*)0x7fff001fece8 = 0xd96fa4c8;

    // 0x180c21e16: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x44e5b4ea6bb51833;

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
    *(uint64_t*)0x7fff001fed70 = v10393;

    // 0x180c21f68: mov ecx, esi
    *(bytes<0>*)<sym> = t936;

    // 0x180c21f97: mov ecx, esi
    *(bytes<0>*)<sym> = t937;

    // 0x180c21fd6: mov ecx, esi
    *(bytes<0>*)<sym> = t938;

    // 0x180c21fff: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t939;
    *(uint8_t*)0x7fff001fed4e = t940;
    *(uint8_t*)0x7fff001fed4d = t941;
    *(uint8_t*)0x7fff001fed4c = t942;
    *(uint8_t*)0x7fff001fed4b = t943;
    *(uint8_t*)0x7fff001fed4a = t944;
    *(uint8_t*)0x7fff001fed49 = t945;
    *(uint64_t*)0x7fff001fed48 = v10414;

    // 0x180c2201c: mov ecx, esi
    *(bytes<0>*)<sym> = t946;

    // 0x180c22065: mov ecx, esi
    *(bytes<0>*)<sym> = t947;

    // 0x180c22081: cmp r13, rax
    *(bytes<0>*)<sym> = t948;

    // 0x180c22088: and r9d, r14d
    *(bytes<0>*)<sym> = t949;

    // 0x180c221ba: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x506f690ef34662c5;

    // 0x180c22216: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11169;

    // 0x180c22240: cmp qword ptr [rbp - 0x10], 0
    *(bytes<0>*)<sym> = v9631;

    // 0x180c22272: mov ecx, esi
    *(bytes<0>*)<sym> = t950;

    // 0x180c222cd: mov ecx, eax
    *(bytes<0>*)<sym> = t951;

    // 0x180c222e0: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t952;
    *(uint8_t*)0x7fff001fedee = t953;
    *(uint8_t*)0x7fff001feded = t954;
    *(uint8_t*)0x7fff001fedec = t955;
    *(uint8_t*)0x7fff001fedeb = t956;
    *(uint8_t*)0x7fff001fedea = t957;
    *(uint8_t*)0x7fff001fede9 = t958;
    *(uint64_t*)0x7fff001fede8 = v11491;

    // 0x180c22342: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t959;
    *(uint8_t*)0x7fff001fedc6 = t960;
    *(uint8_t*)0x7fff001fedc5 = t961;
    *(uint8_t*)0x7fff001fedc4 = t962;
    *(uint8_t*)0x7fff001fedc3 = t963;
    *(uint8_t*)0x7fff001fedc2 = t964;
    *(uint8_t*)0x7fff001fedc1 = t965;
    *(uint64_t*)0x7fff001fedc0 = v11611;

    // 0x180c2236f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t966;
    *(uint8_t*)0x7fff001fedfe = t967;
    *(uint8_t*)0x7fff001fedfd = t968;
    *(uint8_t*)0x7fff001fedfc = t969;
    *(uint8_t*)0x7fff001fedfb = t970;
    *(uint8_t*)0x7fff001fedfa = t971;
    *(uint8_t*)0x7fff001fedf9 = t972;
    *(uint64_t*)0x7fff001fedf8 = v11656;

    // 0x180c22392: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t973;
    *(uint8_t*)0x7fff001fee0e = t974;
    *(uint8_t*)0x7fff001fee0d = t975;
    *(uint8_t*)0x7fff001fee0c = t976;
    *(uint8_t*)0x7fff001fee0b = t977;
    *(uint8_t*)0x7fff001fee0a = t978;
    *(uint8_t*)0x7fff001fee09 = t979;
    *(uint64_t*)0x7fff001fee08 = v11703;

    // 0x180c223b8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11750;

    // 0x180c223fd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11870;

    // 0x180c22440: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11814;

    // 0x180c22451: mov eax, r9d
    *(bytes<0>*)<sym> = t980;

    // 0x180c22471: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t981;
    *(uint8_t*)0x7fff001feda6 = t982;
    *(uint8_t*)0x7fff001feda5 = t983;
    *(uint8_t*)0x7fff001feda4 = t984;
    *(uint8_t*)0x7fff001feda3 = t985;
    *(uint8_t*)0x7fff001feda2 = t986;
    *(uint8_t*)0x7fff001feda1 = t987;
    *(uint64_t*)0x7fff001feda0 = v12030;

    // 0x180c2249f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12004;

    // 0x180c224aa: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t988;
    *(uint8_t*)0x7fff001fed8e = t989;
    *(uint8_t*)0x7fff001fed8d = t990;
    *(uint8_t*)0x7fff001fed8c = t991;
    *(uint8_t*)0x7fff001fed8b = t992;
    *(uint8_t*)0x7fff001fed8a = t993;
    *(uint8_t*)0x7fff001fed89 = t994;
    *(uint64_t*)0x7fff001fed88 = v12112;

    // 0x180c224c5: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t995;

    // 0x180c224c8: add ecx, 0xedbe6bf1
    *(bytes<0>*)<sym> = t996;

    // 0x180c224e5: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t997;
    *(uint8_t*)0x7fff001fee16 = t998;
    *(uint8_t*)0x7fff001fee15 = t999;
    *(uint8_t*)0x7fff001fee14 = t1000;
    *(uint8_t*)0x7fff001fee13 = t1001;
    *(uint8_t*)0x7fff001fee12 = t1002;
    *(uint8_t*)0x7fff001fee11 = t1003;
    *(uint64_t*)0x7fff001fee10 = v12184;

    // 0x180c22505: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t1004;
    *(uint8_t*)0x7fff001fed86 = t1005;
    *(uint8_t*)0x7fff001fed85 = t1006;
    *(uint8_t*)0x7fff001fed84 = t1007;
    *(uint8_t*)0x7fff001fed83 = t1008;
    *(uint8_t*)0x7fff001fed82 = t1009;
    *(uint8_t*)0x7fff001fed81 = t1010;
    *(uint64_t*)0x7fff001fed80 = v12215;

    // 0x180c2256d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12289;

    // 0x180c22577: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12310;

    // 0x180c22585: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t1011;
    *(uint8_t*)0x7fff001fede6 = t1012;
    *(uint8_t*)0x7fff001fede5 = t1013;
    *(uint8_t*)0x7fff001fede4 = t1014;
    *(uint8_t*)0x7fff001fede3 = t1015;
    *(uint8_t*)0x7fff001fede2 = t1016;
    *(uint8_t*)0x7fff001fede1 = t1017;
    *(uint64_t*)0x7fff001fede0 = v12329;

    // 0x180c22591: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t1018;
    *(uint8_t*)0x7fff001fed6e = t1019;
    *(uint8_t*)0x7fff001fed6d = t1020;
    *(uint8_t*)0x7fff001fed6c = t1021;
    *(uint8_t*)0x7fff001fed6b = t1022;
    *(uint8_t*)0x7fff001fed6a = t1023;
    *(uint8_t*)0x7fff001fed69 = t1024;
    *(uint64_t*)0x7fff001fed68 = v12348;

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
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12985;

    // 0x180c22742: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13000;

    // 0x180c22757: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t1025;
    *(uint8_t*)0x7fff001fedbe = t1026;
    *(uint8_t*)0x7fff001fedbd = t1027;
    *(uint8_t*)0x7fff001fedbc = t1028;
    *(uint8_t*)0x7fff001fedbb = t1029;
    *(uint8_t*)0x7fff001fedba = t1030;
    *(uint8_t*)0x7fff001fedb9 = t1031;
    *(uint64_t*)0x7fff001fedb8 = v13023;

    // 0x180c2279a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2279f: cmp ecx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x5a48c7;

    // 0x180c227de: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c227ec: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2280a: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001fecef = t1032;
    *(uint8_t*)0x7fff001fecee = t1033;
    *(uint8_t*)0x7fff001feced = t1034;
    *(uint8_t*)0x7fff001fecec = t1035;
    *(uint8_t*)0x7fff001feceb = t1036;
    *(uint8_t*)0x7fff001fecea = t1037;
    *(uint8_t*)0x7fff001fece9 = t1038;
    *(uint64_t*)0x7fff001fece8 = v13292;

    // 0x180c22813: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0xdac1e8;

    // 0x180c22834: imul eax, edi
    *(bytes<0>*)<sym> = t1039;

    // 0x180c22853: imul ecx, edi
    *(bytes<0>*)<sym> = t1040;

    // 0x180c22856: add ecx, eax
    *(bytes<0>*)<sym> = t1041;

    // 0x180c2285f: lea edx, [rcx - 0x429009]
    *(bytes<0>*)<sym> = t1042;

    // 0x180c22865: and edx, ebx
    *(bytes<0>*)<sym> = t1043;

    // 0x180c22873: cmp edx, 0xbd6ff7
    *(bytes<0>*)<sym> = t1044;

    // 0x180c2287c: add eax, ecx
    *(bytes<0>*)<sym> = t1045;

    // 0x180c22883: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t1046;

    // 0x180c22886: and ebx, edi
    *(bytes<0>*)<sym> = t1047;

    // 0x180c22895: test eax, 0xffffff
    *(bytes<0>*)<sym> = t1048;

    // 0x180c2289e: and edi, ecx
    *(bytes<0>*)<sym> = t1049;

    // 0x180c228a2: cmp ebx, esi
    *(bytes<0>*)<sym> = t1050;

    // 0x180c228af: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t1051;
    *(uint8_t*)0x7fff001fee46 = t1052;
    *(uint8_t*)0x7fff001fee45 = t1053;
    *(uint8_t*)0x7fff001fee44 = t1054;
    *(uint8_t*)0x7fff001fee43 = t1055;
    *(uint8_t*)0x7fff001fee42 = t1056;
    *(uint8_t*)0x7fff001fee41 = t1057;
    *(uint64_t*)0x7fff001fee40 = v13561;

    // 0x180c228b7: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1058;
    *(uint8_t*)0x7fff001fee7e = t1059;
    *(uint8_t*)0x7fff001fee7d = t1060;
    *(uint8_t*)0x7fff001fee7c = t1061;
    *(uint8_t*)0x7fff001fee7b = t1062;
    *(uint8_t*)0x7fff001fee7a = t1063;
    *(uint8_t*)0x7fff001fee79 = t1064;
    *(uint64_t*)0x7fff001fee78 = v13574;

    // 0x180c228c3: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v13587;

    // 0x180c228cf: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1065;
    *(uint8_t*)0x7fff001feec6 = t1066;
    *(uint8_t*)0x7fff001feec5 = t1067;
    *(uint8_t*)0x7fff001feec4 = t1068;
    *(uint8_t*)0x7fff001feec3 = t1069;
    *(uint8_t*)0x7fff001feec2 = t1070;
    *(uint8_t*)0x7fff001feec1 = t1071;
    *(uint64_t*)0x7fff001feec0 = v13600;

    // 0x180c228de: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t1072;
    *(uint8_t*)0x7fff001feee6 = t1073;
    *(uint8_t*)0x7fff001feee5 = t1074;
    *(uint8_t*)0x7fff001feee4 = t1075;
    *(uint8_t*)0x7fff001feee3 = t1076;
    *(uint8_t*)0x7fff001feee2 = t1077;
    *(uint8_t*)0x7fff001feee1 = t1078;
    *(uint64_t*)0x7fff001feee0 = v13613;

    // 0x180c228ed: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t1079;
    *(uint8_t*)0x7fff001feefe = t1080;
    *(uint8_t*)0x7fff001feefd = t1081;
    *(uint8_t*)0x7fff001feefc = t1082;
    *(uint8_t*)0x7fff001feefb = t1083;
    *(uint8_t*)0x7fff001feefa = t1084;
    *(uint8_t*)0x7fff001feef9 = t1085;
    *(uint64_t*)0x7fff001feef8 = v13626;

    // 0x180c228f9: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t1086;
    *(uint8_t*)0x7fff001fef0e = t1087;
    *(uint8_t*)0x7fff001fef0d = t1088;
    *(uint8_t*)0x7fff001fef0c = t1089;
    *(uint8_t*)0x7fff001fef0b = t1090;
    *(uint8_t*)0x7fff001fef0a = t1091;
    *(uint8_t*)0x7fff001fef09 = t1092;
    *(uint64_t*)0x7fff001fef08 = v13639;

    // 0x180c22908: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1093;
    *(uint8_t*)0x7fff001fef36 = t1094;
    *(uint8_t*)0x7fff001fef35 = t1095;
    *(uint8_t*)0x7fff001fef34 = t1096;
    *(uint8_t*)0x7fff001fef33 = t1097;
    *(uint8_t*)0x7fff001fef32 = t1098;
    *(uint8_t*)0x7fff001fef31 = t1099;
    *(uint64_t*)0x7fff001fef30 = v13652;

    // 0x180c22917: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1100;
    *(uint8_t*)0x7fff001fef3e = t1101;
    *(uint8_t*)0x7fff001fef3d = t1102;
    *(uint8_t*)0x7fff001fef3c = t1103;
    *(uint8_t*)0x7fff001fef3b = t1104;
    *(uint8_t*)0x7fff001fef3a = t1105;
    *(uint8_t*)0x7fff001fef39 = t1106;
    *(uint64_t*)0x7fff001fef38 = v13665;

    // 0x180c22923: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1107;
    *(uint8_t*)0x7fff001fef66 = t1108;
    *(uint8_t*)0x7fff001fef65 = t1109;
    *(uint8_t*)0x7fff001fef64 = t1110;
    *(uint8_t*)0x7fff001fef63 = t1111;
    *(uint8_t*)0x7fff001fef62 = t1112;
    *(uint8_t*)0x7fff001fef61 = t1113;
    *(uint64_t*)0x7fff001fef60 = v13678;

    // 0x180c2292e: or eax, edi
    *(bytes<0>*)<sym> = t1114;

    // 0x180c22930: add eax, r9d
    *(bytes<0>*)<sym> = t1115;

    // 0x180c22933: add eax, 0x1517
    *(bytes<0>*)<sym> = t1116;

    // 0x180c22979: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13805;

    // 0x180c22a1e: mov qword ptr [r12 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t1117;
    *(uint8_t*)0x7fff001fefbe = t1118;
    *(uint8_t*)0x7fff001fefbd = t1119;
    *(uint8_t*)0x7fff001fefbc = t1120;
    *(uint8_t*)0x7fff001fefbb = t1121;
    *(uint8_t*)0x7fff001fefba = t1122;
    *(uint8_t*)0x7fff001fefb9 = t1123;
    *(uint64_t*)0x7fff001fefb8 = v13977;

    // 0x180c22a3b: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1124;
    *(uint8_t*)0x7fff001fefde = t1125;
    *(uint8_t*)0x7fff001fefdd = t1126;
    *(uint8_t*)0x7fff001fefdc = t1127;
    *(uint8_t*)0x7fff001fefdb = t1128;
    *(uint8_t*)0x7fff001fefda = t1129;
    *(uint8_t*)0x7fff001fefd9 = t1130;
    *(uint64_t*)0x7fff001fefd8 = v14006;

    // 0x1803abafb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x1803abb00;

    // 0x1803abb08: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x1803abb0d;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t1131;
    *(uint8_t*)0x7fff001feff6 = t1132;
    *(uint8_t*)0x7fff001feff5 = t1133;
    *(uint8_t*)0x7fff001feff4 = t1134;
    *(uint8_t*)0x7fff001feff3 = t1135;
    *(uint8_t*)0x7fff001feff2 = t1136;
    *(uint8_t*)0x7fff001feff1 = t1137;
    *(uint64_t*)0x7fff001feff0 = v14179;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t1138;
    *(uint8_t*)0x7fff001fefee = t1139;
    *(uint8_t*)0x7fff001fefed = t1140;
    *(uint8_t*)0x7fff001fefec = t1141;
    *(uint8_t*)0x7fff001fefeb = t1142;
    *(uint8_t*)0x7fff001fefea = t1143;
    *(uint8_t*)0x7fff001fefe9 = t1144;
    *(uint64_t*)0x7fff001fefe8 = v14195;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1145;
    *(uint8_t*)0x7fff001fefe6 = t1146;
    *(uint8_t*)0x7fff001fefe5 = t1147;
    *(uint8_t*)0x7fff001fefe4 = t1148;
    *(uint8_t*)0x7fff001fefe3 = t1149;
    *(uint8_t*)0x7fff001fefe2 = t1150;
    *(uint8_t*)0x7fff001fefe1 = t1151;
    *(uint64_t*)0x7fff001fefe0 = v14153;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t1152;
    *(uint8_t*)0x7fff001fefde = t1153;
    *(uint8_t*)0x7fff001fefdd = t1154;
    *(uint8_t*)0x7fff001fefdc = t1155;
    *(uint8_t*)0x7fff001fefdb = t1156;
    *(uint8_t*)0x7fff001fefda = t1157;
    *(uint8_t*)0x7fff001fefd9 = t1158;
    *(uint64_t*)0x7fff001fefd8 = v14209;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1159;
    *(uint8_t*)0x7fff001fefd6 = t1160;
    *(uint8_t*)0x7fff001fefd5 = t1161;
    *(uint8_t*)0x7fff001fefd4 = t1162;
    *(uint8_t*)0x7fff001fefd3 = t1163;
    *(uint8_t*)0x7fff001fefd2 = t1164;
    *(uint8_t*)0x7fff001fefd1 = t1165;
    *(uint64_t*)0x7fff001fefd0 = v14187;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x8292ba29dc4fec43: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
