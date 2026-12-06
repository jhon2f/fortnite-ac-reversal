# Devirtualized pseudocode — chain driver_1403a689b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a689b` |
| seed | `0x7162864447e6e902` |
| insns_emulated | `3613` |
| expected_insns | `1604` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3e4e7b5be2d167f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1544 |
| raw mem_writes | 5303 |
| stmts after lifting | 3095 |
| constant-only writes before fold | 1752 |
| constant-only writes after fold  | 1752 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 1100 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.95 |

## Final register state (meta.final_regs)

```
   rax = 0x3e4e7b5be2d158f8
   rcx = 0x909a2d48724c3e38
   rdx = 0x9b64fffc71006ba0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x3e4e7b5be2d167f2
```

## CSE common sub-expressions

```
    t1 = (v4759 - v4713)
    t2 = (v4761 - v4755)
    t3 = (v4769 + v4781)
    t4 = (v4845 - v4781)
    t5 = (v4861 + v4853)
    t6 = (v5618 ^ v5614)
    t7 = (v5620 * v5614)
    t8 = (v5631 >> 0x3c)
    t9 = (v5640 >> 0x20)
   t10 = (v5642 >> (zext<64>(extract<7:0>(v5633)) & 0x3f))
   t11 = (v5649 ^ v5627)
   t12 = (v5665 ^ v5663)
   t13 = (v5667 * v5663)
   t14 = (v5678 >> 0x3c)
   t15 = (v5687 >> 0x20)
   t16 = (v5689 >> (zext<64>(extract<7:0>(v5680)) & 0x3f))
   t17 = (v5656 * v5614)
   t18 = (v5696 ^ v5674)
   t19 = (v5707 * v5663)
   t20 = (v5703 ^ v5714)
   t21 = (v5727 ^ v5725)
   t22 = (v5729 * v5725)
   t23 = (v5740 >> 0x3c)
   t24 = (v5749 >> 0x20)
   t25 = (v5751 >> (zext<64>(extract<7:0>(v5742)) & 0x3f))
   t26 = (v5765 ^ v5718)
   t27 = (v5758 ^ v5736)
   t28 = (v5774 * v5725)
   t29 = (v5781 ^ v5714)
   t30 = (v5792 ^ v5785)
   t31 = (v5794 | v5767)
   t32 = (v5810 ^ v5808)
   t33 = (v5814 * v5808)
   t34 = (v5825 >> 0x3c)
   t35 = (v5834 >> 0x20)
   t36 = (v5836 >> (zext<64>(extract<7:0>(v5827)) & 0x3f))
   t37 = (v5843 ^ v5821)
   t38 = (v5850 * v5808)
   t39 = (v5857 ^ v5714)
   t40 = (v5868 ^ v5861)
   t41 = (v5870 | v5801)
   t42 = concat(0x0, ((v6011 == 1) ? 0x1 : 0x0))
   t43 = (v6017 ^ v6015)
   t44 = (v6019 * v6015)
   t45 = (v6030 >> 0x3c)
   t46 = (v6039 >> 0x20)
   t47 = (v6041 >> (zext<64>(extract<7:0>(v6032)) & 0x3f))
   t48 = zext<?>(v6055)
   t49 = (v6048 ^ v6026)
   t50 = (v6074 * v6015)
   t51 = (v6081 ^ v5714)
   t52 = (v6092 - v5995)
   t53 = (v6112 ^ v6108)
   t54 = (v6114 * v6108)
   t55 = (v6125 >> 0x3c)
   t56 = (v6134 >> 0x20)
   t57 = (v6136 >> (zext<64>(extract<7:0>(v6127)) & 0x3f))
   t58 = (v6150 + v6100)
   t59 = (v6152 * v6056)
   t60 = (v6160 + v5995)
   t61 = (v6177 - v6164)
   t62 = (v6143 ^ v6121)
   t63 = (v6195 * v6108)
   t64 = (v6208 ^ v6206)
   t65 = (v6210 * v6206)
   t66 = (v6221 >> 0x3c)
   t67 = (v6230 >> 0x20)
   t68 = (v6232 >> (zext<64>(extract<7:0>(v6223)) & 0x3f))
   t69 = (v6239 ^ v6217)
   t70 = (v6246 * v6206)
   t71 = (v6253 ^ v6202)
   t72 = (v6266 ^ v6264)
   t73 = (v6268 * v6264)
   t74 = (v6279 >> 0x3c)
   t75 = (v6288 >> 0x20)
   t76 = (v6290 >> (zext<64>(extract<7:0>(v6281)) & 0x3f))
   t77 = (v6304 ^ v6257)
   t78 = (v6297 ^ v6275)
   t79 = (v6313 * v6264)
   t80 = (v6320 ^ v6202)
   t81 = (v6331 ^ v6324)
   t82 = (v6333 | v6306)
   t83 = (v6349 ^ v6347)
   t84 = (v6351 * v6347)
   t85 = (v6362 >> 0x3c)
   t86 = (v6371 >> 0x20)
   t87 = (v6373 >> (zext<64>(extract<7:0>(v6364)) & 0x3f))
   t88 = (v6380 ^ v6358)
   t89 = (v6387 * v6347)
   t90 = (v6394 ^ v6202)
   t91 = (v6405 ^ v6398)
   t92 = (v6407 | v6340)
   t93 = concat(0x0, ((v6449 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v6455)
   t95 = (v6110 ^ v6463)
   t96 = (v6465 * v6463)
   t97 = (v6476 >> 0x3c)
   t98 = (v6485 >> 0x20)
   t99 = (v6487 >> (zext<64>(extract<7:0>(v6478)) & 0x3f))
  t100 = (v6494 ^ v6472)
  t101 = (v6501 * v6463)
  t102 = (v6508 ^ v6202)
  t103 = (v6519 - v5995)
  t104 = (v6527 - v6160)
  t105 = (v6535 - v6427)
  t106 = (v6551 + v6543)
  t107 = (v6577 + v6164)
  t108 = (v6585 + v6427)
  t109 = (v6601 + v6593)
  t110 = (v6553 * v6456)
  t111 = (v6603 + v6611)
  t112 = (v6634 - v6636)
  t113 = (v6646 | v5982)
  t114 = (v6638 * v6648)
  t115 = -(v6636)
  t116 = (v6672 - v6666)
  t117 = (v6688 + v6666)
  t118 = (v6636 + v6692)
  t119 = -(v6692)
  t120 = (v6708 * v6456)
  t121 = (v6716 + v6700)
  t122 = (v7316 - v7107)
  t123 = (v7318 * v7309)
  t124 = (v7326 + v7107)
  t125 = (v7523 | v6056)
  t126 = (v7591 | v7593)
  t127 = (v7575 * v7595)
  t128 = (v7583 + v7613)
  t129 = (v7775 * v7640)
  t130 = (v7788 - v7784)
  t131 = (v7782 - v7784)
  t132 = (v7796 + v7820)
  t133 = (v7832 - v7820)
  t134 = (v7834 * v7593)
  t135 = (v7842 + v7824)
  t136 = (v7867 * v7309)
  t137 = (v7875 + v7107)
  t138 = (v8413 & 0xffffffffffffff00)
  t139 = (v8455 | v8415)
  t140 = (v8457 * v8464)
  t141 = (v8470 * v8422)
  t142 = (v8466 + v8472)
  t143 = (v8499 * v8411)
  t144 = (v8472 - v8495)
  t145 = (v8501 + v8505)
  t146 = (v8495 + v8521)
  t147 = (v8505 - v8521)
  t148 = (v8422 * v8819)
  t149 = (v8821 + v8525)
  t150 = (v9401 * v9408)
  t151 = (v9410 + v9414)
  t152 = (v9430 + v9426)
  t153 = (v9440 + v9414)
  t154 = (v9442 - v9426)
  t155 = (v9870 * v9877)
  t156 = (v9879 - v9426)
  t157 = (v9891 + v9414)
  t158 = (v9907 - v8525)
  t159 = (v9909 - v9426)
  t160 = (v9931 - v9927)
  t161 = (v9432 + v9939)
  t162 = (v9460 - v9939)
  t163 = (v9955 + v9971)
  t164 = (v9963 - v9971)
  t165 = (v9983 * v9991)
  t166 = (v9993 + v9975)
  t167 = zext<?>(v10018)
  t168 = (v10021 * v10019)
  t169 = (v10049 * v10045)
  t170 = (v10055 * v10047)
  t171 = (v10047 * v10066)
  t172 = (v10023 + v10051)
  t173 = (v10072 + v10051)
  t174 = (v10084 - v10094)
  t175 = (v10106 + v10098)
  t176 = (v10118 + v10094)
  t177 = (v10062 - v10122)
  t178 = (v10068 + v10146)
  t179 = -(v10146)
  t180 = (v10162 + v10178)
  t181 = (v10154 - v10178)
  t182 = (v10190 * v9991)
  t183 = (v10200 + v10182)
  t184 = (v10232 * v10225)
  t185 = (v10240 + v10234)
  t186 = (v10242 * v10016)
  t187 = (v10269 * v10238)
  t188 = (v10198 | v9925)
  t189 = (v10328 * v10320)
  t190 = (v10362 * v10366)
  t191 = (v10374 * v10314)
  t192 = (v10368 * v10380)
  t193 = (v10397 * v10314)
  t194 = (v10314 * v10380)
  t195 = (v10493 + v10399)
  t196 = (v10495 + v10370)
  t197 = (v10535 + v10407)
  t198 = (v10557 - v10553)
  t199 = (v10399 + v7754)
  t200 = (v10581 * v10583)
  t201 = (v10589 - v10585)
  t202 = (v10597 + v10370)
  t203 = (v10613 + v10382)
  t204 = (v10605 - v10553)
  t205 = (v10621 + v10553)
  t206 = (v10565 - v10585)
  t207 = (v10637 + v10585)
  t208 = (v10645 - v10663)
  t209 = (v10653 + v10663)
  t210 = (v10667 * v10683)
  t211 = (v10675 + v10685)
  t212 = (v10839 * v10583)
  t213 = (v10827 - v10847)
  t214 = (v10859 + v10851)
  t215 = (v10851 - v10869)
  t216 = (v10881 + v10873)
  t217 = (v10883 * v10683)
  t218 = (v10911 + v10847)
  t219 = (v10919 + v10869)
  t220 = (v10927 + v10891)
  t221 = (v10943 + v10935)
  t222 = (v10945 + v6615)
  t223 = (v11131 * v11129)
  t224 = (v11137 >> 0x20)
  t225 = (v11146 >> 0x3c)
  t226 = (v11139 >> (zext<64>(extract<7:0>(v11148)) & 0x3f))
  t227 = (v11155 ^ v11133)
  t228 = (v11162 * v11129)
  t229 = (v11169 ^ v11125)
  t230 = (v11193 * v11173)
  t231 = (v11199 ^ v11125)
  t232 = (v11201 ^ v11195)
  t233 = (v11173 * v11127)
  t234 = (v11219 - v11215)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2403)
  t299 = extract<55:48>(v2403)
  t300 = extract<47:40>(v2403)
  t301 = extract<39:32>(v2403)
  t302 = extract<31:24>(v2403)
  t303 = extract<23:16>(v2403)
  t304 = extract<15:8>(v2403)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v3321)
  t320 = extract<55:48>(v3321)
  t321 = extract<47:40>(v3321)
  t322 = extract<39:32>(v3321)
  t323 = extract<31:24>(v3321)
  t324 = extract<23:16>(v3321)
  t325 = extract<15:8>(v3321)
  t326 = extract<63:56>(v3334)
  t327 = extract<55:48>(v3334)
  t328 = extract<47:40>(v3334)
  t329 = extract<39:32>(v3334)
  t330 = extract<31:24>(v3334)
  t331 = extract<23:16>(v3334)
  t332 = extract<15:8>(v3334)
  t333 = extract<63:56>(v3349)
  t334 = extract<55:48>(v3349)
  t335 = extract<47:40>(v3349)
  t336 = extract<39:32>(v3349)
  t337 = extract<31:24>(v3349)
  t338 = extract<23:16>(v3349)
  t339 = extract<15:8>(v3349)
  t340 = extract<63:56>(v3362)
  t341 = extract<55:48>(v3362)
  t342 = extract<47:40>(v3362)
  t343 = extract<39:32>(v3362)
  t344 = extract<31:24>(v3362)
  t345 = extract<23:16>(v3362)
  t346 = extract<15:8>(v3362)
  t347 = extract<63:56>(v3388)
  t348 = extract<55:48>(v3388)
  t349 = extract<47:40>(v3388)
  t350 = extract<39:32>(v3388)
  t351 = extract<31:24>(v3388)
  t352 = extract<23:16>(v3388)
  t353 = extract<15:8>(v3388)
  t354 = extract<63:56>(v3401)
  t355 = extract<55:48>(v3401)
  t356 = extract<47:40>(v3401)
  t357 = extract<39:32>(v3401)
  t358 = extract<31:24>(v3401)
  t359 = extract<23:16>(v3401)
  t360 = extract<15:8>(v3401)
  t361 = extract<63:56>(v3414)
  t362 = extract<55:48>(v3414)
  t363 = extract<47:40>(v3414)
  t364 = extract<39:32>(v3414)
  t365 = extract<31:24>(v3414)
  t366 = extract<23:16>(v3414)
  t367 = extract<15:8>(v3414)
  t368 = extract<63:56>(v3427)
  t369 = extract<55:48>(v3427)
  t370 = extract<47:40>(v3427)
  t371 = extract<39:32>(v3427)
  t372 = extract<31:24>(v3427)
  t373 = extract<23:16>(v3427)
  t374 = extract<15:8>(v3427)
  t375 = extract<63:56>(v3440)
  t376 = extract<55:48>(v3440)
  t377 = extract<47:40>(v3440)
  t378 = extract<39:32>(v3440)
  t379 = extract<31:24>(v3440)
  t380 = extract<23:16>(v3440)
  t381 = extract<15:8>(v3440)
  t382 = extract<63:56>(v3453)
  t383 = extract<55:48>(v3453)
  t384 = extract<47:40>(v3453)
  t385 = extract<39:32>(v3453)
  t386 = extract<31:24>(v3453)
  t387 = extract<23:16>(v3453)
  t388 = extract<15:8>(v3453)
  t389 = (extract<31:0>(v6013) & 0x1)
  t390 = extract<63:56>(v6056)
  t391 = extract<55:48>(v6056)
  t392 = extract<47:40>(v6056)
  t393 = extract<39:32>(v6056)
  t394 = extract<31:24>(v6055)
  t395 = extract<23:16>(v6055)
  t396 = extract<15:8>(v6055)
  t397 = extract<63:56>(v6164)
  t398 = extract<55:48>(v6164)
  t399 = extract<47:40>(v6164)
  t400 = extract<39:32>(v6164)
  t401 = extract<31:24>(v6164)
  t402 = extract<23:16>(v6164)
  t403 = extract<15:8>(v6164)
  t404 = (extract<31:0>(v6453) & 0x1)
  t405 = extract<63:56>(v6615)
  t406 = extract<55:48>(v6615)
  t407 = extract<47:40>(v6615)
  t408 = extract<39:32>(v6615)
  t409 = extract<31:24>(v6615)
  t410 = extract<23:16>(v6615)
  t411 = extract<15:8>(v6615)
  t412 = extract<63:56>(v6648)
  t413 = extract<55:48>(v6648)
  t414 = extract<47:40>(v6648)
  t415 = extract<39:32>(v6648)
  t416 = extract<31:24>(v6648)
  t417 = extract<23:16>(v6648)
  t418 = extract<15:8>(v6648)
  t419 = extract<63:56>(v6456)
  t420 = extract<55:48>(v6456)
  t421 = extract<47:40>(v6456)
  t422 = extract<39:32>(v6456)
  t423 = extract<31:24>(v6455)
  t424 = extract<23:16>(v6455)
  t425 = extract<15:8>(v6455)
  t426 = extract<63:56>(v6733)
  t427 = extract<55:48>(v6733)
  t428 = extract<47:40>(v6733)
  t429 = extract<39:32>(v6733)
  t430 = extract<31:24>(v6733)
  t431 = extract<23:16>(v6733)
  t432 = extract<15:8>(v6733)
  t433 = extract<63:56>(v7330)
  t434 = extract<55:48>(v7330)
  t435 = extract<47:40>(v7330)
  t436 = extract<39:32>(v7330)
  t437 = extract<31:24>(v7330)
  t438 = extract<23:16>(v7330)
  t439 = extract<15:8>(v7330)
  t440 = extract<63:56>(v7595)
  t441 = extract<55:48>(v7595)
  t442 = extract<47:40>(v7595)
  t443 = extract<39:32>(v7595)
  t444 = extract<31:24>(v7595)
  t445 = extract<23:16>(v7595)
  t446 = extract<15:8>(v7595)
  t447 = extract<63:56>(v7617)
  t448 = extract<55:48>(v7617)
  t449 = extract<47:40>(v7617)
  t450 = extract<39:32>(v7617)
  t451 = extract<31:24>(v7617)
  t452 = extract<23:16>(v7617)
  t453 = extract<15:8>(v7617)
  t454 = extract<63:56>(v7846)
  t455 = extract<55:48>(v7846)
  t456 = extract<47:40>(v7846)
  t457 = extract<39:32>(v7846)
  t458 = extract<31:24>(v7846)
  t459 = extract<23:16>(v7846)
  t460 = extract<15:8>(v7846)
  t461 = extract<63:56>(v7879)
  t462 = extract<55:48>(v7879)
  t463 = extract<47:40>(v7879)
  t464 = extract<39:32>(v7879)
  t465 = extract<31:24>(v7879)
  t466 = extract<23:16>(v7879)
  t467 = extract<15:8>(v7879)
  t468 = extract<63:56>(v8415)
  t469 = extract<55:48>(v8415)
  t470 = extract<47:40>(v8415)
  t471 = extract<39:32>(v8415)
  t472 = extract<31:24>(v8415)
  t473 = extract<23:16>(v8415)
  t474 = extract<15:8>(v8415)
  t475 = extract<63:56>(v8476)
  t476 = extract<55:48>(v8476)
  t477 = extract<47:40>(v8476)
  t478 = extract<39:32>(v8476)
  t479 = extract<31:24>(v8476)
  t480 = extract<23:16>(v8476)
  t481 = extract<15:8>(v8476)
  t482 = extract<63:56>(v8525)
  t483 = extract<55:48>(v8525)
  t484 = extract<47:40>(v8525)
  t485 = extract<39:32>(v8525)
  t486 = extract<31:24>(v8525)
  t487 = extract<23:16>(v8525)
  t488 = extract<15:8>(v8525)
  t489 = extract<63:56>(v8544)
  t490 = extract<55:48>(v8544)
  t491 = extract<47:40>(v8544)
  t492 = extract<39:32>(v8544)
  t493 = extract<31:24>(v8544)
  t494 = extract<23:16>(v8544)
  t495 = extract<15:8>(v8544)
  t496 = extract<63:56>(v8825)
  t497 = extract<55:48>(v8825)
  t498 = extract<47:40>(v8825)
  t499 = extract<39:32>(v8825)
  t500 = extract<31:24>(v8825)
  t501 = extract<23:16>(v8825)
  t502 = extract<15:8>(v8825)
  t503 = extract<63:56>(v9790)
  t504 = extract<55:48>(v9790)
  t505 = extract<47:40>(v9790)
  t506 = extract<39:32>(v9790)
  t507 = extract<31:24>(v9790)
  t508 = extract<23:16>(v9790)
  t509 = extract<15:8>(v9790)
  t510 = extract<63:56>(v9803)
  t511 = extract<55:48>(v9803)
  t512 = extract<47:40>(v9803)
  t513 = extract<39:32>(v9803)
  t514 = extract<31:24>(v9803)
  t515 = extract<23:16>(v9803)
  t516 = extract<15:8>(v9803)
  t517 = extract<63:56>(v9816)
  t518 = extract<55:48>(v9816)
  t519 = extract<47:40>(v9816)
  t520 = extract<39:32>(v9816)
  t521 = extract<31:24>(v9816)
  t522 = extract<23:16>(v9816)
  t523 = extract<15:8>(v9816)
  t524 = extract<63:56>(v9829)
  t525 = extract<55:48>(v9829)
  t526 = extract<47:40>(v9829)
  t527 = extract<39:32>(v9829)
  t528 = extract<31:24>(v9829)
  t529 = extract<23:16>(v9829)
  t530 = extract<15:8>(v9829)
  t531 = extract<63:56>(v9842)
  t532 = extract<55:48>(v9842)
  t533 = extract<47:40>(v9842)
  t534 = extract<39:32>(v9842)
  t535 = extract<31:24>(v9842)
  t536 = extract<23:16>(v9842)
  t537 = extract<15:8>(v9842)
  t538 = extract<63:56>(v9855)
  t539 = extract<55:48>(v9855)
  t540 = extract<47:40>(v9855)
  t541 = extract<39:32>(v9855)
  t542 = extract<31:24>(v9855)
  t543 = extract<23:16>(v9855)
  t544 = extract<15:8>(v9855)
  t545 = extract<63:56>(v9997)
  t546 = extract<55:48>(v9997)
  t547 = extract<47:40>(v9997)
  t548 = extract<39:32>(v9997)
  t549 = extract<31:24>(v9997)
  t550 = extract<23:16>(v9997)
  t551 = extract<15:8>(v9997)
  t552 = extract<31:0>(v10016)
  t553 = extract<63:56>(v10204)
  t554 = extract<55:48>(v10204)
  t555 = extract<47:40>(v10204)
  t556 = extract<39:32>(v10204)
  t557 = extract<31:24>(v10204)
  t558 = extract<23:16>(v10204)
  t559 = extract<15:8>(v10204)
  t560 = extract<63:56>(v10250)
  t561 = extract<55:48>(v10250)
  t562 = extract<47:40>(v10250)
  t563 = extract<39:32>(v10250)
  t564 = extract<31:24>(v10250)
  t565 = extract<23:16>(v10250)
  t566 = extract<15:8>(v10250)
  t567 = extract<63:56>(v10281)
  t568 = extract<55:48>(v10281)
  t569 = extract<47:40>(v10281)
  t570 = extract<39:32>(v10281)
  t571 = extract<31:24>(v10281)
  t572 = extract<23:16>(v10281)
  t573 = extract<15:8>(v10281)
  t574 = extract<63:56>(v10339)
  t575 = extract<55:48>(v10339)
  t576 = extract<47:40>(v10339)
  t577 = extract<39:32>(v10339)
  t578 = extract<31:24>(v10339)
  t579 = extract<23:16>(v10339)
  t580 = extract<15:8>(v10339)
  t581 = extract<63:56>(v10382)
  t582 = extract<55:48>(v10382)
  t583 = extract<47:40>(v10382)
  t584 = extract<39:32>(v10382)
  t585 = extract<31:24>(v10382)
  t586 = extract<23:16>(v10382)
  t587 = extract<15:8>(v10382)
  t588 = extract<63:56>(v10689)
  t589 = extract<55:48>(v10689)
  t590 = extract<47:40>(v10689)
  t591 = extract<39:32>(v10689)
  t592 = extract<31:24>(v10689)
  t593 = extract<23:16>(v10689)
  t594 = extract<15:8>(v10689)
  t595 = extract<63:56>(v11001)
  t596 = extract<55:48>(v11001)
  t597 = extract<47:40>(v11001)
  t598 = extract<39:32>(v11001)
  t599 = extract<31:24>(v11001)
  t600 = extract<23:16>(v11001)
  t601 = extract<15:8>(v11001)
  t602 = extract<63:56>(v11009)
  t603 = extract<55:48>(v11009)
  t604 = extract<47:40>(v11009)
  t605 = extract<39:32>(v11009)
  t606 = extract<31:24>(v11009)
  t607 = extract<23:16>(v11009)
  t608 = extract<15:8>(v11009)
  t609 = extract<63:56>(v11041)
  t610 = extract<55:48>(v11041)
  t611 = extract<47:40>(v11041)
  t612 = extract<39:32>(v11041)
  t613 = extract<31:24>(v11041)
  t614 = extract<23:16>(v11041)
  t615 = extract<15:8>(v11041)
  t616 = extract<63:56>(v11039)
  t617 = extract<55:48>(v11039)
  t618 = extract<47:40>(v11039)
  t619 = extract<39:32>(v11039)
  t620 = extract<31:24>(v11039)
  t621 = extract<23:16>(v11039)
  t622 = extract<15:8>(v11039)
  t623 = extract<63:56>(v10995)
  t624 = extract<55:48>(v10995)
  t625 = extract<47:40>(v10995)
  t626 = extract<39:32>(v10995)
  t627 = extract<31:24>(v10995)
  t628 = extract<23:16>(v10995)
  t629 = extract<15:8>(v10995)
  t630 = extract<7:0>(v11221)
  t631 = (0x2 * extract<7:0>(v11221))
  t632 = (0x3 * extract<7:0>(v11221))
  t633 = (0x4 * extract<7:0>(v11221))
  t634 = (0x5 * extract<7:0>(v11221))
  t635 = (0x6 * extract<7:0>(v11221))
  t636 = (0x7 * extract<7:0>(v11221))
  t637 = (0x8 * extract<7:0>(v11221))
  t638 = (0x9 * extract<7:0>(v11221))
  t639 = (0xa * extract<7:0>(v11221))
  t640 = (0xb * extract<7:0>(v11221))
  t641 = (0xc * extract<7:0>(v11221))
  t642 = (0xd * extract<7:0>(v11221))
  t643 = (0xe * extract<7:0>(v11221))
  t644 = (0xf * extract<7:0>(v11221))
  t645 = (0x10 * extract<7:0>(v11221))
  t646 = (0x11 * extract<7:0>(v11221))
  t647 = (0x12 * extract<7:0>(v11221))
  t648 = (0x13 * extract<7:0>(v11221))
  t649 = (0x14 * extract<7:0>(v11221))
  t650 = (0x15 * extract<7:0>(v11221))
  t651 = (0x16 * extract<7:0>(v11221))
  t652 = (0x17 * extract<7:0>(v11221))
  t653 = (0x18 * extract<7:0>(v11221))
  t654 = (0x19 * extract<7:0>(v11221))
  t655 = (0x1a * extract<7:0>(v11221))
  t656 = (0x1b * extract<7:0>(v11221))
  t657 = (0x1c * extract<7:0>(v11221))
  t658 = (0x1d * extract<7:0>(v11221))
  t659 = (0x1e * extract<7:0>(v11221))
  t660 = (0x1f * extract<7:0>(v11221))
  t661 = (0x20 * extract<7:0>(v11221))
  t662 = (0x21 * extract<7:0>(v11221))
  t663 = (0x22 * extract<7:0>(v11221))
  t664 = (0x23 * extract<7:0>(v11221))
  t665 = (0x24 * extract<7:0>(v11221))
  t666 = (0x25 * extract<7:0>(v11221))
  t667 = (0x26 * extract<7:0>(v11221))
  t668 = (0x27 * extract<7:0>(v11221))
  t669 = (0x28 * extract<7:0>(v11221))
  t670 = (0x29 * extract<7:0>(v11221))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14021f2b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f8658b: mov rbp, rsp
    rbp = v2770;

    // 0x140f86595: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140f8659d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140f865a9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140f865d0: mov r15, rdx
    r15 = v2835;

    // 0x140f865f1: mov r8, r12
    r8 = v2673;

    // 0x140f86601: mov r12, rcx
    r12 = v2882;

    // 0x140f86616: mov rdi, rax
    rdi = v2903;

    // 0x140f86619: mov r9, rax
    r9 = v2903;

    // 0x140f8661c: xor rdi, rsi
    rdi = v2905;

    // 0x140f86623: mov rcx, rdi
    rcx = v2918;

    // 0x140f8662a: mov rax, rdi
    rax = v2918;

    // 0x140f8663e: mov r11, r9
    r11 = v2909;

    // 0x140f86641: xor r11, r10
    r11 = v2947;

    // 0x140f86648: mov rcx, r11
    rcx = v2958;

    // 0x140f8664f: mov rbx, r11
    rbx = v2958;

    // 0x140f86681: mov r10, r9
    r10 = v2909;

    // 0x140f86684: xor r10, rdi
    r10 = v3025;

    // 0x140f8668b: mov rcx, r10
    rcx = v3036;

    // 0x140f86692: mov r11, r10
    r11 = v3036;

    // 0x140f866b7: imul rdx, r15
    rdx = v2870;

    // 0x140f866bd: or rcx, rsi
    rcx = v3018;

    // 0x140f866d5: mov r10, r9
    r10 = v2909;

    // 0x140f866dc: xor r10, rsi
    r10 = v3134;

    // 0x140f866e3: mov rcx, r10
    rcx = v3156;

    // 0x140f866ea: mov r11, r10
    r11 = v3156;

    // 0x140f86717: mov r11, rcx
    r11 = v3230;

    // 0x140f86724: mov r10, r9
    r10 = v2909;

    // 0x140f86727: xor r10, rsi
    r10 = v3234;

    // 0x140f8672e: mov rcx, r10
    rcx = v3245;

    // 0x140f86735: mov r9, r10
    r9 = v3245;

    // 0x140f86757: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x140f8675f: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x140f8676e: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x140f86779: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x140f86784: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x140f86792: mov rax, qword ptr [r8 + 0xf8]
    rax = v2053;

    // 0x140f867a0: mov rax, qword ptr [r8 + 0x100]
    rax = v2055;

    // 0x140f867ae: mov rax, qword ptr [r8 + 0x120]
    rax = v2057;

    // 0x140f867bc: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x140f867ca: mov rax, qword ptr [r8 + 0x158]
    rax = v2059;

    // 0x140f867d8: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x140f867f5: mov rsi, qword ptr [r8]
    rsi = v2710;

    // 0x140f86825: add rsi, rcx
    rsi = v3490;

    // 0x140f8683e: or rax, rdx
    rax = v3498;

    // 0x140f8684b: imul rcx, r15
    rcx = v3588;

    // 0x140f8687c: mov r8, rcx
    r8 = v3600;

    // 0x140f8689d: mov rbx, rdi
    rbx = v3347;

    // 0x140f86924: mov rdi, rsi
    rdi = v3817;

    // 0x140f8692e: mov rcx, rdi
    rcx = v3931;

    // 0x140f86935: mov rax, rdi
    rax = v3931;

    // 0x140f86953: mov r13, rsi
    r13 = v3817;

    // 0x140f8695d: mov rcx, r13
    rcx = v3989;

    // 0x140f86964: mov r15, r13
    r15 = v3989;

    // 0x140f8698f: mov rdx, rsi
    rdx = v3817;

    // 0x140f86999: mov rcx, rdx
    rcx = v4056;

    // 0x140f869a0: mov rdi, rdx
    rdi = v4056;

    // 0x140f869d2: mov rcx, rsi
    rcx = v4121;

    // 0x140f869d9: mov rdi, rsi
    rdi = v4121;

    // 0x140f86a26: or r11, qword ptr [rbp - 0x30]
    r11 = v3274;

    // 0x140f86a2a: imul r12, r11
    r12 = v3625;

    // 0x140f86a31: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x140f86a3b: mov r15, qword ptr [rbp - 8]
    r15 = v2837;

    // 0x140f86a3f: imul r9, r15
    r9 = v4264;

    // 0x140f86a54: mov r12, rcx
    r12 = v4272;

    // 0x140f86a7c: mov r10, rax
    r10 = v4306;

    // 0x140f86a7f: mov rbx, rax
    rbx = v4306;

    // 0x140f86a82: xor r10, r9
    r10 = v4337;

    // 0x140f86a89: mov rcx, r10
    rcx = v4350;

    // 0x140f86a90: mov rdi, r10
    rdi = v4350;

    // 0x140f86ab8: mov r9, rbx
    r9 = v4341;

    // 0x140f86abb: xor r9, rsi
    r9 = v4400;

    // 0x140f86ac2: mov rcx, r9
    rcx = v4411;

    // 0x140f86ac9: mov r10, r9
    r10 = v4411;

    // 0x140f86ae7: mov r9, rbx
    r9 = v4341;

    // 0x140f86aea: mov r14, rbx
    r14 = v4341;

    // 0x140f86aed: xor r9, rsi
    r9 = v4458;

    // 0x140f86af4: mov rcx, r9
    rcx = v4471;

    // 0x140f86afb: mov rbx, r9
    rbx = v4471;

    // 0x140f86b2d: mov rdi, r14
    rdi = v4462;

    // 0x140f86b30: mov r13, r14
    r13 = v4462;

    // 0x140f86b3a: xor rdi, rsi
    rdi = v4538;

    // 0x140f86b41: mov rcx, rdi
    rcx = v4562;

    // 0x140f86b48: mov r9, rdi
    r9 = v4562;

    // 0x140f86b84: or rcx, rdx
    rcx = v4502;

    // 0x140f86b87: or rcx, rsi
    rcx = v4631;

    // 0x140f86ba9: imul rax, r11
    rax = v4381;

    // 0x140f86bb4: mov rcx, rsi
    rcx = v4709;

    // 0x140f86bc7: imul rcx, r15
    rcx = v4723;

    // 0x140f86bcf: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2882;

    // 0x140f86bd6: imul rdx, r11
    rdx = v4747;

    // 0x140f86bda: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3427;

    // 0x140f86be1: sub rcx, r9
    rcx = t1;

    // 0x140f86be8: sub rcx, rdx
    rcx = t2;

    // 0x140f86beb: mov r9, rdx
    r9 = v4755;

    // 0x140f86bee: imul rcx, r15
    rcx = v4771;

    // 0x140f86bf2: add rax, rcx
    rax = t3;

    // 0x140f86bff: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2807;

    // 0x140f86c32: sub rdx, rcx
    rdx = t4;

    // 0x140f86c3f: add rcx, rdx
    rcx = t5;

    // 0x140f86c42: imul rcx, rbx
    rcx = v4863;

    // 0x140f86c57: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x140f86c7e: imul rdx, r15
    rdx = v4906;

    // 0x140f86c9c: mov r11, rcx
    r11 = v4964;

    // 0x140f86cac: mov r15, rdi
    r15 = v4795;

    // 0x140f86cb6: sub rax, r12
    rax = v4985;

    // 0x140f86cd4: mov rsi, r13
    rsi = v4542;

    // 0x140f86cd7: xor rsi, rdx
    rsi = v5022;

    // 0x140f86cde: mov rcx, rsi
    rcx = v5033;

    // 0x140f86ce5: mov rax, rsi
    rax = v5033;

    // 0x140f86cf9: mov r13, qword ptr [rbp - 0x120]
    r13 = v3515;

    // 0x140f86d00: sub rax, r13
    rax = v5073;

    // 0x140f86d0d: mov rdi, r8
    rdi = v4743;

    // 0x140f86d10: xor rdi, rsi
    rdi = v5090;

    // 0x140f86d17: mov rcx, rdi
    rcx = v5101;

    // 0x140f86d1e: mov rdx, rdi
    rdx = v5101;

    // 0x140f86d35: mov r10, rcx
    r10 = v5132;

    // 0x140f86d4d: mov rdi, r8
    rdi = v4743;

    // 0x140f86d50: xor rdi, rsi
    rdi = v5164;

    // 0x140f86d57: mov rcx, rdi
    rcx = v5175;

    // 0x140f86d5e: mov rax, rdi
    rax = v5175;

    // 0x140f86d65: shr rax, cl
    rax = v5190;

    // 0x140f86d7c: mov rdi, r8
    rdi = v4743;

    // 0x140f86d7f: xor rdi, rsi
    rdi = v5222;

    // 0x140f86d86: mov rcx, rdi
    rcx = v5233;

    // 0x140f86d8d: mov r9, rdi
    r9 = v5233;

    // 0x140f86dbf: imul r11, rbx
    r11 = v4972;

    // 0x140f86dca: imul r14, rbx
    r14 = v5014;

    // 0x140f86dce: add r14, r12
    r14 = v5324;

    // 0x140f86de2: sub rax, r13
    rax = v5347;

    // 0x140f86deb: imul rax, qword ptr [rbp - 0xd8]
    rax = v5357;

    // 0x140f86df3: mov r9, r10
    r9 = v5140;

    // 0x140f86df9: imul r9, qword ptr [rbp - 0xe8]
    r9 = v5371;

    // 0x140f86e14: mov r10, r8
    r10 = v4743;

    // 0x140f86e17: mov rbx, r8
    rbx = v4743;

    // 0x140f86e21: xor r10, rdi
    r10 = v5399;

    // 0x140f86e28: mov rcx, r10
    rcx = v5423;

    // 0x140f86e2f: mov r11, r10
    r11 = v5423;

    // 0x140f86e56: mov r8, rdi
    r8 = v5487;

    // 0x140f86e63: mov r10, rbx
    r10 = v5403;

    // 0x140f86e66: xor r10, rdi
    r10 = v5491;

    // 0x140f86e6d: mov rcx, r10
    rcx = v5502;

    // 0x140f86e74: mov r11, r10
    r11 = v5502;

    // 0x140f86e95: sub r11, r13
    r11 = v5560;

    // 0x140f86e9f: mov rax, r11
    rax = v5575;

    // 0x140f86ea2: sub rax, r9
    rax = v5594;

    // 0x140f86ebc: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3349;

    // 0x140f86ec3: mov rax, rdx
    rax = v5616;

    // 0x140f86ec6: xor rax, rdi
    rax = t6;

    // 0x140f86ec9: imul rax, rdi
    rax = t7;

    // 0x140f86ecd: mov rcx, rax
    rcx = v5627;

    // 0x140f86ed0: shr rcx, 0x3c
    rcx = t8;

    // 0x140f86ed4: mov rsi, rax
    rsi = v5627;

    // 0x140f86ed7: shr rsi, 0x20
    rsi = t9;

    // 0x140f86edb: shr rsi, cl
    rsi = t10;

    // 0x140f86ede: xor rsi, rax
    rsi = t11;

    // 0x140f86eeb: mov r11, rdx
    r11 = v5616;

    // 0x140f86eee: xor r11, r10
    r11 = t12;

    // 0x140f86ef1: imul r11, r10
    r11 = t13;

    // 0x140f86ef5: mov rcx, r11
    rcx = v5674;

    // 0x140f86ef8: shr rcx, 0x3c
    rcx = t14;

    // 0x140f86efc: mov rax, r11
    rax = v5674;

    // 0x140f86eff: shr rax, 0x20
    rax = t15;

    // 0x140f86f03: shr rax, cl
    rax = t16;

    // 0x140f86f06: imul rsi, rdi
    rsi = t17;

    // 0x140f86f0a: xor rax, r11
    rax = t18;

    // 0x140f86f0d: imul rax, r10
    rax = t19;

    // 0x140f86f11: xor rsi, rax
    rsi = t20;

    // 0x140f86f1e: mov r10, rdx
    r10 = v5616;

    // 0x140f86f21: xor r10, rdi
    r10 = t21;

    // 0x140f86f24: imul r10, rdi
    r10 = t22;

    // 0x140f86f28: mov rcx, r10
    rcx = v5736;

    // 0x140f86f2b: shr rcx, 0x3c
    rcx = t23;

    // 0x140f86f2f: mov r11, r10
    r11 = v5736;

    // 0x140f86f32: shr r11, 0x20
    r11 = t24;

    // 0x140f86f36: shr r11, cl
    r11 = t25;

    // 0x140f86f43: xor rcx, rsi
    rcx = t26;

    // 0x140f86f46: xor r11, r10
    r11 = t27;

    // 0x140f86f49: imul r11, rdi
    r11 = t28;

    // 0x140f86f4d: xor r11, rax
    r11 = t29;

    // 0x140f86f5a: xor rsi, r11
    rsi = t30;

    // 0x140f86f5d: or rsi, rcx
    rsi = t31;

    // 0x140f86f6a: mov r10, rdx
    r10 = v5616;

    // 0x140f86f6d: mov r14, rdx
    r14 = v5616;

    // 0x140f86f70: xor r10, rdi
    r10 = t32;

    // 0x140f86f73: imul r10, rdi
    r10 = t33;

    // 0x140f86f77: mov rcx, r10
    rcx = v5821;

    // 0x140f86f7a: shr rcx, 0x3c
    rcx = t34;

    // 0x140f86f7e: mov r11, r10
    r11 = v5821;

    // 0x140f86f81: shr r11, 0x20
    r11 = t35;

    // 0x140f86f85: shr r11, cl
    r11 = t36;

    // 0x140f86f88: xor r11, r10
    r11 = t37;

    // 0x140f86f8b: imul r11, rdi
    r11 = t38;

    // 0x140f86f8f: xor r11, rax
    r11 = t39;

    // 0x140f86f9c: xor rcx, r11
    rcx = t40;

    // 0x140f86fa3: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3303;

    // 0x140f86faa: sub r10, r13
    r10 = v5881;

    // 0x140f86fb4: sub r10, r9
    r10 = v5883;

    // 0x140f86fb7: sub r10, r12
    r10 = v5902;

    // 0x140f86fd3: mov r8, qword ptr [rbp - 8]
    r8 = v2837;

    // 0x140f86fe1: add r15, r12
    r15 = v5877;

    // 0x140f86fe4: add r15, r10
    r15 = v5939;

    // 0x140f86ff1: sub r13, r15
    r13 = v5972;

    // 0x140f86ffc: imul r13, rdx
    r13 = v5974;

    // 0x140f87002: or rcx, rsi
    rcx = t41;

    // 0x140f87005: sete bl
    rbx = t42;

    // 0x140f87012: mov r11, r14
    r11 = v5812;

    // 0x140f87015: xor r11, rdi
    r11 = t43;

    // 0x140f87018: imul r11, rdi
    r11 = t44;

    // 0x140f8701c: mov rcx, r11
    rcx = v6026;

    // 0x140f8701f: shr rcx, 0x3c
    rcx = t45;

    // 0x140f87023: mov rsi, r11
    rsi = v6026;

    // 0x140f87026: shr rsi, 0x20
    rsi = t46;

    // 0x140f8702a: shr rsi, cl
    rsi = t47;

    // 0x140f8702d: and ebx, r8d
    rbx = t48;

    // 0x140f87034: xor rsi, r11
    rsi = t49;

    // 0x140f87037: imul rsi, rdi
    rsi = t50;

    // 0x140f8703b: xor rsi, rax
    rsi = t51;

    // 0x140f8703e: sub rsi, r15
    rsi = v6085;

    // 0x140f87041: sub rsi, r13
    rsi = t52;

    // 0x140f8704e: mov r8, qword ptr [rbp - 0x80]
    r8 = v3362;

    // 0x140f87052: mov r14, r8
    r14 = v6110;

    // 0x140f87055: xor r14, rdi
    r14 = t53;

    // 0x140f87058: imul r14, rdi
    r14 = t54;

    // 0x140f8705c: mov rcx, r14
    rcx = v6121;

    // 0x140f8705f: shr rcx, 0x3c
    rcx = t55;

    // 0x140f87063: mov rdx, r14
    rdx = v6121;

    // 0x140f87066: shr rdx, 0x20
    rdx = t56;

    // 0x140f8706a: shr rdx, cl
    rdx = t57;

    // 0x140f87077: add r12, rsi
    r12 = t58;

    // 0x140f8707a: imul r12, rbx
    r12 = t59;

    // 0x140f8707e: lea rax, [r12 + r13]
    rax = t60;

    // 0x140f87090: sub r11, rax
    r11 = t61;

    // 0x140f87093: sub r11, r15
    r11 = v6179;

    // 0x140f87096: xor rdx, r14
    rdx = t62;

    // 0x140f87099: imul rdx, rdi
    rdx = t63;

    // 0x140f870a7: mov rax, r8
    rax = v6110;

    // 0x140f870aa: xor rax, r14
    rax = t64;

    // 0x140f870ad: imul rax, r14
    rax = t65;

    // 0x140f870b1: mov rcx, rax
    rcx = v6217;

    // 0x140f870b4: shr rcx, 0x3c
    rcx = t66;

    // 0x140f870b8: mov rdi, rax
    rdi = v6217;

    // 0x140f870bb: shr rdi, 0x20
    rdi = t67;

    // 0x140f870bf: shr rdi, cl
    rdi = t68;

    // 0x140f870c2: xor rdi, rax
    rdi = t69;

    // 0x140f870c5: imul rdi, r14
    rdi = t70;

    // 0x140f870c9: xor rdi, rdx
    rdi = t71;

    // 0x140f870d6: mov rax, r8
    rax = v6110;

    // 0x140f870d9: xor rax, rsi
    rax = t72;

    // 0x140f870dc: imul rax, rsi
    rax = t73;

    // 0x140f870e0: mov rcx, rax
    rcx = v6275;

    // 0x140f870e3: shr rcx, 0x3c
    rcx = t74;

    // 0x140f870e7: mov r14, rax
    r14 = v6275;

    // 0x140f870ea: shr r14, 0x20
    r14 = t75;

    // 0x140f870ee: shr r14, cl
    r14 = t76;

    // 0x140f870fb: xor rcx, rdi
    rcx = t77;

    // 0x140f870fe: xor r14, rax
    r14 = t78;

    // 0x140f87101: imul r14, rsi
    r14 = t79;

    // 0x140f87105: xor r14, rdx
    r14 = t80;

    // 0x140f87112: xor rdi, r14
    rdi = t81;

    // 0x140f87115: or rdi, rcx
    rdi = t82;

    // 0x140f87122: mov rsi, r8
    rsi = v6110;

    // 0x140f87125: xor rsi, rax
    rsi = t83;

    // 0x140f87128: imul rsi, rax
    rsi = t84;

    // 0x140f8712c: mov rcx, rsi
    rcx = v6358;

    // 0x140f8712f: shr rcx, 0x3c
    rcx = t85;

    // 0x140f87133: mov r14, rsi
    r14 = v6358;

    // 0x140f87136: shr r14, 0x20
    r14 = t86;

    // 0x140f8713a: shr r14, cl
    r14 = t87;

    // 0x140f8713d: xor r14, rsi
    r14 = t88;

    // 0x140f87140: imul r14, rax
    r14 = t89;

    // 0x140f87144: xor r14, rdx
    r14 = t90;

    // 0x140f87151: xor rax, r14
    rax = t91;

    // 0x140f87154: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4826;

    // 0x140f87160: imul r11, rcx
    r11 = v6187;

    // 0x140f87164: mov r14, rcx
    r14 = v6425;

    // 0x140f8716e: or rax, rdi
    rax = t92;

    // 0x140f87176: sete bl
    rbx = t93;

    // 0x140f87179: and ebx, esi
    rbx = t94;

    // 0x140f87185: xor r8, rdi
    r8 = t95;

    // 0x140f87188: imul r8, rdi
    r8 = t96;

    // 0x140f8718c: mov rcx, r8
    rcx = v6472;

    // 0x140f8718f: shr rcx, 0x3c
    rcx = t97;

    // 0x140f87193: mov rsi, r8
    rsi = v6472;

    // 0x140f87196: shr rsi, 0x20
    rsi = t98;

    // 0x140f8719a: shr rsi, cl
    rsi = t99;

    // 0x140f8719d: xor rsi, r8
    rsi = t100;

    // 0x140f871a0: imul rsi, rdi
    rsi = t101;

    // 0x140f871a4: xor rsi, rdx
    rsi = t102;

    // 0x140f871a7: sub rsi, r15
    rsi = v6512;

    // 0x140f871aa: sub rsi, r13
    rsi = t103;

    // 0x140f871ad: sub rsi, r12
    rsi = t104;

    // 0x140f871b0: sub rsi, r11
    rsi = t105;

    // 0x140f871bd: add rax, rsi
    rax = t106;

    // 0x140f871c0: add r9, qword ptr [rbp - 0x148]
    r9 = v3530;

    // 0x140f871c7: add r9, qword ptr [rbp - 0xb0]
    r9 = v6561;

    // 0x140f871ce: add r9, r10
    r9 = v6569;

    // 0x140f871d1: add r9, qword ptr [rbp - 8]
    r9 = t107;

    // 0x140f871d5: add r9, r11
    r9 = t108;

    // 0x140f871e2: add rcx, r9
    rcx = t109;

    // 0x140f871e5: imul rax, rbx
    rax = t110;

    // 0x140f871e9: add rcx, rax
    rcx = t111;

    // 0x140f871f0: mov rax, qword ptr [rbp - 0x140]
    rax = v3440;

    // 0x140f871f7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3321;

    // 0x140f871fb: sub rax, rdx
    rax = t112;

    // 0x140f871fe: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6056;

    // 0x140f87202: or rcx, qword ptr [rbp - 0x10]
    rcx = t113;

    // 0x140f8720a: imul rax, rcx
    rax = t114;

    // 0x140f8720e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4875;

    // 0x140f87212: sub rcx, rdx
    rcx = t115;

    // 0x140f87215: sub rcx, rax
    rcx = t116;

    // 0x140f87218: imul rcx, r14
    rcx = v6680;

    // 0x140f8721c: add rcx, rax
    rcx = t117;

    // 0x140f8721f: add rdx, rcx
    rdx = t118;

    // 0x140f87222: neg rcx
    rcx = t119;

    // 0x140f87225: imul rcx, rbx
    rcx = t120;

    // 0x140f87229: mov r15, rbx
    r15 = v6456;

    // 0x140f87233: add rcx, rdx
    rcx = t121;

    // 0x140f87242: mov r13, qword ptr [rbp - 0x28]
    r13 = v2794;

    // 0x140f87246: mov r11, r13
    r11 = v6754;

    // 0x140f8724c: mov rbx, r13
    rbx = v6754;

    // 0x140f8725d: mov rdx, rax
    rdx = v6781;

    // 0x140f8726b: mov rcx, r10
    rcx = v6794;

    // 0x140f87279: add rcx, r8
    rcx = v6807;

    // 0x140f8727c: mov r9, rcx
    r9 = v6811;

    // 0x140f8727f: add rcx, rdx
    rcx = v6787;

    // 0x140f8729c: add r14, r14
    r14 = v6847;

    // 0x140f872a4: add rcx, rsi
    rcx = v6862;

    // 0x140f872a7: mov rdi, rcx
    rdi = v6864;

    // 0x140f872aa: sub rcx, r14
    rcx = v6864;

    // 0x140f872c8: mov r11, r13
    r11 = v6754;

    // 0x140f872e8: mov r12, rdx
    r12 = v6838;

    // 0x140f87347: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3869;

    // 0x140f8734f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4680;

    // 0x140f87356: mov rax, qword ptr [rbp - 0xd0]
    rax = v4240;

    // 0x140f8735d: or rcx, rax
    rcx = v7122;

    // 0x140f87364: imul rcx, rdi
    rcx = v7116;

    // 0x140f8739f: mov rax, qword ptr [rbp - 0x70]
    rax = v2909;

    // 0x140f873a3: mov rdi, rax
    rdi = v7176;

    // 0x140f873a6: xor rdi, rsi
    rdi = v7174;

    // 0x140f873ad: mov rcx, rdi
    rcx = v7187;

    // 0x140f873b4: mov r9, rdi
    r9 = v7187;

    // 0x140f873cb: mov r9, rax
    r9 = v7176;

    // 0x140f873ce: xor r9, r11
    r9 = v7223;

    // 0x140f873d5: mov rcx, r9
    rcx = v7234;

    // 0x140f873dc: mov r10, r9
    r10 = v7234;

    // 0x140f873f3: mov r9, r11
    r9 = v7278;

    // 0x140f873f6: mov rax, qword ptr [rbp - 0x18]
    rax = v2807;

    // 0x140f8740a: or rcx, r15
    rcx = v6720;

    // 0x140f8740d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3334;

    // 0x140f87414: sub rsi, r12
    rsi = t122;

    // 0x140f87417: imul rsi, rcx
    rsi = t123;

    // 0x140f8741b: add rsi, r12
    rsi = t124;

    // 0x140f87425: mov r14, qword ptr [rbp - 0x110]
    r14 = v3347;

    // 0x140f8742c: mov rsi, r14
    rsi = v7349;

    // 0x140f87432: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5531;

    // 0x140f87439: mov rdi, r11
    rdi = v7361;

    // 0x140f874ad: mov r10, qword ptr [rbp - 0x100]
    r10 = v6425;

    // 0x140f874b4: mov rax, qword ptr [rbp - 0x10]
    rax = v5982;

    // 0x140f874b8: or rax, r10
    rax = v7521;

    // 0x140f874bb: or rax, qword ptr [rbp - 0x50]
    rax = t125;

    // 0x140f874bf: mov r8, rdx
    r8 = v7156;

    // 0x140f874c5: sub r9, rdi
    r9 = v7511;

    // 0x140f874c8: sub rsi, rdi
    rsi = v7353;

    // 0x140f874cb: add r8, rdi
    r8 = v7539;

    // 0x140f874ce: imul r9, qword ptr [rbp - 0x30]
    r9 = v7547;

    // 0x140f874d9: mov rdx, rax
    rdx = v7530;

    // 0x140f874dc: mov r9, qword ptr [rbp - 0xf8]
    r9 = v6456;

    // 0x140f874e3: or rdx, r9
    rdx = t126;

    // 0x140f874ea: imul rsi, rdx
    rsi = t127;

    // 0x140f874ee: add r8, rsi
    r8 = t128;

    // 0x140f874f8: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4875;

    // 0x140f874fc: mov rax, qword ptr [rbp - 0x88]
    rax = v3349;

    // 0x140f87503: sub rax, rdi
    rax = v7638;

    // 0x140f87508: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3212;

    // 0x140f8750f: or rdx, qword ptr [rbp - 0xc0]
    rdx = v3114;

    // 0x140f8751a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4631;

    // 0x140f87521: or rdx, qword ptr [rbp - 0xa0]
    rdx = v4502;

    // 0x140f87528: or rdx, qword ptr [rbp - 0xa8]
    rdx = v4593;

    // 0x140f87532: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4240;

    // 0x140f8753e: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4663;

    // 0x140f87550: mov r8, rsi
    r8 = v7664;

    // 0x140f8757d: mov rdx, r8
    rdx = v7717;

    // 0x140f87580: or rdx, qword ptr [rbp - 0x78]
    rdx = v6648;

    // 0x140f87584: mov r8, rax
    r8 = v7640;

    // 0x140f87587: imul rdx, rax
    rdx = t129;

    // 0x140f8758b: sub rsi, rdi
    rsi = v7754;

    // 0x140f8758e: add rdi, rdx
    rdi = v7784;

    // 0x140f87591: sub rsi, rdx
    rsi = t130;

    // 0x140f87594: sub r8, rdx
    r8 = t131;

    // 0x140f87597: imul rsi, r10
    rsi = v7804;

    // 0x140f8759b: add rdi, rsi
    rdi = t132;

    // 0x140f8759e: mov rax, r8
    rax = v7812;

    // 0x140f875a1: sub rax, rsi
    rax = t133;

    // 0x140f875a4: imul rax, r9
    rax = t134;

    // 0x140f875a8: add rax, rdi
    rax = t135;

    // 0x140f875b2: mov rax, qword ptr [rbp - 0x28]
    rax = v2794;

    // 0x140f875b9: imul rax, rcx
    rax = t136;

    // 0x140f875bd: add rax, r12
    rax = t137;

    // 0x140f875c4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3635;

    // 0x140f875df: mov r11, rcx
    r11 = v7898;

    // 0x140f87618: mov rdx, rax
    rdx = v8020;

    // 0x140f87622: mov rcx, rdx
    rcx = v8038;

    // 0x140f87629: mov rsi, rdx
    rsi = v8038;

    // 0x140f87640: mov r9, rax
    r9 = v8020;

    // 0x140f8764a: mov rcx, r9
    rcx = v8085;

    // 0x140f87651: mov rdx, r9
    rdx = v8085;

    // 0x140f87673: mov r8, rax
    r8 = v8020;

    // 0x140f8767d: mov rcx, r8
    rcx = v8147;

    // 0x140f87684: mov r9, r8
    r9 = v8147;

    // 0x140f876c6: mov rcx, rax
    rcx = v8228;

    // 0x140f876cd: mov r8, rax
    r8 = v8228;

    // 0x140f87700: mov r8, qword ptr [rbp - 0x70]
    r8 = v2909;

    // 0x140f87704: mov rsi, r8
    rsi = v8302;

    // 0x140f87707: xor rsi, rdx
    rsi = v8300;

    // 0x140f8770e: mov rcx, rsi
    rcx = v8313;

    // 0x140f87715: mov rdi, rsi
    rdi = v8313;

    // 0x140f8772e: mov rdi, r8
    rdi = v8302;

    // 0x140f87731: xor rdi, rsi
    rdi = v8353;

    // 0x140f87738: mov rcx, rdi
    rcx = v8364;

    // 0x140f8773b: mov r8, rdi
    r8 = v8364;

    // 0x140f87746: shr rdi, cl
    rdi = v8379;

    // 0x140f87752: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3388;

    // 0x140f87759: mov rcx, rdx
    rcx = v8411;

    // 0x140f8775c: and rcx, 0xffffffffffffff00
    rcx = t138;

    // 0x140f87763: or rax, rcx
    rax = v8415;

    // 0x140f87779: or r12, rcx
    r12 = t139;

    // 0x140f87786: imul r12, rsi
    r12 = t140;

    // 0x140f87794: imul rdi, rax
    rdi = t141;

    // 0x140f87798: add r12, rdi
    r12 = t142;

    // 0x140f8779f: imul r12, qword ptr [rbp - 0x30]
    r12 = v8476;

    // 0x140f877ae: imul rcx, rdx
    rcx = t143;

    // 0x140f877b2: sub rdi, r12
    rdi = t144;

    // 0x140f877b5: add rcx, rdi
    rcx = t145;

    // 0x140f877b8: imul rcx, r13
    rcx = v8513;

    // 0x140f877bc: add r12, rcx
    r12 = t146;

    // 0x140f877c6: sub rdi, rcx
    rdi = t147;

    // 0x140f877da: mov r8, qword ptr [rbp - 0x108]
    r8 = v4462;

    // 0x140f877e1: mov rsi, r8
    rsi = v8565;

    // 0x140f877e4: xor rsi, rdx
    rsi = v8563;

    // 0x140f877eb: mov rcx, rsi
    rcx = v8576;

    // 0x140f877f2: mov r9, rsi
    r9 = v8576;

    // 0x140f87806: xor r8, rdi
    r8 = v8605;

    // 0x140f8780d: mov rcx, r8
    rcx = v8614;

    // 0x140f87814: mov r10, r8
    r10 = v8614;

    // 0x140f87825: mov rdx, r9
    rdx = v8650;

    // 0x140f878a8: imul rax, rbx
    rax = t148;

    // 0x140f878ac: add rax, r12
    rax = t149;

    // 0x140f878be: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3347;

    // 0x140f87902: mov r10, qword ptr [rbp - 0x118]
    r10 = v3635;

    // 0x140f87963: mov rdi, rax
    rdi = v9106;

    // 0x140f8796d: mov rcx, rdi
    rcx = v9124;

    // 0x140f87974: mov rsi, rdi
    rsi = v9124;

    // 0x140f8798f: mov r8, rax
    r8 = v9106;

    // 0x140f87999: mov rcx, r8
    rcx = v9175;

    // 0x140f879a0: mov rdx, r8
    rdx = v9175;

    // 0x140f879be: mov r9, rax
    r9 = v9106;

    // 0x140f879c8: mov rcx, r9
    rcx = v9233;

    // 0x140f879cf: mov rdi, r9
    rdi = v9233;

    // 0x140f87a01: mov rcx, rax
    rcx = v9298;

    // 0x140f87a08: mov r8, rax
    r8 = v9298;

    // 0x140f87a3f: mov rax, qword ptr [rbp - 0x178]
    rax = v7387;

    // 0x140f87a46: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7921;

    // 0x140f87a57: mov r14, qword ptr [rbp - 0x98]
    r14 = v8415;

    // 0x140f87a5e: or r12, r14
    r12 = v9399;

    // 0x140f87a6b: imul r12, rax
    r12 = t150;

    // 0x140f87a6f: mov r13, qword ptr [rbp - 0x170]
    r13 = v8544;

    // 0x140f87a76: add r12, r13
    r12 = t151;

    // 0x140f87a79: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4680;

    // 0x140f87a80: imul r12, r15
    r12 = v9416;

    // 0x140f87a84: mov rbx, qword ptr [rbp - 0x168]
    rbx = v8825;

    // 0x140f87a8b: add rbx, r12
    rbx = t152;

    // 0x140f87a8e: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3388;

    // 0x140f87a95: add rdx, r13
    rdx = t153;

    // 0x140f87a98: sub rdx, r12
    rdx = t154;

    // 0x140f87a9b: mov rax, rdx
    rax = v9450;

    // 0x140f87a9e: mov r10, rdx
    r10 = v9450;

    // 0x140f87aaf: mov r11, qword ptr [rbp - 0x180]
    r11 = v7448;

    // 0x140f87abb: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4935;

    // 0x140f87ac2: mov rsi, qword ptr [rbp - 0x190]
    rsi = v5309;

    // 0x140f87ac9: mov rdi, qword ptr [rbp - 0x188]
    rdi = v5328;

    // 0x140f87ae5: mov rdx, r11
    rdx = v9508;

    // 0x140f87aef: mov rcx, rdx
    rcx = v9526;

    // 0x140f87af6: mov rsi, rdx
    rsi = v9526;

    // 0x140f87b0d: mov r9, r11
    r9 = v9508;

    // 0x140f87b17: mov rcx, r9
    rcx = v9573;

    // 0x140f87b1e: mov rdx, r9
    rdx = v9573;

    // 0x140f87b40: mov r8, r11
    r8 = v9508;

    // 0x140f87b4a: mov rcx, r8
    rcx = v9635;

    // 0x140f87b51: mov r9, r8
    r9 = v9635;

    // 0x140f87b8c: mov r9, r11
    r9 = v9508;

    // 0x140f87b96: mov rcx, r9
    rcx = v9718;

    // 0x140f87b9d: mov r8, r9
    r8 = v9718;

    // 0x140f87bc3: mov r11, qword ptr [rbp - 0x130]
    r11 = v2878;

    // 0x140f87bca: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6615;

    // 0x140f87bd1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6733;

    // 0x140f87bdc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7330;

    // 0x140f87be7: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7617;

    // 0x140f87bf2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7846;

    // 0x140f87bfd: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7879;

    // 0x140f87c0b: or rcx, r14
    rcx = v9399;

    // 0x140f87c18: imul rcx, rdx
    rcx = t155;

    // 0x140f87c1c: sub rcx, r12
    rcx = t156;

    // 0x140f87c1f: sub rcx, rax
    rcx = v9883;

    // 0x140f87c22: add rcx, r13
    rcx = t157;

    // 0x140f87c25: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8476;

    // 0x140f87c29: sub rdx, qword ptr [rbp - 0xa0]
    rdx = t158;

    // 0x140f87c30: sub rdx, r12
    rdx = t159;

    // 0x140f87c33: mov r13, qword ptr [rbp - 0x30]
    r13 = v3274;

    // 0x140f87c37: imul rcx, r13
    rcx = v9899;

    // 0x140f87c3b: sub rdx, rax
    rdx = v9917;

    // 0x140f87c3e: add rax, rcx
    rax = v9927;

    // 0x140f87c41: sub rdx, rcx
    rdx = t160;

    // 0x140f87c44: add rbx, rax
    rbx = t161;

    // 0x140f87c47: sub r10, rax
    r10 = t162;

    // 0x140f87c4a: imul rdx, r13
    rdx = v9947;

    // 0x140f87c4e: add rbx, rdx
    rbx = t163;

    // 0x140f87c51: sub r10, rdx
    r10 = t164;

    // 0x140f87c54: mov r14, qword ptr [rbp - 0x10]
    r14 = v7595;

    // 0x140f87c58: imul r10, r14
    r10 = t165;

    // 0x140f87c5c: add r10, rbx
    r10 = t166;

    // 0x140f87c66: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3414;

    // 0x140f87c6d: mov eax, r9d
    rax = t167;

    // 0x140f87c7a: imul rcx, rax
    rcx = t168;

    // 0x140f87c7e: mov rax, qword ptr [rbp - 0xb8]
    rax = v8674;

    // 0x140f87ca3: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3401;

    // 0x140f87caa: mov rdi, rdx
    rdi = v10047;

    // 0x140f87cad: imul rdi, rax
    rdi = t169;

    // 0x140f87cb4: imul rax, rdx
    rax = t170;

    // 0x140f87cc2: imul rdx, r8
    rdx = t171;

    // 0x140f87cca: add rcx, rdi
    rcx = t172;

    // 0x140f87ccd: add rsi, rdi
    rsi = t173;

    // 0x140f87cd0: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4663;

    // 0x140f87cd7: imul rcx, r12
    rcx = v10076;

    // 0x140f87cdb: sub rsi, rcx
    rsi = t174;

    // 0x140f87ce8: add rdi, rsi
    rdi = t175;

    // 0x140f87ceb: mov r10, r15
    r10 = v9424;

    // 0x140f87cee: imul rdi, r15
    rdi = v10108;

    // 0x140f87cf2: add rdi, rcx
    rdi = t176;

    // 0x140f87cf5: sub rax, rdi
    rax = t177;

    // 0x140f87cf8: mov rcx, rax
    rcx = v10130;

    // 0x140f87cfb: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5531;

    // 0x140f87d06: add rdi, rcx
    rdi = v10122;

    // 0x140f87d09: sub rax, rcx
    rax = v10130;

    // 0x140f87d0c: add rdx, rdi
    rdx = t178;

    // 0x140f87d0f: neg rdi
    rdi = t179;

    // 0x140f87d12: imul rdi, r13
    rdi = v10170;

    // 0x140f87d16: add rdx, rdi
    rdx = t180;

    // 0x140f87d19: sub rax, rdi
    rax = t181;

    // 0x140f87d1c: mov rsi, r14
    rsi = v9991;

    // 0x140f87d1f: imul rax, r14
    rax = t182;

    // 0x140f87d23: add rax, rdx
    rax = t183;

    // 0x140f87d2d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7717;

    // 0x140f87d31: or rcx, r14
    rcx = v9991;

    // 0x140f87d3e: imul rax, rcx
    rax = t184;

    // 0x140f87d42: mov rdx, rcx
    rdx = v10225;

    // 0x140f87d4f: add rcx, rax
    rcx = t185;

    // 0x140f87d52: imul rcx, r9
    rcx = t186;

    // 0x140f87d5d: mov rax, qword ptr [rbp - 0x138]
    rax = v3427;

    // 0x140f87d64: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4743;

    // 0x140f87d6b: sub rax, rcx
    rax = v10265;

    // 0x140f87d6e: imul rax, rdx
    rax = t187;

    // 0x140f87d72: add rax, rcx
    rax = v10277;

    // 0x140f87d7c: or rsi, r13
    rsi = t188;

    // 0x140f87d7f: or rsi, qword ptr [rbp - 0xd0]
    rsi = v10300;

    // 0x140f87d86: mov r8, qword ptr [rbp - 0x140]
    r8 = v3440;

    // 0x140f87d8d: mov rax, r8
    rax = v10314;

    // 0x140f87d90: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4462;

    // 0x140f87d97: sub rax, rcx
    rax = v10316;

    // 0x140f87d9a: or rsi, rbx
    rsi = v10307;

    // 0x140f87d9d: imul rsi, rax
    rsi = t189;

    // 0x140f87da1: add rsi, rcx
    rsi = v10335;

    // 0x140f87dab: mov r14, qword ptr [rbp - 0x68]
    r14 = v7126;

    // 0x140f87daf: mov rax, r14
    rax = v10358;

    // 0x140f87db2: imul rax, r8
    rax = v10314;

    // 0x140f87dc0: mov rsi, rax
    rsi = v10362;

    // 0x140f87dc3: imul rax, rdx
    rax = t190;

    // 0x140f87dcb: imul rcx, r8
    rcx = t191;

    // 0x140f87dd9: imul rsi, rdi
    rsi = t192;

    // 0x140f87de5: imul rdx, r8
    rdx = t193;

    // 0x140f87de9: imul r8, rdi
    r8 = t194;

    // 0x140f87ded: mov r15, r8
    r15 = v10403;

    // 0x140f87dfa: sub rdi, qword ptr [rbp - 0x120]
    rdi = v10409;

    // 0x140f87e01: imul rdi, r12
    rdi = v10411;

    // 0x140f87e05: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5132;

    // 0x140f87e0c: imul rsi, r10
    rsi = v10425;

    // 0x140f87e1b: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v5575;

    // 0x140f87e22: sub r8, rsi
    r8 = v10467;

    // 0x140f87e3c: imul r9, r14
    r9 = v10487;

    // 0x140f87e40: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v3453;

    // 0x140f87e47: add r13, rdx
    r13 = t195;

    // 0x140f87e4a: add r13, rax
    r13 = t196;

    // 0x140f87e66: mov r14, rax
    r14 = v10370;

    // 0x140f87e69: sub r14, rbx
    r14 = v10533;

    // 0x140f87e6c: add r14, r15
    r14 = t197;

    // 0x140f87e6f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3274;

    // 0x140f87e73: imul r14, rsi
    r14 = v10543;

    // 0x140f87e77: sub r13, rbx
    r13 = v10503;

    // 0x140f87e7a: sub r13, r14
    r13 = t198;

    // 0x140f87e7d: add rdx, qword ptr [rbp - 0x18]
    rdx = t199;

    // 0x140f87e81: mov r15, r13
    r15 = v10565;

    // 0x140f87e84: mov r12, qword ptr [rbp - 0x78]
    r12 = v6648;

    // 0x140f87e88: imul r15, r12
    r15 = t200;

    // 0x140f87e8c: sub rdx, rbx
    rdx = v10573;

    // 0x140f87e8f: sub rdx, r15
    rdx = t201;

    // 0x140f87e92: add rdx, rax
    rdx = t202;

    // 0x140f87e95: add rbx, rcx
    rbx = v10376;

    // 0x140f87e98: add rbx, qword ptr [rbp - 0x28]
    rbx = t203;

    // 0x140f87e9c: sub rdx, r14
    rdx = t204;

    // 0x140f87e9f: add rbx, r14
    rbx = t205;

    // 0x140f87ea2: sub r13, r15
    r13 = t206;

    // 0x140f87ea5: add rbx, r15
    rbx = t207;

    // 0x140f87ea8: mov r10, qword ptr [rbp - 0x100]
    r10 = v6425;

    // 0x140f87eaf: imul rdx, r10
    rdx = v10629;

    // 0x140f87eb3: sub r13, rdx
    r13 = t208;

    // 0x140f87eb6: add rbx, rdx
    rbx = t209;

    // 0x140f87eb9: mov r14, qword ptr [rbp - 0xf8]
    r14 = v6456;

    // 0x140f87ec0: imul r13, r14
    r13 = t210;

    // 0x140f87ec4: add rbx, r13
    rbx = t211;

    // 0x140f87ec7: mov r15, qword ptr [rbp - 0x130]
    r15 = v2878;

    // 0x140f87ed5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5883;

    // 0x140f87ee3: sub rcx, r11
    rcx = v10720;

    // 0x140f87ef3: mov rax, qword ptr [rbp - 0x148]
    rax = v3530;

    // 0x140f87efa: add rax, qword ptr [rbp - 0x10]
    rax = v10746;

    // 0x140f87efe: add rax, r11
    rax = v10748;

    // 0x140f87f01: mov rdx, rax
    rdx = v10756;

    // 0x140f87f15: add rax, rcx
    rax = v10768;

    // 0x140f87f1f: mov rax, qword ptr [rbp - 0x68]
    rax = v7126;

    // 0x140f87f2d: imul rax, rcx
    rax = v10801;

    // 0x140f87f31: sub r9, r8
    r9 = v10489;

    // 0x140f87f3b: sub r9, rcx
    r9 = v10807;

    // 0x140f87f3e: mov rdi, rcx
    rdi = v10823;

    // 0x140f87f4e: imul rcx, r12
    rcx = t212;

    // 0x140f87f52: sub r9, rcx
    r9 = t213;

    // 0x140f87f5f: add rdx, r9
    rdx = t214;

    // 0x140f87f62: imul rdx, r10
    rdx = v10861;

    // 0x140f87f66: sub r9, rdx
    r9 = t215;

    // 0x140f87f73: add rsi, r9
    rsi = t216;

    // 0x140f87f76: imul rsi, r14
    rsi = t217;

    // 0x140f87f81: add rax, r8
    rax = v10895;

    // 0x140f87f84: add rax, rdi
    rax = v10903;

    // 0x140f87f87: add rax, rcx
    rax = t218;

    // 0x140f87f8a: add rax, rdx
    rax = t219;

    // 0x140f87f8d: add rax, rsi
    rax = t220;

    // 0x140f87f9a: add rcx, rax
    rcx = t221;

    // 0x140f87f9d: add rcx, qword ptr [rbp - 0x80]
    rcx = t222;

    // 0x140f87fa1: mov r12, r15
    r12 = v10697;

    // 0x140f87fab: pop rbp
    rbp = v2057;

    // 0x1404594cd: mov rsp, r12
    rsp = v10961;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9803;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9816;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9829;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9842;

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
    rax = v9855;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9997;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10204;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10250;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10281;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10339;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10689;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401df007: mov rsi, rdx
    rsi = v11045;

    // 0x1401df00a: mov rax, rcx
    rax = v10989;

    // 0x1401df00d: movabs rdx, 0x9b64fffc71006ba0
    rdx = 0x9b64fffc71006ba0;

    // 0x1401df017: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1401df021: mov r10, rcx
    r10 = v10989;

    // 0x1401df024: imul r10, r9
    r10 = t223;

    // 0x1401df028: mov rbx, r10
    rbx = v11133;

    // 0x1401df02b: shr rbx, 0x20
    rbx = t224;

    // 0x1401df02f: mov rcx, r10
    rcx = v11133;

    // 0x1401df032: shr rcx, 0x3c
    rcx = t225;

    // 0x1401df036: shr rbx, cl
    rbx = t226;

    // 0x1401df039: xor rbx, r10
    rbx = t227;

    // 0x1401df03c: imul rbx, r9
    rbx = t228;

    // 0x1401df040: xor rbx, rax
    rbx = t229;

    // 0x1401df046: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1401df059: imul rcx, rbx
    rcx = t230;

    // 0x1401df067: xor rdi, rax
    rdi = t231;

    // 0x1401df06a: xor rdi, rcx
    rdi = t232;

    // 0x1401df06d: imul rbx, rdx
    rbx = t233;

    // 0x1401df078: sub rax, rbx
    rax = t234;

    // 0x1401df07b: mov rcx, rdi
    rcx = v11208;

    // 0x1401df07e: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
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
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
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
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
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
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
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
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t284;
    *(uint8_t*)0x7fff001fef46 = t285;
    *(uint8_t*)0x7fff001fef45 = t286;
    *(uint8_t*)0x7fff001fef44 = t287;
    *(uint8_t*)0x7fff001fef43 = t288;
    *(uint8_t*)0x7fff001fef42 = t289;
    *(uint8_t*)0x7fff001fef41 = t290;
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
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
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

    // 0x1403a68b2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14021f2c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14021f2d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f8658a: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f865a5: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x140f865ca: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2a7869594e5ca1dc;

    // 0x140f865dd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2841;

    // 0x140f86604: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x140f866b3: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2837;

    // 0x140f866c0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3114;

    // 0x140f866d8: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v2909;

    // 0x140f8670d: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3212;

    // 0x140f86742: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3274;

    // 0x140f86750: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v3303;

    // 0x140f8675b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t319;
    *(uint8_t*)0x7fff001fedce = t320;
    *(uint8_t*)0x7fff001fedcd = t321;
    *(uint8_t*)0x7fff001fedcc = t322;
    *(uint8_t*)0x7fff001fedcb = t323;
    *(uint8_t*)0x7fff001fedca = t324;
    *(uint8_t*)0x7fff001fedc9 = t325;
    *(uint64_t*)0x7fff001fedc8 = v3321;

    // 0x140f86763: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t326;
    *(uint8_t*)0x7fff001fed56 = t327;
    *(uint8_t*)0x7fff001fed55 = t328;
    *(uint8_t*)0x7fff001fed54 = t329;
    *(uint8_t*)0x7fff001fed53 = t330;
    *(uint8_t*)0x7fff001fed52 = t331;
    *(uint8_t*)0x7fff001fed51 = t332;
    *(uint64_t*)0x7fff001fed50 = v3334;

    // 0x140f86772: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t333;
    *(uint8_t*)0x7fff001fedae = t334;
    *(uint8_t*)0x7fff001fedad = t335;
    *(uint8_t*)0x7fff001fedac = t336;
    *(uint8_t*)0x7fff001fedab = t337;
    *(uint8_t*)0x7fff001fedaa = t338;
    *(uint8_t*)0x7fff001feda9 = t339;
    *(uint64_t*)0x7fff001feda8 = v3349;

    // 0x140f86780: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t340;
    *(uint8_t*)0x7fff001fedb6 = t341;
    *(uint8_t*)0x7fff001fedb5 = t342;
    *(uint8_t*)0x7fff001fedb4 = t343;
    *(uint8_t*)0x7fff001fedb3 = t344;
    *(uint8_t*)0x7fff001fedb2 = t345;
    *(uint8_t*)0x7fff001fedb1 = t346;
    *(uint64_t*)0x7fff001fedb0 = v3362;

    // 0x140f8678b: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v3375;

    // 0x140f86799: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t347;
    *(uint8_t*)0x7fff001fed0e = t348;
    *(uint8_t*)0x7fff001fed0d = t349;
    *(uint8_t*)0x7fff001fed0c = t350;
    *(uint8_t*)0x7fff001fed0b = t351;
    *(uint8_t*)0x7fff001fed0a = t352;
    *(uint8_t*)0x7fff001fed09 = t353;
    *(uint64_t*)0x7fff001fed08 = v3388;

    // 0x140f867a7: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t354;
    *(uint8_t*)0x7fff001fec7e = t355;
    *(uint8_t*)0x7fff001fec7d = t356;
    *(uint8_t*)0x7fff001fec7c = t357;
    *(uint8_t*)0x7fff001fec7b = t358;
    *(uint8_t*)0x7fff001fec7a = t359;
    *(uint8_t*)0x7fff001fec79 = t360;
    *(uint64_t*)0x7fff001fec78 = v3401;

    // 0x140f867b5: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t361;
    *(uint8_t*)0x7fff001fec86 = t362;
    *(uint8_t*)0x7fff001fec85 = t363;
    *(uint8_t*)0x7fff001fec84 = t364;
    *(uint8_t*)0x7fff001fec83 = t365;
    *(uint8_t*)0x7fff001fec82 = t366;
    *(uint8_t*)0x7fff001fec81 = t367;
    *(uint64_t*)0x7fff001fec80 = v3414;

    // 0x140f867c3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t368;
    *(uint8_t*)0x7fff001fecfe = t369;
    *(uint8_t*)0x7fff001fecfd = t370;
    *(uint8_t*)0x7fff001fecfc = t371;
    *(uint8_t*)0x7fff001fecfb = t372;
    *(uint8_t*)0x7fff001fecfa = t373;
    *(uint8_t*)0x7fff001fecf9 = t374;
    *(uint64_t*)0x7fff001fecf8 = v3427;

    // 0x140f867d1: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t375;
    *(uint8_t*)0x7fff001fecf6 = t376;
    *(uint8_t*)0x7fff001fecf5 = t377;
    *(uint8_t*)0x7fff001fecf4 = t378;
    *(uint8_t*)0x7fff001fecf3 = t379;
    *(uint8_t*)0x7fff001fecf2 = t380;
    *(uint8_t*)0x7fff001fecf1 = t381;
    *(uint64_t*)0x7fff001fecf0 = v3440;

    // 0x140f867df: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t382;
    *(uint8_t*)0x7fff001fec76 = t383;
    *(uint8_t*)0x7fff001fec75 = t384;
    *(uint8_t*)0x7fff001fec74 = t385;
    *(uint8_t*)0x7fff001fec73 = t386;
    *(uint8_t*)0x7fff001fec72 = t387;
    *(uint8_t*)0x7fff001fec71 = t388;
    *(uint64_t*)0x7fff001fec70 = v3453;

    // 0x140f867e6: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2878;

    // 0x140f867ed: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x140f8681e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3515;

    // 0x140f86828: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xd8;
    *(uint8_t*)0x7fff001fecee = 0xb4;
    *(uint8_t*)0x7fff001feced = 0xbf;
    *(uint8_t*)0x7fff001fecec = 0xd2;
    *(uint8_t*)0x7fff001feceb = 0xd;
    *(uint8_t*)0x7fff001fecea = 0xbf;
    *(uint8_t*)0x7fff001fece9 = 0x72;
    *(uint64_t*)0x7fff001fece8 = v3530;

    // 0x140f86833: cmp rdx, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f86884: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x140f8688a: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x140f868a0: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3347;

    // 0x140f868be: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3635;

    // 0x140f868cf: cmp esi, eax
    *(bytes<0>*)<sym> = 0xfffa1400;

    // 0x140f868dc: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140f86905: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3869;

    // 0x140f86a1f: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4240;

    // 0x140f86b12: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4502;

    // 0x140f86b33: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4462;

    // 0x140f86b5f: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4593;

    // 0x140f86b7d: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4631;

    // 0x140f86b8e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4663;

    // 0x140f86b9f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4680;

    // 0x140f86c03: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x81b72c183775b1;

    // 0x140f86c19: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x81b72c183775b2;

    // 0x140f86c85: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x6;
    *(uint8_t*)0x7fff001fec9e = 0x31;
    *(uint8_t*)0x7fff001fec9d = 0xd8;
    *(uint8_t*)0x7fff001fec9c = 0xdb;
    *(uint8_t*)0x7fff001fec9b = 0xea;
    *(uint8_t*)0x7fff001fec9a = 0xd3;
    *(uint8_t*)0x7fff001fec99 = 0xae;
    *(uint64_t*)0x7fff001fec98 = v4935;

    // 0x140f86cb9: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v4875;

    // 0x140f86d38: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5132;

    // 0x140f86dbb: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4826;

    // 0x140f86dc3: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0xf9;
    *(uint8_t*)0x7fff001feca6 = 0xce;
    *(uint8_t*)0x7fff001feca5 = 0xa7;
    *(uint8_t*)0x7fff001feca4 = 0x23;
    *(uint8_t*)0x7fff001feca3 = 0x15;
    *(uint8_t*)0x7fff001feca2 = 0x4c;
    *(uint8_t*)0x7fff001feca1 = 0x41;
    *(uint64_t*)0x7fff001feca0 = v5309;

    // 0x140f86dd1: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x1d;
    *(uint8_t*)0x7fff001feca9 = 0xef;
    *(uint64_t*)0x7fff001feca8 = v5328;

    // 0x140f86e1a: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4743;

    // 0x140f86e4f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd16e436d3dc4a5ee;

    // 0x140f86e81: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5531;

    // 0x140f86e98: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = 0x41;
    *(uint8_t*)0x7fff001fec8e = 0xd1;
    *(uint8_t*)0x7fff001fec8d = 0xfd;
    *(uint8_t*)0x7fff001fec8c = 0x9d;
    *(uint8_t*)0x7fff001fec8b = 0x21;
    *(uint8_t*)0x7fff001fec8a = 0x38;
    *(uint8_t*)0x7fff001fec89 = 0x9f;
    *(uint64_t*)0x7fff001fec88 = v5575;

    // 0x140f86fad: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x2;
    *(uint8_t*)0x7fff001fed46 = 0xd6;
    *(uint8_t*)0x7fff001fed45 = 0x64;
    *(uint8_t*)0x7fff001fed44 = 0xb7;
    *(uint8_t*)0x7fff001fed43 = 0x7d;
    *(uint8_t*)0x7fff001fed42 = 0xa1;
    *(uint8_t*)0x7fff001fed41 = 0x56;
    *(uint64_t*)0x7fff001fed40 = v5883;

    // 0x140f86fba: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v5877;

    // 0x140f86ff8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5982;

    // 0x140f8702d: and ebx, r8d
    *(bytes<0>*)<sym> = t389;

    // 0x140f87030: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t390;
    *(uint8_t*)0x7fff001fede6 = t391;
    *(uint8_t*)0x7fff001fede5 = t392;
    *(uint8_t*)0x7fff001fede4 = t393;
    *(uint8_t*)0x7fff001fede3 = t394;
    *(uint8_t*)0x7fff001fede2 = t395;
    *(uint8_t*)0x7fff001fede1 = t396;
    *(uint64_t*)0x7fff001fede0 = v6056;

    // 0x140f87082: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t397;
    *(uint8_t*)0x7fff001fee2e = t398;
    *(uint8_t*)0x7fff001fee2d = t399;
    *(uint8_t*)0x7fff001fee2c = t400;
    *(uint8_t*)0x7fff001fee2b = t401;
    *(uint8_t*)0x7fff001fee2a = t402;
    *(uint8_t*)0x7fff001fee29 = t403;
    *(uint64_t*)0x7fff001fee28 = v6164;

    // 0x140f87167: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6425;

    // 0x140f87179: and ebx, esi
    *(bytes<0>*)<sym> = t404;

    // 0x140f871ec: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t405;
    *(uint8_t*)0x7fff001fedb6 = t406;
    *(uint8_t*)0x7fff001fedb5 = t407;
    *(uint8_t*)0x7fff001fedb4 = t408;
    *(uint8_t*)0x7fff001fedb3 = t409;
    *(uint8_t*)0x7fff001fedb2 = t410;
    *(uint8_t*)0x7fff001fedb1 = t411;
    *(uint64_t*)0x7fff001fedb0 = v6615;

    // 0x140f87206: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t412;
    *(uint8_t*)0x7fff001fedbe = t413;
    *(uint8_t*)0x7fff001fedbd = t414;
    *(uint8_t*)0x7fff001fedbc = t415;
    *(uint8_t*)0x7fff001fedbb = t416;
    *(uint8_t*)0x7fff001fedba = t417;
    *(uint8_t*)0x7fff001fedb9 = t418;
    *(uint64_t*)0x7fff001fedb8 = v6648;

    // 0x140f8722c: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t419;
    *(uint8_t*)0x7fff001fed3e = t420;
    *(uint8_t*)0x7fff001fed3d = t421;
    *(uint8_t*)0x7fff001fed3c = t422;
    *(uint8_t*)0x7fff001fed3b = t423;
    *(uint8_t*)0x7fff001fed3a = t424;
    *(uint8_t*)0x7fff001fed39 = t425;
    *(uint64_t*)0x7fff001fed38 = v6456;

    // 0x140f87236: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t426;
    *(uint8_t*)0x7fff001fed86 = t427;
    *(uint8_t*)0x7fff001fed85 = t428;
    *(uint8_t*)0x7fff001fed84 = t429;
    *(uint8_t*)0x7fff001fed83 = t430;
    *(uint8_t*)0x7fff001fed82 = t431;
    *(uint8_t*)0x7fff001fed81 = t432;
    *(uint64_t*)0x7fff001fed80 = v6733;

    // 0x140f872f2: cmp r8, r9
    *(bytes<0>*)<sym> = v6807;

    // 0x140f872f9: cmp rdx, r9
    *(bytes<0>*)<sym> = v6838;

    // 0x140f8730b: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f87326: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f87360: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7126;

    // 0x140f8741e: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t433;
    *(uint8_t*)0x7fff001fed56 = t434;
    *(uint8_t*)0x7fff001fed55 = t435;
    *(uint8_t*)0x7fff001fed54 = t436;
    *(uint8_t*)0x7fff001fed53 = t437;
    *(uint8_t*)0x7fff001fed52 = t438;
    *(uint8_t*)0x7fff001fed51 = t439;
    *(uint64_t*)0x7fff001fed50 = v7330;

    // 0x140f8744c: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint32_t*)0x7fff001fedd8 = 0x400;

    // 0x140f87456: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0xbc;
    *(uint8_t*)0x7fff001fecba = 0xb8;
    *(uint8_t*)0x7fff001fecb9 = 0x6b;
    *(uint64_t*)0x7fff001fecb8 = v7387;

    // 0x140f87480: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7448;

    // 0x140f87487: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x400;

    // 0x140f874e6: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t440;
    *(uint8_t*)0x7fff001fee26 = t441;
    *(uint8_t*)0x7fff001fee25 = t442;
    *(uint8_t*)0x7fff001fee24 = t443;
    *(uint8_t*)0x7fff001fee23 = t444;
    *(uint8_t*)0x7fff001fee22 = t445;
    *(uint8_t*)0x7fff001fee21 = t446;
    *(uint64_t*)0x7fff001fee20 = v7595;

    // 0x140f874f1: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t447;
    *(uint8_t*)0x7fff001feda6 = t448;
    *(uint8_t*)0x7fff001feda5 = t449;
    *(uint8_t*)0x7fff001feda4 = t450;
    *(uint8_t*)0x7fff001feda3 = t451;
    *(uint8_t*)0x7fff001feda2 = t452;
    *(uint8_t*)0x7fff001feda1 = t453;
    *(uint64_t*)0x7fff001feda0 = v7617;

    // 0x140f87556: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7717;

    // 0x140f87579: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v7754;

    // 0x140f875ab: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t454;
    *(uint8_t*)0x7fff001fedae = t455;
    *(uint8_t*)0x7fff001fedad = t456;
    *(uint8_t*)0x7fff001fedac = t457;
    *(uint8_t*)0x7fff001fedab = t458;
    *(uint8_t*)0x7fff001fedaa = t459;
    *(uint8_t*)0x7fff001feda9 = t460;
    *(uint64_t*)0x7fff001feda8 = v7846;

    // 0x140f875c0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t461;
    *(uint8_t*)0x7fff001fee0e = t462;
    *(uint8_t*)0x7fff001fee0d = t463;
    *(uint8_t*)0x7fff001fee0c = t464;
    *(uint8_t*)0x7fff001fee0b = t465;
    *(uint8_t*)0x7fff001fee0a = t466;
    *(uint8_t*)0x7fff001fee09 = t467;
    *(uint64_t*)0x7fff001fee08 = v7879;

    // 0x140f875db: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v7921;

    // 0x140f875e6: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140f875f0: cmp ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f875f5: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint32_t*)0x7fff001fed70 = 0x400;

    // 0x140f87604: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140f87766: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t468;
    *(uint8_t*)0x7fff001fed9e = t469;
    *(uint8_t*)0x7fff001fed9d = t470;
    *(uint8_t*)0x7fff001fed9c = t471;
    *(uint8_t*)0x7fff001fed9b = t472;
    *(uint8_t*)0x7fff001fed9a = t473;
    *(uint8_t*)0x7fff001fed99 = t474;
    *(uint64_t*)0x7fff001fed98 = v8415;

    // 0x140f8779b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t475;
    *(uint8_t*)0x7fff001fedc6 = t476;
    *(uint8_t*)0x7fff001fedc5 = t477;
    *(uint8_t*)0x7fff001fedc4 = t478;
    *(uint8_t*)0x7fff001fedc3 = t479;
    *(uint8_t*)0x7fff001fedc2 = t480;
    *(uint8_t*)0x7fff001fedc1 = t481;
    *(uint64_t*)0x7fff001fedc0 = v8476;

    // 0x140f877bf: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t482;
    *(uint8_t*)0x7fff001fed96 = t483;
    *(uint8_t*)0x7fff001fed95 = t484;
    *(uint8_t*)0x7fff001fed94 = t485;
    *(uint8_t*)0x7fff001fed93 = t486;
    *(uint8_t*)0x7fff001fed92 = t487;
    *(uint8_t*)0x7fff001fed91 = t488;
    *(uint64_t*)0x7fff001fed90 = v8525;

    // 0x140f877c9: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t489;
    *(uint8_t*)0x7fff001fecc6 = t490;
    *(uint8_t*)0x7fff001fecc5 = t491;
    *(uint8_t*)0x7fff001fecc4 = t492;
    *(uint8_t*)0x7fff001fecc3 = t493;
    *(uint8_t*)0x7fff001fecc2 = t494;
    *(uint8_t*)0x7fff001fecc1 = t495;
    *(uint64_t*)0x7fff001fecc0 = v8544;

    // 0x140f87828: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x6d;
    *(uint8_t*)0x7fff001fed8e = 0x88;
    *(uint8_t*)0x7fff001fed8d = 0x87;
    *(uint8_t*)0x7fff001fed8c = 0xe;
    *(uint8_t*)0x7fff001fed8b = 0x80;
    *(uint8_t*)0x7fff001fed8a = 0x19;
    *(uint8_t*)0x7fff001fed89 = 0x50;
    *(uint64_t*)0x7fff001fed88 = v8650;

    // 0x140f87836: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xe4;
    *(uint8_t*)0x7fff001fed7e = 0xce;
    *(uint8_t*)0x7fff001fed7d = 0xc2;
    *(uint8_t*)0x7fff001fed7c = 0xea;
    *(uint8_t*)0x7fff001fed7b = 0xbc;
    *(uint8_t*)0x7fff001fed7a = 0x29;
    *(uint8_t*)0x7fff001fed79 = 0xd4;
    *(uint64_t*)0x7fff001fed78 = v8674;

    // 0x140f87885: mov dword ptr [rbp - 0x1c], ebx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140f878af: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t496;
    *(uint8_t*)0x7fff001fecce = t497;
    *(uint8_t*)0x7fff001feccd = t498;
    *(uint8_t*)0x7fff001feccc = t499;
    *(uint8_t*)0x7fff001feccb = t500;
    *(uint8_t*)0x7fff001fecca = t501;
    *(uint8_t*)0x7fff001fecc9 = t502;
    *(uint64_t*)0x7fff001fecc8 = v8825;

    // 0x140f878cc: cmp r12d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f878d7: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140f87925: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f87948: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f87aa9: cmp ecx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x1;

    // 0x140f87ad0: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xef;
    *(uint64_t*)0x7fff001ff008 = v9488;

    // 0x140f87bce: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t503;
    *(uint8_t*)0x7fff001fee46 = t504;
    *(uint8_t*)0x7fff001fee45 = t505;
    *(uint8_t*)0x7fff001fee44 = t506;
    *(uint8_t*)0x7fff001fee43 = t507;
    *(uint8_t*)0x7fff001fee42 = t508;
    *(uint8_t*)0x7fff001fee41 = t509;
    *(uint64_t*)0x7fff001fee40 = v9790;

    // 0x140f87bd8: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
    *(uint64_t*)0x7fff001fee48 = v9803;

    // 0x140f87be3: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t517;
    *(uint8_t*)0x7fff001fee76 = t518;
    *(uint8_t*)0x7fff001fee75 = t519;
    *(uint8_t*)0x7fff001fee74 = t520;
    *(uint8_t*)0x7fff001fee73 = t521;
    *(uint8_t*)0x7fff001fee72 = t522;
    *(uint8_t*)0x7fff001fee71 = t523;
    *(uint64_t*)0x7fff001fee70 = v9816;

    // 0x140f87bee: mov qword ptr [r11 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t524;
    *(uint8_t*)0x7fff001fee8e = t525;
    *(uint8_t*)0x7fff001fee8d = t526;
    *(uint8_t*)0x7fff001fee8c = t527;
    *(uint8_t*)0x7fff001fee8b = t528;
    *(uint8_t*)0x7fff001fee8a = t529;
    *(uint8_t*)0x7fff001fee89 = t530;
    *(uint64_t*)0x7fff001fee88 = v9829;

    // 0x140f87bf9: mov qword ptr [r11 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t531;
    *(uint8_t*)0x7fff001fee96 = t532;
    *(uint8_t*)0x7fff001fee95 = t533;
    *(uint8_t*)0x7fff001fee94 = t534;
    *(uint8_t*)0x7fff001fee93 = t535;
    *(uint8_t*)0x7fff001fee92 = t536;
    *(uint8_t*)0x7fff001fee91 = t537;
    *(uint64_t*)0x7fff001fee90 = v9842;

    // 0x140f87c01: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t538;
    *(uint8_t*)0x7fff001fef36 = t539;
    *(uint8_t*)0x7fff001fef35 = t540;
    *(uint8_t*)0x7fff001fef34 = t541;
    *(uint8_t*)0x7fff001fef33 = t542;
    *(uint8_t*)0x7fff001fef32 = t543;
    *(uint8_t*)0x7fff001fef31 = t544;
    *(uint64_t*)0x7fff001fef30 = v9855;

    // 0x140f87c5f: mov qword ptr [r11 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t545;
    *(uint8_t*)0x7fff001fef3e = t546;
    *(uint8_t*)0x7fff001fef3d = t547;
    *(uint8_t*)0x7fff001fef3c = t548;
    *(uint8_t*)0x7fff001fef3b = t549;
    *(uint8_t*)0x7fff001fef3a = t550;
    *(uint8_t*)0x7fff001fef39 = t551;
    *(uint64_t*)0x7fff001fef38 = v9997;

    // 0x140f87c6d: mov eax, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x140f87d26: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t553;
    *(uint8_t*)0x7fff001fef46 = t554;
    *(uint8_t*)0x7fff001fef45 = t555;
    *(uint8_t*)0x7fff001fef44 = t556;
    *(uint8_t*)0x7fff001fef43 = t557;
    *(uint8_t*)0x7fff001fef42 = t558;
    *(uint8_t*)0x7fff001fef41 = t559;
    *(uint64_t*)0x7fff001fef40 = v10204;

    // 0x140f87d56: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t560;
    *(uint8_t*)0x7fff001fef66 = t561;
    *(uint8_t*)0x7fff001fef65 = t562;
    *(uint8_t*)0x7fff001fef64 = t563;
    *(uint8_t*)0x7fff001fef63 = t564;
    *(uint8_t*)0x7fff001fef62 = t565;
    *(uint8_t*)0x7fff001fef61 = t566;
    *(uint64_t*)0x7fff001fef60 = v10250;

    // 0x140f87d75: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t567;
    *(uint8_t*)0x7fff001fef96 = t568;
    *(uint8_t*)0x7fff001fef95 = t569;
    *(uint8_t*)0x7fff001fef94 = t570;
    *(uint8_t*)0x7fff001fef93 = t571;
    *(uint8_t*)0x7fff001fef92 = t572;
    *(uint8_t*)0x7fff001fef91 = t573;
    *(uint64_t*)0x7fff001fef90 = v10281;

    // 0x140f87da4: mov qword ptr [r11 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t574;
    *(uint8_t*)0x7fff001fef9e = t575;
    *(uint8_t*)0x7fff001fef9d = t576;
    *(uint8_t*)0x7fff001fef9c = t577;
    *(uint8_t*)0x7fff001fef9b = t578;
    *(uint8_t*)0x7fff001fef9a = t579;
    *(uint8_t*)0x7fff001fef99 = t580;
    *(uint64_t*)0x7fff001fef98 = v10339;

    // 0x140f87ddd: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t581;
    *(uint8_t*)0x7fff001fee0e = t582;
    *(uint8_t*)0x7fff001fee0d = t583;
    *(uint8_t*)0x7fff001fee0c = t584;
    *(uint8_t*)0x7fff001fee0b = t585;
    *(uint8_t*)0x7fff001fee0a = t586;
    *(uint8_t*)0x7fff001fee09 = t587;
    *(uint64_t*)0x7fff001fee08 = v10382;

    // 0x140f87e10: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x19;
    *(uint8_t*)0x7fff001fedf6 = 0x75;
    *(uint8_t*)0x7fff001fedf5 = 0x16;
    *(uint8_t*)0x7fff001fedf4 = 0xa4;
    *(uint8_t*)0x7fff001fedf3 = 0x32;
    *(uint8_t*)0x7fff001fedf2 = 0x27;
    *(uint8_t*)0x7fff001fedf1 = 0x3a;
    *(uint64_t*)0x7fff001fedf0 = v10433;

    // 0x140f87e17: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10448;

    // 0x140f87ece: mov qword ptr [r15 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t588;
    *(uint8_t*)0x7fff001fefb6 = t589;
    *(uint8_t*)0x7fff001fefb5 = t590;
    *(uint8_t*)0x7fff001fefb4 = t591;
    *(uint8_t*)0x7fff001fefb3 = t592;
    *(uint8_t*)0x7fff001fefb2 = t593;
    *(uint8_t*)0x7fff001fefb1 = t594;
    *(uint64_t*)0x7fff001fefb0 = v10689;

    // 0x140f87f18: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10780;

    // 0x1404594d0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x1404594d5;

    // 0x1404594dd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x1404594e1;

    // 0x1401deffe: push r14
    *(uint8_t*)0x7fff001feff7 = t595;
    *(uint8_t*)0x7fff001feff6 = t596;
    *(uint8_t*)0x7fff001feff5 = t597;
    *(uint8_t*)0x7fff001feff4 = t598;
    *(uint8_t*)0x7fff001feff3 = t599;
    *(uint8_t*)0x7fff001feff2 = t600;
    *(uint8_t*)0x7fff001feff1 = t601;
    *(uint64_t*)0x7fff001feff0 = v11001;

    // 0x1401df000: push rsi
    *(uint8_t*)0x7fff001fefef = t602;
    *(uint8_t*)0x7fff001fefee = t603;
    *(uint8_t*)0x7fff001fefed = t604;
    *(uint8_t*)0x7fff001fefec = t605;
    *(uint8_t*)0x7fff001fefeb = t606;
    *(uint8_t*)0x7fff001fefea = t607;
    *(uint8_t*)0x7fff001fefe9 = t608;
    *(uint64_t*)0x7fff001fefe8 = v11009;

    // 0x1401df001: push rdi
    *(uint8_t*)0x7fff001fefe7 = t609;
    *(uint8_t*)0x7fff001fefe6 = t610;
    *(uint8_t*)0x7fff001fefe5 = t611;
    *(uint8_t*)0x7fff001fefe4 = t612;
    *(uint8_t*)0x7fff001fefe3 = t613;
    *(uint8_t*)0x7fff001fefe2 = t614;
    *(uint8_t*)0x7fff001fefe1 = t615;
    *(uint64_t*)0x7fff001fefe0 = v11041;

    // 0x1401df002: push rbx
    *(uint8_t*)0x7fff001fefdf = t616;
    *(uint8_t*)0x7fff001fefde = t617;
    *(uint8_t*)0x7fff001fefdd = t618;
    *(uint8_t*)0x7fff001fefdc = t619;
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint64_t*)0x7fff001fefd8 = v11039;

    // 0x1401df043: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff05f = t623;
    *(uint8_t*)0x7fff001ff05e = t624;
    *(uint8_t*)0x7fff001ff05d = t625;
    *(uint8_t*)0x7fff001ff05c = t626;
    *(uint8_t*)0x7fff001ff05b = t627;
    *(uint8_t*)0x7fff001ff05a = t628;
    *(uint8_t*)0x7fff001ff059 = t629;
    *(uint64_t*)0x7fff001ff058 = v10995;

    // 0x1401df07e: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1d;
    *(uint8_t*)0x7fff001fefa9 = 0xf0;
    *(uint64_t*)0x7fff001fefa8 = 0x1401df080;

    // 0x3e4e7b5be2d158f8: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t630;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t630;

    // 0x3e4e7b5be2d158fa: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t631;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t631;

    // 0x3e4e7b5be2d158fc: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t632;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t632;

    // 0x3e4e7b5be2d158fe: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t633;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t633;

    // 0x3e4e7b5be2d15900: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t634;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t634;

    // 0x3e4e7b5be2d15902: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t635;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t635;

    // 0x3e4e7b5be2d15904: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t636;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t636;

    // 0x3e4e7b5be2d15906: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t637;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t637;

    // 0x3e4e7b5be2d15908: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t638;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t638;

    // 0x3e4e7b5be2d1590a: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t639;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t639;

    // 0x3e4e7b5be2d1590c: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t640;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t640;

    // 0x3e4e7b5be2d1590e: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t641;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t641;

    // 0x3e4e7b5be2d15910: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t642;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t642;

    // 0x3e4e7b5be2d15912: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t643;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t643;

    // 0x3e4e7b5be2d15914: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t644;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t644;

    // 0x3e4e7b5be2d15916: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t645;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t645;

    // 0x3e4e7b5be2d15918: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t646;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t646;

    // 0x3e4e7b5be2d1591a: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t647;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t647;

    // 0x3e4e7b5be2d1591c: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t648;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t648;

    // 0x3e4e7b5be2d1591e: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t649;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t649;

    // 0x3e4e7b5be2d15920: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t650;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t650;

    // 0x3e4e7b5be2d15922: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t651;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t651;

    // 0x3e4e7b5be2d15924: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t652;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t652;

    // 0x3e4e7b5be2d15926: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t653;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t653;

    // 0x3e4e7b5be2d15928: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t654;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t654;

    // 0x3e4e7b5be2d1592a: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t655;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t655;

    // 0x3e4e7b5be2d1592c: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t656;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t656;

    // 0x3e4e7b5be2d1592e: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t657;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t657;

    // 0x3e4e7b5be2d15930: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t658;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t658;

    // 0x3e4e7b5be2d15932: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t659;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t659;

    // 0x3e4e7b5be2d15934: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t660;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t660;

    // 0x3e4e7b5be2d15936: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t661;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t661;

    // 0x3e4e7b5be2d15938: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t662;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t662;

    // 0x3e4e7b5be2d1593a: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t663;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t663;

    // 0x3e4e7b5be2d1593c: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t664;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t664;

    // 0x3e4e7b5be2d1593e: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t665;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t665;

    // 0x3e4e7b5be2d15940: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t666;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t666;

    // 0x3e4e7b5be2d15942: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t667;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t667;

    // 0x3e4e7b5be2d15944: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t668;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t668;

    // 0x3e4e7b5be2d15946: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t669;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t669;

    // 0x3e4e7b5be2d15948: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t670;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t670;
```
