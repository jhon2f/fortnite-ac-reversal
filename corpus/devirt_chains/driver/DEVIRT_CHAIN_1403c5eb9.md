# Devirtualized pseudocode — chain driver_1403c5eb9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c5eb9` |
| seed | `0xb29325066be1f483` |
| insns_emulated | `3734` |
| expected_insns | `3889` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa73e7755008c3633` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1195 |
| raw mem_writes | 6166 |
| stmts after lifting | 2647 |
| constant-only writes before fold | 1606 |
| constant-only writes after fold  | 1606 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 973 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.92 |

## Final register state (meta.final_regs)

```
   rax = 0xa73e7755008c2375
   rcx = 0x14cafff027f6aab2
   rdx = 0x0
   r12 = 0x0
   r13 = 0x7fff001ff182
   rsp = 0x7fff001fef88
   rip = 0xa73e7755008c3635
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2805)
    t2 = (v3108 + v3076)
    t3 = (v3170 + v3151)
    t4 = (v4122 - v3710)
    t5 = (v4157 - v4106)
    t6 = (v4167 - v4155)
    t7 = (v4439 + v4159)
    t8 = (v4518 - v4506)
    t9 = (v4536 + v4506)
   t10 = (v4540 + v2795)
   t11 = (v4596 + 0xffffffffffffff50)
   t12 = -(v4540)
   t13 = (v4748 - v4750)
   t14 = (v4752 + v4741)
   t15 = (v4768 + v4760)
   t16 = (v4896 - v4883)
   t17 = (v4883 + v4750)
   t18 = (v6923 ^ v6919)
   t19 = (v6925 * v6919)
   t20 = (v6936 >> 0x3c)
   t21 = (v6945 >> 0x20)
   t22 = (v6947 >> (zext<64>(extract<7:0>(v6938)) & 0x3f))
   t23 = (v6963 ^ v6961)
   t24 = (v6965 * v6961)
   t25 = (v6976 >> 0x3c)
   t26 = (v6985 >> 0x20)
   t27 = (v6987 >> (zext<64>(extract<7:0>(v6978)) & 0x3f))
   t28 = (v6954 ^ v6932)
   t29 = (v7001 * v6919)
   t30 = (v6994 ^ v6972)
   t31 = (v7012 * v6961)
   t32 = (v7008 ^ v7019)
   t33 = (v7030 ^ v7023)
   t34 = (v7041 ^ v7039)
   t35 = (v7043 * v7039)
   t36 = (v7054 >> 0x3c)
   t37 = (v7063 >> 0x20)
   t38 = (v7065 >> (zext<64>(extract<7:0>(v7056)) & 0x3f))
   t39 = (v7072 ^ v7050)
   t40 = (v7079 * v7039)
   t41 = (v7086 ^ v7019)
   t42 = (v7097 ^ v7090)
   t43 = (v7108 ^ v7106)
   t44 = (v7110 * v7106)
   t45 = (v7121 >> 0x3c)
   t46 = (v7130 >> 0x20)
   t47 = (v7132 >> (zext<64>(extract<7:0>(v7123)) & 0x3f))
   t48 = (v7099 | v7032)
   t49 = (v7139 ^ v7117)
   t50 = (v7153 * v7106)
   t51 = (v7160 ^ v7019)
   t52 = (v7171 ^ v7164)
   t53 = (v7173 | v7146)
   t54 = concat(0x0, ((v7209 == 1) ? 0x1 : 0x0))
   t55 = (v6921 ^ v7213)
   t56 = (v7215 * v7213)
   t57 = (v7226 >> 0x3c)
   t58 = (v7235 >> 0x20)
   t59 = (v7237 >> (zext<64>(extract<7:0>(v7228)) & 0x3f))
   t60 = (v7244 ^ v7222)
   t61 = (v7258 * v7213)
   t62 = (v7265 ^ v7019)
   t63 = (v7269 - v6514)
   t64 = (v7276 - v6775)
   t65 = (v7292 - v6895)
   t66 = (v7308 + v7300)
   t67 = (v7437 - v7430)
   t68 = (v7471 - v7447)
   t69 = (v7487 + v7479)
   t70 = (v7520 - v7447)
   t71 = (v7528 - v7504)
   t72 = (v7447 + v7556)
   t73 = (v7575 + v7504)
   t74 = (v7612 - v7605)
   t75 = (v7622 + v7614)
   t76 = (v7643 + v7605)
   t77 = (v7657 - v7647)
   t78 = (v7672 + v7664)
   t79 = (v7688 - v7647)
   t80 = (v7706 - v7682)
   t81 = (v7722 + v7714)
   t82 = (v7682 + v7647)
   t83 = (v7740 + v7732)
   t84 = (v7510 - v7762)
   t85 = -(v7762)
   t86 = (v7782 - v7774)
   t87 = (v7774 + v7762)
   t88 = (v7806 + v7814)
   t89 = -(v7814)
   t90 = (v7902 * v7904)
   t91 = (v7923 * v7917)
   t92 = (v7925 + v7906)
   t93 = (v7904 * v7921)
   t94 = (v7937 + v7943)
   t95 = (v7917 * v7900)
   t96 = (v7962 + v7950)
   t97 = (v7964 + v7958)
   t98 = (v8358 + v8356)
   t99 = (v8372 - v8368)
  t100 = (v8360 - v8368)
  t101 = (v8368 + v8348)
  t102 = (v8356 + v8406)
  t103 = (v8408 - v8342)
  t104 = (v8346 + v8342)
  t105 = (v8342 + v8348)
  t106 = (v8406 - v8480)
  t107 = (v8539 - v8507)
  t108 = (v8602 + v8388)
  t109 = (v8749 + v3697)
  t110 = (v8751 - v7430)
  t111 = (v8767 + v7556)
  t112 = (v8390 - v8654)
  t113 = (v8398 + v8654)
  t114 = (v8831 - v8426)
  t115 = (v8833 - v8841)
  t116 = (v8853 + v8851)
  t117 = (v8863 + v8841)
  t118 = (v9227 * v9225)
  t119 = (v9233 >> 0x20)
  t120 = (v9242 >> 0x3c)
  t121 = (v9235 >> (zext<64>(extract<7:0>(v9244)) & 0x3f))
  t122 = concat(extract<63:8>(v9244), ((v9263 == 1) ? 0x1 : 0x0))
  t123 = concat(extract<63:8>(v9045), ((v9272 == 1) ? 0x1 : 0x0))
  t124 = concat(extract<63:8>(v9045), (((v9272 == 1) ? 0x1 : 0x0) | ((v9263 == 1) ? 0x1 : 0x0)))
  t125 = (v9229 ^ v9251)
  t126 = (v9284 * v9225)
  t127 = (v9291 ^ v9095)
  t128 = (v9221 + v9223)
  t129 = (v9310 * v9295)
  t130 = (v9316 ^ v9312)
  t131 = (v9358 * v9295)
  t132 = (v9355 ^ v9364)
  t133 = (v9366 ^ v9360)
  t134 = (v9380 * v9295)
  t135 = (v9386 - v9382)
  t136 = extract<63:56>(v2048)
  t137 = extract<55:48>(v2048)
  t138 = extract<47:40>(v2048)
  t139 = extract<39:32>(v2048)
  t140 = extract<31:24>(v2048)
  t141 = extract<23:16>(v2048)
  t142 = extract<15:8>(v2048)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2051)
  t172 = extract<55:48>(v2051)
  t173 = extract<47:40>(v2051)
  t174 = extract<39:32>(v2051)
  t175 = extract<31:24>(v2051)
  t176 = extract<23:16>(v2051)
  t177 = extract<15:8>(v2051)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2057)
  t193 = extract<55:48>(v2057)
  t194 = extract<47:40>(v2057)
  t195 = extract<39:32>(v2057)
  t196 = extract<31:24>(v2057)
  t197 = extract<23:16>(v2057)
  t198 = extract<15:8>(v2057)
  t199 = extract<63:56>(v2403)
  t200 = extract<55:48>(v2403)
  t201 = extract<47:40>(v2403)
  t202 = extract<39:32>(v2403)
  t203 = extract<31:24>(v2403)
  t204 = extract<23:16>(v2403)
  t205 = extract<15:8>(v2403)
  t206 = extract<63:56>(v2059)
  t207 = extract<55:48>(v2059)
  t208 = extract<47:40>(v2059)
  t209 = extract<39:32>(v2059)
  t210 = extract<31:24>(v2059)
  t211 = extract<23:16>(v2059)
  t212 = extract<15:8>(v2059)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v2805)
  t221 = extract<55:48>(v2805)
  t222 = extract<47:40>(v2805)
  t223 = extract<39:32>(v2805)
  t224 = extract<31:24>(v2805)
  t225 = extract<23:16>(v2805)
  t226 = extract<15:8>(v2805)
  t227 = extract<63:56>(v2826)
  t228 = extract<55:48>(v2826)
  t229 = extract<47:40>(v2826)
  t230 = extract<39:32>(v2826)
  t231 = extract<31:24>(v2826)
  t232 = extract<23:16>(v2826)
  t233 = extract<15:8>(v2826)
  t234 = extract<63:56>(v3110)
  t235 = extract<55:48>(v3110)
  t236 = extract<47:40>(v3110)
  t237 = extract<39:32>(v3110)
  t238 = extract<31:24>(v3110)
  t239 = extract<23:16>(v3110)
  t240 = extract<15:8>(v3110)
  t241 = extract<63:56>(v3172)
  t242 = extract<55:48>(v3172)
  t243 = extract<47:40>(v3172)
  t244 = extract<39:32>(v3172)
  t245 = extract<31:24>(v3172)
  t246 = extract<23:16>(v3172)
  t247 = extract<15:8>(v3172)
  t248 = extract<63:56>(v3630)
  t249 = extract<55:48>(v3630)
  t250 = extract<47:40>(v3630)
  t251 = extract<39:32>(v3630)
  t252 = extract<31:24>(v3630)
  t253 = extract<23:16>(v3630)
  t254 = extract<15:8>(v3630)
  t255 = extract<63:56>(v3671)
  t256 = extract<55:48>(v3671)
  t257 = extract<47:40>(v3671)
  t258 = extract<39:32>(v3671)
  t259 = extract<31:24>(v3671)
  t260 = extract<23:16>(v3671)
  t261 = extract<15:8>(v3671)
  t262 = extract<63:56>(v3684)
  t263 = extract<55:48>(v3684)
  t264 = extract<47:40>(v3684)
  t265 = extract<39:32>(v3684)
  t266 = extract<31:24>(v3684)
  t267 = extract<23:16>(v3684)
  t268 = extract<15:8>(v3684)
  t269 = extract<63:56>(v3697)
  t270 = extract<55:48>(v3697)
  t271 = extract<47:40>(v3697)
  t272 = extract<39:32>(v3697)
  t273 = extract<31:24>(v3697)
  t274 = extract<23:16>(v3697)
  t275 = extract<15:8>(v3697)
  t276 = extract<63:56>(v3710)
  t277 = extract<55:48>(v3710)
  t278 = extract<47:40>(v3710)
  t279 = extract<39:32>(v3710)
  t280 = extract<31:24>(v3710)
  t281 = extract<23:16>(v3710)
  t282 = extract<15:8>(v3710)
  t283 = extract<63:56>(v3656)
  t284 = extract<55:48>(v3656)
  t285 = extract<47:40>(v3656)
  t286 = extract<39:32>(v3656)
  t287 = extract<31:24>(v3656)
  t288 = extract<23:16>(v3656)
  t289 = extract<15:8>(v3656)
  t290 = extract<63:56>(v4147)
  t291 = extract<55:48>(v4147)
  t292 = extract<47:40>(v4147)
  t293 = extract<39:32>(v4147)
  t294 = extract<31:24>(v4147)
  t295 = extract<23:16>(v4147)
  t296 = extract<15:8>(v4147)
  t297 = extract<63:56>(v7595)
  t298 = extract<55:48>(v7595)
  t299 = extract<47:40>(v7595)
  t300 = extract<39:32>(v7595)
  t301 = extract<31:24>(v7595)
  t302 = extract<23:16>(v7595)
  t303 = extract<15:8>(v7595)
  t304 = extract<63:56>(v7754)
  t305 = extract<55:48>(v7754)
  t306 = extract<47:40>(v7754)
  t307 = extract<39:32>(v7754)
  t308 = extract<31:24>(v7754)
  t309 = extract<23:16>(v7754)
  t310 = extract<15:8>(v7754)
  t311 = extract<63:56>(v7840)
  t312 = extract<55:48>(v7840)
  t313 = extract<47:40>(v7840)
  t314 = extract<39:32>(v7840)
  t315 = extract<31:24>(v7840)
  t316 = extract<23:16>(v7840)
  t317 = extract<15:8>(v7840)
  t318 = extract<63:56>(v7997)
  t319 = extract<55:48>(v7997)
  t320 = extract<47:40>(v7997)
  t321 = extract<39:32>(v7997)
  t322 = extract<31:24>(v7997)
  t323 = extract<23:16>(v7997)
  t324 = extract<15:8>(v7997)
  t325 = extract<63:56>(v8426)
  t326 = extract<55:48>(v8426)
  t327 = extract<47:40>(v8426)
  t328 = extract<39:32>(v8426)
  t329 = extract<31:24>(v8426)
  t330 = extract<23:16>(v8426)
  t331 = extract<15:8>(v8426)
  t332 = extract<63:56>(v8445)
  t333 = extract<55:48>(v8445)
  t334 = extract<47:40>(v8445)
  t335 = extract<39:32>(v8445)
  t336 = extract<31:24>(v8445)
  t337 = extract<23:16>(v8445)
  t338 = extract<15:8>(v8445)
  t339 = extract<63:56>(v8658)
  t340 = extract<55:48>(v8658)
  t341 = extract<47:40>(v8658)
  t342 = extract<39:32>(v8658)
  t343 = extract<31:24>(v8658)
  t344 = extract<23:16>(v8658)
  t345 = extract<15:8>(v8658)
  t346 = extract<63:56>(v8728)
  t347 = extract<55:48>(v8728)
  t348 = extract<47:40>(v8728)
  t349 = extract<39:32>(v8728)
  t350 = extract<31:24>(v8728)
  t351 = extract<23:16>(v8728)
  t352 = extract<15:8>(v8728)
  t353 = extract<63:56>(v8771)
  t354 = extract<55:48>(v8771)
  t355 = extract<47:40>(v8771)
  t356 = extract<39:32>(v8771)
  t357 = extract<31:24>(v8771)
  t358 = extract<23:16>(v8771)
  t359 = extract<15:8>(v8771)
  t360 = extract<63:56>(v8812)
  t361 = extract<55:48>(v8812)
  t362 = extract<47:40>(v8812)
  t363 = extract<39:32>(v8812)
  t364 = extract<31:24>(v8812)
  t365 = extract<23:16>(v8812)
  t366 = extract<15:8>(v8812)
  t367 = extract<63:56>(v8877)
  t368 = extract<55:48>(v8877)
  t369 = extract<47:40>(v8877)
  t370 = extract<39:32>(v8877)
  t371 = extract<31:24>(v8877)
  t372 = extract<23:16>(v8877)
  t373 = extract<15:8>(v8877)
  t374 = extract<63:56>(v9075)
  t375 = extract<55:48>(v9075)
  t376 = extract<47:40>(v9075)
  t377 = extract<39:32>(v9075)
  t378 = extract<31:24>(v9075)
  t379 = extract<23:16>(v9075)
  t380 = extract<15:8>(v9075)
  t381 = extract<63:56>(v9051)
  t382 = extract<55:48>(v9051)
  t383 = extract<47:40>(v9051)
  t384 = extract<39:32>(v9051)
  t385 = extract<31:24>(v9051)
  t386 = extract<23:16>(v9051)
  t387 = extract<15:8>(v9051)
  t388 = extract<63:56>(v9073)
  t389 = extract<55:48>(v9073)
  t390 = extract<47:40>(v9073)
  t391 = extract<39:32>(v9073)
  t392 = extract<31:24>(v9073)
  t393 = extract<23:16>(v9073)
  t394 = extract<15:8>(v9073)
  t395 = extract<63:56>(v9049)
  t396 = extract<55:48>(v9049)
  t397 = extract<47:40>(v9049)
  t398 = extract<39:32>(v9049)
  t399 = extract<31:24>(v9049)
  t400 = extract<23:16>(v9049)
  t401 = extract<15:8>(v9049)
  t402 = extract<63:56>(v9059)
  t403 = extract<55:48>(v9059)
  t404 = extract<47:40>(v9059)
  t405 = extract<39:32>(v9059)
  t406 = extract<31:24>(v9059)
  t407 = extract<23:16>(v9059)
  t408 = extract<15:8>(v9059)
  t409 = extract<63:56>(v9091)
  t410 = extract<55:48>(v9091)
  t411 = extract<47:40>(v9091)
  t412 = extract<39:32>(v9091)
  t413 = extract<31:24>(v9091)
  t414 = extract<23:16>(v9091)
  t415 = extract<15:8>(v9091)
  t416 = extract<63:56>(v9081)
  t417 = extract<55:48>(v9081)
  t418 = extract<47:40>(v9081)
  t419 = extract<39:32>(v9081)
  t420 = extract<31:24>(v9081)
  t421 = extract<23:16>(v9081)
  t422 = extract<15:8>(v9081)
  t423 = extract<63:56>(v9089)
  t424 = extract<55:48>(v9089)
  t425 = extract<47:40>(v9089)
  t426 = extract<39:32>(v9089)
  t427 = extract<31:24>(v9089)
  t428 = extract<23:16>(v9089)
  t429 = extract<15:8>(v9089)
  t430 = (v9221 - v9318)
  t431 = extract<63:56>(v9095)
  t432 = extract<55:48>(v9095)
  t433 = extract<47:40>(v9095)
  t434 = extract<39:32>(v9095)
  t435 = extract<31:24>(v9095)
  t436 = extract<23:16>(v9095)
  t437 = extract<15:8>(v9095)
  t438 = (v9223 - v9308)
  t439 = extract<7:0>(v9388)
  t440 = (0x2 * extract<7:0>(v9388))
  t441 = (0x3 * extract<7:0>(v9388))
  t442 = (0x4 * extract<7:0>(v9388))
  t443 = (0x5 * extract<7:0>(v9388))
  t444 = (0x6 * extract<7:0>(v9388))
  t445 = (0x7 * extract<7:0>(v9388))
  t446 = (0x8 * extract<7:0>(v9388))
  t447 = (0x9 * extract<7:0>(v9388))
  t448 = (0xa * extract<7:0>(v9388))
  t449 = (0xb * extract<7:0>(v9388))
  t450 = (0xc * extract<7:0>(v9388))
  t451 = (0xd * extract<7:0>(v9388))
  t452 = (0xe * extract<7:0>(v9388))
  t453 = (0xf * extract<7:0>(v9388))
  t454 = (0x10 * extract<7:0>(v9388))
  t455 = (0x11 * extract<7:0>(v9388))
  t456 = (0x12 * extract<7:0>(v9388))
  t457 = (0x13 * extract<7:0>(v9388))
  t458 = (0x14 * extract<7:0>(v9388))
  t459 = (0x15 * extract<7:0>(v9388))
  t460 = (0x16 * extract<7:0>(v9388))
  t461 = (0x17 * extract<7:0>(v9388))
  t462 = (0x18 * extract<7:0>(v9388))
  t463 = (0x19 * extract<7:0>(v9388))
  t464 = (0x1a * extract<7:0>(v9388))
  t465 = (0x1b * extract<7:0>(v9388))
  t466 = (0x1c * extract<7:0>(v9388))
  t467 = (0x1d * extract<7:0>(v9388))
  t468 = (0x1e * extract<7:0>(v9388))
  t469 = (0x1f * extract<7:0>(v9388))
  t470 = (0x20 * extract<7:0>(v9388))
  t471 = (0x21 * extract<7:0>(v9388))
  t472 = (0x22 * extract<7:0>(v9388))
  t473 = (0x23 * extract<7:0>(v9388))
  t474 = (0x24 * extract<7:0>(v9388))
  t475 = (0x25 * extract<7:0>(v9388))
  t476 = (0x26 * extract<7:0>(v9388))
  t477 = (0x27 * extract<7:0>(v9388))
  t478 = (0x28 * extract<7:0>(v9388))
  t479 = (0x29 * extract<7:0>(v9388))
  t480 = (0x2a * extract<7:0>(v9388))
  t481 = (0x2b * extract<7:0>(v9388))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14283c30e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f21d14: mov rbp, rsp
    rbp = v2783;

    // 0x140f21d1e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140f21d2a: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140f21d32: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x140f21d41: mov rax, rsi
    rax = v2822;

    // 0x140f21d44: sub rax, rcx
    rax = t1;

    // 0x140f21d47: mov r11, rax
    r11 = v2826;

    // 0x140f21d8a: mov r9, rcx
    r9 = v2913;

    // 0x140f21d9e: mov rcx, rdx
    rcx = v2818;

    // 0x140f21da1: mov r8, rdx
    r8 = v2818;

    // 0x140f21daa: mov rdx, rcx
    rdx = v2941;

    // 0x140f21e15: mov rdx, r9
    rdx = v2915;

    // 0x140f21e18: or rdx, r10
    rdx = v2864;

    // 0x140f21e2c: mov r9, r8
    r9 = v2939;

    // 0x140f21e3a: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140f21e3f: add r8, rcx
    r8 = t2;

    // 0x140f21e71: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140f21e79: add rcx, r8
    rcx = t3;

    // 0x140f21eef: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140f21f08: mov r14, r12
    r14 = v2673;

    // 0x140f21f0b: mov r12, r9
    r12 = v3340;

    // 0x140f21f0e: xor r12, r10
    r12 = v3342;

    // 0x140f21f15: mov rcx, r12
    rcx = v3355;

    // 0x140f21f1c: mov rbx, r12
    rbx = v3355;

    // 0x140f21f44: mov r10, r9
    r10 = v3340;

    // 0x140f21f4b: xor r10, r8
    r10 = v3405;

    // 0x140f21f52: mov rcx, r10
    rcx = v3427;

    // 0x140f21f59: mov r12, r10
    r12 = v3427;

    // 0x140f21f7b: mov r10, r12
    r10 = v3463;

    // 0x140f21fa3: xor r9, r8
    r9 = v3525;

    // 0x140f21faa: mov rcx, r9
    rcx = v3534;

    // 0x140f21fb1: mov r12, r9
    r12 = v3534;

    // 0x140f21fc5: mov rbx, r10
    rbx = v3495;

    // 0x140f21feb: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x140f21ff5: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x140f2200b: mov r8, qword ptr [r14 + 0x50]
    r8 = v2054;

    // 0x140f2200f: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v2390;

    // 0x140f2201d: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v2051;

    // 0x140f2202b: mov rcx, qword ptr [r14 + 0x100]
    rcx = v2055;

    // 0x140f22039: mov r10, qword ptr [r14 + 0x120]
    r10 = v2057;

    // 0x140f22047: mov r12, qword ptr [r14 + 0x158]
    r12 = v2059;

    // 0x140f2204e: mov rcx, qword ptr [r14 + 0x198]
    rcx = v2729;

    // 0x140f2205c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2805;

    // 0x140f22060: mov r9, qword ptr [rbp - 0x60]
    r9 = v3327;

    // 0x140f22092: mov r14, qword ptr [rbp - 0x50]
    r14 = v3340;

    // 0x140f22096: mov rdx, r14
    rdx = v3792;

    // 0x140f22099: xor rdx, rax
    rdx = v3790;

    // 0x140f220a0: mov rcx, rdx
    rcx = v3803;

    // 0x140f220a7: mov rdi, rdx
    rdi = v3803;

    // 0x140f220dd: imul r11, rcx
    r11 = v3386;

    // 0x140f220e5: imul r11, qword ptr [rbp - 0x20]
    r11 = v3911;

    // 0x140f220ea: mov r9, r11
    r9 = v3919;

    // 0x140f220f7: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2820;

    // 0x140f22130: mov rsi, rax
    rsi = v3973;

    // 0x140f2213d: mov r11, r14
    r11 = v3792;

    // 0x140f22140: mov r8, r14
    r8 = v3792;

    // 0x140f22143: xor r8, rax
    r8 = v3983;

    // 0x140f2214a: mov rcx, r8
    rcx = v3996;

    // 0x140f22151: mov r13, r8
    r13 = v3996;

    // 0x140f22176: mov rdx, r14
    rdx = v3792;

    // 0x140f22179: xor rdx, rax
    rdx = v4055;

    // 0x140f22180: mov rcx, rdx
    rcx = v4066;

    // 0x140f22187: mov rdi, rdx
    rdi = v4066;

    // 0x140f221a2: mov rax, qword ptr [rbp - 8]
    rax = v2864;

    // 0x140f221aa: mov rdx, rsi
    rdx = v4025;

    // 0x140f221b4: sub rdx, r12
    rdx = t4;

    // 0x140f221bb: add rdx, r12
    rdx = v3710;

    // 0x140f221be: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x140f221c2: mov r8, rax
    r8 = v4155;

    // 0x140f221c5: sub r8, rcx
    r8 = t5;

    // 0x140f221cf: sub rsi, rax
    rsi = t6;

    // 0x140f221d5: mov r12, rdi
    r12 = v4102;

    // 0x140f221fb: mov rax, r14
    rax = v3792;

    // 0x140f221fe: xor rax, r13
    rax = v4215;

    // 0x140f22205: mov rcx, rax
    rcx = v4226;

    // 0x140f2220c: mov r14, rax
    r14 = v4226;

    // 0x140f22246: or rcx, rdi
    rcx = v4195;

    // 0x140f22256: mov rdi, r11
    rdi = v3985;

    // 0x140f22259: xor rdi, rdx
    rdi = v4340;

    // 0x140f22260: mov rcx, rdi
    rcx = v4351;

    // 0x140f22267: mov r9, rdi
    r9 = v4351;

    // 0x140f2229e: imul rsi, rcx
    rsi = v4169;

    // 0x140f222a2: mov r9, rcx
    r9 = v4432;

    // 0x140f222a9: add rsi, r8
    rsi = t7;

    // 0x140f222c0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3291;

    // 0x140f222d4: mov r14, qword ptr [rbp - 0x30]
    r14 = v2883;

    // 0x140f222d8: imul rsi, r14
    rsi = v4456;

    // 0x140f222dc: mov r11, qword ptr [rbp - 0x38]
    r11 = v3889;

    // 0x140f222e0: imul rax, r11
    rax = v4496;

    // 0x140f222e4: mov r10, qword ptr [rbp - 0x10]
    r10 = v3469;

    // 0x140f222eb: sub rax, rsi
    rax = t8;

    // 0x140f222ee: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3276;

    // 0x140f222f2: imul rax, rdi
    rax = v4526;

    // 0x140f222f6: add rax, rsi
    rax = t9;

    // 0x140f222f9: mov r8, qword ptr [rbp - 0x60]
    r8 = v3327;

    // 0x140f2231c: lea rcx, [rax + rbp]
    rcx = t10;

    // 0x140f22320: add rcx, -0xb0
    rcx = t11;

    // 0x140f22327: neg rax
    rax = t12;

    // 0x140f2233f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3658;

    // 0x140f2237d: imul rcx, r9
    rcx = v4656;

    // 0x140f22384: imul rcx, r14
    rcx = v4695;

    // 0x140f22388: imul rax, r11
    rax = v4683;

    // 0x140f22392: imul rax, rdi
    rax = v4719;

    // 0x140f223a6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2939;

    // 0x140f223aa: mov r13, qword ptr [rbp - 0x18]
    r13 = v2805;

    // 0x140f223ae: sub rdx, r13
    rdx = t13;

    // 0x140f223b1: add rdx, rcx
    rdx = t14;

    // 0x140f223be: add rcx, rdx
    rcx = t15;

    // 0x140f223c1: mov r12, r8
    r12 = v4548;

    // 0x140f2240e: mov r14, qword ptr [rbp - 8]
    r14 = v2864;

    // 0x140f22416: imul rcx, r11
    rcx = v4770;

    // 0x140f2241a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3235;

    // 0x140f22421: or rdx, r14
    rdx = v4877;

    // 0x140f22424: mov r14, qword ptr [rbp - 0x28]
    r14 = v2826;

    // 0x140f22428: sub r14, rcx
    r14 = t16;

    // 0x140f2242b: add rcx, r13
    rcx = t17;

    // 0x140f22432: mov r13, r14
    r13 = v4914;

    // 0x140f2248e: mov r13, r15
    r13 = v3927;

    // 0x140f22491: mov r8, qword ptr [rbp - 0x40]
    r8 = v3291;

    // 0x140f224a5: imul rcx, r11
    rcx = v5078;

    // 0x140f224b0: mov rax, r15
    rax = v5090;

    // 0x140f224f7: imul rax, r11
    rax = v5165;

    // 0x140f224fb: mov r14, r11
    r14 = v4510;

    // 0x140f224fe: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3469;

    // 0x140f22505: mov r10, qword ptr [rbp - 0x20]
    r10 = v3276;

    // 0x140f22509: imul rax, r10
    rax = v5181;

    // 0x140f2251a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2941;

    // 0x140f2254b: mov r11, qword ptr [rbp - 8]
    r11 = v2864;

    // 0x140f225cc: imul rax, qword ptr [rbp - 0x58]
    rax = v5376;

    // 0x140f225d4: imul rdx, r14
    rdx = v5403;

    // 0x140f225eb: mov r12, qword ptr [rbp - 0x30]
    r12 = v2883;

    // 0x140f225ef: imul rax, r12
    rax = v5415;

    // 0x140f225fc: imul rdx, r10
    rdx = v5466;

    // 0x140f2263d: imul rsi, r10
    rsi = v5540;

    // 0x140f22678: mov r14, r11
    r14 = v5266;

    // 0x140f2267f: add rdx, rdi
    rdx = v5605;

    // 0x140f2268c: mov r11, qword ptr [rbp - 0x60]
    r11 = v3327;

    // 0x140f22690: mov rsi, r11
    rsi = v5629;

    // 0x140f22693: xor rsi, rdi
    rsi = v5627;

    // 0x140f2269a: mov rcx, rsi
    rcx = v5640;

    // 0x140f226a1: mov r10, rsi
    r10 = v5640;

    // 0x140f226b8: mov r9, r11
    r9 = v5629;

    // 0x140f226bb: xor r9, r8
    r9 = v5676;

    // 0x140f226c2: mov rcx, r9
    rcx = v5687;

    // 0x140f226c9: mov rsi, r9
    rsi = v5687;

    // 0x140f226eb: mov r9, r11
    r9 = v5629;

    // 0x140f226ee: xor r9, r8
    r9 = v5738;

    // 0x140f226f5: mov rcx, r9
    rcx = v5749;

    // 0x140f226fc: mov rbx, r9
    rbx = v5749;

    // 0x140f22734: mov r10, r11
    r10 = v5629;

    // 0x140f22737: xor r10, r9
    r10 = v5815;

    // 0x140f2273e: mov rcx, r10
    rcx = v5826;

    // 0x140f22745: mov rbx, r10
    rbx = v5826;

    // 0x140f2277c: mov r9, r11
    r9 = v5629;

    // 0x140f2277f: xor r9, r8
    r9 = v5902;

    // 0x140f22786: mov rcx, r9
    rcx = v5913;

    // 0x140f2278d: mov r10, r9
    r10 = v5913;

    // 0x140f227c1: mov rsi, r11
    rsi = v5629;

    // 0x140f227c4: xor rsi, rdx
    rsi = v5990;

    // 0x140f227cb: mov rcx, rsi
    rcx = v6001;

    // 0x140f227d2: mov r8, rsi
    r8 = v6001;

    // 0x140f227d9: shr r8, cl
    r8 = v6016;

    // 0x140f227f3: mov rdi, r11
    rdi = v5629;

    // 0x140f227f6: xor rdi, rdx
    rdi = v6052;

    // 0x140f227fd: mov rcx, rdi
    rcx = v6063;

    // 0x140f22804: mov rsi, rdi
    rsi = v6063;

    // 0x140f22838: mov r9, r11
    r9 = v5629;

    // 0x140f2283b: xor r9, r8
    r9 = v6139;

    // 0x140f22842: mov rcx, r9
    rcx = v6150;

    // 0x140f22849: mov r10, r9
    r10 = v6150;

    // 0x140f2286a: mov rdx, rcx
    rdx = v6199;

    // 0x140f2287b: mov r9, r11
    r9 = v5629;

    // 0x140f2287e: xor r9, r8
    r9 = v6219;

    // 0x140f22885: mov rcx, r9
    rcx = v6230;

    // 0x140f2288c: mov r10, r9
    r10 = v6230;

    // 0x140f228bf: mov r9, rdx
    r9 = v6320;

    // 0x140f228c6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4432;

    // 0x140f228db: mov r14, qword ptr [rbp - 0x50]
    r14 = v3340;

    // 0x140f228df: mov rdi, r14
    rdi = v6362;

    // 0x140f228e2: xor rdi, rsi
    rdi = v6360;

    // 0x140f228e9: mov rcx, rdi
    rcx = v6373;

    // 0x140f228f0: mov r8, rdi
    r8 = v6373;

    // 0x140f22912: sub rsi, rax
    rsi = v6420;

    // 0x140f2291c: imul rsi, r9
    rsi = v6430;

    // 0x140f22920: add rsi, rax
    rsi = v6438;

    // 0x140f22933: imul r10, rdx
    r10 = v6460;

    // 0x140f22941: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4953;

    // 0x140f22945: mov r8, rdx
    r8 = v6474;

    // 0x140f22948: xor r8, rax
    r8 = v6472;

    // 0x140f2294f: mov rcx, r8
    rcx = v6485;

    // 0x140f22956: mov rdi, r8
    rdi = v6485;

    // 0x140f22974: mov r8, rdx
    r8 = v6474;

    // 0x140f22977: xor r8, rsi
    r8 = v6533;

    // 0x140f2297e: mov rcx, r8
    rcx = v6544;

    // 0x140f22985: mov rax, r8
    rax = v6544;

    // 0x140f229b0: mov r9, rdx
    r9 = v6474;

    // 0x140f229b3: xor r9, r8
    r9 = v6600;

    // 0x140f229ba: mov rcx, r9
    rcx = v6611;

    // 0x140f229c1: mov rdi, r9
    rdi = v6611;

    // 0x140f229df: mov r9, rdx
    r9 = v6474;

    // 0x140f229e2: xor r9, r8
    r9 = v6658;

    // 0x140f229e9: mov rcx, r9
    rcx = v6669;

    // 0x140f229f0: mov r11, r9
    r11 = v6669;

    // 0x140f229f7: shr r11, cl
    r11 = v6684;

    // 0x140f22a21: mov r11, r13
    r11 = v5064;

    // 0x140f22a27: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3276;

    // 0x140f22a3e: imul rbx, rsi
    rbx = v6767;

    // 0x140f22a4c: mov rax, qword ptr [rbp - 0x38]
    rax = v3889;

    // 0x140f22a5f: mov rdx, r14
    rdx = v6362;

    // 0x140f22a62: xor rdx, rax
    rdx = v6811;

    // 0x140f22a69: mov rcx, rdx
    rcx = v6822;

    // 0x140f22a70: mov rsi, rdx
    rsi = v6822;

    // 0x140f22a9b: imul r9, r13
    r9 = v6887;

    // 0x140f22abd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2805;

    // 0x140f22ac1: mov rdi, rdx
    rdi = v6921;

    // 0x140f22ac4: xor rdi, rax
    rdi = t18;

    // 0x140f22ac7: imul rdi, rax
    rdi = t19;

    // 0x140f22acb: mov rcx, rdi
    rcx = v6932;

    // 0x140f22ace: shr rcx, 0x3c
    rcx = t20;

    // 0x140f22ad2: mov rsi, rdi
    rsi = v6932;

    // 0x140f22ad5: shr rsi, 0x20
    rsi = t21;

    // 0x140f22ad9: shr rsi, cl
    rsi = t22;

    // 0x140f22ae6: mov r12, rdx
    r12 = v6921;

    // 0x140f22ae9: xor r12, r8
    r12 = t23;

    // 0x140f22aec: imul r12, r8
    r12 = t24;

    // 0x140f22af0: mov rcx, r12
    rcx = v6972;

    // 0x140f22af3: shr rcx, 0x3c
    rcx = t25;

    // 0x140f22af7: mov r14, r12
    r14 = v6972;

    // 0x140f22afa: shr r14, 0x20
    r14 = t26;

    // 0x140f22afe: shr r14, cl
    r14 = t27;

    // 0x140f22b01: xor rsi, rdi
    rsi = t28;

    // 0x140f22b04: imul rsi, rax
    rsi = t29;

    // 0x140f22b08: xor r14, r12
    r14 = t30;

    // 0x140f22b0b: imul r14, r8
    r14 = t31;

    // 0x140f22b0f: xor rsi, r14
    rsi = t32;

    // 0x140f22b1c: xor rax, rsi
    rax = t33;

    // 0x140f22b29: mov rdi, rdx
    rdi = v6921;

    // 0x140f22b2c: xor rdi, rsi
    rdi = t34;

    // 0x140f22b2f: imul rdi, rsi
    rdi = t35;

    // 0x140f22b33: mov rcx, rdi
    rcx = v7050;

    // 0x140f22b36: shr rcx, 0x3c
    rcx = t36;

    // 0x140f22b3a: mov r8, rdi
    r8 = v7050;

    // 0x140f22b3d: shr r8, 0x20
    r8 = t37;

    // 0x140f22b41: shr r8, cl
    r8 = t38;

    // 0x140f22b44: xor r8, rdi
    r8 = t39;

    // 0x140f22b47: imul r8, rsi
    r8 = t40;

    // 0x140f22b4b: xor r8, r14
    r8 = t41;

    // 0x140f22b58: xor rsi, r8
    rsi = t42;

    // 0x140f22b65: mov r8, rdx
    r8 = v6921;

    // 0x140f22b68: xor r8, rdi
    r8 = t43;

    // 0x140f22b6b: imul r8, rdi
    r8 = t44;

    // 0x140f22b6f: mov rcx, r8
    rcx = v7117;

    // 0x140f22b72: shr rcx, 0x3c
    rcx = t45;

    // 0x140f22b76: mov r12, r8
    r12 = v7117;

    // 0x140f22b79: shr r12, 0x20
    r12 = t46;

    // 0x140f22b7d: shr r12, cl
    r12 = t47;

    // 0x140f22b80: or rsi, rax
    rsi = t48;

    // 0x140f22b83: xor r12, r8
    r12 = t49;

    // 0x140f22b86: imul r12, rdi
    r12 = t50;

    // 0x140f22b8a: xor r12, r14
    r12 = t51;

    // 0x140f22b97: xor rax, r12
    rax = t52;

    // 0x140f22b9a: mov r8, qword ptr [rbp - 8]
    r8 = v2864;

    // 0x140f22bae: or rax, rsi
    rax = t53;

    // 0x140f22bb1: sete r11b
    r11 = t54;

    // 0x140f22bbf: xor rdx, rax
    rdx = t55;

    // 0x140f22bc2: imul rdx, rax
    rdx = t56;

    // 0x140f22bc6: mov rcx, rdx
    rcx = v7222;

    // 0x140f22bc9: shr rcx, 0x3c
    rcx = t57;

    // 0x140f22bcd: mov rsi, rdx
    rsi = v7222;

    // 0x140f22bd0: shr rsi, 0x20
    rsi = t58;

    // 0x140f22bd4: shr rsi, cl
    rsi = t59;

    // 0x140f22bda: xor rsi, rdx
    rsi = t60;

    // 0x140f22bdd: imul rsi, rax
    rsi = t61;

    // 0x140f22be1: xor rsi, r14
    rsi = t62;

    // 0x140f22be4: sub rsi, r10
    rsi = t63;

    // 0x140f22be7: sub rsi, rbx
    rsi = t64;

    // 0x140f22bea: sub rsi, r15
    rsi = v7284;

    // 0x140f22bed: sub rsi, r9
    rsi = t65;

    // 0x140f22bfa: add rax, rsi
    rax = t66;

    // 0x140f22c0a: add r10, r15
    r10 = v7334;

    // 0x140f22c1e: add rcx, rax
    rcx = v7352;

    // 0x140f22c25: mov r12, qword ptr [rbp - 0x68]
    r12 = v2913;

    // 0x140f22c29: or r12, qword ptr [rbp - 0x10]
    r12 = v6747;

    // 0x140f22c31: mov rax, qword ptr [rbp - 0xc8]
    rax = v4415;

    // 0x140f22c38: or rax, qword ptr [rbp - 0xe0]
    rax = v4311;

    // 0x140f22c3f: or r12, qword ptr [rbp - 0xe8]
    r12 = v7385;

    // 0x140f22c46: or r12, rax
    r12 = v7412;

    // 0x140f22c53: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2820;

    // 0x140f22c5d: mov r10, qword ptr [rbp - 0x128]
    r10 = v3110;

    // 0x140f22c64: sub r10, rdx
    r10 = t67;

    // 0x140f22c67: imul r10, r12
    r10 = v7439;

    // 0x140f22c7f: sub rax, r10
    rax = t68;

    // 0x140f22c8c: add rcx, rax
    rcx = t69;

    // 0x140f22c8f: or r11, rdi
    r11 = v7191;

    // 0x140f22c92: imul rcx, r13
    rcx = v7489;

    // 0x140f22c96: mov rax, qword ptr [rbp - 0xf8]
    rax = v3076;

    // 0x140f22c9d: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3643;

    // 0x140f22caa: sub rax, r10
    rax = t70;

    // 0x140f22cad: sub rax, rcx
    rax = t71;

    // 0x140f22cba: mov r14, qword ptr [rbp - 0x70]
    r14 = v2939;

    // 0x140f22cc8: add r10, rsi
    r10 = t72;

    // 0x140f22ccb: add r10, rcx
    r10 = t73;

    // 0x140f22cd2: add r10, rax
    r10 = v7583;

    // 0x140f22ce2: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3630;

    // 0x140f22ce9: sub rdx, rcx
    rdx = t74;

    // 0x140f22cf6: add rax, rdx
    rax = t75;

    // 0x140f22cfd: imul rax, r12
    rax = v7624;

    // 0x140f22d01: add rax, rcx
    rax = t76;

    // 0x140f22d11: sub rcx, rax
    rcx = t77;

    // 0x140f22d1e: add rsi, rcx
    rsi = t78;

    // 0x140f22d21: imul rsi, r13
    rsi = v7674;

    // 0x140f22d36: sub rcx, rax
    rcx = t79;

    // 0x140f22d39: sub rcx, rsi
    rcx = t80;

    // 0x140f22d46: add rdi, rcx
    rdi = t81;

    // 0x140f22d49: add rsi, rax
    rsi = t82;

    // 0x140f22d56: add r8, rsi
    r8 = t83;

    // 0x140f22d5d: add r8, rdi
    r8 = v7742;

    // 0x140f22d60: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3697;

    // 0x140f22d67: sub rbx, rdx
    rbx = t84;

    // 0x140f22d6a: mov rax, r12
    rax = v7419;

    // 0x140f22d6d: imul rax, rbx
    rax = v7764;

    // 0x140f22d71: mov r12, rbx
    r12 = v7764;

    // 0x140f22d74: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4953;

    // 0x140f22d78: sub rcx, rdx
    rcx = t85;

    // 0x140f22d7b: sub rcx, rax
    rcx = t86;

    // 0x140f22d81: add rax, rdx
    rax = t87;

    // 0x140f22d84: imul rcx, r13
    rcx = v7790;

    // 0x140f22d88: add rax, rcx
    rax = t88;

    // 0x140f22d8b: sub r12, rcx
    r12 = t89;

    // 0x140f22d8e: mov rdx, r11
    rdx = v7497;

    // 0x140f22d95: add r12, rax
    r12 = v7818;

    // 0x140f22da3: or rcx, qword ptr [rbp - 0xd8]
    rcx = v3235;

    // 0x140f22daa: mov rax, r11
    rax = v7497;

    // 0x140f22dad: or rax, rcx
    rax = v7861;

    // 0x140f22db0: or rax, r13
    rax = v6804;

    // 0x140f22dbd: imul rsi, rax
    rsi = v7884;

    // 0x140f22ddc: mov r11, qword ptr [rbp - 0x138]
    r11 = v3671;

    // 0x140f22de3: imul rsi, r11
    rsi = t90;

    // 0x140f22de7: or rcx, r13
    rcx = v6804;

    // 0x140f22dea: imul rcx, r11
    rcx = v7904;

    // 0x140f22dfc: imul rax, rcx
    rax = t91;

    // 0x140f22e00: add rax, rsi
    rax = t92;

    // 0x140f22e03: imul r11, r9
    r11 = t93;

    // 0x140f22e14: add r11, rsi
    r11 = t94;

    // 0x140f22e17: imul rcx, rbx
    rcx = t95;

    // 0x140f22e25: add r9, r11
    r9 = t96;

    // 0x140f22e28: add r9, rcx
    r9 = t97;

    // 0x140f22e2f: mov rbx, rdx
    rbx = v7834;

    // 0x140f22e36: add r9, rax
    r9 = v7929;

    // 0x140f22e39: mov r11, qword ptr [rbp - 0x60]
    r11 = v3327;

    // 0x140f22e4f: mov rdx, rcx
    rdx = v8041;

    // 0x140f22e5f: or rsi, rdx
    rsi = v8051;

    // 0x140f22e62: imul rdi, r14
    rdi = v7546;

    // 0x140f22e86: or rdx, rax
    rdx = v8108;

    // 0x140f22ea5: add r11, rsi
    r11 = v8139;

    // 0x140f22eaa: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6279;

    // 0x140f22eb2: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3344;

    // 0x140f22eb9: mov r14, qword ptr [rbp - 0x18]
    r14 = v7364;

    // 0x140f22eda: mov r8, rdx
    r8 = v8167;

    // 0x140f22ee0: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6126;

    // 0x140f22ee6: or rdi, qword ptr [rbp - 0x68]
    rdi = v7385;

    // 0x140f22eea: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6342;

    // 0x140f22ef1: or rdi, r13
    rdi = v8259;

    // 0x140f22ef4: imul rdi, r11
    rdi = v8143;

    // 0x140f22f09: add rsi, rcx
    rsi = v8285;

    // 0x140f22f13: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4466;

    // 0x140f22f1e: mov r12, qword ptr [rbp - 8]
    r12 = v7419;

    // 0x140f22f22: mov r8, r12
    r8 = v8334;

    // 0x140f22f25: imul r12, qword ptr [rbp - 0x158]
    r12 = v3172;

    // 0x140f22f2d: mov rcx, r12
    rcx = v8338;

    // 0x140f22f3a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3131;

    // 0x140f22f44: mov r11, qword ptr [rbp - 0x90]
    r11 = v3151;

    // 0x140f22f4b: mov r12, qword ptr [rbp - 0x140]
    r12 = v3710;

    // 0x140f22f52: add r12, r11
    r12 = t98;

    // 0x140f22f55: imul r8, r12
    r8 = v8360;

    // 0x140f22f5c: sub rsi, r8
    rsi = t99;

    // 0x140f22f5f: mov r9, rsi
    r9 = v8380;

    // 0x140f22f62: sub r12, r8
    r12 = t100;

    // 0x140f22f65: add r8, rax
    r8 = t101;

    // 0x140f22f68: mov r14, qword ptr [rbp - 0x148]
    r14 = v3684;

    // 0x140f22f6f: add r11, r14
    r11 = t102;

    // 0x140f22f72: sub r11, rcx
    r11 = t103;

    // 0x140f22f75: mov rsi, r11
    rsi = v8416;

    // 0x140f22f78: add rbx, rcx
    rbx = t104;

    // 0x140f22f82: add rcx, rax
    rcx = t105;

    // 0x140f22f89: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3712;

    // 0x140f22f93: mov r10, qword ptr [rbp - 0x48]
    r10 = v6320;

    // 0x140f22f97: imul rax, r10
    rax = v8466;

    // 0x140f22fab: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4953;

    // 0x140f22fb2: imul rdi, rdx
    rdi = v8499;

    // 0x140f22fb6: mov r11, rdx
    r11 = v8257;

    // 0x140f22fcc: sub r14, rax
    r14 = t106;

    // 0x140f22fd3: sub r14, rdi
    r14 = t107;

    // 0x140f22fd6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6747;

    // 0x140f22fde: add r15, rdx
    r15 = v8559;

    // 0x140f22fe1: sub r14, rdx
    r14 = v8549;

    // 0x140f22fe4: mov rax, qword ptr [rbp - 0x68]
    rax = v7385;

    // 0x140f22fe8: or rax, qword ptr [rbp - 0xe0]
    rax = v8579;

    // 0x140f22fef: or rax, qword ptr [rbp - 0xc8]
    rax = v8581;

    // 0x140f22ff6: or rax, qword ptr [rbp - 0xe8]
    rax = v8588;

    // 0x140f23007: add rdx, r9
    rdx = t108;

    // 0x140f23014: imul rdi, r10
    rdi = v8612;

    // 0x140f23022: imul r10, rcx
    r10 = v8618;

    // 0x140f23033: imul r9, r11
    r9 = v8626;

    // 0x140f23037: mov r11, qword ptr [rbp - 0x30]
    r11 = v7834;

    // 0x140f2303b: or rax, r11
    rax = v8595;

    // 0x140f23041: imul rdx, r13
    rdx = v8604;

    // 0x140f23045: imul rsi, r13
    rsi = v8424;

    // 0x140f23060: imul rsi, rbx
    rsi = v8683;

    // 0x140f23074: imul rcx, r13
    rcx = v8705;

    // 0x140f23078: or r13, r11
    r13 = v6804;

    // 0x140f2307b: imul r14, r13
    r14 = v8571;

    // 0x140f2307f: add r14, r15
    r14 = v8724;

    // 0x140f23082: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3344;

    // 0x140f23090: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3076;

    // 0x140f23097: add r14, qword ptr [rbp - 0xc0]
    r14 = t109;

    // 0x140f2309e: sub r14, qword ptr [rbp - 0x20]
    r14 = t110;

    // 0x140f230a2: imul rax, r14
    rax = v8759;

    // 0x140f230a6: add rax, qword ptr [rbp - 0x50]
    rax = t111;

    // 0x140f230b1: sub r12, rdx
    r12 = t112;

    // 0x140f230b4: add r8, rdx
    r8 = t113;

    // 0x140f230b7: mov rax, r11
    rax = v8638;

    // 0x140f230be: add r8, r12
    r8 = v8798;

    // 0x140f230c8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7688;

    // 0x140f230cc: sub rdx, qword ptr [rbp - 0x98]
    rdx = t114;

    // 0x140f230d3: mov r11, qword ptr [rbp - 0x90]
    r11 = v8658;

    // 0x140f230da: sub rdx, r11
    rdx = t115;

    // 0x140f230dd: mov r8, rdx
    r8 = v8843;

    // 0x140f230ea: add rdx, r8
    rdx = t116;

    // 0x140f230ed: mov r8, qword ptr [rbp - 8]
    r8 = v8445;

    // 0x140f230f1: add r8, r11
    r8 = t117;

    // 0x140f230f8: add r8, rdx
    r8 = v8865;

    // 0x140f2310c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8896;

    // 0x140f2312c: mov r12, rbx
    r12 = v8736;

    // 0x140f23153: add rdi, rdx
    rdi = v8979;

    // 0x140f2316e: pop rbp
    rbp = v2057;

    // 0x14040bde6: mov rsp, r12
    rsp = v8931;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7595;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7754;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7840;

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
    r9 = v7997;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8305;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8728;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8771;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8812;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8877;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ccf19: mov rbx, r8
    rbx = v9045;

    // 0x1400ccf1c: mov rsi, rcx
    rsi = v9039;

    // 0x1400ccf29: mov r12, rdx
    r12 = v9095;

    // 0x1400ccf2c: imul r12, rax
    r12 = t118;

    // 0x1400ccf30: mov r9, r12
    r9 = v9229;

    // 0x1400ccf33: shr r9, 0x20
    r9 = t119;

    // 0x1400ccf37: mov rcx, r12
    rcx = v9229;

    // 0x1400ccf3a: shr rcx, 0x3c
    rcx = t120;

    // 0x1400ccf3e: shr r9, cl
    r9 = t121;

    // 0x1400ccf44: sete cl
    rcx = t122;

    // 0x1400ccf4a: sete r8b
    r8 = t123;

    // 0x1400ccf4e: or r8b, cl
    r8 = t124;

    // 0x1400ccf57: xor r12, r9
    r12 = t125;

    // 0x1400ccf5a: imul r12, rax
    r12 = t126;

    // 0x1400ccf5e: xor r12, rdx
    r12 = t127;

    // 0x1400ccf61: movabs r8, 0xcd93eb846cfec514
    r8 = 0xcd93eb846cfec514;

    // 0x1400ccf75: movabs r9, 0x14cafff027f6aab2
    r9 = 0x14cafff027f6aab2;

    // 0x1400ccf7f: lea r15, [rbx + rsi]
    r15 = t128;

    // 0x1400ccf8d: imul rax, r12
    rax = t129;

    // 0x1400ccf9b: xor rbp, rax
    rbp = t130;

    // 0x1400ccfe7: mov r13, rsi
    r13 = v9223;

    // 0x1400ccfed: mov rcx, qword ptr [rsp + 0x20]
    rcx = v9095;

    // 0x1400cd002: imul rax, r12
    rax = t131;

    // 0x1400cd010: xor rcx, rdx
    rcx = t132;

    // 0x1400cd013: xor rcx, rax
    rcx = t133;

    // 0x1400cd020: imul rdx, r12
    rdx = t134;

    // 0x1400cd02b: sub rax, rdx
    rax = t135;

    // 0x1400cd02e: call rax
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t136;
    *(uint8_t*)0x7fff001fee4e = t137;
    *(uint8_t*)0x7fff001fee4d = t138;
    *(uint8_t*)0x7fff001fee4c = t139;
    *(uint8_t*)0x7fff001fee4b = t140;
    *(uint8_t*)0x7fff001fee4a = t141;
    *(uint8_t*)0x7fff001fee49 = t142;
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
    *(uint8_t*)0x7fff001fee77 = t143;
    *(uint8_t*)0x7fff001fee76 = t144;
    *(uint8_t*)0x7fff001fee75 = t145;
    *(uint8_t*)0x7fff001fee74 = t146;
    *(uint8_t*)0x7fff001fee73 = t147;
    *(uint8_t*)0x7fff001fee72 = t148;
    *(uint8_t*)0x7fff001fee71 = t149;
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
    *(uint8_t*)0x7fff001fee97 = t150;
    *(uint8_t*)0x7fff001fee96 = t151;
    *(uint8_t*)0x7fff001fee95 = t152;
    *(uint8_t*)0x7fff001fee94 = t153;
    *(uint8_t*)0x7fff001fee93 = t154;
    *(uint8_t*)0x7fff001fee92 = t155;
    *(uint8_t*)0x7fff001fee91 = t156;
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
    *(uint8_t*)0x7fff001feecf = t157;
    *(uint8_t*)0x7fff001feece = t158;
    *(uint8_t*)0x7fff001feecd = t159;
    *(uint8_t*)0x7fff001feecc = t160;
    *(uint8_t*)0x7fff001feecb = t161;
    *(uint8_t*)0x7fff001feeca = t162;
    *(uint8_t*)0x7fff001feec9 = t163;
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
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001fef2f = t171;
    *(uint8_t*)0x7fff001fef2e = t172;
    *(uint8_t*)0x7fff001fef2d = t173;
    *(uint8_t*)0x7fff001fef2c = t174;
    *(uint8_t*)0x7fff001fef2b = t175;
    *(uint8_t*)0x7fff001fef2a = t176;
    *(uint8_t*)0x7fff001fef29 = t177;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t178;
    *(uint8_t*)0x7fff001fef3e = t179;
    *(uint8_t*)0x7fff001fef3d = t180;
    *(uint8_t*)0x7fff001fef3c = t181;
    *(uint8_t*)0x7fff001fef3b = t182;
    *(uint8_t*)0x7fff001fef3a = t183;
    *(uint8_t*)0x7fff001fef39 = t184;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t185;
    *(uint8_t*)0x7fff001fef46 = t186;
    *(uint8_t*)0x7fff001fef45 = t187;
    *(uint8_t*)0x7fff001fef44 = t188;
    *(uint8_t*)0x7fff001fef43 = t189;
    *(uint8_t*)0x7fff001fef42 = t190;
    *(uint8_t*)0x7fff001fef41 = t191;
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
    *(uint8_t*)0x7fff001fef67 = t192;
    *(uint8_t*)0x7fff001fef66 = t193;
    *(uint8_t*)0x7fff001fef65 = t194;
    *(uint8_t*)0x7fff001fef64 = t195;
    *(uint8_t*)0x7fff001fef63 = t196;
    *(uint8_t*)0x7fff001fef62 = t197;
    *(uint8_t*)0x7fff001fef61 = t198;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t199;
    *(uint8_t*)0x7fff001fef96 = t200;
    *(uint8_t*)0x7fff001fef95 = t201;
    *(uint8_t*)0x7fff001fef94 = t202;
    *(uint8_t*)0x7fff001fef93 = t203;
    *(uint8_t*)0x7fff001fef92 = t204;
    *(uint8_t*)0x7fff001fef91 = t205;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t206;
    *(uint8_t*)0x7fff001fef9e = t207;
    *(uint8_t*)0x7fff001fef9d = t208;
    *(uint8_t*)0x7fff001fef9c = t209;
    *(uint8_t*)0x7fff001fef9b = t210;
    *(uint8_t*)0x7fff001fef9a = t211;
    *(uint8_t*)0x7fff001fef99 = t212;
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
    *(uint8_t*)0x7fff001fefb7 = t213;
    *(uint8_t*)0x7fff001fefb6 = t214;
    *(uint8_t*)0x7fff001fefb5 = t215;
    *(uint8_t*)0x7fff001fefb4 = t216;
    *(uint8_t*)0x7fff001fefb3 = t217;
    *(uint8_t*)0x7fff001fefb2 = t218;
    *(uint8_t*)0x7fff001fefb1 = t219;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c5ed0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14283c31f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14283c32d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14283c342: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140f21d13: push rbp
    *(uint8_t*)0x7fff001fee37 = t192;
    *(uint8_t*)0x7fff001fee36 = t193;
    *(uint8_t*)0x7fff001fee35 = t194;
    *(uint8_t*)0x7fff001fee34 = t195;
    *(uint8_t*)0x7fff001fee33 = t196;
    *(uint8_t*)0x7fff001fee32 = t197;
    *(uint8_t*)0x7fff001fee31 = t198;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f21d26: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t220;
    *(uint8_t*)0x7fff001fee1e = t221;
    *(uint8_t*)0x7fff001fee1d = t222;
    *(uint8_t*)0x7fff001fee1c = t223;
    *(uint8_t*)0x7fff001fee1b = t224;
    *(uint8_t*)0x7fff001fee1a = t225;
    *(uint8_t*)0x7fff001fee19 = t226;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x140f21d4a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t227;
    *(uint8_t*)0x7fff001fee0e = t228;
    *(uint8_t*)0x7fff001fee0d = t229;
    *(uint8_t*)0x7fff001fee0c = t230;
    *(uint8_t*)0x7fff001fee0b = t231;
    *(uint8_t*)0x7fff001fee0a = t232;
    *(uint8_t*)0x7fff001fee09 = t233;
    *(uint64_t*)0x7fff001fee08 = v2826;

    // 0x140f21d5b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xeebcefaf58e28baa;

    // 0x140f21d6e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x443c27dbad1393a6;

    // 0x140f21d74: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2883;

    // 0x140f21d84: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x443c27dbad1393a5;

    // 0x140f21d8d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2913;

    // 0x140f21dad: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2941;

    // 0x140f21e2f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2939;

    // 0x140f21e33: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x92;
    *(uint8_t*)0x7fff001fed3e = 0x89;
    *(uint8_t*)0x7fff001fed3d = 0x24;
    *(uint8_t*)0x7fff001fed3c = 0xf6;
    *(uint8_t*)0x7fff001fed3b = 0x11;
    *(uint8_t*)0x7fff001fed3a = 0x7d;
    *(uint8_t*)0x7fff001fed39 = 0xc8;
    *(uint64_t*)0x7fff001fed38 = v3076;

    // 0x140f21e42: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t234;
    *(uint8_t*)0x7fff001fed0e = t235;
    *(uint8_t*)0x7fff001fed0d = t236;
    *(uint8_t*)0x7fff001fed0c = t237;
    *(uint8_t*)0x7fff001fed0b = t238;
    *(uint8_t*)0x7fff001fed0a = t239;
    *(uint8_t*)0x7fff001fed09 = t240;
    *(uint64_t*)0x7fff001fed08 = v3110;

    // 0x140f21e56: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3131;

    // 0x140f21e6a: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3151;

    // 0x140f21e7c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t241;
    *(uint8_t*)0x7fff001fecde = t242;
    *(uint8_t*)0x7fff001fecdd = t243;
    *(uint8_t*)0x7fff001fecdc = t244;
    *(uint8_t*)0x7fff001fecdb = t245;
    *(uint8_t*)0x7fff001fecda = t246;
    *(uint8_t*)0x7fff001fecd9 = t247;
    *(uint64_t*)0x7fff001fecd8 = v3172;

    // 0x140f21e83: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2864;

    // 0x140f21ea4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2c5180f5df929249;

    // 0x140f21eab: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3235;

    // 0x140f21ebf: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2c5180f5df92924a;

    // 0x140f21ec2: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x7f;
    *(uint8_t*)0x7fff001fed7e = 0x5d;
    *(uint8_t*)0x7fff001fed7d = 0x22;
    *(uint8_t*)0x7fff001fed7c = 0xf9;
    *(uint8_t*)0x7fff001fed7b = 0xfd;
    *(uint8_t*)0x7fff001fed7a = 0x33;
    *(uint8_t*)0x7fff001fed79 = 0x29;
    *(uint64_t*)0x7fff001fed78 = v2820;

    // 0x140f21ecd: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3276;

    // 0x140f21edb: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3291;

    // 0x140f21ef7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3327;

    // 0x140f21f47: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3340;

    // 0x140f21f74: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3469;

    // 0x140f21f8b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f21f95: mov dword ptr [rbp - 0x80], r8d
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x140f21fc8: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x74;
    *(uint8_t*)0x7fff001fed2e = 0xa2;
    *(uint8_t*)0x7fff001fed2d = 0x4c;
    *(uint8_t*)0x7fff001fed2c = 0xa;
    *(uint8_t*)0x7fff001fed2b = 0x34;
    *(uint8_t*)0x7fff001fed2a = 0x9c;
    *(uint8_t*)0x7fff001fed29 = 0xa6;
    *(uint64_t*)0x7fff001fed28 = v3495;

    // 0x140f21fd9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f21fdc: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3344;

    // 0x140f21fee: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xba;
    *(uint8_t*)0x7fff001fed46 = 0x36;
    *(uint8_t*)0x7fff001fed45 = 0x7b;
    *(uint8_t*)0x7fff001fed44 = 0xce;
    *(uint8_t*)0x7fff001fed43 = 0xc7;
    *(uint8_t*)0x7fff001fed42 = 0x54;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3617;

    // 0x140f21ff9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t248;
    *(uint8_t*)0x7fff001fed1e = t249;
    *(uint8_t*)0x7fff001fed1d = t250;
    *(uint8_t*)0x7fff001fed1c = t251;
    *(uint8_t*)0x7fff001fed1b = t252;
    *(uint8_t*)0x7fff001fed1a = t253;
    *(uint8_t*)0x7fff001fed19 = t254;
    *(uint64_t*)0x7fff001fed18 = v3630;

    // 0x140f22004: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3643;

    // 0x140f22016: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3658;

    // 0x140f22024: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t255;
    *(uint8_t*)0x7fff001fecfe = t256;
    *(uint8_t*)0x7fff001fecfd = t257;
    *(uint8_t*)0x7fff001fecfc = t258;
    *(uint8_t*)0x7fff001fecfb = t259;
    *(uint8_t*)0x7fff001fecfa = t260;
    *(uint8_t*)0x7fff001fecf9 = t261;
    *(uint64_t*)0x7fff001fecf8 = v3671;

    // 0x140f22032: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t262;
    *(uint8_t*)0x7fff001fecee = t263;
    *(uint8_t*)0x7fff001feced = t264;
    *(uint8_t*)0x7fff001fecec = t265;
    *(uint8_t*)0x7fff001feceb = t266;
    *(uint8_t*)0x7fff001fecea = t267;
    *(uint8_t*)0x7fff001fece9 = t268;
    *(uint64_t*)0x7fff001fece8 = v3684;

    // 0x140f22040: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t269;
    *(uint8_t*)0x7fff001fed76 = t270;
    *(uint8_t*)0x7fff001fed75 = t271;
    *(uint8_t*)0x7fff001fed74 = t272;
    *(uint8_t*)0x7fff001fed73 = t273;
    *(uint8_t*)0x7fff001fed72 = t274;
    *(uint8_t*)0x7fff001fed71 = t275;
    *(uint64_t*)0x7fff001fed70 = v3697;

    // 0x140f22055: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xe1;
    *(uint8_t*)0x7fff001fece6 = 0xe2;
    *(uint8_t*)0x7fff001fece5 = 0xe7;
    *(uint8_t*)0x7fff001fece4 = 0x43;
    *(uint8_t*)0x7fff001fece3 = 0x46;
    *(uint8_t*)0x7fff001fece2 = 0x25;
    *(uint8_t*)0x7fff001fece1 = 0x19;
    *(uint64_t*)0x7fff001fece0 = v3712;

    // 0x140f22064: mov dword ptr [rdx + rcx], r9d
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x140f2206f: movups xmmword ptr [rdi + r9], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x140f22074: mov qword ptr [rsi + r9], r12
    *(uint8_t*)0x7fff001fed87 = t276;
    *(uint8_t*)0x7fff001fed86 = t277;
    *(uint8_t*)0x7fff001fed85 = t278;
    *(uint8_t*)0x7fff001fed84 = t279;
    *(uint8_t*)0x7fff001fed83 = t280;
    *(uint8_t*)0x7fff001fed82 = t281;
    *(uint8_t*)0x7fff001fed81 = t282;
    *(uint64_t*)0x7fff001fed80 = v3710;

    // 0x140f22078: mov qword ptr [rax + r9], r10
    *(uint8_t*)0x7fff001fed87 = t269;
    *(uint8_t*)0x7fff001fed86 = t270;
    *(uint8_t*)0x7fff001fed85 = t271;
    *(uint8_t*)0x7fff001fed84 = t272;
    *(uint8_t*)0x7fff001fed83 = t273;
    *(uint8_t*)0x7fff001fed82 = t274;
    *(uint8_t*)0x7fff001fed81 = t275;
    *(uint64_t*)0x7fff001fed80 = v3697;

    // 0x140f22085: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x140f220b1: mov qword ptr [r13 + r9], r8
    *(uint8_t*)0x7fff001fed87 = t283;
    *(uint8_t*)0x7fff001fed86 = t284;
    *(uint8_t*)0x7fff001fed85 = t285;
    *(uint8_t*)0x7fff001fed84 = t286;
    *(uint8_t*)0x7fff001fed83 = t287;
    *(uint8_t*)0x7fff001fed82 = t288;
    *(uint8_t*)0x7fff001fed81 = t289;
    *(uint64_t*)0x7fff001fed80 = v3656;

    // 0x140f220d1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f220d9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3889;

    // 0x140f2215e: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x4d;
    *(uint8_t*)0x7fff001fed06 = 0x1e;
    *(uint8_t*)0x7fff001fed05 = 0x85;
    *(uint8_t*)0x7fff001fed04 = 0xe2;
    *(uint8_t*)0x7fff001fed03 = 0x8;
    *(uint8_t*)0x7fff001fed02 = 0xb4;
    *(uint8_t*)0x7fff001fed01 = 0x47;
    *(uint64_t*)0x7fff001fed00 = v4025;

    // 0x140f221ad: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = t276;
    *(uint8_t*)0x7fff001fecf6 = t277;
    *(uint8_t*)0x7fff001fecf5 = t278;
    *(uint8_t*)0x7fff001fecf4 = t279;
    *(uint8_t*)0x7fff001fecf3 = t280;
    *(uint8_t*)0x7fff001fecf2 = t281;
    *(uint8_t*)0x7fff001fecf1 = t282;
    *(uint64_t*)0x7fff001fecf0 = v3710;

    // 0x140f221ea: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4202;

    // 0x140f22216: mov qword ptr [r10 + r9], rdx
    *(uint8_t*)0x7fff001ff07f = t290;
    *(uint8_t*)0x7fff001ff07e = t291;
    *(uint8_t*)0x7fff001ff07d = t292;
    *(uint8_t*)0x7fff001ff07c = t293;
    *(uint8_t*)0x7fff001ff07b = t294;
    *(uint8_t*)0x7fff001ff07a = t295;
    *(uint8_t*)0x7fff001ff079 = t296;
    *(uint64_t*)0x7fff001ff078 = v4147;

    // 0x140f22221: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x4;
    *(uint8_t*)0x7fff001fed36 = 0xc3;
    *(uint8_t*)0x7fff001fed35 = 0xca;
    *(uint8_t*)0x7fff001fed34 = 0xf0;
    *(uint8_t*)0x7fff001fed33 = 0x8c;
    *(uint8_t*)0x7fff001fed32 = 0x8f;
    *(uint8_t*)0x7fff001fed31 = 0x25;
    *(uint64_t*)0x7fff001fed30 = v4184;

    // 0x140f2223d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4311;

    // 0x140f22287: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f2228d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4415;

    // 0x140f222a5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4432;

    // 0x140f222b9: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xa3;
    *(uint8_t*)0x7fff001fed16 = 0x96;
    *(uint8_t*)0x7fff001fed15 = 0x64;
    *(uint8_t*)0x7fff001fed14 = 0x6a;
    *(uint8_t*)0x7fff001fed13 = 0x82;
    *(uint8_t*)0x7fff001fed12 = 0xdb;
    *(uint8_t*)0x7fff001fed11 = 0x75;
    *(uint64_t*)0x7fff001fed10 = v4466;

    // 0x140f2232f: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint32_t*)0x7fff001ff060 = 0x0;

    // 0x140f2243c: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f22443: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f2244b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4953;

    // 0x140f2247c: mov dword ptr [r13 + rcx], eax
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x10;
    *(uint32_t*)0x7fff001ff0d0 = 0x10;

    // 0x140f224d6: mov word ptr [rax + rsi], cx
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x10;
    *(uint16_t*)0x7fff001ff0d4 = 0x10;

    // 0x140f22562: mov word ptr [rdx + rax], cx
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x20;
    *(uint16_t*)0x7fff001ff180 = 0x20;

    // 0x140f22797: mov qword ptr [rax + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xcf;
    *(uint64_t*)0x7fff001ff008 = v5619;

    // 0x140f227b1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2cabd1556ad5fa1f;

    // 0x140f2282a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6126;

    // 0x140f2286d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xa;
    *(uint8_t*)0x7fff001fedb6 = 0x9d;
    *(uint8_t*)0x7fff001fedb5 = 0x8f;
    *(uint8_t*)0x7fff001fedb4 = 0x67;
    *(uint8_t*)0x7fff001fedb3 = 0x3c;
    *(uint8_t*)0x7fff001fedb2 = 0x72;
    *(uint8_t*)0x7fff001fedb1 = 0xcc;
    *(uint64_t*)0x7fff001fedb0 = v6199;

    // 0x140f228ad: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xb0;
    *(uint8_t*)0x7fff001fedbe = 0x44;
    *(uint8_t*)0x7fff001fedbd = 0x76;
    *(uint8_t*)0x7fff001fedbc = 0x9d;
    *(uint8_t*)0x7fff001fedbb = 0x67;
    *(uint8_t*)0x7fff001fedba = 0x3a;
    *(uint8_t*)0x7fff001fedb9 = 0xed;
    *(uint64_t*)0x7fff001fedb8 = v6279;

    // 0x140f228c2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6320;

    // 0x140f228cd: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6342;

    // 0x140f22a2d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6747;

    // 0x140f22c21: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x6e;
    *(uint8_t*)0x7fff001fee1e = 0xbd;
    *(uint8_t*)0x7fff001fee1d = 0x22;
    *(uint8_t*)0x7fff001fee1c = 0x29;
    *(uint8_t*)0x7fff001fee1b = 0xf4;
    *(uint8_t*)0x7fff001fee1a = 0xdb;
    *(uint8_t*)0x7fff001fee19 = 0xd4;
    *(uint64_t*)0x7fff001fee18 = v7364;

    // 0x140f22c2d: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7385;

    // 0x140f22c78: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xac;
    *(uint8_t*)0x7fff001fee16 = 0xe;
    *(uint8_t*)0x7fff001fee15 = 0x82;
    *(uint8_t*)0x7fff001fee14 = 0x65;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x6e;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7430;

    // 0x140f22cc4: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x19;
    *(uint8_t*)0x7fff001fede6 = 0x85;
    *(uint8_t*)0x7fff001fede5 = 0x5d;
    *(uint8_t*)0x7fff001fede4 = 0x6e;
    *(uint8_t*)0x7fff001fede3 = 0xee;
    *(uint8_t*)0x7fff001fede2 = 0xf0;
    *(uint8_t*)0x7fff001fede1 = 0x38;
    *(uint64_t*)0x7fff001fede0 = v7556;

    // 0x140f22cf9: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v7419;

    // 0x140f22d32: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x23;
    *(uint8_t*)0x7fff001fedfe = 0x54;
    *(uint8_t*)0x7fff001fedfd = 0xfe;
    *(uint8_t*)0x7fff001fedfc = 0xb9;
    *(uint8_t*)0x7fff001fedfb = 0x1a;
    *(uint8_t*)0x7fff001fedfa = 0x9;
    *(uint8_t*)0x7fff001fedf9 = 0xd3;
    *(uint64_t*)0x7fff001fedf8 = v7688;

    // 0x140f22e32: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7834;

    // 0x140f22e69: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x140f22e6e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f22ebd: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = 0x6e;
    *(uint8_t*)0x7fff001fee46 = 0xbd;
    *(uint8_t*)0x7fff001fee45 = 0x22;
    *(uint8_t*)0x7fff001fee44 = 0x29;
    *(uint8_t*)0x7fff001fee43 = 0xf4;
    *(uint8_t*)0x7fff001fee42 = 0xdb;
    *(uint8_t*)0x7fff001fee41 = 0xd4;
    *(uint64_t*)0x7fff001fee40 = v8169;

    // 0x140f22ec0: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
    *(uint64_t*)0x7fff001fee48 = v7595;

    // 0x140f22ec4: mov qword ptr [rdx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t304;
    *(uint8_t*)0x7fff001fee76 = t305;
    *(uint8_t*)0x7fff001fee75 = t306;
    *(uint8_t*)0x7fff001fee74 = t307;
    *(uint8_t*)0x7fff001fee73 = t308;
    *(uint8_t*)0x7fff001fee72 = t309;
    *(uint8_t*)0x7fff001fee71 = t310;
    *(uint64_t*)0x7fff001fee70 = v7754;

    // 0x140f22ec8: mov qword ptr [rdx + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t311;
    *(uint8_t*)0x7fff001fee8e = t312;
    *(uint8_t*)0x7fff001fee8d = t313;
    *(uint8_t*)0x7fff001fee8c = t314;
    *(uint8_t*)0x7fff001fee8b = t315;
    *(uint8_t*)0x7fff001fee8a = t316;
    *(uint8_t*)0x7fff001fee89 = t317;
    *(uint64_t*)0x7fff001fee88 = v7840;

    // 0x140f22ecc: mov qword ptr [rdx + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8074;

    // 0x140f22ed3: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t318;
    *(uint8_t*)0x7fff001fef2e = t319;
    *(uint8_t*)0x7fff001fef2d = t320;
    *(uint8_t*)0x7fff001fef2c = t321;
    *(uint8_t*)0x7fff001fef2b = t322;
    *(uint8_t*)0x7fff001fef2a = t323;
    *(uint8_t*)0x7fff001fef29 = t324;
    *(uint64_t*)0x7fff001fef28 = v7997;

    // 0x140f22f0c: mov qword ptr [r8 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8305;

    // 0x140f22f7b: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t325;
    *(uint8_t*)0x7fff001fed9e = t326;
    *(uint8_t*)0x7fff001fed9d = t327;
    *(uint8_t*)0x7fff001fed9c = t328;
    *(uint8_t*)0x7fff001fed9b = t329;
    *(uint8_t*)0x7fff001fed9a = t330;
    *(uint8_t*)0x7fff001fed99 = t331;
    *(uint64_t*)0x7fff001fed98 = v8426;

    // 0x140f22f85: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t332;
    *(uint8_t*)0x7fff001fee2e = t333;
    *(uint8_t*)0x7fff001fee2d = t334;
    *(uint8_t*)0x7fff001fee2c = t335;
    *(uint8_t*)0x7fff001fee2b = t336;
    *(uint8_t*)0x7fff001fee2a = t337;
    *(uint8_t*)0x7fff001fee29 = t338;
    *(uint64_t*)0x7fff001fee28 = v8445;

    // 0x140f23049: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t339;
    *(uint8_t*)0x7fff001feda6 = t340;
    *(uint8_t*)0x7fff001feda5 = t341;
    *(uint8_t*)0x7fff001feda4 = t342;
    *(uint8_t*)0x7fff001feda3 = t343;
    *(uint8_t*)0x7fff001feda2 = t344;
    *(uint8_t*)0x7fff001feda1 = t345;
    *(uint64_t*)0x7fff001feda0 = v8658;

    // 0x140f23089: mov qword ptr [rbx + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t346;
    *(uint8_t*)0x7fff001fef46 = t347;
    *(uint8_t*)0x7fff001fef45 = t348;
    *(uint8_t*)0x7fff001fef44 = t349;
    *(uint8_t*)0x7fff001fef43 = t350;
    *(uint8_t*)0x7fff001fef42 = t351;
    *(uint8_t*)0x7fff001fef41 = t352;
    *(uint64_t*)0x7fff001fef40 = v8728;

    // 0x140f230aa: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t353;
    *(uint8_t*)0x7fff001fef66 = t354;
    *(uint8_t*)0x7fff001fef65 = t355;
    *(uint8_t*)0x7fff001fef64 = t356;
    *(uint8_t*)0x7fff001fef63 = t357;
    *(uint8_t*)0x7fff001fef62 = t358;
    *(uint8_t*)0x7fff001fef61 = t359;
    *(uint64_t*)0x7fff001fef60 = v8771;

    // 0x140f230c1: mov qword ptr [rbx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
    *(uint64_t*)0x7fff001fef98 = v8812;

    // 0x140f230fb: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
    *(uint64_t*)0x7fff001fefb0 = v8877;

    // 0x140f23125: mov qword ptr [rbx + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v8912;

    // 0x14040bde9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xbd;
    *(uint64_t*)0x7fff001fee38 = 0x14040bdee;

    // 0x14040bdf6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x14040bdfa;

    // 0x1400ccf09: push r15
    *(uint8_t*)0x7fff001feff7 = t374;
    *(uint8_t*)0x7fff001feff6 = t375;
    *(uint8_t*)0x7fff001feff5 = t376;
    *(uint8_t*)0x7fff001feff4 = t377;
    *(uint8_t*)0x7fff001feff3 = t378;
    *(uint8_t*)0x7fff001feff2 = t379;
    *(uint8_t*)0x7fff001feff1 = t380;
    *(uint64_t*)0x7fff001feff0 = v9075;

    // 0x1400ccf0b: push r14
    *(uint8_t*)0x7fff001fefef = t381;
    *(uint8_t*)0x7fff001fefee = t382;
    *(uint8_t*)0x7fff001fefed = t383;
    *(uint8_t*)0x7fff001fefec = t384;
    *(uint8_t*)0x7fff001fefeb = t385;
    *(uint8_t*)0x7fff001fefea = t386;
    *(uint8_t*)0x7fff001fefe9 = t387;
    *(uint64_t*)0x7fff001fefe8 = v9051;

    // 0x1400ccf0d: push r13
    *(uint8_t*)0x7fff001fefe7 = t388;
    *(uint8_t*)0x7fff001fefe6 = t389;
    *(uint8_t*)0x7fff001fefe5 = t390;
    *(uint8_t*)0x7fff001fefe4 = t391;
    *(uint8_t*)0x7fff001fefe3 = t392;
    *(uint8_t*)0x7fff001fefe2 = t393;
    *(uint8_t*)0x7fff001fefe1 = t394;
    *(uint64_t*)0x7fff001fefe0 = v9073;

    // 0x1400ccf0f: push r12
    *(uint8_t*)0x7fff001fefdf = t395;
    *(uint8_t*)0x7fff001fefde = t396;
    *(uint8_t*)0x7fff001fefdd = t397;
    *(uint8_t*)0x7fff001fefdc = t398;
    *(uint8_t*)0x7fff001fefdb = t399;
    *(uint8_t*)0x7fff001fefda = t400;
    *(uint8_t*)0x7fff001fefd9 = t401;
    *(uint64_t*)0x7fff001fefd8 = v9049;

    // 0x1400ccf11: push rsi
    *(uint8_t*)0x7fff001fefd7 = t402;
    *(uint8_t*)0x7fff001fefd6 = t403;
    *(uint8_t*)0x7fff001fefd5 = t404;
    *(uint8_t*)0x7fff001fefd4 = t405;
    *(uint8_t*)0x7fff001fefd3 = t406;
    *(uint8_t*)0x7fff001fefd2 = t407;
    *(uint8_t*)0x7fff001fefd1 = t408;
    *(uint64_t*)0x7fff001fefd0 = v9059;

    // 0x1400ccf12: push rdi
    *(uint8_t*)0x7fff001fefcf = t409;
    *(uint8_t*)0x7fff001fefce = t410;
    *(uint8_t*)0x7fff001fefcd = t411;
    *(uint8_t*)0x7fff001fefcc = t412;
    *(uint8_t*)0x7fff001fefcb = t413;
    *(uint8_t*)0x7fff001fefca = t414;
    *(uint8_t*)0x7fff001fefc9 = t415;
    *(uint64_t*)0x7fff001fefc8 = v9091;

    // 0x1400ccf13: push rbp
    *(uint8_t*)0x7fff001fefc7 = t416;
    *(uint8_t*)0x7fff001fefc6 = t417;
    *(uint8_t*)0x7fff001fefc5 = t418;
    *(uint8_t*)0x7fff001fefc4 = t419;
    *(uint8_t*)0x7fff001fefc3 = t420;
    *(uint8_t*)0x7fff001fefc2 = t421;
    *(uint8_t*)0x7fff001fefc1 = t422;
    *(uint64_t*)0x7fff001fefc0 = v9081;

    // 0x1400ccf14: push rbx
    *(uint8_t*)0x7fff001fefbf = t423;
    *(uint8_t*)0x7fff001fefbe = t424;
    *(uint8_t*)0x7fff001fefbd = t425;
    *(uint8_t*)0x7fff001fefbc = t426;
    *(uint8_t*)0x7fff001fefbb = t427;
    *(uint8_t*)0x7fff001fefba = t428;
    *(uint8_t*)0x7fff001fefb9 = t429;
    *(uint64_t*)0x7fff001fefb8 = v9089;

    // 0x1400ccf41: test rsi, rsi
    *(bytes<0>*)<sym> = v9223;

    // 0x1400ccf47: test r8, r8
    *(bytes<0>*)<sym> = v9045;

    // 0x1400ccf9e: cmp rbx, rbp
    *(bytes<0>*)<sym> = t430;

    // 0x1400ccfa1: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fefb7 = t431;
    *(uint8_t*)0x7fff001fefb6 = t432;
    *(uint8_t*)0x7fff001fefb5 = t433;
    *(uint8_t*)0x7fff001fefb4 = t434;
    *(uint8_t*)0x7fff001fefb3 = t435;
    *(uint8_t*)0x7fff001fefb2 = t436;
    *(uint8_t*)0x7fff001fefb1 = t437;
    *(uint64_t*)0x7fff001fefb0 = v9095;

    // 0x1400ccfea: cmp rsi, r15
    *(bytes<0>*)<sym> = t438;

    // 0x1400cd02e: call rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0xc;
    *(uint8_t*)0x7fff001fef89 = 0xd0;
    *(uint64_t*)0x7fff001fef88 = 0x1400cd030;

    // 0xa73e7755008c2375: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t439;
    *(uint8_t*)0xa73e7755008c2375 = t439;

    // 0xa73e7755008c2377: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t440;
    *(uint8_t*)0xa73e7755008c2375 = t440;

    // 0xa73e7755008c2379: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t441;
    *(uint8_t*)0xa73e7755008c2375 = t441;

    // 0xa73e7755008c237b: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t442;
    *(uint8_t*)0xa73e7755008c2375 = t442;

    // 0xa73e7755008c237d: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t443;
    *(uint8_t*)0xa73e7755008c2375 = t443;

    // 0xa73e7755008c237f: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t444;
    *(uint8_t*)0xa73e7755008c2375 = t444;

    // 0xa73e7755008c2381: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t445;
    *(uint8_t*)0xa73e7755008c2375 = t445;

    // 0xa73e7755008c2383: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t446;
    *(uint8_t*)0xa73e7755008c2375 = t446;

    // 0xa73e7755008c2385: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t447;
    *(uint8_t*)0xa73e7755008c2375 = t447;

    // 0xa73e7755008c2387: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t448;
    *(uint8_t*)0xa73e7755008c2375 = t448;

    // 0xa73e7755008c2389: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t449;
    *(uint8_t*)0xa73e7755008c2375 = t449;

    // 0xa73e7755008c238b: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t450;
    *(uint8_t*)0xa73e7755008c2375 = t450;

    // 0xa73e7755008c238d: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t451;
    *(uint8_t*)0xa73e7755008c2375 = t451;

    // 0xa73e7755008c238f: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t452;
    *(uint8_t*)0xa73e7755008c2375 = t452;

    // 0xa73e7755008c2391: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t453;
    *(uint8_t*)0xa73e7755008c2375 = t453;

    // 0xa73e7755008c2393: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t454;
    *(uint8_t*)0xa73e7755008c2375 = t454;

    // 0xa73e7755008c2395: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t455;
    *(uint8_t*)0xa73e7755008c2375 = t455;

    // 0xa73e7755008c2397: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t456;
    *(uint8_t*)0xa73e7755008c2375 = t456;

    // 0xa73e7755008c2399: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t457;
    *(uint8_t*)0xa73e7755008c2375 = t457;

    // 0xa73e7755008c239b: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t458;
    *(uint8_t*)0xa73e7755008c2375 = t458;

    // 0xa73e7755008c239d: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t459;
    *(uint8_t*)0xa73e7755008c2375 = t459;

    // 0xa73e7755008c239f: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t460;
    *(uint8_t*)0xa73e7755008c2375 = t460;

    // 0xa73e7755008c23a1: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t461;
    *(uint8_t*)0xa73e7755008c2375 = t461;

    // 0xa73e7755008c23a3: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t462;
    *(uint8_t*)0xa73e7755008c2375 = t462;

    // 0xa73e7755008c23a5: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t463;
    *(uint8_t*)0xa73e7755008c2375 = t463;

    // 0xa73e7755008c23a7: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t464;
    *(uint8_t*)0xa73e7755008c2375 = t464;

    // 0xa73e7755008c23a9: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t465;
    *(uint8_t*)0xa73e7755008c2375 = t465;

    // 0xa73e7755008c23ab: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t466;
    *(uint8_t*)0xa73e7755008c2375 = t466;

    // 0xa73e7755008c23ad: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t467;
    *(uint8_t*)0xa73e7755008c2375 = t467;

    // 0xa73e7755008c23af: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t468;
    *(uint8_t*)0xa73e7755008c2375 = t468;

    // 0xa73e7755008c23b1: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t469;
    *(uint8_t*)0xa73e7755008c2375 = t469;

    // 0xa73e7755008c23b3: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t470;
    *(uint8_t*)0xa73e7755008c2375 = t470;

    // 0xa73e7755008c23b5: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t471;
    *(uint8_t*)0xa73e7755008c2375 = t471;

    // 0xa73e7755008c23b7: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t472;
    *(uint8_t*)0xa73e7755008c2375 = t472;

    // 0xa73e7755008c23b9: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t473;
    *(uint8_t*)0xa73e7755008c2375 = t473;

    // 0xa73e7755008c23bb: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t474;
    *(uint8_t*)0xa73e7755008c2375 = t474;

    // 0xa73e7755008c23bd: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t475;
    *(uint8_t*)0xa73e7755008c2375 = t475;

    // 0xa73e7755008c23bf: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t476;
    *(uint8_t*)0xa73e7755008c2375 = t476;

    // 0xa73e7755008c23c1: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t477;
    *(uint8_t*)0xa73e7755008c2375 = t477;

    // 0xa73e7755008c23c3: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t478;
    *(uint8_t*)0xa73e7755008c2375 = t478;

    // 0xa73e7755008c23c5: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t479;
    *(uint8_t*)0xa73e7755008c2375 = t479;

    // 0xa73e7755008c23c7: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t480;
    *(uint8_t*)0xa73e7755008c2375 = t480;

    // 0xa73e7755008c23c9: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t481;
    *(uint8_t*)0xa73e7755008c2375 = t481;
```
