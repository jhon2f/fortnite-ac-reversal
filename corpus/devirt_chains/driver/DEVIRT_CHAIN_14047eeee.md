# Devirtualized pseudocode — chain driver_14047eeee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047eeee` |
| seed | `0xf8d938bedf225b70` |
| insns_emulated | `4000` |
| expected_insns | `1886` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9831cae27ba33624` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1792 |
| raw mem_writes | 5588 |
| stmts after lifting | 3356 |
| constant-only writes before fold | 1868 |
| constant-only writes after fold  | 1868 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 1255 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.79 |

## Final register state (meta.final_regs)

```
   rax = 0x9831cae27ba3261c
   rcx = 0x0
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9831cae27ba33626
```

## CSE common sub-expressions

```
    t1 = (v7069 ^ v7065)
    t2 = (v7071 * v7065)
    t3 = (v7082 >> 0x3c)
    t4 = (v7091 >> 0x20)
    t5 = (v7093 >> (zext<64>(extract<7:0>(v7084)) & 0x3f))
    t6 = (v7100 ^ v7078)
    t7 = (v7117 * v7065)
    t8 = (v7130 ^ v7128)
    t9 = (v7132 * v7128)
   t10 = (v7143 >> 0x3c)
   t11 = (v7152 >> 0x20)
   t12 = (v7154 >> (zext<64>(extract<7:0>(v7145)) & 0x3f))
   t13 = (v7161 ^ v7139)
   t14 = (v7168 * v7128)
   t15 = (v7124 ^ v7175)
   t16 = (v7188 ^ v7186)
   t17 = (v7190 * v7186)
   t18 = (v7201 >> 0x3c)
   t19 = (v7210 >> 0x20)
   t20 = (v7212 >> (zext<64>(extract<7:0>(v7203)) & 0x3f))
   t21 = (v7226 + v7179)
   t22 = (v7219 ^ v7197)
   t23 = (v7236 * v7186)
   t24 = (v7243 ^ v7175)
   t25 = (v7256 ^ v7254)
   t26 = (v7258 * v7254)
   t27 = (v7269 >> 0x3c)
   t28 = (v7278 >> 0x20)
   t29 = (v7280 >> (zext<64>(extract<7:0>(v7271)) & 0x3f))
   t30 = (v7294 ^ v7247)
   t31 = (v7287 ^ v7265)
   t32 = (v7303 * v7254)
   t33 = (v7310 ^ v7175)
   t34 = (v7321 ^ v7314)
   t35 = (v7323 | v7296)
   t36 = concat(0x0, ((v7365 == 1) ? 0x1 : 0x0))
   t37 = (v7371 ^ v7369)
   t38 = (v7373 * v7369)
   t39 = (v7384 >> 0x3c)
   t40 = (v7393 >> 0x20)
   t41 = (v7395 >> (zext<64>(extract<7:0>(v7386)) & 0x3f))
   t42 = (v7402 ^ v7380)
   t43 = (v7409 * v7369)
   t44 = (v7416 ^ v7175)
   t45 = concat(0x0, ((v7435 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v7441)
   t47 = (v7228 * v7442)
   t48 = (v7486 - v7460)
   t49 = (v7643 - v7540)
   t50 = (v7566 - v7540)
   t51 = (v7673 + v7665)
   t52 = (v7737 + v7687)
   t53 = (v8130 - v7540)
   t54 = (v8204 + v8156)
   t55 = (v8247 - v7540)
   t56 = (v8289 + v8281)
   t57 = (v8401 - v7540)
   t58 = (v8451 + v8443)
   t59 = (v7540 + v3278)
   t60 = (v8509 + v8501)
   t61 = (v8555 - v8553)
   t62 = (v8595 * v8557)
   t63 = (v8586 - v8553)
   t64 = (v8601 - v8597)
   t65 = (v8557 - v8597)
   t66 = (v8553 + v8597)
   t67 = (v8794 - v8787)
   t68 = (v8804 + v8796)
   t69 = (v8806 * v8593)
   t70 = zext<?>(v8833)
   t71 = zext<?>(v8836)
   t72 = zext<?>(v8853)
   t73 = zext<?>(v8856)
   t74 = zext<?>(v8864)
   t75 = zext<?>(v8873)
   t76 = zext<?>(v8876)
   t77 = zext<?>(v8884)
   t78 = zext<?>(v8893)
   t79 = zext<?>(v8896)
   t80 = zext<?>(v8905)
   t81 = (v8913 >> 0x1a)
   t82 = zext<?>(v8922)
   t83 = zext<?>(v8938)
   t84 = (v8953 >> 0x19)
   t85 = zext<?>(v8973)
   t86 = zext<?>(v8976)
   t87 = concat(0x0, ((v8993 == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (((~(v9010) & ~(v9014)) == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v9018)
   t90 = zext<?>(v9023)
   t91 = zext<?>(v9028)
   t92 = zext<?>(v9037)
   t93 = (v9038 << 0x1a)
   t94 = (v8906 | v9048)
   t95 = zext<?>(v9062)
   t96 = zext<?>(v9070)
   t97 = (v9078 >> 0x34)
   t98 = (v8831 >> 0x33)
   t99 = zext<?>(v9118)
  t100 = zext<?>(v9121)
  t101 = concat(0x0, ((v9141 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v9145)
  t103 = concat(0x0, ((v9162 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v9170)
  t105 = zext<?>(v9185)
  t106 = concat(0x0, ((v9191 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v9195)
  t108 = concat(0x0, (((~(v9212) & ~(v9216)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v9220)
  t110 = zext<?>(v9228)
  t111 = zext<?>(v9237)
  t112 = zext<?>(v9246)
  t113 = zext<?>(v9255)
  t114 = (v9256 << 0x34)
  t115 = (v9055 & v9271)
  t116 = (v9273 | v9264)
  t117 = (v8787 + v9287)
  t118 = (v8796 - v9287)
  t119 = (v9305 * v9280)
  t120 = (v9280 - v9289)
  t121 = (v9311 + v9319)
  t122 = (v9335 + v9319)
  t123 = (v9379 - v9289)
  t124 = (v9435 + v9319)
  t125 = (v9505 + v9497)
  t126 = concat(extract<63:8>(v9229), 0x1)
  t127 = (v9591 - v9593)
  t128 = (v9595 - v9584)
  t129 = (v9603 + v9611)
  t130 = (v9634 * v9593)
  t131 = (v9636 - v9584)
  t132 = (v9640 - v9630)
  t133 = (v9656 + v9648)
  t134 = (v9613 - v9630)
  t135 = (v9695 + v9676)
  t136 = (v9697 + v9630)
  t137 = (v10025 - v10018)
  t138 = (v10018 + v10037)
  t139 = (v10043 - v10037)
  t140 = (v10027 - v10037)
  t141 = (v10126 * v7442)
  t142 = (v10116 + v10128)
  t143 = (v10143 - v10128)
  t144 = (v10118 - v10128)
  t145 = (v10159 + v10175)
  t146 = (v10217 + v10175)
  t147 = (v10364 - v10362)
  t148 = (v10366 - v9584)
  t149 = (v10374 + v10382)
  t150 = (v10392 * v10362)
  t151 = (v10394 - v9584)
  t152 = (v10398 - v10406)
  t153 = (v10418 + v10410)
  t154 = (v10384 - v10406)
  t155 = (v10454 + v10362)
  t156 = (v10456 + v10406)
  t157 = zext<?>(v10518)
  t158 = concat(extract<63:8>(v10519), 0x0)
  t159 = (v10530 & v10528)
  t160 = (v10550 * v10543)
  t161 = (v10556 * v10543)
  t162 = (v10543 - v10532)
  t163 = (v10552 - v10576)
  t164 = -(v10532)
  t165 = (v10638 + v10558)
  t166 = (v10804 * v10362)
  t167 = (v10885 * v10879)
  t168 = (v10887 + v10806)
  t169 = (v10883 * v10362)
  t170 = (v10966 & v10528)
  t171 = (v10993 | v10972)
  t172 = (v11002 * v10995)
  t173 = (v11004 + v10968)
  t174 = (v10879 * v10802)
  t175 = (v11016 + v11008)
  t176 = (v11053 - v11060)
  t177 = (v11070 + v11062)
  t178 = (v11208 - v11204)
  t179 = (v11191 - v11222)
  t180 = (v11255 + v11236)
  t181 = -(v11222)
  t182 = (v11267 + v11311)
  t183 = (v11373 + v11206)
  t184 = zext<?>(v11389)
  t185 = zext<?>(v11394)
  t186 = zext<?>(v11402)
  t187 = zext<?>(v11405)
  t188 = zext<?>(v11416)
  t189 = (v11425 >> 0x19)
  t190 = zext<?>(v11434)
  t191 = zext<?>(v11448)
  t192 = zext<?>(v11456)
  t193 = (v11466 >> 0x1a)
  t194 = zext<?>(v11477)
  t195 = concat(0x0, (((~(v11495) & ~(v11499)) == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, (((~(v11512) & ~(v11516)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v11520)
  t198 = zext<?>(v11531)
  t199 = zext<?>(v11539)
  t200 = zext<?>(v11548)
  t201 = zext<?>(v11557)
  t202 = (v11549 << 0x1a)
  t203 = (v11457 | v11565)
  t204 = (v11060 >> 0x33)
  t205 = zext<?>(v11588)
  t206 = (v11579 >> 0x34)
  t207 = concat(0x0, (((~(v11612) & ~(v11616)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v11620)
  t209 = concat(0x0, ((v11641 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v11645)
  t211 = zext<?>(v11653)
  t212 = concat(0x0, (((~(v11670) & ~(v11674)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v11799)
  t214 = zext<?>(v11808)
  t215 = concat(0x0, ((v11829 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v11833)
  t217 = zext<?>(v11841)
  t218 = zext<?>(v11849)
  t219 = zext<?>(v11858)
  t220 = zext<?>(v11867)
  t221 = zext<?>(v11876)
  t222 = (v11572 & v11885)
  t223 = (v11877 << 0x34)
  t224 = (v11887 | v11894)
  t225 = (v11908 * v11901)
  t226 = (v11910 + v11311)
  t227 = (v12005 - v12007)
  t228 = (v12017 * v12019)
  t229 = (v12025 * v12019)
  t230 = (v12019 * v12009)
  t231 = (v12031 + v12007)
  t232 = (v12037 - v12031)
  t233 = (v12009 - v12031)
  t234 = (v12027 + v12095)
  t235 = (v12114 + v12122)
  t236 = (v12095 + v12364)
  t237 = (v12384 + v12122)
  t238 = (v12406 + v12398)
  t239 = (v12122 + v12420)
  t240 = (v12448 + v12440)
  t241 = (v12021 + v3356)
  t242 = (v12518 + v8534)
  t243 = (v12534 + v12526)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v3291)
  t329 = extract<55:48>(v3291)
  t330 = extract<47:40>(v3291)
  t331 = extract<39:32>(v3291)
  t332 = extract<31:24>(v3291)
  t333 = extract<23:16>(v3291)
  t334 = extract<15:8>(v3291)
  t335 = extract<63:56>(v3304)
  t336 = extract<55:48>(v3304)
  t337 = extract<47:40>(v3304)
  t338 = extract<39:32>(v3304)
  t339 = extract<31:24>(v3304)
  t340 = extract<23:16>(v3304)
  t341 = extract<15:8>(v3304)
  t342 = extract<63:56>(v3330)
  t343 = extract<55:48>(v3330)
  t344 = extract<47:40>(v3330)
  t345 = extract<39:32>(v3330)
  t346 = extract<31:24>(v3330)
  t347 = extract<23:16>(v3330)
  t348 = extract<15:8>(v3330)
  t349 = extract<63:56>(v3343)
  t350 = extract<55:48>(v3343)
  t351 = extract<47:40>(v3343)
  t352 = extract<39:32>(v3343)
  t353 = extract<31:24>(v3343)
  t354 = extract<23:16>(v3343)
  t355 = extract<15:8>(v3343)
  t356 = extract<63:56>(v3369)
  t357 = extract<55:48>(v3369)
  t358 = extract<47:40>(v3369)
  t359 = extract<39:32>(v3369)
  t360 = extract<31:24>(v3369)
  t361 = extract<23:16>(v3369)
  t362 = extract<15:8>(v3369)
  t363 = extract<63:56>(v3382)
  t364 = extract<55:48>(v3382)
  t365 = extract<47:40>(v3382)
  t366 = extract<39:32>(v3382)
  t367 = extract<31:24>(v3382)
  t368 = extract<23:16>(v3382)
  t369 = extract<15:8>(v3382)
  t370 = extract<63:56>(v3395)
  t371 = extract<55:48>(v3395)
  t372 = extract<47:40>(v3395)
  t373 = extract<39:32>(v3395)
  t374 = extract<31:24>(v3395)
  t375 = extract<23:16>(v3395)
  t376 = extract<15:8>(v3395)
  t377 = extract<63:56>(v3408)
  t378 = extract<55:48>(v3408)
  t379 = extract<47:40>(v3408)
  t380 = extract<39:32>(v3408)
  t381 = extract<31:24>(v3408)
  t382 = extract<23:16>(v3408)
  t383 = extract<15:8>(v3408)
  t384 = extract<63:56>(v3421)
  t385 = extract<55:48>(v3421)
  t386 = extract<47:40>(v3421)
  t387 = extract<39:32>(v3421)
  t388 = extract<31:24>(v3421)
  t389 = extract<23:16>(v3421)
  t390 = extract<15:8>(v3421)
  t391 = extract<63:56>(v3434)
  t392 = extract<55:48>(v3434)
  t393 = extract<47:40>(v3434)
  t394 = extract<39:32>(v3434)
  t395 = extract<31:24>(v3434)
  t396 = extract<23:16>(v3434)
  t397 = extract<15:8>(v3434)
  t398 = extract<63:56>(v3447)
  t399 = extract<55:48>(v3447)
  t400 = extract<47:40>(v3447)
  t401 = extract<39:32>(v3447)
  t402 = extract<31:24>(v3447)
  t403 = extract<23:16>(v3447)
  t404 = extract<15:8>(v3447)
  t405 = (v7420 - v7427)
  t406 = (extract<31:0>(v7439) & extract<31:0>(v7367))
  t407 = extract<63:56>(v7442)
  t408 = extract<55:48>(v7442)
  t409 = extract<47:40>(v7442)
  t410 = extract<39:32>(v7442)
  t411 = extract<31:24>(v7441)
  t412 = extract<23:16>(v7441)
  t413 = extract<15:8>(v7441)
  t414 = extract<63:56>(v8534)
  t415 = extract<55:48>(v8534)
  t416 = extract<47:40>(v8534)
  t417 = extract<39:32>(v8534)
  t418 = extract<31:24>(v8534)
  t419 = extract<23:16>(v8534)
  t420 = extract<15:8>(v8534)
  t421 = extract<63:56>(v8766)
  t422 = extract<55:48>(v8766)
  t423 = extract<47:40>(v8766)
  t424 = extract<39:32>(v8766)
  t425 = extract<31:24>(v8766)
  t426 = extract<23:16>(v8766)
  t427 = extract<15:8>(v8766)
  t428 = extract<63:56>(v8814)
  t429 = extract<55:48>(v8814)
  t430 = extract<47:40>(v8814)
  t431 = extract<39:32>(v8814)
  t432 = extract<31:24>(v8814)
  t433 = extract<23:16>(v8814)
  t434 = extract<15:8>(v8814)
  t435 = extract<31:0>(v8831)
  t436 = (v8833 & 0x3ffffff)
  t437 = extract<31:24>(v8836)
  t438 = extract<23:16>(v8836)
  t439 = extract<15:8>(v8836)
  t440 = extract<7:0>(v8836)
  t441 = (v8853 & 0xcebcaf)
  t442 = (v8856 + v8856)
  t443 = extract<31:0>((v8851 + v8831))
  t444 = (v8873 & 0x3ffffff)
  t445 = -(v8864)
  t446 = extract<31:0>((v8885 + v8831))
  t447 = (v8893 + 0xcebcaf)
  t448 = (v8896 & 0x3ffffff)
  t449 = extract<31:0>(v8915)
  t450 = extract<63:56>(v8915)
  t451 = extract<55:48>(v8915)
  t452 = extract<47:40>(v8915)
  t453 = extract<39:32>(v8915)
  t454 = extract<31:24>(v8915)
  t455 = extract<23:16>(v8915)
  t456 = extract<15:8>(v8915)
  t457 = (v8922 & 0x3ffffff)
  t458 = extract<31:24>(v8938)
  t459 = extract<23:16>(v8938)
  t460 = extract<15:8>(v8938)
  t461 = extract<63:56>(v8955)
  t462 = extract<55:48>(v8955)
  t463 = extract<47:40>(v8955)
  t464 = extract<39:32>(v8955)
  t465 = extract<31:24>(v8955)
  t466 = extract<23:16>(v8955)
  t467 = extract<15:8>(v8955)
  t468 = extract<31:0>(v8955)
  t469 = (v8973 & 0xe8eac8)
  t470 = (v8876 - 0xcebcaf)
  t471 = (v8905 - v8876)
  t472 = extract<31:0>((v8999 + v8925))
  t473 = extract<31:0>((v9019 + v9021))
  t474 = (v9023 - v8976)
  t475 = (v9028 - extract<31:0>(v9016))
  t476 = (v9023 & 0x3ffffff)
  t477 = (v9037 & 0x3ffffff)
  t478 = extract<63:56>(v9080)
  t479 = extract<55:48>(v9080)
  t480 = extract<47:40>(v9080)
  t481 = extract<39:32>(v9080)
  t482 = extract<31:24>(v9080)
  t483 = extract<23:16>(v9080)
  t484 = extract<15:8>(v9080)
  t485 = extract<63:56>(v9100)
  t486 = extract<55:48>(v9100)
  t487 = extract<47:40>(v9100)
  t488 = extract<39:32>(v9100)
  t489 = extract<31:24>(v9100)
  t490 = extract<23:16>(v9100)
  t491 = extract<15:8>(v9100)
  t492 = extract<31:0>(v9100)
  t493 = (v9118 & 0x335)
  t494 = (v9018 & 0x3ffffff)
  t495 = (extract<31:0>(v9143) & extract<31:0>(v8999))
  t496 = (v9062 - 0x2747564)
  t497 = (extract<31:0>(v9168) | v9145)
  t498 = (v8976 | extract<31:0>(v9016))
  t499 = (extract<31:0>(v9193) & extract<31:0>(v9016))
  t500 = (v9070 - v9062)
  t501 = (extract<31:0>(v9218) | v9195)
  t502 = (v9220 + v9121)
  t503 = (v9170 + extract<31:0>(v9087))
  t504 = (v9237 - v9228)
  t505 = (v9246 + 0x99a)
  t506 = extract<63:56>(v9521)
  t507 = extract<55:48>(v9521)
  t508 = extract<47:40>(v9521)
  t509 = extract<39:32>(v9521)
  t510 = extract<31:24>(v9521)
  t511 = extract<23:16>(v9521)
  t512 = extract<15:8>(v9521)
  t513 = extract<63:56>(v9737)
  t514 = extract<55:48>(v9737)
  t515 = extract<47:40>(v9737)
  t516 = extract<39:32>(v9737)
  t517 = extract<31:24>(v9737)
  t518 = extract<23:16>(v9737)
  t519 = extract<15:8>(v9737)
  t520 = extract<63:56>(v10095)
  t521 = extract<55:48>(v10095)
  t522 = extract<47:40>(v10095)
  t523 = extract<39:32>(v10095)
  t524 = extract<31:24>(v10095)
  t525 = extract<23:16>(v10095)
  t526 = extract<15:8>(v10095)
  t527 = extract<63:56>(v10343)
  t528 = extract<55:48>(v10343)
  t529 = extract<47:40>(v10343)
  t530 = extract<39:32>(v10343)
  t531 = extract<31:24>(v10343)
  t532 = extract<23:16>(v10343)
  t533 = extract<15:8>(v10343)
  t534 = extract<63:56>(v10480)
  t535 = extract<55:48>(v10480)
  t536 = extract<47:40>(v10480)
  t537 = extract<39:32>(v10480)
  t538 = extract<31:24>(v10480)
  t539 = extract<23:16>(v10480)
  t540 = extract<15:8>(v10480)
  t541 = extract<31:0>(v10516)
  t542 = extract<63:56>(v10774)
  t543 = extract<55:48>(v10774)
  t544 = extract<47:40>(v10774)
  t545 = extract<39:32>(v10774)
  t546 = extract<31:24>(v10774)
  t547 = extract<23:16>(v10774)
  t548 = extract<15:8>(v10774)
  t549 = extract<63:56>(v11032)
  t550 = extract<55:48>(v11032)
  t551 = extract<47:40>(v11032)
  t552 = extract<39:32>(v11032)
  t553 = extract<31:24>(v11032)
  t554 = extract<23:16>(v11032)
  t555 = extract<15:8>(v11032)
  t556 = extract<63:56>(v11222)
  t557 = extract<55:48>(v11222)
  t558 = extract<47:40>(v11222)
  t559 = extract<39:32>(v11222)
  t560 = extract<31:24>(v11222)
  t561 = extract<23:16>(v11222)
  t562 = extract<15:8>(v11222)
  t563 = extract<63:56>(v11311)
  t564 = extract<55:48>(v11311)
  t565 = extract<47:40>(v11311)
  t566 = extract<39:32>(v11311)
  t567 = extract<31:24>(v11311)
  t568 = extract<23:16>(v11311)
  t569 = extract<15:8>(v11311)
  t570 = extract<31:0>(v11060)
  t571 = (v11389 & extract<31:0>(v11392))
  t572 = extract<31:0>((v11060 + v11392))
  t573 = (v11394 + v11394)
  t574 = (v11402 - v11405)
  t575 = (extract<31:0>(v11427) & extract<31:0>(v8955))
  t576 = (v11402 & 0x3ffffff)
  t577 = (v11416 & 0x3ffffff)
  t578 = (extract<31:0>(v11475) + extract<31:0>(v11468))
  t579 = (v8836 - v11448)
  t580 = (v11456 - v11448)
  t581 = (v11477 + extract<31:0>(v11501))
  t582 = (v11520 & 0x3ffffff)
  t583 = (v11520 - v11434)
  t584 = (v11539 - extract<31:0>(v11518))
  t585 = (0x3ffffff & v11548)
  t586 = (extract<31:0>(v11581) & extract<31:0>(v9100))
  t587 = (v8938 - v11531)
  t588 = (extract<31:0>(v11468) + extract<31:0>(v11501))
  t589 = (v11620 & 0x3ffffff)
  t590 = (extract<31:0>(v11643) & extract<31:0>(v11501))
  t591 = (v11645 | extract<31:0>(v11618))
  t592 = (v11557 - v11531)
  t593 = extract<63:56>(v11678)
  t594 = extract<55:48>(v11678)
  t595 = extract<47:40>(v11678)
  t596 = extract<39:32>(v11678)
  t597 = extract<31:24>(v11678)
  t598 = extract<23:16>(v11678)
  t599 = extract<15:8>(v11678)
  t600 = extract<63:56>(v11691)
  t601 = extract<55:48>(v11691)
  t602 = extract<47:40>(v11691)
  t603 = extract<39:32>(v11691)
  t604 = extract<31:24>(v11691)
  t605 = extract<23:16>(v11691)
  t606 = extract<15:8>(v11691)
  t607 = extract<63:56>(v11704)
  t608 = extract<55:48>(v11704)
  t609 = extract<47:40>(v11704)
  t610 = extract<39:32>(v11704)
  t611 = extract<31:24>(v11704)
  t612 = extract<23:16>(v11704)
  t613 = extract<15:8>(v11704)
  t614 = extract<63:56>(v11717)
  t615 = extract<55:48>(v11717)
  t616 = extract<47:40>(v11717)
  t617 = extract<39:32>(v11717)
  t618 = extract<31:24>(v11717)
  t619 = extract<23:16>(v11717)
  t620 = extract<15:8>(v11717)
  t621 = extract<63:56>(v11730)
  t622 = extract<55:48>(v11730)
  t623 = extract<47:40>(v11730)
  t624 = extract<39:32>(v11730)
  t625 = extract<31:24>(v11730)
  t626 = extract<23:16>(v11730)
  t627 = extract<15:8>(v11730)
  t628 = extract<63:56>(v11743)
  t629 = extract<55:48>(v11743)
  t630 = extract<47:40>(v11743)
  t631 = extract<39:32>(v11743)
  t632 = extract<31:24>(v11743)
  t633 = extract<23:16>(v11743)
  t634 = extract<15:8>(v11743)
  t635 = extract<63:56>(v11756)
  t636 = extract<55:48>(v11756)
  t637 = extract<47:40>(v11756)
  t638 = extract<39:32>(v11756)
  t639 = extract<31:24>(v11756)
  t640 = extract<23:16>(v11756)
  t641 = extract<15:8>(v11756)
  t642 = extract<63:56>(v11769)
  t643 = extract<55:48>(v11769)
  t644 = extract<47:40>(v11769)
  t645 = extract<39:32>(v11769)
  t646 = extract<31:24>(v11769)
  t647 = extract<23:16>(v11769)
  t648 = extract<15:8>(v11769)
  t649 = extract<63:56>(v11782)
  t650 = extract<55:48>(v11782)
  t651 = extract<47:40>(v11782)
  t652 = extract<39:32>(v11782)
  t653 = extract<31:24>(v11782)
  t654 = extract<23:16>(v11782)
  t655 = extract<15:8>(v11782)
  t656 = (v11434 + extract<31:0>(v11518))
  t657 = -(v11799)
  t658 = (v11808 & 0x3ffffff)
  t659 = (extract<31:0>(v11831) & extract<31:0>(v11518))
  t660 = (v11833 | extract<31:0>(v11797))
  t661 = (v11841 + v11588)
  t662 = (extract<31:0>(v11596) + extract<31:0>(v9080))
  t663 = (v11858 + v11653)
  t664 = (v11867 - v11849)
  t665 = extract<63:56>(v11984)
  t666 = extract<55:48>(v11984)
  t667 = extract<47:40>(v11984)
  t668 = extract<39:32>(v11984)
  t669 = extract<31:24>(v11984)
  t670 = extract<23:16>(v11984)
  t671 = extract<15:8>(v11984)
  t672 = extract<63:56>(v12188)
  t673 = extract<55:48>(v12188)
  t674 = extract<47:40>(v12188)
  t675 = extract<39:32>(v12188)
  t676 = extract<31:24>(v12188)
  t677 = extract<23:16>(v12188)
  t678 = extract<15:8>(v12188)
  t679 = extract<7:0>(v12604)
  t680 = (0x2 * extract<7:0>(v12604))
  t681 = (0x3 * extract<7:0>(v12604))
  t682 = (0x4 * extract<7:0>(v12604))
  t683 = (0x5 * extract<7:0>(v12604))
  t684 = (0x6 * extract<7:0>(v12604))
  t685 = (0x7 * extract<7:0>(v12604))
  t686 = (0x8 * extract<7:0>(v12604))
  t687 = (0x9 * extract<7:0>(v12604))
  t688 = (0xa * extract<7:0>(v12604))
  t689 = (0xb * extract<7:0>(v12604))
  t690 = (0xc * extract<7:0>(v12604))
  t691 = (0xd * extract<7:0>(v12604))
  t692 = (0xe * extract<7:0>(v12604))
  t693 = (0xf * extract<7:0>(v12604))
  t694 = (0x10 * extract<7:0>(v12604))
  t695 = (0x11 * extract<7:0>(v12604))
  t696 = (0x12 * extract<7:0>(v12604))
  t697 = (0x13 * extract<7:0>(v12604))
  t698 = (0x14 * extract<7:0>(v12604))
  t699 = (0x15 * extract<7:0>(v12604))
  t700 = (0x16 * extract<7:0>(v12604))
  t701 = (0x17 * extract<7:0>(v12604))
  t702 = (0x18 * extract<7:0>(v12604))
  t703 = (0x19 * extract<7:0>(v12604))
  t704 = (0x1a * extract<7:0>(v12604))
  t705 = (0x1b * extract<7:0>(v12604))
  t706 = (0x1c * extract<7:0>(v12604))
  t707 = (0x1d * extract<7:0>(v12604))
  t708 = (0x1e * extract<7:0>(v12604))
  t709 = (0x1f * extract<7:0>(v12604))
  t710 = (0x20 * extract<7:0>(v12604))
  t711 = (0x21 * extract<7:0>(v12604))
  t712 = (0x22 * extract<7:0>(v12604))
  t713 = (0x23 * extract<7:0>(v12604))
  t714 = (0x24 * extract<7:0>(v12604))
  t715 = (0x25 * extract<7:0>(v12604))
  t716 = (0x26 * extract<7:0>(v12604))
  t717 = (0x27 * extract<7:0>(v12604))
  t718 = (0x28 * extract<7:0>(v12604))
  t719 = (0x29 * extract<7:0>(v12604))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414709cf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14249ebd6: mov rbp, rsp
    rbp = v2770;

    // 0x14249ebe0: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14249ebe8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14249ebf7: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14249ec40: mov rdi, rcx
    rdi = v2853;

    // 0x14249ec43: mov r14, rcx
    r14 = v2853;

    // 0x14249ec56: mov r9, rcx
    r9 = v2884;

    // 0x14249ec59: mov r10, rcx
    r10 = v2884;

    // 0x14249ec5c: xor r9, r8
    r9 = v2886;

    // 0x14249ec63: mov rcx, r9
    rcx = v2899;

    // 0x14249ec6a: mov rsi, r9
    rsi = v2899;

    // 0x14249ec92: mov r8, r10
    r8 = v2890;

    // 0x14249ec95: xor r8, rdi
    r8 = v2949;

    // 0x14249ec9c: mov rcx, r8
    rcx = v2960;

    // 0x14249eca3: mov r9, r8
    r9 = v2960;

    // 0x14249ecb7: mov r11, r9
    r11 = v2996;

    // 0x14249ecd1: mov r8, r10
    r8 = v2890;

    // 0x14249ecd8: xor r8, rsi
    r8 = v3018;

    // 0x14249ecdf: mov rcx, r8
    rcx = v3040;

    // 0x14249ece6: mov r9, r8
    r9 = v3040;

    // 0x14249eced: shr r9, cl
    r9 = v3055;

    // 0x14249ed0d: or rcx, rdi
    rcx = v3011;

    // 0x14249ed1e: mov r8, r10
    r8 = v2890;

    // 0x14249ed21: xor r8, rdi
    r8 = v3123;

    // 0x14249ed28: mov rcx, r8
    rcx = v3134;

    // 0x14249ed2f: mov r9, r8
    r9 = v3134;

    // 0x14249ed5a: mov rsi, rcx
    rsi = v3195;

    // 0x14249ed74: imul rdx, rsi
    rdx = v2930;

    // 0x14249eda0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14249edab: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14249edb7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14249edcf: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14249eddb: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14249edea: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14249edf9: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14249ee08: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14249ee14: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14249ee23: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14249ee32: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14249ee41: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14249ee4d: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14249ee6d: mov rax, r14
    rax = v2874;

    // 0x14249ee90: mov rdi, rsi
    rdi = v3202;

    // 0x14249ee93: imul rdx, rsi
    rdx = v3492;

    // 0x14249eea7: mov rdx, r14
    rdx = v2874;

    // 0x14249eece: imul rsi, rdi
    rsi = v3553;

    // 0x14249eed2: mov r10, rdi
    r10 = v3518;

    // 0x14249eee9: mov r12, rbx
    r12 = v2840;

    // 0x14249ef0b: mov rdi, r14
    rdi = v2874;

    // 0x14249ef1b: mov r9, rcx
    r9 = v3638;

    // 0x14249ef1e: mov r11, rcx
    r11 = v3638;

    // 0x14249ef28: mov rcx, r9
    rcx = v3688;

    // 0x14249ef2f: mov rsi, r9
    rsi = v3688;

    // 0x14249ef57: mov r8, r11
    r8 = v3679;

    // 0x14249ef61: mov rcx, r8
    rcx = v3749;

    // 0x14249ef68: mov r9, r8
    r9 = v3749;

    // 0x14249ef6f: shr r9, cl
    r9 = v3764;

    // 0x14249ef7c: mov rbx, r9
    rbx = v3785;

    // 0x14249ef96: mov r8, r11
    r8 = v3679;

    // 0x14249efa7: mov rcx, r8
    rcx = v3829;

    // 0x14249efae: mov r9, r8
    r9 = v3829;

    // 0x14249efe9: mov r8, r11
    r8 = v3679;

    // 0x14249eff3: mov rcx, r8
    rcx = v3923;

    // 0x14249effa: mov r9, r8
    r9 = v3923;

    // 0x14249f025: mov rsi, rcx
    rsi = v3984;

    // 0x14249f046: imul rdx, rsi
    rdx = v3719;

    // 0x14249f05a: mov rsi, r14
    rsi = v2874;

    // 0x14249f075: mov r15, r12
    r15 = v3625;

    // 0x14249f07c: mov rcx, qword ptr [rcx + rsi]
    rcx = v3255;

    // 0x14249f08a: mov r8, rcx
    r8 = v4100;

    // 0x14249f08d: mov r10, rcx
    r10 = v4100;

    // 0x14249f097: mov rcx, r8
    rcx = v4115;

    // 0x14249f09e: mov rsi, r8
    rsi = v4115;

    // 0x14249f0b5: mov r9, r10
    r9 = v4106;

    // 0x14249f0bf: mov rcx, r9
    rcx = v4162;

    // 0x14249f0c6: mov r11, r9
    r11 = v4162;

    // 0x14249f0cd: shr r11, cl
    r11 = v4177;

    // 0x14249f0e8: mov r9, r10
    r9 = v4106;

    // 0x14249f0ef: mov r8, r10
    r8 = v4106;

    // 0x14249f0f9: mov rcx, r8
    rcx = v4237;

    // 0x14249f100: mov rbx, r8
    rbx = v4237;

    // 0x14249f117: mov r10, rcx
    r10 = v4268;

    // 0x14249f13e: mov rcx, r13
    rcx = v4319;

    // 0x14249f152: mov r8, r9
    r8 = v4215;

    // 0x14249f15c: mov rcx, r8
    rcx = v4355;

    // 0x14249f163: mov rbx, r8
    rbx = v4355;

    // 0x14249f18e: mov rsi, rcx
    rsi = v4415;

    // 0x14249f195: mov r10, qword ptr [rbp - 0x38]
    r10 = v3206;

    // 0x14249f1a9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4022;

    // 0x14249f1ad: or rbx, rsi
    rbx = v4455;

    // 0x14249f1b0: imul rdx, rbx
    rdx = v4084;

    // 0x14249f1d5: mov r11, r14
    r11 = v2874;

    // 0x14249f1e5: mov rax, rsi
    rax = v4493;

    // 0x14249f1ef: mov rcx, rax
    rcx = v4525;

    // 0x14249f1f6: mov rdx, rax
    rdx = v4525;

    // 0x14249f21e: mov r11, rsi
    r11 = v4493;

    // 0x14249f228: mov rcx, r11
    rcx = v4586;

    // 0x14249f22f: mov r14, r11
    r14 = v4586;

    // 0x14249f24d: mov r8, rsi
    r8 = v4493;

    // 0x14249f257: mov rcx, r8
    rcx = v4644;

    // 0x14249f25e: mov r11, r8
    r11 = v4644;

    // 0x14249f2a5: mov rcx, rsi
    rcx = v4734;

    // 0x14249f2ac: mov r11, rsi
    r11 = v4734;

    // 0x14249f2df: mov rax, rsi
    rax = v4794;

    // 0x14249f2e2: or rax, rbx
    rax = v4457;

    // 0x14249f2e5: imul rax, r9
    rax = v4556;

    // 0x14249f306: mov r14, qword ptr [rbp - 8]
    r14 = v2807;

    // 0x14249f30d: mov rax, qword ptr [rbp - 0x28]
    rax = v2874;

    // 0x14249f353: mov rax, rsi
    rax = v4932;

    // 0x14249f35d: mov rcx, rax
    rcx = v4947;

    // 0x14249f364: mov r8, rax
    r8 = v4947;

    // 0x14249f37b: mov r11, rsi
    r11 = v4932;

    // 0x14249f385: mov rcx, r11
    rcx = v4994;

    // 0x14249f38c: mov rax, r11
    rax = v4994;

    // 0x14249f3ae: mov r11, rsi
    r11 = v4932;

    // 0x14249f3b8: mov rcx, r11
    rcx = v5056;

    // 0x14249f3bf: mov r15, r11
    r15 = v5056;

    // 0x14249f407: mov rcx, rsi
    rcx = v5150;

    // 0x14249f40e: mov r11, rsi
    r11 = v5150;

    // 0x14249f44a: mov r12, qword ptr [rbp - 0x18]
    r12 = v4022;

    // 0x14249f451: imul rax, rbx
    rax = v4874;

    // 0x14249f455: mov r10, qword ptr [rbp - 0x38]
    r10 = v3206;

    // 0x14249f46c: mov r8, qword ptr [rbp - 0x20]
    r8 = v4096;

    // 0x14249f478: mov rsi, qword ptr [rcx + rax]
    rsi = v3255;

    // 0x14249f489: mov r14, qword ptr [rbp - 0x28]
    r14 = v2874;

    // 0x14249f48d: mov rdi, r14
    rdi = v5316;

    // 0x14249f49d: mov r11, rsi
    r11 = v5305;

    // 0x14249f4a7: mov rcx, r11
    rcx = v5339;

    // 0x14249f4ae: mov rbx, r11
    rbx = v5339;

    // 0x14249f4d6: mov r11, rsi
    r11 = v5305;

    // 0x14249f4e0: mov rcx, r11
    rcx = v5400;

    // 0x14249f4e7: mov r9, r11
    r9 = v5400;

    // 0x14249f4ee: shr r9, cl
    r9 = v5415;

    // 0x14249f505: mov r11, rsi
    r11 = v5305;

    // 0x14249f50f: mov rcx, r11
    rcx = v5458;

    // 0x14249f516: mov r15, r11
    r15 = v5458;

    // 0x14249f55e: mov rcx, rsi
    rcx = v5548;

    // 0x14249f565: mov rbx, rsi
    rbx = v5548;

    // 0x14249f58e: mov rcx, r13
    rcx = v5240;

    // 0x14249f591: or rcx, rsi
    rcx = v5621;

    // 0x14249f594: imul rcx, rdx
    rcx = v5370;

    // 0x14249f598: mov rdi, rsi
    rdi = v5614;

    // 0x14249f5ab: mov r10, qword ptr [rbp - 0x40]
    r10 = v4415;

    // 0x14249f5b3: sub rdx, rdi
    rdx = v5648;

    // 0x14249f5b6: add rax, rdi
    rax = v5664;

    // 0x14249f5ca: add rcx, rdx
    rcx = v5696;

    // 0x14249f5e4: mov r8, qword ptr [rbp - 8]
    r8 = v2807;

    // 0x14249f5f8: mov rbx, r12
    rbx = v5722;

    // 0x14249f602: mov rcx, rbx
    rcx = v5754;

    // 0x14249f609: mov r9, rbx
    r9 = v5754;

    // 0x14249f631: mov rbx, r12
    rbx = v5722;

    // 0x14249f63b: mov rcx, rbx
    rcx = v5815;

    // 0x14249f642: mov rdi, rbx
    rdi = v5815;

    // 0x14249f660: mov rbx, r12
    rbx = v5722;

    // 0x14249f66a: mov rcx, rbx
    rcx = v5873;

    // 0x14249f671: mov r15, rbx
    r15 = v5873;

    // 0x14249f6b9: mov rcx, r12
    rcx = v5963;

    // 0x14249f6c0: mov rbx, r12
    rbx = v5963;

    // 0x14249f6c7: shr rbx, cl
    rbx = v5978;

    // 0x14249f6ee: mov rcx, r12
    rcx = v6036;

    // 0x14249f6f1: or rcx, r13
    rcx = v5240;

    // 0x14249f6f8: imul rcx, rax
    rcx = v5785;

    // 0x14249f6fc: mov rsi, r12
    rsi = v6036;

    // 0x14249f710: mov r13, r10
    r13 = v5672;

    // 0x14249f713: sub rax, rsi
    rax = v6078;

    // 0x14249f716: add rdx, rsi
    rdx = v6086;

    // 0x14249f72b: add rcx, rax
    rcx = v6118;

    // 0x14249f748: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3356;

    // 0x14249f759: mov rdi, r14
    rdi = v6159;

    // 0x14249f769: mov r11, rsi
    r11 = v6144;

    // 0x14249f773: mov rcx, r11
    rcx = v6188;

    // 0x14249f77a: mov r9, r11
    r9 = v6188;

    // 0x14249f7a2: mov r11, rsi
    r11 = v6144;

    // 0x14249f7ac: mov rcx, r11
    rcx = v6249;

    // 0x14249f7b3: mov rdi, r11
    rdi = v6249;

    // 0x14249f7d1: mov r11, rsi
    r11 = v6144;

    // 0x14249f7db: mov rcx, r11
    rcx = v6307;

    // 0x14249f7e2: mov rbx, r11
    rbx = v6307;

    // 0x14249f829: mov rcx, rsi
    rcx = v6397;

    // 0x14249f830: mov r10, rsi
    r10 = v6397;

    // 0x14249f86f: mov r8, qword ptr [rbp - 0x10]
    r8 = v5128;

    // 0x14249f88f: mov rsi, r15
    rsi = v6155;

    // 0x14249f8a9: imul rdx, rcx
    rdx = v6219;

    // 0x14249f8ba: mov r8, qword ptr [rbp - 8]
    r8 = v2807;

    // 0x14249f8e1: imul rdx, rcx
    rdx = v6623;

    // 0x14249f8e8: mov r10, rsi
    r10 = v6653;

    // 0x14249f8f5: mov rsi, r8
    rsi = v6604;

    // 0x14249f8fb: mov r8, qword ptr [rbp - 0x28]
    r8 = v2874;

    // 0x14249f90f: imul rdx, rcx
    rdx = v6686;

    // 0x14249f920: mov r11, rsi
    r11 = v6665;

    // 0x14249f93a: mov r13, qword ptr [rbp - 0x20]
    r13 = v4096;

    // 0x14249f942: add r8, rcx
    r8 = v6735;

    // 0x14249f94c: mov r8, qword ptr [rbp - 0x90]
    r8 = v2794;

    // 0x14249f953: mov rsi, r8
    rsi = v6768;

    // 0x14249f964: mov rax, rsi
    rax = v6772;

    // 0x14249f96a: mov rcx, rax
    rcx = v6783;

    // 0x14249f97c: mov rdx, r8
    rdx = v6768;

    // 0x14249f9a7: add rax, rcx
    rax = v6788;

    // 0x14249f9b9: add rsi, rsi
    rsi = v6882;

    // 0x14249f9c6: lea rcx, [rax + r8]
    rcx = v6897;

    // 0x14249f9ca: mov r10, rcx
    r10 = v6899;

    // 0x14249f9cd: sub rcx, rsi
    rcx = v6899;

    // 0x14249f9d6: mov rsi, rax
    rsi = v6864;

    // 0x14249fa1a: mov r12, r11
    r12 = v6707;

    // 0x14249fa26: mov rbx, rsi
    rbx = v7018;

    // 0x14249fa3a: mov r15, qword ptr [rbp - 0x48]
    r15 = v3434;

    // 0x14249fa3e: mov rsi, r15
    rsi = v7067;

    // 0x14249fa41: xor rsi, rdx
    rsi = t1;

    // 0x14249fa44: imul rsi, rdx
    rsi = t2;

    // 0x14249fa48: mov rcx, rsi
    rcx = v7078;

    // 0x14249fa4b: shr rcx, 0x3c
    rcx = t3;

    // 0x14249fa4f: mov r8, rsi
    r8 = v7078;

    // 0x14249fa52: shr r8, 0x20
    r8 = t4;

    // 0x14249fa56: shr r8, cl
    r8 = t5;

    // 0x14249fa66: xor r8, rsi
    r8 = t6;

    // 0x14249fa69: imul r8, rdx
    r8 = t7;

    // 0x14249fa77: mov rsi, r15
    rsi = v7067;

    // 0x14249fa7a: xor rsi, rdx
    rsi = t8;

    // 0x14249fa7d: imul rsi, rdx
    rsi = t9;

    // 0x14249fa81: mov rcx, rsi
    rcx = v7139;

    // 0x14249fa84: shr rcx, 0x3c
    rcx = t10;

    // 0x14249fa88: mov rax, rsi
    rax = v7139;

    // 0x14249fa8b: shr rax, 0x20
    rax = t11;

    // 0x14249fa8f: shr rax, cl
    rax = t12;

    // 0x14249fa92: xor rax, rsi
    rax = t13;

    // 0x14249fa95: imul rax, rdx
    rax = t14;

    // 0x14249fa99: xor r8, rax
    r8 = t15;

    // 0x14249faa6: mov r11, r15
    r11 = v7067;

    // 0x14249faa9: xor r11, rsi
    r11 = t16;

    // 0x14249faac: imul r11, rsi
    r11 = t17;

    // 0x14249fab0: mov rcx, r11
    rcx = v7197;

    // 0x14249fab3: shr rcx, 0x3c
    rcx = t18;

    // 0x14249fab7: mov r10, r11
    r10 = v7197;

    // 0x14249faba: shr r10, 0x20
    r10 = t19;

    // 0x14249fabe: shr r10, cl
    r10 = t20;

    // 0x14249facb: add rdx, r8
    rdx = t21;

    // 0x14249face: xor r10, r11
    r10 = t22;

    // 0x14249fad1: imul r10, rsi
    r10 = t23;

    // 0x14249fad5: xor r10, rax
    r10 = t24;

    // 0x14249fae2: mov r8, r15
    r8 = v7067;

    // 0x14249fae5: xor r8, rsi
    r8 = t25;

    // 0x14249fae8: imul r8, rsi
    r8 = t26;

    // 0x14249faec: mov rcx, r8
    rcx = v7265;

    // 0x14249faef: shr rcx, 0x3c
    rcx = t27;

    // 0x14249faf3: mov r11, r8
    r11 = v7265;

    // 0x14249faf6: shr r11, 0x20
    r11 = t28;

    // 0x14249fafa: shr r11, cl
    r11 = t29;

    // 0x14249fb07: xor rcx, r10
    rcx = t30;

    // 0x14249fb0a: xor r11, r8
    r11 = t31;

    // 0x14249fb0d: imul r11, rsi
    r11 = t32;

    // 0x14249fb11: xor r11, rax
    r11 = t33;

    // 0x14249fb1e: xor rsi, r11
    rsi = t34;

    // 0x14249fb25: add r14, rbx
    r14 = v7052;

    // 0x14249fb31: or rsi, rcx
    rsi = t35;

    // 0x14249fb34: sete bl
    rbx = t36;

    // 0x14249fb41: mov r10, r15
    r10 = v7067;

    // 0x14249fb44: xor r10, rsi
    r10 = t37;

    // 0x14249fb47: imul r10, rsi
    r10 = t38;

    // 0x14249fb4b: mov rcx, r10
    rcx = v7380;

    // 0x14249fb4e: shr rcx, 0x3c
    rcx = t39;

    // 0x14249fb52: mov r8, r10
    r8 = v7380;

    // 0x14249fb55: shr r8, 0x20
    r8 = t40;

    // 0x14249fb59: shr r8, cl
    r8 = t41;

    // 0x14249fb5c: xor r8, r10
    r8 = t42;

    // 0x14249fb5f: imul r8, rsi
    r8 = t43;

    // 0x14249fb63: xor r8, rax
    r8 = t44;

    // 0x14249fb78: sete al
    rax = t45;

    // 0x14249fb7b: and eax, ebx
    rax = t46;

    // 0x14249fb81: imul rdx, rax
    rdx = t47;

    // 0x14249fb8b: mov r11, rax
    r11 = v7466;

    // 0x14249fb9c: sub rax, rdx
    rax = t48;

    // 0x14249fba9: mov r8, qword ptr [rbp - 0x78]
    r8 = v4106;

    // 0x14249fbb4: mov rcx, r8
    rcx = v7507;

    // 0x14249fbbb: mov r10, r8
    r10 = v7507;

    // 0x14249fbc9: add rax, rdx
    rax = v7460;

    // 0x14249fbda: mov rsi, r10
    rsi = v7559;

    // 0x14249fbe4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4415;

    // 0x14249fbfd: mov rbx, qword ptr [r9 + rdx]
    rbx = v3255;

    // 0x14249fc01: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6526;

    // 0x14249fc16: sub r9, rax
    r9 = t49;

    // 0x14249fc1d: sub rsi, rax
    rsi = t50;

    // 0x14249fc20: sub rsi, r9
    rsi = v7657;

    // 0x14249fc2d: add rdi, rsi
    rdi = t51;

    // 0x14249fc34: sub rsi, rdi
    rsi = v7665;

    // 0x14249fc41: mov rdx, rbx
    rdx = v7621;

    // 0x14249fc44: mov r10, rbx
    r10 = v7621;

    // 0x14249fc4e: mov rcx, r10
    rcx = v7708;

    // 0x14249fc55: mov r11, r10
    r11 = v7708;

    // 0x14249fc69: add r15, rsi
    r15 = t52;

    // 0x14249fc73: mov rsi, rbx
    rsi = v7621;

    // 0x14249fc87: mov rcx, rsi
    rcx = v7769;

    // 0x14249fc8e: mov r10, rsi
    r10 = v7769;

    // 0x14249fcbf: mov rsi, rdx
    rsi = v7697;

    // 0x14249fcd3: mov rcx, rsi
    rcx = v7860;

    // 0x14249fcda: mov r10, rsi
    r10 = v7860;

    // 0x14249fd0c: mov rsi, rdx
    rsi = v7697;

    // 0x14249fd24: mov rcx, rsi
    rcx = v7965;

    // 0x14249fd2b: mov r14, rsi
    r14 = v7965;

    // 0x14249fd5e: mov r14, rcx
    r14 = v8036;

    // 0x14249fd72: mov rcx, rdx
    rcx = v8054;

    // 0x14249fd79: mov r10, rdx
    r10 = v8054;

    // 0x14249fd9b: mov r8, r10
    r8 = v8112;

    // 0x14249fd9e: sub r8, rax
    r8 = t53;

    // 0x14249fda1: sub r8, r9
    r8 = v8132;

    // 0x14249fda4: sub r8, rdi
    r8 = v8140;

    // 0x14249fda7: sub r8, r15
    r8 = v8148;

    // 0x14249fdb4: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3679;

    // 0x14249fdc2: mov rcx, r10
    rcx = v8175;

    // 0x14249fdc9: mov rbx, r10
    rbx = v8175;

    // 0x14249fddd: add r11, r8
    r11 = t54;

    // 0x14249fdf9: mov rcx, rbx
    rcx = v8225;

    // 0x14249fdfc: sub rcx, rax
    rcx = t55;

    // 0x14249fdff: sub rcx, r9
    rcx = v8249;

    // 0x14249fe02: sub rcx, rdi
    rcx = v8257;

    // 0x14249fe05: sub rcx, r15
    rcx = v8265;

    // 0x14249fe08: sub rcx, r11
    rcx = v8273;

    // 0x14249fe15: add rbx, rcx
    rbx = t56;

    // 0x14249fe18: mov r14, qword ptr [rbp - 0x98]
    r14 = v3984;

    // 0x14249fe22: mov r10, qword ptr [rbp - 0x50]
    r10 = v3518;

    // 0x14249fe33: mov r8, qword ptr [rbp - 0x80]
    r8 = v2890;

    // 0x14249fe37: xor r8, rsi
    r8 = v8317;

    // 0x14249fe3e: mov rcx, r8
    rcx = v8328;

    // 0x14249fe45: mov r12, r8
    r12 = v8328;

    // 0x14249fe6c: mov rcx, r12
    rcx = v8368;

    // 0x14249fe6f: sub rcx, rax
    rcx = t57;

    // 0x14249fe72: sub rcx, r9
    rcx = v8403;

    // 0x14249fe75: sub rcx, rdi
    rcx = v8411;

    // 0x14249fe78: sub rcx, r15
    rcx = v8419;

    // 0x14249fe7b: sub rcx, r11
    rcx = v8427;

    // 0x14249fe7e: sub rcx, rbx
    rcx = v8435;

    // 0x14249fe8b: add rsi, rcx
    rsi = t58;

    // 0x14249fe8e: add rax, qword ptr [rbp - 0x108]
    rax = t59;

    // 0x14249fe95: add rax, r9
    rax = v8461;

    // 0x14249fe98: add rax, rdi
    rax = v8469;

    // 0x14249fe9b: add rax, r15
    rax = v8477;

    // 0x14249fe9e: add rax, r11
    rax = v8485;

    // 0x14249fea1: add rax, rbx
    rax = v8493;

    // 0x14249feae: add rcx, rax
    rcx = t60;

    // 0x14249feb9: add rcx, rsi
    rcx = v8511;

    // 0x14249fec0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3382;

    // 0x14249fec4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3291;

    // 0x14249fecb: sub rdi, rdx
    rdi = t61;

    // 0x14249fece: mov r8, qword ptr [rbp - 8]
    r8 = v2807;

    // 0x14249fedb: mov rax, qword ptr [rbp - 0x58]
    rax = v7697;

    // 0x14249fee2: mov r15, qword ptr [rbp - 0x48]
    r15 = v7442;

    // 0x14249fee6: mov rcx, r15
    rcx = v8593;

    // 0x14249fee9: imul rcx, rdi
    rcx = t62;

    // 0x14249feed: sub rax, rdx
    rax = t63;

    // 0x14249fef0: sub rax, rcx
    rax = t64;

    // 0x14249fef3: sub rdi, rcx
    rdi = t65;

    // 0x14249fef6: add rdx, rcx
    rdx = t66;

    // 0x14249fef9: mov rcx, rax
    rcx = v8609;

    // 0x14249ff01: add rdx, rcx
    rdx = v8625;

    // 0x14249ff04: sub rdi, rcx
    rdi = v8617;

    // 0x14249ff07: sub rax, rcx
    rax = v8609;

    // 0x14249ff0a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7625;

    // 0x14249ff12: mov rsi, rdi
    rsi = v8647;

    // 0x14249ff15: add rdx, rcx
    rdx = v8639;

    // 0x14249ff18: sub rax, rcx
    rax = v8655;

    // 0x14249ff1b: sub rsi, rcx
    rsi = v8669;

    // 0x14249ff23: add rdx, rax
    rdx = v8671;

    // 0x14249ff26: mov rcx, rsi
    rcx = v8687;

    // 0x14249ff29: sub rcx, rax
    rcx = v8707;

    // 0x14249ff2c: mov rax, r14
    rax = v8301;

    // 0x14249ff2f: or rax, r10
    rax = v8310;

    // 0x14249ff39: or rax, qword ptr [rbp - 0x18]
    rax = v7601;

    // 0x14249ff3d: or rax, qword ptr [rbp - 0x38]
    rax = v8083;

    // 0x14249ff4c: add rcx, rdx
    rcx = v8699;

    // 0x14249ff63: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3304;

    // 0x14249ff6a: sub r8, r14
    r8 = t67;

    // 0x14249ff77: add rax, r8
    rax = t68;

    // 0x14249ff7a: imul rax, r15
    rax = t69;

    // 0x14249ff87: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3343;

    // 0x14249ff8e: mov eax, r13d
    rax = t70;

    // 0x14249ff91: and eax, edi
    rax = t71;

    // 0x14249ff9e: mov ecx, r13d
    rcx = t72;

    // 0x14249ffa1: and ecx, eax
    rcx = t73;

    // 0x14249ffa3: add ecx, ecx
    rcx = t74;

    // 0x14249ffa5: lea esi, [rax + r13]
    rsi = t75;

    // 0x14249ffa9: and esi, edi
    rsi = t76;

    // 0x14249ffab: neg ecx
    rcx = t77;

    // 0x14249ffad: lea r10d, [rcx + r13]
    r10 = t78;

    // 0x14249ffb1: add r10d, 0xcebcaf
    r10 = t79;

    // 0x14249ffb8: and r10d, edi
    r10 = t80;

    // 0x14249ffbb: mov r9, r13
    r9 = v8831;

    // 0x14249ffbe: shr r9, 0x1a
    r9 = t81;

    // 0x14249ffc2: mov ecx, r9d
    rcx = t82;

    // 0x14249ffc5: mov r11, r9
    r11 = v8915;

    // 0x14249ffcf: and ecx, edi
    rcx = t83;

    // 0x14249ffd7: mov rcx, r13
    rcx = v8831;

    // 0x14249ffda: shr rcx, 0x19
    rcx = t84;

    // 0x14249ffe5: mov ebx, ecx
    rbx = t85;

    // 0x14249ffe7: and ebx, 0xe8eac8
    rbx = t86;

    // 0x14249fff2: setb r15b
    r15 = t87;

    // 0x14249fffc: seta r9b
    r9 = t88;

    // 0x1424a0000: lea edx, [r15 + r11]
    rdx = t89;

    // 0x1424a0009: lea eax, [rdx + rsi]
    rax = t90;

    // 0x1424a000c: mov r11d, eax
    r11 = t90;

    // 0x1424a000f: sub eax, ebx
    rax = t91;

    // 0x1424a0011: sub eax, r9d
    rax = t92;

    // 0x1424a0014: mov r12d, eax
    r12 = t92;

    // 0x1424a0017: shl rax, 0x1a
    rax = t93;

    // 0x1424a001b: or r10, rax
    r10 = t94;

    // 0x1424a001e: and r11d, edi
    r11 = t95;

    // 0x1424a0021: and r12d, edi
    r12 = t96;

    // 0x1424a0024: mov rax, r13
    rax = v8831;

    // 0x1424a0027: shr rax, 0x34
    rax = t97;

    // 0x1424a002b: mov rdi, rax
    rdi = v9080;

    // 0x1424a0035: shr r13, 0x33
    r13 = t98;

    // 0x1424a0040: mov ecx, r13d
    rcx = t99;

    // 0x1424a0043: and ecx, 0x335
    rcx = t100;

    // 0x1424a0051: sete al
    rax = t101;

    // 0x1424a0054: and eax, r15d
    rax = t102;

    // 0x1424a005d: setb r15b
    r15 = t103;

    // 0x1424a0061: or r15d, eax
    r15 = t104;

    // 0x1424a0066: or ebx, r9d
    rbx = t105;

    // 0x1424a0069: sete al
    rax = t106;

    // 0x1424a006c: and eax, r9d
    rax = t107;

    // 0x1424a0074: seta dl
    rdx = t108;

    // 0x1424a0077: or edx, eax
    rdx = t109;

    // 0x1424a0079: add edx, ecx
    rdx = t110;

    // 0x1424a007b: add r15d, edi
    r15 = t111;

    // 0x1424a007e: sub r15d, edx
    r15 = t112;

    // 0x1424a0081: add r15d, 0x99a
    r15 = t113;

    // 0x1424a0088: shl r15, 0x34
    r15 = t114;

    // 0x1424a0096: and r10, rax
    r10 = t115;

    // 0x1424a0099: or r10, r15
    r10 = t116;

    // 0x1424a009c: mov rax, qword ptr [rbp - 0x20]
    rax = v8814;

    // 0x1424a00a0: add r14, rax
    r14 = t117;

    // 0x1424a00a3: sub r8, rax
    r8 = t118;

    // 0x1424a00b0: imul rdi, r10
    rdi = t119;

    // 0x1424a00b4: sub r10, r14
    r10 = t120;

    // 0x1424a00c1: add r10, rbx
    r10 = t121;

    // 0x1424a00c4: mov r9, r10
    r9 = v9321;

    // 0x1424a00cc: sub r8, r9
    r8 = v9297;

    // 0x1424a00cf: add r8, rbx
    r8 = t122;

    // 0x1424a00d2: mov r11, qword ptr [rbp - 0x10]
    r11 = v7625;

    // 0x1424a00d6: mov rax, r11
    rax = v9351;

    // 0x1424a00dd: sub r10, r9
    r10 = v9321;

    // 0x1424a00e0: sub r10, rax
    r10 = v9359;

    // 0x1424a00e8: sub rdi, r9
    rdi = v9307;

    // 0x1424a00eb: sub rdi, r14
    rdi = t123;

    // 0x1424a00ee: sub rdi, rax
    rdi = v9387;

    // 0x1424a00f1: add rax, r10
    rax = v9375;

    // 0x1424a00f4: sub rdi, r10
    rdi = v9395;

    // 0x1424a00f7: sub r8, rax
    r8 = v9343;

    // 0x1424a00fa: mov rcx, r8
    rcx = v9419;

    // 0x1424a00fd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7601;

    // 0x1424a0105: sub rdi, rcx
    rdi = v9411;

    // 0x1424a0108: add rdi, rbx
    rdi = t124;

    // 0x1424a010b: add r9, r14
    r9 = v9289;

    // 0x1424a010e: add r9, rax
    r9 = v9451;

    // 0x1424a0111: sub r8, rcx
    r8 = v9419;

    // 0x1424a0114: add r9, rcx
    r9 = v9459;

    // 0x1424a0117: mov r12, qword ptr [rbp - 0x38]
    r12 = v8083;

    // 0x1424a011f: sub r8, rdi
    r8 = v9467;

    // 0x1424a0122: add r9, rdi
    r9 = v9475;

    // 0x1424a012f: add rax, r9
    rax = t125;

    // 0x1424a0132: mov r15, qword ptr [rbp - 0x110]
    r15 = v8719;

    // 0x1424a013d: add rax, r8
    rax = v9507;

    // 0x1424a0147: mov dl, byte ptr [rbp - 0x88]
    rdx = t126;

    // 0x1424a0155: mov rdi, qword ptr [rbp - 8]
    rdi = v2807;

    // 0x1424a0176: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3317;

    // 0x1424a017d: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3330;

    // 0x1424a0184: sub rdx, r8
    rdx = t127;

    // 0x1424a0187: sub rdx, rax
    rdx = t128;

    // 0x1424a0194: add rdx, rcx
    rdx = t129;

    // 0x1424a019a: mov rcx, r10
    rcx = v9621;

    // 0x1424a019d: imul rcx, rdx
    rcx = v9613;

    // 0x1424a01ab: imul rsi, r8
    rsi = t130;

    // 0x1424a01af: sub rsi, rax
    rsi = t131;

    // 0x1424a01b2: sub rsi, rcx
    rsi = t132;

    // 0x1424a01bf: add rdi, rsi
    rdi = t133;

    // 0x1424a01c2: sub rdx, rcx
    rdx = t134;

    // 0x1424a01d6: mov rsi, r8
    rsi = v9593;

    // 0x1424a01d9: add rsi, r11
    rsi = t135;

    // 0x1424a01dc: add rsi, rcx
    rsi = t136;

    // 0x1424a01e3: sub rdx, rdi
    rdx = v9666;

    // 0x1424a01e6: add rsi, rdi
    rsi = v9705;

    // 0x1424a01ed: add rsi, rdx
    rsi = v9725;

    // 0x1424a01f7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7697;

    // 0x1424a01fb: mov r9, rsi
    r9 = v9756;

    // 0x1424a027d: mov rsi, qword ptr [rbp - 0x168]
    rsi = v6849;

    // 0x1424a0284: mov rcx, qword ptr [rsi + rcx]
    rcx = v3255;

    // 0x1424a029b: mov rsi, qword ptr [rbp - 0x170]
    rsi = v6749;

    // 0x1424a02a2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v7334;

    // 0x1424a02c1: or rdx, r9
    rdx = v10011;

    // 0x1424a02c4: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3369;

    // 0x1424a02cb: sub rdi, rdx
    rdi = t137;

    // 0x1424a02ce: mov rcx, rdi
    rcx = v10027;

    // 0x1424a02d1: imul rcx, r10
    rcx = v10035;

    // 0x1424a02e3: add rdx, rcx
    rdx = t138;

    // 0x1424a02e6: sub rsi, rcx
    rsi = t139;

    // 0x1424a02e9: sub rdi, rcx
    rdi = t140;

    // 0x1424a02f0: add rdx, rsi
    rdx = v10047;

    // 0x1424a02f3: sub rdi, rsi
    rdi = v10063;

    // 0x1424a02fa: add rdi, rdx
    rdi = v10075;

    // 0x1424a0304: mov r8, qword ptr [rbp - 0x90]
    r8 = v2794;

    // 0x1424a030b: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7018;

    // 0x1424a0315: mov rcx, r8
    rcx = v10118;

    // 0x1424a0318: imul rcx, qword ptr [rbp - 0x48]
    rcx = t141;

    // 0x1424a0327: mov r13, qword ptr [rbp - 8]
    r13 = v2807;

    // 0x1424a0331: add rsi, rcx
    rsi = t142;

    // 0x1424a0334: sub rdx, rcx
    rdx = t143;

    // 0x1424a0337: sub r8, rcx
    r8 = t144;

    // 0x1424a0344: lea rdi, [rdx + rcx]
    rdi = t145;

    // 0x1424a0348: mov r9, qword ptr [rbp - 0x28]
    r9 = v7466;

    // 0x1424a0350: add rsi, rdi
    rsi = v10151;

    // 0x1424a0353: sub r8, rdi
    r8 = v10167;

    // 0x1424a0356: sub rdx, rdi
    rdx = v10159;

    // 0x1424a0359: mov r14, qword ptr [rbp - 0x10]
    r14 = v7625;

    // 0x1424a035d: mov rdi, r14
    rdi = v10209;

    // 0x1424a0364: sub rdx, rdi
    rdx = v10201;

    // 0x1424a0367: add rdx, rcx
    rdx = t146;

    // 0x1424a036a: add rsi, rdi
    rsi = v10185;

    // 0x1424a036d: sub r8, rdi
    r8 = v10193;

    // 0x1424a0370: mov rcx, rdx
    rcx = v10225;

    // 0x1424a0373: mov r11, qword ptr [rbp - 0x40]
    r11 = v7581;

    // 0x1424a037b: add rsi, rcx
    rsi = v10233;

    // 0x1424a037e: sub r8, rcx
    r8 = v10241;

    // 0x1424a0381: sub rdx, rcx
    rdx = v10225;

    // 0x1424a0384: mov rcx, r8
    rcx = v10265;

    // 0x1424a0387: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7601;

    // 0x1424a038f: add rsi, rcx
    rsi = v10257;

    // 0x1424a0392: sub rdx, rcx
    rdx = v10273;

    // 0x1424a0395: sub r8, rcx
    r8 = v10265;

    // 0x1424a0398: mov rdi, r12
    rdi = v9483;

    // 0x1424a039f: add rsi, rdx
    rsi = v10289;

    // 0x1424a03a2: mov rcx, r8
    rcx = v10305;

    // 0x1424a03a5: sub rcx, rdx
    rcx = v10327;

    // 0x1424a03a8: mov r8, r15
    r8 = v9515;

    // 0x1424a03af: add rcx, rsi
    rcx = v10319;

    // 0x1424a03b9: mov r12, qword ptr [rbp - 0x178]
    r12 = v3408;

    // 0x1424a03c0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3382;

    // 0x1424a03c4: sub rdx, r12
    rdx = t147;

    // 0x1424a03c7: sub rdx, rax
    rdx = t148;

    // 0x1424a03d4: add rdx, rcx
    rdx = t149;

    // 0x1424a03e1: imul rcx, r12
    rcx = t150;

    // 0x1424a03e5: sub rcx, rax
    rcx = t151;

    // 0x1424a03e8: imul r10, rdx
    r10 = v10384;

    // 0x1424a03ec: sub rcx, r10
    rcx = t152;

    // 0x1424a03f9: add rax, rcx
    rax = t153;

    // 0x1424a0400: mov r15, rdi
    r15 = v10313;

    // 0x1424a0403: sub rdx, r10
    rdx = t154;

    // 0x1424a0406: sub rdx, rax
    rdx = v10434;

    // 0x1424a040d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9676;

    // 0x1424a0411: add rcx, r12
    rcx = t155;

    // 0x1424a0414: add rcx, r10
    rcx = t156;

    // 0x1424a0417: add rcx, rax
    rcx = v10464;

    // 0x1424a041a: add rcx, rdx
    rcx = v10472;

    // 0x1424a042a: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3395;

    // 0x1424a0431: mov edx, esi
    rdx = t157;

    // 0x1424a0433: shl dl, cl
    rdx = t158;

    // 0x1424a043c: mov rcx, rsi
    rcx = v10516;

    // 0x1424a043f: mov r10, rsi
    r10 = v10516;

    // 0x1424a0442: and rcx, rax
    rcx = t159;

    // 0x1424a0448: or rsi, rcx
    rsi = v10534;

    // 0x1424a0455: imul rcx, rsi
    rcx = t160;

    // 0x1424a0463: imul r8, rsi
    r8 = t161;

    // 0x1424a0467: sub rsi, r10
    rsi = t162;

    // 0x1424a046a: mov rdx, rsi
    rdx = v10562;

    // 0x1424a0471: lea rdi, [rdx + r10]
    rdi = v10532;

    // 0x1424a0475: sub rcx, rdi
    rcx = t163;

    // 0x1424a0478: mov r13, r14
    r13 = v10209;

    // 0x1424a047f: add rdx, r13
    rdx = v10588;

    // 0x1424a0482: sub rsi, rdx
    rsi = v10562;

    // 0x1424a0489: sub rcx, r13
    rcx = v10578;

    // 0x1424a048c: sub rcx, rsi
    rcx = v10612;

    // 0x1424a0492: mov r9, rdx
    r9 = v10628;

    // 0x1424a0495: sub r9, r10
    r9 = t164;

    // 0x1424a0498: add r9, r8
    r9 = t165;

    // 0x1424a049b: mov r8, rcx
    r8 = v10620;

    // 0x1424a04a2: sub r9, rsi
    r9 = v10646;

    // 0x1424a04a5: sub r9, r8
    r9 = v10660;

    // 0x1424a04ac: sub rdx, rsi
    rdx = v10628;

    // 0x1424a04af: sub rdx, r8
    rdx = v10680;

    // 0x1424a04b2: add r8, r9
    r8 = v10676;

    // 0x1424a04b5: sub rdx, r9
    rdx = v10688;

    // 0x1424a04b8: mov r9, r13
    r9 = v10588;

    // 0x1424a04bb: add r9, rdi
    r9 = v10576;

    // 0x1424a04be: add r9, rsi
    r9 = v10714;

    // 0x1424a04c1: sub rcx, r8
    rcx = v10620;

    // 0x1424a04c4: add r9, r8
    r9 = v10722;

    // 0x1424a04c7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8301;

    // 0x1424a04d2: sub rdx, rcx
    rdx = v10704;

    // 0x1424a04d5: add r9, rcx
    r9 = v10738;

    // 0x1424a04d8: mov r13, qword ptr [rbp - 0x50]
    r13 = v8310;

    // 0x1424a04e0: add r9, rdx
    r9 = v10760;

    // 0x1424a04e7: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8014;

    // 0x1424a0503: imul r8, r12
    r8 = t166;

    // 0x1424a0521: mov r11, qword ptr [rbp - 0x80]
    r11 = v2890;

    // 0x1424a0525: mov r10, r11
    r10 = v10828;

    // 0x1424a0528: xor r10, r9
    r10 = v10826;

    // 0x1424a052f: mov rcx, r10
    rcx = v10839;

    // 0x1424a0536: mov r15, r10
    r15 = v10839;

    // 0x1424a0543: or rdx, rsi
    rdx = v10868;

    // 0x1424a0546: mov rbx, rsi
    rbx = v10746;

    // 0x1424a0549: imul rdx, r12
    rdx = v10362;

    // 0x1424a055b: imul rsi, rdx
    rsi = t167;

    // 0x1424a055f: add rsi, r8
    rsi = t168;

    // 0x1424a0573: xor r11, r8
    r11 = v10910;

    // 0x1424a057a: mov rcx, r11
    rcx = v10919;

    // 0x1424a0581: mov r10, r11
    r10 = v10919;

    // 0x1424a0595: mov rcx, r12
    rcx = v10362;

    // 0x1424a0598: imul rdi, r12
    rdi = t169;

    // 0x1424a059c: and rcx, rax
    rcx = t170;

    // 0x1424a05aa: or rax, rcx
    rax = t171;

    // 0x1424a05b7: imul rcx, rax
    rcx = t172;

    // 0x1424a05bb: add rcx, rdi
    rcx = t173;

    // 0x1424a05be: imul rdx, r14
    rdx = t174;

    // 0x1424a05c2: add rdx, rcx
    rdx = t175;

    // 0x1424a05c9: add rdx, rsi
    rdx = v10891;

    // 0x1424a05e1: mov r10, qword ptr [rbp - 0x188]
    r10 = v3421;

    // 0x1424a05e8: sub rax, r10
    rax = t176;

    // 0x1424a05f5: add r11, rax
    r11 = t177;

    // 0x1424a0602: mov r8, qword ptr [rbp - 0x78]
    r8 = v4106;

    // 0x1424a0606: mov rsi, r8
    rsi = v11082;

    // 0x1424a0610: mov rcx, rsi
    rcx = v11093;

    // 0x1424a0617: mov rdx, rsi
    rdx = v11093;

    // 0x1424a0635: mov rcx, r8
    rcx = v11138;

    // 0x1424a063c: mov rdi, r8
    rdi = v11138;

    // 0x1424a0661: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7466;

    // 0x1424a0669: lea r12, [rcx + r10]
    r12 = v11060;

    // 0x1424a0677: mov rdx, rax
    rdx = v11206;

    // 0x1424a067a: sub rdx, r12
    rdx = t178;

    // 0x1424a0682: add r12, rdx
    r12 = v11204;

    // 0x1424a0693: sub rsi, r12
    rsi = t179;

    // 0x1424a06a4: add r9, rsi
    r9 = t180;

    // 0x1424a06b9: add rdx, r9
    rdx = v11275;

    // 0x1424a06bc: sub r11, rdx
    r11 = v11072;

    // 0x1424a06bf: sub r11, rcx
    r11 = v11287;

    // 0x1424a06c2: neg r12
    r12 = t181;

    // 0x1424a06c5: sub r12, r9
    r12 = v11303;

    // 0x1424a06cc: add r13, r12
    r13 = t182;

    // 0x1424a06d4: sub r11, r13
    r11 = v11295;

    // 0x1424a06e0: sub r12, r13
    r12 = v11311;

    // 0x1424a06e3: sub r12, r11
    r12 = v11365;

    // 0x1424a06e6: add r12, rax
    r12 = t183;

    // 0x1424a06e9: mov eax, r10d
    rax = t184;

    // 0x1424a06ec: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3343;

    // 0x1424a06f3: and eax, ecx
    rax = t185;

    // 0x1424a06f5: lea edi, [r10 + rcx]
    rdi = t186;

    // 0x1424a06f9: add eax, eax
    rax = t187;

    // 0x1424a06fb: mov r8d, edi
    r8 = t186;

    // 0x1424a06fe: sub edi, eax
    rdi = t188;

    // 0x1424a0700: mov rcx, r10
    rcx = v11060;

    // 0x1424a0703: shr rcx, 0x19
    rcx = t189;

    // 0x1424a0707: and ecx, dword ptr [rbp - 0x138]
    rcx = t190;

    // 0x1424a0716: and r8d, eax
    r8 = t191;

    // 0x1424a0719: and edi, eax
    rdi = t192;

    // 0x1424a0721: mov rsi, r10
    rsi = v11060;

    // 0x1424a0724: shr rsi, 0x1a
    rsi = t193;

    // 0x1424a0728: mov rax, qword ptr [rbp - 0x128]
    rax = v8915;

    // 0x1424a072f: add eax, esi
    rax = t194;

    // 0x1424a073a: seta bl
    rbx = t195;

    // 0x1424a0743: seta r11b
    r11 = t196;

    // 0x1424a0747: add eax, ebx
    rax = t197;

    // 0x1424a0749: mov r8d, eax
    r8 = t197;

    // 0x1424a074c: and r8d, r15d
    r8 = t198;

    // 0x1424a074f: sub eax, ecx
    rax = t199;

    // 0x1424a0751: sub eax, r11d
    rax = t200;

    // 0x1424a0754: and r15d, eax
    r15 = t201;

    // 0x1424a0757: shl rax, 0x1a
    rax = t202;

    // 0x1424a075b: or rdi, rax
    rdi = t203;

    // 0x1424a075e: mov r14, r10
    r14 = v11060;

    // 0x1424a0761: shr r10, 0x33
    r10 = t204;

    // 0x1424a0765: and r10d, dword ptr [rbp - 0x130]
    r10 = t205;

    // 0x1424a076c: shr r14, 0x34
    r14 = t206;

    // 0x1424a0779: seta dl
    rdx = t207;

    // 0x1424a077c: add esi, ebx
    rsi = t208;

    // 0x1424a0786: sete al
    rax = t209;

    // 0x1424a0789: and eax, ebx
    rax = t210;

    // 0x1424a078b: or eax, edx
    rax = t211;

    // 0x1424a0792: mov rsi, qword ptr [rbp - 0x190]
    rsi = v2673;

    // 0x1424a0799: mov r8, qword ptr [rbp - 0x60]
    r8 = v8534;

    // 0x1424a07a0: mov r8, qword ptr [rbp - 0xd0]
    r8 = v8766;

    // 0x1424a07ab: mov r8, qword ptr [rbp - 0x118]
    r8 = v9521;

    // 0x1424a07b6: mov r8, qword ptr [rbp - 0xd8]
    r8 = v9737;

    // 0x1424a07c1: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10095;

    // 0x1424a07cf: mov r8, qword ptr [rbp - 0x90]
    r8 = v10343;

    // 0x1424a07dd: mov r8, qword ptr [rbp - 0x20]
    r8 = v10480;

    // 0x1424a07e8: mov r8, qword ptr [rbp - 0x70]
    r8 = v10774;

    // 0x1424a07f3: mov r8, qword ptr [rbp - 0x88]
    r8 = v11032;

    // 0x1424a0801: mov r8, rsi
    r8 = v11676;

    // 0x1424a0804: seta dl
    rdx = t212;

    // 0x1424a0807: add ecx, r11d
    rcx = t213;

    // 0x1424a080a: neg ecx
    rcx = t214;

    // 0x1424a0814: sete sil
    rsi = t215;

    // 0x1424a0818: and esi, r11d
    rsi = t216;

    // 0x1424a081b: or esi, edx
    rsi = t217;

    // 0x1424a081d: add esi, r10d
    rsi = t218;

    // 0x1424a0820: add r14d, dword ptr [rbp - 0x150]
    r14 = t219;

    // 0x1424a0827: add r14d, eax
    r14 = t220;

    // 0x1424a082a: sub r14d, esi
    r14 = t221;

    // 0x1424a0837: and rdi, rax
    rdi = t222;

    // 0x1424a083a: shl r14, 0x34
    r14 = t223;

    // 0x1424a083e: or rdi, r14
    rdi = t224;

    // 0x1424a084b: imul rax, rdi
    rax = t225;

    // 0x1424a084f: add rax, qword ptr [rbp - 0x78]
    rax = t226;

    // 0x1424a0853: add r9, qword ptr [rbp - 8]
    r9 = v11222;

    // 0x1424a0857: sub rax, r13
    rax = v11914;

    // 0x1424a085a: add r9, r13
    r9 = v11922;

    // 0x1424a085d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11350;

    // 0x1424a0861: sub rax, rcx
    rax = v11930;

    // 0x1424a0864: add r9, rcx
    r9 = v11938;

    // 0x1424a0867: sub rax, r12
    rax = v11948;

    // 0x1424a086a: add r9, r12
    r9 = v11956;

    // 0x1424a0872: add r9, rax
    r9 = v11972;

    // 0x1424a087c: mov rdi, r8
    rdi = v11795;

    // 0x1424a087f: mov r11, qword ptr [rbp - 0x198]
    r11 = v3447;

    // 0x1424a0886: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3317;

    // 0x1424a088d: sub r11, rsi
    r11 = t227;

    // 0x1424a089a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7442;

    // 0x1424a089e: imul rax, rdx
    rax = t228;

    // 0x1424a08ac: imul rcx, rdx
    rcx = t229;

    // 0x1424a08b0: imul rdx, r11
    rdx = t230;

    // 0x1424a08b4: mov r14, qword ptr [rbp - 0x68]
    r14 = v9956;

    // 0x1424a08bb: lea r9, [rdx + rsi]
    r9 = t231;

    // 0x1424a08bf: sub r14, rdx
    r14 = t232;

    // 0x1424a08c2: sub r11, rdx
    r11 = t233;

    // 0x1424a08c5: mov rdx, r14
    rdx = v12047;

    // 0x1424a08c8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7466;

    // 0x1424a08d0: add r9, rdx
    r9 = v12045;

    // 0x1424a08d3: sub r11, rdx
    r11 = v12055;

    // 0x1424a08d6: sub r14, rdx
    r14 = v12047;

    // 0x1424a08e3: lea r8, [rcx + rdx]
    r8 = t234;

    // 0x1424a08ef: sub rcx, r8
    rcx = v12027;

    // 0x1424a08fc: lea r8, [rcx + rsi]
    r8 = t235;

    // 0x1424a0900: mov r10, qword ptr [rbp - 0x10]
    r10 = v7625;

    // 0x1424a090c: add r9, r10
    r9 = v12071;

    // 0x1424a090f: sub r14, r10
    r14 = v12087;

    // 0x1424a0912: sub r11, r10
    r11 = v12079;

    // 0x1424a0915: mov r15, qword ptr [rbp - 0x40]
    r15 = v7581;

    // 0x1424a091d: add r9, r14
    r9 = v12136;

    // 0x1424a0920: mov r10, r11
    r10 = v12152;

    // 0x1424a0923: sub r10, r14
    r10 = v12174;

    // 0x1424a092e: add r10, r9
    r10 = v12166;

    // 0x1424a0949: mov r14, qword ptr [rbp - 0x18]
    r14 = v7601;

    // 0x1424a0951: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8112;

    // 0x1424a0958: sub r11, r9
    r11 = v12223;

    // 0x1424a0968: mov r13, qword ptr [rbp - 0x38]
    r13 = v8083;

    // 0x1424a0970: add r10, r9
    r10 = v12219;

    // 0x1424a0973: mov r11, qword ptr [rbp - 0xb8]
    r11 = v8225;

    // 0x1424a097a: sub r11, r10
    r11 = v12257;

    // 0x1424a098a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8301;

    // 0x1424a0995: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8368;

    // 0x1424a099c: sub r11, r10
    r11 = v12283;

    // 0x1424a099f: sub r11, r9
    r11 = v12285;

    // 0x1424a09a2: mov r12, r11
    r12 = v12293;

    // 0x1424a09b2: add r10, qword ptr [rbp - 0x108]
    r10 = v3278;

    // 0x1424a09b9: add r10, r9
    r10 = v12313;

    // 0x1424a09c9: mov r12, qword ptr [rbp - 0x50]
    r12 = v8310;

    // 0x1424a09d1: add r9, r11
    r9 = v12331;

    // 0x1424a09db: sub rcx, r8
    rcx = v12114;

    // 0x1424a09de: add rdx, rcx
    rdx = t236;

    // 0x1424a09e5: sub rcx, rdx
    rcx = v12364;

    // 0x1424a09e8: lea r9, [rcx + rsi]
    r9 = t237;

    // 0x1424a09f0: sub rcx, r9
    rcx = v12384;

    // 0x1424a09fd: add r10, rcx
    r10 = t238;

    // 0x1424a0a04: sub rcx, r10
    rcx = v12398;

    // 0x1424a0a07: add rsi, rcx
    rsi = t239;

    // 0x1424a0a0e: sub rcx, rsi
    rcx = v12420;

    // 0x1424a0a1b: add r11, rcx
    r11 = t240;

    // 0x1424a0a22: add rax, qword ptr [rbp - 0xf0]
    rax = t241;

    // 0x1424a0a29: add rax, qword ptr [rbp - 8]
    rax = v12462;

    // 0x1424a0a2d: add rax, r8
    rax = v12470;

    // 0x1424a0a30: add rax, rdx
    rax = v12478;

    // 0x1424a0a33: add rax, r9
    rax = v12486;

    // 0x1424a0a36: add rax, r10
    rax = v12494;

    // 0x1424a0a39: add rax, rsi
    rax = v12502;

    // 0x1424a0a3c: add rax, r11
    rax = v12510;

    // 0x1424a0a3f: add rax, qword ptr [rbp - 0x60]
    rax = t242;

    // 0x1424a0a4d: add rcx, rax
    rcx = t243;

    // 0x1424a0a50: mov r12, rdi
    r12 = v12003;

    // 0x1424a0a5a: pop rbp
    rbp = v2057;

    // 0x14048d03e: mov rsp, r12
    rsp = v12544;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11691;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11704;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11717;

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
    r9 = v11730;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11743;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11756;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11769;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11782;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11984;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12188;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048d04e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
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
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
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

    // 0x14047ef05: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414709e0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414709f1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14249ebd5: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14249ebf0: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x14249ec09: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfbc7d980fce29c65;

    // 0x14249ec1f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfbc7d980fce29c66;

    // 0x14249ec3c: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x14249ecd4: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v2890;

    // 0x14249ecfa: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3007;

    // 0x14249ed4d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14249ed99: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x14249eda4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xf0;
    *(uint8_t*)0x7fff001fed2e = 0x39;
    *(uint8_t*)0x7fff001fed2d = 0xfc;
    *(uint8_t*)0x7fff001fed2c = 0xb1;
    *(uint8_t*)0x7fff001fed2b = 0xbd;
    *(uint8_t*)0x7fff001fed2a = 0x9d;
    *(uint8_t*)0x7fff001fed29 = 0x19;
    *(uint64_t*)0x7fff001fed28 = v3278;

    // 0x14249edb0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t328;
    *(uint8_t*)0x7fff001fed66 = t329;
    *(uint8_t*)0x7fff001fed65 = t330;
    *(uint8_t*)0x7fff001fed64 = t331;
    *(uint8_t*)0x7fff001fed63 = t332;
    *(uint8_t*)0x7fff001fed62 = t333;
    *(uint8_t*)0x7fff001fed61 = t334;
    *(uint64_t*)0x7fff001fed60 = v3291;

    // 0x14249edbc: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t335;
    *(uint8_t*)0x7fff001fed6e = t336;
    *(uint8_t*)0x7fff001fed6d = t337;
    *(uint8_t*)0x7fff001fed6c = t338;
    *(uint8_t*)0x7fff001fed6b = t339;
    *(uint8_t*)0x7fff001fed6a = t340;
    *(uint8_t*)0x7fff001fed69 = t341;
    *(uint64_t*)0x7fff001fed68 = v3304;

    // 0x14249edc8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v3317;

    // 0x14249edd4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t342;
    *(uint8_t*)0x7fff001fed5e = t343;
    *(uint8_t*)0x7fff001fed5d = t344;
    *(uint8_t*)0x7fff001fed5c = t345;
    *(uint8_t*)0x7fff001fed5b = t346;
    *(uint8_t*)0x7fff001fed5a = t347;
    *(uint8_t*)0x7fff001fed59 = t348;
    *(uint64_t*)0x7fff001fed58 = v3330;

    // 0x14249ede3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t349;
    *(uint8_t*)0x7fff001fed3e = t350;
    *(uint8_t*)0x7fff001fed3d = t351;
    *(uint8_t*)0x7fff001fed3c = t352;
    *(uint8_t*)0x7fff001fed3b = t353;
    *(uint8_t*)0x7fff001fed3a = t354;
    *(uint8_t*)0x7fff001fed39 = t355;
    *(uint64_t*)0x7fff001fed38 = v3343;

    // 0x14249edf2: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3356;

    // 0x14249ee01: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t356;
    *(uint8_t*)0x7fff001fed56 = t357;
    *(uint8_t*)0x7fff001fed55 = t358;
    *(uint8_t*)0x7fff001fed54 = t359;
    *(uint8_t*)0x7fff001fed53 = t360;
    *(uint8_t*)0x7fff001fed52 = t361;
    *(uint8_t*)0x7fff001fed51 = t362;
    *(uint64_t*)0x7fff001fed50 = v3369;

    // 0x14249ee10: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t363;
    *(uint8_t*)0x7fff001fedc6 = t364;
    *(uint8_t*)0x7fff001fedc5 = t365;
    *(uint8_t*)0x7fff001fedc4 = t366;
    *(uint8_t*)0x7fff001fedc3 = t367;
    *(uint8_t*)0x7fff001fedc2 = t368;
    *(uint8_t*)0x7fff001fedc1 = t369;
    *(uint64_t*)0x7fff001fedc0 = v3382;

    // 0x14249ee1c: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t370;
    *(uint8_t*)0x7fff001fecb6 = t371;
    *(uint8_t*)0x7fff001fecb5 = t372;
    *(uint8_t*)0x7fff001fecb4 = t373;
    *(uint8_t*)0x7fff001fecb3 = t374;
    *(uint8_t*)0x7fff001fecb2 = t375;
    *(uint8_t*)0x7fff001fecb1 = t376;
    *(uint64_t*)0x7fff001fecb0 = v3395;

    // 0x14249ee2b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t377;
    *(uint8_t*)0x7fff001fecbe = t378;
    *(uint8_t*)0x7fff001fecbd = t379;
    *(uint8_t*)0x7fff001fecbc = t380;
    *(uint8_t*)0x7fff001fecbb = t381;
    *(uint8_t*)0x7fff001fecba = t382;
    *(uint8_t*)0x7fff001fecb9 = t383;
    *(uint64_t*)0x7fff001fecb8 = v3408;

    // 0x14249ee3a: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t384;
    *(uint8_t*)0x7fff001fecae = t385;
    *(uint8_t*)0x7fff001fecad = t386;
    *(uint8_t*)0x7fff001fecac = t387;
    *(uint8_t*)0x7fff001fecab = t388;
    *(uint8_t*)0x7fff001fecaa = t389;
    *(uint8_t*)0x7fff001feca9 = t390;
    *(uint64_t*)0x7fff001feca8 = v3421;

    // 0x14249ee49: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t391;
    *(uint8_t*)0x7fff001fedee = t392;
    *(uint8_t*)0x7fff001feded = t393;
    *(uint8_t*)0x7fff001fedec = t394;
    *(uint8_t*)0x7fff001fedeb = t395;
    *(uint8_t*)0x7fff001fedea = t396;
    *(uint8_t*)0x7fff001fede9 = t397;
    *(uint64_t*)0x7fff001fede8 = v3434;

    // 0x14249ee55: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t398;
    *(uint8_t*)0x7fff001fec9e = t399;
    *(uint8_t*)0x7fff001fec9d = t400;
    *(uint8_t*)0x7fff001fec9c = t401;
    *(uint8_t*)0x7fff001fec9b = t402;
    *(uint8_t*)0x7fff001fec9a = t403;
    *(uint8_t*)0x7fff001fec99 = t404;
    *(uint64_t*)0x7fff001fec98 = v3447;

    // 0x14249ee5c: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001fee07 = 0xb5;
    *(uint8_t*)0x7fff001fee06 = 0xbe;
    *(uint8_t*)0x7fff001fee05 = 0x6f;
    *(uint8_t*)0x7fff001fee04 = 0x41;
    *(uint8_t*)0x7fff001fee03 = 0x49;
    *(uint8_t*)0x7fff001fee02 = 0xc;
    *(uint8_t*)0x7fff001fee01 = 0x1a;
    *(uint64_t*)0x7fff001fee00 = v3255;

    // 0x14249eebd: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3206;

    // 0x14249eed5: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3518;

    // 0x14249ef07: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x14249ef99: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3679;

    // 0x14249efbf: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v3796;

    // 0x14249f018: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcd51a7e1e74df37c;

    // 0x14249f028: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3984;

    // 0x14249f042: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4022;

    // 0x14249f05d: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2874;

    // 0x14249f0eb: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4106;

    // 0x14249f11a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4268;

    // 0x14249f128: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v4202;

    // 0x14249f191: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4415;

    // 0x14249f1b7: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v4096;

    // 0x14249f2d8: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4794;

    // 0x14249f333: mov dword ptr [rbp - 0x68], r10d
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x14249f3f2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5128;

    // 0x14249f432: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5206;

    // 0x14249f585: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdbc85e3c2d9cecb0;

    // 0x14249f6e1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x57459ee8aa2cb5b7;

    // 0x14249f850: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1f3f9812c22446eb;

    // 0x14249f863: cmp qword ptr [rbp - 0xa0], 0
    *(bytes<0>*)<sym> = v5206;

    // 0x14249f883: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6526;

    // 0x14249f945: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x3c;
    *(uint8_t*)0x7fff001fecc6 = 0xd;
    *(uint8_t*)0x7fff001fecc5 = 0x79;
    *(uint8_t*)0x7fff001fecc4 = 0x54;
    *(uint8_t*)0x7fff001fecc3 = 0x62;
    *(uint8_t*)0x7fff001fecc2 = 0xb9;
    *(uint8_t*)0x7fff001fecc1 = 0x36;
    *(uint64_t*)0x7fff001fecc0 = v6749;

    // 0x14249f9a0: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6849;

    // 0x14249f9f5: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14249f9fe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14249fa29: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x98;
    *(uint8_t*)0x7fff001fecf6 = 0x31;
    *(uint8_t*)0x7fff001fecf5 = 0xca;
    *(uint8_t*)0x7fff001fecf4 = 0xe2;
    *(uint8_t*)0x7fff001fecf3 = 0x7b;
    *(uint8_t*)0x7fff001fecf2 = 0xa3;
    *(uint8_t*)0x7fff001fecf1 = 0x26;
    *(uint64_t*)0x7fff001fecf0 = v7018;

    // 0x14249fb28: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x98;
    *(uint8_t*)0x7fff001fed16 = 0x31;
    *(uint8_t*)0x7fff001fed15 = 0xca;
    *(uint8_t*)0x7fff001fed14 = 0xe2;
    *(uint8_t*)0x7fff001fed13 = 0x7b;
    *(uint8_t*)0x7fff001fed12 = 0xa3;
    *(uint8_t*)0x7fff001fed11 = 0x26;
    *(uint64_t*)0x7fff001fed10 = v7334;

    // 0x14249fb70: cmp r8, rax
    *(bytes<0>*)<sym> = t405;

    // 0x14249fb7b: and eax, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x14249fb7d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t407;
    *(uint8_t*)0x7fff001fedee = t408;
    *(uint8_t*)0x7fff001feded = t409;
    *(uint8_t*)0x7fff001fedec = t410;
    *(uint8_t*)0x7fff001fedeb = t411;
    *(uint8_t*)0x7fff001fedea = t412;
    *(uint8_t*)0x7fff001fede9 = t413;
    *(uint64_t*)0x7fff001fede8 = v7442;

    // 0x14249fb8e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7466;

    // 0x14249fbdd: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xc0;
    *(uint8_t*)0x7fff001fed76 = 0xb;
    *(uint8_t*)0x7fff001fed75 = 0xd1;
    *(uint8_t*)0x7fff001fed74 = 0xae;
    *(uint8_t*)0x7fff001fed73 = 0x99;
    *(uint8_t*)0x7fff001fed72 = 0xfc;
    *(uint8_t*)0x7fff001fed71 = 0xde;
    *(uint64_t*)0x7fff001fed70 = v7559;

    // 0x14249fbee: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7581;

    // 0x14249fbf5: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7601;

    // 0x14249fc08: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7625;

    // 0x14249fcb5: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x7b;
    *(uint8_t*)0x7fff001fecd6 = 0xa5;
    *(uint8_t*)0x7fff001fecd5 = 0x95;
    *(uint8_t*)0x7fff001fecd4 = 0xc8;
    *(uint8_t*)0x7fff001fecd3 = 0x7a;
    *(uint8_t*)0x7fff001fecd2 = 0xe2;
    *(uint8_t*)0x7fff001fecd1 = 0xbd;
    *(uint64_t*)0x7fff001fecd0 = v7829;

    // 0x14249fd01: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x80;
    *(uint8_t*)0x7fff001fecde = 0xc1;
    *(uint8_t*)0x7fff001fecdd = 0x8a;
    *(uint8_t*)0x7fff001fecdc = 0x5b;
    *(uint8_t*)0x7fff001fecdb = 0x78;
    *(uint8_t*)0x7fff001fecda = 0xa1;
    *(uint8_t*)0x7fff001fecd9 = 0x87;
    *(uint64_t*)0x7fff001fecd8 = v7923;

    // 0x14249fd0f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xb5;
    *(uint8_t*)0x7fff001fedde = 0xbe;
    *(uint8_t*)0x7fff001feddd = 0x6f;
    *(uint8_t*)0x7fff001feddc = 0x41;
    *(uint8_t*)0x7fff001feddb = 0x49;
    *(uint8_t*)0x7fff001fedda = 0xc;
    *(uint8_t*)0x7fff001fedd9 = 0x1a;
    *(uint64_t*)0x7fff001fedd8 = v7697;

    // 0x14249fd4c: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xb2;
    *(uint8_t*)0x7fff001fecee = 0xd3;
    *(uint8_t*)0x7fff001feced = 0x25;
    *(uint8_t*)0x7fff001fecec = 0x1d;
    *(uint8_t*)0x7fff001feceb = 0xdd;
    *(uint8_t*)0x7fff001fecea = 0xc6;
    *(uint8_t*)0x7fff001fece9 = 0xca;
    *(uint64_t*)0x7fff001fece8 = v8014;

    // 0x14249fd86: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8083;

    // 0x14249fd94: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x12;
    *(uint8_t*)0x7fff001fed8e = 0xb8;
    *(uint8_t*)0x7fff001fed8d = 0x79;
    *(uint8_t*)0x7fff001fed8c = 0x62;
    *(uint8_t*)0x7fff001fed8b = 0xa2;
    *(uint8_t*)0x7fff001fed8a = 0x4a;
    *(uint8_t*)0x7fff001fed89 = 0xf2;
    *(uint64_t*)0x7fff001fed88 = v8112;

    // 0x14249fdee: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0xcd;
    *(uint8_t*)0x7fff001fed7e = 0xca;
    *(uint8_t*)0x7fff001fed7d = 0x3d;
    *(uint8_t*)0x7fff001fed7c = 0xfa;
    *(uint8_t*)0x7fff001fed7b = 0xc6;
    *(uint8_t*)0x7fff001fed7a = 0x80;
    *(uint8_t*)0x7fff001fed79 = 0x47;
    *(uint64_t*)0x7fff001fed78 = v8225;

    // 0x14249fe5a: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0xca;
    *(uint8_t*)0x7fff001fed86 = 0xfb;
    *(uint8_t*)0x7fff001fed85 = 0x67;
    *(uint8_t*)0x7fff001fed84 = 0x3;
    *(uint8_t*)0x7fff001fed83 = 0x28;
    *(uint8_t*)0x7fff001fed82 = 0xd9;
    *(uint8_t*)0x7fff001fed81 = 0x27;
    *(uint64_t*)0x7fff001fed80 = v8368;

    // 0x14249fe65: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8301;

    // 0x14249feb5: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8310;

    // 0x14249febc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t414;
    *(uint8_t*)0x7fff001fedd6 = t415;
    *(uint8_t*)0x7fff001fedd5 = t416;
    *(uint8_t*)0x7fff001fedd4 = t417;
    *(uint8_t*)0x7fff001fedd3 = t418;
    *(uint8_t*)0x7fff001fedd2 = t419;
    *(uint8_t*)0x7fff001fedd1 = t420;
    *(uint64_t*)0x7fff001fedd0 = v8534;

    // 0x14249ff32: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8719;

    // 0x14249ff41: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8744;

    // 0x14249ff4f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t421;
    *(uint8_t*)0x7fff001fed66 = t422;
    *(uint8_t*)0x7fff001fed65 = t423;
    *(uint8_t*)0x7fff001fed64 = t424;
    *(uint8_t*)0x7fff001fed63 = t425;
    *(uint8_t*)0x7fff001fed62 = t426;
    *(uint8_t*)0x7fff001fed61 = t427;
    *(uint64_t*)0x7fff001fed60 = v8766;

    // 0x14249ff7e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t428;
    *(uint8_t*)0x7fff001fee16 = t429;
    *(uint8_t*)0x7fff001fee15 = t430;
    *(uint8_t*)0x7fff001fee14 = t431;
    *(uint8_t*)0x7fff001fee13 = t432;
    *(uint8_t*)0x7fff001fee12 = t433;
    *(uint8_t*)0x7fff001fee11 = t434;
    *(uint64_t*)0x7fff001fee10 = v8814;

    // 0x14249ff8e: mov eax, r13d
    *(bytes<0>*)<sym> = t435;

    // 0x14249ff91: and eax, edi
    *(bytes<0>*)<sym> = t436;

    // 0x14249ff93: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = t437;
    *(uint8_t*)0x7fff001fed4e = t438;
    *(uint8_t*)0x7fff001fed4d = t439;
    *(uint8_t*)0x7fff001fed4c = t440;
    *(uint32_t*)0x7fff001fed4c = v8836;

    // 0x14249ff9e: mov ecx, r13d
    *(bytes<0>*)<sym> = t435;

    // 0x14249ffa1: and ecx, eax
    *(bytes<0>*)<sym> = t441;

    // 0x14249ffa3: add ecx, ecx
    *(bytes<0>*)<sym> = t442;

    // 0x14249ffa5: lea esi, [rax + r13]
    *(bytes<0>*)<sym> = t443;

    // 0x14249ffa9: and esi, edi
    *(bytes<0>*)<sym> = t444;

    // 0x14249ffab: neg ecx
    *(bytes<0>*)<sym> = t445;

    // 0x14249ffad: lea r10d, [rcx + r13]
    *(bytes<0>*)<sym> = t446;

    // 0x14249ffb1: add r10d, 0xcebcaf
    *(bytes<0>*)<sym> = t447;

    // 0x14249ffb8: and r10d, edi
    *(bytes<0>*)<sym> = t448;

    // 0x14249ffc2: mov ecx, r9d
    *(bytes<0>*)<sym> = t449;

    // 0x14249ffc8: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t450;
    *(uint8_t*)0x7fff001fed0e = t451;
    *(uint8_t*)0x7fff001fed0d = t452;
    *(uint8_t*)0x7fff001fed0c = t453;
    *(uint8_t*)0x7fff001fed0b = t454;
    *(uint8_t*)0x7fff001fed0a = t455;
    *(uint8_t*)0x7fff001fed09 = t456;
    *(uint64_t*)0x7fff001fed08 = v8915;

    // 0x14249ffcf: and ecx, edi
    *(bytes<0>*)<sym> = t457;

    // 0x14249ffd1: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = t458;
    *(uint8_t*)0x7fff001fed6a = t459;
    *(uint8_t*)0x7fff001fed69 = t460;
    *(uint32_t*)0x7fff001fed68 = v8938;

    // 0x14249ffde: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t461;
    *(uint8_t*)0x7fff001fecfe = t462;
    *(uint8_t*)0x7fff001fecfd = t463;
    *(uint8_t*)0x7fff001fecfc = t464;
    *(uint8_t*)0x7fff001fecfb = t465;
    *(uint8_t*)0x7fff001fecfa = t466;
    *(uint8_t*)0x7fff001fecf9 = t467;
    *(uint64_t*)0x7fff001fecf8 = v8955;

    // 0x14249ffe5: mov ebx, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x14249ffe7: and ebx, 0xe8eac8
    *(bytes<0>*)<sym> = t469;

    // 0x14249fff0: cmp esi, eax
    *(bytes<0>*)<sym> = t470;

    // 0x14249fff9: cmp r10d, esi
    *(bytes<0>*)<sym> = t471;

    // 0x1424a0000: lea edx, [r15 + r11]
    *(bytes<0>*)<sym> = t472;

    // 0x1424a0009: lea eax, [rdx + rsi]
    *(bytes<0>*)<sym> = t473;

    // 0x1424a000f: sub eax, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x1424a0011: sub eax, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x1424a001e: and r11d, edi
    *(bytes<0>*)<sym> = t476;

    // 0x1424a0021: and r12d, edi
    *(bytes<0>*)<sym> = t477;

    // 0x1424a002e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t478;
    *(uint8_t*)0x7fff001fece6 = t479;
    *(uint8_t*)0x7fff001fece5 = t480;
    *(uint8_t*)0x7fff001fece4 = t481;
    *(uint8_t*)0x7fff001fece3 = t482;
    *(uint8_t*)0x7fff001fece2 = t483;
    *(uint8_t*)0x7fff001fece1 = t484;
    *(uint64_t*)0x7fff001fece0 = v9080;

    // 0x1424a0039: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t485;
    *(uint8_t*)0x7fff001fed06 = t486;
    *(uint8_t*)0x7fff001fed05 = t487;
    *(uint8_t*)0x7fff001fed04 = t488;
    *(uint8_t*)0x7fff001fed03 = t489;
    *(uint8_t*)0x7fff001fed02 = t490;
    *(uint8_t*)0x7fff001fed01 = t491;
    *(uint64_t*)0x7fff001fed00 = v9100;

    // 0x1424a0040: mov ecx, r13d
    *(bytes<0>*)<sym> = t492;

    // 0x1424a0043: and ecx, 0x335
    *(bytes<0>*)<sym> = t493;

    // 0x1424a004b: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t494;

    // 0x1424a0054: and eax, r15d
    *(bytes<0>*)<sym> = t495;

    // 0x1424a005a: cmp r11d, esi
    *(bytes<0>*)<sym> = t496;

    // 0x1424a0061: or r15d, eax
    *(bytes<0>*)<sym> = t497;

    // 0x1424a0066: or ebx, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x1424a006c: and eax, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1424a0071: cmp r12d, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x1424a0077: or edx, eax
    *(bytes<0>*)<sym> = t501;

    // 0x1424a0079: add edx, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x1424a007b: add r15d, edi
    *(bytes<0>*)<sym> = t503;

    // 0x1424a007e: sub r15d, edx
    *(bytes<0>*)<sym> = t504;

    // 0x1424a0081: add r15d, 0x99a
    *(bytes<0>*)<sym> = t505;

    // 0x1424a0140: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t506;
    *(uint8_t*)0x7fff001fed1e = t507;
    *(uint8_t*)0x7fff001fed1d = t508;
    *(uint8_t*)0x7fff001fed1c = t509;
    *(uint8_t*)0x7fff001fed1b = t510;
    *(uint8_t*)0x7fff001fed1a = t511;
    *(uint8_t*)0x7fff001fed19 = t512;
    *(uint64_t*)0x7fff001fed18 = v9521;

    // 0x1424a01d2: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v9676;

    // 0x1424a01f0: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t513;
    *(uint8_t*)0x7fff001fed5e = t514;
    *(uint8_t*)0x7fff001fed5d = t515;
    *(uint8_t*)0x7fff001fed5c = t516;
    *(uint8_t*)0x7fff001fed5b = t517;
    *(uint8_t*)0x7fff001fed5a = t518;
    *(uint8_t*)0x7fff001fed59 = t519;
    *(uint64_t*)0x7fff001fed58 = v9737;

    // 0x1424a0244: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1424a025e: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3c00000;

    // 0x1424a026e: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfc400000;

    // 0x1424a0277: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x400000;

    // 0x1424a0288: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xb5;
    *(uint8_t*)0x7fff001fedce = 0xbe;
    *(uint8_t*)0x7fff001fedcd = 0x6f;
    *(uint8_t*)0x7fff001fedcc = 0x41;
    *(uint8_t*)0x7fff001fedcb = 0x49;
    *(uint8_t*)0x7fff001fedca = 0xc;
    *(uint8_t*)0x7fff001fedc9 = 0x1a;
    *(uint64_t*)0x7fff001fedc8 = v9956;

    // 0x1424a02a9: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x98;
    *(uint8_t*)0x7fff001ff00e = 0x31;
    *(uint8_t*)0x7fff001ff00d = 0xca;
    *(uint8_t*)0x7fff001ff00c = 0xe2;
    *(uint8_t*)0x7fff001ff00b = 0x7b;
    *(uint8_t*)0x7fff001ff00a = 0xa3;
    *(uint8_t*)0x7fff001ff009 = 0x26;
    *(uint64_t*)0x7fff001ff008 = v9981;

    // 0x1424a02fd: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t520;
    *(uint8_t*)0x7fff001fed56 = t521;
    *(uint8_t*)0x7fff001fed55 = t522;
    *(uint8_t*)0x7fff001fed54 = t523;
    *(uint8_t*)0x7fff001fed53 = t524;
    *(uint8_t*)0x7fff001fed52 = t525;
    *(uint8_t*)0x7fff001fed51 = t526;
    *(uint64_t*)0x7fff001fed50 = v10095;

    // 0x1424a03b2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t527;
    *(uint8_t*)0x7fff001feda6 = t528;
    *(uint8_t*)0x7fff001feda5 = t529;
    *(uint8_t*)0x7fff001feda4 = t530;
    *(uint8_t*)0x7fff001feda3 = t531;
    *(uint8_t*)0x7fff001feda2 = t532;
    *(uint8_t*)0x7fff001feda1 = t533;
    *(uint64_t*)0x7fff001feda0 = v10343;

    // 0x1424a041d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t534;
    *(uint8_t*)0x7fff001fee16 = t535;
    *(uint8_t*)0x7fff001fee15 = t536;
    *(uint8_t*)0x7fff001fee14 = t537;
    *(uint8_t*)0x7fff001fee13 = t538;
    *(uint8_t*)0x7fff001fee12 = t539;
    *(uint8_t*)0x7fff001fee11 = t540;
    *(uint64_t*)0x7fff001fee10 = v10480;

    // 0x1424a0431: mov edx, esi
    *(bytes<0>*)<sym> = t541;

    // 0x1424a04e3: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t542;
    *(uint8_t*)0x7fff001fedc6 = t543;
    *(uint8_t*)0x7fff001fedc5 = t544;
    *(uint8_t*)0x7fff001fedc4 = t545;
    *(uint8_t*)0x7fff001fedc3 = t546;
    *(uint8_t*)0x7fff001fedc2 = t547;
    *(uint8_t*)0x7fff001fedc1 = t548;
    *(uint64_t*)0x7fff001fedc0 = v10774;

    // 0x1424a05cc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t549;
    *(uint8_t*)0x7fff001fedae = t550;
    *(uint8_t*)0x7fff001fedad = t551;
    *(uint8_t*)0x7fff001fedac = t552;
    *(uint8_t*)0x7fff001fedab = t553;
    *(uint8_t*)0x7fff001fedaa = t554;
    *(uint8_t*)0x7fff001feda9 = t555;
    *(uint64_t*)0x7fff001feda8 = v11032;

    // 0x1424a0696: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t556;
    *(uint8_t*)0x7fff001fee2e = t557;
    *(uint8_t*)0x7fff001fee2d = t558;
    *(uint8_t*)0x7fff001fee2c = t559;
    *(uint8_t*)0x7fff001fee2b = t560;
    *(uint8_t*)0x7fff001fee2a = t561;
    *(uint8_t*)0x7fff001fee29 = t562;
    *(uint64_t*)0x7fff001fee28 = v11222;

    // 0x1424a06c8: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t563;
    *(uint8_t*)0x7fff001fedbe = t564;
    *(uint8_t*)0x7fff001fedbd = t565;
    *(uint8_t*)0x7fff001fedbc = t566;
    *(uint8_t*)0x7fff001fedbb = t567;
    *(uint8_t*)0x7fff001fedba = t568;
    *(uint8_t*)0x7fff001fedb9 = t569;
    *(uint64_t*)0x7fff001fedb8 = v11311;

    // 0x1424a06dc: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11350;

    // 0x1424a06e9: mov eax, r10d
    *(bytes<0>*)<sym> = t570;

    // 0x1424a06f3: and eax, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x1424a06f5: lea edi, [r10 + rcx]
    *(bytes<0>*)<sym> = t572;

    // 0x1424a06f9: add eax, eax
    *(bytes<0>*)<sym> = t573;

    // 0x1424a06fe: sub edi, eax
    *(bytes<0>*)<sym> = t574;

    // 0x1424a0707: and ecx, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t575;

    // 0x1424a0716: and r8d, eax
    *(bytes<0>*)<sym> = t576;

    // 0x1424a0719: and edi, eax
    *(bytes<0>*)<sym> = t577;

    // 0x1424a072f: add eax, esi
    *(bytes<0>*)<sym> = t578;

    // 0x1424a0733: cmp dword ptr [rbp - 0xe4], r8d
    *(bytes<0>*)<sym> = t579;

    // 0x1424a0740: cmp edi, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x1424a0747: add eax, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x1424a074c: and r8d, r15d
    *(bytes<0>*)<sym> = t582;

    // 0x1424a074f: sub eax, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x1424a0751: sub eax, r11d
    *(bytes<0>*)<sym> = t584;

    // 0x1424a0754: and r15d, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1424a0765: and r10d, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t586;

    // 0x1424a0772: cmp dword ptr [rbp - 0xc8], r8d
    *(bytes<0>*)<sym> = t587;

    // 0x1424a077c: add esi, ebx
    *(bytes<0>*)<sym> = t588;

    // 0x1424a0780: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t589;

    // 0x1424a0789: and eax, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x1424a078b: or eax, edx
    *(bytes<0>*)<sym> = t591;

    // 0x1424a078f: cmp r15d, r8d
    *(bytes<0>*)<sym> = t592;

    // 0x1424a079d: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t593;
    *(uint8_t*)0x7fff001fee46 = t594;
    *(uint8_t*)0x7fff001fee45 = t595;
    *(uint8_t*)0x7fff001fee44 = t596;
    *(uint8_t*)0x7fff001fee43 = t597;
    *(uint8_t*)0x7fff001fee42 = t598;
    *(uint8_t*)0x7fff001fee41 = t599;
    *(uint64_t*)0x7fff001fee40 = v11678;

    // 0x1424a07a7: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t600;
    *(uint8_t*)0x7fff001fee4e = t601;
    *(uint8_t*)0x7fff001fee4d = t602;
    *(uint8_t*)0x7fff001fee4c = t603;
    *(uint8_t*)0x7fff001fee4b = t604;
    *(uint8_t*)0x7fff001fee4a = t605;
    *(uint8_t*)0x7fff001fee49 = t606;
    *(uint64_t*)0x7fff001fee48 = v11691;

    // 0x1424a07b2: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t607;
    *(uint8_t*)0x7fff001fee76 = t608;
    *(uint8_t*)0x7fff001fee75 = t609;
    *(uint8_t*)0x7fff001fee74 = t610;
    *(uint8_t*)0x7fff001fee73 = t611;
    *(uint8_t*)0x7fff001fee72 = t612;
    *(uint8_t*)0x7fff001fee71 = t613;
    *(uint64_t*)0x7fff001fee70 = v11704;

    // 0x1424a07bd: mov qword ptr [rsi + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t614;
    *(uint8_t*)0x7fff001fee8e = t615;
    *(uint8_t*)0x7fff001fee8d = t616;
    *(uint8_t*)0x7fff001fee8c = t617;
    *(uint8_t*)0x7fff001fee8b = t618;
    *(uint8_t*)0x7fff001fee8a = t619;
    *(uint8_t*)0x7fff001fee89 = t620;
    *(uint64_t*)0x7fff001fee88 = v11717;

    // 0x1424a07c8: mov qword ptr [rsi + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t621;
    *(uint8_t*)0x7fff001fef2e = t622;
    *(uint8_t*)0x7fff001fef2d = t623;
    *(uint8_t*)0x7fff001fef2c = t624;
    *(uint8_t*)0x7fff001fef2b = t625;
    *(uint8_t*)0x7fff001fef2a = t626;
    *(uint8_t*)0x7fff001fef29 = t627;
    *(uint64_t*)0x7fff001fef28 = v11730;

    // 0x1424a07d6: mov qword ptr [rsi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t628;
    *(uint8_t*)0x7fff001fef36 = t629;
    *(uint8_t*)0x7fff001fef35 = t630;
    *(uint8_t*)0x7fff001fef34 = t631;
    *(uint8_t*)0x7fff001fef33 = t632;
    *(uint8_t*)0x7fff001fef32 = t633;
    *(uint8_t*)0x7fff001fef31 = t634;
    *(uint64_t*)0x7fff001fef30 = v11743;

    // 0x1424a07e1: mov qword ptr [rsi + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t635;
    *(uint8_t*)0x7fff001fef3e = t636;
    *(uint8_t*)0x7fff001fef3d = t637;
    *(uint8_t*)0x7fff001fef3c = t638;
    *(uint8_t*)0x7fff001fef3b = t639;
    *(uint8_t*)0x7fff001fef3a = t640;
    *(uint8_t*)0x7fff001fef39 = t641;
    *(uint64_t*)0x7fff001fef38 = v11756;

    // 0x1424a07ec: mov qword ptr [rsi + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t642;
    *(uint8_t*)0x7fff001fef46 = t643;
    *(uint8_t*)0x7fff001fef45 = t644;
    *(uint8_t*)0x7fff001fef44 = t645;
    *(uint8_t*)0x7fff001fef43 = t646;
    *(uint8_t*)0x7fff001fef42 = t647;
    *(uint8_t*)0x7fff001fef41 = t648;
    *(uint64_t*)0x7fff001fef40 = v11769;

    // 0x1424a07fa: mov qword ptr [rsi + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t649;
    *(uint8_t*)0x7fff001fef66 = t650;
    *(uint8_t*)0x7fff001fef65 = t651;
    *(uint8_t*)0x7fff001fef64 = t652;
    *(uint8_t*)0x7fff001fef63 = t653;
    *(uint8_t*)0x7fff001fef62 = t654;
    *(uint8_t*)0x7fff001fef61 = t655;
    *(uint64_t*)0x7fff001fef60 = v11782;

    // 0x1424a0807: add ecx, r11d
    *(bytes<0>*)<sym> = t656;

    // 0x1424a080a: neg ecx
    *(bytes<0>*)<sym> = t657;

    // 0x1424a080e: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t658;

    // 0x1424a0818: and esi, r11d
    *(bytes<0>*)<sym> = t659;

    // 0x1424a081b: or esi, edx
    *(bytes<0>*)<sym> = t660;

    // 0x1424a081d: add esi, r10d
    *(bytes<0>*)<sym> = t661;

    // 0x1424a0820: add r14d, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t662;

    // 0x1424a0827: add r14d, eax
    *(bytes<0>*)<sym> = t663;

    // 0x1424a082a: sub r14d, esi
    *(bytes<0>*)<sym> = t664;

    // 0x1424a0875: mov qword ptr [r8 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t665;
    *(uint8_t*)0x7fff001fef96 = t666;
    *(uint8_t*)0x7fff001fef95 = t667;
    *(uint8_t*)0x7fff001fef94 = t668;
    *(uint8_t*)0x7fff001fef93 = t669;
    *(uint8_t*)0x7fff001fef92 = t670;
    *(uint8_t*)0x7fff001fef91 = t671;
    *(uint64_t*)0x7fff001fef90 = v11984;

    // 0x1424a08eb: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12099;

    // 0x1424a0931: mov qword ptr [rdi + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t672;
    *(uint8_t*)0x7fff001fefb6 = t673;
    *(uint8_t*)0x7fff001fefb5 = t674;
    *(uint8_t*)0x7fff001fefb4 = t675;
    *(uint8_t*)0x7fff001fefb3 = t676;
    *(uint8_t*)0x7fff001fefb2 = t677;
    *(uint8_t*)0x7fff001fefb1 = t678;
    *(uint64_t*)0x7fff001fefb0 = v12188;

    // 0x1424a09d4: mov qword ptr [rdi + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0xc8;
    *(uint8_t*)0x7fff001fefde = 0xb4;
    *(uint8_t*)0x7fff001fefdd = 0x5d;
    *(uint8_t*)0x7fff001fefdc = 0xbc;
    *(uint8_t*)0x7fff001fefdb = 0x82;
    *(uint8_t*)0x7fff001fefda = 0x7;
    *(uint8_t*)0x7fff001fefd9 = 0x81;
    *(uint64_t*)0x7fff001fefd8 = v12345;

    // 0x14048d041: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x14048d046;

    // 0x14048d04e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x14048d052;

    // 0x9831cae27ba3261c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t679;
    *(uint8_t*)0x9831cae27ba3261c = t679;

    // 0x9831cae27ba3261e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t680;
    *(uint8_t*)0x9831cae27ba3261c = t680;

    // 0x9831cae27ba32620: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t681;
    *(uint8_t*)0x9831cae27ba3261c = t681;

    // 0x9831cae27ba32622: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t682;
    *(uint8_t*)0x9831cae27ba3261c = t682;

    // 0x9831cae27ba32624: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t683;
    *(uint8_t*)0x9831cae27ba3261c = t683;

    // 0x9831cae27ba32626: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t684;
    *(uint8_t*)0x9831cae27ba3261c = t684;

    // 0x9831cae27ba32628: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t685;
    *(uint8_t*)0x9831cae27ba3261c = t685;

    // 0x9831cae27ba3262a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t686;
    *(uint8_t*)0x9831cae27ba3261c = t686;

    // 0x9831cae27ba3262c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t687;
    *(uint8_t*)0x9831cae27ba3261c = t687;

    // 0x9831cae27ba3262e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t688;
    *(uint8_t*)0x9831cae27ba3261c = t688;

    // 0x9831cae27ba32630: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t689;
    *(uint8_t*)0x9831cae27ba3261c = t689;

    // 0x9831cae27ba32632: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t690;
    *(uint8_t*)0x9831cae27ba3261c = t690;

    // 0x9831cae27ba32634: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t691;
    *(uint8_t*)0x9831cae27ba3261c = t691;

    // 0x9831cae27ba32636: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t692;
    *(uint8_t*)0x9831cae27ba3261c = t692;

    // 0x9831cae27ba32638: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t693;
    *(uint8_t*)0x9831cae27ba3261c = t693;

    // 0x9831cae27ba3263a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t694;
    *(uint8_t*)0x9831cae27ba3261c = t694;

    // 0x9831cae27ba3263c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t695;
    *(uint8_t*)0x9831cae27ba3261c = t695;

    // 0x9831cae27ba3263e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t696;
    *(uint8_t*)0x9831cae27ba3261c = t696;

    // 0x9831cae27ba32640: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t697;
    *(uint8_t*)0x9831cae27ba3261c = t697;

    // 0x9831cae27ba32642: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t698;
    *(uint8_t*)0x9831cae27ba3261c = t698;

    // 0x9831cae27ba32644: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t699;
    *(uint8_t*)0x9831cae27ba3261c = t699;

    // 0x9831cae27ba32646: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t700;
    *(uint8_t*)0x9831cae27ba3261c = t700;

    // 0x9831cae27ba32648: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t701;
    *(uint8_t*)0x9831cae27ba3261c = t701;

    // 0x9831cae27ba3264a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t702;
    *(uint8_t*)0x9831cae27ba3261c = t702;

    // 0x9831cae27ba3264c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t703;
    *(uint8_t*)0x9831cae27ba3261c = t703;

    // 0x9831cae27ba3264e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t704;
    *(uint8_t*)0x9831cae27ba3261c = t704;

    // 0x9831cae27ba32650: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t705;
    *(uint8_t*)0x9831cae27ba3261c = t705;

    // 0x9831cae27ba32652: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t706;
    *(uint8_t*)0x9831cae27ba3261c = t706;

    // 0x9831cae27ba32654: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t707;
    *(uint8_t*)0x9831cae27ba3261c = t707;

    // 0x9831cae27ba32656: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t708;
    *(uint8_t*)0x9831cae27ba3261c = t708;

    // 0x9831cae27ba32658: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t709;
    *(uint8_t*)0x9831cae27ba3261c = t709;

    // 0x9831cae27ba3265a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t710;
    *(uint8_t*)0x9831cae27ba3261c = t710;

    // 0x9831cae27ba3265c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t711;
    *(uint8_t*)0x9831cae27ba3261c = t711;

    // 0x9831cae27ba3265e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t712;
    *(uint8_t*)0x9831cae27ba3261c = t712;

    // 0x9831cae27ba32660: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t713;
    *(uint8_t*)0x9831cae27ba3261c = t713;

    // 0x9831cae27ba32662: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t714;
    *(uint8_t*)0x9831cae27ba3261c = t714;

    // 0x9831cae27ba32664: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t715;
    *(uint8_t*)0x9831cae27ba3261c = t715;

    // 0x9831cae27ba32666: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t716;
    *(uint8_t*)0x9831cae27ba3261c = t716;

    // 0x9831cae27ba32668: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t717;
    *(uint8_t*)0x9831cae27ba3261c = t717;

    // 0x9831cae27ba3266a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t718;
    *(uint8_t*)0x9831cae27ba3261c = t718;

    // 0x9831cae27ba3266c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t719;
    *(uint8_t*)0x9831cae27ba3261c = t719;
```
