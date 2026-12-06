# Devirtualized pseudocode — chain bdll_1803c3389

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c3389` |
| seed | `0xf618eac57cd13dac` |
| insns_emulated | `4000` |
| expected_insns | `1494` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfaa1caa0afd015e9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1447 |
| raw mem_writes | 6319 |
| stmts after lifting | 3098 |
| constant-only writes before fold | 1925 |
| constant-only writes after fold  | 1925 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 1124 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.16 |

## Final register state (meta.final_regs)

```
   rax = 0xaaa8b26b25c95cb8
   rcx = 0x19f65f608ddaba60
   rdx = 0x53f9add24c000000
   r12 = 0x3f2c32d4fe6b7493
   r13 = 0xffda10ecf4b464a8
   rsp = 0x7fff001fef88
   rip = 0xfaa1caa0afd015eb
```

## CSE common sub-expressions

```
    t1 = (v2848 - v2844)
    t2 = (v4624 - v2805)
    t3 = (v5271 - v5273)
    t4 = (v5275 - v5265)
    t5 = (v5265 + v5273)
    t6 = (v7116 ^ v7112)
    t7 = (v7118 * v7112)
    t8 = (v7129 >> 0x3c)
    t9 = (v7138 >> 0x20)
   t10 = (v7140 >> (zext<64>(extract<7:0>(v7131)) & 0x3f))
   t11 = (v7147 ^ v7125)
   t12 = (v7164 * v7112)
   t13 = (v7177 ^ v7175)
   t14 = (v7179 * v7175)
   t15 = (v7190 >> 0x3c)
   t16 = (v7199 >> 0x20)
   t17 = (v7201 >> (zext<64>(extract<7:0>(v7192)) & 0x3f))
   t18 = (v7208 ^ v7186)
   t19 = (v7215 * v7175)
   t20 = (v7171 ^ v7222)
   t21 = (v7233 ^ v7226)
   t22 = (v7244 ^ v7242)
   t23 = (v7246 * v7242)
   t24 = (v7257 >> 0x3c)
   t25 = (v7266 >> 0x20)
   t26 = (v7268 >> (zext<64>(extract<7:0>(v7259)) & 0x3f))
   t27 = (v7275 ^ v7253)
   t28 = (v7282 * v7242)
   t29 = (v7289 ^ v7222)
   t30 = (v7302 ^ v7300)
   t31 = (v7304 * v7300)
   t32 = (v7315 >> 0x3c)
   t33 = (v7324 >> 0x20)
   t34 = (v7326 >> (zext<64>(extract<7:0>(v7317)) & 0x3f))
   t35 = (v7340 ^ v7293)
   t36 = (v7342 | v7235)
   t37 = (v7333 ^ v7311)
   t38 = (v7356 * v7300)
   t39 = (v7363 ^ v7222)
   t40 = (v7374 ^ v7367)
   t41 = (v7376 | v7349)
   t42 = concat(0x0, ((v7509 == 1) ? 0x1 : 0x0))
   t43 = (v7114 ^ v7513)
   t44 = (v7515 * v7513)
   t45 = (v7526 >> 0x3c)
   t46 = (v7535 >> 0x20)
   t47 = (v7537 >> (zext<64>(extract<7:0>(v7528)) & 0x3f))
   t48 = (v7544 ^ v7522)
   t49 = (v7551 * v7513)
   t50 = (v7558 ^ v7222)
   t51 = (v7562 - v6623)
   t52 = (v7569 - v7475)
   t53 = (v7577 - v7403)
   t54 = (v7601 + v7593)
   t55 = concat(extract<63:8>(v7522), 0xec)
   t56 = zext<?>(v8010)
   t57 = zext<?>(v8018)
   t58 = zext<?>(v8027)
   t59 = zext<?>(v8032)
   t60 = (v8041 >> 0x1a)
   t61 = zext<?>(v8059)
   t62 = (v7899 ^ v8008)
   t63 = (v8074 - v8067)
   t64 = (v8067 + v8126)
   t65 = zext<?>(v8149)
   t66 = zext<?>(v8154)
   t67 = zext<?>(v8162)
   t68 = zext<?>(v8170)
   t69 = (v8178 >> 0x1b)
   t70 = zext<?>(v8196)
   t71 = zext<?>(v8199)
   t72 = concat(0x0, (((~(v8216) & ~(v8220)) == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, (((~(v8233) & ~(v8237)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v8241)
   t75 = zext<?>(v8252)
   t76 = zext<?>(v8261)
   t77 = (v8262 << 0x1b)
   t78 = (v8171 | v8272)
   t79 = (v8008 >> 0x35)
   t80 = zext<?>(v8304)
   t81 = zext<?>(v8314)
   t82 = zext<?>(v8322)
   t83 = (v8286 >> 0x36)
   t84 = concat(0x0, (((~(v8353) & ~(v8357)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v8361)
   t86 = concat(0x0, ((v8382 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v8386)
   t88 = zext<?>(v8394)
   t89 = concat(0x0, (((~(v8411) & ~(v8415)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v8419)
   t91 = zext<?>(v8428)
   t92 = concat(0x0, ((v8449 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v8453)
   t94 = zext<?>(v8461)
   t95 = zext<?>(v8469)
   t96 = zext<?>(v8478)
   t97 = zext<?>(v8487)
   t98 = zext<?>(v8496)
   t99 = (v8497 << 0x36)
  t100 = (v8279 & v8512)
  t101 = (v8514 - v8141)
  t102 = (v8521 + v8505)
  t103 = (v8141 + v8549)
  t104 = -(v8549)
  t105 = (v8621 - v8615)
  t106 = (v8607 - v8615)
  t107 = (v8645 + v8647)
  t108 = (v8637 - v8647)
  t109 = (v8894 + v2999)
  t110 = (v8896 + v8915)
  t111 = -(v9022)
  t112 = (v9022 + v9034)
  t113 = (v9299 - v9313)
  t114 = (v9034 + v9331)
  t115 = (v9024 - v9335)
  t116 = -(v9355)
  t117 = (v9331 + v9313)
  t118 = (v9422 + v3027)
  t119 = (v9424 + v9418)
  t120 = (v10771 * v10769)
  t121 = (v10777 >> 0x20)
  t122 = (v10786 >> 0x3c)
  t123 = (v10779 >> (zext<64>(extract<7:0>(v10788)) & 0x3f))
  t124 = (v10795 ^ v10773)
  t125 = (v10802 * v10769)
  t126 = (v10809 ^ v10767)
  t127 = zext<?>(v10834)
  t128 = concat(extract<63:8>(v10835), (extract<7:0>(v10834) ^ 0x12))
  t129 = zext<?>(v10846)
  t130 = (v10864 * v10813)
  t131 = (v10870 ^ v10866)
  t132 = zext<?>(v10889)
  t133 = zext<?>(v10901)
  t134 = (v10919 * v10813)
  t135 = (v10925 ^ v10921)
  t136 = (((v10954 | v10958) == 1) ? v10911 : v10944)
  t137 = (((~(v10964) & ~(v10968)) == 1) ? v10927 : v10960)
  t138 = zext<?>(v10976)
  t139 = (v10974 << (zext<64>((extract<7:0>(v10834) ^ 0x12)) & 0x3f))
  t140 = (v10986 * v10813)
  t141 = (v10992 ^ v10767)
  t142 = (v11005 ^ v10988)
  t143 = (v11019 * v10813)
  t144 = (v11025 - v11021)
  t145 = extract<63:56>(v2059)
  t146 = extract<55:48>(v2059)
  t147 = extract<47:40>(v2059)
  t148 = extract<39:32>(v2059)
  t149 = extract<31:24>(v2059)
  t150 = extract<23:16>(v2059)
  t151 = extract<15:8>(v2059)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2048)
  t167 = extract<55:48>(v2048)
  t168 = extract<47:40>(v2048)
  t169 = extract<39:32>(v2048)
  t170 = extract<31:24>(v2048)
  t171 = extract<23:16>(v2048)
  t172 = extract<15:8>(v2048)
  t173 = extract<63:56>(v2049)
  t174 = extract<55:48>(v2049)
  t175 = extract<47:40>(v2049)
  t176 = extract<39:32>(v2049)
  t177 = extract<31:24>(v2049)
  t178 = extract<23:16>(v2049)
  t179 = extract<15:8>(v2049)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2247)
  t202 = extract<55:48>(v2247)
  t203 = extract<47:40>(v2247)
  t204 = extract<39:32>(v2247)
  t205 = extract<31:24>(v2247)
  t206 = extract<23:16>(v2247)
  t207 = extract<15:8>(v2247)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2057)
  t223 = extract<55:48>(v2057)
  t224 = extract<47:40>(v2057)
  t225 = extract<39:32>(v2057)
  t226 = extract<31:24>(v2057)
  t227 = extract<23:16>(v2057)
  t228 = extract<15:8>(v2057)
  t229 = extract<63:56>(v2805)
  t230 = extract<55:48>(v2805)
  t231 = extract<47:40>(v2805)
  t232 = extract<39:32>(v2805)
  t233 = extract<31:24>(v2805)
  t234 = extract<23:16>(v2805)
  t235 = extract<15:8>(v2805)
  t236 = extract<63:56>(v2818)
  t237 = extract<55:48>(v2818)
  t238 = extract<47:40>(v2818)
  t239 = extract<39:32>(v2818)
  t240 = extract<31:24>(v2818)
  t241 = extract<23:16>(v2818)
  t242 = extract<15:8>(v2818)
  t243 = extract<63:56>(v2844)
  t244 = extract<55:48>(v2844)
  t245 = extract<47:40>(v2844)
  t246 = extract<39:32>(v2844)
  t247 = extract<31:24>(v2844)
  t248 = extract<23:16>(v2844)
  t249 = extract<15:8>(v2844)
  t250 = extract<63:56>(v2973)
  t251 = extract<55:48>(v2973)
  t252 = extract<47:40>(v2973)
  t253 = extract<39:32>(v2973)
  t254 = extract<31:24>(v2973)
  t255 = extract<23:16>(v2973)
  t256 = extract<15:8>(v2973)
  t257 = extract<63:56>(v2986)
  t258 = extract<55:48>(v2986)
  t259 = extract<47:40>(v2986)
  t260 = extract<39:32>(v2986)
  t261 = extract<31:24>(v2986)
  t262 = extract<23:16>(v2986)
  t263 = extract<15:8>(v2986)
  t264 = extract<63:56>(v2999)
  t265 = extract<55:48>(v2999)
  t266 = extract<47:40>(v2999)
  t267 = extract<39:32>(v2999)
  t268 = extract<31:24>(v2999)
  t269 = extract<23:16>(v2999)
  t270 = extract<15:8>(v2999)
  t271 = extract<63:56>(v3014)
  t272 = extract<55:48>(v3014)
  t273 = extract<47:40>(v3014)
  t274 = extract<39:32>(v3014)
  t275 = extract<31:24>(v3014)
  t276 = extract<23:16>(v3014)
  t277 = extract<15:8>(v3014)
  t278 = extract<63:56>(v3027)
  t279 = extract<55:48>(v3027)
  t280 = extract<47:40>(v3027)
  t281 = extract<39:32>(v3027)
  t282 = extract<31:24>(v3027)
  t283 = extract<23:16>(v3027)
  t284 = extract<15:8>(v3027)
  t285 = extract<63:56>(v3053)
  t286 = extract<55:48>(v3053)
  t287 = extract<47:40>(v3053)
  t288 = extract<39:32>(v3053)
  t289 = extract<31:24>(v3053)
  t290 = extract<23:16>(v3053)
  t291 = extract<15:8>(v3053)
  t292 = extract<63:56>(v3066)
  t293 = extract<55:48>(v3066)
  t294 = extract<47:40>(v3066)
  t295 = extract<39:32>(v3066)
  t296 = extract<31:24>(v3066)
  t297 = extract<23:16>(v3066)
  t298 = extract<15:8>(v3066)
  t299 = (0x993e9862 & extract<31:0>(v8008))
  t300 = (v8010 + v8010)
  t301 = extract<31:0>((v7998 + v8008))
  t302 = (v8027 - v8018)
  t303 = (extract<31:0>(v8043) & 0x85632fe6)
  t304 = extract<63:56>(v8076)
  t305 = extract<55:48>(v8076)
  t306 = extract<47:40>(v8076)
  t307 = extract<39:32>(v8076)
  t308 = extract<31:24>(v8076)
  t309 = extract<23:16>(v8076)
  t310 = extract<15:8>(v8076)
  t311 = extract<63:56>(v8126)
  t312 = extract<55:48>(v8126)
  t313 = extract<47:40>(v8126)
  t314 = extract<39:32>(v8126)
  t315 = extract<31:24>(v8126)
  t316 = extract<23:16>(v8126)
  t317 = extract<15:8>(v8126)
  t318 = extract<31:0>(v8008)
  t319 = (v8149 & 0x7ffffff)
  t320 = (v8027 & 0x7ffffff)
  t321 = (v8032 & 0x7ffffff)
  t322 = extract<31:0>((v8189 + v8180))
  t323 = (extract<31:0>(v8180) & 0x7ffffff)
  t324 = (v8154 - v8162)
  t325 = (v8170 - v8162)
  t326 = (v8196 + extract<31:0>(v8222))
  t327 = (v8241 - v8059)
  t328 = (v8252 - extract<31:0>(v8239))
  t329 = (extract<31:0>(v8288) & 0x330)
  t330 = (v8241 & 0x7ffffff)
  t331 = (v8261 & 0x7ffffff)
  t332 = (v8199 - v8314)
  t333 = (0xc2b197f3 + extract<31:0>(v8222))
  t334 = (v8361 & 0x7ffffff)
  t335 = (extract<31:0>(v8384) & extract<31:0>(v8222))
  t336 = (v8386 | extract<31:0>(v8359))
  t337 = (v8322 - v8314)
  t338 = (v8059 + extract<31:0>(v8239))
  t339 = -(v8419)
  t340 = (v8428 & 0x7ffffff)
  t341 = (extract<31:0>(v8451) & extract<31:0>(v8239))
  t342 = (v8453 | extract<31:0>(v8417))
  t343 = (v8461 + v8304)
  t344 = (0x198 + extract<31:0>(v8330))
  t345 = (v8478 + v8394)
  t346 = (v8487 - v8469)
  t347 = extract<63:56>(v8584)
  t348 = extract<55:48>(v8584)
  t349 = extract<47:40>(v8584)
  t350 = extract<39:32>(v8584)
  t351 = extract<31:24>(v8584)
  t352 = extract<23:16>(v8584)
  t353 = extract<15:8>(v8584)
  t354 = extract<63:56>(v8671)
  t355 = extract<55:48>(v8671)
  t356 = extract<47:40>(v8671)
  t357 = extract<39:32>(v8671)
  t358 = extract<31:24>(v8671)
  t359 = extract<23:16>(v8671)
  t360 = extract<15:8>(v8671)
  t361 = extract<63:56>(v9038)
  t362 = extract<55:48>(v9038)
  t363 = extract<47:40>(v9038)
  t364 = extract<39:32>(v9038)
  t365 = extract<31:24>(v9038)
  t366 = extract<23:16>(v9038)
  t367 = extract<15:8>(v9038)
  t368 = extract<63:56>(v9209)
  t369 = extract<55:48>(v9209)
  t370 = extract<47:40>(v9209)
  t371 = extract<39:32>(v9209)
  t372 = extract<31:24>(v9209)
  t373 = extract<23:16>(v9209)
  t374 = extract<15:8>(v9209)
  t375 = extract<63:56>(v9222)
  t376 = extract<55:48>(v9222)
  t377 = extract<47:40>(v9222)
  t378 = extract<39:32>(v9222)
  t379 = extract<31:24>(v9222)
  t380 = extract<23:16>(v9222)
  t381 = extract<15:8>(v9222)
  t382 = extract<63:56>(v9010)
  t383 = extract<55:48>(v9010)
  t384 = extract<47:40>(v9010)
  t385 = extract<39:32>(v9010)
  t386 = extract<31:24>(v9010)
  t387 = extract<23:16>(v9010)
  t388 = extract<15:8>(v9010)
  t389 = extract<63:56>(v8983)
  t390 = extract<55:48>(v8983)
  t391 = extract<47:40>(v8983)
  t392 = extract<39:32>(v8983)
  t393 = extract<31:24>(v8983)
  t394 = extract<23:16>(v8983)
  t395 = extract<15:8>(v8983)
  t396 = extract<63:56>(v9391)
  t397 = extract<55:48>(v9391)
  t398 = extract<47:40>(v9391)
  t399 = extract<39:32>(v9391)
  t400 = extract<31:24>(v9391)
  t401 = extract<23:16>(v9391)
  t402 = extract<15:8>(v9391)
  t403 = extract<63:56>(v9454)
  t404 = extract<55:48>(v9454)
  t405 = extract<47:40>(v9454)
  t406 = extract<39:32>(v9454)
  t407 = extract<31:24>(v9454)
  t408 = extract<23:16>(v9454)
  t409 = extract<15:8>(v9454)
  t410 = extract<63:56>(v9959)
  t411 = extract<55:48>(v9959)
  t412 = extract<47:40>(v9959)
  t413 = extract<39:32>(v9959)
  t414 = extract<31:24>(v9959)
  t415 = extract<23:16>(v9959)
  t416 = extract<15:8>(v9959)
  t417 = extract<63:56>(v10603)
  t418 = extract<55:48>(v10603)
  t419 = extract<47:40>(v10603)
  t420 = extract<39:32>(v10603)
  t421 = extract<31:24>(v10603)
  t422 = extract<23:16>(v10603)
  t423 = extract<15:8>(v10603)
  t424 = extract<63:56>(v10607)
  t425 = extract<55:48>(v10607)
  t426 = extract<47:40>(v10607)
  t427 = extract<39:32>(v10607)
  t428 = extract<31:24>(v10607)
  t429 = extract<23:16>(v10607)
  t430 = extract<15:8>(v10607)
  t431 = extract<63:56>(v10627)
  t432 = extract<55:48>(v10627)
  t433 = extract<47:40>(v10627)
  t434 = extract<39:32>(v10627)
  t435 = extract<31:24>(v10627)
  t436 = extract<23:16>(v10627)
  t437 = extract<15:8>(v10627)
  t438 = extract<63:56>(v10623)
  t439 = extract<55:48>(v10623)
  t440 = extract<47:40>(v10623)
  t441 = extract<39:32>(v10623)
  t442 = extract<31:24>(v10623)
  t443 = extract<23:16>(v10623)
  t444 = extract<15:8>(v10623)
  t445 = extract<63:56>(v10581)
  t446 = extract<55:48>(v10581)
  t447 = extract<47:40>(v10581)
  t448 = extract<39:32>(v10581)
  t449 = extract<31:24>(v10581)
  t450 = extract<23:16>(v10581)
  t451 = extract<15:8>(v10581)
  t452 = extract<63:56>(v10637)
  t453 = extract<55:48>(v10637)
  t454 = extract<47:40>(v10637)
  t455 = extract<39:32>(v10637)
  t456 = extract<31:24>(v10637)
  t457 = extract<23:16>(v10637)
  t458 = extract<15:8>(v10637)
  t459 = extract<63:56>(v10615)
  t460 = extract<55:48>(v10615)
  t461 = extract<47:40>(v10615)
  t462 = extract<39:32>(v10615)
  t463 = extract<31:24>(v10615)
  t464 = extract<23:16>(v10615)
  t465 = extract<15:8>(v10615)
  t466 = (extract<31:0>(v10813) * 0x75)
  t467 = extract<31:0>(v10839)
  t468 = extract<31:0>(v10872)
  t469 = -(v10911)
  t470 = -(v10936)
  t471 = extract<63:56>(v10767)
  t472 = extract<55:48>(v10767)
  t473 = extract<47:40>(v10767)
  t474 = extract<39:32>(v10767)
  t475 = extract<31:24>(v10767)
  t476 = extract<23:16>(v10767)
  t477 = extract<15:8>(v10767)
  t478 = extract<7:0>(v11021)
  t479 = (0x2 * extract<7:0>(v11021))
  t480 = (0x3 * extract<7:0>(v11021))
  t481 = (0x4 * extract<7:0>(v11021))
  t482 = (0x5 * extract<7:0>(v11021))
  t483 = (0x6 * extract<7:0>(v11021))
  t484 = (0x7 * extract<7:0>(v11021))
  t485 = (0x8 * extract<7:0>(v11021))
  t486 = (0x9 * extract<7:0>(v11021))
  t487 = (0xa * extract<7:0>(v11021))
  t488 = (0xb * extract<7:0>(v11021))
  t489 = (0xc * extract<7:0>(v11021))
  t490 = (0xd * extract<7:0>(v11021))
  t491 = (0xe * extract<7:0>(v11021))
  t492 = (0xf * extract<7:0>(v11021))
  t493 = (0x10 * extract<7:0>(v11021))
  t494 = (0x11 * extract<7:0>(v11021))
  t495 = (0x12 * extract<7:0>(v11021))
  t496 = (0x13 * extract<7:0>(v11021))
  t497 = (0x14 * extract<7:0>(v11021))
  t498 = (0x15 * extract<7:0>(v11021))
  t499 = (0x16 * extract<7:0>(v11021))
  t500 = (0x17 * extract<7:0>(v11021))
  t501 = (0x18 * extract<7:0>(v11021))
  t502 = (0x19 * extract<7:0>(v11021))
  t503 = (0x1a * extract<7:0>(v11021))
  t504 = (0x1b * extract<7:0>(v11021))
  t505 = (0x1c * extract<7:0>(v11021))
  t506 = (0x1d * extract<7:0>(v11021))
  t507 = (0x1e * extract<7:0>(v11021))
  t508 = (0x1f * extract<7:0>(v11021))
  t509 = (0x20 * extract<7:0>(v11021))
  t510 = (0x21 * extract<7:0>(v11021))
  t511 = (0x22 * extract<7:0>(v11021))
  t512 = (0x23 * extract<7:0>(v11021))
  t513 = (0x24 * extract<7:0>(v11021))
  t514 = (0x25 * extract<7:0>(v11021))
  t515 = (0x26 * extract<7:0>(v11021))
  t516 = (0x27 * extract<7:0>(v11021))
  t517 = (0x28 * extract<7:0>(v11021))
  t518 = (0x29 * extract<7:0>(v11021))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181193cb3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808738db: mov rbp, rsp
    rbp = v2770;

    // 0x1808738e5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808738f0: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1808738f9: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180873902: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18087390e: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18087391d: mov rax, rdx
    rax = v2846;

    // 0x180873920: mov r11, rdx
    r11 = v2846;

    // 0x180873923: sub rax, rsi
    rax = t1;

    // 0x18087392d: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180873989: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180873992: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1808739a1: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1808739b0: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1808739b8: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1808739c7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1808739e5: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1808739f4: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180873a03: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180873a3e: mov rdx, rax
    rdx = v3118;

    // 0x180873a41: mov rsi, rax
    rsi = v3118;

    // 0x180873a53: mov r8, rdx
    r8 = v3135;

    // 0x180873a56: mov rdx, rcx
    rdx = v3159;

    // 0x180873a5d: or rbx, rdx
    rbx = v3124;

    // 0x180873a60: mov rdx, rsi
    rdx = v3133;

    // 0x180873a63: mov rdi, rsi
    rdi = v3133;

    // 0x180873a6a: mov rsi, rdx
    rsi = v3183;

    // 0x180873a7c: mov r10, rsi
    r10 = v3190;

    // 0x180873a90: or rbx, rdx
    rbx = v3234;

    // 0x180873a93: mov rax, r11
    rax = v2850;

    // 0x180873a9d: mov r11, rbx
    r11 = v3241;

    // 0x180873ab5: mov r13, r14
    r13 = v2871;

    // 0x180873abf: mov r14, rdi
    r14 = v3181;

    // 0x180873add: mov rbx, r8
    rbx = v3161;

    // 0x180873ae7: mov r8, rdi
    r8 = v3349;

    // 0x180873aee: or rdx, r8
    rdx = v3325;

    // 0x180873b1b: mov rdi, rsi
    rdi = v3414;

    // 0x180873b32: add rdi, r8
    rdi = v3432;

    // 0x180873b35: imul rdi, qword ptr [rbp - 0x60]
    rdi = v3466;

    // 0x180873b60: add rcx, rsi
    rcx = v3534;

    // 0x180873b9b: mov rdx, rcx
    rdx = v3597;

    // 0x180873ba2: or r8, rdx
    r8 = v3573;

    // 0x180873bc6: or r8, rdx
    r8 = v3655;

    // 0x180873bd3: mov r10, rdi
    r10 = v3554;

    // 0x180873bd6: mov rbx, rdi
    rbx = v3554;

    // 0x180873be4: mov rax, rsi
    rax = v3558;

    // 0x180873be7: mov r13, rsi
    r13 = v3558;

    // 0x180873bff: mov rdx, rsi
    rdx = v3558;

    // 0x180873c4e: mov rax, rdx
    rax = v3749;

    // 0x180873cec: or r9, rsi
    r9 = v4167;

    // 0x180873d00: or r9, rcx
    r9 = v4181;

    // 0x180873d0d: mov rdx, r9
    rdx = v4197;

    // 0x180873d10: xor rdx, r15
    rdx = v4204;

    // 0x180873d17: mov rcx, rdx
    rcx = v4215;

    // 0x180873d1e: mov rax, rdx
    rax = v4215;

    // 0x180873d35: mov rsi, r9
    rsi = v4197;

    // 0x180873d38: xor rsi, rdx
    rsi = v4251;

    // 0x180873d3f: mov rcx, rsi
    rcx = v4262;

    // 0x180873d46: mov r12, rsi
    r12 = v4262;

    // 0x180873d68: mov rsi, r9
    rsi = v4197;

    // 0x180873d72: xor rsi, rdx
    rsi = v4313;

    // 0x180873d79: mov rcx, rsi
    rcx = v4335;

    // 0x180873d80: mov r15, rsi
    r15 = v4335;

    // 0x180873dbb: xor r9, rsi
    r9 = v4407;

    // 0x180873dc2: mov rcx, r9
    rcx = v4416;

    // 0x180873dc9: mov r12, r9
    r12 = v4416;

    // 0x180873e0a: mov rsi, rdx
    rsi = v4508;

    // 0x180873e0d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3012;

    // 0x180873e27: add rsi, r14
    rsi = v4528;

    // 0x180873e2a: mov r12, qword ptr [rbp - 0x60]
    r12 = v2920;

    // 0x180873e2e: imul rsi, r12
    rsi = v4560;

    // 0x180873e3f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2890;

    // 0x180873e4a: add r11, rdx
    r11 = v4598;

    // 0x180873e62: sub rax, qword ptr [rbp - 0x38]
    rax = t2;

    // 0x180873e6a: mov r11, qword ptr [rbp - 0x30]
    r11 = v3554;

    // 0x180873e7a: mov r9, rbx
    r9 = v4622;

    // 0x180873ea8: or r11, r10
    r11 = v4733;

    // 0x180873eb1: mov r8, rbx
    r8 = v4622;

    // 0x180873f0b: mov rcx, r11
    rcx = v4740;

    // 0x180873f11: or rcx, r9
    rcx = v4881;

    // 0x180873f1e: mov rsi, rcx
    rsi = v4899;

    // 0x180873f21: mov r10, rcx
    r10 = v4899;

    // 0x180873f24: xor rsi, rdx
    rsi = v4906;

    // 0x180873f2b: mov rcx, rsi
    rcx = v4919;

    // 0x180873f32: mov r13, rsi
    r13 = v4919;

    // 0x180873f46: mov r9, r10
    r9 = v4910;

    // 0x180873f49: mov r11, r10
    r11 = v4910;

    // 0x180873f4c: xor r9, r8
    r9 = v4948;

    // 0x180873f53: mov rcx, r9
    rcx = v4961;

    // 0x180873f5a: mov r10, r9
    r10 = v4961;

    // 0x180873f9b: mov rsi, r11
    rsi = v4952;

    // 0x180873fa2: xor rsi, rdx
    rsi = v5045;

    // 0x180873fa9: mov rcx, rsi
    rcx = v5067;

    // 0x180873fb0: mov r8, rsi
    r8 = v5067;

    // 0x180873fea: mov rsi, r11
    rsi = v4952;

    // 0x180873fed: xor rsi, rdx
    rsi = v5140;

    // 0x180873ff4: mov rcx, rsi
    rcx = v5151;

    // 0x180873ffb: mov r8, rsi
    r8 = v5151;

    // 0x180874040: or rcx, qword ptr [rbp - 0xb0]
    rcx = v5240;

    // 0x180874047: imul rax, rcx
    rax = v4626;

    // 0x180874052: mov rdx, r8
    rdx = v5269;

    // 0x180874055: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2805;

    // 0x180874059: sub rdx, rsi
    rdx = t3;

    // 0x18087405c: sub rdx, rax
    rdx = t4;

    // 0x18087405f: add rax, rsi
    rax = t5;

    // 0x180874062: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2956;

    // 0x180874076: mov rax, r9
    rax = v5307;

    // 0x180874079: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3554;

    // 0x18087407d: sub rax, rdx
    rax = v5309;

    // 0x180874080: imul rax, rcx
    rax = v5313;

    // 0x180874084: sub r8, rdx
    r8 = v5269;

    // 0x18087408a: add rax, rdx
    rax = v5321;

    // 0x180874097: mov r15, qword ptr [rbp - 0x48]
    r15 = v3241;

    // 0x18087409e: imul r9, rcx
    r9 = v5374;

    // 0x1808740bd: mov rdx, rcx
    rdx = v5397;

    // 0x1808740c4: mov r8, qword ptr [rbp - 0x20]
    r8 = v3012;

    // 0x1808740d4: imul rdx, r12
    rdx = v5441;

    // 0x1808740e2: add rax, rcx
    rax = v5461;

    // 0x1808740f6: mov r12, r15
    r12 = v5485;

    // 0x1808740f9: mov r15, qword ptr [rbp - 0x58]
    r15 = v3250;

    // 0x180874114: mov rcx, rdx
    rcx = v5483;

    // 0x180874117: mov rsi, rdx
    rsi = v5483;

    // 0x18087412e: or r11, rcx
    r11 = v5522;

    // 0x180874133: mov rcx, rsi
    rcx = v5531;

    // 0x18087414a: or r11, rax
    r11 = v5622;

    // 0x180874154: mov rax, rbx
    rax = v4622;

    // 0x18087416e: mov rcx, rsi
    rcx = v5531;

    // 0x180874171: sub rcx, rbx
    rcx = v5677;

    // 0x1808741a2: or rdx, rcx
    rdx = v5749;

    // 0x1808741af: mov rsi, rdx
    rsi = v5779;

    // 0x1808741b2: mov rbx, rdx
    rbx = v5779;

    // 0x1808741b5: xor rsi, rax
    rsi = v5786;

    // 0x1808741bc: mov rcx, rsi
    rcx = v5799;

    // 0x1808741c3: mov rdx, rsi
    rdx = v5799;

    // 0x1808741de: mov rsi, rbx
    rsi = v5790;

    // 0x1808741e1: xor rsi, rax
    rsi = v5839;

    // 0x1808741e8: mov rcx, rsi
    rcx = v5850;

    // 0x1808741ef: mov rdi, rsi
    rdi = v5850;

    // 0x180874203: mov r9, rbx
    r9 = v5790;

    // 0x180874206: xor r9, r8
    r9 = v5879;

    // 0x18087420d: mov rcx, r9
    rcx = v5890;

    // 0x180874214: mov r10, r9
    r10 = v5890;

    // 0x180874270: mov r9, rbx
    r9 = v5790;

    // 0x180874273: xor r9, rsi
    r9 = v6005;

    // 0x18087427a: mov rcx, r9
    rcx = v6027;

    // 0x180874281: mov r10, r9
    r10 = v6027;

    // 0x1808742b1: or rcx, r8
    rcx = v5985;

    // 0x1808742c2: mov r9, rbx
    r9 = v5790;

    // 0x1808742c5: xor r9, r8
    r9 = v6119;

    // 0x1808742cc: mov rcx, r9
    rcx = v6130;

    // 0x1808742d3: mov r10, r9
    r10 = v6130;

    // 0x180874307: mov rdi, rcx
    rdi = v6211;

    // 0x180874318: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3079;

    // 0x18087431f: mov rdx, rbx
    rdx = v6233;

    // 0x180874322: xor rdx, r8
    rdx = v6231;

    // 0x180874329: mov rcx, rdx
    rcx = v6244;

    // 0x180874330: mov rsi, rdx
    rsi = v6244;

    // 0x180874347: mov r10, rbx
    r10 = v6233;

    // 0x18087434a: xor r10, r9
    r10 = v6280;

    // 0x180874351: mov rcx, r10
    rcx = v6291;

    // 0x180874358: mov rdx, r10
    rdx = v6291;

    // 0x18087437a: mov r9, rbx
    r9 = v6233;

    // 0x18087437d: xor r9, r8
    r9 = v6342;

    // 0x180874384: mov rcx, r9
    rcx = v6353;

    // 0x18087438b: mov r10, r9
    r10 = v6353;

    // 0x1808743b9: imul rax, rdi
    rax = v5961;

    // 0x1808743d0: mov r9, rbx
    r9 = v6233;

    // 0x1808743d3: xor r9, r8
    r9 = v6438;

    // 0x1808743da: mov rcx, r9
    rcx = v6449;

    // 0x1808743e1: mov r10, r9
    r10 = v6449;

    // 0x18087440c: mov rdi, rcx
    rdi = v6510;

    // 0x18087441d: mov r8, rbx
    r8 = v6233;

    // 0x180874420: xor r8, rsi
    r8 = v6530;

    // 0x180874427: mov rcx, r8
    rcx = v6541;

    // 0x18087442e: mov r9, r8
    r9 = v6541;

    // 0x180874449: mov rcx, r9
    rcx = v6581;

    // 0x180874460: add r14, rax
    r14 = v6418;

    // 0x18087446d: mov rax, qword ptr [rbp - 0x30]
    rax = v3554;

    // 0x180874471: mov r8, rax
    r8 = v6633;

    // 0x180874474: xor r8, rsi
    r8 = v6631;

    // 0x18087447b: mov rcx, r8
    rcx = v6644;

    // 0x180874482: mov rdx, r8
    rdx = v6644;

    // 0x180874496: mov r10, rax
    r10 = v6633;

    // 0x180874499: mov rdi, rax
    rdi = v6633;

    // 0x18087449c: xor r10, r9
    r10 = v6673;

    // 0x1808744a3: mov rcx, r10
    rcx = v6686;

    // 0x1808744aa: mov rax, r10
    rax = v6686;

    // 0x1808744c2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2871;

    // 0x1808744e4: mov rcx, rbx
    rcx = v6774;

    // 0x1808744e7: imul rcx, rsi
    rcx = v6782;

    // 0x1808744eb: mov r8, rcx
    r8 = v6784;

    // 0x18087451b: mov r9, rdi
    r9 = v6677;

    // 0x18087451e: xor r9, rdx
    r9 = v6834;

    // 0x180874525: mov rcx, r9
    rcx = v6845;

    // 0x18087452c: mov r10, r9
    r10 = v6845;

    // 0x180874568: mov r10, rdi
    r10 = v6677;

    // 0x18087456b: xor r10, r9
    r10 = v6929;

    // 0x180874572: mov rcx, r10
    rcx = v6940;

    // 0x180874579: mov r15, r10
    r15 = v6940;

    // 0x1808745ba: mov r15, qword ptr [rbp - 0x78]
    r15 = v4952;

    // 0x1808745be: xor r15, r10
    r15 = v7029;

    // 0x1808745c5: mov rcx, r15
    rcx = v7040;

    // 0x1808745cc: mov rax, r15
    rax = v7040;

    // 0x1808745f7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2805;

    // 0x1808745fb: mov r15, rdi
    r15 = v7114;

    // 0x1808745fe: xor r15, r9
    r15 = t6;

    // 0x180874601: imul r15, r9
    r15 = t7;

    // 0x180874605: mov rcx, r15
    rcx = v7125;

    // 0x180874608: shr rcx, 0x3c
    rcx = t8;

    // 0x18087460c: mov r10, r15
    r10 = v7125;

    // 0x18087460f: shr r10, 0x20
    r10 = t9;

    // 0x180874613: shr r10, cl
    r10 = t10;

    // 0x180874623: xor r10, r15
    r10 = t11;

    // 0x180874626: imul r10, r9
    r10 = t12;

    // 0x180874634: mov r15, rdi
    r15 = v7114;

    // 0x180874637: xor r15, r9
    r15 = t13;

    // 0x18087463a: imul r15, r9
    r15 = t14;

    // 0x18087463e: mov rcx, r15
    rcx = v7186;

    // 0x180874641: shr rcx, 0x3c
    rcx = t15;

    // 0x180874645: mov rdx, r15
    rdx = v7186;

    // 0x180874648: shr rdx, 0x20
    rdx = t16;

    // 0x18087464c: shr rdx, cl
    rdx = t17;

    // 0x18087464f: xor rdx, r15
    rdx = t18;

    // 0x180874652: imul rdx, r9
    rdx = t19;

    // 0x180874656: xor r10, rdx
    r10 = t20;

    // 0x180874663: xor r9, r10
    r9 = t21;

    // 0x180874670: mov r12, rdi
    r12 = v7114;

    // 0x180874673: xor r12, r15
    r12 = t22;

    // 0x180874676: imul r12, r15
    r12 = t23;

    // 0x18087467a: mov rcx, r12
    rcx = v7253;

    // 0x18087467d: shr rcx, 0x3c
    rcx = t24;

    // 0x180874681: mov r10, r12
    r10 = v7253;

    // 0x180874684: shr r10, 0x20
    r10 = t25;

    // 0x180874688: shr r10, cl
    r10 = t26;

    // 0x18087468b: xor r10, r12
    r10 = t27;

    // 0x18087468e: imul r10, r15
    r10 = t28;

    // 0x180874692: xor r10, rdx
    r10 = t29;

    // 0x18087469f: mov rax, rdi
    rax = v7114;

    // 0x1808746a2: xor rax, r15
    rax = t30;

    // 0x1808746a5: imul rax, r15
    rax = t31;

    // 0x1808746a9: mov rcx, rax
    rcx = v7311;

    // 0x1808746ac: shr rcx, 0x3c
    rcx = t32;

    // 0x1808746b0: mov r12, rax
    r12 = v7311;

    // 0x1808746b3: shr r12, 0x20
    r12 = t33;

    // 0x1808746b7: shr r12, cl
    r12 = t34;

    // 0x1808746c4: xor rcx, r10
    rcx = t35;

    // 0x1808746c7: or rcx, r9
    rcx = t36;

    // 0x1808746ca: xor r12, rax
    r12 = t37;

    // 0x1808746cd: imul r12, r15
    r12 = t38;

    // 0x1808746d1: xor r12, rdx
    r12 = t39;

    // 0x1808746de: xor rax, r12
    rax = t40;

    // 0x1808746e1: mov r15, qword ptr [rbp - 0x60]
    r15 = v2920;

    // 0x1808746ec: imul r13, rsi
    r13 = v7156;

    // 0x1808746f0: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2871;

    // 0x1808746f7: mov r12, qword ptr [rbp - 0x90]
    r12 = v2890;

    // 0x180874701: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4543;

    // 0x18087471a: or r9, r11
    r9 = v7431;

    // 0x18087472b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6784;

    // 0x18087473c: or rax, rcx
    rax = t41;

    // 0x18087473f: sete r15b
    r15 = t42;

    // 0x18087474d: xor rdi, rax
    rdi = t43;

    // 0x180874750: imul rdi, rax
    rdi = t44;

    // 0x180874754: mov rcx, rdi
    rcx = v7522;

    // 0x180874757: shr rcx, 0x3c
    rcx = t45;

    // 0x18087475b: mov r10, rdi
    r10 = v7522;

    // 0x18087475e: shr r10, 0x20
    r10 = t46;

    // 0x180874762: shr r10, cl
    r10 = t47;

    // 0x180874765: xor r10, rdi
    r10 = t48;

    // 0x180874768: imul r10, rax
    r10 = t49;

    // 0x18087476c: xor r10, rdx
    r10 = t50;

    // 0x18087476f: sub r10, r14
    r10 = t51;

    // 0x180874772: sub r10, rsi
    r10 = t52;

    // 0x180874775: sub r10, r13
    r10 = t53;

    // 0x180874778: sub r10, rbx
    r10 = v7585;

    // 0x180874785: add rax, r10
    rax = t54;

    // 0x180874795: add r14, rbx
    r14 = v7627;

    // 0x1808747b3: add rcx, rax
    rcx = v7645;

    // 0x1808747ba: mov rax, qword ptr [rbp - 0x118]
    rax = v6905;

    // 0x1808747c8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x1808747cc: mov r9, qword ptr [rbp - 0x30]
    r9 = v3554;

    // 0x1808747d0: sub rdx, r9
    rdx = v7703;

    // 0x1808747d3: or r15, r11
    r15 = v7431;

    // 0x1808747e4: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5116;

    // 0x1808747eb: or rcx, qword ptr [rbp - 0x98]
    rcx = v5021;

    // 0x1808747f2: or rcx, qword ptr [rbp - 0x128]
    rcx = v5209;

    // 0x180874806: mov dil, byte ptr [rbp - 0x50]
    rdi = t55;

    // 0x18087480a: or dil, bl
    rdi = t55;

    // 0x180874820: or rax, r15
    rax = v7715;

    // 0x180874827: add rax, r9
    rax = v7705;

    // 0x180874849: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4952;

    // 0x18087484d: mov r8, rdi
    r8 = v7857;

    // 0x180874850: xor r8, rsi
    r8 = v7855;

    // 0x180874857: mov rcx, r8
    rcx = v7868;

    // 0x18087485e: mov rdx, r8
    rdx = v7868;

    // 0x180874886: mov rsi, rdi
    rsi = v7857;

    // 0x180874889: xor rsi, rax
    rsi = v7918;

    // 0x180874890: mov rcx, rsi
    rcx = v7929;

    // 0x180874897: mov rdi, rsi
    rdi = v7929;

    // 0x1808748cb: mov r9, qword ptr [rbp - 0x168]
    r9 = v3053;

    // 0x1808748d2: and eax, r9d
    rax = t56;

    // 0x1808748d5: add eax, eax
    rax = t57;

    // 0x1808748d7: lea ecx, [rbx + r9]
    rcx = t58;

    // 0x1808748db: mov edx, ecx
    rdx = t58;

    // 0x1808748dd: sub ecx, eax
    rcx = t59;

    // 0x1808748df: mov rsi, r9
    rsi = v8008;

    // 0x1808748e2: shr rsi, 0x1a
    rsi = t60;

    // 0x1808748e6: mov rax, rbx
    rax = v7998;

    // 0x1808748ed: and esi, eax
    rsi = t61;

    // 0x1808748ef: xor r11, r9
    r11 = t62;

    // 0x1808748f2: mov rax, qword ptr [rbp - 0x18]
    rax = v2973;

    // 0x1808748f6: sub rax, r11
    rax = t63;

    // 0x1808748fd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6510;

    // 0x180874901: or rdi, qword ptr [rbp - 0x48]
    rdi = v6754;

    // 0x180874909: mov r12, qword ptr [rbp - 0x20]
    r12 = v6211;

    // 0x18087490d: or r12, rdi
    r12 = v8115;

    // 0x180874910: mov rdi, r12
    rdi = v8117;

    // 0x180874913: imul rdi, rax
    rdi = v8076;

    // 0x18087491e: add r11, rdi
    r11 = t64;

    // 0x180874921: mov r8d, r9d
    r8 = t65;

    // 0x18087492a: and r8d, r10d
    r8 = t66;

    // 0x18087492d: and edx, r10d
    rdx = t67;

    // 0x180874930: and ecx, r10d
    rcx = t68;

    // 0x180874933: mov rax, r9
    rax = v8008;

    // 0x180874936: shr rax, 0x1b
    rax = t69;

    // 0x18087493a: mov rdi, rbx
    rdi = v7998;

    // 0x180874941: lea r15d, [rdi + rax]
    r15 = t70;

    // 0x180874945: and eax, r10d
    rax = t71;

    // 0x18087494e: seta r14b
    r14 = t72;

    // 0x180874957: seta r13b
    r13 = t73;

    // 0x18087495b: add r15d, r14d
    r15 = t74;

    // 0x18087495e: mov r8d, r15d
    r8 = t74;

    // 0x180874961: sub r15d, esi
    r15 = t75;

    // 0x180874964: sub r15d, r13d
    r15 = t76;

    // 0x180874967: mov r10d, r15d
    r10 = t76;

    // 0x18087496a: shl r15, 0x1b
    r15 = t77;

    // 0x18087496e: or rcx, r15
    rcx = t78;

    // 0x180874971: mov r15, r9
    r15 = v8008;

    // 0x180874974: shr r9, 0x35
    r9 = t79;

    // 0x180874978: mov rdx, rbx
    rdx = v7998;

    // 0x18087497f: and r9d, ebx
    r9 = t80;

    // 0x180874987: and r8d, ebx
    r8 = t81;

    // 0x18087498a: and r10d, ebx
    r10 = t82;

    // 0x18087498d: shr r15, 0x36
    r15 = t83;

    // 0x18087499a: seta bl
    rbx = t84;

    // 0x18087499d: add edi, r14d
    rdi = t85;

    // 0x1808749a8: sete al
    rax = t86;

    // 0x1808749ab: and eax, r14d
    rax = t87;

    // 0x1808749ae: or eax, ebx
    rax = t88;

    // 0x1808749b5: seta dil
    rdi = t89;

    // 0x1808749b9: add esi, r13d
    rsi = t90;

    // 0x1808749bc: neg esi
    rsi = t91;

    // 0x1808749c6: sete bl
    rbx = t92;

    // 0x1808749c9: and ebx, r13d
    rbx = t93;

    // 0x1808749cc: or ebx, edi
    rbx = t94;

    // 0x1808749ce: add ebx, r9d
    rbx = t95;

    // 0x1808749d1: add edx, r15d
    rdx = t96;

    // 0x1808749d4: add edx, eax
    rdx = t97;

    // 0x1808749d6: sub edx, ebx
    rdx = t98;

    // 0x1808749d8: shl rdx, 0x36
    rdx = t99;

    // 0x1808749e6: and rcx, rax
    rcx = t100;

    // 0x1808749e9: sub rcx, r11
    rcx = t101;

    // 0x1808749ec: add rcx, rdx
    rcx = t102;

    // 0x1808749ef: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8076;

    // 0x1808749fa: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7385;

    // 0x1808749fe: imul rcx, rsi
    rcx = v8529;

    // 0x180874a02: add r11, rcx
    r11 = t103;

    // 0x180874a05: sub rdx, rcx
    rdx = t104;

    // 0x180874a08: mov r10, qword ptr [rbp - 0x40]
    r10 = v7433;

    // 0x180874a0c: mov rax, r10
    rax = v8569;

    // 0x180874a0f: or rax, qword ptr [rbp - 0x70]
    rax = v7715;

    // 0x180874a17: add rdx, r11
    rdx = v8553;

    // 0x180874a1e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2986;

    // 0x180874a25: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5790;

    // 0x180874a2c: sub rdi, r11
    rdi = v8603;

    // 0x180874a2f: imul r12, rdi
    r12 = v8607;

    // 0x180874a33: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2805;

    // 0x180874a37: sub rdx, r11
    rdx = v8619;

    // 0x180874a3a: sub rdx, r12
    rdx = t105;

    // 0x180874a3d: sub rdi, r12
    rdi = t106;

    // 0x180874a40: lea rcx, [r12 + r11]
    rcx = v8615;

    // 0x180874a44: imul rdx, rsi
    rdx = v8629;

    // 0x180874a48: add rcx, rdx
    rcx = t107;

    // 0x180874a4b: sub rdi, rdx
    rdi = t108;

    // 0x180874a52: add rdi, rcx
    rdi = v8651;

    // 0x180874a5c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2844;

    // 0x180874a63: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4622;

    // 0x180874a6a: sub rdi, r8
    rdi = v8690;

    // 0x180874a6d: mov rax, qword ptr [rbp - 0xd0]
    rax = v7431;

    // 0x180874a74: mov r9, qword ptr [rbp - 0x48]
    r9 = v6754;

    // 0x180874a78: or rax, r9
    rax = v8704;

    // 0x180874a7f: or rax, qword ptr [rbp - 0x28]
    rax = v8706;

    // 0x180874a83: or rax, qword ptr [rbp - 0xd8]
    rax = v8724;

    // 0x180874a8d: mov r14, qword ptr [rbp - 0x58]
    r14 = v6194;

    // 0x180874a91: or r14, rax
    r14 = v8738;

    // 0x180874a94: or rax, r10
    rax = v8738;

    // 0x180874a9e: mov rbx, rax
    rbx = v8754;

    // 0x180874aaf: mov rdx, r11
    rdx = v8605;

    // 0x180874ab2: xor rdx, rax
    rdx = v8781;

    // 0x180874ab9: mov rcx, rdx
    rcx = v8792;

    // 0x180874ac0: mov rsi, rdx
    rsi = v8792;

    // 0x180874aca: imul rbx, rdi
    rbx = v8694;

    // 0x180874adf: mov rdx, r11
    rdx = v8605;

    // 0x180874ae2: xor rdx, rax
    rdx = v8836;

    // 0x180874ae9: mov rcx, rdx
    rcx = v8847;

    // 0x180874af0: mov r11, rdx
    r11 = v8847;

    // 0x180874b0e: add rax, qword ptr [rbp - 0x190]
    rax = t109;

    // 0x180874b30: add rax, rcx
    rax = t110;

    // 0x180874b33: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6090;

    // 0x180874b3a: or rcx, qword ptr [rbp - 0x140]
    rcx = v5992;

    // 0x180874b41: or r14, rcx
    r14 = v8747;

    // 0x180874b5f: mov rcx, r14
    rcx = v8936;

    // 0x180874b62: or rcx, r10
    rcx = v8959;

    // 0x180874b69: imul rax, rcx
    rax = v8919;

    // 0x180874b6d: add rdx, rax
    rdx = v8979;

    // 0x180874b8b: add rbx, r8
    rbx = v8821;

    // 0x180874b8e: mov r13, qword ptr [rbp - 0x170]
    r13 = v3181;

    // 0x180874b99: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3014;

    // 0x180874ba0: sub r13, rcx
    r13 = t111;

    // 0x180874ba3: mov r8, r9
    r8 = v8704;

    // 0x180874ba6: imul r8, r13
    r8 = v9024;

    // 0x180874baa: add rcx, r8
    rcx = t112;

    // 0x180874bc1: mov r10, rax
    r10 = v9002;

    // 0x180874bdc: mov r14, qword ptr [rbp - 0x178]
    r14 = v3161;

    // 0x180874bf0: or rsi, r10
    rsi = v9068;

    // 0x180874c03: mov r10, qword ptr [rbp - 0x100]
    r10 = v2673;

    // 0x180874c0a: mov r15, qword ptr [rbp - 0x80]
    r15 = v7675;

    // 0x180874c11: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7827;

    // 0x180874c1c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8584;

    // 0x180874c24: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8671;

    // 0x180874c68: mov rax, qword ptr [rbp - 0xc0]
    rax = v9038;

    // 0x180874c6f: sub rsi, rax
    rsi = t113;

    // 0x180874c72: add rsi, rcx
    rsi = v9315;

    // 0x180874c75: imul rsi, qword ptr [rbp - 0x10]
    rsi = v9323;

    // 0x180874c7a: add r8, rsi
    r8 = t114;

    // 0x180874c7d: sub r13, r8
    r13 = t115;

    // 0x180874c85: add r8, r13
    r8 = v9335;

    // 0x180874c88: neg r8
    r8 = t116;

    // 0x180874c90: add rsi, rax
    rsi = t117;

    // 0x180874c93: add rsi, r13
    rsi = v9375;

    // 0x180874c96: add rsi, r8
    rsi = v9383;

    // 0x180874cc6: add rdx, qword ptr [rbp - 0x1a0]
    rdx = t118;

    // 0x180874ccd: add rdx, rcx
    rdx = t119;

    // 0x180874cd0: imul rdx, qword ptr [rbp - 0x58]
    rdx = v9432;

    // 0x180874ce2: add rcx, rdx
    rcx = v9440;

    // 0x180874d0b: mov r15, r8
    r15 = v9484;

    // 0x180874d0e: and r15, rax
    r15 = v9492;

    // 0x180874d11: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4622;

    // 0x180874d18: mov rcx, r12
    rcx = v9503;

    // 0x180874d22: mov r14, r15
    r14 = v9496;

    // 0x180874d29: mov r11, r8
    r11 = v9484;

    // 0x180874d39: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5705;

    // 0x180874d4c: mov rdi, r8
    rdi = v9484;

    // 0x180874d63: mov r9, r15
    r9 = v9496;

    // 0x180874d6a: mov rsi, r14
    rsi = v9523;

    // 0x180874d71: mov r13, r11
    r13 = v9536;

    // 0x180874d78: mov rax, r13
    rax = v9622;

    // 0x180874d7f: add rax, r9
    rax = v9607;

    // 0x180874d82: mov rdx, rax
    rdx = v9635;

    // 0x180874d85: add rax, rsi
    rax = v9613;

    // 0x180874d91: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5705;

    // 0x180874dec: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9645;

    // 0x180874e04: or r10, rcx
    r10 = v9831;

    // 0x180874e15: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5790;

    // 0x180874e1c: sub rax, rcx
    rax = v9870;

    // 0x180874e1f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6211;

    // 0x180874e27: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3040;

    // 0x180874e2e: sub rdx, rcx
    rdx = v9890;

    // 0x180874e31: add rcx, rax
    rcx = v9886;

    // 0x180874e34: sub rdx, rax
    rdx = v9892;

    // 0x180874e37: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8754;

    // 0x180874e3e: imul rdx, rsi
    rdx = v9908;

    // 0x180874e42: add rdx, rcx
    rdx = v9918;

    // 0x180874e45: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x180874e54: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3066;

    // 0x180874e5b: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3558;

    // 0x180874e62: sub rax, rcx
    rax = v9943;

    // 0x180874e65: imul rax, rsi
    rax = v9947;

    // 0x180874e69: add rax, rcx
    rax = v9955;

    // 0x180874e82: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4197;

    // 0x180874e8d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3079;

    // 0x180874e94: sub rcx, rsi
    rcx = v9984;

    // 0x180874e97: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6754;

    // 0x180874e9f: sub rdi, rsi
    rdi = v9982;

    // 0x180874ea2: sub rdi, rdx
    rdi = v10004;

    // 0x180874ea5: mov r15, qword ptr [rbp - 0x10]
    r15 = v7385;

    // 0x180874ead: add rdi, rdx
    rdi = v10000;

    // 0x180874eb8: sub rcx, rdi
    rcx = v9990;

    // 0x180874ebb: mov r13, qword ptr [rbp - 0x40]
    r13 = v7433;

    // 0x180874ec3: add rdx, rcx
    rdx = v10050;

    // 0x180874ec6: add rcx, rdi
    rcx = v10026;

    // 0x180874ec9: sub rsi, rcx
    rsi = v10036;

    // 0x180874ed4: add rdx, rsi
    rdx = v10078;

    // 0x180874eda: sub rcx, rsi
    rcx = v10090;

    // 0x180874edd: mov r14, qword ptr [rbp - 0xd8]
    r14 = v7653;

    // 0x180874ee8: add rcx, rdx
    rcx = v10082;

    // 0x180874ef5: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v3105;

    // 0x180874efc: sub r10, rsi
    r10 = v10124;

    // 0x180874f04: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3092;

    // 0x180874f0b: sbb r8, rdi
    r8 = v10136;

    // 0x180874f0e: mov r9, qword ptr [rbp - 0x90]
    r9 = v2890;

    // 0x180874f35: mov rax, qword ptr [rbp - 0x60]
    rax = v2920;

    // 0x180874f3b: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4543;

    // 0x180874f4c: or rax, r9
    rax = v10148;

    // 0x180874f4f: or rax, r14
    rax = v10106;

    // 0x180874f52: or rax, r11
    rax = v10209;

    // 0x180874f55: or rax, rdx
    rax = v10200;

    // 0x180874f5f: add rdx, r8
    rdx = v10253;

    // 0x180874f62: add rax, rsi
    rax = v10122;

    // 0x180874f80: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5941;

    // 0x180874f87: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6581;

    // 0x180874fa3: add rax, rcx
    rax = v10319;

    // 0x180874fa6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8706;

    // 0x180874faa: or rdx, r13
    rdx = v10353;

    // 0x180874fba: imul rdx, rcx
    rdx = v10364;

    // 0x180874fe7: imul rax, rbx
    rax = v10413;

    // 0x180874ffc: imul rsi, rbx
    rsi = v10427;

    // 0x18087500e: imul rcx, qword ptr [rbp - 0x30]
    rcx = v10435;

    // 0x180875023: imul rdi, r15
    rdi = v10451;

    // 0x180875035: sub rsi, rdx
    rsi = v10463;

    // 0x18087504f: add rcx, rdx
    rcx = v10513;

    // 0x180875052: add rcx, r8
    rcx = v10521;

    // 0x18087506d: pop rbp
    rbp = v2057;

    // 0x1803b081b: mov rsp, r12
    rsp = v9930;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9196;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9209;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9222;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9010;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8983;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9391;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9454;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9922;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9959;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10112;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18016cbfe: mov rsi, r9
    rsi = v10609;

    // 0x18016cc01: mov rbx, r8
    rbx = v10587;

    // 0x18016cc04: mov r11, rcx
    r11 = v10595;

    // 0x18016cc11: mov r8, rcx
    r8 = v10595;

    // 0x18016cc14: imul r8, rax
    r8 = t120;

    // 0x18016cc18: mov r13, r8
    r13 = v10773;

    // 0x18016cc1b: shr r13, 0x20
    r13 = t121;

    // 0x18016cc1f: mov rcx, r8
    rcx = v10773;

    // 0x18016cc22: shr rcx, 0x3c
    rcx = t122;

    // 0x18016cc26: shr r13, cl
    r13 = t123;

    // 0x18016cc29: xor r13, r8
    r13 = t124;

    // 0x18016cc2c: imul r13, rax
    r13 = t125;

    // 0x18016cc30: xor r13, r11
    r13 = t126;

    // 0x18016cc33: mov r9, qword ptr [r9]
    r9 = 0x0;

    // 0x18016cc3a: mov r15, rbx
    r15 = v10765;

    // 0x18016cc3d: sub r12, r9
    r12 = v10822;

    // 0x18016cc40: imul eax, r13d, 0x75
    rax = t127;

    // 0x18016cc44: xor al, 0x12
    rax = t128;

    // 0x18016cc46: mov ecx, eax
    rcx = t129;

    // 0x18016cc4b: sub r15, r9
    r15 = v10824;

    // 0x18016cc58: imul rcx, r13
    rcx = t130;

    // 0x18016cc66: xor r8, rcx
    r8 = t131;

    // 0x18016cc6d: sub r10, r9
    r10 = v10879;

    // 0x18016cc70: mov ecx, eax
    rcx = t132;

    // 0x18016cc72: sar r10, cl
    r10 = 0x0;

    // 0x18016cc75: mov rbp, r10
    rbp = v10892;

    // 0x18016cc78: mov ecx, r8d
    rcx = t133;

    // 0x18016cc7e: add r12, r8
    r12 = v10872;

    // 0x18016cc8b: imul rcx, r13
    rcx = t134;

    // 0x18016cc99: xor r8, rcx
    r8 = t135;

    // 0x18016cc9c: mov rcx, r8
    rcx = v10927;

    // 0x18016cc9f: sub rcx, rbp
    rcx = v10934;

    // 0x18016cca2: add rbp, r10
    rbp = v10892;

    // 0x18016cca8: cmovbe rbp, r12
    rbp = t136;

    // 0x18016ccaf: cmova rbp, r8
    rbp = t137;

    // 0x18016ccb3: mov rdi, rdx
    rdi = v10597;

    // 0x18016ccb6: mov rdx, rbp
    rdx = v10970;

    // 0x18016ccb9: mov ecx, eax
    rcx = t138;

    // 0x18016ccbb: shl rdx, cl
    rdx = t139;

    // 0x18016ccc8: imul rax, r13
    rax = t140;

    // 0x18016ccdb: xor rcx, r11
    rcx = t141;

    // 0x18016ccde: xor rcx, rax
    rcx = t142;

    // 0x18016cceb: imul rax, r13
    rax = t143;

    // 0x18016ccf6: sub r8, rax
    r8 = t144;

    // 0x18016ccf9: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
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
    *(uint8_t*)0x7fff001fee7f = t152;
    *(uint8_t*)0x7fff001fee7e = t153;
    *(uint8_t*)0x7fff001fee7d = t154;
    *(uint8_t*)0x7fff001fee7c = t155;
    *(uint8_t*)0x7fff001fee7b = t156;
    *(uint8_t*)0x7fff001fee7a = t157;
    *(uint8_t*)0x7fff001fee79 = t158;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001feebf = t166;
    *(uint8_t*)0x7fff001feebe = t167;
    *(uint8_t*)0x7fff001feebd = t168;
    *(uint8_t*)0x7fff001feebc = t169;
    *(uint8_t*)0x7fff001feebb = t170;
    *(uint8_t*)0x7fff001feeba = t171;
    *(uint8_t*)0x7fff001feeb9 = t172;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t173;
    *(uint8_t*)0x7fff001feec6 = t174;
    *(uint8_t*)0x7fff001feec5 = t175;
    *(uint8_t*)0x7fff001feec4 = t176;
    *(uint8_t*)0x7fff001feec3 = t177;
    *(uint8_t*)0x7fff001feec2 = t178;
    *(uint8_t*)0x7fff001feec1 = t179;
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
    *(uint8_t*)0x7fff001feee7 = t180;
    *(uint8_t*)0x7fff001feee6 = t181;
    *(uint8_t*)0x7fff001feee5 = t182;
    *(uint8_t*)0x7fff001feee4 = t183;
    *(uint8_t*)0x7fff001feee3 = t184;
    *(uint8_t*)0x7fff001feee2 = t185;
    *(uint8_t*)0x7fff001feee1 = t186;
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
    *(uint8_t*)0x7fff001feeff = t187;
    *(uint8_t*)0x7fff001feefe = t188;
    *(uint8_t*)0x7fff001feefd = t189;
    *(uint8_t*)0x7fff001feefc = t190;
    *(uint8_t*)0x7fff001feefb = t191;
    *(uint8_t*)0x7fff001feefa = t192;
    *(uint8_t*)0x7fff001feef9 = t193;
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
    *(uint8_t*)0x7fff001fef0f = t194;
    *(uint8_t*)0x7fff001fef0e = t195;
    *(uint8_t*)0x7fff001fef0d = t196;
    *(uint8_t*)0x7fff001fef0c = t197;
    *(uint8_t*)0x7fff001fef0b = t198;
    *(uint8_t*)0x7fff001fef0a = t199;
    *(uint8_t*)0x7fff001fef09 = t200;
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
    *(uint8_t*)0x7fff001fef37 = t201;
    *(uint8_t*)0x7fff001fef36 = t202;
    *(uint8_t*)0x7fff001fef35 = t203;
    *(uint8_t*)0x7fff001fef34 = t204;
    *(uint8_t*)0x7fff001fef33 = t205;
    *(uint8_t*)0x7fff001fef32 = t206;
    *(uint8_t*)0x7fff001fef31 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef7f = t215;
    *(uint8_t*)0x7fff001fef7e = t216;
    *(uint8_t*)0x7fff001fef7d = t217;
    *(uint8_t*)0x7fff001fef7c = t218;
    *(uint8_t*)0x7fff001fef7b = t219;
    *(uint8_t*)0x7fff001fef7a = t220;
    *(uint8_t*)0x7fff001fef79 = t221;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t222;
    *(uint8_t*)0x7fff001fefbe = t223;
    *(uint8_t*)0x7fff001fefbd = t224;
    *(uint8_t*)0x7fff001fefbc = t225;
    *(uint8_t*)0x7fff001fefbb = t226;
    *(uint8_t*)0x7fff001fefba = t227;
    *(uint8_t*)0x7fff001fefb9 = t228;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c33a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181193cc4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181193cd5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808738da: push rbp
    *(uint8_t*)0x7fff001fee37 = t222;
    *(uint8_t*)0x7fff001fee36 = t223;
    *(uint8_t*)0x7fff001fee35 = t224;
    *(uint8_t*)0x7fff001fee34 = t225;
    *(uint8_t*)0x7fff001fee33 = t226;
    *(uint8_t*)0x7fff001fee32 = t227;
    *(uint8_t*)0x7fff001fee31 = t228;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808738e9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x32;
    *(uint8_t*)0x7fff001fed2e = 0xea;
    *(uint8_t*)0x7fff001fed2d = 0x5e;
    *(uint8_t*)0x7fff001fed2c = 0x49;
    *(uint8_t*)0x7fff001fed2b = 0x4e;
    *(uint8_t*)0x7fff001fed2a = 0x6c;
    *(uint8_t*)0x7fff001fed29 = 0x20;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x1808738f5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t229;
    *(uint8_t*)0x7fff001fedfe = t230;
    *(uint8_t*)0x7fff001fedfd = t231;
    *(uint8_t*)0x7fff001fedfc = t232;
    *(uint8_t*)0x7fff001fedfb = t233;
    *(uint8_t*)0x7fff001fedfa = t234;
    *(uint8_t*)0x7fff001fedf9 = t235;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1808738fe: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t236;
    *(uint8_t*)0x7fff001fedc6 = t237;
    *(uint8_t*)0x7fff001fedc5 = t238;
    *(uint8_t*)0x7fff001fedc4 = t239;
    *(uint8_t*)0x7fff001fedc3 = t240;
    *(uint8_t*)0x7fff001fedc2 = t241;
    *(uint8_t*)0x7fff001fedc1 = t242;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x180873907: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x7f;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xb6;
    *(uint64_t*)0x7fff001fec68 = v2831;

    // 0x180873926: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t243;
    *(uint8_t*)0x7fff001fed8e = t244;
    *(uint8_t*)0x7fff001fed8d = t245;
    *(uint8_t*)0x7fff001fed8c = t246;
    *(uint8_t*)0x7fff001fed8b = t247;
    *(uint8_t*)0x7fff001fed8a = t248;
    *(uint8_t*)0x7fff001fed89 = t249;
    *(uint64_t*)0x7fff001fed88 = v2844;

    // 0x180873941: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xacde8edc1f400580;

    // 0x180873947: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2890;

    // 0x18087395a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x30c7e9e27459a30;

    // 0x180873961: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2920;

    // 0x18087396f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x30c7e9e27459a2f;

    // 0x180873985: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2956;

    // 0x18087398e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t250;
    *(uint8_t*)0x7fff001fee1e = t251;
    *(uint8_t*)0x7fff001fee1d = t252;
    *(uint8_t*)0x7fff001fee1c = t253;
    *(uint8_t*)0x7fff001fee1b = t254;
    *(uint8_t*)0x7fff001fee1a = t255;
    *(uint8_t*)0x7fff001fee19 = t256;
    *(uint64_t*)0x7fff001fee18 = v2973;

    // 0x18087399a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t257;
    *(uint8_t*)0x7fff001fed7e = t258;
    *(uint8_t*)0x7fff001fed7d = t259;
    *(uint8_t*)0x7fff001fed7c = t260;
    *(uint8_t*)0x7fff001fed7b = t261;
    *(uint8_t*)0x7fff001fed7a = t262;
    *(uint8_t*)0x7fff001fed79 = t263;
    *(uint64_t*)0x7fff001fed78 = v2986;

    // 0x1808739a9: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t264;
    *(uint8_t*)0x7fff001feca6 = t265;
    *(uint8_t*)0x7fff001feca5 = t266;
    *(uint8_t*)0x7fff001feca4 = t267;
    *(uint8_t*)0x7fff001feca3 = t268;
    *(uint8_t*)0x7fff001feca2 = t269;
    *(uint8_t*)0x7fff001feca1 = t270;
    *(uint64_t*)0x7fff001feca0 = v2999;

    // 0x1808739c0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t271;
    *(uint8_t*)0x7fff001fed76 = t272;
    *(uint8_t*)0x7fff001fed75 = t273;
    *(uint8_t*)0x7fff001fed74 = t274;
    *(uint8_t*)0x7fff001fed73 = t275;
    *(uint8_t*)0x7fff001fed72 = t276;
    *(uint8_t*)0x7fff001fed71 = t277;
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x1808739cf: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t278;
    *(uint8_t*)0x7fff001fec96 = t279;
    *(uint8_t*)0x7fff001fec95 = t280;
    *(uint8_t*)0x7fff001fec94 = t281;
    *(uint8_t*)0x7fff001fec93 = t282;
    *(uint8_t*)0x7fff001fec92 = t283;
    *(uint8_t*)0x7fff001fec91 = t284;
    *(uint64_t*)0x7fff001fec90 = v3027;

    // 0x1808739de: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x60;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x4;
    *(uint64_t*)0x7fff001fec88 = v3040;

    // 0x1808739ed: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t285;
    *(uint8_t*)0x7fff001fecce = t286;
    *(uint8_t*)0x7fff001feccd = t287;
    *(uint8_t*)0x7fff001feccc = t288;
    *(uint8_t*)0x7fff001feccb = t289;
    *(uint8_t*)0x7fff001fecca = t290;
    *(uint8_t*)0x7fff001fecc9 = t291;
    *(uint64_t*)0x7fff001fecc8 = v3053;

    // 0x1808739fc: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t292;
    *(uint8_t*)0x7fff001fec86 = t293;
    *(uint8_t*)0x7fff001fec85 = t294;
    *(uint8_t*)0x7fff001fec84 = t295;
    *(uint8_t*)0x7fff001fec83 = t296;
    *(uint8_t*)0x7fff001fec82 = t297;
    *(uint8_t*)0x7fff001fec81 = t298;
    *(uint64_t*)0x7fff001fec80 = v3066;

    // 0x180873a0b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3079;

    // 0x180873a1a: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3092;

    // 0x180873a29: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3105;

    // 0x180873a4a: cmp ebx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873a6f: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873a99: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3250;

    // 0x180873aa0: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3241;

    // 0x180873ab8: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x4a;
    *(uint8_t*)0x7fff001fedce = 0xac;
    *(uint8_t*)0x7fff001fedcd = 0x15;
    *(uint8_t*)0x7fff001fedcc = 0x91;
    *(uint8_t*)0x7fff001fedcb = 0x46;
    *(uint8_t*)0x7fff001fedca = 0x49;
    *(uint8_t*)0x7fff001fedc9 = 0x30;
    *(uint64_t*)0x7fff001fedc8 = v2871;

    // 0x180873ac2: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3181;

    // 0x180873ad2: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873ae0: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3161;

    // 0x180873af4: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873b27: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3223;

    // 0x180873b41: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3012;

    // 0x180873b48: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3491;

    // 0x180873b91: cmp r8d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873ba7: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873bdd: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3683;

    // 0x180873bf4: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180873bf7: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3554;

    // 0x180873c02: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3558;

    // 0x180873c20: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873c30: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180873c37: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x180873c41: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873c58: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873c75: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873c82: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873ca9: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873cb6: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873d6b: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4197;

    // 0x180873e1c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4543;

    // 0x180873e83: cmp dword ptr [rbp - 0x40], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873e8c: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873ebe: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873ed5: cmp dword ptr [rbp - 0x10], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873ee0: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180873f82: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5021;

    // 0x180873f8d: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180873f9e: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4952;

    // 0x180873fd1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5116;

    // 0x180873fdc: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x180874022: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5209;

    // 0x180874031: mov dword ptr [rbp - 0xc4], edx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x18087403c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5240;

    // 0x180874091: movdqu xmmword ptr [r8 + rax], xmm0
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint128_t*)0x7fff001fec50 = 0x0;

    // 0x180874122: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x10;

    // 0x18087413a: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087414d: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4622;

    // 0x180874167: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5531;

    // 0x180874178: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5687;

    // 0x180874183: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5705;

    // 0x18087418a: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180874198: cmp rcx, rax
    *(bytes<0>*)<sym> = v5749;

    // 0x18087422f: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0xfc;
    *(uint8_t*)0x7fff001fecd6 = 0x11;
    *(uint8_t*)0x7fff001fecd5 = 0x7a;
    *(uint8_t*)0x7fff001fecd4 = 0x9e;
    *(uint8_t*)0x7fff001fecd3 = 0x3a;
    *(uint8_t*)0x7fff001fecd2 = 0xe9;
    *(uint8_t*)0x7fff001fecd1 = 0x48;
    *(uint64_t*)0x7fff001fecd0 = v5941;

    // 0x180874258: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5992;

    // 0x180874269: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5790;

    // 0x1808742a8: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6090;

    // 0x1808742f3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808742f9: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6194;

    // 0x18087430a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6211;

    // 0x1808743ff: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x18d0e391364d53e6;

    // 0x18087440f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6510;

    // 0x180874442: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x89;
    *(uint8_t*)0x7fff001fece6 = 0x96;
    *(uint8_t*)0x7fff001fece5 = 0xfd;
    *(uint8_t*)0x7fff001fece4 = 0xa8;
    *(uint8_t*)0x7fff001fece3 = 0x66;
    *(uint8_t*)0x7fff001fece2 = 0x18;
    *(uint8_t*)0x7fff001fece1 = 0x3b;
    *(uint64_t*)0x7fff001fece0 = v6581;

    // 0x1808744d3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6754;

    // 0x1808744ee: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6784;

    // 0x180874502: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x2b;
    *(uint8_t*)0x7fff001fed16 = 0x91;
    *(uint8_t*)0x7fff001fed15 = 0x34;
    *(uint8_t*)0x7fff001fed14 = 0x57;
    *(uint8_t*)0x7fff001fed13 = 0x73;
    *(uint8_t*)0x7fff001fed12 = 0x2e;
    *(uint8_t*)0x7fff001fed11 = 0xe2;
    *(uint64_t*)0x7fff001fed10 = v6810;

    // 0x18087450d: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180874536: mov qword ptr [r15 + r12], r11
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v5629;

    // 0x180874551: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xac;
    *(uint8_t*)0x7fff001fed1e = 0x52;
    *(uint8_t*)0x7fff001fed1d = 0x8e;
    *(uint8_t*)0x7fff001fed1c = 0x19;
    *(uint8_t*)0x7fff001fed1b = 0x8;
    *(uint8_t*)0x7fff001fed1a = 0xe8;
    *(uint8_t*)0x7fff001fed19 = 0x64;
    *(uint64_t*)0x7fff001fed18 = v6905;

    // 0x18087455b: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1808745a0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x3b;
    *(uint8_t*)0x7fff001fed26 = 0x9f;
    *(uint8_t*)0x7fff001fed25 = 0x2e;
    *(uint8_t*)0x7fff001fed24 = 0x39;
    *(uint8_t*)0x7fff001fed23 = 0x6c;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0xce;
    *(uint64_t*)0x7fff001fed20 = v6998;

    // 0x1808745aa: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1808746e8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7385;

    // 0x180874716: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7433;

    // 0x18087471d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7431;

    // 0x180874724: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7446;

    // 0x1808747ac: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7653;

    // 0x1808747b6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x54;
    *(uint8_t*)0x7fff001fedb6 = 0x7f;
    *(uint8_t*)0x7fff001fedb5 = 0x16;
    *(uint8_t*)0x7fff001fedb4 = 0xb9;
    *(uint8_t*)0x7fff001fedb3 = 0x23;
    *(uint8_t*)0x7fff001fedb2 = 0x63;
    *(uint8_t*)0x7fff001fedb1 = 0xbc;
    *(uint64_t*)0x7fff001fedb0 = v7675;

    // 0x1808747d6: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7715;

    // 0x18087482a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7827;

    // 0x1808748ab: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x6e;
    *(uint8_t*)0x7fff001fedbe = 0x82;
    *(uint8_t*)0x7fff001fedbd = 0x8c;
    *(uint8_t*)0x7fff001fedbc = 0x62;
    *(uint8_t*)0x7fff001fedbb = 0x75;
    *(uint8_t*)0x7fff001fedba = 0xf1;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v7969;

    // 0x1808748d2: and eax, r9d
    *(bytes<0>*)<sym> = t299;

    // 0x1808748d5: add eax, eax
    *(bytes<0>*)<sym> = t300;

    // 0x1808748d7: lea ecx, [rbx + r9]
    *(bytes<0>*)<sym> = t301;

    // 0x1808748dd: sub ecx, eax
    *(bytes<0>*)<sym> = t302;

    // 0x1808748ed: and esi, eax
    *(bytes<0>*)<sym> = t303;

    // 0x1808748f9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t304;
    *(uint8_t*)0x7fff001fee1e = t305;
    *(uint8_t*)0x7fff001fee1d = t306;
    *(uint8_t*)0x7fff001fee1c = t307;
    *(uint8_t*)0x7fff001fee1b = t308;
    *(uint8_t*)0x7fff001fee1a = t309;
    *(uint8_t*)0x7fff001fee19 = t310;
    *(uint64_t*)0x7fff001fee18 = v8076;

    // 0x180874905: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8097;

    // 0x180874917: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t311;
    *(uint8_t*)0x7fff001fed9e = t312;
    *(uint8_t*)0x7fff001fed9d = t313;
    *(uint8_t*)0x7fff001fed9c = t314;
    *(uint8_t*)0x7fff001fed9b = t315;
    *(uint8_t*)0x7fff001fed9a = t316;
    *(uint8_t*)0x7fff001fed99 = t317;
    *(uint64_t*)0x7fff001fed98 = v8126;

    // 0x180874921: mov r8d, r9d
    *(bytes<0>*)<sym> = t318;

    // 0x18087492a: and r8d, r10d
    *(bytes<0>*)<sym> = t319;

    // 0x18087492d: and edx, r10d
    *(bytes<0>*)<sym> = t320;

    // 0x180874930: and ecx, r10d
    *(bytes<0>*)<sym> = t321;

    // 0x180874941: lea r15d, [rdi + rax]
    *(bytes<0>*)<sym> = t322;

    // 0x180874945: and eax, r10d
    *(bytes<0>*)<sym> = t323;

    // 0x18087494b: cmp r8d, edx
    *(bytes<0>*)<sym> = t324;

    // 0x180874955: cmp ecx, edx
    *(bytes<0>*)<sym> = t325;

    // 0x18087495b: add r15d, r14d
    *(bytes<0>*)<sym> = t326;

    // 0x180874961: sub r15d, esi
    *(bytes<0>*)<sym> = t327;

    // 0x180874964: sub r15d, r13d
    *(bytes<0>*)<sym> = t328;

    // 0x18087497f: and r9d, ebx
    *(bytes<0>*)<sym> = t329;

    // 0x180874987: and r8d, ebx
    *(bytes<0>*)<sym> = t330;

    // 0x18087498a: and r10d, ebx
    *(bytes<0>*)<sym> = t331;

    // 0x180874997: cmp eax, r8d
    *(bytes<0>*)<sym> = t332;

    // 0x18087499d: add edi, r14d
    *(bytes<0>*)<sym> = t333;

    // 0x1808749a2: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t334;

    // 0x1808749ab: and eax, r14d
    *(bytes<0>*)<sym> = t335;

    // 0x1808749ae: or eax, ebx
    *(bytes<0>*)<sym> = t336;

    // 0x1808749b2: cmp r10d, r8d
    *(bytes<0>*)<sym> = t337;

    // 0x1808749b9: add esi, r13d
    *(bytes<0>*)<sym> = t338;

    // 0x1808749bc: neg esi
    *(bytes<0>*)<sym> = t339;

    // 0x1808749c0: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t340;

    // 0x1808749c9: and ebx, r13d
    *(bytes<0>*)<sym> = t341;

    // 0x1808749cc: or ebx, edi
    *(bytes<0>*)<sym> = t342;

    // 0x1808749ce: add ebx, r9d
    *(bytes<0>*)<sym> = t343;

    // 0x1808749d1: add edx, r15d
    *(bytes<0>*)<sym> = t344;

    // 0x1808749d4: add edx, eax
    *(bytes<0>*)<sym> = t345;

    // 0x1808749d6: sub edx, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x180874a1a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t347;
    *(uint8_t*)0x7fff001fee1e = t348;
    *(uint8_t*)0x7fff001fee1d = t349;
    *(uint8_t*)0x7fff001fee1c = t350;
    *(uint8_t*)0x7fff001fee1b = t351;
    *(uint8_t*)0x7fff001fee1a = t352;
    *(uint8_t*)0x7fff001fee19 = t353;
    *(uint64_t*)0x7fff001fee18 = v8584;

    // 0x180874a55: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t354;
    *(uint8_t*)0x7fff001fed7e = t355;
    *(uint8_t*)0x7fff001fed7d = t356;
    *(uint8_t*)0x7fff001fed7c = t357;
    *(uint8_t*)0x7fff001fed7b = t358;
    *(uint8_t*)0x7fff001fed7a = t359;
    *(uint8_t*)0x7fff001fed79 = t360;
    *(uint64_t*)0x7fff001fed78 = v8671;

    // 0x180874a7b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8706;

    // 0x180874a97: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8754;

    // 0x180874b65: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8961;

    // 0x180874bad: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t361;
    *(uint8_t*)0x7fff001fed76 = t362;
    *(uint8_t*)0x7fff001fed75 = t363;
    *(uint8_t*)0x7fff001fed74 = t364;
    *(uint8_t*)0x7fff001fed73 = t365;
    *(uint8_t*)0x7fff001fed72 = t366;
    *(uint8_t*)0x7fff001fed71 = t367;
    *(uint64_t*)0x7fff001fed70 = v9038;

    // 0x180874bd5: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180874c00: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180874c0e: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = 0x54;
    *(uint8_t*)0x7fff001fee46 = 0x7f;
    *(uint8_t*)0x7fff001fee45 = 0x16;
    *(uint8_t*)0x7fff001fee44 = 0xb9;
    *(uint8_t*)0x7fff001fee43 = 0x23;
    *(uint8_t*)0x7fff001fee42 = 0x63;
    *(uint8_t*)0x7fff001fee41 = 0xbc;
    *(uint64_t*)0x7fff001fee40 = v9183;

    // 0x180874c18: mov qword ptr [r10 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9196;

    // 0x180874c20: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t368;
    *(uint8_t*)0x7fff001feebe = t369;
    *(uint8_t*)0x7fff001feebd = t370;
    *(uint8_t*)0x7fff001feebc = t371;
    *(uint8_t*)0x7fff001feebb = t372;
    *(uint8_t*)0x7fff001feeba = t373;
    *(uint8_t*)0x7fff001feeb9 = t374;
    *(uint64_t*)0x7fff001feeb8 = v9209;

    // 0x180874c2b: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t375;
    *(uint8_t*)0x7fff001feec6 = t376;
    *(uint8_t*)0x7fff001feec5 = t377;
    *(uint8_t*)0x7fff001feec4 = t378;
    *(uint8_t*)0x7fff001feec3 = t379;
    *(uint8_t*)0x7fff001feec2 = t380;
    *(uint8_t*)0x7fff001feec1 = t381;
    *(uint64_t*)0x7fff001feec0 = v9222;

    // 0x180874c32: mov qword ptr [r10 + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t382;
    *(uint8_t*)0x7fff001feee6 = t383;
    *(uint8_t*)0x7fff001feee5 = t384;
    *(uint8_t*)0x7fff001feee4 = t385;
    *(uint8_t*)0x7fff001feee3 = t386;
    *(uint8_t*)0x7fff001feee2 = t387;
    *(uint8_t*)0x7fff001feee1 = t388;
    *(uint64_t*)0x7fff001feee0 = v9010;

    // 0x180874c3d: mov qword ptr [r10 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t389;
    *(uint8_t*)0x7fff001feefe = t390;
    *(uint8_t*)0x7fff001feefd = t391;
    *(uint8_t*)0x7fff001feefc = t392;
    *(uint8_t*)0x7fff001feefb = t393;
    *(uint8_t*)0x7fff001feefa = t394;
    *(uint8_t*)0x7fff001feef9 = t395;
    *(uint64_t*)0x7fff001feef8 = v8983;

    // 0x180874c46: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180874c99: mov qword ptr [r10 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t396;
    *(uint8_t*)0x7fff001fef0e = t397;
    *(uint8_t*)0x7fff001fef0d = t398;
    *(uint8_t*)0x7fff001fef0c = t399;
    *(uint8_t*)0x7fff001fef0b = t400;
    *(uint8_t*)0x7fff001fef0a = t401;
    *(uint8_t*)0x7fff001fef09 = t402;
    *(uint64_t*)0x7fff001fef08 = v9391;

    // 0x180874ce5: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t403;
    *(uint8_t*)0x7fff001fef36 = t404;
    *(uint8_t*)0x7fff001fef35 = t405;
    *(uint8_t*)0x7fff001fef34 = t406;
    *(uint8_t*)0x7fff001fef33 = t407;
    *(uint8_t*)0x7fff001fef32 = t408;
    *(uint8_t*)0x7fff001fef31 = t409;
    *(uint64_t*)0x7fff001fef30 = v9454;

    // 0x180874d43: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180874db0: add qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9645;

    // 0x180874dc5: cmp r9, rdx
    *(bytes<0>*)<sym> = v9607;

    // 0x180874de3: cmp rax, rdx
    *(bytes<0>*)<sym> = v9704;

    // 0x180874df6: cmp rcx, rax
    *(bytes<0>*)<sym> = v9831;

    // 0x180874e4c: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9922;

    // 0x180874e6c: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t410;
    *(uint8_t*)0x7fff001fef7e = t411;
    *(uint8_t*)0x7fff001fef7d = t412;
    *(uint8_t*)0x7fff001fef7c = t413;
    *(uint8_t*)0x7fff001fef7b = t414;
    *(uint8_t*)0x7fff001fef7a = t415;
    *(uint8_t*)0x7fff001fef79 = t416;
    *(uint64_t*)0x7fff001fef78 = v9959;

    // 0x180874f68: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v10112;

    // 0x180874f70: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v10278;

    // 0x180874f78: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v10270;

    // 0x180874fd5: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10394;

    // 0x1803b081e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x8;
    *(uint64_t*)0x7fff001fee38 = 0x1803b0823;

    // 0x1803b082b: call 0x18016cbee
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x8;
    *(uint64_t*)0x7fff001feff8 = 0x1803b0830;

    // 0x18016cbee: push r15
    *(uint8_t*)0x7fff001feff7 = t417;
    *(uint8_t*)0x7fff001feff6 = t418;
    *(uint8_t*)0x7fff001feff5 = t419;
    *(uint8_t*)0x7fff001feff4 = t420;
    *(uint8_t*)0x7fff001feff3 = t421;
    *(uint8_t*)0x7fff001feff2 = t422;
    *(uint8_t*)0x7fff001feff1 = t423;
    *(uint64_t*)0x7fff001feff0 = v10603;

    // 0x18016cbf0: push r14
    *(uint8_t*)0x7fff001fefef = t424;
    *(uint8_t*)0x7fff001fefee = t425;
    *(uint8_t*)0x7fff001fefed = t426;
    *(uint8_t*)0x7fff001fefec = t427;
    *(uint8_t*)0x7fff001fefeb = t428;
    *(uint8_t*)0x7fff001fefea = t429;
    *(uint8_t*)0x7fff001fefe9 = t430;
    *(uint64_t*)0x7fff001fefe8 = v10607;

    // 0x18016cbf2: push r13
    *(uint8_t*)0x7fff001fefe7 = t431;
    *(uint8_t*)0x7fff001fefe6 = t432;
    *(uint8_t*)0x7fff001fefe5 = t433;
    *(uint8_t*)0x7fff001fefe4 = t434;
    *(uint8_t*)0x7fff001fefe3 = t435;
    *(uint8_t*)0x7fff001fefe2 = t436;
    *(uint8_t*)0x7fff001fefe1 = t437;
    *(uint64_t*)0x7fff001fefe0 = v10627;

    // 0x18016cbf4: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10617;

    // 0x18016cbf6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t438;
    *(uint8_t*)0x7fff001fefd6 = t439;
    *(uint8_t*)0x7fff001fefd5 = t440;
    *(uint8_t*)0x7fff001fefd4 = t441;
    *(uint8_t*)0x7fff001fefd3 = t442;
    *(uint8_t*)0x7fff001fefd2 = t443;
    *(uint8_t*)0x7fff001fefd1 = t444;
    *(uint64_t*)0x7fff001fefd0 = v10623;

    // 0x18016cbf7: push rdi
    *(uint8_t*)0x7fff001fefcf = t445;
    *(uint8_t*)0x7fff001fefce = t446;
    *(uint8_t*)0x7fff001fefcd = t447;
    *(uint8_t*)0x7fff001fefcc = t448;
    *(uint8_t*)0x7fff001fefcb = t449;
    *(uint8_t*)0x7fff001fefca = t450;
    *(uint8_t*)0x7fff001fefc9 = t451;
    *(uint64_t*)0x7fff001fefc8 = v10581;

    // 0x18016cbf8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t452;
    *(uint8_t*)0x7fff001fefc6 = t453;
    *(uint8_t*)0x7fff001fefc5 = t454;
    *(uint8_t*)0x7fff001fefc4 = t455;
    *(uint8_t*)0x7fff001fefc3 = t456;
    *(uint8_t*)0x7fff001fefc2 = t457;
    *(uint8_t*)0x7fff001fefc1 = t458;
    *(uint64_t*)0x7fff001fefc0 = v10637;

    // 0x18016cbf9: push rbx
    *(uint8_t*)0x7fff001fefbf = t459;
    *(uint8_t*)0x7fff001fefbe = t460;
    *(uint8_t*)0x7fff001fefbd = t461;
    *(uint8_t*)0x7fff001fefbc = t462;
    *(uint8_t*)0x7fff001fefbb = t463;
    *(uint8_t*)0x7fff001fefba = t464;
    *(uint8_t*)0x7fff001fefb9 = t465;
    *(uint64_t*)0x7fff001fefb8 = v10615;

    // 0x18016cc40: imul eax, r13d, 0x75
    *(bytes<0>*)<sym> = t466;

    // 0x18016cc46: mov ecx, eax
    *(bytes<0>*)<sym> = t467;

    // 0x18016cc70: mov ecx, eax
    *(bytes<0>*)<sym> = t467;

    // 0x18016cc78: mov ecx, r8d
    *(bytes<0>*)<sym> = t468;

    // 0x18016cca5: cmp rbp, r12
    *(bytes<0>*)<sym> = t469;

    // 0x18016ccac: cmp r10, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x18016ccb9: mov ecx, eax
    *(bytes<0>*)<sym> = t467;

    // 0x18016ccd6: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fefb7 = t471;
    *(uint8_t*)0x7fff001fefb6 = t472;
    *(uint8_t*)0x7fff001fefb5 = t473;
    *(uint8_t*)0x7fff001fefb4 = t474;
    *(uint8_t*)0x7fff001fefb3 = t475;
    *(uint8_t*)0x7fff001fefb2 = t476;
    *(uint8_t*)0x7fff001fefb1 = t477;
    *(uint64_t*)0x7fff001fefb0 = v10767;

    // 0x18016ccf9: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x16;
    *(uint8_t*)0x7fff001fef89 = 0xcc;
    *(uint64_t*)0x7fff001fef88 = 0x18016ccfc;

    // 0xfaa1caa0afd0035d: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t478;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t478;

    // 0xfaa1caa0afd0035f: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t479;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t479;

    // 0xfaa1caa0afd00361: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t480;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t480;

    // 0xfaa1caa0afd00363: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t481;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t481;

    // 0xfaa1caa0afd00365: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t482;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t482;

    // 0xfaa1caa0afd00367: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t483;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t483;

    // 0xfaa1caa0afd00369: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t484;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t484;

    // 0xfaa1caa0afd0036b: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t485;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t485;

    // 0xfaa1caa0afd0036d: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t486;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t486;

    // 0xfaa1caa0afd0036f: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t487;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t487;

    // 0xfaa1caa0afd00371: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t488;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t488;

    // 0xfaa1caa0afd00373: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t489;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t489;

    // 0xfaa1caa0afd00375: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t490;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t490;

    // 0xfaa1caa0afd00377: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t491;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t491;

    // 0xfaa1caa0afd00379: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t492;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t492;

    // 0xfaa1caa0afd0037b: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t493;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t493;

    // 0xfaa1caa0afd0037d: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t494;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t494;

    // 0xfaa1caa0afd0037f: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t495;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t495;

    // 0xfaa1caa0afd00381: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t496;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t496;

    // 0xfaa1caa0afd00383: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t497;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t497;

    // 0xfaa1caa0afd00385: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t498;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t498;

    // 0xfaa1caa0afd00387: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t499;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t499;

    // 0xfaa1caa0afd00389: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t500;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t500;

    // 0xfaa1caa0afd0038b: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t501;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t501;

    // 0xfaa1caa0afd0038d: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t502;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t502;

    // 0xfaa1caa0afd0038f: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t503;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t503;

    // 0xfaa1caa0afd00391: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t504;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t504;

    // 0xfaa1caa0afd00393: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t505;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t505;

    // 0xfaa1caa0afd00395: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t506;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t506;

    // 0xfaa1caa0afd00397: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t507;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t507;

    // 0xfaa1caa0afd00399: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t508;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t508;

    // 0xfaa1caa0afd0039b: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t509;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t509;

    // 0xfaa1caa0afd0039d: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t510;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t510;

    // 0xfaa1caa0afd0039f: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t511;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t511;

    // 0xfaa1caa0afd003a1: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t512;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t512;

    // 0xfaa1caa0afd003a3: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t513;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t513;

    // 0xfaa1caa0afd003a5: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t514;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t514;

    // 0xfaa1caa0afd003a7: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t515;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t515;

    // 0xfaa1caa0afd003a9: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t516;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t516;

    // 0xfaa1caa0afd003ab: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t517;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t517;

    // 0xfaa1caa0afd003ad: add byte ptr [rax], al
    *(uint8_t*)0xaaa8b26b25c95cb8 = t518;
    *(uint8_t*)0xaaa8b26b25c95cb8 = t518;
```
