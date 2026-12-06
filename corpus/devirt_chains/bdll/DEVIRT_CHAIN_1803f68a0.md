# Devirtualized pseudocode — chain bdll_1803f68a0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f68a0` |
| seed | `0x3f4618e9014a06c0` |
| insns_emulated | `4000` |
| expected_insns | `1453` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x136a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1351 |
| raw mem_writes | 6398 |
| stmts after lifting | 7749 |
| constant-only writes before fold | 6613 |
| constant-only writes after fold  | 6613 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 5855 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5466d0190fd80151
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x136c
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2850)
    t2 = (v2852 + v2843)
    t3 = (v2868 + v2860)
    t4 = (v2884 + v2805)
    t5 = (v2910 - v2891)
    t6 = (v2931 + v2912)
    t7 = (v3030 - v2805)
    t8 = (v3043 - v2954)
    t9 = (v3070 + v3062)
   t10 = (v3089 - v2805)
   t11 = (v3121 - v3082)
   t12 = (v3131 + v3123)
   t13 = (v3758 + v3786)
   t14 = (v2954 + v2805)
   t15 = (v5106 - v5099)
   t16 = (v5116 + v5108)
   t17 = (v5130 + v5126)
   t18 = (v5099 + v2805)
   t19 = (v5158 - v5088)
   t20 = (v5132 + v5174)
   t21 = (v5637 - v5628)
   t22 = (v5647 + v5639)
   t23 = (v5628 + v2805)
   t24 = (v6066 ^ v6062)
   t25 = (v6068 * v6062)
   t26 = (v6079 >> 0x3c)
   t27 = (v6088 >> 0x20)
   t28 = (v6090 >> (zext<64>(extract<7:0>(v6081)) & 0x3f))
   t29 = (v6097 ^ v6075)
   t30 = (v6122 * v6062)
   t31 = (v6135 ^ v6133)
   t32 = (v6137 * v6133)
   t33 = (v6148 >> 0x3c)
   t34 = (v6157 >> 0x20)
   t35 = (v6159 >> (zext<64>(extract<7:0>(v6150)) & 0x3f))
   t36 = (v6166 ^ v6144)
   t37 = (v6173 * v6133)
   t38 = (v6180 ^ v6129)
   t39 = (v6229 ^ v6222)
   t40 = concat(0x0, ((v6243 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v6258)
   t42 = (v6270 ^ v6268)
   t43 = (v6272 * v6268)
   t44 = (v6283 >> 0x3c)
   t45 = (v6292 >> 0x20)
   t46 = (v6294 >> (zext<64>(extract<7:0>(v6285)) & 0x3f))
   t47 = (v6301 ^ v6279)
   t48 = (v6308 * v6268)
   t49 = (v6315 ^ v6129)
   t50 = (v6326 ^ v6319)
   t51 = concat(0x0, ((v6340 == 1) ? 0x1 : 0x0))
   t52 = (v6364 ^ v6362)
   t53 = (v6366 * v6362)
   t54 = (v6377 >> 0x3c)
   t55 = (v6386 >> 0x20)
   t56 = (v6388 >> (zext<64>(extract<7:0>(v6379)) & 0x3f))
   t57 = (v6395 ^ v6373)
   t58 = (v6402 * v6362)
   t59 = (v6409 ^ v6129)
   t60 = (v6420 ^ v6413)
   t61 = concat(0x0, ((v6427 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v6451)
   t63 = concat(extract<63:8>(v6452), (((v6340 == 1) ? 0x1 : 0x0) & ((v6243 == 1) ? 0x1 : 0x0)))
   t64 = zext<?>(v6469)
   t65 = (v6494 ^ v6492)
   t66 = (v6496 * v6492)
   t67 = (v6507 >> 0x3c)
   t68 = (v6516 >> 0x20)
   t69 = (v6518 >> (zext<64>(extract<7:0>(v6509)) & 0x3f))
   t70 = (v6525 ^ v6503)
   t71 = (v6532 * v6492)
   t72 = (v6539 ^ v6129)
   t73 = (v6579 + v6571)
   t74 = (v6597 & v6593)
   t75 = -(v6608)
   t76 = (v6610 & v6593)
   t77 = (v6627 - v6606)
   t78 = (v6639 >> 0x22)
   t79 = (v6637 >> 0x22)
   t80 = (v6629 & v6625)
   t81 = zext<?>(v6670)
   t82 = zext<?>(v6687)
   t83 = zext<?>(v6711)
   t84 = (v6712 << 0x22)
   t85 = (v6720 | v6655)
   t86 = (v6736 ^ v6734)
   t87 = (v6738 * v6734)
   t88 = (v6749 >> 0x3c)
   t89 = (v6758 >> 0x20)
   t90 = (v6760 >> (zext<64>(extract<7:0>(v6751)) & 0x3f))
   t91 = (v6767 ^ v6745)
   t92 = (v6789 * v6734)
   t93 = (v6802 ^ v6800)
   t94 = (v6804 * v6800)
   t95 = (v6815 >> 0x3c)
   t96 = (v6824 >> 0x20)
   t97 = (v6826 >> (zext<64>(extract<7:0>(v6817)) & 0x3f))
   t98 = (v6833 ^ v6811)
   t99 = (v6840 * v6800)
  t100 = (v6847 ^ v6796)
  t101 = (v6858 ^ v6851)
  t102 = concat(0x0, ((v6872 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v6887)
  t104 = (v6899 ^ v6897)
  t105 = (v6901 * v6897)
  t106 = (v6912 >> 0x3c)
  t107 = (v6921 >> 0x20)
  t108 = (v6923 >> (zext<64>(extract<7:0>(v6914)) & 0x3f))
  t109 = (v6930 ^ v6908)
  t110 = (v6937 * v6897)
  t111 = (v6944 ^ v6796)
  t112 = (v6964 ^ v6957)
  t113 = concat(0x0, ((v6978 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v6993)
  t115 = (v7005 ^ v7003)
  t116 = (v7007 * v7003)
  t117 = (v7018 >> 0x3c)
  t118 = (v7027 >> 0x20)
  t119 = (v7029 >> (zext<64>(extract<7:0>(v7020)) & 0x3f))
  t120 = (v7036 ^ v7014)
  t121 = (v7058 * v7003)
  t122 = (v7065 ^ v6796)
  t123 = (v7076 ^ v7069)
  t124 = concat(0x0, ((v7083 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v7109)
  t126 = (v6727 ^ v7126)
  t127 = (v7128 * v7126)
  t128 = (v7139 >> 0x3c)
  t129 = (v7148 >> 0x20)
  t130 = (v7150 >> (zext<64>(extract<7:0>(v7141)) & 0x3f))
  t131 = (v7157 ^ v7135)
  t132 = (v7164 * v7126)
  t133 = (v7171 ^ v6796)
  t134 = (v7211 + v7203)
  t135 = (v7708 & v7710)
  t136 = (0x91c + v7706)
  t137 = (v7730 & v7710)
  t138 = (v7739 >> 0x22)
  t139 = zext<?>(v7767)
  t140 = (v7768 << 0x22)
  t141 = (v7776 | v7732)
  t142 = (v7790 * v7783)
  t143 = (v7792 + v7796)
  t144 = (v8188 + v8180)
  t145 = (v8266 - v8259)
  t146 = (v8268 + v8276)
  t147 = (v8761 | v6238)
  t148 = (v8763 | v6335)
  t149 = concat(0x0, ((v8800 == 0) ? 0x1 : 0x0))
  t150 = zext<?>(v8804)
  t151 = zext<?>(v8814)
  t152 = (v8822 | v6867)
  t153 = (v8824 | v6973)
  t154 = concat(0x5466d0190fd801, ((v8836 == 0) ? 0x1 : 0x0))
  t155 = concat(0x0, (0x1 | ((v8836 == 0) ? 0x1 : 0x0)))
  t156 = zext<?>(v8896)
  t157 = zext<?>(v8906)
  t158 = (v8939 * v8932)
  t159 = (v8945 + v8941)
  t160 = (v8970 + 0x93f)
  t161 = (v8972 & v8980)
  t162 = zext<?>(v9029)
  t163 = (v9030 << 0x22)
  t164 = (v9038 | v8982)
  t165 = (v9052 * v9045)
  t166 = -(v9291)
  t167 = concat(extract<63:8>(v9406), v8895)
  t168 = concat(0x0, v8895)
  t169 = zext<?>(v9647)
  t170 = (v9657 * v9650)
  t171 = (v9663 + v9659)
  t172 = (v9665 * v3258)
  t173 = zext<?>(v9824)
  t174 = zext<?>(v9827)
  t175 = zext<?>(v9837)
  t176 = (v9856 + v6543)
  t177 = zext<?>(v9894)
  t178 = zext<?>(v9897)
  t179 = zext<?>(v9918)
  t180 = zext<?>(v9928)
  t181 = zext<?>(v9931)
  t182 = (v9864 >> 0x20)
  t183 = zext<?>(v10042)
  t184 = (v10116 + v7175)
  t185 = zext<?>(v10134)
  t186 = (v10124 >> 0x20)
  t187 = zext<?>(v10199)
  t188 = extract<63:56>(v2059)
  t189 = extract<55:48>(v2059)
  t190 = extract<47:40>(v2059)
  t191 = extract<39:32>(v2059)
  t192 = extract<31:24>(v2059)
  t193 = extract<23:16>(v2059)
  t194 = extract<15:8>(v2059)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2056)
  t203 = extract<55:48>(v2056)
  t204 = extract<47:40>(v2056)
  t205 = extract<39:32>(v2056)
  t206 = extract<31:24>(v2056)
  t207 = extract<23:16>(v2056)
  t208 = extract<15:8>(v2056)
  t209 = extract<63:56>(v2048)
  t210 = extract<55:48>(v2048)
  t211 = extract<47:40>(v2048)
  t212 = extract<39:32>(v2048)
  t213 = extract<31:24>(v2048)
  t214 = extract<23:16>(v2048)
  t215 = extract<15:8>(v2048)
  t216 = extract<63:56>(v2049)
  t217 = extract<55:48>(v2049)
  t218 = extract<47:40>(v2049)
  t219 = extract<39:32>(v2049)
  t220 = extract<31:24>(v2049)
  t221 = extract<23:16>(v2049)
  t222 = extract<15:8>(v2049)
  t223 = extract<63:56>(v2055)
  t224 = extract<55:48>(v2055)
  t225 = extract<47:40>(v2055)
  t226 = extract<39:32>(v2055)
  t227 = extract<31:24>(v2055)
  t228 = extract<23:16>(v2055)
  t229 = extract<15:8>(v2055)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2051)
  t238 = extract<55:48>(v2051)
  t239 = extract<47:40>(v2051)
  t240 = extract<39:32>(v2051)
  t241 = extract<31:24>(v2051)
  t242 = extract<23:16>(v2051)
  t243 = extract<15:8>(v2051)
  t244 = extract<63:56>(v2247)
  t245 = extract<55:48>(v2247)
  t246 = extract<47:40>(v2247)
  t247 = extract<39:32>(v2247)
  t248 = extract<31:24>(v2247)
  t249 = extract<23:16>(v2247)
  t250 = extract<15:8>(v2247)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2057)
  t266 = extract<55:48>(v2057)
  t267 = extract<47:40>(v2057)
  t268 = extract<39:32>(v2057)
  t269 = extract<31:24>(v2057)
  t270 = extract<23:16>(v2057)
  t271 = extract<15:8>(v2057)
  t272 = extract<63:56>(v2792)
  t273 = extract<55:48>(v2792)
  t274 = extract<47:40>(v2792)
  t275 = extract<39:32>(v2792)
  t276 = extract<31:24>(v2792)
  t277 = extract<23:16>(v2792)
  t278 = extract<15:8>(v2792)
  t279 = extract<63:56>(v2891)
  t280 = extract<55:48>(v2891)
  t281 = extract<47:40>(v2891)
  t282 = extract<39:32>(v2891)
  t283 = extract<31:24>(v2891)
  t284 = extract<23:16>(v2891)
  t285 = extract<15:8>(v2891)
  t286 = extract<63:56>(v2912)
  t287 = extract<55:48>(v2912)
  t288 = extract<47:40>(v2912)
  t289 = extract<39:32>(v2912)
  t290 = extract<31:24>(v2912)
  t291 = extract<23:16>(v2912)
  t292 = extract<15:8>(v2912)
  t293 = extract<63:56>(v2933)
  t294 = extract<55:48>(v2933)
  t295 = extract<47:40>(v2933)
  t296 = extract<39:32>(v2933)
  t297 = extract<31:24>(v2933)
  t298 = extract<23:16>(v2933)
  t299 = extract<15:8>(v2933)
  t300 = extract<63:56>(v2805)
  t301 = extract<55:48>(v2805)
  t302 = extract<47:40>(v2805)
  t303 = extract<39:32>(v2805)
  t304 = extract<31:24>(v2805)
  t305 = extract<23:16>(v2805)
  t306 = extract<15:8>(v2805)
  t307 = extract<63:56>(v3043)
  t308 = extract<55:48>(v3043)
  t309 = extract<47:40>(v3043)
  t310 = extract<39:32>(v3043)
  t311 = extract<31:24>(v3043)
  t312 = extract<23:16>(v3043)
  t313 = extract<15:8>(v3043)
  t314 = extract<63:56>(v3102)
  t315 = extract<55:48>(v3102)
  t316 = extract<47:40>(v3102)
  t317 = extract<39:32>(v3102)
  t318 = extract<31:24>(v3102)
  t319 = extract<23:16>(v3102)
  t320 = extract<15:8>(v3102)
  t321 = extract<63:56>(v3167)
  t322 = extract<55:48>(v3167)
  t323 = extract<47:40>(v3167)
  t324 = extract<39:32>(v3167)
  t325 = extract<31:24>(v3167)
  t326 = extract<23:16>(v3167)
  t327 = extract<15:8>(v3167)
  t328 = extract<63:56>(v3180)
  t329 = extract<55:48>(v3180)
  t330 = extract<47:40>(v3180)
  t331 = extract<39:32>(v3180)
  t332 = extract<31:24>(v3180)
  t333 = extract<23:16>(v3180)
  t334 = extract<15:8>(v3180)
  t335 = extract<63:56>(v3206)
  t336 = extract<55:48>(v3206)
  t337 = extract<47:40>(v3206)
  t338 = extract<39:32>(v3206)
  t339 = extract<31:24>(v3206)
  t340 = extract<23:16>(v3206)
  t341 = extract<15:8>(v3206)
  t342 = extract<63:56>(v3232)
  t343 = extract<55:48>(v3232)
  t344 = extract<47:40>(v3232)
  t345 = extract<39:32>(v3232)
  t346 = extract<31:24>(v3232)
  t347 = extract<23:16>(v3232)
  t348 = extract<15:8>(v3232)
  t349 = extract<63:56>(v3245)
  t350 = extract<55:48>(v3245)
  t351 = extract<47:40>(v3245)
  t352 = extract<39:32>(v3245)
  t353 = extract<31:24>(v3245)
  t354 = extract<23:16>(v3245)
  t355 = extract<15:8>(v3245)
  t356 = extract<63:56>(v3258)
  t357 = extract<55:48>(v3258)
  t358 = extract<47:40>(v3258)
  t359 = extract<39:32>(v3258)
  t360 = extract<31:24>(v3258)
  t361 = extract<23:16>(v3258)
  t362 = extract<15:8>(v3258)
  t363 = extract<63:56>(v5671)
  t364 = extract<55:48>(v5671)
  t365 = extract<47:40>(v5671)
  t366 = extract<39:32>(v5671)
  t367 = extract<31:24>(v5671)
  t368 = extract<23:16>(v5671)
  t369 = extract<15:8>(v5671)
  t370 = extract<63:56>(v6238)
  t371 = extract<55:48>(v6238)
  t372 = extract<47:40>(v6238)
  t373 = extract<39:32>(v6238)
  t374 = extract<31:24>(v6238)
  t375 = extract<23:16>(v6238)
  t376 = extract<15:8>(v6238)
  t377 = extract<31:0>(v6256)
  t378 = ((v6243 == 1) ? 0x1 : 0x0)
  t379 = extract<63:56>(v6335)
  t380 = extract<55:48>(v6335)
  t381 = extract<47:40>(v6335)
  t382 = extract<39:32>(v6335)
  t383 = extract<31:24>(v6335)
  t384 = extract<23:16>(v6335)
  t385 = extract<15:8>(v6335)
  t386 = ((v6340 == 1) ? 0x1 : 0x0)
  t387 = extract<31:0>(v6353)
  t388 = extract<63:56>(v6422)
  t389 = extract<55:48>(v6422)
  t390 = extract<47:40>(v6422)
  t391 = extract<39:32>(v6422)
  t392 = extract<31:24>(v6422)
  t393 = extract<23:16>(v6422)
  t394 = extract<15:8>(v6422)
  t395 = ((v6427 == 1) ? 0x1 : 0x0)
  t396 = extract<31:0>(v6442)
  t397 = (((v6340 == 1) ? 0x1 : 0x0) & ((v6243 == 1) ? 0x1 : 0x0))
  t398 = zext<?>(v6468)
  t399 = extract<63:56>(v6543)
  t400 = extract<55:48>(v6543)
  t401 = extract<47:40>(v6543)
  t402 = extract<39:32>(v6543)
  t403 = extract<31:24>(v6543)
  t404 = extract<23:16>(v6543)
  t405 = extract<15:8>(v6543)
  t406 = (v6655 - v6599)
  t407 = (extract<31:0>(v6641) + zext<?>(v6664))
  t408 = (v6618 - 0x1)
  t409 = ((v6670 + 0xffffffff) + zext<?>(v6681))
  t410 = (v6687 - extract<31:0>(v6648))
  t411 = extract<63:56>(v6776)
  t412 = extract<55:48>(v6776)
  t413 = extract<47:40>(v6776)
  t414 = extract<39:32>(v6776)
  t415 = extract<31:24>(v6776)
  t416 = extract<23:16>(v6776)
  t417 = extract<15:8>(v6776)
  t418 = extract<63:56>(v6867)
  t419 = extract<55:48>(v6867)
  t420 = extract<47:40>(v6867)
  t421 = extract<39:32>(v6867)
  t422 = extract<31:24>(v6867)
  t423 = extract<23:16>(v6867)
  t424 = extract<15:8>(v6867)
  t425 = extract<31:0>(v6885)
  t426 = ((v6872 == 1) ? 0x1 : 0x0)
  t427 = extract<63:56>(v6973)
  t428 = extract<55:48>(v6973)
  t429 = extract<47:40>(v6973)
  t430 = extract<39:32>(v6973)
  t431 = extract<31:24>(v6973)
  t432 = extract<23:16>(v6973)
  t433 = extract<15:8>(v6973)
  t434 = extract<31:0>(v6991)
  t435 = ((v6978 == 1) ? 0x1 : 0x0)
  t436 = extract<63:56>(v7045)
  t437 = extract<55:48>(v7045)
  t438 = extract<47:40>(v7045)
  t439 = extract<39:32>(v7045)
  t440 = extract<31:24>(v7045)
  t441 = extract<23:16>(v7045)
  t442 = extract<15:8>(v7045)
  t443 = extract<63:56>(v7078)
  t444 = extract<55:48>(v7078)
  t445 = extract<47:40>(v7078)
  t446 = extract<39:32>(v7078)
  t447 = extract<31:24>(v7078)
  t448 = extract<23:16>(v7078)
  t449 = extract<15:8>(v7078)
  t450 = ((v7083 == 1) ? 0x1 : 0x0)
  t451 = extract<31:0>(v7098)
  t452 = (v6993 & extract<31:0>(v7098))
  t453 = extract<63:56>(v7175)
  t454 = extract<55:48>(v7175)
  t455 = extract<47:40>(v7175)
  t456 = extract<39:32>(v7175)
  t457 = extract<31:24>(v7175)
  t458 = extract<23:16>(v7175)
  t459 = extract<15:8>(v7175)
  t460 = extract<63:56>(v7712)
  t461 = extract<55:48>(v7712)
  t462 = extract<47:40>(v7712)
  t463 = extract<39:32>(v7712)
  t464 = extract<31:24>(v7712)
  t465 = extract<23:16>(v7712)
  t466 = extract<15:8>(v7712)
  t467 = extract<63:56>(v7741)
  t468 = extract<55:48>(v7741)
  t469 = extract<47:40>(v7741)
  t470 = extract<39:32>(v7741)
  t471 = extract<31:24>(v7741)
  t472 = extract<23:16>(v7741)
  t473 = extract<15:8>(v7741)
  t474 = (v7732 - v7712)
  t475 = (extract<31:0>(v7741) + zext<?>(v7761))
  t476 = (extract<31:0>(v8802) | 0x1)
  t477 = (v8804 & 0xb1)
  t478 = extract<63:56>(v8202)
  t479 = extract<55:48>(v8202)
  t480 = extract<47:40>(v8202)
  t481 = extract<39:32>(v8202)
  t482 = extract<31:24>(v8202)
  t483 = extract<23:16>(v8202)
  t484 = extract<15:8>(v8202)
  t485 = (0x1 | ((v8836 == 0) ? 0x1 : 0x0))
  t486 = zext<?>(v8895)
  t487 = extract<31:24>(v8896)
  t488 = extract<23:16>(v8896)
  t489 = extract<15:8>(v8896)
  t490 = (v8814 & v8896)
  t491 = (v8982 - v7712)
  t492 = (extract<31:0>(v9027) + zext<?>(v9021))
  t493 = extract<63:56>(v9379)
  t494 = extract<55:48>(v9379)
  t495 = extract<47:40>(v9379)
  t496 = extract<39:32>(v9379)
  t497 = extract<31:24>(v9379)
  t498 = extract<23:16>(v9379)
  t499 = extract<15:8>(v9379)
  t500 = extract<63:56>(v9673)
  t501 = extract<55:48>(v9673)
  t502 = extract<47:40>(v9673)
  t503 = extract<39:32>(v9673)
  t504 = extract<31:24>(v9673)
  t505 = extract<23:16>(v9673)
  t506 = extract<15:8>(v9673)
  t507 = (v9824 & extract<31:0>(v6442))
  t508 = extract<31:0>(v9864)
  t509 = (v9894 - 0x33d474f4)
  t510 = (v9928 & extract<31:0>(v7098))
  t511 = (extract<31:0>(v10035) - 0xbbd13c92)
  t512 = extract<31:0>((v10124 + v10132))
  t513 = (extract<31:0>(v10190) + 0x734d1e00)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fd06bf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810b91b7: mov rbp, rsp
    rbp = v2770;

    // 0x1810b91c1: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1810b91cd: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1810b91d5: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1810b91ef: mov rsi, rcx
    rsi = v2826;

    // 0x1810b920d: sub rdx, r9
    rdx = t1;

    // 0x1810b9210: add rdx, rax
    rdx = t2;

    // 0x1810b921d: add rcx, rdx
    rcx = t3;

    // 0x1810b9231: add rax, r8
    rax = t4;

    // 0x1810b9245: sub rdx, rax
    rdx = t5;

    // 0x1810b924f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1810b9254: add rax, rdx
    rax = t6;

    // 0x1810b9298: mov r11, rsi
    r11 = v3015;

    // 0x1810b92a2: mov rsi, r9
    rsi = v2850;

    // 0x1810b92a9: sub rsi, r8
    rsi = t7;

    // 0x1810b92b0: sub rsi, rax
    rsi = t8;

    // 0x1810b92bd: add rdx, rsi
    rdx = t9;

    // 0x1810b92d8: sub rdi, r8
    rdi = t10;

    // 0x1810b92df: mov r8, rdi
    r8 = v3102;

    // 0x1810b92e2: sub r8, rsi
    r8 = t11;

    // 0x1810b92ef: add rdi, r8
    rdi = t12;

    // 0x1810b92f2: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1810b92fd: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1810b9309: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x1810b9312: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x1810b932d: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x1810b9339: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1810b9345: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1810b9354: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x1810b9363: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1810b9372: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1810b9398: mov rcx, r10
    rcx = v3297;

    // 0x1810b939f: mov r8, r10
    r8 = v3297;

    // 0x1810b93b8: sub r9, r10
    r9 = v3331;

    // 0x1810b93d3: mov r8, r10
    r8 = v3297;

    // 0x1810b93eb: mov r9, r8
    r9 = v3402;

    // 0x1810b93ee: mov r13, r8
    r13 = v3402;

    // 0x1810b93f1: xor r9, r11
    r9 = v3427;

    // 0x1810b93f8: mov rcx, r9
    rcx = v3440;

    // 0x1810b93ff: mov r8, r9
    r8 = v3440;

    // 0x1810b9416: mov r15, r13
    r15 = v3431;

    // 0x1810b9419: xor r15, r14
    r15 = v3476;

    // 0x1810b9420: mov rcx, r15
    rcx = v3487;

    // 0x1810b9427: mov r9, r15
    r9 = v3487;

    // 0x1810b9449: mov r14, r13
    r14 = v3431;

    // 0x1810b944c: xor r14, r11
    r14 = v3538;

    // 0x1810b9453: mov rcx, r14
    rcx = v3549;

    // 0x1810b945a: mov r15, r14
    r15 = v3549;

    // 0x1810b9495: mov r14, r13
    r14 = v3431;

    // 0x1810b9498: xor r14, r11
    r14 = v3621;

    // 0x1810b949f: mov rcx, r14
    rcx = v3632;

    // 0x1810b94a6: mov r15, r14
    r15 = v3632;

    // 0x1810b94d2: mov r8, qword ptr [rbp - 0x10]
    r8 = v2807;

    // 0x1810b94e7: sub rsi, rdx
    rsi = v3740;

    // 0x1810b9503: imul rdi, rcx
    rdi = v3133;

    // 0x1810b9507: add r8, rdi
    r8 = t13;

    // 0x1810b950a: add rax, qword ptr [rbp - 0x18]
    rax = t14;

    // 0x1810b950e: add rax, rdx
    rax = v3798;

    // 0x1810b9519: add rax, r8
    rax = v3806;

    // 0x1810b9538: sub rax, rdx
    rax = v3841;

    // 0x1810b9543: add rax, rdx
    rax = v3828;

    // 0x1810b9546: mov r9, rax
    r9 = v3855;

    // 0x1810b954d: mov rax, rdx
    rax = v3828;

    // 0x1810b9567: add rcx, rdx
    rcx = v3887;

    // 0x1810b9585: mov r10, rdx
    r10 = v3945;

    // 0x1810b9592: mov r15, r13
    r15 = v3431;

    // 0x1810b9598: mov rax, r12
    rax = v3958;

    // 0x1810b959f: mov rcx, rax
    rcx = v3967;

    // 0x1810b95af: mov r8, rdx
    r8 = v3978;

    // 0x1810b95b2: add rax, rax
    rax = v3967;

    // 0x1810b95b5: mov r11, rcx
    r11 = v3974;

    // 0x1810b95bc: sub rdx, rax
    rdx = v3978;

    // 0x1810b95c8: mov rax, rdi
    rax = v4018;

    // 0x1810b95cf: mov rcx, rax
    rcx = v4027;

    // 0x1810b95d2: sub rax, rdi
    rax = v4027;

    // 0x1810b95d5: sub rax, rdi
    rax = v4036;

    // 0x1810b95dc: sub r10, r9
    r10 = v3952;

    // 0x1810b95e3: sub rcx, rdi
    rcx = v4034;

    // 0x1810b95e6: sub r8, r11
    r8 = v3985;

    // 0x1810b95e9: mov r14, r13
    r14 = v3431;

    // 0x1810b95fe: mov r10, r8
    r10 = v4096;

    // 0x1810b9605: mov r13, rcx
    r13 = v4088;

    // 0x1810b960c: mov r9, rdx
    r9 = v4008;

    // 0x1810b9617: add rdx, rax
    rdx = v4044;

    // 0x1810b9624: mov rsi, rdx
    rsi = v4165;

    // 0x1810b963b: add r8, rcx
    r8 = v4088;

    // 0x1810b9642: add rcx, rdx
    rcx = v4165;

    // 0x1810b9645: add r8, rbx
    r8 = v4184;

    // 0x1810b9648: add r13, r10
    r13 = v4133;

    // 0x1810b964b: add r13, r8
    r13 = v4228;

    // 0x1810b964e: add r13, r9
    r13 = v4151;

    // 0x1810b965c: sub r13, r15
    r13 = v4252;

    // 0x1810b9663: sub r13, rax
    r13 = v4274;

    // 0x1810b9684: add rcx, r13
    rcx = v4319;

    // 0x1810b969b: mov rsi, rdx
    rsi = v4326;

    // 0x1810b96b8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3974;

    // 0x1810b96c0: or rcx, rdi
    rcx = v4401;

    // 0x1810b9707: mov rax, rdi
    rax = v4473;

    // 0x1810b973a: mov r8, rdx
    r8 = v4326;

    // 0x1810b973d: xor r8, rax
    r8 = v4620;

    // 0x1810b9744: mov rcx, r8
    rcx = v4631;

    // 0x1810b974b: mov r14, r8
    r14 = v4631;

    // 0x1810b9762: mov r10, rdx
    r10 = v4326;

    // 0x1810b9765: xor r10, r9
    r10 = v4667;

    // 0x1810b976c: mov rcx, r10
    rcx = v4678;

    // 0x1810b9773: mov r8, r10
    r8 = v4678;

    // 0x1810b9795: mov r9, rdx
    r9 = v4326;

    // 0x1810b9798: xor r9, rax
    r9 = v4729;

    // 0x1810b979f: mov rcx, r9
    rcx = v4740;

    // 0x1810b97a6: mov r10, r9
    r10 = v4740;

    // 0x1810b97e1: xor rdx, r8
    rdx = v4812;

    // 0x1810b97e8: mov rcx, rdx
    rcx = v4821;

    // 0x1810b97ef: mov r9, rdx
    r9 = v4821;

    // 0x1810b982b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3773;

    // 0x1810b9840: mov r9, qword ptr [rbp - 0x88]
    r9 = v2826;

    // 0x1810b984b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3855;

    // 0x1810b9866: mov rsi, r8
    rsi = v4955;

    // 0x1810b9880: or rcx, rsi
    rcx = v4970;

    // 0x1810b9885: mov rsi, r8
    rsi = v4955;

    // 0x1810b98a7: or rcx, rax
    rcx = v5081;

    // 0x1810b98b4: mov r10, qword ptr [rbp - 0x10]
    r10 = v2807;

    // 0x1810b98bb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3102;

    // 0x1810b98bf: sub rsi, rax
    rsi = t15;

    // 0x1810b98cc: add r8, rsi
    r8 = t16;

    // 0x1810b98cf: imul r8, rdx
    r8 = v5118;

    // 0x1810b98dd: add rsi, r8
    rsi = t17;

    // 0x1810b98e7: mov rbx, r11
    rbx = v5140;

    // 0x1810b98ed: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3015;

    // 0x1810b98f8: add rax, qword ptr [rbp - 0x18]
    rax = t18;

    // 0x1810b98fc: sub rax, rcx
    rax = t19;

    // 0x1810b98ff: sub rax, rbx
    rax = v5166;

    // 0x1810b9902: add rsi, rax
    rsi = t20;

    // 0x1810b9912: mov r10, qword ptr [rbp - 8]
    r10 = v3219;

    // 0x1810b9919: mov rax, r11
    rax = v5201;

    // 0x1810b9933: add r14, r8
    r14 = v5233;

    // 0x1810b993e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3828;

    // 0x1810b9949: mov r14, rdx
    r14 = v5264;

    // 0x1810b9986: or r15, r12
    r15 = v5341;

    // 0x1810b998c: mov r12, rdx
    r12 = v5264;

    // 0x1810b99bc: lea rcx, [rbx + rcx]
    rcx = v5088;

    // 0x1810b99ec: or r15, rax
    r15 = v5508;

    // 0x1810b99f9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2807;

    // 0x1810b9a00: mov rax, r11
    rax = v5201;

    // 0x1810b9a13: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3015;

    // 0x1810b9a1e: mov rdi, qword ptr [rbp - 8]
    rdi = v3219;

    // 0x1810b9a25: add r14, rcx
    r14 = v5561;

    // 0x1810b9a48: mov rcx, rdx
    rcx = v5553;

    // 0x1810b9a4f: add r13, rax
    r13 = v5604;

    // 0x1810b9a5f: mov rdx, rsi
    rdx = v5524;

    // 0x1810b9a62: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3043;

    // 0x1810b9a66: sub rsi, rdi
    rsi = t21;

    // 0x1810b9a73: add rax, rsi
    rax = t22;

    // 0x1810b9a7a: mov r12, rcx
    r12 = v5612;

    // 0x1810b9a7d: add rdi, qword ptr [rbp - 0x18]
    rdi = t23;

    // 0x1810b9a81: add rdi, rax
    rdi = v5663;

    // 0x1810b9a95: mov r8, r10
    r8 = v5454;

    // 0x1810b9a98: xor r8, rdi
    r8 = v5690;

    // 0x1810b9a9f: mov rcx, r8
    rcx = v5701;

    // 0x1810b9aa6: mov rsi, r8
    rsi = v5701;

    // 0x1810b9aba: mov r9, r10
    r9 = v5454;

    // 0x1810b9abd: mov r11, r10
    r11 = v5454;

    // 0x1810b9ac0: xor r9, rax
    r9 = v5730;

    // 0x1810b9ac7: mov rcx, r9
    rcx = v5743;

    // 0x1810b9ace: mov r10, r9
    r10 = v5743;

    // 0x1810b9af0: mov r8, r11
    r8 = v5734;

    // 0x1810b9af3: xor r8, rax
    r8 = v5794;

    // 0x1810b9afa: mov rcx, r8
    rcx = v5805;

    // 0x1810b9b01: mov rdi, r8
    rdi = v5805;

    // 0x1810b9b08: shr rdi, cl
    rdi = v5820;

    // 0x1810b9b1f: mov r8, r11
    r8 = v5734;

    // 0x1810b9b26: xor r8, rax
    r8 = v5852;

    // 0x1810b9b2d: mov rcx, r8
    rcx = v5874;

    // 0x1810b9b34: mov r9, r8
    r9 = v5874;

    // 0x1810b9b8b: mov r8, r11
    r8 = v5734;

    // 0x1810b9b8e: xor r8, rax
    r8 = v5983;

    // 0x1810b9b95: mov rcx, r8
    rcx = v5994;

    // 0x1810b9b9c: mov r9, r8
    r9 = v5994;

    // 0x1810b9bc2: mov r8, rcx
    r8 = v6058;

    // 0x1810b9bcf: mov r11, qword ptr [rbp - 0x60]
    r11 = v3167;

    // 0x1810b9bd3: mov rsi, r11
    rsi = v6064;

    // 0x1810b9bd6: xor rsi, rax
    rsi = t24;

    // 0x1810b9bd9: imul rsi, rax
    rsi = t25;

    // 0x1810b9bdd: mov rcx, rsi
    rcx = v6075;

    // 0x1810b9be0: shr rcx, 0x3c
    rcx = t26;

    // 0x1810b9be4: mov r9, rsi
    r9 = v6075;

    // 0x1810b9be7: shr r9, 0x20
    r9 = t27;

    // 0x1810b9beb: shr r9, cl
    r9 = t28;

    // 0x1810b9bf5: xor r9, rsi
    r9 = t29;

    // 0x1810b9bf8: imul r9, rax
    r9 = t30;

    // 0x1810b9c06: mov rsi, r11
    rsi = v6064;

    // 0x1810b9c09: xor rsi, rax
    rsi = t31;

    // 0x1810b9c0c: imul rsi, rax
    rsi = t32;

    // 0x1810b9c10: mov rcx, rsi
    rcx = v6144;

    // 0x1810b9c13: shr rcx, 0x3c
    rcx = t33;

    // 0x1810b9c17: mov r10, rsi
    r10 = v6144;

    // 0x1810b9c1a: shr r10, 0x20
    r10 = t34;

    // 0x1810b9c1e: shr r10, cl
    r10 = t35;

    // 0x1810b9c21: xor r10, rsi
    r10 = t36;

    // 0x1810b9c24: imul r10, rax
    r10 = t37;

    // 0x1810b9c3f: sub r8, rdi
    r8 = v6208;

    // 0x1810b9c46: xor r10, r9
    r10 = t38;

    // 0x1810b9c55: xor rcx, r10
    rcx = t39;

    // 0x1810b9c5f: sete al
    rax = t40;

    // 0x1810b9c62: mov ebx, eax
    rbx = t41;

    // 0x1810b9c74: mov rsi, r11
    rsi = v6064;

    // 0x1810b9c77: xor rsi, rax
    rsi = t42;

    // 0x1810b9c7a: imul rsi, rax
    rsi = t43;

    // 0x1810b9c7e: mov rcx, rsi
    rcx = v6279;

    // 0x1810b9c81: shr rcx, 0x3c
    rcx = t44;

    // 0x1810b9c85: mov r10, rsi
    r10 = v6279;

    // 0x1810b9c88: shr r10, 0x20
    r10 = t45;

    // 0x1810b9c8c: shr r10, cl
    r10 = t46;

    // 0x1810b9c8f: xor r10, rsi
    r10 = t47;

    // 0x1810b9c92: imul r10, rax
    r10 = t48;

    // 0x1810b9c96: xor r10, r9
    r10 = t49;

    // 0x1810b9ca5: xor rcx, r10
    rcx = t50;

    // 0x1810b9caf: sete dl
    rdx = t51;

    // 0x1810b9cc2: mov rsi, r11
    rsi = v6064;

    // 0x1810b9cc5: xor rsi, rax
    rsi = t52;

    // 0x1810b9cc8: imul rsi, rax
    rsi = t53;

    // 0x1810b9ccc: mov rcx, rsi
    rcx = v6373;

    // 0x1810b9ccf: shr rcx, 0x3c
    rcx = t54;

    // 0x1810b9cd3: mov r10, rsi
    r10 = v6373;

    // 0x1810b9cd6: shr r10, 0x20
    r10 = t55;

    // 0x1810b9cda: shr r10, cl
    r10 = t56;

    // 0x1810b9cdd: xor r10, rsi
    r10 = t57;

    // 0x1810b9ce0: imul r10, rax
    r10 = t58;

    // 0x1810b9ce4: xor r10, r9
    r10 = t59;

    // 0x1810b9cf1: xor rax, r10
    rax = t60;

    // 0x1810b9d00: sete cl
    rcx = t61;

    // 0x1810b9d09: mov eax, edx
    rax = t62;

    // 0x1810b9d0b: and al, bl
    rax = t63;

    // 0x1810b9d10: movzx eax, al
    rax = t64;

    // 0x1810b9d15: mov r10, rcx
    r10 = v6472;

    // 0x1810b9d26: mov rsi, r11
    rsi = v6064;

    // 0x1810b9d29: xor rsi, rax
    rsi = t65;

    // 0x1810b9d2c: imul rsi, rax
    rsi = t66;

    // 0x1810b9d30: mov rcx, rsi
    rcx = v6503;

    // 0x1810b9d33: shr rcx, 0x3c
    rcx = t67;

    // 0x1810b9d37: mov rdx, rsi
    rdx = v6503;

    // 0x1810b9d3a: shr rdx, 0x20
    rdx = t68;

    // 0x1810b9d3e: shr rdx, cl
    rdx = t69;

    // 0x1810b9d41: xor rdx, rsi
    rdx = t70;

    // 0x1810b9d44: imul rdx, rax
    rdx = t71;

    // 0x1810b9d48: xor rdx, r9
    rdx = t72;

    // 0x1810b9d52: add r8, rdi
    r8 = v6184;

    // 0x1810b9d55: mov rax, rdx
    rax = v6543;

    // 0x1810b9d58: sub rax, r8
    rax = v6569;

    // 0x1810b9d65: add rdi, rax
    rdi = t73;

    // 0x1810b9d76: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3180;

    // 0x1810b9d7a: mov rax, rdx
    rax = v6595;

    // 0x1810b9d7d: and rax, rsi
    rax = t74;

    // 0x1810b9d80: mov r9, r11
    r9 = v6064;

    // 0x1810b9d83: mov rcx, r11
    rcx = v6064;

    // 0x1810b9d86: neg rcx
    rcx = t75;

    // 0x1810b9d89: and rcx, rsi
    rcx = t76;

    // 0x1810b9d8c: mov r11, rsi
    r11 = v6593;

    // 0x1810b9d8f: mov rsi, rdx
    rsi = v6595;

    // 0x1810b9d92: sub rsi, r9
    rsi = t77;

    // 0x1810b9d95: mov r10, r9
    r10 = v6606;

    // 0x1810b9d98: mov r9, rdx
    r9 = v6595;

    // 0x1810b9d9b: shr r9, 0x22
    r9 = t78;

    // 0x1810b9d9f: shr r10, 0x22
    r10 = t79;

    // 0x1810b9da3: and rsi, r11
    rsi = t80;

    // 0x1810b9da9: adc r9d, 0
    r9 = t81;

    // 0x1810b9db1: adc r9d, -1
    r9 = t82;

    // 0x1810b9dbf: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5241;

    // 0x1810b9dc7: sub r9d, r10d
    r9 = t83;

    // 0x1810b9dca: shl r9, 0x22
    r9 = t84;

    // 0x1810b9dce: or r9, rsi
    r9 = t85;

    // 0x1810b9ddb: mov rsi, r9
    rsi = v6727;

    // 0x1810b9dde: xor rsi, rdx
    rsi = t86;

    // 0x1810b9de1: imul rsi, rdx
    rsi = t87;

    // 0x1810b9de5: mov rcx, rsi
    rcx = v6745;

    // 0x1810b9de8: shr rcx, 0x3c
    rcx = t88;

    // 0x1810b9dec: mov rax, rsi
    rax = v6745;

    // 0x1810b9def: shr rax, 0x20
    rax = t89;

    // 0x1810b9df3: shr rax, cl
    rax = t90;

    // 0x1810b9e00: mov r10, qword ptr [rbp - 0x68]
    r10 = v2792;

    // 0x1810b9e08: xor rax, rsi
    rax = t91;

    // 0x1810b9e0b: imul rax, rdx
    rax = t92;

    // 0x1810b9e19: mov rsi, r9
    rsi = v6727;

    // 0x1810b9e1c: xor rsi, rdx
    rsi = t93;

    // 0x1810b9e1f: imul rsi, rdx
    rsi = t94;

    // 0x1810b9e23: mov rcx, rsi
    rcx = v6811;

    // 0x1810b9e26: shr rcx, 0x3c
    rcx = t95;

    // 0x1810b9e2a: mov r10, rsi
    r10 = v6811;

    // 0x1810b9e2d: shr r10, 0x20
    r10 = t96;

    // 0x1810b9e31: shr r10, cl
    r10 = t97;

    // 0x1810b9e34: xor r10, rsi
    r10 = t98;

    // 0x1810b9e37: imul r10, rdx
    r10 = t99;

    // 0x1810b9e3b: xor r10, rax
    r10 = t100;

    // 0x1810b9e4a: xor rdx, r10
    rdx = t101;

    // 0x1810b9e54: sete cl
    rcx = t102;

    // 0x1810b9e57: mov ebx, ecx
    rbx = t103;

    // 0x1810b9e69: mov rsi, r9
    rsi = v6727;

    // 0x1810b9e6c: xor rsi, rdx
    rsi = t104;

    // 0x1810b9e6f: imul rsi, rdx
    rsi = t105;

    // 0x1810b9e73: mov rcx, rsi
    rcx = v6908;

    // 0x1810b9e76: shr rcx, 0x3c
    rcx = t106;

    // 0x1810b9e7a: mov r10, rsi
    r10 = v6908;

    // 0x1810b9e7d: shr r10, 0x20
    r10 = t107;

    // 0x1810b9e81: shr r10, cl
    r10 = t108;

    // 0x1810b9e84: xor r10, rsi
    r10 = t109;

    // 0x1810b9e87: imul r10, rdx
    r10 = t110;

    // 0x1810b9e8b: mov esi, ebx
    rsi = t103;

    // 0x1810b9e90: xor r10, rax
    r10 = t111;

    // 0x1810b9e9f: xor rdx, r10
    rdx = t112;

    // 0x1810b9ea9: sete cl
    rcx = t113;

    // 0x1810b9eac: mov r14d, ecx
    r14 = t114;

    // 0x1810b9ebf: mov r10, r9
    r10 = v6727;

    // 0x1810b9ec2: xor r10, rdx
    r10 = t115;

    // 0x1810b9ec5: imul r10, rdx
    r10 = t116;

    // 0x1810b9ec9: mov rcx, r10
    rcx = v7014;

    // 0x1810b9ecc: shr rcx, 0x3c
    rcx = t117;

    // 0x1810b9ed0: mov r11, r10
    r11 = v7014;

    // 0x1810b9ed3: shr r11, 0x20
    r11 = t118;

    // 0x1810b9ed7: shr r11, cl
    r11 = t119;

    // 0x1810b9ee4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3206;

    // 0x1810b9eec: xor r11, r10
    r11 = t120;

    // 0x1810b9eef: imul r11, rdx
    r11 = t121;

    // 0x1810b9ef3: xor r11, rax
    r11 = t122;

    // 0x1810b9f00: xor rcx, r11
    rcx = t123;

    // 0x1810b9f0f: sete cl
    rcx = t124;

    // 0x1810b9f18: mov edx, r14d
    rdx = t114;

    // 0x1810b9f1b: and edx, ecx
    rdx = t125;

    // 0x1810b9f1f: mov r10, rdx
    r10 = v7117;

    // 0x1810b9f2c: xor r9, rdx
    r9 = t126;

    // 0x1810b9f2f: imul r9, rdx
    r9 = t127;

    // 0x1810b9f33: mov rcx, r9
    rcx = v7135;

    // 0x1810b9f36: shr rcx, 0x3c
    rcx = t128;

    // 0x1810b9f3a: mov rsi, r9
    rsi = v7135;

    // 0x1810b9f3d: shr rsi, 0x20
    rsi = t129;

    // 0x1810b9f41: shr rsi, cl
    rsi = t130;

    // 0x1810b9f44: xor rsi, r9
    rsi = t131;

    // 0x1810b9f47: imul rsi, rdx
    rsi = t132;

    // 0x1810b9f4b: xor rsi, rax
    rsi = t133;

    // 0x1810b9f55: add rdi, r8
    rdi = v6561;

    // 0x1810b9f58: mov rcx, rsi
    rcx = v7175;

    // 0x1810b9f5b: sub rcx, rdi
    rcx = v7201;

    // 0x1810b9f68: add rax, rcx
    rax = t134;

    // 0x1810b9f6f: mov r12, r10
    r12 = v7124;

    // 0x1810b9f80: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3271;

    // 0x1810b9f87: mov r8, r9
    r8 = v7240;

    // 0x1810b9f8a: xor r8, rdx
    r8 = v7238;

    // 0x1810b9f91: mov rcx, r8
    rcx = v7251;

    // 0x1810b9f98: mov rsi, r8
    rsi = v7251;

    // 0x1810b9fa2: add rax, rdi
    rax = v7193;

    // 0x1810b9fb6: mov rdi, r9
    rdi = v7240;

    // 0x1810b9fb9: mov r10, r9
    r10 = v7240;

    // 0x1810b9fbc: xor rdi, rdx
    rdi = v7299;

    // 0x1810b9fc3: mov rcx, rdi
    rcx = v7312;

    // 0x1810b9fca: mov r8, rdi
    r8 = v7312;

    // 0x1810b9ff5: xor r9, rdx
    r9 = v7368;

    // 0x1810b9ffc: mov rcx, r9
    rcx = v7377;

    // 0x1810ba003: mov r8, r9
    r8 = v7377;

    // 0x1810ba00a: shr r8, cl
    r8 = v7392;

    // 0x1810ba021: mov r9, r10
    r9 = v7303;

    // 0x1810ba024: xor r9, rdx
    r9 = v7424;

    // 0x1810ba02b: mov rcx, r9
    rcx = v7435;

    // 0x1810ba032: mov r10, r9
    r10 = v7435;

    // 0x1810ba06d: sub rcx, rax
    rcx = v7507;

    // 0x1810ba070: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2807;

    // 0x1810ba076: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2826;

    // 0x1810ba08e: mov rdi, rsi
    rdi = v7521;

    // 0x1810ba095: mov rsi, rdx
    rsi = v7548;

    // 0x1810ba098: mov r13, rdx
    r13 = v7548;

    // 0x1810ba0a2: or rsi, r8
    rsi = v7557;

    // 0x1810ba0a9: mov r14, r8
    r14 = v7557;

    // 0x1810ba0c1: sub rsi, rax
    rsi = v7609;

    // 0x1810ba0c4: sub rsi, rcx
    rsi = v7611;

    // 0x1810ba0c7: add rax, qword ptr [rbp - 0xf0]
    rax = v3141;

    // 0x1810ba0ce: add rax, rcx
    rax = v7627;

    // 0x1810ba0de: mov rax, qword ptr [rbp - 0xa8]
    rax = v3773;

    // 0x1810ba0f3: add rcx, rsi
    rcx = v7645;

    // 0x1810ba0fa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6104;

    // 0x1810ba0fe: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2933;

    // 0x1810ba106: mov r8, qword ptr [rbp - 0x18]
    r8 = v2805;

    // 0x1810ba10a: mov rdi, r8
    rdi = v7706;

    // 0x1810ba117: and rdi, rdx
    rdi = t135;

    // 0x1810ba121: lea rax, [r8 + 0x91c]
    rax = t136;

    // 0x1810ba128: and rax, rdx
    rax = t137;

    // 0x1810ba12b: mov rdx, r8
    rdx = v7706;

    // 0x1810ba12e: shr rdx, 0x22
    rdx = t138;

    // 0x1810ba13c: adc edx, 0
    rdx = t139;

    // 0x1810ba13f: shl rdx, 0x22
    rdx = t140;

    // 0x1810ba143: or rdx, rax
    rdx = t141;

    // 0x1810ba150: imul r15, rdx
    r15 = t142;

    // 0x1810ba154: mov rbx, qword ptr [rbp - 0x188]
    rbx = v2912;

    // 0x1810ba15b: add r15, rbx
    r15 = t143;

    // 0x1810ba15e: sub r15, rcx
    r15 = v7798;

    // 0x1810ba16a: sub rsi, rdi
    rsi = v7700;

    // 0x1810ba16d: or r12, qword ptr [rbp - 8]
    r12 = v6472;

    // 0x1810ba175: mov r8, rsi
    r8 = v7820;

    // 0x1810ba185: mov rax, r9
    rax = v7852;

    // 0x1810ba188: or rax, rdx
    rax = v7854;

    // 0x1810ba18e: add rax, r9
    rax = v7865;

    // 0x1810ba197: lea r10, [r9 + rdx]
    r10 = v7854;

    // 0x1810ba1bd: add rax, rbx
    rax = v7796;

    // 0x1810ba1c0: add rax, r12
    rax = v7940;

    // 0x1810ba1c3: sub rax, rcx
    rax = v7948;

    // 0x1810ba1c6: sub rax, r15
    rax = v7956;

    // 0x1810ba1c9: sub rax, r8
    rax = v7964;

    // 0x1810ba1d7: mov r10, r9
    r10 = v7984;

    // 0x1810ba1da: or r10, rdx
    r10 = v7854;

    // 0x1810ba1e0: lea r12, [r9 + r10]
    r12 = v7995;

    // 0x1810ba1eb: add r9, rdx
    r9 = v7854;

    // 0x1810ba209: mov r9, qword ptr [rbp - 0x130]
    r9 = v5671;

    // 0x1810ba217: mov r9, r11
    r9 = v7931;

    // 0x1810ba21a: add r12, rbx
    r12 = v7796;

    // 0x1810ba221: add r12, r10
    r12 = v8069;

    // 0x1810ba224: sub r12, rcx
    r12 = v8084;

    // 0x1810ba227: sub r12, r15
    r12 = v8092;

    // 0x1810ba22a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2891;

    // 0x1810ba231: add rdx, rdi
    rdx = v8108;

    // 0x1810ba234: sub r12, r8
    r12 = v8100;

    // 0x1810ba237: mov rcx, rsi
    rcx = v7820;

    // 0x1810ba23a: sub rcx, r8
    rcx = v8126;

    // 0x1810ba23d: add rdx, r8
    rdx = v8110;

    // 0x1810ba240: sub r12, rax
    r12 = v8118;

    // 0x1810ba243: sub rcx, rax
    rcx = v8128;

    // 0x1810ba246: add rdx, rax
    rdx = v8136;

    // 0x1810ba24d: sub rcx, r12
    rcx = v8152;

    // 0x1810ba250: add rdx, r12
    rdx = v8160;

    // 0x1810ba25d: add r13, rdx
    r13 = t144;

    // 0x1810ba265: add r13, rcx
    r13 = v8190;

    // 0x1810ba272: mov r8, qword ptr [rbp - 0x58]
    r8 = v5734;

    // 0x1810ba295: lea rdi, [r8 + r12]
    rdi = v8243;

    // 0x1810ba299: mov rsi, rdi
    rsi = v8245;

    // 0x1810ba29c: sub rdi, rax
    rdi = v8245;

    // 0x1810ba2ad: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3167;

    // 0x1810ba2b1: sub rcx, rdx
    rcx = t145;

    // 0x1810ba2be: add rcx, rax
    rcx = t146;

    // 0x1810ba2c1: mov rax, qword ptr [rbp - 8]
    rax = v6472;

    // 0x1810ba2c5: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6190;

    // 0x1810ba2c9: or rax, rbx
    rax = v8288;

    // 0x1810ba2d0: mov r10, rax
    r10 = v8290;

    // 0x1810ba2d3: or r10, qword ptr [rbp - 0x20]
    r10 = v7124;

    // 0x1810ba2db: mov r11, qword ptr [rbp - 0x28]
    r11 = v6104;

    // 0x1810ba2df: or r10, r11
    r10 = v8328;

    // 0x1810ba2e9: mov r15, r8
    r15 = v8212;

    // 0x1810ba2f0: mov rax, r8
    rax = v8212;

    // 0x1810ba306: mov r8, r9
    r8 = v8067;

    // 0x1810ba327: add rdx, r10
    rdx = v8259;

    // 0x1810ba330: sub rcx, r10
    rcx = v8278;

    // 0x1810ba338: sub rcx, r15
    rcx = v8463;

    // 0x1810ba33b: add r15, rdx
    r15 = v8439;

    // 0x1810ba34b: mov r9, qword ptr [rbp - 0x30]
    r9 = v7662;

    // 0x1810ba353: add rax, rcx
    rax = v8493;

    // 0x1810ba356: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3180;

    // 0x1810ba35a: sub rdx, r14
    rdx = v8515;

    // 0x1810ba35d: mov rcx, r11
    rcx = v8328;

    // 0x1810ba364: mov r11, rdx
    r11 = v8517;

    // 0x1810ba367: add r14, rcx
    r14 = v8527;

    // 0x1810ba36a: sub r11, rcx
    r11 = v8531;

    // 0x1810ba377: sub rcx, r14
    rcx = v8549;

    // 0x1810ba37a: mov r10, rbx
    r10 = v8288;

    // 0x1810ba381: add r14, rcx
    r14 = v8561;

    // 0x1810ba384: sub r11, rcx
    r11 = v8541;

    // 0x1810ba387: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4475;

    // 0x1810ba38e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4425;

    // 0x1810ba392: add rcx, rdx
    rcx = v8583;

    // 0x1810ba39c: mov rdi, r11
    rdi = v8573;

    // 0x1810ba3ab: mov r12, qword ptr [rbp - 0x168]
    r12 = v4543;

    // 0x1810ba3ba: or r12, rcx
    r12 = v8601;

    // 0x1810ba3bd: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4569;

    // 0x1810ba3c8: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4523;

    // 0x1810ba3cf: sub rsi, r14
    rsi = v8655;

    // 0x1810ba3d2: add rsi, rcx
    rsi = v8657;

    // 0x1810ba3d5: mov rcx, r12
    rcx = v8639;

    // 0x1810ba3d8: sub rcx, r14
    rcx = v8673;

    // 0x1810ba3db: sub rcx, rdi
    rcx = v8675;

    // 0x1810ba3de: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7557;

    // 0x1810ba3e9: sub rsi, rdi
    rsi = v8665;

    // 0x1810ba3f0: sub rsi, rcx
    rsi = v8697;

    // 0x1810ba3f7: mov rdi, r11
    rdi = v8573;

    // 0x1810ba3fa: sub rdi, rdx
    rdi = v8717;

    // 0x1810ba3fd: mov r11, qword ptr [rbp - 0xd8]
    r11 = v7548;

    // 0x1810ba408: add rcx, rsi
    rcx = v8729;

    // 0x1810ba40b: sub rdi, rsi
    rdi = v8719;

    // 0x1810ba412: add rdi, rcx
    rdi = v8733;

    // 0x1810ba415: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6422;

    // 0x1810ba41c: or rsi, qword ptr [rbp - 0x140]
    rsi = t147;

    // 0x1810ba423: or r9, r8
    r9 = v8691;

    // 0x1810ba42c: mov r8, qword ptr [rbp - 0x98]
    r8 = v8221;

    // 0x1810ba438: or rsi, qword ptr [rbp - 0x138]
    rsi = t148;

    // 0x1810ba43f: setne dl
    rdx = t149;

    // 0x1810ba442: or edx, ecx
    rdx = t150;

    // 0x1810ba446: and edx, r8d
    rdx = t151;

    // 0x1810ba449: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7078;

    // 0x1810ba450: or rcx, qword ptr [rbp - 0x120]
    rcx = t152;

    // 0x1810ba457: or rcx, qword ptr [rbp - 0x118]
    rcx = t153;

    // 0x1810ba45e: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2673;

    // 0x1810ba465: mov r8, qword ptr [rbp - 0x68]
    r8 = v7679;

    // 0x1810ba47b: setne al
    rax = t154;

    // 0x1810ba47e: or sil, al
    rsi = t155;

    // 0x1810ba481: movzx eax, sil
    rax = t156;

    // 0x1810ba488: and edx, eax
    rdx = t157;

    // 0x1810ba48a: or r9, r11
    r9 = v8727;

    // 0x1810ba491: or rdx, r9
    rdx = v8907;

    // 0x1810ba49e: imul rax, rdx
    rax = t158;

    // 0x1810ba4ac: add rcx, rax
    rcx = t159;

    // 0x1810ba4be: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2805;

    // 0x1810ba4c2: add rsi, 0x93f
    rsi = t160;

    // 0x1810ba4d3: and rsi, rax
    rsi = t161;

    // 0x1810ba4d6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2807;

    // 0x1810ba4e2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3828;

    // 0x1810ba4e9: mov rax, r9
    rax = v9008;

    // 0x1810ba4f6: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7741;

    // 0x1810ba4fd: adc ecx, 0
    rcx = t162;

    // 0x1810ba500: shl rcx, 0x22
    rcx = t163;

    // 0x1810ba504: or rcx, rsi
    rcx = t164;

    // 0x1810ba511: imul r8, rcx
    r8 = t165;

    // 0x1810ba515: sub r8, rax
    r8 = v9054;

    // 0x1810ba51c: add r8, rax
    r8 = v9012;

    // 0x1810ba529: mov rcx, rdx
    rcx = v8989;

    // 0x1810ba52f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5734;

    // 0x1810ba533: sub rax, rsi
    rax = v9082;

    // 0x1810ba547: add rdx, rsi
    rdx = v9089;

    // 0x1810ba54a: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3232;

    // 0x1810ba551: sub rdi, r8
    rdi = v9121;

    // 0x1810ba55a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4955;

    // 0x1810ba56b: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3271;

    // 0x1810ba576: sub r15, rdx
    r15 = v9159;

    // 0x1810ba579: mov r13, qword ptr [rbp - 0x50]
    r13 = v7828;

    // 0x1810ba585: sub rsi, r8
    rsi = v9148;

    // 0x1810ba588: sub rsi, r13
    rsi = v9181;

    // 0x1810ba58e: mov rax, qword ptr [rbp - 0xd0]
    rax = v7557;

    // 0x1810ba599: sub r9, r8
    r9 = v9197;

    // 0x1810ba59c: sub r9, r13
    r9 = v9210;

    // 0x1810ba5a3: sub r9, rsi
    r9 = v9218;

    // 0x1810ba5aa: sub rdi, rcx
    rdi = v9123;

    // 0x1810ba5b1: add rsi, r9
    rsi = v9246;

    // 0x1810ba5b4: sub rdi, r9
    rdi = v9238;

    // 0x1810ba5b7: mov r11, qword ptr [rbp - 0x30]
    r11 = v7662;

    // 0x1810ba5bf: add rdi, rsi
    rdi = v9250;

    // 0x1810ba5c9: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3245;

    // 0x1810ba5d0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8310;

    // 0x1810ba5e6: mov r8, rsi
    r8 = v9295;

    // 0x1810ba5f7: add rcx, rdi
    rcx = v9291;

    // 0x1810ba5fa: sub rsi, rdi
    rsi = t166;

    // 0x1810ba60e: add rdi, rsi
    rdi = v9321;

    // 0x1810ba611: add r8, rsi
    r8 = v9321;

    // 0x1810ba614: mov r10, qword ptr [rbp - 0x48]
    r10 = v7574;

    // 0x1810ba61c: add rcx, rdi
    rcx = v9313;

    // 0x1810ba61f: sub r8, rdi
    r8 = v9345;

    // 0x1810ba626: add r8, rcx
    r8 = v9359;

    // 0x1810ba630: add r15, rdx
    r15 = v9113;

    // 0x1810ba633: mov r8d, dword ptr [rbp - 0x70]
    r8 = t156;

    // 0x1810ba637: or r8b, al
    r8 = t167;

    // 0x1810ba63a: sub r12, r15
    r12 = v8639;

    // 0x1810ba64b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6104;

    // 0x1810ba66f: add rcx, rdx
    rcx = v9452;

    // 0x1810ba672: mov r13, qword ptr [rbp - 0x38]
    r13 = v6190;

    // 0x1810ba67a: sub rdx, rcx
    rdx = v9431;

    // 0x1810ba67d: add r9, rdx
    r9 = v9435;

    // 0x1810ba685: sub rdx, r9
    rdx = v9468;

    // 0x1810ba692: add rax, rdx
    rax = v9496;

    // 0x1810ba695: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7124;

    // 0x1810ba6a1: sub rdx, rax
    rdx = v9488;

    // 0x1810ba6ae: add rbx, rdx
    rbx = v9531;

    // 0x1810ba6b5: sub rdx, rbx
    rdx = v9523;

    // 0x1810ba6c2: add rax, rdx
    rax = v9553;

    // 0x1810ba6c5: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3431;

    // 0x1810ba6cc: sub r10, r15
    r10 = v9563;

    // 0x1810ba6cf: sub r10, r12
    r10 = v9565;

    // 0x1810ba6d2: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7548;

    // 0x1810ba6dd: mov rdx, r14
    rdx = v9157;

    // 0x1810ba6e0: sub rdx, r15
    rdx = v9587;

    // 0x1810ba6e3: sub rdx, r12
    rdx = v9589;

    // 0x1810ba6e6: sub rdx, r10
    rdx = v9597;

    // 0x1810ba6e9: mov r14, r10
    r14 = v9583;

    // 0x1810ba6ec: mov r10, r11
    r10 = v9266;

    // 0x1810ba6f3: mov r11, rdx
    r11 = v9617;

    // 0x1810ba701: or dl, r8b
    rdx = t168;

    // 0x1810ba704: movzx edx, dl
    rdx = t169;

    // 0x1810ba707: or rdx, rdi
    rdx = v9648;

    // 0x1810ba714: imul r10, rdx
    r10 = t170;

    // 0x1810ba722: add rdx, r10
    rdx = t171;

    // 0x1810ba725: imul rdx, qword ptr [rbp - 0x1b0]
    rdx = t172;

    // 0x1810ba72d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2673;

    // 0x1810ba73f: add rax, r14
    rax = v9613;

    // 0x1810ba742: add r11, rax
    r11 = v9692;

    // 0x1810ba74c: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v3284;

    // 0x1810ba753: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8290;

    // 0x1810ba769: add rax, r10
    rax = v9719;

    // 0x1810ba788: add rdx, r10
    rdx = v9749;

    // 0x1810ba78f: add rax, rdx
    rax = v9761;

    // 0x1810ba792: sub r10, rdx
    r10 = v9749;

    // 0x1810ba79a: add r10, rax
    r10 = v9765;

    // 0x1810ba7ae: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3141;

    // 0x1810ba7bf: mov eax, dword ptr [rbp - 0xbc]
    rax = t173;

    // 0x1810ba7c5: and eax, dword ptr [rbp - 0xb8]
    rax = t174;

    // 0x1810ba7cb: mov r14, qword ptr [rbp - 0x90]
    r14 = v3015;

    // 0x1810ba7d2: mov edi, dword ptr [rbp - 0xc0]
    rdi = t175;

    // 0x1810ba7ea: add rax, qword ptr [rbp - 0x150]
    rax = t176;

    // 0x1810ba801: mov r11d, eax
    r11 = t177;

    // 0x1810ba804: sub r11d, r10d
    r11 = t178;

    // 0x1810ba80e: mov r10d, dword ptr [rbp - 0xac]
    r10 = t179;

    // 0x1810ba818: mov esi, dword ptr [rbp - 0xb4]
    rsi = t180;

    // 0x1810ba81e: and esi, dword ptr [rbp - 0xb0]
    rsi = t181;

    // 0x1810ba837: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3773;

    // 0x1810ba870: shr rax, 0x20
    rax = t182;

    // 0x1810ba874: sub eax, r10d
    rax = t183;

    // 0x1810ba8aa: add rax, qword ptr [rbp - 0x148]
    rax = t184;

    // 0x1810ba8b6: lea r10d, [rax + rdx]
    r10 = t185;

    // 0x1810ba8e9: shr rax, 0x20
    rax = t186;

    // 0x1810ba8f2: add eax, edx
    rax = t187;

    // 0x1810ba933: mov rax, qword ptr [rbp - 0x10]
    rax = v9437;

    // 0x1810ba937: add rax, qword ptr [rbp - 0x1c0]
    rax = v3154;

    // 0x1810ba93e: add rcx, rax
    rcx = v10292;

    // 0x1810ba941: add rcx, r9
    rcx = v10300;

    // 0x1810ba944: add rcx, qword ptr [rbp - 0x18]
    rcx = v10308;

    // 0x1810ba948: add rcx, rbx
    rcx = v10316;

    // 0x1810ba94b: add rcx, qword ptr [rbp - 8]
    rcx = v10324;

    // 0x1810ba960: mov r12, r8
    r12 = v9677;

    // 0x1810ba96a: pop rbp
    rbp = v2057;

    // 0x1803aafa4: mov rsp, r12
    rsp = v10358;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8202;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8507;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8753;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8955;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9272;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9379;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9673;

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
    rax = v9700;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9785;

    // 0x1803aafb4: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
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
    *(uint8_t*)0x7fff001fee7f = t195;
    *(uint8_t*)0x7fff001fee7e = t196;
    *(uint8_t*)0x7fff001fee7d = t197;
    *(uint8_t*)0x7fff001fee7c = t198;
    *(uint8_t*)0x7fff001fee7b = t199;
    *(uint8_t*)0x7fff001fee7a = t200;
    *(uint8_t*)0x7fff001fee79 = t201;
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
    *(uint8_t*)0x7fff001fee27 = t202;
    *(uint8_t*)0x7fff001fee26 = t203;
    *(uint8_t*)0x7fff001fee25 = t204;
    *(uint8_t*)0x7fff001fee24 = t205;
    *(uint8_t*)0x7fff001fee23 = t206;
    *(uint8_t*)0x7fff001fee22 = t207;
    *(uint8_t*)0x7fff001fee21 = t208;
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
    *(uint8_t*)0x7fff001feebf = t209;
    *(uint8_t*)0x7fff001feebe = t210;
    *(uint8_t*)0x7fff001feebd = t211;
    *(uint8_t*)0x7fff001feebc = t212;
    *(uint8_t*)0x7fff001feebb = t213;
    *(uint8_t*)0x7fff001feeba = t214;
    *(uint8_t*)0x7fff001feeb9 = t215;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t216;
    *(uint8_t*)0x7fff001feec6 = t217;
    *(uint8_t*)0x7fff001feec5 = t218;
    *(uint8_t*)0x7fff001feec4 = t219;
    *(uint8_t*)0x7fff001feec3 = t220;
    *(uint8_t*)0x7fff001feec2 = t221;
    *(uint8_t*)0x7fff001feec1 = t222;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t223;
    *(uint8_t*)0x7fff001feee6 = t224;
    *(uint8_t*)0x7fff001feee5 = t225;
    *(uint8_t*)0x7fff001feee4 = t226;
    *(uint8_t*)0x7fff001feee3 = t227;
    *(uint8_t*)0x7fff001feee2 = t228;
    *(uint8_t*)0x7fff001feee1 = t229;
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
    *(uint8_t*)0x7fff001feeff = t230;
    *(uint8_t*)0x7fff001feefe = t231;
    *(uint8_t*)0x7fff001feefd = t232;
    *(uint8_t*)0x7fff001feefc = t233;
    *(uint8_t*)0x7fff001feefb = t234;
    *(uint8_t*)0x7fff001feefa = t235;
    *(uint8_t*)0x7fff001feef9 = t236;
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
    *(uint8_t*)0x7fff001fef0f = t237;
    *(uint8_t*)0x7fff001fef0e = t238;
    *(uint8_t*)0x7fff001fef0d = t239;
    *(uint8_t*)0x7fff001fef0c = t240;
    *(uint8_t*)0x7fff001fef0b = t241;
    *(uint8_t*)0x7fff001fef0a = t242;
    *(uint8_t*)0x7fff001fef09 = t243;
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
    *(uint8_t*)0x7fff001fef37 = t244;
    *(uint8_t*)0x7fff001fef36 = t245;
    *(uint8_t*)0x7fff001fef35 = t246;
    *(uint8_t*)0x7fff001fef34 = t247;
    *(uint8_t*)0x7fff001fef33 = t248;
    *(uint8_t*)0x7fff001fef32 = t249;
    *(uint8_t*)0x7fff001fef31 = t250;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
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
    *(uint8_t*)0x7fff001fef7f = t258;
    *(uint8_t*)0x7fff001fef7e = t259;
    *(uint8_t*)0x7fff001fef7d = t260;
    *(uint8_t*)0x7fff001fef7c = t261;
    *(uint8_t*)0x7fff001fef7b = t262;
    *(uint8_t*)0x7fff001fef7a = t263;
    *(uint8_t*)0x7fff001fef79 = t264;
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
    *(uint8_t*)0x7fff001fefbf = t265;
    *(uint8_t*)0x7fff001fefbe = t266;
    *(uint8_t*)0x7fff001fefbd = t267;
    *(uint8_t*)0x7fff001fefbc = t268;
    *(uint8_t*)0x7fff001fefbb = t269;
    *(uint8_t*)0x7fff001fefba = t270;
    *(uint8_t*)0x7fff001fefb9 = t271;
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

    // 0x1803f68b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fd06d0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fd06e1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810b91b6: push rbp
    *(uint8_t*)0x7fff001fee37 = t265;
    *(uint8_t*)0x7fff001fee36 = t266;
    *(uint8_t*)0x7fff001fee35 = t267;
    *(uint8_t*)0x7fff001fee34 = t268;
    *(uint8_t*)0x7fff001fee33 = t269;
    *(uint8_t*)0x7fff001fee32 = t270;
    *(uint8_t*)0x7fff001fee31 = t271;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810b91c9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t272;
    *(uint8_t*)0x7fff001fedce = t273;
    *(uint8_t*)0x7fff001fedcd = t274;
    *(uint8_t*)0x7fff001fedcc = t275;
    *(uint8_t*)0x7fff001fedcb = t276;
    *(uint8_t*)0x7fff001fedca = t277;
    *(uint8_t*)0x7fff001fedc9 = t278;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1810b91e9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x47c0a3e81a62ac8c;

    // 0x1810b91f2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2826;

    // 0x1810b9234: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t279;
    *(uint8_t*)0x7fff001fed9e = t280;
    *(uint8_t*)0x7fff001fed9d = t281;
    *(uint8_t*)0x7fff001fed9c = t282;
    *(uint8_t*)0x7fff001fed9b = t283;
    *(uint8_t*)0x7fff001fed9a = t284;
    *(uint8_t*)0x7fff001fed99 = t285;
    *(uint64_t*)0x7fff001fed98 = v2891;

    // 0x1810b9248: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t286;
    *(uint8_t*)0x7fff001fecae = t287;
    *(uint8_t*)0x7fff001fecad = t288;
    *(uint8_t*)0x7fff001fecac = t289;
    *(uint8_t*)0x7fff001fecab = t290;
    *(uint8_t*)0x7fff001fecaa = t291;
    *(uint8_t*)0x7fff001feca9 = t292;
    *(uint64_t*)0x7fff001feca8 = v2912;

    // 0x1810b9257: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t293;
    *(uint8_t*)0x7fff001fede6 = t294;
    *(uint8_t*)0x7fff001fede5 = t295;
    *(uint8_t*)0x7fff001fede4 = t296;
    *(uint8_t*)0x7fff001fede3 = t297;
    *(uint8_t*)0x7fff001fede2 = t298;
    *(uint8_t*)0x7fff001fede1 = t299;
    *(uint64_t*)0x7fff001fede0 = v2933;

    // 0x1810b9274: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x8f2cd22e2ffd02f3;

    // 0x1810b927b: mov dword ptr [rbp - 0xc4], esi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x1810b928d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x8f2cd22e2ffd02f4;

    // 0x1810b9290: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x1810b929b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3015;

    // 0x1810b92a5: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t300;
    *(uint8_t*)0x7fff001fee1e = t301;
    *(uint8_t*)0x7fff001fee1d = t302;
    *(uint8_t*)0x7fff001fee1c = t303;
    *(uint8_t*)0x7fff001fee1b = t304;
    *(uint8_t*)0x7fff001fee1a = t305;
    *(uint8_t*)0x7fff001fee19 = t306;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1810b92ac: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t307;
    *(uint8_t*)0x7fff001fedfe = t308;
    *(uint8_t*)0x7fff001fedfd = t309;
    *(uint8_t*)0x7fff001fedfc = t310;
    *(uint8_t*)0x7fff001fedfb = t311;
    *(uint8_t*)0x7fff001fedfa = t312;
    *(uint8_t*)0x7fff001fedf9 = t313;
    *(uint64_t*)0x7fff001fedf8 = v3043;

    // 0x1810b92d4: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3089;

    // 0x1810b92db: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t314;
    *(uint8_t*)0x7fff001fee16 = t315;
    *(uint8_t*)0x7fff001fee15 = t316;
    *(uint8_t*)0x7fff001fee14 = t317;
    *(uint8_t*)0x7fff001fee13 = t318;
    *(uint8_t*)0x7fff001fee12 = t319;
    *(uint8_t*)0x7fff001fee11 = t320;
    *(uint64_t*)0x7fff001fee10 = v3102;

    // 0x1810b92f6: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xac;
    *(uint8_t*)0x7fff001fed46 = 0x33;
    *(uint8_t*)0x7fff001fed45 = 0x53;
    *(uint8_t*)0x7fff001fed44 = 0xcf;
    *(uint8_t*)0x7fff001fed43 = 0x76;
    *(uint8_t*)0x7fff001fed42 = 0xfd;
    *(uint8_t*)0x7fff001fed41 = 0xea;
    *(uint64_t*)0x7fff001fed40 = v3141;

    // 0x1810b9302: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x7f;
    *(uint8_t*)0x7fff001fec72 = 0xff;
    *(uint8_t*)0x7fff001fec71 = 0xb6;
    *(uint64_t*)0x7fff001fec70 = v3154;

    // 0x1810b930e: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t321;
    *(uint8_t*)0x7fff001fedd6 = t322;
    *(uint8_t*)0x7fff001fedd5 = t323;
    *(uint8_t*)0x7fff001fedd4 = t324;
    *(uint8_t*)0x7fff001fedd3 = t325;
    *(uint8_t*)0x7fff001fedd2 = t326;
    *(uint8_t*)0x7fff001fedd1 = t327;
    *(uint64_t*)0x7fff001fedd0 = v3167;

    // 0x1810b931a: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t328;
    *(uint8_t*)0x7fff001fedc6 = t329;
    *(uint8_t*)0x7fff001fedc5 = t330;
    *(uint8_t*)0x7fff001fedc4 = t331;
    *(uint8_t*)0x7fff001fedc3 = t332;
    *(uint8_t*)0x7fff001fedc2 = t333;
    *(uint8_t*)0x7fff001fedc1 = t334;
    *(uint64_t*)0x7fff001fedc0 = v3180;

    // 0x1810b9326: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3193;

    // 0x1810b9335: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t335;
    *(uint8_t*)0x7fff001fee06 = t336;
    *(uint8_t*)0x7fff001fee05 = t337;
    *(uint8_t*)0x7fff001fee04 = t338;
    *(uint8_t*)0x7fff001fee03 = t339;
    *(uint8_t*)0x7fff001fee02 = t340;
    *(uint8_t*)0x7fff001fee01 = t341;
    *(uint64_t*)0x7fff001fee00 = v3206;

    // 0x1810b9341: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3219;

    // 0x1810b934d: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t342;
    *(uint8_t*)0x7fff001fec9e = t343;
    *(uint8_t*)0x7fff001fec9d = t344;
    *(uint8_t*)0x7fff001fec9c = t345;
    *(uint8_t*)0x7fff001fec9b = t346;
    *(uint8_t*)0x7fff001fec9a = t347;
    *(uint8_t*)0x7fff001fec99 = t348;
    *(uint64_t*)0x7fff001fec98 = v3232;

    // 0x1810b935c: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = t349;
    *(uint8_t*)0x7fff001fec8e = t350;
    *(uint8_t*)0x7fff001fec8d = t351;
    *(uint8_t*)0x7fff001fec8c = t352;
    *(uint8_t*)0x7fff001fec8b = t353;
    *(uint8_t*)0x7fff001fec8a = t354;
    *(uint8_t*)0x7fff001fec89 = t355;
    *(uint64_t*)0x7fff001fec88 = v3245;

    // 0x1810b936b: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t356;
    *(uint8_t*)0x7fff001fec86 = t357;
    *(uint8_t*)0x7fff001fec85 = t358;
    *(uint8_t*)0x7fff001fec84 = t359;
    *(uint8_t*)0x7fff001fec83 = t360;
    *(uint8_t*)0x7fff001fec82 = t361;
    *(uint8_t*)0x7fff001fec81 = t362;
    *(uint64_t*)0x7fff001fec80 = v3258;

    // 0x1810b937a: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3271;

    // 0x1810b9389: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3284;

    // 0x1810b93be: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810b93c5: cmp r9, r8
    *(bytes<0>*)<sym> = v3341;

    // 0x1810b94fc: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3773;

    // 0x1810b952a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3828;

    // 0x1810b9549: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3855;

    // 0x1810b956d: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1810b9578: cmp rcx, rax
    *(bytes<0>*)<sym> = v3897;

    // 0x1810b95b8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3974;

    // 0x1810b95df: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4069;

    // 0x1810b95ec: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3431;

    // 0x1810b9634: cmp rax, rsi
    *(bytes<0>*)<sym> = v4044;

    // 0x1810b9673: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4294;

    // 0x1810b96a4: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4362;

    // 0x1810b96c6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4425;

    // 0x1810b96d2: cmp rcx, rdi
    *(bytes<0>*)<sym> = v4425;

    // 0x1810b96e0: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4475;

    // 0x1810b96ee: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4495;

    // 0x1810b9700: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4523;

    // 0x1810b970c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4543;

    // 0x1810b9713: cmp rsi, r9
    *(bytes<0>*)<sym> = v4523;

    // 0x1810b9719: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4569;

    // 0x1810b9869: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4955;

    // 0x1810b9875: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x170;

    // 0x1810b988c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b9936: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v5241;

    // 0x1810b995a: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b9964: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1810b99a1: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b99a8: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b99b9: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1810b9a84: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t363;
    *(uint8_t*)0x7fff001fed06 = t364;
    *(uint8_t*)0x7fff001fed05 = t365;
    *(uint8_t*)0x7fff001fed04 = t366;
    *(uint8_t*)0x7fff001fed03 = t367;
    *(uint8_t*)0x7fff001fed02 = t368;
    *(uint8_t*)0x7fff001fed01 = t369;
    *(uint64_t*)0x7fff001fed00 = v5671;

    // 0x1810b9b22: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5734;

    // 0x1810b9b65: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x40;
    *(uint8_t*)0x7fff001fecb6 = 0x8c;
    *(uint8_t*)0x7fff001fecb5 = 0x1b;
    *(uint8_t*)0x7fff001fecb4 = 0xeb;
    *(uint8_t*)0x7fff001fecb3 = 0x8c;
    *(uint8_t*)0x7fff001fecb2 = 0x27;
    *(uint8_t*)0x7fff001fecb1 = 0x17;
    *(uint64_t*)0x7fff001fecb0 = v5939;

    // 0x1810b9bbc: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa2bbc805b444ed87;

    // 0x1810b9bf1: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6104;

    // 0x1810b9c31: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6190;

    // 0x1810b9c58: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t370;
    *(uint8_t*)0x7fff001fecf6 = t371;
    *(uint8_t*)0x7fff001fecf5 = t372;
    *(uint8_t*)0x7fff001fecf4 = t373;
    *(uint8_t*)0x7fff001fecf3 = t374;
    *(uint8_t*)0x7fff001fecf2 = t375;
    *(uint8_t*)0x7fff001fecf1 = t376;
    *(uint64_t*)0x7fff001fecf0 = v6238;

    // 0x1810b9c62: mov ebx, eax
    *(bytes<0>*)<sym> = t377;

    // 0x1810b9c64: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t378;
    *(uint32_t*)0x7fff001fed74 = t377;

    // 0x1810b9ca8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t379;
    *(uint8_t*)0x7fff001fecfe = t380;
    *(uint8_t*)0x7fff001fecfd = t381;
    *(uint8_t*)0x7fff001fecfc = t382;
    *(uint8_t*)0x7fff001fecfb = t383;
    *(uint8_t*)0x7fff001fecfa = t384;
    *(uint8_t*)0x7fff001fecf9 = t385;
    *(uint64_t*)0x7fff001fecf8 = v6335;

    // 0x1810b9cb2: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = t386;
    *(uint32_t*)0x7fff001fed70 = t387;

    // 0x1810b9cf4: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t388;
    *(uint8_t*)0x7fff001fed0e = t389;
    *(uint8_t*)0x7fff001fed0d = t390;
    *(uint8_t*)0x7fff001fed0c = t391;
    *(uint8_t*)0x7fff001fed0b = t392;
    *(uint8_t*)0x7fff001fed0a = t393;
    *(uint8_t*)0x7fff001fed09 = t394;
    *(uint64_t*)0x7fff001fed08 = v6422;

    // 0x1810b9d03: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t395;
    *(uint32_t*)0x7fff001fed78 = t396;

    // 0x1810b9d09: mov eax, edx
    *(bytes<0>*)<sym> = t387;

    // 0x1810b9d10: movzx eax, al
    *(bytes<0>*)<sym> = t397;
    *(bytes<0>*)<sym> = t398;

    // 0x1810b9d18: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6472;

    // 0x1810b9d4b: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t399;
    *(uint8_t*)0x7fff001fece6 = t400;
    *(uint8_t*)0x7fff001fece5 = t401;
    *(uint8_t*)0x7fff001fece4 = t402;
    *(uint8_t*)0x7fff001fece3 = t403;
    *(uint8_t*)0x7fff001fece2 = t404;
    *(uint8_t*)0x7fff001fece1 = t405;
    *(uint64_t*)0x7fff001fece0 = v6543;

    // 0x1810b9da6: cmp rsi, rax
    *(bytes<0>*)<sym> = t406;

    // 0x1810b9da9: adc r9d, 0
    *(bytes<0>*)<sym> = t407;

    // 0x1810b9dad: cmp rcx, 1
    *(bytes<0>*)<sym> = t408;

    // 0x1810b9db1: adc r9d, -1
    *(bytes<0>*)<sym> = t409;

    // 0x1810b9dc3: mov qword ptr [rax + rcx], r15
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v5515;

    // 0x1810b9dc7: sub r9d, r10d
    *(bytes<0>*)<sym> = t410;

    // 0x1810b9e04: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001ff02f = t411;
    *(uint8_t*)0x7fff001ff02e = t412;
    *(uint8_t*)0x7fff001ff02d = t413;
    *(uint8_t*)0x7fff001ff02c = t414;
    *(uint8_t*)0x7fff001ff02b = t415;
    *(uint8_t*)0x7fff001ff02a = t416;
    *(uint8_t*)0x7fff001ff029 = t417;
    *(uint64_t*)0x7fff001ff028 = v6776;

    // 0x1810b9e4d: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t418;
    *(uint8_t*)0x7fff001fed16 = t419;
    *(uint8_t*)0x7fff001fed15 = t420;
    *(uint8_t*)0x7fff001fed14 = t421;
    *(uint8_t*)0x7fff001fed13 = t422;
    *(uint8_t*)0x7fff001fed12 = t423;
    *(uint8_t*)0x7fff001fed11 = t424;
    *(uint64_t*)0x7fff001fed10 = v6867;

    // 0x1810b9e57: mov ebx, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x1810b9e59: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t426;
    *(uint32_t*)0x7fff001fed7c = t425;

    // 0x1810b9ea2: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t427;
    *(uint8_t*)0x7fff001fed1e = t428;
    *(uint8_t*)0x7fff001fed1d = t429;
    *(uint8_t*)0x7fff001fed1c = t430;
    *(uint8_t*)0x7fff001fed1b = t431;
    *(uint8_t*)0x7fff001fed1a = t432;
    *(uint8_t*)0x7fff001fed19 = t433;
    *(uint64_t*)0x7fff001fed18 = v6973;

    // 0x1810b9eac: mov r14d, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x1810b9eaf: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t435;
    *(uint32_t*)0x7fff001fed84 = t434;

    // 0x1810b9ee8: mov qword ptr [rcx + r13], rbx
    *(uint8_t*)0x7fff001ff027 = t436;
    *(uint8_t*)0x7fff001ff026 = t437;
    *(uint8_t*)0x7fff001ff025 = t438;
    *(uint8_t*)0x7fff001ff024 = t439;
    *(uint8_t*)0x7fff001ff023 = t440;
    *(uint8_t*)0x7fff001ff022 = t441;
    *(uint8_t*)0x7fff001ff021 = t442;
    *(uint64_t*)0x7fff001ff020 = v7045;

    // 0x1810b9f03: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t443;
    *(uint8_t*)0x7fff001fed26 = t444;
    *(uint8_t*)0x7fff001fed25 = t445;
    *(uint8_t*)0x7fff001fed24 = t446;
    *(uint8_t*)0x7fff001fed23 = t447;
    *(uint8_t*)0x7fff001fed22 = t448;
    *(uint8_t*)0x7fff001fed21 = t449;
    *(uint64_t*)0x7fff001fed20 = v7078;

    // 0x1810b9f12: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = t450;
    *(uint32_t*)0x7fff001fed80 = t451;

    // 0x1810b9f1b: and edx, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x1810b9f4e: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t453;
    *(uint8_t*)0x7fff001fecee = t454;
    *(uint8_t*)0x7fff001feced = t455;
    *(uint8_t*)0x7fff001fecec = t456;
    *(uint8_t*)0x7fff001feceb = t457;
    *(uint8_t*)0x7fff001fecea = t458;
    *(uint8_t*)0x7fff001fece9 = t459;
    *(uint64_t*)0x7fff001fece8 = v7175;

    // 0x1810b9f72: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7124;

    // 0x1810ba09b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7548;

    // 0x1810ba0a5: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7574;

    // 0x1810ba0ac: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7557;

    // 0x1810ba0eb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7662;

    // 0x1810ba0f6: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x86;
    *(uint8_t*)0x7fff001fedce = 0xfe;
    *(uint8_t*)0x7fff001fedcd = 0x1a;
    *(uint8_t*)0x7fff001fedcc = 0x66;
    *(uint8_t*)0x7fff001fedcb = 0x36;
    *(uint8_t*)0x7fff001fedca = 0x68;
    *(uint8_t*)0x7fff001fedc9 = 0xf9;
    *(uint64_t*)0x7fff001fedc8 = v7679;

    // 0x1810ba11a: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t460;
    *(uint8_t*)0x7fff001fed36 = t461;
    *(uint8_t*)0x7fff001fed35 = t462;
    *(uint8_t*)0x7fff001fed34 = t463;
    *(uint8_t*)0x7fff001fed33 = t464;
    *(uint8_t*)0x7fff001fed32 = t465;
    *(uint8_t*)0x7fff001fed31 = t466;
    *(uint64_t*)0x7fff001fed30 = v7712;

    // 0x1810ba132: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t467;
    *(uint8_t*)0x7fff001fed2e = t468;
    *(uint8_t*)0x7fff001fed2d = t469;
    *(uint8_t*)0x7fff001fed2c = t470;
    *(uint8_t*)0x7fff001fed2b = t471;
    *(uint8_t*)0x7fff001fed2a = t472;
    *(uint8_t*)0x7fff001fed29 = t473;
    *(uint64_t*)0x7fff001fed28 = v7741;

    // 0x1810ba139: cmp rax, rdi
    *(bytes<0>*)<sym> = t474;

    // 0x1810ba13c: adc edx, 0
    *(bytes<0>*)<sym> = t475;

    // 0x1810ba171: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7828;

    // 0x1810ba19e: cmp r9, r10
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1810ba1a5: cmp r10, rax
    *(bytes<0>*)<sym> = v7889;

    // 0x1810ba1f1: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ba1f8: cmp r9, r12
    *(bytes<0>*)<sym> = v8013;

    // 0x1810ba27d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8221;

    // 0x1810ba2cc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8290;

    // 0x1810ba2d7: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8310;

    // 0x1810ba2fc: cmp rsi, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ba309: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ba3a4: cmp rcx, qword ptr [rbp - 0x160]
    *(bytes<0>*)<sym> = v8601;

    // 0x1810ba442: or edx, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x1810ba446: and edx, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x1810ba469: mov qword ptr [rbx], r8
    *(uint8_t*)0x7fff001fee47 = 0x86;
    *(uint8_t*)0x7fff001fee46 = 0xfe;
    *(uint8_t*)0x7fff001fee45 = 0x1a;
    *(uint8_t*)0x7fff001fee44 = 0x66;
    *(uint8_t*)0x7fff001fee43 = 0x36;
    *(uint8_t*)0x7fff001fee42 = 0x68;
    *(uint8_t*)0x7fff001fee41 = 0xf9;
    *(uint64_t*)0x7fff001fee40 = v8840;

    // 0x1810ba46c: mov qword ptr [rbx + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t478;
    *(uint8_t*)0x7fff001fee7e = t479;
    *(uint8_t*)0x7fff001fee7d = t480;
    *(uint8_t*)0x7fff001fee7c = t481;
    *(uint8_t*)0x7fff001fee7b = t482;
    *(uint8_t*)0x7fff001fee7a = t483;
    *(uint8_t*)0x7fff001fee79 = t484;
    *(uint64_t*)0x7fff001fee78 = v8202;

    // 0x1810ba470: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x54;
    *(uint8_t*)0x7fff001feebe = 0x66;
    *(uint8_t*)0x7fff001feebd = 0xd0;
    *(uint8_t*)0x7fff001feebc = 0x19;
    *(uint8_t*)0x7fff001feebb = 0xf;
    *(uint8_t*)0x7fff001feeba = 0xd8;
    *(uint8_t*)0x7fff001feeb9 = 0x1;
    *(uint64_t*)0x7fff001feeb8 = v8507;

    // 0x1810ba474: mov qword ptr [rbx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8753;

    // 0x1810ba481: movzx eax, sil
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x1810ba485: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t487;
    *(uint8_t*)0x7fff001fedc2 = t488;
    *(uint8_t*)0x7fff001fedc1 = t489;
    *(uint32_t*)0x7fff001fedc0 = v8896;

    // 0x1810ba488: and edx, eax
    *(bytes<0>*)<sym> = t490;

    // 0x1810ba48d: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8914;

    // 0x1810ba4b7: mov qword ptr [rbx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8955;

    // 0x1810ba4ef: cmp rsi, qword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t491;

    // 0x1810ba4fd: adc ecx, 0
    *(bytes<0>*)<sym> = t492;

    // 0x1810ba5c2: mov qword ptr [rbx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v9272;

    // 0x1810ba629: mov qword ptr [rbx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t493;
    *(uint8_t*)0x7fff001fef36 = t494;
    *(uint8_t*)0x7fff001fef35 = t495;
    *(uint8_t*)0x7fff001fef34 = t496;
    *(uint8_t*)0x7fff001fef33 = t497;
    *(uint8_t*)0x7fff001fef32 = t498;
    *(uint8_t*)0x7fff001fef31 = t499;
    *(uint64_t*)0x7fff001fef30 = v9379;

    // 0x1810ba661: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9437;

    // 0x1810ba69d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9508;

    // 0x1810ba6fa: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9623;

    // 0x1810ba704: movzx edx, dl
    *(bytes<0>*)<sym> = t486;

    // 0x1810ba734: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t500;
    *(uint8_t*)0x7fff001fef66 = t501;
    *(uint8_t*)0x7fff001fef65 = t502;
    *(uint8_t*)0x7fff001fef64 = t503;
    *(uint8_t*)0x7fff001fef63 = t504;
    *(uint8_t*)0x7fff001fef62 = t505;
    *(uint8_t*)0x7fff001fef61 = t506;
    *(uint64_t*)0x7fff001fef60 = v9673;

    // 0x1810ba745: mov qword ptr [r8 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9700;

    // 0x1810ba79d: mov qword ptr [r8 + 0x190], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9785;

    // 0x1810ba7bf: mov eax, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t377;

    // 0x1810ba7c5: and eax, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t507;

    // 0x1810ba7d2: mov edi, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t387;

    // 0x1810ba801: mov r11d, eax
    *(bytes<0>*)<sym> = t508;

    // 0x1810ba804: sub r11d, r10d
    *(bytes<0>*)<sym> = t509;

    // 0x1810ba80e: mov r10d, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t434;

    // 0x1810ba818: mov esi, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t425;

    // 0x1810ba81e: and esi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t510;

    // 0x1810ba855: mov dword ptr [r8 + 0x198], r11d
    *(uint8_t*)0x7fff001fefdb = 0x33;
    *(uint8_t*)0x7fff001fefda = 0xd4;
    *(uint8_t*)0x7fff001fefd9 = 0x74;
    *(uint32_t*)0x7fff001fefd8 = 0x33d474f4;

    // 0x1810ba874: sub eax, r10d
    *(bytes<0>*)<sym> = t511;

    // 0x1810ba896: mov dword ptr [r8 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = 0xbb;
    *(uint8_t*)0x7fff001fefde = 0xd1;
    *(uint8_t*)0x7fff001fefdd = 0x3c;
    *(uint8_t*)0x7fff001fefdc = 0x92;
    *(uint32_t*)0x7fff001fefdc = 0xbbd13c92;

    // 0x1810ba8b6: lea r10d, [rax + rdx]
    *(bytes<0>*)<sym> = t512;

    // 0x1810ba8e2: mov dword ptr [r8 + 0x1a0], edx
    *(uint8_t*)0x7fff001fefe3 = 0x45;
    *(uint8_t*)0x7fff001fefe2 = 0x2;
    *(uint8_t*)0x7fff001fefe1 = 0xb5;
    *(uint8_t*)0x7fff001fefe0 = 0xfb;
    *(uint32_t*)0x7fff001fefe0 = 0x4502b5fb;

    // 0x1810ba8f2: add eax, edx
    *(bytes<0>*)<sym> = t513;

    // 0x1810ba90d: mov dword ptr [r8 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x8c;
    *(uint8_t*)0x7fff001fefe6 = 0xb2;
    *(uint8_t*)0x7fff001fefe5 = 0xe2;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint32_t*)0x7fff001fefe4 = 0x8cb2e200;

    // 0x1810ba921: mov dword ptr [r8 + 0x1a8], 0x338a3c25
    *(uint8_t*)0x7fff001fefeb = 0x33;
    *(uint8_t*)0x7fff001fefea = 0x8a;
    *(uint8_t*)0x7fff001fefe9 = 0x3c;
    *(uint8_t*)0x7fff001fefe8 = 0x25;
    *(uint32_t*)0x7fff001fefe8 = 0x338a3c25;

    // 0x1810ba92c: mov qword ptr [r8 + 0x1ac], rax
    *(uint8_t*)0x7fff001feff3 = 0xf5;
    *(uint8_t*)0x7fff001feff2 = 0x30;
    *(uint8_t*)0x7fff001feff1 = 0x88;
    *(uint8_t*)0x7fff001feff0 = 0x3a;
    *(uint8_t*)0x7fff001fefef = 0x2b;
    *(uint8_t*)0x7fff001fefee = 0x80;
    *(uint8_t*)0x7fff001fefed = 0x6b;
    *(uint64_t*)0x7fff001fefec = v10264;

    // 0x1803aafa7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x1803aafac;

    // 0x1803aafb4: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x1803aafb6;

    // 0x136a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
