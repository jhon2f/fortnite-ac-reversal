# Devirtualized pseudocode — chain driver_14049ede5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049ede5` |
| seed | `0xb94e4f61b20dabcb` |
| insns_emulated | `1842` |
| expected_insns | `1781` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14043e8a6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1639 |
| raw mem_writes | 1749 |
| stmts after lifting | 3388 |
| constant-only writes before fold | 2098 |
| constant-only writes after fold  | 2098 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1556 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3022 >> 0x21)
    t2 = (v2807 + v3031)
    t3 = (v3033 & v3037)
    t4 = zext<?>(v3054)
    t5 = (v3055 << 0x21)
    t6 = (v3072 ^ v3070)
    t7 = (v3074 * v3070)
    t8 = (v3085 >> 0x3c)
    t9 = (v3094 >> 0x20)
   t10 = (v3096 >> (zext<64>(extract<7:0>(v3087)) & 0x3f))
   t11 = (v3063 | v3039)
   t12 = (v3103 ^ v3081)
   t13 = (v3117 * v3070)
   t14 = (v3130 ^ v3128)
   t15 = (v3134 * v3128)
   t16 = (v3145 >> 0x3c)
   t17 = (v3154 >> 0x20)
   t18 = (v3156 >> (zext<64>(extract<7:0>(v3147)) & 0x3f))
   t19 = (v3163 ^ v3141)
   t20 = (v3170 * v3128)
   t21 = (v3177 ^ v3124)
   t22 = (v3188 ^ v3181)
   t23 = (v3199 ^ v3197)
   t24 = (v3214 * v3197)
   t25 = (v3225 >> 0x3c)
   t26 = (v3234 >> 0x20)
   t27 = (v3236 >> (zext<64>(extract<7:0>(v3227)) & 0x3f))
   t28 = (v3243 ^ v3221)
   t29 = (v3250 * v3197)
   t30 = (v3257 ^ v3124)
   t31 = (v3279 ^ v3261)
   t32 = (v3288 - v3110)
   t33 = (v3110 - v3298)
   t34 = (v3281 | v3190)
   t35 = concat(0x0, ((v3320 == 1) ? 0x1 : 0x0))
   t36 = (v3328 ^ v3324)
   t37 = (v3330 * v3324)
   t38 = (v3341 >> 0x3c)
   t39 = (v3350 >> 0x20)
   t40 = (v3352 >> (zext<64>(extract<7:0>(v3343)) & 0x3f))
   t41 = (v3359 ^ v3337)
   t42 = (v3427 * v3324)
   t43 = (v3434 ^ v3124)
   t44 = concat(0x0, ((v3453 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3472)
   t46 = (v3290 * v3473)
   t47 = (v3480 + v3300)
   t48 = (v4180 * v3908)
   t49 = (v4193 + v4187)
   t50 = (v4201 + 0xffffffffffffffc0)
   t51 = (v5105 ^ v5101)
   t52 = (v5107 * v5101)
   t53 = (v5118 >> 0x3c)
   t54 = (v5127 >> 0x20)
   t55 = (v5129 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
   t56 = (v5136 ^ v5114)
   t57 = (v5163 * v5101)
   t58 = (v5170 ^ v3124)
   t59 = (v5191 + v5183)
   t60 = (v5407 - v5400)
   t61 = (v5417 + v5409)
   t62 = (v5491 + v5485)
   t63 = (v5103 ^ v5603)
   t64 = (v5607 * v5603)
   t65 = (v5618 >> 0x3c)
   t66 = (v5627 >> 0x20)
   t67 = (v5629 >> (zext<64>(extract<7:0>(v5620)) & 0x3f))
   t68 = (v5636 ^ v5614)
   t69 = (v5659 * v5603)
   t70 = (v5605 ^ v5670)
   t71 = (v5672 * v5670)
   t72 = (v5683 >> 0x3c)
   t73 = (v5692 >> 0x20)
   t74 = (v5694 >> (zext<64>(extract<7:0>(v5685)) & 0x3f))
   t75 = (v5701 ^ v5679)
   t76 = (v5708 * v5670)
   t77 = (v5715 ^ v5666)
   t78 = (v5726 ^ v5719)
   t79 = (v5735 + v5728)
   t80 = (v5759 & v5761)
   t81 = (v5737 + v5533)
   t82 = (v5770 & v5761)
   t83 = (v5737 >> 0x21)
   t84 = zext<?>(v5803)
   t85 = (v5804 << 0x21)
   t86 = (v5772 - v5533)
   t87 = (v5819 + v5812)
   t88 = (v5827 * v5835)
   t89 = (v5994 ^ v5719)
   t90 = (v6003 + v5996)
   t91 = (v6013 & v6015)
   t92 = (v5533 + v6005)
   t93 = (v6024 & v6015)
   t94 = (v6005 >> 0x21)
   t95 = zext<?>(v6076)
   t96 = (v6077 << 0x21)
   t97 = (v6085 | v6032)
   t98 = (v6092 * v6099)
   t99 = (v6698 >> 0x21)
  t100 = (v6483 + v6707)
  t101 = (v6709 & v6713)
  t102 = zext<?>(v6730)
  t103 = (v6731 << 0x21)
  t104 = (v6748 ^ v6746)
  t105 = (v6750 * v6746)
  t106 = (v6761 >> 0x3c)
  t107 = (v6770 >> 0x20)
  t108 = (v6772 >> (zext<64>(extract<7:0>(v6763)) & 0x3f))
  t109 = (v6739 | v6715)
  t110 = (v6779 ^ v6757)
  t111 = (v6793 * v6746)
  t112 = (v6806 ^ v6804)
  t113 = (v6810 * v6804)
  t114 = (v6821 >> 0x3c)
  t115 = (v6830 >> 0x20)
  t116 = (v6832 >> (zext<64>(extract<7:0>(v6823)) & 0x3f))
  t117 = (v6839 ^ v6817)
  t118 = (v6846 * v6804)
  t119 = (v6853 ^ v6800)
  t120 = (v6864 ^ v6857)
  t121 = (v6875 ^ v6873)
  t122 = (v6890 * v6873)
  t123 = (v6901 >> 0x3c)
  t124 = (v6910 >> 0x20)
  t125 = (v6912 >> (zext<64>(extract<7:0>(v6903)) & 0x3f))
  t126 = (v6919 ^ v6897)
  t127 = (v6926 * v6873)
  t128 = (v6933 ^ v6800)
  t129 = (v6955 ^ v6937)
  t130 = (v6964 - v6786)
  t131 = (v6786 - v6974)
  t132 = (v6957 | v6866)
  t133 = concat(0x0, ((v6996 == 1) ? 0x1 : 0x0))
  t134 = (v7004 ^ v7000)
  t135 = (v7006 * v7000)
  t136 = (v7017 >> 0x3c)
  t137 = (v7026 >> 0x20)
  t138 = (v7028 >> (zext<64>(extract<7:0>(v7019)) & 0x3f))
  t139 = (v7035 ^ v7013)
  t140 = (v7103 * v7000)
  t141 = (v7110 ^ v6800)
  t142 = concat(0x0, ((v7129 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v7148)
  t144 = (v6966 * v7149)
  t145 = (v7156 + v6976)
  t146 = (v7856 * v7584)
  t147 = (v7869 + v7863)
  t148 = (v7877 + 0xffffffffffffffc0)
  t149 = (v8781 ^ v8777)
  t150 = (v8783 * v8777)
  t151 = (v8794 >> 0x3c)
  t152 = (v8803 >> 0x20)
  t153 = (v8805 >> (zext<64>(extract<7:0>(v8796)) & 0x3f))
  t154 = (v8812 ^ v8790)
  t155 = (v8839 * v8777)
  t156 = (v8846 ^ v6800)
  t157 = (v8867 + v8859)
  t158 = (v8887 - v8581)
  t159 = (v9083 - v9076)
  t160 = (v9093 + v9085)
  t161 = (v9167 + v9161)
  t162 = (v8779 ^ v9279)
  t163 = (v9283 * v9279)
  t164 = (v9294 >> 0x3c)
  t165 = (v9303 >> 0x20)
  t166 = (v9305 >> (zext<64>(extract<7:0>(v9296)) & 0x3f))
  t167 = (v9312 ^ v9290)
  t168 = (v9335 * v9279)
  t169 = (v9281 ^ v9346)
  t170 = (v9348 * v9346)
  t171 = (v9359 >> 0x3c)
  t172 = (v9368 >> 0x20)
  t173 = (v9370 >> (zext<64>(extract<7:0>(v9361)) & 0x3f))
  t174 = (v9377 ^ v9355)
  t175 = (v9384 * v9346)
  t176 = (v9391 ^ v9342)
  t177 = (v9402 ^ v9395)
  t178 = (v9411 + v9404)
  t179 = (v9435 & v9437)
  t180 = (v9413 + v9209)
  t181 = (v9446 & v9437)
  t182 = (v9413 >> 0x21)
  t183 = zext<?>(v9479)
  t184 = (v9480 << 0x21)
  t185 = (v9448 - v9209)
  t186 = (v9495 + v9488)
  t187 = (v9503 * v9511)
  t188 = (v9513 + v9327)
  t189 = (v9670 ^ v9395)
  t190 = (v9679 + v9672)
  t191 = (v9689 & v9691)
  t192 = (v9209 + v9681)
  t193 = (v9700 & v9691)
  t194 = (v9681 >> 0x21)
  t195 = zext<?>(v9752)
  t196 = (v9753 << 0x21)
  t197 = (v9761 | v9708)
  t198 = (v9768 * v9775)
  t199 = (v8869 - v9871)
  t200 = zext<?>(v10207)
  t201 = zext<?>(v10268)
  t202 = zext<?>(v10359)
  t203 = zext<?>(v10420)
  t204 = zext<?>(v10451)
  t205 = zext<?>(v10482)
  t206 = zext<?>(v10663)
  t207 = zext<?>(v10754)
  t208 = zext<?>(v10815)
  t209 = zext<?>(v10906)
  t210 = (v11037 ^ v11035)
  t211 = (v11039 * v11035)
  t212 = (v11050 >> 0x3c)
  t213 = (v11059 >> 0x20)
  t214 = (v11061 >> (zext<64>(extract<7:0>(v11052)) & 0x3f))
  t215 = (v11068 ^ v11046)
  t216 = (v11077 * v11035)
  t217 = (v11090 ^ v11088)
  t218 = (v11092 * v11088)
  t219 = (v11103 >> 0x3c)
  t220 = (v11112 >> 0x20)
  t221 = (v11114 >> (zext<64>(extract<7:0>(v11105)) & 0x3f))
  t222 = (v11121 ^ v11099)
  t223 = (v11128 * v11088)
  t224 = (v11084 ^ v11135)
  t225 = (v11146 + v11139)
  t226 = (v11158 ^ v11156)
  t227 = (v11160 * v11156)
  t228 = (v11171 >> 0x3c)
  t229 = (v11180 >> 0x20)
  t230 = (v11182 >> (zext<64>(extract<7:0>(v11173)) & 0x3f))
  t231 = (v11189 ^ v11167)
  t232 = (v11196 * v11156)
  t233 = (v11203 ^ v11135)
  t234 = (v11218 ^ v11216)
  t235 = (v11220 * v11216)
  t236 = (v11231 >> 0x3c)
  t237 = (v11240 >> 0x20)
  t238 = (v11242 >> (zext<64>(extract<7:0>(v11233)) & 0x3f))
  t239 = (v11214 ^ v11207)
  t240 = (v11249 ^ v11227)
  t241 = (v11263 * v11216)
  t242 = (v11270 ^ v11135)
  t243 = (v11281 ^ v11274)
  t244 = (v11283 | v11256)
  t245 = concat(0x0, ((v11302 == 1) ? 0x1 : 0x0))
  t246 = (v11033 ^ v11306)
  t247 = (v11308 * v11306)
  t248 = (v11319 >> 0x3c)
  t249 = (v11328 >> 0x20)
  t250 = (v11330 >> (zext<64>(extract<7:0>(v11321)) & 0x3f))
  t251 = (v11337 ^ v11315)
  t252 = (v11344 * v11306)
  t253 = (v11351 ^ v11135)
  t254 = concat(0x0, ((v11377 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v11381)
  t256 = (v11382 * v11148)
  t257 = (v11393 + v11389)
  t258 = (v11437 ^ v11435)
  t259 = (v11439 * v11435)
  t260 = (v11450 >> 0x3c)
  t261 = (v11459 >> 0x20)
  t262 = (v11461 >> (zext<64>(extract<7:0>(v11452)) & 0x3f))
  t263 = (v11433 - v11389)
  t264 = (v11468 ^ v11446)
  t265 = (v11487 * v11435)
  t266 = (v11500 ^ v11498)
  t267 = (v11502 * v11498)
  t268 = (v11513 >> 0x3c)
  t269 = (v11522 >> 0x20)
  t270 = (v11524 >> (zext<64>(extract<7:0>(v11515)) & 0x3f))
  t271 = (v11531 ^ v11509)
  t272 = (v11538 * v11498)
  t273 = (v11545 ^ v11494)
  t274 = (v11560 ^ v11558)
  t275 = (v11562 * v11558)
  t276 = (v11573 >> 0x3c)
  t277 = (v11582 >> 0x20)
  t278 = (v11584 >> (zext<64>(extract<7:0>(v11575)) & 0x3f))
  t279 = (v11556 ^ v11549)
  t280 = (v11591 ^ v11569)
  t281 = (v11605 * v11558)
  t282 = (v11612 ^ v11494)
  t283 = (v11623 ^ v11616)
  t284 = (v11625 | v11598)
  t285 = concat(0xd511a72e2d6e49, ((v11637 == 1) ? 0x1 : 0x0))
  t286 = (v11643 ^ v11641)
  t287 = (v11645 * v11641)
  t288 = (v11656 >> 0x3c)
  t289 = (v11665 >> 0x20)
  t290 = (v11667 >> (zext<64>(extract<7:0>(v11658)) & 0x3f))
  t291 = concat(0x0, (0x1 & ((v11637 == 1) ? 0x1 : 0x0)))
  t292 = (v11674 ^ v11652)
  t293 = (v11690 * v11641)
  t294 = (v11697 ^ v11494)
  t295 = concat(0x0, ((v11723 == 1) ? 0x1 : 0x0))
  t296 = (v11422 ^ v11727)
  t297 = (v11729 * v11727)
  t298 = (v11740 >> 0x3c)
  t299 = (v11749 >> 0x20)
  t300 = (v11751 >> (zext<64>(extract<7:0>(v11742)) & 0x3f))
  t301 = zext<?>(v11766)
  t302 = zext<?>(v11769)
  t303 = (v11758 ^ v11736)
  t304 = (v11777 * v11727)
  t305 = (v11784 ^ v11494)
  t306 = (v11788 - v11389)
  t307 = (v11795 - v11483)
  t308 = (v11811 + v11803)
  t309 = (v11813 * v11770)
  t310 = (v11483 + v11395)
  t311 = (v11833 + v11825)
  t312 = (v11835 + v11821)
  t313 = (v11894 + v11395)
  t314 = (v11770 | v11426)
  t315 = (v11928 * v11921)
  t316 = (v11930 + v11681)
  t317 = (v11942 + v11934)
  t318 = (v11944 + v11843)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2054)
  t334 = extract<55:48>(v2054)
  t335 = extract<47:40>(v2054)
  t336 = extract<39:32>(v2054)
  t337 = extract<31:24>(v2054)
  t338 = extract<23:16>(v2054)
  t339 = extract<15:8>(v2054)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2053)
  t362 = extract<55:48>(v2053)
  t363 = extract<47:40>(v2053)
  t364 = extract<39:32>(v2053)
  t365 = extract<31:24>(v2053)
  t366 = extract<23:16>(v2053)
  t367 = extract<15:8>(v2053)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2403)
  t383 = extract<55:48>(v2403)
  t384 = extract<47:40>(v2403)
  t385 = extract<39:32>(v2403)
  t386 = extract<31:24>(v2403)
  t387 = extract<23:16>(v2403)
  t388 = extract<15:8>(v2403)
  t389 = extract<63:56>(v2059)
  t390 = extract<55:48>(v2059)
  t391 = extract<47:40>(v2059)
  t392 = extract<39:32>(v2059)
  t393 = extract<31:24>(v2059)
  t394 = extract<23:16>(v2059)
  t395 = extract<15:8>(v2059)
  t396 = extract<63:56>(v2049)
  t397 = extract<55:48>(v2049)
  t398 = extract<47:40>(v2049)
  t399 = extract<39:32>(v2049)
  t400 = extract<31:24>(v2049)
  t401 = extract<23:16>(v2049)
  t402 = extract<15:8>(v2049)
  t403 = (v3039 - v3031)
  t404 = (extract<31:0>(v3024) + zext<?>(v3048))
  t405 = extract<63:56>(v3132)
  t406 = extract<55:48>(v3132)
  t407 = extract<47:40>(v3132)
  t408 = extract<39:32>(v3132)
  t409 = extract<31:24>(v3132)
  t410 = extract<23:16>(v3132)
  t411 = extract<15:8>(v3132)
  t412 = extract<63:56>(v3124)
  t413 = extract<55:48>(v3124)
  t414 = extract<47:40>(v3124)
  t415 = extract<39:32>(v3124)
  t416 = extract<31:24>(v3124)
  t417 = extract<23:16>(v3124)
  t418 = extract<15:8>(v3124)
  t419 = extract<63:56>(v3390)
  t420 = extract<55:48>(v3390)
  t421 = extract<47:40>(v3390)
  t422 = extract<39:32>(v3390)
  t423 = extract<31:24>(v3390)
  t424 = extract<23:16>(v3390)
  t425 = extract<15:8>(v3390)
  t426 = (v3438 - v3445)
  t427 = (extract<31:0>(v3470) & extract<31:0>(v3322))
  t428 = extract<63:56>(v3473)
  t429 = extract<55:48>(v3473)
  t430 = extract<47:40>(v3473)
  t431 = extract<39:32>(v3473)
  t432 = extract<31:24>(v3472)
  t433 = extract<23:16>(v3472)
  t434 = extract<15:8>(v3472)
  t435 = extract<63:56>(v5499)
  t436 = extract<55:48>(v5499)
  t437 = extract<47:40>(v5499)
  t438 = extract<39:32>(v5499)
  t439 = extract<31:24>(v5499)
  t440 = extract<23:16>(v5499)
  t441 = extract<15:8>(v5499)
  t442 = (v5772 - v5763)
  t443 = ((extract<31:0>(v5788) + 0x3fff) + zext<?>(v5797))
  t444 = (v6032 - v6017)
  t445 = ((extract<31:0>(v6061) + 0x3fff) + zext<?>(v6070))
  t446 = extract<63:56>(v6441)
  t447 = extract<55:48>(v6441)
  t448 = extract<47:40>(v6441)
  t449 = extract<39:32>(v6441)
  t450 = extract<31:24>(v6441)
  t451 = extract<23:16>(v6441)
  t452 = extract<15:8>(v6441)
  t453 = (v6715 - v6707)
  t454 = (extract<31:0>(v6700) + zext<?>(v6724))
  t455 = extract<63:56>(v6808)
  t456 = extract<55:48>(v6808)
  t457 = extract<47:40>(v6808)
  t458 = extract<39:32>(v6808)
  t459 = extract<31:24>(v6808)
  t460 = extract<23:16>(v6808)
  t461 = extract<15:8>(v6808)
  t462 = extract<63:56>(v6800)
  t463 = extract<55:48>(v6800)
  t464 = extract<47:40>(v6800)
  t465 = extract<39:32>(v6800)
  t466 = extract<31:24>(v6800)
  t467 = extract<23:16>(v6800)
  t468 = extract<15:8>(v6800)
  t469 = extract<63:56>(v7066)
  t470 = extract<55:48>(v7066)
  t471 = extract<47:40>(v7066)
  t472 = extract<39:32>(v7066)
  t473 = extract<31:24>(v7066)
  t474 = extract<23:16>(v7066)
  t475 = extract<15:8>(v7066)
  t476 = (v7114 - v7121)
  t477 = (extract<31:0>(v7146) & extract<31:0>(v6998))
  t478 = extract<63:56>(v7149)
  t479 = extract<55:48>(v7149)
  t480 = extract<47:40>(v7149)
  t481 = extract<39:32>(v7149)
  t482 = extract<31:24>(v7148)
  t483 = extract<23:16>(v7148)
  t484 = extract<15:8>(v7148)
  t485 = extract<63:56>(v9175)
  t486 = extract<55:48>(v9175)
  t487 = extract<47:40>(v9175)
  t488 = extract<39:32>(v9175)
  t489 = extract<31:24>(v9175)
  t490 = extract<23:16>(v9175)
  t491 = extract<15:8>(v9175)
  t492 = (v9448 - v9439)
  t493 = ((extract<31:0>(v9464) + 0x6cd62189) + zext<?>(v9473))
  t494 = (v9708 - v9693)
  t495 = ((extract<31:0>(v9737) + 0x6cd62189) + zext<?>(v9746))
  t496 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t497 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t498 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t499 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t500 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v9822, v9823, v9824, v9825, v9826, v9827, v9828, v9829)
  t501 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t502 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t503 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t504 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t505 = concat(v9197, v9198, v9199, v9200, v9201, v9202, v9203, v9204, v9186, v9187, v9188, v9189, v9190, v9191, v9192, v9193)
  t506 = extract<63:56>(v10117)
  t507 = extract<55:48>(v10117)
  t508 = extract<47:40>(v10117)
  t509 = extract<39:32>(v10117)
  t510 = extract<31:24>(v10117)
  t511 = extract<23:16>(v10117)
  t512 = extract<15:8>(v10117)
  t513 = (v11355 - v11362)
  t514 = (extract<31:0>(v11379) & extract<31:0>(v11304))
  t515 = (v11701 - v11708)
  t516 = (0x1 & ((v11637 == 1) ? 0x1 : 0x0))
  t517 = zext<?>(v11765)
  t518 = (extract<31:0>(v11725) & v11766)
  t519 = extract<63:56>(v11843)
  t520 = extract<55:48>(v11843)
  t521 = extract<47:40>(v11843)
  t522 = extract<39:32>(v11843)
  t523 = extract<31:24>(v11843)
  t524 = extract<23:16>(v11843)
  t525 = extract<15:8>(v11843)
  t526 = extract<63:56>(v11902)
  t527 = extract<55:48>(v11902)
  t528 = extract<47:40>(v11902)
  t529 = extract<39:32>(v11902)
  t530 = extract<31:24>(v11902)
  t531 = extract<23:16>(v11902)
  t532 = extract<15:8>(v11902)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413080d2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141126a3b: mov rbp, rsp
    rbp = v2770;

    // 0x141126a45: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141126a4d: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141126a59: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141126a61: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141126a9f: mov rax, rcx
    rax = v2792;

    // 0x141126aa2: mov r9, rcx
    r9 = v2792;

    // 0x141126aac: mov rsi, rax
    rsi = v2888;

    // 0x141126b1e: mov r9, r8
    r9 = v2807;

    // 0x141126b21: shr r9, 0x21
    r9 = t1;

    // 0x141126b2a: lea rdx, [r8 + rcx]
    rdx = t2;

    // 0x141126b2e: mov r14, r8
    r14 = v2807;

    // 0x141126b3b: and rdx, rax
    rdx = t3;

    // 0x141126b41: adc r9d, 0
    r9 = t4;

    // 0x141126b45: shl r9, 0x21
    r9 = t5;

    // 0x141126b53: mov r11, r14
    r11 = v3035;

    // 0x141126b56: xor r11, r8
    r11 = t6;

    // 0x141126b59: imul r11, r8
    r11 = t7;

    // 0x141126b5d: mov rcx, r11
    rcx = v3081;

    // 0x141126b60: shr rcx, 0x3c
    rcx = t8;

    // 0x141126b64: mov rsi, r11
    rsi = v3081;

    // 0x141126b67: shr rsi, 0x20
    rsi = t9;

    // 0x141126b6b: shr rsi, cl
    rsi = t10;

    // 0x141126b6e: or r9, rdx
    r9 = t11;

    // 0x141126b71: xor rsi, r11
    rsi = t12;

    // 0x141126b74: imul rsi, r8
    rsi = t13;

    // 0x141126b82: mov r8, r14
    r8 = v3035;

    // 0x141126b85: mov rax, r14
    rax = v3035;

    // 0x141126b88: xor r8, rdx
    r8 = t14;

    // 0x141126b8b: imul r8, rdx
    r8 = t15;

    // 0x141126b8f: mov rcx, r8
    rcx = v3141;

    // 0x141126b92: shr rcx, 0x3c
    rcx = t16;

    // 0x141126b96: mov r11, r8
    r11 = v3141;

    // 0x141126b99: shr r11, 0x20
    r11 = t17;

    // 0x141126b9d: shr r11, cl
    r11 = t18;

    // 0x141126ba0: xor r11, r8
    r11 = t19;

    // 0x141126ba3: imul r11, rdx
    r11 = t20;

    // 0x141126ba7: xor r11, rsi
    r11 = t21;

    // 0x141126bb4: xor r14, r11
    r14 = t22;

    // 0x141126bc1: mov r8, rax
    r8 = v3132;

    // 0x141126bc4: mov rdx, rax
    rdx = v3132;

    // 0x141126bce: xor r8, r10
    r8 = t23;

    // 0x141126bd1: imul r8, r10
    r8 = t24;

    // 0x141126bd5: mov rcx, r8
    rcx = v3221;

    // 0x141126bd8: shr rcx, 0x3c
    rcx = t25;

    // 0x141126bdc: mov r11, r8
    r11 = v3221;

    // 0x141126bdf: shr r11, 0x20
    r11 = t26;

    // 0x141126be3: shr r11, cl
    r11 = t27;

    // 0x141126be6: xor r11, r8
    r11 = t28;

    // 0x141126be9: imul r11, r10
    r11 = t29;

    // 0x141126bed: xor r11, rsi
    r11 = t30;

    // 0x141126bfe: xor rcx, r11
    rcx = t31;

    // 0x141126c08: sub r8, r9
    r8 = t32;

    // 0x141126c12: sub r9, r10
    r9 = t33;

    // 0x141126c18: or rcx, r14
    rcx = t34;

    // 0x141126c1b: sete r11b
    r11 = t35;

    // 0x141126c29: mov rax, r12
    rax = v2673;

    // 0x141126c2c: mov r12, rdx
    r12 = v3201;

    // 0x141126c2f: xor r12, r14
    r12 = t36;

    // 0x141126c32: imul r12, r14
    r12 = t37;

    // 0x141126c36: mov rcx, r12
    rcx = v3337;

    // 0x141126c39: shr rcx, 0x3c
    rcx = t38;

    // 0x141126c3d: mov r13, r12
    r13 = v3337;

    // 0x141126c40: shr r13, 0x20
    r13 = t39;

    // 0x141126c44: shr r13, cl
    r13 = t40;

    // 0x141126c4b: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141126c52: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141126c5d: mov rax, qword ptr [rax + 0xf0]
    rax = v2406;

    // 0x141126c6c: xor r13, r12
    r13 = t41;

    // 0x141126c6f: imul r13, r14
    r13 = t42;

    // 0x141126c73: xor r13, rsi
    r13 = t43;

    // 0x141126c83: mov rax, qword ptr [rbp - 0x68]
    rax = v3003;

    // 0x141126c90: sete al
    rax = t44;

    // 0x141126c93: and eax, r11d
    rax = t45;

    // 0x141126c96: imul r8, rax
    r8 = t46;

    // 0x141126c9a: mov rdx, rax
    rdx = v3473;

    // 0x141126ca1: add r8, r9
    r8 = t47;

    // 0x141126cbc: mov r12, rax
    r12 = v3526;

    // 0x141126cd0: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x141126d0c: mov r8, rdi
    r8 = v3606;

    // 0x141126d16: mov rcx, r8
    rcx = v3619;

    // 0x141126d1d: mov r9, r8
    r9 = v3619;

    // 0x141126d34: mov r14, rdi
    r14 = v3606;

    // 0x141126d3e: mov rcx, r14
    rcx = v3666;

    // 0x141126d45: mov r8, r14
    r8 = v3666;

    // 0x141126d67: mov rbx, rdi
    rbx = v3606;

    // 0x141126d71: mov rcx, rbx
    rcx = v3728;

    // 0x141126d78: mov r14, rbx
    r14 = v3728;

    // 0x141126db3: mov rbx, rdi
    rbx = v3606;

    // 0x141126dbd: mov rcx, rbx
    rcx = v3811;

    // 0x141126dc4: mov r14, rbx
    r14 = v3811;

    // 0x141126de9: add r10, rsi
    r10 = v3298;

    // 0x141126dfe: mov rax, r8
    rax = v3900;

    // 0x141126e97: or rcx, rdx
    rcx = v3484;

    // 0x141126e9a: imul rcx, rax
    rcx = t48;

    // 0x141126e9e: mov rax, qword ptr [rbp - 0x10]
    rax = v2888;

    // 0x141126ea2: sub rax, rsi
    rax = v4191;

    // 0x141126ea5: lea r13, [rax + rcx]
    r13 = t49;

    // 0x141126ea9: add r13, -0x40
    r13 = t50;

    // 0x141126eb7: mov r15, qword ptr [rbp - 0x40]
    r15 = v2809;

    // 0x141126ef6: mov r9, qword ptr [rbp - 0x50]
    r9 = v3403;

    // 0x141126efa: mov r8, r9
    r8 = v4269;

    // 0x141126efd: xor r8, rdx
    r8 = v4267;

    // 0x141126f04: mov rcx, r8
    rcx = v4280;

    // 0x141126f0b: mov rdi, r8
    rdi = v4280;

    // 0x141126f15: mov r10, qword ptr [rbp - 8]
    r10 = v2869;

    // 0x141126f1d: add rax, rsi
    rax = v4259;

    // 0x141126f31: mov r8, r9
    r8 = v4269;

    // 0x141126f34: mov rbx, r9
    rbx = v4269;

    // 0x141126f37: xor r8, rdx
    r8 = v4334;

    // 0x141126f3e: mov rcx, r8
    rcx = v4347;

    // 0x141126f45: mov rsi, r8
    rsi = v4347;

    // 0x141126f63: mov r11, rbx
    r11 = v4338;

    // 0x141126f66: xor r11, r9
    r11 = v4394;

    // 0x141126f6d: mov rcx, r11
    rcx = v4405;

    // 0x141126f74: mov r8, r11
    r8 = v4405;

    // 0x141126f9f: mov r9, rbx
    r9 = v4338;

    // 0x141126fa2: xor r9, rdi
    r9 = v4462;

    // 0x141126fa9: mov rcx, r9
    rcx = v4473;

    // 0x141126fb0: mov r11, r9
    r11 = v4473;

    // 0x141126ff5: mov r9, rbx
    r9 = v4338;

    // 0x141126ff8: mov r10, rbx
    r10 = v4338;

    // 0x141126ffb: xor r9, r8
    r9 = v4558;

    // 0x141127002: mov rcx, r9
    rcx = v4571;

    // 0x141127009: mov rbx, r9
    rbx = v4571;

    // 0x141127049: mov rbx, r14
    rbx = v4639;

    // 0x14112704c: xor rbx, r8
    rbx = v4643;

    // 0x141127053: mov rcx, rbx
    rcx = v4654;

    // 0x14112705a: mov rsi, rbx
    rsi = v4654;

    // 0x14112707c: mov r8, r14
    r8 = v4639;

    // 0x14112707f: xor r8, rdi
    r8 = v4705;

    // 0x141127086: mov rcx, r8
    rcx = v4716;

    // 0x14112708d: mov rdx, r8
    rdx = v4716;

    // 0x1411270ab: mov r8, r14
    r8 = v4639;

    // 0x1411270ae: xor r8, rdi
    r8 = v4763;

    // 0x1411270b5: mov rcx, r8
    rcx = v4774;

    // 0x1411270bc: mov rbx, r8
    rbx = v4774;

    // 0x1411270c3: shr rbx, cl
    rbx = v4789;

    // 0x1411270ea: mov r10, r15
    r10 = v4213;

    // 0x1411270f0: mov r11, qword ptr [rbp - 0x88]
    r11 = v3526;

    // 0x141127102: mov r15, r9
    r15 = v4690;

    // 0x141127116: sub r12, r9
    r12 = v4895;

    // 0x14112712e: mov r9, r14
    r9 = v4639;

    // 0x141127131: xor r9, rdi
    r9 = v4918;

    // 0x141127138: mov rcx, r9
    rcx = v4929;

    // 0x14112713f: mov r8, r9
    r8 = v4929;

    // 0x141127149: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3871;

    // 0x141127159: mov rcx, r11
    rcx = v4843;

    // 0x14112718b: xor r14, rax
    r14 = v5032;

    // 0x141127192: mov rcx, r14
    rcx = v5041;

    // 0x141127199: mov r13, r14
    r13 = v5041;

    // 0x1411271b0: mov r8, r10
    r8 = v4839;

    // 0x1411271b3: mov rdi, qword ptr [rbp - 8]
    rdi = v2869;

    // 0x1411271c4: mov r14, qword ptr [rbp - 0x90]
    r14 = v3132;

    // 0x1411271cb: mov rsi, r14
    rsi = v5103;

    // 0x1411271ce: xor rsi, rdx
    rsi = t51;

    // 0x1411271d1: imul rsi, rdx
    rsi = t52;

    // 0x1411271d5: mov rcx, rsi
    rcx = v5114;

    // 0x1411271d8: shr rcx, 0x3c
    rcx = t53;

    // 0x1411271dc: mov r9, rsi
    r9 = v5114;

    // 0x1411271df: shr r9, 0x20
    r9 = t54;

    // 0x1411271e3: shr r9, cl
    r9 = t55;

    // 0x1411271e6: mov rcx, rdi
    rcx = v5092;

    // 0x1411271e9: mov rax, qword ptr [rbp - 0x20]
    rax = v4167;

    // 0x1411271ef: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3473;

    // 0x1411271f5: xor r9, rsi
    r9 = t56;

    // 0x1411271f8: imul r9, rdx
    r9 = t57;

    // 0x1411271fc: xor r9, qword ptr [rbp - 0x28]
    r9 = t58;

    // 0x141127200: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4690;

    // 0x141127204: sub r9, rsi
    r9 = v5174;

    // 0x141127211: add r11, r9
    r11 = t59;

    // 0x141127214: mov rcx, r15
    rcx = v4876;

    // 0x141127217: sub rcx, r12
    rcx = v5201;

    // 0x14112721a: mov r15, r11
    r15 = v5193;

    // 0x14112721d: sub r15, r12
    r15 = v5211;

    // 0x141127220: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3377;

    // 0x141127224: add rdx, rsi
    rdx = v5221;

    // 0x14112722b: add rdx, r12
    rdx = v5223;

    // 0x14112723b: add rsi, rcx
    rsi = v5252;

    // 0x14112723e: mov r9, qword ptr [rbp - 0x18]
    r9 = v5014;

    // 0x141127246: add rdx, rsi
    rdx = v5242;

    // 0x141127249: sub rcx, rsi
    rcx = v5203;

    // 0x14112724c: sub r15, rsi
    r15 = v5213;

    // 0x141127259: add rsi, rcx
    rsi = v5298;

    // 0x141127268: add rdx, rsi
    rdx = v5274;

    // 0x14112726b: sub rcx, rsi
    rcx = v5282;

    // 0x14112726e: sub r15, rsi
    r15 = v5290;

    // 0x141127278: mov rbx, rax
    rbx = v5349;

    // 0x14112727b: add rdx, rcx
    rdx = v5325;

    // 0x14112727e: sub r15, rcx
    r15 = v5341;

    // 0x141127281: mov rsi, rdi
    rsi = v5156;

    // 0x14112728c: add r15, rdx
    r15 = v5357;

    // 0x14112729c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3390;

    // 0x1411272a3: sub rdx, rax
    rdx = t60;

    // 0x1411272b0: add rcx, rdx
    rcx = t61;

    // 0x1411272be: or rdx, qword ptr [rbp - 0x30]
    rdx = v2828;

    // 0x1411272c2: mov rdi, rbx
    rdi = v5355;

    // 0x1411272c9: or rdi, rsi
    rdi = v5373;

    // 0x1411272d0: or rdx, rdi
    rdx = v5440;

    // 0x1411272d3: imul rdx, rcx
    rdx = v5419;

    // 0x1411272e4: add rcx, rdx
    rcx = t62;

    // 0x1411272e7: mov r12, qword ptr [rbp - 0x60]
    r12 = v3326;

    // 0x1411272fe: mov r8, qword ptr [rbp - 0x58]
    r8 = v2792;

    // 0x141127302: mov rax, r8
    rax = v5533;

    // 0x141127309: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4845;

    // 0x14112730d: or rcx, r9
    rcx = v5268;

    // 0x141127326: add rdi, rax
    rdi = v5537;

    // 0x141127345: add r9, rdx
    r9 = v5587;

    // 0x141127356: mov rax, r14
    rax = v5103;

    // 0x141127359: xor r14, r10
    r14 = t63;

    // 0x14112735c: imul r14, r10
    r14 = t64;

    // 0x141127360: mov rcx, r14
    rcx = v5614;

    // 0x141127363: shr rcx, 0x3c
    rcx = t65;

    // 0x141127367: mov rsi, r14
    rsi = v5614;

    // 0x14112736a: shr rsi, 0x20
    rsi = t66;

    // 0x14112736e: shr rsi, cl
    rsi = t67;

    // 0x141127371: add rdi, r9
    rdi = v5571;

    // 0x141127374: sub rdx, r9
    rdx = v5581;

    // 0x141127377: xor rsi, r14
    rsi = t68;

    // 0x14112737a: imul rsi, r10
    rsi = t69;

    // 0x141127388: xor rax, r9
    rax = t70;

    // 0x14112738b: imul rax, r9
    rax = t71;

    // 0x14112738f: mov rcx, rax
    rcx = v5679;

    // 0x141127392: shr rcx, 0x3c
    rcx = t72;

    // 0x141127396: mov r10, rax
    r10 = v5679;

    // 0x141127399: shr r10, 0x20
    r10 = t73;

    // 0x14112739d: shr r10, cl
    r10 = t74;

    // 0x1411273a0: xor r10, rax
    r10 = t75;

    // 0x1411273a3: imul r10, r9
    r10 = t76;

    // 0x1411273a7: xor r10, rsi
    r10 = t77;

    // 0x1411273b4: xor rcx, r10
    rcx = t78;

    // 0x1411273c1: add r14, rcx
    r14 = t79;

    // 0x1411273ce: add rcx, rdx
    rcx = v5745;

    // 0x1411273d5: mov rax, r14
    rax = v5737;

    // 0x1411273e2: and rax, rsi
    rax = t80;

    // 0x1411273e5: lea r9, [r14 + r8]
    r9 = t81;

    // 0x1411273e9: and r9, rsi
    r9 = t82;

    // 0x1411273ec: mov rsi, r8
    rsi = v5533;

    // 0x1411273f3: shr r14, 0x21
    r14 = t83;

    // 0x1411273fa: adc r14d, esi
    r14 = t84;

    // 0x1411273fd: shl r14, 0x21
    r14 = t85;

    // 0x141127401: sub r9, r8
    r9 = t86;

    // 0x141127404: add r9, r14
    r9 = t87;

    // 0x141127411: imul r9, rax
    r9 = t88;

    // 0x141127415: add r9, rdx
    r9 = v5837;

    // 0x141127418: sub r9, rcx
    r9 = v5841;

    // 0x14112741b: add rcx, rdi
    rcx = v5643;

    // 0x14112741e: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5156;

    // 0x141127426: add rcx, r9
    rcx = v5857;

    // 0x141127431: mov r12, qword ptr [rbp - 0x10]
    r12 = v5543;

    // 0x141127435: mov rax, r12
    rax = v5890;

    // 0x141127438: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3403;

    // 0x14112746a: add rcx, rdx
    rcx = v5908;

    // 0x14112747b: mov r14, qword ptr [rbp - 0x68]
    r14 = v3003;

    // 0x14112747f: add r14, rdi
    r14 = v5932;

    // 0x141127482: add r14, rdx
    r14 = v5934;

    // 0x141127485: add rdx, rdi
    rdx = v5902;

    // 0x14112748d: mov rdi, r8
    rdi = v5533;

    // 0x141127494: add rdi, rdx
    rdi = v5964;

    // 0x141127497: sub rdi, r14
    rdi = v5968;

    // 0x1411274b1: xor rdi, r10
    rdi = t89;

    // 0x1411274be: add r10, rdi
    r10 = t90;

    // 0x1411274c1: mov rdi, r10
    rdi = v6005;

    // 0x1411274ce: and rdi, r9
    rdi = t91;

    // 0x1411274d1: add r8, r10
    r8 = t92;

    // 0x1411274d4: and r8, r9
    r8 = t93;

    // 0x1411274d7: add rcx, r14
    rcx = v5958;

    // 0x1411274da: mov r9, qword ptr [rbp - 0x20]
    r9 = v5355;

    // 0x1411274e2: add rcx, rax
    rcx = v6049;

    // 0x1411274e5: shr r10, 0x21
    r10 = t94;

    // 0x1411274ec: adc r10d, esi
    r10 = t95;

    // 0x1411274ef: shl r10, 0x21
    r10 = t96;

    // 0x1411274f3: or r10, r8
    r10 = t97;

    // 0x141127500: imul r10, rsi
    r10 = t98;

    // 0x141127504: add r10, rdx
    r10 = v6101;

    // 0x141127507: sub r10, r14
    r10 = v6105;

    // 0x14112750a: sub r10, rax
    r10 = v6113;

    // 0x14112750d: mov rsi, rbx
    rsi = v5865;

    // 0x141127514: add r10, rcx
    r10 = v6053;

    // 0x141127517: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3326;

    // 0x141127530: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3377;

    // 0x141127537: sub rax, qword ptr [rbp - 0x48]
    rax = v6167;

    // 0x141127548: mov rdi, r12
    rdi = v5890;

    // 0x14112754f: mov rax, qword ptr [rbp - 0x80]
    rax = v4876;

    // 0x141127553: sub rax, rcx
    rax = v6199;

    // 0x14112755a: sub r11, rcx
    r11 = v5193;

    // 0x14112755d: sub r11, rax
    r11 = v6213;

    // 0x141127564: add rcx, qword ptr [rbp - 0x28]
    rcx = v5223;

    // 0x141127568: add rcx, rax
    rcx = v6233;

    // 0x141127578: add rax, r11
    rax = v6251;

    // 0x141127594: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2794;

    // 0x141127598: mov rcx, rdx
    rcx = v6165;

    // 0x14112759e: add rcx, rax
    rcx = v6296;

    // 0x1411275a1: mov rax, rcx
    rax = v6304;

    // 0x1411275be: mov r12, rbx
    r12 = v6143;

    // 0x1411275cb: mov rdx, rdi
    rdx = v6193;

    // 0x1411275f1: add rdx, rdi
    rdx = v6367;

    // 0x1411275f9: sub rdi, rdx
    rdi = v6363;

    // 0x141127601: add rax, rsi
    rax = v6292;

    // 0x141127604: add rax, rdx
    rax = v6393;

    // 0x141127607: add rax, rdi
    rax = v6401;

    // 0x141127617: pop rbp
    rbp = v2057;

    // 0x141126a3b: mov rbp, rsp
    rbp = v6446;

    // 0x141126a45: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5871;

    // 0x141126a4d: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141126a59: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141126a61: mov rdi, qword ptr [r12 + 0x198]
    rdi = v6259;

    // 0x141126a9f: mov rax, rcx
    rax = v6468;

    // 0x141126aa2: mov r9, rcx
    r9 = v6468;

    // 0x141126aac: mov rsi, rax
    rsi = v6564;

    // 0x141126b1e: mov r9, r8
    r9 = v6483;

    // 0x141126b21: shr r9, 0x21
    r9 = t99;

    // 0x141126b2a: lea rdx, [r8 + rcx]
    rdx = t100;

    // 0x141126b2e: mov r14, r8
    r14 = v6483;

    // 0x141126b3b: and rdx, rax
    rdx = t101;

    // 0x141126b41: adc r9d, 0
    r9 = t102;

    // 0x141126b45: shl r9, 0x21
    r9 = t103;

    // 0x141126b53: mov r11, r14
    r11 = v6711;

    // 0x141126b56: xor r11, r8
    r11 = t104;

    // 0x141126b59: imul r11, r8
    r11 = t105;

    // 0x141126b5d: mov rcx, r11
    rcx = v6757;

    // 0x141126b60: shr rcx, 0x3c
    rcx = t106;

    // 0x141126b64: mov rsi, r11
    rsi = v6757;

    // 0x141126b67: shr rsi, 0x20
    rsi = t107;

    // 0x141126b6b: shr rsi, cl
    rsi = t108;

    // 0x141126b6e: or r9, rdx
    r9 = t109;

    // 0x141126b71: xor rsi, r11
    rsi = t110;

    // 0x141126b74: imul rsi, r8
    rsi = t111;

    // 0x141126b82: mov r8, r14
    r8 = v6711;

    // 0x141126b85: mov rax, r14
    rax = v6711;

    // 0x141126b88: xor r8, rdx
    r8 = t112;

    // 0x141126b8b: imul r8, rdx
    r8 = t113;

    // 0x141126b8f: mov rcx, r8
    rcx = v6817;

    // 0x141126b92: shr rcx, 0x3c
    rcx = t114;

    // 0x141126b96: mov r11, r8
    r11 = v6817;

    // 0x141126b99: shr r11, 0x20
    r11 = t115;

    // 0x141126b9d: shr r11, cl
    r11 = t116;

    // 0x141126ba0: xor r11, r8
    r11 = t117;

    // 0x141126ba3: imul r11, rdx
    r11 = t118;

    // 0x141126ba7: xor r11, rsi
    r11 = t119;

    // 0x141126bb4: xor r14, r11
    r14 = t120;

    // 0x141126bc1: mov r8, rax
    r8 = v6808;

    // 0x141126bc4: mov rdx, rax
    rdx = v6808;

    // 0x141126bce: xor r8, r10
    r8 = t121;

    // 0x141126bd1: imul r8, r10
    r8 = t122;

    // 0x141126bd5: mov rcx, r8
    rcx = v6897;

    // 0x141126bd8: shr rcx, 0x3c
    rcx = t123;

    // 0x141126bdc: mov r11, r8
    r11 = v6897;

    // 0x141126bdf: shr r11, 0x20
    r11 = t124;

    // 0x141126be3: shr r11, cl
    r11 = t125;

    // 0x141126be6: xor r11, r8
    r11 = t126;

    // 0x141126be9: imul r11, r10
    r11 = t127;

    // 0x141126bed: xor r11, rsi
    r11 = t128;

    // 0x141126bfe: xor rcx, r11
    rcx = t129;

    // 0x141126c08: sub r8, r9
    r8 = t130;

    // 0x141126c12: sub r9, r10
    r9 = t131;

    // 0x141126c18: or rcx, r14
    rcx = t132;

    // 0x141126c1b: sete r11b
    r11 = t133;

    // 0x141126c29: mov rax, r12
    rax = v6343;

    // 0x141126c2c: mov r12, rdx
    r12 = v6877;

    // 0x141126c2f: xor r12, r14
    r12 = t134;

    // 0x141126c32: imul r12, r14
    r12 = t135;

    // 0x141126c36: mov rcx, r12
    rcx = v7013;

    // 0x141126c39: shr rcx, 0x3c
    rcx = t136;

    // 0x141126c3d: mov r13, r12
    r13 = v7013;

    // 0x141126c40: shr r13, 0x20
    r13 = t137;

    // 0x141126c44: shr r13, cl
    r13 = t138;

    // 0x141126c4b: mov rcx, qword ptr [rax]
    rcx = v5390;

    // 0x141126c52: mov rcx, qword ptr [rax + 8]
    rcx = v5499;

    // 0x141126c5d: mov rax, qword ptr [rax + 0xf0]
    rax = v6135;

    // 0x141126c6c: xor r13, r12
    r13 = t139;

    // 0x141126c6f: imul r13, r14
    r13 = t140;

    // 0x141126c73: xor r13, rsi
    r13 = t141;

    // 0x141126c83: mov rax, qword ptr [rbp - 0x68]
    rax = v6679;

    // 0x141126c90: sete al
    rax = t142;

    // 0x141126c93: and eax, r11d
    rax = t143;

    // 0x141126c96: imul r8, rax
    r8 = t144;

    // 0x141126c9a: mov rdx, rax
    rdx = v7149;

    // 0x141126ca1: add r8, r9
    r8 = t145;

    // 0x141126cbc: mov r12, rax
    r12 = v7202;

    // 0x141126cd0: mov rax, qword ptr [rbp - 0x58]
    rax = v6468;

    // 0x141126d0c: mov r8, rdi
    r8 = v7282;

    // 0x141126d16: mov rcx, r8
    rcx = v7295;

    // 0x141126d1d: mov r9, r8
    r9 = v7295;

    // 0x141126d34: mov r14, rdi
    r14 = v7282;

    // 0x141126d3e: mov rcx, r14
    rcx = v7342;

    // 0x141126d45: mov r8, r14
    r8 = v7342;

    // 0x141126d67: mov rbx, rdi
    rbx = v7282;

    // 0x141126d71: mov rcx, rbx
    rcx = v7404;

    // 0x141126d78: mov r14, rbx
    r14 = v7404;

    // 0x141126db3: mov rbx, rdi
    rbx = v7282;

    // 0x141126dbd: mov rcx, rbx
    rcx = v7487;

    // 0x141126dc4: mov r14, rbx
    r14 = v7487;

    // 0x141126de5: imul rsi, r12
    rsi = v7274;

    // 0x141126dfe: mov rax, r8
    rax = v7576;

    // 0x141126e97: or rcx, rdx
    rcx = v7160;

    // 0x141126e9a: imul rcx, rax
    rcx = t146;

    // 0x141126e9e: mov rax, qword ptr [rbp - 0x10]
    rax = v6564;

    // 0x141126ea5: lea r13, [rax + rcx]
    r13 = t147;

    // 0x141126ea9: add r13, -0x40
    r13 = t148;

    // 0x141126eb7: mov r15, qword ptr [rbp - 0x40]
    r15 = v6485;

    // 0x141126ef6: mov r9, qword ptr [rbp - 0x50]
    r9 = v7079;

    // 0x141126efa: mov r8, r9
    r8 = v7945;

    // 0x141126efd: xor r8, rdx
    r8 = v7943;

    // 0x141126f04: mov rcx, r8
    rcx = v7956;

    // 0x141126f0b: mov rdi, r8
    rdi = v7956;

    // 0x141126f15: mov r10, qword ptr [rbp - 8]
    r10 = v6545;

    // 0x141126f1d: add rax, rsi
    rax = v7987;

    // 0x141126f31: mov r8, r9
    r8 = v7945;

    // 0x141126f34: mov rbx, r9
    rbx = v7945;

    // 0x141126f37: xor r8, rdx
    r8 = v8010;

    // 0x141126f3e: mov rcx, r8
    rcx = v8023;

    // 0x141126f45: mov rsi, r8
    rsi = v8023;

    // 0x141126f63: mov r11, rbx
    r11 = v8014;

    // 0x141126f66: xor r11, r9
    r11 = v8070;

    // 0x141126f6d: mov rcx, r11
    rcx = v8081;

    // 0x141126f74: mov r8, r11
    r8 = v8081;

    // 0x141126f9f: mov r9, rbx
    r9 = v8014;

    // 0x141126fa2: xor r9, rdi
    r9 = v8138;

    // 0x141126fa9: mov rcx, r9
    rcx = v8149;

    // 0x141126fb0: mov r11, r9
    r11 = v8149;

    // 0x141126ff5: mov r9, rbx
    r9 = v8014;

    // 0x141126ff8: mov r10, rbx
    r10 = v8014;

    // 0x141126ffb: xor r9, r8
    r9 = v8234;

    // 0x141127002: mov rcx, r9
    rcx = v8247;

    // 0x141127009: mov rbx, r9
    rbx = v8247;

    // 0x141127049: mov rbx, r14
    rbx = v8315;

    // 0x14112704c: xor rbx, r8
    rbx = v8319;

    // 0x141127053: mov rcx, rbx
    rcx = v8330;

    // 0x14112705a: mov rsi, rbx
    rsi = v8330;

    // 0x14112707c: mov r8, r14
    r8 = v8315;

    // 0x14112707f: xor r8, rdi
    r8 = v8381;

    // 0x141127086: mov rcx, r8
    rcx = v8392;

    // 0x14112708d: mov rdx, r8
    rdx = v8392;

    // 0x1411270ab: mov r8, r14
    r8 = v8315;

    // 0x1411270ae: xor r8, rdi
    r8 = v8439;

    // 0x1411270b5: mov rcx, r8
    rcx = v8450;

    // 0x1411270bc: mov rbx, r8
    rbx = v8450;

    // 0x1411270c3: shr rbx, cl
    rbx = v8465;

    // 0x1411270ea: mov r10, r15
    r10 = v7889;

    // 0x1411270f0: mov r11, qword ptr [rbp - 0x88]
    r11 = v7202;

    // 0x141127102: mov r15, r9
    r15 = v8366;

    // 0x141127116: sub r12, r9
    r12 = v8571;

    // 0x141127119: imul r12, r8
    r12 = v8573;

    // 0x14112712e: mov r9, r14
    r9 = v8315;

    // 0x141127131: xor r9, rdi
    r9 = v8594;

    // 0x141127138: mov rcx, r9
    rcx = v8605;

    // 0x14112713f: mov r8, r9
    r8 = v8605;

    // 0x141127149: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7547;

    // 0x141127159: mov rcx, r11
    rcx = v8519;

    // 0x14112718b: xor r14, rax
    r14 = v8708;

    // 0x141127192: mov rcx, r14
    rcx = v8717;

    // 0x141127199: mov r13, r14
    r13 = v8717;

    // 0x1411271b0: mov r8, r10
    r8 = v8515;

    // 0x1411271b3: mov rdi, qword ptr [rbp - 8]
    rdi = v6545;

    // 0x1411271c4: mov r14, qword ptr [rbp - 0x90]
    r14 = v6808;

    // 0x1411271cb: mov rsi, r14
    rsi = v8779;

    // 0x1411271ce: xor rsi, rdx
    rsi = t149;

    // 0x1411271d1: imul rsi, rdx
    rsi = t150;

    // 0x1411271d5: mov rcx, rsi
    rcx = v8790;

    // 0x1411271d8: shr rcx, 0x3c
    rcx = t151;

    // 0x1411271dc: mov r9, rsi
    r9 = v8790;

    // 0x1411271df: shr r9, 0x20
    r9 = t152;

    // 0x1411271e3: shr r9, cl
    r9 = t153;

    // 0x1411271e6: mov rcx, rdi
    rcx = v8768;

    // 0x1411271e9: mov rax, qword ptr [rbp - 0x20]
    rax = v7843;

    // 0x1411271ef: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7149;

    // 0x1411271f5: xor r9, rsi
    r9 = t154;

    // 0x1411271f8: imul r9, rdx
    r9 = t155;

    // 0x1411271fc: xor r9, qword ptr [rbp - 0x28]
    r9 = t156;

    // 0x141127200: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8366;

    // 0x141127204: sub r9, rsi
    r9 = v8850;

    // 0x141127211: add r11, r9
    r11 = t157;

    // 0x141127214: mov rcx, r15
    rcx = v8552;

    // 0x14112721a: mov r15, r11
    r15 = v8869;

    // 0x14112721d: sub r15, r12
    r15 = t158;

    // 0x141127220: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7053;

    // 0x141127224: add rdx, rsi
    rdx = v8897;

    // 0x14112723e: mov r9, qword ptr [rbp - 0x18]
    r9 = v8690;

    // 0x141127246: add rdx, rsi
    rdx = v8918;

    // 0x141127249: sub rcx, rsi
    rcx = v8879;

    // 0x14112724c: sub r15, rsi
    r15 = v8889;

    // 0x141127268: add rdx, rsi
    rdx = v8950;

    // 0x14112726b: sub rcx, rsi
    rcx = v8958;

    // 0x14112726e: sub r15, rsi
    r15 = v8966;

    // 0x141127278: mov rbx, rax
    rbx = v9025;

    // 0x14112727b: add rdx, rcx
    rdx = v9001;

    // 0x14112727e: sub r15, rcx
    r15 = v9017;

    // 0x141127281: mov rsi, rdi
    rsi = v8832;

    // 0x14112728c: add r15, rdx
    r15 = v9033;

    // 0x14112729c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7066;

    // 0x1411272a3: sub rdx, rax
    rdx = t159;

    // 0x1411272b0: add rcx, rdx
    rcx = t160;

    // 0x1411272be: or rdx, qword ptr [rbp - 0x30]
    rdx = v6504;

    // 0x1411272c2: mov rdi, rbx
    rdi = v9031;

    // 0x1411272c9: or rdi, rsi
    rdi = v9049;

    // 0x1411272d0: or rdx, rdi
    rdx = v9116;

    // 0x1411272d3: imul rdx, rcx
    rdx = v9095;

    // 0x1411272e4: add rcx, rdx
    rcx = t161;

    // 0x1411272e7: mov r12, qword ptr [rbp - 0x60]
    r12 = v7002;

    // 0x1411272fe: mov r8, qword ptr [rbp - 0x58]
    r8 = v6468;

    // 0x141127302: mov rax, r8
    rax = v9209;

    // 0x141127309: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8521;

    // 0x14112730d: or rcx, r9
    rcx = v9217;

    // 0x141127314: imul rcx, r8
    rcx = v9209;

    // 0x141127356: mov rax, r14
    rax = v8779;

    // 0x141127359: xor r14, r10
    r14 = t162;

    // 0x14112735c: imul r14, r10
    r14 = t163;

    // 0x141127360: mov rcx, r14
    rcx = v9290;

    // 0x141127363: shr rcx, 0x3c
    rcx = t164;

    // 0x141127367: mov rsi, r14
    rsi = v9290;

    // 0x14112736a: shr rsi, 0x20
    rsi = t165;

    // 0x14112736e: shr rsi, cl
    rsi = t166;

    // 0x141127371: add rdi, r9
    rdi = v9247;

    // 0x141127374: sub rdx, r9
    rdx = v9257;

    // 0x141127377: xor rsi, r14
    rsi = t167;

    // 0x14112737a: imul rsi, r10
    rsi = t168;

    // 0x141127388: xor rax, r9
    rax = t169;

    // 0x14112738b: imul rax, r9
    rax = t170;

    // 0x14112738f: mov rcx, rax
    rcx = v9355;

    // 0x141127392: shr rcx, 0x3c
    rcx = t171;

    // 0x141127396: mov r10, rax
    r10 = v9355;

    // 0x141127399: shr r10, 0x20
    r10 = t172;

    // 0x14112739d: shr r10, cl
    r10 = t173;

    // 0x1411273a0: xor r10, rax
    r10 = t174;

    // 0x1411273a3: imul r10, r9
    r10 = t175;

    // 0x1411273a7: xor r10, rsi
    r10 = t176;

    // 0x1411273b4: xor rcx, r10
    rcx = t177;

    // 0x1411273c1: add r14, rcx
    r14 = t178;

    // 0x1411273d5: mov rax, r14
    rax = v9413;

    // 0x1411273e2: and rax, rsi
    rax = t179;

    // 0x1411273e5: lea r9, [r14 + r8]
    r9 = t180;

    // 0x1411273e9: and r9, rsi
    r9 = t181;

    // 0x1411273ec: mov rsi, r8
    rsi = v9209;

    // 0x1411273f3: shr r14, 0x21
    r14 = t182;

    // 0x1411273fa: adc r14d, esi
    r14 = t183;

    // 0x1411273fd: shl r14, 0x21
    r14 = t184;

    // 0x141127401: sub r9, r8
    r9 = t185;

    // 0x141127404: add r9, r14
    r9 = t186;

    // 0x141127411: imul r9, rax
    r9 = t187;

    // 0x141127415: add r9, rdx
    r9 = t188;

    // 0x141127418: sub r9, rcx
    r9 = v9517;

    // 0x14112741b: add rcx, rdi
    rcx = v9319;

    // 0x14112741e: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8832;

    // 0x141127426: add rcx, r9
    rcx = v9533;

    // 0x141127431: mov r12, qword ptr [rbp - 0x10]
    r12 = v9219;

    // 0x141127435: mov rax, r12
    rax = v9566;

    // 0x141127438: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7079;

    // 0x14112746a: add rcx, rdx
    rcx = v9584;

    // 0x14112747b: mov r14, qword ptr [rbp - 0x68]
    r14 = v6679;

    // 0x14112747f: add r14, rdi
    r14 = v9608;

    // 0x141127482: add r14, rdx
    r14 = v9610;

    // 0x141127485: add rdx, rdi
    rdx = v9578;

    // 0x14112748d: mov rdi, r8
    rdi = v9209;

    // 0x141127494: add rdi, rdx
    rdi = v9640;

    // 0x141127497: sub rdi, r14
    rdi = v9644;

    // 0x1411274b1: xor rdi, r10
    rdi = t189;

    // 0x1411274be: add r10, rdi
    r10 = t190;

    // 0x1411274c1: mov rdi, r10
    rdi = v9681;

    // 0x1411274ce: and rdi, r9
    rdi = t191;

    // 0x1411274d1: add r8, r10
    r8 = t192;

    // 0x1411274d4: and r8, r9
    r8 = t193;

    // 0x1411274d7: add rcx, r14
    rcx = v9634;

    // 0x1411274da: mov r9, qword ptr [rbp - 0x20]
    r9 = v9031;

    // 0x1411274e2: add rcx, rax
    rcx = v9725;

    // 0x1411274e5: shr r10, 0x21
    r10 = t194;

    // 0x1411274ec: adc r10d, esi
    r10 = t195;

    // 0x1411274ef: shl r10, 0x21
    r10 = t196;

    // 0x1411274f3: or r10, r8
    r10 = t197;

    // 0x141127500: imul r10, rsi
    r10 = t198;

    // 0x141127504: add r10, rdx
    r10 = v9777;

    // 0x141127507: sub r10, r14
    r10 = v9781;

    // 0x14112750a: sub r10, rax
    r10 = v9789;

    // 0x14112750d: mov rsi, rbx
    rsi = v9541;

    // 0x141127514: add r10, rcx
    r10 = v9729;

    // 0x141127517: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7002;

    // 0x141127530: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7053;

    // 0x141127537: sub rax, qword ptr [rbp - 0x48]
    rax = v9843;

    // 0x141127548: mov rdi, r12
    rdi = v9566;

    // 0x14112754b: imul rcx, r12
    rcx = v9861;

    // 0x14112754f: mov rax, qword ptr [rbp - 0x80]
    rax = v8552;

    // 0x14112755a: sub r11, rcx
    r11 = t199;

    // 0x14112755d: sub r11, rax
    r11 = v9889;

    // 0x141127568: add rcx, rax
    rcx = v9909;

    // 0x141127578: add rax, r11
    rax = v9927;

    // 0x141127594: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6470;

    // 0x141127598: mov rcx, rdx
    rcx = v9841;

    // 0x14112759e: add rcx, rax
    rcx = v9972;

    // 0x1411275a1: mov rax, rcx
    rax = v9980;

    // 0x1411275be: mov r12, rbx
    r12 = v9819;

    // 0x1411275cb: mov rdx, rdi
    rdx = v9869;

    // 0x1411275ce: imul rax, rdi
    rax = v10021;

    // 0x1411275e3: imul rdi, rdx
    rdi = v10031;

    // 0x1411275f9: sub rdi, rdx
    rdi = v10039;

    // 0x141127604: add rax, rdx
    rax = v10069;

    // 0x141127607: add rax, rdi
    rax = v10077;

    // 0x141127617: pop rbp
    rbp = v6441;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v9935;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v10000;

    // 0x14038d534: mov rsp, r12
    rsp = v10019;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t200;
    zmm0 = t201;
    zmm0 = t202;
    zmm0 = t203;
    zmm0 = t204;
    zmm0 = t205;
    zmm0 = t206;
    zmm0 = t207;
    zmm0 = t208;
    zmm0 = t209;

    // 0x14038d56b: mov r12, rsp
    r12 = v10929;

    // 0x14023ec89: mov rdx, qword ptr [r12 + 8]
    rdx = v9175;

    // 0x14023ec98: mov rdi, rdx
    rdi = v11033;

    // 0x14023ec9b: xor rdi, rsi
    rdi = t210;

    // 0x14023ec9e: imul rdi, rsi
    rdi = t211;

    // 0x14023eca2: mov rcx, rdi
    rcx = v11046;

    // 0x14023eca5: shr rcx, 0x3c
    rcx = t212;

    // 0x14023eca9: mov r8, rdi
    r8 = v11046;

    // 0x14023ecac: shr r8, 0x20
    r8 = t213;

    // 0x14023ecb0: shr r8, cl
    r8 = t214;

    // 0x14023ecb3: mov rax, qword ptr [r12 + 0x198]
    rax = v10982;

    // 0x14023ecbb: xor r8, rdi
    r8 = t215;

    // 0x14023ecbe: imul r8, rsi
    r8 = t216;

    // 0x14023eccc: mov r9, rdx
    r9 = v11033;

    // 0x14023eccf: xor r9, rsi
    r9 = t217;

    // 0x14023ecd2: imul r9, rsi
    r9 = t218;

    // 0x14023ecd6: mov rcx, r9
    rcx = v11099;

    // 0x14023ecd9: shr rcx, 0x3c
    rcx = t219;

    // 0x14023ecdd: mov rdi, r9
    rdi = v11099;

    // 0x14023ece0: shr rdi, 0x20
    rdi = t220;

    // 0x14023ece4: shr rdi, cl
    rdi = t221;

    // 0x14023ece7: xor rdi, r9
    rdi = t222;

    // 0x14023ecea: imul rdi, rsi
    rdi = t223;

    // 0x14023ecee: xor r8, rdi
    r8 = t224;

    // 0x14023ecfb: add rsi, r8
    rsi = t225;

    // 0x14023ed08: mov r9, rdx
    r9 = v11033;

    // 0x14023ed0b: xor r9, r8
    r9 = t226;

    // 0x14023ed0e: imul r9, r8
    r9 = t227;

    // 0x14023ed12: mov rcx, r9
    rcx = v11167;

    // 0x14023ed15: shr rcx, 0x3c
    rcx = t228;

    // 0x14023ed19: mov r10, r9
    r10 = v11167;

    // 0x14023ed1c: shr r10, 0x20
    r10 = t229;

    // 0x14023ed20: shr r10, cl
    r10 = t230;

    // 0x14023ed23: xor r10, r9
    r10 = t231;

    // 0x14023ed26: imul r10, r8
    r10 = t232;

    // 0x14023ed2a: xor r10, rdi
    r10 = t233;

    // 0x14023ed41: mov r11, rdx
    r11 = v11033;

    // 0x14023ed44: xor r11, r9
    r11 = t234;

    // 0x14023ed47: imul r11, r9
    r11 = t235;

    // 0x14023ed4b: mov rcx, r11
    rcx = v11227;

    // 0x14023ed4e: shr rcx, 0x3c
    rcx = t236;

    // 0x14023ed52: mov rbx, r11
    rbx = v11227;

    // 0x14023ed55: shr rbx, 0x20
    rbx = t237;

    // 0x14023ed59: shr rbx, cl
    rbx = t238;

    // 0x14023ed5c: xor r8, r10
    r8 = t239;

    // 0x14023ed5f: xor rbx, r11
    rbx = t240;

    // 0x14023ed62: imul rbx, r9
    rbx = t241;

    // 0x14023ed66: xor rbx, rdi
    rbx = t242;

    // 0x14023ed73: xor rcx, rbx
    rcx = t243;

    // 0x14023ed78: or rcx, r8
    rcx = t244;

    // 0x14023ed7b: sete bl
    rbx = t245;

    // 0x14023ed88: xor rdx, r8
    rdx = t246;

    // 0x14023ed8b: imul rdx, r8
    rdx = t247;

    // 0x14023ed8f: mov rcx, rdx
    rcx = v11315;

    // 0x14023ed92: shr rcx, 0x3c
    rcx = t248;

    // 0x14023ed96: mov r9, rdx
    r9 = v11315;

    // 0x14023ed99: shr r9, 0x20
    r9 = t249;

    // 0x14023ed9d: shr r9, cl
    r9 = t250;

    // 0x14023eda0: xor r9, rdx
    r9 = t251;

    // 0x14023eda3: imul r9, r8
    r9 = t252;

    // 0x14023eda7: xor r9, rdi
    r9 = t253;

    // 0x14023edb9: sete dil
    rdi = t254;

    // 0x14023edbd: and edi, ebx
    rdi = t255;

    // 0x14023edbf: imul rdi, rsi
    rdi = t256;

    // 0x14023edc3: mov rdx, qword ptr [r12]
    rdx = v10961;

    // 0x14023edc7: add rdx, rdi
    rdx = t257;

    // 0x14023eddc: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14023edfc: mov r14, r9
    r14 = v11422;

    // 0x14023edff: xor r14, r11
    r14 = t258;

    // 0x14023ee02: imul r14, r11
    r14 = t259;

    // 0x14023ee06: mov rcx, r14
    rcx = v11446;

    // 0x14023ee09: shr rcx, 0x3c
    rcx = t260;

    // 0x14023ee0d: mov r10, r14
    r10 = v11446;

    // 0x14023ee10: shr r10, 0x20
    r10 = t261;

    // 0x14023ee14: shr r10, cl
    r10 = t262;

    // 0x14023ee17: sub r8, rdi
    r8 = t263;

    // 0x14023ee1a: imul r8, rsi
    r8 = v11475;

    // 0x14023ee1e: xor r10, r14
    r10 = t264;

    // 0x14023ee21: imul r10, r11
    r10 = t265;

    // 0x14023ee2f: mov r14, r9
    r14 = v11422;

    // 0x14023ee32: xor r14, r11
    r14 = t266;

    // 0x14023ee35: imul r14, r11
    r14 = t267;

    // 0x14023ee39: mov rcx, r14
    rcx = v11509;

    // 0x14023ee3c: shr rcx, 0x3c
    rcx = t268;

    // 0x14023ee40: mov r15, r14
    r15 = v11509;

    // 0x14023ee43: shr r15, 0x20
    r15 = t269;

    // 0x14023ee47: shr r15, cl
    r15 = t270;

    // 0x14023ee4a: xor r15, r14
    r15 = t271;

    // 0x14023ee4d: imul r15, r11
    r15 = t272;

    // 0x14023ee51: xor r15, r10
    r15 = t273;

    // 0x14023ee68: mov r13, r9
    r13 = v11422;

    // 0x14023ee6b: xor r13, r14
    r13 = t274;

    // 0x14023ee6e: imul r13, r14
    r13 = t275;

    // 0x14023ee72: mov rcx, r13
    rcx = v11569;

    // 0x14023ee75: shr rcx, 0x3c
    rcx = t276;

    // 0x14023ee79: mov rbp, r13
    rbp = v11569;

    // 0x14023ee7c: shr rbp, 0x20
    rbp = t277;

    // 0x14023ee80: shr rbp, cl
    rbp = t278;

    // 0x14023ee83: xor r11, r15
    r11 = t279;

    // 0x14023ee86: xor rbp, r13
    rbp = t280;

    // 0x14023ee89: imul rbp, r14
    rbp = t281;

    // 0x14023ee8d: xor rbp, r10
    rbp = t282;

    // 0x14023ee9a: xor rcx, rbp
    rcx = t283;

    // 0x14023ee9d: or rcx, r11
    rcx = t284;

    // 0x14023eea0: sete r14b
    r14 = t285;

    // 0x14023eeae: mov r13, r9
    r13 = v11422;

    // 0x14023eeb1: xor r13, r15
    r13 = t286;

    // 0x14023eeb4: imul r13, r15
    r13 = t287;

    // 0x14023eeb8: mov rcx, r13
    rcx = v11652;

    // 0x14023eebb: shr rcx, 0x3c
    rcx = t288;

    // 0x14023eebf: mov rbp, r13
    rbp = v11652;

    // 0x14023eec2: shr rbp, 0x20
    rbp = t289;

    // 0x14023eec6: shr rbp, cl
    rbp = t290;

    // 0x14023eed1: and bl, r14b
    rbx = t291;

    // 0x14023eed4: xor rbp, r13
    rbp = t292;

    // 0x14023eed7: imul rbp, r15
    rbp = t293;

    // 0x14023eedb: xor rbp, r10
    rbp = t294;

    // 0x14023eeee: sete r14b
    r14 = t295;

    // 0x14023eefc: xor r9, r15
    r9 = t296;

    // 0x14023eeff: imul r9, r15
    r9 = t297;

    // 0x14023ef03: mov rcx, r9
    rcx = v11736;

    // 0x14023ef06: shr rcx, 0x3c
    rcx = t298;

    // 0x14023ef0a: mov r13, r9
    r13 = v11736;

    // 0x14023ef0d: shr r13, 0x20
    r13 = t299;

    // 0x14023ef11: shr r13, cl
    r13 = t300;

    // 0x14023ef14: movzx ecx, bl
    rcx = t301;

    // 0x14023ef17: and r14d, ecx
    r14 = t302;

    // 0x14023ef1a: xor r13, r9
    r13 = t303;

    // 0x14023ef1d: imul r13, r15
    r13 = t304;

    // 0x14023ef21: xor r13, r10
    r13 = t305;

    // 0x14023ef24: sub r13, rdi
    r13 = t306;

    // 0x14023ef27: sub r13, r8
    r13 = t307;

    // 0x14023ef34: add rcx, r13
    rcx = t308;

    // 0x14023ef37: imul rcx, r14
    rcx = t309;

    // 0x14023ef3b: add r8, rdx
    r8 = t310;

    // 0x14023ef48: add rdi, r8
    rdi = t311;

    // 0x14023ef4b: add rdi, rcx
    rdi = t312;

    // 0x14023ef81: add rax, rdx
    rax = t313;

    // 0x14023ef8c: or r14, rsi
    r14 = t314;

    // 0x14023ef99: imul rax, r14
    rax = t315;

    // 0x14023ef9d: add rax, r11
    rax = t316;

    // 0x14023efaa: add rcx, rax
    rcx = t317;

    // 0x14023efad: add rcx, rdi
    rcx = t318;

    // 0x14023efb0: pop rbp
    rbp = v10117;

    // 0x14043e896: mov rsp, r12
    rsp = v10938;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9175;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043e8a6: ret
    rsp = 0x7fff001ff050;

    // 0x14049eded: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = 0x14049edf2;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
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
    *(uint8_t*)0x7fff001fee77 = t326;
    *(uint8_t*)0x7fff001fee76 = t327;
    *(uint8_t*)0x7fff001fee75 = t328;
    *(uint8_t*)0x7fff001fee74 = t329;
    *(uint8_t*)0x7fff001fee73 = t330;
    *(uint8_t*)0x7fff001fee72 = t331;
    *(uint8_t*)0x7fff001fee71 = t332;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t333;
    *(uint8_t*)0x7fff001fee96 = t334;
    *(uint8_t*)0x7fff001fee95 = t335;
    *(uint8_t*)0x7fff001fee94 = t336;
    *(uint8_t*)0x7fff001fee93 = t337;
    *(uint8_t*)0x7fff001fee92 = t338;
    *(uint8_t*)0x7fff001fee91 = t339;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t361;
    *(uint8_t*)0x7fff001fef3e = t362;
    *(uint8_t*)0x7fff001fef3d = t363;
    *(uint8_t*)0x7fff001fef3c = t364;
    *(uint8_t*)0x7fff001fef3b = t365;
    *(uint8_t*)0x7fff001fef3a = t366;
    *(uint8_t*)0x7fff001fef39 = t367;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t368;
    *(uint8_t*)0x7fff001fef46 = t369;
    *(uint8_t*)0x7fff001fef45 = t370;
    *(uint8_t*)0x7fff001fef44 = t371;
    *(uint8_t*)0x7fff001fef43 = t372;
    *(uint8_t*)0x7fff001fef42 = t373;
    *(uint8_t*)0x7fff001fef41 = t374;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t382;
    *(uint8_t*)0x7fff001fef96 = t383;
    *(uint8_t*)0x7fff001fef95 = t384;
    *(uint8_t*)0x7fff001fef94 = t385;
    *(uint8_t*)0x7fff001fef93 = t386;
    *(uint8_t*)0x7fff001fef92 = t387;
    *(uint8_t*)0x7fff001fef91 = t388;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14049edfc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413080e3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413080f4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141126a3a: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141126a55: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x141126a75: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x32edc3c226c97331;

    // 0x141126a7c: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2828;

    // 0x141126a8d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x32edc3c226c97332;

    // 0x141126a90: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x141126aa5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141126aaf: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x141126b0b: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2869;

    // 0x141126b1a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3003;

    // 0x141126b3e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x141126b41: adc r9d, 0
    *(bytes<0>*)<sym> = t404;

    // 0x141126bc7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t405;
    *(uint8_t*)0x7fff001feda6 = t406;
    *(uint8_t*)0x7fff001feda5 = t407;
    *(uint8_t*)0x7fff001feda4 = t408;
    *(uint8_t*)0x7fff001feda3 = t409;
    *(uint8_t*)0x7fff001feda2 = t410;
    *(uint8_t*)0x7fff001feda1 = t411;
    *(uint64_t*)0x7fff001feda0 = v3132;

    // 0x141126bf0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t412;
    *(uint8_t*)0x7fff001fee0e = t413;
    *(uint8_t*)0x7fff001fee0d = t414;
    *(uint8_t*)0x7fff001fee0c = t415;
    *(uint8_t*)0x7fff001fee0b = t416;
    *(uint8_t*)0x7fff001fee0a = t417;
    *(uint8_t*)0x7fff001fee09 = t418;
    *(uint64_t*)0x7fff001fee08 = v3124;

    // 0x141126c47: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3326;

    // 0x141126c4e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3377;

    // 0x141126c56: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t419;
    *(uint8_t*)0x7fff001fed9e = t420;
    *(uint8_t*)0x7fff001fed9d = t421;
    *(uint8_t*)0x7fff001fed9c = t422;
    *(uint8_t*)0x7fff001fed9b = t423;
    *(uint8_t*)0x7fff001fed9a = t424;
    *(uint8_t*)0x7fff001fed99 = t425;
    *(uint64_t*)0x7fff001fed98 = v3390;

    // 0x141126c64: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3403;

    // 0x141126c68: mov qword ptr [rbx + r10], r15
    *(uint64_t*)0x7fff001fed88 = v2939;

    // 0x141126c80: cmp r13, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x141126c87: mov qword ptr [rdi + r10], rax
    *(uint64_t*)0x7fff001fed88 = v3455;

    // 0x141126c93: and eax, r11d
    *(bytes<0>*)<sym> = t427;

    // 0x141126c9d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t428;
    *(uint8_t*)0x7fff001fedfe = t429;
    *(uint8_t*)0x7fff001fedfd = t430;
    *(uint8_t*)0x7fff001fedfc = t431;
    *(uint8_t*)0x7fff001fedfb = t432;
    *(uint8_t*)0x7fff001fedfa = t433;
    *(uint8_t*)0x7fff001fedf9 = t434;
    *(uint64_t*)0x7fff001fedf8 = v3473;

    // 0x141126cb5: cmp qword ptr [rbp - 0x40], rcx
    *(bytes<0>*)<sym> = 0xa198dde1e9671d22;

    // 0x141126cbf: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3526;

    // 0x141126ced: cmp rsi, 0x40
    *(bytes<0>*)<sym> = 0x75eac8d000;

    // 0x141126dec: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3871;

    // 0x141126e31: test r14d, r14d
    *(bytes<0>*)<sym> = 0x6104;

    // 0x141126e44: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x3;

    // 0x141126e53: test r13d, r13d
    *(bytes<0>*)<sym> = 0x139e;

    // 0x141126e67: cmp r9w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141126e93: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4167;

    // 0x14112702a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8109de14508da4fb;

    // 0x1411270fa: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4845;

    // 0x1411270fe: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4690;

    // 0x141127108: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4876;

    // 0x14112714d: mov qword ptr [r13 + rcx], rax
    *(uint64_t*)0x7fff001fed88 = v4315;

    // 0x14112716c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd14485b0df75dabb;

    // 0x14112717d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5014;

    // 0x141127227: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5223;

    // 0x141127264: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5308;

    // 0x141127284: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5156;

    // 0x1411272c5: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v5355;

    // 0x1411272cc: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5460;

    // 0x1411272eb: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v5390;

    // 0x1411272ef: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
    *(uint64_t*)0x7fff001fee48 = v5499;

    // 0x141127310: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5543;

    // 0x1411273f7: cmp r9, rax
    *(bytes<0>*)<sym> = t442;

    // 0x1411273fa: adc r14d, esi
    *(bytes<0>*)<sym> = t443;

    // 0x141127429: mov qword ptr [r12 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v5871;

    // 0x1411274e9: cmp r8, rdi
    *(bytes<0>*)<sym> = t444;

    // 0x1411274ec: adc r10d, esi
    *(bytes<0>*)<sym> = t445;

    // 0x14112751b: mov qword ptr [rbx + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v6135;

    // 0x14112757b: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6259;

    // 0x1411275b7: mov qword ptr [rbx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6324;

    // 0x141126a3a: push rbp
    *(uint8_t*)0x7fff001fee37 = t446;
    *(uint8_t*)0x7fff001fee36 = t447;
    *(uint8_t*)0x7fff001fee35 = t448;
    *(uint8_t*)0x7fff001fee34 = t449;
    *(uint8_t*)0x7fff001fee33 = t450;
    *(uint8_t*)0x7fff001fee32 = t451;
    *(uint8_t*)0x7fff001fee31 = t452;
    *(uint64_t*)0x7fff001fee30 = v6441;

    // 0x141126a55: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v6470;

    // 0x141126a75: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9978156d99cdfacb;

    // 0x141126a7c: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6504;

    // 0x141126a8d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9978156d99cdfacc;

    // 0x141126a90: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x81;
    *(uint8_t*)0x7fff001fedf6 = 0xb3;
    *(uint8_t*)0x7fff001fedf5 = 0x52;
    *(uint8_t*)0x7fff001fedf4 = 0x23;
    *(uint8_t*)0x7fff001fedf3 = 0x4a;
    *(uint8_t*)0x7fff001fedf2 = 0x15;
    *(uint8_t*)0x7fff001fedf1 = 0x62;
    *(uint64_t*)0x7fff001fedf0 = v6485;

    // 0x141126aa5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xd9;
    *(uint8_t*)0x7fff001fedde = 0xac;
    *(uint8_t*)0x7fff001feddd = 0x43;
    *(uint8_t*)0x7fff001feddc = 0x13;
    *(uint8_t*)0x7fff001feddb = 0x7e;
    *(uint8_t*)0x7fff001fedda = 0x24;
    *(uint8_t*)0x7fff001fedd9 = 0x50;
    *(uint64_t*)0x7fff001fedd8 = v6468;

    // 0x141126aaf: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6564;

    // 0x141126b0b: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v6545;

    // 0x141126b1a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x87;
    *(uint8_t*)0x7fff001fedce = 0xd7;
    *(uint8_t*)0x7fff001fedcd = 0x5f;
    *(uint8_t*)0x7fff001fedcc = 0xc9;
    *(uint8_t*)0x7fff001fedcb = 0xbf;
    *(uint8_t*)0x7fff001fedca = 0x38;
    *(uint8_t*)0x7fff001fedc9 = 0xb7;
    *(uint64_t*)0x7fff001fedc8 = v6679;

    // 0x141126b3e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x141126b41: adc r9d, 0
    *(bytes<0>*)<sym> = t454;

    // 0x141126bc7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t455;
    *(uint8_t*)0x7fff001feda6 = t456;
    *(uint8_t*)0x7fff001feda5 = t457;
    *(uint8_t*)0x7fff001feda4 = t458;
    *(uint8_t*)0x7fff001feda3 = t459;
    *(uint8_t*)0x7fff001feda2 = t460;
    *(uint8_t*)0x7fff001feda1 = t461;
    *(uint64_t*)0x7fff001feda0 = v6808;

    // 0x141126bf0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t462;
    *(uint8_t*)0x7fff001fee0e = t463;
    *(uint8_t*)0x7fff001fee0d = t464;
    *(uint8_t*)0x7fff001fee0c = t465;
    *(uint8_t*)0x7fff001fee0b = t466;
    *(uint8_t*)0x7fff001fee0a = t467;
    *(uint8_t*)0x7fff001fee09 = t468;
    *(uint64_t*)0x7fff001fee08 = v6800;

    // 0x141126c47: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v7002;

    // 0x141126c4e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xa3;
    *(uint8_t*)0x7fff001fedc6 = 0x40;
    *(uint8_t*)0x7fff001fedc5 = 0xbb;
    *(uint8_t*)0x7fff001fedc4 = 0x37;
    *(uint8_t*)0x7fff001fedc3 = 0xb3;
    *(uint8_t*)0x7fff001fedc2 = 0x25;
    *(uint8_t*)0x7fff001fedc1 = 0x4f;
    *(uint64_t*)0x7fff001fedc0 = v7053;

    // 0x141126c56: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t469;
    *(uint8_t*)0x7fff001fed9e = t470;
    *(uint8_t*)0x7fff001fed9d = t471;
    *(uint8_t*)0x7fff001fed9c = t472;
    *(uint8_t*)0x7fff001fed9b = t473;
    *(uint8_t*)0x7fff001fed9a = t474;
    *(uint8_t*)0x7fff001fed99 = t475;
    *(uint64_t*)0x7fff001fed98 = v7066;

    // 0x141126c64: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7079;

    // 0x141126c68: mov qword ptr [rbx + r10], r15
    *(uint64_t*)0x7fff001fed88 = v6615;

    // 0x141126c80: cmp r13, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x141126c87: mov qword ptr [rdi + r10], rax
    *(uint8_t*)0x7fff001fed8f = 0x87;
    *(uint8_t*)0x7fff001fed8e = 0xd7;
    *(uint8_t*)0x7fff001fed8d = 0x5f;
    *(uint8_t*)0x7fff001fed8c = 0xc9;
    *(uint8_t*)0x7fff001fed8b = 0xbf;
    *(uint8_t*)0x7fff001fed8a = 0x38;
    *(uint8_t*)0x7fff001fed89 = 0xb7;
    *(uint64_t*)0x7fff001fed88 = v7131;

    // 0x141126c93: and eax, r11d
    *(bytes<0>*)<sym> = t477;

    // 0x141126c9d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t478;
    *(uint8_t*)0x7fff001fedfe = t479;
    *(uint8_t*)0x7fff001fedfd = t480;
    *(uint8_t*)0x7fff001fedfc = t481;
    *(uint8_t*)0x7fff001fedfb = t482;
    *(uint8_t*)0x7fff001fedfa = t483;
    *(uint8_t*)0x7fff001fedf9 = t484;
    *(uint64_t*)0x7fff001fedf8 = v7149;

    // 0x141126cb5: cmp qword ptr [rbp - 0x40], rcx
    *(bytes<0>*)<sym> = 0x8232f8d5c6ba4bc;

    // 0x141126cbf: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7202;

    // 0x141126ced: cmp rsi, 0x40
    *(bytes<0>*)<sym> = 0xff001ff000;

    // 0x141126dec: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7547;

    // 0x141126e31: test r14d, r14d
    *(bytes<0>*)<sym> = 0x488e;

    // 0x141126e44: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x3;

    // 0x141126e53: test r13d, r13d
    *(bytes<0>*)<sym> = 0x18e;

    // 0x141126e67: cmp r9w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141126e93: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7843;

    // 0x14112702a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8109de14508da4fb;

    // 0x1411270fa: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8521;

    // 0x1411270fe: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8366;

    // 0x141127108: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8552;

    // 0x14112714d: mov qword ptr [r13 + rcx], rax
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v7991;

    // 0x14112716c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd14485b0df75dabb;

    // 0x14112717d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8690;

    // 0x141127227: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xa3;
    *(uint8_t*)0x7fff001fee0e = 0x40;
    *(uint8_t*)0x7fff001fee0d = 0xbb;
    *(uint8_t*)0x7fff001fee0c = 0x37;
    *(uint8_t*)0x7fff001fee0b = 0xb3;
    *(uint8_t*)0x7fff001fee0a = 0x25;
    *(uint8_t*)0x7fff001fee09 = 0x4f;
    *(uint64_t*)0x7fff001fee08 = v8899;

    // 0x141127264: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8984;

    // 0x141127284: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8832;

    // 0x1411272c5: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9031;

    // 0x1411272cc: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9136;

    // 0x1411272eb: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0xcf;
    *(uint8_t*)0x7fff001fee46 = 0x6c;
    *(uint8_t*)0x7fff001fee45 = 0xac;
    *(uint8_t*)0x7fff001fee44 = 0x4f;
    *(uint8_t*)0x7fff001fee43 = 0x48;
    *(uint8_t*)0x7fff001fee42 = 0x16;
    *(uint8_t*)0x7fff001fee41 = 0x4a;
    *(uint64_t*)0x7fff001fee40 = v9066;

    // 0x1411272ef: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t485;
    *(uint8_t*)0x7fff001fee4e = t486;
    *(uint8_t*)0x7fff001fee4d = t487;
    *(uint8_t*)0x7fff001fee4c = t488;
    *(uint8_t*)0x7fff001fee4b = t489;
    *(uint8_t*)0x7fff001fee4a = t490;
    *(uint8_t*)0x7fff001fee49 = t491;
    *(uint64_t*)0x7fff001fee48 = v9175;

    // 0x141127310: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9219;

    // 0x1411273f7: cmp r9, rax
    *(bytes<0>*)<sym> = t492;

    // 0x1411273fa: adc r14d, esi
    *(bytes<0>*)<sym> = t493;

    // 0x141127429: mov qword ptr [r12 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v9547;

    // 0x1411274e9: cmp r8, rdi
    *(bytes<0>*)<sym> = t494;

    // 0x1411274ec: adc r10d, esi
    *(bytes<0>*)<sym> = t495;

    // 0x14112751b: mov qword ptr [rbx + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v9811;

    // 0x14112757b: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9935;

    // 0x1411275b7: mov qword ptr [rbx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10000;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v10121;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x480000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t496;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2644;
    *(uint8_t*)0x7fff001ff006 = v2645;
    *(uint8_t*)0x7fff001ff005 = v2646;
    *(uint8_t*)0x7fff001ff004 = v2647;
    *(uint8_t*)0x7fff001ff003 = v2648;
    *(uint8_t*)0x7fff001ff002 = v2649;
    *(uint8_t*)0x7fff001ff001 = v2650;
    *(uint8_t*)0x7fff001ff000 = v2651;
    *(uint8_t*)0x7fff001fefff = v2625;
    *(uint8_t*)0x7fff001feffe = v2626;
    *(uint8_t*)0x7fff001feffd = v2627;
    *(uint8_t*)0x7fff001feffc = v2628;
    *(uint8_t*)0x7fff001feffb = v2629;
    *(uint8_t*)0x7fff001feffa = v2630;
    *(uint8_t*)0x7fff001feff9 = v2631;
    *(uint128_t*)0x7fff001feff8 = v10207;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t497;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2595;
    *(uint8_t*)0x7fff001fefe6 = v2596;
    *(uint8_t*)0x7fff001fefe5 = v2597;
    *(uint8_t*)0x7fff001fefe4 = v2598;
    *(uint8_t*)0x7fff001fefe3 = v2599;
    *(uint8_t*)0x7fff001fefe2 = v2600;
    *(uint8_t*)0x7fff001fefe1 = v2601;
    *(uint8_t*)0x7fff001fefdf = v2584;
    *(uint8_t*)0x7fff001fefde = v2585;
    *(uint8_t*)0x7fff001fefdd = v2586;
    *(uint8_t*)0x7fff001fefdc = v2587;
    *(uint8_t*)0x7fff001fefdb = v2588;
    *(uint8_t*)0x7fff001fefda = v2589;
    *(uint8_t*)0x7fff001fefd9 = v2590;
    *(uint128_t*)0x7fff001fefd8 = v10268;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t498;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2535;
    *(uint8_t*)0x7fff001fefb6 = v2536;
    *(uint8_t*)0x7fff001fefb5 = v2537;
    *(uint8_t*)0x7fff001fefb4 = v2538;
    *(uint8_t*)0x7fff001fefb3 = v2539;
    *(uint8_t*)0x7fff001fefb2 = v2540;
    *(uint8_t*)0x7fff001fefb1 = v2541;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v10359;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t499;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2494;
    *(uint8_t*)0x7fff001fef96 = v2495;
    *(uint8_t*)0x7fff001fef95 = v2496;
    *(uint8_t*)0x7fff001fef94 = v2497;
    *(uint8_t*)0x7fff001fef93 = v2498;
    *(uint8_t*)0x7fff001fef92 = v2499;
    *(uint8_t*)0x7fff001fef91 = v2500;
    *(uint8_t*)0x7fff001fef8f = v2483;
    *(uint8_t*)0x7fff001fef8e = v2484;
    *(uint8_t*)0x7fff001fef8d = v2485;
    *(uint8_t*)0x7fff001fef8c = v2486;
    *(uint8_t*)0x7fff001fef8b = v2487;
    *(uint8_t*)0x7fff001fef8a = v2488;
    *(uint8_t*)0x7fff001fef89 = v2489;
    *(uint128_t*)0x7fff001fef88 = v10420;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t500;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2472;
    *(uint8_t*)0x7fff001fef86 = v2473;
    *(uint8_t*)0x7fff001fef85 = v2474;
    *(uint8_t*)0x7fff001fef84 = v2475;
    *(uint8_t*)0x7fff001fef83 = v2476;
    *(uint8_t*)0x7fff001fef82 = v2477;
    *(uint8_t*)0x7fff001fef81 = v2478;
    *(uint8_t*)0x7fff001fef7f = v9822;
    *(uint8_t*)0x7fff001fef7e = v9823;
    *(uint8_t*)0x7fff001fef7d = v9824;
    *(uint8_t*)0x7fff001fef7c = v9825;
    *(uint8_t*)0x7fff001fef7b = v9826;
    *(uint8_t*)0x7fff001fef7a = v9827;
    *(uint8_t*)0x7fff001fef79 = v9828;
    *(uint128_t*)0x7fff001fef78 = v10451;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t501;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2450;
    *(uint8_t*)0x7fff001fef76 = v2451;
    *(uint8_t*)0x7fff001fef75 = v2452;
    *(uint8_t*)0x7fff001fef74 = v2453;
    *(uint8_t*)0x7fff001fef73 = v2454;
    *(uint8_t*)0x7fff001fef72 = v2455;
    *(uint8_t*)0x7fff001fef71 = v2456;
    *(uint8_t*)0x7fff001fef6f = v2431;
    *(uint8_t*)0x7fff001fef6e = v2432;
    *(uint8_t*)0x7fff001fef6d = v2433;
    *(uint8_t*)0x7fff001fef6c = v2434;
    *(uint8_t*)0x7fff001fef6b = v2435;
    *(uint8_t*)0x7fff001fef6a = v2436;
    *(uint8_t*)0x7fff001fef69 = v2437;
    *(uint128_t*)0x7fff001fef68 = v10482;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x3d;
    *(uint128_t*)0x7fff001fef48 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef18 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t502;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2233;
    *(uint8_t*)0x7fff001fef16 = v2234;
    *(uint8_t*)0x7fff001fef15 = v2235;
    *(uint8_t*)0x7fff001fef14 = v2236;
    *(uint8_t*)0x7fff001fef13 = v2237;
    *(uint8_t*)0x7fff001fef12 = v2238;
    *(uint8_t*)0x7fff001fef11 = v2239;
    *(uint8_t*)0x7fff001fef10 = v2240;
    *(uint8_t*)0x7fff001fef0f = v2214;
    *(uint8_t*)0x7fff001fef0e = v2215;
    *(uint8_t*)0x7fff001fef0d = v2216;
    *(uint8_t*)0x7fff001fef0c = v2217;
    *(uint8_t*)0x7fff001fef0b = v2218;
    *(uint8_t*)0x7fff001fef0a = v2219;
    *(uint8_t*)0x7fff001fef09 = v2220;
    *(uint128_t*)0x7fff001fef08 = v10663;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t503;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2184;
    *(uint8_t*)0x7fff001feee6 = v2185;
    *(uint8_t*)0x7fff001feee5 = v2186;
    *(uint8_t*)0x7fff001feee4 = v2187;
    *(uint8_t*)0x7fff001feee3 = v2188;
    *(uint8_t*)0x7fff001feee2 = v2189;
    *(uint8_t*)0x7fff001feee1 = v2190;
    *(uint8_t*)0x7fff001feee0 = v2191;
    *(uint8_t*)0x7fff001feedf = v2165;
    *(uint8_t*)0x7fff001feede = v2166;
    *(uint8_t*)0x7fff001feedd = v2167;
    *(uint8_t*)0x7fff001feedc = v2168;
    *(uint8_t*)0x7fff001feedb = v2169;
    *(uint8_t*)0x7fff001feeda = v2170;
    *(uint8_t*)0x7fff001feed9 = v2171;
    *(uint128_t*)0x7fff001feed8 = v10754;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x60;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x4;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t504;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v2143;
    *(uint8_t*)0x7fff001feec6 = v2144;
    *(uint8_t*)0x7fff001feec5 = v2145;
    *(uint8_t*)0x7fff001feec4 = v2146;
    *(uint8_t*)0x7fff001feec3 = v2147;
    *(uint8_t*)0x7fff001feec2 = v2148;
    *(uint8_t*)0x7fff001feec1 = v2149;
    *(uint8_t*)0x7fff001feec0 = v2150;
    *(uint8_t*)0x7fff001feebf = v2124;
    *(uint8_t*)0x7fff001feebe = v2125;
    *(uint8_t*)0x7fff001feebd = v2126;
    *(uint8_t*)0x7fff001feebc = v2127;
    *(uint8_t*)0x7fff001feebb = v2128;
    *(uint8_t*)0x7fff001feeba = v2129;
    *(uint8_t*)0x7fff001feeb9 = v2130;
    *(uint128_t*)0x7fff001feeb8 = v10815;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t505;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v9197;
    *(uint8_t*)0x7fff001fee96 = v9198;
    *(uint8_t*)0x7fff001fee95 = v9199;
    *(uint8_t*)0x7fff001fee94 = v9200;
    *(uint8_t*)0x7fff001fee93 = v9201;
    *(uint8_t*)0x7fff001fee92 = v9202;
    *(uint8_t*)0x7fff001fee91 = v9203;
    *(uint8_t*)0x7fff001fee8f = v9186;
    *(uint8_t*)0x7fff001fee8e = v9187;
    *(uint8_t*)0x7fff001fee8d = v9188;
    *(uint8_t*)0x7fff001fee8c = v9189;
    *(uint8_t*)0x7fff001fee8b = v9190;
    *(uint8_t*)0x7fff001fee8a = v9191;
    *(uint8_t*)0x7fff001fee89 = v9192;
    *(uint128_t*)0x7fff001fee88 = v10906;

    // 0x1415fc65f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee88 = v10961;

    // 0x1415fc670: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff020 = v10982;

    // 0x14023ec88: push rbp
    *(uint8_t*)0x7fff001fee77 = t506;
    *(uint8_t*)0x7fff001fee76 = t507;
    *(uint8_t*)0x7fff001fee75 = t508;
    *(uint8_t*)0x7fff001fee74 = t509;
    *(uint8_t*)0x7fff001fee73 = t510;
    *(uint8_t*)0x7fff001fee72 = t511;
    *(uint8_t*)0x7fff001fee71 = t512;
    *(uint64_t*)0x7fff001fee70 = v10117;

    // 0x14023edb6: cmp r9, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x14023edbd: and edi, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x14023edd6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4acf1f77bf11c83c;

    // 0x14023eeeb: cmp rbp, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x14023ef14: movzx ecx, bl
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x14023ef17: and r14d, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x14023ef4e: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee8f = t519;
    *(uint8_t*)0x7fff001fee8e = t520;
    *(uint8_t*)0x7fff001fee8d = t521;
    *(uint8_t*)0x7fff001fee8c = t522;
    *(uint8_t*)0x7fff001fee8b = t523;
    *(uint8_t*)0x7fff001fee8a = t524;
    *(uint8_t*)0x7fff001fee89 = t525;
    *(uint64_t*)0x7fff001fee88 = v11843;

    // 0x14023ef6c: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff027 = 0x9c;
    *(uint8_t*)0x7fff001ff026 = 0x2e;
    *(uint8_t*)0x7fff001ff025 = 0xd1;
    *(uint8_t*)0x7fff001ff024 = 0x32;
    *(uint8_t*)0x7fff001ff023 = 0xd3;
    *(uint8_t*)0x7fff001ff022 = 0xee;
    *(uint8_t*)0x7fff001ff021 = 0xb6;
    *(uint64_t*)0x7fff001ff020 = v11873;

    // 0x14023ef84: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff02f = t526;
    *(uint8_t*)0x7fff001ff02e = t527;
    *(uint8_t*)0x7fff001ff02d = t528;
    *(uint8_t*)0x7fff001ff02c = t529;
    *(uint8_t*)0x7fff001ff02b = t530;
    *(uint8_t*)0x7fff001ff02a = t531;
    *(uint8_t*)0x7fff001ff029 = t532;
    *(uint64_t*)0x7fff001ff028 = v11902;

    // 0x14043e899: call 0x14038d18e
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x43;
    *(uint8_t*)0x7fff001fee81 = 0xe8;
    *(uint64_t*)0x7fff001fee80 = 0x14043e89e;
```
