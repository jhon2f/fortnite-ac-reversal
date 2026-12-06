# Devirtualized pseudocode — chain driver_14045f822

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045f822` |
| seed | `0x63c1c87d850837a8` |
| insns_emulated | `3114` |
| expected_insns | `3053` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14041e855` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2736 |
| raw mem_writes | 3017 |
| stmts after lifting | 5753 |
| constant-only writes before fold | 3782 |
| constant-only writes after fold  | 3782 |
| byte-stores coalesced | 300 |
| stmts killed by DCE | 2368 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff310
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v5696 * v4903)
    t2 = (v5698 - v5702)
    t3 = (v5712 + v5702)
    t4 = (v4903 * v5724)
    t5 = (v5734 - v5716)
    t6 = -(v5716)
    t7 = (v5736 - v5716)
    t8 = (v5983 - v5981)
    t9 = concat(extract<63:8>(v5960), 0x1)
   t10 = (v6138 * v6140)
   t11 = (v6142 - v5225)
   t12 = (v6140 - v5225)
   t13 = (v6160 - v6156)
   t14 = (v6258 + v5981)
   t15 = (v6673 + v6665)
   t16 = -(v6665)
   t17 = zext<?>(v8016)
   t18 = zext<?>(v8024)
   t19 = zext<?>(v8047)
   t20 = (v8055 >> 0x1e)
   t21 = zext<?>(v8077)
   t22 = zext<?>(v8080)
   t23 = concat(0x0, (((~(v8115) & ~(v8119)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v8147)
   t25 = zext<?>(v8158)
   t26 = zext<?>(v8167)
   t27 = (v8159 << 0x1e)
   t28 = (v8048 | v8175)
   t29 = (v8197 >> 0x3c)
   t30 = concat(extract<63:8>(v8168), (((~(v8217) & ~(v8221)) == 1) ? 0x1 : 0x0))
   t31 = concat(extract<63:8>(v8081), ((v8230 == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((((~(v8115) & ~(v8119)) == 1) ? 0x1 : 0x0) & ((v8230 == 1) ? 0x1 : 0x0)))
   t33 = concat(0x0, (((((~(v8115) & ~(v8119)) == 1) ? 0x1 : 0x0) & ((v8230 == 1) ? 0x1 : 0x0)) | (((~(v8217) & ~(v8221)) == 1) ? 0x1 : 0x0)))
   t34 = concat(extract<63:8>(v8168), 0x0)
   t35 = concat(extract<63:8>(v8281), (extract<7:0>(v8281) + (((((~(v8115) & ~(v8119)) == 1) ? 0x1 : 0x0) & ((v8230 == 1) ? 0x1 : 0x0)) | (((~(v8217) & ~(v8221)) == 1) ? 0x1 : 0x0))))
   t36 = (v8297 & v8182)
   t37 = zext<?>(v8307)
   t38 = (v8308 << 0x3c)
   t39 = (v8299 | v8310)
   t40 = (v8326 ^ v8324)
   t41 = (v8330 * v8324)
   t42 = (v8341 >> 0x3c)
   t43 = (v8350 >> 0x20)
   t44 = (v8352 >> (zext<64>(extract<7:0>(v8343)) & 0x3f))
   t45 = (v8368 ^ v8366)
   t46 = (v8370 * v8366)
   t47 = (v8381 >> 0x3c)
   t48 = (v8390 >> 0x20)
   t49 = (v8392 >> (zext<64>(extract<7:0>(v8383)) & 0x3f))
   t50 = (v8359 ^ v8337)
   t51 = (v8406 * v8324)
   t52 = (v8399 ^ v8377)
   t53 = (v8417 * v8366)
   t54 = (v8424 ^ v8413)
   t55 = (v8435 ^ v8428)
   t56 = (v8457 ^ v8444)
   t57 = (v8459 * v8444)
   t58 = (v8470 >> 0x3c)
   t59 = (v8479 >> 0x20)
   t60 = (v8481 >> (zext<64>(extract<7:0>(v8472)) & 0x3f))
   t61 = (v8488 ^ v8466)
   t62 = (v8495 * v8444)
   t63 = (v8502 ^ v8413)
   t64 = (v8524 ^ v8517)
   t65 = (v8526 | v8437)
   t66 = concat(0x0, ((v8545 == 1) ? 0x1 : 0x0))
   t67 = (v8551 ^ v8549)
   t68 = (v8553 * v8549)
   t69 = (v8564 >> 0x3c)
   t70 = (v8573 >> 0x20)
   t71 = (v8575 >> (zext<64>(extract<7:0>(v8566)) & 0x3f))
   t72 = (v8582 ^ v8560)
   t73 = (v8589 * v8549)
   t74 = (v8596 ^ v8413)
   t75 = concat(0x0, ((v8615 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v8621)
   t77 = (v7979 * v8622)
   t78 = (v8640 + v8004)
   t79 = (v8663 - v8656)
   t80 = (v8673 + v8665)
   t81 = (v9948 ^ v9944)
   t82 = (v9950 * v9944)
   t83 = (v9961 >> 0x3c)
   t84 = (v9970 >> 0x20)
   t85 = (v9972 >> (zext<64>(extract<7:0>(v9963)) & 0x3f))
   t86 = (v9988 ^ v9986)
   t87 = (v9990 * v9986)
   t88 = (v10001 >> 0x3c)
   t89 = (v10010 >> 0x20)
   t90 = (v10012 >> (zext<64>(extract<7:0>(v10003)) & 0x3f))
   t91 = (v9979 ^ v9957)
   t92 = (v10026 * v9944)
   t93 = (v10019 ^ v9997)
   t94 = (v10037 * v9986)
   t95 = (v10033 ^ v10044)
   t96 = (v10055 ^ v10048)
   t97 = (v10066 ^ v10064)
   t98 = (v10068 * v10064)
   t99 = (v10079 >> 0x3c)
  t100 = (v10088 >> 0x20)
  t101 = (v10090 >> (zext<64>(extract<7:0>(v10081)) & 0x3f))
  t102 = (v10097 ^ v10075)
  t103 = (v10104 * v10064)
  t104 = (v10111 ^ v10044)
  t105 = (v10122 ^ v10115)
  t106 = (v10124 | v10057)
  t107 = concat(0x0, ((v10143 == 1) ? 0x1 : 0x0))
  t108 = (v10155 ^ v10153)
  t109 = (v10157 * v10153)
  t110 = (v10168 >> 0x3c)
  t111 = (v10177 >> 0x20)
  t112 = (v10179 >> (zext<64>(extract<7:0>(v10170)) & 0x3f))
  t113 = (v10186 ^ v10164)
  t114 = (v10208 * v10153)
  t115 = (v10215 ^ v10044)
  t116 = concat(0x0, ((v10234 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v10368)
  t118 = (v10400 * v10369)
  t119 = (v10414 - v10408)
  t120 = (v10408 + v10790)
  t121 = (v10901 ^ v10899)
  t122 = (v10903 * v10899)
  t123 = (v10914 >> 0x3c)
  t124 = (v10923 >> 0x20)
  t125 = (v10925 >> (zext<64>(extract<7:0>(v10916)) & 0x3f))
  t126 = (v10932 ^ v10910)
  t127 = (v10939 * v10899)
  t128 = (v10946 ^ v10044)
  t129 = (v11051 + v11043)
  t130 = (v11492 ^ v11490)
  t131 = (v11494 * v11490)
  t132 = (v11505 >> 0x3c)
  t133 = (v11514 >> 0x20)
  t134 = (v11516 >> (zext<64>(extract<7:0>(v11507)) & 0x3f))
  t135 = (v11523 ^ v11501)
  t136 = (v11530 * v11490)
  t137 = (v11537 ^ v8413)
  t138 = (v11627 + v11619)
  t139 = (v11641 ^ v11637)
  t140 = (v11643 * v11637)
  t141 = (v11654 >> 0x3c)
  t142 = (v11663 >> 0x20)
  t143 = (v11665 >> (zext<64>(extract<7:0>(v11656)) & 0x3f))
  t144 = (v11672 ^ v11650)
  t145 = (v11688 ^ v11686)
  t146 = (v11690 * v11686)
  t147 = (v11701 >> 0x3c)
  t148 = (v11710 >> 0x20)
  t149 = (v11712 >> (zext<64>(extract<7:0>(v11703)) & 0x3f))
  t150 = (v11679 * v11637)
  t151 = (v11719 ^ v11697)
  t152 = (v11730 * v11686)
  t153 = (v11737 ^ v11726)
  t154 = (v11750 ^ v11748)
  t155 = (v11752 * v11748)
  t156 = (v11763 >> 0x3c)
  t157 = (v11772 >> 0x20)
  t158 = (v11774 >> (zext<64>(extract<7:0>(v11765)) & 0x3f))
  t159 = (v11788 ^ v11741)
  t160 = (v11781 ^ v11759)
  t161 = (v11797 * v11748)
  t162 = (v11804 ^ v11726)
  t163 = (v11815 ^ v11808)
  t164 = (v11817 | v11790)
  t165 = (v11833 ^ v11831)
  t166 = (v11835 * v11831)
  t167 = (v11846 >> 0x3c)
  t168 = (v11855 >> 0x20)
  t169 = (v11857 >> (zext<64>(extract<7:0>(v11848)) & 0x3f))
  t170 = (v11864 ^ v11842)
  t171 = (v11871 * v11831)
  t172 = (v11878 ^ v11726)
  t173 = (v11889 ^ v11882)
  t174 = (v11891 | v11824)
  t175 = concat(0x0, ((v11927 == 1) ? 0x1 : 0x0))
  t176 = (v11944 ^ v11942)
  t177 = (v11946 * v11942)
  t178 = (v11957 >> 0x3c)
  t179 = (v11966 >> 0x20)
  t180 = (v11968 >> (zext<64>(extract<7:0>(v11959)) & 0x3f))
  t181 = (v11975 ^ v11953)
  t182 = (v11982 * v11942)
  t183 = (v11989 ^ v11726)
  t184 = (v12024 + v11993)
  t185 = (v12106 + v12098)
  t186 = (v12201 * v12197)
  t187 = (v12193 + v12203)
  t188 = (v12221 * v12199)
  t189 = (v12249 * v12199)
  t190 = (v12255 * v12199)
  t191 = (v12282 + v7597)
  t192 = (v12298 + v10950)
  t193 = (v12300 + v12341)
  t194 = (v12637 - v12639)
  t195 = (v12726 * v12712)
  t196 = (v12925 * v12712)
  t197 = (v12927 * v12944)
  t198 = (v12980 + v12959)
  t199 = (v13004 + v12996)
  t200 = (v13343 + v12959)
  t201 = (v13387 + v13379)
  t202 = (v13495 + v13487)
  t203 = zext<?>(v13763)
  t204 = zext<?>(v13974)
  t205 = zext<?>(v14035)
  t206 = zext<?>(v14366)
  t207 = zext<?>(v14457)
  t208 = zext<?>(v16107)
  t209 = zext<?>(v16136)
  t210 = (v17834 * v17836)
  t211 = (v17885 - v17850)
  t212 = (v17875 - v17850)
  t213 = zext<?>(v17950)
  t214 = (v17951 - v17970)
  t215 = (v17984 * v17970)
  t216 = (v18247 - v18206)
  t217 = (v18257 + v18206)
  t218 = (v18509 * v18505)
  t219 = (v18523 + v18515)
  t220 = (v18537 * v18507)
  t221 = (v18543 * v18507)
  t222 = (v18554 + v18574)
  t223 = (v18590 | v18586)
  t224 = -(v18592)
  t225 = (v18588 + v18599)
  t226 = (v18607 + 0x1ffff)
  t227 = (v18588 + v18586)
  t228 = concat(0x0, ((v18634 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v18650)
  t230 = (v18609 & v18659)
  t231 = (v18651 << 0x23)
  t232 = (v18661 | v18668)
  t233 = (v18675 + v18511)
  t234 = (v18690 - v18574)
  t235 = (v18562 - v18574)
  t236 = extract<63:56>(v2048)
  t237 = extract<55:48>(v2048)
  t238 = extract<47:40>(v2048)
  t239 = extract<39:32>(v2048)
  t240 = extract<31:24>(v2048)
  t241 = extract<23:16>(v2048)
  t242 = extract<15:8>(v2048)
  t243 = extract<63:56>(v2050)
  t244 = extract<55:48>(v2050)
  t245 = extract<47:40>(v2050)
  t246 = extract<39:32>(v2050)
  t247 = extract<31:24>(v2050)
  t248 = extract<23:16>(v2050)
  t249 = extract<15:8>(v2050)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2058)
  t258 = extract<55:48>(v2058)
  t259 = extract<47:40>(v2058)
  t260 = extract<39:32>(v2058)
  t261 = extract<31:24>(v2058)
  t262 = extract<23:16>(v2058)
  t263 = extract<15:8>(v2058)
  t264 = extract<63:56>(v2056)
  t265 = extract<55:48>(v2056)
  t266 = extract<47:40>(v2056)
  t267 = extract<39:32>(v2056)
  t268 = extract<31:24>(v2056)
  t269 = extract<23:16>(v2056)
  t270 = extract<15:8>(v2056)
  t271 = extract<63:56>(v2051)
  t272 = extract<55:48>(v2051)
  t273 = extract<47:40>(v2051)
  t274 = extract<39:32>(v2051)
  t275 = extract<31:24>(v2051)
  t276 = extract<23:16>(v2051)
  t277 = extract<15:8>(v2051)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2055)
  t286 = extract<55:48>(v2055)
  t287 = extract<47:40>(v2055)
  t288 = extract<39:32>(v2055)
  t289 = extract<31:24>(v2055)
  t290 = extract<23:16>(v2055)
  t291 = extract<15:8>(v2055)
  t292 = extract<63:56>(v2057)
  t293 = extract<55:48>(v2057)
  t294 = extract<47:40>(v2057)
  t295 = extract<39:32>(v2057)
  t296 = extract<31:24>(v2057)
  t297 = extract<23:16>(v2057)
  t298 = extract<15:8>(v2057)
  t299 = extract<63:56>(v2403)
  t300 = extract<55:48>(v2403)
  t301 = extract<47:40>(v2403)
  t302 = extract<39:32>(v2403)
  t303 = extract<31:24>(v2403)
  t304 = extract<23:16>(v2403)
  t305 = extract<15:8>(v2403)
  t306 = extract<63:56>(v2059)
  t307 = extract<55:48>(v2059)
  t308 = extract<47:40>(v2059)
  t309 = extract<39:32>(v2059)
  t310 = extract<31:24>(v2059)
  t311 = extract<23:16>(v2059)
  t312 = extract<15:8>(v2059)
  t313 = extract<63:56>(v2049)
  t314 = extract<55:48>(v2049)
  t315 = extract<47:40>(v2049)
  t316 = extract<39:32>(v2049)
  t317 = extract<31:24>(v2049)
  t318 = extract<23:16>(v2049)
  t319 = extract<15:8>(v2049)
  t320 = extract<63:56>(v4905)
  t321 = extract<55:48>(v4905)
  t322 = extract<47:40>(v4905)
  t323 = extract<39:32>(v4905)
  t324 = extract<31:24>(v4905)
  t325 = extract<23:16>(v4905)
  t326 = extract<15:8>(v4905)
  t327 = extract<63:56>(v4918)
  t328 = extract<55:48>(v4918)
  t329 = extract<47:40>(v4918)
  t330 = extract<39:32>(v4918)
  t331 = extract<31:24>(v4918)
  t332 = extract<23:16>(v4918)
  t333 = extract<15:8>(v4918)
  t334 = extract<63:56>(v4931)
  t335 = extract<55:48>(v4931)
  t336 = extract<47:40>(v4931)
  t337 = extract<39:32>(v4931)
  t338 = extract<31:24>(v4931)
  t339 = extract<23:16>(v4931)
  t340 = extract<15:8>(v4931)
  t341 = extract<63:56>(v4944)
  t342 = extract<55:48>(v4944)
  t343 = extract<47:40>(v4944)
  t344 = extract<39:32>(v4944)
  t345 = extract<31:24>(v4944)
  t346 = extract<23:16>(v4944)
  t347 = extract<15:8>(v4944)
  t348 = extract<63:56>(v4957)
  t349 = extract<55:48>(v4957)
  t350 = extract<47:40>(v4957)
  t351 = extract<39:32>(v4957)
  t352 = extract<31:24>(v4957)
  t353 = extract<23:16>(v4957)
  t354 = extract<15:8>(v4957)
  t355 = extract<63:56>(v4970)
  t356 = extract<55:48>(v4970)
  t357 = extract<47:40>(v4970)
  t358 = extract<39:32>(v4970)
  t359 = extract<31:24>(v4970)
  t360 = extract<23:16>(v4970)
  t361 = extract<15:8>(v4970)
  t362 = extract<63:56>(v5960)
  t363 = extract<55:48>(v5960)
  t364 = extract<47:40>(v5960)
  t365 = extract<39:32>(v5960)
  t366 = extract<31:24>(v5960)
  t367 = extract<23:16>(v5960)
  t368 = extract<15:8>(v5960)
  t369 = extract<63:56>(v6168)
  t370 = extract<55:48>(v6168)
  t371 = extract<47:40>(v6168)
  t372 = extract<39:32>(v6168)
  t373 = extract<31:24>(v6168)
  t374 = extract<23:16>(v6168)
  t375 = extract<15:8>(v6168)
  t376 = extract<63:56>(v6262)
  t377 = extract<55:48>(v6262)
  t378 = extract<47:40>(v6262)
  t379 = extract<39:32>(v6262)
  t380 = extract<31:24>(v6262)
  t381 = extract<23:16>(v6262)
  t382 = extract<15:8>(v6262)
  t383 = extract<63:56>(v6609)
  t384 = extract<55:48>(v6609)
  t385 = extract<47:40>(v6609)
  t386 = extract<39:32>(v6609)
  t387 = extract<31:24>(v6609)
  t388 = extract<23:16>(v6609)
  t389 = extract<15:8>(v6609)
  t390 = extract<63:56>(v6644)
  t391 = extract<55:48>(v6644)
  t392 = extract<47:40>(v6644)
  t393 = extract<39:32>(v6644)
  t394 = extract<31:24>(v6644)
  t395 = extract<23:16>(v6644)
  t396 = extract<15:8>(v6644)
  t397 = extract<63:56>(v6725)
  t398 = extract<55:48>(v6725)
  t399 = extract<47:40>(v6725)
  t400 = extract<39:32>(v6725)
  t401 = extract<31:24>(v6725)
  t402 = extract<23:16>(v6725)
  t403 = extract<15:8>(v6725)
  t404 = extract<63:56>(v7107)
  t405 = extract<55:48>(v7107)
  t406 = extract<47:40>(v7107)
  t407 = extract<39:32>(v7107)
  t408 = extract<31:24>(v7107)
  t409 = extract<23:16>(v7107)
  t410 = extract<15:8>(v7107)
  t411 = extract<63:56>(v7504)
  t412 = extract<55:48>(v7504)
  t413 = extract<47:40>(v7504)
  t414 = extract<39:32>(v7504)
  t415 = extract<31:24>(v7504)
  t416 = extract<23:16>(v7504)
  t417 = extract<15:8>(v7504)
  t418 = extract<63:56>(v7517)
  t419 = extract<55:48>(v7517)
  t420 = extract<47:40>(v7517)
  t421 = extract<39:32>(v7517)
  t422 = extract<31:24>(v7517)
  t423 = extract<23:16>(v7517)
  t424 = extract<15:8>(v7517)
  t425 = extract<63:56>(v7543)
  t426 = extract<55:48>(v7543)
  t427 = extract<47:40>(v7543)
  t428 = extract<39:32>(v7543)
  t429 = extract<31:24>(v7543)
  t430 = extract<23:16>(v7543)
  t431 = extract<15:8>(v7543)
  t432 = extract<63:56>(v7556)
  t433 = extract<55:48>(v7556)
  t434 = extract<47:40>(v7556)
  t435 = extract<39:32>(v7556)
  t436 = extract<31:24>(v7556)
  t437 = extract<23:16>(v7556)
  t438 = extract<15:8>(v7556)
  t439 = extract<63:56>(v7584)
  t440 = extract<55:48>(v7584)
  t441 = extract<47:40>(v7584)
  t442 = extract<39:32>(v7584)
  t443 = extract<31:24>(v7584)
  t444 = extract<23:16>(v7584)
  t445 = extract<15:8>(v7584)
  t446 = extract<63:56>(v7597)
  t447 = extract<55:48>(v7597)
  t448 = extract<47:40>(v7597)
  t449 = extract<39:32>(v7597)
  t450 = extract<31:24>(v7597)
  t451 = extract<23:16>(v7597)
  t452 = extract<15:8>(v7597)
  t453 = extract<63:56>(v7612)
  t454 = extract<55:48>(v7612)
  t455 = extract<47:40>(v7612)
  t456 = extract<39:32>(v7612)
  t457 = extract<31:24>(v7612)
  t458 = extract<23:16>(v7612)
  t459 = extract<15:8>(v7612)
  t460 = extract<63:56>(v7625)
  t461 = extract<55:48>(v7625)
  t462 = extract<47:40>(v7625)
  t463 = extract<39:32>(v7625)
  t464 = extract<31:24>(v7625)
  t465 = extract<23:16>(v7625)
  t466 = extract<15:8>(v7625)
  t467 = extract<63:56>(v7638)
  t468 = extract<55:48>(v7638)
  t469 = extract<47:40>(v7638)
  t470 = extract<39:32>(v7638)
  t471 = extract<31:24>(v7638)
  t472 = extract<23:16>(v7638)
  t473 = extract<15:8>(v7638)
  t474 = (extract<31:0>(v7610) & 0x3fffffff)
  t475 = extract<31:0>(v8014)
  t476 = (v8024 & 0x3fffffff)
  t477 = extract<63:56>(v8014)
  t478 = extract<55:48>(v8014)
  t479 = extract<47:40>(v8014)
  t480 = extract<39:32>(v8014)
  t481 = extract<31:24>(v8014)
  t482 = extract<23:16>(v8014)
  t483 = extract<15:8>(v8014)
  t484 = extract<31:0>(v8070)
  t485 = (v8077 & 0x3fffffff)
  t486 = (v8016 - v8047)
  t487 = extract<31:0>(v8121)
  t488 = (extract<31:0>(v8070) + v8147)
  t489 = (0x3fffffff & v8158)
  t490 = (v8080 - v8167)
  t491 = (v8147 & 0x3fffffff)
  t492 = (extract<7:0>(v8281) + (((((~(v8115) & ~(v8119)) == 1) ? 0x1 : 0x0) & ((v8230 == 1) ? 0x1 : 0x0)) | (((~(v8217) & ~(v8221)) == 1) ? 0x1 : 0x0)))
  t493 = zext<?>(v8306)
  t494 = extract<63:56>(v8328)
  t495 = extract<55:48>(v8328)
  t496 = extract<47:40>(v8328)
  t497 = extract<39:32>(v8328)
  t498 = extract<31:24>(v8328)
  t499 = extract<23:16>(v8328)
  t500 = extract<15:8>(v8328)
  t501 = extract<63:56>(v8413)
  t502 = extract<55:48>(v8413)
  t503 = extract<47:40>(v8413)
  t504 = extract<39:32>(v8413)
  t505 = extract<31:24>(v8413)
  t506 = extract<23:16>(v8413)
  t507 = extract<15:8>(v8413)
  t508 = (v8600 - v8607)
  t509 = (extract<31:0>(v8619) & extract<31:0>(v8547))
  t510 = extract<63:56>(v8622)
  t511 = extract<55:48>(v8622)
  t512 = extract<47:40>(v8622)
  t513 = extract<39:32>(v8622)
  t514 = extract<31:24>(v8621)
  t515 = extract<23:16>(v8621)
  t516 = extract<15:8>(v8621)
  t517 = (v10219 - v10226)
  t518 = (extract<31:0>(v10366) & extract<31:0>(v10151))
  t519 = extract<63:56>(v10369)
  t520 = extract<55:48>(v10369)
  t521 = extract<47:40>(v10369)
  t522 = extract<39:32>(v10369)
  t523 = extract<31:24>(v10368)
  t524 = extract<23:16>(v10368)
  t525 = extract<15:8>(v10368)
  t526 = extract<31:24>(v10494)
  t527 = extract<23:16>(v10494)
  t528 = extract<15:8>(v10494)
  t529 = extract<31:0>(v10494)
  t530 = extract<63:56>(v10950)
  t531 = extract<55:48>(v10950)
  t532 = extract<47:40>(v10950)
  t533 = extract<39:32>(v10950)
  t534 = extract<31:24>(v10950)
  t535 = extract<23:16>(v10950)
  t536 = extract<15:8>(v10950)
  t537 = extract<63:56>(v12053)
  t538 = extract<55:48>(v12053)
  t539 = extract<47:40>(v12053)
  t540 = extract<39:32>(v12053)
  t541 = extract<31:24>(v12053)
  t542 = extract<23:16>(v12053)
  t543 = extract<15:8>(v12053)
  t544 = extract<63:56>(v12605)
  t545 = extract<55:48>(v12605)
  t546 = extract<47:40>(v12605)
  t547 = extract<39:32>(v12605)
  t548 = extract<31:24>(v12605)
  t549 = extract<23:16>(v12605)
  t550 = extract<15:8>(v12605)
  t551 = extract<63:56>(v12673)
  t552 = extract<55:48>(v12673)
  t553 = extract<47:40>(v12673)
  t554 = extract<39:32>(v12673)
  t555 = extract<31:24>(v12673)
  t556 = extract<23:16>(v12673)
  t557 = extract<15:8>(v12673)
  t558 = extract<63:56>(v12929)
  t559 = extract<55:48>(v12929)
  t560 = extract<47:40>(v12929)
  t561 = extract<39:32>(v12929)
  t562 = extract<31:24>(v12929)
  t563 = extract<23:16>(v12929)
  t564 = extract<15:8>(v12929)
  t565 = extract<63:56>(v12959)
  t566 = extract<55:48>(v12959)
  t567 = extract<47:40>(v12959)
  t568 = extract<39:32>(v12959)
  t569 = extract<31:24>(v12959)
  t570 = extract<23:16>(v12959)
  t571 = extract<15:8>(v12959)
  t572 = extract<63:56>(v13403)
  t573 = extract<55:48>(v13403)
  t574 = extract<47:40>(v13403)
  t575 = extract<39:32>(v13403)
  t576 = extract<31:24>(v13403)
  t577 = extract<23:16>(v13403)
  t578 = extract<15:8>(v13403)
  t579 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v13412, v13413, v13414, v13415, v13416, v13417, v13418, v13419)
  t580 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v6618, v6619, v6620, v6621, v6622, v6623, v6624, v6625)
  t581 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t582 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v12682, v12683, v12684, v12685, v12686, v12687, v12688, v12689)
  t583 = concat(v12627, v12628, v12629, v12630, v12631, v12632, v12633, v12634, v12616, v12617, v12618, v12619, v12620, v12621, v12622, v12623)
  t584 = extract<63:56>(v13673)
  t585 = extract<55:48>(v13673)
  t586 = extract<47:40>(v13673)
  t587 = extract<39:32>(v13673)
  t588 = extract<31:24>(v13673)
  t589 = extract<23:16>(v13673)
  t590 = extract<15:8>(v13673)
  t591 = extract<63:56>(v14607)
  t592 = extract<55:48>(v14607)
  t593 = extract<47:40>(v14607)
  t594 = extract<39:32>(v14607)
  t595 = extract<31:24>(v14607)
  t596 = extract<23:16>(v14607)
  t597 = extract<15:8>(v14607)
  t598 = extract<63:56>(v14620)
  t599 = extract<55:48>(v14620)
  t600 = extract<47:40>(v14620)
  t601 = extract<39:32>(v14620)
  t602 = extract<31:24>(v14620)
  t603 = extract<23:16>(v14620)
  t604 = extract<15:8>(v14620)
  t605 = extract<63:56>(v14787)
  t606 = extract<55:48>(v14787)
  t607 = extract<47:40>(v14787)
  t608 = extract<39:32>(v14787)
  t609 = extract<31:24>(v14787)
  t610 = extract<23:16>(v14787)
  t611 = extract<15:8>(v14787)
  t612 = extract<63:56>(v14813)
  t613 = extract<55:48>(v14813)
  t614 = extract<47:40>(v14813)
  t615 = extract<39:32>(v14813)
  t616 = extract<31:24>(v14813)
  t617 = extract<23:16>(v14813)
  t618 = extract<15:8>(v14813)
  t619 = extract<63:56>(v14848)
  t620 = extract<55:48>(v14848)
  t621 = extract<47:40>(v14848)
  t622 = extract<39:32>(v14848)
  t623 = extract<31:24>(v14848)
  t624 = extract<23:16>(v14848)
  t625 = extract<15:8>(v14848)
  t626 = (extract<31:0>(v14620) * 0x90190fa9)
  t627 = extract<63:56>(v16108)
  t628 = extract<55:48>(v16108)
  t629 = extract<47:40>(v16108)
  t630 = extract<39:32>(v16108)
  t631 = extract<31:24>(v16107)
  t632 = extract<23:16>(v16107)
  t633 = extract<15:8>(v16107)
  t634 = (v16107 - 0x1)
  t635 = (v16107 >> 0x1d)
  t636 = extract<63:56>(v17962)
  t637 = extract<55:48>(v17962)
  t638 = extract<47:40>(v17962)
  t639 = extract<39:32>(v17962)
  t640 = extract<31:24>(v17962)
  t641 = extract<23:16>(v17962)
  t642 = extract<15:8>(v17962)
  t643 = extract<63:56>(v18010)
  t644 = extract<55:48>(v18010)
  t645 = extract<47:40>(v18010)
  t646 = extract<39:32>(v18010)
  t647 = extract<31:24>(v18010)
  t648 = extract<23:16>(v18010)
  t649 = extract<15:8>(v18010)
  t650 = extract<63:56>(v18261)
  t651 = extract<55:48>(v18261)
  t652 = extract<47:40>(v18261)
  t653 = extract<39:32>(v18261)
  t654 = extract<31:24>(v18261)
  t655 = extract<23:16>(v18261)
  t656 = extract<15:8>(v18261)
  t657 = (v18617 - v18586)
  t658 = (v18617 - v18609)
  t659 = (extract<31:0>(v18640) - zext<?>(v18644))
  t660 = extract<63:56>(v18740)
  t661 = extract<55:48>(v18740)
  t662 = extract<47:40>(v18740)
  t663 = extract<39:32>(v18740)
  t664 = extract<31:24>(v18740)
  t665 = extract<23:16>(v18740)
  t666 = extract<15:8>(v18740)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14297f905: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411e4117: mov rbp, rsp
    rbp = v2770;

    // 0x1411e4121: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1411e4129: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1411e4148: mov rax, r13
    rax = v2807;

    // 0x1411e4172: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1411e41b1: imul rax, rcx
    rax = v2827;

    // 0x1411e41cd: mov rsi, rdx
    rsi = v2964;

    // 0x1411e41d0: xor rsi, rax
    rsi = v2966;

    // 0x1411e41d7: mov rcx, rsi
    rcx = v2977;

    // 0x1411e41de: mov r10, rsi
    r10 = v2977;

    // 0x1411e41e5: shr r10, cl
    r10 = v2992;

    // 0x1411e41f2: mov rbx, rdx
    rbx = v2964;

    // 0x1411e41f5: xor rbx, r11
    rbx = v3006;

    // 0x1411e41fc: mov rcx, rbx
    rcx = v3017;

    // 0x1411e4203: mov r14, rbx
    r14 = v3017;

    // 0x1411e4242: mov rbx, r9
    rbx = v2792;

    // 0x1411e4276: mov r15, rdx
    r15 = v2964;

    // 0x1411e4279: xor r15, r10
    r15 = v3154;

    // 0x1411e4280: mov rcx, r15
    rcx = v3176;

    // 0x1411e4287: mov r9, r12
    r9 = v2673;

    // 0x1411e428e: mov r12, r15
    r12 = v3176;

    // 0x1411e42bd: or rcx, r11
    rcx = v3134;

    // 0x1411e42ce: xor rdx, r11
    rdx = v3281;

    // 0x1411e42d5: mov rcx, rdx
    rcx = v3290;

    // 0x1411e42dc: mov r12, rdx
    r12 = v3290;

    // 0x1411e4316: imul rsi, rcx
    rsi = v3097;

    // 0x1411e431a: mov r15, rcx
    r15 = v3371;

    // 0x1411e4344: mov r12, qword ptr [rbp - 0x38]
    r12 = v2895;

    // 0x1411e434c: sub rax, r10
    rax = v3430;

    // 0x1411e4358: add rdi, r10
    rdi = v3468;

    // 0x1411e4360: add rdi, rax
    rdi = v3476;

    // 0x1411e4395: mov rsi, qword ptr [r9 + 0xc0]
    rsi = v2390;

    // 0x1411e43bd: mov r13, qword ptr [rbp - 0x40]
    r13 = v2964;

    // 0x1411e43c1: mov r9, r13
    r9 = v3587;

    // 0x1411e43c4: xor r9, rsi
    r9 = v3585;

    // 0x1411e43cb: mov rcx, r9
    rcx = v3598;

    // 0x1411e43d2: mov r10, r9
    r10 = v3598;

    // 0x1411e43e0: add rdx, rax
    rdx = v3577;

    // 0x1411e43ee: mov r11, r10
    r11 = v3657;

    // 0x1411e43fb: mov r10, qword ptr [rbp - 0x98]
    r10 = v2865;

    // 0x1411e4402: mov r9, r10
    r9 = v3665;

    // 0x1411e4405: xor r9, rsi
    r9 = v3663;

    // 0x1411e440c: mov rcx, r9
    rcx = v3676;

    // 0x1411e4413: mov rax, r9
    rax = v3676;

    // 0x1411e4438: mov rsi, r10
    rsi = v3665;

    // 0x1411e443b: mov rbx, r10
    rbx = v3665;

    // 0x1411e443e: xor rsi, rdx
    rsi = v3734;

    // 0x1411e4445: mov rcx, rsi
    rcx = v3747;

    // 0x1411e444c: mov r10, rsi
    r10 = v3747;

    // 0x1411e4453: shr r10, cl
    r10 = v3762;

    // 0x1411e4477: mov rsi, rbx
    rsi = v3738;

    // 0x1411e447a: xor rsi, rdx
    rsi = v3803;

    // 0x1411e4481: mov rcx, rsi
    rcx = v3814;

    // 0x1411e4488: mov r10, rsi
    r10 = v3814;

    // 0x1411e44b6: imul rdx, r15
    rdx = v3872;

    // 0x1411e44cd: mov r10, rbx
    r10 = v3738;

    // 0x1411e44d0: xor r10, r9
    r10 = v3900;

    // 0x1411e44d7: mov rcx, r10
    rcx = v3911;

    // 0x1411e44de: mov r11, r10
    r11 = v3911;

    // 0x1411e4509: mov r8, rcx
    r8 = v3972;

    // 0x1411e451d: mov r9, rbx
    r9 = v3738;

    // 0x1411e4520: xor r9, rsi
    r9 = v3992;

    // 0x1411e4527: mov rcx, r9
    rcx = v4003;

    // 0x1411e452e: mov r11, r9
    r11 = v4003;

    // 0x1411e4546: mov rax, r11
    rax = v4043;

    // 0x1411e455d: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x1411e456f: mov r10, rcx
    r10 = v4087;

    // 0x1411e4572: mov rsi, rcx
    rsi = v4087;

    // 0x1411e457c: mov rcx, r10
    rcx = v4102;

    // 0x1411e4583: mov r9, r10
    r9 = v4102;

    // 0x1411e458d: add rbx, rdx
    rbx = v3880;

    // 0x1411e45a1: mov r10, rsi
    r10 = v4093;

    // 0x1411e45a4: mov rdi, rsi
    rdi = v4093;

    // 0x1411e45ae: mov rcx, r10
    rcx = v4163;

    // 0x1411e45b5: mov rax, r10
    rax = v4163;

    // 0x1411e45d6: mov rsi, rcx
    rsi = v4212;

    // 0x1411e45e7: mov r10, rdi
    r10 = v4154;

    // 0x1411e45f1: mov rcx, r10
    rcx = v4243;

    // 0x1411e45f8: mov rdx, r10
    rdx = v4243;

    // 0x1411e4616: mov r10, rdi
    r10 = v4154;

    // 0x1411e4619: mov r14, rdi
    r14 = v4154;

    // 0x1411e4627: mov rcx, r10
    rcx = v4314;

    // 0x1411e462e: mov r11, r10
    r11 = v4314;

    // 0x1411e4645: mov rdx, rcx
    rdx = v4345;

    // 0x1411e466a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2794;

    // 0x1411e4670: mov r8, r12
    r8 = v3438;

    // 0x1411e468e: mov r11, r10
    r11 = v4437;

    // 0x1411e4691: mov rcx, rdx
    rcx = v4352;

    // 0x1411e469f: mov rsi, rdx
    rsi = v4466;

    // 0x1411e46ac: mov r9, r14
    r9 = v4294;

    // 0x1411e46b6: mov rcx, r9
    rcx = v4481;

    // 0x1411e46bd: mov r10, r9
    r10 = v4481;

    // 0x1411e46e2: mov rdx, r10
    rdx = v4539;

    // 0x1411e46e8: sub rdx, r11
    rdx = v4559;

    // 0x1411e46eb: mov r14, r11
    r14 = v4441;

    // 0x1411e46f8: mov r10, r13
    r10 = v3587;

    // 0x1411e46fb: mov r9, r13
    r9 = v3587;

    // 0x1411e46fe: xor r9, r8
    r9 = v4577;

    // 0x1411e4705: mov rcx, r9
    rcx = v4590;

    // 0x1411e470c: mov rax, r9
    rax = v4590;

    // 0x1411e4734: mov r8, r13
    r8 = v3587;

    // 0x1411e4737: xor r8, rdx
    r8 = v4640;

    // 0x1411e473e: mov rcx, r8
    rcx = v4651;

    // 0x1411e4745: mov r9, r8
    r9 = v4651;

    // 0x1411e4770: mov r9, r13
    r9 = v3587;

    // 0x1411e4773: xor r9, r8
    r9 = v4707;

    // 0x1411e477a: mov rcx, r9
    rcx = v4718;

    // 0x1411e4781: mov r12, r9
    r12 = v4718;

    // 0x1411e47a6: mov rsi, rdi
    rsi = v4403;

    // 0x1411e47ad: mov r11, qword ptr [rbp - 0x10]
    r11 = v2852;

    // 0x1411e47bf: mov r12, r14
    r12 = v4575;

    // 0x1411e47d4: add rdi, rbx
    rdi = v4131;

    // 0x1411e47f9: or rcx, rdx
    rcx = v4700;

    // 0x1411e47fc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2673;

    // 0x1411e4800: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x1411e4807: mov r9, qword ptr [rdx + 8]
    r9 = v2048;

    // 0x1411e480b: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x1411e4816: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x1411e4821: mov rcx, qword ptr [rdx + 0x100]
    rcx = v2055;

    // 0x1411e482f: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x1411e483d: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x1411e484b: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x1411e4860: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2945;

    // 0x1411e487a: xor r13, rdx
    r13 = v5002;

    // 0x1411e4881: mov rcx, r13
    rcx = v5011;

    // 0x1411e4888: mov r14, r13
    r14 = v5011;

    // 0x1411e489c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3488;

    // 0x1411e48a0: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3631;

    // 0x1411e48d3: xor r10, rdx
    r10 = v5101;

    // 0x1411e48da: mov rcx, r10
    rcx = v5110;

    // 0x1411e48e1: mov rsi, r10
    rsi = v5110;

    // 0x1411e4900: mov rax, rsi
    rax = v5159;

    // 0x1411e4906: sub rax, r12
    rax = v5179;

    // 0x1411e4909: sub rax, r15
    rax = v5187;

    // 0x1411e490c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4866;

    // 0x1411e4913: sub rax, r10
    rax = v5195;

    // 0x1411e492d: mov r12, qword ptr [rbp - 0x80]
    r12 = v4154;

    // 0x1411e4931: mov rsi, r12
    rsi = v5225;

    // 0x1411e493b: mov rcx, rsi
    rcx = v5236;

    // 0x1411e4942: mov rdi, rsi
    rdi = v5236;

    // 0x1411e4956: mov rdx, r12
    rdx = v5225;

    // 0x1411e4960: mov rcx, rdx
    rcx = v5276;

    // 0x1411e4967: mov rax, rdx
    rax = v5276;

    // 0x1411e4999: mov rdx, r12
    rdx = v5225;

    // 0x1411e49a3: mov rcx, rdx
    rcx = v5354;

    // 0x1411e49aa: mov rsi, rdx
    rsi = v5354;

    // 0x1411e49d5: mov rsi, r12
    rsi = v5225;

    // 0x1411e49df: mov rcx, rsi
    rcx = v5421;

    // 0x1411e49e6: mov r13, rsi
    r13 = v5421;

    // 0x1411e4a1c: mov r8, rax
    r8 = v5499;

    // 0x1411e4a29: mov rdx, r12
    rdx = v5225;

    // 0x1411e4a33: mov rcx, rdx
    rcx = v5519;

    // 0x1411e4a3a: mov rsi, rdx
    rsi = v5519;

    // 0x1411e4a52: mov rax, rsi
    rax = v5559;

    // 0x1411e4a58: sub rax, qword ptr [rbp - 0xb0]
    rax = v5579;

    // 0x1411e4a5f: sub rax, r15
    rax = v5587;

    // 0x1411e4a62: sub rax, r10
    rax = v5595;

    // 0x1411e4a65: sub rax, r14
    rax = v5603;

    // 0x1411e4a79: add rbx, qword ptr [rbp - 0xb8]
    rbx = v5629;

    // 0x1411e4a80: add rbx, r10
    rbx = v5637;

    // 0x1411e4a83: add rbx, r14
    rbx = v5645;

    // 0x1411e4a97: add rax, rcx
    rax = v5663;

    // 0x1411e4a9a: mov r15, rax
    r15 = v5675;

    // 0x1411e4aab: imul rsi, r9
    rsi = t1;

    // 0x1411e4aaf: mov rax, qword ptr [rbp - 0xc0]
    rax = v4957;

    // 0x1411e4ab6: sub rsi, rax
    rsi = t2;

    // 0x1411e4ab9: imul rsi, qword ptr [rbp - 0x78]
    rsi = v5704;

    // 0x1411e4abe: add rsi, rax
    rsi = t3;

    // 0x1411e4acb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4987;

    // 0x1411e4acf: mov rcx, rdi
    rcx = v5726;

    // 0x1411e4ad6: mov rax, r9
    rax = v4903;

    // 0x1411e4ad9: imul r9, rdx
    r9 = t4;

    // 0x1411e4add: sub rax, rsi
    rax = t5;

    // 0x1411e4ae0: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3972;

    // 0x1411e4ae7: mov rdx, rbx
    rdx = v5748;

    // 0x1411e4aee: sub rdi, rsi
    rdi = t6;

    // 0x1411e4af1: sub rdi, rdx
    rdi = v5756;

    // 0x1411e4af4: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4409;

    // 0x1411e4aff: sub rcx, rsi
    rcx = t6;

    // 0x1411e4b02: sub rcx, rdx
    rcx = v5778;

    // 0x1411e4b05: sub rcx, rdi
    rcx = v5786;

    // 0x1411e4b08: sub r9, rsi
    r9 = t7;

    // 0x1411e4b0b: sub r9, rdx
    r9 = v5802;

    // 0x1411e4b0e: add rdx, rdi
    rdx = v5774;

    // 0x1411e4b11: sub r9, rdi
    r9 = v5810;

    // 0x1411e4b14: sub rax, rdx
    rax = v5740;

    // 0x1411e4b17: add rsi, rdx
    rsi = v5716;

    // 0x1411e4b22: sub rax, rcx
    rax = v5834;

    // 0x1411e4b25: sub r9, rcx
    r9 = v5826;

    // 0x1411e4b28: add rsi, rcx
    rsi = v5842;

    // 0x1411e4b2b: mov rcx, rax
    rcx = v5854;

    // 0x1411e4b2e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4793;

    // 0x1411e4b39: sub r9, rcx
    r9 = v5862;

    // 0x1411e4b3c: sub rax, rcx
    rax = v5854;

    // 0x1411e4b3f: add rsi, rcx
    rsi = v5870;

    // 0x1411e4b42: mov rcx, r11
    rcx = v5141;

    // 0x1411e4b4d: sub rax, r9
    rax = v5894;

    // 0x1411e4b50: add rsi, r9
    rsi = v5902;

    // 0x1411e4b53: mov rdx, r8
    rdx = v5506;

    // 0x1411e4b61: add rsi, rax
    rsi = v5935;

    // 0x1411e4b64: mov rax, qword ptr [rbp - 0x48]
    rax = v4385;

    // 0x1411e4b73: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4918;

    // 0x1411e4b7a: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4905;

    // 0x1411e4b81: sub r8, r11
    r8 = t8;

    // 0x1411e4b84: or rdx, rdi
    rdx = v5880;

    // 0x1411e4b8b: mov rdi, rcx
    rdi = v5910;

    // 0x1411e4b8e: or rdi, rdx
    rdi = v5993;

    // 0x1411e4b91: mov r13, rdi
    r13 = v6013;

    // 0x1411e4ba9: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x1411e4bb4: setne sil
    rsi = t9;

    // 0x1411e4bb8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4043;

    // 0x1411e4bd0: or sil, r9b
    rsi = t9;

    // 0x1411e4bd3: and sil, dil
    rsi = t9;

    // 0x1411e4bd6: mov rcx, rbx
    rcx = v5748;

    // 0x1411e4bd9: mov rdi, rbx
    rdi = v5748;

    // 0x1411e4bdc: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3252;

    // 0x1411e4be0: or rdi, rbx
    rdi = v6115;

    // 0x1411e4be3: or rbx, r14
    rbx = v5772;

    // 0x1411e4be6: or rbx, rcx
    rbx = v6111;

    // 0x1411e4bf3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4970;

    // 0x1411e4bf7: imul r15, rdx
    r15 = t10;

    // 0x1411e4bfb: sub r15, r12
    r15 = t11;

    // 0x1411e4bfe: mov rax, qword ptr [rbp - 0x78]
    rax = v3371;

    // 0x1411e4c02: imul r15, rax
    r15 = v6146;

    // 0x1411e4c06: sub rdx, r12
    rdx = t12;

    // 0x1411e4c09: sub rdx, r15
    rdx = t13;

    // 0x1411e4c1c: mov rdx, rcx
    rdx = v6111;

    // 0x1411e4c29: imul r12, rax
    r12 = v6208;

    // 0x1411e4c4d: or rcx, r13
    rcx = v6244;

    // 0x1411e4c50: imul rcx, r8
    rcx = v5985;

    // 0x1411e4c54: add rcx, r11
    rcx = t14;

    // 0x1411e4c57: mov r11, qword ptr [rbp - 0x20]
    r11 = v2673;

    // 0x1411e4c5f: sub r12, r9
    r12 = v6210;

    // 0x1411e4c73: mov r8, r14
    r8 = v5772;

    // 0x1411e4c7a: mov r9, qword ptr [rbp - 0x90]
    r9 = v4510;

    // 0x1411e4c81: or r8, r9
    r8 = v6318;

    // 0x1411e4c84: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5993;

    // 0x1411e4c88: or rcx, r8
    rcx = v6320;

    // 0x1411e4c8b: mov r14, qword ptr [rbp - 0x118]
    r14 = v3354;

    // 0x1411e4c92: or rdi, r14
    rdi = v6336;

    // 0x1411e4c95: mov rax, qword ptr [rbp - 0x120]
    rax = v3141;

    // 0x1411e4c9c: or rdi, rax
    rdi = v6345;

    // 0x1411e4c9f: or rdi, rcx
    rdi = v6329;

    // 0x1411e4ca2: mov r12, qword ptr [rbp - 0x28]
    r12 = v5141;

    // 0x1411e4ca6: or rdi, r12
    rdi = v6361;

    // 0x1411e4cc1: add rdi, rdx
    rdi = v6376;

    // 0x1411e4cd3: or r14, rax
    r14 = v6345;

    // 0x1411e4cd6: or r14, rbx
    r14 = v6131;

    // 0x1411e4ce7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2865;

    // 0x1411e4d00: mov rax, r14
    rax = v6425;

    // 0x1411e4d07: add rax, rdi
    rax = v6421;

    // 0x1411e4d1c: add rdx, r14
    rdx = v6445;

    // 0x1411e4d23: add rbx, r14
    rbx = v6445;

    // 0x1411e4d26: mov rdi, rdx
    rdi = v6455;

    // 0x1411e4d29: mov r14, r9
    r14 = v6318;

    // 0x1411e4d30: add rax, rdi
    rax = v6479;

    // 0x1411e4d33: sub rbx, rdi
    rbx = v6467;

    // 0x1411e4d36: sub rdx, rdi
    rdx = v6455;

    // 0x1411e4d39: mov rdi, rbx
    rdi = v6491;

    // 0x1411e4d3c: mov r11, qword ptr [rbp - 0x88]
    r11 = v4793;

    // 0x1411e4d47: add rax, rdi
    rax = v6511;

    // 0x1411e4d4a: sub rdx, rdi
    rdx = v6499;

    // 0x1411e4d4d: sub rbx, rdi
    rbx = v6491;

    // 0x1411e4d54: add rax, rdx
    rax = v6539;

    // 0x1411e4d57: sub rbx, rdx
    rbx = v6531;

    // 0x1411e4d5a: mov r12, qword ptr [rbp - 0xc8]
    r12 = v5506;

    // 0x1411e4d65: add rbx, rax
    rbx = v6543;

    // 0x1411e4d68: mov r9, qword ptr [rbp - 0x20]
    r9 = v2673;

    // 0x1411e4d73: mov rax, qword ptr [rbp - 0xf8]
    rax = v4931;

    // 0x1411e4d7a: sub rax, rcx
    rax = v6586;

    // 0x1411e4d7d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6013;

    // 0x1411e4d81: or rsi, rdx
    rsi = v6242;

    // 0x1411e4d84: imul rax, rsi
    rax = v6588;

    // 0x1411e4d88: add rax, rcx
    rax = v6605;

    // 0x1411e4d92: mov rax, qword ptr [rbp - 0x100]
    rax = v4944;

    // 0x1411e4d99: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4987;

    // 0x1411e4d9d: sub rax, rcx
    rax = v6628;

    // 0x1411e4da0: imul rax, rsi
    rax = v6632;

    // 0x1411e4da4: add rax, rcx
    rax = v6640;

    // 0x1411e4dae: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6187;

    // 0x1411e4db2: add r15, rsi
    r15 = v6156;

    // 0x1411e4db5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4154;

    // 0x1411e4db9: add rcx, r15
    rcx = t15;

    // 0x1411e4dbc: neg r15
    r15 = t16;

    // 0x1411e4dc3: mov rax, qword ptr [rbp - 0x18]
    rax = v6168;

    // 0x1411e4dc7: sub rax, rsi
    rax = v6695;

    // 0x1411e4dca: add rcx, r15
    rcx = v6675;

    // 0x1411e4dcd: sub rax, r15
    rax = v6697;

    // 0x1411e4dd4: add rax, rcx
    rax = v6705;

    // 0x1411e4dde: add r10, qword ptr [rbp - 0xa0]
    r10 = v3705;

    // 0x1411e4de5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4539;

    // 0x1411e4e00: lea rcx, [r10 + rax]
    rcx = v6744;

    // 0x1411e4e15: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5159;

    // 0x1411e4e1c: sub rsi, rax
    rsi = v6794;

    // 0x1411e4e1f: sub rsi, rdx
    rsi = v6802;

    // 0x1411e4e2f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5559;

    // 0x1411e4e36: sub rsi, rax
    rsi = v6830;

    // 0x1411e4e39: mov r10, qword ptr [rbp - 0x28]
    r10 = v5141;

    // 0x1411e4e41: sub rsi, rdx
    rsi = v6838;

    // 0x1411e4e44: sub rsi, rdi
    rsi = v6852;

    // 0x1411e4e58: add rcx, rdx
    rcx = v6878;

    // 0x1411e4e5b: add rcx, rdi
    rcx = v6886;

    // 0x1411e4e6f: add rdx, rax
    rdx = v6904;

    // 0x1411e4e79: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6283;

    // 0x1411e4e7d: sub rsi, r13
    rsi = v6935;

    // 0x1411e4e92: mov rax, qword ptr [rbp - 0x78]
    rax = v3371;

    // 0x1411e4ea0: imul rax, rdi
    rax = v6955;

    // 0x1411e4ea4: sub rsi, rdx
    rsi = v6937;

    // 0x1411e4eae: sub rsi, rdi
    rsi = v6961;

    // 0x1411e4eb8: sub rsi, rcx
    rsi = v6981;

    // 0x1411e4ed3: add rax, qword ptr [rbp - 0x68]
    rax = v7023;

    // 0x1411e4ed7: add rax, r13
    rax = v7031;

    // 0x1411e4eda: add rax, rdx
    rax = v7039;

    // 0x1411e4edd: add rax, rdi
    rax = v7047;

    // 0x1411e4ee0: add rax, rcx
    rax = v7055;

    // 0x1411e4ee3: add rax, rsi
    rax = v7063;

    // 0x1411e4ef7: mov r12, r9
    r12 = v6573;

    // 0x1411e4f01: pop rbp
    rbp = v2057;

    // 0x142619768: mov rbp, rsp
    rbp = v7112;

    // 0x142619772: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v6386;

    // 0x14261977a: mov r14, qword ptr [r12 + 0x198]
    r14 = v6916;

    // 0x1426197bc: mov r9, rdi
    r9 = v7192;

    // 0x1426197f8: imul r8, rcx
    r8 = v7167;

    // 0x1426197ff: mov rsi, r8
    rsi = v7284;

    // 0x142619829: mov r13, rax
    r13 = v7307;

    // 0x14261982c: mov rdi, rax
    rdi = v7307;

    // 0x14261985d: mov rax, rdi
    rax = v7340;

    // 0x142619881: mov r9, r8
    r9 = v7471;

    // 0x14261988b: mov rax, qword ptr [r12]
    rax = v5683;

    // 0x142619893: mov rax, qword ptr [r12 + 8]
    rax = v5960;

    // 0x14261989f: mov rax, qword ptr [r12 + 0x30]
    rax = v6262;

    // 0x1426198b7: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1426198c0: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1426198cf: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1426198de: mov r8, qword ptr [r12 + 0xf0]
    r8 = v6565;

    // 0x1426198e6: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1426198f5: mov rax, qword ptr [r12 + 0x100]
    rax = v6609;

    // 0x142619904: mov rdi, qword ptr [r12 + 0x120]
    rdi = v6644;

    // 0x14261990c: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14261991b: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14261992a: mov rax, qword ptr [r12 + 0x170]
    rax = v6725;

    // 0x142619960: or rcx, rax
    rcx = v7675;

    // 0x14261996c: mov rax, rsi
    rax = v7720;

    // 0x14261996f: mov r10, rsi
    r10 = v7720;

    // 0x142619979: mov rsi, rax
    rsi = v7739;

    // 0x142619980: mov rcx, rdx
    rcx = v7134;

    // 0x142619983: mov rax, rdx
    rax = v7134;

    // 0x1426199fc: mov rsi, rdx
    rsi = v7940;

    // 0x142619a2f: mov rax, rdx
    rax = v7959;

    // 0x142619a3a: mov rdx, rdi
    rdx = v7610;

    // 0x142619a3d: and edi, esi
    rdi = t17;

    // 0x142619a3f: mov ecx, edx
    rcx = t18;

    // 0x142619a41: sub ecx, r8d
    rcx = t18;

    // 0x142619a47: mov r12, r8
    r12 = v7582;

    // 0x142619a4d: and ecx, esi
    rcx = t19;

    // 0x142619a4f: mov r10, rdx
    r10 = v8014;

    // 0x142619a52: mov r14, rdx
    r14 = v8014;

    // 0x142619a5c: shr r10, 0x1e
    r10 = t20;

    // 0x142619a60: mov r9d, r10d
    r9 = t21;

    // 0x142619a63: and r9d, esi
    r9 = t22;

    // 0x142619a72: seta dl
    rdx = t23;

    // 0x142619a85: mov r11d, edx
    r11 = t24;

    // 0x142619a88: sub r11d, r8d
    r11 = t24;

    // 0x142619a8b: add r10d, r11d
    r10 = t25;

    // 0x142619a8e: and esi, r10d
    rsi = t26;

    // 0x142619a91: shl r10, 0x1e
    r10 = t27;

    // 0x142619a95: or rcx, r10
    rcx = t28;

    // 0x142619a9b: mov r10, r14
    r10 = v8057;

    // 0x142619a9e: shr r10, 0x3c
    r10 = t29;

    // 0x142619aa2: mov r14, r12
    r14 = v8037;

    // 0x142619aac: seta sil
    rsi = t30;

    // 0x142619ab7: sete r9b
    r9 = t31;

    // 0x142619abb: and dl, r9b
    rdx = t32;

    // 0x142619abe: or dl, sil
    rdx = t33;

    // 0x142619ac8: setne sil
    rsi = t34;

    // 0x142619ad9: sub r10b, dil
    r10 = v8199;

    // 0x142619adc: add r10b, dl
    r10 = t35;

    // 0x142619ae9: and rdi, rcx
    rdi = t36;

    // 0x142619aec: movzx ecx, r10b
    rcx = t37;

    // 0x142619af0: shl rcx, 0x3c
    rcx = t38;

    // 0x142619af4: or rdi, rcx
    rdi = t39;

    // 0x142619b01: mov rsi, rdi
    rsi = v8317;

    // 0x142619b04: mov r11, rdi
    r11 = v8317;

    // 0x142619b07: xor rsi, rdx
    rsi = t40;

    // 0x142619b0a: imul rsi, rdx
    rsi = t41;

    // 0x142619b0e: mov rcx, rsi
    rcx = v8337;

    // 0x142619b11: shr rcx, 0x3c
    rcx = t42;

    // 0x142619b15: mov r10, rsi
    r10 = v8337;

    // 0x142619b18: shr r10, 0x20
    r10 = t43;

    // 0x142619b1c: shr r10, cl
    r10 = t44;

    // 0x142619b29: mov r8, r11
    r8 = v8328;

    // 0x142619b2c: xor r8, rdi
    r8 = t45;

    // 0x142619b2f: imul r8, rdi
    r8 = t46;

    // 0x142619b33: mov rcx, r8
    rcx = v8377;

    // 0x142619b36: shr rcx, 0x3c
    rcx = t47;

    // 0x142619b3a: mov r9, r8
    r9 = v8377;

    // 0x142619b3d: shr r9, 0x20
    r9 = t48;

    // 0x142619b41: shr r9, cl
    r9 = t49;

    // 0x142619b44: xor r10, rsi
    r10 = t50;

    // 0x142619b47: imul r10, rdx
    r10 = t51;

    // 0x142619b4b: xor r9, r8
    r9 = t52;

    // 0x142619b4e: imul r9, rdi
    r9 = t53;

    // 0x142619b52: xor r9, r10
    r9 = t54;

    // 0x142619b5f: xor rsi, r9
    rsi = t55;

    // 0x142619b70: mov rdi, r11
    rdi = v8328;

    // 0x142619b73: xor rdi, rdx
    rdi = t56;

    // 0x142619b76: imul rdi, rdx
    rdi = t57;

    // 0x142619b7a: mov rcx, rdi
    rcx = v8466;

    // 0x142619b7d: shr rcx, 0x3c
    rcx = t58;

    // 0x142619b81: mov r8, rdi
    r8 = v8466;

    // 0x142619b84: shr r8, 0x20
    r8 = t59;

    // 0x142619b88: shr r8, cl
    r8 = t60;

    // 0x142619b8b: xor r8, rdi
    r8 = t61;

    // 0x142619b8e: imul r8, rdx
    r8 = t62;

    // 0x142619b99: xor r8, r10
    r8 = t63;

    // 0x142619ba6: xor rcx, r8
    rcx = t64;

    // 0x142619bab: or rcx, rsi
    rcx = t65;

    // 0x142619bae: sete dl
    rdx = t66;

    // 0x142619bbb: mov rdi, r11
    rdi = v8328;

    // 0x142619bbe: xor rdi, rsi
    rdi = t67;

    // 0x142619bc1: imul rdi, rsi
    rdi = t68;

    // 0x142619bc5: mov rcx, rdi
    rcx = v8560;

    // 0x142619bc8: shr rcx, 0x3c
    rcx = t69;

    // 0x142619bcc: mov r8, rdi
    r8 = v8560;

    // 0x142619bcf: shr r8, 0x20
    r8 = t70;

    // 0x142619bd3: shr r8, cl
    r8 = t71;

    // 0x142619bd6: xor r8, rdi
    r8 = t72;

    // 0x142619bd9: imul r8, rsi
    r8 = t73;

    // 0x142619bdd: xor r8, r10
    r8 = t74;

    // 0x142619bf2: sete cl
    rcx = t75;

    // 0x142619bf5: and ecx, edx
    rcx = t76;

    // 0x142619bfb: imul rbx, rcx
    rbx = t77;

    // 0x142619bff: add rbx, rax
    rbx = t78;

    // 0x142619c0c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7136;

    // 0x142619c13: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7612;

    // 0x142619c1a: sub rcx, rax
    rcx = t79;

    // 0x142619c27: add rdx, rcx
    rdx = t80;

    // 0x142619c2a: mov r9, qword ptr [rbp - 8]
    r9 = v7224;

    // 0x142619c49: sub rcx, rdx
    rcx = v8706;

    // 0x142619c59: add rdx, rax
    rdx = v8656;

    // 0x142619c69: mov rax, qword ptr [rbp - 0x60]
    rax = v7192;

    // 0x142619c71: add rcx, rsi
    rcx = v8752;

    // 0x142619c7b: sub rbx, qword ptr [rbp - 0x10]
    rbx = v8644;

    // 0x142619c8a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7307;

    // 0x142619cbc: mov r10, qword ptr [rbp - 0x30]
    r10 = v7421;

    // 0x142619ce8: mov rax, rsi
    rax = v8908;

    // 0x142619d11: mov rdx, rax
    rdx = v8963;

    // 0x142619d3b: mov rax, rsi
    rax = v8908;

    // 0x142619d64: mov rdx, rax
    rdx = v9097;

    // 0x142619d8e: mov rax, rsi
    rax = v8908;

    // 0x142619d9f: mov rdx, r8
    rdx = v8798;

    // 0x142619dcd: mov r8, r12
    r8 = v8881;

    // 0x142619ddd: mov rax, rsi
    rax = v8908;

    // 0x142619df5: mov rdi, rdx
    rdi = v9203;

    // 0x142619e23: mov rax, rsi
    rax = v8908;

    // 0x142619e63: mov rbx, r8
    rbx = v9280;

    // 0x142619e69: mov rax, rsi
    rax = v8908;

    // 0x142619e92: mov rdx, rax
    rdx = v9592;

    // 0x142619eb5: mov rcx, rsi
    rcx = v8908;

    // 0x142619eb8: mov rdx, rsi
    rdx = v8908;

    // 0x142619ee6: mov rdx, r10
    rdx = v8862;

    // 0x142619ef6: mov rdx, rcx
    rdx = v9662;

    // 0x142619ef9: mov rdi, rcx
    rdi = v9662;

    // 0x142619f07: mov rax, qword ptr [rbp - 0xc8]
    rax = v7805;

    // 0x142619f21: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7820;

    // 0x142619f2b: mov r9, qword ptr [rbp - 0x20]
    r9 = v7777;

    // 0x142619f42: mov rax, qword ptr [rbp - 0x108]
    rax = v7759;

    // 0x142619f49: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7739;

    // 0x142619f59: mov rcx, rdi
    rcx = v9776;

    // 0x142619f5f: imul rcx, qword ptr [rbp - 0x48]
    rcx = v9887;

    // 0x142619f6b: mov rcx, r9
    rcx = v9830;

    // 0x142619f77: mov rdi, rcx
    rdi = v9935;

    // 0x142619f84: mov r10, qword ptr [rbp - 0x28]
    r10 = v7543;

    // 0x142619f88: mov rax, r10
    rax = v9946;

    // 0x142619f8b: xor rax, r13
    rax = t81;

    // 0x142619f8e: imul rax, r13
    rax = t82;

    // 0x142619f92: mov rcx, rax
    rcx = v9957;

    // 0x142619f95: shr rcx, 0x3c
    rcx = t83;

    // 0x142619f99: mov rdx, rax
    rdx = v9957;

    // 0x142619f9c: shr rdx, 0x20
    rdx = t84;

    // 0x142619fa0: shr rdx, cl
    rdx = t85;

    // 0x142619fad: mov rbx, r10
    rbx = v9946;

    // 0x142619fb0: xor rbx, r9
    rbx = t86;

    // 0x142619fb3: imul rbx, r9
    rbx = t87;

    // 0x142619fb7: mov rcx, rbx
    rcx = v9997;

    // 0x142619fba: shr rcx, 0x3c
    rcx = t88;

    // 0x142619fbe: mov r14, rbx
    r14 = v9997;

    // 0x142619fc1: shr r14, 0x20
    r14 = t89;

    // 0x142619fc5: shr r14, cl
    r14 = t90;

    // 0x142619fc8: xor rdx, rax
    rdx = t91;

    // 0x142619fcb: imul rdx, r13
    rdx = t92;

    // 0x142619fcf: xor r14, rbx
    r14 = t93;

    // 0x142619fd2: imul r14, r9
    r14 = t94;

    // 0x142619fd6: xor rdx, r14
    rdx = t95;

    // 0x142619fe3: xor rax, rdx
    rax = t96;

    // 0x142619ff0: mov r9, r10
    r9 = v9946;

    // 0x142619ff3: xor r9, rdx
    r9 = t97;

    // 0x142619ff6: imul r9, rdx
    r9 = t98;

    // 0x142619ffa: mov rcx, r9
    rcx = v10075;

    // 0x142619ffd: shr rcx, 0x3c
    rcx = t99;

    // 0x14261a001: mov rbx, r9
    rbx = v10075;

    // 0x14261a004: shr rbx, 0x20
    rbx = t100;

    // 0x14261a008: shr rbx, cl
    rbx = t101;

    // 0x14261a00b: xor rbx, r9
    rbx = t102;

    // 0x14261a00e: imul rbx, rdx
    rbx = t103;

    // 0x14261a012: xor rbx, r14
    rbx = t104;

    // 0x14261a01f: xor rcx, rbx
    rcx = t105;

    // 0x14261a024: or rcx, rax
    rcx = t106;

    // 0x14261a027: mov rax, qword ptr [rbp - 0x10]
    rax = v7987;

    // 0x14261a02b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7478;

    // 0x14261a032: lea rax, [rax + rcx]
    rax = v10147;

    // 0x14261a036: sete dl
    rdx = t107;

    // 0x14261a043: mov rbx, r10
    rbx = v9946;

    // 0x14261a046: xor rbx, r9
    rbx = t108;

    // 0x14261a049: imul rbx, r9
    rbx = t109;

    // 0x14261a04d: mov rcx, rbx
    rcx = v10164;

    // 0x14261a050: shr rcx, 0x3c
    rcx = t110;

    // 0x14261a054: mov r13, rbx
    r13 = v10164;

    // 0x14261a057: shr r13, 0x20
    r13 = t111;

    // 0x14261a05b: shr r13, cl
    r13 = t112;

    // 0x14261a05e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8756;

    // 0x14261a065: mov r10, qword ptr [rbp - 0xa8]
    r10 = v8783;

    // 0x14261a070: xor r13, rbx
    r13 = t113;

    // 0x14261a073: imul r13, r9
    r13 = t114;

    // 0x14261a077: xor r13, r14
    r13 = t115;

    // 0x14261a087: mov rax, qword ptr [rbp - 0xa0]
    rax = v8890;

    // 0x14261a08e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8920;

    // 0x14261a0a0: mov rax, qword ptr [rbp - 0x170]
    rax = v9026;

    // 0x14261a0a7: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9054;

    // 0x14261a0b9: mov rax, qword ptr [rbp - 0x160]
    rax = v9160;

    // 0x14261a0c0: mov rcx, qword ptr [rbp - 0x158]
    rcx = v9188;

    // 0x14261a0d2: mov rax, qword ptr [rbp - 0x150]
    rax = v9289;

    // 0x14261a0d9: mov rcx, qword ptr [rbp - 0x148]
    rcx = v9317;

    // 0x14261a0eb: mov rax, qword ptr [rbp - 0x140]
    rax = v9433;

    // 0x14261a0fd: mov rax, qword ptr [rbp - 0x138]
    rax = v9549;

    // 0x14261a10f: mov rax, qword ptr [rbp - 0x130]
    rax = v9674;

    // 0x14261a121: mov rax, qword ptr [rbp - 0x18]
    rax = v9786;

    // 0x14261a132: sete al
    rax = t116;

    // 0x14261a135: and eax, edx
    rax = t117;

    // 0x14261a149: imul r10, rax
    r10 = t118;

    // 0x14261a157: sub r13, r10
    r13 = t119;

    // 0x14261a15a: imul r13, qword ptr [rbp - 0x48]
    r13 = v10422;

    // 0x14261a15f: mov r12, qword ptr [rbp - 0x78]
    r12 = v7136;

    // 0x14261a16a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7653;

    // 0x14261a182: mov rsi, qword ptr [rbp - 0x118]
    rsi = v7625;

    // 0x14261a189: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9895;

    // 0x14261a1a0: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v7307;

    // 0x14261a1a7: mov rsi, rbx
    rsi = v10521;

    // 0x14261a1b1: mov rcx, rsi
    rcx = v10532;

    // 0x14261a1b8: mov r8, rsi
    r8 = v10532;

    // 0x14261a1bf: shr r8, cl
    r8 = v10547;

    // 0x14261a1cf: mov r11, rbx
    r11 = v10521;

    // 0x14261a1d9: mov rcx, r11
    rcx = v10579;

    // 0x14261a1e0: mov rsi, r11
    rsi = v10579;

    // 0x14261a202: mov r11, rbx
    r11 = v10521;

    // 0x14261a205: mov r15, rbx
    r15 = v10521;

    // 0x14261a20f: mov rcx, r11
    rcx = v10643;

    // 0x14261a216: mov rbx, r11
    rbx = v10643;

    // 0x14261a24e: mov r11, r15
    r11 = v10634;

    // 0x14261a258: mov rcx, r11
    rcx = v10720;

    // 0x14261a25f: mov rbx, r11
    rbx = v10720;

    // 0x14261a286: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9942;

    // 0x14261a28a: lea r9, [r10 + rcx]
    r9 = t120;

    // 0x14261a29c: mov rbx, r15
    rbx = v10634;

    // 0x14261a2a6: mov rcx, rbx
    rcx = v10807;

    // 0x14261a2ad: mov r15, rbx
    r15 = v10807;

    // 0x14261a2b4: shr r15, cl
    r15 = v10822;

    // 0x14261a2c6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7284;

    // 0x14261a2fc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7543;

    // 0x14261a300: xor rdx, rax
    rdx = t121;

    // 0x14261a303: imul rdx, rax
    rdx = t122;

    // 0x14261a307: mov rcx, rdx
    rcx = v10910;

    // 0x14261a30a: shr rcx, 0x3c
    rcx = t123;

    // 0x14261a30e: mov rsi, rdx
    rsi = v10910;

    // 0x14261a311: shr rsi, 0x20
    rsi = t124;

    // 0x14261a315: shr rsi, cl
    rsi = t125;

    // 0x14261a318: xor rsi, rdx
    rsi = t126;

    // 0x14261a31b: imul rsi, rax
    rsi = t127;

    // 0x14261a31f: xor rsi, r14
    rsi = t128;

    // 0x14261a32c: mov r14, qword ptr [rbp - 8]
    r14 = v7224;

    // 0x14261a341: sub rdx, r13
    rdx = v10990;

    // 0x14261a34f: mov rax, qword ptr [rbp - 0x80]
    rax = v7491;

    // 0x14261a353: add rax, r13
    rax = v11012;

    // 0x14261a35a: add r13, rdx
    r13 = v11008;

    // 0x14261a35d: mov rax, rsi
    rax = v10950;

    // 0x14261a360: sub rax, r13
    rax = v11041;

    // 0x14261a36d: add rcx, rax
    rcx = t129;

    // 0x14261a370: mov r11, rcx
    r11 = v11053;

    // 0x14261a37d: mov r10, qword ptr [rbp - 0x50]
    r10 = v7582;

    // 0x14261a381: mov rax, r10
    rax = v11065;

    // 0x14261a384: xor rax, rdi
    rax = v11063;

    // 0x14261a38b: mov rcx, rax
    rcx = v11076;

    // 0x14261a392: mov rsi, rax
    rsi = v11076;

    // 0x14261a3a9: mov r9, r10
    r9 = v11065;

    // 0x14261a3ac: xor r9, r8
    r9 = v11112;

    // 0x14261a3b3: mov rcx, r9
    rcx = v11123;

    // 0x14261a3ba: mov rax, r9
    rax = v11123;

    // 0x14261a3dc: mov r8, r10
    r8 = v11065;

    // 0x14261a3df: xor r8, rdi
    r8 = v11174;

    // 0x14261a3e6: mov rcx, r8
    rcx = v11185;

    // 0x14261a3ed: mov r9, r8
    r9 = v11185;

    // 0x14261a41b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10369;

    // 0x14261a426: mov r9, r11
    r9 = v11061;

    // 0x14261a441: mov rdi, r10
    rdi = v11065;

    // 0x14261a444: xor rdi, rsi
    rdi = v11296;

    // 0x14261a44b: mov rcx, rdi
    rcx = v11307;

    // 0x14261a452: mov r8, rdi
    r8 = v11307;

    // 0x14261a463: mov rsi, r14
    rsi = v10970;

    // 0x14261a47f: mov rbx, rdi
    rbx = v11380;

    // 0x14261a490: mov r8, r10
    r8 = v11065;

    // 0x14261a493: xor r8, rdi
    r8 = v11386;

    // 0x14261a49a: mov rcx, r8
    rcx = v11397;

    // 0x14261a4a1: mov r11, r8
    r11 = v11397;

    // 0x14261a4be: add r13, r9
    r13 = v11272;

    // 0x14261a4c1: mov rax, r11
    rax = v11455;

    // 0x14261a4c4: sub rax, r13
    rax = v11470;

    // 0x14261a4de: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8328;

    // 0x14261a4e2: xor rsi, rax
    rsi = t130;

    // 0x14261a4e5: imul rsi, rax
    rsi = t131;

    // 0x14261a4e9: mov rcx, rsi
    rcx = v11501;

    // 0x14261a4ec: shr rcx, 0x3c
    rcx = t132;

    // 0x14261a4f0: mov rdi, rsi
    rdi = v11501;

    // 0x14261a4f3: shr rdi, 0x20
    rdi = t133;

    // 0x14261a4f7: shr rdi, cl
    rdi = t134;

    // 0x14261a4fa: xor rdi, rsi
    rdi = t135;

    // 0x14261a4fd: imul rdi, rax
    rdi = t136;

    // 0x14261a501: xor rdi, qword ptr [rbp - 0x98]
    rdi = t137;

    // 0x14261a508: mov rcx, r8
    rcx = v11482;

    // 0x14261a516: mov r8, qword ptr [rbp - 0x60]
    r8 = v7192;

    // 0x14261a51d: add rcx, r13
    rcx = v11462;

    // 0x14261a52a: sub r14, rcx
    r14 = v11584;

    // 0x14261a538: add rcx, r14
    rcx = v11607;

    // 0x14261a53b: sub rdi, rcx
    rdi = v11541;

    // 0x14261a548: add rsi, rdi
    rsi = t138;

    // 0x14261a555: mov r12, qword ptr [rbp - 0xf8]
    r12 = v7556;

    // 0x14261a55c: mov r9, r12
    r9 = v11639;

    // 0x14261a55f: xor r9, rax
    r9 = t139;

    // 0x14261a562: imul r9, rax
    r9 = t140;

    // 0x14261a566: mov rcx, r9
    rcx = v11650;

    // 0x14261a569: shr rcx, 0x3c
    rcx = t141;

    // 0x14261a56d: mov rdi, r9
    rdi = v11650;

    // 0x14261a570: shr rdi, 0x20
    rdi = t142;

    // 0x14261a574: shr rdi, cl
    rdi = t143;

    // 0x14261a577: xor rdi, r9
    rdi = t144;

    // 0x14261a584: mov rbx, r12
    rbx = v11639;

    // 0x14261a587: xor rbx, r10
    rbx = t145;

    // 0x14261a58a: imul rbx, r10
    rbx = t146;

    // 0x14261a58e: mov rcx, rbx
    rcx = v11697;

    // 0x14261a591: shr rcx, 0x3c
    rcx = t147;

    // 0x14261a595: mov r9, rbx
    r9 = v11697;

    // 0x14261a598: shr r9, 0x20
    r9 = t148;

    // 0x14261a59c: shr r9, cl
    r9 = t149;

    // 0x14261a59f: imul rdi, rax
    rdi = t150;

    // 0x14261a5a3: xor r9, rbx
    r9 = t151;

    // 0x14261a5a6: imul r9, r10
    r9 = t152;

    // 0x14261a5aa: xor r9, rdi
    r9 = t153;

    // 0x14261a5b7: mov r10, r12
    r10 = v11639;

    // 0x14261a5ba: xor r10, rax
    r10 = t154;

    // 0x14261a5bd: imul r10, rax
    r10 = t155;

    // 0x14261a5c1: mov rcx, r10
    rcx = v11759;

    // 0x14261a5c4: shr rcx, 0x3c
    rcx = t156;

    // 0x14261a5c8: mov rbx, r10
    rbx = v11759;

    // 0x14261a5cb: shr rbx, 0x20
    rbx = t157;

    // 0x14261a5cf: shr rbx, cl
    rbx = t158;

    // 0x14261a5dc: xor rcx, r9
    rcx = t159;

    // 0x14261a5df: xor rbx, r10
    rbx = t160;

    // 0x14261a5e2: imul rbx, rax
    rbx = t161;

    // 0x14261a5e6: xor rbx, rdi
    rbx = t162;

    // 0x14261a5f3: xor rax, rbx
    rax = t163;

    // 0x14261a5f6: or rax, rcx
    rax = t164;

    // 0x14261a603: mov r10, r12
    r10 = v11639;

    // 0x14261a606: xor r10, r9
    r10 = t165;

    // 0x14261a609: imul r10, r9
    r10 = t166;

    // 0x14261a60d: mov rcx, r10
    rcx = v11842;

    // 0x14261a610: shr rcx, 0x3c
    rcx = t167;

    // 0x14261a614: mov rbx, r10
    rbx = v11842;

    // 0x14261a617: shr rbx, 0x20
    rbx = t168;

    // 0x14261a61b: shr rbx, cl
    rbx = t169;

    // 0x14261a61e: xor rbx, r10
    rbx = t170;

    // 0x14261a621: imul rbx, r9
    rbx = t171;

    // 0x14261a625: xor rbx, rdi
    rbx = t172;

    // 0x14261a632: xor rcx, rbx
    rcx = t173;

    // 0x14261a635: mov r9, qword ptr [rbp - 0x58]
    r9 = v8622;

    // 0x14261a644: or rcx, rax
    rcx = t174;

    // 0x14261a64c: sete al
    rax = t175;

    // 0x14261a652: mov r8, rax
    r8 = v11933;

    // 0x14261a65f: mov r10, r12
    r10 = v11639;

    // 0x14261a662: xor r10, r9
    r10 = t176;

    // 0x14261a665: imul r10, r9
    r10 = t177;

    // 0x14261a669: mov rcx, r10
    rcx = v11953;

    // 0x14261a66c: shr rcx, 0x3c
    rcx = t178;

    // 0x14261a670: mov rax, r10
    rax = v11953;

    // 0x14261a673: shr rax, 0x20
    rax = t179;

    // 0x14261a677: shr rax, cl
    rax = t180;

    // 0x14261a67a: xor rax, r10
    rax = t181;

    // 0x14261a67d: imul rax, r9
    rax = t182;

    // 0x14261a681: xor rax, rdi
    rax = t183;

    // 0x14261a696: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7491;

    // 0x14261a69a: mov rbx, rcx
    rbx = v12020;

    // 0x14261a6b1: add rcx, rax
    rcx = t184;

    // 0x14261a6b8: sub rax, r13
    rax = v11993;

    // 0x14261a6bb: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11550;

    // 0x14261a6bf: sub rax, rdi
    rax = v12072;

    // 0x14261a6c2: sub rax, r14
    rax = v12082;

    // 0x14261a6c5: sub rax, rsi
    rax = v12090;

    // 0x14261a6d2: add rcx, rax
    rcx = t185;

    // 0x14261a6d5: add rdx, qword ptr [rbp - 0x48]
    rdx = v11014;

    // 0x14261a6d9: add rdx, qword ptr [rbp - 0x30]
    rdx = v12116;

    // 0x14261a6dd: add rdx, rdi
    rdx = v12124;

    // 0x14261a6e0: add rdx, r14
    rdx = v12132;

    // 0x14261a6e3: add rdx, rsi
    rdx = v12140;

    // 0x14261a6f3: mov r14, r8
    r14 = v11940;

    // 0x14261a6fa: add r15, rcx
    r15 = v12158;

    // 0x14261a71a: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7504;

    // 0x14261a721: mov rcx, r8
    rcx = v12199;

    // 0x14261a724: imul rcx, rax
    rcx = t186;

    // 0x14261a728: add rdx, rcx
    rdx = t187;

    // 0x14261a72b: mov r9, qword ptr [rbp - 0x40]
    r9 = v10972;

    // 0x14261a73d: imul rdi, r8
    rdi = t188;

    // 0x14261a741: sub rdi, rdx
    rdi = v12223;

    // 0x14261a744: mov r10, qword ptr [rbp - 0x10]
    r10 = v11252;

    // 0x14261a74c: add rdi, rdx
    rdi = v12217;

    // 0x14261a759: imul rsi, r8
    rsi = t189;

    // 0x14261a760: imul rax, r8
    rax = t190;

    // 0x14261a764: add rsi, rdi
    rsi = v12251;

    // 0x14261a767: sub rax, rdi
    rax = v12262;

    // 0x14261a76a: sub rcx, rdi
    rcx = v12203;

    // 0x14261a76d: add rcx, qword ptr [rbp - 0xe0]
    rcx = t191;

    // 0x14261a77e: add rdi, qword ptr [rbp - 0x88]
    rdi = t192;

    // 0x14261a785: sub rbx, qword ptr [rbp - 0x18]
    rbx = v12022;

    // 0x14261a79e: sub rbx, r8
    rbx = v12308;

    // 0x14261a7a1: add rdi, rbx
    rdi = t193;

    // 0x14261a7a4: mov r8, r10
    r8 = v12235;

    // 0x14261a7b2: or r8, r9
    r8 = v12215;

    // 0x14261a7bf: mov r13, qword ptr [rbp - 0x50]
    r13 = v7582;

    // 0x14261a7d1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7653;

    // 0x14261a7d9: add r10, r13
    r10 = v12393;

    // 0x14261a7dc: add r13, rdx
    r13 = v12391;

    // 0x14261a7e2: sub rbx, rdi
    rbx = v12413;

    // 0x14261a7f2: mov r9, rdx
    r9 = v12431;

    // 0x14261a80f: mov rdx, r8
    rdx = v12374;

    // 0x14261a820: mov rdi, qword ptr [rbp - 0x90]
    rdi = v11426;

    // 0x14261a827: or rdx, rdi
    rdx = v12481;

    // 0x14261a82a: sub r13, r10
    r13 = v12405;

    // 0x14261a846: add r9, r8
    r9 = v12517;

    // 0x14261a851: or rdi, qword ptr [rbp - 8]
    rdi = v11594;

    // 0x14261a859: add rsi, rdi
    rsi = v12266;

    // 0x14261a85c: sub rcx, rdi
    rcx = v12290;

    // 0x14261a85f: sub rax, rdi
    rax = v12274;

    // 0x14261a862: mov r10, qword ptr [rbp - 0x58]
    r10 = v11900;

    // 0x14261a86a: add rsi, rcx
    rsi = v12553;

    // 0x14261a86d: sub rax, rcx
    rax = v12569;

    // 0x14261a870: mov r11, r14
    r11 = v12166;

    // 0x14261a877: add rax, rsi
    rax = v12583;

    // 0x14261a87a: mov r9, qword ptr [rbp - 0x178]
    r9 = v7097;

    // 0x14261a888: mov rax, qword ptr [rbp - 0xf8]
    rax = v7556;

    // 0x14261a88f: mov rsi, qword ptr [rbp - 0x188]
    rsi = v7517;

    // 0x14261a896: sub rax, rsi
    rax = t194;

    // 0x14261a899: mov rcx, r10
    rcx = v12577;

    // 0x14261a89c: or rcx, r14
    rcx = v12166;

    // 0x14261a8aa: add rcx, rsi
    rcx = v12639;

    // 0x14261a8b1: mov r10, r9
    r10 = v12613;

    // 0x14261a8b4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7543;

    // 0x14261a8b8: mov r9, qword ptr [rbp - 0xa0]
    r9 = v10336;

    // 0x14261a8bf: sub rcx, r9
    rcx = v12694;

    // 0x14261a8c6: mov rdi, rdx
    rdi = v12483;

    // 0x14261a8c9: mov rbx, qword ptr [rbp - 0x100]
    rbx = v7638;

    // 0x14261a8f0: imul r14, rbx
    r14 = t195;

    // 0x14261a902: add r14, rdx
    r14 = v12728;

    // 0x14261a905: mov rax, qword ptr [rbp - 8]
    rax = v11594;

    // 0x14261a90d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12034;

    // 0x14261a919: sub r8, qword ptr [rbp - 0x10]
    r8 = v12477;

    // 0x14261a927: add rsi, r8
    rsi = v12777;

    // 0x14261a932: or rax, r11
    rax = v12599;

    // 0x14261a939: or rdi, rax
    rdi = v12802;

    // 0x14261a93c: or rdi, qword ptr [rbp - 0x58]
    rdi = v11900;

    // 0x14261a940: mov rax, qword ptr [rbp - 0xe8]
    rax = v7530;

    // 0x14261a947: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v10306;

    // 0x14261a94e: sub rax, rsi
    rax = v12834;

    // 0x14261a955: add rax, rsi
    rax = v12836;

    // 0x14261a966: mov rax, qword ptr [rbp - 0x50]
    rax = v7582;

    // 0x14261a975: sub rax, r9
    rax = v12871;

    // 0x14261a978: add r9, rcx
    r9 = v12706;

    // 0x14261a982: sub rax, rcx
    rax = v12888;

    // 0x14261a993: mov rcx, rbx
    rcx = v12712;

    // 0x14261a996: imul r9, rbx
    r9 = t196;

    // 0x14261a9a8: imul rcx, r9
    rcx = t197;

    // 0x14261a9ba: add rcx, rdx
    rcx = v12946;

    // 0x14261a9c4: mov rbx, qword ptr [rbp - 0x108]
    rbx = v7759;

    // 0x14261a9ce: add r11, rcx
    r11 = t198;

    // 0x14261a9d1: sub r11, r14
    r11 = v12988;

    // 0x14261a9de: add r9, r11
    r9 = t199;

    // 0x14261a9e1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11900;

    // 0x14261a9e9: sub r8, qword ptr [rbp - 0x28]
    r8 = v12769;

    // 0x14261a9f7: add r11, r8
    r11 = v13028;

    // 0x14261a9fe: or rcx, qword ptr [rbp - 8]
    rcx = v12802;

    // 0x14261aa06: add rax, qword ptr [rbp - 0xe8]
    rax = v12896;

    // 0x14261aa11: mov rax, qword ptr [rbp - 0xf8]
    rax = v7556;

    // 0x14261aa18: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10291;

    // 0x14261aa1f: sub rax, rdx
    rax = v13072;

    // 0x14261aa26: add rax, rdx
    rax = v13074;

    // 0x14261aa42: add rax, qword ptr [rbp - 0xf0]
    rax = v7307;

    // 0x14261aa50: mov rax, qword ptr [rbp - 0x40]
    rax = v12441;

    // 0x14261aa54: add rsi, rax
    rsi = v13136;

    // 0x14261aa57: sub r12, rax
    r12 = v12884;

    // 0x14261aa5a: add rsi, r13
    rsi = v12498;

    // 0x14261aa5d: sub r12, r13
    r12 = v13146;

    // 0x14261aa64: add r12, rsi
    r12 = v13154;

    // 0x14261aa6e: mov rax, qword ptr [rbp - 0x190]
    rax = v7584;

    // 0x14261aa75: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10321;

    // 0x14261aa7c: sub rax, rcx
    rax = v13193;

    // 0x14261aa83: add rax, rcx
    rax = v13195;

    // 0x14261aa8d: mov rax, qword ptr [rbp - 0x180]
    rax = v8014;

    // 0x14261aa94: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10257;

    // 0x14261aa9b: sub rax, rcx
    rax = v13228;

    // 0x14261aaa2: add rax, rcx
    rax = v13230;

    // 0x14261aaac: mov rax, qword ptr [rbp - 0x110]
    rax = v7612;

    // 0x14261aab3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10240;

    // 0x14261aaba: sub rax, rcx
    rax = v13263;

    // 0x14261aac1: add rax, rcx
    rax = v13265;

    // 0x14261aacb: mov rax, qword ptr [rbp - 0x118]
    rax = v7625;

    // 0x14261aad2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10274;

    // 0x14261aad9: sub rax, rcx
    rax = v13298;

    // 0x14261aae0: add rax, rcx
    rax = v13300;

    // 0x14261aaea: add r15, qword ptr [rbp - 0x50]
    r15 = v12929;

    // 0x14261aafc: add rax, qword ptr [rbp - 0x100]
    rax = t200;

    // 0x14261ab03: add r15, r14
    r15 = v13333;

    // 0x14261ab06: sub rax, r14
    rax = v13347;

    // 0x14261ab09: add r15, r9
    r15 = v13355;

    // 0x14261ab0c: sub rax, r9
    rax = v13363;

    // 0x14261ab19: add rcx, rax
    rcx = t201;

    // 0x14261ab1c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v12166;

    // 0x14261ab27: add rcx, r15
    rcx = v13371;

    // 0x14261ab31: mov rax, qword ptr [rbp - 0x18]
    rax = v10351;

    // 0x14261ab35: add rax, qword ptr [rbp - 0x70]
    rax = v12326;

    // 0x14261ab39: add rax, qword ptr [rbp - 0xe0]
    rax = v12359;

    // 0x14261ab40: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12502;

    // 0x14261ab47: add rcx, rax
    rcx = v13432;

    // 0x14261ab54: sub rax, rcx
    rax = v13450;

    // 0x14261ab5c: add rax, rcx
    rax = v13442;

    // 0x14261ab66: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12754;

    // 0x14261ab6a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v12053;

    // 0x14261ab6e: sub rdx, rcx
    rdx = v13485;

    // 0x14261ab7b: add rax, rdx
    rax = t202;

    // 0x14261ab7e: add rcx, qword ptr [rbp - 0x60]
    rcx = v12002;

    // 0x14261ab82: mov rdx, rcx
    rdx = v13505;

    // 0x14261ab96: add rcx, rax
    rcx = v13517;

    // 0x14261abaa: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7569;

    // 0x14261abbf: sub r8, r11
    r8 = v13020;

    // 0x14261abcc: add r8, rax
    r8 = v13587;

    // 0x14261abd3: mov rax, qword ptr [rbp - 0x68]
    rax = v12458;

    // 0x14261abd7: add rax, rcx
    rax = v13550;

    // 0x14261abda: add rax, qword ptr [rbp - 0x10]
    rax = v13603;

    // 0x14261abde: add rax, qword ptr [rbp - 0x28]
    rax = v13611;

    // 0x14261abe2: add rax, r11
    rax = v13619;

    // 0x14261abe5: add rax, r8
    rax = v13627;

    // 0x14261abe8: mov rcx, rax
    rcx = v13635;

    // 0x14261abfc: mov r12, r10
    r12 = v12692;

    // 0x14261ac06: pop rbp
    rbp = v7107;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v13529;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13560;

    // 0x14038d65a: mov rsp, r12
    rsp = v13663;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t203;
    zmm0 = t204;
    zmm0 = t205;
    zmm0 = t206;
    zmm0 = t207;

    // 0x14038d691: mov r12, rsp
    r12 = v14480;

    // 0x140a7b699: mov rbp, rsp
    rbp = v14572;

    // 0x140a7b6a3: mov rax, qword ptr [r12]
    rax = v14512;

    // 0x140a7b6ab: mov rax, qword ptr [r12 + 8]
    rax = v12605;

    // 0x140a7b6b7: mov rax, qword ptr [r12 + 0x30]
    rax = v12673;

    // 0x140a7b6d1: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v14533;

    // 0x140a7b6ea: add r11, rcx
    r11 = v14663;

    // 0x140a7b719: mov rax, r8
    rax = v14711;

    // 0x140a7b73b: imul rsi, r14
    rsi = v14725;

    // 0x140a7b75b: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140a7b776: mov rax, qword ptr [r12 + 0x100]
    rax = v6609;

    // 0x140a7b79c: mov rax, qword ptr [r12 + 0x170]
    rax = v13403;

    // 0x140a7b7fd: or rdi, rsi
    rdi = v14968;

    // 0x140a7b800: mov rsi, rcx
    rsi = v14646;

    // 0x140a7b824: mov r10, rcx
    r10 = v14646;

    // 0x140a7b838: mov rcx, rsi
    rcx = v15015;

    // 0x140a7b84e: lea rax, [rsi + r13]
    rax = v15069;

    // 0x140a7b862: or r13, rax
    r13 = v15073;

    // 0x140a7b865: mov rax, r8
    rax = v14711;

    // 0x140a7b86b: imul rax, r14
    rax = v15114;

    // 0x140a7b88c: or rcx, rax
    rcx = v15147;

    // 0x140a7b88f: mov rax, r8
    rax = v14711;

    // 0x140a7b892: mov r9, r8
    r9 = v14711;

    // 0x140a7b898: imul rax, r14
    rax = v15190;

    // 0x140a7b89c: mov r10, r14
    r10 = v14709;

    // 0x140a7b8ae: add rsi, rax
    rsi = v15224;

    // 0x140a7b8be: or rdx, rsi
    rdx = v15234;

    // 0x140a7b8cb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14633;

    // 0x140a7b8cf: mov rsi, rdi
    rsi = v15273;

    // 0x140a7b8d2: xor rsi, rax
    rsi = v15271;

    // 0x140a7b8d9: mov rcx, rsi
    rcx = v15284;

    // 0x140a7b8e0: mov r15, rsi
    r15 = v15284;

    // 0x140a7b8f4: mov rbx, rdi
    rbx = v15273;

    // 0x140a7b8f7: xor rbx, r8
    rbx = v15313;

    // 0x140a7b8fe: mov rcx, rbx
    rcx = v15324;

    // 0x140a7b905: mov r14, rbx
    r14 = v15324;

    // 0x140a7b937: mov r8, rdi
    r8 = v15273;

    // 0x140a7b93a: xor r8, rsi
    r8 = v15391;

    // 0x140a7b941: mov rcx, r8
    rcx = v15402;

    // 0x140a7b948: mov rbx, r8
    rbx = v15402;

    // 0x140a7b96b: or rcx, rax
    rcx = v15384;

    // 0x140a7b983: mov r8, rdi
    r8 = v15273;

    // 0x140a7b986: mov r14, rdi
    r14 = v15273;

    // 0x140a7b989: xor r8, rax
    r8 = v15485;

    // 0x140a7b990: mov rcx, r8
    rcx = v15498;

    // 0x140a7b997: mov rbx, r8
    rbx = v15498;

    // 0x140a7b9d0: imul rcx, rax
    rcx = v15583;

    // 0x140a7b9d4: mov rbx, r9
    rbx = v15188;

    // 0x140a7b9d7: mov rsi, r9
    rsi = v15188;

    // 0x140a7b9e3: imul rsi, r10
    rsi = v15615;

    // 0x140a7b9e7: mov r9, qword ptr [rbp - 0x48]
    r9 = v14648;

    // 0x140a7ba1c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v14761;

    // 0x140a7ba20: mov rcx, rsi
    rcx = v15683;

    // 0x140a7ba4b: mov rdi, r12
    rdi = v14889;

    // 0x140a7ba6a: mov rdi, rdx
    rdi = v15777;

    // 0x140a7ba7a: mov rdx, rsi
    rdx = v15683;

    // 0x140a7bab5: mov r11, r14
    r11 = v15489;

    // 0x140a7bab8: xor r11, rsi
    r11 = v15842;

    // 0x140a7babf: mov rcx, r11
    rcx = v15853;

    // 0x140a7bac6: mov r14, r11
    r14 = v15853;

    // 0x140a7baf8: mov rax, r12
    rax = v14889;

    // 0x140a7bafb: xor rax, r11
    rax = v15922;

    // 0x140a7bb02: mov rcx, rax
    rcx = v15933;

    // 0x140a7bb09: mov rdx, rax
    rdx = v15933;

    // 0x140a7bb20: mov r14, r12
    r14 = v14889;

    // 0x140a7bb23: xor r14, rax
    r14 = v15969;

    // 0x140a7bb2a: mov rcx, r14
    rcx = v15980;

    // 0x140a7bb31: mov r15, r14
    r15 = v15980;

    // 0x140a7bb53: mov r11, r12
    r11 = v14889;

    // 0x140a7bb56: xor r11, rax
    r11 = v16031;

    // 0x140a7bb5d: mov rcx, r11
    rcx = v16042;

    // 0x140a7bb64: mov r14, r11
    r14 = v16042;

    // 0x140a7bb92: imul esi, dword ptr [rbp - 0x68], 0x90190fa9
    rsi = t208;

    // 0x140a7bb9d: mov r11d, esi
    r11 = t208;

    // 0x140a7bba7: sub r11d, edi
    r11 = t209;

    // 0x140a7bbcd: mov rax, r12
    rax = v14889;

    // 0x140a7bbd0: mov r10, r12
    r10 = v14889;

    // 0x140a7bbda: xor rax, rsi
    rax = v16188;

    // 0x140a7bbe1: mov rcx, rax
    rcx = v16212;

    // 0x140a7bbe8: mov r14, rax
    r14 = v16212;

    // 0x140a7bc15: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14874;

    // 0x140a7bc20: mov r12, rcx
    r12 = v16282;

    // 0x140a7bc2d: mov rax, r10
    rax = v16192;

    // 0x140a7bc30: xor rax, rsi
    rax = v16286;

    // 0x140a7bc37: mov rcx, rax
    rcx = v16297;

    // 0x140a7bc3e: mov r14, rax
    r14 = v16297;

    // 0x140a7bc60: sub r14, r9
    r14 = v16362;

    // 0x140a7bc7a: mov r10, qword ptr [rbp - 0x50]
    r10 = v14861;

    // 0x140a7bc7e: mov rsi, r10
    rsi = v16389;

    // 0x140a7bc81: xor rsi, rax
    rsi = v16387;

    // 0x140a7bc88: mov rcx, rsi
    rcx = v16400;

    // 0x140a7bc8f: mov rdx, rsi
    rdx = v16400;

    // 0x140a7bc9d: add r15, r9
    r15 = v15918;

    // 0x140a7bcb1: mov rdi, r10
    rdi = v16389;

    // 0x140a7bcb4: xor rdi, rsi
    rdi = v16452;

    // 0x140a7bcbb: mov rcx, rdi
    rcx = v16463;

    // 0x140a7bcc2: mov rax, rdi
    rax = v16463;

    // 0x140a7bce0: mov rdi, r10
    rdi = v16389;

    // 0x140a7bce3: xor rdi, rsi
    rdi = v16510;

    // 0x140a7bcea: mov rcx, rdi
    rcx = v16521;

    // 0x140a7bcf1: mov r9, rdi
    r9 = v16521;

    // 0x140a7bd26: mov rdi, rax
    rdi = v16590;

    // 0x140a7bd30: mov r12, qword ptr [rbp - 0x38]
    r12 = v14594;

    // 0x140a7bd34: add r12, r15
    r12 = v16610;

    // 0x140a7bd3b: mov r14, qword ptr [rbp - 0x48]
    r14 = v14648;

    // 0x140a7bd42: mov r8, qword ptr [rbp - 0x18]
    r8 = v14709;

    // 0x140a7bd57: sub rsi, r15
    rsi = v16655;

    // 0x140a7bd5a: imul rsi, rax
    rsi = v16657;

    // 0x140a7bd5e: mov rax, rcx
    rax = v16552;

    // 0x140a7bd71: mov r9, r10
    r9 = v16389;

    // 0x140a7bd74: xor r9, rdi
    r9 = v16680;

    // 0x140a7bd7b: mov rcx, r9
    rcx = v16691;

    // 0x140a7bd82: mov r11, r9
    r11 = v16691;

    // 0x140a7bdd6: xor r10, rax
    r10 = v16802;

    // 0x140a7bddd: mov rcx, r10
    rcx = v16811;

    // 0x140a7bde4: mov r9, r10
    r9 = v16811;

    // 0x140a7bdf8: sub r9, r15
    r9 = v16851;

    // 0x140a7be0f: add rax, rsi
    rax = v16665;

    // 0x140a7be1c: sub rsi, r15
    rsi = v16896;

    // 0x140a7be2c: mov r10, qword ptr [rbp - 0x58]
    r10 = v14800;

    // 0x140a7be30: mov r9, r10
    r9 = v16916;

    // 0x140a7be33: xor r9, rdx
    r9 = v16914;

    // 0x140a7be3a: mov rcx, r9
    rcx = v16927;

    // 0x140a7be41: mov rdi, r9
    rdi = v16927;

    // 0x140a7be58: mov r11, r10
    r11 = v16916;

    // 0x140a7be5b: mov rbx, r10
    rbx = v16916;

    // 0x140a7be5e: xor r11, r9
    r11 = v16963;

    // 0x140a7be65: mov rcx, r11
    rcx = v16976;

    // 0x140a7be6c: mov r10, r11
    r10 = v16976;

    // 0x140a7be81: mov r8, qword ptr [rbp - 0x10]
    r8 = v15681;

    // 0x140a7be8b: mov r13, r14
    r13 = v16631;

    // 0x140a7beb8: mov r9, rbx
    r9 = v16967;

    // 0x140a7bebb: mov r14, rbx
    r14 = v16967;

    // 0x140a7bebe: xor r9, rdi
    r9 = v17076;

    // 0x140a7bec5: mov rcx, r9
    rcx = v17089;

    // 0x140a7becc: mov r11, r9
    r11 = v17089;

    // 0x140a7beff: mov r8, r14
    r8 = v17080;

    // 0x140a7bf02: mov r9, r14
    r9 = v17080;

    // 0x140a7bf05: xor r9, rdi
    r9 = v17162;

    // 0x140a7bf0c: mov rcx, r9
    rcx = v17175;

    // 0x140a7bf13: mov r11, r9
    r11 = v17175;

    // 0x140a7bf48: mov r11, r8
    r11 = v17164;

    // 0x140a7bf4b: xor r11, r9
    r11 = v17248;

    // 0x140a7bf52: mov rcx, r11
    rcx = v17259;

    // 0x140a7bf59: mov rbx, r11
    rbx = v17259;

    // 0x140a7bf70: sub rbx, r15
    rbx = v17306;

    // 0x140a7bf73: mov rcx, rbx
    rcx = v17313;

    // 0x140a7bf79: sub rcx, rsi
    rcx = v17323;

    // 0x140a7bf8c: add rax, rsi
    rax = v17349;

    // 0x140a7bfa0: add rcx, rdx
    rcx = v17367;

    // 0x140a7bfb1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14633;

    // 0x140a7bfb5: mov rsi, rdi
    rsi = v17400;

    // 0x140a7bfb8: xor rsi, rdx
    rsi = v17398;

    // 0x140a7bfbf: mov rcx, rsi
    rcx = v17411;

    // 0x140a7bfc6: mov rax, rsi
    rax = v17411;

    // 0x140a7bfdc: xor rdi, rax
    rdi = v17447;

    // 0x140a7bfe3: mov rcx, rdi
    rcx = v17456;

    // 0x140a7bfea: mov r8, rdi
    r8 = v17456;

    // 0x140a7c055: mov r8, rdx
    r8 = v17528;

    // 0x140a7c09f: or rcx, rax
    rcx = v17728;

    // 0x140a7c0ac: mov rdx, rcx
    rdx = v17735;

    // 0x140a7c0b3: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v15554;

    // 0x140a7c0ba: or rsi, qword ptr [rbp - 0xc0]
    rsi = v15465;

    // 0x140a7c0ca: or rsi, qword ptr [rbp - 0x88]
    rsi = v16333;

    // 0x140a7c0d1: mov r8, rsi
    r8 = v17763;

    // 0x140a7c0d8: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v14975;

    // 0x140a7c0f1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v16784;

    // 0x140a7c0f5: or rdi, qword ptr [rbp - 0x80]
    rdi = v16637;

    // 0x140a7c0f9: mov rcx, rsi
    rcx = v17785;

    // 0x140a7c0fc: add rcx, rax
    rcx = v17791;

    // 0x140a7c103: add rdx, rcx
    rdx = v17814;

    // 0x140a7c106: sub rax, rcx
    rax = v17791;

    // 0x140a7c113: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v14607;

    // 0x140a7c11a: imul r8, rcx
    r8 = t210;

    // 0x140a7c11e: add rcx, rax
    rcx = v17836;

    // 0x140a7c121: imul rcx, rdi
    rcx = v17842;

    // 0x140a7c125: mov r10, rdi
    r10 = v17797;

    // 0x140a7c12c: add rdx, rcx
    rdx = v17850;

    // 0x140a7c12f: add r8, rax
    r8 = v17838;

    // 0x140a7c132: mov rsi, qword ptr [rbp - 0x78]
    rsi = v14813;

    // 0x140a7c136: add rax, rsi
    rax = v17883;

    // 0x140a7c139: sub rax, rcx
    rax = t211;

    // 0x140a7c13c: sub r8, rcx
    r8 = t212;

    // 0x140a7c13f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v17033;

    // 0x140a7c147: add rdx, rax
    rdx = v17867;

    // 0x140a7c14a: sub r8, rax
    r8 = v17901;

    // 0x140a7c156: mov rax, qword ptr [rbp - 0x30]
    rax = v16108;

    // 0x140a7c15a: shr eax, cl
    rax = t213;

    // 0x140a7c160: add r8, rdx
    r8 = v17915;

    // 0x140a7c163: mov rcx, qword ptr [rbp - 0x68]
    rcx = v14620;

    // 0x140a7c167: sub rax, rcx
    rax = t214;

    // 0x140a7c178: imul r9, rcx
    r9 = t215;

    // 0x140a7c17c: add rcx, rax
    rcx = v17970;

    // 0x140a7c17f: sub r9, rax
    r9 = v17986;

    // 0x140a7c186: add r9, rcx
    r9 = v17990;

    // 0x140a7c189: or r10, rsi
    r10 = v17854;

    // 0x140a7c18c: mov rax, r14
    rax = v17288;

    // 0x140a7c18f: or rax, r10
    rax = v18018;

    // 0x140a7c19c: imul rcx, rax
    rcx = v18034;

    // 0x140a7c1ad: imul r12, qword ptr [rbp - 0x60]
    r12 = v14761;

    // 0x140a7c1bc: mov rax, qword ptr [rbp - 0xd8]
    rax = v14733;

    // 0x140a7c1c3: mov rcx, rax
    rcx = v18056;

    // 0x140a7c1c9: add rcx, rcx
    rcx = v18060;

    // 0x140a7c1cc: add rsi, rax
    rsi = v18054;

    // 0x140a7c1cf: mov rdi, rsi
    rdi = v18075;

    // 0x140a7c1d2: sub rsi, rcx
    rsi = v18075;

    // 0x140a7c1df: mov rcx, rax
    rcx = v18056;

    // 0x140a7c1e8: mov rdx, rax
    rdx = v18056;

    // 0x140a7c1f8: mov r15, rax
    r15 = v18127;

    // 0x140a7c228: mov r11, r13
    r11 = v18213;

    // 0x140a7c231: or rax, r14
    rax = v18233;

    // 0x140a7c234: mov r15, qword ptr [rbp - 0xe8]
    r15 = v14787;

    // 0x140a7c23b: sub r15, rdx
    r15 = t216;

    // 0x140a7c23e: imul r15, rax
    r15 = v18249;

    // 0x140a7c242: add r15, rdx
    r15 = t217;

    // 0x140a7c24f: mov rax, qword ptr [rbp - 0xb0]
    rax = v15784;

    // 0x140a7c256: imul rcx, rax
    rcx = v18269;

    // 0x140a7c264: imul rdx, rax
    rdx = v18277;

    // 0x140a7c268: mov rdi, qword ptr [rbp - 0x58]
    rdi = v14800;

    // 0x140a7c26c: lea rsi, [rdx + rdi]
    rsi = v18279;

    // 0x140a7c270: imul rsi, r10
    rsi = v18285;

    // 0x140a7c282: add rax, rdx
    rax = v18279;

    // 0x140a7c28f: add rax, rcx
    rax = v18305;

    // 0x140a7c292: mov r10, qword ptr [rbp - 0x98]
    r10 = v16760;

    // 0x140a7c2a0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v14813;

    // 0x140a7c2a4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v14861;

    // 0x140a7c2a8: sub rsi, rdi
    rsi = v18342;

    // 0x140a7c2ab: mov rcx, r14
    rcx = v17288;

    // 0x140a7c2ae: or rcx, qword ptr [rbp - 0x18]
    rcx = v17033;

    // 0x140a7c2bf: mov r10, qword ptr [rbp - 0xf0]
    r10 = v14489;

    // 0x140a7c2c6: mov r13, qword ptr [rbp - 0x10]
    r13 = v17379;

    // 0x140a7c2ea: mov r12, r10
    r12 = v18379;

    // 0x140a7c2f8: or rax, rcx
    rax = v18356;

    // 0x140a7c2ff: add rax, rdi
    rax = v18344;

    // 0x140a7c325: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v14848;

    // 0x140a7c32c: mov rsi, rcx
    rsi = v18507;

    // 0x140a7c32f: imul rsi, rdx
    rsi = t218;

    // 0x140a7c333: add rax, rsi
    rax = v18511;

    // 0x140a7c340: add r8, rax
    r8 = t219;

    // 0x140a7c352: imul rax, rcx
    rax = t220;

    // 0x140a7c359: imul rdx, rcx
    rdx = t221;

    // 0x140a7c35d: add rax, r8
    rax = v18539;

    // 0x140a7c360: sub rdx, r8
    rdx = v18550;

    // 0x140a7c363: mov r9, rdx
    r9 = v18562;

    // 0x140a7c366: mov r11, qword ptr [rbp - 0x20]
    r11 = v17797;

    // 0x140a7c36a: imul r9, r11
    r9 = v18570;

    // 0x140a7c36e: add rax, r9
    rax = t222;

    // 0x140a7c376: mov r15, qword ptr [rbp - 0x30]
    r15 = v16108;

    // 0x140a7c37a: mov rdi, r15
    rdi = v18588;

    // 0x140a7c37d: or rdi, rcx
    rdi = t223;

    // 0x140a7c380: neg rdi
    rdi = t224;

    // 0x140a7c383: lea r10, [r15 + rdi]
    r10 = t225;

    // 0x140a7c387: add r10, 0x1ffff
    r10 = t226;

    // 0x140a7c38e: add r15, rcx
    r15 = t227;

    // 0x140a7c396: setb dil
    rdi = t228;

    // 0x140a7c39d: sbb edi, 0
    rdi = t229;

    // 0x140a7c3aa: and r10, rcx
    r10 = t230;

    // 0x140a7c3ad: shl rdi, 0x23
    rdi = t231;

    // 0x140a7c3b1: or r10, rdi
    r10 = t232;

    // 0x140a7c3b4: add r10, rsi
    r10 = t233;

    // 0x140a7c3b7: sub r10, r8
    r10 = v18682;

    // 0x140a7c3ba: sub r10, r9
    r10 = t234;

    // 0x140a7c3bd: sub rdx, r9
    rdx = t235;

    // 0x140a7c3c0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v17033;

    // 0x140a7c3c8: add rax, r10
    rax = v18578;

    // 0x140a7c3cb: sub rdx, r10
    rdx = v18706;

    // 0x140a7c3d2: add rdx, rax
    rdx = v18720;

    // 0x140a7c3fc: add rcx, rax
    rcx = v18771;

    // 0x140a7c411: imul rax, r11
    rax = v18802;

    // 0x140a7c426: imul rdx, r11
    rdx = v18810;

    // 0x140a7c43b: sub rdx, rcx
    rdx = v18818;

    // 0x140a7c43e: mov rsi, rdx
    rsi = v18836;

    // 0x140a7c456: add rax, rcx
    rax = v18860;

    // 0x140a7c459: add rax, rdx
    rax = v18868;

    // 0x140a7c474: pop rbp
    rbp = v13673;

    // 0x14041e845: mov rsp, r12
    rsp = v18449;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17962;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v18010;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18261;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18325;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18480;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v18740;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041e855: ret
    rsp = 0x7fff001ff310;

    // 0x14045f82a: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14045f82f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t236;
    *(uint8_t*)0x7fff001fee4e = t237;
    *(uint8_t*)0x7fff001fee4d = t238;
    *(uint8_t*)0x7fff001fee4c = t239;
    *(uint8_t*)0x7fff001fee4b = t240;
    *(uint8_t*)0x7fff001fee4a = t241;
    *(uint8_t*)0x7fff001fee49 = t242;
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
    *(uint8_t*)0x7fff001fee77 = t243;
    *(uint8_t*)0x7fff001fee76 = t244;
    *(uint8_t*)0x7fff001fee75 = t245;
    *(uint8_t*)0x7fff001fee74 = t246;
    *(uint8_t*)0x7fff001fee73 = t247;
    *(uint8_t*)0x7fff001fee72 = t248;
    *(uint8_t*)0x7fff001fee71 = t249;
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
    *(uint8_t*)0x7fff001fee97 = t250;
    *(uint8_t*)0x7fff001fee96 = t251;
    *(uint8_t*)0x7fff001fee95 = t252;
    *(uint8_t*)0x7fff001fee94 = t253;
    *(uint8_t*)0x7fff001fee93 = t254;
    *(uint8_t*)0x7fff001fee92 = t255;
    *(uint8_t*)0x7fff001fee91 = t256;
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
    *(uint8_t*)0x7fff001feecf = t257;
    *(uint8_t*)0x7fff001feece = t258;
    *(uint8_t*)0x7fff001feecd = t259;
    *(uint8_t*)0x7fff001feecc = t260;
    *(uint8_t*)0x7fff001feecb = t261;
    *(uint8_t*)0x7fff001feeca = t262;
    *(uint8_t*)0x7fff001feec9 = t263;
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
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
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
    *(uint8_t*)0x7fff001fef2f = t271;
    *(uint8_t*)0x7fff001fef2e = t272;
    *(uint8_t*)0x7fff001fef2d = t273;
    *(uint8_t*)0x7fff001fef2c = t274;
    *(uint8_t*)0x7fff001fef2b = t275;
    *(uint8_t*)0x7fff001fef2a = t276;
    *(uint8_t*)0x7fff001fef29 = t277;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t278;
    *(uint8_t*)0x7fff001fef3e = t279;
    *(uint8_t*)0x7fff001fef3d = t280;
    *(uint8_t*)0x7fff001fef3c = t281;
    *(uint8_t*)0x7fff001fef3b = t282;
    *(uint8_t*)0x7fff001fef3a = t283;
    *(uint8_t*)0x7fff001fef39 = t284;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t285;
    *(uint8_t*)0x7fff001fef46 = t286;
    *(uint8_t*)0x7fff001fef45 = t287;
    *(uint8_t*)0x7fff001fef44 = t288;
    *(uint8_t*)0x7fff001fef43 = t289;
    *(uint8_t*)0x7fff001fef42 = t290;
    *(uint8_t*)0x7fff001fef41 = t291;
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
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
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
    *(uint8_t*)0x7fff001fef97 = t299;
    *(uint8_t*)0x7fff001fef96 = t300;
    *(uint8_t*)0x7fff001fef95 = t301;
    *(uint8_t*)0x7fff001fef94 = t302;
    *(uint8_t*)0x7fff001fef93 = t303;
    *(uint8_t*)0x7fff001fef92 = t304;
    *(uint8_t*)0x7fff001fef91 = t305;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t306;
    *(uint8_t*)0x7fff001fef9e = t307;
    *(uint8_t*)0x7fff001fef9d = t308;
    *(uint8_t*)0x7fff001fef9c = t309;
    *(uint8_t*)0x7fff001fef9b = t310;
    *(uint8_t*)0x7fff001fef9a = t311;
    *(uint8_t*)0x7fff001fef99 = t312;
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
    *(uint8_t*)0x7fff001fefb7 = t313;
    *(uint8_t*)0x7fff001fefb6 = t314;
    *(uint8_t*)0x7fff001fefb5 = t315;
    *(uint8_t*)0x7fff001fefb4 = t316;
    *(uint8_t*)0x7fff001fefb3 = t317;
    *(uint8_t*)0x7fff001fefb2 = t318;
    *(uint8_t*)0x7fff001fefb1 = t319;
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

    // 0x14045f839: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14297f916: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14297f927: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411e4116: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411e4167: cmp r8, rax
    *(bytes<0>*)<sym> = 0x84cc73c6d9fb9b30;

    // 0x1411e416e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2852;

    // 0x1411e417a: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v2865;

    // 0x1411e418d: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe30803f9c34d8260;

    // 0x1411e4194: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2895;

    // 0x1411e41a2: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe30803f9c34d825f;

    // 0x1411e41bb: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2945;

    // 0x1411e4245: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x1411e4261: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3141;

    // 0x1411e4272: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2964;

    // 0x1411e428a: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x1411e42b6: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3252;

    // 0x1411e42fd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e4304: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v3354;

    // 0x1411e431d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3371;

    // 0x1411e4363: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3488;

    // 0x1411e4371: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x1411e439c: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint64_t*)0x7fff001fed08 = v3554;

    // 0x1411e43e3: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3631;

    // 0x1411e4420: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3705;

    // 0x1411e44fc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5470cca71a65cb58;

    // 0x1411e450c: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3972;

    // 0x1411e4542: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4043;

    // 0x1411e45d9: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4212;

    // 0x1411e461c: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4154;

    // 0x1411e4648: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4345;

    // 0x1411e4666: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4385;

    // 0x1411e4676: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4409;

    // 0x1411e46ca: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4510;

    // 0x1411e46db: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v4539;

    // 0x1411e47b8: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4793;

    // 0x1411e47c2: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v4575;

    // 0x1411e47cd: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v4819;

    // 0x1411e47f2: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4866;

    // 0x1411e4803: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4890;

    // 0x1411e480f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t320;
    *(uint8_t*)0x7fff001fed5e = t321;
    *(uint8_t*)0x7fff001fed5d = t322;
    *(uint8_t*)0x7fff001fed5c = t323;
    *(uint8_t*)0x7fff001fed5b = t324;
    *(uint8_t*)0x7fff001fed5a = t325;
    *(uint8_t*)0x7fff001fed59 = t326;
    *(uint64_t*)0x7fff001fed58 = v4905;

    // 0x1411e481a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t327;
    *(uint8_t*)0x7fff001fed66 = t328;
    *(uint8_t*)0x7fff001fed65 = t329;
    *(uint8_t*)0x7fff001fed64 = t330;
    *(uint8_t*)0x7fff001fed63 = t331;
    *(uint8_t*)0x7fff001fed62 = t332;
    *(uint8_t*)0x7fff001fed61 = t333;
    *(uint64_t*)0x7fff001fed60 = v4918;

    // 0x1411e4828: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t334;
    *(uint8_t*)0x7fff001fed3e = t335;
    *(uint8_t*)0x7fff001fed3d = t336;
    *(uint8_t*)0x7fff001fed3c = t337;
    *(uint8_t*)0x7fff001fed3b = t338;
    *(uint8_t*)0x7fff001fed3a = t339;
    *(uint8_t*)0x7fff001fed39 = t340;
    *(uint64_t*)0x7fff001fed38 = v4931;

    // 0x1411e4836: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t341;
    *(uint8_t*)0x7fff001fed36 = t342;
    *(uint8_t*)0x7fff001fed35 = t343;
    *(uint8_t*)0x7fff001fed34 = t344;
    *(uint8_t*)0x7fff001fed33 = t345;
    *(uint8_t*)0x7fff001fed32 = t346;
    *(uint8_t*)0x7fff001fed31 = t347;
    *(uint64_t*)0x7fff001fed30 = v4944;

    // 0x1411e4844: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t348;
    *(uint8_t*)0x7fff001fed76 = t349;
    *(uint8_t*)0x7fff001fed75 = t350;
    *(uint8_t*)0x7fff001fed74 = t351;
    *(uint8_t*)0x7fff001fed73 = t352;
    *(uint8_t*)0x7fff001fed72 = t353;
    *(uint8_t*)0x7fff001fed71 = t354;
    *(uint64_t*)0x7fff001fed70 = v4957;

    // 0x1411e4852: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t355;
    *(uint8_t*)0x7fff001fee1e = t356;
    *(uint8_t*)0x7fff001fee1d = t357;
    *(uint8_t*)0x7fff001fee1c = t358;
    *(uint8_t*)0x7fff001fee1b = t359;
    *(uint8_t*)0x7fff001fee1a = t360;
    *(uint8_t*)0x7fff001fee19 = t361;
    *(uint64_t*)0x7fff001fee18 = v4970;

    // 0x1411e4868: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4987;

    // 0x1411e48a4: mov qword ptr [rcx + rsi], rdi
    *(uint64_t*)0x7fff001fed00 = v5044;

    // 0x1411e48c2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e48fc: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5159;

    // 0x1411e4a4e: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5559;

    // 0x1411e4a9d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5675;

    // 0x1411e4b45: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5141;

    // 0x1411e4b56: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v5506;

    // 0x1411e4b87: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5993;

    // 0x1411e4b94: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6013;

    // 0x1411e4bad: mov qword ptr [rax], r15
    *(uint64_t*)0x7fff001fee40 = v5683;

    // 0x1411e4bb0: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
    *(uint64_t*)0x7fff001fee48 = v5960;

    // 0x1411e4c0c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t369;
    *(uint8_t*)0x7fff001fee1e = t370;
    *(uint8_t*)0x7fff001fee1d = t371;
    *(uint8_t*)0x7fff001fee1c = t372;
    *(uint8_t*)0x7fff001fee1b = t373;
    *(uint8_t*)0x7fff001fee1a = t374;
    *(uint8_t*)0x7fff001fee19 = t375;
    *(uint64_t*)0x7fff001fee18 = v6168;

    // 0x1411e4c14: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6187;

    // 0x1411e4c3f: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v6218;

    // 0x1411e4c5b: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t376;
    *(uint8_t*)0x7fff001fee76 = t377;
    *(uint8_t*)0x7fff001fee75 = t378;
    *(uint8_t*)0x7fff001fee74 = t379;
    *(uint8_t*)0x7fff001fee73 = t380;
    *(uint8_t*)0x7fff001fee72 = t381;
    *(uint8_t*)0x7fff001fee71 = t382;
    *(uint64_t*)0x7fff001fee70 = v6262;

    // 0x1411e4c62: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v6283;

    // 0x1411e4ccc: mov qword ptr [r11 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v6386;

    // 0x1411e4d6c: mov qword ptr [r9 + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v6565;

    // 0x1411e4d8b: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t383;
    *(uint8_t*)0x7fff001fef46 = t384;
    *(uint8_t*)0x7fff001fef45 = t385;
    *(uint8_t*)0x7fff001fef44 = t386;
    *(uint8_t*)0x7fff001fef43 = t387;
    *(uint8_t*)0x7fff001fef42 = t388;
    *(uint8_t*)0x7fff001fef41 = t389;
    *(uint64_t*)0x7fff001fef40 = v6609;

    // 0x1411e4da7: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
    *(uint64_t*)0x7fff001fef60 = v6644;

    // 0x1411e4dd7: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
    *(uint64_t*)0x7fff001fefb0 = v6725;

    // 0x1411e4e72: mov qword ptr [r9 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6916;

    // 0x142619767: push rbp
    *(uint8_t*)0x7fff001fee37 = t404;
    *(uint8_t*)0x7fff001fee36 = t405;
    *(uint8_t*)0x7fff001fee35 = t406;
    *(uint8_t*)0x7fff001fee34 = t407;
    *(uint8_t*)0x7fff001fee33 = t408;
    *(uint8_t*)0x7fff001fee32 = t409;
    *(uint8_t*)0x7fff001fee31 = t410;
    *(uint64_t*)0x7fff001fee30 = v7107;

    // 0x1426197b5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa536e3823a7e54f4;

    // 0x1426197bf: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v7192;

    // 0x1426197cf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe1d3258bef5eba34;

    // 0x1426197d6: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v7224;

    // 0x1426197e4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe1d3258bef5eba33;

    // 0x1426197e7: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x88;
    *(uint8_t*)0x7fff001fedbe = 0xdb;
    *(uint8_t*)0x7fff001fedbd = 0xb0;
    *(uint8_t*)0x7fff001fedbc = 0xb;
    *(uint8_t*)0x7fff001fedbb = 0xd6;
    *(uint8_t*)0x7fff001fedba = 0xd;
    *(uint8_t*)0x7fff001fedb9 = 0xdc;
    *(uint64_t*)0x7fff001fedb8 = v7136;

    // 0x1426197f4: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7267;

    // 0x142619802: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v7284;

    // 0x14261981f: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x1ff000;

    // 0x14261982f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v7307;

    // 0x142619842: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x7ffe00;

    // 0x142619848: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x58;

    // 0x142619864: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7421;

    // 0x142619868: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142619884: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v7097;

    // 0x14261988f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7491;

    // 0x142619898: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t411;
    *(uint8_t*)0x7fff001fed5e = t412;
    *(uint8_t*)0x7fff001fed5d = t413;
    *(uint8_t*)0x7fff001fed5c = t414;
    *(uint8_t*)0x7fff001fed5b = t415;
    *(uint8_t*)0x7fff001fed5a = t416;
    *(uint8_t*)0x7fff001fed59 = t417;
    *(uint64_t*)0x7fff001fed58 = v7504;

    // 0x1426198a4: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t418;
    *(uint8_t*)0x7fff001fecae = t419;
    *(uint8_t*)0x7fff001fecad = t420;
    *(uint8_t*)0x7fff001fecac = t421;
    *(uint8_t*)0x7fff001fecab = t422;
    *(uint8_t*)0x7fff001fecaa = t423;
    *(uint8_t*)0x7fff001feca9 = t424;
    *(uint64_t*)0x7fff001feca8 = v7517;

    // 0x1426198b0: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v7530;

    // 0x1426198bc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t425;
    *(uint8_t*)0x7fff001fee0e = t426;
    *(uint8_t*)0x7fff001fee0d = t427;
    *(uint8_t*)0x7fff001fee0c = t428;
    *(uint8_t*)0x7fff001fee0b = t429;
    *(uint8_t*)0x7fff001fee0a = t430;
    *(uint8_t*)0x7fff001fee09 = t431;
    *(uint64_t*)0x7fff001fee08 = v7543;

    // 0x1426198c8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t432;
    *(uint8_t*)0x7fff001fed3e = t433;
    *(uint8_t*)0x7fff001fed3d = t434;
    *(uint8_t*)0x7fff001fed3c = t435;
    *(uint8_t*)0x7fff001fed3b = t436;
    *(uint8_t*)0x7fff001fed3a = t437;
    *(uint8_t*)0x7fff001fed39 = t438;
    *(uint64_t*)0x7fff001fed38 = v7556;

    // 0x1426198d7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v7569;

    // 0x1426198ee: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t439;
    *(uint8_t*)0x7fff001feca6 = t440;
    *(uint8_t*)0x7fff001feca5 = t441;
    *(uint8_t*)0x7fff001feca4 = t442;
    *(uint8_t*)0x7fff001feca3 = t443;
    *(uint8_t*)0x7fff001feca2 = t444;
    *(uint8_t*)0x7fff001feca1 = t445;
    *(uint64_t*)0x7fff001feca0 = v7584;

    // 0x1426198fd: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t446;
    *(uint8_t*)0x7fff001fed56 = t447;
    *(uint8_t*)0x7fff001fed55 = t448;
    *(uint8_t*)0x7fff001fed54 = t449;
    *(uint8_t*)0x7fff001fed53 = t450;
    *(uint8_t*)0x7fff001fed52 = t451;
    *(uint8_t*)0x7fff001fed51 = t452;
    *(uint64_t*)0x7fff001fed50 = v7597;

    // 0x142619914: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t453;
    *(uint8_t*)0x7fff001fed26 = t454;
    *(uint8_t*)0x7fff001fed25 = t455;
    *(uint8_t*)0x7fff001fed24 = t456;
    *(uint8_t*)0x7fff001fed23 = t457;
    *(uint8_t*)0x7fff001fed22 = t458;
    *(uint8_t*)0x7fff001fed21 = t459;
    *(uint64_t*)0x7fff001fed20 = v7612;

    // 0x142619923: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t460;
    *(uint8_t*)0x7fff001fed1e = t461;
    *(uint8_t*)0x7fff001fed1d = t462;
    *(uint8_t*)0x7fff001fed1c = t463;
    *(uint8_t*)0x7fff001fed1b = t464;
    *(uint8_t*)0x7fff001fed1a = t465;
    *(uint8_t*)0x7fff001fed19 = t466;
    *(uint64_t*)0x7fff001fed18 = v7625;

    // 0x142619932: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t467;
    *(uint8_t*)0x7fff001fed36 = t468;
    *(uint8_t*)0x7fff001fed35 = t469;
    *(uint8_t*)0x7fff001fed34 = t470;
    *(uint8_t*)0x7fff001fed33 = t471;
    *(uint8_t*)0x7fff001fed32 = t472;
    *(uint8_t*)0x7fff001fed31 = t473;
    *(uint64_t*)0x7fff001fed30 = v7638;

    // 0x142619946: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7653;

    // 0x142619966: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14261997c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7739;

    // 0x142619990: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v7777;

    // 0x1426199a5: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v7805;

    // 0x1426199b9: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v7820;

    // 0x1426199ca: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x95;
    *(uint8_t*)0x7fff001fed2e = 0x31;
    *(uint8_t*)0x7fff001fed2d = 0x7d;
    *(uint8_t*)0x7fff001fed2c = 0xa6;
    *(uint8_t*)0x7fff001fed2b = 0x15;
    *(uint8_t*)0x7fff001fed2a = 0xd8;
    *(uint8_t*)0x7fff001fed29 = 0x10;
    *(uint64_t*)0x7fff001fed28 = v7759;

    // 0x1426199d6: cmp rax, r11
    *(bytes<0>*)<sym> = 0x1ea27f000;

    // 0x1426199dd: mov dword ptr [rbp - 0xb8], esi
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x1426199e3: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x168;

    // 0x1426199ef: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v7478;

    // 0x142619a2b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7987;

    // 0x142619a3d: and edi, esi
    *(bytes<0>*)<sym> = t474;

    // 0x142619a3f: mov ecx, edx
    *(bytes<0>*)<sym> = t475;

    // 0x142619a4d: and ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x142619a55: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t477;
    *(uint8_t*)0x7fff001fecb6 = t478;
    *(uint8_t*)0x7fff001fecb5 = t479;
    *(uint8_t*)0x7fff001fecb4 = t480;
    *(uint8_t*)0x7fff001fecb3 = t481;
    *(uint8_t*)0x7fff001fecb2 = t482;
    *(uint8_t*)0x7fff001fecb1 = t483;
    *(uint64_t*)0x7fff001fecb0 = v8014;

    // 0x142619a60: mov r9d, r10d
    *(bytes<0>*)<sym> = t484;

    // 0x142619a63: and r9d, esi
    *(bytes<0>*)<sym> = t485;

    // 0x142619a66: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v7582;

    // 0x142619a70: cmp edi, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x142619a77: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142619a85: mov r11d, edx
    *(bytes<0>*)<sym> = t487;

    // 0x142619a8b: add r10d, r11d
    *(bytes<0>*)<sym> = t488;

    // 0x142619a8e: and esi, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x142619aa9: cmp r9d, esi
    *(bytes<0>*)<sym> = t490;

    // 0x142619ab0: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t491;

    // 0x142619ac1: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142619aec: movzx ecx, r10b
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x142619b6c: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t494;
    *(uint8_t*)0x7fff001fedfe = t495;
    *(uint8_t*)0x7fff001fedfd = t496;
    *(uint8_t*)0x7fff001fedfc = t497;
    *(uint8_t*)0x7fff001fedfb = t498;
    *(uint8_t*)0x7fff001fedfa = t499;
    *(uint8_t*)0x7fff001fedf9 = t500;
    *(uint64_t*)0x7fff001fedf8 = v8328;

    // 0x142619b92: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t501;
    *(uint8_t*)0x7fff001fed9e = t502;
    *(uint8_t*)0x7fff001fed9d = t503;
    *(uint8_t*)0x7fff001fed9c = t504;
    *(uint8_t*)0x7fff001fed9b = t505;
    *(uint8_t*)0x7fff001fed9a = t506;
    *(uint8_t*)0x7fff001fed99 = t507;
    *(uint64_t*)0x7fff001fed98 = v8413;

    // 0x142619bea: cmp r8, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x142619bf5: and ecx, edx
    *(bytes<0>*)<sym> = t509;

    // 0x142619bf7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t510;
    *(uint8_t*)0x7fff001fedde = t511;
    *(uint8_t*)0x7fff001feddd = t512;
    *(uint8_t*)0x7fff001feddc = t513;
    *(uint8_t*)0x7fff001feddb = t514;
    *(uint8_t*)0x7fff001fedda = t515;
    *(uint8_t*)0x7fff001fedd9 = t516;
    *(uint64_t*)0x7fff001fedd8 = v8622;

    // 0x142619c74: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8756;

    // 0x142619c83: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v8783;

    // 0x142619c9e: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x2c8;

    // 0x142619cb9: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142619cda: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v8890;

    // 0x142619cf2: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v8920;

    // 0x142619d07: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x142619d1d: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe00;

    // 0x142619d34: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf2;
    *(uint64_t*)0x7fff001fecc0 = v9026;

    // 0x142619d45: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9054;

    // 0x142619d5a: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x142619d70: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe00;

    // 0x142619d87: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf2;
    *(uint64_t*)0x7fff001fecd0 = v9160;

    // 0x142619d98: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9188;

    // 0x142619dac: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x2e0;

    // 0x142619dc0: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142619dd6: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf2;
    *(uint64_t*)0x7fff001fece0 = v9289;

    // 0x142619de7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9317;

    // 0x142619dfb: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x2e8;

    // 0x142619e10: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142619e2d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9433;

    // 0x142619e3e: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x2f0;

    // 0x142619e53: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142619e73: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9549;

    // 0x142619e88: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x142619e9e: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe00;

    // 0x142619ec2: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9674;

    // 0x142619ed2: cmp esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x300;

    // 0x142619ee3: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142619f03: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9786;

    // 0x142619f28: cmp rax, r10
    *(bytes<0>*)<sym> = 0x170;

    // 0x142619f64: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9895;

    // 0x142619f68: cmp rax, r10
    *(bytes<0>*)<sym> = 0x174;

    // 0x14261a06c: mov qword ptr [r10 + rax], rcx
    *(uint64_t*)0x7fff001ff058 = v10193;

    // 0x14261a084: cmp r13, rax
    *(bytes<0>*)<sym> = t517;

    // 0x14261a099: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10240;

    // 0x14261a0b2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10257;

    // 0x14261a0cb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10274;

    // 0x14261a0e4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10291;

    // 0x14261a0f6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10306;

    // 0x14261a108: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10321;

    // 0x14261a11a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10336;

    // 0x14261a129: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10351;

    // 0x14261a135: and eax, edx
    *(bytes<0>*)<sym> = t518;

    // 0x14261a137: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
    *(uint64_t*)0x7fff001fee20 = v10369;

    // 0x14261a142: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v9942;

    // 0x14261a17b: cmp ecx, 1
    *(bytes<0>*)<sym> = 0x3dc3;

    // 0x14261a18d: mov dword ptr [rdi + r15], esi
    *(uint8_t*)0x7fff001fed0b = t526;
    *(uint8_t*)0x7fff001fed0a = t527;
    *(uint8_t*)0x7fff001fed09 = t528;
    *(uint32_t*)0x7fff001fed08 = t529;

    // 0x14261a2ca: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint32_t*)0x7fff001fed08 = 0x40003dc4;

    // 0x14261a2e4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2788f5e9019dcc44;

    // 0x14261a322: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t530;
    *(uint8_t*)0x7fff001fedae = t531;
    *(uint8_t*)0x7fff001fedad = t532;
    *(uint8_t*)0x7fff001fedac = t533;
    *(uint8_t*)0x7fff001fedab = t534;
    *(uint8_t*)0x7fff001fedaa = t535;
    *(uint8_t*)0x7fff001feda9 = t536;
    *(uint64_t*)0x7fff001feda8 = v10950;

    // 0x14261a333: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10972;

    // 0x14261a356: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xfe;
    *(uint8_t*)0x7fff001fedee = 0xdf;
    *(uint8_t*)0x7fff001feded = 0xf2;
    *(uint8_t*)0x7fff001fedec = 0xd3;
    *(uint8_t*)0x7fff001fedeb = 0x4e;
    *(uint8_t*)0x7fff001fedea = 0x1b;
    *(uint8_t*)0x7fff001fede9 = 0x7f;
    *(uint64_t*)0x7fff001fede8 = v11014;

    // 0x14261a422: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v11252;

    // 0x14261a42d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11272;

    // 0x14261a478: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3ae04d89732cbee0;

    // 0x14261a4ad: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11426;

    // 0x14261a50f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11550;

    // 0x14261a530: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v11594;

    // 0x14261a63c: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11900;

    // 0x14261a692: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xa7;
    *(uint8_t*)0x7fff001fedd6 = 0x19;
    *(uint8_t*)0x7fff001fedd5 = 0x5f;
    *(uint8_t*)0x7fff001fedd4 = 0xe5;
    *(uint8_t*)0x7fff001fedd3 = 0x16;
    *(uint8_t*)0x7fff001fedd2 = 0xb7;
    *(uint8_t*)0x7fff001fedd1 = 0xa0;
    *(uint64_t*)0x7fff001fedd0 = v12002;

    // 0x14261a6ad: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v12034;

    // 0x14261a6b4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t537;
    *(uint8_t*)0x7fff001fedb6 = t538;
    *(uint8_t*)0x7fff001fedb5 = t539;
    *(uint8_t*)0x7fff001fedb4 = t540;
    *(uint8_t*)0x7fff001fedb3 = t541;
    *(uint8_t*)0x7fff001fedb2 = t542;
    *(uint8_t*)0x7fff001fedb1 = t543;
    *(uint64_t*)0x7fff001fedb0 = v12053;

    // 0x14261a6fd: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xc0;
    *(uint8_t*)0x7fff001fedfe = 0x88;
    *(uint8_t*)0x7fff001fedfd = 0x22;
    *(uint8_t*)0x7fff001fedfc = 0x28;
    *(uint8_t*)0x7fff001fedfb = 0x2d;
    *(uint8_t*)0x7fff001fedfa = 0x7b;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v12172;

    // 0x14261a79a: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12326;

    // 0x14261a7ab: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12359;

    // 0x14261a7f9: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12441;

    // 0x14261a80b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12458;

    // 0x14261a835: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12502;

    // 0x14261a84d: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12527;

    // 0x14261a881: mov qword ptr [r9], r15
    *(uint8_t*)0x7fff001fee47 = 0xc0;
    *(uint8_t*)0x7fff001fee46 = 0x88;
    *(uint8_t*)0x7fff001fee45 = 0x22;
    *(uint8_t*)0x7fff001fee44 = 0x28;
    *(uint8_t*)0x7fff001fee43 = 0x2d;
    *(uint8_t*)0x7fff001fee42 = 0x7b;
    *(uint8_t*)0x7fff001fee41 = 0x4;
    *(uint64_t*)0x7fff001fee40 = v12172;

    // 0x14261a884: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t544;
    *(uint8_t*)0x7fff001fee4e = t545;
    *(uint8_t*)0x7fff001fee4d = t546;
    *(uint8_t*)0x7fff001fee4c = t547;
    *(uint8_t*)0x7fff001fee4b = t548;
    *(uint8_t*)0x7fff001fee4a = t549;
    *(uint8_t*)0x7fff001fee49 = t550;
    *(uint64_t*)0x7fff001fee48 = v12605;

    // 0x14261a89f: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12166;

    // 0x14261a8ad: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t551;
    *(uint8_t*)0x7fff001fee76 = t552;
    *(uint8_t*)0x7fff001fee75 = t553;
    *(uint8_t*)0x7fff001fee74 = t554;
    *(uint8_t*)0x7fff001fee73 = t555;
    *(uint8_t*)0x7fff001fee72 = t556;
    *(uint8_t*)0x7fff001fee71 = t557;
    *(uint64_t*)0x7fff001fee70 = v12673;

    // 0x14261a915: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12754;

    // 0x14261a92e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12787;

    // 0x14261a935: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12802;

    // 0x14261a958: mov qword ptr [r10 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v12850;

    // 0x14261a97b: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12896;

    // 0x14261a99a: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t558;
    *(uint8_t*)0x7fff001fede6 = t559;
    *(uint8_t*)0x7fff001fede5 = t560;
    *(uint8_t*)0x7fff001fede4 = t561;
    *(uint8_t*)0x7fff001fede3 = t562;
    *(uint8_t*)0x7fff001fede2 = t563;
    *(uint8_t*)0x7fff001fede1 = t564;
    *(uint64_t*)0x7fff001fede0 = v12929;

    // 0x14261a9bd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t565;
    *(uint8_t*)0x7fff001fed36 = t566;
    *(uint8_t*)0x7fff001fed35 = t567;
    *(uint8_t*)0x7fff001fed34 = t568;
    *(uint8_t*)0x7fff001fed33 = t569;
    *(uint8_t*)0x7fff001fed32 = t570;
    *(uint8_t*)0x7fff001fed31 = t571;
    *(uint64_t*)0x7fff001fed30 = v12959;

    // 0x14261aa0d: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v13053;

    // 0x14261aa29: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v13088;

    // 0x14261aa49: mov qword ptr [r10 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v13117;

    // 0x14261aa67: mov qword ptr [r10 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13174;

    // 0x14261aa86: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v13209;

    // 0x14261aaa5: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v13244;

    // 0x14261aac4: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v13279;

    // 0x14261aae3: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v13314;

    // 0x14261ab2a: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t572;
    *(uint8_t*)0x7fff001fefb6 = t573;
    *(uint8_t*)0x7fff001fefb5 = t574;
    *(uint8_t*)0x7fff001fefb4 = t575;
    *(uint8_t*)0x7fff001fefb3 = t576;
    *(uint8_t*)0x7fff001fefb2 = t577;
    *(uint8_t*)0x7fff001fefb1 = t578;
    *(uint64_t*)0x7fff001fefb0 = v13403;

    // 0x14261ab5f: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v13464;

    // 0x14261ab99: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint64_t*)0x7fff001fefe0 = v13529;

    // 0x14261abb8: mov qword ptr [r10 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x49;
    *(uint8_t*)0x7fff001fefe9 = 0xe5;
    *(uint64_t*)0x7fff001fefe8 = v13560;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v13677;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint8_t*)0x7fff001ff2d0 = 0x0;
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint128_t*)0x7fff001ff2c8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t579;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2c7 = v2644;
    *(uint8_t*)0x7fff001ff2c6 = v2645;
    *(uint8_t*)0x7fff001ff2c5 = v2646;
    *(uint8_t*)0x7fff001ff2c4 = v2647;
    *(uint8_t*)0x7fff001ff2c3 = v2648;
    *(uint8_t*)0x7fff001ff2c2 = v2649;
    *(uint8_t*)0x7fff001ff2c1 = v2650;
    *(uint8_t*)0x7fff001ff2c0 = v2651;
    *(uint8_t*)0x7fff001ff2bf = v13412;
    *(uint8_t*)0x7fff001ff2be = v13413;
    *(uint8_t*)0x7fff001ff2bd = v13414;
    *(uint8_t*)0x7fff001ff2bc = v13415;
    *(uint8_t*)0x7fff001ff2bb = v13416;
    *(uint8_t*)0x7fff001ff2ba = v13417;
    *(uint8_t*)0x7fff001ff2b9 = v13418;
    *(uint128_t*)0x7fff001ff2b8 = v13763;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t580;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff257 = v2494;
    *(uint8_t*)0x7fff001ff256 = v2495;
    *(uint8_t*)0x7fff001ff255 = v2496;
    *(uint8_t*)0x7fff001ff254 = v2497;
    *(uint8_t*)0x7fff001ff253 = v2498;
    *(uint8_t*)0x7fff001ff252 = v2499;
    *(uint8_t*)0x7fff001ff251 = v2500;
    *(uint8_t*)0x7fff001ff250 = v2501;
    *(uint8_t*)0x7fff001ff24f = v6618;
    *(uint8_t*)0x7fff001ff24e = v6619;
    *(uint8_t*)0x7fff001ff24d = v6620;
    *(uint8_t*)0x7fff001ff24c = v6621;
    *(uint8_t*)0x7fff001ff24b = v6622;
    *(uint8_t*)0x7fff001ff24a = v6623;
    *(uint8_t*)0x7fff001ff249 = v6624;
    *(uint128_t*)0x7fff001ff248 = v13974;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint8_t*)0x7fff001ff240 = 0x0;
    *(uint128_t*)0x7fff001ff238 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t581;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff237 = v2450;
    *(uint8_t*)0x7fff001ff236 = v2451;
    *(uint8_t*)0x7fff001ff235 = v2452;
    *(uint8_t*)0x7fff001ff234 = v2453;
    *(uint8_t*)0x7fff001ff233 = v2454;
    *(uint8_t*)0x7fff001ff232 = v2455;
    *(uint8_t*)0x7fff001ff231 = v2456;
    *(uint8_t*)0x7fff001ff22f = v2431;
    *(uint8_t*)0x7fff001ff22e = v2432;
    *(uint8_t*)0x7fff001ff22d = v2433;
    *(uint8_t*)0x7fff001ff22c = v2434;
    *(uint8_t*)0x7fff001ff22b = v2435;
    *(uint8_t*)0x7fff001ff22a = v2436;
    *(uint8_t*)0x7fff001ff229 = v2437;
    *(uint128_t*)0x7fff001ff228 = v14035;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint8_t*)0x7fff001ff210 = 0x0;
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x1;
    *(uint8_t*)0x7fff001ff20b = 0x40;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x3d;
    *(uint128_t*)0x7fff001ff208 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x2;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x0;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t582;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff187 = v2143;
    *(uint8_t*)0x7fff001ff186 = v2144;
    *(uint8_t*)0x7fff001ff185 = v2145;
    *(uint8_t*)0x7fff001ff184 = v2146;
    *(uint8_t*)0x7fff001ff183 = v2147;
    *(uint8_t*)0x7fff001ff182 = v2148;
    *(uint8_t*)0x7fff001ff181 = v2149;
    *(uint8_t*)0x7fff001ff180 = v2150;
    *(uint8_t*)0x7fff001ff17f = v12682;
    *(uint8_t*)0x7fff001ff17e = v12683;
    *(uint8_t*)0x7fff001ff17d = v12684;
    *(uint8_t*)0x7fff001ff17c = v12685;
    *(uint8_t*)0x7fff001ff17b = v12686;
    *(uint8_t*)0x7fff001ff17a = v12687;
    *(uint8_t*)0x7fff001ff179 = v12688;
    *(uint128_t*)0x7fff001ff178 = v14366;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t583;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff157 = v12627;
    *(uint8_t*)0x7fff001ff156 = v12628;
    *(uint8_t*)0x7fff001ff155 = v12629;
    *(uint8_t*)0x7fff001ff154 = v12630;
    *(uint8_t*)0x7fff001ff153 = v12631;
    *(uint8_t*)0x7fff001ff152 = v12632;
    *(uint8_t*)0x7fff001ff151 = v12633;
    *(uint8_t*)0x7fff001ff14f = v12616;
    *(uint8_t*)0x7fff001ff14e = v12617;
    *(uint8_t*)0x7fff001ff14d = v12618;
    *(uint8_t*)0x7fff001ff14c = v12619;
    *(uint8_t*)0x7fff001ff14b = v12620;
    *(uint8_t*)0x7fff001ff14a = v12621;
    *(uint8_t*)0x7fff001ff149 = v12622;
    *(uint128_t*)0x7fff001ff148 = v14457;

    // 0x142be825a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff148 = v14512;

    // 0x142be826b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff2ef = 0x80;
    *(uint8_t*)0x7fff001ff2ee = 0x47;
    *(uint8_t*)0x7fff001ff2ed = 0xdc;
    *(uint8_t*)0x7fff001ff2ec = 0x76;
    *(uint8_t*)0x7fff001ff2eb = 0xc6;
    *(uint8_t*)0x7fff001ff2ea = 0x1c;
    *(uint8_t*)0x7fff001ff2e9 = 0xe3;
    *(uint64_t*)0x7fff001ff2e8 = v14533;

    // 0x140a7b698: push rbp
    *(uint8_t*)0x7fff001ff137 = t584;
    *(uint8_t*)0x7fff001ff136 = t585;
    *(uint8_t*)0x7fff001ff135 = t586;
    *(uint8_t*)0x7fff001ff134 = t587;
    *(uint8_t*)0x7fff001ff133 = t588;
    *(uint8_t*)0x7fff001ff132 = t589;
    *(uint8_t*)0x7fff001ff131 = t590;
    *(uint64_t*)0x7fff001ff130 = v13673;

    // 0x140a7b6a7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001ff0f8 = v14594;

    // 0x140a7b6b0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001ff067 = t591;
    *(uint8_t*)0x7fff001ff066 = t592;
    *(uint8_t*)0x7fff001ff065 = t593;
    *(uint8_t*)0x7fff001ff064 = t594;
    *(uint8_t*)0x7fff001ff063 = t595;
    *(uint8_t*)0x7fff001ff062 = t596;
    *(uint8_t*)0x7fff001ff061 = t597;
    *(uint64_t*)0x7fff001ff060 = v14607;

    // 0x140a7b6bc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001ff0cf = t598;
    *(uint8_t*)0x7fff001ff0ce = t599;
    *(uint8_t*)0x7fff001ff0cd = t600;
    *(uint8_t*)0x7fff001ff0cc = t601;
    *(uint8_t*)0x7fff001ff0cb = t602;
    *(uint8_t*)0x7fff001ff0ca = t603;
    *(uint8_t*)0x7fff001ff0c9 = t604;
    *(uint64_t*)0x7fff001ff0c8 = v14620;

    // 0x140a7b6c5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001ff108 = v14633;

    // 0x140a7b6d9: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001ff0ef = 0x80;
    *(uint8_t*)0x7fff001ff0ee = 0x47;
    *(uint8_t*)0x7fff001ff0ed = 0xdc;
    *(uint8_t*)0x7fff001ff0ec = 0x76;
    *(uint8_t*)0x7fff001ff0eb = 0xc6;
    *(uint8_t*)0x7fff001ff0ea = 0x1c;
    *(uint8_t*)0x7fff001ff0e9 = 0xe3;
    *(uint64_t*)0x7fff001ff0e8 = v14648;

    // 0x140a7b6f7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1e088d9b46e59337;

    // 0x140a7b6fa: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001ff12e = 0x0;

    // 0x140a7b70b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1e088d9b46e59338;

    // 0x140a7b734: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint64_t*)0x7fff001ff058 = v14733;

    // 0x140a7b73f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001ff100 = v14746;

    // 0x140a7b74b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x7f;
    *(uint8_t*)0x7fff001ff0d4 = 0xff;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x1f;
    *(uint8_t*)0x7fff001ff0d1 = 0xf0;
    *(uint64_t*)0x7fff001ff0d0 = v14761;

    // 0x140a7b757: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x1;
    *(uint8_t*)0x7fff001ff0c3 = 0x40;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x3d;
    *(uint64_t*)0x7fff001ff0c0 = v14774;

    // 0x140a7b763: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001ff04f = t605;
    *(uint8_t*)0x7fff001ff04e = t606;
    *(uint8_t*)0x7fff001ff04d = t607;
    *(uint8_t*)0x7fff001ff04c = t608;
    *(uint8_t*)0x7fff001ff04b = t609;
    *(uint8_t*)0x7fff001ff04a = t610;
    *(uint8_t*)0x7fff001ff049 = t611;
    *(uint64_t*)0x7fff001ff048 = v14787;

    // 0x140a7b772: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v14800;

    // 0x140a7b77e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001ff0bf = t612;
    *(uint8_t*)0x7fff001ff0be = t613;
    *(uint8_t*)0x7fff001ff0bd = t614;
    *(uint8_t*)0x7fff001ff0bc = t615;
    *(uint8_t*)0x7fff001ff0bb = t616;
    *(uint8_t*)0x7fff001ff0ba = t617;
    *(uint8_t*)0x7fff001ff0b9 = t618;
    *(uint64_t*)0x7fff001ff0b8 = v14813;

    // 0x140a7b792: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001ff120 = 0x0;

    // 0x140a7b795: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x7f;
    *(uint8_t*)0x7fff001ff044 = 0xff;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x1f;
    *(uint8_t*)0x7fff001ff041 = 0xf1;
    *(uint64_t*)0x7fff001ff040 = v14489;

    // 0x140a7b7a4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001ff03f = t619;
    *(uint8_t*)0x7fff001ff03e = t620;
    *(uint8_t*)0x7fff001ff03d = t621;
    *(uint8_t*)0x7fff001ff03c = t622;
    *(uint8_t*)0x7fff001ff03b = t623;
    *(uint8_t*)0x7fff001ff03a = t624;
    *(uint8_t*)0x7fff001ff039 = t625;
    *(uint64_t*)0x7fff001ff038 = v14848;

    // 0x140a7b7b3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v14861;

    // 0x140a7b7bb: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001ff110 = v14874;

    // 0x140a7b7d7: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint32_t*)0x7fff001ff0f0 = 0x0;

    // 0x140a7b7e5: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint32_t*)0x7fff001ff0f4 = 0x0;

    // 0x140a7b81d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v14975;

    // 0x140a7b827: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v14646;

    // 0x140a7b841: cmp r13, rcx
    *(bytes<0>*)<sym> = v15008;

    // 0x140a7b855: cmp rax, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7b86f: mov qword ptr [rax + r13], r9
    *(uint64_t*)0x7fff001ff030 = v14826;

    // 0x140a7b880: cmp rax, rcx
    *(bytes<0>*)<sym> = v15147;

    // 0x140a7b89f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001ff118 = v14709;

    // 0x140a7b8b4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7b96e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v15465;

    // 0x140a7b9ba: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v15554;

    // 0x140a7ba01: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd22236df967ca6f5;

    // 0x140a7ba04: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff12f = 0x1;

    // 0x140a7ba15: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd22236df967ca6f6;

    // 0x140a7ba5e: cmp ecx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7bb92: imul esi, dword ptr [rbp - 0x68], 0x90190fa9
    *(bytes<0>*)<sym> = t626;

    // 0x140a7bb99: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001ff107 = t627;
    *(uint8_t*)0x7fff001ff106 = t628;
    *(uint8_t*)0x7fff001ff105 = t629;
    *(uint8_t*)0x7fff001ff104 = t630;
    *(uint8_t*)0x7fff001ff103 = t631;
    *(uint8_t*)0x7fff001ff102 = t632;
    *(uint8_t*)0x7fff001ff101 = t633;
    *(uint64_t*)0x7fff001ff100 = v16108;

    // 0x140a7bba0: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v15784;

    // 0x140a7bba7: sub r11d, edi
    *(bytes<0>*)<sym> = t634;

    // 0x140a7bbaa: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001ff120 = v15681;

    // 0x140a7bbd3: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v14889;

    // 0x140a7bc08: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5498dac43b381ed9;

    // 0x140a7bc48: mov dword ptr [r8 + rdi], r11d
    *(uint32_t*)0x7fff001ff030 = 0x1;

    // 0x140a7bc4f: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v16333;

    // 0x140a7bd08: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001ff097 = 0x86;
    *(uint8_t*)0x7fff001ff096 = 0x67;
    *(uint8_t*)0x7fff001ff095 = 0x34;
    *(uint8_t*)0x7fff001ff094 = 0x99;
    *(uint8_t*)0x7fff001ff093 = 0x37;
    *(uint8_t*)0x7fff001ff092 = 0xc0;
    *(uint8_t*)0x7fff001ff091 = 0xd;
    *(uint64_t*)0x7fff001ff090 = v16552;

    // 0x140a7bd29: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001ff08f = 0x1a;
    *(uint8_t*)0x7fff001ff08e = 0xcc;
    *(uint8_t*)0x7fff001ff08d = 0x27;
    *(uint8_t*)0x7fff001ff08c = 0xe8;
    *(uint8_t*)0x7fff001ff08b = 0x78;
    *(uint8_t*)0x7fff001ff08a = 0x67;
    *(uint8_t*)0x7fff001ff089 = 0xba;
    *(uint64_t*)0x7fff001ff088 = v16590;

    // 0x140a7bd37: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001ff0ff = 0x5a;
    *(uint8_t*)0x7fff001ff0fe = 0x40;
    *(uint8_t*)0x7fff001ff0fd = 0x29;
    *(uint8_t*)0x7fff001ff0fc = 0x84;
    *(uint8_t*)0x7fff001ff0fb = 0x46;
    *(uint8_t*)0x7fff001ff0fa = 0x18;
    *(uint8_t*)0x7fff001ff0f9 = 0xb0;
    *(uint64_t*)0x7fff001ff0f8 = v16612;

    // 0x140a7bd49: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v16637;

    // 0x140a7bd93: mov qword ptr [r13 + rcx], rbx
    *(uint8_t*)0x7fff001ff037 = 0xb4;
    *(uint8_t*)0x7fff001ff036 = 0x2a;
    *(uint8_t*)0x7fff001ff035 = 0xbd;
    *(uint8_t*)0x7fff001ff034 = 0xe;
    *(uint8_t*)0x7fff001ff033 = 0xc1;
    *(uint8_t*)0x7fff001ff032 = 0x15;
    *(uint8_t*)0x7fff001ff031 = 0x78;
    *(uint64_t*)0x7fff001ff030 = v15882;

    // 0x140a7bdb2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001ff09f = 0x6d;
    *(uint8_t*)0x7fff001ff09e = 0x78;
    *(uint8_t*)0x7fff001ff09d = 0x8e;
    *(uint8_t*)0x7fff001ff09c = 0x55;
    *(uint8_t*)0x7fff001ff09b = 0x8c;
    *(uint8_t*)0x7fff001ff09a = 0x9a;
    *(uint8_t*)0x7fff001ff099 = 0xb9;
    *(uint64_t*)0x7fff001ff098 = v16760;

    // 0x140a7bdc8: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001ff110 = v16784;

    // 0x140a7be91: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint64_t*)0x7fff001ff118 = v17033;

    // 0x140a7bea8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd2627832539b3078;

    // 0x140a7beef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc3a2709b700f9e8a;

    // 0x140a7bf34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6a5726ba148aa9a8;

    // 0x140a7bfa3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff127 = 0x20;
    *(uint8_t*)0x7fff001ff126 = 0x39;
    *(uint8_t*)0x7fff001ff125 = 0xde;
    *(uint8_t*)0x7fff001ff124 = 0x7e;
    *(uint8_t*)0x7fff001ff123 = 0x2f;
    *(uint8_t*)0x7fff001ff122 = 0x5e;
    *(uint8_t*)0x7fff001ff121 = 0xcc;
    *(uint64_t*)0x7fff001ff120 = v17379;

    // 0x140a7c0d4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint64_t*)0x7fff001ff108 = v17763;

    // 0x140a7c128: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v17797;

    // 0x140a7c15a: shr eax, cl
    *(bytes<0>*)<sym> = t635;

    // 0x140a7c200: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7c209: cmp rdi, rcx
    *(bytes<0>*)<sym> = v18104;

    // 0x140a7c2ca: mov qword ptr [r10], r13
    *(uint8_t*)0x7fff001ff14f = 0x20;
    *(uint8_t*)0x7fff001ff14e = 0x39;
    *(uint8_t*)0x7fff001ff14d = 0xde;
    *(uint8_t*)0x7fff001ff14c = 0x7e;
    *(uint8_t*)0x7fff001ff14b = 0x2f;
    *(uint8_t*)0x7fff001ff14a = 0x5e;
    *(uint8_t*)0x7fff001ff149 = 0xcc;
    *(uint64_t*)0x7fff001ff148 = v18381;

    // 0x140a7c2cd: mov qword ptr [r10 + 8], r8
    *(uint8_t*)0x7fff001ff157 = t636;
    *(uint8_t*)0x7fff001ff156 = t637;
    *(uint8_t*)0x7fff001ff155 = t638;
    *(uint8_t*)0x7fff001ff154 = t639;
    *(uint8_t*)0x7fff001ff153 = t640;
    *(uint8_t*)0x7fff001ff152 = t641;
    *(uint8_t*)0x7fff001ff151 = t642;
    *(uint64_t*)0x7fff001ff150 = v17962;

    // 0x140a7c2d1: mov qword ptr [r10 + 0x30], r9
    *(uint8_t*)0x7fff001ff17f = t643;
    *(uint8_t*)0x7fff001ff17e = t644;
    *(uint8_t*)0x7fff001ff17d = t645;
    *(uint8_t*)0x7fff001ff17c = t646;
    *(uint8_t*)0x7fff001ff17b = t647;
    *(uint8_t*)0x7fff001ff17a = t648;
    *(uint8_t*)0x7fff001ff179 = t649;
    *(uint64_t*)0x7fff001ff178 = v18010;

    // 0x140a7c2d5: mov qword ptr [r10 + 0xa8], r12
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x7f;
    *(uint8_t*)0x7fff001ff1f4 = 0xff;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x1f;
    *(uint8_t*)0x7fff001ff1f1 = 0xf0;
    *(uint64_t*)0x7fff001ff1f0 = v18050;

    // 0x140a7c2dc: mov qword ptr [r10 + 0xe8], r15
    *(uint8_t*)0x7fff001ff237 = t650;
    *(uint8_t*)0x7fff001ff236 = t651;
    *(uint8_t*)0x7fff001ff235 = t652;
    *(uint8_t*)0x7fff001ff234 = t653;
    *(uint8_t*)0x7fff001ff233 = t654;
    *(uint8_t*)0x7fff001ff232 = t655;
    *(uint8_t*)0x7fff001ff231 = t656;
    *(uint64_t*)0x7fff001ff230 = v18261;

    // 0x140a7c2e3: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint64_t*)0x7fff001ff238 = v18325;

    // 0x140a7c302: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint64_t*)0x7fff001ff248 = v18480;

    // 0x140a7c393: cmp r15, rcx
    *(bytes<0>*)<sym> = t657;

    // 0x140a7c39a: cmp r15, r10
    *(bytes<0>*)<sym> = t658;

    // 0x140a7c39d: sbb edi, 0
    *(bytes<0>*)<sym> = t659;

    // 0x140a7c3d5: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001ff2bf = t660;
    *(uint8_t*)0x7fff001ff2be = t661;
    *(uint8_t*)0x7fff001ff2bd = t662;
    *(uint8_t*)0x7fff001ff2bc = t663;
    *(uint8_t*)0x7fff001ff2bb = t664;
    *(uint8_t*)0x7fff001ff2ba = t665;
    *(uint8_t*)0x7fff001ff2b9 = t666;
    *(uint64_t*)0x7fff001ff2b8 = v18740;

    // 0x140a7c3ff: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff2e7 = 0x88;
    *(uint8_t*)0x7fff001ff2e6 = 0xdb;
    *(uint8_t*)0x7fff001ff2e5 = 0xb0;
    *(uint8_t*)0x7fff001ff2e4 = 0xb;
    *(uint8_t*)0x7fff001ff2e3 = 0xd6;
    *(uint8_t*)0x7fff001ff2e2 = 0xd;
    *(uint8_t*)0x7fff001ff2e1 = 0xdc;
    *(uint64_t*)0x7fff001ff2e0 = v18783;

    // 0x14041e848: call 0x14038d18e
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x1;
    *(uint8_t*)0x7fff001ff143 = 0x40;
    *(uint8_t*)0x7fff001ff142 = 0x41;
    *(uint8_t*)0x7fff001ff141 = 0xe8;
    *(uint64_t*)0x7fff001ff140 = 0x14041e84d;
```
