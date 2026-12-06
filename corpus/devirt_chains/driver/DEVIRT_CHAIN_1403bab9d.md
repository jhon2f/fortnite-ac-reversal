# Devirtualized pseudocode — chain driver_1403bab9d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bab9d` |
| seed | `0xfb1729a7d8346346` |
| insns_emulated | `3552` |
| expected_insns | `1085` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048a83` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1081 |
| raw mem_writes | 6025 |
| stmts after lifting | 2492 |
| constant-only writes before fold | 1353 |
| constant-only writes after fold  | 1353 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 791 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.95 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048a85
```

## CSE common sub-expressions

```
    t1 = (v4002 + v2958)
    t2 = (v4018 + v3655)
    t3 = (v4936 ^ v4932)
    t4 = (v4938 * v4932)
    t5 = (v4949 >> 0x3c)
    t6 = (v4958 >> 0x20)
    t7 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
    t8 = (v4967 ^ v4945)
    t9 = (v4993 * v4932)
   t10 = (v5006 ^ v5004)
   t11 = (v5010 * v5004)
   t12 = (v5021 >> 0x3c)
   t13 = (v5030 >> 0x20)
   t14 = (v5032 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
   t15 = (v5039 ^ v5017)
   t16 = (v5046 * v5004)
   t17 = (v5053 ^ v5000)
   t18 = (v5064 + v5057)
   t19 = (v4934 ^ v5074)
   t20 = (v5076 * v5074)
   t21 = (v5087 >> 0x3c)
   t22 = (v5096 >> 0x20)
   t23 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
   t24 = (v5105 ^ v5083)
   t25 = (v5112 * v5074)
   t26 = (v5119 ^ v5000)
   t27 = (v5132 ^ v5130)
   t28 = (v5134 * v5130)
   t29 = (v5145 >> 0x3c)
   t30 = (v5154 >> 0x20)
   t31 = (v5156 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
   t32 = (v5170 ^ v5123)
   t33 = (v5163 ^ v5141)
   t34 = (v5179 * v5130)
   t35 = (v5186 ^ v5000)
   t36 = (v5197 ^ v5190)
   t37 = (v5199 | v5172)
   t38 = concat(0x0, ((v5252 == 1) ? 0x1 : 0x0))
   t39 = (v5258 ^ v5256)
   t40 = (v5260 * v5256)
   t41 = (v5271 >> 0x3c)
   t42 = (v5280 >> 0x20)
   t43 = (v5282 >> (zext<64>(extract<7:0>(v5273)) & 0x3f))
   t44 = (v5289 ^ v5267)
   t45 = (v5296 * v5256)
   t46 = (v5303 ^ v5000)
   t47 = concat(0x0, ((v5322 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v5328)
   t49 = (v5353 ^ v5349)
   t50 = (v5355 * v5349)
   t51 = (v5366 >> 0x3c)
   t52 = (v5375 >> 0x20)
   t53 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
   t54 = (v5384 ^ v5362)
   t55 = (v5400 ^ v5398)
   t56 = (v5402 * v5398)
   t57 = (v5413 >> 0x3c)
   t58 = (v5422 >> 0x20)
   t59 = (v5424 >> (zext<64>(extract<7:0>(v5415)) & 0x3f))
   t60 = (v5391 * v5349)
   t61 = (v5431 ^ v5409)
   t62 = (v5442 * v5398)
   t63 = (v5449 ^ v5438)
   t64 = (v5462 ^ v5460)
   t65 = (v5466 * v5460)
   t66 = (v5477 >> 0x3c)
   t67 = (v5486 >> 0x20)
   t68 = (v5488 >> (zext<64>(extract<7:0>(v5479)) & 0x3f))
   t69 = (v5502 ^ v5453)
   t70 = (v5495 ^ v5473)
   t71 = (v5511 * v5460)
   t72 = (v5518 ^ v5438)
   t73 = (v5529 ^ v5522)
   t74 = (v5066 * v5336)
   t75 = (v5564 - v5538)
   t76 = (v5531 | v5504)
   t77 = concat(extract<63:8>(v5351), ((v5583 == 1) ? 0x1 : 0x0))
   t78 = (v5589 ^ v5587)
   t79 = (v5591 * v5587)
   t80 = (v5602 >> 0x3c)
   t81 = (v5611 >> 0x20)
   t82 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
   t83 = (v5620 ^ v5598)
   t84 = (v5657 * v5587)
   t85 = concat(0x0, (0x1 & ((v5583 == 1) ? 0x1 : 0x0)))
   t86 = (v5664 ^ v5438)
   t87 = concat(0x0, ((v5692 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5699)
   t89 = zext<?>(v5702)
   t90 = (v5725 ^ v5723)
   t91 = (v5727 * v5723)
   t92 = (v5738 >> 0x3c)
   t93 = (v5747 >> 0x20)
   t94 = (v5749 >> (zext<64>(extract<7:0>(v5740)) & 0x3f))
   t95 = (v5756 ^ v5734)
   t96 = (v5763 * v5723)
   t97 = (v5770 ^ v5438)
   t98 = (v5574 + v5538)
   t99 = (v5800 - v5792)
  t100 = (v5810 + v5802)
  t101 = (v5812 * v5710)
  t102 = (v5862 + v5792)
  t103 = -(v6043)
  t104 = (v6053 - v5866)
  t105 = (v6272 - v6076)
  t106 = (v6284 + v6274)
  t107 = (v6045 - v6076)
  t108 = (v6320 + v6312)
  t109 = (v6682 + v6274)
  t110 = (v6713 + v6705)
  t111 = (v5866 + v2792)
  t112 = (v6723 + v6076)
  t113 = (v6755 + v6747)
  t114 = (v6794 & v6790)
  t115 = (v6796 + v6796)
  t116 = (v6792 + v6790)
  t117 = (v6811 - v6803)
  t118 = (v6815 & v6825)
  t119 = (v6817 & v6825)
  t120 = (v6841 >> 0x27)
  t121 = (v6850 >> 0x26)
  t122 = zext<?>(v6859)
  t123 = concat(0x0, (((~(v6876) & ~(v6880)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6884)
  t125 = zext<?>(v6900)
  t126 = zext<?>(v6926)
  t127 = zext<?>(v6935)
  t128 = (v6936 << 0x27)
  t129 = (v6944 | v6834)
  t130 = (v6958 | v5703)
  t131 = (v6984 | v6991)
  t132 = (v6993 | v6960)
  t133 = (v7009 * v6991)
  t134 = (v7015 + v7011)
  t135 = (v7017 * v6960)
  t136 = (v6960 | v6991)
  t137 = (v7085 - v7087)
  t138 = (v7089 * v7067)
  t139 = (v7097 + v7087)
  t140 = (v7120 - v6951)
  t141 = (v7130 * v7040)
  t142 = -(v6951)
  t143 = (v7132 + v6951)
  t144 = (v7138 - v7132)
  t145 = (v7122 - v7132)
  t146 = (v7146 + v7166)
  t147 = (v7156 - v7166)
  t148 = (v7148 - v7166)
  t149 = (v7293 - v7295)
  t150 = (v7297 - v7286)
  t151 = (v7313 + v7305)
  t152 = (v7523 - v7521)
  t153 = (v7525 * v7533)
  t154 = (v7535 + v7521)
  t155 = (v7558 - v7336)
  t156 = (v7568 + v7560)
  t157 = (v7701 * v7693)
  t158 = (v7707 - v7703)
  t159 = (v7723 - v7703)
  t160 = (v7703 + v7719)
  t161 = (v7725 - v7719)
  t162 = (v7693 - v7733)
  t163 = (v7757 + v7733)
  t164 = (v7873 + v7865)
  t165 = (v7875 * v7533)
  t166 = (v7883 + v7889)
  t167 = (v7865 + v7521)
  t168 = (v7040 * v7916)
  t169 = (v7930 - v7924)
  t170 = (v7948 + v7946)
  t171 = (v7960 - v7924)
  t172 = (v7924 + v7970)
  t173 = (v7974 - v7970)
  t174 = (v7011 - v7025)
  t175 = (v8032 + v8024)
  t176 = (v8024 - v8042)
  t177 = (v8058 + v8050)
  t178 = (v7916 - v7982)
  t179 = (v8092 + v8084)
  t180 = (v7889 + v7982)
  t181 = (v8202 + v5774)
  t182 = (v8204 * v5703)
  t183 = (v8230 + v8212)
  t184 = (v8257 * v5329)
  t185 = (v8271 + v8263)
  t186 = (v8293 + v8285)
  t187 = (v8259 + v8218)
  t188 = (v8307 + v7025)
  t189 = (v8315 + v8042)
  t190 = (v8355 + v8347)
  t191 = (v8357 + v6769)
  t192 = zext<?>(v8598)
  t193 = (v8609 * v8607)
  t194 = (v8615 >> 0x20)
  t195 = (v8624 >> 0x3c)
  t196 = (v8617 >> (zext<64>(extract<7:0>(v8626)) & 0x3f))
  t197 = (v8633 ^ v8611)
  t198 = (v8640 * v8607)
  t199 = (v8647 ^ v8601)
  t200 = (v8658 * v8651)
  t201 = (v8664 ^ v8660)
  t202 = (v8666 * v8599)
  t203 = (v8677 * v8651)
  t204 = -(v8679)
  t205 = (v8695 * v8651)
  t206 = -(v8697)
  t207 = (v8713 * v8651)
  t208 = (v8719 ^ v8601)
  t209 = (v8721 ^ v8715)
  t210 = (v8603 * v8651)
  t211 = (v8755 - v8751)
  t212 = extract<63:56>(v2048)
  t213 = extract<55:48>(v2048)
  t214 = extract<47:40>(v2048)
  t215 = extract<39:32>(v2048)
  t216 = extract<31:24>(v2048)
  t217 = extract<23:16>(v2048)
  t218 = extract<15:8>(v2048)
  t219 = extract<63:56>(v2050)
  t220 = extract<55:48>(v2050)
  t221 = extract<47:40>(v2050)
  t222 = extract<39:32>(v2050)
  t223 = extract<31:24>(v2050)
  t224 = extract<23:16>(v2050)
  t225 = extract<15:8>(v2050)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2051)
  t248 = extract<55:48>(v2051)
  t249 = extract<47:40>(v2051)
  t250 = extract<39:32>(v2051)
  t251 = extract<31:24>(v2051)
  t252 = extract<23:16>(v2051)
  t253 = extract<15:8>(v2051)
  t254 = extract<63:56>(v2053)
  t255 = extract<55:48>(v2053)
  t256 = extract<47:40>(v2053)
  t257 = extract<39:32>(v2053)
  t258 = extract<31:24>(v2053)
  t259 = extract<23:16>(v2053)
  t260 = extract<15:8>(v2053)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2057)
  t269 = extract<55:48>(v2057)
  t270 = extract<47:40>(v2057)
  t271 = extract<39:32>(v2057)
  t272 = extract<31:24>(v2057)
  t273 = extract<23:16>(v2057)
  t274 = extract<15:8>(v2057)
  t275 = extract<63:56>(v2403)
  t276 = extract<55:48>(v2403)
  t277 = extract<47:40>(v2403)
  t278 = extract<39:32>(v2403)
  t279 = extract<31:24>(v2403)
  t280 = extract<23:16>(v2403)
  t281 = extract<15:8>(v2403)
  t282 = extract<63:56>(v2059)
  t283 = extract<55:48>(v2059)
  t284 = extract<47:40>(v2059)
  t285 = extract<39:32>(v2059)
  t286 = extract<31:24>(v2059)
  t287 = extract<23:16>(v2059)
  t288 = extract<15:8>(v2059)
  t289 = extract<63:56>(v2049)
  t290 = extract<55:48>(v2049)
  t291 = extract<47:40>(v2049)
  t292 = extract<39:32>(v2049)
  t293 = extract<31:24>(v2049)
  t294 = extract<23:16>(v2049)
  t295 = extract<15:8>(v2049)
  t296 = extract<63:56>(v2805)
  t297 = extract<55:48>(v2805)
  t298 = extract<47:40>(v2805)
  t299 = extract<39:32>(v2805)
  t300 = extract<31:24>(v2805)
  t301 = extract<23:16>(v2805)
  t302 = extract<15:8>(v2805)
  t303 = extract<63:56>(v2818)
  t304 = extract<55:48>(v2818)
  t305 = extract<47:40>(v2818)
  t306 = extract<39:32>(v2818)
  t307 = extract<31:24>(v2818)
  t308 = extract<23:16>(v2818)
  t309 = extract<15:8>(v2818)
  t310 = extract<63:56>(v2917)
  t311 = extract<55:48>(v2917)
  t312 = extract<47:40>(v2917)
  t313 = extract<39:32>(v2917)
  t314 = extract<31:24>(v2917)
  t315 = extract<23:16>(v2917)
  t316 = extract<15:8>(v2917)
  t317 = extract<63:56>(v2932)
  t318 = extract<55:48>(v2932)
  t319 = extract<47:40>(v2932)
  t320 = extract<39:32>(v2932)
  t321 = extract<31:24>(v2932)
  t322 = extract<23:16>(v2932)
  t323 = extract<15:8>(v2932)
  t324 = extract<63:56>(v2958)
  t325 = extract<55:48>(v2958)
  t326 = extract<47:40>(v2958)
  t327 = extract<39:32>(v2958)
  t328 = extract<31:24>(v2958)
  t329 = extract<23:16>(v2958)
  t330 = extract<15:8>(v2958)
  t331 = extract<63:56>(v2971)
  t332 = extract<55:48>(v2971)
  t333 = extract<47:40>(v2971)
  t334 = extract<39:32>(v2971)
  t335 = extract<31:24>(v2971)
  t336 = extract<23:16>(v2971)
  t337 = extract<15:8>(v2971)
  t338 = extract<63:56>(v2984)
  t339 = extract<55:48>(v2984)
  t340 = extract<47:40>(v2984)
  t341 = extract<39:32>(v2984)
  t342 = extract<31:24>(v2984)
  t343 = extract<23:16>(v2984)
  t344 = extract<15:8>(v2984)
  t345 = extract<63:56>(v2997)
  t346 = extract<55:48>(v2997)
  t347 = extract<47:40>(v2997)
  t348 = extract<39:32>(v2997)
  t349 = extract<31:24>(v2997)
  t350 = extract<23:16>(v2997)
  t351 = extract<15:8>(v2997)
  t352 = extract<63:56>(v3010)
  t353 = extract<55:48>(v3010)
  t354 = extract<47:40>(v3010)
  t355 = extract<39:32>(v3010)
  t356 = extract<31:24>(v3010)
  t357 = extract<23:16>(v3010)
  t358 = extract<15:8>(v3010)
  t359 = extract<63:56>(v2895)
  t360 = extract<55:48>(v2895)
  t361 = extract<47:40>(v2895)
  t362 = extract<39:32>(v2895)
  t363 = extract<31:24>(v2895)
  t364 = extract<23:16>(v2895)
  t365 = extract<15:8>(v2895)
  t366 = extract<63:56>(v3335)
  t367 = extract<55:48>(v3335)
  t368 = extract<47:40>(v3335)
  t369 = extract<39:32>(v3335)
  t370 = extract<31:24>(v3335)
  t371 = extract<23:16>(v3335)
  t372 = extract<15:8>(v3335)
  t373 = extract<63:56>(v4022)
  t374 = extract<55:48>(v4022)
  t375 = extract<47:40>(v4022)
  t376 = extract<39:32>(v4022)
  t377 = extract<31:24>(v4022)
  t378 = extract<23:16>(v4022)
  t379 = extract<15:8>(v4022)
  t380 = (v5307 - v5314)
  t381 = (extract<31:0>(v5326) & extract<31:0>(v5254))
  t382 = extract<63:56>(v5329)
  t383 = extract<55:48>(v5329)
  t384 = extract<47:40>(v5329)
  t385 = extract<39:32>(v5329)
  t386 = extract<31:24>(v5328)
  t387 = extract<23:16>(v5328)
  t388 = extract<15:8>(v5328)
  t389 = (v5677 - v5684)
  t390 = (0x1 & ((v5583 == 1) ? 0x1 : 0x0))
  t391 = zext<?>(v5698)
  t392 = (extract<31:0>(v5696) & v5699)
  t393 = extract<63:56>(v5703)
  t394 = extract<55:48>(v5703)
  t395 = extract<47:40>(v5703)
  t396 = extract<39:32>(v5703)
  t397 = extract<31:24>(v5702)
  t398 = extract<23:16>(v5702)
  t399 = extract<15:8>(v5702)
  t400 = extract<63:56>(v5774)
  t401 = extract<55:48>(v5774)
  t402 = extract<47:40>(v5774)
  t403 = extract<39:32>(v5774)
  t404 = extract<31:24>(v5774)
  t405 = extract<23:16>(v5774)
  t406 = extract<15:8>(v5774)
  t407 = extract<31:24>(v6129)
  t408 = extract<23:16>(v6129)
  t409 = extract<15:8>(v6129)
  t410 = extract<7:0>(v6129)
  t411 = extract<31:0>(v6129)
  t412 = extract<63:56>(v6769)
  t413 = extract<55:48>(v6769)
  t414 = extract<47:40>(v6769)
  t415 = extract<39:32>(v6769)
  t416 = extract<31:24>(v6769)
  t417 = extract<23:16>(v6769)
  t418 = extract<15:8>(v6769)
  t419 = (extract<31:0>(v6852) & 0x35fc46)
  t420 = (v6834 - v6827)
  t421 = (extract<31:0>(v6882) | v6859)
  t422 = (v6827 - v6790)
  t423 = (extract<31:0>(v6843) + zext<?>(v6894))
  t424 = (v6900 - v6884)
  t425 = (v6926 + 0x11afe23)
  t426 = extract<63:56>(v7025)
  t427 = extract<55:48>(v7025)
  t428 = extract<47:40>(v7025)
  t429 = extract<39:32>(v7025)
  t430 = extract<31:24>(v7025)
  t431 = extract<23:16>(v7025)
  t432 = extract<15:8>(v7025)
  t433 = extract<63:56>(v7067)
  t434 = extract<55:48>(v7067)
  t435 = extract<47:40>(v7067)
  t436 = extract<39:32>(v7067)
  t437 = extract<31:24>(v7067)
  t438 = extract<23:16>(v7067)
  t439 = extract<15:8>(v7067)
  t440 = extract<63:56>(v7101)
  t441 = extract<55:48>(v7101)
  t442 = extract<47:40>(v7101)
  t443 = extract<39:32>(v7101)
  t444 = extract<31:24>(v7101)
  t445 = extract<23:16>(v7101)
  t446 = extract<15:8>(v7101)
  t447 = extract<63:56>(v6777)
  t448 = extract<55:48>(v6777)
  t449 = extract<47:40>(v6777)
  t450 = extract<39:32>(v6777)
  t451 = extract<31:24>(v6777)
  t452 = extract<23:16>(v6777)
  t453 = extract<15:8>(v6777)
  t454 = extract<63:56>(v7250)
  t455 = extract<55:48>(v7250)
  t456 = extract<47:40>(v7250)
  t457 = extract<39:32>(v7250)
  t458 = extract<31:24>(v7250)
  t459 = extract<23:16>(v7250)
  t460 = extract<15:8>(v7250)
  t461 = extract<63:56>(v7539)
  t462 = extract<55:48>(v7539)
  t463 = extract<47:40>(v7539)
  t464 = extract<39:32>(v7539)
  t465 = extract<31:24>(v7539)
  t466 = extract<23:16>(v7539)
  t467 = extract<15:8>(v7539)
  t468 = extract<63:56>(v7823)
  t469 = extract<55:48>(v7823)
  t470 = extract<47:40>(v7823)
  t471 = extract<39:32>(v7823)
  t472 = extract<31:24>(v7823)
  t473 = extract<23:16>(v7823)
  t474 = extract<15:8>(v7823)
  t475 = extract<63:56>(v7842)
  t476 = extract<55:48>(v7842)
  t477 = extract<47:40>(v7842)
  t478 = extract<39:32>(v7842)
  t479 = extract<31:24>(v7842)
  t480 = extract<23:16>(v7842)
  t481 = extract<15:8>(v7842)
  t482 = extract<63:56>(v7897)
  t483 = extract<55:48>(v7897)
  t484 = extract<47:40>(v7897)
  t485 = extract<39:32>(v7897)
  t486 = extract<31:24>(v7897)
  t487 = extract<23:16>(v7897)
  t488 = extract<15:8>(v7897)
  t489 = extract<63:56>(v8154)
  t490 = extract<55:48>(v8154)
  t491 = extract<47:40>(v8154)
  t492 = extract<39:32>(v8154)
  t493 = extract<31:24>(v8154)
  t494 = extract<23:16>(v8154)
  t495 = extract<15:8>(v8154)
  t496 = extract<63:56>(v8238)
  t497 = extract<55:48>(v8238)
  t498 = extract<47:40>(v8238)
  t499 = extract<39:32>(v8238)
  t500 = extract<31:24>(v8238)
  t501 = extract<23:16>(v8238)
  t502 = extract<15:8>(v8238)
  t503 = extract<63:56>(v8435)
  t504 = extract<55:48>(v8435)
  t505 = extract<47:40>(v8435)
  t506 = extract<39:32>(v8435)
  t507 = extract<31:24>(v8435)
  t508 = extract<23:16>(v8435)
  t509 = extract<15:8>(v8435)
  t510 = extract<63:56>(v8411)
  t511 = extract<55:48>(v8411)
  t512 = extract<47:40>(v8411)
  t513 = extract<39:32>(v8411)
  t514 = extract<31:24>(v8411)
  t515 = extract<23:16>(v8411)
  t516 = extract<15:8>(v8411)
  t517 = extract<63:56>(v8433)
  t518 = extract<55:48>(v8433)
  t519 = extract<47:40>(v8433)
  t520 = extract<39:32>(v8433)
  t521 = extract<31:24>(v8433)
  t522 = extract<23:16>(v8433)
  t523 = extract<15:8>(v8433)
  t524 = extract<63:56>(v8419)
  t525 = extract<55:48>(v8419)
  t526 = extract<47:40>(v8419)
  t527 = extract<39:32>(v8419)
  t528 = extract<31:24>(v8419)
  t529 = extract<23:16>(v8419)
  t530 = extract<15:8>(v8419)
  t531 = extract<63:56>(v8451)
  t532 = extract<55:48>(v8451)
  t533 = extract<47:40>(v8451)
  t534 = extract<39:32>(v8451)
  t535 = extract<31:24>(v8451)
  t536 = extract<23:16>(v8451)
  t537 = extract<15:8>(v8451)
  t538 = extract<63:56>(v8441)
  t539 = extract<55:48>(v8441)
  t540 = extract<47:40>(v8441)
  t541 = extract<39:32>(v8441)
  t542 = extract<31:24>(v8441)
  t543 = extract<23:16>(v8441)
  t544 = extract<15:8>(v8441)
  t545 = extract<63:56>(v8449)
  t546 = extract<55:48>(v8449)
  t547 = extract<47:40>(v8449)
  t548 = extract<39:32>(v8449)
  t549 = extract<31:24>(v8449)
  t550 = extract<23:16>(v8449)
  t551 = extract<15:8>(v8449)
  t552 = extract<63:56>(v8455)
  t553 = extract<55:48>(v8455)
  t554 = extract<47:40>(v8455)
  t555 = extract<39:32>(v8455)
  t556 = extract<31:24>(v8455)
  t557 = extract<23:16>(v8455)
  t558 = extract<15:8>(v8455)
  t559 = extract<7:0>(v8757)
  t560 = (0x2 * extract<7:0>(v8757))
  t561 = (0x3 * extract<7:0>(v8757))
  t562 = (0x4 * extract<7:0>(v8757))
  t563 = (0x5 * extract<7:0>(v8757))
  t564 = (0x6 * extract<7:0>(v8757))
  t565 = (0x7 * extract<7:0>(v8757))
  t566 = (0x8 * extract<7:0>(v8757))
  t567 = (0x9 * extract<7:0>(v8757))
  t568 = (0xa * extract<7:0>(v8757))
  t569 = (0xb * extract<7:0>(v8757))
  t570 = (0xc * extract<7:0>(v8757))
  t571 = (0xd * extract<7:0>(v8757))
  t572 = (0xe * extract<7:0>(v8757))
  t573 = (0xf * extract<7:0>(v8757))
  t574 = (0x10 * extract<7:0>(v8757))
  t575 = (0x11 * extract<7:0>(v8757))
  t576 = (0x12 * extract<7:0>(v8757))
  t577 = (0x13 * extract<7:0>(v8757))
  t578 = (0x14 * extract<7:0>(v8757))
  t579 = (0x15 * extract<7:0>(v8757))
  t580 = (0x16 * extract<7:0>(v8757))
  t581 = (0x17 * extract<7:0>(v8757))
  t582 = (0x18 * extract<7:0>(v8757))
  t583 = (0x19 * extract<7:0>(v8757))
  t584 = (0x1a * extract<7:0>(v8757))
  t585 = (0x1b * extract<7:0>(v8757))
  t586 = (0x1c * extract<7:0>(v8757))
  t587 = (0x1d * extract<7:0>(v8757))
  t588 = (0x1e * extract<7:0>(v8757))
  t589 = (0x1f * extract<7:0>(v8757))
  t590 = (0x20 * extract<7:0>(v8757))
  t591 = (0x21 * extract<7:0>(v8757))
  t592 = (0x22 * extract<7:0>(v8757))
  t593 = (0x23 * extract<7:0>(v8757))
  t594 = (0x24 * extract<7:0>(v8757))
  t595 = (0x25 * extract<7:0>(v8757))
  t596 = (0x26 * extract<7:0>(v8757))
  t597 = (0x27 * extract<7:0>(v8757))
  t598 = (0x28 * extract<7:0>(v8757))
  t599 = (0x29 * extract<7:0>(v8757))
  t600 = (0x2a * extract<7:0>(v8757))
  t601 = (0x2b * extract<7:0>(v8757))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14267578f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407c1fb7: mov rbp, rsp
    rbp = v2770;

    // 0x1407c1fc1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1407c1fc9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1407c1fd5: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1407c1fe3: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1407c1feb: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1407c201c: mov rax, r15
    rax = v2867;

    // 0x1407c202f: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1407c2034: imul rdx, rcx
    rdx = v2887;

    // 0x1407c203e: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1407c204d: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1407c2055: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1407c2064: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1407c2073: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1407c207f: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1407c208b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1407c2097: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x1407c20a6: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1407c20cd: mov r8, r15
    r8 = v2867;

    // 0x1407c20e0: imul r10, rcx
    r10 = v3057;

    // 0x1407c2105: mov r8, r15
    r8 = v2867;

    // 0x1407c2118: imul r9, rcx
    r9 = v3119;

    // 0x1407c213d: mov rdi, r15
    rdi = v2867;

    // 0x1407c2150: imul r8, rcx
    r8 = v3181;

    // 0x1407c2175: mov rdi, r15
    rdi = v2867;

    // 0x1407c2188: imul r8, rcx
    r8 = v3243;

    // 0x1407c21ad: mov rdi, r15
    rdi = v2867;

    // 0x1407c21c0: imul r8, rcx
    r8 = v3305;

    // 0x1407c21d4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2971;

    // 0x1407c21e9: mov rsi, r15
    rsi = v2867;

    // 0x1407c21fc: imul rdi, rcx
    rdi = v3369;

    // 0x1407c2225: mov rdx, r15
    rdx = v2867;

    // 0x1407c2262: imul rdi, rcx
    rdi = v3442;

    // 0x1407c227e: mov r8, r10
    r8 = v3511;

    // 0x1407c2284: mov rdi, r8
    rdi = v3515;

    // 0x1407c2297: imul r9, rcx
    r9 = v3535;

    // 0x1407c22c0: mov rsi, r8
    rsi = v3515;

    // 0x1407c22d3: imul rdi, rcx
    rdi = v3608;

    // 0x1407c231f: mov rdi, rbx
    rdi = v2930;

    // 0x1407c2325: mov rcx, r10
    rcx = v3511;

    // 0x1407c2345: imul r11, r13
    r11 = v3727;

    // 0x1407c23b1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2863;

    // 0x1407c23b5: imul r11, rcx
    r11 = v3846;

    // 0x1407c23c6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2833;

    // 0x1407c23ed: mov rdi, rdx
    rdi = v3865;

    // 0x1407c2407: imul r12, r13
    r12 = v3910;

    // 0x1407c2424: add r10, qword ptr [rbp - 0x18]
    r10 = t1;

    // 0x1407c2428: imul r10, r13
    r10 = v4010;

    // 0x1407c242c: add r10, rsi
    r10 = t2;

    // 0x1407c242f: mov r13, qword ptr [rbp - 0x30]
    r13 = v3756;

    // 0x1407c2448: mov rax, r8
    rax = v3515;

    // 0x1407c246b: imul r10, rcx
    r10 = v4068;

    // 0x1407c24b8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3694;

    // 0x1407c24bc: imul rax, rcx
    rax = v4115;

    // 0x1407c24da: add r10, rsi
    r10 = v4222;

    // 0x1407c2556: mov r10, rcx
    r10 = v4190;

    // 0x1407c2559: imul r11, rcx
    r11 = v4316;

    // 0x1407c255d: mov rdx, rsi
    rdx = v4365;

    // 0x1407c257e: add r11, rdx
    r11 = v4400;

    // 0x1407c2591: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2863;

    // 0x1407c2595: imul r8, rdi
    r8 = v4451;

    // 0x1407c25af: imul rdx, rcx
    rdx = v4483;

    // 0x1407c25d4: mov r9, qword ptr [rbp - 0x68]
    r9 = v2833;

    // 0x1407c25d8: mov rax, r9
    rax = v4567;

    // 0x1407c2612: mov r8, r10
    r8 = v4384;

    // 0x1407c2615: imul rsi, r10
    rsi = v4600;

    // 0x1407c2651: imul rsi, rdi
    rsi = v4698;

    // 0x1407c2655: mov r10, rdi
    r10 = v4459;

    // 0x1407c2678: imul rcx, r8
    rcx = v4739;

    // 0x1407c26a6: add rsi, rdx
    rsi = v4794;

    // 0x1407c26d7: imul rsi, r8
    rsi = v4853;

    // 0x1407c270e: mov r9, rcx
    r9 = v4918;

    // 0x1407c271f: mov rax, qword ptr [rbp - 0x88]
    rax = v2932;

    // 0x1407c2726: mov r12, rax
    r12 = v4934;

    // 0x1407c2729: xor r12, rsi
    r12 = t3;

    // 0x1407c272c: imul r12, rsi
    r12 = t4;

    // 0x1407c2730: mov rcx, r12
    rcx = v4945;

    // 0x1407c2733: shr rcx, 0x3c
    rcx = t5;

    // 0x1407c2737: mov rdi, r12
    rdi = v4945;

    // 0x1407c273a: shr rdi, 0x20
    rdi = t6;

    // 0x1407c273e: shr rdi, cl
    rdi = t7;

    // 0x1407c2741: add r9, rdx
    r9 = v4926;

    // 0x1407c274b: xor rdi, r12
    rdi = t8;

    // 0x1407c274e: imul rdi, rsi
    rdi = t9;

    // 0x1407c275c: mov rsi, rax
    rsi = v4934;

    // 0x1407c275f: mov rbx, rax
    rbx = v4934;

    // 0x1407c2762: xor rsi, rdx
    rsi = t10;

    // 0x1407c2765: imul rsi, rdx
    rsi = t11;

    // 0x1407c2769: mov rcx, rsi
    rcx = v5017;

    // 0x1407c276c: shr rcx, 0x3c
    rcx = t12;

    // 0x1407c2770: mov r12, rsi
    r12 = v5017;

    // 0x1407c2773: shr r12, 0x20
    r12 = t13;

    // 0x1407c2777: shr r12, cl
    r12 = t14;

    // 0x1407c277a: xor r12, rsi
    r12 = t15;

    // 0x1407c277d: imul r12, rdx
    r12 = t16;

    // 0x1407c2781: xor r12, rdi
    r12 = t17;

    // 0x1407c278e: add r9, r12
    r9 = t18;

    // 0x1407c279b: xor rax, r12
    rax = t19;

    // 0x1407c279e: imul rax, r12
    rax = t20;

    // 0x1407c27a2: mov rcx, rax
    rcx = v5083;

    // 0x1407c27a5: shr rcx, 0x3c
    rcx = t21;

    // 0x1407c27a9: mov rdx, rax
    rdx = v5083;

    // 0x1407c27ac: shr rdx, 0x20
    rdx = t22;

    // 0x1407c27b0: shr rdx, cl
    rdx = t23;

    // 0x1407c27b3: xor rdx, rax
    rdx = t24;

    // 0x1407c27b6: imul rdx, r12
    rdx = t25;

    // 0x1407c27ba: xor rdx, rdi
    rdx = t26;

    // 0x1407c27c7: mov rax, rbx
    rax = v5008;

    // 0x1407c27ca: xor rax, rsi
    rax = t27;

    // 0x1407c27cd: imul rax, rsi
    rax = t28;

    // 0x1407c27d1: mov rcx, rax
    rcx = v5141;

    // 0x1407c27d4: shr rcx, 0x3c
    rcx = t29;

    // 0x1407c27d8: mov r12, rax
    r12 = v5141;

    // 0x1407c27db: shr r12, 0x20
    r12 = t30;

    // 0x1407c27df: shr r12, cl
    r12 = t31;

    // 0x1407c27ec: xor rcx, rdx
    rcx = t32;

    // 0x1407c27ef: xor r12, rax
    r12 = t33;

    // 0x1407c27f2: imul r12, rsi
    r12 = t34;

    // 0x1407c27f6: xor r12, rdi
    r12 = t35;

    // 0x1407c2803: xor rax, r12
    rax = t36;

    // 0x1407c2806: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4521;

    // 0x1407c2812: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4660;

    // 0x1407c2821: or rax, rcx
    rax = t37;

    // 0x1407c2824: sete r12b
    r12 = t38;

    // 0x1407c2832: mov rdx, rbx
    rdx = v5008;

    // 0x1407c2835: xor rdx, rax
    rdx = t39;

    // 0x1407c2838: imul rdx, rax
    rdx = t40;

    // 0x1407c283c: mov rcx, rdx
    rcx = v5267;

    // 0x1407c283f: shr rcx, 0x3c
    rcx = t41;

    // 0x1407c2843: mov rsi, rdx
    rsi = v5267;

    // 0x1407c2846: shr rsi, 0x20
    rsi = t42;

    // 0x1407c284a: shr rsi, cl
    rsi = t43;

    // 0x1407c284d: xor rsi, rdx
    rsi = t44;

    // 0x1407c2850: imul rsi, rax
    rsi = t45;

    // 0x1407c2854: xor rsi, rdi
    rsi = t46;

    // 0x1407c2869: sete al
    rax = t47;

    // 0x1407c286c: and eax, r12d
    rax = t48;

    // 0x1407c286f: mov r15, rax
    r15 = v5329;

    // 0x1407c2880: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3010;

    // 0x1407c2884: mov rax, rbx
    rax = v5351;

    // 0x1407c2887: xor rax, r12
    rax = t49;

    // 0x1407c288a: imul rax, r12
    rax = t50;

    // 0x1407c288e: mov rcx, rax
    rcx = v5362;

    // 0x1407c2891: shr rcx, 0x3c
    rcx = t51;

    // 0x1407c2895: mov rdx, rax
    rdx = v5362;

    // 0x1407c2898: shr rdx, 0x20
    rdx = t52;

    // 0x1407c289c: shr rdx, cl
    rdx = t53;

    // 0x1407c289f: xor rdx, rax
    rdx = t54;

    // 0x1407c28ac: mov rdi, rbx
    rdi = v5351;

    // 0x1407c28af: xor rdi, rsi
    rdi = t55;

    // 0x1407c28b2: imul rdi, rsi
    rdi = t56;

    // 0x1407c28b6: mov rcx, rdi
    rcx = v5409;

    // 0x1407c28b9: shr rcx, 0x3c
    rcx = t57;

    // 0x1407c28bd: mov rax, rdi
    rax = v5409;

    // 0x1407c28c0: shr rax, 0x20
    rax = t58;

    // 0x1407c28c4: shr rax, cl
    rax = t59;

    // 0x1407c28c7: imul rdx, r12
    rdx = t60;

    // 0x1407c28cb: xor rax, rdi
    rax = t61;

    // 0x1407c28ce: imul rax, rsi
    rax = t62;

    // 0x1407c28d2: xor rax, rdx
    rax = t63;

    // 0x1407c28df: mov rdi, rbx
    rdi = v5351;

    // 0x1407c28e2: mov r8, rbx
    r8 = v5351;

    // 0x1407c28e5: xor rdi, rsi
    rdi = t64;

    // 0x1407c28e8: imul rdi, rsi
    rdi = t65;

    // 0x1407c28ec: mov rcx, rdi
    rcx = v5473;

    // 0x1407c28ef: shr rcx, 0x3c
    rcx = t66;

    // 0x1407c28f3: mov r12, rdi
    r12 = v5473;

    // 0x1407c28f6: shr r12, 0x20
    r12 = t67;

    // 0x1407c28fa: shr r12, cl
    r12 = t68;

    // 0x1407c2907: xor rcx, rax
    rcx = t69;

    // 0x1407c290a: xor r12, rdi
    r12 = t70;

    // 0x1407c290d: imul r12, rsi
    r12 = t71;

    // 0x1407c2911: xor r12, rdx
    r12 = t72;

    // 0x1407c291e: xor rax, r12
    rax = t73;

    // 0x1407c2921: imul r9, r15
    r9 = t74;

    // 0x1407c2928: mov r15, r10
    r15 = v4710;

    // 0x1407c293f: sub r12, r9
    r12 = t75;

    // 0x1407c2942: imul r12, rsi
    r12 = v5566;

    // 0x1407c2946: or rax, rcx
    rax = t76;

    // 0x1407c2949: sete bl
    rbx = t77;

    // 0x1407c2956: mov rax, r8
    rax = v5464;

    // 0x1407c2959: xor rax, rsi
    rax = t78;

    // 0x1407c295c: imul rax, rsi
    rax = t79;

    // 0x1407c2960: mov rcx, rax
    rcx = v5598;

    // 0x1407c2963: shr rcx, 0x3c
    rcx = t80;

    // 0x1407c2967: mov rdi, rax
    rdi = v5598;

    // 0x1407c296a: shr rdi, 0x20
    rdi = t81;

    // 0x1407c296e: shr rdi, cl
    rdi = t82;

    // 0x1407c297b: mov r10, qword ptr [rbp - 0x50]
    r10 = v4234;

    // 0x1407c2983: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5208;

    // 0x1407c2987: mov r10, qword ptr [rbp - 0x40]
    r10 = v4548;

    // 0x1407c298f: xor rdi, rax
    rdi = t83;

    // 0x1407c2992: imul rdi, rsi
    rdi = t84;

    // 0x1407c2996: mov rsi, r15
    rsi = v5544;

    // 0x1407c2999: and sil, bl
    rsi = t85;

    // 0x1407c299c: xor rdi, rdx
    rdi = t86;

    // 0x1407c29b1: sete cl
    rcx = t87;

    // 0x1407c29b4: movzx eax, sil
    rax = t88;

    // 0x1407c29b8: and ecx, eax
    rcx = t89;

    // 0x1407c29ba: mov rdi, rcx
    rdi = v5703;

    // 0x1407c29cb: mov rsi, r8
    rsi = v5464;

    // 0x1407c29ce: xor rsi, rax
    rsi = t90;

    // 0x1407c29d1: imul rsi, rax
    rsi = t91;

    // 0x1407c29d5: mov rcx, rsi
    rcx = v5734;

    // 0x1407c29d8: shr rcx, 0x3c
    rcx = t92;

    // 0x1407c29dc: mov r8, rsi
    r8 = v5734;

    // 0x1407c29df: shr r8, 0x20
    r8 = t93;

    // 0x1407c29e3: shr r8, cl
    r8 = t94;

    // 0x1407c29e6: xor r8, rsi
    r8 = t95;

    // 0x1407c29e9: imul r8, rax
    r8 = t96;

    // 0x1407c29ed: xor r8, rdx
    r8 = t97;

    // 0x1407c29f4: add r12, r9
    r12 = t98;

    // 0x1407c29f7: mov rax, r8
    rax = v5774;

    // 0x1407c29fa: sub rax, r12
    rax = t99;

    // 0x1407c2a07: add r11, rax
    r11 = t100;

    // 0x1407c2a14: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3823;

    // 0x1407c2a1b: mov rsi, r8
    rsi = v5822;

    // 0x1407c2a1e: xor rsi, rdx
    rsi = v5820;

    // 0x1407c2a25: mov rcx, rsi
    rcx = v5833;

    // 0x1407c2a2c: mov rax, rsi
    rax = v5833;

    // 0x1407c2a36: imul r11, rdi
    r11 = t101;

    // 0x1407c2a3a: add r11, r12
    r11 = t102;

    // 0x1407c2a4e: mov rdi, r8
    rdi = v5822;

    // 0x1407c2a51: mov r12, r8
    r12 = v5822;

    // 0x1407c2a54: xor rdi, rsi
    rdi = v5885;

    // 0x1407c2a5b: mov rcx, rdi
    rcx = v5898;

    // 0x1407c2a62: mov rdx, rdi
    rdx = v5898;

    // 0x1407c2a80: mov rdi, r8
    rdi = v5822;

    // 0x1407c2a83: xor rdi, rsi
    rdi = v5945;

    // 0x1407c2a8a: mov rcx, rdi
    rcx = v5956;

    // 0x1407c2a91: mov r8, rdi
    r8 = v5956;

    // 0x1407c2ac9: mov r13, qword ptr [rbp - 0x28]
    r13 = v3694;

    // 0x1407c2ad0: mov rdi, r11
    rdi = v5866;

    // 0x1407c2ad3: neg rdi
    rdi = t103;

    // 0x1407c2ae0: sub rsi, r11
    rsi = t104;

    // 0x1407c2aeb: imul rsi, r8
    rsi = v6055;

    // 0x1407c2aff: mov r9, r12
    r9 = v5889;

    // 0x1407c2b02: xor r9, r8
    r9 = v6089;

    // 0x1407c2b09: mov rcx, r9
    rcx = v6100;

    // 0x1407c2b10: mov r10, r9
    r10 = v6100;

    // 0x1407c2b1a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2997;

    // 0x1407c2b21: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4631;

    // 0x1407c2b25: mov r15, qword ptr [rbp - 0x18]
    r15 = v5225;

    // 0x1407c2b57: mov rbx, r8
    rbx = v6183;

    // 0x1407c2b68: mov r8, r12
    r8 = v5889;

    // 0x1407c2b6b: xor r8, rdx
    r8 = v6203;

    // 0x1407c2b72: mov rcx, r8
    rcx = v6214;

    // 0x1407c2b79: mov r9, r8
    r9 = v6214;

    // 0x1407c2b91: mov r10, rdi
    r10 = v6045;

    // 0x1407c2b94: sub r10, rsi
    r10 = t105;

    // 0x1407c2ba4: add r13, r10
    r13 = t106;

    // 0x1407c2bab: sub rdi, rsi
    rdi = t107;

    // 0x1407c2bae: sub rdi, r13
    rdi = v6304;

    // 0x1407c2bbb: add rdx, rdi
    rdx = t108;

    // 0x1407c2bc8: mov rbx, r12
    rbx = v5889;

    // 0x1407c2bcb: xor rbx, r8
    rbx = v6330;

    // 0x1407c2bd2: mov rcx, rbx
    rcx = v6341;

    // 0x1407c2bd9: mov rdi, rbx
    rdi = v6341;

    // 0x1407c2bed: mov rax, r12
    rax = v5889;

    // 0x1407c2bf0: xor rax, r9
    rax = v6370;

    // 0x1407c2bf7: mov rcx, rax
    rcx = v6381;

    // 0x1407c2bfe: mov r15, rax
    r15 = v6381;

    // 0x1407c2c30: mov r9, r12
    r9 = v5889;

    // 0x1407c2c33: xor r9, rax
    r9 = v6448;

    // 0x1407c2c3a: mov rcx, r9
    rcx = v6459;

    // 0x1407c2c41: mov rbx, r9
    rbx = v6459;

    // 0x1407c2c65: mov r9, qword ptr [rbp - 0x30]
    r9 = v3756;

    // 0x1407c2c73: mov r15, rcx
    r15 = v6526;

    // 0x1407c2c89: mov r9, r12
    r9 = v5889;

    // 0x1407c2c8c: xor r9, r8
    r9 = v6550;

    // 0x1407c2c93: mov rcx, r9
    rcx = v6561;

    // 0x1407c2c9a: mov rbx, r9
    rbx = v6561;

    // 0x1407c2cd5: mov r9, r12
    r9 = v5889;

    // 0x1407c2cd8: xor r9, rax
    r9 = v6631;

    // 0x1407c2cdf: mov rcx, r9
    rcx = v6642;

    // 0x1407c2ce6: mov rbx, r9
    rbx = v6642;

    // 0x1407c2cfa: add rbx, r10
    rbx = t109;

    // 0x1407c2cfd: sub rbx, rdx
    rbx = v6689;

    // 0x1407c2d00: sub rbx, r13
    rbx = v6697;

    // 0x1407c2d0d: add rax, rbx
    rax = t110;

    // 0x1407c2d10: add r11, qword ptr [rbp - 0x78]
    r11 = t111;

    // 0x1407c2d14: add r11, rsi
    r11 = t112;

    // 0x1407c2d17: add r11, r13
    r11 = v6731;

    // 0x1407c2d1a: add r11, rdx
    r11 = v6739;

    // 0x1407c2d27: add rcx, r11
    rcx = t113;

    // 0x1407c2d2e: add rcx, rax
    rcx = v6757;

    // 0x1407c2d31: mov rbx, rcx
    rbx = v6769;

    // 0x1407c2d45: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3010;

    // 0x1407c2d49: mov rcx, rsi
    rcx = v6792;

    // 0x1407c2d4c: and rcx, rdx
    rcx = t114;

    // 0x1407c2d4f: add rcx, rcx
    rcx = t115;

    // 0x1407c2d52: lea rax, [rsi + rdx]
    rax = t116;

    // 0x1407c2d56: mov rdi, rsi
    rdi = v6792;

    // 0x1407c2d59: mov rsi, rax
    rsi = v6811;

    // 0x1407c2d5c: sub rax, rcx
    rax = t117;

    // 0x1407c2d69: and rsi, rcx
    rsi = t118;

    // 0x1407c2d6c: and rax, rcx
    rax = t119;

    // 0x1407c2d6f: mov r11, rdi
    r11 = v6813;

    // 0x1407c2d72: shr r11, 0x27
    r11 = t120;

    // 0x1407c2d76: mov rcx, rdi
    rcx = v6813;

    // 0x1407c2d79: shr rcx, 0x26
    rcx = t121;

    // 0x1407c2d7d: and ecx, 0x35fc46
    rcx = t122;

    // 0x1407c2d88: seta dil
    rdi = t123;

    // 0x1407c2d8c: or edi, ecx
    rdi = t124;

    // 0x1407c2d91: adc r11d, 0
    r11 = t125;

    // 0x1407c2d9f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4806;

    // 0x1407c2da3: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4974;

    // 0x1407c2dae: sub r11d, edi
    r11 = t126;

    // 0x1407c2db1: add r11d, 0x11afe23
    r11 = t127;

    // 0x1407c2db8: shl r11, 0x27
    r11 = t128;

    // 0x1407c2dbc: or r11, rax
    r11 = t129;

    // 0x1407c2dbf: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5546;

    // 0x1407c2dc6: or rdi, qword ptr [rbp - 0x10]
    rdi = t130;

    // 0x1407c2dca: mov r8, qword ptr [rbp - 0x20]
    r8 = v6063;

    // 0x1407c2dce: mov rcx, r8
    rcx = v6967;

    // 0x1407c2dd1: mov r10, r15
    r10 = v6532;

    // 0x1407c2dd8: or rcx, r15
    rcx = v6969;

    // 0x1407c2ddb: mov rax, qword ptr [rbp - 0x80]
    rax = v5329;

    // 0x1407c2ddf: or rcx, rax
    rcx = t131;

    // 0x1407c2de2: or rcx, rdi
    rcx = t132;

    // 0x1407c2de5: mov rdx, rcx
    rdx = v7000;

    // 0x1407c2df2: imul r15, rax
    r15 = t133;

    // 0x1407c2e00: add rcx, r15
    rcx = t134;

    // 0x1407c2e03: imul rcx, rdi
    rcx = t135;

    // 0x1407c2e0b: or rdi, rax
    rdi = t136;

    // 0x1407c2e12: or rdx, r14
    rdx = v7007;

    // 0x1407c2e15: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6183;

    // 0x1407c2e19: or rdx, rsi
    rdx = v7058;

    // 0x1407c2e20: mov rax, qword ptr [rbp - 0x70]
    rax = v2984;

    // 0x1407c2e24: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2805;

    // 0x1407c2e2b: sub rax, rcx
    rax = t137;

    // 0x1407c2e2e: imul rax, rdx
    rax = t138;

    // 0x1407c2e32: add rax, rcx
    rax = t139;

    // 0x1407c2e39: mov rax, rcx
    rax = v7087;

    // 0x1407c2e3c: sub rax, r11
    rax = t140;

    // 0x1407c2e3f: mov rdx, rax
    rdx = v7122;

    // 0x1407c2e42: imul rdx, rdi
    rdx = t141;

    // 0x1407c2e46: mov rcx, r12
    rcx = v5889;

    // 0x1407c2e49: sub rcx, r11
    rcx = t142;

    // 0x1407c2e4c: lea r9, [rdx + r11]
    r9 = t143;

    // 0x1407c2e50: sub rcx, rdx
    rcx = t144;

    // 0x1407c2e53: sub rax, rdx
    rax = t145;

    // 0x1407c2e56: mov rdx, rcx
    rdx = v7148;

    // 0x1407c2e59: imul rdx, r8
    rdx = v7164;

    // 0x1407c2e5d: add r9, rdx
    r9 = t146;

    // 0x1407c2e60: sub rax, rdx
    rax = t147;

    // 0x1407c2e63: sub rcx, rdx
    rcx = t148;

    // 0x1407c2e66: mov rdx, rsi
    rdx = v7065;

    // 0x1407c2e69: mov r8, rsi
    r8 = v7065;

    // 0x1407c2e70: add r9, rdx
    r9 = v7170;

    // 0x1407c2e73: sub rcx, rdx
    rcx = v7186;

    // 0x1407c2e76: sub rax, rdx
    rax = v7178;

    // 0x1407c2e7d: add r9, rcx
    r9 = v7202;

    // 0x1407c2e80: sub rax, rcx
    rax = v7218;

    // 0x1407c2e87: add rax, r9
    rax = v7230;

    // 0x1407c2e8a: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1407c2ea4: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2835;

    // 0x1407c2eae: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x1407c2eb2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2930;

    // 0x1407c2eb9: sub rax, rsi
    rax = t149;

    // 0x1407c2ebc: sub rax, r13
    rax = t150;

    // 0x1407c2ec9: add rcx, rax
    rcx = t151;

    // 0x1407c2ed6: mov rax, rdx
    rax = v7284;

    // 0x1407c2f26: or r14, r8
    r14 = v7196;

    // 0x1407c2f29: mov rdx, r14
    rdx = v7401;

    // 0x1407c2f33: sub r10, rdx
    r10 = v7414;

    // 0x1407c2f43: sub rcx, rdx
    rcx = v7315;

    // 0x1407c2f49: add r13, rdx
    r13 = v7448;

    // 0x1407c2f4c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6532;

    // 0x1407c2f54: sub rcx, rax
    rcx = v7440;

    // 0x1407c2f57: add r13, rax
    r13 = v7456;

    // 0x1407c2f67: mov r10, qword ptr [rbp - 0x28]
    r10 = v6624;

    // 0x1407c2f6f: add rax, rcx
    rax = v7488;

    // 0x1407c2f77: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3010;

    // 0x1407c2f7b: mov rax, qword ptr [rbp - 0x108]
    rax = v2917;

    // 0x1407c2f82: sub rax, rdx
    rax = t152;

    // 0x1407c2f85: mov r8, qword ptr [rbp - 0x48]
    r8 = v7067;

    // 0x1407c2f89: imul rax, r8
    rax = t153;

    // 0x1407c2f8d: add rax, rdx
    rax = t154;

    // 0x1407c2f98: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2932;

    // 0x1407c2f9f: sub rcx, r11
    rcx = t155;

    // 0x1407c2fac: add rax, rcx
    rax = t156;

    // 0x1407c2fb6: sub rbx, r14
    rbx = v7582;

    // 0x1407c2fc6: sub rax, r14
    rax = v7570;

    // 0x1407c2fc9: add r14, r11
    r14 = v7336;

    // 0x1407c2fd0: mov rbx, rsi
    rbx = v7464;

    // 0x1407c2fd3: sub rax, rcx
    rax = v7608;

    // 0x1407c2fd6: add r14, rcx
    r14 = v7616;

    // 0x1407c2fe6: mov r11, r10
    r11 = v7496;

    // 0x1407c2fed: add rcx, rax
    rcx = v7648;

    // 0x1407c2ff8: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2945;

    // 0x1407c3013: mov rax, rdi
    rax = v7040;

    // 0x1407c3016: imul rax, rcx
    rax = t157;

    // 0x1407c301a: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4316;

    // 0x1407c3021: sub r10, rax
    r10 = t158;

    // 0x1407c3024: mov r14, qword ptr [rbp - 0x20]
    r14 = v6063;

    // 0x1407c3028: imul r10, r14
    r10 = v7709;

    // 0x1407c302c: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4365;

    // 0x1407c3033: sub rsi, rax
    rsi = t159;

    // 0x1407c3036: add rax, r10
    rax = t160;

    // 0x1407c3039: sub rsi, r10
    rsi = t161;

    // 0x1407c303c: sub rcx, rax
    rcx = t162;

    // 0x1407c303f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4406;

    // 0x1407c3046: add r10, rax
    r10 = t163;

    // 0x1407c3049: mov r13, qword ptr [rbp - 0x18]
    r13 = v6183;

    // 0x1407c304d: mov rax, r13
    rax = v7767;

    // 0x1407c3054: sub rsi, rax
    rsi = v7741;

    // 0x1407c3057: sub rcx, rax
    rcx = v7749;

    // 0x1407c305a: add r10, rax
    r10 = v7759;

    // 0x1407c3061: sub rcx, rsi
    rcx = v7783;

    // 0x1407c3064: add r10, rsi
    r10 = v7791;

    // 0x1407c306b: add r10, rcx
    r10 = v7811;

    // 0x1407c3076: mov rax, qword ptr [rbp - 0x70]
    rax = v7101;

    // 0x1407c3093: mov rax, qword ptr [rbp - 0x98]
    rax = v2997;

    // 0x1407c309a: add rax, r11
    rax = t164;

    // 0x1407c309d: imul rax, r8
    rax = t165;

    // 0x1407c30ae: add rax, rbx
    rax = t166;

    // 0x1407c30b9: add r11, rdx
    r11 = t167;

    // 0x1407c30bc: imul rdi, r11
    rdi = t168;

    // 0x1407c30c0: mov rax, qword ptr [rbp - 0xf8]
    rax = v4264;

    // 0x1407c30ca: sub rax, rdi
    rax = t169;

    // 0x1407c30cd: mov rcx, rax
    rcx = v7938;

    // 0x1407c30da: add rax, rcx
    rax = t170;

    // 0x1407c30dd: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4337;

    // 0x1407c30e7: mov rsi, r14
    rsi = v7717;

    // 0x1407c30ea: imul rax, r14
    rax = v7950;

    // 0x1407c30ee: sub rdx, rdi
    rdx = t171;

    // 0x1407c30f1: lea rcx, [rdi + rax]
    rcx = t172;

    // 0x1407c30f5: sub rdx, rax
    rdx = t173;

    // 0x1407c30f8: mov r8, rdx
    r8 = v7984;

    // 0x1407c30fb: mov rax, qword ptr [rbp - 0x78]
    rax = v2792;

    // 0x1407c30ff: mov r14, qword ptr [rbp - 0x58]
    r14 = v7363;

    // 0x1407c3117: sub r15, qword ptr [rbp - 0x30]
    r15 = t174;

    // 0x1407c3125: add rax, r15
    rax = t175;

    // 0x1407c3128: imul rax, rsi
    rax = v8034;

    // 0x1407c3130: sub r15, rax
    r15 = t176;

    // 0x1407c313d: add rsi, r15
    rsi = t177;

    // 0x1407c3144: sub r11, rcx
    r11 = t178;

    // 0x1407c314b: sub r8, r13
    r8 = v7992;

    // 0x1407c3158: add rdi, r8
    rdi = t179;

    // 0x1407c315b: add rbx, rcx
    rbx = t180;

    // 0x1407c315e: sub r11, r13
    r11 = v8072;

    // 0x1407c3161: add rbx, r13
    rbx = v8102;

    // 0x1407c3164: mov r10, qword ptr [rbp - 0x38]
    r10 = v6532;

    // 0x1407c316c: sub r11, rdi
    r11 = v8110;

    // 0x1407c316f: add rbx, rdi
    rbx = v8118;

    // 0x1407c3172: mov r13, qword ptr [rbp - 0x28]
    r13 = v6624;

    // 0x1407c317a: add rbx, r11
    rbx = v8140;

    // 0x1407c3192: add rcx, r9
    rcx = v8175;

    // 0x1407c31a7: add rcx, qword ptr [rbp - 0x50]
    rcx = t181;

    // 0x1407c31ab: imul rcx, qword ptr [rbp - 0x10]
    rcx = t182;

    // 0x1407c31b0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x1407c31b4: mov r8, qword ptr [rbp - 0x90]
    r8 = v2930;

    // 0x1407c31cb: add rdx, rcx
    rdx = t183;

    // 0x1407c31e0: imul rcx, qword ptr [rbp - 0x80]
    rcx = t184;

    // 0x1407c31e5: sub r15, rsi
    r15 = v8050;

    // 0x1407c31f2: add rdx, r15
    rdx = t185;

    // 0x1407c31f9: sub r15, rdx
    r15 = v8263;

    // 0x1407c3206: add rdi, r15
    rdi = t186;

    // 0x1407c320d: add rcx, r8
    rcx = t187;

    // 0x1407c3210: add rcx, qword ptr [rbp - 0x30]
    rcx = t188;

    // 0x1407c3214: add rcx, rax
    rcx = t189;

    // 0x1407c3217: add rcx, rsi
    rcx = v8323;

    // 0x1407c321a: add rcx, rdx
    rcx = v8331;

    // 0x1407c321d: add rcx, rdi
    rcx = v8339;

    // 0x1407c322a: add rax, rcx
    rax = t190;

    // 0x1407c322d: add rax, qword ptr [rbp - 0xa8]
    rax = t191;

    // 0x1407c323b: pop rbp
    rbp = v2057;

    // 0x1403f2793: mov rsp, r12
    rsp = v7258;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7250;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7502;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7539;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7662;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7823;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7842;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7897;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8154;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8429;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8405;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8399;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t192;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v4022;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8601;

    // 0x1401c0827: imul r8, rdx
    r8 = t193;

    // 0x1401c082b: mov r13, r8
    r13 = v8611;

    // 0x1401c082e: shr r13, 0x20
    r13 = t194;

    // 0x1401c0832: mov rcx, r8
    rcx = v8611;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t195;

    // 0x1401c0839: shr r13, cl
    r13 = t196;

    // 0x1401c083c: xor r13, r8
    r13 = t197;

    // 0x1401c083f: imul r13, rdx
    r13 = t198;

    // 0x1401c0843: xor r13, rbx
    r13 = t199;

    // 0x1401c0850: imul rcx, r13
    rcx = t200;

    // 0x1401c085e: xor r14, rcx
    r14 = t201;

    // 0x1401c0861: imul r14, rax
    r14 = t202;

    // 0x1401c086f: imul rax, r13
    rax = t203;

    // 0x1401c087a: neg rax
    rax = t204;

    // 0x1401c088b: imul rax, r13
    rax = t205;

    // 0x1401c0896: neg rax
    rax = t206;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t207;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t208;

    // 0x1401c08b8: xor rbp, rax
    rbp = t209;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8693;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t210;

    // 0x1401c08d0: sub rax, r12
    rax = t211;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8728;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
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
    *(uint8_t*)0x7fff001fee77 = t219;
    *(uint8_t*)0x7fff001fee76 = t220;
    *(uint8_t*)0x7fff001fee75 = t221;
    *(uint8_t*)0x7fff001fee74 = t222;
    *(uint8_t*)0x7fff001fee73 = t223;
    *(uint8_t*)0x7fff001fee72 = t224;
    *(uint8_t*)0x7fff001fee71 = t225;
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
    *(uint8_t*)0x7fff001fee97 = t226;
    *(uint8_t*)0x7fff001fee96 = t227;
    *(uint8_t*)0x7fff001fee95 = t228;
    *(uint8_t*)0x7fff001fee94 = t229;
    *(uint8_t*)0x7fff001fee93 = t230;
    *(uint8_t*)0x7fff001fee92 = t231;
    *(uint8_t*)0x7fff001fee91 = t232;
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
    *(uint8_t*)0x7fff001feecf = t233;
    *(uint8_t*)0x7fff001feece = t234;
    *(uint8_t*)0x7fff001feecd = t235;
    *(uint8_t*)0x7fff001feecc = t236;
    *(uint8_t*)0x7fff001feecb = t237;
    *(uint8_t*)0x7fff001feeca = t238;
    *(uint8_t*)0x7fff001feec9 = t239;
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
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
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
    *(uint8_t*)0x7fff001fef2f = t247;
    *(uint8_t*)0x7fff001fef2e = t248;
    *(uint8_t*)0x7fff001fef2d = t249;
    *(uint8_t*)0x7fff001fef2c = t250;
    *(uint8_t*)0x7fff001fef2b = t251;
    *(uint8_t*)0x7fff001fef2a = t252;
    *(uint8_t*)0x7fff001fef29 = t253;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t254;
    *(uint8_t*)0x7fff001fef3e = t255;
    *(uint8_t*)0x7fff001fef3d = t256;
    *(uint8_t*)0x7fff001fef3c = t257;
    *(uint8_t*)0x7fff001fef3b = t258;
    *(uint8_t*)0x7fff001fef3a = t259;
    *(uint8_t*)0x7fff001fef39 = t260;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t261;
    *(uint8_t*)0x7fff001fef46 = t262;
    *(uint8_t*)0x7fff001fef45 = t263;
    *(uint8_t*)0x7fff001fef44 = t264;
    *(uint8_t*)0x7fff001fef43 = t265;
    *(uint8_t*)0x7fff001fef42 = t266;
    *(uint8_t*)0x7fff001fef41 = t267;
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
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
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
    *(uint8_t*)0x7fff001fef97 = t275;
    *(uint8_t*)0x7fff001fef96 = t276;
    *(uint8_t*)0x7fff001fef95 = t277;
    *(uint8_t*)0x7fff001fef94 = t278;
    *(uint8_t*)0x7fff001fef93 = t279;
    *(uint8_t*)0x7fff001fef92 = t280;
    *(uint8_t*)0x7fff001fef91 = t281;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t282;
    *(uint8_t*)0x7fff001fef9e = t283;
    *(uint8_t*)0x7fff001fef9d = t284;
    *(uint8_t*)0x7fff001fef9c = t285;
    *(uint8_t*)0x7fff001fef9b = t286;
    *(uint8_t*)0x7fff001fef9a = t287;
    *(uint8_t*)0x7fff001fef99 = t288;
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
    *(uint8_t*)0x7fff001fefb7 = t289;
    *(uint8_t*)0x7fff001fefb6 = t290;
    *(uint8_t*)0x7fff001fefb5 = t291;
    *(uint8_t*)0x7fff001fefb4 = t292;
    *(uint8_t*)0x7fff001fefb3 = t293;
    *(uint8_t*)0x7fff001fefb2 = t294;
    *(uint8_t*)0x7fff001fefb1 = t295;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403babb4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426757a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426757b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407c1fb6: push rbp
    *(uint8_t*)0x7fff001fee37 = t268;
    *(uint8_t*)0x7fff001fee36 = t269;
    *(uint8_t*)0x7fff001fee35 = t270;
    *(uint8_t*)0x7fff001fee34 = t271;
    *(uint8_t*)0x7fff001fee33 = t272;
    *(uint8_t*)0x7fff001fee32 = t273;
    *(uint8_t*)0x7fff001fee31 = t274;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407c1fc5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x32;
    *(uint8_t*)0x7fff001fedbe = 0x69;
    *(uint8_t*)0x7fff001fedbd = 0xe3;
    *(uint8_t*)0x7fff001fedbc = 0x6b;
    *(uint8_t*)0x7fff001fedbb = 0x1;
    *(uint8_t*)0x7fff001fedba = 0x40;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1407c1fce: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t296;
    *(uint8_t*)0x7fff001fed26 = t297;
    *(uint8_t*)0x7fff001fed25 = t298;
    *(uint8_t*)0x7fff001fed24 = t299;
    *(uint8_t*)0x7fff001fed23 = t300;
    *(uint8_t*)0x7fff001fed22 = t301;
    *(uint8_t*)0x7fff001fed21 = t302;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x1407c1fda: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t303;
    *(uint8_t*)0x7fff001fedde = t304;
    *(uint8_t*)0x7fff001feddd = t305;
    *(uint8_t*)0x7fff001feddc = t306;
    *(uint8_t*)0x7fff001feddb = t307;
    *(uint8_t*)0x7fff001fedda = t308;
    *(uint8_t*)0x7fff001fedd9 = t309;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x1407c200c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2f477d71d734a814;

    // 0x1407c2046: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t310;
    *(uint8_t*)0x7fff001fed2e = t311;
    *(uint8_t*)0x7fff001fed2d = t312;
    *(uint8_t*)0x7fff001fed2c = t313;
    *(uint8_t*)0x7fff001fed2b = t314;
    *(uint8_t*)0x7fff001fed2a = t315;
    *(uint8_t*)0x7fff001fed29 = t316;
    *(uint64_t*)0x7fff001fed28 = v2917;

    // 0x1407c205d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t317;
    *(uint8_t*)0x7fff001fedae = t318;
    *(uint8_t*)0x7fff001fedad = t319;
    *(uint8_t*)0x7fff001fedac = t320;
    *(uint8_t*)0x7fff001fedab = t321;
    *(uint8_t*)0x7fff001fedaa = t322;
    *(uint8_t*)0x7fff001feda9 = t323;
    *(uint64_t*)0x7fff001feda8 = v2932;

    // 0x1407c206c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2945;

    // 0x1407c207b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t324;
    *(uint8_t*)0x7fff001fee1e = t325;
    *(uint8_t*)0x7fff001fee1d = t326;
    *(uint8_t*)0x7fff001fee1c = t327;
    *(uint8_t*)0x7fff001fee1b = t328;
    *(uint8_t*)0x7fff001fee1a = t329;
    *(uint8_t*)0x7fff001fee19 = t330;
    *(uint64_t*)0x7fff001fee18 = v2958;

    // 0x1407c2087: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
    *(uint64_t*)0x7fff001fee20 = v2971;

    // 0x1407c2093: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t338;
    *(uint8_t*)0x7fff001fedc6 = t339;
    *(uint8_t*)0x7fff001fedc5 = t340;
    *(uint8_t*)0x7fff001fedc4 = t341;
    *(uint8_t*)0x7fff001fedc3 = t342;
    *(uint8_t*)0x7fff001fedc2 = t343;
    *(uint8_t*)0x7fff001fedc1 = t344;
    *(uint64_t*)0x7fff001fedc0 = v2984;

    // 0x1407c209f: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t345;
    *(uint8_t*)0x7fff001fed9e = t346;
    *(uint8_t*)0x7fff001fed9d = t347;
    *(uint8_t*)0x7fff001fed9c = t348;
    *(uint8_t*)0x7fff001fed9b = t349;
    *(uint8_t*)0x7fff001fed9a = t350;
    *(uint8_t*)0x7fff001fed99 = t351;
    *(uint64_t*)0x7fff001fed98 = v2997;

    // 0x1407c20ae: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t352;
    *(uint8_t*)0x7fff001fedd6 = t353;
    *(uint8_t*)0x7fff001fedd5 = t354;
    *(uint8_t*)0x7fff001fedd4 = t355;
    *(uint8_t*)0x7fff001fedd3 = t356;
    *(uint8_t*)0x7fff001fedd2 = t357;
    *(uint8_t*)0x7fff001fedd1 = t358;
    *(uint64_t*)0x7fff001fedd0 = v3010;

    // 0x1407c20bc: mov qword ptr [rdi + r8], r10
    *(uint8_t*)0x7fff001fed97 = t324;
    *(uint8_t*)0x7fff001fed96 = t325;
    *(uint8_t*)0x7fff001fed95 = t326;
    *(uint8_t*)0x7fff001fed94 = t327;
    *(uint8_t*)0x7fff001fed93 = t328;
    *(uint8_t*)0x7fff001fed92 = t329;
    *(uint8_t*)0x7fff001fed91 = t330;
    *(uint64_t*)0x7fff001fed90 = v2958;

    // 0x1407c20f4: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fed97 = t359;
    *(uint8_t*)0x7fff001fed96 = t360;
    *(uint8_t*)0x7fff001fed95 = t361;
    *(uint8_t*)0x7fff001fed94 = t362;
    *(uint8_t*)0x7fff001fed93 = t363;
    *(uint8_t*)0x7fff001fed92 = t364;
    *(uint8_t*)0x7fff001fed91 = t365;
    *(uint64_t*)0x7fff001fed90 = v2895;

    // 0x1407c212c: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x1407c2164: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x7fff001fed97 = t310;
    *(uint8_t*)0x7fff001fed96 = t311;
    *(uint8_t*)0x7fff001fed95 = t312;
    *(uint8_t*)0x7fff001fed94 = t313;
    *(uint8_t*)0x7fff001fed93 = t314;
    *(uint8_t*)0x7fff001fed92 = t315;
    *(uint8_t*)0x7fff001fed91 = t316;
    *(uint64_t*)0x7fff001fed90 = v2917;

    // 0x1407c219c: mov qword ptr [rdi + rsi], r13
    *(uint8_t*)0x7fff001fed97 = t345;
    *(uint8_t*)0x7fff001fed96 = t346;
    *(uint8_t*)0x7fff001fed95 = t347;
    *(uint8_t*)0x7fff001fed94 = t348;
    *(uint8_t*)0x7fff001fed93 = t349;
    *(uint8_t*)0x7fff001fed92 = t350;
    *(uint8_t*)0x7fff001fed91 = t351;
    *(uint64_t*)0x7fff001fed90 = v2997;

    // 0x1407c21d8: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x7fff001fed97 = t366;
    *(uint8_t*)0x7fff001fed96 = t367;
    *(uint8_t*)0x7fff001fed95 = t368;
    *(uint8_t*)0x7fff001fed94 = t369;
    *(uint8_t*)0x7fff001fed93 = t370;
    *(uint8_t*)0x7fff001fed92 = t371;
    *(uint8_t*)0x7fff001fed91 = t372;
    *(uint64_t*)0x7fff001fed90 = v3335;

    // 0x1407c2200: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x1407c2214: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fed97 = t338;
    *(uint8_t*)0x7fff001fed96 = t339;
    *(uint8_t*)0x7fff001fed95 = t340;
    *(uint8_t*)0x7fff001fed94 = t341;
    *(uint8_t*)0x7fff001fed93 = t342;
    *(uint8_t*)0x7fff001fed92 = t343;
    *(uint8_t*)0x7fff001fed91 = t344;
    *(uint64_t*)0x7fff001fed90 = v2984;

    // 0x1407c2266: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fed90 = v3479;

    // 0x1407c229b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2863;

    // 0x1407c22af: mov qword ptr [rdi + rsi], rdx
    *(uint64_t*)0x7fff001fed90 = v3460;

    // 0x1407c2304: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x38fc9b837cd980d;

    // 0x1407c2307: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1407c2318: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x38fc9b837cd980e;

    // 0x1407c2355: cmp r14, r10
    *(bytes<0>*)<sym> = 0xf2de9a82dbc5b6c2;

    // 0x1407c235b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3756;

    // 0x1407c2369: mov qword ptr [r10 + rdx], rsi
    *(uint8_t*)0x7fff001fed97 = 0x50;
    *(uint8_t*)0x7fff001fed96 = 0x2d;
    *(uint8_t*)0x7fff001fed95 = 0x54;
    *(uint8_t*)0x7fff001fed94 = 0xba;
    *(uint8_t*)0x7fff001fed93 = 0x85;
    *(uint8_t*)0x7fff001fed92 = 0xec;
    *(uint8_t*)0x7fff001fed91 = 0x94;
    *(uint64_t*)0x7fff001fed90 = v3655;

    // 0x1407c2399: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3823;

    // 0x1407c23d6: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1407c2403: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3694;

    // 0x1407c2437: mov qword ptr [r9 + r11], r10
    *(uint8_t*)0x7fff001ff03f = t373;
    *(uint8_t*)0x7fff001ff03e = t374;
    *(uint8_t*)0x7fff001ff03d = t375;
    *(uint8_t*)0x7fff001ff03c = t376;
    *(uint8_t*)0x7fff001ff03b = t377;
    *(uint8_t*)0x7fff001ff03a = t378;
    *(uint8_t*)0x7fff001ff039 = t379;
    *(uint64_t*)0x7fff001ff038 = v4022;

    // 0x1407c24dd: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4234;

    // 0x1407c24fb: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x9b;
    *(uint8_t*)0x7fff001fed3e = 0xfe;
    *(uint8_t*)0x7fff001fed3d = 0x4a;
    *(uint8_t*)0x7fff001fed3c = 0x17;
    *(uint8_t*)0x7fff001fed3b = 0xdb;
    *(uint8_t*)0x7fff001fed3a = 0x1b;
    *(uint8_t*)0x7fff001fed39 = 0x8e;
    *(uint64_t*)0x7fff001fed38 = v4264;

    // 0x1407c2506: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2930;

    // 0x1407c250d: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0xca;
    *(uint8_t*)0x7fff001fed5e = 0xb8;
    *(uint8_t*)0x7fff001fed5d = 0x4c;
    *(uint8_t*)0x7fff001fed5c = 0x34;
    *(uint8_t*)0x7fff001fed5b = 0xb;
    *(uint8_t*)0x7fff001fed5a = 0xcb;
    *(uint8_t*)0x7fff001fed59 = 0xc3;
    *(uint64_t*)0x7fff001fed58 = v4282;

    // 0x1407c2524: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xcf;
    *(uint8_t*)0x7fff001fed4e = 0xae;
    *(uint8_t*)0x7fff001fed4d = 0x4c;
    *(uint8_t*)0x7fff001fed4c = 0xb7;
    *(uint8_t*)0x7fff001fed4b = 0x65;
    *(uint8_t*)0x7fff001fed4a = 0x83;
    *(uint8_t*)0x7fff001fed49 = 0xdb;
    *(uint64_t*)0x7fff001fed48 = v4316;

    // 0x1407c2538: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x79;
    *(uint8_t*)0x7fff001fed46 = 0x1b;
    *(uint8_t*)0x7fff001fed45 = 0x33;
    *(uint8_t*)0x7fff001fed44 = 0x8d;
    *(uint8_t*)0x7fff001fed43 = 0x41;
    *(uint8_t*)0x7fff001fed42 = 0x4f;
    *(uint8_t*)0x7fff001fed41 = 0x87;
    *(uint64_t*)0x7fff001fed40 = v4337;

    // 0x1407c254f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xc1;
    *(uint8_t*)0x7fff001fed56 = 0x36;
    *(uint8_t*)0x7fff001fed55 = 0xd;
    *(uint8_t*)0x7fff001fed54 = 0x55;
    *(uint8_t*)0x7fff001fed53 = 0xa5;
    *(uint8_t*)0x7fff001fed52 = 0x40;
    *(uint8_t*)0x7fff001fed51 = 0xf2;
    *(uint64_t*)0x7fff001fed50 = v4365;

    // 0x1407c2577: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x30;
    *(uint8_t*)0x7fff001fed66 = 0x51;
    *(uint8_t*)0x7fff001fed65 = 0xb3;
    *(uint8_t*)0x7fff001fed64 = 0x48;
    *(uint8_t*)0x7fff001fed63 = 0x9a;
    *(uint8_t*)0x7fff001fed62 = 0x7c;
    *(uint8_t*)0x7fff001fed61 = 0x24;
    *(uint64_t*)0x7fff001fed60 = v4406;

    // 0x1407c25c6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4521;

    // 0x1407c25d0: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4548;

    // 0x1407c261c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4631;

    // 0x1407c2630: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4660;

    // 0x1407c26a9: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4806;

    // 0x1407c2744: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x1c;
    *(uint8_t*)0x7fff001fed71 = 0x7;
    *(uint64_t*)0x7fff001fed70 = v4974;

    // 0x1407c280e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5208;

    // 0x1407c281a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5225;

    // 0x1407c2861: cmp rsi, rax
    *(bytes<0>*)<sym> = t380;

    // 0x1407c286c: and eax, r12d
    *(bytes<0>*)<sym> = t381;

    // 0x1407c2872: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t382;
    *(uint8_t*)0x7fff001fedb6 = t383;
    *(uint8_t*)0x7fff001fedb5 = t384;
    *(uint8_t*)0x7fff001fedb4 = t385;
    *(uint8_t*)0x7fff001fedb3 = t386;
    *(uint8_t*)0x7fff001fedb2 = t387;
    *(uint8_t*)0x7fff001fedb1 = t388;
    *(uint64_t*)0x7fff001fedb0 = v5329;

    // 0x1407c292e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5546;

    // 0x1407c297f: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4433;

    // 0x1407c298b: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4433;

    // 0x1407c29a9: cmp rdi, rax
    *(bytes<0>*)<sym> = t389;

    // 0x1407c29b4: movzx eax, sil
    *(bytes<0>*)<sym> = t390;
    *(bytes<0>*)<sym> = t391;

    // 0x1407c29b8: and ecx, eax
    *(bytes<0>*)<sym> = t392;

    // 0x1407c29bd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
    *(uint64_t*)0x7fff001fee20 = v5703;

    // 0x1407c29f0: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t400;
    *(uint8_t*)0x7fff001fede6 = t401;
    *(uint8_t*)0x7fff001fede5 = t402;
    *(uint8_t*)0x7fff001fede4 = t403;
    *(uint8_t*)0x7fff001fede3 = t404;
    *(uint8_t*)0x7fff001fede2 = t405;
    *(uint8_t*)0x7fff001fede1 = t406;
    *(uint64_t*)0x7fff001fede0 = v5774;

    // 0x1407c2ac2: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x5f;
    *(uint8_t*)0x7fff001fed7e = 0x59;
    *(uint8_t*)0x7fff001fed7d = 0xe0;
    *(uint8_t*)0x7fff001fed7c = 0xad;
    *(uint8_t*)0x7fff001fed7b = 0xef;
    *(uint8_t*)0x7fff001fed7a = 0x5c;
    *(uint8_t*)0x7fff001fed79 = 0x63;
    *(uint64_t*)0x7fff001fed78 = v2835;

    // 0x1407c2ae7: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6063;

    // 0x1407c2b29: mov dword ptr [r15 + rbx], ecx
    *(uint8_t*)0x7fff001ff023 = t407;
    *(uint8_t*)0x7fff001ff022 = t408;
    *(uint8_t*)0x7fff001ff021 = t409;
    *(uint8_t*)0x7fff001ff020 = t410;
    *(uint32_t*)0x7fff001ff020 = t411;

    // 0x1407c2b44: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9a33a198f5656b0f;

    // 0x1407c2b5a: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6183;

    // 0x1407c2b8d: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xce;
    *(uint8_t*)0x7fff001fedf6 = 0xe;
    *(uint8_t*)0x7fff001fedf5 = 0xdd;
    *(uint8_t*)0x7fff001fedf4 = 0x6e;
    *(uint8_t*)0x7fff001fedf3 = 0x2;
    *(uint8_t*)0x7fff001fedf2 = 0x62;
    *(uint8_t*)0x7fff001fedf1 = 0x78;
    *(uint64_t*)0x7fff001fedf0 = v6254;

    // 0x1407c2cb8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf2e718f831704c91;

    // 0x1407c2d34: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t412;
    *(uint8_t*)0x7fff001fed8e = t413;
    *(uint8_t*)0x7fff001fed8d = t414;
    *(uint8_t*)0x7fff001fed8c = t415;
    *(uint8_t*)0x7fff001fed8b = t416;
    *(uint8_t*)0x7fff001fed8a = t417;
    *(uint8_t*)0x7fff001fed89 = t418;
    *(uint64_t*)0x7fff001fed88 = v6769;

    // 0x1407c2d7d: and ecx, 0x35fc46
    *(bytes<0>*)<sym> = t419;

    // 0x1407c2d85: cmp rax, rsi
    *(bytes<0>*)<sym> = t420;

    // 0x1407c2d8c: or edi, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x1407c2d8e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t422;

    // 0x1407c2d91: adc r11d, 0
    *(bytes<0>*)<sym> = t423;

    // 0x1407c2daa: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6913;

    // 0x1407c2dae: sub r11d, edi
    *(bytes<0>*)<sym> = t424;

    // 0x1407c2db1: add r11d, 0x11afe23
    *(bytes<0>*)<sym> = t425;

    // 0x1407c2dd4: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6532;

    // 0x1407c2e07: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t426;
    *(uint8_t*)0x7fff001fee06 = t427;
    *(uint8_t*)0x7fff001fee05 = t428;
    *(uint8_t*)0x7fff001fee04 = t429;
    *(uint8_t*)0x7fff001fee03 = t430;
    *(uint8_t*)0x7fff001fee02 = t431;
    *(uint8_t*)0x7fff001fee01 = t432;
    *(uint64_t*)0x7fff001fee00 = v7025;

    // 0x1407c2e0e: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6624;

    // 0x1407c2e1c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t433;
    *(uint8_t*)0x7fff001fedee = t434;
    *(uint8_t*)0x7fff001feded = t435;
    *(uint8_t*)0x7fff001fedec = t436;
    *(uint8_t*)0x7fff001fedeb = t437;
    *(uint8_t*)0x7fff001fedea = t438;
    *(uint8_t*)0x7fff001fede9 = t439;
    *(uint64_t*)0x7fff001fede8 = v7067;

    // 0x1407c2e35: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t440;
    *(uint8_t*)0x7fff001fedc6 = t441;
    *(uint8_t*)0x7fff001fedc5 = t442;
    *(uint8_t*)0x7fff001fedc4 = t443;
    *(uint8_t*)0x7fff001fedc3 = t444;
    *(uint8_t*)0x7fff001fedc2 = t445;
    *(uint8_t*)0x7fff001fedc1 = t446;
    *(uint64_t*)0x7fff001fedc0 = v7101;

    // 0x1407c2e91: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t447;
    *(uint8_t*)0x7fff001fee46 = t448;
    *(uint8_t*)0x7fff001fee45 = t449;
    *(uint8_t*)0x7fff001fee44 = t450;
    *(uint8_t*)0x7fff001fee43 = t451;
    *(uint8_t*)0x7fff001fee42 = t452;
    *(uint8_t*)0x7fff001fee41 = t453;
    *(uint64_t*)0x7fff001fee40 = v6777;

    // 0x1407c2e95: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t454;
    *(uint8_t*)0x7fff001fee4e = t455;
    *(uint8_t*)0x7fff001fee4d = t456;
    *(uint8_t*)0x7fff001fee4c = t457;
    *(uint8_t*)0x7fff001fee4b = t458;
    *(uint8_t*)0x7fff001fee4a = t459;
    *(uint8_t*)0x7fff001fee49 = t460;
    *(uint64_t*)0x7fff001fee48 = v7250;

    // 0x1407c2f10: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x77;
    *(uint8_t*)0x7fff001fedde = 0xed;
    *(uint8_t*)0x7fff001feddd = 0x61;
    *(uint8_t*)0x7fff001feddc = 0x2a;
    *(uint8_t*)0x7fff001feddb = 0xeb;
    *(uint8_t*)0x7fff001fedda = 0x2f;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v7363;

    // 0x1407c2f72: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0x64;
    *(uint64_t*)0x7fff001fee70 = v7502;

    // 0x1407c2f90: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t461;
    *(uint8_t*)0x7fff001feece = t462;
    *(uint8_t*)0x7fff001feecd = t463;
    *(uint8_t*)0x7fff001feecc = t464;
    *(uint8_t*)0x7fff001feecb = t465;
    *(uint8_t*)0x7fff001feeca = t466;
    *(uint8_t*)0x7fff001feec9 = t467;
    *(uint64_t*)0x7fff001feec8 = v7539;

    // 0x1407c2ff0: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0xbe;
    *(uint8_t*)0x7fff001fef2e = 0x8f;
    *(uint8_t*)0x7fff001fef2d = 0xec;
    *(uint8_t*)0x7fff001fef2c = 0x1a;
    *(uint8_t*)0x7fff001fef2b = 0xaf;
    *(uint8_t*)0x7fff001fef2a = 0xf3;
    *(uint8_t*)0x7fff001fef29 = 0xe4;
    *(uint64_t*)0x7fff001fef28 = v7662;

    // 0x1407c306e: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t468;
    *(uint8_t*)0x7fff001fef36 = t469;
    *(uint8_t*)0x7fff001fef35 = t470;
    *(uint8_t*)0x7fff001fef34 = t471;
    *(uint8_t*)0x7fff001fef33 = t472;
    *(uint8_t*)0x7fff001fef32 = t473;
    *(uint8_t*)0x7fff001fef31 = t474;
    *(uint64_t*)0x7fff001fef30 = v7823;

    // 0x1407c307a: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t475;
    *(uint8_t*)0x7fff001fef96 = t476;
    *(uint8_t*)0x7fff001fef95 = t477;
    *(uint8_t*)0x7fff001fef94 = t478;
    *(uint8_t*)0x7fff001fef93 = t479;
    *(uint8_t*)0x7fff001fef92 = t480;
    *(uint8_t*)0x7fff001fef91 = t481;
    *(uint64_t*)0x7fff001fef90 = v7842;

    // 0x1407c30b1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t482;
    *(uint8_t*)0x7fff001fef9e = t483;
    *(uint8_t*)0x7fff001fef9d = t484;
    *(uint8_t*)0x7fff001fef9c = t485;
    *(uint8_t*)0x7fff001fef9b = t486;
    *(uint8_t*)0x7fff001fef9a = t487;
    *(uint8_t*)0x7fff001fef99 = t488;
    *(uint64_t*)0x7fff001fef98 = v7897;

    // 0x1407c317d: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t489;
    *(uint8_t*)0x7fff001fefb6 = t490;
    *(uint8_t*)0x7fff001fefb5 = t491;
    *(uint8_t*)0x7fff001fefb4 = t492;
    *(uint8_t*)0x7fff001fefb3 = t493;
    *(uint8_t*)0x7fff001fefb2 = t494;
    *(uint8_t*)0x7fff001fefb1 = t495;
    *(uint64_t*)0x7fff001fefb0 = v8154;

    // 0x1407c3195: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8183;

    // 0x1407c31ce: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t496;
    *(uint8_t*)0x7fff001fefe6 = t497;
    *(uint8_t*)0x7fff001fefe5 = t498;
    *(uint8_t*)0x7fff001fefe4 = t499;
    *(uint8_t*)0x7fff001fefe3 = t500;
    *(uint8_t*)0x7fff001fefe2 = t501;
    *(uint8_t*)0x7fff001fefe1 = t502;
    *(uint64_t*)0x7fff001fefe0 = v8238;

    // 0x1403f2796: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x1403f279b;

    // 0x1403f27a3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x27;
    *(uint64_t*)0x7fff001feff8 = 0x1403f27a7;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t503;
    *(uint8_t*)0x7fff001feff6 = t504;
    *(uint8_t*)0x7fff001feff5 = t505;
    *(uint8_t*)0x7fff001feff4 = t506;
    *(uint8_t*)0x7fff001feff3 = t507;
    *(uint8_t*)0x7fff001feff2 = t508;
    *(uint8_t*)0x7fff001feff1 = t509;
    *(uint64_t*)0x7fff001feff0 = v8435;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t510;
    *(uint8_t*)0x7fff001fefee = t511;
    *(uint8_t*)0x7fff001fefed = t512;
    *(uint8_t*)0x7fff001fefec = t513;
    *(uint8_t*)0x7fff001fefeb = t514;
    *(uint8_t*)0x7fff001fefea = t515;
    *(uint8_t*)0x7fff001fefe9 = t516;
    *(uint64_t*)0x7fff001fefe8 = v8411;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t517;
    *(uint8_t*)0x7fff001fefe6 = t518;
    *(uint8_t*)0x7fff001fefe5 = t519;
    *(uint8_t*)0x7fff001fefe4 = t520;
    *(uint8_t*)0x7fff001fefe3 = t521;
    *(uint8_t*)0x7fff001fefe2 = t522;
    *(uint8_t*)0x7fff001fefe1 = t523;
    *(uint64_t*)0x7fff001fefe0 = v8433;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8409;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t524;
    *(uint8_t*)0x7fff001fefd6 = t525;
    *(uint8_t*)0x7fff001fefd5 = t526;
    *(uint8_t*)0x7fff001fefd4 = t527;
    *(uint8_t*)0x7fff001fefd3 = t528;
    *(uint8_t*)0x7fff001fefd2 = t529;
    *(uint8_t*)0x7fff001fefd1 = t530;
    *(uint64_t*)0x7fff001fefd0 = v8419;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t531;
    *(uint8_t*)0x7fff001fefce = t532;
    *(uint8_t*)0x7fff001fefcd = t533;
    *(uint8_t*)0x7fff001fefcc = t534;
    *(uint8_t*)0x7fff001fefcb = t535;
    *(uint8_t*)0x7fff001fefca = t536;
    *(uint8_t*)0x7fff001fefc9 = t537;
    *(uint64_t*)0x7fff001fefc8 = v8451;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t538;
    *(uint8_t*)0x7fff001fefc6 = t539;
    *(uint8_t*)0x7fff001fefc5 = t540;
    *(uint8_t*)0x7fff001fefc4 = t541;
    *(uint8_t*)0x7fff001fefc3 = t542;
    *(uint8_t*)0x7fff001fefc2 = t543;
    *(uint8_t*)0x7fff001fefc1 = t544;
    *(uint64_t*)0x7fff001fefc0 = v8441;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t545;
    *(uint8_t*)0x7fff001fefbe = t546;
    *(uint8_t*)0x7fff001fefbd = t547;
    *(uint8_t*)0x7fff001fefbc = t548;
    *(uint8_t*)0x7fff001fefbb = t549;
    *(uint8_t*)0x7fff001fefba = t550;
    *(uint8_t*)0x7fff001fefb9 = t551;
    *(uint64_t*)0x7fff001fefb8 = v8449;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t552;
    *(uint8_t*)0x7fff001fef16 = t553;
    *(uint8_t*)0x7fff001fef15 = t554;
    *(uint8_t*)0x7fff001fef14 = t555;
    *(uint8_t*)0x7fff001fef13 = t556;
    *(uint8_t*)0x7fff001fef12 = t557;
    *(uint8_t*)0x7fff001fef11 = t558;
    *(uint64_t*)0x7fff001fef10 = v8455;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    *(bytes<0>*)<sym> = t411;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t559;
    *(uint8_t*)0xc7ac146427047829 = t559;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t560;
    *(uint8_t*)0xc7ac146427047829 = t560;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t561;
    *(uint8_t*)0xc7ac146427047829 = t561;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t562;
    *(uint8_t*)0xc7ac146427047829 = t562;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t563;
    *(uint8_t*)0xc7ac146427047829 = t563;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t564;
    *(uint8_t*)0xc7ac146427047829 = t564;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t565;
    *(uint8_t*)0xc7ac146427047829 = t565;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t566;
    *(uint8_t*)0xc7ac146427047829 = t566;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t567;
    *(uint8_t*)0xc7ac146427047829 = t567;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t568;
    *(uint8_t*)0xc7ac146427047829 = t568;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t569;
    *(uint8_t*)0xc7ac146427047829 = t569;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t570;
    *(uint8_t*)0xc7ac146427047829 = t570;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t571;
    *(uint8_t*)0xc7ac146427047829 = t571;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t572;
    *(uint8_t*)0xc7ac146427047829 = t572;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t573;
    *(uint8_t*)0xc7ac146427047829 = t573;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t574;
    *(uint8_t*)0xc7ac146427047829 = t574;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t575;
    *(uint8_t*)0xc7ac146427047829 = t575;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t576;
    *(uint8_t*)0xc7ac146427047829 = t576;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t577;
    *(uint8_t*)0xc7ac146427047829 = t577;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t578;
    *(uint8_t*)0xc7ac146427047829 = t578;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t579;
    *(uint8_t*)0xc7ac146427047829 = t579;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t580;
    *(uint8_t*)0xc7ac146427047829 = t580;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t581;
    *(uint8_t*)0xc7ac146427047829 = t581;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t582;
    *(uint8_t*)0xc7ac146427047829 = t582;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t583;
    *(uint8_t*)0xc7ac146427047829 = t583;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t584;
    *(uint8_t*)0xc7ac146427047829 = t584;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t585;
    *(uint8_t*)0xc7ac146427047829 = t585;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t586;
    *(uint8_t*)0xc7ac146427047829 = t586;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t587;
    *(uint8_t*)0xc7ac146427047829 = t587;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t588;
    *(uint8_t*)0xc7ac146427047829 = t588;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t589;
    *(uint8_t*)0xc7ac146427047829 = t589;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t590;
    *(uint8_t*)0xc7ac146427047829 = t590;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t591;
    *(uint8_t*)0xc7ac146427047829 = t591;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t592;
    *(uint8_t*)0xc7ac146427047829 = t592;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t593;
    *(uint8_t*)0xc7ac146427047829 = t593;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t594;
    *(uint8_t*)0xc7ac146427047829 = t594;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t595;
    *(uint8_t*)0xc7ac146427047829 = t595;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t596;
    *(uint8_t*)0xc7ac146427047829 = t596;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t597;
    *(uint8_t*)0xc7ac146427047829 = t597;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t598;
    *(uint8_t*)0xc7ac146427047829 = t598;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t599;
    *(uint8_t*)0xc7ac146427047829 = t599;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t600;
    *(uint8_t*)0xc7ac146427047829 = t600;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t601;
    *(uint8_t*)0xc7ac146427047829 = t601;
```
