# Devirtualized pseudocode — chain driver_14041ae97

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041ae97` |
| seed | `0x42d36d1d4e050047` |
| insns_emulated | `3679` |
| expected_insns | `1012` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2101b73c49d67d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 950 |
| raw mem_writes | 6455 |
| stmts after lifting | 2279 |
| constant-only writes before fold | 1312 |
| constant-only writes after fold  | 1312 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 704 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x2101b73c49d537c
   rcx = 0x150
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2101b73c49d67d8
```

## CSE common sub-expressions

```
    t1 = (v2833 - v2818)
    t2 = (v2843 - v2824)
    t3 = (v2853 + v2845)
    t4 = (v2824 + v2818)
    t5 = (v2959 + v2955)
    t6 = (v2995 - v2988)
    t7 = (v3005 + v2997)
    t8 = (v2988 + v2818)
    t9 = (v3019 + v3015)
   t10 = (v3055 - v3048)
   t11 = (v3065 + v3057)
   t12 = (v3048 + v2818)
   t13 = (v3079 + v3075)
   t14 = (v2835 - v3119)
   t15 = (v3153 + v3145)
   t16 = (v3191 - v3165)
   t17 = (v3207 + v3199)
   t18 = (v3155 - v3165)
   t19 = (v3119 + v2818)
   t20 = (v3225 + v3165)
   t21 = (v3217 - v3241)
   t22 = (v3233 + v3241)
   t23 = (v3253 + v3272)
   t24 = (v5457 ^ v5455)
   t25 = (v5461 * v5455)
   t26 = (v5472 >> 0x3c)
   t27 = (v5481 >> 0x20)
   t28 = (v5483 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
   t29 = (v5499 ^ v5497)
   t30 = (v5503 * v5497)
   t31 = (v5514 >> 0x3c)
   t32 = (v5523 >> 0x20)
   t33 = (v5525 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
   t34 = (v5490 ^ v5468)
   t35 = (v5539 * v5455)
   t36 = (v5532 ^ v5510)
   t37 = (v5550 * v5497)
   t38 = (v5557 ^ v5546)
   t39 = (v5568 ^ v5561)
   t40 = (v5579 ^ v5577)
   t41 = (v5581 * v5577)
   t42 = (v5592 >> 0x3c)
   t43 = (v5601 >> 0x20)
   t44 = (v5603 >> (zext<64>(extract<7:0>(v5594)) & 0x3f))
   t45 = (v5610 ^ v5588)
   t46 = (v5617 * v5577)
   t47 = (v5624 ^ v5546)
   t48 = (v5635 ^ v5628)
   t49 = (v5637 | v5570)
   t50 = concat(extract<63:8>(v5570), ((v5689 == 1) ? 0x1 : 0x0))
   t51 = (v5706 ^ v5693)
   t52 = (v5708 * v5693)
   t53 = (v5719 >> 0x3c)
   t54 = (v5728 >> 0x20)
   t55 = (v5730 >> (zext<64>(extract<7:0>(v5721)) & 0x3f))
   t56 = concat(extract<63:8>(v5570), (((v5689 == 1) ? 0x1 : 0x0) & 0x1))
   t57 = (v5737 ^ v5715)
   t58 = (v5751 * v5693)
   t59 = (v5758 ^ v5546)
   t60 = concat(0x0, ((v5777 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v5784)
   t62 = zext<?>(v5787)
   t63 = (v5810 ^ v5808)
   t64 = (v5812 * v5808)
   t65 = (v5823 >> 0x3c)
   t66 = (v5832 >> 0x20)
   t67 = (v5834 >> (zext<64>(extract<7:0>(v5825)) & 0x3f))
   t68 = (v5841 ^ v5819)
   t69 = (v5848 * v5808)
   t70 = (v5855 ^ v5546)
   t71 = (v5877 - v5443)
   t72 = (v5879 - v5682)
   t73 = (v5908 + v5887)
   t74 = (v5924 ^ v5922)
   t75 = (v5926 * v5922)
   t76 = (v5937 >> 0x3c)
   t77 = (v5946 >> 0x20)
   t78 = (v5948 >> (zext<64>(extract<7:0>(v5939)) & 0x3f))
   t79 = (v5964 ^ v5962)
   t80 = (v5966 * v5962)
   t81 = (v5977 >> 0x3c)
   t82 = (v5986 >> 0x20)
   t83 = (v5988 >> (zext<64>(extract<7:0>(v5979)) & 0x3f))
   t84 = (v5955 ^ v5933)
   t85 = (v6002 * v5922)
   t86 = (v5995 ^ v5973)
   t87 = (v6013 * v5962)
   t88 = (v6020 ^ v6009)
   t89 = (v6031 ^ v6024)
   t90 = (v6042 ^ v6040)
   t91 = (v6044 * v6040)
   t92 = (v6055 >> 0x3c)
   t93 = (v6064 >> 0x20)
   t94 = (v6066 >> (zext<64>(extract<7:0>(v6057)) & 0x3f))
   t95 = (v6073 ^ v6051)
   t96 = (v6080 * v6040)
   t97 = (v6087 ^ v6009)
   t98 = (v6098 ^ v6091)
   t99 = (v5910 * v5795)
  t100 = (v5895 + v6107)
  t101 = (v6122 + v5443)
  t102 = (v6132 - v6124)
  t103 = (v6100 | v6033)
  t104 = concat(0x0, ((v6164 == 1) ? 0x1 : 0x0))
  t105 = (v6344 ^ v6342)
  t106 = (v6346 * v6342)
  t107 = (v6357 >> 0x3c)
  t108 = (v6366 >> 0x20)
  t109 = (v6368 >> (zext<64>(extract<7:0>(v6359)) & 0x3f))
  t110 = concat(0x0, (((v6164 == 1) ? 0x1 : 0x0) & 0x1))
  t111 = (v6375 ^ v6353)
  t112 = (v6406 * v6342)
  t113 = (v6413 ^ v6009)
  t114 = concat(0x0, ((v6439 == 1) ? 0x1 : 0x0))
  t115 = (v5920 ^ v6443)
  t116 = (v6445 * v6443)
  t117 = (v6456 >> 0x3c)
  t118 = (v6465 >> 0x20)
  t119 = (v6467 >> (zext<64>(extract<7:0>(v6458)) & 0x3f))
  t120 = zext<?>(v6482)
  t121 = zext<?>(v6487)
  t122 = (v6474 ^ v6452)
  t123 = (v6495 * v6443)
  t124 = (v6502 ^ v6009)
  t125 = (v6524 - v5443)
  t126 = (v6526 - v5682)
  t127 = (v6534 - v6107)
  t128 = (v6542 - v6155)
  t129 = (v6558 + v6550)
  t130 = (v6124 + v6568)
  t131 = (v6570 + v6155)
  t132 = (v6586 + v6578)
  t133 = (v6560 * v6488)
  t134 = (v6588 + v6596)
  t135 = (v6842 + v2818)
  t136 = (v6907 | v6600)
  t137 = (v6923 | v6896)
  t138 = (v6896 | v6833)
  t139 = (v6937 * v6879)
  t140 = (v6948 - v6944)
  t141 = (v6964 + v6956)
  t142 = (v6879 - v6944)
  t143 = (v6982 + v6984)
  t144 = (v6974 - v6984)
  t145 = (v6996 * v6921)
  t146 = (v7004 + v6988)
  t147 = (v6914 | v6921)
  t148 = (v7116 | v6887)
  t149 = (v6887 | v6833)
  t150 = (v7141 * v7148)
  t151 = (v7108 + v7156)
  t152 = (v7148 - v7156)
  t153 = (v7194 + v5859)
  t154 = (v7212 - v7220)
  t155 = (v7230 + v7222)
  t156 = (v7240 - v6641)
  t157 = (v7232 * v7258)
  t158 = (v7250 - v7220)
  t159 = (v7264 - v7260)
  t160 = (v7280 + v7272)
  t161 = (v7302 * v7258)
  t162 = (v7292 - v7310)
  t163 = (v7324 + v7316)
  t164 = (v7316 - v7336)
  t165 = (v7340 + v7348)
  t166 = (v7358 - v7160)
  t167 = (v7168 - v7368)
  t168 = (v7383 * v7391)
  t169 = (v7290 * v7391)
  t170 = (v7350 * v7391)
  t171 = (v7391 | v7314)
  t172 = (v7452 | v7416)
  t173 = (v7076 * v7459)
  t174 = (v7503 * v7459)
  t175 = (v7534 * v7123)
  t176 = (v7540 + v7536)
  t177 = (v7542 * v3315)
  t178 = (v7160 + v7368)
  t179 = (v7393 + v7565)
  t180 = (v7592 * v7459)
  t181 = (v7598 + v7594)
  t182 = (v7600 * v5501)
  t183 = (v7713 - v7427)
  t184 = (v7723 + v7715)
  t185 = (v6930 * v7725)
  t186 = (v7739 + v7733)
  t187 = (v7768 + v7260)
  t188 = (v7786 + v7784)
  t189 = (v7788 + v7397)
  t190 = (v7878 + v7310)
  t191 = (v7886 + v7336)
  t192 = (v7894 + v7412)
  t193 = (v7910 + v7902)
  t194 = (v7912 + v6602)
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
  t279 = extract<63:56>(v2967)
  t280 = extract<55:48>(v2967)
  t281 = extract<47:40>(v2967)
  t282 = extract<39:32>(v2967)
  t283 = extract<31:24>(v2967)
  t284 = extract<23:16>(v2967)
  t285 = extract<15:8>(v2967)
  t286 = extract<63:56>(v3027)
  t287 = extract<55:48>(v3027)
  t288 = extract<47:40>(v3027)
  t289 = extract<39:32>(v3027)
  t290 = extract<31:24>(v3027)
  t291 = extract<23:16>(v3027)
  t292 = extract<15:8>(v3027)
  t293 = extract<63:56>(v2818)
  t294 = extract<55:48>(v2818)
  t295 = extract<47:40>(v2818)
  t296 = extract<39:32>(v2818)
  t297 = extract<31:24>(v2818)
  t298 = extract<23:16>(v2818)
  t299 = extract<15:8>(v2818)
  t300 = extract<63:56>(v3098)
  t301 = extract<55:48>(v3098)
  t302 = extract<47:40>(v3098)
  t303 = extract<39:32>(v3098)
  t304 = extract<31:24>(v3098)
  t305 = extract<23:16>(v3098)
  t306 = extract<15:8>(v3098)
  t307 = extract<63:56>(v3276)
  t308 = extract<55:48>(v3276)
  t309 = extract<47:40>(v3276)
  t310 = extract<39:32>(v3276)
  t311 = extract<31:24>(v3276)
  t312 = extract<23:16>(v3276)
  t313 = extract<15:8>(v3276)
  t314 = extract<63:56>(v5501)
  t315 = extract<55:48>(v5501)
  t316 = extract<47:40>(v5501)
  t317 = extract<39:32>(v5501)
  t318 = extract<31:24>(v5501)
  t319 = extract<23:16>(v5501)
  t320 = extract<15:8>(v5501)
  t321 = (v5762 - v5769)
  t322 = (((v5689 == 1) ? 0x1 : 0x0) & 0x1)
  t323 = zext<?>(v5783)
  t324 = (extract<31:0>(v5781) & v5784)
  t325 = extract<63:56>(v5788)
  t326 = extract<55:48>(v5788)
  t327 = extract<47:40>(v5788)
  t328 = extract<39:32>(v5788)
  t329 = extract<31:24>(v5787)
  t330 = extract<23:16>(v5787)
  t331 = extract<15:8>(v5787)
  t332 = extract<63:56>(v5859)
  t333 = extract<55:48>(v5859)
  t334 = extract<47:40>(v5859)
  t335 = extract<39:32>(v5859)
  t336 = extract<31:24>(v5859)
  t337 = extract<23:16>(v5859)
  t338 = extract<15:8>(v5859)
  t339 = extract<63:56>(v6181)
  t340 = extract<55:48>(v6181)
  t341 = extract<47:40>(v6181)
  t342 = extract<39:32>(v6181)
  t343 = extract<31:24>(v6181)
  t344 = extract<23:16>(v6181)
  t345 = extract<15:8>(v6181)
  t346 = extract<63:56>(v6194)
  t347 = extract<55:48>(v6194)
  t348 = extract<47:40>(v6194)
  t349 = extract<39:32>(v6194)
  t350 = extract<31:24>(v6194)
  t351 = extract<23:16>(v6194)
  t352 = extract<15:8>(v6194)
  t353 = extract<63:56>(v6207)
  t354 = extract<55:48>(v6207)
  t355 = extract<47:40>(v6207)
  t356 = extract<39:32>(v6207)
  t357 = extract<31:24>(v6207)
  t358 = extract<23:16>(v6207)
  t359 = extract<15:8>(v6207)
  t360 = extract<63:56>(v6259)
  t361 = extract<55:48>(v6259)
  t362 = extract<47:40>(v6259)
  t363 = extract<39:32>(v6259)
  t364 = extract<31:24>(v6259)
  t365 = extract<23:16>(v6259)
  t366 = extract<15:8>(v6259)
  t367 = (v6417 - v6424)
  t368 = (((v6164 == 1) ? 0x1 : 0x0) & 0x1)
  t369 = zext<?>(v6481)
  t370 = (extract<31:0>(v6485) & v6482)
  t371 = extract<63:56>(v6506)
  t372 = extract<55:48>(v6506)
  t373 = extract<47:40>(v6506)
  t374 = extract<39:32>(v6506)
  t375 = extract<31:24>(v6506)
  t376 = extract<23:16>(v6506)
  t377 = extract<15:8>(v6506)
  t378 = extract<63:56>(v6602)
  t379 = extract<55:48>(v6602)
  t380 = extract<47:40>(v6602)
  t381 = extract<39:32>(v6602)
  t382 = extract<31:24>(v6602)
  t383 = extract<23:16>(v6602)
  t384 = extract<15:8>(v6602)
  t385 = extract<63:56>(v6921)
  t386 = extract<55:48>(v6921)
  t387 = extract<47:40>(v6921)
  t388 = extract<39:32>(v6921)
  t389 = extract<31:24>(v6487)
  t390 = extract<23:16>(v6487)
  t391 = extract<15:8>(v6487)
  t392 = extract<63:56>(v6610)
  t393 = extract<55:48>(v6610)
  t394 = extract<47:40>(v6610)
  t395 = extract<39:32>(v6610)
  t396 = extract<31:24>(v6610)
  t397 = extract<23:16>(v6610)
  t398 = extract<15:8>(v6610)
  t399 = extract<63:56>(v7019)
  t400 = extract<55:48>(v7019)
  t401 = extract<47:40>(v7019)
  t402 = extract<39:32>(v7019)
  t403 = extract<31:24>(v7019)
  t404 = extract<23:16>(v7019)
  t405 = extract<15:8>(v7019)
  t406 = extract<63:56>(v7123)
  t407 = extract<55:48>(v7123)
  t408 = extract<47:40>(v7123)
  t409 = extract<39:32>(v7123)
  t410 = extract<31:24>(v7123)
  t411 = extract<23:16>(v7123)
  t412 = extract<15:8>(v7123)
  t413 = extract<63:56>(v7368)
  t414 = extract<55:48>(v7368)
  t415 = extract<47:40>(v7368)
  t416 = extract<39:32>(v7368)
  t417 = extract<31:24>(v7368)
  t418 = extract<23:16>(v7368)
  t419 = extract<15:8>(v7368)
  t420 = extract<63:56>(v7397)
  t421 = extract<55:48>(v7397)
  t422 = extract<47:40>(v7397)
  t423 = extract<39:32>(v7397)
  t424 = extract<31:24>(v7397)
  t425 = extract<23:16>(v7397)
  t426 = extract<15:8>(v7397)
  t427 = extract<63:56>(v7470)
  t428 = extract<55:48>(v7470)
  t429 = extract<47:40>(v7470)
  t430 = extract<39:32>(v7470)
  t431 = extract<31:24>(v7470)
  t432 = extract<23:16>(v7470)
  t433 = extract<15:8>(v7470)
  t434 = extract<63:56>(v7515)
  t435 = extract<55:48>(v7515)
  t436 = extract<47:40>(v7515)
  t437 = extract<39:32>(v7515)
  t438 = extract<31:24>(v7515)
  t439 = extract<23:16>(v7515)
  t440 = extract<15:8>(v7515)
  t441 = extract<63:56>(v7550)
  t442 = extract<55:48>(v7550)
  t443 = extract<47:40>(v7550)
  t444 = extract<39:32>(v7550)
  t445 = extract<31:24>(v7550)
  t446 = extract<23:16>(v7550)
  t447 = extract<15:8>(v7550)
  t448 = extract<63:56>(v7573)
  t449 = extract<55:48>(v7573)
  t450 = extract<47:40>(v7573)
  t451 = extract<39:32>(v7573)
  t452 = extract<31:24>(v7573)
  t453 = extract<23:16>(v7573)
  t454 = extract<15:8>(v7573)
  t455 = extract<63:56>(v7608)
  t456 = extract<55:48>(v7608)
  t457 = extract<47:40>(v7608)
  t458 = extract<39:32>(v7608)
  t459 = extract<31:24>(v7608)
  t460 = extract<23:16>(v7608)
  t461 = extract<15:8>(v7608)
  t462 = extract<63:56>(v7747)
  t463 = extract<55:48>(v7747)
  t464 = extract<47:40>(v7747)
  t465 = extract<39:32>(v7747)
  t466 = extract<31:24>(v7747)
  t467 = extract<23:16>(v7747)
  t468 = extract<15:8>(v7747)
  t469 = extract<63:56>(v7796)
  t470 = extract<55:48>(v7796)
  t471 = extract<47:40>(v7796)
  t472 = extract<39:32>(v7796)
  t473 = extract<31:24>(v7796)
  t474 = extract<23:16>(v7796)
  t475 = extract<15:8>(v7796)
  t476 = extract<7:0>(v7988)
  t477 = (0x2 * extract<7:0>(v7988))
  t478 = (0x3 * extract<7:0>(v7988))
  t479 = (0x4 * extract<7:0>(v7988))
  t480 = (0x5 * extract<7:0>(v7988))
  t481 = (0x6 * extract<7:0>(v7988))
  t482 = (0x7 * extract<7:0>(v7988))
  t483 = (0x8 * extract<7:0>(v7988))
  t484 = (0x9 * extract<7:0>(v7988))
  t485 = (0xa * extract<7:0>(v7988))
  t486 = (0xb * extract<7:0>(v7988))
  t487 = (0xc * extract<7:0>(v7988))
  t488 = (0xd * extract<7:0>(v7988))
  t489 = (0xe * extract<7:0>(v7988))
  t490 = (0xf * extract<7:0>(v7988))
  t491 = (0x10 * extract<7:0>(v7988))
  t492 = (0x11 * extract<7:0>(v7988))
  t493 = (0x12 * extract<7:0>(v7988))
  t494 = (0x13 * extract<7:0>(v7988))
  t495 = (0x14 * extract<7:0>(v7988))
  t496 = (0x15 * extract<7:0>(v7988))
  t497 = (0x16 * extract<7:0>(v7988))
  t498 = (0x17 * extract<7:0>(v7988))
  t499 = (0x18 * extract<7:0>(v7988))
  t500 = (0x19 * extract<7:0>(v7988))
  t501 = (0x1a * extract<7:0>(v7988))
  t502 = (0x1b * extract<7:0>(v7988))
  t503 = (0x1c * extract<7:0>(v7988))
  t504 = (0x1d * extract<7:0>(v7988))
  t505 = (0x1e * extract<7:0>(v7988))
  t506 = (0x1f * extract<7:0>(v7988))
  t507 = (0x20 * extract<7:0>(v7988))
  t508 = (0x21 * extract<7:0>(v7988))
  t509 = (0x22 * extract<7:0>(v7988))
  t510 = (0x23 * extract<7:0>(v7988))
  t511 = (0x24 * extract<7:0>(v7988))
  t512 = (0x25 * extract<7:0>(v7988))
  t513 = (0x26 * extract<7:0>(v7988))
  t514 = (0x27 * extract<7:0>(v7988))
  t515 = (0x28 * extract<7:0>(v7988))
  t516 = (0x29 * extract<7:0>(v7988))
  t517 = (0x2a * extract<7:0>(v7988))
  t518 = (0x2b * extract<7:0>(v7988))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14157bd6a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142803c7b: mov rbp, rsp
    rbp = v2796;

    // 0x142803c85: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x142803c8d: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2757;

    // 0x142803ca9: mov rcx, rax
    rcx = v2831;

    // 0x142803cac: sub rcx, r9
    rcx = t1;

    // 0x142803caf: mov rdx, rcx
    rdx = v2835;

    // 0x142803cb2: sub rdx, r11
    rdx = t2;

    // 0x142803cbf: add rsi, rdx
    rsi = t3;

    // 0x142803cd5: mov r10, rdi
    r10 = v2880;

    // 0x142803ceb: mov rbx, rdi
    rbx = v2901;

    // 0x142803d0c: mov rdx, rdi
    rdx = v2933;

    // 0x142803d0f: or rdx, r10
    rdx = v2882;

    // 0x142803d12: imul rsi, rdx
    rsi = v2855;

    // 0x142803d16: add r11, r9
    r11 = t4;

    // 0x142803d19: add r11, rsi
    r11 = t5;

    // 0x142803d2d: mov rsi, rcx
    rsi = v2835;

    // 0x142803d30: sub rsi, r11
    rsi = t6;

    // 0x142803d3d: add rdi, rsi
    rdi = t7;

    // 0x142803d40: imul rdi, rdx
    rdi = v3007;

    // 0x142803d44: add r11, r9
    r11 = t8;

    // 0x142803d47: add r11, rdi
    r11 = t9;

    // 0x142803d5b: mov rsi, rcx
    rsi = v2835;

    // 0x142803d5e: sub rsi, r11
    rsi = t10;

    // 0x142803d6b: add rdi, rsi
    rdi = t11;

    // 0x142803d6e: imul rdi, rdx
    rdi = v3067;

    // 0x142803d72: add r11, r9
    r11 = t12;

    // 0x142803d7c: add r11, rdi
    r11 = t13;

    // 0x142803da3: sub rcx, r11
    rcx = t14;

    // 0x142803db0: add rdx, rcx
    rdx = t15;

    // 0x142803db3: mov rcx, rdx
    rcx = v3155;

    // 0x142803db6: imul rcx, rsi
    rcx = v3163;

    // 0x142803dba: mov r14, rsi
    r14 = v3143;

    // 0x142803dd1: sub rsi, rcx
    rsi = t16;

    // 0x142803dde: add rdi, rsi
    rdi = t17;

    // 0x142803de1: sub rdx, rcx
    rdx = t18;

    // 0x142803de4: add r11, r9
    r11 = t19;

    // 0x142803de7: add r11, rcx
    r11 = t20;

    // 0x142803dea: imul rdi, rbx
    rdi = v3209;

    // 0x142803dee: sub rdx, rdi
    rdx = t21;

    // 0x142803df1: add r11, rdi
    r11 = t22;

    // 0x142803df8: imul rdx, r10
    rdx = v3245;

    // 0x142803dfc: add r11, rdx
    r11 = t23;

    // 0x142803e14: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142803e36: imul rcx, r14
    rcx = v3346;

    // 0x142803e60: mov r9, rsi
    r9 = v3401;

    // 0x142803e63: imul rdi, r10
    rdi = v3385;

    // 0x142803e67: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x142803e6f: mov rcx, r8
    rcx = v3415;

    // 0x142803e80: mov rax, rcx
    rax = v3419;

    // 0x142803e86: mov rsi, rax
    rsi = v3430;

    // 0x142803eb2: add rax, rsi
    rax = v3435;

    // 0x142803ec1: lea rcx, [rax + rsi]
    rcx = v3500;

    // 0x142803ec8: add rsi, rsi
    rsi = v3504;

    // 0x142803ecb: mov r9, rcx
    r9 = v3502;

    // 0x142803ece: sub rcx, rsi
    rcx = v3502;

    // 0x142803ed1: mov rsi, rax
    rsi = v3484;

    // 0x142803ee7: mov rdi, rax
    rdi = v3484;

    // 0x142803f25: mov r13, r8
    r13 = v3415;

    // 0x142803f2f: mov r11, r8
    r11 = v3415;

    // 0x142803f43: mov r9, rsi
    r9 = v3710;

    // 0x142803f55: add r9, rax
    r9 = v3723;

    // 0x142803f66: mov rax, r12
    rax = v3757;

    // 0x142803f6d: add rax, r9
    rax = v3738;

    // 0x142803fac: mov rcx, rax
    rcx = v3770;

    // 0x142803fbd: mov r14, rax
    r14 = v3770;

    // 0x142804014: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3415;

    // 0x14280401b: mov rdx, r12
    rdx = v4037;

    // 0x142804024: mov r11, r10
    r11 = v3787;

    // 0x14280407e: mov r8, rax
    r8 = v4224;

    // 0x142804092: mov rsi, r12
    rsi = v4037;

    // 0x142804095: xor rsi, rax
    rsi = v4241;

    // 0x14280409c: mov rcx, rsi
    rcx = v4252;

    // 0x1428040a3: mov rdx, rsi
    rdx = v4252;

    // 0x1428040b4: mov r10, r8
    r10 = v4288;

    // 0x1428040cc: mov rsi, r12
    rsi = v4037;

    // 0x1428040cf: mov r14, r12
    r14 = v4037;

    // 0x1428040d2: xor rsi, rax
    rsi = v4319;

    // 0x1428040d9: mov rcx, rsi
    rcx = v4332;

    // 0x1428040e0: mov r11, rsi
    r11 = v4332;

    // 0x1428040f4: mov r8, r12
    r8 = v4037;

    // 0x1428040f7: xor r8, rdi
    r8 = v4361;

    // 0x1428040fe: mov rcx, r8
    rcx = v4372;

    // 0x142804105: mov r9, r8
    r9 = v4372;

    // 0x14280411d: mov rax, qword ptr [rbp - 0x40]
    rax = v3654;

    // 0x142804124: imul r10, qword ptr [rbp - 8]
    r10 = v4425;

    // 0x14280416a: mov r8, r12
    r8 = v4037;

    // 0x14280416d: xor r8, rsi
    r8 = v4520;

    // 0x142804174: mov rcx, r8
    rcx = v4531;

    // 0x14280417b: mov r9, r8
    r9 = v4531;

    // 0x1428041bc: mov r8, r12
    r8 = v4037;

    // 0x1428041bf: xor r8, rdi
    r8 = v4623;

    // 0x1428041c6: mov rcx, r8
    rcx = v4634;

    // 0x1428041cd: mov r9, r8
    r9 = v4634;

    // 0x142804201: mov rbx, rcx
    rbx = v4715;

    // 0x14280420b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x142804212: mov rdx, qword ptr [rcx + 0x1a0]
    rdx = v2742;

    // 0x142804223: mov r8, rdx
    r8 = v4737;

    // 0x14280422d: mov rcx, r8
    rcx = v4750;

    // 0x142804234: mov rdi, r8
    rdi = v4750;

    // 0x142804248: mov r10, rdx
    r10 = v4737;

    // 0x142804252: mov rcx, r10
    rcx = v4790;

    // 0x142804259: mov r11, r10
    r11 = v4790;

    // 0x14280428b: mov r9, rdx
    r9 = v4737;

    // 0x142804295: mov rcx, r9
    rcx = v4868;

    // 0x14280429c: mov r10, r9
    r10 = v4868;

    // 0x1428042c7: mov r10, rdx
    r10 = v4737;

    // 0x1428042d1: mov rcx, r10
    rcx = v4935;

    // 0x1428042d8: mov r11, r10
    r11 = v4935;

    // 0x142804300: mov r15, qword ptr [rbp - 0x38]
    r15 = v3143;

    // 0x142804307: mov r13, qword ptr [rbp - 0x48]
    r13 = v2820;

    // 0x142804318: sub r8, rax
    r8 = v5015;

    // 0x142804325: imul r8, rsi
    r8 = v5017;

    // 0x14280433a: mov r11, r12
    r11 = v4037;

    // 0x14280433d: xor r11, r10
    r11 = v5051;

    // 0x142804344: mov rcx, r11
    rcx = v5062;

    // 0x14280434b: mov r9, r11
    r9 = v5062;

    // 0x142804362: xor r12, rbx
    r12 = v5098;

    // 0x142804369: mov rcx, r12
    rcx = v5107;

    // 0x142804370: mov r11, r12
    r11 = v5107;

    // 0x142804392: mov rbx, r14
    rbx = v4323;

    // 0x142804395: xor rbx, r10
    rbx = v5158;

    // 0x14280439c: mov rcx, rbx
    rcx = v5169;

    // 0x1428043a3: mov r12, rbx
    r12 = v5169;

    // 0x1428043de: mov rbx, r14
    rbx = v4323;

    // 0x1428043e1: xor rbx, r11
    rbx = v5241;

    // 0x1428043e8: mov rcx, rbx
    rcx = v5252;

    // 0x1428043ef: mov r12, rbx
    r12 = v5252;

    // 0x14280442a: mov rcx, rdx
    rcx = v5333;

    // 0x142804431: mov r9, rdx
    r9 = v5333;

    // 0x142804456: add r8, rax
    r8 = v5038;

    // 0x142804459: mov rax, r9
    rax = v5393;

    // 0x142804470: add r11, r8
    r11 = v5411;

    // 0x142804473: mov r15, qword ptr [rbp - 0x90]
    r15 = v2673;

    // 0x14280447a: mov rcx, qword ptr [r15 + 0xf8]
    rcx = v2053;

    // 0x14280448b: mov rsi, rcx
    rsi = v5453;

    // 0x14280448e: mov rdx, rcx
    rdx = v5453;

    // 0x142804491: xor rsi, rax
    rsi = t24;

    // 0x142804494: imul rsi, rax
    rsi = t25;

    // 0x142804498: mov rcx, rsi
    rcx = v5468;

    // 0x14280449b: shr rcx, 0x3c
    rcx = t26;

    // 0x14280449f: mov rdi, rsi
    rdi = v5468;

    // 0x1428044a2: shr rdi, 0x20
    rdi = t27;

    // 0x1428044a6: shr rdi, cl
    rdi = t28;

    // 0x1428044b3: mov r9, rdx
    r9 = v5459;

    // 0x1428044b6: mov r12, rdx
    r12 = v5459;

    // 0x1428044b9: xor r9, r8
    r9 = t29;

    // 0x1428044bc: imul r9, r8
    r9 = t30;

    // 0x1428044c0: mov rcx, r9
    rcx = v5510;

    // 0x1428044c3: shr rcx, 0x3c
    rcx = t31;

    // 0x1428044c7: mov r10, r9
    r10 = v5510;

    // 0x1428044ca: shr r10, 0x20
    r10 = t32;

    // 0x1428044ce: shr r10, cl
    r10 = t33;

    // 0x1428044d1: xor rdi, rsi
    rdi = t34;

    // 0x1428044d4: imul rdi, rax
    rdi = t35;

    // 0x1428044d8: xor r10, r9
    r10 = t36;

    // 0x1428044db: imul r10, r8
    r10 = t37;

    // 0x1428044df: xor r10, rdi
    r10 = t38;

    // 0x1428044ec: xor rax, r10
    rax = t39;

    // 0x1428044f9: mov r8, rdx
    r8 = v5459;

    // 0x1428044fc: xor r8, rsi
    r8 = t40;

    // 0x1428044ff: imul r8, rsi
    r8 = t41;

    // 0x142804503: mov rcx, r8
    rcx = v5588;

    // 0x142804506: shr rcx, 0x3c
    rcx = t42;

    // 0x14280450a: mov r9, r8
    r9 = v5588;

    // 0x14280450d: shr r9, 0x20
    r9 = t43;

    // 0x142804511: shr r9, cl
    r9 = t44;

    // 0x142804514: xor r9, r8
    r9 = t45;

    // 0x142804517: imul r9, rsi
    r9 = t46;

    // 0x14280451b: xor r9, rdi
    r9 = t47;

    // 0x142804528: xor rcx, r9
    rcx = t48;

    // 0x14280452e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2901;

    // 0x14280454b: imul r8, rsi
    r8 = v5657;

    // 0x14280454f: mov rbx, r8
    rbx = v5678;

    // 0x142804552: or rcx, rax
    rcx = t49;

    // 0x142804555: sete al
    rax = t50;

    // 0x142804569: mov r9, r12
    r9 = v5501;

    // 0x14280456c: xor r9, r8
    r9 = t51;

    // 0x14280456f: imul r9, r8
    r9 = t52;

    // 0x142804573: mov rcx, r9
    rcx = v5715;

    // 0x142804576: shr rcx, 0x3c
    rcx = t53;

    // 0x14280457a: mov r10, r9
    r10 = v5715;

    // 0x14280457d: shr r10, 0x20
    r10 = t54;

    // 0x142804581: shr r10, cl
    r10 = t55;

    // 0x142804584: and al, dl
    rax = t56;

    // 0x142804586: xor r10, r9
    r10 = t57;

    // 0x142804589: imul r10, r8
    r10 = t58;

    // 0x14280458d: xor r10, rdi
    r10 = t59;

    // 0x1428045a2: sete cl
    rcx = t60;

    // 0x1428045a5: movzx eax, al
    rax = t61;

    // 0x1428045a8: and ecx, eax
    rcx = t62;

    // 0x1428045aa: mov rdx, rcx
    rdx = v5788;

    // 0x1428045bb: mov r8, r12
    r8 = v5501;

    // 0x1428045be: xor r8, rax
    r8 = t63;

    // 0x1428045c1: imul r8, rax
    r8 = t64;

    // 0x1428045c5: mov rcx, r8
    rcx = v5819;

    // 0x1428045c8: shr rcx, 0x3c
    rcx = t65;

    // 0x1428045cc: mov rsi, r8
    rsi = v5819;

    // 0x1428045cf: shr rsi, 0x20
    rsi = t66;

    // 0x1428045d3: shr rsi, cl
    rsi = t67;

    // 0x1428045d6: xor rsi, r8
    rsi = t68;

    // 0x1428045d9: imul rsi, rax
    rsi = t69;

    // 0x1428045dd: xor rsi, rdi
    rsi = t70;

    // 0x1428045e7: mov rax, rsi
    rax = v5859;

    // 0x1428045ea: sub rax, r11
    rax = t71;

    // 0x1428045ed: sub rax, rbx
    rax = t72;

    // 0x1428045f0: mov r8, rbx
    r8 = v5682;

    // 0x142804601: add rsi, rax
    rsi = t73;

    // 0x142804604: mov rdi, r15
    rdi = v5451;

    // 0x142804607: mov r15, qword ptr [r15 + 0x158]
    r15 = v2059;

    // 0x142804618: mov r10, r15
    r10 = v5920;

    // 0x14280461b: xor r10, rax
    r10 = t74;

    // 0x14280461e: imul r10, rax
    r10 = t75;

    // 0x142804622: mov rcx, r10
    rcx = v5933;

    // 0x142804625: shr rcx, 0x3c
    rcx = t76;

    // 0x142804629: mov r9, r10
    r9 = v5933;

    // 0x14280462c: shr r9, 0x20
    r9 = t77;

    // 0x142804630: shr r9, cl
    r9 = t78;

    // 0x14280463d: mov r12, r15
    r12 = v5920;

    // 0x142804640: xor r12, rbx
    r12 = t79;

    // 0x142804643: imul r12, rbx
    r12 = t80;

    // 0x142804647: mov rcx, r12
    rcx = v5973;

    // 0x14280464a: shr rcx, 0x3c
    rcx = t81;

    // 0x14280464e: mov r13, r12
    r13 = v5973;

    // 0x142804651: shr r13, 0x20
    r13 = t82;

    // 0x142804655: shr r13, cl
    r13 = t83;

    // 0x142804658: xor r9, r10
    r9 = t84;

    // 0x14280465b: imul r9, rax
    r9 = t85;

    // 0x14280465f: xor r13, r12
    r13 = t86;

    // 0x142804662: imul r13, rbx
    r13 = t87;

    // 0x142804666: xor r13, r9
    r13 = t88;

    // 0x142804673: xor r10, r13
    r10 = t89;

    // 0x142804680: mov rbx, r15
    rbx = v5920;

    // 0x142804683: xor rbx, rax
    rbx = t90;

    // 0x142804686: imul rbx, rax
    rbx = t91;

    // 0x14280468a: mov rcx, rbx
    rcx = v6051;

    // 0x14280468d: shr rcx, 0x3c
    rcx = t92;

    // 0x142804691: mov r12, rbx
    r12 = v6051;

    // 0x142804694: shr r12, 0x20
    r12 = t93;

    // 0x142804698: shr r12, cl
    r12 = t94;

    // 0x14280469b: xor r12, rbx
    r12 = t95;

    // 0x14280469e: imul r12, rax
    r12 = t96;

    // 0x1428046a2: xor r12, r9
    r12 = t97;

    // 0x1428046af: xor rcx, r12
    rcx = t98;

    // 0x1428046b2: imul rsi, rdx
    rsi = t99;

    // 0x1428046b6: mov rdx, qword ptr [rbp - 8]
    rdx = v2882;

    // 0x1428046bf: lea r13, [r8 + rsi]
    r13 = t100;

    // 0x1428046c3: add r13, r11
    r13 = t101;

    // 0x1428046d0: sub rax, r13
    rax = t102;

    // 0x1428046db: imul rax, r8
    rax = v6134;

    // 0x1428046df: or rcx, r10
    rcx = t103;

    // 0x1428046e2: mov rcx, rdi
    rcx = v5918;

    // 0x1428046e5: mov rdi, qword ptr [rdi]
    rdi = v2710;

    // 0x1428046ef: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x1428046fa: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x142804705: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2054;

    // 0x142804710: mov rdi, qword ptr [rcx + 0xc0]
    rdi = v2390;

    // 0x14280473a: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x142804752: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2967;

    // 0x14280476b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3027;

    // 0x142804784: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3098;

    // 0x14280479a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3276;

    // 0x1428047a6: sete bl
    rbx = t104;

    // 0x1428047b3: mov r8, r15
    r8 = v5920;

    // 0x1428047b6: xor r8, r12
    r8 = t105;

    // 0x1428047b9: imul r8, r12
    r8 = t106;

    // 0x1428047bd: mov rcx, r8
    rcx = v6353;

    // 0x1428047c0: shr rcx, 0x3c
    rcx = t107;

    // 0x1428047c4: mov rdi, r8
    rdi = v6353;

    // 0x1428047c7: shr rdi, 0x20
    rdi = t108;

    // 0x1428047cb: shr rdi, cl
    rdi = t109;

    // 0x1428047d8: mov r10, qword ptr [rbp - 0x70]
    r10 = v3437;

    // 0x1428047dc: mov r14, qword ptr [rbp - 0x60]
    r14 = v4437;

    // 0x1428047e4: and bl, dl
    rbx = t110;

    // 0x1428047e6: xor rdi, r8
    rdi = t111;

    // 0x1428047e9: imul rdi, r12
    rdi = t112;

    // 0x1428047ed: xor rdi, r9
    rdi = t113;

    // 0x1428047ff: sete dl
    rdx = t114;

    // 0x14280480c: xor r15, r8
    r15 = t115;

    // 0x14280480f: imul r15, r8
    r15 = t116;

    // 0x142804813: mov rcx, r15
    rcx = v6452;

    // 0x142804816: shr rcx, 0x3c
    rcx = t117;

    // 0x14280481a: mov rdi, r15
    rdi = v6452;

    // 0x14280481d: shr rdi, 0x20
    rdi = t118;

    // 0x142804821: shr rdi, cl
    rdi = t119;

    // 0x142804824: movzx ecx, bl
    rcx = t120;

    // 0x142804827: mov r10, rdx
    r10 = v6441;

    // 0x14280482a: and r10d, ecx
    r10 = t121;

    // 0x14280482d: xor rdi, r15
    rdi = t122;

    // 0x142804830: imul rdi, r8
    rdi = t123;

    // 0x142804834: xor rdi, r9
    rdi = t124;

    // 0x14280483b: mov rcx, rdi
    rcx = v6506;

    // 0x14280483e: sub rcx, r11
    rcx = t125;

    // 0x142804841: sub rcx, qword ptr [rbp - 0x50]
    rcx = t126;

    // 0x142804845: sub rcx, rsi
    rcx = t127;

    // 0x142804848: sub rcx, rax
    rcx = t128;

    // 0x142804855: add rdx, rcx
    rdx = t129;

    // 0x142804858: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6168;

    // 0x14280485f: add r13, rdi
    r13 = t130;

    // 0x142804862: add r13, rax
    r13 = t131;

    // 0x14280486f: add rax, r13
    rax = t132;

    // 0x142804872: imul rdx, r10
    rdx = t133;

    // 0x142804876: mov r14, r10
    r14 = v6488;

    // 0x142804879: add rax, rdx
    rax = t134;

    // 0x14280487c: mov r13, rax
    r13 = v6602;

    // 0x14280488d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4456;

    // 0x142804894: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5025;

    // 0x14280489b: imul r12, rsi
    r12 = v6627;

    // 0x1428048a2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5393;

    // 0x1428048b6: mov r9, qword ptr [rbp - 0x108]
    r9 = v5364;

    // 0x1428048c9: add rax, rdx
    rax = v6686;

    // 0x1428048dd: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5665;

    // 0x1428048e4: imul rcx, r8
    rcx = v6709;

    // 0x1428048f6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4715;

    // 0x14280490b: add rax, rbx
    rax = v6742;

    // 0x14280490e: imul rax, rsi
    rax = v6744;

    // 0x14280492e: sub rbx, rax
    rbx = v6767;

    // 0x14280493e: imul rax, r8
    rax = v6810;

    // 0x142804946: or r8, rsi
    r8 = v6717;

    // 0x142804957: add rcx, qword ptr [rbp - 0x88]
    rcx = t135;

    // 0x14280495e: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4594;

    // 0x14280496c: mov r10, qword ptr [rbp - 0x18]
    r10 = v4698;

    // 0x142804973: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6327;

    // 0x142804977: mov rax, qword ptr [rbp - 0xb8]
    rax = v6181;

    // 0x14280497e: sub rax, rsi
    rax = v6877;

    // 0x142804981: or r9, qword ptr [rbp - 0x38]
    r9 = v5788;

    // 0x142804985: mov r11, r9
    r11 = v6887;

    // 0x142804988: or r11, rdx
    r11 = v6894;

    // 0x14280498b: mov r15, r8
    r15 = v6833;

    // 0x14280498e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6142;

    // 0x142804995: or r10, r15
    r10 = v6868;

    // 0x142804998: mov rdx, r14
    rdx = v6600;

    // 0x14280499b: or r15, r14
    r15 = t136;

    // 0x14280499e: or r15, r11
    r15 = t137;

    // 0x1428049a1: or r11, r8
    r11 = t138;

    // 0x1428049a4: imul r11, rax
    r11 = t139;

    // 0x1428049a8: sub rcx, rsi
    rcx = v6849;

    // 0x1428049ab: sub rcx, r11
    rcx = t140;

    // 0x1428049b8: add r14, rcx
    r14 = t141;

    // 0x1428049bb: sub rax, r11
    rax = t142;

    // 0x1428049be: lea rcx, [r11 + rsi]
    rcx = v6944;

    // 0x1428049c2: imul r14, rdi
    r14 = v6966;

    // 0x1428049c6: add rcx, r14
    rcx = t143;

    // 0x1428049c9: sub rax, r14
    rax = t144;

    // 0x1428049cc: imul rax, rdx
    rax = t145;

    // 0x1428049d7: add rax, rcx
    rax = t146;

    // 0x1428049da: mov r14, qword ptr [rbp - 0x90]
    r14 = v2673;

    // 0x1428049f2: mov rax, qword ptr [rbp - 0x80]
    rax = v6310;

    // 0x142804a0f: add rsi, qword ptr [rbp - 0xc0]
    rsi = v6194;

    // 0x142804a20: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3415;

    // 0x142804a2b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3654;

    // 0x142804a32: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4715;

    // 0x142804a3d: add r13, rcx
    r13 = v7092;

    // 0x142804a40: or r10, rdx
    r10 = t147;

    // 0x142804a43: or r10, r9
    r10 = t148;

    // 0x142804a4a: or r9, r8
    r9 = t149;

    // 0x142804a50: imul r9, rdi
    r9 = t150;

    // 0x142804a54: add r13, r9
    r13 = t151;

    // 0x142804a57: sub rdi, r9
    rdi = t152;

    // 0x142804a5a: mov r10, r11
    r10 = v7102;

    // 0x142804a6b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6220;

    // 0x142804a72: add r10, r8
    r10 = v7184;

    // 0x142804a78: add r8, qword ptr [rbp - 0x110]
    r8 = t153;

    // 0x142804a7f: mov rax, qword ptr [rbp - 0x58]
    rax = v6671;

    // 0x142804a83: sub r8, rax
    r8 = v7202;

    // 0x142804a86: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6719;

    // 0x142804a8a: sub r8, rdx
    r8 = t154;

    // 0x142804a97: add r11, r8
    r11 = t155;

    // 0x142804a9a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6506;

    // 0x142804a9e: sub rcx, r12
    rcx = t156;

    // 0x142804aa1: sub rcx, rax
    rcx = v7242;

    // 0x142804aa4: mov rax, qword ptr [rbp - 0x38]
    rax = v5788;

    // 0x142804aa8: imul r11, rax
    r11 = t157;

    // 0x142804aac: sub rcx, rdx
    rcx = t158;

    // 0x142804aaf: sub rcx, r11
    rcx = t159;

    // 0x142804abc: add rdx, rcx
    rdx = t160;

    // 0x142804abf: mov r8, rdx
    r8 = v7282;

    // 0x142804ad3: imul r9, rax
    r9 = t161;

    // 0x142804ad7: mov rdx, rax
    rdx = v7258;

    // 0x142804ada: sub rbx, r9
    rbx = t162;

    // 0x142804ae7: add r12, rbx
    r12 = t163;

    // 0x142804aea: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6142;

    // 0x142804aee: imul r12, rcx
    r12 = v7326;

    // 0x142804af2: sub rbx, r12
    rbx = t164;

    // 0x142804aff: add rbx, rax
    rbx = t165;

    // 0x142804b02: mov rax, qword ptr [rbp - 0x20]
    rax = v4288;

    // 0x142804b06: sub rax, r13
    rax = t166;

    // 0x142804b09: imul rax, rcx
    rax = v7360;

    // 0x142804b11: sub rdi, rax
    rdi = t167;

    // 0x142804b14: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6921;

    // 0x142804b1b: imul rdi, rcx
    rdi = t168;

    // 0x142804b1f: imul r8, rcx
    r8 = t169;

    // 0x142804b27: imul rbx, rcx
    rbx = t170;

    // 0x142804b2b: or rcx, rdx
    rcx = t171;

    // 0x142804b38: mov rax, qword ptr [rbp - 0x48]
    rax = v2820;

    // 0x142804b47: or rax, qword ptr [rbp - 0x140]
    rax = v2933;

    // 0x142804b4e: or rax, qword ptr [rbp - 0x10]
    rax = v6142;

    // 0x142804b52: or rax, rcx
    rax = t172;

    // 0x142804b55: imul rsi, rax
    rsi = t173;

    // 0x142804b59: add rsi, qword ptr [rbp - 0x88]
    rsi = v7466;

    // 0x142804b6e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6276;

    // 0x142804b87: add rsi, qword ptr [rbp - 0xe0]
    rsi = v6207;

    // 0x142804b8e: imul rsi, rax
    rsi = t174;

    // 0x142804b92: add rsi, rcx
    rsi = v7511;

    // 0x142804ba3: imul rcx, qword ptr [rbp - 0x18]
    rcx = t175;

    // 0x142804bb2: add rsi, rcx
    rsi = t176;

    // 0x142804bb5: imul rsi, qword ptr [rbp - 0x138]
    rsi = t177;

    // 0x142804bc4: add r13, qword ptr [rbp - 0x20]
    r13 = t178;

    // 0x142804bc8: add rdi, r13
    rdi = t179;

    // 0x142804bdc: imul rcx, rax
    rcx = t180;

    // 0x142804bea: add rsi, rcx
    rsi = t181;

    // 0x142804bed: imul rsi, qword ptr [rbp - 0x118]
    rsi = t182;

    // 0x142804c06: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6327;

    // 0x142804c1c: add rsi, qword ptr [rbp - 0xf0]
    rsi = v6233;

    // 0x142804c27: add rsi, rcx
    rsi = v7627;

    // 0x142804c3b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6293;

    // 0x142804c54: add rsi, qword ptr [rbp - 0xf8]
    rsi = v6246;

    // 0x142804c5f: add rsi, rcx
    rsi = v7672;

    // 0x142804c69: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6259;

    // 0x142804c70: sub rcx, r8
    rcx = t183;

    // 0x142804c7d: add rax, rcx
    rax = t184;

    // 0x142804c80: imul r15, rax
    r15 = t185;

    // 0x142804c91: add rax, r15
    rax = t186;

    // 0x142804c9b: mov rax, qword ptr [rbp - 0x28]
    rax = v6719;

    // 0x142804ca3: add rax, r11
    rax = t187;

    // 0x142804ca6: mov rdx, rax
    rdx = v7776;

    // 0x142804cb3: add rax, rdx
    rax = t188;

    // 0x142804cb6: add rax, qword ptr [rbp - 0x40]
    rax = t189;

    // 0x142804cff: add r10, qword ptr [rbp - 0x60]
    r10 = v7862;

    // 0x142804d07: add r10, r9
    r10 = t190;

    // 0x142804d0a: add r10, r12
    r10 = t191;

    // 0x142804d0d: add r10, rbx
    r10 = t192;

    // 0x142804d1a: add rax, r10
    rax = t193;

    // 0x142804d1d: add rax, qword ptr [rbp - 0x50]
    rax = t194;

    // 0x142804d21: mov r12, r14
    r12 = v7027;

    // 0x142804d2b: pop rbp
    rbp = v2057;

    // 0x1404883d6: mov rsp, r12
    rsp = v7928;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7019;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7470;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7515;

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
    rax = v7573;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7608;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7649;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7694;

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
    rdx = v7747;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404883e6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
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

    // 0x14041aeae: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14157bd7b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14157bd89: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14157bd9b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14157bdb0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x142803c7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142803cce: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x2882827a9e0c02d4;

    // 0x142803ce4: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x32209b2bb9d64840;

    // 0x142803cee: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2901;

    // 0x142803cfe: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x32209b2bb9d6483f;

    // 0x142803d05: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2933;

    // 0x142803d1c: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t279;
    *(uint8_t*)0x7fff001fee06 = t280;
    *(uint8_t*)0x7fff001fee05 = t281;
    *(uint8_t*)0x7fff001fee04 = t282;
    *(uint8_t*)0x7fff001fee03 = t283;
    *(uint8_t*)0x7fff001fee02 = t284;
    *(uint8_t*)0x7fff001fee01 = t285;
    *(uint64_t*)0x7fff001fee00 = v2967;

    // 0x142803d4a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t286;
    *(uint8_t*)0x7fff001fee0e = t287;
    *(uint8_t*)0x7fff001fee0d = t288;
    *(uint8_t*)0x7fff001fee0c = t289;
    *(uint8_t*)0x7fff001fee0b = t290;
    *(uint8_t*)0x7fff001fee0a = t291;
    *(uint8_t*)0x7fff001fee09 = t292;
    *(uint64_t*)0x7fff001fee08 = v3027;

    // 0x142803d75: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t293;
    *(uint8_t*)0x7fff001fedae = t294;
    *(uint8_t*)0x7fff001fedad = t295;
    *(uint8_t*)0x7fff001fedac = t296;
    *(uint8_t*)0x7fff001fedab = t297;
    *(uint8_t*)0x7fff001fedaa = t298;
    *(uint8_t*)0x7fff001feda9 = t299;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x142803d7f: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t300;
    *(uint8_t*)0x7fff001fedb6 = t301;
    *(uint8_t*)0x7fff001fedb5 = t302;
    *(uint8_t*)0x7fff001fedb4 = t303;
    *(uint8_t*)0x7fff001fedb3 = t304;
    *(uint8_t*)0x7fff001fedb2 = t305;
    *(uint8_t*)0x7fff001fedb1 = t306;
    *(uint64_t*)0x7fff001fedb0 = v3098;

    // 0x142803d9c: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xb86572b2ed90a156;

    // 0x142803dbd: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3143;

    // 0x142803df4: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2882;

    // 0x142803dff: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t307;
    *(uint8_t*)0x7fff001fedbe = t308;
    *(uint8_t*)0x7fff001fedbd = t309;
    *(uint8_t*)0x7fff001fedbc = t310;
    *(uint8_t*)0x7fff001fedbb = t311;
    *(uint8_t*)0x7fff001fedba = t312;
    *(uint8_t*)0x7fff001fedb9 = t313;
    *(uint64_t*)0x7fff001fedb8 = v3276;

    // 0x142803e0d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xf5;
    *(uint8_t*)0x7fff001fedee = 0x93;
    *(uint8_t*)0x7fff001feded = 0xe5;
    *(uint8_t*)0x7fff001fedec = 0x47;
    *(uint8_t*)0x7fff001fedeb = 0x7e;
    *(uint8_t*)0x7fff001fedea = 0x37;
    *(uint8_t*)0x7fff001fede9 = 0x96;
    *(uint64_t*)0x7fff001fede8 = v2820;

    // 0x142803e1f: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v3315;

    // 0x142803e8c: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3437;

    // 0x142803efe: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142803f07: cmp r9, rdi
    *(bytes<0>*)<sym> = v3563;

    // 0x142803f1c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3654;

    // 0x142803f28: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3415;

    // 0x142803f51: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3723;

    // 0x142803f58: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x142803fb9: mov dword ptr [rbp - 0x20], r14d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142803fce: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142803fd4: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x9d537c;

    // 0x14280402d: cmp qword ptr [rbp - 0x18], r9
    *(bytes<0>*)<sym> = v3723;

    // 0x142804038: cmp r9, r10
    *(bytes<0>*)<sym> = v3780;

    // 0x14280404f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142804066: cmp ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x1b73c4;

    // 0x1428040b7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4288;

    // 0x14280412c: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4437;

    // 0x142804133: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4456;

    // 0x142804159: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4507;

    // 0x1428041a2: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4594;

    // 0x1428041ed: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6a80609ef5b8162f;

    // 0x1428041f3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4698;

    // 0x142804204: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4715;

    // 0x14280431e: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5025;

    // 0x142804441: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5364;

    // 0x142804452: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5393;

    // 0x142804544: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5665;

    // 0x142804562: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t314;
    *(uint8_t*)0x7fff001fed1e = t315;
    *(uint8_t*)0x7fff001fed1d = t316;
    *(uint8_t*)0x7fff001fed1c = t317;
    *(uint8_t*)0x7fff001fed1b = t318;
    *(uint8_t*)0x7fff001fed1a = t319;
    *(uint8_t*)0x7fff001fed19 = t320;
    *(uint64_t*)0x7fff001fed18 = v5501;

    // 0x14280459a: cmp r10, rcx
    *(bytes<0>*)<sym> = t321;

    // 0x1428045a5: movzx eax, al
    *(bytes<0>*)<sym> = t322;
    *(bytes<0>*)<sym> = t323;

    // 0x1428045a8: and ecx, eax
    *(bytes<0>*)<sym> = t324;

    // 0x1428045ad: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t325;
    *(uint8_t*)0x7fff001fedfe = t326;
    *(uint8_t*)0x7fff001fedfd = t327;
    *(uint8_t*)0x7fff001fedfc = t328;
    *(uint8_t*)0x7fff001fedfb = t329;
    *(uint8_t*)0x7fff001fedfa = t330;
    *(uint8_t*)0x7fff001fedf9 = t331;
    *(uint64_t*)0x7fff001fedf8 = v5788;

    // 0x1428045e0: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t332;
    *(uint8_t*)0x7fff001fed26 = t333;
    *(uint8_t*)0x7fff001fed25 = t334;
    *(uint8_t*)0x7fff001fed24 = t335;
    *(uint8_t*)0x7fff001fed23 = t336;
    *(uint8_t*)0x7fff001fed22 = t337;
    *(uint8_t*)0x7fff001fed21 = t338;
    *(uint64_t*)0x7fff001fed20 = v5859;

    // 0x1428045f3: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v5682;

    // 0x1428046d7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6142;

    // 0x1428046e8: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x46;
    *(uint8_t*)0x7fff001fed9e = 0x62;
    *(uint8_t*)0x7fff001fed9d = 0xfe;
    *(uint8_t*)0x7fff001fed9c = 0xc9;
    *(uint8_t*)0x7fff001fed9b = 0x4a;
    *(uint8_t*)0x7fff001fed9a = 0x18;
    *(uint8_t*)0x7fff001fed99 = 0xba;
    *(uint64_t*)0x7fff001fed98 = v6168;

    // 0x1428046f3: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t339;
    *(uint8_t*)0x7fff001fed7e = t340;
    *(uint8_t*)0x7fff001fed7d = t341;
    *(uint8_t*)0x7fff001fed7c = t342;
    *(uint8_t*)0x7fff001fed7b = t343;
    *(uint8_t*)0x7fff001fed7a = t344;
    *(uint8_t*)0x7fff001fed79 = t345;
    *(uint64_t*)0x7fff001fed78 = v6181;

    // 0x1428046fe: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t346;
    *(uint8_t*)0x7fff001fed76 = t347;
    *(uint8_t*)0x7fff001fed75 = t348;
    *(uint8_t*)0x7fff001fed74 = t349;
    *(uint8_t*)0x7fff001fed73 = t350;
    *(uint8_t*)0x7fff001fed72 = t351;
    *(uint8_t*)0x7fff001fed71 = t352;
    *(uint64_t*)0x7fff001fed70 = v6194;

    // 0x142804709: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t353;
    *(uint8_t*)0x7fff001fed56 = t354;
    *(uint8_t*)0x7fff001fed55 = t355;
    *(uint8_t*)0x7fff001fed54 = t356;
    *(uint8_t*)0x7fff001fed53 = t357;
    *(uint8_t*)0x7fff001fed52 = t358;
    *(uint8_t*)0x7fff001fed51 = t359;
    *(uint64_t*)0x7fff001fed50 = v6207;

    // 0x142804717: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v6220;

    // 0x142804725: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6233;

    // 0x142804733: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6246;

    // 0x142804741: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t360;
    *(uint8_t*)0x7fff001fed36 = t361;
    *(uint8_t*)0x7fff001fed35 = t362;
    *(uint8_t*)0x7fff001fed34 = t363;
    *(uint8_t*)0x7fff001fed33 = t364;
    *(uint8_t*)0x7fff001fed32 = t365;
    *(uint8_t*)0x7fff001fed31 = t366;
    *(uint64_t*)0x7fff001fed30 = v6259;

    // 0x14280475a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6276;

    // 0x142804773: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6293;

    // 0x14280478c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6310;

    // 0x1428047a2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6327;

    // 0x1428047e0: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001ff00f = 0x2;
    *(uint8_t*)0x7fff001ff00e = 0x10;
    *(uint8_t*)0x7fff001ff00d = 0x1b;
    *(uint8_t*)0x7fff001ff00c = 0x73;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x53;
    *(uint64_t*)0x7fff001ff008 = v6386;

    // 0x1428047fc: cmp rdi, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x142804824: movzx ecx, bl
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x14280482a: and r10d, ecx
    *(bytes<0>*)<sym> = t370;

    // 0x142804837: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t371;
    *(uint8_t*)0x7fff001fedbe = t372;
    *(uint8_t*)0x7fff001fedbd = t373;
    *(uint8_t*)0x7fff001fedbc = t374;
    *(uint8_t*)0x7fff001fedbb = t375;
    *(uint8_t*)0x7fff001fedba = t376;
    *(uint8_t*)0x7fff001fedb9 = t377;
    *(uint64_t*)0x7fff001fedb8 = v6506;

    // 0x14280487f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t378;
    *(uint8_t*)0x7fff001fede6 = t379;
    *(uint8_t*)0x7fff001fede5 = t380;
    *(uint8_t*)0x7fff001fede4 = t381;
    *(uint8_t*)0x7fff001fede3 = t382;
    *(uint8_t*)0x7fff001fede2 = t383;
    *(uint8_t*)0x7fff001fede1 = t384;
    *(uint64_t*)0x7fff001fede0 = v6602;

    // 0x1428048c1: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6671;

    // 0x1428048cc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x60;
    *(uint8_t*)0x7fff001fedc6 = 0x60;
    *(uint8_t*)0x7fff001fedc5 = 0xc5;
    *(uint8_t*)0x7fff001fedc4 = 0x64;
    *(uint8_t*)0x7fff001fedc3 = 0x66;
    *(uint8_t*)0x7fff001fedc2 = 0x22;
    *(uint8_t*)0x7fff001fedc1 = 0x9a;
    *(uint64_t*)0x7fff001fedc0 = v6688;

    // 0x1428048e8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xdc;
    *(uint8_t*)0x7fff001fee0e = 0x6b;
    *(uint8_t*)0x7fff001fee0d = 0x4a;
    *(uint8_t*)0x7fff001fee0c = 0x86;
    *(uint8_t*)0x7fff001fee0b = 0x93;
    *(uint8_t*)0x7fff001fee0a = 0xdc;
    *(uint8_t*)0x7fff001fee09 = 0x9a;
    *(uint64_t*)0x7fff001fee08 = v6719;

    // 0x142804912: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x63;
    *(uint8_t*)0x7fff001fedce = 0x50;
    *(uint8_t*)0x7fff001fedcd = 0x83;
    *(uint8_t*)0x7fff001fedcc = 0xb9;
    *(uint8_t*)0x7fff001fedcb = 0x89;
    *(uint8_t*)0x7fff001fedca = 0xda;
    *(uint8_t*)0x7fff001fedc9 = 0x1d;
    *(uint64_t*)0x7fff001fedc8 = v6752;

    // 0x14280492a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6785;

    // 0x142804942: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x3a;
    *(uint8_t*)0x7fff001fee2e = 0xe8;
    *(uint8_t*)0x7fff001fee2d = 0x79;
    *(uint8_t*)0x7fff001fee2c = 0xe3;
    *(uint8_t*)0x7fff001fee2b = 0x58;
    *(uint8_t*)0x7fff001fee2a = 0xb0;
    *(uint8_t*)0x7fff001fee29 = 0x8d;
    *(uint64_t*)0x7fff001fee28 = v6818;

    // 0x1428049d0: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t385;
    *(uint8_t*)0x7fff001fed86 = t386;
    *(uint8_t*)0x7fff001fed85 = t387;
    *(uint8_t*)0x7fff001fed84 = t388;
    *(uint8_t*)0x7fff001fed83 = t389;
    *(uint8_t*)0x7fff001fed82 = t390;
    *(uint8_t*)0x7fff001fed81 = t391;
    *(uint64_t*)0x7fff001fed80 = v6921;

    // 0x1428049e1: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t392;
    *(uint8_t*)0x7fff001fee46 = t393;
    *(uint8_t*)0x7fff001fee45 = t394;
    *(uint8_t*)0x7fff001fee44 = t395;
    *(uint8_t*)0x7fff001fee43 = t396;
    *(uint8_t*)0x7fff001fee42 = t397;
    *(uint8_t*)0x7fff001fee41 = t398;
    *(uint64_t*)0x7fff001fee40 = v6610;

    // 0x1428049e4: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
    *(uint64_t*)0x7fff001fee48 = v7019;

    // 0x1428049fa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7055;

    // 0x142804a46: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t406;
    *(uint8_t*)0x7fff001fee1e = t407;
    *(uint8_t*)0x7fff001fee1d = t408;
    *(uint8_t*)0x7fff001fee1c = t409;
    *(uint8_t*)0x7fff001fee1b = t410;
    *(uint8_t*)0x7fff001fee1a = t411;
    *(uint8_t*)0x7fff001fee19 = t412;
    *(uint64_t*)0x7fff001fee18 = v7123;

    // 0x142804b0d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t413;
    *(uint8_t*)0x7fff001fee16 = t414;
    *(uint8_t*)0x7fff001fee15 = t415;
    *(uint8_t*)0x7fff001fee14 = t416;
    *(uint8_t*)0x7fff001fee13 = t417;
    *(uint8_t*)0x7fff001fee12 = t418;
    *(uint8_t*)0x7fff001fee11 = t419;
    *(uint64_t*)0x7fff001fee10 = v7368;

    // 0x142804b23: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t420;
    *(uint8_t*)0x7fff001fedf6 = t421;
    *(uint8_t*)0x7fff001fedf5 = t422;
    *(uint8_t*)0x7fff001fedf4 = t423;
    *(uint8_t*)0x7fff001fedf3 = t424;
    *(uint8_t*)0x7fff001fedf2 = t425;
    *(uint8_t*)0x7fff001fedf1 = t426;
    *(uint64_t*)0x7fff001fedf0 = v7397;

    // 0x142804b60: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t427;
    *(uint8_t*)0x7fff001fee76 = t428;
    *(uint8_t*)0x7fff001fee75 = t429;
    *(uint8_t*)0x7fff001fee74 = t430;
    *(uint8_t*)0x7fff001fee73 = t431;
    *(uint8_t*)0x7fff001fee72 = t432;
    *(uint8_t*)0x7fff001fee71 = t433;
    *(uint64_t*)0x7fff001fee70 = v7470;

    // 0x142804b95: mov qword ptr [r14 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t434;
    *(uint8_t*)0x7fff001fee96 = t435;
    *(uint8_t*)0x7fff001fee95 = t436;
    *(uint8_t*)0x7fff001fee94 = t437;
    *(uint8_t*)0x7fff001fee93 = t438;
    *(uint8_t*)0x7fff001fee92 = t439;
    *(uint8_t*)0x7fff001fee91 = t440;
    *(uint64_t*)0x7fff001fee90 = v7515;

    // 0x142804bbd: mov qword ptr [r14 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t441;
    *(uint8_t*)0x7fff001feeee = t442;
    *(uint8_t*)0x7fff001feeed = t443;
    *(uint8_t*)0x7fff001feeec = t444;
    *(uint8_t*)0x7fff001feeeb = t445;
    *(uint8_t*)0x7fff001feeea = t446;
    *(uint8_t*)0x7fff001feee9 = t447;
    *(uint64_t*)0x7fff001feee8 = v7550;

    // 0x142804bcb: mov qword ptr [r14 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t448;
    *(uint8_t*)0x7fff001fef36 = t449;
    *(uint8_t*)0x7fff001fef35 = t450;
    *(uint8_t*)0x7fff001fef34 = t451;
    *(uint8_t*)0x7fff001fef33 = t452;
    *(uint8_t*)0x7fff001fef32 = t453;
    *(uint8_t*)0x7fff001fef31 = t454;
    *(uint64_t*)0x7fff001fef30 = v7573;

    // 0x142804bf5: mov qword ptr [r14 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t455;
    *(uint8_t*)0x7fff001fef3e = t456;
    *(uint8_t*)0x7fff001fef3d = t457;
    *(uint8_t*)0x7fff001fef3c = t458;
    *(uint8_t*)0x7fff001fef3b = t459;
    *(uint8_t*)0x7fff001fef3a = t460;
    *(uint8_t*)0x7fff001fef39 = t461;
    *(uint64_t*)0x7fff001fef38 = v7608;

    // 0x142804c2a: mov qword ptr [r14 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7649;

    // 0x142804c62: mov qword ptr [r14 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7694;

    // 0x142804c94: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t462;
    *(uint8_t*)0x7fff001fefb6 = t463;
    *(uint8_t*)0x7fff001fefb5 = t464;
    *(uint8_t*)0x7fff001fefb4 = t465;
    *(uint8_t*)0x7fff001fefb3 = t466;
    *(uint8_t*)0x7fff001fefb2 = t467;
    *(uint8_t*)0x7fff001fefb1 = t468;
    *(uint64_t*)0x7fff001fefb0 = v7747;

    // 0x142804cba: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t469;
    *(uint8_t*)0x7fff001fefde = t470;
    *(uint8_t*)0x7fff001fefdd = t471;
    *(uint8_t*)0x7fff001fefdc = t472;
    *(uint8_t*)0x7fff001fefdb = t473;
    *(uint8_t*)0x7fff001fefda = t474;
    *(uint8_t*)0x7fff001fefd9 = t475;
    *(uint64_t*)0x7fff001fefd8 = v7796;

    // 0x142804ccb: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x3f;
    *(uint8_t*)0x7fff001fefe6 = 0xf0;
    *(uint8_t*)0x7fff001fefe5 = 0xe2;
    *(uint8_t*)0x7fff001fefe4 = 0xc4;
    *(uint8_t*)0x7fff001fefe3 = 0x7a;
    *(uint8_t*)0x7fff001fefe2 = 0x85;
    *(uint8_t*)0x7fff001fefe1 = 0x79;
    *(uint64_t*)0x7fff001fefe0 = v7815;

    // 0x142804cdc: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x17;
    *(uint8_t*)0x7fff001fefee = 0x7c;
    *(uint8_t*)0x7fff001fefed = 0xaa;
    *(uint8_t*)0x7fff001fefec = 0xd8;
    *(uint8_t*)0x7fff001fefeb = 0xc4;
    *(uint8_t*)0x7fff001fefea = 0x78;
    *(uint8_t*)0x7fff001fefe9 = 0x7a;
    *(uint64_t*)0x7fff001fefe8 = v7828;

    // 0x142804cf4: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x62;
    *(uint8_t*)0x7fff001feff6 = 0xd7;
    *(uint8_t*)0x7fff001feff5 = 0x9f;
    *(uint8_t*)0x7fff001feff4 = 0x18;
    *(uint8_t*)0x7fff001feff3 = 0x84;
    *(uint8_t*)0x7fff001feff2 = 0xc8;
    *(uint8_t*)0x7fff001feff1 = 0x49;
    *(uint64_t*)0x7fff001feff0 = v7843;

    // 0x1404883d9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x83;
    *(uint64_t*)0x7fff001fee38 = 0x1404883de;

    // 0x1404883e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x1404883ea;

    // 0x2101b73c49d537c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t476;
    *(uint8_t*)0x2101b73c49d537c = t476;

    // 0x2101b73c49d537e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t477;
    *(uint8_t*)0x2101b73c49d537c = t477;

    // 0x2101b73c49d5380: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t478;
    *(uint8_t*)0x2101b73c49d537c = t478;

    // 0x2101b73c49d5382: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t479;
    *(uint8_t*)0x2101b73c49d537c = t479;

    // 0x2101b73c49d5384: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t480;
    *(uint8_t*)0x2101b73c49d537c = t480;

    // 0x2101b73c49d5386: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t481;
    *(uint8_t*)0x2101b73c49d537c = t481;

    // 0x2101b73c49d5388: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t482;
    *(uint8_t*)0x2101b73c49d537c = t482;

    // 0x2101b73c49d538a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t483;
    *(uint8_t*)0x2101b73c49d537c = t483;

    // 0x2101b73c49d538c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t484;
    *(uint8_t*)0x2101b73c49d537c = t484;

    // 0x2101b73c49d538e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t485;
    *(uint8_t*)0x2101b73c49d537c = t485;

    // 0x2101b73c49d5390: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t486;
    *(uint8_t*)0x2101b73c49d537c = t486;

    // 0x2101b73c49d5392: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t487;
    *(uint8_t*)0x2101b73c49d537c = t487;

    // 0x2101b73c49d5394: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t488;
    *(uint8_t*)0x2101b73c49d537c = t488;

    // 0x2101b73c49d5396: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t489;
    *(uint8_t*)0x2101b73c49d537c = t489;

    // 0x2101b73c49d5398: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t490;
    *(uint8_t*)0x2101b73c49d537c = t490;

    // 0x2101b73c49d539a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t491;
    *(uint8_t*)0x2101b73c49d537c = t491;

    // 0x2101b73c49d539c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t492;
    *(uint8_t*)0x2101b73c49d537c = t492;

    // 0x2101b73c49d539e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t493;
    *(uint8_t*)0x2101b73c49d537c = t493;

    // 0x2101b73c49d53a0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t494;
    *(uint8_t*)0x2101b73c49d537c = t494;

    // 0x2101b73c49d53a2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t495;
    *(uint8_t*)0x2101b73c49d537c = t495;

    // 0x2101b73c49d53a4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t496;
    *(uint8_t*)0x2101b73c49d537c = t496;

    // 0x2101b73c49d53a6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t497;
    *(uint8_t*)0x2101b73c49d537c = t497;

    // 0x2101b73c49d53a8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t498;
    *(uint8_t*)0x2101b73c49d537c = t498;

    // 0x2101b73c49d53aa: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t499;
    *(uint8_t*)0x2101b73c49d537c = t499;

    // 0x2101b73c49d53ac: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t500;
    *(uint8_t*)0x2101b73c49d537c = t500;

    // 0x2101b73c49d53ae: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t501;
    *(uint8_t*)0x2101b73c49d537c = t501;

    // 0x2101b73c49d53b0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t502;
    *(uint8_t*)0x2101b73c49d537c = t502;

    // 0x2101b73c49d53b2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t503;
    *(uint8_t*)0x2101b73c49d537c = t503;

    // 0x2101b73c49d53b4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t504;
    *(uint8_t*)0x2101b73c49d537c = t504;

    // 0x2101b73c49d53b6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t505;
    *(uint8_t*)0x2101b73c49d537c = t505;

    // 0x2101b73c49d53b8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t506;
    *(uint8_t*)0x2101b73c49d537c = t506;

    // 0x2101b73c49d53ba: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t507;
    *(uint8_t*)0x2101b73c49d537c = t507;

    // 0x2101b73c49d53bc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t508;
    *(uint8_t*)0x2101b73c49d537c = t508;

    // 0x2101b73c49d53be: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t509;
    *(uint8_t*)0x2101b73c49d537c = t509;

    // 0x2101b73c49d53c0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t510;
    *(uint8_t*)0x2101b73c49d537c = t510;

    // 0x2101b73c49d53c2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t511;
    *(uint8_t*)0x2101b73c49d537c = t511;

    // 0x2101b73c49d53c4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t512;
    *(uint8_t*)0x2101b73c49d537c = t512;

    // 0x2101b73c49d53c6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t513;
    *(uint8_t*)0x2101b73c49d537c = t513;

    // 0x2101b73c49d53c8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t514;
    *(uint8_t*)0x2101b73c49d537c = t514;

    // 0x2101b73c49d53ca: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t515;
    *(uint8_t*)0x2101b73c49d537c = t515;

    // 0x2101b73c49d53cc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t516;
    *(uint8_t*)0x2101b73c49d537c = t516;

    // 0x2101b73c49d53ce: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t517;
    *(uint8_t*)0x2101b73c49d537c = t517;

    // 0x2101b73c49d53d0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t518;
    *(uint8_t*)0x2101b73c49d537c = t518;
```
