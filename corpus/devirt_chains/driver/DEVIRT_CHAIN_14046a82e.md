# Devirtualized pseudocode — chain driver_14046a82e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046a82e` |
| seed | `0xfa020c4947aa1e4e` |
| insns_emulated | `3844` |
| expected_insns | `1140` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1091 |
| raw mem_writes | 6601 |
| stmts after lifting | 2566 |
| constant-only writes before fold | 1390 |
| constant-only writes after fold  | 1390 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 708 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a6e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2820)
    t2 = (v2830 - v2794)
    t3 = (v2842 + v2832)
    t4 = (v2850 * v2828)
    t5 = (v2904 + v2794)
    t6 = (v2906 + v2813)
    t7 = (v2933 - v2794)
    t8 = (v2852 + v2935)
    t9 = (v2943 - v2865)
   t10 = (v2865 + v2914)
   t11 = (v3214 + v2832)
   t12 = (v3222 * v2869)
   t13 = (v3214 + v2935)
   t14 = (v3230 - v3226)
   t15 = (v3205 + v2794)
   t16 = (v3246 + v3226)
   t17 = (v3328 + v2832)
   t18 = (v3336 * v2869)
   t19 = (v3319 + v3338)
   t20 = (v3344 - v3351)
   t21 = (v3367 + v3359)
   t22 = (v3328 + v2935)
   t23 = (v3439 - v3338)
   t24 = (v3351 + v2794)
   t25 = (v3567 + v2832)
   t26 = (v3575 * v3224)
   t27 = (v3567 + v2935)
   t28 = (v3581 - v3577)
   t29 = (v3558 + v2794)
   t30 = (v3597 + v3577)
   t31 = (v2832 + v3651)
   t32 = (v3651 + v2935)
   t33 = (v3659 * v3224)
   t34 = (v3667 - v3675)
   t35 = (v3642 + v2794)
   t36 = (v3689 + v3675)
   t37 = (v3853 * v3679)
   t38 = (v3869 - v3855)
   t39 = (v3885 + v3855)
   t40 = (v3932 * v3679)
   t41 = (v3940 + v3915)
   t42 = (v3861 - v3957)
   t43 = (v3965 + v3930)
   t44 = (v3957 + v3833)
   t45 = (v3998 - v3990)
   t46 = (v4000 + v3983)
   t47 = (v4030 + v4022)
   t48 = (v4142 * v3944)
   t49 = (v4132 - v4150)
   t50 = (v4162 + v4154)
   t51 = (v4296 + v4289)
   t52 = (v4338 + v4150)
   t53 = (v4331 - v4340)
   t54 = (v4389 + v4381)
   t55 = (v4150 + v4130)
   t56 = zext<?>(v5010)
   t57 = (v5108 * v5106)
   t58 = (v5442 ^ v5438)
   t59 = (v5444 * v5438)
   t60 = (v5455 >> 0x3c)
   t61 = (v5483 >> 0x34)
   t62 = zext<?>(v5494)
   t63 = (v5487 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
   t64 = (v5526 ^ v5524)
   t65 = (v5528 * v5524)
   t66 = (v5539 >> 0x3c)
   t67 = (v5548 >> 0x34)
   t68 = zext<?>(v5559)
   t69 = (v5552 >> (zext<64>(extract<7:0>(v5541)) & 0x3f))
   t70 = (v5497 ^ v5451)
   t71 = (v5569 * v5438)
   t72 = (v5562 ^ v5535)
   t73 = (v5580 * v5524)
   t74 = (v5099 * v5591)
   t75 = (v5599 + v5593)
   t76 = (v5662 + v5641)
   t77 = (v5576 ^ v5587)
   t78 = concat(0x0, ((v5700 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v5704)
   t80 = (v5718 ^ v5714)
   t81 = (v5720 * v5714)
   t82 = (v5731 >> 0x3c)
   t83 = (v5740 >> 0x34)
   t84 = zext<?>(v5751)
   t85 = (v5744 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
   t86 = (v5754 ^ v5727)
   t87 = (v5761 * v5714)
   t88 = (v5768 ^ v5587)
   t89 = concat(extract<63:8>(v5440), ((v5787 == 1) ? 0x1 : 0x0))
   t90 = (v5797 ^ v5795)
   t91 = (v5799 * v5795)
   t92 = (v5810 >> 0x3c)
   t93 = (v5819 >> 0x34)
   t94 = zext<?>(v5830)
   t95 = (v5823 >> (zext<64>(extract<7:0>(v5812)) & 0x3f))
   t96 = (v5833 ^ v5806)
   t97 = (v5840 * v5795)
   t98 = concat(extract<63:8>(v5851), (((v5700 == 1) ? 0x1 : 0x0) & ((v5787 == 1) ? 0x1 : 0x0)))
   t99 = concat(extract<63:8>(v5851), 0x0)
  t100 = (v5847 ^ v5587)
  t101 = concat(0x0, ((v5889 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v5893)
  t103 = (v5905 ^ v5903)
  t104 = (v5907 * v5903)
  t105 = (v5918 >> 0x3c)
  t106 = (v5927 >> 0x34)
  t107 = zext<?>(v5938)
  t108 = (v5931 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
  t109 = (v5941 ^ v5914)
  t110 = (v5948 * v5903)
  t111 = (v5955 ^ v5587)
  t112 = (v5641 + v5959)
  t113 = (v5998 + v5990)
  t114 = (v6059 ^ v6055)
  t115 = (v6061 * v6055)
  t116 = (v6072 >> 0x3c)
  t117 = (v6111 >> 0x4)
  t118 = zext<?>(v6122)
  t119 = (v6115 >> (zext<64>(extract<7:0>(v6074)) & 0x3f))
  t120 = (v6132 + v6047)
  t121 = (v6144 ^ v6142)
  t122 = (v6146 * v6142)
  t123 = (v6157 >> 0x3c)
  t124 = (v6166 >> 0x4)
  t125 = zext<?>(v6177)
  t126 = (v6170 >> (zext<64>(extract<7:0>(v6159)) & 0x3f))
  t127 = (v6125 ^ v6068)
  t128 = (v6187 * v6055)
  t129 = (v6180 ^ v6153)
  t130 = (v6198 * v6142)
  t131 = (v6194 ^ v6205)
  t132 = concat(0x0, ((v6259 == 1) ? 0x1 : 0x0))
  t133 = (v6265 ^ v6263)
  t134 = (v6267 * v6263)
  t135 = (v6278 >> 0x3c)
  t136 = (v6287 >> 0x4)
  t137 = zext<?>(v6298)
  t138 = (v6291 >> (zext<64>(extract<7:0>(v6280)) & 0x3f))
  t139 = (v6301 ^ v6274)
  t140 = (v6308 * v6263)
  t141 = (v6315 ^ v6205)
  t142 = concat(0x0, ((v6334 == 1) ? 0x1 : 0x0))
  t143 = (v6344 ^ v6342)
  t144 = (v6346 * v6342)
  t145 = (v6357 >> 0x3c)
  t146 = (v6366 >> 0x4)
  t147 = zext<?>(v6377)
  t148 = (v6370 >> (zext<64>(extract<7:0>(v6359)) & 0x3f))
  t149 = (v6380 ^ v6353)
  t150 = (v6387 * v6342)
  t151 = zext<?>(v6398)
  t152 = concat(extract<63:8>(v6399), (((v6259 == 1) ? 0x1 : 0x0) & ((v6334 == 1) ? 0x1 : 0x0)))
  t153 = concat(extract<63:8>(v6399), 0x0)
  t154 = (v6394 ^ v6205)
  t155 = concat(0x0, ((v6437 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v6441)
  t157 = (v6453 ^ v6451)
  t158 = (v6455 * v6451)
  t159 = (v6466 >> 0x3c)
  t160 = (v6475 >> 0x4)
  t161 = zext<?>(v6486)
  t162 = (v6479 >> (zext<64>(extract<7:0>(v6468)) & 0x3f))
  t163 = (v6489 ^ v6462)
  t164 = (v6496 * v6451)
  t165 = (v6503 ^ v6205)
  t166 = (v5641 + v6507)
  t167 = (v6557 + v6549)
  t168 = (v6567 + v2988)
  t169 = (v6603 + v6601)
  t170 = zext<?>(v6647)
  t171 = zext<?>(v6650)
  t172 = (v6651 + v6651)
  t173 = (v6645 + v6666)
  t174 = (v6668 - v6658)
  t175 = (v6670 & v6708)
  t176 = (v6672 & v6708)
  t177 = (v6728 * v6765)
  t178 = (v6787 >> 0x26)
  t179 = (v6645 >> 0x25)
  t180 = zext<?>(v6803)
  t181 = concat(0x0, (((~(v6820) & ~(v6824)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v6828)
  t183 = zext<?>(v6844)
  t184 = zext<?>(v6853)
  t185 = zext<?>(v6870)
  t186 = (v6871 << 0x26)
  t187 = (v6717 - v6862)
  t188 = (v6886 + v6879)
  t189 = (v6902 * v6724)
  t190 = (v6904 - v6862)
  t191 = (v6982 * v6984)
  t192 = (v6984 - v6990)
  t193 = (v6992 * v6964)
  t194 = (v6986 - v6990)
  t195 = (v6990 + v7000)
  t196 = (v7004 - v7000)
  t197 = (v7051 * v7053)
  t198 = zext<?>(v7122)
  t199 = concat(extract<63:8>(v7123), (((v6437 == 1) ? 0x1 : 0x0) & ((v6334 == 1) ? 0x1 : 0x0)))
  t200 = concat(extract<63:8>(v7123), 0x0)
  t201 = zext<?>(v7168)
  t202 = concat(extract<63:8>(v7169), (((v5889 == 1) ? 0x1 : 0x0) & ((v5787 == 1) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v7169), 0x0)
  t204 = zext<?>(v7187)
  t205 = (v7796 * v7787)
  t206 = (v8010 * v8012)
  t207 = (v8041 * v8043)
  t208 = (v8072 + v2796)
  t209 = (v8074 - v2794)
  t210 = (v8082 * v7787)
  t211 = (v8090 + v2914)
  t212 = (v8120 * v8122)
  t213 = (v8128 * v8122)
  t214 = (v8113 * v8136)
  t215 = (v8124 - v8150)
  t216 = (v8170 - v8150)
  t217 = (v8130 - v8150)
  t218 = (v8317 - v8309)
  t219 = (v8327 + v8319)
  t220 = (v8414 + v6507)
  t221 = (v8443 * v8451)
  t222 = (v8459 * v8451)
  t223 = (v8471 + v8467)
  t224 = (v8495 + v8493)
  t225 = (v8453 + v3066)
  t226 = (v8533 + v8525)
  t227 = (v8535 + v7607)
  t228 = (v8719 * v8717)
  t229 = (v8725 >> 0x20)
  t230 = (v8734 >> 0x3c)
  t231 = (v8727 >> (zext<64>(extract<7:0>(v8736)) & 0x3f))
  t232 = (v8743 ^ v8721)
  t233 = (v8752 * v8717)
  t234 = (v8759 ^ v8713)
  t235 = (v8715 << 0x30)
  t236 = (v8770 | v8609)
  t237 = (v8784 * v8763)
  t238 = -(v8786)
  t239 = (v8802 * v8763)
  t240 = (v8808 ^ v8713)
  t241 = (v8810 ^ v8804)
  t242 = (v8824 * v8763)
  t243 = (v8830 - v8826)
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
  t328 = extract<63:56>(v2796)
  t329 = extract<55:48>(v2796)
  t330 = extract<47:40>(v2796)
  t331 = extract<39:32>(v2796)
  t332 = extract<31:24>(v2796)
  t333 = extract<23:16>(v2796)
  t334 = extract<15:8>(v2796)
  t335 = (extract<31:0>(v2796) >> 0x1f)
  t336 = extract<63:56>(v2914)
  t337 = extract<55:48>(v2914)
  t338 = extract<47:40>(v2914)
  t339 = extract<39:32>(v2914)
  t340 = extract<31:24>(v2914)
  t341 = extract<23:16>(v2914)
  t342 = extract<15:8>(v2914)
  t343 = extract<63:56>(v3001)
  t344 = extract<55:48>(v3001)
  t345 = extract<47:40>(v3001)
  t346 = extract<39:32>(v3001)
  t347 = extract<31:24>(v3001)
  t348 = extract<23:16>(v3001)
  t349 = extract<15:8>(v3001)
  t350 = extract<63:56>(v3014)
  t351 = extract<55:48>(v3014)
  t352 = extract<47:40>(v3014)
  t353 = extract<39:32>(v3014)
  t354 = extract<31:24>(v3014)
  t355 = extract<23:16>(v3014)
  t356 = extract<15:8>(v3014)
  t357 = extract<63:56>(v3040)
  t358 = extract<55:48>(v3040)
  t359 = extract<47:40>(v3040)
  t360 = extract<39:32>(v3040)
  t361 = extract<31:24>(v3040)
  t362 = extract<23:16>(v3040)
  t363 = extract<15:8>(v3040)
  t364 = extract<63:56>(v3053)
  t365 = extract<55:48>(v3053)
  t366 = extract<47:40>(v3053)
  t367 = extract<39:32>(v3053)
  t368 = extract<31:24>(v3053)
  t369 = extract<23:16>(v3053)
  t370 = extract<15:8>(v3053)
  t371 = extract<63:56>(v3105)
  t372 = extract<55:48>(v3105)
  t373 = extract<47:40>(v3105)
  t374 = extract<39:32>(v3105)
  t375 = extract<31:24>(v3105)
  t376 = extract<23:16>(v3105)
  t377 = extract<15:8>(v3105)
  t378 = extract<63:56>(v3131)
  t379 = extract<55:48>(v3131)
  t380 = extract<47:40>(v3131)
  t381 = extract<39:32>(v3131)
  t382 = extract<31:24>(v3131)
  t383 = extract<23:16>(v3131)
  t384 = extract<15:8>(v3131)
  t385 = extract<63:56>(v3144)
  t386 = extract<55:48>(v3144)
  t387 = extract<47:40>(v3144)
  t388 = extract<39:32>(v3144)
  t389 = extract<31:24>(v3144)
  t390 = extract<23:16>(v3144)
  t391 = extract<15:8>(v3144)
  t392 = extract<63:56>(v3157)
  t393 = extract<55:48>(v3157)
  t394 = extract<47:40>(v3157)
  t395 = extract<39:32>(v3157)
  t396 = extract<31:24>(v3157)
  t397 = extract<23:16>(v3157)
  t398 = extract<15:8>(v3157)
  t399 = extract<63:56>(v3170)
  t400 = extract<55:48>(v3170)
  t401 = extract<47:40>(v3170)
  t402 = extract<39:32>(v3170)
  t403 = extract<31:24>(v3170)
  t404 = extract<23:16>(v3170)
  t405 = extract<15:8>(v3170)
  t406 = extract<63:56>(v3627)
  t407 = extract<55:48>(v3627)
  t408 = extract<47:40>(v3627)
  t409 = extract<39:32>(v3627)
  t410 = extract<31:24>(v3627)
  t411 = extract<23:16>(v3627)
  t412 = extract<15:8>(v3627)
  t413 = extract<63:56>(v2794)
  t414 = extract<55:48>(v2794)
  t415 = extract<47:40>(v2794)
  t416 = extract<39:32>(v2794)
  t417 = extract<31:24>(v2794)
  t418 = extract<23:16>(v2794)
  t419 = extract<15:8>(v2794)
  t420 = extract<63:56>(v3679)
  t421 = extract<55:48>(v3679)
  t422 = extract<47:40>(v3679)
  t423 = extract<39:32>(v3679)
  t424 = extract<31:24>(v2820)
  t425 = extract<23:16>(v2820)
  t426 = extract<15:8>(v2820)
  t427 = extract<63:56>(v4438)
  t428 = extract<55:48>(v4438)
  t429 = extract<47:40>(v4438)
  t430 = extract<39:32>(v4438)
  t431 = extract<31:24>(v4438)
  t432 = extract<23:16>(v4438)
  t433 = extract<15:8>(v4438)
  t434 = (0x1 & v2820)
  t435 = extract<63:56>(v5011)
  t436 = extract<55:48>(v5011)
  t437 = extract<47:40>(v5011)
  t438 = extract<39:32>(v5011)
  t439 = extract<31:24>(v5010)
  t440 = extract<23:16>(v5010)
  t441 = extract<15:8>(v5010)
  t442 = extract<63:56>(v5110)
  t443 = extract<55:48>(v5110)
  t444 = extract<47:40>(v5110)
  t445 = extract<39:32>(v5110)
  t446 = extract<31:24>(v5110)
  t447 = extract<23:16>(v5110)
  t448 = extract<15:8>(v5110)
  t449 = extract<31:0>(v5457)
  t450 = extract<31:0>(v5541)
  t451 = (v5678 - v5685)
  t452 = extract<31:0>(v5702)
  t453 = ((v5700 == 1) ? 0x1 : 0x0)
  t454 = extract<31:0>(v5733)
  t455 = (v5772 - v5779)
  t456 = ((v5787 == 1) ? 0x1 : 0x0)
  t457 = extract<31:0>(v5812)
  t458 = (v5867 - v5874)
  t459 = extract<31:0>(v5891)
  t460 = ((v5889 == 1) ? 0x1 : 0x0)
  t461 = extract<31:0>(v5920)
  t462 = extract<63:56>(v5959)
  t463 = extract<55:48>(v5959)
  t464 = extract<47:40>(v5959)
  t465 = extract<39:32>(v5959)
  t466 = extract<31:24>(v5959)
  t467 = extract<23:16>(v5959)
  t468 = extract<15:8>(v5959)
  t469 = extract<31:0>(v6074)
  t470 = extract<31:0>(v6159)
  t471 = (v6237 - v6244)
  t472 = extract<31:0>(v6280)
  t473 = (v6319 - v6326)
  t474 = ((v6334 == 1) ? 0x1 : 0x0)
  t475 = extract<31:0>(v6359)
  t476 = extract<31:0>(v6261)
  t477 = (v6415 - v6422)
  t478 = extract<31:0>(v6439)
  t479 = ((v6437 == 1) ? 0x1 : 0x0)
  t480 = extract<31:0>(v6468)
  t481 = extract<63:56>(v6507)
  t482 = extract<55:48>(v6507)
  t483 = extract<47:40>(v6507)
  t484 = extract<39:32>(v6507)
  t485 = extract<31:24>(v6507)
  t486 = extract<23:16>(v6507)
  t487 = extract<15:8>(v6507)
  t488 = extract<63:56>(v6626)
  t489 = extract<55:48>(v6626)
  t490 = extract<47:40>(v6626)
  t491 = extract<39:32>(v6626)
  t492 = extract<31:24>(v6626)
  t493 = extract<23:16>(v6626)
  t494 = extract<15:8>(v6626)
  t495 = extract<31:0>(v6645)
  t496 = (v6647 & 0xae3ba4e7)
  t497 = extract<63:56>(v6765)
  t498 = extract<55:48>(v6765)
  t499 = extract<47:40>(v6765)
  t500 = extract<39:32>(v6765)
  t501 = (extract<31:0>(v6796) & 0x38b879c)
  t502 = (v6717 - v6710)
  t503 = (extract<31:0>(v6826) | v6803)
  t504 = (v6710 - v6666)
  t505 = (extract<31:0>(v6789) + zext<?>(v6838))
  t506 = (v6844 - v6828)
  t507 = (v6853 + 0x3c5c3ce)
  t508 = extract<63:56>(v6964)
  t509 = extract<55:48>(v6964)
  t510 = extract<47:40>(v6964)
  t511 = extract<39:32>(v6964)
  t512 = extract<63:56>(v7063)
  t513 = extract<55:48>(v7063)
  t514 = extract<47:40>(v7063)
  t515 = extract<39:32>(v7063)
  t516 = extract<31:24>(v7063)
  t517 = extract<23:16>(v7063)
  t518 = extract<15:8>(v7063)
  t519 = extract<63:56>(v7607)
  t520 = extract<55:48>(v7607)
  t521 = extract<47:40>(v7607)
  t522 = extract<39:32>(v7607)
  t523 = extract<31:24>(v7607)
  t524 = extract<23:16>(v7607)
  t525 = extract<15:8>(v7607)
  t526 = extract<63:56>(v6942)
  t527 = extract<55:48>(v6942)
  t528 = extract<47:40>(v6942)
  t529 = extract<39:32>(v6942)
  t530 = extract<31:24>(v6942)
  t531 = extract<23:16>(v6942)
  t532 = extract<15:8>(v6942)
  t533 = extract<63:56>(v7043)
  t534 = extract<55:48>(v7043)
  t535 = extract<47:40>(v7043)
  t536 = extract<39:32>(v7043)
  t537 = extract<31:24>(v7043)
  t538 = extract<23:16>(v7043)
  t539 = extract<15:8>(v7043)
  t540 = extract<63:56>(v7642)
  t541 = extract<55:48>(v7642)
  t542 = extract<47:40>(v7642)
  t543 = extract<39:32>(v7642)
  t544 = extract<31:24>(v7642)
  t545 = extract<23:16>(v7642)
  t546 = extract<15:8>(v7642)
  t547 = extract<63:56>(v7808)
  t548 = extract<55:48>(v7808)
  t549 = extract<47:40>(v7808)
  t550 = extract<39:32>(v7808)
  t551 = extract<31:24>(v7808)
  t552 = extract<23:16>(v7808)
  t553 = extract<15:8>(v7808)
  t554 = extract<63:56>(v8022)
  t555 = extract<55:48>(v8022)
  t556 = extract<47:40>(v8022)
  t557 = extract<39:32>(v8022)
  t558 = extract<31:24>(v8022)
  t559 = extract<23:16>(v8022)
  t560 = extract<15:8>(v8022)
  t561 = extract<63:56>(v8053)
  t562 = extract<55:48>(v8053)
  t563 = extract<47:40>(v8053)
  t564 = extract<39:32>(v8053)
  t565 = extract<31:24>(v8053)
  t566 = extract<23:16>(v8053)
  t567 = extract<15:8>(v8053)
  t568 = extract<63:56>(v8094)
  t569 = extract<55:48>(v8094)
  t570 = extract<47:40>(v8094)
  t571 = extract<39:32>(v8094)
  t572 = extract<31:24>(v8094)
  t573 = extract<23:16>(v8094)
  t574 = extract<15:8>(v8094)
  t575 = extract<63:56>(v8236)
  t576 = extract<55:48>(v8236)
  t577 = extract<47:40>(v8236)
  t578 = extract<39:32>(v8236)
  t579 = extract<31:24>(v8236)
  t580 = extract<23:16>(v8236)
  t581 = extract<15:8>(v8236)
  t582 = extract<63:56>(v8422)
  t583 = extract<55:48>(v8422)
  t584 = extract<47:40>(v8422)
  t585 = extract<39:32>(v8422)
  t586 = extract<31:24>(v8422)
  t587 = extract<23:16>(v8422)
  t588 = extract<15:8>(v8422)
  t589 = extract<63:56>(v8591)
  t590 = extract<55:48>(v8591)
  t591 = extract<47:40>(v8591)
  t592 = extract<39:32>(v8591)
  t593 = extract<31:24>(v8591)
  t594 = extract<23:16>(v8591)
  t595 = extract<15:8>(v8591)
  t596 = extract<63:56>(v8599)
  t597 = extract<55:48>(v8599)
  t598 = extract<47:40>(v8599)
  t599 = extract<39:32>(v8599)
  t600 = extract<31:24>(v8599)
  t601 = extract<23:16>(v8599)
  t602 = extract<15:8>(v8599)
  t603 = extract<63:56>(v8631)
  t604 = extract<55:48>(v8631)
  t605 = extract<47:40>(v8631)
  t606 = extract<39:32>(v8631)
  t607 = extract<31:24>(v8631)
  t608 = extract<23:16>(v8631)
  t609 = extract<15:8>(v8631)
  t610 = extract<63:56>(v8629)
  t611 = extract<55:48>(v8629)
  t612 = extract<47:40>(v8629)
  t613 = extract<39:32>(v8629)
  t614 = extract<31:24>(v8629)
  t615 = extract<23:16>(v8629)
  t616 = extract<15:8>(v8629)
  t617 = extract<7:0>(v8777)
  t618 = (0x2 * extract<7:0>(v8777))
  t619 = (0x3 * extract<7:0>(v8777))
  t620 = (0x4 * extract<7:0>(v8777))
  t621 = (0x5 * extract<7:0>(v8777))
  t622 = (0x6 * extract<7:0>(v8777))
  t623 = (0x7 * extract<7:0>(v8777))
  t624 = (0x8 * extract<7:0>(v8777))
  t625 = (0x9 * extract<7:0>(v8777))
  t626 = (0xa * extract<7:0>(v8777))
  t627 = (0xb * extract<7:0>(v8777))
  t628 = (0xc * extract<7:0>(v8777))
  t629 = (0xd * extract<7:0>(v8777))
  t630 = (0xe * extract<7:0>(v8777))
  t631 = (0xf * extract<7:0>(v8777))
  t632 = (0x10 * extract<7:0>(v8777))
  t633 = (0x11 * extract<7:0>(v8777))
  t634 = (0x12 * extract<7:0>(v8777))
  t635 = (0x13 * extract<7:0>(v8777))
  t636 = (0x14 * extract<7:0>(v8777))
  t637 = (0x15 * extract<7:0>(v8777))
  t638 = (0x16 * extract<7:0>(v8777))
  t639 = (0x17 * extract<7:0>(v8777))
  t640 = (0x18 * extract<7:0>(v8777))
  t641 = (0x19 * extract<7:0>(v8777))
  t642 = (0x1a * extract<7:0>(v8777))
  t643 = (0x1b * extract<7:0>(v8777))
  t644 = (0x1c * extract<7:0>(v8777))
  t645 = (0x1d * extract<7:0>(v8777))
  t646 = (0x1e * extract<7:0>(v8777))
  t647 = (0x1f * extract<7:0>(v8777))
  t648 = (0x20 * extract<7:0>(v8777))
  t649 = (0x21 * extract<7:0>(v8777))
  t650 = (0x22 * extract<7:0>(v8777))
  t651 = (0x23 * extract<7:0>(v8777))
  t652 = (0x24 * extract<7:0>(v8777))
  t653 = (0x25 * extract<7:0>(v8777))
  t654 = (0x26 * extract<7:0>(v8777))
  t655 = (0x27 * extract<7:0>(v8777))
  t656 = (0x28 * extract<7:0>(v8777))
  t657 = (0x29 * extract<7:0>(v8777))
  t658 = (0x2a * extract<7:0>(v8777))
  t659 = (0x2b * extract<7:0>(v8777))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410cc371: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409f04fb: mov rbp, rsp
    rbp = v2770;

    // 0x1409f0505: mov r11, r12
    r11 = v2673;

    // 0x1409f0508: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x1409f0510: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1409f051f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1409f0534: shr esi, 0x1f
    rsi = t1;

    // 0x1409f0537: mov r9, rsi
    r9 = v2821;

    // 0x1409f0541: sub rsi, r13
    rsi = t2;

    // 0x1409f0551: lea rdx, [rcx + rsi]
    rdx = t3;

    // 0x1409f0555: mov r10, rcx
    r10 = v2842;

    // 0x1409f055f: imul rdx, r9
    rdx = t4;

    // 0x1409f0563: mov r14, r9
    r14 = v2828;

    // 0x1409f0595: add rcx, r13
    rcx = t5;

    // 0x1409f0598: add rcx, rax
    rcx = t6;

    // 0x1409f05a9: sub r9, r13
    r9 = t7;

    // 0x1409f05ac: add r10, r9
    r10 = t8;

    // 0x1409f05af: sub r10, rdx
    r10 = t9;

    // 0x1409f05b6: add rdx, rcx
    rdx = t10;

    // 0x1409f05c8: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x1409f05d2: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x1409f05da: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x1409f05ed: mov rax, qword ptr [r11 + 0x50]
    rax = v2054;

    // 0x1409f05f5: mov rax, qword ptr [r11 + 0x88]
    rax = v2058;

    // 0x1409f0603: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x1409f062a: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x1409f0638: mov rax, qword ptr [r11 + 0xf0]
    rax = v2406;

    // 0x1409f0646: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x1409f0654: mov rcx, qword ptr [r11 + 0x100]
    rcx = v2055;

    // 0x1409f0662: mov rax, qword ptr [r11 + 0x158]
    rax = v2059;

    // 0x1409f0670: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x1409f0685: mov rax, qword ptr [r11 + 0xa8]
    rax = v2315;

    // 0x1409f06aa: lea r11, [r10 + rsi]
    r11 = t11;

    // 0x1409f06ae: mov rdi, r14
    rdi = v2869;

    // 0x1409f06b1: imul r11, r14
    r11 = t12;

    // 0x1409f06b5: add r10, r9
    r10 = t13;

    // 0x1409f06b8: sub r10, r11
    r10 = t14;

    // 0x1409f06bb: add rdx, r13
    rdx = t15;

    // 0x1409f06be: add rdx, r11
    rdx = t16;

    // 0x1409f06c5: add rdx, r10
    rdx = v3254;

    // 0x1409f0711: lea rbx, [r11 + rsi]
    rbx = t17;

    // 0x1409f0715: imul rbx, r14
    rbx = t18;

    // 0x1409f0726: add r10, rbx
    r10 = t19;

    // 0x1409f0729: sub rdx, r10
    rdx = t20;

    // 0x1409f0736: add r14, rdx
    r14 = t21;

    // 0x1409f0767: add r11, r9
    r11 = t22;

    // 0x1409f076a: sub r11, rbx
    r11 = t23;

    // 0x1409f076d: sub r11, r14
    r11 = v3447;

    // 0x1409f0770: add r10, r13
    r10 = t24;

    // 0x1409f0773: add r10, r14
    r10 = v3463;

    // 0x1409f077a: add r10, r11
    r10 = v3471;

    // 0x1409f078a: mov r15, r8
    r15 = v2809;

    // 0x1409f07d1: lea rbx, [r11 + rsi]
    rbx = t25;

    // 0x1409f07d5: imul rbx, rdi
    rbx = t26;

    // 0x1409f07d9: add r11, r9
    r11 = t27;

    // 0x1409f07dc: sub r11, rbx
    r11 = t28;

    // 0x1409f07df: add r10, r13
    r10 = t29;

    // 0x1409f07e2: add r10, rbx
    r10 = t30;

    // 0x1409f07e9: add r10, r11
    r10 = v3605;

    // 0x1409f07f6: mov rax, qword ptr [rbp - 0x40]
    rax = v3040;

    // 0x1409f0818: add rsi, r11
    rsi = t31;

    // 0x1409f081b: add r11, r9
    r11 = t32;

    // 0x1409f081e: imul rsi, rdi
    rsi = t33;

    // 0x1409f0822: mov rax, rdi
    rax = v3224;

    // 0x1409f0825: sub r11, rsi
    r11 = t34;

    // 0x1409f0828: add r10, r13
    r10 = t35;

    // 0x1409f0832: add r10, rsi
    r10 = t36;

    // 0x1409f0839: add r10, r11
    r10 = v3708;

    // 0x1409f08a3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3066;

    // 0x1409f08bb: imul rbx, rax
    rbx = t37;

    // 0x1409f08cc: sub r11, rbx
    r11 = t38;

    // 0x1409f08d2: add r10, rbx
    r10 = t39;

    // 0x1409f08d9: add r10, r11
    r10 = v3893;

    // 0x1409f08f9: imul r8, rax
    r8 = t40;

    // 0x1409f08fd: mov rcx, rax
    rcx = v3679;

    // 0x1409f0904: add r8, r11
    r8 = t41;

    // 0x1409f0907: sub r9, r8
    r9 = t42;

    // 0x1409f090a: add r9, rbx
    r9 = t43;

    // 0x1409f091a: add r8, rdi
    r8 = t44;

    // 0x1409f091d: mov rbx, r13
    rbx = v2794;

    // 0x1409f0920: sub rbx, r8
    rbx = t45;

    // 0x1409f0923: add rbx, r11
    rbx = t46;

    // 0x1409f0926: mov r11, r9
    r11 = v3973;

    // 0x1409f092d: sub rbx, r11
    rbx = v4008;

    // 0x1409f093a: add r14, rbx
    r14 = t47;

    // 0x1409f0966: sub r9, r11
    r9 = v3973;

    // 0x1409f0969: add r8, r11
    r8 = v3990;

    // 0x1409f096c: sub r9, r14
    r9 = v4078;

    // 0x1409f096f: add r8, r14
    r8 = v4086;

    // 0x1409f0976: mov r13, rsi
    r13 = v4061;

    // 0x1409f0979: add r8, r9
    r8 = v4102;

    // 0x1409f0994: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3397;

    // 0x1409f09a5: imul rax, rcx
    rax = t48;

    // 0x1409f09a9: sub r8, rax
    r8 = t49;

    // 0x1409f09b3: add rcx, r8
    rcx = t50;

    // 0x1409f09cc: mov r11, rsi
    r11 = v4126;

    // 0x1409f09ee: or r9, r11
    r9 = v4189;

    // 0x1409f09f1: mov r10, rsi
    r10 = v4126;

    // 0x1409f0a0d: sub r8, rcx
    r8 = v4154;

    // 0x1409f0a10: add r8, r11
    r8 = t51;

    // 0x1409f0a1b: add r8, r9
    r8 = v4304;

    // 0x1409f0a2b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3379;

    // 0x1409f0a2f: add rsi, rax
    rsi = t52;

    // 0x1409f0a32: sub r9, rsi
    r9 = t53;

    // 0x1409f0a35: mov rsi, rdx
    rsi = v3437;

    // 0x1409f0a40: sub r9, rcx
    r9 = v4348;

    // 0x1409f0a43: sub r9, r8
    r9 = v4373;

    // 0x1409f0a50: add rdx, r9
    rdx = t54;

    // 0x1409f0a53: add rax, rdi
    rax = t55;

    // 0x1409f0a56: add rax, rcx
    rax = v4399;

    // 0x1409f0a59: add rax, r8
    rax = v4407;

    // 0x1409f0a64: add rax, rdx
    rax = v4415;

    // 0x1409f0a8f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3066;

    // 0x1409f0aba: sub rcx, rdx
    rcx = v4527;

    // 0x1409f0acd: add rax, rdx
    rax = v4553;

    // 0x1409f0add: mov rsi, rcx
    rsi = v4571;

    // 0x1409f0aea: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3118;

    // 0x1409f0af1: mov r11, rdi
    r11 = v4583;

    // 0x1409f0af4: xor r11, r10
    r11 = v4581;

    // 0x1409f0afb: mov rdx, r11
    rdx = v4594;

    // 0x1409f0b09: mov r9, r11
    r9 = v4594;

    // 0x1409f0b1a: add rsi, r8
    rsi = v4579;

    // 0x1409f0b35: mov r11, rdi
    r11 = v4583;

    // 0x1409f0b38: xor r11, r10
    r11 = v4678;

    // 0x1409f0b3f: mov rdx, r11
    rdx = v4689;

    // 0x1409f0b46: mov r8, r11
    r8 = v4689;

    // 0x1409f0b74: mov r11, rdi
    r11 = v4583;

    // 0x1409f0b77: xor r11, r9
    r11 = v4749;

    // 0x1409f0b7e: mov rdx, r11
    rdx = v4760;

    // 0x1409f0b85: mov rbx, r11
    rbx = v4760;

    // 0x1409f0bb6: mov r11, rdi
    r11 = v4583;

    // 0x1409f0bb9: xor r11, r10
    r11 = v4827;

    // 0x1409f0bc0: mov rdx, r11
    rdx = v4838;

    // 0x1409f0bc7: mov rbx, r11
    rbx = v4838;

    // 0x1409f0bf8: mov rbx, rcx
    rbx = v4911;

    // 0x1409f0c07: mov rsi, rcx
    rsi = v4945;

    // 0x1409f0c14: mov r10, rdi
    r10 = v4583;

    // 0x1409f0c17: xor r10, r8
    r10 = v4949;

    // 0x1409f0c1e: mov rdx, r10
    rdx = v4960;

    // 0x1409f0c2c: mov r9, r10
    r9 = v4960;

    // 0x1409f0c39: and esi, dword ptr [rbp - 0x18]
    rsi = t56;

    // 0x1409f0c3c: mov r11, rsi
    r11 = v5011;

    // 0x1409f0c54: mov r10, rdi
    r10 = v4583;

    // 0x1409f0c57: xor r10, r8
    r10 = v5042;

    // 0x1409f0c5e: mov rdx, r10
    rdx = v5053;

    // 0x1409f0c65: mov rsi, r10
    rsi = v5053;

    // 0x1409f0c6f: shr rsi, cl
    rsi = v5070;

    // 0x1409f0c79: mov r8, r11
    r8 = v5018;

    // 0x1409f0c7c: or r8, rbx
    r8 = v5097;

    // 0x1409f0c89: mov rdx, r8
    rdx = v5099;

    // 0x1409f0c8c: imul rdx, rcx
    rdx = t57;

    // 0x1409f0cc0: mov r10, rdi
    r10 = v4583;

    // 0x1409f0cc3: xor r10, r9
    r10 = v5164;

    // 0x1409f0cca: mov rdx, r10
    rdx = v5175;

    // 0x1409f0cd1: mov r11, r10
    r11 = v5175;

    // 0x1409f0cdb: shr r11, cl
    r11 = v5192;

    // 0x1409f0d14: mov r11, rdi
    r11 = v4583;

    // 0x1409f0d17: xor r11, r10
    r11 = v5267;

    // 0x1409f0d1e: mov rdx, r11
    rdx = v5278;

    // 0x1409f0d25: mov r14, r11
    r14 = v5278;

    // 0x1409f0d32: xor r14, r11
    r14 = v5278;

    // 0x1409f0d71: mov r10, rdi
    r10 = v4583;

    // 0x1409f0d74: xor r10, r9
    r10 = v5381;

    // 0x1409f0d7b: mov rdx, r10
    rdx = v5392;

    // 0x1409f0d82: mov rdi, r10
    rdi = v5392;

    // 0x1409f0d8f: xor rdi, r10
    rdi = v5392;

    // 0x1409f0d96: mov r14, rdi
    r14 = v5432;

    // 0x1409f0da3: mov r9, qword ptr [rbp - 0x30]
    r9 = v3001;

    // 0x1409f0da7: mov r11, r9
    r11 = v5440;

    // 0x1409f0daa: xor r11, rbx
    r11 = t58;

    // 0x1409f0dad: imul r11, rbx
    r11 = t59;

    // 0x1409f0db1: mov rdx, r11
    rdx = v5451;

    // 0x1409f0db4: shr rdx, 0x3c
    rdx = t60;

    // 0x1409f0db8: mov r13, r15
    r13 = v3502;

    // 0x1409f0dc2: mov r10, r11
    r10 = v5451;

    // 0x1409f0dc7: shr r10, cl
    r10 = t61;

    // 0x1409f0dca: mov ecx, edx
    rcx = t62;

    // 0x1409f0dcc: shr r10, cl
    r10 = t63;

    // 0x1409f0dd2: mov r12, r14
    r12 = v5504;

    // 0x1409f0de6: mov r15, r9
    r15 = v5440;

    // 0x1409f0de9: xor r15, r14
    r15 = t64;

    // 0x1409f0dec: imul r15, r14
    r15 = t65;

    // 0x1409f0df0: mov rdx, r15
    rdx = v5535;

    // 0x1409f0df3: shr rdx, 0x3c
    rdx = t66;

    // 0x1409f0df7: mov rsi, r15
    rsi = v5535;

    // 0x1409f0dfc: shr rsi, cl
    rsi = t67;

    // 0x1409f0dff: mov ecx, edx
    rcx = t68;

    // 0x1409f0e01: shr rsi, cl
    rsi = t69;

    // 0x1409f0e04: xor r10, r11
    r10 = t70;

    // 0x1409f0e07: imul r10, rbx
    r10 = t71;

    // 0x1409f0e0b: xor rsi, r15
    rsi = t72;

    // 0x1409f0e0e: imul rsi, r14
    rsi = t73;

    // 0x1409f0e1c: imul r8, rcx
    r8 = t74;

    // 0x1409f0e2d: add rdx, r8
    rdx = t75;

    // 0x1409f0e39: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3437;

    // 0x1409f0e42: sub r8, rdx
    r8 = v5593;

    // 0x1409f0e59: add rdx, r8
    rdx = t76;

    // 0x1409f0e60: mov r12, rdx
    r12 = v5672;

    // 0x1409f0e63: xor r10, rsi
    r10 = t77;

    // 0x1409f0e75: sete dl
    rdx = t78;

    // 0x1409f0e78: mov ebx, edx
    rbx = t79;

    // 0x1409f0e87: mov r15, r9
    r15 = v5440;

    // 0x1409f0e8a: mov r11, r9
    r11 = v5440;

    // 0x1409f0e8d: xor r11, r10
    r11 = t80;

    // 0x1409f0e90: imul r11, r10
    r11 = t81;

    // 0x1409f0e94: mov rdx, r11
    rdx = v5727;

    // 0x1409f0e97: shr rdx, 0x3c
    rdx = t82;

    // 0x1409f0e9b: mov r14, r11
    r14 = v5727;

    // 0x1409f0ea0: shr r14, cl
    r14 = t83;

    // 0x1409f0ea3: mov ecx, edx
    rcx = t84;

    // 0x1409f0ea5: shr r14, cl
    r14 = t85;

    // 0x1409f0ea8: xor r14, r11
    r14 = t86;

    // 0x1409f0eab: imul r14, r10
    r14 = t87;

    // 0x1409f0eaf: xor r14, rsi
    r14 = t88;

    // 0x1409f0ebf: sete r9b
    r9 = t89;

    // 0x1409f0ed1: mov r11, r15
    r11 = v5716;

    // 0x1409f0ed4: xor r11, r10
    r11 = t90;

    // 0x1409f0ed7: imul r11, r10
    r11 = t91;

    // 0x1409f0edb: mov rdx, r11
    rdx = v5806;

    // 0x1409f0ede: shr rdx, 0x3c
    rdx = t92;

    // 0x1409f0ee2: mov r14, r11
    r14 = v5806;

    // 0x1409f0ee7: shr r14, cl
    r14 = t93;

    // 0x1409f0eea: mov ecx, edx
    rcx = t94;

    // 0x1409f0eec: shr r14, cl
    r14 = t95;

    // 0x1409f0eef: xor r14, r11
    r14 = t96;

    // 0x1409f0ef2: imul r14, r10
    r14 = t97;

    // 0x1409f0ef6: mov r10d, ebx
    r10 = t79;

    // 0x1409f0ef9: and r10b, r9b
    r10 = t98;

    // 0x1409f0efc: and r10b, dil
    r10 = t99;

    // 0x1409f0eff: xor r14, rsi
    r14 = t100;

    // 0x1409f0f11: sete dl
    rdx = t101;

    // 0x1409f0f14: mov ebx, edx
    rbx = t102;

    // 0x1409f0f23: mov r14, r15
    r14 = v5716;

    // 0x1409f0f26: xor r14, r11
    r14 = t103;

    // 0x1409f0f29: imul r14, r11
    r14 = t104;

    // 0x1409f0f2d: mov rdx, r14
    rdx = v5914;

    // 0x1409f0f30: shr rdx, 0x3c
    rdx = t105;

    // 0x1409f0f34: mov rdi, r14
    rdi = v5914;

    // 0x1409f0f39: shr rdi, cl
    rdi = t106;

    // 0x1409f0f3c: mov ecx, edx
    rcx = t107;

    // 0x1409f0f3e: shr rdi, cl
    rdi = t108;

    // 0x1409f0f41: xor rdi, r14
    rdi = t109;

    // 0x1409f0f44: imul rdi, r11
    rdi = t110;

    // 0x1409f0f48: xor rdi, rsi
    rdi = t111;

    // 0x1409f0f52: lea rax, [r8 + rdi]
    rax = t112;

    // 0x1409f0f5d: sub rax, r12
    rax = v5977;

    // 0x1409f0f6a: add r9, rax
    r9 = t113;

    // 0x1409f0f86: mov r14, r8
    r14 = v5641;

    // 0x1409f0f89: sub r14, rax
    r14 = v6045;

    // 0x1409f0f96: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3053;

    // 0x1409f0f9d: mov r11, rbx
    r11 = v6057;

    // 0x1409f0fa0: xor r11, rdi
    r11 = t114;

    // 0x1409f0fa3: imul r11, rdi
    r11 = t115;

    // 0x1409f0fa7: mov rax, r11
    rax = v6068;

    // 0x1409f0faa: shr rax, 0x3c
    rax = t116;

    // 0x1409f0fae: mov r15, r13
    r15 = v5464;

    // 0x1409f0fc1: mov rsi, r11
    rsi = v6068;

    // 0x1409f0fc6: shr rsi, cl
    rsi = t117;

    // 0x1409f0fc9: mov ecx, eax
    rcx = t118;

    // 0x1409f0fcb: shr rsi, cl
    rsi = t119;

    // 0x1409f0fd8: add r13, r14
    r13 = t120;

    // 0x1409f0fe5: mov rax, rbx
    rax = v6057;

    // 0x1409f0fe8: xor rax, r14
    rax = t121;

    // 0x1409f0feb: imul rax, r14
    rax = t122;

    // 0x1409f0fef: mov r10, rax
    r10 = v6153;

    // 0x1409f0ff2: shr r10, 0x3c
    r10 = t123;

    // 0x1409f0ff6: mov r12, rax
    r12 = v6153;

    // 0x1409f0ffb: shr r12, cl
    r12 = t124;

    // 0x1409f0ffe: mov ecx, r10d
    rcx = t125;

    // 0x1409f1001: shr r12, cl
    r12 = t126;

    // 0x1409f1004: xor rsi, r11
    rsi = t127;

    // 0x1409f1007: imul rsi, rdi
    rsi = t128;

    // 0x1409f100b: xor r12, rax
    r12 = t129;

    // 0x1409f100e: imul r12, r14
    r12 = t130;

    // 0x1409f1015: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4114;

    // 0x1409f102a: xor rsi, r12
    rsi = t131;

    // 0x1409f103d: sete r15b
    r15 = t132;

    // 0x1409f104b: mov r10, rbx
    r10 = v6057;

    // 0x1409f104e: xor r10, r14
    r10 = t133;

    // 0x1409f1051: imul r10, r14
    r10 = t134;

    // 0x1409f1055: mov rsi, r10
    rsi = v6274;

    // 0x1409f1058: shr rsi, 0x3c
    rsi = t135;

    // 0x1409f105c: mov r11, r10
    r11 = v6274;

    // 0x1409f1061: shr r11, cl
    r11 = t136;

    // 0x1409f1064: mov ecx, esi
    rcx = t137;

    // 0x1409f1066: shr r11, cl
    r11 = t138;

    // 0x1409f1069: xor r11, r10
    r11 = t139;

    // 0x1409f106c: imul r11, r14
    r11 = t140;

    // 0x1409f1070: xor r11, r12
    r11 = t141;

    // 0x1409f1080: sete al
    rax = t142;

    // 0x1409f1090: mov r10, rbx
    r10 = v6057;

    // 0x1409f1093: xor r10, r11
    r10 = t143;

    // 0x1409f1096: imul r10, r11
    r10 = t144;

    // 0x1409f109a: mov rsi, r10
    rsi = v6353;

    // 0x1409f109d: shr rsi, 0x3c
    rsi = t145;

    // 0x1409f10a1: mov r14, r10
    r14 = v6353;

    // 0x1409f10a6: shr r14, cl
    r14 = t146;

    // 0x1409f10a9: mov ecx, esi
    rcx = t147;

    // 0x1409f10ab: shr r14, cl
    r14 = t148;

    // 0x1409f10ae: xor r14, r10
    r14 = t149;

    // 0x1409f10b1: imul r14, r11
    r14 = t150;

    // 0x1409f10b5: mov r11d, r15d
    r11 = t151;

    // 0x1409f10b8: and r11b, al
    r11 = t152;

    // 0x1409f10bb: and r11b, dil
    r11 = t153;

    // 0x1409f10be: xor r14, r12
    r14 = t154;

    // 0x1409f10d0: sete al
    rax = t155;

    // 0x1409f10d3: mov r10d, eax
    r10 = t156;

    // 0x1409f10e3: mov r14, rbx
    r14 = v6057;

    // 0x1409f10e6: xor r14, rax
    r14 = t157;

    // 0x1409f10e9: imul r14, rax
    r14 = t158;

    // 0x1409f10ed: mov rsi, r14
    rsi = v6462;

    // 0x1409f10f0: shr rsi, 0x3c
    rsi = t159;

    // 0x1409f10f4: mov rdi, r14
    rdi = v6462;

    // 0x1409f10f9: shr rdi, cl
    rdi = t160;

    // 0x1409f10fc: mov ecx, esi
    rcx = t161;

    // 0x1409f10fe: shr rdi, cl
    rdi = t162;

    // 0x1409f1101: xor rdi, r14
    rdi = t163;

    // 0x1409f1104: imul rdi, rax
    rdi = t164;

    // 0x1409f1108: xor rdi, r12
    rdi = t165;

    // 0x1409f1112: add r8, rdi
    r8 = t166;

    // 0x1409f1115: sub r8, qword ptr [rbp - 0xc0]
    r8 = v6525;

    // 0x1409f111c: sub r8, r9
    r8 = v6533;

    // 0x1409f111f: sub r8, r13
    r8 = v6541;

    // 0x1409f112c: add rcx, r8
    rcx = t167;

    // 0x1409f112f: mov rax, qword ptr [rbp - 0x60]
    rax = v5110;

    // 0x1409f1133: add rax, qword ptr [rbp - 0xb8]
    rax = t168;

    // 0x1409f113a: add rax, qword ptr [rbp - 0x58]
    rax = v6569;

    // 0x1409f113e: add rax, qword ptr [rbp - 0x50]
    rax = v6577;

    // 0x1409f1142: add rax, r13
    rax = v6585;

    // 0x1409f1145: mov rdx, rax
    rdx = v6593;

    // 0x1409f1152: add rax, rdx
    rax = t169;

    // 0x1409f1160: add rax, rcx
    rax = v6605;

    // 0x1409f1167: mov r14, rbx
    r14 = v6057;

    // 0x1409f116a: mov ecx, r14d
    rcx = t170;

    // 0x1409f116d: and ecx, 0xae3ba4e7
    rcx = t171;

    // 0x1409f1173: add rcx, rcx
    rcx = t172;

    // 0x1409f117b: lea r9, [r14 + rbx]
    r9 = t173;

    // 0x1409f117f: mov rsi, r9
    rsi = v6668;

    // 0x1409f1182: sub r9, rcx
    r9 = t174;

    // 0x1409f1185: mov rax, qword ptr [rbp - 0x98]
    rax = v5464;

    // 0x1409f1194: mov r11, qword ptr [rbp - 0x48]
    r11 = v4065;

    // 0x1409f11a5: and rsi, rcx
    rsi = t175;

    // 0x1409f11a8: and r9, rcx
    r9 = t176;

    // 0x1409f11ab: mov r10, qword ptr [rbp - 0x30]
    r10 = v3001;

    // 0x1409f11af: mov rdx, r10
    rdx = v6724;

    // 0x1409f11b2: sub rdx, r11
    rdx = v6726;

    // 0x1409f11b5: mov rax, qword ptr [rbp - 0x38]
    rax = v4911;

    // 0x1409f11b9: or rax, qword ptr [rbp - 0xa8]
    rax = v5649;

    // 0x1409f11c0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5011;

    // 0x1409f11c4: or rcx, qword ptr [rbp - 0xa0]
    rcx = v6745;

    // 0x1409f11cb: mov rdi, rax
    rdi = v6738;

    // 0x1409f11ce: mov r13, qword ptr [rbp - 0x10]
    r13 = v5363;

    // 0x1409f11d2: or rdi, r13
    rdi = v6756;

    // 0x1409f11d5: or rdi, rcx
    rdi = v6747;

    // 0x1409f11dc: imul rdx, rdi
    rdx = t177;

    // 0x1409f11e0: mov rdi, r14
    rdi = v6645;

    // 0x1409f11e3: shr rdi, 0x26
    rdi = t178;

    // 0x1409f11e7: shr r14, 0x25
    r14 = t179;

    // 0x1409f11eb: and r14d, 0x38b879c
    r14 = t180;

    // 0x1409f11f8: seta r8b
    r8 = t181;

    // 0x1409f11fc: or r8d, r14d
    r8 = t182;

    // 0x1409f1202: adc edi, 0
    rdi = t183;

    // 0x1409f1205: sub edi, r8d
    rdi = t184;

    // 0x1409f1208: add rdx, r11
    rdx = v6783;

    // 0x1409f120b: add edi, 0x3c5c3ce
    rdi = t185;

    // 0x1409f1211: shl rdi, 0x26
    rdi = t186;

    // 0x1409f1215: sub r9, rdx
    r9 = t187;

    // 0x1409f1218: add r9, rdi
    r9 = t188;

    // 0x1409f1225: imul rsi, r10
    rsi = t189;

    // 0x1409f1229: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6220;

    // 0x1409f1234: sub rsi, rdx
    rsi = t190;

    // 0x1409f1237: sub rsi, r9
    rsi = v6914;

    // 0x1409f123a: add r9, rdx
    r9 = v6862;

    // 0x1409f1241: add r9, rsi
    r9 = v6930;

    // 0x1409f1244: or rax, rdi
    rax = v6908;

    // 0x1409f1247: or rax, r13
    rax = v6756;

    // 0x1409f124a: or rax, rcx
    rax = v6747;

    // 0x1409f125b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3014;

    // 0x1409f1262: imul r11, rcx
    r11 = t191;

    // 0x1409f1266: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3157;

    // 0x1409f126d: sub rcx, rdx
    rcx = t192;

    // 0x1409f1270: imul rcx, rax
    rcx = t193;

    // 0x1409f1274: sub r11, rdx
    r11 = t194;

    // 0x1409f1277: add rdx, rcx
    rdx = t195;

    // 0x1409f127a: sub r11, rcx
    r11 = t196;

    // 0x1409f1285: add r11, rdx
    r11 = v7012;

    // 0x1409f1292: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3040;

    // 0x1409f1296: imul rax, rcx
    rax = t197;

    // 0x1409f129e: add rax, rcx
    rax = v7053;

    // 0x1409f12a5: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3092;

    // 0x1409f12bd: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3079;

    // 0x1409f12d7: mov eax, dword ptr [rbp - 0x74]
    rax = t198;

    // 0x1409f12da: and al, byte ptr [rbp - 1]
    rax = t199;

    // 0x1409f12dd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4114;

    // 0x1409f12e1: and al, cl
    rax = t200;

    // 0x1409f12e3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3437;

    // 0x1409f12ea: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2902;

    // 0x1409f12fd: mov r8d, dword ptr [rbp - 0x78]
    r8 = t201;

    // 0x1409f1301: and r8b, byte ptr [rbp - 2]
    r8 = t202;

    // 0x1409f1305: and r8b, sil
    r8 = t203;

    // 0x1409f130c: mov r8d, dword ptr [rbp - 0x7c]
    r8 = t204;

    // 0x1409f133a: or r15d, dword ptr [rbp - 0x18]
    r15 = t56;

    // 0x1409f1342: mov rax, r15
    rax = v7254;

    // 0x1409f1348: add rdx, rbx
    rdx = v7261;

    // 0x1409f134b: add rax, qword ptr [rbp - 0x118]
    rax = v3757;

    // 0x1409f1361: mov r8, qword ptr [rbp - 0x48]
    r8 = v4065;

    // 0x1409f1368: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3027;

    // 0x1409f1385: mov r10, rdx
    r10 = v7322;

    // 0x1409f1388: mov r14, rdx
    r14 = v7322;

    // 0x1409f1394: mov rbx, r8
    rbx = v7318;

    // 0x1409f13c8: or rdi, rdx
    rdi = v7480;

    // 0x1409f13f1: mov r15, qword ptr [rbp - 0x100]
    r15 = v4438;

    // 0x1409f13f8: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4648;

    // 0x1409f1417: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x1409f141e: mov r14, qword ptr [rbp - 0x58]
    r14 = v6626;

    // 0x1409f142d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7063;

    // 0x1409f1435: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7299;

    // 0x1409f1440: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7280;

    // 0x1409f144b: mov r11, rax
    r11 = v7605;

    // 0x1409f1461: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7512;

    // 0x1409f148d: or rax, rcx
    rax = v7769;

    // 0x1409f1490: mov r13, qword ptr [rbp - 0x30]
    r13 = v6964;

    // 0x1409f1494: mov r12, qword ptr [rbp - 0x50]
    r12 = v6615;

    // 0x1409f1498: or r13, r12
    r13 = v7783;

    // 0x1409f149b: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3105;

    // 0x1409f14a2: sub rcx, rax
    rcx = v7794;

    // 0x1409f14a5: imul rcx, r13
    rcx = t205;

    // 0x1409f14a9: add rcx, rax
    rcx = v7804;

    // 0x1409f14b3: mov r9, qword ptr [rbp - 0x10]
    r9 = v5363;

    // 0x1409f14b7: or r9, qword ptr [rbp - 0x38]
    r9 = v4911;

    // 0x1409f14bb: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3118;

    // 0x1409f14c2: mov rax, qword ptr [rbp - 0x158]
    rax = v3285;

    // 0x1409f14c9: sub rax, rdi
    rax = v7838;

    // 0x1409f14cc: mov r8, qword ptr [rbp - 0x18]
    r8 = v5011;

    // 0x1409f14e2: sub rcx, rax
    rcx = v7856;

    // 0x1409f14e9: add rcx, rax
    rcx = v7850;

    // 0x1409f1504: mov rax, rcx
    rax = v7892;

    // 0x1409f1507: sub rax, rdi
    rax = v7900;

    // 0x1409f150a: add rsi, rax
    rsi = v7882;

    // 0x1409f150d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6010;

    // 0x1409f1514: mov rax, rbx
    rax = v7918;

    // 0x1409f1517: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5649;

    // 0x1409f151e: or rax, r10
    rax = v7922;

    // 0x1409f1525: add rdx, rsi
    rdx = v7931;

    // 0x1409f1528: sub rcx, rsi
    rcx = v7892;

    // 0x1409f1539: add rsi, rcx
    rsi = v7943;

    // 0x1409f153c: mov r15, qword ptr [rbp - 0x90]
    r15 = v6220;

    // 0x1409f1547: add rdx, rcx
    rdx = v7967;

    // 0x1409f154a: sub rsi, rcx
    rsi = v7957;

    // 0x1409f1551: add rsi, rdx
    rsi = v7971;

    // 0x1409f1565: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3131;

    // 0x1409f156c: imul rcx, rdi
    rcx = t206;

    // 0x1409f1574: add rcx, rdi
    rcx = v8012;

    // 0x1409f1588: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3144;

    // 0x1409f158f: imul rcx, rdx
    rcx = t207;

    // 0x1409f1597: add rcx, rdx
    rcx = v8043;

    // 0x1409f15a1: mov rcx, qword ptr [rbp - 0x180]
    rcx = v2842;

    // 0x1409f15a8: add rcx, qword ptr [rbp - 0x190]
    rcx = t208;

    // 0x1409f15af: sub rcx, qword ptr [rbp - 0x150]
    rcx = t209;

    // 0x1409f15b6: imul rcx, r13
    rcx = t210;

    // 0x1409f15ba: add rcx, qword ptr [rbp - 0x188]
    rcx = t211;

    // 0x1409f15c8: or r9, r8
    r9 = v7848;

    // 0x1409f15d5: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3170;

    // 0x1409f15dc: imul rcx, rsi
    rcx = t212;

    // 0x1409f15ea: imul rdx, rsi
    rdx = t213;

    // 0x1409f15ee: mov r8, qword ptr [rbp - 0x148]
    r8 = v4126;

    // 0x1409f15f5: sub rsi, r8
    rsi = v8122;

    // 0x1409f15f8: imul r9, rsi
    r9 = t214;

    // 0x1409f15fc: mov rsi, r9
    rsi = v8144;

    // 0x1409f15ff: add rsi, r8
    rsi = v8148;

    // 0x1409f1602: sub rcx, rsi
    rcx = t215;

    // 0x1409f1609: mov rax, rdi
    rax = v8012;

    // 0x1409f160c: sub rax, rsi
    rax = t216;

    // 0x1409f160f: sub rax, rcx
    rax = v8172;

    // 0x1409f1612: sub rdx, rsi
    rdx = t217;

    // 0x1409f1615: sub rdx, rcx
    rdx = v8188;

    // 0x1409f1618: add rcx, rsi
    rcx = v8150;

    // 0x1409f161f: sub rdx, rax
    rdx = v8196;

    // 0x1409f1622: add rcx, rax
    rcx = v8204;

    // 0x1409f1629: add rcx, rdx
    rcx = v8224;

    // 0x1409f1633: mov rax, r10
    rax = v7922;

    // 0x1409f163c: mov rcx, rax
    rcx = v8264;

    // 0x1409f1653: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5504;

    // 0x1409f1660: imul rcx, rax
    rcx = v8295;

    // 0x1409f1667: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5959;

    // 0x1409f166e: sub rdx, rcx
    rdx = t218;

    // 0x1409f167b: add rax, rdx
    rax = t219;

    // 0x1409f1682: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2988;

    // 0x1409f1689: lea rdx, [rax + rdi]
    rdx = v8341;

    // 0x1409f16a0: add rcx, rax
    rcx = v8363;

    // 0x1409f16b4: add rax, rsi
    rax = v8381;

    // 0x1409f16cb: add rax, qword ptr [rbp - 0xc8]
    rax = t220;

    // 0x1409f16ea: mov rax, qword ptr [rbp - 0x60]
    rax = v6765;

    // 0x1409f16ee: imul rsi, rax
    rsi = t221;

    // 0x1409f1703: imul rcx, rax
    rcx = t222;

    // 0x1409f1711: add rax, rcx
    rax = t223;

    // 0x1409f1718: sub rcx, rax
    rcx = v8467;

    // 0x1409f171b: mov rdx, rcx
    rdx = v8485;

    // 0x1409f1728: add rcx, rdx
    rcx = t224;

    // 0x1409f172f: add rsi, qword ptr [rbp - 0x68]
    rsi = t225;

    // 0x1409f1733: add rsi, rax
    rsi = v8509;

    // 0x1409f1736: add rsi, rcx
    rsi = v8517;

    // 0x1409f1743: add rax, rsi
    rax = t226;

    // 0x1409f1746: add rax, r14
    rax = t227;

    // 0x1409f1749: mov r12, r11
    r12 = v7681;

    // 0x1409f1753: pop rbp
    rbp = v2057;

    // 0x1403c257a: mov rsp, r12
    rsp = v8551;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6942;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7043;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7642;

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
    r9 = v7808;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7991;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8022;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8053;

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
    rbx = v8094;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8236;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8585;

    // 0x14014ff7b: mov rax, rcx
    rax = v8579;

    // 0x14014ff88: mov r10, rsi
    r10 = v8713;

    // 0x14014ff8b: imul r10, r8
    r10 = t228;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8721;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t229;

    // 0x14014ff96: mov rcx, r10
    rcx = v8721;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t230;

    // 0x14014ff9d: shr rbx, cl
    rbx = t231;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8635;

    // 0x14014ffa3: xor rbx, r10
    rbx = t232;

    // 0x14014ffa6: imul rbx, r8
    rbx = t233;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t234;

    // 0x14014ffad: shl rax, 0x30
    rax = t235;

    // 0x14014ffb1: or rax, r9
    rax = t236;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t237;

    // 0x14014ffc9: neg rcx
    rcx = t238;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t239;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t240;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t241;

    // 0x14014fff8: imul rdx, rbx
    rdx = t242;

    // 0x140150003: sub r9, rdx
    r9 = t243;

    // 0x140150006: mov rdx, rax
    rdx = v8777;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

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
    *(uint8_t*)0x7fff001fee29 = 0x0;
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

    // 0x14046a845: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410cc382: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410cc393: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409f04fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409f0518: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t328;
    *(uint8_t*)0x7fff001feca6 = t329;
    *(uint8_t*)0x7fff001feca5 = t330;
    *(uint8_t*)0x7fff001feca4 = t331;
    *(uint8_t*)0x7fff001feca3 = t332;
    *(uint8_t*)0x7fff001feca2 = t333;
    *(uint8_t*)0x7fff001feca1 = t334;
    *(uint64_t*)0x7fff001feca0 = v2796;

    // 0x1409f0534: shr esi, 0x1f
    *(bytes<0>*)<sym> = t335;

    // 0x1409f0558: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0xff;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xfd;
    *(uint64_t*)0x7fff001fecb0 = v2842;

    // 0x1409f0570: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfc107d10ba31d913;

    // 0x1409f0573: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1409f0584: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfc107d10ba31d914;

    // 0x1409f059b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t336;
    *(uint8_t*)0x7fff001fecae = t337;
    *(uint8_t*)0x7fff001fecad = t338;
    *(uint8_t*)0x7fff001fecac = t339;
    *(uint8_t*)0x7fff001fecab = t340;
    *(uint8_t*)0x7fff001fecaa = t341;
    *(uint8_t*)0x7fff001feca9 = t342;
    *(uint64_t*)0x7fff001feca8 = v2914;

    // 0x1409f05cb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x25;
    *(uint8_t*)0x7fff001fed7e = 0xe4;
    *(uint8_t*)0x7fff001fed7d = 0x67;
    *(uint8_t*)0x7fff001fed7c = 0x47;
    *(uint8_t*)0x7fff001fed7b = 0xd2;
    *(uint8_t*)0x7fff001fed7a = 0xd;
    *(uint8_t*)0x7fff001fed79 = 0x4e;
    *(uint64_t*)0x7fff001fed78 = v2988;

    // 0x1409f05d6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t343;
    *(uint8_t*)0x7fff001fee06 = t344;
    *(uint8_t*)0x7fff001fee05 = t345;
    *(uint8_t*)0x7fff001fee04 = t346;
    *(uint8_t*)0x7fff001fee03 = t347;
    *(uint8_t*)0x7fff001fee02 = t348;
    *(uint8_t*)0x7fff001fee01 = t349;
    *(uint64_t*)0x7fff001fee00 = v3001;

    // 0x1409f05de: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t350;
    *(uint8_t*)0x7fff001fed06 = t351;
    *(uint8_t*)0x7fff001fed05 = t352;
    *(uint8_t*)0x7fff001fed04 = t353;
    *(uint8_t*)0x7fff001fed03 = t354;
    *(uint8_t*)0x7fff001fed02 = t355;
    *(uint8_t*)0x7fff001fed01 = t356;
    *(uint64_t*)0x7fff001fed00 = v3014;

    // 0x1409f05e9: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3027;

    // 0x1409f05f1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t357;
    *(uint8_t*)0x7fff001fedf6 = t358;
    *(uint8_t*)0x7fff001fedf5 = t359;
    *(uint8_t*)0x7fff001fedf4 = t360;
    *(uint8_t*)0x7fff001fedf3 = t361;
    *(uint8_t*)0x7fff001fedf2 = t362;
    *(uint8_t*)0x7fff001fedf1 = t363;
    *(uint64_t*)0x7fff001fedf0 = v3040;

    // 0x1409f05fc: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t364;
    *(uint8_t*)0x7fff001fed4e = t365;
    *(uint8_t*)0x7fff001fed4d = t366;
    *(uint8_t*)0x7fff001fed4c = t367;
    *(uint8_t*)0x7fff001fed4b = t368;
    *(uint8_t*)0x7fff001fed4a = t369;
    *(uint8_t*)0x7fff001fed49 = t370;
    *(uint64_t*)0x7fff001fed48 = v3053;

    // 0x1409f060a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3066;

    // 0x1409f0615: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3079;

    // 0x1409f0623: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3092;

    // 0x1409f0631: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t371;
    *(uint8_t*)0x7fff001fecd6 = t372;
    *(uint8_t*)0x7fff001fecd5 = t373;
    *(uint8_t*)0x7fff001fecd4 = t374;
    *(uint8_t*)0x7fff001fecd3 = t375;
    *(uint8_t*)0x7fff001fecd2 = t376;
    *(uint8_t*)0x7fff001fecd1 = t377;
    *(uint64_t*)0x7fff001fecd0 = v3105;

    // 0x1409f063f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3118;

    // 0x1409f064d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t378;
    *(uint8_t*)0x7fff001fecce = t379;
    *(uint8_t*)0x7fff001feccd = t380;
    *(uint8_t*)0x7fff001feccc = t381;
    *(uint8_t*)0x7fff001feccb = t382;
    *(uint8_t*)0x7fff001fecca = t383;
    *(uint8_t*)0x7fff001fecc9 = t384;
    *(uint64_t*)0x7fff001fecc8 = v3131;

    // 0x1409f065b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t385;
    *(uint8_t*)0x7fff001fecc6 = t386;
    *(uint8_t*)0x7fff001fecc5 = t387;
    *(uint8_t*)0x7fff001fecc4 = t388;
    *(uint8_t*)0x7fff001fecc3 = t389;
    *(uint8_t*)0x7fff001fecc2 = t390;
    *(uint8_t*)0x7fff001fecc1 = t391;
    *(uint64_t*)0x7fff001fecc0 = v3144;

    // 0x1409f0669: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t392;
    *(uint8_t*)0x7fff001fed0e = t393;
    *(uint8_t*)0x7fff001fed0d = t394;
    *(uint8_t*)0x7fff001fed0c = t395;
    *(uint8_t*)0x7fff001fed0b = t396;
    *(uint8_t*)0x7fff001fed0a = t397;
    *(uint8_t*)0x7fff001fed09 = t398;
    *(uint64_t*)0x7fff001fed08 = v3157;

    // 0x1409f0677: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1409f067e: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t399;
    *(uint8_t*)0x7fff001fecbe = t400;
    *(uint8_t*)0x7fff001fecbd = t401;
    *(uint8_t*)0x7fff001fecbc = t402;
    *(uint8_t*)0x7fff001fecbb = t403;
    *(uint8_t*)0x7fff001fecba = t404;
    *(uint8_t*)0x7fff001fecb9 = t405;
    *(uint64_t*)0x7fff001fecb8 = v3170;

    // 0x1409f068c: mov dword ptr [r10 + rdx], ebx
    *(uint8_t*)0x213 = 0x0;
    *(uint8_t*)0x212 = 0x0;
    *(uint8_t*)0x211 = 0x0;
    *(uint8_t*)0x210 = 0x30;
    *(uint32_t*)0x210 = 0x30;

    // 0x1409f06e2: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3285;

    // 0x1409f06f3: mov qword ptr [r10 + rdx], r11
    *(uint8_t*)0x21f = 0x0;
    *(uint8_t*)0x21e = 0x0;
    *(uint8_t*)0x21d = 0x0;
    *(uint8_t*)0x21c = 0x0;
    *(uint8_t*)0x21b = 0x0;
    *(uint8_t*)0x21a = 0x0;
    *(uint8_t*)0x219 = 0x0;
    *(uint64_t*)0x218 = v3285;

    // 0x1409f0746: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3379;

    // 0x1409f074d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3397;

    // 0x1409f0761: cmp r8, r15
    *(bytes<0>*)<sym> = 0xc7be04a715864556;

    // 0x1409f07b3: mov dword ptr [r11 + r10], ebx
    *(uint8_t*)0x22b = 0x0;
    *(uint8_t*)0x22a = 0x0;
    *(uint8_t*)0x229 = 0x2;
    *(uint8_t*)0x228 = 0x0;
    *(uint32_t*)0x228 = 0x200;

    // 0x1409f07fa: mov qword ptr [r11 + r10], rax
    *(uint8_t*)0x227 = t406;
    *(uint8_t*)0x226 = t407;
    *(uint8_t*)0x225 = t408;
    *(uint8_t*)0x224 = t409;
    *(uint8_t*)0x223 = t410;
    *(uint8_t*)0x222 = t411;
    *(uint8_t*)0x221 = t412;
    *(uint64_t*)0x220 = v3627;

    // 0x1409f082b: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t413;
    *(uint8_t*)0x7fff001fece6 = t414;
    *(uint8_t*)0x7fff001fece5 = t415;
    *(uint8_t*)0x7fff001fece4 = t416;
    *(uint8_t*)0x7fff001fece3 = t417;
    *(uint8_t*)0x7fff001fece2 = t418;
    *(uint8_t*)0x7fff001fece1 = t419;
    *(uint64_t*)0x7fff001fece0 = v2794;

    // 0x1409f0849: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0xd4;
    *(uint8_t*)0x7fff001fed2e = 0x48;
    *(uint8_t*)0x7fff001fed2d = 0x4f;
    *(uint8_t*)0x7fff001fed2c = 0xd1;
    *(uint8_t*)0x7fff001fed2b = 0x34;
    *(uint8_t*)0x7fff001fed2a = 0x8f;
    *(uint8_t*)0x7fff001fed29 = 0x9e;
    *(uint64_t*)0x7fff001fed28 = v3730;

    // 0x1409f085f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3757;

    // 0x1409f086a: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3776;

    // 0x1409f0889: movdqu xmmword ptr [r8 + r10], xmm0
    *(uint8_t*)0x23f = 0x0;
    *(uint8_t*)0x23e = 0x0;
    *(uint8_t*)0x23d = 0x0;
    *(uint8_t*)0x23c = 0x0;
    *(uint8_t*)0x23b = 0x0;
    *(uint8_t*)0x23a = 0x0;
    *(uint8_t*)0x239 = 0x0;
    *(uint8_t*)0x238 = 0x0;
    *(uint8_t*)0x237 = 0x0;
    *(uint8_t*)0x236 = 0x0;
    *(uint8_t*)0x235 = 0x0;
    *(uint8_t*)0x234 = 0x0;
    *(uint8_t*)0x233 = 0x0;
    *(uint8_t*)0x232 = 0x0;
    *(uint8_t*)0x231 = 0x0;
    *(uint128_t*)0x230 = 0x0;

    // 0x1409f0900: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t420;
    *(uint8_t*)0x7fff001fee1e = t421;
    *(uint8_t*)0x7fff001fee1d = t422;
    *(uint8_t*)0x7fff001fee1c = t423;
    *(uint8_t*)0x7fff001fee1b = t424;
    *(uint8_t*)0x7fff001fee1a = t425;
    *(uint8_t*)0x7fff001fee19 = t426;
    *(uint64_t*)0x7fff001fee18 = v3679;

    // 0x1409f094d: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x9a95ea6ee212043e;

    // 0x1409f0962: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4065;

    // 0x1409f09cf: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4126;

    // 0x1409f09e0: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x68;

    // 0x1409f09f8: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409f0a38: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3437;

    // 0x1409f0a5c: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4114;

    // 0x1409f0a67: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t427;
    *(uint8_t*)0x7fff001fed36 = t428;
    *(uint8_t*)0x7fff001fed35 = t429;
    *(uint8_t*)0x7fff001fed34 = t430;
    *(uint8_t*)0x7fff001fed33 = t431;
    *(uint8_t*)0x7fff001fed32 = t432;
    *(uint8_t*)0x7fff001fed31 = t433;
    *(uint64_t*)0x7fff001fed30 = v4438;

    // 0x1409f0a88: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x41;
    *(uint8_t*)0x7fff001fed26 = 0x70;
    *(uint8_t*)0x7fff001fed25 = 0x32;
    *(uint8_t*)0x7fff001fed24 = 0xa;
    *(uint8_t*)0x7fff001fed23 = 0xf5;
    *(uint8_t*)0x7fff001fed22 = 0x20;
    *(uint8_t*)0x7fff001fed21 = 0xf5;
    *(uint64_t*)0x7fff001fed20 = v4468;

    // 0x1409f0b1d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4648;

    // 0x1409f0bee: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2902;

    // 0x1409f0bfb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4911;

    // 0x1409f0c39: and esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t434;

    // 0x1409f0c3f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t435;
    *(uint8_t*)0x7fff001fee1e = t436;
    *(uint8_t*)0x7fff001fee1d = t437;
    *(uint8_t*)0x7fff001fee1c = t438;
    *(uint8_t*)0x7fff001fee1b = t439;
    *(uint8_t*)0x7fff001fee1a = t440;
    *(uint8_t*)0x7fff001fee19 = t441;
    *(uint64_t*)0x7fff001fee18 = v5011;

    // 0x1409f0c90: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t442;
    *(uint8_t*)0x7fff001fedd6 = t443;
    *(uint8_t*)0x7fff001fedd5 = t444;
    *(uint8_t*)0x7fff001fedd4 = t445;
    *(uint8_t*)0x7fff001fedd3 = t446;
    *(uint8_t*)0x7fff001fedd2 = t447;
    *(uint8_t*)0x7fff001fedd1 = t448;
    *(uint64_t*)0x7fff001fedd0 = v5110;

    // 0x1409f0ca3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xda58277416192ff5;

    // 0x1409f0cac: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1409f0cb2: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1409f0cfa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeaea4038a28a45a3;

    // 0x1409f0d03: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1409f0d06: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1409f0d46: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5b750e24a9be82bf;

    // 0x1409f0d51: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1409f0d57: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1409f0d63: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5363;

    // 0x1409f0dca: mov ecx, edx
    *(bytes<0>*)<sym> = t449;

    // 0x1409f0dd5: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x89;
    *(uint8_t*)0x7fff001fed56 = 0xf6;
    *(uint8_t*)0x7fff001fed55 = 0xc6;
    *(uint8_t*)0x7fff001fed54 = 0xf7;
    *(uint8_t*)0x7fff001fed53 = 0xbe;
    *(uint8_t*)0x7fff001fed52 = 0x61;
    *(uint8_t*)0x7fff001fed51 = 0x98;
    *(uint64_t*)0x7fff001fed50 = v5504;

    // 0x1409f0dff: mov ecx, edx
    *(bytes<0>*)<sym> = t450;

    // 0x1409f0e35: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5615;

    // 0x1409f0e48: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5649;

    // 0x1409f0e72: cmp r10, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x1409f0e78: mov ebx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x1409f0e7a: mov dword ptr [rbp - 0x7c], edx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t453;
    *(uint32_t*)0x7fff001fedb4 = t452;

    // 0x1409f0ea3: mov ecx, edx
    *(bytes<0>*)<sym> = t454;

    // 0x1409f0ebc: cmp r14, rcx
    *(bytes<0>*)<sym> = t455;

    // 0x1409f0ec3: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t456;
    *(uint8_t*)0x7fff001fee2e = t456;

    // 0x1409f0eea: mov ecx, edx
    *(bytes<0>*)<sym> = t457;

    // 0x1409f0f0e: cmp r14, rcx
    *(bytes<0>*)<sym> = t458;

    // 0x1409f0f14: mov ebx, edx
    *(bytes<0>*)<sym> = t459;

    // 0x1409f0f16: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = t460;
    *(uint32_t*)0x7fff001fedb8 = t459;

    // 0x1409f0f3c: mov ecx, edx
    *(bytes<0>*)<sym> = t461;

    // 0x1409f0f4b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t462;
    *(uint8_t*)0x7fff001fed5e = t463;
    *(uint8_t*)0x7fff001fed5d = t464;
    *(uint8_t*)0x7fff001fed5c = t465;
    *(uint8_t*)0x7fff001fed5b = t466;
    *(uint8_t*)0x7fff001fed5a = t467;
    *(uint8_t*)0x7fff001fed59 = t468;
    *(uint64_t*)0x7fff001fed58 = v5959;

    // 0x1409f0f56: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5676;

    // 0x1409f0f73: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6010;

    // 0x1409f0f82: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6032;

    // 0x1409f0fb1: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x4f;
    *(uint8_t*)0x7fff001fed9e = 0x5e;
    *(uint8_t*)0x7fff001fed9d = 0xd9;
    *(uint8_t*)0x7fff001fed9c = 0xa8;
    *(uint8_t*)0x7fff001fed9b = 0x3e;
    *(uint8_t*)0x7fff001fed9a = 0xd5;
    *(uint8_t*)0x7fff001fed99 = 0x6b;
    *(uint64_t*)0x7fff001fed98 = v5464;

    // 0x1409f0fc9: mov ecx, eax
    *(bytes<0>*)<sym> = t469;

    // 0x1409f0ffe: mov ecx, r10d
    *(bytes<0>*)<sym> = t470;

    // 0x1409f101f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6220;

    // 0x1409f103a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x1409f1064: mov ecx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x1409f107d: cmp r11, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x1409f1083: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t474;
    *(uint8_t*)0x7fff001fee2f = t474;

    // 0x1409f10a9: mov ecx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x1409f10b5: mov r11d, r15d
    *(bytes<0>*)<sym> = t476;

    // 0x1409f10cd: cmp r14, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x1409f10d3: mov r10d, eax
    *(bytes<0>*)<sym> = t478;

    // 0x1409f10d6: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t479;
    *(uint32_t*)0x7fff001fedbc = t478;

    // 0x1409f10fc: mov ecx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1409f110b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t481;
    *(uint8_t*)0x7fff001fed6e = t482;
    *(uint8_t*)0x7fff001fed6d = t483;
    *(uint8_t*)0x7fff001fed6c = t484;
    *(uint8_t*)0x7fff001fed6b = t485;
    *(uint8_t*)0x7fff001fed6a = t486;
    *(uint8_t*)0x7fff001fed69 = t487;
    *(uint64_t*)0x7fff001fed68 = v6507;

    // 0x1409f1163: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t488;
    *(uint8_t*)0x7fff001fedde = t489;
    *(uint8_t*)0x7fff001feddd = t490;
    *(uint8_t*)0x7fff001feddc = t491;
    *(uint8_t*)0x7fff001feddb = t492;
    *(uint8_t*)0x7fff001fedda = t493;
    *(uint8_t*)0x7fff001fedd9 = t494;
    *(uint64_t*)0x7fff001fedd8 = v6626;

    // 0x1409f116a: mov ecx, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x1409f116d: and ecx, 0xae3ba4e7
    *(bytes<0>*)<sym> = t496;

    // 0x1409f11d8: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t497;
    *(uint8_t*)0x7fff001fedd6 = t498;
    *(uint8_t*)0x7fff001fedd5 = t499;
    *(uint8_t*)0x7fff001fedd4 = t500;
    *(uint8_t*)0x7fff001fedd3 = t439;
    *(uint8_t*)0x7fff001fedd2 = t440;
    *(uint8_t*)0x7fff001fedd1 = t441;
    *(uint64_t*)0x7fff001fedd0 = v6765;

    // 0x1409f11eb: and r14d, 0x38b879c
    *(bytes<0>*)<sym> = t501;

    // 0x1409f11f5: cmp r9, rsi
    *(bytes<0>*)<sym> = t502;

    // 0x1409f11fc: or r8d, r14d
    *(bytes<0>*)<sym> = t503;

    // 0x1409f11ff: cmp rsi, rbx
    *(bytes<0>*)<sym> = t504;

    // 0x1409f1202: adc edi, 0
    *(bytes<0>*)<sym> = t505;

    // 0x1409f1205: sub edi, r8d
    *(bytes<0>*)<sym> = t506;

    // 0x1409f120b: add edi, 0x3c5c3ce
    *(bytes<0>*)<sym> = t507;

    // 0x1409f124d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t508;
    *(uint8_t*)0x7fff001fee06 = t509;
    *(uint8_t*)0x7fff001fee05 = t510;
    *(uint8_t*)0x7fff001fee04 = t511;
    *(uint8_t*)0x7fff001fee03 = t439;
    *(uint8_t*)0x7fff001fee02 = t440;
    *(uint8_t*)0x7fff001fee01 = t441;
    *(uint64_t*)0x7fff001fee00 = v6964;

    // 0x1409f127d: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6615;

    // 0x1409f12a1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t512;
    *(uint8_t*)0x7fff001fedf6 = t513;
    *(uint8_t*)0x7fff001fedf5 = t514;
    *(uint8_t*)0x7fff001fedf4 = t515;
    *(uint8_t*)0x7fff001fedf3 = t516;
    *(uint8_t*)0x7fff001fedf2 = t517;
    *(uint8_t*)0x7fff001fedf1 = t518;
    *(uint64_t*)0x7fff001fedf0 = v7063;

    // 0x1409f12d7: mov eax, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t478;

    // 0x1409f12fd: mov r8d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t459;

    // 0x1409f130c: mov r8d, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t452;

    // 0x1409f1352: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7280;

    // 0x1409f135d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7299;

    // 0x1409f13a5: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409f13af: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1409f13cf: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7494;

    // 0x1409f13d7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7512;

    // 0x1409f13e1: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409f13ff: mov qword ptr [r14 + r15], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7553;

    // 0x1409f1406: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409f1415: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfffa0000;

    // 0x1409f1422: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = t519;
    *(uint8_t*)0x7fff001fee46 = t520;
    *(uint8_t*)0x7fff001fee45 = t521;
    *(uint8_t*)0x7fff001fee44 = t522;
    *(uint8_t*)0x7fff001fee43 = t523;
    *(uint8_t*)0x7fff001fee42 = t524;
    *(uint8_t*)0x7fff001fee41 = t525;
    *(uint64_t*)0x7fff001fee40 = v7607;

    // 0x1409f1425: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t526;
    *(uint8_t*)0x7fff001fee4e = t527;
    *(uint8_t*)0x7fff001fee4d = t528;
    *(uint8_t*)0x7fff001fee4c = t529;
    *(uint8_t*)0x7fff001fee4b = t530;
    *(uint8_t*)0x7fff001fee4a = t531;
    *(uint8_t*)0x7fff001fee49 = t532;
    *(uint64_t*)0x7fff001fee48 = v6942;

    // 0x1409f1429: mov qword ptr [rax + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t533;
    *(uint8_t*)0x7fff001fee76 = t534;
    *(uint8_t*)0x7fff001fee75 = t535;
    *(uint8_t*)0x7fff001fee74 = t536;
    *(uint8_t*)0x7fff001fee73 = t537;
    *(uint8_t*)0x7fff001fee72 = t538;
    *(uint8_t*)0x7fff001fee71 = t539;
    *(uint64_t*)0x7fff001fee70 = v7043;

    // 0x1409f1431: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t540;
    *(uint8_t*)0x7fff001fee96 = t541;
    *(uint8_t*)0x7fff001fee95 = t542;
    *(uint8_t*)0x7fff001fee94 = t543;
    *(uint8_t*)0x7fff001fee93 = t544;
    *(uint8_t*)0x7fff001fee92 = t545;
    *(uint8_t*)0x7fff001fee91 = t546;
    *(uint64_t*)0x7fff001fee90 = v7642;

    // 0x1409f1439: mov qword ptr [rax + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7655;

    // 0x1409f1444: mov qword ptr [rax + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7668;

    // 0x1409f1457: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0xffa0000;

    // 0x1409f14ac: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t547;
    *(uint8_t*)0x7fff001fef2e = t548;
    *(uint8_t*)0x7fff001fef2d = t549;
    *(uint8_t*)0x7fff001fef2c = t550;
    *(uint8_t*)0x7fff001fef2b = t551;
    *(uint8_t*)0x7fff001fef2a = t552;
    *(uint8_t*)0x7fff001fef29 = t553;
    *(uint64_t*)0x7fff001fef28 = v7808;

    // 0x1409f1554: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7991;

    // 0x1409f1577: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t554;
    *(uint8_t*)0x7fff001fef3e = t555;
    *(uint8_t*)0x7fff001fef3d = t556;
    *(uint8_t*)0x7fff001fef3c = t557;
    *(uint8_t*)0x7fff001fef3b = t558;
    *(uint8_t*)0x7fff001fef3a = t559;
    *(uint8_t*)0x7fff001fef39 = t560;
    *(uint64_t*)0x7fff001fef38 = v8022;

    // 0x1409f159a: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t561;
    *(uint8_t*)0x7fff001fef46 = t562;
    *(uint8_t*)0x7fff001fef45 = t563;
    *(uint8_t*)0x7fff001fef44 = t564;
    *(uint8_t*)0x7fff001fef43 = t565;
    *(uint8_t*)0x7fff001fef42 = t566;
    *(uint8_t*)0x7fff001fef41 = t567;
    *(uint64_t*)0x7fff001fef40 = v8053;

    // 0x1409f15c1: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t568;
    *(uint8_t*)0x7fff001fef96 = t569;
    *(uint8_t*)0x7fff001fef95 = t570;
    *(uint8_t*)0x7fff001fef94 = t571;
    *(uint8_t*)0x7fff001fef93 = t572;
    *(uint8_t*)0x7fff001fef92 = t573;
    *(uint8_t*)0x7fff001fef91 = t574;
    *(uint64_t*)0x7fff001fef90 = v8094;

    // 0x1409f162c: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t575;
    *(uint8_t*)0x7fff001fefb6 = t576;
    *(uint8_t*)0x7fff001fefb5 = t577;
    *(uint8_t*)0x7fff001fefb4 = t578;
    *(uint8_t*)0x7fff001fefb3 = t579;
    *(uint8_t*)0x7fff001fefb2 = t580;
    *(uint8_t*)0x7fff001fefb1 = t581;
    *(uint64_t*)0x7fff001fefb0 = v8236;

    // 0x1409f16b7: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8393;

    // 0x1409f16d2: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t582;
    *(uint8_t*)0x7fff001fefe6 = t583;
    *(uint8_t*)0x7fff001fefe5 = t584;
    *(uint8_t*)0x7fff001fefe4 = t585;
    *(uint8_t*)0x7fff001fefe3 = t586;
    *(uint8_t*)0x7fff001fefe2 = t587;
    *(uint8_t*)0x7fff001fefe1 = t588;
    *(uint64_t*)0x7fff001fefe0 = v8422;

    // 0x1403c257d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x1403c2582;

    // 0x1403c258a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x1403c258e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t589;
    *(uint8_t*)0x7fff001feff6 = t590;
    *(uint8_t*)0x7fff001feff5 = t591;
    *(uint8_t*)0x7fff001feff4 = t592;
    *(uint8_t*)0x7fff001feff3 = t593;
    *(uint8_t*)0x7fff001feff2 = t594;
    *(uint8_t*)0x7fff001feff1 = t595;
    *(uint64_t*)0x7fff001feff0 = v8591;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t596;
    *(uint8_t*)0x7fff001fefee = t597;
    *(uint8_t*)0x7fff001fefed = t598;
    *(uint8_t*)0x7fff001fefec = t599;
    *(uint8_t*)0x7fff001fefeb = t600;
    *(uint8_t*)0x7fff001fefea = t601;
    *(uint8_t*)0x7fff001fefe9 = t602;
    *(uint64_t*)0x7fff001fefe8 = v8599;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t603;
    *(uint8_t*)0x7fff001fefe6 = t604;
    *(uint8_t*)0x7fff001fefe5 = t605;
    *(uint8_t*)0x7fff001fefe4 = t606;
    *(uint8_t*)0x7fff001fefe3 = t607;
    *(uint8_t*)0x7fff001fefe2 = t608;
    *(uint8_t*)0x7fff001fefe1 = t609;
    *(uint64_t*)0x7fff001fefe0 = v8631;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t610;
    *(uint8_t*)0x7fff001fefde = t611;
    *(uint8_t*)0x7fff001fefdd = t612;
    *(uint8_t*)0x7fff001fefdc = t613;
    *(uint8_t*)0x7fff001fefdb = t614;
    *(uint8_t*)0x7fff001fefda = t615;
    *(uint8_t*)0x7fff001fefd9 = t616;
    *(uint64_t*)0x7fff001fefd8 = v8629;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;
```
