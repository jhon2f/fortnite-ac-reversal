# Devirtualized pseudocode — chain driver_14044e49d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044e49d` |
| seed | `0xfd0a05aa998ea688` |
| insns_emulated | `3802` |
| expected_insns | `1148` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1440` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1089 |
| raw mem_writes | 6398 |
| stmts after lifting | 2387 |
| constant-only writes before fold | 1186 |
| constant-only writes after fold  | 1186 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 666 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x14032d308
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1442
```

## CSE common sub-expressions

```
    t1 = (v4224 & v4306)
    t2 = (v4322 >> 0x27)
    t3 = (v4194 >> 0x26)
    t4 = zext<?>(v4442)
    t5 = (v4226 & v4306)
    t6 = (v4474 << 0x27)
    t7 = (v4482 | v4459)
    t8 = (v4515 - v4507)
    t9 = (v4525 + v4517)
   t10 = (v4537 + v4547)
   t11 = (v5062 ^ v5058)
   t12 = (v5064 * v5058)
   t13 = (v5075 >> 0x3c)
   t14 = (v5084 >> 0x20)
   t15 = (v5086 >> (zext<64>(extract<7:0>(v5077)) & 0x3f))
   t16 = (v5093 ^ v5071)
   t17 = (v5109 ^ v5107)
   t18 = (v5111 * v5107)
   t19 = (v5122 >> 0x3c)
   t20 = (v5131 >> 0x20)
   t21 = (v5133 >> (zext<64>(extract<7:0>(v5124)) & 0x3f))
   t22 = (v5100 * v5058)
   t23 = (v5140 ^ v5118)
   t24 = (v5151 * v5107)
   t25 = (v5147 ^ v5158)
   t26 = (v5171 ^ v5169)
   t27 = (v5173 * v5169)
   t28 = (v5184 >> 0x3c)
   t29 = (v5193 >> 0x20)
   t30 = (v5195 >> (zext<64>(extract<7:0>(v5186)) & 0x3f))
   t31 = (v5209 ^ v5162)
   t32 = (v5202 ^ v5180)
   t33 = (v5218 * v5169)
   t34 = (v5225 ^ v5158)
   t35 = (v5236 ^ v5229)
   t36 = (v5238 | v5211)
   t37 = (v5254 ^ v5252)
   t38 = (v5256 * v5252)
   t39 = (v5267 >> 0x3c)
   t40 = (v5276 >> 0x20)
   t41 = (v5278 >> (zext<64>(extract<7:0>(v5269)) & 0x3f))
   t42 = (v5285 ^ v5263)
   t43 = (v5292 * v5252)
   t44 = (v5299 ^ v5158)
   t45 = (v5310 ^ v5303)
   t46 = (v5312 | v5245)
   t47 = concat(0x0, ((v5364 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v5370)
   t49 = (v5393 ^ v5391)
   t50 = (v5395 * v5391)
   t51 = (v5406 >> 0x3c)
   t52 = (v5415 >> 0x20)
   t53 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
   t54 = (v5424 ^ v5402)
   t55 = (v5431 * v5391)
   t56 = (v5438 ^ v5158)
   t57 = (v5460 - v5050)
   t58 = (v5462 - v5355)
   t59 = (v5478 + v5470)
   t60 = (v5480 * v5378)
   t61 = (v5355 + v5530)
   t62 = (v5534 + v5050)
   t63 = (v5566 - v5558)
   t64 = (v5846 << 0x8)
   t65 = (v5939 - v5530)
   t66 = (v5963 + v5955)
   t67 = (v5973 & v5855)
   t68 = (v5984 ^ v5982)
   t69 = (v5986 * v5982)
   t70 = (v5997 >> 0x3c)
   t71 = (v6006 >> 0x20)
   t72 = (v6008 >> (zext<64>(extract<7:0>(v5999)) & 0x3f))
   t73 = (v6024 ^ v6022)
   t74 = (v6026 * v6022)
   t75 = (v6037 >> 0x3c)
   t76 = (v6046 >> 0x20)
   t77 = (v6048 >> (zext<64>(extract<7:0>(v6039)) & 0x3f))
   t78 = (v6015 ^ v5993)
   t79 = (v6062 * v5982)
   t80 = (v6055 ^ v6033)
   t81 = (v6073 * v6022)
   t82 = (v6069 ^ v6080)
   t83 = (v6091 ^ v6084)
   t84 = (v6102 ^ v6100)
   t85 = (v6104 * v6100)
   t86 = (v6115 >> 0x3c)
   t87 = (v6124 >> 0x20)
   t88 = (v6126 >> (zext<64>(extract<7:0>(v6117)) & 0x3f))
   t89 = (v6133 ^ v6111)
   t90 = (v6140 * v6100)
   t91 = (v6147 ^ v6080)
   t92 = (v6158 ^ v6151)
   t93 = (v6160 | v6093)
   t94 = concat(extract<63:8>(v6111), ((v6187 == 1) ? 0x1 : 0x0))
   t95 = (v6227 ^ v6225)
   t96 = (v6229 * v6225)
   t97 = (v6240 >> 0x3c)
   t98 = (v6249 >> 0x20)
   t99 = (v6251 >> (zext<64>(extract<7:0>(v6242)) & 0x3f))
  t100 = concat(extract<63:8>(v6111), 0x0)
  t101 = (v6258 ^ v6236)
  t102 = (v6289 * v6225)
  t103 = (v6296 ^ v6080)
  t104 = concat(0x0, ((v6322 == 1) ? 0x1 : 0x0))
  t105 = (v5975 ^ v6328)
  t106 = (v6330 * v6328)
  t107 = (v6341 >> 0x3c)
  t108 = (v6350 >> 0x20)
  t109 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
  t110 = (v6359 ^ v6337)
  t111 = (v6375 * v6328)
  t112 = (v6382 ^ v6080)
  t113 = (v6404 - v5050)
  t114 = (v6406 - v5355)
  t115 = (v6414 - v5530)
  t116 = (v6446 + v6438)
  t117 = (v6456 + v5534)
  t118 = (v6488 + v6480)
  t119 = (v6536 >> 0x28)
  t120 = (v6564 - v6538)
  t121 = (v6600 - v6538)
  t122 = (v6608 - v6587)
  t123 = (v6624 + v6616)
  t124 = (v6538 + v6587)
  t125 = (v6585 - v6587)
  t126 = (v6634 + v6652)
  t127 = (v6642 - v6652)
  t128 = (v6664 * v6699)
  t129 = (v6706 + v6656)
  t130 = zext<?>(v6733)
  t131 = zext<?>(v6736)
  t132 = zext<?>(v6744)
  t133 = (0xecac8e6 + v6731)
  t134 = (v6753 - v6745)
  t135 = (v6767 & v6765)
  t136 = (v6755 & v6765)
  t137 = (v6783 >> 0x23)
  t138 = (v6731 >> 0x22)
  t139 = zext<?>(v6799)
  t140 = (v6757 & v6765)
  t141 = concat(0x0, (((~(v6825) & ~(v6829)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6833)
  t143 = zext<?>(v6875)
  t144 = zext<?>(v6884)
  t145 = zext<?>(v6893)
  t146 = (v6894 << 0x23)
  t147 = (v6902 | v6809)
  t148 = (v6916 - v6909)
  t149 = (v6945 - v6909)
  t150 = (v6952 - v6939)
  t151 = (v6968 + v6960)
  t152 = (v6939 + v6909)
  t153 = (v6988 + v6996)
  t154 = -(v6996)
  t155 = (v7008 * v6710)
  t156 = (v7016 + v7000)
  t157 = (v7041 >> 0x23)
  t158 = zext<?>(v7052)
  t159 = zext<?>(v7055)
  t160 = zext<?>(v7063)
  t161 = zext<?>(v7072)
  t162 = (v6534 & v6765)
  t163 = (v7073 << 0x23)
  t164 = (v7081 | v7088)
  t165 = (v7102 - v7104)
  t166 = (v7142 - v7104)
  t167 = (v7149 - v7125)
  t168 = (v7165 + v7157)
  t169 = (v7175 - v7095)
  t170 = (v7288 | v7295)
  t171 = (v7177 * v7306)
  t172 = (v7313 + v7095)
  t173 = -(v7436)
  t174 = (v7425 * v7438)
  t175 = (v7450 - v7436)
  t176 = (v7458 - v7446)
  t177 = (v7474 + v7466)
  t178 = (v7446 + v7436)
  t179 = (v7438 - v7446)
  t180 = (v7537 - v7351)
  t181 = (v7547 + v7539)
  t182 = (v7549 * v7306)
  t183 = (v7559 + v7567)
  t184 = (v7710 - v7360)
  t185 = (v7712 + v7720)
  t186 = (v7722 - v7778)
  t187 = (v7272 | v5371)
  t188 = (v7786 * v7794)
  t189 = (v7742 * v7708)
  t190 = zext<?>(v7811)
  t191 = (v7807 - v7748)
  t192 = (v7814 - v7774)
  t193 = (v7822 - v7801)
  t194 = (v7840 ^ v7838)
  t195 = (v7842 * v7838)
  t196 = (v7853 >> 0x3c)
  t197 = (v7862 >> 0x20)
  t198 = (v7864 >> (zext<64>(extract<7:0>(v7855)) & 0x3f))
  t199 = (v7830 + v7720)
  t200 = (v7812 ^ v7886)
  t201 = (v7888 * v7886)
  t202 = (v7899 >> 0x3c)
  t203 = (v7908 >> 0x20)
  t204 = (v7910 >> (zext<64>(extract<7:0>(v7901)) & 0x3f))
  t205 = (v7871 ^ v7849)
  t206 = (v7924 * v7838)
  t207 = (v7917 ^ v7895)
  t208 = (v7935 * v7886)
  t209 = (v7942 ^ v7931)
  t210 = (v7953 ^ v7946)
  t211 = (v7962 * v7955)
  t212 = (v7964 - v7748)
  t213 = (v7972 - v7774)
  t214 = (v7980 - v7801)
  t215 = (v8004 + v7996)
  t216 = (v8014 + v7801)
  t217 = (v8038 + v8030)
  t218 = (v8073 - v8075)
  t219 = (v8077 * v7306)
  t220 = (v8085 + v8075)
  t221 = (v8108 - v8110)
  t222 = (v8120 + v8112)
  t223 = (v8122 * v7306)
  t224 = (v8136 + v8130)
  t225 = (v8163 + v8165)
  t226 = (v8175 - v8165)
  t227 = (v8167 + v8185)
  t228 = (v8177 - v8185)
  t229 = (v8195 * v6699)
  t230 = (v8203 + v8187)
  t231 = (v8228 - v8226)
  t232 = (v8238 + v8230)
  t233 = (v8240 * v8258)
  t234 = (v8226 + v8260)
  t235 = (v8278 - v8276)
  t236 = (v8264 + v8266)
  t237 = (v8276 - v8288)
  t238 = (v8250 + v8306)
  t239 = (v8322 - v8264)
  t240 = (v8346 + v8338)
  t241 = (v8378 - v8370)
  t242 = (v8388 + v8260)
  t243 = (v8414 + v8406)
  t244 = (v8449 + v8280)
  t245 = (v8504 * v8258)
  t246 = (v8494 - v8512)
  t247 = (v8524 + v8516)
  t248 = (v8546 + v8538)
  t249 = (v8570 + v8560)
  t250 = (v8592 + v8512)
  t251 = (v8632 + v8624)
  t252 = (v8634 + v6545)
  t253 = extract<63:56>(v2048)
  t254 = extract<55:48>(v2048)
  t255 = extract<47:40>(v2048)
  t256 = extract<39:32>(v2048)
  t257 = extract<31:24>(v2048)
  t258 = extract<23:16>(v2048)
  t259 = extract<15:8>(v2048)
  t260 = extract<63:56>(v2050)
  t261 = extract<55:48>(v2050)
  t262 = extract<47:40>(v2050)
  t263 = extract<39:32>(v2050)
  t264 = extract<31:24>(v2050)
  t265 = extract<23:16>(v2050)
  t266 = extract<15:8>(v2050)
  t267 = extract<63:56>(v2054)
  t268 = extract<55:48>(v2054)
  t269 = extract<47:40>(v2054)
  t270 = extract<39:32>(v2054)
  t271 = extract<31:24>(v2054)
  t272 = extract<23:16>(v2054)
  t273 = extract<15:8>(v2054)
  t274 = extract<63:56>(v2058)
  t275 = extract<55:48>(v2058)
  t276 = extract<47:40>(v2058)
  t277 = extract<39:32>(v2058)
  t278 = extract<31:24>(v2058)
  t279 = extract<23:16>(v2058)
  t280 = extract<15:8>(v2058)
  t281 = extract<63:56>(v2056)
  t282 = extract<55:48>(v2056)
  t283 = extract<47:40>(v2056)
  t284 = extract<39:32>(v2056)
  t285 = extract<31:24>(v2056)
  t286 = extract<23:16>(v2056)
  t287 = extract<15:8>(v2056)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2053)
  t296 = extract<55:48>(v2053)
  t297 = extract<47:40>(v2053)
  t298 = extract<39:32>(v2053)
  t299 = extract<31:24>(v2053)
  t300 = extract<23:16>(v2053)
  t301 = extract<15:8>(v2053)
  t302 = extract<63:56>(v2055)
  t303 = extract<55:48>(v2055)
  t304 = extract<47:40>(v2055)
  t305 = extract<39:32>(v2055)
  t306 = extract<31:24>(v2055)
  t307 = extract<23:16>(v2055)
  t308 = extract<15:8>(v2055)
  t309 = extract<63:56>(v2057)
  t310 = extract<55:48>(v2057)
  t311 = extract<47:40>(v2057)
  t312 = extract<39:32>(v2057)
  t313 = extract<31:24>(v2057)
  t314 = extract<23:16>(v2057)
  t315 = extract<15:8>(v2057)
  t316 = extract<63:56>(v2403)
  t317 = extract<55:48>(v2403)
  t318 = extract<47:40>(v2403)
  t319 = extract<39:32>(v2403)
  t320 = extract<31:24>(v2403)
  t321 = extract<23:16>(v2403)
  t322 = extract<15:8>(v2403)
  t323 = extract<63:56>(v2059)
  t324 = extract<55:48>(v2059)
  t325 = extract<47:40>(v2059)
  t326 = extract<39:32>(v2059)
  t327 = extract<31:24>(v2059)
  t328 = extract<23:16>(v2059)
  t329 = extract<15:8>(v2059)
  t330 = extract<63:56>(v2049)
  t331 = extract<55:48>(v2049)
  t332 = extract<47:40>(v2049)
  t333 = extract<39:32>(v2049)
  t334 = extract<31:24>(v2049)
  t335 = extract<23:16>(v2049)
  t336 = extract<15:8>(v2049)
  t337 = extract<63:56>(v3245)
  t338 = extract<55:48>(v3245)
  t339 = extract<47:40>(v3245)
  t340 = extract<39:32>(v3245)
  t341 = extract<31:24>(v3245)
  t342 = extract<23:16>(v3245)
  t343 = extract<15:8>(v3245)
  t344 = extract<63:56>(v3258)
  t345 = extract<55:48>(v3258)
  t346 = extract<47:40>(v3258)
  t347 = extract<39:32>(v3258)
  t348 = extract<31:24>(v3258)
  t349 = extract<23:16>(v3258)
  t350 = extract<15:8>(v3258)
  t351 = extract<63:56>(v3284)
  t352 = extract<55:48>(v3284)
  t353 = extract<47:40>(v3284)
  t354 = extract<39:32>(v3284)
  t355 = extract<31:24>(v3284)
  t356 = extract<23:16>(v3284)
  t357 = extract<15:8>(v3284)
  t358 = extract<63:56>(v3297)
  t359 = extract<55:48>(v3297)
  t360 = extract<47:40>(v3297)
  t361 = extract<39:32>(v3297)
  t362 = extract<31:24>(v3297)
  t363 = extract<23:16>(v3297)
  t364 = extract<15:8>(v3297)
  t365 = extract<63:56>(v3312)
  t366 = extract<55:48>(v3312)
  t367 = extract<47:40>(v3312)
  t368 = extract<39:32>(v3312)
  t369 = extract<31:24>(v3312)
  t370 = extract<23:16>(v3312)
  t371 = extract<15:8>(v3312)
  t372 = extract<63:56>(v3325)
  t373 = extract<55:48>(v3325)
  t374 = extract<47:40>(v3325)
  t375 = extract<39:32>(v3325)
  t376 = extract<31:24>(v3325)
  t377 = extract<23:16>(v3325)
  t378 = extract<15:8>(v3325)
  t379 = extract<63:56>(v3338)
  t380 = extract<55:48>(v3338)
  t381 = extract<47:40>(v3338)
  t382 = extract<39:32>(v3338)
  t383 = extract<31:24>(v3338)
  t384 = extract<23:16>(v3338)
  t385 = extract<15:8>(v3338)
  t386 = extract<63:56>(v3351)
  t387 = extract<55:48>(v3351)
  t388 = extract<47:40>(v3351)
  t389 = extract<39:32>(v3351)
  t390 = extract<31:24>(v3351)
  t391 = extract<23:16>(v3351)
  t392 = extract<15:8>(v3351)
  t393 = extract<63:56>(v3364)
  t394 = extract<55:48>(v3364)
  t395 = extract<47:40>(v3364)
  t396 = extract<39:32>(v3364)
  t397 = extract<31:24>(v3364)
  t398 = extract<23:16>(v3364)
  t399 = extract<15:8>(v3364)
  t400 = extract<63:56>(v3377)
  t401 = extract<55:48>(v3377)
  t402 = extract<47:40>(v3377)
  t403 = extract<39:32>(v3377)
  t404 = extract<31:24>(v3377)
  t405 = extract<23:16>(v3377)
  t406 = extract<15:8>(v3377)
  t407 = extract<63:56>(v3390)
  t408 = extract<55:48>(v3390)
  t409 = extract<47:40>(v3390)
  t410 = extract<39:32>(v3390)
  t411 = extract<31:24>(v3390)
  t412 = extract<23:16>(v3390)
  t413 = extract<15:8>(v3390)
  t414 = extract<63:56>(v4375)
  t415 = extract<55:48>(v4375)
  t416 = extract<47:40>(v4375)
  t417 = extract<39:32>(v4375)
  t418 = extract<31:24>(v4375)
  t419 = extract<23:16>(v4375)
  t420 = extract<15:8>(v4375)
  t421 = (extract<31:0>(v4324) + zext<?>(v4436))
  t422 = extract<63:56>(v4489)
  t423 = extract<55:48>(v4489)
  t424 = extract<47:40>(v4489)
  t425 = extract<39:32>(v4489)
  t426 = extract<31:24>(v4489)
  t427 = extract<23:16>(v4489)
  t428 = extract<15:8>(v4489)
  t429 = extract<63:56>(v4551)
  t430 = extract<55:48>(v4551)
  t431 = extract<47:40>(v4551)
  t432 = extract<39:32>(v4551)
  t433 = extract<31:24>(v4551)
  t434 = extract<23:16>(v4551)
  t435 = extract<15:8>(v4551)
  t436 = extract<31:24>(v4887)
  t437 = extract<23:16>(v4887)
  t438 = extract<15:8>(v4887)
  t439 = extract<31:0>(v4887)
  t440 = (extract<31:0>(v5368) & 0x1)
  t441 = extract<63:56>(v5371)
  t442 = extract<55:48>(v5371)
  t443 = extract<47:40>(v5371)
  t444 = extract<39:32>(v5371)
  t445 = extract<31:24>(v5370)
  t446 = extract<23:16>(v5370)
  t447 = extract<15:8>(v5370)
  t448 = extract<63:56>(v5442)
  t449 = extract<55:48>(v5442)
  t450 = extract<47:40>(v5442)
  t451 = extract<39:32>(v5442)
  t452 = extract<31:24>(v5442)
  t453 = extract<23:16>(v5442)
  t454 = extract<15:8>(v5442)
  t455 = extract<63:56>(v5534)
  t456 = extract<55:48>(v5534)
  t457 = extract<47:40>(v5534)
  t458 = extract<39:32>(v5534)
  t459 = extract<31:24>(v5534)
  t460 = extract<23:16>(v5534)
  t461 = extract<15:8>(v5534)
  t462 = extract<63:56>(v5530)
  t463 = extract<55:48>(v5530)
  t464 = extract<47:40>(v5530)
  t465 = extract<39:32>(v5530)
  t466 = extract<31:24>(v5530)
  t467 = extract<23:16>(v5530)
  t468 = extract<15:8>(v5530)
  t469 = extract<63:56>(v6193)
  t470 = extract<55:48>(v6193)
  t471 = extract<47:40>(v6193)
  t472 = extract<39:32>(v6193)
  t473 = extract<31:24>(v6193)
  t474 = extract<23:16>(v6193)
  t475 = extract<15:8>(v6193)
  t476 = extract<63:56>(v6210)
  t477 = extract<55:48>(v6210)
  t478 = extract<47:40>(v6210)
  t479 = extract<39:32>(v6210)
  t480 = extract<31:24>(v6210)
  t481 = extract<23:16>(v6210)
  t482 = extract<15:8>(v6210)
  t483 = extract<63:56>(v6269)
  t484 = extract<55:48>(v6269)
  t485 = extract<47:40>(v6269)
  t486 = extract<39:32>(v6269)
  t487 = extract<31:24>(v6269)
  t488 = extract<23:16>(v6269)
  t489 = extract<15:8>(v6269)
  t490 = (v6300 - v6307)
  t491 = extract<63:56>(v6386)
  t492 = extract<55:48>(v6386)
  t493 = extract<47:40>(v6386)
  t494 = extract<39:32>(v6386)
  t495 = extract<31:24>(v6386)
  t496 = extract<23:16>(v6386)
  t497 = extract<15:8>(v6386)
  t498 = extract<63:56>(v6545)
  t499 = extract<55:48>(v6545)
  t500 = extract<47:40>(v6545)
  t501 = extract<39:32>(v6545)
  t502 = extract<31:24>(v6545)
  t503 = extract<23:16>(v6545)
  t504 = extract<15:8>(v6545)
  t505 = extract<63:56>(v6699)
  t506 = extract<55:48>(v6699)
  t507 = extract<47:40>(v6699)
  t508 = extract<39:32>(v6699)
  t509 = extract<31:0>(v6731)
  t510 = (v6733 & 0xecac8e6)
  t511 = (v6736 + v6736)
  t512 = (extract<31:0>(v6792) & 0xd1eb7b6)
  t513 = (v6809 - v6776)
  t514 = (extract<31:0>(v6831) | v6799)
  t515 = (v6776 - v6769)
  t516 = extract<63:56>(v6723)
  t517 = extract<55:48>(v6723)
  t518 = extract<47:40>(v6723)
  t519 = extract<39:32>(v6723)
  t520 = extract<31:24>(v6723)
  t521 = extract<23:16>(v6723)
  t522 = extract<15:8>(v6723)
  t523 = (extract<31:0>(v6785) + zext<?>(v6843))
  t524 = (v6875 - v6833)
  t525 = (v6884 + 0x168f5bdb)
  t526 = extract<63:56>(v6909)
  t527 = extract<55:48>(v6909)
  t528 = extract<47:40>(v6909)
  t529 = extract<39:32>(v6909)
  t530 = extract<31:24>(v6909)
  t531 = extract<23:16>(v6909)
  t532 = extract<15:8>(v6909)
  t533 = extract<63:56>(v7020)
  t534 = extract<55:48>(v7020)
  t535 = extract<47:40>(v7020)
  t536 = extract<39:32>(v7020)
  t537 = extract<31:24>(v7020)
  t538 = extract<23:16>(v7020)
  t539 = extract<15:8>(v7020)
  t540 = extract<31:0>(v7043)
  t541 = (v7052 | 0x1fff)
  t542 = (extract<31:0>(v7043) - v7055)
  t543 = (v7063 + 0x1fff)
  t544 = extract<63:56>(v7106)
  t545 = extract<55:48>(v7106)
  t546 = extract<47:40>(v7106)
  t547 = extract<39:32>(v7106)
  t548 = extract<31:24>(v7106)
  t549 = extract<23:16>(v7106)
  t550 = extract<15:8>(v7106)
  t551 = extract<63:56>(v7125)
  t552 = extract<55:48>(v7125)
  t553 = extract<47:40>(v7125)
  t554 = extract<39:32>(v7125)
  t555 = extract<31:24>(v7125)
  t556 = extract<23:16>(v7125)
  t557 = extract<15:8>(v7125)
  t558 = extract<63:56>(v7185)
  t559 = extract<55:48>(v7185)
  t560 = extract<47:40>(v7185)
  t561 = extract<39:32>(v7185)
  t562 = extract<31:24>(v7185)
  t563 = extract<23:16>(v7185)
  t564 = extract<15:8>(v7185)
  t565 = extract<63:56>(v7317)
  t566 = extract<55:48>(v7317)
  t567 = extract<47:40>(v7317)
  t568 = extract<39:32>(v7317)
  t569 = extract<31:24>(v7317)
  t570 = extract<23:16>(v7317)
  t571 = extract<15:8>(v7317)
  t572 = extract<63:56>(v7518)
  t573 = extract<55:48>(v7518)
  t574 = extract<47:40>(v7518)
  t575 = extract<39:32>(v7518)
  t576 = extract<31:24>(v7518)
  t577 = extract<23:16>(v7518)
  t578 = extract<15:8>(v7518)
  t579 = extract<63:56>(v7611)
  t580 = extract<55:48>(v7611)
  t581 = extract<47:40>(v7611)
  t582 = extract<39:32>(v7611)
  t583 = extract<31:24>(v7611)
  t584 = extract<23:16>(v7611)
  t585 = extract<15:8>(v7611)
  t586 = extract<31:0>(v7805)
  t587 = extract<63:56>(v8052)
  t588 = extract<55:48>(v8052)
  t589 = extract<47:40>(v8052)
  t590 = extract<39:32>(v8052)
  t591 = extract<31:24>(v8052)
  t592 = extract<23:16>(v8052)
  t593 = extract<15:8>(v8052)
  t594 = extract<63:56>(v8089)
  t595 = extract<55:48>(v8089)
  t596 = extract<47:40>(v8089)
  t597 = extract<39:32>(v8089)
  t598 = extract<31:24>(v8089)
  t599 = extract<23:16>(v8089)
  t600 = extract<15:8>(v8089)
  t601 = extract<63:56>(v8144)
  t602 = extract<55:48>(v8144)
  t603 = extract<47:40>(v8144)
  t604 = extract<39:32>(v8144)
  t605 = extract<31:24>(v8144)
  t606 = extract<23:16>(v8144)
  t607 = extract<15:8>(v8144)
  t608 = extract<63:56>(v8207)
  t609 = extract<55:48>(v8207)
  t610 = extract<47:40>(v8207)
  t611 = extract<39:32>(v8207)
  t612 = extract<31:24>(v8207)
  t613 = extract<23:16>(v8207)
  t614 = extract<15:8>(v8207)
  t615 = extract<63:56>(v8430)
  t616 = extract<55:48>(v8430)
  t617 = extract<47:40>(v8430)
  t618 = extract<39:32>(v8430)
  t619 = extract<31:24>(v8430)
  t620 = extract<23:16>(v8430)
  t621 = extract<15:8>(v8430)
  t622 = extract<7:0>(v8708)
  t623 = (0x2 * extract<7:0>(v8708))
  t624 = (0x3 * extract<7:0>(v8708))
  t625 = (0x4 * extract<7:0>(v8708))
  t626 = (0x5 * extract<7:0>(v8708))
  t627 = (0x6 * extract<7:0>(v8708))
  t628 = (0x7 * extract<7:0>(v8708))
  t629 = (0x8 * extract<7:0>(v8708))
  t630 = (0x9 * extract<7:0>(v8708))
  t631 = (0xa * extract<7:0>(v8708))
  t632 = (0xb * extract<7:0>(v8708))
  t633 = (0xc * extract<7:0>(v8708))
  t634 = (0xd * extract<7:0>(v8708))
  t635 = (0xe * extract<7:0>(v8708))
  t636 = (0xf * extract<7:0>(v8708))
  t637 = (0x10 * extract<7:0>(v8708))
  t638 = (0x11 * extract<7:0>(v8708))
  t639 = (0x12 * extract<7:0>(v8708))
  t640 = (0x13 * extract<7:0>(v8708))
  t641 = (0x14 * extract<7:0>(v8708))
  t642 = (0x15 * extract<7:0>(v8708))
  t643 = (0x16 * extract<7:0>(v8708))
  t644 = (0x17 * extract<7:0>(v8708))
  t645 = (0x18 * extract<7:0>(v8708))
  t646 = (0x19 * extract<7:0>(v8708))
  t647 = (0x1a * extract<7:0>(v8708))
  t648 = (0x1b * extract<7:0>(v8708))
  t649 = (0x1c * extract<7:0>(v8708))
  t650 = (0x1d * extract<7:0>(v8708))
  t651 = (0x1e * extract<7:0>(v8708))
  t652 = (0x1f * extract<7:0>(v8708))
  t653 = (0x20 * extract<7:0>(v8708))
  t654 = (0x21 * extract<7:0>(v8708))
  t655 = (0x22 * extract<7:0>(v8708))
  t656 = (0x23 * extract<7:0>(v8708))
  t657 = (0x24 * extract<7:0>(v8708))
  t658 = (0x25 * extract<7:0>(v8708))
  t659 = (0x26 * extract<7:0>(v8708))
  t660 = (0x27 * extract<7:0>(v8708))
  t661 = (0x28 * extract<7:0>(v8708))
  t662 = (0x29 * extract<7:0>(v8708))
  t663 = (0x2a * extract<7:0>(v8708))
  t664 = (0x2b * extract<7:0>(v8708))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423de329: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423343b4: mov rbp, rsp
    rbp = v2770;

    // 0x1423343be: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1423343c6: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1423343ce: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14233440a: mov rcx, rdx
    rcx = v2849;

    // 0x14233442f: imul rdx, rcx
    rdx = v2895;

    // 0x14233443d: mov r8, r10
    r8 = v2794;

    // 0x142334440: xor r8, rdi
    r8 = v2907;

    // 0x142334447: mov rcx, r8
    rcx = v2918;

    // 0x14233444e: mov rax, r8
    rax = v2918;

    // 0x14233445b: mov r15, r9
    r15 = v2792;

    // 0x142334476: mov rdi, r10
    rdi = v2794;

    // 0x142334479: xor rdi, rdx
    rdi = v2987;

    // 0x142334480: mov rcx, rdi
    rcx = v2998;

    // 0x142334487: mov r13, rdi
    r13 = v2998;

    // 0x1423344a5: mov rdi, r10
    rdi = v2794;

    // 0x1423344a8: xor rdi, rdx
    rdi = v3045;

    // 0x1423344af: mov rcx, rdi
    rcx = v3056;

    // 0x1423344b6: mov r8, rdi
    r8 = v3056;

    // 0x1423344fc: mov r9, r14
    r9 = v3141;

    // 0x142334511: or rdx, rcx
    rdx = v3087;

    // 0x142334522: mov rax, r10
    rax = v2794;

    // 0x142334529: mov r11, r10
    r11 = v2794;

    // 0x14233452c: xor r11, r8
    r11 = v3179;

    // 0x142334533: mov rcx, r11
    rcx = v3203;

    // 0x14233453a: mov r10, r11
    r10 = v3203;

    // 0x142334544: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14233454f: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14233455b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142334573: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14233457c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142334588: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142334590: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14233459f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1423345ae: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1423345bd: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1423345cc: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1423345db: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1423345ea: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14233462d: imul rcx, rsi
    rcx = v3455;

    // 0x142334631: mov r8, rsi
    r8 = v3448;

    // 0x142334634: mov r11, qword ptr [rbp - 0x10]
    r11 = v2866;

    // 0x14233463e: mov r13, qword ptr [rbp - 0x30]
    r13 = v2792;

    // 0x142334648: mov r10, qword ptr [rbp - 0x20]
    r10 = v2849;

    // 0x14233464c: imul r15, r10
    r15 = v3473;

    // 0x142334653: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2796;

    // 0x142334690: imul rsi, r8
    rsi = v3560;

    // 0x142334694: mov r15, r11
    r15 = v3463;

    // 0x1423346a3: mov rbx, r10
    rbx = v3499;

    // 0x1423346a6: imul rcx, r10
    rcx = v3576;

    // 0x1423346d2: imul rsi, r8
    rsi = v3644;

    // 0x1423346e2: imul rcx, r10
    rcx = v3658;

    // 0x1423346fa: mov r10, rdi
    r10 = v3513;

    // 0x14233470e: imul rsi, r8
    rsi = v3726;

    // 0x14233471e: imul rcx, rbx
    rcx = v3740;

    // 0x142334749: imul r9, r8
    r9 = v3806;

    // 0x14233475a: imul rcx, rbx
    rcx = v3837;

    // 0x142334788: imul r14, r8
    r14 = v3911;

    // 0x1423347ad: imul r8, rbx
    r8 = v3944;

    // 0x1423347e6: add r9, rcx
    r9 = v4028;

    // 0x1423347f5: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3271;

    // 0x1423347fc: mov r13, rbx
    r13 = v4061;

    // 0x142334802: mov rax, qword ptr [rbp - 0x60]
    rax = v2794;

    // 0x142334806: mov r10, rax
    r10 = v4072;

    // 0x142334813: mov rdi, rbx
    rdi = v4061;

    // 0x142334825: mov rcx, r10
    rcx = v4076;

    // 0x14233482c: mov rdx, rax
    rdx = v4090;

    // 0x142334833: mov r9, rdx
    r9 = v4132;

    // 0x14233483e: mov rsi, rcx
    rsi = v4145;

    // 0x142334845: add rsi, r10
    rsi = v4126;

    // 0x142334848: mov r8, rsi
    r8 = v4158;

    // 0x14233484b: add rsi, r9
    rsi = v4138;

    // 0x14233485e: mov r15, rsi
    r15 = v4168;

    // 0x142334861: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3325;

    // 0x142334868: lea r9, [rsi + r11]
    r9 = v4194;

    // 0x14233486f: add rsi, rsi
    rsi = v4198;

    // 0x142334879: mov r12, r9
    r12 = v4196;

    // 0x14233487c: sub r9, rsi
    r9 = v4196;

    // 0x142334882: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2794;

    // 0x1423348b9: and r12, rcx
    r12 = t1;

    // 0x1423348bc: mov rdi, r11
    rdi = v4194;

    // 0x1423348bf: shr rdi, 0x27
    rdi = t2;

    // 0x1423348c3: mov r13, r14
    r13 = v4185;

    // 0x1423348e2: mov r8, qword ptr [rbp - 0x18]
    r8 = v3284;

    // 0x1423348e6: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3606;

    // 0x1423348fd: shr r11, 0x26
    r11 = t3;

    // 0x14233490a: adc r13d, edi
    r13 = t4;

    // 0x14233490d: add r13d, edx
    r13 = t4;

    // 0x142334910: and r9, rcx
    r9 = t5;

    // 0x142334916: sbb r13d, r14d
    r13 = t4;

    // 0x142334919: shl r13, 0x27
    r13 = t6;

    // 0x14233491d: or r13, r9
    r13 = t7;

    // 0x14233492b: mov rcx, r13
    rcx = v4489;

    // 0x14233492e: sub rcx, rax
    rcx = t8;

    // 0x14233493b: add rdx, rcx
    rdx = t9;

    // 0x14233494b: mov r14, qword ptr [rbp - 0x20]
    r14 = v2849;

    // 0x14233494f: imul rdx, r14
    rdx = v4527;

    // 0x142334953: add rcx, rdx
    rcx = t10;

    // 0x142334967: mov r9, qword ptr [rbp - 0x60]
    r9 = v2794;

    // 0x14233496b: mov rsi, r9
    rsi = v4572;

    // 0x14233496e: xor rsi, rdx
    rsi = v4570;

    // 0x142334975: mov rcx, rsi
    rcx = v4583;

    // 0x14233497c: mov rax, rsi
    rax = v4583;

    // 0x142334993: mov r8, r9
    r8 = v4572;

    // 0x142334996: xor r8, rdi
    r8 = v4619;

    // 0x14233499d: mov rcx, r8
    rcx = v4630;

    // 0x1423349a4: mov rsi, r8
    rsi = v4630;

    // 0x1423349c6: mov r8, r9
    r8 = v4572;

    // 0x1423349c9: mov r10, r9
    r10 = v4572;

    // 0x1423349cc: xor r8, rdi
    r8 = v4681;

    // 0x1423349d3: mov rcx, r8
    rcx = v4694;

    // 0x1423349da: mov r9, r8
    r9 = v4694;

    // 0x142334a12: mov r8, r10
    r8 = v4685;

    // 0x142334a15: xor r8, rsi
    r8 = v4760;

    // 0x142334a1c: mov rcx, r8
    rcx = v4771;

    // 0x142334a23: mov r9, r8
    r9 = v4771;

    // 0x142334a57: mov r8, r10
    r8 = v4685;

    // 0x142334a5a: mov r11, r10
    r11 = v4685;

    // 0x142334a5d: xor r8, rdi
    r8 = v4843;

    // 0x142334a64: mov rcx, r8
    rcx = v4856;

    // 0x142334a6b: mov r9, r8
    r9 = v4856;

    // 0x142334a7f: mov r10, qword ptr [rbp - 0x18]
    r10 = v3284;

    // 0x142334a83: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3686;

    // 0x142334ab3: mov rdi, r11
    rdi = v4847;

    // 0x142334ab6: xor rdi, rax
    rdi = v4935;

    // 0x142334abd: mov rcx, rdi
    rcx = v4946;

    // 0x142334ac4: mov r8, rdi
    r8 = v4946;

    // 0x142334aeb: mov rcx, r8
    rcx = v5004;

    // 0x142334aee: sub rcx, rdx
    rcx = v5026;

    // 0x142334afe: imul rax, qword ptr [rbp - 0x58]
    rax = v5038;

    // 0x142334b03: add rax, rdx
    rax = v5046;

    // 0x142334b10: mov r13, qword ptr [rbp - 0x40]
    r13 = v3297;

    // 0x142334b14: mov rsi, r13
    rsi = v5060;

    // 0x142334b17: xor rsi, rdi
    rsi = t11;

    // 0x142334b1a: imul rsi, rdi
    rsi = t12;

    // 0x142334b1e: mov rcx, rsi
    rcx = v5071;

    // 0x142334b21: shr rcx, 0x3c
    rcx = t13;

    // 0x142334b25: mov rdx, rsi
    rdx = v5071;

    // 0x142334b28: shr rdx, 0x20
    rdx = t14;

    // 0x142334b2c: shr rdx, cl
    rdx = t15;

    // 0x142334b2f: xor rdx, rsi
    rdx = t16;

    // 0x142334b3c: mov r9, r13
    r9 = v5060;

    // 0x142334b3f: xor r9, r8
    r9 = t17;

    // 0x142334b42: imul r9, r8
    r9 = t18;

    // 0x142334b46: mov rcx, r9
    rcx = v5118;

    // 0x142334b49: shr rcx, 0x3c
    rcx = t19;

    // 0x142334b4d: mov rsi, r9
    rsi = v5118;

    // 0x142334b50: shr rsi, 0x20
    rsi = t20;

    // 0x142334b54: shr rsi, cl
    rsi = t21;

    // 0x142334b57: imul rdx, rdi
    rdx = t22;

    // 0x142334b5b: xor rsi, r9
    rsi = t23;

    // 0x142334b5e: imul rsi, r8
    rsi = t24;

    // 0x142334b62: xor rdx, rsi
    rdx = t25;

    // 0x142334b6f: mov r8, r13
    r8 = v5060;

    // 0x142334b72: xor r8, rdi
    r8 = t26;

    // 0x142334b75: imul r8, rdi
    r8 = t27;

    // 0x142334b79: mov rcx, r8
    rcx = v5180;

    // 0x142334b7c: shr rcx, 0x3c
    rcx = t28;

    // 0x142334b80: mov r9, r8
    r9 = v5180;

    // 0x142334b83: shr r9, 0x20
    r9 = t29;

    // 0x142334b87: shr r9, cl
    r9 = t30;

    // 0x142334b94: xor rcx, rdx
    rcx = t31;

    // 0x142334b97: xor r9, r8
    r9 = t32;

    // 0x142334b9a: imul r9, rdi
    r9 = t33;

    // 0x142334b9e: xor r9, rsi
    r9 = t34;

    // 0x142334bab: xor rdi, r9
    rdi = t35;

    // 0x142334bae: or rdi, rcx
    rdi = t36;

    // 0x142334bbb: mov r8, r13
    r8 = v5060;

    // 0x142334bbe: xor r8, rdx
    r8 = t37;

    // 0x142334bc1: imul r8, rdx
    r8 = t38;

    // 0x142334bc5: mov rcx, r8
    rcx = v5263;

    // 0x142334bc8: shr rcx, 0x3c
    rcx = t39;

    // 0x142334bcc: mov r9, r8
    r9 = v5263;

    // 0x142334bcf: shr r9, 0x20
    r9 = t40;

    // 0x142334bd3: shr r9, cl
    r9 = t41;

    // 0x142334bd6: xor r9, r8
    r9 = t42;

    // 0x142334bd9: imul r9, rdx
    r9 = t43;

    // 0x142334bdd: xor r9, rsi
    r9 = t44;

    // 0x142334bea: xor rcx, r9
    rcx = t45;

    // 0x142334bed: mov r9, r14
    r9 = v4545;

    // 0x142334bf3: mov r14, qword ptr [rbp - 0x50]
    r14 = v2796;

    // 0x142334c0f: imul rdx, r8
    rdx = v5334;

    // 0x142334c13: or rcx, rdi
    rcx = t46;

    // 0x142334c1b: sete cl
    rcx = t47;

    // 0x142334c1e: and ecx, r9d
    rcx = t48;

    // 0x142334c21: mov rbx, rcx
    rbx = v5371;

    // 0x142334c32: mov r8, r13
    r8 = v5060;

    // 0x142334c35: xor r8, rdi
    r8 = t49;

    // 0x142334c38: imul r8, rdi
    r8 = t50;

    // 0x142334c3c: mov rcx, r8
    rcx = v5402;

    // 0x142334c3f: shr rcx, 0x3c
    rcx = t51;

    // 0x142334c43: mov r9, r8
    r9 = v5402;

    // 0x142334c46: shr r9, 0x20
    r9 = t52;

    // 0x142334c4a: shr r9, cl
    r9 = t53;

    // 0x142334c4d: xor r9, r8
    r9 = t54;

    // 0x142334c50: imul r9, rdi
    r9 = t55;

    // 0x142334c54: xor r9, rsi
    r9 = t56;

    // 0x142334c5e: mov rcx, r9
    rcx = v5442;

    // 0x142334c61: sub rcx, rax
    rcx = t57;

    // 0x142334c64: sub rcx, rdx
    rcx = t58;

    // 0x142334c71: add r10, rcx
    r10 = t59;

    // 0x142334c82: mov r9, rdi
    r9 = v5488;

    // 0x142334c85: xor r9, r8
    r9 = v5490;

    // 0x142334c8c: mov rcx, r9
    rcx = v5501;

    // 0x142334c93: mov rsi, r9
    rsi = v5501;

    // 0x142334c9d: imul r10, rbx
    r10 = t60;

    // 0x142334ca1: lea rcx, [rdx + r10]
    rcx = t61;

    // 0x142334cad: add rcx, rax
    rcx = t62;

    // 0x142334cba: sub r15, rcx
    r15 = t63;

    // 0x142334cce: mov r9, rdi
    r9 = v5488;

    // 0x142334cd1: xor r9, r8
    r9 = v5587;

    // 0x142334cd8: mov rcx, r9
    rcx = v5598;

    // 0x142334cdf: mov r11, r9
    r11 = v5598;

    // 0x142334d0a: mov r11, rdi
    r11 = v5488;

    // 0x142334d0d: xor r11, r9
    r11 = v5654;

    // 0x142334d14: mov rcx, r11
    rcx = v5665;

    // 0x142334d1b: mov rbx, r11
    rbx = v5665;

    // 0x142334d3c: mov r12, qword ptr [rbp - 0x10]
    r12 = v3973;

    // 0x142334d52: or rcx, r8
    rcx = v5647;

    // 0x142334d62: mov r9, rdi
    r9 = v5488;

    // 0x142334d65: xor r9, r8
    r9 = v5758;

    // 0x142334d6c: mov rcx, r9
    rcx = v5769;

    // 0x142334d73: mov r11, r9
    r11 = v5769;

    // 0x142334da7: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3351;

    // 0x142334dae: shl r8, 8
    r8 = t64;

    // 0x142334db2: or r8, rdi
    r8 = v5848;

    // 0x142334dbf: xor rdi, r9
    rdi = v5862;

    // 0x142334dc6: mov rcx, rdi
    rcx = v5871;

    // 0x142334dcd: mov r11, rdi
    r11 = v5871;

    // 0x142334de8: mov rcx, r11
    rcx = v5911;

    // 0x142334df1: sub rcx, r10
    rcx = t65;

    // 0x142334df4: sub rcx, r15
    rcx = v5947;

    // 0x142334e01: add rsi, rcx
    rsi = t66;

    // 0x142334e0e: and rdi, r8
    rdi = t67;

    // 0x142334e1b: mov r14, rdi
    r14 = v5975;

    // 0x142334e1e: xor r14, r11
    r14 = t68;

    // 0x142334e21: imul r14, r11
    r14 = t69;

    // 0x142334e25: mov rcx, r14
    rcx = v5993;

    // 0x142334e28: shr rcx, 0x3c
    rcx = t70;

    // 0x142334e2c: mov r9, r14
    r9 = v5993;

    // 0x142334e2f: shr r9, 0x20
    r9 = t71;

    // 0x142334e33: shr r9, cl
    r9 = t72;

    // 0x142334e40: mov r12, rdi
    r12 = v5975;

    // 0x142334e43: xor r12, rbx
    r12 = t73;

    // 0x142334e46: imul r12, rbx
    r12 = t74;

    // 0x142334e4a: mov rcx, r12
    rcx = v6033;

    // 0x142334e4d: shr rcx, 0x3c
    rcx = t75;

    // 0x142334e51: mov r8, r12
    r8 = v6033;

    // 0x142334e54: shr r8, 0x20
    r8 = t76;

    // 0x142334e58: shr r8, cl
    r8 = t77;

    // 0x142334e5b: xor r9, r14
    r9 = t78;

    // 0x142334e5e: imul r9, r11
    r9 = t79;

    // 0x142334e62: xor r8, r12
    r8 = t80;

    // 0x142334e65: imul r8, rbx
    r8 = t81;

    // 0x142334e69: xor r9, r8
    r9 = t82;

    // 0x142334e76: xor r11, r9
    r11 = t83;

    // 0x142334e83: mov rbx, rdi
    rbx = v5975;

    // 0x142334e86: xor rbx, r9
    rbx = t84;

    // 0x142334e89: imul rbx, r9
    rbx = t85;

    // 0x142334e8d: mov rcx, rbx
    rcx = v6111;

    // 0x142334e90: shr rcx, 0x3c
    rcx = t86;

    // 0x142334e94: mov r14, rbx
    r14 = v6111;

    // 0x142334e97: shr r14, 0x20
    r14 = t87;

    // 0x142334e9b: shr r14, cl
    r14 = t88;

    // 0x142334e9e: xor r14, rbx
    r14 = t89;

    // 0x142334ea1: imul r14, r9
    r14 = t90;

    // 0x142334ea5: xor r14, r8
    r14 = t91;

    // 0x142334eb2: xor rcx, r14
    rcx = t92;

    // 0x142334ebd: or rcx, r11
    rcx = t93;

    // 0x142334eca: mov r9, qword ptr [rbp - 0x38]
    r9 = v3768;

    // 0x142334ece: mov rcx, qword ptr [rcx + r9]
    rcx = v4887;

    // 0x142334ee0: mov r9, qword ptr [rbp - 0x98]
    r9 = v3865;

    // 0x142334ee7: mov rcx, qword ptr [rcx + r9]
    rcx = v4887;

    // 0x142334eef: sete bl
    rbx = t94;

    // 0x142334efc: mov r11, rdi
    r11 = v5975;

    // 0x142334eff: xor r11, r9
    r11 = t95;

    // 0x142334f02: imul r11, r9
    r11 = t96;

    // 0x142334f06: mov rcx, r11
    rcx = v6236;

    // 0x142334f09: shr rcx, 0x3c
    rcx = t97;

    // 0x142334f0d: mov r14, r11
    r14 = v6236;

    // 0x142334f10: shr r14, 0x20
    r14 = t98;

    // 0x142334f14: shr r14, cl
    r14 = t99;

    // 0x142334f21: mov r12, qword ptr [rbp - 0x90]
    r12 = v4040;

    // 0x142334f28: mov r10, qword ptr [rbp - 0x88]
    r10 = v4551;

    // 0x142334f33: and bl, byte ptr [rbp - 0x10]
    rbx = t100;

    // 0x142334f36: xor r14, r11
    r14 = t101;

    // 0x142334f39: imul r14, r9
    r14 = t102;

    // 0x142334f3d: xor r14, r8
    r14 = t103;

    // 0x142334f50: sete r9b
    r9 = t104;

    // 0x142334f54: mov r11, r9
    r11 = v6324;

    // 0x142334f61: xor rdi, r9
    rdi = t105;

    // 0x142334f64: imul rdi, r9
    rdi = t106;

    // 0x142334f68: mov rcx, rdi
    rcx = v6337;

    // 0x142334f6b: shr rcx, 0x3c
    rcx = t107;

    // 0x142334f6f: mov r14, rdi
    r14 = v6337;

    // 0x142334f72: shr r14, 0x20
    r14 = t108;

    // 0x142334f76: shr r14, cl
    r14 = t109;

    // 0x142334f7f: xor r14, rdi
    r14 = t110;

    // 0x142334f82: imul r14, r9
    r14 = t111;

    // 0x142334f86: xor r14, r8
    r14 = t112;

    // 0x142334f90: mov rcx, r14
    rcx = v6386;

    // 0x142334f93: sub rcx, rax
    rcx = t113;

    // 0x142334f96: sub rcx, rdx
    rcx = t114;

    // 0x142334f99: sub rcx, qword ptr [rbp - 0x70]
    rcx = t115;

    // 0x142334f9d: sub rcx, r15
    rcx = v6422;

    // 0x142334fa0: sub rcx, rsi
    rcx = v6430;

    // 0x142334fad: add rdx, rcx
    rdx = t116;

    // 0x142334fb7: add rax, qword ptr [rbp - 0x78]
    rax = t117;

    // 0x142334fbb: add rax, r15
    rax = v6464;

    // 0x142334fbe: add rax, rsi
    rax = v6472;

    // 0x142334fcb: add r9, rax
    r9 = t118;

    // 0x142334fd2: mov r10, r11
    r10 = v6368;

    // 0x142334fd9: mov r11, qword ptr [rbp - 0x50]
    r11 = v2796;

    // 0x142334fe6: mov r15, qword ptr [rbp - 0x68]
    r15 = v6193;

    // 0x142334fea: mov rax, r15
    rax = v6534;

    // 0x142334fed: shr rax, cl
    rax = t119;

    // 0x142334ff0: add r9, rdx
    r9 = v6490;

    // 0x142334ffa: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3245;

    // 0x142335001: sub rdx, rax
    rdx = t120;

    // 0x142335004: mov r12, qword ptr [rbp - 0x28]
    r12 = v4975;

    // 0x142335008: or r12, qword ptr [rbp - 0x58]
    r12 = v3461;

    // 0x14233500c: mov rcx, rdx
    rcx = v6566;

    // 0x14233500f: mov rbx, rdx
    rbx = v6566;

    // 0x142335012: imul rcx, r12
    rcx = v6583;

    // 0x142335027: sub rdx, rax
    rdx = t121;

    // 0x14233502a: sub rdx, rcx
    rdx = t122;

    // 0x142335037: add rsi, rdx
    rsi = t123;

    // 0x14233503a: add rax, rcx
    rax = t124;

    // 0x14233503d: sub rbx, rcx
    rbx = t125;

    // 0x142335040: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5342;

    // 0x142335044: imul rsi, rcx
    rsi = v6626;

    // 0x142335048: add rax, rsi
    rax = t126;

    // 0x14233504b: sub rbx, rsi
    rbx = t127;

    // 0x14233504e: or r10, r13
    r10 = v5839;

    // 0x142335058: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5732;

    // 0x14233505c: or rdx, qword ptr [rbp - 0x18]
    rdx = v5371;

    // 0x142335060: or rdx, r10
    rdx = v6692;

    // 0x142335063: imul rbx, rdx
    rbx = t128;

    // 0x142335067: mov r13, rdx
    r13 = v6699;

    // 0x142335071: add rbx, rax
    rbx = t129;

    // 0x142335074: mov r8, qword ptr [rbp - 0x40]
    r8 = v3297;

    // 0x142335078: mov eax, r8d
    rax = t130;

    // 0x14233507b: and eax, 0xecac8e6
    rax = t131;

    // 0x142335080: add eax, eax
    rax = t132;

    // 0x142335082: lea rdx, [r8 + 0xecac8e6]
    rdx = t133;

    // 0x142335089: mov rsi, rdx
    rsi = v6753;

    // 0x14233508c: sub rdx, rax
    rdx = t134;

    // 0x142335099: mov rdi, r8
    rdi = v6731;

    // 0x14233509c: and rdi, r10
    rdi = t135;

    // 0x14233509f: and rsi, r10
    rsi = t136;

    // 0x1423350a2: mov rax, r8
    rax = v6731;

    // 0x1423350a5: shr rax, 0x23
    rax = t137;

    // 0x1423350a9: shr r8, 0x22
    r8 = t138;

    // 0x1423350ad: and r8d, 0xd1eb7b6
    r8 = t139;

    // 0x1423350b4: mov r14, r8
    r14 = v6800;

    // 0x1423350b7: and rdx, r10
    rdx = t140;

    // 0x1423350c0: seta r8b
    r8 = t141;

    // 0x1423350c4: or r8d, r14d
    r8 = t142;

    // 0x1423350ca: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2673;

    // 0x1423350d8: mov r9, rsi
    r9 = v6849;

    // 0x1423350db: adc eax, 0
    rax = t143;

    // 0x1423350de: sub eax, r8d
    rax = t144;

    // 0x1423350e1: add eax, 0x168f5bdb
    rax = t145;

    // 0x1423350e6: shl rax, 0x23
    rax = t146;

    // 0x1423350ea: or rax, rdx
    rax = t147;

    // 0x1423350ed: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3258;

    // 0x1423350f4: sub r8, rax
    r8 = t148;

    // 0x1423350fb: mov rdx, r12
    rdx = v6576;

    // 0x1423350fe: imul rdx, r8
    rdx = v6918;

    // 0x14233510f: sub rsi, rax
    rsi = t149;

    // 0x142335112: sub rsi, rdx
    rsi = t150;

    // 0x14233511f: add rdi, rsi
    rdi = t151;

    // 0x142335122: mov rsi, r8
    rsi = v6918;

    // 0x142335128: add rdx, rax
    rdx = t152;

    // 0x14233512b: imul rdi, rcx
    rdi = v6970;

    // 0x14233512f: add rdx, rdi
    rdx = t153;

    // 0x142335132: sub rsi, rdi
    rsi = t154;

    // 0x142335135: imul rsi, r13
    rsi = t155;

    // 0x142335139: add rsi, rdx
    rsi = t156;

    // 0x142335140: mov r14, r9
    r14 = v6873;

    // 0x142335143: mov rdx, r15
    rdx = v6534;

    // 0x142335146: shr rdx, 0x23
    rdx = t157;

    // 0x14233514f: mov edi, edx
    rdi = t158;

    // 0x142335151: or edi, esi
    rdi = t159;

    // 0x142335153: sub edx, edi
    rdx = t160;

    // 0x142335155: add edx, esi
    rdx = t161;

    // 0x142335157: and r15, r10
    r15 = t162;

    // 0x14233515a: shl rdx, 0x23
    rdx = t163;

    // 0x14233515e: or r15, rdx
    r15 = t164;

    // 0x142335161: mov rax, qword ptr [rbp - 0xd0]
    rax = v3390;

    // 0x142335168: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6210;

    // 0x14233516c: sub rax, rdx
    rax = t165;

    // 0x142335176: imul r12, rax
    r12 = v7106;

    // 0x14233518e: sub rax, rdx
    rax = t166;

    // 0x142335191: sub rax, r12
    rax = t167;

    // 0x14233519e: add rdx, rax
    rdx = t168;

    // 0x1423351a1: mov rax, qword ptr [rbp - 0xc8]
    rax = v3312;

    // 0x1423351a8: sub rax, r15
    rax = t169;

    // 0x1423351ab: imul rdx, rcx
    rdx = v7167;

    // 0x1423351c0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4975;

    // 0x1423351d2: add rdi, r13
    rdi = v7208;

    // 0x1423351d5: mov r9, qword ptr [rbp - 0x58]
    r9 = v3461;

    // 0x1423351d9: imul rdi, r9
    rdi = v7210;

    // 0x1423351f1: mov rdi, rcx
    rdi = v6650;

    // 0x1423351f4: imul r8, rcx
    r8 = v7245;

    // 0x1423351fc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5732;

    // 0x142335200: or rdi, rcx
    rdi = v7253;

    // 0x142335203: mov rbx, rdi
    rbx = v7272;

    // 0x142335209: or rbx, rdx
    rbx = v7281;

    // 0x14233520c: mov r8, qword ptr [rbp - 0x18]
    r8 = v5371;

    // 0x142335210: or rbx, r8
    rbx = t170;

    // 0x142335213: mov r10, qword ptr [rbp - 0x88]
    r10 = v6672;

    // 0x14233521a: or rbx, r10
    rbx = v7297;

    // 0x14233521d: imul rax, rbx
    rax = t171;

    // 0x142335221: add rax, r15
    rax = t172;

    // 0x142335224: mov r9, r14
    r9 = v7039;

    // 0x142335238: mov rsi, r11
    rsi = v6515;

    // 0x142335288: or rsi, r8
    rsi = v7295;

    // 0x14233528b: mov r12, qword ptr [rbp - 0x60]
    r12 = v2794;

    // 0x14233528f: mov r11, r12
    r11 = v7432;

    // 0x142335292: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4489;

    // 0x142335299: sub r11, r8
    r11 = t173;

    // 0x14233529c: imul rsi, r11
    rsi = t174;

    // 0x1423352a4: sub rdx, r8
    rdx = t175;

    // 0x1423352a7: sub rdx, rsi
    rdx = t176;

    // 0x1423352b4: add r15, rdx
    r15 = t177;

    // 0x1423352b7: lea rdx, [rsi + r8]
    rdx = t178;

    // 0x1423352bb: sub r11, rsi
    r11 = t179;

    // 0x1423352c2: add rdx, r15
    rdx = v7484;

    // 0x1423352c5: sub r11, r15
    r11 = v7486;

    // 0x1423352cc: add r11, rdx
    r11 = v7498;

    // 0x1423352d6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3338;

    // 0x1423352dd: sub rcx, rax
    rcx = t180;

    // 0x1423352ea: add rdx, rcx
    rdx = t181;

    // 0x1423352fa: imul rdx, rbx
    rdx = t182;

    // 0x142335308: mov r11, r12
    r11 = v7432;

    // 0x14233530b: xor r11, rax
    r11 = v7571;

    // 0x142335312: mov rcx, r11
    rcx = v7582;

    // 0x142335319: mov r15, r11
    r15 = v7582;

    // 0x142335323: add rsi, rdx
    rsi = t183;

    // 0x14233533e: mov rsi, r12
    rsi = v7432;

    // 0x142335341: xor rsi, rax
    rsi = v7641;

    // 0x142335348: mov rcx, rsi
    rcx = v7652;

    // 0x14233534f: mov rdx, rsi
    rdx = v7652;

    // 0x142335356: shr rdx, cl
    rdx = v7667;

    // 0x142335370: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3351;

    // 0x142335377: mov r10, r8
    r10 = v7708;

    // 0x14233537a: sub r10, r14
    r10 = t184;

    // 0x142335387: add r10, r15
    r10 = t185;

    // 0x142335394: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4975;

    // 0x1423353ae: add r14, rcx
    r14 = v7360;

    // 0x1423353c1: imul rdx, qword ptr [rbp - 0x58]
    rdx = v7766;

    // 0x1423353c6: add rcx, rdx
    rcx = v7774;

    // 0x1423353c9: sub r10, rcx
    r10 = t186;

    // 0x1423353cc: or rdi, qword ptr [rbp - 0x18]
    rdi = t187;

    // 0x1423353d0: imul r10, rdi
    r10 = t188;

    // 0x1423353d4: mov rcx, r8
    rcx = v7708;

    // 0x1423353d7: imul rax, r8
    rax = t189;

    // 0x1423353db: mov r9d, ecx
    r9 = t190;

    // 0x1423353de: sub rax, r14
    rax = t191;

    // 0x1423353e1: sub rax, rdx
    rax = t192;

    // 0x1423353e4: sub rax, r10
    rax = t193;

    // 0x1423353f1: mov rdi, r9
    rdi = v7812;

    // 0x1423353f4: xor rdi, r12
    rdi = t194;

    // 0x1423353f7: imul rdi, r12
    rdi = t195;

    // 0x1423353fb: mov rcx, rdi
    rcx = v7849;

    // 0x1423353fe: shr rcx, 0x3c
    rcx = t196;

    // 0x142335402: mov rsi, rdi
    rsi = v7849;

    // 0x142335405: shr rsi, 0x20
    rsi = t197;

    // 0x142335409: shr rsi, cl
    rsi = t198;

    // 0x14233540c: add rax, r15
    rax = t199;

    // 0x142335419: xor r9, r15
    r9 = t200;

    // 0x14233541c: imul r9, r15
    r9 = t201;

    // 0x142335420: mov rcx, r9
    rcx = v7895;

    // 0x142335423: shr rcx, 0x3c
    rcx = t202;

    // 0x142335427: mov r8, r9
    r8 = v7895;

    // 0x14233542a: shr r8, 0x20
    r8 = t203;

    // 0x14233542e: shr r8, cl
    r8 = t204;

    // 0x142335431: xor rsi, rdi
    rsi = t205;

    // 0x142335434: imul rsi, r12
    rsi = t206;

    // 0x142335438: xor r8, r9
    r8 = t207;

    // 0x14233543b: imul r8, r15
    r8 = t208;

    // 0x14233543f: xor r8, rsi
    r8 = t209;

    // 0x14233544c: xor rcx, r8
    rcx = t210;

    // 0x142335459: imul rsi, rcx
    rsi = t211;

    // 0x142335462: sub rsi, r14
    rsi = t212;

    // 0x142335465: sub rsi, rdx
    rsi = t213;

    // 0x142335468: sub rsi, r10
    rsi = t214;

    // 0x14233546b: sub rsi, rax
    rsi = v7988;

    // 0x142335478: add rcx, rsi
    rcx = t215;

    // 0x14233547e: add rdx, r10
    rdx = t216;

    // 0x142335481: add rdx, rax
    rdx = v8022;

    // 0x14233548e: add rax, rdx
    rax = t217;

    // 0x142335496: add rax, rcx
    rax = v8040;

    // 0x142335499: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x1423354a8: mov rax, qword ptr [rbp - 0x100]
    rax = v3364;

    // 0x1423354af: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6909;

    // 0x1423354b3: sub rax, rcx
    rax = t218;

    // 0x1423354b6: imul rax, rbx
    rax = t219;

    // 0x1423354ba: add rax, rcx
    rax = t220;

    // 0x1423354c5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3377;

    // 0x1423354cc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7369;

    // 0x1423354d0: sub rcx, rdx
    rcx = t221;

    // 0x1423354dd: add rax, rcx
    rax = t222;

    // 0x1423354e0: imul rax, rbx
    rax = t223;

    // 0x1423354f1: add rcx, rax
    rcx = t224;

    // 0x1423354fc: mov rax, qword ptr [rbp - 0x38]
    rax = v6210;

    // 0x142335500: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7125;

    // 0x142335507: add rax, rdx
    rax = t225;

    // 0x14233550a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7106;

    // 0x142335511: sub rcx, rdx
    rcx = t226;

    // 0x142335514: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7185;

    // 0x14233551b: add rax, rdx
    rax = t227;

    // 0x14233551e: sub rcx, rdx
    rcx = t228;

    // 0x142335521: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t229;

    // 0x142335529: add rcx, rax
    rcx = t230;

    // 0x142335534: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5004;

    // 0x14233553b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5442;

    // 0x142335542: sub rcx, r9
    rcx = t231;

    // 0x14233554f: add rax, rcx
    rax = t232;

    // 0x142335560: mov r15, qword ptr [rbp - 0x18]
    r15 = v5371;

    // 0x142335564: imul rax, r15
    rax = t233;

    // 0x142335568: lea rsi, [r9 + rax]
    rsi = t234;

    // 0x14233556c: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3232;

    // 0x142335576: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2792;

    // 0x14233557a: mov r14, qword ptr [rbp - 0x98]
    r14 = v6386;

    // 0x142335581: sub r14, rdi
    r14 = t235;

    // 0x142335584: lea rdx, [rsi + r8]
    rdx = t236;

    // 0x14233558b: add r11, rdi
    r11 = v8276;

    // 0x14233558e: sub rdi, rdx
    rdi = t237;

    // 0x142335591: add rcx, rdi
    rcx = t238;

    // 0x142335594: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5911;

    // 0x14233559b: sub rdi, rsi
    rdi = t239;

    // 0x14233559e: mov r10, qword ptr [rbp - 0x20]
    r10 = v5732;

    // 0x1423355a6: sub rdi, rcx
    rdi = v8324;

    // 0x1423355b3: add rsi, rdi
    rsi = t240;

    // 0x1423355b6: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5839;

    // 0x1423355be: add rdx, rcx
    rdx = v8288;

    // 0x1423355c1: add rdx, rsi
    rdx = v8362;

    // 0x1423355ce: sub rdi, rdx
    rdi = t241;

    // 0x1423355d1: mov rdx, r9
    rdx = v8268;

    // 0x1423355d4: add rdx, rax
    rdx = t242;

    // 0x1423355d7: add rdx, rcx
    rdx = v8390;

    // 0x1423355da: add rdx, rsi
    rdx = v8398;

    // 0x1423355e7: add rax, rdx
    rax = t243;

    // 0x1423355ea: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6368;

    // 0x1423355f2: add rax, rdi
    rax = v8416;

    // 0x142335607: add rax, r14
    rax = t244;

    // 0x14233561b: add rcx, rax
    rcx = v8461;

    // 0x142335626: mov r8, qword ptr [rbp - 0x70]
    r8 = v7255;

    // 0x14233563a: imul rax, r15
    rax = t245;

    // 0x14233563e: sub r13, rax
    r13 = t246;

    // 0x14233564b: add rcx, r13
    rcx = t247;

    // 0x142335652: sub r13, rcx
    r13 = v8516;

    // 0x14233565f: add rdx, r13
    rdx = t248;

    // 0x142335666: sub r13, rdx
    r13 = v8538;

    // 0x142335669: mov rdi, rdx
    rdi = v8556;

    // 0x142335676: add rdx, r13
    rdx = t249;

    // 0x142335684: add r11, rax
    r11 = t250;

    // 0x142335687: add r11, rcx
    r11 = v8600;

    // 0x14233568a: add r11, rdi
    r11 = v8608;

    // 0x14233568d: add r11, rdx
    r11 = v8616;

    // 0x14233569a: add rax, r11
    rax = t251;

    // 0x14233569d: add rax, qword ptr [rbp - 0x90]
    rax = t252;

    // 0x1423356ab: pop rbp
    rbp = v2057;

    // 0x14044bcd9: mov rsp, r12
    rsp = v8060;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6723;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7020;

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
    r9 = v7317;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7518;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7611;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8052;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8089;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8144;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8207;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044bce9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t253;
    *(uint8_t*)0x7fff001fee4e = t254;
    *(uint8_t*)0x7fff001fee4d = t255;
    *(uint8_t*)0x7fff001fee4c = t256;
    *(uint8_t*)0x7fff001fee4b = t257;
    *(uint8_t*)0x7fff001fee4a = t258;
    *(uint8_t*)0x7fff001fee49 = t259;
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
    *(uint8_t*)0x7fff001fee77 = t260;
    *(uint8_t*)0x7fff001fee76 = t261;
    *(uint8_t*)0x7fff001fee75 = t262;
    *(uint8_t*)0x7fff001fee74 = t263;
    *(uint8_t*)0x7fff001fee73 = t264;
    *(uint8_t*)0x7fff001fee72 = t265;
    *(uint8_t*)0x7fff001fee71 = t266;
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
    *(uint8_t*)0x7fff001fee97 = t267;
    *(uint8_t*)0x7fff001fee96 = t268;
    *(uint8_t*)0x7fff001fee95 = t269;
    *(uint8_t*)0x7fff001fee94 = t270;
    *(uint8_t*)0x7fff001fee93 = t271;
    *(uint8_t*)0x7fff001fee92 = t272;
    *(uint8_t*)0x7fff001fee91 = t273;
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
    *(uint8_t*)0x7fff001feecf = t274;
    *(uint8_t*)0x7fff001feece = t275;
    *(uint8_t*)0x7fff001feecd = t276;
    *(uint8_t*)0x7fff001feecc = t277;
    *(uint8_t*)0x7fff001feecb = t278;
    *(uint8_t*)0x7fff001feeca = t279;
    *(uint8_t*)0x7fff001feec9 = t280;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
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
    *(uint8_t*)0x7fff001fef2f = t288;
    *(uint8_t*)0x7fff001fef2e = t289;
    *(uint8_t*)0x7fff001fef2d = t290;
    *(uint8_t*)0x7fff001fef2c = t291;
    *(uint8_t*)0x7fff001fef2b = t292;
    *(uint8_t*)0x7fff001fef2a = t293;
    *(uint8_t*)0x7fff001fef29 = t294;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t295;
    *(uint8_t*)0x7fff001fef3e = t296;
    *(uint8_t*)0x7fff001fef3d = t297;
    *(uint8_t*)0x7fff001fef3c = t298;
    *(uint8_t*)0x7fff001fef3b = t299;
    *(uint8_t*)0x7fff001fef3a = t300;
    *(uint8_t*)0x7fff001fef39 = t301;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t302;
    *(uint8_t*)0x7fff001fef46 = t303;
    *(uint8_t*)0x7fff001fef45 = t304;
    *(uint8_t*)0x7fff001fef44 = t305;
    *(uint8_t*)0x7fff001fef43 = t306;
    *(uint8_t*)0x7fff001fef42 = t307;
    *(uint8_t*)0x7fff001fef41 = t308;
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
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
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
    *(uint8_t*)0x7fff001fef97 = t316;
    *(uint8_t*)0x7fff001fef96 = t317;
    *(uint8_t*)0x7fff001fef95 = t318;
    *(uint8_t*)0x7fff001fef94 = t319;
    *(uint8_t*)0x7fff001fef93 = t320;
    *(uint8_t*)0x7fff001fef92 = t321;
    *(uint8_t*)0x7fff001fef91 = t322;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t323;
    *(uint8_t*)0x7fff001fef9e = t324;
    *(uint8_t*)0x7fff001fef9d = t325;
    *(uint8_t*)0x7fff001fef9c = t326;
    *(uint8_t*)0x7fff001fef9b = t327;
    *(uint8_t*)0x7fff001fef9a = t328;
    *(uint8_t*)0x7fff001fef99 = t329;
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
    *(uint8_t*)0x7fff001fefb7 = t330;
    *(uint8_t*)0x7fff001fefb6 = t331;
    *(uint8_t*)0x7fff001fefb5 = t332;
    *(uint8_t*)0x7fff001fefb4 = t333;
    *(uint8_t*)0x7fff001fefb3 = t334;
    *(uint8_t*)0x7fff001fefb2 = t335;
    *(uint8_t*)0x7fff001fefb1 = t336;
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

    // 0x14044e4b4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423de33a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423de34b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423343b3: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423343ed: cmp r11, rax
    *(bytes<0>*)<sym> = 0x445467b386a1e9cd;

    // 0x1423343f0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142334400: cmp r11, rax
    *(bytes<0>*)<sym> = 0x445467b386a1e9ce;

    // 0x142334403: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x7f;
    *(uint8_t*)0x7fff001fede6 = 0x23;
    *(uint8_t*)0x7fff001fede5 = 0xd3;
    *(uint8_t*)0x7fff001fede4 = 0x9e;
    *(uint8_t*)0x7fff001fede3 = 0xc2;
    *(uint8_t*)0x7fff001fede2 = 0xfa;
    *(uint8_t*)0x7fff001fede1 = 0xcd;
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x14233440d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2849;

    // 0x14233441b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x14233445e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1423344d7: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3034;

    // 0x142334525: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x142334548: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x2d;
    *(uint8_t*)0x7fff001fed4e = 0x45;
    *(uint8_t*)0x7fff001fed4d = 0x6;
    *(uint8_t*)0x7fff001fed4c = 0x15;
    *(uint8_t*)0x7fff001fed4b = 0xdf;
    *(uint8_t*)0x7fff001fed4a = 0xf2;
    *(uint8_t*)0x7fff001fed49 = 0xf3;
    *(uint64_t*)0x7fff001fed48 = v3232;

    // 0x142334554: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t337;
    *(uint8_t*)0x7fff001fed96 = t338;
    *(uint8_t*)0x7fff001fed95 = t339;
    *(uint8_t*)0x7fff001fed94 = t340;
    *(uint8_t*)0x7fff001fed93 = t341;
    *(uint8_t*)0x7fff001fed92 = t342;
    *(uint8_t*)0x7fff001fed91 = t343;
    *(uint64_t*)0x7fff001fed90 = v3245;

    // 0x142334560: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t344;
    *(uint8_t*)0x7fff001fed86 = t345;
    *(uint8_t*)0x7fff001fed85 = t346;
    *(uint8_t*)0x7fff001fed84 = t347;
    *(uint8_t*)0x7fff001fed83 = t348;
    *(uint8_t*)0x7fff001fed82 = t349;
    *(uint8_t*)0x7fff001fed81 = t350;
    *(uint64_t*)0x7fff001fed80 = v3258;

    // 0x14233456c: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3271;

    // 0x142334578: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t351;
    *(uint8_t*)0x7fff001fee1e = t352;
    *(uint8_t*)0x7fff001fee1d = t353;
    *(uint8_t*)0x7fff001fee1c = t354;
    *(uint8_t*)0x7fff001fee1b = t355;
    *(uint8_t*)0x7fff001fee1a = t356;
    *(uint8_t*)0x7fff001fee19 = t357;
    *(uint64_t*)0x7fff001fee18 = v3284;

    // 0x142334584: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t358;
    *(uint8_t*)0x7fff001fedf6 = t359;
    *(uint8_t*)0x7fff001fedf5 = t360;
    *(uint8_t*)0x7fff001fedf4 = t361;
    *(uint8_t*)0x7fff001fedf3 = t362;
    *(uint8_t*)0x7fff001fedf2 = t363;
    *(uint8_t*)0x7fff001fedf1 = t364;
    *(uint64_t*)0x7fff001fedf0 = v3297;

    // 0x142334598: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t365;
    *(uint8_t*)0x7fff001fed6e = t366;
    *(uint8_t*)0x7fff001fed6d = t367;
    *(uint8_t*)0x7fff001fed6c = t368;
    *(uint8_t*)0x7fff001fed6b = t369;
    *(uint8_t*)0x7fff001fed6a = t370;
    *(uint8_t*)0x7fff001fed69 = t371;
    *(uint64_t*)0x7fff001fed68 = v3312;

    // 0x1423345a7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t372;
    *(uint8_t*)0x7fff001fed76 = t373;
    *(uint8_t*)0x7fff001fed75 = t374;
    *(uint8_t*)0x7fff001fed74 = t375;
    *(uint8_t*)0x7fff001fed73 = t376;
    *(uint8_t*)0x7fff001fed72 = t377;
    *(uint8_t*)0x7fff001fed71 = t378;
    *(uint64_t*)0x7fff001fed70 = v3325;

    // 0x1423345b6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t379;
    *(uint8_t*)0x7fff001fed3e = t380;
    *(uint8_t*)0x7fff001fed3d = t381;
    *(uint8_t*)0x7fff001fed3c = t382;
    *(uint8_t*)0x7fff001fed3b = t383;
    *(uint8_t*)0x7fff001fed3a = t384;
    *(uint8_t*)0x7fff001fed39 = t385;
    *(uint64_t*)0x7fff001fed38 = v3338;

    // 0x1423345c5: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t386;
    *(uint8_t*)0x7fff001fed56 = t387;
    *(uint8_t*)0x7fff001fed55 = t388;
    *(uint8_t*)0x7fff001fed54 = t389;
    *(uint8_t*)0x7fff001fed53 = t390;
    *(uint8_t*)0x7fff001fed52 = t391;
    *(uint8_t*)0x7fff001fed51 = t392;
    *(uint64_t*)0x7fff001fed50 = v3351;

    // 0x1423345d4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t393;
    *(uint8_t*)0x7fff001fed36 = t394;
    *(uint8_t*)0x7fff001fed35 = t395;
    *(uint8_t*)0x7fff001fed34 = t396;
    *(uint8_t*)0x7fff001fed33 = t397;
    *(uint8_t*)0x7fff001fed32 = t398;
    *(uint8_t*)0x7fff001fed31 = t399;
    *(uint64_t*)0x7fff001fed30 = v3364;

    // 0x1423345e3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t400;
    *(uint8_t*)0x7fff001fed2e = t401;
    *(uint8_t*)0x7fff001fed2d = t402;
    *(uint8_t*)0x7fff001fed2c = t403;
    *(uint8_t*)0x7fff001fed2b = t404;
    *(uint8_t*)0x7fff001fed2a = t405;
    *(uint8_t*)0x7fff001fed29 = t406;
    *(uint64_t*)0x7fff001fed28 = v3377;

    // 0x1423345f2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t407;
    *(uint8_t*)0x7fff001fed66 = t408;
    *(uint8_t*)0x7fff001fed65 = t409;
    *(uint8_t*)0x7fff001fed64 = t410;
    *(uint8_t*)0x7fff001fed63 = t411;
    *(uint8_t*)0x7fff001fed62 = t412;
    *(uint8_t*)0x7fff001fed61 = t413;
    *(uint64_t*)0x7fff001fed60 = v3390;

    // 0x142334603: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed20 = v3181;

    // 0x14233461b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423346ad: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3606;

    // 0x1423346e9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3686;

    // 0x142334725: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3768;

    // 0x14233474d: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3461;

    // 0x142334761: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3865;

    // 0x1423347be: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xcd7f3d53e04c98c2;

    // 0x1423347c5: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3973;

    // 0x1423347e9: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4040;

    // 0x142334872: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1423348cc: cmp r10, r8
    *(bytes<0>*)<sym> = v4126;

    // 0x1423348d3: cmp r14, r8
    *(bytes<0>*)<sym> = v4185;

    // 0x1423348ed: mov qword ptr [rdx + r10], r8
    *(uint8_t*)0x7fff001fed27 = t414;
    *(uint8_t*)0x7fff001fed26 = t415;
    *(uint8_t*)0x7fff001fed25 = t416;
    *(uint8_t*)0x7fff001fed24 = t417;
    *(uint8_t*)0x7fff001fed23 = t418;
    *(uint8_t*)0x7fff001fed22 = t419;
    *(uint8_t*)0x7fff001fed21 = t420;
    *(uint64_t*)0x7fff001fed20 = v4375;

    // 0x142334907: cmp r12, r15
    *(bytes<0>*)<sym> = v4315;

    // 0x14233490a: adc r13d, edi
    *(bytes<0>*)<sym> = t421;

    // 0x142334913: cmp r12, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142334920: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t422;
    *(uint8_t*)0x7fff001fed76 = t423;
    *(uint8_t*)0x7fff001fed75 = t424;
    *(uint8_t*)0x7fff001fed74 = t425;
    *(uint8_t*)0x7fff001fed73 = t426;
    *(uint8_t*)0x7fff001fed72 = t427;
    *(uint8_t*)0x7fff001fed71 = t428;
    *(uint64_t*)0x7fff001fed70 = v4489;

    // 0x142334956: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t429;
    *(uint8_t*)0x7fff001fedae = t430;
    *(uint8_t*)0x7fff001fedad = t431;
    *(uint8_t*)0x7fff001fedac = t432;
    *(uint8_t*)0x7fff001fedab = t433;
    *(uint8_t*)0x7fff001fedaa = t434;
    *(uint8_t*)0x7fff001feda9 = t435;
    *(uint64_t*)0x7fff001feda8 = v4551;

    // 0x142334a87: mov dword ptr [rcx + rbx], r10d
    *(uint8_t*)0x7fff001fed23 = t436;
    *(uint8_t*)0x7fff001fed22 = t437;
    *(uint8_t*)0x7fff001fed21 = t438;
    *(uint32_t*)0x7fff001fed20 = t439;

    // 0x142334aa2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4a50bfdf5aff0199;

    // 0x142334ad1: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4975;

    // 0x142334ae0: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xf4;
    *(uint8_t*)0x7fff001fed7e = 0xf2;
    *(uint8_t*)0x7fff001fed7d = 0xc9;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xd1;
    *(uint8_t*)0x7fff001fed7a = 0xa0;
    *(uint8_t*)0x7fff001fed79 = 0xf6;
    *(uint64_t*)0x7fff001fed78 = v5004;

    // 0x142334c0b: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5342;

    // 0x142334c1e: and ecx, r9d
    *(bytes<0>*)<sym> = t440;

    // 0x142334c24: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t441;
    *(uint8_t*)0x7fff001fee1e = t442;
    *(uint8_t*)0x7fff001fee1d = t443;
    *(uint8_t*)0x7fff001fee1c = t444;
    *(uint8_t*)0x7fff001fee1b = t445;
    *(uint8_t*)0x7fff001fee1a = t446;
    *(uint8_t*)0x7fff001fee19 = t447;
    *(uint64_t*)0x7fff001fee18 = v5371;

    // 0x142334c57: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t448;
    *(uint8_t*)0x7fff001fed8e = t449;
    *(uint8_t*)0x7fff001fed8d = t450;
    *(uint8_t*)0x7fff001fed8c = t451;
    *(uint8_t*)0x7fff001fed8b = t452;
    *(uint8_t*)0x7fff001fed8a = t453;
    *(uint8_t*)0x7fff001fed89 = t454;
    *(uint64_t*)0x7fff001fed88 = v5442;

    // 0x142334ca5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t455;
    *(uint8_t*)0x7fff001fedbe = t456;
    *(uint8_t*)0x7fff001fedbd = t457;
    *(uint8_t*)0x7fff001fedbc = t458;
    *(uint8_t*)0x7fff001fedbb = t459;
    *(uint8_t*)0x7fff001fedba = t460;
    *(uint8_t*)0x7fff001fedb9 = t461;
    *(uint64_t*)0x7fff001fedb8 = v5534;

    // 0x142334ca9: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t462;
    *(uint8_t*)0x7fff001fedc6 = t463;
    *(uint8_t*)0x7fff001fedc5 = t464;
    *(uint8_t*)0x7fff001fedc4 = t465;
    *(uint8_t*)0x7fff001fedc3 = t466;
    *(uint8_t*)0x7fff001fedc2 = t467;
    *(uint8_t*)0x7fff001fedc1 = t468;
    *(uint64_t*)0x7fff001fedc0 = v5530;

    // 0x142334d4a: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5732;

    // 0x142334d94: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142334de1: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x4a;
    *(uint8_t*)0x7fff001fed46 = 0xa6;
    *(uint8_t*)0x7fff001fed45 = 0xfc;
    *(uint8_t*)0x7fff001fed44 = 0x22;
    *(uint8_t*)0x7fff001fed43 = 0x6;
    *(uint8_t*)0x7fff001fed42 = 0x25;
    *(uint8_t*)0x7fff001fed41 = 0x69;
    *(uint64_t*)0x7fff001fed40 = v5911;

    // 0x142334eb5: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5839;

    // 0x142334ed2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t469;
    *(uint8_t*)0x7fff001fedce = t470;
    *(uint8_t*)0x7fff001fedcd = t471;
    *(uint8_t*)0x7fff001fedcc = t472;
    *(uint8_t*)0x7fff001fedcb = t473;
    *(uint8_t*)0x7fff001fedca = t474;
    *(uint8_t*)0x7fff001fedc9 = t475;
    *(uint64_t*)0x7fff001fedc8 = v6193;

    // 0x142334eeb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t476;
    *(uint8_t*)0x7fff001fedfe = t477;
    *(uint8_t*)0x7fff001fedfd = t478;
    *(uint8_t*)0x7fff001fedfc = t479;
    *(uint8_t*)0x7fff001fedfb = t480;
    *(uint8_t*)0x7fff001fedfa = t481;
    *(uint8_t*)0x7fff001fedf9 = t482;
    *(uint64_t*)0x7fff001fedf8 = v6210;

    // 0x142334f2f: mov qword ptr [rcx + r12], r10
    *(uint8_t*)0x7fff001ff00f = t483;
    *(uint8_t*)0x7fff001ff00e = t484;
    *(uint8_t*)0x7fff001ff00d = t485;
    *(uint8_t*)0x7fff001ff00c = t486;
    *(uint8_t*)0x7fff001ff00b = t487;
    *(uint8_t*)0x7fff001ff00a = t488;
    *(uint8_t*)0x7fff001ff009 = t489;
    *(uint64_t*)0x7fff001ff008 = v6269;

    // 0x142334f4d: cmp r14, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x142334f89: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t491;
    *(uint8_t*)0x7fff001fed9e = t492;
    *(uint8_t*)0x7fff001fed9d = t493;
    *(uint8_t*)0x7fff001fed9c = t494;
    *(uint8_t*)0x7fff001fed9b = t495;
    *(uint8_t*)0x7fff001fed9a = t496;
    *(uint8_t*)0x7fff001fed99 = t497;
    *(uint64_t*)0x7fff001fed98 = v6386;

    // 0x142334fd5: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6368;

    // 0x142334ff3: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t498;
    *(uint8_t*)0x7fff001feda6 = t499;
    *(uint8_t*)0x7fff001feda5 = t500;
    *(uint8_t*)0x7fff001feda4 = t501;
    *(uint8_t*)0x7fff001feda3 = t502;
    *(uint8_t*)0x7fff001feda2 = t503;
    *(uint8_t*)0x7fff001feda1 = t504;
    *(uint64_t*)0x7fff001feda0 = v6545;

    // 0x142335051: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6672;

    // 0x14233506a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t505;
    *(uint8_t*)0x7fff001fed96 = t506;
    *(uint8_t*)0x7fff001fed95 = t507;
    *(uint8_t*)0x7fff001fed94 = t508;
    *(uint8_t*)0x7fff001fed93 = t445;
    *(uint8_t*)0x7fff001fed92 = t446;
    *(uint8_t*)0x7fff001fed91 = t447;
    *(uint64_t*)0x7fff001fed90 = v6699;

    // 0x142335078: mov eax, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x14233507b: and eax, 0xecac8e6
    *(bytes<0>*)<sym> = t510;

    // 0x142335080: add eax, eax
    *(bytes<0>*)<sym> = t511;

    // 0x1423350ad: and r8d, 0xd1eb7b6
    *(bytes<0>*)<sym> = t512;

    // 0x1423350bd: cmp rdx, rsi
    *(bytes<0>*)<sym> = t513;

    // 0x1423350c4: or r8d, r14d
    *(bytes<0>*)<sym> = t514;

    // 0x1423350c7: cmp rsi, rdi
    *(bytes<0>*)<sym> = t515;

    // 0x1423350d1: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fee47 = t498;
    *(uint8_t*)0x7fff001fee46 = t499;
    *(uint8_t*)0x7fff001fee45 = t500;
    *(uint8_t*)0x7fff001fee44 = t501;
    *(uint8_t*)0x7fff001fee43 = t502;
    *(uint8_t*)0x7fff001fee42 = t503;
    *(uint8_t*)0x7fff001fee41 = t504;
    *(uint64_t*)0x7fff001fee40 = v6545;

    // 0x1423350d4: mov qword ptr [rsi + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t516;
    *(uint8_t*)0x7fff001fee4e = t517;
    *(uint8_t*)0x7fff001fee4d = t518;
    *(uint8_t*)0x7fff001fee4c = t519;
    *(uint8_t*)0x7fff001fee4b = t520;
    *(uint8_t*)0x7fff001fee4a = t521;
    *(uint8_t*)0x7fff001fee49 = t522;
    *(uint64_t*)0x7fff001fee48 = v6723;

    // 0x1423350db: adc eax, 0
    *(bytes<0>*)<sym> = t523;

    // 0x1423350de: sub eax, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x1423350e1: add eax, 0x168f5bdb
    *(bytes<0>*)<sym> = t525;

    // 0x1423350f7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t526;
    *(uint8_t*)0x7fff001fedf6 = t527;
    *(uint8_t*)0x7fff001fedf5 = t528;
    *(uint8_t*)0x7fff001fedf4 = t529;
    *(uint8_t*)0x7fff001fedf3 = t530;
    *(uint8_t*)0x7fff001fedf2 = t531;
    *(uint8_t*)0x7fff001fedf1 = t532;
    *(uint64_t*)0x7fff001fedf0 = v6909;

    // 0x14233513c: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t533;
    *(uint8_t*)0x7fff001fee76 = t534;
    *(uint8_t*)0x7fff001fee75 = t535;
    *(uint8_t*)0x7fff001fee74 = t536;
    *(uint8_t*)0x7fff001fee73 = t537;
    *(uint8_t*)0x7fff001fee72 = t538;
    *(uint8_t*)0x7fff001fee71 = t539;
    *(uint64_t*)0x7fff001fee70 = v7020;

    // 0x14233514f: mov edi, edx
    *(bytes<0>*)<sym> = t540;

    // 0x142335151: or edi, esi
    *(bytes<0>*)<sym> = t541;

    // 0x142335153: sub edx, edi
    *(bytes<0>*)<sym> = t542;

    // 0x142335155: add edx, esi
    *(bytes<0>*)<sym> = t543;

    // 0x14233516f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t544;
    *(uint8_t*)0x7fff001fed66 = t545;
    *(uint8_t*)0x7fff001fed65 = t546;
    *(uint8_t*)0x7fff001fed64 = t547;
    *(uint8_t*)0x7fff001fed63 = t548;
    *(uint8_t*)0x7fff001fed62 = t549;
    *(uint8_t*)0x7fff001fed61 = t550;
    *(uint64_t*)0x7fff001fed60 = v7106;

    // 0x14233517a: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t551;
    *(uint8_t*)0x7fff001fed86 = t552;
    *(uint8_t*)0x7fff001fed85 = t553;
    *(uint8_t*)0x7fff001fed84 = t554;
    *(uint8_t*)0x7fff001fed83 = t555;
    *(uint8_t*)0x7fff001fed82 = t556;
    *(uint8_t*)0x7fff001fed81 = t557;
    *(uint64_t*)0x7fff001fed80 = v7125;

    // 0x1423351af: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t558;
    *(uint8_t*)0x7fff001fed6e = t559;
    *(uint8_t*)0x7fff001fed6d = t560;
    *(uint8_t*)0x7fff001fed6c = t561;
    *(uint8_t*)0x7fff001fed6b = t562;
    *(uint8_t*)0x7fff001fed6a = t563;
    *(uint8_t*)0x7fff001fed69 = t564;
    *(uint64_t*)0x7fff001fed68 = v7185;

    // 0x1423351dd: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x13;
    *(uint8_t*)0x7fff001fedbe = 0x1a;
    *(uint8_t*)0x7fff001fedbd = 0x91;
    *(uint8_t*)0x7fff001fedbc = 0x6c;
    *(uint8_t*)0x7fff001fedbb = 0x85;
    *(uint8_t*)0x7fff001fedba = 0xc3;
    *(uint8_t*)0x7fff001fedb9 = 0x7d;
    *(uint64_t*)0x7fff001fedb8 = v7220;

    // 0x1423351f8: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0xe9;
    *(uint8_t*)0x7fff001fedc6 = 0x96;
    *(uint8_t*)0x7fff001fedc5 = 0x55;
    *(uint8_t*)0x7fff001fedc4 = 0xbd;
    *(uint8_t*)0x7fff001fedc3 = 0x30;
    *(uint8_t*)0x7fff001fedc2 = 0x64;
    *(uint8_t*)0x7fff001fedc1 = 0x12;
    *(uint64_t*)0x7fff001fedc0 = v7255;

    // 0x142335227: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t565;
    *(uint8_t*)0x7fff001fef2e = t566;
    *(uint8_t*)0x7fff001fef2d = t567;
    *(uint8_t*)0x7fff001fef2c = t568;
    *(uint8_t*)0x7fff001fef2b = t569;
    *(uint8_t*)0x7fff001fef2a = t570;
    *(uint8_t*)0x7fff001fef29 = t571;
    *(uint64_t*)0x7fff001fef28 = v7317;

    // 0x142335265: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x4;
    *(uint8_t*)0x7fff001fedce = 0x16;
    *(uint8_t*)0x7fff001fedcd = 0x5f;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0x64;
    *(uint8_t*)0x7fff001fedca = 0xf8;
    *(uint8_t*)0x7fff001fedc9 = 0xf2;
    *(uint64_t*)0x7fff001fedc8 = v7369;

    // 0x142335276: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xae;
    *(uint8_t*)0x7fff001fedb6 = 0xe9;
    *(uint8_t*)0x7fff001fedb5 = 0xd8;
    *(uint8_t*)0x7fff001fedb4 = 0xc4;
    *(uint8_t*)0x7fff001fedb3 = 0xc;
    *(uint8_t*)0x7fff001fedb2 = 0x81;
    *(uint8_t*)0x7fff001fedb1 = 0x53;
    *(uint64_t*)0x7fff001fedb0 = v7389;

    // 0x1423352cf: mov qword ptr [r9 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t572;
    *(uint8_t*)0x7fff001fef36 = t573;
    *(uint8_t*)0x7fff001fef35 = t574;
    *(uint8_t*)0x7fff001fef34 = t575;
    *(uint8_t*)0x7fff001fef33 = t576;
    *(uint8_t*)0x7fff001fef32 = t577;
    *(uint8_t*)0x7fff001fef31 = t578;
    *(uint64_t*)0x7fff001fef30 = v7518;

    // 0x142335326: mov qword ptr [r9 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t579;
    *(uint8_t*)0x7fff001fef46 = t580;
    *(uint8_t*)0x7fff001fef45 = t581;
    *(uint8_t*)0x7fff001fef44 = t582;
    *(uint8_t*)0x7fff001fef43 = t583;
    *(uint8_t*)0x7fff001fef42 = t584;
    *(uint8_t*)0x7fff001fef41 = t585;
    *(uint64_t*)0x7fff001fef40 = v7611;

    // 0x1423353db: mov r9d, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x1423354a0: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t587;
    *(uint8_t*)0x7fff001fef66 = t588;
    *(uint8_t*)0x7fff001fef65 = t589;
    *(uint8_t*)0x7fff001fef64 = t590;
    *(uint8_t*)0x7fff001fef63 = t591;
    *(uint8_t*)0x7fff001fef62 = t592;
    *(uint8_t*)0x7fff001fef61 = t593;
    *(uint64_t*)0x7fff001fef60 = v8052;

    // 0x1423354bd: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t594;
    *(uint8_t*)0x7fff001fef96 = t595;
    *(uint8_t*)0x7fff001fef95 = t596;
    *(uint8_t*)0x7fff001fef94 = t597;
    *(uint8_t*)0x7fff001fef93 = t598;
    *(uint8_t*)0x7fff001fef92 = t599;
    *(uint8_t*)0x7fff001fef91 = t600;
    *(uint64_t*)0x7fff001fef90 = v8089;

    // 0x1423354f4: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t601;
    *(uint8_t*)0x7fff001fef9e = t602;
    *(uint8_t*)0x7fff001fef9d = t603;
    *(uint8_t*)0x7fff001fef9c = t604;
    *(uint8_t*)0x7fff001fef9b = t605;
    *(uint8_t*)0x7fff001fef9a = t606;
    *(uint8_t*)0x7fff001fef99 = t607;
    *(uint64_t*)0x7fff001fef98 = v8144;

    // 0x14233552c: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t608;
    *(uint8_t*)0x7fff001fefb6 = t609;
    *(uint8_t*)0x7fff001fefb5 = t610;
    *(uint8_t*)0x7fff001fefb4 = t611;
    *(uint8_t*)0x7fff001fefb3 = t612;
    *(uint8_t*)0x7fff001fefb2 = t613;
    *(uint8_t*)0x7fff001fefb1 = t614;
    *(uint64_t*)0x7fff001fefb0 = v8207;

    // 0x1423355f5: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t615;
    *(uint8_t*)0x7fff001fefde = t616;
    *(uint8_t*)0x7fff001fefdd = t617;
    *(uint8_t*)0x7fff001fefdc = t618;
    *(uint8_t*)0x7fff001fefdb = t619;
    *(uint8_t*)0x7fff001fefda = t620;
    *(uint8_t*)0x7fff001fefd9 = t621;
    *(uint64_t*)0x7fff001fefd8 = v8430;

    // 0x14233561e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x41;
    *(uint8_t*)0x7fff001fefe1 = 0xb2;
    *(uint64_t*)0x7fff001fefe0 = v8473;

    // 0x14044bcdc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x14044bce1;

    // 0x14044bce9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xbc;
    *(uint64_t*)0x7fff001feff8 = 0x14044bced;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;
```
