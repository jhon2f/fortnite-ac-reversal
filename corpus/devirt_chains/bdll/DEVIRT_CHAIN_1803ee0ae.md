# Devirtualized pseudocode — chain bdll_1803ee0ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ee0ae` |
| seed | `0x3a14d732bfcbf554` |
| insns_emulated | `2116` |
| expected_insns | `2055` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803a54a1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1858 |
| raw mem_writes | 2262 |
| stmts after lifting | 4120 |
| constant-only writes before fold | 2417 |
| constant-only writes after fold  | 2417 |
| byte-stores coalesced | 245 |
| stmts killed by DCE | 1773 |
| CSE duplicate RHS avoided | 46 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff090
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3373 - v3319)
    t2 = (v3366 + v3375)
    t3 = (v3399 + v3391)
    t4 = (v3464 - v3466)
    t5 = (v3617 - v3630)
    t6 = (v3644 - v3630)
    t7 = (v3699 + v3375)
    t8 = (v3765 + v3757)
    t9 = (v3816 + v3014)
   t10 = (v3966 - v2805)
   t11 = (v3987 - v3897)
   t12 = (v4029 + v4010)
   t13 = (v4600 + v3989)
   t14 = (v4607 - v4565)
   t15 = (v4631 + v4623)
   t16 = (v4716 >> 0x21)
   t17 = (0xc + v4714)
   t18 = (v4725 & v4727)
   t19 = zext<?>(v4744)
   t20 = (v4745 << 0x21)
   t21 = (v4753 | v4729)
   t22 = (v4824 - v4760)
   t23 = (v5047 + v3968)
   t24 = (v5054 - v5016)
   t25 = (v5066 - v5062)
   t26 = (v5082 + v5074)
   t27 = (v5638 ^ v5634)
   t28 = (v5640 * v5634)
   t29 = (v5651 >> 0x3c)
   t30 = (v5660 >> 0x20)
   t31 = (v5662 >> (zext<64>(extract<7:0>(v5653)) & 0x3f))
   t32 = (v5669 ^ v5647)
   t33 = (v5687 * v5634)
   t34 = (v5700 ^ v5698)
   t35 = (v5702 * v5698)
   t36 = (v5713 >> 0x3c)
   t37 = (v5722 >> 0x20)
   t38 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
   t39 = (v5731 ^ v5709)
   t40 = (v5738 * v5698)
   t41 = (v5694 ^ v5745)
   t42 = (v5758 ^ v5756)
   t43 = (v5762 * v5756)
   t44 = (v5773 >> 0x3c)
   t45 = (v5782 >> 0x20)
   t46 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
   t47 = (v5798 ^ v5749)
   t48 = (v5791 ^ v5769)
   t49 = (v5807 * v5756)
   t50 = (v5814 ^ v5745)
   t51 = (v5825 ^ v5818)
   t52 = (v5827 | v5800)
   t53 = concat(extract<63:8>(v5867), ((v5872 == 1) ? 0x1 : 0x0))
   t54 = (v5878 ^ v5876)
   t55 = (v5882 * v5876)
   t56 = (v5893 >> 0x3c)
   t57 = (v5902 >> 0x20)
   t58 = (v5904 >> (zext<64>(extract<7:0>(v5895)) & 0x3f))
   t59 = (v5911 ^ v5889)
   t60 = (v5918 * v5876)
   t61 = (v5925 ^ v5745)
   t62 = concat(0x0, ((v5958 == 1) ? 0x1 : 0x0))
   t63 = (v5968 ^ v5966)
   t64 = (v5970 * v5966)
   t65 = (v5981 >> 0x3c)
   t66 = (v5990 >> 0x20)
   t67 = (v5992 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
   t68 = (v5999 ^ v5977)
   t69 = (v6024 * v5966)
   t70 = (v6031 ^ v5745)
   t71 = (v6115 + v6065)
   t72 = (v7230 - v7223)
   t73 = (v7240 + v7232)
   t74 = (v7325 + v7272)
   t75 = -(v7472)
   t76 = (v7455 - v7472)
   t77 = (v7548 - v7546)
   t78 = (v7558 + v7550)
   t79 = (v7572 * v7546)
   t80 = (v7600 - v7602)
   t81 = (v7616 + v7602)
   t82 = zext<?>(v7788)
   t83 = -(v7789)
   t84 = (v8033 - v8026)
   t85 = (v8043 + v8035)
   t86 = (v8066 - v8053)
   t87 = (v8082 + v8074)
   t88 = (v8045 - v8053)
   t89 = (v8053 + v8026)
   t90 = (v8128 + v8120)
   t91 = -(v8453)
   t92 = zext<?>(v8776)
   t93 = zext<?>(v8897)
   t94 = zext<?>(v9108)
   t95 = zext<?>(v9169)
   t96 = zext<?>(v9230)
   t97 = zext<?>(v9261)
   t98 = zext<?>(v9382)
   t99 = concat(v8788, v8789, v8790, v8791, v8792, v8793, v8794, v8795)
  t100 = zext<?>(v9705)
  t101 = (v9710 ^ v9708)
  t102 = (v9712 * v9708)
  t103 = (v9723 >> 0x3c)
  t104 = (v9732 >> 0x20)
  t105 = (v9734 >> (zext<64>(extract<7:0>(v9725)) & 0x3f))
  t106 = (v9743 ^ v9719)
  t107 = (v9758 * v9708)
  t108 = (v9771 ^ v9769)
  t109 = (v9773 * v9769)
  t110 = (v9784 >> 0x3c)
  t111 = (v9793 >> 0x20)
  t112 = (v9795 >> (zext<64>(extract<7:0>(v9786)) & 0x3f))
  t113 = (v9802 ^ v9780)
  t114 = (v9809 * v9769)
  t115 = (v9765 ^ v9816)
  t116 = (v9827 ^ v9820)
  t117 = (v9838 ^ v9836)
  t118 = (v9840 * v9836)
  t119 = (v9851 >> 0x3c)
  t120 = (v9860 >> 0x20)
  t121 = (v9862 >> (zext<64>(extract<7:0>(v9853)) & 0x3f))
  t122 = (v9869 ^ v9847)
  t123 = (v9876 * v9836)
  t124 = (v9883 ^ v9816)
  t125 = (v9894 ^ v9887)
  t126 = (v9896 | v9829)
  t127 = concat(0x0, ((v9915 == 1) ? 0x1 : 0x0))
  t128 = (v9921 ^ v9919)
  t129 = (v9923 * v9919)
  t130 = (v9934 >> 0x3c)
  t131 = (v9943 >> 0x20)
  t132 = (v9945 >> (zext<64>(extract<7:0>(v9936)) & 0x3f))
  t133 = (v9952 ^ v9930)
  t134 = (v9959 * v9919)
  t135 = (v9966 ^ v9816)
  t136 = concat(0x0, ((v9985 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v10004)
  t138 = (v9750 * v10005)
  t139 = (v10055 + v10023)
  t140 = (v10113 - v10073)
  t141 = (v10129 + v10121)
  t142 = (v10073 + v10027)
  t143 = (v10139 + v10147)
  t144 = (v10464 ^ v10460)
  t145 = (v10466 * v10460)
  t146 = (v10477 >> 0x3c)
  t147 = (v10486 >> 0x20)
  t148 = (v10488 >> (zext<64>(extract<7:0>(v10479)) & 0x3f))
  t149 = (v10495 ^ v10473)
  t150 = (v10511 ^ v10509)
  t151 = (v10513 * v10509)
  t152 = (v10524 >> 0x3c)
  t153 = (v10533 >> 0x20)
  t154 = (v10535 >> (zext<64>(extract<7:0>(v10526)) & 0x3f))
  t155 = (v10502 * v10460)
  t156 = (v10542 ^ v10520)
  t157 = (v10553 * v10509)
  t158 = (v10549 ^ v10560)
  t159 = (v10573 ^ v10571)
  t160 = (v10575 * v10571)
  t161 = (v10586 >> 0x3c)
  t162 = (v10595 >> 0x20)
  t163 = (v10597 >> (zext<64>(extract<7:0>(v10588)) & 0x3f))
  t164 = (v10611 + v10564)
  t165 = (v10604 ^ v10582)
  t166 = (v10621 * v10571)
  t167 = (v10628 ^ v10560)
  t168 = (v10639 ^ v10632)
  t169 = (v10650 ^ v10648)
  t170 = (v10652 * v10648)
  t171 = (v10663 >> 0x3c)
  t172 = (v10672 >> 0x20)
  t173 = (v10674 >> (zext<64>(extract<7:0>(v10665)) & 0x3f))
  t174 = (v10681 ^ v10659)
  t175 = (v10688 * v10648)
  t176 = (v10695 ^ v10560)
  t177 = (v10706 ^ v10699)
  t178 = (v10827 * v10808)
  t179 = (v10810 * v10838)
  t180 = (v10834 + v10840)
  t181 = (v10708 | v10641)
  t182 = concat(0x0, ((v10922 == 1) ? 0x1 : 0x0))
  t183 = (v10462 ^ v10926)
  t184 = (v10928 * v10926)
  t185 = (v10939 >> 0x3c)
  t186 = (v10948 >> 0x20)
  t187 = (v10950 >> (zext<64>(extract<7:0>(v10941)) & 0x3f))
  t188 = (v10957 ^ v10935)
  t189 = (v10979 * v10926)
  t190 = (v10986 ^ v10560)
  t191 = concat(0x0, ((v11012 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v11058)
  t193 = (v11059 * v10613)
  t194 = (v11134 - v11066)
  t195 = (v11136 + 0x1a0d7)
  t196 = (v11152 + v11066)
  t197 = (v11455 - v11447)
  t198 = (v11465 + v11457)
  t199 = (v9706 ^ v11475)
  t200 = (v11477 * v11475)
  t201 = (v11488 >> 0x3c)
  t202 = (v11497 >> 0x20)
  t203 = (v11499 >> (zext<64>(extract<7:0>(v11490)) & 0x3f))
  t204 = (v11506 ^ v11484)
  t205 = (v11513 * v11475)
  t206 = (v11520 ^ v9816)
  t207 = (v11524 - v11546)
  t208 = (v11615 + v11554)
  t209 = zext<?>(v11693)
  t210 = (v11625 * v11694)
  t211 = (v11562 + v11716)
  t212 = (v11998 - v11996)
  t213 = (v12050 + v12000)
  t214 = (v12234 - v12226)
  t215 = (v12424 - v11546)
  t216 = (v12431 - v11712)
  t217 = (v12447 - v12257)
  t218 = (v12463 + v12455)
  t219 = (v12226 + v12473)
  t220 = (v12475 + v12257)
  t221 = (v12630 + v11524)
  t222 = (v12638 * v12646)
  t223 = (v12652 - v12648)
  t224 = (v12668 + v12660)
  t225 = (v12702 + v12503)
  t226 = (v12704 + 0x35898)
  t227 = (v12787 | v12695)
  t228 = (v12861 - v12855)
  t229 = (v13072 & 0xffffffffffffff00)
  t230 = (v13081 | v13074)
  t231 = (v13090 * v13083)
  t232 = (v13092 + v10855)
  t233 = (v13106 * v13070)
  t234 = (v13113 * v13134)
  t235 = (v13142 + v13136)
  t236 = (v13223 * v12695)
  t237 = (v13213 - v13231)
  t238 = (v13245 + v13243)
  t239 = (v13150 * v12695)
  t240 = (v13259 - v13255)
  t241 = (v13296 | v12695)
  t242 = (v13310 * v13303)
  t243 = (v13312 + v12869)
  t244 = (v13347 * v13303)
  t245 = (v10265 + v10757)
  t246 = (v13388 - v13172)
  t247 = (v13390 * v13303)
  t248 = (v13441 * v13443)
  t249 = (v13445 + v13115)
  t250 = (v13457 + v13255)
  t251 = (v13465 + v13277)
  t252 = (v13496 * v12794)
  t253 = (v13527 - v13529)
  t254 = (v13531 * v12794)
  t255 = (v13539 + v13529)
  t256 = (v13562 + v12648)
  t257 = (v13628 + v13231)
  t258 = (v13636 + v13292)
  t259 = (v13652 + v13644)
  t260 = (v13654 + v12712)
  t261 = extract<63:56>(v2059)
  t262 = extract<55:48>(v2059)
  t263 = extract<47:40>(v2059)
  t264 = extract<39:32>(v2059)
  t265 = extract<31:24>(v2059)
  t266 = extract<23:16>(v2059)
  t267 = extract<15:8>(v2059)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2048)
  t283 = extract<55:48>(v2048)
  t284 = extract<47:40>(v2048)
  t285 = extract<39:32>(v2048)
  t286 = extract<31:24>(v2048)
  t287 = extract<23:16>(v2048)
  t288 = extract<15:8>(v2048)
  t289 = extract<63:56>(v2049)
  t290 = extract<55:48>(v2049)
  t291 = extract<47:40>(v2049)
  t292 = extract<39:32>(v2049)
  t293 = extract<31:24>(v2049)
  t294 = extract<23:16>(v2049)
  t295 = extract<15:8>(v2049)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2054)
  t304 = extract<55:48>(v2054)
  t305 = extract<47:40>(v2054)
  t306 = extract<39:32>(v2054)
  t307 = extract<31:24>(v2054)
  t308 = extract<23:16>(v2054)
  t309 = extract<15:8>(v2054)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2247)
  t318 = extract<55:48>(v2247)
  t319 = extract<47:40>(v2247)
  t320 = extract<39:32>(v2247)
  t321 = extract<31:24>(v2247)
  t322 = extract<23:16>(v2247)
  t323 = extract<15:8>(v2247)
  t324 = extract<63:56>(v2058)
  t325 = extract<55:48>(v2058)
  t326 = extract<47:40>(v2058)
  t327 = extract<39:32>(v2058)
  t328 = extract<31:24>(v2058)
  t329 = extract<23:16>(v2058)
  t330 = extract<15:8>(v2058)
  t331 = extract<63:56>(v2053)
  t332 = extract<55:48>(v2053)
  t333 = extract<47:40>(v2053)
  t334 = extract<39:32>(v2053)
  t335 = extract<31:24>(v2053)
  t336 = extract<23:16>(v2053)
  t337 = extract<15:8>(v2053)
  t338 = extract<63:56>(v2057)
  t339 = extract<55:48>(v2057)
  t340 = extract<47:40>(v2057)
  t341 = extract<39:32>(v2057)
  t342 = extract<31:24>(v2057)
  t343 = extract<23:16>(v2057)
  t344 = extract<15:8>(v2057)
  t345 = extract<63:56>(v2890)
  t346 = extract<55:48>(v2890)
  t347 = extract<47:40>(v2890)
  t348 = extract<39:32>(v2890)
  t349 = extract<31:24>(v2890)
  t350 = extract<23:16>(v2890)
  t351 = extract<15:8>(v2890)
  t352 = extract<63:56>(v2962)
  t353 = extract<55:48>(v2962)
  t354 = extract<47:40>(v2962)
  t355 = extract<39:32>(v2962)
  t356 = extract<31:24>(v2962)
  t357 = extract<23:16>(v2962)
  t358 = extract<15:8>(v2962)
  t359 = extract<63:56>(v2988)
  t360 = extract<55:48>(v2988)
  t361 = extract<47:40>(v2988)
  t362 = extract<39:32>(v2988)
  t363 = extract<31:24>(v2988)
  t364 = extract<23:16>(v2988)
  t365 = extract<15:8>(v2988)
  t366 = extract<63:56>(v3001)
  t367 = extract<55:48>(v3001)
  t368 = extract<47:40>(v3001)
  t369 = extract<39:32>(v3001)
  t370 = extract<31:24>(v3001)
  t371 = extract<23:16>(v3001)
  t372 = extract<15:8>(v3001)
  t373 = extract<63:56>(v3016)
  t374 = extract<55:48>(v3016)
  t375 = extract<47:40>(v3016)
  t376 = extract<39:32>(v3016)
  t377 = extract<31:24>(v3016)
  t378 = extract<23:16>(v3016)
  t379 = extract<15:8>(v3016)
  t380 = extract<63:56>(v3029)
  t381 = extract<55:48>(v3029)
  t382 = extract<47:40>(v3029)
  t383 = extract<39:32>(v3029)
  t384 = extract<31:24>(v3029)
  t385 = extract<23:16>(v3029)
  t386 = extract<15:8>(v3029)
  t387 = extract<63:56>(v3042)
  t388 = extract<55:48>(v3042)
  t389 = extract<47:40>(v3042)
  t390 = extract<39:32>(v3042)
  t391 = extract<31:24>(v3042)
  t392 = extract<23:16>(v3042)
  t393 = extract<15:8>(v3042)
  t394 = extract<63:56>(v3057)
  t395 = extract<55:48>(v3057)
  t396 = extract<47:40>(v3057)
  t397 = extract<39:32>(v3057)
  t398 = extract<31:24>(v3057)
  t399 = extract<23:16>(v3057)
  t400 = extract<15:8>(v3057)
  t401 = extract<63:56>(v3014)
  t402 = extract<55:48>(v3014)
  t403 = extract<47:40>(v3014)
  t404 = extract<39:32>(v3014)
  t405 = extract<31:24>(v3014)
  t406 = extract<23:16>(v3014)
  t407 = extract<15:8>(v3014)
  t408 = extract<63:56>(v3480)
  t409 = extract<55:48>(v3480)
  t410 = extract<47:40>(v3480)
  t411 = extract<39:32>(v3480)
  t412 = extract<31:24>(v3480)
  t413 = extract<23:16>(v3480)
  t414 = extract<15:8>(v3480)
  t415 = extract<63:56>(v3674)
  t416 = extract<55:48>(v3674)
  t417 = extract<47:40>(v3674)
  t418 = extract<39:32>(v3674)
  t419 = extract<31:24>(v3674)
  t420 = extract<23:16>(v3674)
  t421 = extract<15:8>(v3674)
  t422 = extract<63:56>(v3968)
  t423 = extract<55:48>(v3968)
  t424 = extract<47:40>(v3968)
  t425 = extract<39:32>(v3968)
  t426 = extract<31:24>(v3968)
  t427 = extract<23:16>(v3968)
  t428 = extract<15:8>(v3968)
  t429 = (v4729 - 0xc)
  t430 = (extract<31:0>(v4718) + zext<?>(v4738))
  t431 = (v5936 - v5943)
  t432 = extract<63:56>(v7329)
  t433 = extract<55:48>(v7329)
  t434 = extract<47:40>(v7329)
  t435 = extract<39:32>(v7329)
  t436 = extract<31:24>(v7329)
  t437 = extract<23:16>(v7329)
  t438 = extract<15:8>(v7329)
  t439 = extract<63:56>(v7519)
  t440 = extract<55:48>(v7519)
  t441 = extract<47:40>(v7519)
  t442 = extract<39:32>(v7519)
  t443 = extract<31:24>(v7519)
  t444 = extract<23:16>(v7519)
  t445 = extract<15:8>(v7519)
  t446 = extract<63:56>(v7708)
  t447 = extract<55:48>(v7708)
  t448 = extract<47:40>(v7708)
  t449 = extract<39:32>(v7708)
  t450 = extract<31:24>(v7708)
  t451 = extract<23:16>(v7708)
  t452 = extract<15:8>(v7708)
  t453 = extract<31:0>(v7786)
  t454 = extract<63:56>(v7789)
  t455 = extract<55:48>(v7789)
  t456 = extract<47:40>(v7789)
  t457 = extract<39:32>(v7789)
  t458 = extract<31:24>(v7786)
  t459 = extract<23:16>(v7786)
  t460 = extract<15:8>(v7786)
  t461 = extract<63:56>(v7927)
  t462 = extract<55:48>(v7927)
  t463 = extract<47:40>(v7927)
  t464 = extract<39:32>(v7927)
  t465 = extract<31:24>(v7927)
  t466 = extract<23:16>(v7927)
  t467 = extract<15:8>(v7927)
  t468 = extract<63:56>(v8001)
  t469 = extract<55:48>(v8001)
  t470 = extract<47:40>(v8001)
  t471 = extract<39:32>(v8001)
  t472 = extract<31:24>(v8001)
  t473 = extract<23:16>(v8001)
  t474 = extract<15:8>(v8001)
  t475 = extract<63:56>(v8142)
  t476 = extract<55:48>(v8142)
  t477 = extract<47:40>(v8142)
  t478 = extract<39:32>(v8142)
  t479 = extract<31:24>(v8142)
  t480 = extract<23:16>(v8142)
  t481 = extract<15:8>(v8142)
  t482 = extract<63:56>(v8163)
  t483 = extract<55:48>(v8163)
  t484 = extract<47:40>(v8163)
  t485 = extract<39:32>(v8163)
  t486 = extract<31:24>(v8163)
  t487 = extract<23:16>(v8163)
  t488 = extract<15:8>(v8163)
  t489 = extract<63:56>(v8237)
  t490 = extract<55:48>(v8237)
  t491 = extract<47:40>(v8237)
  t492 = extract<39:32>(v8237)
  t493 = extract<31:24>(v8237)
  t494 = extract<23:16>(v8237)
  t495 = extract<15:8>(v8237)
  t496 = extract<63:56>(v8485)
  t497 = extract<55:48>(v8485)
  t498 = extract<47:40>(v8485)
  t499 = extract<39:32>(v8485)
  t500 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v8494, v8495, v8496, v8497, v8498, v8499, v8500, v8501)
  t501 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t502 = concat(v8240, v8241, v8242, v8243, v8244, v8245, v8246, v8247, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t503 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v8172, v8173, v8174, v8175, v8176, v8177, v8178, v8179)
  t504 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v8153, v8154, v8155, v8156, v8157, v8158, v8159, v8160)
  t505 = concat(v8012, v8013, v8014, v8015, v8016, v8017, v8018, v8019, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t506 = concat(v7338, v7339, v7340, v7341, v7342, v7343, v7344, v7345, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t507 = extract<63:56>(v8686)
  t508 = extract<55:48>(v8686)
  t509 = extract<47:40>(v8686)
  t510 = extract<39:32>(v8686)
  t511 = extract<31:24>(v8686)
  t512 = extract<23:16>(v8686)
  t513 = extract<15:8>(v8686)
  t514 = zext<?>(v8795)
  t515 = (v9970 - v9977)
  t516 = (extract<31:0>(v10002) & extract<31:0>(v9917))
  t517 = extract<63:56>(v10005)
  t518 = extract<55:48>(v10005)
  t519 = extract<47:40>(v10005)
  t520 = extract<39:32>(v10005)
  t521 = extract<31:24>(v10004)
  t522 = extract<23:16>(v10004)
  t523 = extract<15:8>(v10004)
  t524 = extract<63:56>(v10185)
  t525 = extract<55:48>(v10185)
  t526 = extract<47:40>(v10185)
  t527 = extract<39:32>(v10185)
  t528 = extract<31:24>(v10185)
  t529 = extract<23:16>(v10185)
  t530 = extract<15:8>(v10185)
  t531 = extract<63:56>(v10198)
  t532 = extract<55:48>(v10198)
  t533 = extract<47:40>(v10198)
  t534 = extract<39:32>(v10198)
  t535 = extract<31:24>(v10198)
  t536 = extract<23:16>(v10198)
  t537 = extract<15:8>(v10198)
  t538 = extract<63:56>(v10211)
  t539 = extract<55:48>(v10211)
  t540 = extract<47:40>(v10211)
  t541 = extract<39:32>(v10211)
  t542 = extract<31:24>(v10211)
  t543 = extract<23:16>(v10211)
  t544 = extract<15:8>(v10211)
  t545 = extract<63:56>(v10226)
  t546 = extract<55:48>(v10226)
  t547 = extract<47:40>(v10226)
  t548 = extract<39:32>(v10226)
  t549 = extract<31:24>(v10226)
  t550 = extract<23:16>(v10226)
  t551 = extract<15:8>(v10226)
  t552 = extract<63:56>(v10265)
  t553 = extract<55:48>(v10265)
  t554 = extract<47:40>(v10265)
  t555 = extract<39:32>(v10265)
  t556 = extract<31:24>(v10265)
  t557 = extract<23:16>(v10265)
  t558 = extract<15:8>(v10265)
  t559 = extract<63:56>((v10265 + v10757))
  t560 = extract<55:48>((v10265 + v10757))
  t561 = extract<47:40>((v10265 + v10757))
  t562 = extract<39:32>((v10265 + v10757))
  t563 = extract<31:24>((v10265 + v10757))
  t564 = extract<23:16>((v10265 + v10757))
  t565 = extract<15:8>((v10265 + v10757))
  t566 = extract<63:56>(v10810)
  t567 = extract<55:48>(v10810)
  t568 = extract<47:40>(v10810)
  t569 = extract<39:32>(v10810)
  t570 = extract<31:24>(v10810)
  t571 = extract<23:16>(v10810)
  t572 = extract<15:8>(v10810)
  t573 = extract<63:56>(v10840)
  t574 = extract<55:48>(v10840)
  t575 = extract<47:40>(v10840)
  t576 = extract<39:32>(v10840)
  t577 = extract<31:24>(v10840)
  t578 = extract<23:16>(v10840)
  t579 = extract<15:8>(v10840)
  t580 = extract<63:56>(v10855)
  t581 = extract<55:48>(v10855)
  t582 = extract<47:40>(v10855)
  t583 = extract<39:32>(v10855)
  t584 = extract<31:24>(v10855)
  t585 = extract<23:16>(v10855)
  t586 = extract<15:8>(v10855)
  t587 = (v10990 - v10997)
  t588 = (extract<31:0>(v11014) & extract<31:0>(v10924))
  t589 = extract<63:56>(v11524)
  t590 = extract<55:48>(v11524)
  t591 = extract<47:40>(v11524)
  t592 = extract<39:32>(v11524)
  t593 = extract<31:24>(v11524)
  t594 = extract<23:16>(v11524)
  t595 = extract<15:8>(v11524)
  t596 = extract<63:56>(v11546)
  t597 = extract<55:48>(v11546)
  t598 = extract<47:40>(v11546)
  t599 = extract<39:32>(v11546)
  t600 = extract<31:24>(v11546)
  t601 = extract<23:16>(v11546)
  t602 = extract<15:8>(v11546)
  t603 = (v10004 & 0x1)
  t604 = extract<63:56>(v11694)
  t605 = extract<55:48>(v11694)
  t606 = extract<47:40>(v11694)
  t607 = extract<39:32>(v11694)
  t608 = extract<31:24>(v11693)
  t609 = extract<23:16>(v11693)
  t610 = extract<15:8>(v11693)
  t611 = extract<63:56>(v11712)
  t612 = extract<55:48>(v11712)
  t613 = extract<47:40>(v11712)
  t614 = extract<39:32>(v11712)
  t615 = extract<31:24>(v11712)
  t616 = extract<23:16>(v11712)
  t617 = extract<15:8>(v11712)
  t618 = extract<63:56>(v12712)
  t619 = extract<55:48>(v12712)
  t620 = extract<47:40>(v12712)
  t621 = extract<39:32>(v12712)
  t622 = extract<31:24>(v12712)
  t623 = extract<23:16>(v12712)
  t624 = extract<15:8>(v12712)
  t625 = extract<63:56>(v12888)
  t626 = extract<55:48>(v12888)
  t627 = extract<47:40>(v12888)
  t628 = extract<39:32>(v12888)
  t629 = extract<31:24>(v12888)
  t630 = extract<23:16>(v12888)
  t631 = extract<15:8>(v12888)
  t632 = extract<63:56>(v13115)
  t633 = extract<55:48>(v13115)
  t634 = extract<47:40>(v13115)
  t635 = extract<39:32>(v13115)
  t636 = extract<31:24>(v13115)
  t637 = extract<23:16>(v13115)
  t638 = extract<15:8>(v13115)
  t639 = extract<63:56>(v13277)
  t640 = extract<55:48>(v13277)
  t641 = extract<47:40>(v13277)
  t642 = extract<39:32>(v13277)
  t643 = extract<31:24>(v13277)
  t644 = extract<23:16>(v13277)
  t645 = extract<15:8>(v13277)
  t646 = extract<63:56>(v13316)
  t647 = extract<55:48>(v13316)
  t648 = extract<47:40>(v13316)
  t649 = extract<39:32>(v13316)
  t650 = extract<31:24>(v13316)
  t651 = extract<23:16>(v13316)
  t652 = extract<15:8>(v13316)
  t653 = extract<63:56>(v13367)
  t654 = extract<55:48>(v13367)
  t655 = extract<47:40>(v13367)
  t656 = extract<39:32>(v13367)
  t657 = extract<31:24>(v13367)
  t658 = extract<23:16>(v13367)
  t659 = extract<15:8>(v13367)
  t660 = extract<63:56>(v13422)
  t661 = extract<55:48>(v13422)
  t662 = extract<47:40>(v13422)
  t663 = extract<39:32>(v13422)
  t664 = extract<31:24>(v13422)
  t665 = extract<23:16>(v13422)
  t666 = extract<15:8>(v13422)
  t667 = extract<63:56>(v13473)
  t668 = extract<55:48>(v13473)
  t669 = extract<47:40>(v13473)
  t670 = extract<39:32>(v13473)
  t671 = extract<31:24>(v13473)
  t672 = extract<23:16>(v13473)
  t673 = extract<15:8>(v13473)
  t674 = extract<63:56>(v13508)
  t675 = extract<55:48>(v13508)
  t676 = extract<47:40>(v13508)
  t677 = extract<39:32>(v13508)
  t678 = extract<31:24>(v13508)
  t679 = extract<23:16>(v13508)
  t680 = extract<15:8>(v13508)
  t681 = extract<63:56>(v13543)
  t682 = extract<55:48>(v13543)
  t683 = extract<47:40>(v13543)
  t684 = extract<39:32>(v13543)
  t685 = extract<31:24>(v13543)
  t686 = extract<23:16>(v13543)
  t687 = extract<15:8>(v13543)
  t688 = extract<63:56>(v13572)
  t689 = extract<55:48>(v13572)
  t690 = extract<47:40>(v13572)
  t691 = extract<39:32>(v13572)
  t692 = extract<31:24>(v13572)
  t693 = extract<23:16>(v13572)
  t694 = extract<15:8>(v13572)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181392256: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816e5621: mov rbp, rsp
    rbp = v2770;

    // 0x1816e562b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816e5636: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1816e563e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1816e565a: mov rax, rcx
    rax = v2820;

    // 0x1816e565d: mov r10, rcx
    r10 = v2820;

    // 0x1816e5696: mov r11, rax
    r11 = v2886;

    // 0x1816e5699: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1816e56bb: or rax, r15
    rax = v2920;

    // 0x1816e56be: imul r8, rax
    r8 = v2842;

    // 0x1816e56c2: mov r9, rax
    r9 = v2933;

    // 0x1816e56cb: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1816e56d4: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1816e56e0: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1816e56e9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1816e56f8: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1816e5700: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1816e570f: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816e571b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1816e5732: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1816e5741: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1816e576b: mov rsi, r10
    rsi = v2830;

    // 0x1816e576e: mov r8, r10
    r8 = v2830;

    // 0x1816e5781: imul r10, r9
    r10 = v3119;

    // 0x1816e57a6: mov r8, rsi
    r8 = v3105;

    // 0x1816e57bd: imul r10, r9
    r10 = v3192;

    // 0x1816e57d9: mov rax, r14
    rax = v3055;

    // 0x1816e57e9: mov r8, rsi
    r8 = v3105;

    // 0x1816e57fc: imul r10, r9
    r10 = v3267;

    // 0x1816e5821: mov r8, rbx
    r8 = v2805;

    // 0x1816e583b: mov rcx, r11
    rcx = v2888;

    // 0x1816e5853: mov rdi, rdx
    rdi = v3014;

    // 0x1816e5856: sub rdi, rsi
    rdi = t1;

    // 0x1816e5859: add r11, rdi
    r11 = t2;

    // 0x1816e585c: sub r11, r10
    r11 = v3383;

    // 0x1816e5869: add r14, r11
    r14 = t3;

    // 0x1816e586c: mov r9, r15
    r9 = v2867;

    // 0x1816e5873: add r14, r10
    r14 = v3360;

    // 0x1816e5889: lea r10, [r14 + rbp]
    r10 = v2782;

    // 0x1816e5898: mov r11, rdx
    r11 = v3014;

    // 0x1816e589b: mov r15, qword ptr [rbp - 0x18]
    r15 = v2890;

    // 0x1816e589f: sub r11, r15
    r11 = t4;

    // 0x1816e58a6: add r11, r15
    r11 = v3466;

    // 0x1816e58ce: mov r10, rdi
    r10 = v3375;

    // 0x1816e58d1: sub r10, r11
    r10 = v3530;

    // 0x1816e58e1: mov rcx, rax
    rcx = v3244;

    // 0x1816e58e4: mov r8, rax
    r8 = v3244;

    // 0x1816e58f1: sub r14, r11
    r14 = v3563;

    // 0x1816e58f4: add r11, rax
    r11 = v3553;

    // 0x1816e58fb: add r11, r10
    r11 = v3579;

    // 0x1816e58fe: sub r14, r10
    r14 = v3571;

    // 0x1816e590e: mov r14, rdx
    r14 = v3014;

    // 0x1816e5915: mov rax, qword ptr [rbp - 0xd0]
    rax = v3042;

    // 0x1816e591c: sub r14, rax
    r14 = t5;

    // 0x1816e5923: mov r15, rcx
    r15 = v3549;

    // 0x1816e5926: sub r15, rax
    r15 = t6;

    // 0x1816e5929: sub r15, r14
    r15 = v3646;

    // 0x1816e592c: add r14, rax
    r14 = v3630;

    // 0x1816e5933: add r15, r14
    r15 = v3662;

    // 0x1816e594b: add r10, rdi
    r10 = t7;

    // 0x1816e595e: mov rdi, r11
    rdi = v3723;

    // 0x1816e597a: sub r10, r14
    r10 = v3706;

    // 0x1816e5987: add r15, r10
    r15 = t8;

    // 0x1816e598a: sub r8, r14
    r8 = v3555;

    // 0x1816e598d: lea rdi, [r14 + rax]
    rdi = v3733;

    // 0x1816e5995: add rdi, r15
    rdi = v3783;

    // 0x1816e5998: sub r8, r15
    r8 = v3775;

    // 0x1816e59b5: lea r15, [r14 + rdx]
    r15 = t9;

    // 0x1816e59bd: mov rax, r9
    rax = v3409;

    // 0x1816e59c3: sub r14, r15
    r14 = v3832;

    // 0x1816e59c6: add r15, r10
    r15 = v3807;

    // 0x1816e59da: add r10, r14
    r10 = v3858;

    // 0x1816e59ef: mov rdx, r13
    rdx = v2807;

    // 0x1816e5a02: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2975;

    // 0x1816e5a23: mov r9, qword ptr [rbp - 8]
    r9 = v2888;

    // 0x1816e5a2b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3016;

    // 0x1816e5a32: sub rdi, rbx
    rdi = t10;

    // 0x1816e5a3c: mov r12, rdi
    r12 = v3968;

    // 0x1816e5a3f: mov r8, rdi
    r8 = v3968;

    // 0x1816e5a46: sub r12, r10
    r12 = t11;

    // 0x1816e5a49: sub r12, r14
    r12 = v4002;

    // 0x1816e5a66: add r15, r12
    r15 = t12;

    // 0x1816e5a79: mov r13, rcx
    r13 = v3549;

    // 0x1816e5a89: mov rdi, rax
    rdi = v3830;

    // 0x1816e5a90: sub r13, r14
    r13 = v4083;

    // 0x1816e5a93: sub r13, r15
    r13 = v4097;

    // 0x1816e5aa3: add r10, r14
    r10 = v4054;

    // 0x1816e5aa6: add r10, r15
    r10 = v4123;

    // 0x1816e5aad: add r10, r12
    r10 = v4131;

    // 0x1816e5acd: mov r13, r9
    r13 = v3960;

    // 0x1816e5ad4: add r14, r15
    r14 = v4153;

    // 0x1816e5aff: sub rcx, r15
    rcx = v4234;

    // 0x1816e5b0f: add r15, r14
    r15 = v4184;

    // 0x1816e5b23: mov r9, rsi
    r9 = v3440;

    // 0x1816e5b26: add r11, r12
    r11 = v4278;

    // 0x1816e5b44: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3105;

    // 0x1816e5b48: mov r11, rsi
    r11 = v4314;

    // 0x1816e5b62: add r10, r14
    r10 = v4340;

    // 0x1816e5b87: mov r11, rsi
    r11 = v4314;

    // 0x1816e5ba1: add r10, r14
    r10 = v4404;

    // 0x1816e5bc3: mov r11, rsi
    r11 = v4314;

    // 0x1816e5bdd: add r10, r14
    r10 = v4468;

    // 0x1816e5c02: mov r11, rsi
    r11 = v4314;

    // 0x1816e5c1c: add r10, r14
    r10 = v4532;

    // 0x1816e5c41: mov r14, rsi
    r14 = v4314;

    // 0x1816e5c54: mov r14, r11
    r14 = v4584;

    // 0x1816e5c68: add r15, r8
    r15 = t13;

    // 0x1816e5c6b: sub r15, r10
    r15 = t14;

    // 0x1816e5c6e: sub r15, r14
    r15 = v4615;

    // 0x1816e5c7b: add r12, r15
    r12 = t15;

    // 0x1816e5c7e: sub r11, r14
    r11 = v4584;

    // 0x1816e5c84: add r10, r14
    r10 = v4649;

    // 0x1816e5c8b: mov r8, rdi
    r8 = v4091;

    // 0x1816e5c92: sub r11, r12
    r11 = v4641;

    // 0x1816e5c95: add r10, r12
    r10 = v4657;

    // 0x1816e5c9c: add r10, r11
    r10 = v4690;

    // 0x1816e5cad: mov rax, qword ptr [rbp - 0x50]
    rax = v2988;

    // 0x1816e5cb1: mov r10, rax
    r10 = v4714;

    // 0x1816e5cb4: shr r10, 0x21
    r10 = t16;

    // 0x1816e5cb8: lea r11, [rax + 0xc]
    r11 = t17;

    // 0x1816e5cc6: and r11, rax
    r11 = t18;

    // 0x1816e5ccd: adc r10d, 0
    r10 = t19;

    // 0x1816e5cd1: shl r10, 0x21
    r10 = t20;

    // 0x1816e5cd5: or r10, r11
    r10 = t21;

    // 0x1816e5d06: mov rax, rcx
    rax = v4712;

    // 0x1816e5d1e: sub rcx, r10
    rcx = t22;

    // 0x1816e5d21: mov r12, qword ptr [rbp - 0x20]
    r12 = v2944;

    // 0x1816e5d25: imul rcx, r12
    rcx = v4826;

    // 0x1816e5d2d: mov r14, rax
    r14 = v4811;

    // 0x1816e5d54: mov r10, rcx
    r10 = v4884;

    // 0x1816e5d5a: sub r10, r11
    r10 = v4894;

    // 0x1816e5d64: add r10, r14
    r10 = v4910;

    // 0x1816e5d67: mov r14, rsi
    r14 = v4314;

    // 0x1816e5d6d: sub rcx, r11
    rcx = v4935;

    // 0x1816e5d73: add rdi, r11
    rdi = v4951;

    // 0x1816e5d7a: sub rcx, r10
    rcx = v4943;

    // 0x1816e5d7d: add rdi, r10
    rdi = v4959;

    // 0x1816e5d84: add rdi, rcx
    rdi = v4979;

    // 0x1816e5da6: mov rcx, r14
    rcx = v4933;

    // 0x1816e5da9: mov r11, r14
    r11 = v4933;

    // 0x1816e5dc9: add rcx, qword ptr [rbp - 0x10]
    rcx = t23;

    // 0x1816e5dcd: imul r10, r12
    r10 = v5037;

    // 0x1816e5dd1: sub rcx, rdi
    rcx = t24;

    // 0x1816e5dd4: sub rcx, r10
    rcx = t25;

    // 0x1816e5de1: add r8, rcx
    r8 = t26;

    // 0x1816e5e01: add rdi, r8
    rdi = v5100;

    // 0x1816e5e04: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3014;

    // 0x1816e5e08: sub rcx, rsi
    rcx = v5166;

    // 0x1816e5e0f: add rcx, rsi
    rcx = v5125;

    // 0x1816e5e2d: mov r14, rdx
    r14 = v3895;

    // 0x1816e5e30: mov rdx, r11
    rdx = v5025;

    // 0x1816e5e43: imul rcx, r12
    rcx = v5224;

    // 0x1816e5e57: mov r9, rax
    r9 = v4811;

    // 0x1816e5e5a: xor r9, rdx
    r9 = v5252;

    // 0x1816e5e61: mov rcx, r9
    rcx = v5263;

    // 0x1816e5e68: mov r8, r9
    r8 = v5263;

    // 0x1816e5e7c: mov r11, rax
    r11 = v4811;

    // 0x1816e5e7f: xor r11, r10
    r11 = v5292;

    // 0x1816e5e86: mov rcx, r11
    rcx = v5303;

    // 0x1816e5e8d: mov rsi, r11
    rsi = v5303;

    // 0x1816e5ebf: mov r9, rax
    r9 = v4811;

    // 0x1816e5ec2: xor r9, r8
    r9 = v5371;

    // 0x1816e5ec9: mov rcx, r9
    rcx = v5382;

    // 0x1816e5ed0: mov r10, r9
    r10 = v5382;

    // 0x1816e5efb: mov r10, rax
    r10 = v4811;

    // 0x1816e5f05: xor r10, r9
    r10 = v5438;

    // 0x1816e5f0c: mov rcx, r10
    rcx = v5460;

    // 0x1816e5f13: mov r11, r10
    r11 = v5460;

    // 0x1816e5f34: mov rbx, r14
    rbx = v5210;

    // 0x1816e5f56: mov r11, rax
    r11 = v4811;

    // 0x1816e5f59: xor r11, r8
    r11 = v5551;

    // 0x1816e5f60: mov rcx, r11
    rcx = v5562;

    // 0x1816e5f67: mov r14, r11
    r14 = v5562;

    // 0x1816e5fa7: mov r14, qword ptr [rbp - 0x48]
    r14 = v3029;

    // 0x1816e5fab: mov r10, r14
    r10 = v5636;

    // 0x1816e5fae: xor r10, rdi
    r10 = t27;

    // 0x1816e5fb1: imul r10, rdi
    r10 = t28;

    // 0x1816e5fb5: mov rcx, r10
    rcx = v5647;

    // 0x1816e5fb8: shr rcx, 0x3c
    rcx = t29;

    // 0x1816e5fbc: mov rsi, r10
    rsi = v5647;

    // 0x1816e5fbf: shr rsi, 0x20
    rsi = t30;

    // 0x1816e5fc3: shr rsi, cl
    rsi = t31;

    // 0x1816e5fcd: xor rsi, r10
    rsi = t32;

    // 0x1816e5fd0: imul rsi, rdi
    rsi = t33;

    // 0x1816e5fde: mov r9, r14
    r9 = v5636;

    // 0x1816e5fe1: xor r9, rdi
    r9 = t34;

    // 0x1816e5fe4: imul r9, rdi
    r9 = t35;

    // 0x1816e5fe8: mov rcx, r9
    rcx = v5709;

    // 0x1816e5feb: shr rcx, 0x3c
    rcx = t36;

    // 0x1816e5fef: mov rdx, r9
    rdx = v5709;

    // 0x1816e5ff2: shr rdx, 0x20
    rdx = t37;

    // 0x1816e5ff6: shr rdx, cl
    rdx = t38;

    // 0x1816e5ff9: xor rdx, r9
    rdx = t39;

    // 0x1816e5ffc: imul rdx, rdi
    rdx = t40;

    // 0x1816e6000: xor rsi, rdx
    rsi = t41;

    // 0x1816e600d: mov r9, r14
    r9 = v5636;

    // 0x1816e6010: mov rax, r14
    rax = v5636;

    // 0x1816e6013: xor r9, rdi
    r9 = t42;

    // 0x1816e6016: imul r9, rdi
    r9 = t43;

    // 0x1816e601a: mov rcx, r9
    rcx = v5769;

    // 0x1816e601d: shr rcx, 0x3c
    rcx = t44;

    // 0x1816e6021: mov r10, r9
    r10 = v5769;

    // 0x1816e6024: shr r10, 0x20
    r10 = t45;

    // 0x1816e6028: shr r10, cl
    r10 = t46;

    // 0x1816e6035: xor rcx, rsi
    rcx = t47;

    // 0x1816e6038: xor r10, r9
    r10 = t48;

    // 0x1816e603b: imul r10, rdi
    r10 = t49;

    // 0x1816e603f: xor r10, rdx
    r10 = t50;

    // 0x1816e604c: xor rsi, r10
    rsi = t51;

    // 0x1816e6052: mov r8, rbx
    r8 = v5516;

    // 0x1816e6062: sub r14, r15
    r14 = v5845;

    // 0x1816e6070: or rsi, rcx
    rsi = t52;

    // 0x1816e6073: sete sil
    rsi = t53;

    // 0x1816e6081: mov r9, rax
    r9 = v5760;

    // 0x1816e6084: mov r11, rax
    r11 = v5760;

    // 0x1816e6087: xor r9, rdi
    r9 = t54;

    // 0x1816e608a: imul r9, rdi
    r9 = t55;

    // 0x1816e608e: mov rcx, r9
    rcx = v5889;

    // 0x1816e6091: shr rcx, 0x3c
    rcx = t56;

    // 0x1816e6095: mov r10, r9
    r10 = v5889;

    // 0x1816e6098: shr r10, 0x20
    r10 = t57;

    // 0x1816e609c: shr r10, cl
    r10 = t58;

    // 0x1816e609f: xor r10, r9
    r10 = t59;

    // 0x1816e60a2: imul r10, rdi
    r10 = t60;

    // 0x1816e60a9: xor r10, rdx
    r10 = t61;

    // 0x1816e60bb: sete al
    rax = t62;

    // 0x1816e60be: mov r10, rax
    r10 = v5960;

    // 0x1816e60cf: mov r9, r11
    r9 = v5880;

    // 0x1816e60d2: xor r9, rdi
    r9 = t63;

    // 0x1816e60d5: imul r9, rdi
    r9 = t64;

    // 0x1816e60d9: mov rcx, r9
    rcx = v5977;

    // 0x1816e60dc: shr rcx, 0x3c
    rcx = t65;

    // 0x1816e60e0: mov rax, r9
    rax = v5977;

    // 0x1816e60e3: shr rax, 0x20
    rax = t66;

    // 0x1816e60e7: shr rax, cl
    rax = t67;

    // 0x1816e60f1: xor rax, r9
    rax = t68;

    // 0x1816e60f4: imul rax, rdi
    rax = t69;

    // 0x1816e60f8: xor rax, rdx
    rax = t70;

    // 0x1816e60fb: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2792;

    // 0x1816e6102: lea rdx, [r15 + rcx]
    rdx = v6042;

    // 0x1816e610a: add r15, r14
    r15 = v5863;

    // 0x1816e610d: sub rax, r15
    rax = v6035;

    // 0x1816e611a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3070;

    // 0x1816e6121: mov rdi, r9
    rdi = v6075;

    // 0x1816e6124: xor rdi, rdx
    rdi = v6073;

    // 0x1816e612b: mov rcx, rdi
    rcx = v6086;

    // 0x1816e6132: mov rsi, rdi
    rsi = v6086;

    // 0x1816e6146: add rcx, rax
    rcx = t71;

    // 0x1816e6149: mov r11, rcx
    r11 = v6117;

    // 0x1816e615d: mov rdi, r9
    rdi = v6075;

    // 0x1816e6160: mov rbx, r9
    rbx = v6075;

    // 0x1816e6163: xor rdi, rdx
    rdi = v6138;

    // 0x1816e616a: mov rcx, rdi
    rcx = v6151;

    // 0x1816e6171: mov rax, rdi
    rax = v6151;

    // 0x1816e6178: shr rax, cl
    rax = v6166;

    // 0x1816e619c: mov rdi, r9
    rdi = v6075;

    // 0x1816e619f: xor rdi, rsi
    rdi = v6207;

    // 0x1816e61a6: mov rcx, rdi
    rcx = v6218;

    // 0x1816e61ad: mov r9, rdi
    r9 = v6218;

    // 0x1816e61d9: mov rdi, r8
    rdi = v5836;

    // 0x1816e61e5: mov r9, qword ptr [rbp - 0x58]
    r9 = v4091;

    // 0x1816e61ec: add r15, r11
    r15 = v6274;

    // 0x1816e61f9: sub r11, r15
    r11 = v6321;

    // 0x1816e621e: mov r9, rbx
    r9 = v6142;

    // 0x1816e6221: xor r9, rsi
    r9 = v6364;

    // 0x1816e6228: mov rcx, r9
    rcx = v6375;

    // 0x1816e622f: mov r10, r9
    r10 = v6375;

    // 0x1816e6256: mov r8, rsi
    r8 = v6439;

    // 0x1816e6263: mov r9, rbx
    r9 = v6142;

    // 0x1816e6266: xor r9, rsi
    r9 = v6443;

    // 0x1816e626d: mov rcx, r9
    rcx = v6454;

    // 0x1816e6274: mov r10, r9
    r10 = v6454;

    // 0x1816e6284: mov r13, r8
    r13 = v6485;

    // 0x1816e6295: sub r10, r15
    r10 = v6516;

    // 0x1816e6298: sub r10, r11
    r10 = v6523;

    // 0x1816e62b2: mov rsi, rbx
    rsi = v6142;

    // 0x1816e62b5: mov r9, rbx
    r9 = v6142;

    // 0x1816e62b8: xor r9, rdx
    r9 = v6549;

    // 0x1816e62bf: mov rcx, r9
    rcx = v6562;

    // 0x1816e62c6: mov rax, r9
    rax = v6562;

    // 0x1816e62df: add rcx, r15
    rcx = v6313;

    // 0x1816e62ec: sub r13, rcx
    r13 = v6616;

    // 0x1816e6300: mov r9, rbx
    r9 = v6142;

    // 0x1816e6303: xor r9, rdx
    r9 = v6637;

    // 0x1816e630a: mov rcx, r9
    rcx = v6648;

    // 0x1816e6311: mov r10, r9
    r10 = v6648;

    // 0x1816e633c: mov r10, rbx
    r10 = v6142;

    // 0x1816e633f: xor r10, r9
    r10 = v6704;

    // 0x1816e6346: mov rcx, r10
    rcx = v6715;

    // 0x1816e634d: mov rbx, r10
    rbx = v6715;

    // 0x1816e6370: mov r9, qword ptr [rbp - 0x60]
    r9 = v4282;

    // 0x1816e6395: mov r9, rsi
    r9 = v6551;

    // 0x1816e6398: xor r9, rdx
    r9 = v6815;

    // 0x1816e639f: mov rcx, r9
    rcx = v6826;

    // 0x1816e63a6: mov r10, r9
    r10 = v6826;

    // 0x1816e63d7: xor rsi, r9
    rsi = v6892;

    // 0x1816e63de: mov rcx, rsi
    rcx = v6901;

    // 0x1816e63e5: mov rdx, rsi
    rdx = v6901;

    // 0x1816e63fe: mov rax, rdx
    rax = v6950;

    // 0x1816e6401: sub rax, r15
    rax = v6957;

    // 0x1816e6404: sub rax, r11
    rax = v6959;

    // 0x1816e6407: sub rax, r8
    rax = v6967;

    // 0x1816e640a: sub rax, r13
    rax = v6975;

    // 0x1816e641a: add r14, qword ptr [rbp - 0x38]
    r14 = v6044;

    // 0x1816e641e: add r14, qword ptr [rbp - 0xf0]
    r14 = v7001;

    // 0x1816e6425: add r14, qword ptr [rbp - 0xe8]
    r14 = v7009;

    // 0x1816e642c: add r14, r13
    r14 = v7017;

    // 0x1816e6433: mov rbx, rdi
    rbx = v6932;

    // 0x1816e6443: add r14, rcx
    r14 = v7041;

    // 0x1816e6454: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5836;

    // 0x1816e645e: mov r8, qword ptr [rbp - 0x70]
    r8 = v4422;

    // 0x1816e6462: sub rax, r8
    rax = v7072;

    // 0x1816e6476: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2890;

    // 0x1816e647a: sub rsi, r8
    rsi = v7103;

    // 0x1816e6481: sub rsi, rcx
    rsi = v7105;

    // 0x1816e6484: mov r11, qword ptr [rbp - 0x20]
    r11 = v6485;

    // 0x1816e6488: or r11, qword ptr [rbp - 0xf8]
    r11 = v6331;

    // 0x1816e648f: mov r9, qword ptr [rbp - 8]
    r9 = v6782;

    // 0x1816e6493: mov rcx, r9
    rcx = v7132;

    // 0x1816e6496: mov r8, qword ptr [rbp - 0x10]
    r8 = v6006;

    // 0x1816e649a: or rcx, r8
    rcx = v7136;

    // 0x1816e649d: or rcx, r11
    rcx = v7125;

    // 0x1816e64a0: mov r10, r11
    r10 = v7125;

    // 0x1816e64a3: or rcx, rbx
    rcx = v7037;

    // 0x1816e64a6: mov r13, rbx
    r13 = v7037;

    // 0x1816e64b5: add rsi, rax
    rsi = v7113;

    // 0x1816e64b8: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x1816e64d3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2962;

    // 0x1816e64d7: sub rsi, rcx
    rsi = t72;

    // 0x1816e64e4: add rax, rsi
    rax = t73;

    // 0x1816e64f3: or rbx, qword ptr [rbp - 0x88]
    rbx = v2920;

    // 0x1816e650b: mov r11, rbx
    r11 = v7263;

    // 0x1816e650e: or r11, r9
    r11 = v7291;

    // 0x1816e6511: or r11, r8
    r11 = v7293;

    // 0x1816e6514: mov rcx, r8
    rcx = v7136;

    // 0x1816e6517: mov r14, r10
    r14 = v7152;

    // 0x1816e651a: or r11, r10
    r11 = v7300;

    // 0x1816e651d: or r11, r13
    r11 = v7311;

    // 0x1816e6520: imul rax, r11
    rax = v7242;

    // 0x1816e6524: add rax, rsi
    rax = t74;

    // 0x1816e652b: mov r9, qword ptr [rbp - 0x68]
    r9 = v5001;

    // 0x1816e652f: mov rax, r9
    rax = v7348;

    // 0x1816e654f: and rdi, r10
    rdi = v7372;

    // 0x1816e656f: or r8, r10
    r8 = v7406;

    // 0x1816e6572: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2988;

    // 0x1816e6576: mov r15, rsi
    r15 = v7451;

    // 0x1816e6579: sub r15, r8
    r15 = v7453;

    // 0x1816e657c: or rbx, rcx
    rbx = v7263;

    // 0x1816e657f: mov rax, r15
    rax = v7455;

    // 0x1816e6582: imul rax, rbx
    rax = v7470;

    // 0x1816e6586: mov rcx, r9
    rcx = v7348;

    // 0x1816e6589: sub rcx, r8
    rcx = v7476;

    // 0x1816e658c: lea rdi, [rax + r8]
    rdi = v7472;

    // 0x1816e6590: sub rcx, rax
    rcx = t75;

    // 0x1816e6593: sub r15, rax
    r15 = t76;

    // 0x1816e659e: add rdi, rcx
    rdi = v7486;

    // 0x1816e65a8: sub r15, rcx
    r15 = v7496;

    // 0x1816e65ab: mov r13, qword ptr [rbp - 0x40]
    r13 = v3014;

    // 0x1816e65af: mov rax, qword ptr [rbp - 0x78]
    rax = v4194;

    // 0x1816e65b3: sub rax, r13
    rax = t77;

    // 0x1816e65c0: add rcx, rax
    rcx = t78;

    // 0x1816e65d1: imul rdi, r13
    rdi = t79;

    // 0x1816e65d5: sub rdi, rcx
    rdi = v7574;

    // 0x1816e65d8: mov r10, qword ptr [rbp - 8]
    r10 = v6782;

    // 0x1816e65e0: add rdi, rcx
    rdi = v7568;

    // 0x1816e65e3: mov rax, qword ptr [rbp - 0x48]
    rax = v3029;

    // 0x1816e65e7: mov r8, qword ptr [rbp - 0x98]
    r8 = v4869;

    // 0x1816e65ee: sub rax, r8
    rax = t80;

    // 0x1816e65f1: imul rax, r11
    rax = v7604;

    // 0x1816e65f5: mov r11, rax
    r11 = v7612;

    // 0x1816e6602: sub rcx, r9
    rcx = v7618;

    // 0x1816e660c: sub rdx, r9
    rdx = v7628;

    // 0x1816e661b: sub rdx, rcx
    rdx = v7636;

    // 0x1816e662b: mov r9, rax
    r9 = v7671;

    // 0x1816e662e: mov rax, rsi
    rax = v7451;

    // 0x1816e6631: sub rax, qword ptr [rbp - 0xb0]
    rax = v7681;

    // 0x1816e6640: mov rax, r8
    rax = v7602;

    // 0x1816e6643: add r11, r8
    r11 = t81;

    // 0x1816e664a: sub rax, qword ptr [rbp - 0xc8]
    rax = v7706;

    // 0x1816e665c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6006;

    // 0x1816e6660: mov r10, rcx
    r10 = v7750;

    // 0x1816e6663: or r10, r12
    r10 = v5838;

    // 0x1816e6666: mov rax, qword ptr [rbp - 0x18]
    rax = v7272;

    // 0x1816e666a: sub rax, qword ptr [rbp - 0xc0]
    rax = v7761;

    // 0x1816e6679: mov rdx, r13
    rdx = v7546;

    // 0x1816e667c: mov esi, edx
    rsi = t82;

    // 0x1816e6682: mov rax, qword ptr [rbp - 0x28]
    rax = v5125;

    // 0x1816e6686: sub rax, rsi
    rax = t83;

    // 0x1816e66b7: add r13, r12
    r13 = v7839;

    // 0x1816e66be: sub r12, r13
    r12 = v7835;

    // 0x1816e66cb: add r14, r12
    r14 = v7861;

    // 0x1816e66ce: mov r8, qword ptr [rbp - 0x20]
    r8 = v7309;

    // 0x1816e66d6: sub r12, r14
    r12 = v7853;

    // 0x1816e66e3: add r11, r12
    r11 = v7885;

    // 0x1816e66e6: mov rax, qword ptr [rbp - 8]
    rax = v6782;

    // 0x1816e66ee: sub r12, r11
    r12 = v7877;

    // 0x1816e66fb: add rcx, r12
    rcx = v7909;

    // 0x1816e6705: add rdx, rdi
    rdx = v7786;

    // 0x1816e670f: mov r12, qword ptr [rbp - 0x58]
    r12 = v7037;

    // 0x1816e6727: or r12, rax
    r12 = v7895;

    // 0x1816e672e: add r15, qword ptr [rbp - 0x88]
    r15 = v7519;

    // 0x1816e6735: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2673;

    // 0x1816e674a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5836;

    // 0x1816e6754: mov rax, qword ptr [rbp - 0x118]
    rax = v3001;

    // 0x1816e675b: sub rax, r15
    rax = t84;

    // 0x1816e6768: add rcx, rax
    rcx = t85;

    // 0x1816e676b: imul rbx, rcx
    rbx = v8045;

    // 0x1816e677f: sub rax, rbx
    rax = t86;

    // 0x1816e678c: add rdx, rax
    rdx = t87;

    // 0x1816e678f: sub rcx, rbx
    rcx = t88;

    // 0x1816e6792: add rbx, r15
    rbx = t89;

    // 0x1816e6799: sub rcx, rdx
    rcx = v8092;

    // 0x1816e679c: add rbx, rdx
    rbx = v8100;

    // 0x1816e67a9: add rax, rbx
    rax = t90;

    // 0x1816e67b0: add rax, rcx
    rax = v8130;

    // 0x1816e67b3: mov rdx, r9
    rdx = v8009;

    // 0x1816e67bd: add rdi, qword ptr [rbp - 0x68]
    rdi = v7927;

    // 0x1816e67c8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3016;

    // 0x1816e67cf: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4811;

    // 0x1816e67d6: sub rcx, rbx
    rcx = v8182;

    // 0x1816e67d9: mov rax, qword ptr [rbp - 0x50]
    rax = v7691;

    // 0x1816e67dd: sub rcx, rax
    rcx = v8186;

    // 0x1816e67e0: add rax, rbx
    rax = v8184;

    // 0x1816e67e3: mov r15, qword ptr [rbp - 0x70]
    r15 = v7154;

    // 0x1816e67eb: add rcx, rax
    rcx = v8204;

    // 0x1816e67f5: mov rax, qword ptr [rbp - 0x48]
    rax = v7708;

    // 0x1816e6800: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3042;

    // 0x1816e6807: mov rax, qword ptr [rbp - 0xc8]
    rax = v4358;

    // 0x1816e680e: sub rcx, rax
    rcx = v8250;

    // 0x1816e6811: mov r9, qword ptr [rbp - 0x98]
    r9 = v7735;

    // 0x1816e6818: add rax, r9
    rax = v8262;

    // 0x1816e681b: sub rcx, r9
    rcx = v8254;

    // 0x1816e6822: add rcx, rax
    rcx = v8264;

    // 0x1816e682c: mov rdi, rdx
    rdi = v8150;

    // 0x1816e682f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3549;

    // 0x1816e6836: mov rax, qword ptr [rbp - 0x100]
    rax = v4550;

    // 0x1816e683d: sub rcx, rax
    rcx = v8305;

    // 0x1816e6844: mov rdx, rbx
    rdx = v8184;

    // 0x1816e6847: sub rdx, rax
    rdx = v8321;

    // 0x1816e684a: sub rdx, r10
    rdx = v8323;

    // 0x1816e6851: add rax, r10
    rax = v8317;

    // 0x1816e6854: sub rcx, r10
    rcx = v8309;

    // 0x1816e6857: add rax, rdx
    rax = v8339;

    // 0x1816e685a: sub rcx, rdx
    rcx = v8351;

    // 0x1816e6861: add rcx, rax
    rcx = v8359;

    // 0x1816e686b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3057;

    // 0x1816e6872: mov rax, qword ptr [rbp - 0xc0]
    rax = v4486;

    // 0x1816e6879: sub rcx, rax
    rcx = v8398;

    // 0x1816e687c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7771;

    // 0x1816e6880: add rax, rdx
    rax = v8410;

    // 0x1816e6883: sub rcx, rdx
    rcx = v8402;

    // 0x1816e688a: add rcx, rax
    rcx = v8412;

    // 0x1816e6894: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3070;

    // 0x1816e689b: mov rax, qword ptr [rbp - 0x78]
    rax = v7789;

    // 0x1816e689f: sub rcx, rax
    rcx = t91;

    // 0x1816e68a2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7812;

    // 0x1816e68a6: add rax, rdx
    rax = v8453;

    // 0x1816e68a9: sub rcx, rdx
    rcx = v8455;

    // 0x1816e68b0: add rcx, rax
    rcx = v8465;

    // 0x1816e68ba: mov rax, qword ptr [rbp - 0x10]
    rax = v7960;

    // 0x1816e68be: add rax, qword ptr [rbp - 0x80]
    rax = v7648;

    // 0x1816e68da: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2792;

    // 0x1816e6903: add rdx, rcx
    rdx = v8560;

    // 0x1816e6917: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2975;

    // 0x1816e692c: add rsi, rcx
    rsi = v8589;

    // 0x1816e692f: add rsi, r13
    rsi = v8618;

    // 0x1816e6932: add rsi, r14
    rsi = v8626;

    // 0x1816e6935: add rsi, r11
    rsi = v8634;

    // 0x1816e6938: add rsi, qword ptr [rbp - 0x40]
    rsi = v8642;

    // 0x1816e694d: mov r12, rdi
    r12 = v8303;

    // 0x1816e6957: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8568;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8599;

    // 0x180390c4e: mov rsp, r12
    rsp = v8676;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t92;
    zmm0 = t93;
    zmm0 = t94;
    zmm0 = t95;
    zmm0 = t96;
    zmm0 = t97;
    zmm0 = t98;

    // 0x180390c85: mov r12, rsp
    r12 = v9495;

    // 0x180a363e6: mov rbp, rsp
    rbp = v9587;

    // 0x180a363f8: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v9548;

    // 0x180a36423: mov rdi, qword ptr [r12 + 0x170]
    rdi = t99;

    // 0x180a3643c: lea rcx, [rdx + r15]
    rcx = v9667;

    // 0x180a36452: movzx r13d, dil
    r13 = t100;

    // 0x180a36460: mov r10, r13
    r10 = v9706;

    // 0x180a36463: xor r10, r9
    r10 = t101;

    // 0x180a36466: imul r10, r9
    r10 = t102;

    // 0x180a3646a: mov rcx, r10
    rcx = v9719;

    // 0x180a3646d: shr rcx, 0x3c
    rcx = t103;

    // 0x180a36471: mov r8, r10
    r8 = v9719;

    // 0x180a36474: shr r8, 0x20
    r8 = t104;

    // 0x180a36482: shr r8, cl
    r8 = t105;

    // 0x180a36488: xor r8, r10
    r8 = t106;

    // 0x180a3648b: imul r8, r9
    r8 = t107;

    // 0x180a36499: mov r10, r13
    r10 = v9706;

    // 0x180a3649c: xor r10, r9
    r10 = t108;

    // 0x180a3649f: imul r10, r9
    r10 = t109;

    // 0x180a364a3: mov rcx, r10
    rcx = v9780;

    // 0x180a364a6: shr rcx, 0x3c
    rcx = t110;

    // 0x180a364aa: mov r14, r10
    r14 = v9780;

    // 0x180a364ad: shr r14, 0x20
    r14 = t111;

    // 0x180a364b1: shr r14, cl
    r14 = t112;

    // 0x180a364b4: xor r14, r10
    r14 = t113;

    // 0x180a364b7: imul r14, r9
    r14 = t114;

    // 0x180a364bb: xor r8, r14
    r8 = t115;

    // 0x180a364c8: xor r9, r8
    r9 = t116;

    // 0x180a364d5: mov r10, r13
    r10 = v9706;

    // 0x180a364d8: xor r10, r8
    r10 = t117;

    // 0x180a364db: imul r10, r8
    r10 = t118;

    // 0x180a364df: mov rcx, r10
    rcx = v9847;

    // 0x180a364e2: shr rcx, 0x3c
    rcx = t119;

    // 0x180a364e6: mov r11, r10
    r11 = v9847;

    // 0x180a364e9: shr r11, 0x20
    r11 = t120;

    // 0x180a364ed: shr r11, cl
    r11 = t121;

    // 0x180a364f0: xor r11, r10
    r11 = t122;

    // 0x180a364f3: imul r11, r8
    r11 = t123;

    // 0x180a364f7: xor r11, r14
    r11 = t124;

    // 0x180a36504: xor rcx, r11
    rcx = t125;

    // 0x180a3650a: or rcx, r9
    rcx = t126;

    // 0x180a3650d: sete r8b
    r8 = t127;

    // 0x180a3651b: mov r10, r13
    r10 = v9706;

    // 0x180a3651e: xor r10, r9
    r10 = t128;

    // 0x180a36521: imul r10, r9
    r10 = t129;

    // 0x180a36525: mov rcx, r10
    rcx = v9930;

    // 0x180a36528: shr rcx, 0x3c
    rcx = t130;

    // 0x180a3652c: mov r11, r10
    r11 = v9930;

    // 0x180a3652f: shr r11, 0x20
    r11 = t131;

    // 0x180a36533: shr r11, cl
    r11 = t132;

    // 0x180a36536: xor r11, r10
    r11 = t133;

    // 0x180a36539: imul r11, r9
    r11 = t134;

    // 0x180a3653d: xor r11, r14
    r11 = t135;

    // 0x180a3655e: sete sil
    rsi = t136;

    // 0x180a36562: and esi, r8d
    rsi = t137;

    // 0x180a36569: imul rdi, rsi
    rdi = t138;

    // 0x180a36570: mov rcx, r15
    rcx = v9609;

    // 0x180a36586: add r8, rdi
    r8 = t139;

    // 0x180a36589: mov r10, qword ptr [rbp - 0x20]
    r10 = v9639;

    // 0x180a3658d: imul r8, r10
    r8 = v10063;

    // 0x180a365a3: mov rsi, rdx
    rsi = v10094;

    // 0x180a365b1: mov rdx, rcx
    rdx = v10109;

    // 0x180a365b7: sub rdx, r8
    rdx = t140;

    // 0x180a365c4: add rdi, rdx
    rdi = t141;

    // 0x180a365c7: add r8, rax
    r8 = t142;

    // 0x180a365ca: imul rdi, rsi
    rdi = v10131;

    // 0x180a365ce: add r8, rdi
    r8 = t143;

    // 0x180a365d1: mov rax, qword ptr [r12]
    rax = v9527;

    // 0x180a365e5: mov rax, qword ptr [r12 + 0x38]
    rax = v7329;

    // 0x180a365ee: mov rax, qword ptr [r12 + 0x78]
    rax = v8001;

    // 0x180a365fa: mov rax, qword ptr [r12 + 0xa0]
    rax = v8163;

    // 0x180a3660e: mov rax, qword ptr [r12 + 0xc8]
    rax = v8237;

    // 0x180a36638: mov rax, qword ptr [r12 + 0x80]
    rax = v8142;

    // 0x180a3665a: mov r9, qword ptr [rax + r8]
    r9 = v2792;

    // 0x180a36672: mov rdi, rcx
    rdi = v10315;

    // 0x180a36685: imul r8, r10
    r8 = v10335;

    // 0x180a366af: imul rdi, r10
    rdi = v10382;

    // 0x180a366b3: mov r15, r10
    r15 = v10071;

    // 0x180a366c8: mov rdx, r9
    rdx = v10293;

    // 0x180a366dc: mov rax, qword ptr [rbp - 0x70]
    rax = v9652;

    // 0x180a366e0: mov rdx, rax
    rdx = v10462;

    // 0x180a366e3: xor rdx, rdi
    rdx = t144;

    // 0x180a366e6: imul rdx, rdi
    rdx = t145;

    // 0x180a366ea: mov rcx, rdx
    rcx = v10473;

    // 0x180a366ed: shr rcx, 0x3c
    rcx = t146;

    // 0x180a366f1: mov r8, rdx
    r8 = v10473;

    // 0x180a366f4: shr r8, 0x20
    r8 = t147;

    // 0x180a366f8: shr r8, cl
    r8 = t148;

    // 0x180a366fb: xor r8, rdx
    r8 = t149;

    // 0x180a36708: mov r10, rax
    r10 = v10462;

    // 0x180a3670b: xor r10, r9
    r10 = t150;

    // 0x180a3670e: imul r10, r9
    r10 = t151;

    // 0x180a36712: mov rcx, r10
    rcx = v10520;

    // 0x180a36715: shr rcx, 0x3c
    rcx = t152;

    // 0x180a36719: mov rdx, r10
    rdx = v10520;

    // 0x180a3671c: shr rdx, 0x20
    rdx = t153;

    // 0x180a36720: shr rdx, cl
    rdx = t154;

    // 0x180a36723: imul r8, rdi
    r8 = t155;

    // 0x180a36727: xor rdx, r10
    rdx = t156;

    // 0x180a3672a: imul rdx, r9
    rdx = t157;

    // 0x180a3672e: xor r8, rdx
    r8 = t158;

    // 0x180a3673b: mov r10, rax
    r10 = v10462;

    // 0x180a3673e: xor r10, r9
    r10 = t159;

    // 0x180a36741: imul r10, r9
    r10 = t160;

    // 0x180a36745: mov rcx, r10
    rcx = v10582;

    // 0x180a36748: shr rcx, 0x3c
    rcx = t161;

    // 0x180a3674c: mov r11, r10
    r11 = v10582;

    // 0x180a3674f: shr r11, 0x20
    r11 = t162;

    // 0x180a36753: shr r11, cl
    r11 = t163;

    // 0x180a36760: add rdi, r8
    rdi = t164;

    // 0x180a36763: xor r11, r10
    r11 = t165;

    // 0x180a36766: imul r11, r9
    r11 = t166;

    // 0x180a3676a: xor r11, rdx
    r11 = t167;

    // 0x180a36777: xor r9, r11
    r9 = t168;

    // 0x180a36784: mov r10, rax
    r10 = v10462;

    // 0x180a36787: xor r10, r8
    r10 = t169;

    // 0x180a3678a: imul r10, r8
    r10 = t170;

    // 0x180a3678e: mov rcx, r10
    rcx = v10659;

    // 0x180a36791: shr rcx, 0x3c
    rcx = t171;

    // 0x180a36795: mov r11, r10
    r11 = v10659;

    // 0x180a36798: shr r11, 0x20
    r11 = t172;

    // 0x180a3679c: shr r11, cl
    r11 = t173;

    // 0x180a3679f: xor r11, r10
    r11 = t174;

    // 0x180a367a2: imul r11, r8
    r11 = t175;

    // 0x180a367a6: xor r11, rdx
    r11 = t176;

    // 0x180a367b3: xor rcx, r11
    rcx = t177;

    // 0x180a367ec: mov r10, r11
    r10 = v10717;

    // 0x180a367ef: mov r15, r11
    r15 = v10717;

    // 0x180a367f9: mov r8, qword ptr [rbp - 0x28]
    r8 = v10211;

    // 0x180a367fd: imul r10, r8
    r10 = v10808;

    // 0x180a36815: imul r11, r8
    r11 = t178;

    // 0x180a36823: imul r10, r8
    r10 = t179;

    // 0x180a3682e: add r11, r10
    r11 = t180;

    // 0x180a36848: or rcx, r9
    rcx = t181;

    // 0x180a3684b: sete r8b
    r8 = t182;

    // 0x180a36859: xor rax, r9
    rax = t183;

    // 0x180a3685c: imul rax, r9
    rax = t184;

    // 0x180a36860: mov rcx, rax
    rcx = v10935;

    // 0x180a36863: shr rcx, 0x3c
    rcx = t185;

    // 0x180a36867: mov r11, rax
    r11 = v10935;

    // 0x180a3686a: shr r11, 0x20
    r11 = t186;

    // 0x180a3686e: shr r11, cl
    r11 = t187;

    // 0x180a3687b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v10442;

    // 0x180a36883: xor r11, rax
    r11 = t188;

    // 0x180a36886: imul r11, r9
    r11 = t189;

    // 0x180a3688a: xor r11, rdx
    r11 = t190;

    // 0x180a3689c: sete al
    rax = t191;

    // 0x180a368a9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10293;

    // 0x180a368ad: mov r10, rsi
    r10 = v11018;

    // 0x180a368b7: mov rcx, r10
    rcx = v11029;

    // 0x180a368be: mov rdx, r10
    rdx = v11029;

    // 0x180a368c8: and eax, r8d
    rax = t192;

    // 0x180a368cb: imul rax, rdi
    rax = t193;

    // 0x180a368e0: mov r8, rsi
    r8 = v11018;

    // 0x180a368e3: mov rbx, rsi
    rbx = v11018;

    // 0x180a368ed: mov rcx, r8
    rcx = v11094;

    // 0x180a368f4: mov r10, r8
    r10 = v11094;

    // 0x180a3690f: sub r9, rax
    r9 = t194;

    // 0x180a36912: add r9, 0x1a0d7
    r9 = t195;

    // 0x180a36919: imul r9, r15
    r9 = v11144;

    // 0x180a3693d: mov r10, rsi
    r10 = v11018;

    // 0x180a36947: mov rcx, r10
    rcx = v11193;

    // 0x180a3694e: mov r11, r10
    r11 = v11193;

    // 0x180a3695f: mov r15, qword ptr [rbp - 0x20]
    r15 = v9639;

    // 0x180a36987: mov r11, rsi
    r11 = v11018;

    // 0x180a36991: mov rcx, r11
    rcx = v11279;

    // 0x180a3699c: mov r12, r11
    r12 = v11279;

    // 0x180a369c8: mov r11, rcx
    r11 = v11351;

    // 0x180a369d5: mov r10, rsi
    r10 = v11018;

    // 0x180a369df: mov rcx, r10
    rcx = v11371;

    // 0x180a369e6: mov rsi, r10
    rsi = v11371;

    // 0x180a36a0b: add r9, rax
    r9 = t196;

    // 0x180a36a0e: mov rax, rsi
    rax = v11429;

    // 0x180a36a11: sub rax, r9
    rax = t197;

    // 0x180a36a1e: add rsi, rax
    rsi = t198;

    // 0x180a36a2b: xor r13, rax
    r13 = t199;

    // 0x180a36a2e: imul r13, rax
    r13 = t200;

    // 0x180a36a32: mov rcx, r13
    rcx = v11484;

    // 0x180a36a35: shr rcx, 0x3c
    rcx = t201;

    // 0x180a36a39: mov rdx, r13
    rdx = v11484;

    // 0x180a36a3c: shr rdx, 0x20
    rdx = t202;

    // 0x180a36a40: shr rdx, cl
    rdx = t203;

    // 0x180a36a43: xor rdx, r13
    rdx = t204;

    // 0x180a36a46: imul rdx, rax
    rdx = t205;

    // 0x180a36a4a: xor rdx, r14
    rdx = t206;

    // 0x180a36a58: add rsi, r9
    rsi = v11447;

    // 0x180a36a5b: sub rdx, rsi
    rdx = t207;

    // 0x180a36a5e: mov r14, rsi
    r14 = v11546;

    // 0x180a36a72: mov rdi, rbx
    rdi = v11085;

    // 0x180a36a7c: mov rcx, rdi
    rcx = v11586;

    // 0x180a36a83: mov rax, rdi
    rax = v11586;

    // 0x180a36a97: add rcx, rdx
    rcx = t208;

    // 0x180a36a9a: mov r8, rcx
    r8 = v11617;

    // 0x180a36aae: mov rsi, rbx
    rsi = v11085;

    // 0x180a36ab8: mov rcx, rsi
    rcx = v11649;

    // 0x180a36abf: mov rdi, rsi
    rdi = v11649;

    // 0x180a36ad0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10005;

    // 0x180a36ad4: mov r9, r15
    r9 = v11233;

    // 0x180a36ad7: and ecx, r9d
    rcx = t209;

    // 0x180a36ade: imul r8, rcx
    r8 = t210;

    // 0x180a36ae2: mov r15, r8
    r15 = v11712;

    // 0x180a36b0b: mov rdi, rbx
    rdi = v11085;

    // 0x180a36b15: mov rcx, rdi
    rcx = v11766;

    // 0x180a36b1c: mov r8, rdi
    r8 = v11766;

    // 0x180a36b50: mov r8, rbx
    r8 = v11085;

    // 0x180a36b5a: mov rcx, r8
    rcx = v11850;

    // 0x180a36b61: mov r11, r8
    r11 = v11850;

    // 0x180a36b8c: mov r8, rcx
    r8 = v11911;

    // 0x180a36b99: mov rdi, rbx
    rdi = v11085;

    // 0x180a36ba3: mov rcx, rdi
    rcx = v11931;

    // 0x180a36baa: mov r10, rdi
    r10 = v11931;

    // 0x180a36bc8: lea r12, [r14 + r15]
    r12 = t211;

    // 0x180a36bcc: mov rax, r10
    rax = v11989;

    // 0x180a36bcf: sub rax, r12
    rax = t212;

    // 0x180a36bdc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10239;

    // 0x180a36be0: mov rbx, rdi
    rbx = v12010;

    // 0x180a36be3: xor rbx, rsi
    rbx = v12008;

    // 0x180a36bea: mov rcx, rbx
    rcx = v12021;

    // 0x180a36bf1: mov rdx, rbx
    rdx = v12021;

    // 0x180a36c05: add r9, rax
    r9 = t213;

    // 0x180a36c0f: mov rsi, rdi
    rsi = v12010;

    // 0x180a36c12: mov rax, rdi
    rax = v12010;

    // 0x180a36c1f: xor rsi, rbx
    rsi = v12075;

    // 0x180a36c26: mov rcx, rsi
    rcx = v12084;

    // 0x180a36c2d: mov rdi, rsi
    rdi = v12084;

    // 0x180a36c4e: mov rdx, rax
    rdx = v12073;

    // 0x180a36c51: mov r13, rax
    r13 = v12073;

    // 0x180a36c5e: xor rdx, rbx
    rdx = v12144;

    // 0x180a36c65: mov rcx, rdx
    rcx = v12153;

    // 0x180a36c6c: mov r14, rdx
    r14 = v12153;

    // 0x180a36c91: mov rax, qword ptr [rbp - 0x68]
    rax = v9611;

    // 0x180a36c97: mov r15, qword ptr [rbp - 0x38]
    r15 = v10094;

    // 0x180a36c9e: add r12, r9
    r12 = v11996;

    // 0x180a36cab: sub rdx, r12
    rdx = t214;

    // 0x180a36cb5: imul rdx, rax
    rdx = v12236;

    // 0x180a36cbf: mov rax, r13
    rax = v12142;

    // 0x180a36cc2: mov r8, r13
    r8 = v12142;

    // 0x180a36ccf: xor rax, r14
    rax = v12274;

    // 0x180a36cd6: mov rcx, rax
    rcx = v12283;

    // 0x180a36cdd: mov rsi, rax
    rsi = v12283;

    // 0x180a36cf1: mov r13, qword ptr [rbp - 0xb0]
    r13 = v10404;

    // 0x180a36d31: xor r8, rsi
    r8 = v12375;

    // 0x180a36d38: mov rcx, r8
    rcx = v12384;

    // 0x180a36d3f: mov rbx, r8
    rbx = v12384;

    // 0x180a36d53: sub rbx, qword ptr [rbp - 0x88]
    rbx = t215;

    // 0x180a36d5a: sub rbx, qword ptr [rbp - 0x90]
    rbx = t216;

    // 0x180a36d61: sub rbx, r9
    rbx = v12439;

    // 0x180a36d64: sub rbx, rdx
    rbx = t217;

    // 0x180a36d71: add rax, rbx
    rax = t218;

    // 0x180a36d74: mov r9, qword ptr [rbp - 0x60]
    r9 = v10159;

    // 0x180a36d78: add r12, r9
    r12 = t219;

    // 0x180a36d7b: add r12, rdx
    r12 = t220;

    // 0x180a36d82: add r12, rax
    r12 = v12483;

    // 0x180a36d85: mov r11, r12
    r11 = v12495;

    // 0x180a36d88: mov r15, qword ptr [rbp - 0x10]
    r15 = v10293;

    // 0x180a36d8c: mov rax, r15
    rax = v12505;

    // 0x180a36d8f: mov r12, qword ptr [rbp - 0xc0]
    r12 = v10172;

    // 0x180a36d96: or rax, r12
    rax = v12507;

    // 0x180a36d99: lea rcx, [r15 + r12]
    rcx = v12505;

    // 0x180a36d9d: mov r13, r15
    r13 = v12505;

    // 0x180a36da0: mov rdx, rcx
    rdx = v12518;

    // 0x180a36db0: mov rsi, r12
    rsi = v12509;

    // 0x180a36dbd: mov rdi, r12
    rdi = v12509;

    // 0x180a36ddc: or r13, rcx
    r13 = v12591;

    // 0x180a36dec: add r8, qword ptr [rbp - 0xa0]
    r8 = t221;

    // 0x180a36df3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11694;

    // 0x180a36df7: imul r8, rcx
    r8 = t222;

    // 0x180a36dfe: sub r10, r8
    r10 = t223;

    // 0x180a36e0b: add rax, r10
    rax = t224;

    // 0x180a36e0e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11960;

    // 0x180a36e1d: or rdx, rcx
    rdx = v12646;

    // 0x180a36e2a: add rax, r11
    rax = t225;

    // 0x180a36e2d: add rax, 0x35898
    rax = t226;

    // 0x180a36e37: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9504;

    // 0x180a36e3e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9609;

    // 0x180a36e42: mov r10, rsi
    r10 = v12744;

    // 0x180a36e48: mov rax, r12
    rax = v12509;

    // 0x180a36e4b: sub rax, r13
    rax = v12755;

    // 0x180a36e4e: mov r15, qword ptr [rbp - 0xb8]
    r15 = v10717;

    // 0x180a36e55: mov r9, r15
    r9 = v12765;

    // 0x180a36e58: mov r12, qword ptr [rbp - 0x20]
    r12 = v12244;

    // 0x180a36e5f: or r9, r14
    r9 = v12771;

    // 0x180a36e62: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v11400;

    // 0x180a36e69: or r9, rbx
    r9 = v12778;

    // 0x180a36e6c: or r9, rdx
    r9 = t227;

    // 0x180a36e73: add rax, r13
    rax = v12621;

    // 0x180a36e84: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9611;

    // 0x180a36e8b: mov r11, qword ptr [rbp - 0xf8]
    r11 = v10252;

    // 0x180a36e92: sub rax, r11
    rax = v12828;

    // 0x180a36ea2: imul rcx, r15
    rcx = v12847;

    // 0x180a36ea6: mov rax, qword ptr [rbp - 0x48]
    rax = v10185;

    // 0x180a36eaa: sub rax, r11
    rax = v12859;

    // 0x180a36ead: add r11, rcx
    r11 = v12855;

    // 0x180a36eb4: sub rax, rcx
    rax = t228;

    // 0x180a36ebb: or r14, r12
    r14 = v12769;

    // 0x180a36ebe: add rsi, qword ptr [rbp - 0xd0]
    rsi = v10757;

    // 0x180a36ec5: mov rcx, rdi
    rcx = v12826;

    // 0x180a36edb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10293;

    // 0x180a36edf: mov r11, rdi
    r11 = v12948;

    // 0x180a36ee9: mov rcx, r11
    rcx = v12959;

    // 0x180a36ef0: mov r12, r11
    r12 = v12959;

    // 0x180a36f12: mov rcx, rdi
    rcx = v13008;

    // 0x180a36f19: mov r12, rdi
    r12 = v13008;

    // 0x180a36f20: shr r12, cl
    r12 = v13023;

    // 0x180a36f35: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10211;

    // 0x180a36f39: mov rax, rdi
    rax = v13070;

    // 0x180a36f3c: and rax, 0xffffffffffffff00
    rax = t229;

    // 0x180a36f46: or rcx, rax
    rcx = t230;

    // 0x180a36f53: imul r11, rcx
    r11 = t231;

    // 0x180a36f57: add r11, qword ptr [rbp - 0xd8]
    r11 = t232;

    // 0x180a36f6b: mov rax, rdi
    rax = v13070;

    // 0x180a36f6e: imul rcx, rdi
    rcx = t233;

    // 0x180a36f84: imul rax, rcx
    rax = t234;

    // 0x180a36f88: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10840;

    // 0x180a36f8f: sub rdi, r11
    rdi = v13140;

    // 0x180a36f92: add rdi, rax
    rdi = t235;

    // 0x180a36f95: sub r10, r13
    r10 = v12939;

    // 0x180a36f98: mov rax, r15
    rax = v12765;

    // 0x180a36f9f: imul rsi, r15
    rsi = v12914;

    // 0x180a36fad: imul rcx, r15
    rcx = v13176;

    // 0x180a36fbb: imul rax, r15
    rax = v13182;

    // 0x180a36fd4: sub rax, r15
    rax = v13184;

    // 0x180a36fe4: imul r15, rdx
    r15 = t236;

    // 0x180a36fe8: sub rax, r15
    rax = t237;

    // 0x180a36feb: mov r12, rax
    r12 = v13235;

    // 0x180a36ff8: add rax, r12
    rax = t238;

    // 0x180a36ffb: imul rdi, rdx
    rdi = t239;

    // 0x180a36fff: mov r12, qword ptr [rbp - 0x30]
    r12 = v10855;

    // 0x180a37003: sub r12, rdi
    r12 = t240;

    // 0x180a37006: sub r12, r11
    r12 = v13261;

    // 0x180a37009: imul r12, r14
    r12 = v13269;

    // 0x180a37011: imul rax, r14
    rax = v13247;

    // 0x180a37015: or r14, rbx
    r14 = v12907;

    // 0x180a37018: or r14, rdx
    r14 = t241;

    // 0x180a3701b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12888;

    // 0x180a3701f: imul rdx, r14
    rdx = t242;

    // 0x180a37023: add rdx, qword ptr [rbp - 0x40]
    rdx = t243;

    // 0x180a37027: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9504;

    // 0x180a3702f: mov r12, qword ptr [rbp - 0x100]
    r12 = v10198;

    // 0x180a37036: sub r12, r13
    r12 = v13337;

    // 0x180a37039: sub r12, r10
    r12 = v13339;

    // 0x180a3703c: imul r12, r14
    r12 = t244;

    // 0x180a37040: add r12, r10
    r12 = v13355;

    // 0x180a37043: add r12, r13
    r12 = v13359;

    // 0x180a3704a: mov r12, rbx
    r12 = v13324;

    // 0x180a3704d: mov rdx, qword ptr [rbp - 0x78]
    rdx = t245;

    // 0x180a37051: sub rdx, rsi
    rdx = t246;

    // 0x180a37054: imul rdx, r14
    rdx = t247;

    // 0x180a37058: mov r10, rdx
    r10 = v13398;

    // 0x180a3706f: add rdx, r10
    rdx = v13402;

    // 0x180a37079: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10810;

    // 0x180a3708a: imul rdx, rsi
    rdx = t248;

    // 0x180a3708e: add rdx, qword ptr [rbp - 0x10]
    rdx = t249;

    // 0x180a37092: add r11, rdx
    r11 = v13449;

    // 0x180a37095: add r11, rdi
    r11 = t250;

    // 0x180a37098: add r11, qword ptr [rbp - 0x30]
    r11 = t251;

    // 0x180a370a6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v10226;

    // 0x180a370ad: sub rsi, rdx
    rsi = v13494;

    // 0x180a370b0: imul rsi, r9
    rsi = t252;

    // 0x180a370b4: add rsi, rdx
    rsi = v13504;

    // 0x180a370be: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9652;

    // 0x180a370c2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10442;

    // 0x180a370c6: sub rdx, rsi
    rdx = t253;

    // 0x180a370c9: imul rdx, r9
    rdx = t254;

    // 0x180a370cd: add rdx, rsi
    rdx = t255;

    // 0x180a370e1: add rdx, r8
    rdx = t256;

    // 0x180a370e4: add rdx, qword ptr [rbp - 0x38]
    rdx = v13564;

    // 0x180a37112: add rcx, qword ptr [rbp - 0x28]
    rcx = v13620;

    // 0x180a37116: add rcx, r15
    rcx = t257;

    // 0x180a37119: add rcx, rax
    rcx = t258;

    // 0x180a37126: add rax, rcx
    rax = t259;

    // 0x180a37129: add rax, qword ptr [rbp - 0x18]
    rax = t260;

    // 0x180a37134: pop rbp
    rbp = v8686;

    // 0x1803a5491: mov rsp, r12
    rsp = v13386;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12805;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13316;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13367;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13422;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13473;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13508;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13543;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803a54a1: ret
    rsp = 0x7fff001ff090;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t268;
    *(uint8_t*)0x7fff001fee7e = t269;
    *(uint8_t*)0x7fff001fee7d = t270;
    *(uint8_t*)0x7fff001fee7c = t271;
    *(uint8_t*)0x7fff001fee7b = t272;
    *(uint8_t*)0x7fff001fee7a = t273;
    *(uint8_t*)0x7fff001fee79 = t274;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t282;
    *(uint8_t*)0x7fff001feebe = t283;
    *(uint8_t*)0x7fff001feebd = t284;
    *(uint8_t*)0x7fff001feebc = t285;
    *(uint8_t*)0x7fff001feebb = t286;
    *(uint8_t*)0x7fff001feeba = t287;
    *(uint8_t*)0x7fff001feeb9 = t288;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t289;
    *(uint8_t*)0x7fff001feec6 = t290;
    *(uint8_t*)0x7fff001feec5 = t291;
    *(uint8_t*)0x7fff001feec4 = t292;
    *(uint8_t*)0x7fff001feec3 = t293;
    *(uint8_t*)0x7fff001feec2 = t294;
    *(uint8_t*)0x7fff001feec1 = t295;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t296;
    *(uint8_t*)0x7fff001feee6 = t297;
    *(uint8_t*)0x7fff001feee5 = t298;
    *(uint8_t*)0x7fff001feee4 = t299;
    *(uint8_t*)0x7fff001feee3 = t300;
    *(uint8_t*)0x7fff001feee2 = t301;
    *(uint8_t*)0x7fff001feee1 = t302;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t303;
    *(uint8_t*)0x7fff001feefe = t304;
    *(uint8_t*)0x7fff001feefd = t305;
    *(uint8_t*)0x7fff001feefc = t306;
    *(uint8_t*)0x7fff001feefb = t307;
    *(uint8_t*)0x7fff001feefa = t308;
    *(uint8_t*)0x7fff001feef9 = t309;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t310;
    *(uint8_t*)0x7fff001fef0e = t311;
    *(uint8_t*)0x7fff001fef0d = t312;
    *(uint8_t*)0x7fff001fef0c = t313;
    *(uint8_t*)0x7fff001fef0b = t314;
    *(uint8_t*)0x7fff001fef0a = t315;
    *(uint8_t*)0x7fff001fef09 = t316;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t317;
    *(uint8_t*)0x7fff001fef36 = t318;
    *(uint8_t*)0x7fff001fef35 = t319;
    *(uint8_t*)0x7fff001fef34 = t320;
    *(uint8_t*)0x7fff001fef33 = t321;
    *(uint8_t*)0x7fff001fef32 = t322;
    *(uint8_t*)0x7fff001fef31 = t323;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t324;
    *(uint8_t*)0x7fff001fef66 = t325;
    *(uint8_t*)0x7fff001fef65 = t326;
    *(uint8_t*)0x7fff001fef64 = t327;
    *(uint8_t*)0x7fff001fef63 = t328;
    *(uint8_t*)0x7fff001fef62 = t329;
    *(uint8_t*)0x7fff001fef61 = t330;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t331;
    *(uint8_t*)0x7fff001fef7e = t332;
    *(uint8_t*)0x7fff001fef7d = t333;
    *(uint8_t*)0x7fff001fef7c = t334;
    *(uint8_t*)0x7fff001fef7b = t335;
    *(uint8_t*)0x7fff001fef7a = t336;
    *(uint8_t*)0x7fff001fef79 = t337;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t338;
    *(uint8_t*)0x7fff001fefbe = t339;
    *(uint8_t*)0x7fff001fefbd = t340;
    *(uint8_t*)0x7fff001fefbc = t341;
    *(uint8_t*)0x7fff001fefbb = t342;
    *(uint8_t*)0x7fff001fefba = t343;
    *(uint8_t*)0x7fff001fefb9 = t344;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ee0c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181392267: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181392278: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816e5620: push rbp
    *(uint8_t*)0x7fff001fee37 = t338;
    *(uint8_t*)0x7fff001fee36 = t339;
    *(uint8_t*)0x7fff001fee35 = t340;
    *(uint8_t*)0x7fff001fee34 = t341;
    *(uint8_t*)0x7fff001fee33 = t342;
    *(uint8_t*)0x7fff001fee32 = t343;
    *(uint8_t*)0x7fff001fee31 = t344;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816e562f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1816e567d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbdd983f5c9091da8;

    // 0x1816e5690: cmp r13, r9
    *(bytes<0>*)<sym> = 0xdc41a13025de428a;

    // 0x1816e569e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t345;
    *(uint8_t*)0x7fff001fee1e = t346;
    *(uint8_t*)0x7fff001fee1d = t347;
    *(uint8_t*)0x7fff001fee1c = t348;
    *(uint8_t*)0x7fff001fee1b = t349;
    *(uint8_t*)0x7fff001fee1a = t350;
    *(uint8_t*)0x7fff001fee19 = t351;
    *(uint64_t*)0x7fff001fee18 = v2890;

    // 0x1816e56ae: cmp r13, r9
    *(bytes<0>*)<sym> = 0xdc41a13025de4289;

    // 0x1816e56b4: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2920;

    // 0x1816e56d0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t352;
    *(uint8_t*)0x7fff001fedb6 = t353;
    *(uint8_t*)0x7fff001fedb5 = t354;
    *(uint8_t*)0x7fff001fedb4 = t355;
    *(uint8_t*)0x7fff001fedb3 = t356;
    *(uint8_t*)0x7fff001fedb2 = t357;
    *(uint8_t*)0x7fff001fedb1 = t358;
    *(uint64_t*)0x7fff001fedb0 = v2962;

    // 0x1816e56d9: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v2975;

    // 0x1816e56e5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t359;
    *(uint8_t*)0x7fff001fede6 = t360;
    *(uint8_t*)0x7fff001fede5 = t361;
    *(uint8_t*)0x7fff001fede4 = t362;
    *(uint8_t*)0x7fff001fede3 = t363;
    *(uint8_t*)0x7fff001fede2 = t364;
    *(uint8_t*)0x7fff001fede1 = t365;
    *(uint64_t*)0x7fff001fede0 = v2988;

    // 0x1816e56f1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t366;
    *(uint8_t*)0x7fff001fed1e = t367;
    *(uint8_t*)0x7fff001fed1d = t368;
    *(uint8_t*)0x7fff001fed1c = t369;
    *(uint8_t*)0x7fff001fed1b = t370;
    *(uint8_t*)0x7fff001fed1a = t371;
    *(uint8_t*)0x7fff001fed19 = t372;
    *(uint64_t*)0x7fff001fed18 = v3001;

    // 0x1816e5708: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t373;
    *(uint8_t*)0x7fff001fed5e = t374;
    *(uint8_t*)0x7fff001fed5d = t375;
    *(uint8_t*)0x7fff001fed5c = t376;
    *(uint8_t*)0x7fff001fed5b = t377;
    *(uint8_t*)0x7fff001fed5a = t378;
    *(uint8_t*)0x7fff001fed59 = t379;
    *(uint64_t*)0x7fff001fed58 = v3016;

    // 0x1816e5717: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t380;
    *(uint8_t*)0x7fff001fedee = t381;
    *(uint8_t*)0x7fff001feded = t382;
    *(uint8_t*)0x7fff001fedec = t383;
    *(uint8_t*)0x7fff001fedeb = t384;
    *(uint8_t*)0x7fff001fedea = t385;
    *(uint8_t*)0x7fff001fede9 = t386;
    *(uint64_t*)0x7fff001fede8 = v3029;

    // 0x1816e5723: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t387;
    *(uint8_t*)0x7fff001fed66 = t388;
    *(uint8_t*)0x7fff001fed65 = t389;
    *(uint8_t*)0x7fff001fed64 = t390;
    *(uint8_t*)0x7fff001fed63 = t391;
    *(uint8_t*)0x7fff001fed62 = t392;
    *(uint8_t*)0x7fff001fed61 = t393;
    *(uint64_t*)0x7fff001fed60 = v3042;

    // 0x1816e573a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t394;
    *(uint8_t*)0x7fff001fed26 = t395;
    *(uint8_t*)0x7fff001fed25 = t396;
    *(uint8_t*)0x7fff001fed24 = t397;
    *(uint8_t*)0x7fff001fed23 = t398;
    *(uint8_t*)0x7fff001fed22 = t399;
    *(uint8_t*)0x7fff001fed21 = t400;
    *(uint64_t*)0x7fff001fed20 = v3057;

    // 0x1816e5749: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3070;

    // 0x1816e575a: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fee07 = t401;
    *(uint8_t*)0x7fff001fee06 = t402;
    *(uint8_t*)0x7fff001fee05 = t403;
    *(uint8_t*)0x7fff001fee04 = t404;
    *(uint8_t*)0x7fff001fee03 = t405;
    *(uint8_t*)0x7fff001fee02 = t406;
    *(uint8_t*)0x7fff001fee01 = t407;
    *(uint64_t*)0x7fff001fee00 = v3014;

    // 0x1816e5795: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fee07 = t373;
    *(uint8_t*)0x7fff001fee06 = t374;
    *(uint8_t*)0x7fff001fee05 = t375;
    *(uint8_t*)0x7fff001fee04 = t376;
    *(uint8_t*)0x7fff001fee03 = t377;
    *(uint8_t*)0x7fff001fee02 = t378;
    *(uint8_t*)0x7fff001fee01 = t379;
    *(uint64_t*)0x7fff001fee00 = v3016;

    // 0x1816e57a9: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3105;

    // 0x1816e57c1: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2944;

    // 0x1816e57d5: mov qword ptr [r8 + rdi], r14
    *(uint64_t*)0x7fff001fee00 = v3055;

    // 0x1816e5810: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fee07 = t394;
    *(uint8_t*)0x7fff001fee06 = t395;
    *(uint8_t*)0x7fff001fee05 = t396;
    *(uint8_t*)0x7fff001fee04 = t397;
    *(uint8_t*)0x7fff001fee03 = t398;
    *(uint8_t*)0x7fff001fee02 = t399;
    *(uint8_t*)0x7fff001fee01 = t400;
    *(uint64_t*)0x7fff001fee00 = v3057;

    // 0x1816e583e: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2888;

    // 0x1816e5882: cmp r13, r10
    *(bytes<0>*)<sym> = 0x97097b411898d67e;

    // 0x1816e58a9: mov qword ptr [r14 + r10], r11
    *(uint8_t*)0x7fff001fee07 = t408;
    *(uint8_t*)0x7fff001fee06 = t409;
    *(uint8_t*)0x7fff001fee05 = t410;
    *(uint8_t*)0x7fff001fee04 = t411;
    *(uint8_t*)0x7fff001fee03 = t412;
    *(uint8_t*)0x7fff001fee02 = t413;
    *(uint8_t*)0x7fff001fee01 = t414;
    *(uint64_t*)0x7fff001fee00 = v3480;

    // 0x1816e5911: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t401;
    *(uint8_t*)0x7fff001fedf6 = t402;
    *(uint8_t*)0x7fff001fedf5 = t403;
    *(uint8_t*)0x7fff001fedf4 = t404;
    *(uint8_t*)0x7fff001fedf3 = t405;
    *(uint8_t*)0x7fff001fedf2 = t406;
    *(uint8_t*)0x7fff001fedf1 = t407;
    *(uint64_t*)0x7fff001fedf0 = v3014;

    // 0x1816e593a: mov qword ptr [r10 + r11], r15
    *(uint8_t*)0x7fff001fee07 = t415;
    *(uint8_t*)0x7fff001fee06 = t416;
    *(uint8_t*)0x7fff001fee05 = t417;
    *(uint8_t*)0x7fff001fee04 = t418;
    *(uint8_t*)0x7fff001fee03 = t419;
    *(uint8_t*)0x7fff001fee02 = t420;
    *(uint8_t*)0x7fff001fee01 = t421;
    *(uint64_t*)0x7fff001fee00 = v3674;

    // 0x1816e59e1: mov qword ptr [r8 + rdi], r10
    *(uint64_t*)0x7fff001fee00 = v3870;

    // 0x1816e5a0c: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3915;

    // 0x1816e5a35: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1816e5a42: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t422;
    *(uint8_t*)0x7fff001fee26 = t423;
    *(uint8_t*)0x7fff001fee25 = t424;
    *(uint8_t*)0x7fff001fee24 = t425;
    *(uint8_t*)0x7fff001fee23 = t426;
    *(uint8_t*)0x7fff001fee22 = t427;
    *(uint8_t*)0x7fff001fee21 = t428;
    *(uint64_t*)0x7fff001fee20 = v3968;

    // 0x1816e5a7c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3549;

    // 0x1816e5ae4: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4194;

    // 0x1816e5b33: mov qword ptr [r14 + r10], r11
    *(uint64_t*)0x7fff001ff050 = v4284;

    // 0x1816e5b73: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4358;

    // 0x1816e5bb2: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4422;

    // 0x1816e5bee: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4486;

    // 0x1816e5c2d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4550;

    // 0x1816e5c8e: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4091;

    // 0x1816e5cc9: cmp r11, 0xc
    *(bytes<0>*)<sym> = t429;

    // 0x1816e5ccd: adc r10d, 0
    *(bytes<0>*)<sym> = t430;

    // 0x1816e5d34: cmp r15, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816e5d40: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4869;

    // 0x1816e5d95: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5001;

    // 0x1816e5df5: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5125;

    // 0x1816e5df9: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4282;

    // 0x1816e5e1c: mov qword ptr [r8 + rdi], rcx
    *(uint64_t*)0x7fff001fee00 = v5180;

    // 0x1816e5efe: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4811;

    // 0x1816e5f96: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x54c797e336775d58;

    // 0x1816e60b8: cmp r10, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x1816e60ed: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6006;

    // 0x1816e6106: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6044;

    // 0x1816e61d2: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6274;

    // 0x1816e61dc: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v5836;

    // 0x1816e6200: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6331;

    // 0x1816e624f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x93cf626a28ed9a19;

    // 0x1816e6287: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6485;

    // 0x1816e62d8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6595;

    // 0x1816e637a: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6782;

    // 0x1816e63c6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc2b401e3d4fc1642;

    // 0x1816e6446: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v7049;

    // 0x1816e64a9: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v7037;

    // 0x1816e64ad: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7154;

    // 0x1816e64bf: mov qword ptr [r15], r14
    *(uint64_t*)0x7fff001fee40 = v7049;

    // 0x1816e64c2: mov qword ptr [r15 + 8], rsi
    *(uint64_t*)0x7fff001fee48 = v7189;

    // 0x1816e6507: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7272;

    // 0x1816e6527: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t432;
    *(uint8_t*)0x7fff001fee7e = t433;
    *(uint8_t*)0x7fff001fee7d = t434;
    *(uint8_t*)0x7fff001fee7c = t435;
    *(uint8_t*)0x7fff001fee7b = t436;
    *(uint8_t*)0x7fff001fee7a = t437;
    *(uint8_t*)0x7fff001fee79 = t438;
    *(uint64_t*)0x7fff001fee78 = v7329;

    // 0x1816e6555: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816e6562: cmp rdi, r10
    *(bytes<0>*)<sym> = v7374;

    // 0x1816e659a: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v7309;

    // 0x1816e65a1: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t439;
    *(uint8_t*)0x7fff001fedae = t440;
    *(uint8_t*)0x7fff001fedad = t441;
    *(uint8_t*)0x7fff001fedac = t442;
    *(uint8_t*)0x7fff001fedab = t443;
    *(uint8_t*)0x7fff001fedaa = t444;
    *(uint8_t*)0x7fff001feda9 = t445;
    *(uint64_t*)0x7fff001feda8 = v7519;

    // 0x1816e6617: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7648;

    // 0x1816e663c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7691;

    // 0x1816e6646: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t446;
    *(uint8_t*)0x7fff001fedee = t447;
    *(uint8_t*)0x7fff001feded = t448;
    *(uint8_t*)0x7fff001fedec = t449;
    *(uint8_t*)0x7fff001fedeb = t450;
    *(uint8_t*)0x7fff001fedea = t451;
    *(uint8_t*)0x7fff001fede9 = t452;
    *(uint64_t*)0x7fff001fede8 = v7708;

    // 0x1816e6655: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7735;

    // 0x1816e6675: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7771;

    // 0x1816e667c: mov esi, edx
    *(bytes<0>*)<sym> = t453;

    // 0x1816e667e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t454;
    *(uint8_t*)0x7fff001fedbe = t455;
    *(uint8_t*)0x7fff001fedbd = t456;
    *(uint8_t*)0x7fff001fedbc = t457;
    *(uint8_t*)0x7fff001fedbb = t458;
    *(uint8_t*)0x7fff001fedba = t459;
    *(uint8_t*)0x7fff001fedb9 = t460;
    *(uint64_t*)0x7fff001fedb8 = v7789;

    // 0x1816e668d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7812;

    // 0x1816e6708: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t461;
    *(uint8_t*)0x7fff001fedce = t462;
    *(uint8_t*)0x7fff001fedcd = t463;
    *(uint8_t*)0x7fff001fedcc = t464;
    *(uint8_t*)0x7fff001fedcb = t465;
    *(uint8_t*)0x7fff001fedca = t466;
    *(uint8_t*)0x7fff001fedc9 = t467;
    *(uint64_t*)0x7fff001fedc8 = v7927;

    // 0x1816e671b: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7960;

    // 0x1816e6723: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7975;

    // 0x1816e673c: mov qword ptr [r9 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t468;
    *(uint8_t*)0x7fff001feebe = t469;
    *(uint8_t*)0x7fff001feebd = t470;
    *(uint8_t*)0x7fff001feebc = t471;
    *(uint8_t*)0x7fff001feebb = t472;
    *(uint8_t*)0x7fff001feeba = t473;
    *(uint8_t*)0x7fff001feeb9 = t474;
    *(uint64_t*)0x7fff001feeb8 = v8001;

    // 0x1816e67b6: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t475;
    *(uint8_t*)0x7fff001feec6 = t476;
    *(uint8_t*)0x7fff001feec5 = t477;
    *(uint8_t*)0x7fff001feec4 = t478;
    *(uint8_t*)0x7fff001feec3 = t479;
    *(uint8_t*)0x7fff001feec2 = t480;
    *(uint8_t*)0x7fff001feec1 = t481;
    *(uint64_t*)0x7fff001feec0 = v8142;

    // 0x1816e67c1: mov qword ptr [r9 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t482;
    *(uint8_t*)0x7fff001feee6 = t483;
    *(uint8_t*)0x7fff001feee5 = t484;
    *(uint8_t*)0x7fff001feee4 = t485;
    *(uint8_t*)0x7fff001feee3 = t486;
    *(uint8_t*)0x7fff001feee2 = t487;
    *(uint8_t*)0x7fff001feee1 = t488;
    *(uint64_t*)0x7fff001feee0 = v8163;

    // 0x1816e67ee: mov qword ptr [r9 + 0xb8], rcx
    *(uint64_t*)0x7fff001feef8 = v8218;

    // 0x1816e67f9: mov qword ptr [r9 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t489;
    *(uint8_t*)0x7fff001fef0e = t490;
    *(uint8_t*)0x7fff001fef0d = t491;
    *(uint8_t*)0x7fff001fef0c = t492;
    *(uint8_t*)0x7fff001fef0b = t493;
    *(uint8_t*)0x7fff001fef0a = t494;
    *(uint8_t*)0x7fff001fef09 = t495;
    *(uint64_t*)0x7fff001fef08 = v8237;

    // 0x1816e6825: mov qword ptr [rdx + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v8284;

    // 0x1816e6864: mov qword ptr [rdi + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v8379;

    // 0x1816e688d: mov qword ptr [rdi + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v8432;

    // 0x1816e68b3: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t496;
    *(uint8_t*)0x7fff001fefb6 = t497;
    *(uint8_t*)0x7fff001fefb5 = t498;
    *(uint8_t*)0x7fff001fefb4 = t499;
    *(uint8_t*)0x7fff001fefb3 = t458;
    *(uint8_t*)0x7fff001fefb2 = t459;
    *(uint8_t*)0x7fff001fefb1 = t460;
    *(uint64_t*)0x7fff001fefb0 = v8485;

    // 0x1816e68c2: mov qword ptr [rdi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8506;

    // 0x1816e6906: mov qword ptr [rdi + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8568;

    // 0x1816e6925: mov qword ptr [rdi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8599;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v8690;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t500;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2633;
    *(uint8_t*)0x7fff001ff046 = v2634;
    *(uint8_t*)0x7fff001ff045 = v2635;
    *(uint8_t*)0x7fff001ff044 = v2636;
    *(uint8_t*)0x7fff001ff043 = v2637;
    *(uint8_t*)0x7fff001ff042 = v2638;
    *(uint8_t*)0x7fff001ff041 = v2639;
    *(uint8_t*)0x7fff001ff040 = v2640;
    *(uint8_t*)0x7fff001ff03f = v8494;
    *(uint8_t*)0x7fff001ff03e = v8495;
    *(uint8_t*)0x7fff001ff03d = v8496;
    *(uint8_t*)0x7fff001ff03c = v8497;
    *(uint8_t*)0x7fff001ff03b = v8498;
    *(uint8_t*)0x7fff001ff03a = v8499;
    *(uint8_t*)0x7fff001ff039 = v8500;
    *(uint128_t*)0x7fff001ff038 = v8776;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t501;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2554;
    *(uint8_t*)0x7fff001ff006 = v2555;
    *(uint8_t*)0x7fff001ff005 = v2556;
    *(uint8_t*)0x7fff001ff004 = v2557;
    *(uint8_t*)0x7fff001ff003 = v2558;
    *(uint8_t*)0x7fff001ff002 = v2559;
    *(uint8_t*)0x7fff001ff001 = v2560;
    *(uint8_t*)0x7fff001ff000 = v2561;
    *(uint8_t*)0x7fff001fefff = v2535;
    *(uint8_t*)0x7fff001feffe = v2536;
    *(uint8_t*)0x7fff001feffd = v2537;
    *(uint8_t*)0x7fff001feffc = v2538;
    *(uint8_t*)0x7fff001feffb = v2539;
    *(uint8_t*)0x7fff001feffa = v2540;
    *(uint8_t*)0x7fff001feff9 = v2541;
    *(uint128_t*)0x7fff001feff8 = v8897;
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
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t502;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v8240;
    *(uint8_t*)0x7fff001fef96 = v8241;
    *(uint8_t*)0x7fff001fef95 = v8242;
    *(uint8_t*)0x7fff001fef94 = v8243;
    *(uint8_t*)0x7fff001fef93 = v8244;
    *(uint8_t*)0x7fff001fef92 = v8245;
    *(uint8_t*)0x7fff001fef91 = v8246;
    *(uint8_t*)0x7fff001fef8f = v2401;
    *(uint8_t*)0x7fff001fef8e = v2402;
    *(uint8_t*)0x7fff001fef8d = v2403;
    *(uint8_t*)0x7fff001fef8c = v2404;
    *(uint8_t*)0x7fff001fef8b = v2405;
    *(uint8_t*)0x7fff001fef8a = v2406;
    *(uint8_t*)0x7fff001fef89 = v2407;
    *(uint128_t*)0x7fff001fef88 = v9108;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t503;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2365;
    *(uint8_t*)0x7fff001fef76 = v2366;
    *(uint8_t*)0x7fff001fef75 = v2367;
    *(uint8_t*)0x7fff001fef74 = v2368;
    *(uint8_t*)0x7fff001fef73 = v2369;
    *(uint8_t*)0x7fff001fef72 = v2370;
    *(uint8_t*)0x7fff001fef71 = v2371;
    *(uint8_t*)0x7fff001fef70 = v2372;
    *(uint8_t*)0x7fff001fef6f = v8172;
    *(uint8_t*)0x7fff001fef6e = v8173;
    *(uint8_t*)0x7fff001fef6d = v8174;
    *(uint8_t*)0x7fff001fef6c = v8175;
    *(uint8_t*)0x7fff001fef6b = v8176;
    *(uint8_t*)0x7fff001fef6a = v8177;
    *(uint8_t*)0x7fff001fef69 = v8178;
    *(uint128_t*)0x7fff001fef68 = v9169;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t504;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2316;
    *(uint8_t*)0x7fff001fef56 = v2317;
    *(uint8_t*)0x7fff001fef55 = v2318;
    *(uint8_t*)0x7fff001fef54 = v2319;
    *(uint8_t*)0x7fff001fef53 = v2320;
    *(uint8_t*)0x7fff001fef52 = v2321;
    *(uint8_t*)0x7fff001fef51 = v2322;
    *(uint8_t*)0x7fff001fef4f = v8153;
    *(uint8_t*)0x7fff001fef4e = v8154;
    *(uint8_t*)0x7fff001fef4d = v8155;
    *(uint8_t*)0x7fff001fef4c = v8156;
    *(uint8_t*)0x7fff001fef4b = v8157;
    *(uint8_t*)0x7fff001fef4a = v8158;
    *(uint8_t*)0x7fff001fef49 = v8159;
    *(uint128_t*)0x7fff001fef48 = v9230;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t505;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v8012;
    *(uint8_t*)0x7fff001fef46 = v8013;
    *(uint8_t*)0x7fff001fef45 = v8014;
    *(uint8_t*)0x7fff001fef44 = v8015;
    *(uint8_t*)0x7fff001fef43 = v8016;
    *(uint8_t*)0x7fff001fef42 = v8017;
    *(uint8_t*)0x7fff001fef41 = v8018;
    *(uint8_t*)0x7fff001fef3f = v2275;
    *(uint8_t*)0x7fff001fef3e = v2276;
    *(uint8_t*)0x7fff001fef3d = v2277;
    *(uint8_t*)0x7fff001fef3c = v2278;
    *(uint8_t*)0x7fff001fef3b = v2279;
    *(uint8_t*)0x7fff001fef3a = v2280;
    *(uint8_t*)0x7fff001fef39 = v2281;
    *(uint128_t*)0x7fff001fef38 = v9261;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x7f;
    *(uint8_t*)0x7fff001fef1a = 0xff;
    *(uint8_t*)0x7fff001fef19 = 0xb6;
    *(uint128_t*)0x7fff001fef18 = 0x17fffb669;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t506;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v7338;
    *(uint8_t*)0x7fff001fef06 = v7339;
    *(uint8_t*)0x7fff001fef05 = v7340;
    *(uint8_t*)0x7fff001fef04 = v7341;
    *(uint8_t*)0x7fff001fef03 = v7342;
    *(uint8_t*)0x7fff001fef02 = v7343;
    *(uint8_t*)0x7fff001fef01 = v7344;
    *(uint8_t*)0x7fff001feeff = v2146;
    *(uint8_t*)0x7fff001feefe = v2147;
    *(uint8_t*)0x7fff001feefd = v2148;
    *(uint8_t*)0x7fff001feefc = v2149;
    *(uint8_t*)0x7fff001feefb = v2150;
    *(uint8_t*)0x7fff001feefa = v2151;
    *(uint8_t*)0x7fff001feef9 = v2152;
    *(uint128_t*)0x7fff001feef8 = v9382;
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
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x2;
    *(uint128_t*)0x7fff001feec8 = 0x57453fd8326f504c;

    // 0x180c48345: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feec8 = v9527;

    // 0x180c48356: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff068 = v9548;

    // 0x180a363e5: push rbp
    *(uint8_t*)0x7fff001feeb7 = t507;
    *(uint8_t*)0x7fff001feeb6 = t508;
    *(uint8_t*)0x7fff001feeb5 = t509;
    *(uint8_t*)0x7fff001feeb4 = t510;
    *(uint8_t*)0x7fff001feeb3 = t511;
    *(uint8_t*)0x7fff001feeb2 = t512;
    *(uint8_t*)0x7fff001feeb1 = t513;
    *(uint64_t*)0x7fff001feeb0 = v8686;

    // 0x180a36419: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa1f27ef869699f0e;

    // 0x180a3641f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee90 = v9639;

    // 0x180a3642b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fee47 = v8788;
    *(uint8_t*)0x7fff001fee46 = v8789;
    *(uint8_t*)0x7fff001fee45 = v8790;
    *(uint8_t*)0x7fff001fee44 = v8791;
    *(uint8_t*)0x7fff001fee43 = v8792;
    *(uint8_t*)0x7fff001fee42 = v8793;
    *(uint8_t*)0x7fff001fee41 = v8794;
    *(uint64_t*)0x7fff001fee40 = v9652;

    // 0x180a36440: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fee70 = v9609;

    // 0x180a36452: movzx r13d, dil
    *(bytes<0>*)<sym> = t514;

    // 0x180a3654a: cmp r11, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x180a36552: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v9987;

    // 0x180a36562: and esi, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x180a36565: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee9f = t517;
    *(uint8_t*)0x7fff001fee9e = t518;
    *(uint8_t*)0x7fff001fee9d = t519;
    *(uint8_t*)0x7fff001fee9c = t520;
    *(uint8_t*)0x7fff001fee9b = t521;
    *(uint8_t*)0x7fff001fee9a = t522;
    *(uint8_t*)0x7fff001fee99 = t523;
    *(uint64_t*)0x7fff001fee98 = v10005;

    // 0x180a3659d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x55612090e7374d36;

    // 0x180a365a6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fee78 = v10094;

    // 0x180a365d5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee57 = 0xce;
    *(uint8_t*)0x7fff001fee56 = 0x72;
    *(uint8_t*)0x7fff001fee55 = 0x94;
    *(uint8_t*)0x7fff001fee54 = 0xb8;
    *(uint8_t*)0x7fff001fee53 = 0xfe;
    *(uint8_t*)0x7fff001fee52 = 0xc7;
    *(uint8_t*)0x7fff001fee51 = 0xc9;
    *(uint64_t*)0x7fff001fee50 = v10159;

    // 0x180a365de: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10172;

    // 0x180a365ea: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee6f = t524;
    *(uint8_t*)0x7fff001fee6e = t525;
    *(uint8_t*)0x7fff001fee6d = t526;
    *(uint8_t*)0x7fff001fee6c = t527;
    *(uint8_t*)0x7fff001fee6b = t528;
    *(uint8_t*)0x7fff001fee6a = t529;
    *(uint8_t*)0x7fff001fee69 = t530;
    *(uint64_t*)0x7fff001fee68 = v10185;

    // 0x180a365f3: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fedb7 = t531;
    *(uint8_t*)0x7fff001fedb6 = t532;
    *(uint8_t*)0x7fff001fedb5 = t533;
    *(uint8_t*)0x7fff001fedb4 = t534;
    *(uint8_t*)0x7fff001fedb3 = t535;
    *(uint8_t*)0x7fff001fedb2 = t536;
    *(uint8_t*)0x7fff001fedb1 = t537;
    *(uint64_t*)0x7fff001fedb0 = v10198;

    // 0x180a36602: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee8f = t538;
    *(uint8_t*)0x7fff001fee8e = t539;
    *(uint8_t*)0x7fff001fee8d = t540;
    *(uint8_t*)0x7fff001fee8c = t541;
    *(uint8_t*)0x7fff001fee8b = t542;
    *(uint8_t*)0x7fff001fee8a = t543;
    *(uint8_t*)0x7fff001fee89 = t544;
    *(uint64_t*)0x7fff001fee88 = v10211;

    // 0x180a36616: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fedaf = t545;
    *(uint8_t*)0x7fff001fedae = t546;
    *(uint8_t*)0x7fff001fedad = t547;
    *(uint8_t*)0x7fff001fedac = t548;
    *(uint8_t*)0x7fff001fedab = t549;
    *(uint8_t*)0x7fff001fedaa = t550;
    *(uint8_t*)0x7fff001feda9 = t551;
    *(uint64_t*)0x7fff001feda8 = v10226;

    // 0x180a36625: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v10239;

    // 0x180a36631: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10252;

    // 0x180a36640: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee3f = t552;
    *(uint8_t*)0x7fff001fee3e = t553;
    *(uint8_t*)0x7fff001fee3d = t554;
    *(uint8_t*)0x7fff001fee3c = t555;
    *(uint8_t*)0x7fff001fee3b = t556;
    *(uint8_t*)0x7fff001fee3a = t557;
    *(uint8_t*)0x7fff001fee39 = t558;
    *(uint64_t*)0x7fff001fee38 = v10265;

    // 0x180a3664c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee80 = v10278;

    // 0x180a3665e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001feea0 = v10293;

    // 0x180a366b9: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fee07 = 0xc6;
    *(uint8_t*)0x7fff001fee06 = 0xe7;
    *(uint8_t*)0x7fff001fee05 = 0x56;
    *(uint8_t*)0x7fff001fee04 = 0x92;
    *(uint8_t*)0x7fff001fee03 = 0x78;
    *(uint8_t*)0x7fff001fee02 = 0xd3;
    *(uint8_t*)0x7fff001fee01 = 0x3e;
    *(uint64_t*)0x7fff001fee00 = v10404;

    // 0x180a366ce: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x9;
    *(uint8_t*)0x7fff001fee32 = 0x78;
    *(uint8_t*)0x7fff001fee31 = 0x27;
    *(uint64_t*)0x7fff001fee30 = v10442;

    // 0x180a367c9: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fedc7 = 0xe8;
    *(uint8_t*)0x7fff001fedc6 = 0xdb;
    *(uint8_t*)0x7fff001fedc5 = 0xf9;
    *(uint8_t*)0x7fff001fedc4 = 0x2a;
    *(uint8_t*)0x7fff001fedc3 = 0x3a;
    *(uint8_t*)0x7fff001fedc2 = 0x8c;
    *(uint8_t*)0x7fff001fedc1 = 0xdf;
    *(uint64_t*)0x7fff001fedc0 = v10726;

    // 0x180a367d0: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fee4f = 0xef;
    *(uint8_t*)0x7fff001fee4e = 0xaa;
    *(uint8_t*)0x7fff001fee4d = 0x83;
    *(uint8_t*)0x7fff001fee4c = 0xcb;
    *(uint8_t*)0x7fff001fee4b = 0xf1;
    *(uint8_t*)0x7fff001fee4a = 0xcb;
    *(uint8_t*)0x7fff001fee49 = 0xda;
    *(uint64_t*)0x7fff001fee48 = v9611;

    // 0x180a367e1: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fede7 = 0x4b;
    *(uint8_t*)0x7fff001fede6 = 0x18;
    *(uint8_t*)0x7fff001fede5 = 0x90;
    *(uint8_t*)0x7fff001fede4 = 0xa7;
    *(uint8_t*)0x7fff001fede3 = 0xa8;
    *(uint8_t*)0x7fff001fede2 = 0x3a;
    *(uint8_t*)0x7fff001fede1 = 0x48;
    *(uint64_t*)0x7fff001fede0 = v10757;

    // 0x180a367e8: add qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fee3f = t559;
    *(uint8_t*)0x7fff001fee3e = t560;
    *(uint8_t*)0x7fff001fee3d = t561;
    *(uint8_t*)0x7fff001fee3c = t562;
    *(uint8_t*)0x7fff001fee3b = t563;
    *(uint8_t*)0x7fff001fee3a = t564;
    *(uint8_t*)0x7fff001fee39 = t565;
    *(uint64_t*)0x7fff001fee38 = t245;

    // 0x180a367f2: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10717;

    // 0x180a36801: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fedcf = t566;
    *(uint8_t*)0x7fff001fedce = t567;
    *(uint8_t*)0x7fff001fedcd = t568;
    *(uint8_t*)0x7fff001fedcc = t569;
    *(uint8_t*)0x7fff001fedcb = t570;
    *(uint8_t*)0x7fff001fedca = t571;
    *(uint8_t*)0x7fff001fedc9 = t572;
    *(uint64_t*)0x7fff001fedc8 = v10810;

    // 0x180a36827: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fedd7 = t573;
    *(uint8_t*)0x7fff001fedd6 = t574;
    *(uint8_t*)0x7fff001fedd5 = t575;
    *(uint8_t*)0x7fff001fedd4 = t576;
    *(uint8_t*)0x7fff001fedd3 = t577;
    *(uint8_t*)0x7fff001fedd2 = t578;
    *(uint8_t*)0x7fff001fedd1 = t579;
    *(uint64_t*)0x7fff001fedd0 = v10840;

    // 0x180a36831: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001feddf = t580;
    *(uint8_t*)0x7fff001fedde = t581;
    *(uint8_t*)0x7fff001feddd = t582;
    *(uint8_t*)0x7fff001feddc = t583;
    *(uint8_t*)0x7fff001feddb = t584;
    *(uint8_t*)0x7fff001fedda = t585;
    *(uint8_t*)0x7fff001fedd9 = t586;
    *(uint64_t*)0x7fff001fedd8 = v10855;

    // 0x180a36838: add qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee87 = t580;
    *(uint8_t*)0x7fff001fee86 = t581;
    *(uint8_t*)0x7fff001fee85 = t582;
    *(uint8_t*)0x7fff001fee84 = t583;
    *(uint8_t*)0x7fff001fee83 = t584;
    *(uint8_t*)0x7fff001fee82 = t585;
    *(uint8_t*)0x7fff001fee81 = t586;
    *(uint64_t*)0x7fff001fee80 = v10855;

    // 0x180a36842: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001feeaf = 0xdb;

    // 0x180a3687f: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x9;
    *(uint8_t*)0x7fff001fed92 = 0x78;
    *(uint8_t*)0x7fff001fed91 = 0x27;
    *(uint64_t*)0x7fff001fed90 = v10966;

    // 0x180a36899: cmp r11, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x180a368c8: and eax, r8d
    *(bytes<0>*)<sym> = t588;

    // 0x180a3692c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe51fc8d34ed659c3;

    // 0x180a36976: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x463d5b5739b5ea6c;

    // 0x180a36998: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v9504;

    // 0x180a369ba: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x821190e6be29b0bf;

    // 0x180a369f3: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11400;

    // 0x180a36a04: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fedef = 0x22;
    *(uint8_t*)0x7fff001fedee = 0x20;
    *(uint8_t*)0x7fff001feded = 0xd6;
    *(uint8_t*)0x7fff001fedec = 0x44;
    *(uint8_t*)0x7fff001fedeb = 0x35;
    *(uint8_t*)0x7fff001fedea = 0xd0;
    *(uint8_t*)0x7fff001fede9 = 0x5b;
    *(uint64_t*)0x7fff001fede8 = v11429;

    // 0x180a36a4d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fee17 = t589;
    *(uint8_t*)0x7fff001fee16 = t590;
    *(uint8_t*)0x7fff001fee15 = t591;
    *(uint8_t*)0x7fff001fee14 = t592;
    *(uint8_t*)0x7fff001fee13 = t593;
    *(uint8_t*)0x7fff001fee12 = t594;
    *(uint8_t*)0x7fff001fee11 = t595;
    *(uint64_t*)0x7fff001fee10 = v11524;

    // 0x180a36a61: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fee2f = t596;
    *(uint8_t*)0x7fff001fee2e = t597;
    *(uint8_t*)0x7fff001fee2d = t598;
    *(uint8_t*)0x7fff001fee2c = t599;
    *(uint8_t*)0x7fff001fee2b = t600;
    *(uint8_t*)0x7fff001fee2a = t601;
    *(uint8_t*)0x7fff001fee29 = t602;
    *(uint64_t*)0x7fff001fee28 = v11546;

    // 0x180a36ad7: and ecx, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x180a36ada: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee9f = t604;
    *(uint8_t*)0x7fff001fee9e = t605;
    *(uint8_t*)0x7fff001fee9d = t606;
    *(uint8_t*)0x7fff001fee9c = t607;
    *(uint8_t*)0x7fff001fee9b = t608;
    *(uint8_t*)0x7fff001fee9a = t609;
    *(uint8_t*)0x7fff001fee99 = t610;
    *(uint64_t*)0x7fff001fee98 = v11694;

    // 0x180a36ae5: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v11712;

    // 0x180a36afb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x68eda17f8efa4c0e;

    // 0x180a36b3f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x33775ffbbb216453;

    // 0x180a36b7f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfcf7e94a4a1b2c9;

    // 0x180a36bb7: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11960;

    // 0x180a36cb1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v12244;

    // 0x180a36d1a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6fcf3045645ae7b7;

    // 0x180a36dc9: cmp rdx, rsi
    *(bytes<0>*)<sym> = v12543;

    // 0x180a36dd2: cmp rdx, rcx
    *(bytes<0>*)<sym> = v12543;

    // 0x180a36e19: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v12680;

    // 0x180a36e33: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee9f = t618;
    *(uint8_t*)0x7fff001fee9e = t619;
    *(uint8_t*)0x7fff001fee9d = t620;
    *(uint8_t*)0x7fff001fee9c = t621;
    *(uint8_t*)0x7fff001fee9b = t622;
    *(uint8_t*)0x7fff001fee9a = t623;
    *(uint8_t*)0x7fff001fee99 = t624;
    *(uint64_t*)0x7fff001fee98 = v12712;

    // 0x180a36e3b: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001feecf = t618;
    *(uint8_t*)0x7fff001feece = t619;
    *(uint8_t*)0x7fff001feecd = t620;
    *(uint8_t*)0x7fff001feecc = t621;
    *(uint8_t*)0x7fff001feecb = t622;
    *(uint8_t*)0x7fff001feeca = t623;
    *(uint8_t*)0x7fff001feec9 = t624;
    *(uint64_t*)0x7fff001feec8 = v12712;

    // 0x180a36e76: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v12805;

    // 0x180a36eb0: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fee77 = 0xf8;
    *(uint8_t*)0x7fff001fee76 = 0x6;
    *(uint8_t*)0x7fff001fee75 = 0x36;
    *(uint8_t*)0x7fff001fee74 = 0xa3;
    *(uint8_t*)0x7fff001fee73 = 0x58;
    *(uint8_t*)0x7fff001fee72 = 0x44;
    *(uint8_t*)0x7fff001fee71 = 0xa2;
    *(uint64_t*)0x7fff001fee70 = v12869;

    // 0x180a36eb7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee6f = t625;
    *(uint8_t*)0x7fff001fee6e = t626;
    *(uint8_t*)0x7fff001fee6d = t627;
    *(uint8_t*)0x7fff001fee6c = t628;
    *(uint8_t*)0x7fff001fee6b = t629;
    *(uint8_t*)0x7fff001fee6a = t630;
    *(uint8_t*)0x7fff001fee69 = t631;
    *(uint64_t*)0x7fff001fee68 = v12888;

    // 0x180a36f72: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001feea7 = t632;
    *(uint8_t*)0x7fff001feea6 = t633;
    *(uint8_t*)0x7fff001feea5 = t634;
    *(uint8_t*)0x7fff001feea4 = t635;
    *(uint8_t*)0x7fff001feea3 = t636;
    *(uint8_t*)0x7fff001feea2 = t637;
    *(uint8_t*)0x7fff001feea1 = t638;
    *(uint64_t*)0x7fff001feea0 = v13115;

    // 0x180a36fd0: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v13198;

    // 0x180a3700d: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee87 = t639;
    *(uint8_t*)0x7fff001fee86 = t640;
    *(uint8_t*)0x7fff001fee85 = t641;
    *(uint8_t*)0x7fff001fee84 = t642;
    *(uint8_t*)0x7fff001fee83 = t643;
    *(uint8_t*)0x7fff001fee82 = t644;
    *(uint8_t*)0x7fff001fee81 = t645;
    *(uint64_t*)0x7fff001fee80 = v13277;

    // 0x180a3702b: mov qword ptr [rbx + 0x38], rdx
    *(uint8_t*)0x7fff001fef07 = t646;
    *(uint8_t*)0x7fff001fef06 = t647;
    *(uint8_t*)0x7fff001fef05 = t648;
    *(uint8_t*)0x7fff001fef04 = t649;
    *(uint8_t*)0x7fff001fef03 = t650;
    *(uint8_t*)0x7fff001fef02 = t651;
    *(uint8_t*)0x7fff001fef01 = t652;
    *(uint64_t*)0x7fff001fef00 = v13316;

    // 0x180a37046: mov qword ptr [rbx + 0x78], r12
    *(uint8_t*)0x7fff001fef47 = t653;
    *(uint8_t*)0x7fff001fef46 = t654;
    *(uint8_t*)0x7fff001fef45 = t655;
    *(uint8_t*)0x7fff001fef44 = t656;
    *(uint8_t*)0x7fff001fef43 = t657;
    *(uint8_t*)0x7fff001fef42 = t658;
    *(uint8_t*)0x7fff001fef41 = t659;
    *(uint64_t*)0x7fff001fef40 = v13367;

    // 0x180a37072: mov qword ptr [rbx + 0x80], rdx
    *(uint8_t*)0x7fff001fef4f = t660;
    *(uint8_t*)0x7fff001fef4e = t661;
    *(uint8_t*)0x7fff001fef4d = t662;
    *(uint8_t*)0x7fff001fef4c = t663;
    *(uint8_t*)0x7fff001fef4b = t664;
    *(uint8_t*)0x7fff001fef4a = t665;
    *(uint8_t*)0x7fff001fef49 = t666;
    *(uint64_t*)0x7fff001fef48 = v13422;

    // 0x180a3709c: mov qword ptr [rbx + 0xa0], r11
    *(uint8_t*)0x7fff001fef6f = t667;
    *(uint8_t*)0x7fff001fef6e = t668;
    *(uint8_t*)0x7fff001fef6d = t669;
    *(uint8_t*)0x7fff001fef6c = t670;
    *(uint8_t*)0x7fff001fef6b = t671;
    *(uint8_t*)0x7fff001fef6a = t672;
    *(uint8_t*)0x7fff001fef69 = t673;
    *(uint64_t*)0x7fff001fef68 = v13473;

    // 0x180a370b7: mov qword ptr [rbx + 0xc8], rsi
    *(uint8_t*)0x7fff001fef97 = t674;
    *(uint8_t*)0x7fff001fef96 = t675;
    *(uint8_t*)0x7fff001fef95 = t676;
    *(uint8_t*)0x7fff001fef94 = t677;
    *(uint8_t*)0x7fff001fef93 = t678;
    *(uint8_t*)0x7fff001fef92 = t679;
    *(uint8_t*)0x7fff001fef91 = t680;
    *(uint64_t*)0x7fff001fef90 = v13508;

    // 0x180a370d0: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001ff03f = t681;
    *(uint8_t*)0x7fff001ff03e = t682;
    *(uint8_t*)0x7fff001ff03d = t683;
    *(uint8_t*)0x7fff001ff03c = t684;
    *(uint8_t*)0x7fff001ff03b = t685;
    *(uint8_t*)0x7fff001ff03a = t686;
    *(uint8_t*)0x7fff001ff039 = t687;
    *(uint64_t*)0x7fff001ff038 = v13543;

    // 0x180a370e8: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001ff067 = t688;
    *(uint8_t*)0x7fff001ff066 = t689;
    *(uint8_t*)0x7fff001ff065 = t690;
    *(uint8_t*)0x7fff001ff064 = t691;
    *(uint8_t*)0x7fff001ff063 = t692;
    *(uint8_t*)0x7fff001ff062 = t693;
    *(uint8_t*)0x7fff001ff061 = t694;
    *(uint64_t*)0x7fff001ff060 = v13572;

    // 0x180a37104: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff06f = 0xd6;
    *(uint8_t*)0x7fff001ff06e = 0x3c;
    *(uint8_t*)0x7fff001ff06d = 0x6b;
    *(uint8_t*)0x7fff001ff06c = 0xf9;
    *(uint8_t*)0x7fff001ff06b = 0x22;
    *(uint8_t*)0x7fff001ff06a = 0x43;
    *(uint8_t*)0x7fff001ff069 = 0xd7;
    *(uint64_t*)0x7fff001ff068 = v13601;

    // 0x1803a5494: call 0x180390039
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x3a;
    *(uint8_t*)0x7fff001feec1 = 0x54;
    *(uint64_t*)0x7fff001feec0 = 0x1803a5499;
```
