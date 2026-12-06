# Devirtualized pseudocode — chain driver_1403d2383

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d2383` |
| seed | `0x309ccaf0b3b4a72e` |
| insns_emulated | `3554` |
| expected_insns | `980` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbf64aef43f9f4efe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 924 |
| raw mem_writes | 6158 |
| stmts after lifting | 2142 |
| constant-only writes before fold | 1100 |
| constant-only writes after fold  | 1100 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 591 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xbf64aef43f9f3b5e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbf64aef43f9f4f00
```

## CSE common sub-expressions

```
    t1 = (v3041 * v2961)
    t2 = (v3049 ^ v3047)
    t3 = (v3051 * v3047)
    t4 = (v3062 >> 0x3c)
    t5 = (v3071 >> 0x20)
    t6 = (v3073 >> (zext<64>(extract<7:0>(v3064)) & 0x3f))
    t7 = (v3089 ^ v3087)
    t8 = (v3091 * v3087)
    t9 = (v3102 >> 0x3c)
   t10 = (v3111 >> 0x20)
   t11 = (v3113 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
   t12 = (v3080 ^ v3058)
   t13 = (v3127 * v3047)
   t14 = (v3120 ^ v3098)
   t15 = (v3138 * v3087)
   t16 = (v3145 ^ v3134)
   t17 = (v3156 ^ v3149)
   t18 = (v3167 ^ v3165)
   t19 = (v3169 * v3165)
   t20 = (v3180 >> 0x3c)
   t21 = (v3189 >> 0x20)
   t22 = (v3191 >> (zext<64>(extract<7:0>(v3182)) & 0x3f))
   t23 = (v3198 ^ v3176)
   t24 = (v3205 * v3165)
   t25 = (v3212 ^ v3134)
   t26 = (v3234 ^ v3227)
   t27 = (v3236 | v3158)
   t28 = concat(0x0, ((v3255 == 1) ? 0x1 : 0x0))
   t29 = (v3261 ^ v3259)
   t30 = (v3263 * v3259)
   t31 = (v3274 >> 0x3c)
   t32 = (v3283 >> 0x20)
   t33 = (v3285 >> (zext<64>(extract<7:0>(v3276)) & 0x3f))
   t34 = (v3292 ^ v3270)
   t35 = (v3299 * v3259)
   t36 = (v3306 ^ v3134)
   t37 = concat(0x0, ((v3325 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3331)
   t39 = (v3350 * v3332)
   t40 = (v3352 + v2390)
   t41 = zext<?>(v3440)
   t42 = (v3510 & v3497)
   t43 = (v3541 >> 0x24)
   t44 = zext<?>(v3550)
   t45 = concat(0x0, (((~(v3568) & ~(v3572)) == 1) ? 0x1 : 0x0))
   t46 = (v3576 + 0x38)
   t47 = (v3578 & v3497)
   t48 = zext<?>(v3601)
   t49 = (v3602 << 0x24)
   t50 = (v3610 | v3586)
   t51 = (v3624 - v3617)
   t52 = concat(extract<63:8>(v3634), 0x0)
   t53 = (v3829 & v3497)
   t54 = (v3838 + 0x38)
   t55 = (v3840 & v3497)
   t56 = zext<?>(v3864)
   t57 = concat(0x0, (((~(v3882) & ~(v3886)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3898)
   t59 = (v3899 << 0x24)
   t60 = (v3907 | v3848)
   t61 = zext<?>(v3940)
   t62 = concat(extract<63:8>(v3941), 0x0)
   t63 = zext<?>(v3950)
   t64 = zext<?>(v3955)
   t65 = concat(extract<63:8>(v3951), -(extract<7:0>((v3943 + v3943))))
   t66 = (v3968 - v3921)
   t67 = concat(extract<63:8>(v3953), 0x0)
   t68 = concat(extract<63:8>(v3951), (-(extract<7:0>((v3943 + v3943))) & 0x1f))
   t69 = concat(0x0, -(zext<?>(v4068)))
   t70 = concat(0x0, (-(zext<?>(v4068)) << 0x5))
   t71 = concat(0x0, ((-(zext<?>(v4068)) << 0x5) | (-(extract<7:0>((v3943 + v3943))) & 0x1f)))
   t72 = (v5101 ^ v5099)
   t73 = (v5103 * v5099)
   t74 = (v5114 >> 0x3c)
   t75 = (v5123 >> 0x20)
   t76 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t77 = (v5132 ^ v5110)
   t78 = (v5162 * v5099)
   t79 = (v5173 ^ v3134)
   t80 = (v5382 + v5222)
   t81 = (v5384 * v3332)
   t82 = (v5420 - v5392)
   t83 = (v5430 + v5392)
   t84 = (v5602 - v5609)
   t85 = (v5625 + v5617)
   t86 = (v5639 ^ v5635)
   t87 = (v5641 * v5635)
   t88 = (v5652 >> 0x3c)
   t89 = (v5661 >> 0x20)
   t90 = (v5663 >> (zext<64>(extract<7:0>(v5654)) & 0x3f))
   t91 = (v5670 ^ v5648)
   t92 = (v5689 * v5635)
   t93 = (v5702 ^ v5700)
   t94 = (v5704 * v5700)
   t95 = (v5715 >> 0x3c)
   t96 = (v5724 >> 0x20)
   t97 = (v5726 >> (zext<64>(extract<7:0>(v5717)) & 0x3f))
   t98 = (v5733 ^ v5711)
   t99 = (v5740 * v5700)
  t100 = (v5747 ^ v5696)
  t101 = (v5760 ^ v5758)
  t102 = (v5762 * v5758)
  t103 = (v5773 >> 0x3c)
  t104 = (v5782 >> 0x20)
  t105 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
  t106 = (v5798 ^ v5751)
  t107 = (v5791 ^ v5769)
  t108 = (v5807 * v5758)
  t109 = (v5814 ^ v5696)
  t110 = (v5825 ^ v5818)
  t111 = (v5845 - v5681)
  t112 = (v5827 | v5800)
  t113 = concat(extract<63:8>(v5872), ((v5877 == 1) ? 0x1 : 0x0))
  t114 = concat(extract<63:8>(v5872), (((v5877 == 1) ? 0x1 : 0x0) & 0x1))
  t115 = (v5890 ^ v5888)
  t116 = (v5892 * v5888)
  t117 = (v5903 >> 0x3c)
  t118 = (v5912 >> 0x20)
  t119 = (v5914 >> (zext<64>(extract<7:0>(v5905)) & 0x3f))
  t120 = (v5921 ^ v5899)
  t121 = (v5928 * v5888)
  t122 = (v5935 ^ v5696)
  t123 = concat(0x0, ((v5954 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5961)
  t125 = zext<?>(v5964)
  t126 = (v5985 ^ v5983)
  t127 = (v5987 * v5983)
  t128 = (v5998 >> 0x3c)
  t129 = (v6007 >> 0x20)
  t130 = (v6009 >> (zext<64>(extract<7:0>(v6000)) & 0x3f))
  t131 = (v6016 ^ v5994)
  t132 = (v6023 * v5983)
  t133 = (v6030 ^ v5696)
  t134 = (v6034 - v5681)
  t135 = (v6041 - v5868)
  t136 = (v6061 ^ v6057)
  t137 = (v6063 * v6057)
  t138 = (v6074 >> 0x3c)
  t139 = (v6083 >> 0x20)
  t140 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
  t141 = (v6099 + v6049)
  t142 = (v6092 ^ v6070)
  t143 = (v6109 * v6057)
  t144 = (v6122 ^ v6120)
  t145 = (v6124 * v6120)
  t146 = (v6135 >> 0x3c)
  t147 = (v6144 >> 0x20)
  t148 = (v6146 >> (zext<64>(extract<7:0>(v6137)) & 0x3f))
  t149 = (v6153 ^ v6131)
  t150 = (v6160 * v6120)
  t151 = (v6116 ^ v6167)
  t152 = (v6180 ^ v6178)
  t153 = (v6182 * v6178)
  t154 = (v6193 >> 0x3c)
  t155 = (v6202 >> 0x20)
  t156 = (v6204 >> (zext<64>(extract<7:0>(v6195)) & 0x3f))
  t157 = (v6218 ^ v6171)
  t158 = (v6211 ^ v6189)
  t159 = (v6227 * v6178)
  t160 = (v6234 ^ v6167)
  t161 = (v6245 ^ v6238)
  t162 = (v6101 * v5965)
  t163 = (v5868 + v6254)
  t164 = (v6258 + v5681)
  t165 = (v6279 - v6260)
  t166 = (v6260 + v3375)
  t167 = (v6247 | v6220)
  t168 = concat(0x4eabcc, ((v6327 == 1) ? 0x1 : 0x0))
  t169 = (v6340 ^ v6338)
  t170 = (v6342 * v6338)
  t171 = (v6353 >> 0x3c)
  t172 = (v6362 >> 0x20)
  t173 = (v6364 >> (zext<64>(extract<7:0>(v6355)) & 0x3f))
  t174 = (v6371 ^ v6349)
  t175 = (v6378 * v6338)
  t176 = (v6385 ^ v6167)
  t177 = concat(0x0, ((v6404 == 1) ? 0x1 : 0x0))
  t178 = (v6432 ^ v6430)
  t179 = (v6434 * v6430)
  t180 = (v6445 >> 0x3c)
  t181 = (v6454 >> 0x20)
  t182 = (v6456 >> (zext<64>(extract<7:0>(v6447)) & 0x3f))
  t183 = (v6463 ^ v6441)
  t184 = (v6470 * v6430)
  t185 = (v6477 ^ v6167)
  t186 = (v6488 - v5681)
  t187 = (v6490 - v5868)
  t188 = (v6498 - v6254)
  t189 = (v6522 + v6514)
  t190 = (v6555 * v6557)
  t191 = (v6563 + v6559)
  t192 = (v6559 - v6575)
  t193 = (v6587 + v6579)
  t194 = (v6622 + v6614)
  t195 = (v6614 - v6634)
  t196 = (v6657 + v6649)
  t197 = (v6659 * v6667)
  t198 = (v6684 | v6632)
  t199 = (v6693 * v6695)
  t200 = (v6697 + v6701)
  t201 = (v6703 * v6557)
  t202 = (v6715 - v6711)
  t203 = (v6711 + v6695)
  t204 = -(v6725)
  t205 = (v6748 - v6742)
  t206 = (v6756 + v6701)
  t207 = (v6785 - v6725)
  t208 = (v6787 + v6776)
  t209 = (v6764 * v6686)
  t210 = (v6795 - v6742)
  t211 = (v6807 - v6803)
  t212 = (v6825 + v6815)
  t213 = (v6837 - v6725)
  t214 = (v6847 - v6742)
  t215 = (v6855 - v6803)
  t216 = (v6879 + v6871)
  t217 = (v6725 + v6742)
  t218 = (v6889 + v6823)
  t219 = (v6913 + v6905)
  t220 = (v7125 * v6686)
  t221 = -(v7144)
  t222 = (v7159 + v7169)
  t223 = (v7171 + v7159)
  t224 = -(v7185)
  t225 = (v7189 * v6686)
  t226 = (v7197 + v7185)
  t227 = (v7236 - v7201)
  t228 = (v7222 + v7238)
  t229 = (v7232 - v7201)
  t230 = (v7274 + v7266)
  t231 = (v7286 + v5215)
  t232 = (v7288 * v7065)
  t233 = (v7300 - v7296)
  t234 = (v6481 - v7296)
  t235 = (v7314 - v7310)
  t236 = (v7330 + v7322)
  t237 = (v6649 - v6669)
  t238 = (v7348 + v7340)
  t239 = (v7370 + v7362)
  t240 = (v7441 - v7439)
  t241 = (v7443 * v7451)
  t242 = (v7457 - v7439)
  t243 = (v7439 + v7453)
  t244 = (v7459 - v7453)
  t245 = (v7510 - v7508)
  t246 = (v7520 + v7512)
  t247 = (v7522 * v7451)
  t248 = (v7534 - v7508)
  t249 = (v7508 + v7530)
  t250 = (v7536 - v7530)
  t251 = (v7560 + v7552)
  t252 = (v7296 + v3375)
  t253 = (v7679 + v7310)
  t254 = (v7695 + v7687)
  t255 = (v6575 + v3356)
  t256 = (v7732 + v6634)
  t257 = (v7740 + v6669)
  t258 = (v7772 + v7764)
  t259 = (v7774 + v6536)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2050)
  t268 = extract<55:48>(v2050)
  t269 = extract<47:40>(v2050)
  t270 = extract<39:32>(v2050)
  t271 = extract<31:24>(v2050)
  t272 = extract<23:16>(v2050)
  t273 = extract<15:8>(v2050)
  t274 = extract<63:56>(v2054)
  t275 = extract<55:48>(v2054)
  t276 = extract<47:40>(v2054)
  t277 = extract<39:32>(v2054)
  t278 = extract<31:24>(v2054)
  t279 = extract<23:16>(v2054)
  t280 = extract<15:8>(v2054)
  t281 = extract<63:56>(v2058)
  t282 = extract<55:48>(v2058)
  t283 = extract<47:40>(v2058)
  t284 = extract<39:32>(v2058)
  t285 = extract<31:24>(v2058)
  t286 = extract<23:16>(v2058)
  t287 = extract<15:8>(v2058)
  t288 = extract<63:56>(v2056)
  t289 = extract<55:48>(v2056)
  t290 = extract<47:40>(v2056)
  t291 = extract<39:32>(v2056)
  t292 = extract<31:24>(v2056)
  t293 = extract<23:16>(v2056)
  t294 = extract<15:8>(v2056)
  t295 = extract<63:56>(v2051)
  t296 = extract<55:48>(v2051)
  t297 = extract<47:40>(v2051)
  t298 = extract<39:32>(v2051)
  t299 = extract<31:24>(v2051)
  t300 = extract<23:16>(v2051)
  t301 = extract<15:8>(v2051)
  t302 = extract<63:56>(v2053)
  t303 = extract<55:48>(v2053)
  t304 = extract<47:40>(v2053)
  t305 = extract<39:32>(v2053)
  t306 = extract<31:24>(v2053)
  t307 = extract<23:16>(v2053)
  t308 = extract<15:8>(v2053)
  t309 = extract<63:56>(v2055)
  t310 = extract<55:48>(v2055)
  t311 = extract<47:40>(v2055)
  t312 = extract<39:32>(v2055)
  t313 = extract<31:24>(v2055)
  t314 = extract<23:16>(v2055)
  t315 = extract<15:8>(v2055)
  t316 = extract<63:56>(v2057)
  t317 = extract<55:48>(v2057)
  t318 = extract<47:40>(v2057)
  t319 = extract<39:32>(v2057)
  t320 = extract<31:24>(v2057)
  t321 = extract<23:16>(v2057)
  t322 = extract<15:8>(v2057)
  t323 = extract<63:56>(v2403)
  t324 = extract<55:48>(v2403)
  t325 = extract<47:40>(v2403)
  t326 = extract<39:32>(v2403)
  t327 = extract<31:24>(v2403)
  t328 = extract<23:16>(v2403)
  t329 = extract<15:8>(v2403)
  t330 = extract<63:56>(v2059)
  t331 = extract<55:48>(v2059)
  t332 = extract<47:40>(v2059)
  t333 = extract<39:32>(v2059)
  t334 = extract<31:24>(v2059)
  t335 = extract<23:16>(v2059)
  t336 = extract<15:8>(v2059)
  t337 = extract<63:56>(v2049)
  t338 = extract<55:48>(v2049)
  t339 = extract<47:40>(v2049)
  t340 = extract<39:32>(v2049)
  t341 = extract<31:24>(v2049)
  t342 = extract<23:16>(v2049)
  t343 = extract<15:8>(v2049)
  t344 = extract<63:56>(v2961)
  t345 = extract<55:48>(v2961)
  t346 = extract<47:40>(v2961)
  t347 = extract<39:32>(v2961)
  t348 = extract<31:24>(v2961)
  t349 = extract<23:16>(v2961)
  t350 = extract<15:8>(v2961)
  t351 = extract<63:56>(v3134)
  t352 = extract<55:48>(v3134)
  t353 = extract<47:40>(v3134)
  t354 = extract<39:32>(v3134)
  t355 = extract<31:24>(v3134)
  t356 = extract<23:16>(v3134)
  t357 = extract<15:8>(v3134)
  t358 = (v3310 - v3317)
  t359 = (extract<31:0>(v3329) & extract<31:0>(v3257))
  t360 = extract<63:56>(v3332)
  t361 = extract<55:48>(v3332)
  t362 = extract<47:40>(v3332)
  t363 = extract<39:32>(v3332)
  t364 = extract<31:24>(v3331)
  t365 = extract<23:16>(v3331)
  t366 = extract<15:8>(v3331)
  t367 = extract<63:56>(v3356)
  t368 = extract<55:48>(v3356)
  t369 = extract<47:40>(v3356)
  t370 = extract<39:32>(v3356)
  t371 = extract<31:24>(v3356)
  t372 = extract<23:16>(v3356)
  t373 = extract<15:8>(v3356)
  t374 = extract<63:56>(v3388)
  t375 = extract<55:48>(v3388)
  t376 = extract<47:40>(v3388)
  t377 = extract<39:32>(v3388)
  t378 = extract<31:24>(v3388)
  t379 = extract<23:16>(v3388)
  t380 = extract<15:8>(v3388)
  t381 = extract<63:56>(v3401)
  t382 = extract<55:48>(v3401)
  t383 = extract<47:40>(v3401)
  t384 = extract<39:32>(v3401)
  t385 = extract<31:24>(v3401)
  t386 = extract<23:16>(v3401)
  t387 = extract<15:8>(v3401)
  t388 = extract<63:56>(v3414)
  t389 = extract<55:48>(v3414)
  t390 = extract<47:40>(v3414)
  t391 = extract<39:32>(v3414)
  t392 = extract<31:24>(v3414)
  t393 = extract<23:16>(v3414)
  t394 = extract<15:8>(v3414)
  t395 = extract<31:0>(v2053)
  t396 = extract<63:56>(v3441)
  t397 = extract<55:48>(v3441)
  t398 = extract<47:40>(v3441)
  t399 = extract<39:32>(v3441)
  t400 = extract<63:56>(v3454)
  t401 = extract<55:48>(v3454)
  t402 = extract<47:40>(v3454)
  t403 = extract<39:32>(v3454)
  t404 = extract<31:24>(v3454)
  t405 = extract<23:16>(v3454)
  t406 = extract<15:8>(v3454)
  t407 = extract<63:56>(v3467)
  t408 = extract<55:48>(v3467)
  t409 = extract<47:40>(v3467)
  t410 = extract<39:32>(v3467)
  t411 = extract<31:24>(v3467)
  t412 = extract<23:16>(v3467)
  t413 = extract<15:8>(v3467)
  t414 = extract<63:56>(v3480)
  t415 = extract<55:48>(v3480)
  t416 = extract<47:40>(v3480)
  t417 = extract<39:32>(v3480)
  t418 = extract<31:24>(v3480)
  t419 = extract<23:16>(v3480)
  t420 = extract<15:8>(v3480)
  t421 = extract<31:0>(v3543)
  t422 = -(v3512)
  t423 = (v3586 - 0x38)
  t424 = ((extract<31:0>(v3574) + v3550) + zext<?>(v3595))
  t425 = extract<63:56>(v3508)
  t426 = extract<55:48>(v3508)
  t427 = extract<47:40>(v3508)
  t428 = extract<39:32>(v3508)
  t429 = extract<31:24>(v3508)
  t430 = extract<23:16>(v3508)
  t431 = extract<15:8>(v3508)
  t432 = -(v3831)
  t433 = (v3848 - v3831)
  t434 = ((extract<31:0>(v3888) + v3864) + zext<?>(v3892))
  t435 = extract<63:56>(v3914)
  t436 = extract<55:48>(v3914)
  t437 = extract<47:40>(v3914)
  t438 = extract<39:32>(v3914)
  t439 = extract<31:24>(v3914)
  t440 = extract<23:16>(v3914)
  t441 = extract<15:8>(v3914)
  t442 = extract<31:0>(v3638)
  t443 = extract<31:0>((v3943 + v3943))
  t444 = extract<63:56>(v3978)
  t445 = extract<55:48>(v3978)
  t446 = extract<47:40>(v3978)
  t447 = extract<39:32>(v3978)
  t448 = extract<31:24>(v3978)
  t449 = extract<23:16>(v3978)
  t450 = extract<15:8>(v3978)
  t451 = -((-(extract<7:0>((v3943 + v3943))) & 0x1f))
  t452 = ((-(zext<?>(v4068)) << 0x5) | (-(extract<7:0>((v3943 + v3943))) & 0x1f))
  t453 = extract<63:56>(v5215)
  t454 = extract<55:48>(v5215)
  t455 = extract<47:40>(v5215)
  t456 = extract<39:32>(v5215)
  t457 = extract<31:24>(v5215)
  t458 = extract<23:16>(v5215)
  t459 = extract<15:8>(v5215)
  t460 = (v5939 - v5946)
  t461 = (((v5877 == 1) ? 0x1 : 0x0) & 0x1)
  t462 = zext<?>(v5960)
  t463 = (extract<31:0>(v5958) & v5961)
  t464 = extract<63:56>(v5965)
  t465 = extract<55:48>(v5965)
  t466 = extract<47:40>(v5965)
  t467 = extract<39:32>(v5965)
  t468 = extract<31:24>(v5964)
  t469 = extract<23:16>(v5964)
  t470 = extract<15:8>(v5964)
  t471 = (v6389 - v6396)
  t472 = extract<63:56>(v6536)
  t473 = extract<55:48>(v6536)
  t474 = extract<47:40>(v6536)
  t475 = extract<39:32>(v6536)
  t476 = extract<31:24>(v6536)
  t477 = extract<23:16>(v6536)
  t478 = extract<15:8>(v6536)
  t479 = extract<63:56>(v6634)
  t480 = extract<55:48>(v6634)
  t481 = extract<47:40>(v6634)
  t482 = extract<39:32>(v6634)
  t483 = extract<31:24>(v6634)
  t484 = extract<23:16>(v6634)
  t485 = extract<15:8>(v6634)
  t486 = extract<63:56>(v6669)
  t487 = extract<55:48>(v6669)
  t488 = extract<47:40>(v6669)
  t489 = extract<39:32>(v6669)
  t490 = extract<31:24>(v6669)
  t491 = extract<23:16>(v6669)
  t492 = extract<15:8>(v6669)
  t493 = extract<63:56>(v7025)
  t494 = extract<55:48>(v7025)
  t495 = extract<47:40>(v7025)
  t496 = extract<39:32>(v7025)
  t497 = extract<31:24>(v7025)
  t498 = extract<23:16>(v7025)
  t499 = extract<15:8>(v7025)
  t500 = extract<63:56>(v6927)
  t501 = extract<55:48>(v6927)
  t502 = extract<47:40>(v6927)
  t503 = extract<39:32>(v6927)
  t504 = extract<31:24>(v6927)
  t505 = extract<23:16>(v6927)
  t506 = extract<15:8>(v6927)
  t507 = extract<63:56>(v6686)
  t508 = extract<55:48>(v6686)
  t509 = extract<47:40>(v6686)
  t510 = extract<39:32>(v6686)
  t511 = extract<31:24>(v6686)
  t512 = extract<23:16>(v6686)
  t513 = extract<15:8>(v6686)
  t514 = extract<63:56>(v7144)
  t515 = extract<55:48>(v7144)
  t516 = extract<47:40>(v7144)
  t517 = extract<39:32>(v7144)
  t518 = extract<31:24>(v7144)
  t519 = extract<23:16>(v7144)
  t520 = extract<15:8>(v7144)
  t521 = extract<63:56>(v7201)
  t522 = extract<55:48>(v7201)
  t523 = extract<47:40>(v7201)
  t524 = extract<39:32>(v7201)
  t525 = extract<31:24>(v7201)
  t526 = extract<23:16>(v7201)
  t527 = extract<15:8>(v7201)
  t528 = extract<63:56>(v7487)
  t529 = extract<55:48>(v7487)
  t530 = extract<47:40>(v7487)
  t531 = extract<39:32>(v7487)
  t532 = extract<31:24>(v7487)
  t533 = extract<23:16>(v7487)
  t534 = extract<15:8>(v7487)
  t535 = extract<63:56>(v7574)
  t536 = extract<55:48>(v7574)
  t537 = extract<47:40>(v7574)
  t538 = extract<39:32>(v7574)
  t539 = extract<31:24>(v7574)
  t540 = extract<23:16>(v7574)
  t541 = extract<15:8>(v7574)
  t542 = extract<63:56>(v7633)
  t543 = extract<55:48>(v7633)
  t544 = extract<47:40>(v7633)
  t545 = extract<39:32>(v7633)
  t546 = extract<31:24>(v7633)
  t547 = extract<23:16>(v7633)
  t548 = extract<15:8>(v7633)
  t549 = extract<63:56>(v7660)
  t550 = extract<55:48>(v7660)
  t551 = extract<47:40>(v7660)
  t552 = extract<39:32>(v7660)
  t553 = extract<31:24>(v7660)
  t554 = extract<23:16>(v7660)
  t555 = extract<15:8>(v7660)
  t556 = extract<63:56>(v7705)
  t557 = extract<55:48>(v7705)
  t558 = extract<47:40>(v7705)
  t559 = extract<39:32>(v7705)
  t560 = extract<31:24>(v7705)
  t561 = extract<23:16>(v7705)
  t562 = extract<15:8>(v7705)
  t563 = extract<7:0>(v7848)
  t564 = (0x2 * extract<7:0>(v7848))
  t565 = (0x3 * extract<7:0>(v7848))
  t566 = (0x4 * extract<7:0>(v7848))
  t567 = (0x5 * extract<7:0>(v7848))
  t568 = (0x6 * extract<7:0>(v7848))
  t569 = (0x7 * extract<7:0>(v7848))
  t570 = (0x8 * extract<7:0>(v7848))
  t571 = (0x9 * extract<7:0>(v7848))
  t572 = (0xa * extract<7:0>(v7848))
  t573 = (0xb * extract<7:0>(v7848))
  t574 = (0xc * extract<7:0>(v7848))
  t575 = (0xd * extract<7:0>(v7848))
  t576 = (0xe * extract<7:0>(v7848))
  t577 = (0xf * extract<7:0>(v7848))
  t578 = (0x10 * extract<7:0>(v7848))
  t579 = (0x11 * extract<7:0>(v7848))
  t580 = (0x12 * extract<7:0>(v7848))
  t581 = (0x13 * extract<7:0>(v7848))
  t582 = (0x14 * extract<7:0>(v7848))
  t583 = (0x15 * extract<7:0>(v7848))
  t584 = (0x16 * extract<7:0>(v7848))
  t585 = (0x17 * extract<7:0>(v7848))
  t586 = (0x18 * extract<7:0>(v7848))
  t587 = (0x19 * extract<7:0>(v7848))
  t588 = (0x1a * extract<7:0>(v7848))
  t589 = (0x1b * extract<7:0>(v7848))
  t590 = (0x1c * extract<7:0>(v7848))
  t591 = (0x1d * extract<7:0>(v7848))
  t592 = (0x1e * extract<7:0>(v7848))
  t593 = (0x1f * extract<7:0>(v7848))
  t594 = (0x20 * extract<7:0>(v7848))
  t595 = (0x21 * extract<7:0>(v7848))
  t596 = (0x22 * extract<7:0>(v7848))
  t597 = (0x23 * extract<7:0>(v7848))
  t598 = (0x24 * extract<7:0>(v7848))
  t599 = (0x25 * extract<7:0>(v7848))
  t600 = (0x26 * extract<7:0>(v7848))
  t601 = (0x27 * extract<7:0>(v7848))
  t602 = (0x28 * extract<7:0>(v7848))
  t603 = (0x29 * extract<7:0>(v7848))
  t604 = (0x2a * extract<7:0>(v7848))
  t605 = (0x2b * extract<7:0>(v7848))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14203c9ae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14222ed55: mov rbp, rsp
    rbp = v2770;

    // 0x14222ed5f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14222ed67: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14222ed8f: mov r14, rdi
    r14 = v2822;

    // 0x14222eda0: mov rsi, rbx
    rsi = v2828;

    // 0x14222edb3: mov rsi, rcx
    rsi = v2859;

    // 0x14222edb6: imul rsi, rdi
    rsi = v2867;

    // 0x14222edce: mov rax, r8
    rax = v2890;

    // 0x14222edf5: imul r8, rax
    r8 = v2932;

    // 0x14222ee08: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14222ee2e: add rdx, rcx
    rdx = v3023;

    // 0x14222ee3f: imul rax, rdi
    rax = t1;

    // 0x14222ee4d: mov rdi, rax
    rdi = v3043;

    // 0x14222ee50: xor rdi, rsi
    rdi = t2;

    // 0x14222ee53: imul rdi, rsi
    rdi = t3;

    // 0x14222ee57: mov rcx, rdi
    rcx = v3058;

    // 0x14222ee5a: shr rcx, 0x3c
    rcx = t4;

    // 0x14222ee5e: mov r15, rdi
    r15 = v3058;

    // 0x14222ee61: shr r15, 0x20
    r15 = t5;

    // 0x14222ee65: shr r15, cl
    r15 = t6;

    // 0x14222ee72: mov r9, rax
    r9 = v3043;

    // 0x14222ee75: xor r9, r8
    r9 = t7;

    // 0x14222ee78: imul r9, r8
    r9 = t8;

    // 0x14222ee7c: mov rcx, r9
    rcx = v3098;

    // 0x14222ee7f: shr rcx, 0x3c
    rcx = t9;

    // 0x14222ee83: mov r10, r9
    r10 = v3098;

    // 0x14222ee86: shr r10, 0x20
    r10 = t10;

    // 0x14222ee8a: shr r10, cl
    r10 = t11;

    // 0x14222ee8d: xor r15, rdi
    r15 = t12;

    // 0x14222ee90: imul r15, rsi
    r15 = t13;

    // 0x14222ee94: xor r10, r9
    r10 = t14;

    // 0x14222ee97: imul r10, r8
    r10 = t15;

    // 0x14222ee9b: xor r10, r15
    r10 = t16;

    // 0x14222eea8: xor rdi, r10
    rdi = t17;

    // 0x14222eeb5: mov r8, rax
    r8 = v3043;

    // 0x14222eeb8: xor r8, rsi
    r8 = t18;

    // 0x14222eebb: imul r8, rsi
    r8 = t19;

    // 0x14222eebf: mov rcx, r8
    rcx = v3176;

    // 0x14222eec2: shr rcx, 0x3c
    rcx = t20;

    // 0x14222eec6: mov r9, r8
    r9 = v3176;

    // 0x14222eec9: shr r9, 0x20
    r9 = t21;

    // 0x14222eecd: shr r9, cl
    r9 = t22;

    // 0x14222eed0: xor r9, r8
    r9 = t23;

    // 0x14222eed3: imul r9, rsi
    r9 = t24;

    // 0x14222eedb: xor r9, r15
    r9 = t25;

    // 0x14222eee8: xor rcx, r9
    rcx = t26;

    // 0x14222eeed: or rcx, rdi
    rcx = t27;

    // 0x14222eef0: sete sil
    rsi = t28;

    // 0x14222eefe: mov r8, rax
    r8 = v3043;

    // 0x14222ef01: xor r8, rdi
    r8 = t29;

    // 0x14222ef04: imul r8, rdi
    r8 = t30;

    // 0x14222ef08: mov rcx, r8
    rcx = v3270;

    // 0x14222ef0b: shr rcx, 0x3c
    rcx = t31;

    // 0x14222ef0f: mov r9, r8
    r9 = v3270;

    // 0x14222ef12: shr r9, 0x20
    r9 = t32;

    // 0x14222ef16: shr r9, cl
    r9 = t33;

    // 0x14222ef19: xor r9, r8
    r9 = t34;

    // 0x14222ef1c: imul r9, rdi
    r9 = t35;

    // 0x14222ef20: xor r9, r15
    r9 = t36;

    // 0x14222ef35: sete dil
    rdi = t37;

    // 0x14222ef39: and edi, esi
    rdi = t38;

    // 0x14222ef49: imul rcx, rdi
    rcx = t39;

    // 0x14222ef4d: add rcx, qword ptr [r12 + 0xc0]
    rcx = t40;

    // 0x14222ef5c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14222ef67: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14222ef73: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14222ef7f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14222ef8e: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14222ef9a: mov ecx, dword ptr [r12 + 0xf8]
    rcx = t41;

    // 0x14222efa9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14222efb5: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14222efc1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14222efe8: mov rsi, rdx
    rsi = v3495;

    // 0x14222efee: mov r15, rax
    r15 = v3043;

    // 0x14222eff1: lea rdi, [rdx + rax]
    rdi = v3043;

    // 0x14222eff5: and rdi, rcx
    rdi = t42;

    // 0x14222eff8: mov r8, rdx
    r8 = v3495;

    // 0x14222effb: mov r10, rdx
    r10 = v3495;

    // 0x14222f009: mov rdx, rax
    rdx = v3043;

    // 0x14222f00c: shr rdx, 0x24
    rdx = t43;

    // 0x14222f010: add r8d, edx
    r8 = t44;

    // 0x14222f019: seta r9b
    r9 = t45;

    // 0x14222f01d: lea rsi, [r10 + rax]
    rsi = v3043;

    // 0x14222f021: add rsi, 0x38
    rsi = t46;

    // 0x14222f025: and rsi, rcx
    rsi = t47;

    // 0x14222f02c: adc r9d, r8d
    r9 = t48;

    // 0x14222f02f: shl r9, 0x24
    r9 = t49;

    // 0x14222f033: or r9, rsi
    r9 = t50;

    // 0x14222f03d: sub rsi, r9
    rsi = t51;

    // 0x14222f040: imul rsi, r14
    rsi = v3626;

    // 0x14222f044: mov sil, byte ptr [rsi + r9]
    rsi = t52;

    // 0x14222f069: mov rax, r8
    rax = v3670;

    // 0x14222f06c: imul rax, r14
    rax = v3678;

    // 0x14222f070: mov rbx, r14
    rbx = v2824;

    // 0x14222f09a: mov r11, qword ptr [rbp - 0x50]
    r11 = v2792;

    // 0x14222f0a4: mov r14, qword ptr [rbp - 0x18]
    r14 = v2890;

    // 0x14222f0a8: imul r10, r14
    r10 = v3724;

    // 0x14222f0b2: mov r10, qword ptr [rbp - 0x10]
    r10 = v2974;

    // 0x14222f0ba: add rdi, r8
    rdi = v3772;

    // 0x14222f0d2: mov rax, r9
    rax = v3796;

    // 0x14222f0df: lea rdi, [r9 + r15]
    rdi = v3508;

    // 0x14222f0e3: and rdi, rcx
    rdi = t53;

    // 0x14222f0e6: lea r8, [r9 + r15]
    r8 = v3508;

    // 0x14222f0ea: add r8, 0x38
    r8 = t54;

    // 0x14222f0ee: and r8, rcx
    r8 = t55;

    // 0x14222f0f1: mov rcx, r9
    rcx = v3796;

    // 0x14222f0f8: add ecx, edx
    rcx = t56;

    // 0x14222f0ff: seta dl
    rdx = t57;

    // 0x14222f105: adc edx, ecx
    rdx = t58;

    // 0x14222f107: shl rdx, 0x24
    rdx = t59;

    // 0x14222f10b: or rdx, r8
    rdx = t60;

    // 0x14222f10e: mov r9, rdx
    r9 = v3914;

    // 0x14222f123: mov ecx, esi
    rcx = t61;

    // 0x14222f125: and cl, r8b
    rcx = t62;

    // 0x14222f128: lea eax, [rsi + r8]
    rax = t63;

    // 0x14222f12c: mov edx, eax
    rdx = t63;

    // 0x14222f12e: lea edi, [rcx + rcx]
    rdi = t64;

    // 0x14222f131: sub al, dil
    rax = t65;

    // 0x14222f13b: mov r15, rdi
    r15 = v3966;

    // 0x14222f13e: sub r15, r9
    r15 = t66;

    // 0x14222f141: imul r15, rbx
    r15 = v3970;

    // 0x14222f156: and dl, 0x1f
    rdx = t67;

    // 0x14222f159: shr sil, 5
    rsi = t52;

    // 0x14222f164: shr cl, 4
    rcx = t62;

    // 0x14222f16c: and al, 0x1f
    rax = t68;

    // 0x14222f170: sbb r9b, cl
    r9 = t69;

    // 0x14222f173: shl r9b, 5
    r9 = t70;

    // 0x14222f177: or r9b, al
    r9 = t71;

    // 0x14222f184: mov r13, qword ptr [rbp - 0x20]
    r13 = v2794;

    // 0x14222f18b: mov rcx, r11
    rcx = v3740;

    // 0x14222f18e: mov rsi, rdi
    rsi = v3966;

    // 0x14222f1b4: imul rdx, r14
    rdx = v4129;

    // 0x14222f1cf: mov r11, rcx
    r11 = v4187;

    // 0x14222f1d7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3427;

    // 0x14222f1db: mov rdx, rdi
    rdx = v4199;

    // 0x14222f1ef: mov rax, r13
    rax = v4224;

    // 0x14222f1fd: mov rsi, r8
    rsi = v4237;

    // 0x14222f20f: add rsi, rcx
    rsi = v4250;

    // 0x14222f212: mov rcx, rsi
    rcx = v4265;

    // 0x14222f215: add rsi, rax
    rsi = v4230;

    // 0x14222f26c: mov r11, rsi
    r11 = v4275;

    // 0x14222f27c: mov rax, rsi
    rax = v4275;

    // 0x14222f2c4: mov r12, qword ptr [rbp - 0x38]
    r12 = v3427;

    // 0x14222f2c8: mov rcx, r12
    rcx = v4554;

    // 0x14222f2db: mov rdi, r10
    rdi = v4318;

    // 0x14222f2e4: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4300;

    // 0x14222f336: mov rax, qword ptr [rbp - 0x28]
    rax = v3914;

    // 0x14222f33a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3978;

    // 0x14222f352: mov r9, rax
    r9 = v4778;

    // 0x14222f35f: mov r8, r12
    r8 = v4554;

    // 0x14222f362: mov rsi, r12
    rsi = v4554;

    // 0x14222f373: mov rax, rsi
    rax = v4806;

    // 0x14222f379: mov rcx, rax
    rcx = v4817;

    // 0x14222f3a7: add rax, rcx
    rax = v4822;

    // 0x14222f3b6: mov rdi, rax
    rdi = v4869;

    // 0x14222f3bc: add rdi, rdi
    rdi = v4889;

    // 0x14222f3bf: add rcx, rax
    rcx = v4885;

    // 0x14222f3c2: mov rdx, rcx
    rdx = v4904;

    // 0x14222f3c5: sub rcx, rdi
    rcx = v4904;

    // 0x14222f3ce: mov r10, rax
    r10 = v4869;

    // 0x14222f3e2: mov rdi, rax
    rdi = v4869;

    // 0x14222f41a: mov rax, r10
    rax = v5054;

    // 0x14222f428: mov r12, qword ptr [rbp - 0x10]
    r12 = v2974;

    // 0x14222f43a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3508;

    // 0x14222f441: xor rdi, rdx
    rdi = t72;

    // 0x14222f444: imul rdi, rdx
    rdi = t73;

    // 0x14222f448: mov rcx, rdi
    rcx = v5110;

    // 0x14222f44b: shr rcx, 0x3c
    rcx = t74;

    // 0x14222f44f: mov rsi, rdi
    rsi = v5110;

    // 0x14222f452: shr rsi, 0x20
    rsi = t75;

    // 0x14222f456: shr rsi, cl
    rsi = t76;

    // 0x14222f459: add rax, r9
    rax = v4824;

    // 0x14222f45c: mov rcx, qword ptr [rbp - 8]
    rcx = v4158;

    // 0x14222f460: mov r9, qword ptr [rbp - 0x68]
    r9 = v4283;

    // 0x14222f468: xor rsi, rdi
    rsi = t77;

    // 0x14222f46b: imul rsi, rdx
    rsi = t78;

    // 0x14222f46f: mov rdi, rsi
    rdi = v5169;

    // 0x14222f47c: mov rsi, r8
    rsi = v4802;

    // 0x14222f47f: xor rsi, rax
    rsi = v5175;

    // 0x14222f486: mov rcx, rsi
    rcx = v5186;

    // 0x14222f48d: mov rdx, rsi
    rdx = v5186;

    // 0x14222f494: shr rdx, cl
    rdx = v5201;

    // 0x14222f497: xor rdi, qword ptr [rbp - 0x48]
    rdi = t79;

    // 0x14222f49b: mov r9, rdi
    r9 = v5215;

    // 0x14222f4b6: mov rdi, r8
    rdi = v4802;

    // 0x14222f4b9: xor rdi, rsi
    rdi = v5246;

    // 0x14222f4c0: mov rcx, rdi
    rcx = v5257;

    // 0x14222f4c7: mov rax, rdi
    rax = v5257;

    // 0x14222f4f2: mov rsi, r8
    rsi = v4802;

    // 0x14222f4f5: mov r11, r8
    r11 = v4802;

    // 0x14222f4f8: xor rsi, rdx
    rsi = v5313;

    // 0x14222f4ff: mov rcx, rsi
    rcx = v5326;

    // 0x14222f506: mov r8, rsi
    r8 = v5326;

    // 0x14222f531: add rsi, r9
    rsi = t80;

    // 0x14222f534: imul rsi, qword ptr [rbp - 0x30]
    rsi = t81;

    // 0x14222f539: mov r14, qword ptr [rbp - 0x20]
    r14 = v2794;

    // 0x14222f540: mov r15, qword ptr [rbp - 0x78]
    r15 = v2824;

    // 0x14222f555: sub rdx, rsi
    rdx = t82;

    // 0x14222f558: imul rdx, r8
    rdx = v5422;

    // 0x14222f56c: mov r8, r11
    r8 = v5317;

    // 0x14222f56f: xor r8, rdi
    r8 = v5443;

    // 0x14222f576: mov rcx, r8
    rcx = v5454;

    // 0x14222f57d: mov r9, r8
    r9 = v5454;

    // 0x14222f58e: mov r8, r15
    r8 = v5400;

    // 0x14222f5aa: mov rbx, rdi
    rbx = v5527;

    // 0x14222f5bb: mov r9, r11
    r9 = v5317;

    // 0x14222f5be: xor r9, r8
    r9 = v5533;

    // 0x14222f5c5: mov rcx, r9
    rcx = v5544;

    // 0x14222f5cc: mov r11, r9
    r11 = v5544;

    // 0x14222f5e6: add rdx, rsi
    rdx = t83;

    // 0x14222f5e9: sub r11, rdx
    r11 = t84;

    // 0x14222f5f6: add rsi, r11
    rsi = t85;

    // 0x14222f603: mov r15, qword ptr [rbp - 0x80]
    r15 = v3467;

    // 0x14222f607: mov r8, r15
    r8 = v5637;

    // 0x14222f60a: xor r8, rdi
    r8 = t86;

    // 0x14222f60d: imul r8, rdi
    r8 = t87;

    // 0x14222f611: mov rcx, r8
    rcx = v5648;

    // 0x14222f614: shr rcx, 0x3c
    rcx = t88;

    // 0x14222f618: mov rax, r8
    rax = v5648;

    // 0x14222f61b: shr rax, 0x20
    rax = t89;

    // 0x14222f61f: shr rax, cl
    rax = t90;

    // 0x14222f626: add rsi, rdx
    rsi = v5609;

    // 0x14222f629: xor rax, r8
    rax = t91;

    // 0x14222f62c: imul rax, rdi
    rax = t92;

    // 0x14222f63a: mov r8, r15
    r8 = v5637;

    // 0x14222f63d: xor r8, rdi
    r8 = t93;

    // 0x14222f640: imul r8, rdi
    r8 = t94;

    // 0x14222f644: mov rcx, r8
    rcx = v5711;

    // 0x14222f647: shr rcx, 0x3c
    rcx = t95;

    // 0x14222f64b: mov rdx, r8
    rdx = v5711;

    // 0x14222f64e: shr rdx, 0x20
    rdx = t96;

    // 0x14222f652: shr rdx, cl
    rdx = t97;

    // 0x14222f655: xor rdx, r8
    rdx = t98;

    // 0x14222f658: imul rdx, rdi
    rdx = t99;

    // 0x14222f65c: xor rdx, rax
    rdx = t100;

    // 0x14222f669: mov r8, r15
    r8 = v5637;

    // 0x14222f66c: xor r8, rdi
    r8 = t101;

    // 0x14222f66f: imul r8, rdi
    r8 = t102;

    // 0x14222f673: mov rcx, r8
    rcx = v5769;

    // 0x14222f676: shr rcx, 0x3c
    rcx = t103;

    // 0x14222f67a: mov r9, r8
    r9 = v5769;

    // 0x14222f67d: shr r9, 0x20
    r9 = t104;

    // 0x14222f681: shr r9, cl
    r9 = t105;

    // 0x14222f68e: xor rcx, rdx
    rcx = t106;

    // 0x14222f691: xor r9, r8
    r9 = t107;

    // 0x14222f694: imul r9, rdi
    r9 = t108;

    // 0x14222f698: xor r9, rax
    r9 = t109;

    // 0x14222f6a5: xor rdx, r9
    rdx = t110;

    // 0x14222f6a8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2890;

    // 0x14222f6bb: sub r9, rsi
    r9 = t111;

    // 0x14222f6c6: imul r9, r8
    r9 = v5847;

    // 0x14222f6ca: or rdx, rcx
    rdx = t112;

    // 0x14222f6cd: sete dl
    rdx = t113;

    // 0x14222f6d0: and dl, dil
    rdx = t114;

    // 0x14222f6dd: mov r8, r15
    r8 = v5637;

    // 0x14222f6e0: xor r8, rdi
    r8 = t115;

    // 0x14222f6e3: imul r8, rdi
    r8 = t116;

    // 0x14222f6e7: mov rcx, r8
    rcx = v5899;

    // 0x14222f6ea: shr rcx, 0x3c
    rcx = t117;

    // 0x14222f6ee: mov r11, r8
    r11 = v5899;

    // 0x14222f6f1: shr r11, 0x20
    r11 = t118;

    // 0x14222f6f5: shr r11, cl
    r11 = t119;

    // 0x14222f6f8: xor r11, r8
    r11 = t120;

    // 0x14222f6fb: imul r11, rdi
    r11 = t121;

    // 0x14222f6ff: xor r11, rax
    r11 = t122;

    // 0x14222f715: sete r10b
    r10 = t123;

    // 0x14222f719: movzx ecx, dl
    rcx = t124;

    // 0x14222f71c: and r10d, ecx
    r10 = t125;

    // 0x14222f72d: mov r8, r15
    r8 = v5637;

    // 0x14222f730: xor r8, rdi
    r8 = t126;

    // 0x14222f733: imul r8, rdi
    r8 = t127;

    // 0x14222f737: mov rcx, r8
    rcx = v5994;

    // 0x14222f73a: shr rcx, 0x3c
    rcx = t128;

    // 0x14222f73e: mov rdx, r8
    rdx = v5994;

    // 0x14222f741: shr rdx, 0x20
    rdx = t129;

    // 0x14222f745: shr rdx, cl
    rdx = t130;

    // 0x14222f748: xor rdx, r8
    rdx = t131;

    // 0x14222f74b: imul rdx, rdi
    rdx = t132;

    // 0x14222f74f: xor rdx, rax
    rdx = t133;

    // 0x14222f752: sub rdx, rsi
    rdx = t134;

    // 0x14222f755: sub rdx, r9
    rdx = t135;

    // 0x14222f762: mov r13, qword ptr [rbp - 0x40]
    r13 = v3454;

    // 0x14222f766: mov r11, r13
    r11 = v6059;

    // 0x14222f769: xor r11, r8
    r11 = t136;

    // 0x14222f76c: imul r11, r8
    r11 = t137;

    // 0x14222f770: mov rcx, r11
    rcx = v6070;

    // 0x14222f773: shr rcx, 0x3c
    rcx = t138;

    // 0x14222f777: mov rdi, r11
    rdi = v6070;

    // 0x14222f77a: shr rdi, 0x20
    rdi = t139;

    // 0x14222f77e: shr rdi, cl
    rdi = t140;

    // 0x14222f78b: add rax, rdx
    rax = t141;

    // 0x14222f78e: xor rdi, r11
    rdi = t142;

    // 0x14222f791: imul rdi, r8
    rdi = t143;

    // 0x14222f79f: mov r11, r13
    r11 = v6059;

    // 0x14222f7a2: xor r11, r8
    r11 = t144;

    // 0x14222f7a5: imul r11, r8
    r11 = t145;

    // 0x14222f7a9: mov rcx, r11
    rcx = v6131;

    // 0x14222f7ac: shr rcx, 0x3c
    rcx = t146;

    // 0x14222f7b0: mov rdx, r11
    rdx = v6131;

    // 0x14222f7b3: shr rdx, 0x20
    rdx = t147;

    // 0x14222f7b7: shr rdx, cl
    rdx = t148;

    // 0x14222f7ba: xor rdx, r11
    rdx = t149;

    // 0x14222f7bd: imul rdx, r8
    rdx = t150;

    // 0x14222f7c1: xor rdi, rdx
    rdi = t151;

    // 0x14222f7ce: mov r11, r13
    r11 = v6059;

    // 0x14222f7d1: xor r11, r8
    r11 = t152;

    // 0x14222f7d4: imul r11, r8
    r11 = t153;

    // 0x14222f7d8: mov rcx, r11
    rcx = v6189;

    // 0x14222f7db: shr rcx, 0x3c
    rcx = t154;

    // 0x14222f7df: mov rbx, r11
    rbx = v6189;

    // 0x14222f7e2: shr rbx, 0x20
    rbx = t155;

    // 0x14222f7e6: shr rbx, cl
    rbx = t156;

    // 0x14222f7f3: xor rcx, rdi
    rcx = t157;

    // 0x14222f7f6: xor rbx, r11
    rbx = t158;

    // 0x14222f7f9: imul rbx, r8
    rbx = t159;

    // 0x14222f7fd: xor rbx, rdx
    rbx = t160;

    // 0x14222f80a: xor r11, rbx
    r11 = t161;

    // 0x14222f80d: imul rax, r10
    rax = t162;

    // 0x14222f811: lea rdi, [r9 + rax]
    rdi = t163;

    // 0x14222f815: add rdi, rsi
    rdi = t164;

    // 0x14222f81b: mov r15, r12
    r15 = v5093;

    // 0x14222f82b: sub r8, rdi
    r8 = t165;

    // 0x14222f82e: add rdi, qword ptr [rbp - 0xb8]
    rdi = t166;

    // 0x14222f841: add rdi, r8
    rdi = v6289;

    // 0x14222f844: or r11, rcx
    r11 = t167;

    // 0x14222f847: sete bl
    rbx = t168;

    // 0x14222f857: mov r15, r13
    r15 = v6059;

    // 0x14222f85a: xor r15, r11
    r15 = t169;

    // 0x14222f85d: imul r15, r11
    r15 = t170;

    // 0x14222f861: mov rcx, r15
    rcx = v6349;

    // 0x14222f864: shr rcx, 0x3c
    rcx = t171;

    // 0x14222f868: mov r12, r15
    r12 = v6349;

    // 0x14222f86b: shr r12, 0x20
    r12 = t172;

    // 0x14222f86f: shr r12, cl
    r12 = t173;

    // 0x14222f872: xor r12, r15
    r12 = t174;

    // 0x14222f875: imul r12, r11
    r12 = t175;

    // 0x14222f879: xor r12, rdx
    r12 = t176;

    // 0x14222f88f: sete r10b
    r10 = t177;

    // 0x14222f8a7: mov rbx, r13
    rbx = v6059;

    // 0x14222f8aa: xor rbx, r11
    rbx = t178;

    // 0x14222f8ad: imul rbx, r11
    rbx = t179;

    // 0x14222f8b1: mov rcx, rbx
    rcx = v6441;

    // 0x14222f8b4: shr rcx, 0x3c
    rcx = t180;

    // 0x14222f8b8: mov r13, rbx
    r13 = v6441;

    // 0x14222f8bb: shr r13, 0x20
    r13 = t181;

    // 0x14222f8bf: shr r13, cl
    r13 = t182;

    // 0x14222f8c2: xor r13, rbx
    r13 = t183;

    // 0x14222f8c5: imul r13, r11
    r13 = t184;

    // 0x14222f8c9: xor r13, rdx
    r13 = t185;

    // 0x14222f8cc: mov rcx, r13
    rcx = v6481;

    // 0x14222f8cf: sub rcx, rsi
    rcx = t186;

    // 0x14222f8d2: sub rcx, r9
    rcx = t187;

    // 0x14222f8d5: sub rcx, rax
    rcx = t188;

    // 0x14222f8d8: sub rcx, r8
    rcx = v6506;

    // 0x14222f8e5: add rax, rcx
    rax = t189;

    // 0x14222f8ec: add rax, rdi
    rax = v6314;

    // 0x14222f8fd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3332;

    // 0x14222f901: imul rdx, rsi
    rdx = t190;

    // 0x14222f90f: add r14, rdx
    r14 = t191;

    // 0x14222f912: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5402;

    // 0x14222f916: imul r14, rdi
    r14 = v6565;

    // 0x14222f91a: sub rdx, r14
    rdx = t192;

    // 0x14222f927: add rax, rdx
    rax = t193;

    // 0x14222f92a: mov r8, qword ptr [rbp - 0x78]
    r8 = v5573;

    // 0x14222f936: sub rdx, rax
    rdx = v6579;

    // 0x14222f943: add rcx, rdx
    rcx = t194;

    // 0x14222f946: mov rax, qword ptr [rbp - 8]
    rax = v5855;

    // 0x14222f94a: imul rcx, rax
    rcx = v6624;

    // 0x14222f952: sub rdx, rcx
    rdx = t195;

    // 0x14222f95f: add r10, rdx
    r10 = t196;

    // 0x14222f962: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5965;

    // 0x14222f966: imul r10, rcx
    r10 = t197;

    // 0x14222f96e: mov r10, rcx
    r10 = v6667;

    // 0x14222f971: or r10, rax
    r10 = t198;

    // 0x14222f97e: mov rax, qword ptr [rbp - 0x98]
    rax = v2961;

    // 0x14222f985: imul rbx, rax
    rbx = t199;

    // 0x14222f993: add rbx, rcx
    rbx = t200;

    // 0x14222f996: imul rbx, rsi
    rbx = t201;

    // 0x14222f99a: mov rsi, rcx
    rsi = v6701;

    // 0x14222f99d: sub rsi, rbx
    rsi = t202;

    // 0x14222f9a0: add rbx, rax
    rbx = t203;

    // 0x14222f9a3: mov rax, r8
    rax = v6597;

    // 0x14222f9a6: or rax, rdi
    rax = v6573;

    // 0x14222f9a9: imul rsi, rax
    rsi = v6717;

    // 0x14222f9ad: mov r8, qword ptr [rbp - 0x90]
    r8 = v3495;

    // 0x14222f9b4: sub r8, rbx
    r8 = t204;

    // 0x14222f9b7: sub r8, rsi
    r8 = t205;

    // 0x14222f9ba: add r8, rcx
    r8 = t206;

    // 0x14222f9c7: mov r12, qword ptr [rbp - 0x20]
    r12 = v2794;

    // 0x14222f9ce: mov r11, qword ptr [rbp - 0x50]
    r11 = v2792;

    // 0x14222f9d2: mov rdi, r11
    rdi = v6783;

    // 0x14222f9d5: sub rdi, rbx
    rdi = t207;

    // 0x14222f9d8: add rdi, rcx
    rdi = t208;

    // 0x14222f9db: imul r8, r10
    r8 = t209;

    // 0x14222f9df: sub rdi, rsi
    rdi = t210;

    // 0x14222f9e2: sub rdi, r8
    rdi = t211;

    // 0x14222f9e5: mov r15, r8
    r15 = v6803;

    // 0x14222f9f2: add rcx, rdi
    rcx = t212;

    // 0x14222fa03: mov r9, qword ptr [rbp - 0x80]
    r9 = v6297;

    // 0x14222fa0b: sub rdi, rbx
    rdi = t213;

    // 0x14222fa0e: sub rdi, rsi
    rdi = t214;

    // 0x14222fa11: sub rdi, r8
    rdi = t215;

    // 0x14222fa14: sub rdi, rcx
    rdi = v6863;

    // 0x14222fa21: add r8, rdi
    r8 = t216;

    // 0x14222fa24: add rbx, rsi
    rbx = t217;

    // 0x14222fa27: add rbx, r15
    rbx = t218;

    // 0x14222fa2a: add rbx, rcx
    rbx = v6897;

    // 0x14222fa37: add rsi, rbx
    rsi = t219;

    // 0x14222fa3f: add rsi, r8
    rsi = v6915;

    // 0x14222fa4c: mov rcx, r12
    rcx = v6774;

    // 0x14222fa80: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3936;

    // 0x14222fa91: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x14222fa98: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6536;

    // 0x14222fab1: mov rsi, r8
    rsi = v7001;

    // 0x14222fab4: add rsi, rcx
    rsi = v7051;

    // 0x14222fab7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3332;

    // 0x14222fac6: sub rcx, rsi
    rcx = v7051;

    // 0x14222fac9: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3427;

    // 0x14222facd: add rsi, rcx
    rsi = v7082;

    // 0x14222fad8: sub rcx, rsi
    rcx = v7082;

    // 0x14222fadb: mov rax, qword ptr [rbp - 0x28]
    rax = v4824;

    // 0x14222fadf: add rax, rcx
    rax = v7123;

    // 0x14222fae6: imul rax, r10
    rax = t220;

    // 0x14222faee: sub rcx, rax
    rcx = t221;

    // 0x14222fafb: mov rax, qword ptr [rbp - 0x70]
    rax = v5054;

    // 0x14222fb03: lea r12, [rcx + rax]
    r12 = t222;

    // 0x14222fb07: add r8, rcx
    r8 = t223;

    // 0x14222fb0a: mov rax, qword ptr [rbp - 0xd0]
    rax = v3480;

    // 0x14222fb11: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3796;

    // 0x14222fb18: sub rsi, rax
    rsi = t224;

    // 0x14222fb1b: imul rsi, r10
    rsi = t225;

    // 0x14222fb1f: add rsi, rax
    rsi = t226;

    // 0x14222fb44: mov rdi, r11
    rdi = v6783;

    // 0x14222fb47: sub rdi, rsi
    rdi = t227;

    // 0x14222fb4a: add rcx, rdi
    rcx = t228;

    // 0x14222fb51: sub rax, rsi
    rax = t229;

    // 0x14222fb54: sub rax, rcx
    rax = v7258;

    // 0x14222fb61: add rsi, rax
    rsi = t230;

    // 0x14222fb64: mov rax, rsi
    rax = v7276;

    // 0x14222fb71: add rdi, qword ptr [rbp - 0x88]
    rdi = t231;

    // 0x14222fb78: imul rdi, rbx
    rdi = t232;

    // 0x14222fb86: sub r11, rdi
    r11 = t233;

    // 0x14222fb89: imul r11, qword ptr [rbp - 0x48]
    r11 = v7302;

    // 0x14222fb8e: sub r13, rdi
    r13 = t234;

    // 0x14222fb91: sub r13, r11
    r13 = t235;

    // 0x14222fb9e: add rbx, r13
    rbx = t236;

    // 0x14222fba1: sub rdx, qword ptr [rbp - 0x40]
    rdx = t237;

    // 0x14222fbaf: add r13, rdx
    r13 = t238;

    // 0x14222fbb6: sub rdx, r13
    rdx = v7340;

    // 0x14222fbc3: add r15, rdx
    r15 = t239;

    // 0x14222fbce: sub r8, r12
    r8 = v7177;

    // 0x14222fbd1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6412;

    // 0x14222fbe9: or rsi, r9
    rsi = v6841;

    // 0x14222fbec: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3388;

    // 0x14222fbf3: mov rax, qword ptr [rbp - 0xd8]
    rax = v3441;

    // 0x14222fbfa: sub rax, r10
    rax = t240;

    // 0x14222fbfd: mov r9, qword ptr [rbp - 8]
    r9 = v6686;

    // 0x14222fc01: imul rax, r9
    rax = t241;

    // 0x14222fc05: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3401;

    // 0x14222fc0c: sub rdx, r10
    rdx = t242;

    // 0x14222fc0f: add r10, rax
    r10 = t243;

    // 0x14222fc12: sub rdx, rax
    rdx = t244;

    // 0x14222fc19: add rdx, r10
    rdx = v7467;

    // 0x14222fc1c: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x14222fc28: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3414;

    // 0x14222fc2f: mov rax, qword ptr [rbp - 0x90]
    rax = v6939;

    // 0x14222fc36: sub rax, rdx
    rax = t245;

    // 0x14222fc43: add r10, rax
    r10 = t246;

    // 0x14222fc46: imul r10, r9
    r10 = t247;

    // 0x14222fc4a: mov rax, qword ptr [rbp - 0x98]
    rax = v6959;

    // 0x14222fc51: sub rax, rdx
    rax = t248;

    // 0x14222fc54: add rdx, r10
    rdx = t249;

    // 0x14222fc57: sub rax, r10
    rax = t250;

    // 0x14222fc64: add r10, rax
    r10 = t251;

    // 0x14222fc6b: add r10, rdx
    r10 = v7544;

    // 0x14222fc85: add rdx, qword ptr [rbp - 0xa0]
    rdx = v7067;

    // 0x14222fc8c: add rdx, qword ptr [rbp - 0x38]
    rdx = v7100;

    // 0x14222fc90: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7144;

    // 0x14222fc94: add rsi, rdx
    rsi = v7615;

    // 0x14222fc97: add rsi, qword ptr [rbp - 0x50]
    rsi = v7617;

    // 0x14222fc9b: add rsi, r8
    rsi = v7625;

    // 0x14222fca6: add rcx, qword ptr [rbp - 0xa8]
    rcx = v7201;

    // 0x14222fcad: add rcx, qword ptr [rbp - 0x30]
    rcx = v7652;

    // 0x14222fcb9: add rdi, qword ptr [rbp - 0xb8]
    rdi = t252;

    // 0x14222fcc0: add rdi, r11
    rdi = t253;

    // 0x14222fccd: add rcx, rdi
    rcx = t254;

    // 0x14222fcd0: add rcx, rbx
    rcx = v7697;

    // 0x14222fcdb: add r14, qword ptr [rbp - 0xf8]
    r14 = t255;

    // 0x14222fce2: add r14, qword ptr [rbp - 0x60]
    r14 = v7724;

    // 0x14222fce6: add r14, qword ptr [rbp - 0x58]
    r14 = t256;

    // 0x14222fcea: add r14, qword ptr [rbp - 0x40]
    r14 = t257;

    // 0x14222fcee: add r14, r13
    r14 = v7748;

    // 0x14222fcf1: add r14, r15
    r14 = v7756;

    // 0x14222fcfe: add rax, r14
    rax = t258;

    // 0x14222fd01: add rax, qword ptr [rbp - 0x18]
    rax = t259;

    // 0x14222fd0c: pop rbp
    rbp = v2057;

    // 0x1403c37b5: mov rsp, r12
    rsp = v7495;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6927;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7487;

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
    r9 = v7574;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7633;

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
    rdx = v7660;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c37c5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t260;
    *(uint8_t*)0x7fff001fee4e = t261;
    *(uint8_t*)0x7fff001fee4d = t262;
    *(uint8_t*)0x7fff001fee4c = t263;
    *(uint8_t*)0x7fff001fee4b = t264;
    *(uint8_t*)0x7fff001fee4a = t265;
    *(uint8_t*)0x7fff001fee49 = t266;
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
    *(uint8_t*)0x7fff001fee77 = t267;
    *(uint8_t*)0x7fff001fee76 = t268;
    *(uint8_t*)0x7fff001fee75 = t269;
    *(uint8_t*)0x7fff001fee74 = t270;
    *(uint8_t*)0x7fff001fee73 = t271;
    *(uint8_t*)0x7fff001fee72 = t272;
    *(uint8_t*)0x7fff001fee71 = t273;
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
    *(uint8_t*)0x7fff001fee97 = t274;
    *(uint8_t*)0x7fff001fee96 = t275;
    *(uint8_t*)0x7fff001fee95 = t276;
    *(uint8_t*)0x7fff001fee94 = t277;
    *(uint8_t*)0x7fff001fee93 = t278;
    *(uint8_t*)0x7fff001fee92 = t279;
    *(uint8_t*)0x7fff001fee91 = t280;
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
    *(uint8_t*)0x7fff001feecf = t281;
    *(uint8_t*)0x7fff001feece = t282;
    *(uint8_t*)0x7fff001feecd = t283;
    *(uint8_t*)0x7fff001feecc = t284;
    *(uint8_t*)0x7fff001feecb = t285;
    *(uint8_t*)0x7fff001feeca = t286;
    *(uint8_t*)0x7fff001feec9 = t287;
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
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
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
    *(uint8_t*)0x7fff001fef2f = t295;
    *(uint8_t*)0x7fff001fef2e = t296;
    *(uint8_t*)0x7fff001fef2d = t297;
    *(uint8_t*)0x7fff001fef2c = t298;
    *(uint8_t*)0x7fff001fef2b = t299;
    *(uint8_t*)0x7fff001fef2a = t300;
    *(uint8_t*)0x7fff001fef29 = t301;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t302;
    *(uint8_t*)0x7fff001fef3e = t303;
    *(uint8_t*)0x7fff001fef3d = t304;
    *(uint8_t*)0x7fff001fef3c = t305;
    *(uint8_t*)0x7fff001fef3b = t306;
    *(uint8_t*)0x7fff001fef3a = t307;
    *(uint8_t*)0x7fff001fef39 = t308;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t309;
    *(uint8_t*)0x7fff001fef46 = t310;
    *(uint8_t*)0x7fff001fef45 = t311;
    *(uint8_t*)0x7fff001fef44 = t312;
    *(uint8_t*)0x7fff001fef43 = t313;
    *(uint8_t*)0x7fff001fef42 = t314;
    *(uint8_t*)0x7fff001fef41 = t315;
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
    *(uint8_t*)0x7fff001fef67 = t316;
    *(uint8_t*)0x7fff001fef66 = t317;
    *(uint8_t*)0x7fff001fef65 = t318;
    *(uint8_t*)0x7fff001fef64 = t319;
    *(uint8_t*)0x7fff001fef63 = t320;
    *(uint8_t*)0x7fff001fef62 = t321;
    *(uint8_t*)0x7fff001fef61 = t322;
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
    *(uint8_t*)0x7fff001fef97 = t323;
    *(uint8_t*)0x7fff001fef96 = t324;
    *(uint8_t*)0x7fff001fef95 = t325;
    *(uint8_t*)0x7fff001fef94 = t326;
    *(uint8_t*)0x7fff001fef93 = t327;
    *(uint8_t*)0x7fff001fef92 = t328;
    *(uint8_t*)0x7fff001fef91 = t329;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t330;
    *(uint8_t*)0x7fff001fef9e = t331;
    *(uint8_t*)0x7fff001fef9d = t332;
    *(uint8_t*)0x7fff001fef9c = t333;
    *(uint8_t*)0x7fff001fef9b = t334;
    *(uint8_t*)0x7fff001fef9a = t335;
    *(uint8_t*)0x7fff001fef99 = t336;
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
    *(uint8_t*)0x7fff001fefb7 = t337;
    *(uint8_t*)0x7fff001fefb6 = t338;
    *(uint8_t*)0x7fff001fefb5 = t339;
    *(uint8_t*)0x7fff001fefb4 = t340;
    *(uint8_t*)0x7fff001fefb3 = t341;
    *(uint8_t*)0x7fff001fefb2 = t342;
    *(uint8_t*)0x7fff001fefb1 = t343;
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

    // 0x1403d239a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14203c9bf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14203c9d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14222ed54: push rbp
    *(uint8_t*)0x7fff001fee37 = t316;
    *(uint8_t*)0x7fff001fee36 = t317;
    *(uint8_t*)0x7fff001fee35 = t318;
    *(uint8_t*)0x7fff001fee34 = t319;
    *(uint8_t*)0x7fff001fee33 = t320;
    *(uint8_t*)0x7fff001fee32 = t321;
    *(uint8_t*)0x7fff001fee31 = t322;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14222ed88: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7c837ce65abb6742;

    // 0x14222ed9c: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14222edc7: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x7c51439edb544fe;

    // 0x14222edd1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2890;

    // 0x14222ee05: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xe819d8c3d53c7edc;

    // 0x14222ee0d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t344;
    *(uint8_t*)0x7fff001fed9e = t345;
    *(uint8_t*)0x7fff001fed9d = t346;
    *(uint8_t*)0x7fff001fed9c = t347;
    *(uint8_t*)0x7fff001fed9b = t348;
    *(uint8_t*)0x7fff001fed9a = t349;
    *(uint8_t*)0x7fff001fed99 = t350;
    *(uint64_t*)0x7fff001fed98 = v2961;

    // 0x14222ee17: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2974;

    // 0x14222eed7: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t351;
    *(uint8_t*)0x7fff001fedee = t352;
    *(uint8_t*)0x7fff001feded = t353;
    *(uint8_t*)0x7fff001fedec = t354;
    *(uint8_t*)0x7fff001fedeb = t355;
    *(uint8_t*)0x7fff001fedea = t356;
    *(uint8_t*)0x7fff001fede9 = t357;
    *(uint64_t*)0x7fff001fede8 = v3134;

    // 0x14222ef2d: cmp r9, rcx
    *(bytes<0>*)<sym> = t358;

    // 0x14222ef39: and edi, esi
    *(bytes<0>*)<sym> = t359;

    // 0x14222ef3b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t360;
    *(uint8_t*)0x7fff001fee06 = t361;
    *(uint8_t*)0x7fff001fee05 = t362;
    *(uint8_t*)0x7fff001fee04 = t363;
    *(uint8_t*)0x7fff001fee03 = t364;
    *(uint8_t*)0x7fff001fee02 = t365;
    *(uint8_t*)0x7fff001fee01 = t366;
    *(uint64_t*)0x7fff001fee00 = v3332;

    // 0x14222ef55: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t367;
    *(uint8_t*)0x7fff001fed3e = t368;
    *(uint8_t*)0x7fff001fed3d = t369;
    *(uint8_t*)0x7fff001fed3c = t370;
    *(uint8_t*)0x7fff001fed3b = t371;
    *(uint8_t*)0x7fff001fed3a = t372;
    *(uint8_t*)0x7fff001fed39 = t373;
    *(uint64_t*)0x7fff001fed38 = v3356;

    // 0x14222ef60: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x7c;
    *(uint8_t*)0x7fff001fed7e = 0x30;
    *(uint8_t*)0x7fff001fed7d = 0x41;
    *(uint8_t*)0x7fff001fed7c = 0x53;
    *(uint8_t*)0x7fff001fed7b = 0xb9;
    *(uint8_t*)0x7fff001fed7a = 0xe6;
    *(uint8_t*)0x7fff001fed79 = 0x60;
    *(uint64_t*)0x7fff001fed78 = v3375;

    // 0x14222ef6c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t374;
    *(uint8_t*)0x7fff001fed56 = t375;
    *(uint8_t*)0x7fff001fed55 = t376;
    *(uint8_t*)0x7fff001fed54 = t377;
    *(uint8_t*)0x7fff001fed53 = t378;
    *(uint8_t*)0x7fff001fed52 = t379;
    *(uint8_t*)0x7fff001fed51 = t380;
    *(uint64_t*)0x7fff001fed50 = v3388;

    // 0x14222ef78: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t381;
    *(uint8_t*)0x7fff001fed4e = t382;
    *(uint8_t*)0x7fff001fed4d = t383;
    *(uint8_t*)0x7fff001fed4c = t384;
    *(uint8_t*)0x7fff001fed4b = t385;
    *(uint8_t*)0x7fff001fed4a = t386;
    *(uint8_t*)0x7fff001fed49 = t387;
    *(uint64_t*)0x7fff001fed48 = v3401;

    // 0x14222ef87: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t388;
    *(uint8_t*)0x7fff001fed46 = t389;
    *(uint8_t*)0x7fff001fed45 = t390;
    *(uint8_t*)0x7fff001fed44 = t391;
    *(uint8_t*)0x7fff001fed43 = t392;
    *(uint8_t*)0x7fff001fed42 = t393;
    *(uint8_t*)0x7fff001fed41 = t394;
    *(uint64_t*)0x7fff001fed40 = v3414;

    // 0x14222ef96: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3427;

    // 0x14222ef9a: mov ecx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t395;

    // 0x14222efa2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t396;
    *(uint8_t*)0x7fff001fed5e = t397;
    *(uint8_t*)0x7fff001fed5d = t398;
    *(uint8_t*)0x7fff001fed5c = t399;
    *(uint8_t*)0x7fff001fed5b = t306;
    *(uint8_t*)0x7fff001fed5a = t307;
    *(uint8_t*)0x7fff001fed59 = t308;
    *(uint64_t*)0x7fff001fed58 = v3441;

    // 0x14222efb1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t400;
    *(uint8_t*)0x7fff001fedf6 = t401;
    *(uint8_t*)0x7fff001fedf5 = t402;
    *(uint8_t*)0x7fff001fedf4 = t403;
    *(uint8_t*)0x7fff001fedf3 = t404;
    *(uint8_t*)0x7fff001fedf2 = t405;
    *(uint8_t*)0x7fff001fedf1 = t406;
    *(uint64_t*)0x7fff001fedf0 = v3454;

    // 0x14222efbd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t407;
    *(uint8_t*)0x7fff001fedb6 = t408;
    *(uint8_t*)0x7fff001fedb5 = t409;
    *(uint8_t*)0x7fff001fedb4 = t410;
    *(uint8_t*)0x7fff001fedb3 = t411;
    *(uint8_t*)0x7fff001fedb2 = t412;
    *(uint8_t*)0x7fff001fedb1 = t413;
    *(uint64_t*)0x7fff001fedb0 = v3467;

    // 0x14222efc9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t414;
    *(uint8_t*)0x7fff001fed66 = t415;
    *(uint8_t*)0x7fff001fed65 = t416;
    *(uint8_t*)0x7fff001fed64 = t417;
    *(uint8_t*)0x7fff001fed63 = t418;
    *(uint8_t*)0x7fff001fed62 = t419;
    *(uint8_t*)0x7fff001fed61 = t420;
    *(uint64_t*)0x7fff001fed60 = v3480;

    // 0x14222effe: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3495;

    // 0x14222f010: add r8d, edx
    *(bytes<0>*)<sym> = t421;

    // 0x14222f016: cmp rsi, rdi
    *(bytes<0>*)<sym> = t422;

    // 0x14222f028: cmp rsi, 0x38
    *(bytes<0>*)<sym> = t423;

    // 0x14222f02c: adc r9d, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x14222f052: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14222f073: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v2824;

    // 0x14222f0cb: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3796;

    // 0x14222f0d8: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t425;
    *(uint8_t*)0x7fff001fedae = t426;
    *(uint8_t*)0x7fff001fedad = t427;
    *(uint8_t*)0x7fff001fedac = t428;
    *(uint8_t*)0x7fff001fedab = t429;
    *(uint8_t*)0x7fff001fedaa = t430;
    *(uint8_t*)0x7fff001feda9 = t431;
    *(uint64_t*)0x7fff001feda8 = v3508;

    // 0x14222f0f8: add ecx, edx
    *(bytes<0>*)<sym> = t421;

    // 0x14222f0fc: cmp rax, rdi
    *(bytes<0>*)<sym> = t432;

    // 0x14222f102: cmp r8, rdi
    *(bytes<0>*)<sym> = t433;

    // 0x14222f105: adc edx, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x14222f111: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t435;
    *(uint8_t*)0x7fff001fee0e = t436;
    *(uint8_t*)0x7fff001fee0d = t437;
    *(uint8_t*)0x7fff001fee0c = t438;
    *(uint8_t*)0x7fff001fee0b = t439;
    *(uint8_t*)0x7fff001fee0a = t440;
    *(uint8_t*)0x7fff001fee09 = t441;
    *(uint64_t*)0x7fff001fee08 = v3914;

    // 0x14222f123: mov ecx, esi
    *(bytes<0>*)<sym> = t442;

    // 0x14222f128: lea eax, [rsi + r8]
    *(bytes<0>*)<sym> = t442;

    // 0x14222f12e: lea edi, [rcx + rcx]
    *(bytes<0>*)<sym> = t443;

    // 0x14222f145: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t444;
    *(uint8_t*)0x7fff001fedc6 = t445;
    *(uint8_t*)0x7fff001fedc5 = t446;
    *(uint8_t*)0x7fff001fedc4 = t447;
    *(uint8_t*)0x7fff001fedc3 = t448;
    *(uint8_t*)0x7fff001fedc2 = t449;
    *(uint8_t*)0x7fff001fedc1 = t450;
    *(uint64_t*)0x7fff001fedc0 = v3978;

    // 0x14222f149: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3936;

    // 0x14222f167: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222f16e: cmp dl, al
    *(bytes<0>*)<sym> = t451;

    // 0x14222f1bb: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4158;

    // 0x14222f20b: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4250;

    // 0x14222f21c: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4283;

    // 0x14222f22d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4300;

    // 0x14222f237: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14222f279: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14222f28a: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222f290: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x19f3b5e;

    // 0x14222f2eb: cmp qword ptr [rbp - 0x58], r8
    *(bytes<0>*)<sym> = v4250;

    // 0x14222f2f6: cmp r8, r10
    *(bytes<0>*)<sym> = v4601;

    // 0x14222f30d: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222f31a: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222f32e: cmp r11d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x577a1f;

    // 0x14222f33e: mov byte ptr [rcx + rax], r9b
    *(uint8_t*)0x7fff001fed70 = t452;
    *(uint8_t*)0x7fff001fed70 = t452;

    // 0x14222f3f9: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222f402: cmp rdx, rdi
    *(bytes<0>*)<sym> = v4963;

    // 0x14222f41d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x1c;
    *(uint8_t*)0x7fff001fedc6 = 0x18;
    *(uint8_t*)0x7fff001fedc5 = 0xdc;
    *(uint8_t*)0x7fff001fedc4 = 0x85;
    *(uint8_t*)0x7fff001fedc3 = 0x17;
    *(uint8_t*)0x7fff001fedc2 = 0xcf;
    *(uint8_t*)0x7fff001fedc1 = 0x9c;
    *(uint64_t*)0x7fff001fedc0 = v5054;

    // 0x14222f421: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4824;

    // 0x14222f464: mov qword ptr [r9 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xbf;
    *(uint8_t*)0x7fff001ff00e = 0x64;
    *(uint8_t*)0x7fff001ff00d = 0xae;
    *(uint8_t*)0x7fff001ff00c = 0xf4;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0x9f;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v5139;

    // 0x14222f49e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t453;
    *(uint8_t*)0x7fff001fedae = t454;
    *(uint8_t*)0x7fff001fedad = t455;
    *(uint8_t*)0x7fff001fedac = t456;
    *(uint8_t*)0x7fff001fedab = t457;
    *(uint8_t*)0x7fff001fedaa = t458;
    *(uint8_t*)0x7fff001feda9 = t459;
    *(uint64_t*)0x7fff001feda8 = v5215;

    // 0x14222f547: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5402;

    // 0x14222f5a3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8ab16eaad3a803a3;

    // 0x14222f5d8: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5573;

    // 0x14222f6c2: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5855;

    // 0x14222f70c: cmp r11, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x14222f719: movzx ecx, dl
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x14222f71c: and r10d, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x14222f71f: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t464;
    *(uint8_t*)0x7fff001fedce = t465;
    *(uint8_t*)0x7fff001fedcd = t466;
    *(uint8_t*)0x7fff001fedcc = t467;
    *(uint8_t*)0x7fff001fedcb = t468;
    *(uint8_t*)0x7fff001fedca = t469;
    *(uint8_t*)0x7fff001fedc9 = t470;
    *(uint64_t*)0x7fff001fedc8 = v5965;

    // 0x14222f839: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6297;

    // 0x14222f886: cmp r12, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x14222f899: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6412;

    // 0x14222f8ef: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t472;
    *(uint8_t*)0x7fff001fee1e = t473;
    *(uint8_t*)0x7fff001fee1d = t474;
    *(uint8_t*)0x7fff001fee1c = t475;
    *(uint8_t*)0x7fff001fee1b = t476;
    *(uint8_t*)0x7fff001fee1a = t477;
    *(uint8_t*)0x7fff001fee19 = t478;
    *(uint64_t*)0x7fff001fee18 = v6536;

    // 0x14222f932: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6599;

    // 0x14222f94e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t479;
    *(uint8_t*)0x7fff001fedde = t480;
    *(uint8_t*)0x7fff001feddd = t481;
    *(uint8_t*)0x7fff001feddc = t482;
    *(uint8_t*)0x7fff001feddb = t483;
    *(uint8_t*)0x7fff001fedda = t484;
    *(uint8_t*)0x7fff001fedd9 = t485;
    *(uint64_t*)0x7fff001fedd8 = v6634;

    // 0x14222f96a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t486;
    *(uint8_t*)0x7fff001fedf6 = t487;
    *(uint8_t*)0x7fff001fedf5 = t488;
    *(uint8_t*)0x7fff001fedf4 = t489;
    *(uint8_t*)0x7fff001fedf3 = t490;
    *(uint8_t*)0x7fff001fedf2 = t491;
    *(uint8_t*)0x7fff001fedf1 = t492;
    *(uint64_t*)0x7fff001fedf0 = v6669;

    // 0x14222fa52: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x12;
    *(uint8_t*)0x7fff001feda6 = 0xe6;
    *(uint8_t*)0x7fff001feda5 = 0x57;
    *(uint8_t*)0x7fff001feda4 = 0x3f;
    *(uint8_t*)0x7fff001feda3 = 0x3a;
    *(uint8_t*)0x7fff001feda2 = 0x5e;
    *(uint8_t*)0x7fff001feda1 = 0x73;
    *(uint64_t*)0x7fff001feda0 = v6939;

    // 0x14222fa66: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xaf;
    *(uint8_t*)0x7fff001fed9e = 0x30;
    *(uint8_t*)0x7fff001fed9d = 0x98;
    *(uint8_t*)0x7fff001fed9c = 0x4c;
    *(uint8_t*)0x7fff001fed9b = 0x74;
    *(uint8_t*)0x7fff001fed9a = 0xe4;
    *(uint8_t*)0x7fff001fed99 = 0x52;
    *(uint64_t*)0x7fff001fed98 = v6959;

    // 0x14222fa8d: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7005;

    // 0x14222fa9c: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t493;
    *(uint8_t*)0x7fff001fee46 = t494;
    *(uint8_t*)0x7fff001fee45 = t495;
    *(uint8_t*)0x7fff001fee44 = t496;
    *(uint8_t*)0x7fff001fee43 = t497;
    *(uint8_t*)0x7fff001fee42 = t498;
    *(uint8_t*)0x7fff001fee41 = t499;
    *(uint64_t*)0x7fff001fee40 = v7025;

    // 0x14222fa9f: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v6927;

    // 0x14222fabf: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7067;

    // 0x14222fad4: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7100;

    // 0x14222fae2: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t507;
    *(uint8_t*)0x7fff001fee2e = t508;
    *(uint8_t*)0x7fff001fee2d = t509;
    *(uint8_t*)0x7fff001fee2c = t510;
    *(uint8_t*)0x7fff001fee2b = t511;
    *(uint8_t*)0x7fff001fee2a = t512;
    *(uint8_t*)0x7fff001fee29 = t513;
    *(uint64_t*)0x7fff001fee28 = v6686;

    // 0x14222faea: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t514;
    *(uint8_t*)0x7fff001fee0e = t515;
    *(uint8_t*)0x7fff001fee0d = t516;
    *(uint8_t*)0x7fff001fee0c = t517;
    *(uint8_t*)0x7fff001fee0b = t518;
    *(uint8_t*)0x7fff001fee0a = t519;
    *(uint8_t*)0x7fff001fee09 = t520;
    *(uint64_t*)0x7fff001fee08 = v7144;

    // 0x14222fb22: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t521;
    *(uint8_t*)0x7fff001fed8e = t522;
    *(uint8_t*)0x7fff001fed8d = t523;
    *(uint8_t*)0x7fff001fed8c = t524;
    *(uint8_t*)0x7fff001fed8b = t525;
    *(uint8_t*)0x7fff001fed8a = t526;
    *(uint8_t*)0x7fff001fed89 = t527;
    *(uint64_t*)0x7fff001fed88 = v7201;

    // 0x14222fbca: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7380;

    // 0x14222fbdd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7409;

    // 0x14222fc23: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t528;
    *(uint8_t*)0x7fff001fee76 = t529;
    *(uint8_t*)0x7fff001fee75 = t530;
    *(uint8_t*)0x7fff001fee74 = t531;
    *(uint8_t*)0x7fff001fee73 = t532;
    *(uint8_t*)0x7fff001fee72 = t533;
    *(uint8_t*)0x7fff001fee71 = t534;
    *(uint64_t*)0x7fff001fee70 = v7487;

    // 0x14222fc6e: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t535;
    *(uint8_t*)0x7fff001fef2e = t536;
    *(uint8_t*)0x7fff001fef2d = t537;
    *(uint8_t*)0x7fff001fef2c = t538;
    *(uint8_t*)0x7fff001fef2b = t539;
    *(uint8_t*)0x7fff001fef2a = t540;
    *(uint8_t*)0x7fff001fef29 = t541;
    *(uint64_t*)0x7fff001fef28 = v7574;

    // 0x14222fc9e: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t542;
    *(uint8_t*)0x7fff001fef36 = t543;
    *(uint8_t*)0x7fff001fef35 = t544;
    *(uint8_t*)0x7fff001fef34 = t545;
    *(uint8_t*)0x7fff001fef33 = t546;
    *(uint8_t*)0x7fff001fef32 = t547;
    *(uint8_t*)0x7fff001fef31 = t548;
    *(uint64_t*)0x7fff001fef30 = v7633;

    // 0x14222fcb1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v7660;

    // 0x14222fcd3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t556;
    *(uint8_t*)0x7fff001fefde = t557;
    *(uint8_t*)0x7fff001fefdd = t558;
    *(uint8_t*)0x7fff001fefdc = t559;
    *(uint8_t*)0x7fff001fefdb = t560;
    *(uint8_t*)0x7fff001fefda = t561;
    *(uint8_t*)0x7fff001fefd9 = t562;
    *(uint64_t*)0x7fff001fefd8 = v7705;

    // 0x1403c37b8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1403c37bd;

    // 0x1403c37c5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1403c37c9;

    // 0xbf64aef43f9f3b5e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t563;
    *(uint8_t*)0xbf64aef43f9f3b5e = t563;

    // 0xbf64aef43f9f3b60: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t564;
    *(uint8_t*)0xbf64aef43f9f3b5e = t564;

    // 0xbf64aef43f9f3b62: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t565;
    *(uint8_t*)0xbf64aef43f9f3b5e = t565;

    // 0xbf64aef43f9f3b64: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t566;
    *(uint8_t*)0xbf64aef43f9f3b5e = t566;

    // 0xbf64aef43f9f3b66: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t567;
    *(uint8_t*)0xbf64aef43f9f3b5e = t567;

    // 0xbf64aef43f9f3b68: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t568;
    *(uint8_t*)0xbf64aef43f9f3b5e = t568;

    // 0xbf64aef43f9f3b6a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t569;
    *(uint8_t*)0xbf64aef43f9f3b5e = t569;

    // 0xbf64aef43f9f3b6c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t570;
    *(uint8_t*)0xbf64aef43f9f3b5e = t570;

    // 0xbf64aef43f9f3b6e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t571;
    *(uint8_t*)0xbf64aef43f9f3b5e = t571;

    // 0xbf64aef43f9f3b70: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t572;
    *(uint8_t*)0xbf64aef43f9f3b5e = t572;

    // 0xbf64aef43f9f3b72: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t573;
    *(uint8_t*)0xbf64aef43f9f3b5e = t573;

    // 0xbf64aef43f9f3b74: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t574;
    *(uint8_t*)0xbf64aef43f9f3b5e = t574;

    // 0xbf64aef43f9f3b76: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t575;
    *(uint8_t*)0xbf64aef43f9f3b5e = t575;

    // 0xbf64aef43f9f3b78: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t576;
    *(uint8_t*)0xbf64aef43f9f3b5e = t576;

    // 0xbf64aef43f9f3b7a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t577;
    *(uint8_t*)0xbf64aef43f9f3b5e = t577;

    // 0xbf64aef43f9f3b7c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t578;
    *(uint8_t*)0xbf64aef43f9f3b5e = t578;

    // 0xbf64aef43f9f3b7e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t579;
    *(uint8_t*)0xbf64aef43f9f3b5e = t579;

    // 0xbf64aef43f9f3b80: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t580;
    *(uint8_t*)0xbf64aef43f9f3b5e = t580;

    // 0xbf64aef43f9f3b82: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t581;
    *(uint8_t*)0xbf64aef43f9f3b5e = t581;

    // 0xbf64aef43f9f3b84: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t582;
    *(uint8_t*)0xbf64aef43f9f3b5e = t582;

    // 0xbf64aef43f9f3b86: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t583;
    *(uint8_t*)0xbf64aef43f9f3b5e = t583;

    // 0xbf64aef43f9f3b88: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t584;
    *(uint8_t*)0xbf64aef43f9f3b5e = t584;

    // 0xbf64aef43f9f3b8a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t585;
    *(uint8_t*)0xbf64aef43f9f3b5e = t585;

    // 0xbf64aef43f9f3b8c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t586;
    *(uint8_t*)0xbf64aef43f9f3b5e = t586;

    // 0xbf64aef43f9f3b8e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t587;
    *(uint8_t*)0xbf64aef43f9f3b5e = t587;

    // 0xbf64aef43f9f3b90: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t588;
    *(uint8_t*)0xbf64aef43f9f3b5e = t588;

    // 0xbf64aef43f9f3b92: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t589;
    *(uint8_t*)0xbf64aef43f9f3b5e = t589;

    // 0xbf64aef43f9f3b94: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t590;
    *(uint8_t*)0xbf64aef43f9f3b5e = t590;

    // 0xbf64aef43f9f3b96: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t591;
    *(uint8_t*)0xbf64aef43f9f3b5e = t591;

    // 0xbf64aef43f9f3b98: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t592;
    *(uint8_t*)0xbf64aef43f9f3b5e = t592;

    // 0xbf64aef43f9f3b9a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t593;
    *(uint8_t*)0xbf64aef43f9f3b5e = t593;

    // 0xbf64aef43f9f3b9c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t594;
    *(uint8_t*)0xbf64aef43f9f3b5e = t594;

    // 0xbf64aef43f9f3b9e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t595;
    *(uint8_t*)0xbf64aef43f9f3b5e = t595;

    // 0xbf64aef43f9f3ba0: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t596;
    *(uint8_t*)0xbf64aef43f9f3b5e = t596;

    // 0xbf64aef43f9f3ba2: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t597;
    *(uint8_t*)0xbf64aef43f9f3b5e = t597;

    // 0xbf64aef43f9f3ba4: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t598;
    *(uint8_t*)0xbf64aef43f9f3b5e = t598;

    // 0xbf64aef43f9f3ba6: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t599;
    *(uint8_t*)0xbf64aef43f9f3b5e = t599;

    // 0xbf64aef43f9f3ba8: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t600;
    *(uint8_t*)0xbf64aef43f9f3b5e = t600;

    // 0xbf64aef43f9f3baa: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t601;
    *(uint8_t*)0xbf64aef43f9f3b5e = t601;

    // 0xbf64aef43f9f3bac: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t602;
    *(uint8_t*)0xbf64aef43f9f3b5e = t602;

    // 0xbf64aef43f9f3bae: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t603;
    *(uint8_t*)0xbf64aef43f9f3b5e = t603;

    // 0xbf64aef43f9f3bb0: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t604;
    *(uint8_t*)0xbf64aef43f9f3b5e = t604;

    // 0xbf64aef43f9f3bb2: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t605;
    *(uint8_t*)0xbf64aef43f9f3b5e = t605;
```
