# Devirtualized pseudocode — chain driver_140492c68

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140492c68` |
| seed | `0x1b8023250d031556` |
| insns_emulated | `3891` |
| expected_insns | `980` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c18dc8517cfb32d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 924 |
| raw mem_writes | 6835 |
| stmts after lifting | 2145 |
| constant-only writes before fold | 1059 |
| constant-only writes after fold  | 1059 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 574 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0x1c18dc8517cf9ceb
   rcx = 0x7fff001ff0d8
   rdx = 0x7fff001ff090
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c18dc8517cfb32f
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
  t167 = (v6289 + v6310)
  t168 = (v6247 | v6220)
  t169 = concat(0xe842ad, ((v6327 == 1) ? 0x1 : 0x0))
  t170 = concat(0xe842ad, (((v6327 == 1) ? 0x1 : 0x0) & 0x1))
  t171 = (v6340 ^ v6338)
  t172 = (v6342 * v6338)
  t173 = (v6353 >> 0x3c)
  t174 = (v6362 >> 0x20)
  t175 = (v6364 >> (zext<64>(extract<7:0>(v6355)) & 0x3f))
  t176 = (v6371 ^ v6349)
  t177 = (v6378 * v6338)
  t178 = (v6385 ^ v6167)
  t179 = concat(0x0, ((v6404 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v6411)
  t181 = zext<?>(v6414)
  t182 = (v6435 ^ v6433)
  t183 = (v6437 * v6433)
  t184 = (v6448 >> 0x3c)
  t185 = (v6457 >> 0x20)
  t186 = (v6459 >> (zext<64>(extract<7:0>(v6450)) & 0x3f))
  t187 = (v6466 ^ v6444)
  t188 = (v6473 * v6433)
  t189 = (v6480 ^ v6167)
  t190 = (v6491 - v5681)
  t191 = (v6493 - v5868)
  t192 = (v6501 - v6254)
  t193 = (v6509 - v6310)
  t194 = (v6525 + v6517)
  t195 = (v6527 * v6415)
  t196 = (v6535 + v6314)
  t197 = (v6558 * v6560)
  t198 = (v6566 + v6562)
  t199 = (v6562 - v6578)
  t200 = (v6590 + v6582)
  t201 = (v6625 + v6617)
  t202 = (v6617 - v6637)
  t203 = (v6660 + v6652)
  t204 = (v6662 * v6670)
  t205 = (v6687 | v6635)
  t206 = (v6696 * v6698)
  t207 = (v6700 + v6704)
  t208 = (v6706 * v6560)
  t209 = (v6718 - v6714)
  t210 = (v6714 + v6698)
  t211 = -(v6728)
  t212 = (v6751 - v6745)
  t213 = (v6759 + v6704)
  t214 = (v6788 - v6728)
  t215 = (v6790 + v6779)
  t216 = (v6767 * v6689)
  t217 = (v6798 - v6745)
  t218 = (v6810 - v6806)
  t219 = (v6828 + v6818)
  t220 = (v6840 - v6728)
  t221 = (v6850 - v6745)
  t222 = (v6858 - v6806)
  t223 = (v6866 - v6846)
  t224 = (v6882 + v6874)
  t225 = (v6728 + v6745)
  t226 = (v6892 + v6826)
  t227 = (v6900 + v6846)
  t228 = (v6916 + v6908)
  t229 = (v6884 * v6415)
  t230 = (v6918 + v6926)
  t231 = (v7128 * v6689)
  t232 = -(v7147)
  t233 = (v7162 + v7172)
  t234 = (v7174 + v7162)
  t235 = -(v7188)
  t236 = (v7192 * v6689)
  t237 = (v7200 + v7188)
  t238 = (v7239 - v7204)
  t239 = (v7225 + v7241)
  t240 = (v7235 - v7204)
  t241 = (v7261 - v7257)
  t242 = (v7277 + v7269)
  t243 = (v7289 + v5215)
  t244 = (v7291 * v7068)
  t245 = (v7303 - v7299)
  t246 = (v6484 - v7299)
  t247 = (v7317 - v7313)
  t248 = (v7333 + v7325)
  t249 = (v6652 - v6672)
  t250 = (v7351 + v7343)
  t251 = (v7343 - v7361)
  t252 = (v7373 + v7365)
  t253 = (v7180 - v7383)
  t254 = (v7398 * v7406)
  t255 = (v7287 * v7406)
  t256 = (v7335 * v7406)
  t257 = (v7375 * v7406)
  t258 = (v7406 | v6844)
  t259 = (v7444 - v7442)
  t260 = (v7446 * v7454)
  t261 = (v7460 - v7442)
  t262 = (v7442 + v7456)
  t263 = (v7462 - v7456)
  t264 = (v7478 * v7435)
  t265 = (v7486 + v7470)
  t266 = (v7513 - v7511)
  t267 = (v7523 + v7515)
  t268 = (v7525 * v7454)
  t269 = (v7537 - v7511)
  t270 = (v7511 + v7533)
  t271 = (v7539 - v7533)
  t272 = (v7563 + v7555)
  t273 = (v7565 * v7435)
  t274 = (v7573 + v7547)
  t275 = (v7620 + v7383)
  t276 = (v7628 + v7408)
  t277 = (v7257 + v7204)
  t278 = (v7655 + v7412)
  t279 = (v7299 + v3375)
  t280 = (v7682 + v7313)
  t281 = (v7698 + v7690)
  t282 = (v7700 + v7427)
  t283 = (v6578 + v3356)
  t284 = (v7735 + v6637)
  t285 = (v7743 + v6672)
  t286 = (v7751 + v7361)
  t287 = (v7759 + v7431)
  t288 = (v7775 + v7767)
  t289 = (v7777 + v6539)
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
  t374 = extract<63:56>(v2961)
  t375 = extract<55:48>(v2961)
  t376 = extract<47:40>(v2961)
  t377 = extract<39:32>(v2961)
  t378 = extract<31:24>(v2961)
  t379 = extract<23:16>(v2961)
  t380 = extract<15:8>(v2961)
  t381 = extract<63:56>(v3134)
  t382 = extract<55:48>(v3134)
  t383 = extract<47:40>(v3134)
  t384 = extract<39:32>(v3134)
  t385 = extract<31:24>(v3134)
  t386 = extract<23:16>(v3134)
  t387 = extract<15:8>(v3134)
  t388 = (v3310 - v3317)
  t389 = (extract<31:0>(v3329) & extract<31:0>(v3257))
  t390 = extract<63:56>(v3332)
  t391 = extract<55:48>(v3332)
  t392 = extract<47:40>(v3332)
  t393 = extract<39:32>(v3332)
  t394 = extract<31:24>(v3331)
  t395 = extract<23:16>(v3331)
  t396 = extract<15:8>(v3331)
  t397 = extract<63:56>(v3356)
  t398 = extract<55:48>(v3356)
  t399 = extract<47:40>(v3356)
  t400 = extract<39:32>(v3356)
  t401 = extract<31:24>(v3356)
  t402 = extract<23:16>(v3356)
  t403 = extract<15:8>(v3356)
  t404 = extract<63:56>(v3388)
  t405 = extract<55:48>(v3388)
  t406 = extract<47:40>(v3388)
  t407 = extract<39:32>(v3388)
  t408 = extract<31:24>(v3388)
  t409 = extract<23:16>(v3388)
  t410 = extract<15:8>(v3388)
  t411 = extract<63:56>(v3401)
  t412 = extract<55:48>(v3401)
  t413 = extract<47:40>(v3401)
  t414 = extract<39:32>(v3401)
  t415 = extract<31:24>(v3401)
  t416 = extract<23:16>(v3401)
  t417 = extract<15:8>(v3401)
  t418 = extract<63:56>(v3414)
  t419 = extract<55:48>(v3414)
  t420 = extract<47:40>(v3414)
  t421 = extract<39:32>(v3414)
  t422 = extract<31:24>(v3414)
  t423 = extract<23:16>(v3414)
  t424 = extract<15:8>(v3414)
  t425 = extract<31:0>(v2053)
  t426 = extract<63:56>(v3441)
  t427 = extract<55:48>(v3441)
  t428 = extract<47:40>(v3441)
  t429 = extract<39:32>(v3441)
  t430 = extract<63:56>(v3454)
  t431 = extract<55:48>(v3454)
  t432 = extract<47:40>(v3454)
  t433 = extract<39:32>(v3454)
  t434 = extract<31:24>(v3454)
  t435 = extract<23:16>(v3454)
  t436 = extract<15:8>(v3454)
  t437 = extract<63:56>(v3467)
  t438 = extract<55:48>(v3467)
  t439 = extract<47:40>(v3467)
  t440 = extract<39:32>(v3467)
  t441 = extract<31:24>(v3467)
  t442 = extract<23:16>(v3467)
  t443 = extract<15:8>(v3467)
  t444 = extract<63:56>(v3480)
  t445 = extract<55:48>(v3480)
  t446 = extract<47:40>(v3480)
  t447 = extract<39:32>(v3480)
  t448 = extract<31:24>(v3480)
  t449 = extract<23:16>(v3480)
  t450 = extract<15:8>(v3480)
  t451 = extract<31:0>(v3543)
  t452 = -(v3512)
  t453 = (v3586 - 0x38)
  t454 = ((extract<31:0>(v3574) + v3550) + zext<?>(v3595))
  t455 = extract<63:56>(v3508)
  t456 = extract<55:48>(v3508)
  t457 = extract<47:40>(v3508)
  t458 = extract<39:32>(v3508)
  t459 = extract<31:24>(v3508)
  t460 = extract<23:16>(v3508)
  t461 = extract<15:8>(v3508)
  t462 = -(v3831)
  t463 = (v3848 - v3831)
  t464 = ((extract<31:0>(v3888) + v3864) + zext<?>(v3892))
  t465 = extract<63:56>(v3914)
  t466 = extract<55:48>(v3914)
  t467 = extract<47:40>(v3914)
  t468 = extract<39:32>(v3914)
  t469 = extract<31:24>(v3914)
  t470 = extract<23:16>(v3914)
  t471 = extract<15:8>(v3914)
  t472 = extract<31:0>(v3638)
  t473 = extract<31:0>((v3943 + v3943))
  t474 = extract<63:56>(v3978)
  t475 = extract<55:48>(v3978)
  t476 = extract<47:40>(v3978)
  t477 = extract<39:32>(v3978)
  t478 = extract<31:24>(v3978)
  t479 = extract<23:16>(v3978)
  t480 = extract<15:8>(v3978)
  t481 = -((-(extract<7:0>((v3943 + v3943))) & 0x1f))
  t482 = ((-(zext<?>(v4068)) << 0x5) | (-(extract<7:0>((v3943 + v3943))) & 0x1f))
  t483 = extract<63:56>(v5215)
  t484 = extract<55:48>(v5215)
  t485 = extract<47:40>(v5215)
  t486 = extract<39:32>(v5215)
  t487 = extract<31:24>(v5215)
  t488 = extract<23:16>(v5215)
  t489 = extract<15:8>(v5215)
  t490 = (v5939 - v5946)
  t491 = (((v5877 == 1) ? 0x1 : 0x0) & 0x1)
  t492 = zext<?>(v5960)
  t493 = (extract<31:0>(v5958) & v5961)
  t494 = extract<63:56>(v5965)
  t495 = extract<55:48>(v5965)
  t496 = extract<47:40>(v5965)
  t497 = extract<39:32>(v5965)
  t498 = extract<31:24>(v5964)
  t499 = extract<23:16>(v5964)
  t500 = extract<15:8>(v5964)
  t501 = (v6389 - v6396)
  t502 = (((v6327 == 1) ? 0x1 : 0x0) & 0x1)
  t503 = zext<?>(v6410)
  t504 = (extract<31:0>(v6408) & v6411)
  t505 = extract<63:56>(v6415)
  t506 = extract<55:48>(v6415)
  t507 = extract<47:40>(v6415)
  t508 = extract<39:32>(v6415)
  t509 = extract<31:24>(v6414)
  t510 = extract<23:16>(v6414)
  t511 = extract<15:8>(v6414)
  t512 = extract<63:56>(v6539)
  t513 = extract<55:48>(v6539)
  t514 = extract<47:40>(v6539)
  t515 = extract<39:32>(v6539)
  t516 = extract<31:24>(v6539)
  t517 = extract<23:16>(v6539)
  t518 = extract<15:8>(v6539)
  t519 = extract<63:56>(v6637)
  t520 = extract<55:48>(v6637)
  t521 = extract<47:40>(v6637)
  t522 = extract<39:32>(v6637)
  t523 = extract<31:24>(v6637)
  t524 = extract<23:16>(v6637)
  t525 = extract<15:8>(v6637)
  t526 = extract<63:56>(v6672)
  t527 = extract<55:48>(v6672)
  t528 = extract<47:40>(v6672)
  t529 = extract<39:32>(v6672)
  t530 = extract<31:24>(v6672)
  t531 = extract<23:16>(v6672)
  t532 = extract<15:8>(v6672)
  t533 = extract<63:56>(v7028)
  t534 = extract<55:48>(v7028)
  t535 = extract<47:40>(v7028)
  t536 = extract<39:32>(v7028)
  t537 = extract<31:24>(v7028)
  t538 = extract<23:16>(v7028)
  t539 = extract<15:8>(v7028)
  t540 = extract<63:56>(v6930)
  t541 = extract<55:48>(v6930)
  t542 = extract<47:40>(v6930)
  t543 = extract<39:32>(v6930)
  t544 = extract<31:24>(v6930)
  t545 = extract<23:16>(v6930)
  t546 = extract<15:8>(v6930)
  t547 = extract<63:56>(v6689)
  t548 = extract<55:48>(v6689)
  t549 = extract<47:40>(v6689)
  t550 = extract<39:32>(v6689)
  t551 = extract<31:24>(v6689)
  t552 = extract<23:16>(v6689)
  t553 = extract<15:8>(v6689)
  t554 = extract<63:56>(v7147)
  t555 = extract<55:48>(v7147)
  t556 = extract<47:40>(v7147)
  t557 = extract<39:32>(v7147)
  t558 = extract<31:24>(v7147)
  t559 = extract<23:16>(v7147)
  t560 = extract<15:8>(v7147)
  t561 = extract<63:56>(v7204)
  t562 = extract<55:48>(v7204)
  t563 = extract<47:40>(v7204)
  t564 = extract<39:32>(v7204)
  t565 = extract<31:24>(v7204)
  t566 = extract<23:16>(v7204)
  t567 = extract<15:8>(v7204)
  t568 = extract<63:56>(v7383)
  t569 = extract<55:48>(v7383)
  t570 = extract<47:40>(v7383)
  t571 = extract<39:32>(v7383)
  t572 = extract<31:24>(v7383)
  t573 = extract<23:16>(v7383)
  t574 = extract<15:8>(v7383)
  t575 = extract<63:56>(v7412)
  t576 = extract<55:48>(v7412)
  t577 = extract<47:40>(v7412)
  t578 = extract<39:32>(v7412)
  t579 = extract<31:24>(v7412)
  t580 = extract<23:16>(v7412)
  t581 = extract<15:8>(v7412)
  t582 = extract<63:56>(v7490)
  t583 = extract<55:48>(v7490)
  t584 = extract<47:40>(v7490)
  t585 = extract<39:32>(v7490)
  t586 = extract<31:24>(v7490)
  t587 = extract<23:16>(v7490)
  t588 = extract<15:8>(v7490)
  t589 = extract<63:56>(v7577)
  t590 = extract<55:48>(v7577)
  t591 = extract<47:40>(v7577)
  t592 = extract<39:32>(v7577)
  t593 = extract<31:24>(v7577)
  t594 = extract<23:16>(v7577)
  t595 = extract<15:8>(v7577)
  t596 = extract<63:56>(v7636)
  t597 = extract<55:48>(v7636)
  t598 = extract<47:40>(v7636)
  t599 = extract<39:32>(v7636)
  t600 = extract<31:24>(v7636)
  t601 = extract<23:16>(v7636)
  t602 = extract<15:8>(v7636)
  t603 = extract<63:56>(v7663)
  t604 = extract<55:48>(v7663)
  t605 = extract<47:40>(v7663)
  t606 = extract<39:32>(v7663)
  t607 = extract<31:24>(v7663)
  t608 = extract<23:16>(v7663)
  t609 = extract<15:8>(v7663)
  t610 = extract<63:56>(v7708)
  t611 = extract<55:48>(v7708)
  t612 = extract<47:40>(v7708)
  t613 = extract<39:32>(v7708)
  t614 = extract<31:24>(v7708)
  t615 = extract<23:16>(v7708)
  t616 = extract<15:8>(v7708)
  t617 = extract<7:0>(v7851)
  t618 = (0x2 * extract<7:0>(v7851))
  t619 = (0x3 * extract<7:0>(v7851))
  t620 = (0x4 * extract<7:0>(v7851))
  t621 = (0x5 * extract<7:0>(v7851))
  t622 = (0x6 * extract<7:0>(v7851))
  t623 = (0x7 * extract<7:0>(v7851))
  t624 = (0x8 * extract<7:0>(v7851))
  t625 = (0x9 * extract<7:0>(v7851))
  t626 = (0xa * extract<7:0>(v7851))
  t627 = (0xb * extract<7:0>(v7851))
  t628 = (0xc * extract<7:0>(v7851))
  t629 = (0xd * extract<7:0>(v7851))
  t630 = (0xe * extract<7:0>(v7851))
  t631 = (0xf * extract<7:0>(v7851))
  t632 = (0x10 * extract<7:0>(v7851))
  t633 = (0x11 * extract<7:0>(v7851))
  t634 = (0x12 * extract<7:0>(v7851))
  t635 = (0x13 * extract<7:0>(v7851))
  t636 = (0x14 * extract<7:0>(v7851))
  t637 = (0x15 * extract<7:0>(v7851))
  t638 = (0x16 * extract<7:0>(v7851))
  t639 = (0x17 * extract<7:0>(v7851))
  t640 = (0x18 * extract<7:0>(v7851))
  t641 = (0x19 * extract<7:0>(v7851))
  t642 = (0x1a * extract<7:0>(v7851))
  t643 = (0x1b * extract<7:0>(v7851))
  t644 = (0x1c * extract<7:0>(v7851))
  t645 = (0x1d * extract<7:0>(v7851))
  t646 = (0x1e * extract<7:0>(v7851))
  t647 = (0x1f * extract<7:0>(v7851))
  t648 = (0x20 * extract<7:0>(v7851))
  t649 = (0x21 * extract<7:0>(v7851))
  t650 = (0x22 * extract<7:0>(v7851))
  t651 = (0x23 * extract<7:0>(v7851))
  t652 = (0x24 * extract<7:0>(v7851))
  t653 = (0x25 * extract<7:0>(v7851))
  t654 = (0x26 * extract<7:0>(v7851))
  t655 = (0x27 * extract<7:0>(v7851))
  t656 = (0x28 * extract<7:0>(v7851))
  t657 = (0x29 * extract<7:0>(v7851))
  t658 = (0x2a * extract<7:0>(v7851))
  t659 = (0x2b * extract<7:0>(v7851))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141973325: mov rax, qword ptr [r12]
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

    // 0x14222ee21: imul rcx, rax
    rcx = v2995;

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

    // 0x14222f0b6: imul r8, r10
    r8 = v3764;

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

    // 0x14222f218: imul r11, r10
    r11 = v4195;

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

    // 0x14222f42c: imul rax, r12
    rax = v5085;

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

    // 0x14222f83d: imul r8, r10
    r8 = v6281;

    // 0x14222f841: add rdi, r8
    rdi = t167;

    // 0x14222f844: or r11, rcx
    r11 = t168;

    // 0x14222f847: sete bl
    rbx = t169;

    // 0x14222f84a: and bl, r15b
    rbx = t170;

    // 0x14222f857: mov r15, r13
    r15 = v6059;

    // 0x14222f85a: xor r15, r11
    r15 = t171;

    // 0x14222f85d: imul r15, r11
    r15 = t172;

    // 0x14222f861: mov rcx, r15
    rcx = v6349;

    // 0x14222f864: shr rcx, 0x3c
    rcx = t173;

    // 0x14222f868: mov r12, r15
    r12 = v6349;

    // 0x14222f86b: shr r12, 0x20
    r12 = t174;

    // 0x14222f86f: shr r12, cl
    r12 = t175;

    // 0x14222f872: xor r12, r15
    r12 = t176;

    // 0x14222f875: imul r12, r11
    r12 = t177;

    // 0x14222f879: xor r12, rdx
    r12 = t178;

    // 0x14222f88f: sete r10b
    r10 = t179;

    // 0x14222f893: movzx ecx, bl
    rcx = t180;

    // 0x14222f896: and r10d, ecx
    r10 = t181;

    // 0x14222f8a7: mov rbx, r13
    rbx = v6059;

    // 0x14222f8aa: xor rbx, r11
    rbx = t182;

    // 0x14222f8ad: imul rbx, r11
    rbx = t183;

    // 0x14222f8b1: mov rcx, rbx
    rcx = v6444;

    // 0x14222f8b4: shr rcx, 0x3c
    rcx = t184;

    // 0x14222f8b8: mov r13, rbx
    r13 = v6444;

    // 0x14222f8bb: shr r13, 0x20
    r13 = t185;

    // 0x14222f8bf: shr r13, cl
    r13 = t186;

    // 0x14222f8c2: xor r13, rbx
    r13 = t187;

    // 0x14222f8c5: imul r13, r11
    r13 = t188;

    // 0x14222f8c9: xor r13, rdx
    r13 = t189;

    // 0x14222f8cc: mov rcx, r13
    rcx = v6484;

    // 0x14222f8cf: sub rcx, rsi
    rcx = t190;

    // 0x14222f8d2: sub rcx, r9
    rcx = t191;

    // 0x14222f8d5: sub rcx, rax
    rcx = t192;

    // 0x14222f8d8: sub rcx, r8
    rcx = t193;

    // 0x14222f8e5: add rax, rcx
    rax = t194;

    // 0x14222f8e8: imul rax, r10
    rax = t195;

    // 0x14222f8ec: add rax, rdi
    rax = t196;

    // 0x14222f8fd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3332;

    // 0x14222f901: imul rdx, rsi
    rdx = t197;

    // 0x14222f90f: add r14, rdx
    r14 = t198;

    // 0x14222f912: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5402;

    // 0x14222f916: imul r14, rdi
    r14 = v6568;

    // 0x14222f91a: sub rdx, r14
    rdx = t199;

    // 0x14222f927: add rax, rdx
    rax = t200;

    // 0x14222f92a: mov r8, qword ptr [rbp - 0x78]
    r8 = v5573;

    // 0x14222f936: sub rdx, rax
    rdx = v6582;

    // 0x14222f943: add rcx, rdx
    rcx = t201;

    // 0x14222f946: mov rax, qword ptr [rbp - 8]
    rax = v5855;

    // 0x14222f94a: imul rcx, rax
    rcx = v6627;

    // 0x14222f952: sub rdx, rcx
    rdx = t202;

    // 0x14222f95f: add r10, rdx
    r10 = t203;

    // 0x14222f962: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5965;

    // 0x14222f966: imul r10, rcx
    r10 = t204;

    // 0x14222f96e: mov r10, rcx
    r10 = v6670;

    // 0x14222f971: or r10, rax
    r10 = t205;

    // 0x14222f97e: mov rax, qword ptr [rbp - 0x98]
    rax = v2961;

    // 0x14222f985: imul rbx, rax
    rbx = t206;

    // 0x14222f993: add rbx, rcx
    rbx = t207;

    // 0x14222f996: imul rbx, rsi
    rbx = t208;

    // 0x14222f99a: mov rsi, rcx
    rsi = v6704;

    // 0x14222f99d: sub rsi, rbx
    rsi = t209;

    // 0x14222f9a0: add rbx, rax
    rbx = t210;

    // 0x14222f9a3: mov rax, r8
    rax = v6600;

    // 0x14222f9a6: or rax, rdi
    rax = v6576;

    // 0x14222f9a9: imul rsi, rax
    rsi = v6720;

    // 0x14222f9ad: mov r8, qword ptr [rbp - 0x90]
    r8 = v3495;

    // 0x14222f9b4: sub r8, rbx
    r8 = t211;

    // 0x14222f9b7: sub r8, rsi
    r8 = t212;

    // 0x14222f9ba: add r8, rcx
    r8 = t213;

    // 0x14222f9c7: mov r12, qword ptr [rbp - 0x20]
    r12 = v2794;

    // 0x14222f9ce: mov r11, qword ptr [rbp - 0x50]
    r11 = v2792;

    // 0x14222f9d2: mov rdi, r11
    rdi = v6786;

    // 0x14222f9d5: sub rdi, rbx
    rdi = t214;

    // 0x14222f9d8: add rdi, rcx
    rdi = t215;

    // 0x14222f9db: imul r8, r10
    r8 = t216;

    // 0x14222f9df: sub rdi, rsi
    rdi = t217;

    // 0x14222f9e2: sub rdi, r8
    rdi = t218;

    // 0x14222f9e5: mov r15, r8
    r15 = v6806;

    // 0x14222f9f2: add rcx, rdi
    rcx = t219;

    // 0x14222fa03: mov r9, qword ptr [rbp - 0x80]
    r9 = v6297;

    // 0x14222fa07: imul rcx, r9
    rcx = v6830;

    // 0x14222fa0b: sub rdi, rbx
    rdi = t220;

    // 0x14222fa0e: sub rdi, rsi
    rdi = t221;

    // 0x14222fa11: sub rdi, r8
    rdi = t222;

    // 0x14222fa14: sub rdi, rcx
    rdi = t223;

    // 0x14222fa21: add r8, rdi
    r8 = t224;

    // 0x14222fa24: add rbx, rsi
    rbx = t225;

    // 0x14222fa27: add rbx, r15
    rbx = t226;

    // 0x14222fa2a: add rbx, rcx
    rbx = t227;

    // 0x14222fa37: add rsi, rbx
    rsi = t228;

    // 0x14222fa3a: imul r8, qword ptr [rbp - 0x10]
    r8 = t229;

    // 0x14222fa3f: add rsi, r8
    rsi = t230;

    // 0x14222fa4c: mov rcx, r12
    rcx = v6777;

    // 0x14222fa80: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3936;

    // 0x14222fa91: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x14222fa98: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6539;

    // 0x14222fab1: mov rsi, r8
    rsi = v7004;

    // 0x14222fab4: add rsi, rcx
    rsi = v7054;

    // 0x14222fab7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3332;

    // 0x14222fac6: sub rcx, rsi
    rcx = v7054;

    // 0x14222fac9: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3427;

    // 0x14222facd: add rsi, rcx
    rsi = v7085;

    // 0x14222fad8: sub rcx, rsi
    rcx = v7085;

    // 0x14222fadb: mov rax, qword ptr [rbp - 0x28]
    rax = v4824;

    // 0x14222fadf: add rax, rcx
    rax = v7126;

    // 0x14222fae6: imul rax, r10
    rax = t231;

    // 0x14222faee: sub rcx, rax
    rcx = t232;

    // 0x14222fafb: mov rax, qword ptr [rbp - 0x70]
    rax = v5054;

    // 0x14222fb03: lea r12, [rcx + rax]
    r12 = t233;

    // 0x14222fb07: add r8, rcx
    r8 = t234;

    // 0x14222fb0a: mov rax, qword ptr [rbp - 0xd0]
    rax = v3480;

    // 0x14222fb11: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3796;

    // 0x14222fb18: sub rsi, rax
    rsi = t235;

    // 0x14222fb1b: imul rsi, r10
    rsi = t236;

    // 0x14222fb1f: add rsi, rax
    rsi = t237;

    // 0x14222fb44: mov rdi, r11
    rdi = v6786;

    // 0x14222fb47: sub rdi, rsi
    rdi = t238;

    // 0x14222fb4a: add rcx, rdi
    rcx = t239;

    // 0x14222fb4d: imul rcx, r9
    rcx = v7249;

    // 0x14222fb51: sub rax, rsi
    rax = t240;

    // 0x14222fb54: sub rax, rcx
    rax = t241;

    // 0x14222fb61: add rsi, rax
    rsi = t242;

    // 0x14222fb64: mov rax, rsi
    rax = v7279;

    // 0x14222fb71: add rdi, qword ptr [rbp - 0x88]
    rdi = t243;

    // 0x14222fb78: imul rdi, rbx
    rdi = t244;

    // 0x14222fb86: sub r11, rdi
    r11 = t245;

    // 0x14222fb89: imul r11, qword ptr [rbp - 0x48]
    r11 = v7305;

    // 0x14222fb8e: sub r13, rdi
    r13 = t246;

    // 0x14222fb91: sub r13, r11
    r13 = t247;

    // 0x14222fb9e: add rbx, r13
    rbx = t248;

    // 0x14222fba1: sub rdx, qword ptr [rbp - 0x40]
    rdx = t249;

    // 0x14222fbaf: add r13, rdx
    r13 = t250;

    // 0x14222fbb2: imul r13, r9
    r13 = v7353;

    // 0x14222fbb6: sub rdx, r13
    rdx = t251;

    // 0x14222fbc3: add r15, rdx
    r15 = t252;

    // 0x14222fbc6: imul r12, r9
    r12 = v7178;

    // 0x14222fbce: sub r8, r12
    r8 = t253;

    // 0x14222fbd1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6415;

    // 0x14222fbd5: imul r8, rsi
    r8 = t254;

    // 0x14222fbd9: imul rax, rsi
    rax = t255;

    // 0x14222fbe1: imul rbx, rsi
    rbx = t256;

    // 0x14222fbe5: imul r15, rsi
    r15 = t257;

    // 0x14222fbe9: or rsi, r9
    rsi = t258;

    // 0x14222fbec: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3388;

    // 0x14222fbf3: mov rax, qword ptr [rbp - 0xd8]
    rax = v3441;

    // 0x14222fbfa: sub rax, r10
    rax = t259;

    // 0x14222fbfd: mov r9, qword ptr [rbp - 8]
    r9 = v6689;

    // 0x14222fc01: imul rax, r9
    rax = t260;

    // 0x14222fc05: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3401;

    // 0x14222fc0c: sub rdx, r10
    rdx = t261;

    // 0x14222fc0f: add r10, rax
    r10 = t262;

    // 0x14222fc12: sub rdx, rax
    rdx = t263;

    // 0x14222fc15: imul rdx, rsi
    rdx = t264;

    // 0x14222fc19: add rdx, r10
    rdx = t265;

    // 0x14222fc1c: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x14222fc28: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3414;

    // 0x14222fc2f: mov rax, qword ptr [rbp - 0x90]
    rax = v6942;

    // 0x14222fc36: sub rax, rdx
    rax = t266;

    // 0x14222fc43: add r10, rax
    r10 = t267;

    // 0x14222fc46: imul r10, r9
    r10 = t268;

    // 0x14222fc4a: mov rax, qword ptr [rbp - 0x98]
    rax = v6962;

    // 0x14222fc51: sub rax, rdx
    rax = t269;

    // 0x14222fc54: add rdx, r10
    rdx = t270;

    // 0x14222fc57: sub rax, r10
    rax = t271;

    // 0x14222fc64: add r10, rax
    r10 = t272;

    // 0x14222fc67: imul r10, rsi
    r10 = t273;

    // 0x14222fc6b: add r10, rdx
    r10 = t274;

    // 0x14222fc85: add rdx, qword ptr [rbp - 0xa0]
    rdx = v7070;

    // 0x14222fc8c: add rdx, qword ptr [rbp - 0x38]
    rdx = v7103;

    // 0x14222fc90: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7147;

    // 0x14222fc94: add rsi, rdx
    rsi = v7618;

    // 0x14222fc97: add rsi, qword ptr [rbp - 0x50]
    rsi = t275;

    // 0x14222fc9b: add rsi, r8
    rsi = t276;

    // 0x14222fca6: add rcx, qword ptr [rbp - 0xa8]
    rcx = t277;

    // 0x14222fcad: add rcx, qword ptr [rbp - 0x30]
    rcx = t278;

    // 0x14222fcb9: add rdi, qword ptr [rbp - 0xb8]
    rdi = t279;

    // 0x14222fcc0: add rdi, r11
    rdi = t280;

    // 0x14222fccd: add rcx, rdi
    rcx = t281;

    // 0x14222fcd0: add rcx, rbx
    rcx = t282;

    // 0x14222fcdb: add r14, qword ptr [rbp - 0xf8]
    r14 = t283;

    // 0x14222fce2: add r14, qword ptr [rbp - 0x60]
    r14 = v7727;

    // 0x14222fce6: add r14, qword ptr [rbp - 0x58]
    r14 = t284;

    // 0x14222fcea: add r14, qword ptr [rbp - 0x40]
    r14 = t285;

    // 0x14222fcee: add r14, r13
    r14 = t286;

    // 0x14222fcf1: add r14, r15
    r14 = t287;

    // 0x14222fcfe: add rax, r14
    rax = t288;

    // 0x14222fd01: add rax, qword ptr [rbp - 0x18]
    rax = t289;

    // 0x14222fd0c: pop rbp
    rbp = v2057;

    // 0x1403dbd26: mov rsp, r12
    rsp = v7498;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6930;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7490;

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
    r9 = v7577;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7636;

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
    rdx = v7663;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dbd36: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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

    // 0x140492c7f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141973336: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141973347: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14222ed54: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14222ed88: cmp r11, rax
    *(bytes<0>*)<sym> = 0x995adab5f45248fe;

    // 0x14222ed9c: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14222edc7: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x249c7209874c26ba;

    // 0x14222edd1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2890;

    // 0x14222ee05: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x4f136936ed36098;

    // 0x14222ee0d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t374;
    *(uint8_t*)0x7fff001fed9e = t375;
    *(uint8_t*)0x7fff001fed9d = t376;
    *(uint8_t*)0x7fff001fed9c = t377;
    *(uint8_t*)0x7fff001fed9b = t378;
    *(uint8_t*)0x7fff001fed9a = t379;
    *(uint8_t*)0x7fff001fed99 = t380;
    *(uint64_t*)0x7fff001fed98 = v2961;

    // 0x14222ee17: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2974;

    // 0x14222eed7: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t381;
    *(uint8_t*)0x7fff001fedee = t382;
    *(uint8_t*)0x7fff001feded = t383;
    *(uint8_t*)0x7fff001fedec = t384;
    *(uint8_t*)0x7fff001fedeb = t385;
    *(uint8_t*)0x7fff001fedea = t386;
    *(uint8_t*)0x7fff001fede9 = t387;
    *(uint64_t*)0x7fff001fede8 = v3134;

    // 0x14222ef2d: cmp r9, rcx
    *(bytes<0>*)<sym> = t388;

    // 0x14222ef39: and edi, esi
    *(bytes<0>*)<sym> = t389;

    // 0x14222ef3b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t390;
    *(uint8_t*)0x7fff001fee06 = t391;
    *(uint8_t*)0x7fff001fee05 = t392;
    *(uint8_t*)0x7fff001fee04 = t393;
    *(uint8_t*)0x7fff001fee03 = t394;
    *(uint8_t*)0x7fff001fee02 = t395;
    *(uint8_t*)0x7fff001fee01 = t396;
    *(uint64_t*)0x7fff001fee00 = v3332;

    // 0x14222ef55: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t397;
    *(uint8_t*)0x7fff001fed3e = t398;
    *(uint8_t*)0x7fff001fed3d = t399;
    *(uint8_t*)0x7fff001fed3c = t400;
    *(uint8_t*)0x7fff001fed3b = t401;
    *(uint8_t*)0x7fff001fed3a = t402;
    *(uint8_t*)0x7fff001fed39 = t403;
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
    *(uint8_t*)0x7fff001fed57 = t404;
    *(uint8_t*)0x7fff001fed56 = t405;
    *(uint8_t*)0x7fff001fed55 = t406;
    *(uint8_t*)0x7fff001fed54 = t407;
    *(uint8_t*)0x7fff001fed53 = t408;
    *(uint8_t*)0x7fff001fed52 = t409;
    *(uint8_t*)0x7fff001fed51 = t410;
    *(uint64_t*)0x7fff001fed50 = v3388;

    // 0x14222ef78: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t411;
    *(uint8_t*)0x7fff001fed4e = t412;
    *(uint8_t*)0x7fff001fed4d = t413;
    *(uint8_t*)0x7fff001fed4c = t414;
    *(uint8_t*)0x7fff001fed4b = t415;
    *(uint8_t*)0x7fff001fed4a = t416;
    *(uint8_t*)0x7fff001fed49 = t417;
    *(uint64_t*)0x7fff001fed48 = v3401;

    // 0x14222ef87: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t418;
    *(uint8_t*)0x7fff001fed46 = t419;
    *(uint8_t*)0x7fff001fed45 = t420;
    *(uint8_t*)0x7fff001fed44 = t421;
    *(uint8_t*)0x7fff001fed43 = t422;
    *(uint8_t*)0x7fff001fed42 = t423;
    *(uint8_t*)0x7fff001fed41 = t424;
    *(uint64_t*)0x7fff001fed40 = v3414;

    // 0x14222ef96: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3427;

    // 0x14222ef9a: mov ecx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t425;

    // 0x14222efa2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t426;
    *(uint8_t*)0x7fff001fed5e = t427;
    *(uint8_t*)0x7fff001fed5d = t428;
    *(uint8_t*)0x7fff001fed5c = t429;
    *(uint8_t*)0x7fff001fed5b = t336;
    *(uint8_t*)0x7fff001fed5a = t337;
    *(uint8_t*)0x7fff001fed59 = t338;
    *(uint64_t*)0x7fff001fed58 = v3441;

    // 0x14222efb1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t430;
    *(uint8_t*)0x7fff001fedf6 = t431;
    *(uint8_t*)0x7fff001fedf5 = t432;
    *(uint8_t*)0x7fff001fedf4 = t433;
    *(uint8_t*)0x7fff001fedf3 = t434;
    *(uint8_t*)0x7fff001fedf2 = t435;
    *(uint8_t*)0x7fff001fedf1 = t436;
    *(uint64_t*)0x7fff001fedf0 = v3454;

    // 0x14222efbd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t437;
    *(uint8_t*)0x7fff001fedb6 = t438;
    *(uint8_t*)0x7fff001fedb5 = t439;
    *(uint8_t*)0x7fff001fedb4 = t440;
    *(uint8_t*)0x7fff001fedb3 = t441;
    *(uint8_t*)0x7fff001fedb2 = t442;
    *(uint8_t*)0x7fff001fedb1 = t443;
    *(uint64_t*)0x7fff001fedb0 = v3467;

    // 0x14222efc9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t444;
    *(uint8_t*)0x7fff001fed66 = t445;
    *(uint8_t*)0x7fff001fed65 = t446;
    *(uint8_t*)0x7fff001fed64 = t447;
    *(uint8_t*)0x7fff001fed63 = t448;
    *(uint8_t*)0x7fff001fed62 = t449;
    *(uint8_t*)0x7fff001fed61 = t450;
    *(uint64_t*)0x7fff001fed60 = v3480;

    // 0x14222effe: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3495;

    // 0x14222f010: add r8d, edx
    *(bytes<0>*)<sym> = t451;

    // 0x14222f016: cmp rsi, rdi
    *(bytes<0>*)<sym> = t452;

    // 0x14222f028: cmp rsi, 0x38
    *(bytes<0>*)<sym> = t453;

    // 0x14222f02c: adc r9d, r8d
    *(bytes<0>*)<sym> = t454;

    // 0x14222f052: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14222f073: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v2824;

    // 0x14222f0cb: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3796;

    // 0x14222f0d8: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t455;
    *(uint8_t*)0x7fff001fedae = t456;
    *(uint8_t*)0x7fff001fedad = t457;
    *(uint8_t*)0x7fff001fedac = t458;
    *(uint8_t*)0x7fff001fedab = t459;
    *(uint8_t*)0x7fff001fedaa = t460;
    *(uint8_t*)0x7fff001feda9 = t461;
    *(uint64_t*)0x7fff001feda8 = v3508;

    // 0x14222f0f8: add ecx, edx
    *(bytes<0>*)<sym> = t451;

    // 0x14222f0fc: cmp rax, rdi
    *(bytes<0>*)<sym> = t462;

    // 0x14222f102: cmp r8, rdi
    *(bytes<0>*)<sym> = t463;

    // 0x14222f105: adc edx, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x14222f111: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t465;
    *(uint8_t*)0x7fff001fee0e = t466;
    *(uint8_t*)0x7fff001fee0d = t467;
    *(uint8_t*)0x7fff001fee0c = t468;
    *(uint8_t*)0x7fff001fee0b = t469;
    *(uint8_t*)0x7fff001fee0a = t470;
    *(uint8_t*)0x7fff001fee09 = t471;
    *(uint64_t*)0x7fff001fee08 = v3914;

    // 0x14222f123: mov ecx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x14222f128: lea eax, [rsi + r8]
    *(bytes<0>*)<sym> = t472;

    // 0x14222f12e: lea edi, [rcx + rcx]
    *(bytes<0>*)<sym> = t473;

    // 0x14222f145: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t474;
    *(uint8_t*)0x7fff001fedc6 = t475;
    *(uint8_t*)0x7fff001fedc5 = t476;
    *(uint8_t*)0x7fff001fedc4 = t477;
    *(uint8_t*)0x7fff001fedc3 = t478;
    *(uint8_t*)0x7fff001fedc2 = t479;
    *(uint8_t*)0x7fff001fedc1 = t480;
    *(uint64_t*)0x7fff001fedc0 = v3978;

    // 0x14222f149: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3936;

    // 0x14222f167: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222f16e: cmp dl, al
    *(bytes<0>*)<sym> = t481;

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
    *(uint8_t*)0x7fff001fed70 = t482;
    *(uint8_t*)0x7fff001fed70 = t482;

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
    *(uint8_t*)0x7fff001ff00f = 0x1c;
    *(uint8_t*)0x7fff001ff00e = 0x18;
    *(uint8_t*)0x7fff001ff00d = 0xdc;
    *(uint8_t*)0x7fff001ff00c = 0x85;
    *(uint8_t*)0x7fff001ff00b = 0x17;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x9c;
    *(uint64_t*)0x7fff001ff008 = v5139;

    // 0x14222f49e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t483;
    *(uint8_t*)0x7fff001fedae = t484;
    *(uint8_t*)0x7fff001fedad = t485;
    *(uint8_t*)0x7fff001fedac = t486;
    *(uint8_t*)0x7fff001fedab = t487;
    *(uint8_t*)0x7fff001fedaa = t488;
    *(uint8_t*)0x7fff001feda9 = t489;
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
    *(bytes<0>*)<sym> = t490;

    // 0x14222f719: movzx ecx, dl
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x14222f71c: and r10d, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x14222f71f: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t494;
    *(uint8_t*)0x7fff001fedce = t495;
    *(uint8_t*)0x7fff001fedcd = t496;
    *(uint8_t*)0x7fff001fedcc = t497;
    *(uint8_t*)0x7fff001fedcb = t498;
    *(uint8_t*)0x7fff001fedca = t499;
    *(uint8_t*)0x7fff001fedc9 = t500;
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
    *(bytes<0>*)<sym> = t501;

    // 0x14222f893: movzx ecx, bl
    *(bytes<0>*)<sym> = t502;
    *(bytes<0>*)<sym> = t503;

    // 0x14222f896: and r10d, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x14222f899: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t505;
    *(uint8_t*)0x7fff001fee26 = t506;
    *(uint8_t*)0x7fff001fee25 = t507;
    *(uint8_t*)0x7fff001fee24 = t508;
    *(uint8_t*)0x7fff001fee23 = t509;
    *(uint8_t*)0x7fff001fee22 = t510;
    *(uint8_t*)0x7fff001fee21 = t511;
    *(uint64_t*)0x7fff001fee20 = v6415;

    // 0x14222f8ef: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t512;
    *(uint8_t*)0x7fff001fee1e = t513;
    *(uint8_t*)0x7fff001fee1d = t514;
    *(uint8_t*)0x7fff001fee1c = t515;
    *(uint8_t*)0x7fff001fee1b = t516;
    *(uint8_t*)0x7fff001fee1a = t517;
    *(uint8_t*)0x7fff001fee19 = t518;
    *(uint64_t*)0x7fff001fee18 = v6539;

    // 0x14222f932: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6602;

    // 0x14222f94e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t519;
    *(uint8_t*)0x7fff001fedde = t520;
    *(uint8_t*)0x7fff001feddd = t521;
    *(uint8_t*)0x7fff001feddc = t522;
    *(uint8_t*)0x7fff001feddb = t523;
    *(uint8_t*)0x7fff001fedda = t524;
    *(uint8_t*)0x7fff001fedd9 = t525;
    *(uint64_t*)0x7fff001fedd8 = v6637;

    // 0x14222f96a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t526;
    *(uint8_t*)0x7fff001fedf6 = t527;
    *(uint8_t*)0x7fff001fedf5 = t528;
    *(uint8_t*)0x7fff001fedf4 = t529;
    *(uint8_t*)0x7fff001fedf3 = t530;
    *(uint8_t*)0x7fff001fedf2 = t531;
    *(uint8_t*)0x7fff001fedf1 = t532;
    *(uint64_t*)0x7fff001fedf0 = v6672;

    // 0x14222fa52: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x37;
    *(uint8_t*)0x7fff001feda6 = 0xb9;
    *(uint8_t*)0x7fff001feda5 = 0xf5;
    *(uint8_t*)0x7fff001feda4 = 0xe;
    *(uint8_t*)0x7fff001feda3 = 0x9c;
    *(uint8_t*)0x7fff001feda2 = 0xb7;
    *(uint8_t*)0x7fff001feda1 = 0x12;
    *(uint64_t*)0x7fff001feda0 = v6942;

    // 0x14222fa66: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x8a;
    *(uint8_t*)0x7fff001fed9e = 0x6f;
    *(uint8_t*)0x7fff001fed9d = 0x3a;
    *(uint8_t*)0x7fff001fed9c = 0x7d;
    *(uint8_t*)0x7fff001fed9b = 0xd2;
    *(uint8_t*)0x7fff001fed9a = 0xd;
    *(uint8_t*)0x7fff001fed99 = 0x33;
    *(uint64_t*)0x7fff001fed98 = v6962;

    // 0x14222fa8d: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7008;

    // 0x14222fa9c: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t533;
    *(uint8_t*)0x7fff001fee46 = t534;
    *(uint8_t*)0x7fff001fee45 = t535;
    *(uint8_t*)0x7fff001fee44 = t536;
    *(uint8_t*)0x7fff001fee43 = t537;
    *(uint8_t*)0x7fff001fee42 = t538;
    *(uint8_t*)0x7fff001fee41 = t539;
    *(uint64_t*)0x7fff001fee40 = v7028;

    // 0x14222fa9f: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t540;
    *(uint8_t*)0x7fff001fee4e = t541;
    *(uint8_t*)0x7fff001fee4d = t542;
    *(uint8_t*)0x7fff001fee4c = t543;
    *(uint8_t*)0x7fff001fee4b = t544;
    *(uint8_t*)0x7fff001fee4a = t545;
    *(uint8_t*)0x7fff001fee49 = t546;
    *(uint64_t*)0x7fff001fee48 = v6930;

    // 0x14222fabf: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7070;

    // 0x14222fad4: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7103;

    // 0x14222fae2: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t547;
    *(uint8_t*)0x7fff001fee2e = t548;
    *(uint8_t*)0x7fff001fee2d = t549;
    *(uint8_t*)0x7fff001fee2c = t550;
    *(uint8_t*)0x7fff001fee2b = t551;
    *(uint8_t*)0x7fff001fee2a = t552;
    *(uint8_t*)0x7fff001fee29 = t553;
    *(uint64_t*)0x7fff001fee28 = v6689;

    // 0x14222faea: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t554;
    *(uint8_t*)0x7fff001fee0e = t555;
    *(uint8_t*)0x7fff001fee0d = t556;
    *(uint8_t*)0x7fff001fee0c = t557;
    *(uint8_t*)0x7fff001fee0b = t558;
    *(uint8_t*)0x7fff001fee0a = t559;
    *(uint8_t*)0x7fff001fee09 = t560;
    *(uint64_t*)0x7fff001fee08 = v7147;

    // 0x14222fb22: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t561;
    *(uint8_t*)0x7fff001fed8e = t562;
    *(uint8_t*)0x7fff001fed8d = t563;
    *(uint8_t*)0x7fff001fed8c = t564;
    *(uint8_t*)0x7fff001fed8b = t565;
    *(uint8_t*)0x7fff001fed8a = t566;
    *(uint8_t*)0x7fff001fed89 = t567;
    *(uint64_t*)0x7fff001fed88 = v7204;

    // 0x14222fbca: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t568;
    *(uint8_t*)0x7fff001fede6 = t569;
    *(uint8_t*)0x7fff001fede5 = t570;
    *(uint8_t*)0x7fff001fede4 = t571;
    *(uint8_t*)0x7fff001fede3 = t572;
    *(uint8_t*)0x7fff001fede2 = t573;
    *(uint8_t*)0x7fff001fede1 = t574;
    *(uint64_t*)0x7fff001fede0 = v7383;

    // 0x14222fbdd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t575;
    *(uint8_t*)0x7fff001fee06 = t576;
    *(uint8_t*)0x7fff001fee05 = t577;
    *(uint8_t*)0x7fff001fee04 = t578;
    *(uint8_t*)0x7fff001fee03 = t579;
    *(uint8_t*)0x7fff001fee02 = t580;
    *(uint8_t*)0x7fff001fee01 = t581;
    *(uint64_t*)0x7fff001fee00 = v7412;

    // 0x14222fc23: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t582;
    *(uint8_t*)0x7fff001fee76 = t583;
    *(uint8_t*)0x7fff001fee75 = t584;
    *(uint8_t*)0x7fff001fee74 = t585;
    *(uint8_t*)0x7fff001fee73 = t586;
    *(uint8_t*)0x7fff001fee72 = t587;
    *(uint8_t*)0x7fff001fee71 = t588;
    *(uint64_t*)0x7fff001fee70 = v7490;

    // 0x14222fc6e: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t589;
    *(uint8_t*)0x7fff001fef2e = t590;
    *(uint8_t*)0x7fff001fef2d = t591;
    *(uint8_t*)0x7fff001fef2c = t592;
    *(uint8_t*)0x7fff001fef2b = t593;
    *(uint8_t*)0x7fff001fef2a = t594;
    *(uint8_t*)0x7fff001fef29 = t595;
    *(uint64_t*)0x7fff001fef28 = v7577;

    // 0x14222fc9e: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t596;
    *(uint8_t*)0x7fff001fef36 = t597;
    *(uint8_t*)0x7fff001fef35 = t598;
    *(uint8_t*)0x7fff001fef34 = t599;
    *(uint8_t*)0x7fff001fef33 = t600;
    *(uint8_t*)0x7fff001fef32 = t601;
    *(uint8_t*)0x7fff001fef31 = t602;
    *(uint64_t*)0x7fff001fef30 = v7636;

    // 0x14222fcb1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t603;
    *(uint8_t*)0x7fff001fefb6 = t604;
    *(uint8_t*)0x7fff001fefb5 = t605;
    *(uint8_t*)0x7fff001fefb4 = t606;
    *(uint8_t*)0x7fff001fefb3 = t607;
    *(uint8_t*)0x7fff001fefb2 = t608;
    *(uint8_t*)0x7fff001fefb1 = t609;
    *(uint64_t*)0x7fff001fefb0 = v7663;

    // 0x14222fcd3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t610;
    *(uint8_t*)0x7fff001fefde = t611;
    *(uint8_t*)0x7fff001fefdd = t612;
    *(uint8_t*)0x7fff001fefdc = t613;
    *(uint8_t*)0x7fff001fefdb = t614;
    *(uint8_t*)0x7fff001fefda = t615;
    *(uint8_t*)0x7fff001fefd9 = t616;
    *(uint64_t*)0x7fff001fefd8 = v7708;

    // 0x1403dbd29: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xbd;
    *(uint64_t*)0x7fff001fee38 = 0x1403dbd2e;

    // 0x1403dbd36: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x1403dbd3a;

    // 0x1c18dc8517cf9ceb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t617;
    *(uint8_t*)0x1c18dc8517cf9ceb = t617;

    // 0x1c18dc8517cf9ced: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t618;
    *(uint8_t*)0x1c18dc8517cf9ceb = t618;

    // 0x1c18dc8517cf9cef: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t619;
    *(uint8_t*)0x1c18dc8517cf9ceb = t619;

    // 0x1c18dc8517cf9cf1: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t620;
    *(uint8_t*)0x1c18dc8517cf9ceb = t620;

    // 0x1c18dc8517cf9cf3: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t621;
    *(uint8_t*)0x1c18dc8517cf9ceb = t621;

    // 0x1c18dc8517cf9cf5: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t622;
    *(uint8_t*)0x1c18dc8517cf9ceb = t622;

    // 0x1c18dc8517cf9cf7: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t623;
    *(uint8_t*)0x1c18dc8517cf9ceb = t623;

    // 0x1c18dc8517cf9cf9: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t624;
    *(uint8_t*)0x1c18dc8517cf9ceb = t624;

    // 0x1c18dc8517cf9cfb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t625;
    *(uint8_t*)0x1c18dc8517cf9ceb = t625;

    // 0x1c18dc8517cf9cfd: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t626;
    *(uint8_t*)0x1c18dc8517cf9ceb = t626;

    // 0x1c18dc8517cf9cff: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t627;
    *(uint8_t*)0x1c18dc8517cf9ceb = t627;

    // 0x1c18dc8517cf9d01: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t628;
    *(uint8_t*)0x1c18dc8517cf9ceb = t628;

    // 0x1c18dc8517cf9d03: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t629;
    *(uint8_t*)0x1c18dc8517cf9ceb = t629;

    // 0x1c18dc8517cf9d05: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t630;
    *(uint8_t*)0x1c18dc8517cf9ceb = t630;

    // 0x1c18dc8517cf9d07: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t631;
    *(uint8_t*)0x1c18dc8517cf9ceb = t631;

    // 0x1c18dc8517cf9d09: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t632;
    *(uint8_t*)0x1c18dc8517cf9ceb = t632;

    // 0x1c18dc8517cf9d0b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t633;
    *(uint8_t*)0x1c18dc8517cf9ceb = t633;

    // 0x1c18dc8517cf9d0d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t634;
    *(uint8_t*)0x1c18dc8517cf9ceb = t634;

    // 0x1c18dc8517cf9d0f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t635;
    *(uint8_t*)0x1c18dc8517cf9ceb = t635;

    // 0x1c18dc8517cf9d11: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t636;
    *(uint8_t*)0x1c18dc8517cf9ceb = t636;

    // 0x1c18dc8517cf9d13: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t637;
    *(uint8_t*)0x1c18dc8517cf9ceb = t637;

    // 0x1c18dc8517cf9d15: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t638;
    *(uint8_t*)0x1c18dc8517cf9ceb = t638;

    // 0x1c18dc8517cf9d17: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t639;
    *(uint8_t*)0x1c18dc8517cf9ceb = t639;

    // 0x1c18dc8517cf9d19: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t640;
    *(uint8_t*)0x1c18dc8517cf9ceb = t640;

    // 0x1c18dc8517cf9d1b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t641;
    *(uint8_t*)0x1c18dc8517cf9ceb = t641;

    // 0x1c18dc8517cf9d1d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t642;
    *(uint8_t*)0x1c18dc8517cf9ceb = t642;

    // 0x1c18dc8517cf9d1f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t643;
    *(uint8_t*)0x1c18dc8517cf9ceb = t643;

    // 0x1c18dc8517cf9d21: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t644;
    *(uint8_t*)0x1c18dc8517cf9ceb = t644;

    // 0x1c18dc8517cf9d23: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t645;
    *(uint8_t*)0x1c18dc8517cf9ceb = t645;

    // 0x1c18dc8517cf9d25: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t646;
    *(uint8_t*)0x1c18dc8517cf9ceb = t646;

    // 0x1c18dc8517cf9d27: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t647;
    *(uint8_t*)0x1c18dc8517cf9ceb = t647;

    // 0x1c18dc8517cf9d29: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t648;
    *(uint8_t*)0x1c18dc8517cf9ceb = t648;

    // 0x1c18dc8517cf9d2b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t649;
    *(uint8_t*)0x1c18dc8517cf9ceb = t649;

    // 0x1c18dc8517cf9d2d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t650;
    *(uint8_t*)0x1c18dc8517cf9ceb = t650;

    // 0x1c18dc8517cf9d2f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t651;
    *(uint8_t*)0x1c18dc8517cf9ceb = t651;

    // 0x1c18dc8517cf9d31: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t652;
    *(uint8_t*)0x1c18dc8517cf9ceb = t652;

    // 0x1c18dc8517cf9d33: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t653;
    *(uint8_t*)0x1c18dc8517cf9ceb = t653;

    // 0x1c18dc8517cf9d35: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t654;
    *(uint8_t*)0x1c18dc8517cf9ceb = t654;

    // 0x1c18dc8517cf9d37: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t655;
    *(uint8_t*)0x1c18dc8517cf9ceb = t655;

    // 0x1c18dc8517cf9d39: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t656;
    *(uint8_t*)0x1c18dc8517cf9ceb = t656;

    // 0x1c18dc8517cf9d3b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t657;
    *(uint8_t*)0x1c18dc8517cf9ceb = t657;

    // 0x1c18dc8517cf9d3d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t658;
    *(uint8_t*)0x1c18dc8517cf9ceb = t658;

    // 0x1c18dc8517cf9d3f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t659;
    *(uint8_t*)0x1c18dc8517cf9ceb = t659;
```
