# Devirtualized pseudocode — chain driver_14047dbda

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047dbda` |
| seed | `0xecbd3fae512b29f2` |
| insns_emulated | `3781` |
| expected_insns | `1112` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cef1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1056 |
| raw mem_writes | 6344 |
| stmts after lifting | 2270 |
| constant-only writes before fold | 1270 |
| constant-only writes after fold  | 1270 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 680 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cef3
```

## CSE common sub-expressions

```
    t1 = (v3077 * v2818)
    t2 = (v3083 & v3064)
    t3 = (v3092 + 0x8)
    t4 = (v3109 >> 0x25)
    t5 = zext<?>(v3118)
    t6 = concat(0x0, (((~(v3136) & ~(v3140)) == 1) ? 0x1 : 0x0))
    t7 = (v3094 & v3064)
    t8 = zext<?>(v3159)
    t9 = (v3160 << 0x25)
   t10 = (v3168 | v3144)
   t11 = (v3182 - v3175)
   t12 = zext<?>(v3293)
   t13 = (v3322 & v3064)
   t14 = concat(0x0, (((~(v3340) & ~(v3344)) == 1) ? 0x1 : 0x0))
   t15 = (v3348 + 0x8)
   t16 = (v3350 & v3064)
   t17 = zext<?>(v3373)
   t18 = (v3374 << 0x25)
   t19 = (v3382 | v3358)
   t20 = (v3456 - v3389)
   t21 = (v5254 ^ v5250)
   t22 = (v5256 * v5250)
   t23 = (v5267 >> 0x3c)
   t24 = (v5276 >> 0x20)
   t25 = (v5278 >> (zext<64>(extract<7:0>(v5269)) & 0x3f))
   t26 = (v5294 ^ v5292)
   t27 = (v5298 * v5292)
   t28 = (v5309 >> 0x3c)
   t29 = (v5318 >> 0x20)
   t30 = (v5320 >> (zext<64>(extract<7:0>(v5311)) & 0x3f))
   t31 = (v5285 ^ v5263)
   t32 = (v5334 * v5250)
   t33 = (v5327 ^ v5305)
   t34 = (v5345 * v5292)
   t35 = (v5341 ^ v5352)
   t36 = (v5363 ^ v5356)
   t37 = (v5374 ^ v5372)
   t38 = (v5376 * v5372)
   t39 = (v5387 >> 0x3c)
   t40 = (v5396 >> 0x20)
   t41 = (v5398 >> (zext<64>(extract<7:0>(v5389)) & 0x3f))
   t42 = (v5405 ^ v5383)
   t43 = (v5412 * v5372)
   t44 = (v5419 ^ v5352)
   t45 = (v5430 ^ v5423)
   t46 = (v5432 | v5365)
   t47 = concat(0x0, ((v5455 == 1) ? 0x1 : 0x0))
   t48 = (v5472 ^ v5470)
   t49 = (v5474 * v5470)
   t50 = (v5485 >> 0x3c)
   t51 = (v5494 >> 0x20)
   t52 = (v5496 >> (zext<64>(extract<7:0>(v5487)) & 0x3f))
   t53 = (v5503 ^ v5481)
   t54 = (v5523 * v5470)
   t55 = (v5530 ^ v5352)
   t56 = (v5541 ^ v5534)
   t57 = concat(0x0, ((v5555 == 1) ? 0x1 : 0x0))
   t58 = (v5574 ^ v5572)
   t59 = (v5576 * v5572)
   t60 = (v5587 >> 0x3c)
   t61 = (v5596 >> 0x20)
   t62 = (v5598 >> (zext<64>(extract<7:0>(v5589)) & 0x3f))
   t63 = zext<?>(v5612)
   t64 = (v5605 ^ v5583)
   t65 = (v5631 * v5572)
   t66 = (v5638 ^ v5352)
   t67 = (v5670 + v5662)
   t68 = (v5672 * v5613)
   t69 = (v5772 - v5724)
   t70 = (v5743 - v5724)
   t71 = (v5786 - v5782)
   t72 = (v5806 ^ v5802)
   t73 = (v5808 * v5802)
   t74 = (v5819 >> 0x3c)
   t75 = (v5828 >> 0x20)
   t76 = (v5830 >> (zext<64>(extract<7:0>(v5821)) & 0x3f))
   t77 = (v5844 + v5794)
   t78 = (v5837 ^ v5815)
   t79 = (v5854 * v5802)
   t80 = (v5867 ^ v5865)
   t81 = (v5869 * v5865)
   t82 = (v5880 >> 0x3c)
   t83 = (v5889 >> 0x20)
   t84 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
   t85 = (v5898 ^ v5876)
   t86 = (v5905 * v5865)
   t87 = (v5912 ^ v5861)
   t88 = (v5923 ^ v5916)
   t89 = (v5934 ^ v5932)
   t90 = (v5936 * v5932)
   t91 = (v5947 >> 0x3c)
   t92 = (v5956 >> 0x20)
   t93 = (v5958 >> (zext<64>(extract<7:0>(v5949)) & 0x3f))
   t94 = (v5965 ^ v5943)
   t95 = (v5972 * v5932)
   t96 = (v5979 ^ v5861)
   t97 = (v5990 ^ v5983)
   t98 = (v6023 + v5724)
   t99 = (v6025 + v6033)
  t100 = (v5992 | v5925)
  t101 = concat(0xb473ee7ac7c8ba, ((v6048 == 1) ? 0x1 : 0x0))
  t102 = (v6054 ^ v6052)
  t103 = (v6056 * v6052)
  t104 = (v6067 >> 0x3c)
  t105 = (v6076 >> 0x20)
  t106 = (v6078 >> (zext<64>(extract<7:0>(v6069)) & 0x3f))
  t107 = (v6085 ^ v6063)
  t108 = (v6092 * v6052)
  t109 = concat(0x0, (0x1 & ((v6048 == 1) ? 0x1 : 0x0)))
  t110 = (v6099 ^ v5861)
  t111 = concat(0x0, ((v6134 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v6141)
  t113 = (v6146 ^ v6144)
  t114 = (v6148 * v6144)
  t115 = (v6159 >> 0x3c)
  t116 = (v6168 >> 0x20)
  t117 = (v6170 >> (zext<64>(extract<7:0>(v6161)) & 0x3f))
  t118 = zext<?>(v6184)
  t119 = (v6177 ^ v6155)
  t120 = (v6203 * v6144)
  t121 = (v6210 ^ v5861)
  t122 = (v6232 - v5724)
  t123 = (v6234 - v5782)
  t124 = (v6258 + v6250)
  t125 = (v6260 * v6185)
  t126 = (v6033 + v5724)
  t127 = (v6272 + v6268)
  t128 = (v6288 - v6280)
  t129 = (v6035 + v6268)
  t130 = (v6487 + v6519)
  t131 = (v6704 - v5724)
  t132 = (v6706 - v5782)
  t133 = (v6722 - v6268)
  t134 = (v6730 - v6519)
  t135 = (v6746 + v6738)
  t136 = (v6781 * v6779)
  t137 = (v6783 + v6787)
  t138 = (v6799 * v6789)
  t139 = (v6810 - v6806)
  t140 = (v6822 + v6806)
  t141 = -(v6855)
  t142 = (v6865 - v6779)
  t143 = (v6847 + v6867)
  t144 = (v6889 + v6787)
  t145 = (v6905 * v6907)
  t146 = (v6867 + v6913)
  t147 = (v6923 - v6909)
  t148 = (v6931 + v6787)
  t149 = (v6826 + v6779)
  t150 = (v6897 - v6909)
  t151 = (v6955 + v6909)
  t152 = (v6963 - v6981)
  t153 = (v6971 + v6981)
  t154 = (v7001 + v6993)
  t155 = (v7055 | v5450)
  t156 = concat(0x0, ((v7062 == 0) ? 0x1 : 0x0))
  t157 = (v7077 | v6820)
  t158 = (v7079 * v7040)
  t159 = (v7102 - v7090)
  t160 = (v7119 + v7109)
  t161 = (v7040 - v7135)
  t162 = (v7151 * v7034)
  t163 = (v6907 | v6979)
  t164 = (v7143 * v7157)
  t165 = (v7153 - v7117)
  t166 = (v7179 - v7175)
  t167 = (v7203 + v7175)
  t168 = (v7231 * v6913)
  t169 = (v7291 ^ v7287)
  t170 = (v7293 * v7287)
  t171 = (v7304 >> 0x3c)
  t172 = (v7313 >> 0x20)
  t173 = (v7315 >> (zext<64>(extract<7:0>(v7306)) & 0x3f))
  t174 = (v7322 ^ v7300)
  t175 = (v7335 * v7287)
  t176 = (v7348 ^ v7346)
  t177 = (v7350 * v7346)
  t178 = (v7361 >> 0x3c)
  t179 = (v7357 >> 0x20)
  t180 = (v7372 >> (zext<64>(extract<7:0>(v7365)) & 0x3f))
  t181 = (v7379 ^ v7363)
  t182 = (v7386 * v7346)
  t183 = (v7393 ^ v7342)
  t184 = (v7404 ^ v7397)
  t185 = (v7406 + v2844)
  t186 = (v7421 * v7413)
  t187 = (v7427 + v7423)
  t188 = (v7457 * v5613)
  t189 = -(v7465)
  t190 = (v7473 + v7477)
  t191 = (v7477 - v7495)
  t192 = (v7471 + v7499)
  t193 = (v7529 * v6185)
  t194 = (v7519 - v7537)
  t195 = (v7551 + v7541)
  t196 = (v7553 + v7541)
  t197 = (v7581 + v7495)
  t198 = (v7597 + v7537)
  t199 = (v7565 - v7613)
  t200 = (v7605 + v7613)
  t201 = zext<?>(v7745)
  t202 = (v7764 | v7493)
  t203 = (v7784 | v7746)
  t204 = (v7868 - v7861)
  t205 = (v7878 + v7870)
  t206 = (v7906 | v7899)
  t207 = (v7908 * v7880)
  t208 = (v7921 + v7915)
  t209 = (v7952 + v5642)
  t210 = (v7960 * v7968)
  t211 = (v7974 - v7970)
  t212 = (v7984 + v7970)
  t213 = (v7996 - v7988)
  t214 = (v8006 + v7998)
  t215 = (v8030 - v8026)
  t216 = (v7950 - v7988)
  t217 = (v8058 + v6686)
  t218 = (v8008 * v8074)
  t219 = (v8066 - v8076)
  t220 = (v8088 + v8080)
  t221 = (v8076 + v7988)
  t222 = (v8106 + v8098)
  t223 = (v8139 + v8032)
  t224 = (v8141 * v8074)
  t225 = (v8151 + v8159)
  t226 = (v8222 * v7968)
  t227 = -(v8230)
  t228 = (v8242 + v8234)
  t229 = (v8234 - v8252)
  t230 = (v8264 + v8256)
  t231 = (v8074 * v8278)
  t232 = (v8278 - v8286)
  t233 = (v8298 + v8290)
  t234 = (v8290 - v8308)
  t235 = (v8320 + v8312)
  t236 = (v8334 + v8230)
  t237 = (v8342 + v8252)
  t238 = (v8358 + v8286)
  t239 = (v8366 + v8308)
  t240 = (v8390 + v8382)
  t241 = (v8392 + v6760)
  t242 = extract<63:56>(v2048)
  t243 = extract<55:48>(v2048)
  t244 = extract<47:40>(v2048)
  t245 = extract<39:32>(v2048)
  t246 = extract<31:24>(v2048)
  t247 = extract<23:16>(v2048)
  t248 = extract<15:8>(v2048)
  t249 = extract<63:56>(v2050)
  t250 = extract<55:48>(v2050)
  t251 = extract<47:40>(v2050)
  t252 = extract<39:32>(v2050)
  t253 = extract<31:24>(v2050)
  t254 = extract<23:16>(v2050)
  t255 = extract<15:8>(v2050)
  t256 = extract<63:56>(v2054)
  t257 = extract<55:48>(v2054)
  t258 = extract<47:40>(v2054)
  t259 = extract<39:32>(v2054)
  t260 = extract<31:24>(v2054)
  t261 = extract<23:16>(v2054)
  t262 = extract<15:8>(v2054)
  t263 = extract<63:56>(v2058)
  t264 = extract<55:48>(v2058)
  t265 = extract<47:40>(v2058)
  t266 = extract<39:32>(v2058)
  t267 = extract<31:24>(v2058)
  t268 = extract<23:16>(v2058)
  t269 = extract<15:8>(v2058)
  t270 = extract<63:56>(v2056)
  t271 = extract<55:48>(v2056)
  t272 = extract<47:40>(v2056)
  t273 = extract<39:32>(v2056)
  t274 = extract<31:24>(v2056)
  t275 = extract<23:16>(v2056)
  t276 = extract<15:8>(v2056)
  t277 = extract<63:56>(v2051)
  t278 = extract<55:48>(v2051)
  t279 = extract<47:40>(v2051)
  t280 = extract<39:32>(v2051)
  t281 = extract<31:24>(v2051)
  t282 = extract<23:16>(v2051)
  t283 = extract<15:8>(v2051)
  t284 = extract<63:56>(v2053)
  t285 = extract<55:48>(v2053)
  t286 = extract<47:40>(v2053)
  t287 = extract<39:32>(v2053)
  t288 = extract<31:24>(v2053)
  t289 = extract<23:16>(v2053)
  t290 = extract<15:8>(v2053)
  t291 = extract<63:56>(v2055)
  t292 = extract<55:48>(v2055)
  t293 = extract<47:40>(v2055)
  t294 = extract<39:32>(v2055)
  t295 = extract<31:24>(v2055)
  t296 = extract<23:16>(v2055)
  t297 = extract<15:8>(v2055)
  t298 = extract<63:56>(v2057)
  t299 = extract<55:48>(v2057)
  t300 = extract<47:40>(v2057)
  t301 = extract<39:32>(v2057)
  t302 = extract<31:24>(v2057)
  t303 = extract<23:16>(v2057)
  t304 = extract<15:8>(v2057)
  t305 = extract<63:56>(v2403)
  t306 = extract<55:48>(v2403)
  t307 = extract<47:40>(v2403)
  t308 = extract<39:32>(v2403)
  t309 = extract<31:24>(v2403)
  t310 = extract<23:16>(v2403)
  t311 = extract<15:8>(v2403)
  t312 = extract<63:56>(v2059)
  t313 = extract<55:48>(v2059)
  t314 = extract<47:40>(v2059)
  t315 = extract<39:32>(v2059)
  t316 = extract<31:24>(v2059)
  t317 = extract<23:16>(v2059)
  t318 = extract<15:8>(v2059)
  t319 = extract<63:56>(v2049)
  t320 = extract<55:48>(v2049)
  t321 = extract<47:40>(v2049)
  t322 = extract<39:32>(v2049)
  t323 = extract<31:24>(v2049)
  t324 = extract<23:16>(v2049)
  t325 = extract<15:8>(v2049)
  t326 = extract<63:56>(v2818)
  t327 = extract<55:48>(v2818)
  t328 = extract<47:40>(v2818)
  t329 = extract<39:32>(v2818)
  t330 = extract<31:24>(v2818)
  t331 = extract<23:16>(v2818)
  t332 = extract<15:8>(v2818)
  t333 = extract<63:56>(v2831)
  t334 = extract<55:48>(v2831)
  t335 = extract<47:40>(v2831)
  t336 = extract<39:32>(v2831)
  t337 = extract<31:24>(v2831)
  t338 = extract<23:16>(v2831)
  t339 = extract<15:8>(v2831)
  t340 = extract<63:56>(v2949)
  t341 = extract<55:48>(v2949)
  t342 = extract<47:40>(v2949)
  t343 = extract<39:32>(v2949)
  t344 = extract<31:24>(v2949)
  t345 = extract<23:16>(v2949)
  t346 = extract<15:8>(v2949)
  t347 = extract<63:56>(v3008)
  t348 = extract<55:48>(v3008)
  t349 = extract<47:40>(v3008)
  t350 = extract<39:32>(v3008)
  t351 = extract<31:24>(v3008)
  t352 = extract<23:16>(v3008)
  t353 = extract<15:8>(v3008)
  t354 = extract<63:56>(v3034)
  t355 = extract<55:48>(v3034)
  t356 = extract<47:40>(v3034)
  t357 = extract<39:32>(v3034)
  t358 = extract<31:24>(v3034)
  t359 = extract<23:16>(v3034)
  t360 = extract<15:8>(v3034)
  t361 = extract<31:0>(v3111)
  t362 = -(v3085)
  t363 = (v3144 - 0x8)
  t364 = ((extract<31:0>(v3142) + v3118) + zext<?>(v3153))
  t365 = extract<63:56>(v3079)
  t366 = extract<55:48>(v3079)
  t367 = extract<47:40>(v3079)
  t368 = extract<39:32>(v3079)
  t369 = extract<31:24>(v3079)
  t370 = extract<23:16>(v3079)
  t371 = extract<15:8>(v3079)
  t372 = -(v3324)
  t373 = (v3358 - 0x8)
  t374 = ((extract<31:0>(v3346) + v3293) + zext<?>(v3367))
  t375 = extract<63:56>(v3466)
  t376 = extract<55:48>(v3466)
  t377 = extract<47:40>(v3466)
  t378 = extract<39:32>(v3466)
  t379 = extract<31:24>(v3466)
  t380 = extract<23:16>(v3466)
  t381 = extract<15:8>(v3466)
  t382 = extract<63:56>(v5450)
  t383 = extract<55:48>(v5450)
  t384 = extract<47:40>(v5450)
  t385 = extract<39:32>(v5450)
  t386 = extract<31:24>(v5450)
  t387 = extract<23:16>(v5450)
  t388 = extract<15:8>(v5450)
  t389 = extract<63:56>(v5550)
  t390 = extract<55:48>(v5550)
  t391 = extract<47:40>(v5550)
  t392 = extract<39:32>(v5550)
  t393 = extract<31:24>(v5550)
  t394 = extract<23:16>(v5550)
  t395 = extract<15:8>(v5550)
  t396 = (extract<31:0>(v5570) & extract<31:0>(v5468))
  t397 = extract<63:56>(v5613)
  t398 = extract<55:48>(v5613)
  t399 = extract<47:40>(v5613)
  t400 = extract<39:32>(v5613)
  t401 = extract<31:24>(v5612)
  t402 = extract<23:16>(v5612)
  t403 = extract<15:8>(v5612)
  t404 = extract<63:56>(v5642)
  t405 = extract<55:48>(v5642)
  t406 = extract<47:40>(v5642)
  t407 = extract<39:32>(v5642)
  t408 = extract<31:24>(v5642)
  t409 = extract<23:16>(v5642)
  t410 = extract<15:8>(v5642)
  t411 = (v6112 - v6119)
  t412 = (0x1 & ((v6048 == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v6140)
  t414 = (extract<31:0>(v6138) & v6141)
  t415 = extract<63:56>(v6185)
  t416 = extract<55:48>(v6185)
  t417 = extract<47:40>(v6185)
  t418 = extract<39:32>(v6185)
  t419 = extract<31:24>(v6184)
  t420 = extract<23:16>(v6184)
  t421 = extract<15:8>(v6184)
  t422 = extract<63:56>(v6214)
  t423 = extract<55:48>(v6214)
  t424 = extract<47:40>(v6214)
  t425 = extract<39:32>(v6214)
  t426 = extract<31:24>(v6214)
  t427 = extract<23:16>(v6214)
  t428 = extract<15:8>(v6214)
  t429 = extract<63:56>(v6760)
  t430 = extract<55:48>(v6760)
  t431 = extract<47:40>(v6760)
  t432 = extract<39:32>(v6760)
  t433 = extract<31:24>(v6760)
  t434 = extract<23:16>(v6760)
  t435 = extract<15:8>(v6760)
  t436 = extract<63:56>(v7015)
  t437 = extract<55:48>(v7015)
  t438 = extract<47:40>(v7015)
  t439 = extract<39:32>(v7015)
  t440 = extract<31:24>(v7015)
  t441 = extract<23:16>(v7015)
  t442 = extract<15:8>(v7015)
  t443 = extract<63:56>(v7157)
  t444 = extract<55:48>(v7157)
  t445 = extract<47:40>(v7157)
  t446 = extract<39:32>(v7157)
  t447 = extract<31:24>(v7157)
  t448 = extract<23:16>(v7157)
  t449 = extract<15:8>(v7157)
  t450 = extract<63:56>(v7682)
  t451 = extract<55:48>(v7682)
  t452 = extract<47:40>(v7682)
  t453 = extract<39:32>(v7682)
  t454 = extract<31:24>(v7682)
  t455 = extract<23:16>(v7682)
  t456 = extract<15:8>(v7682)
  t457 = extract<63:56>(v7695)
  t458 = extract<55:48>(v7695)
  t459 = extract<47:40>(v7695)
  t460 = extract<39:32>(v7695)
  t461 = extract<31:24>(v7695)
  t462 = extract<23:16>(v7695)
  t463 = extract<15:8>(v7695)
  t464 = extract<63:56>(v7223)
  t465 = extract<55:48>(v7223)
  t466 = extract<47:40>(v7223)
  t467 = extract<39:32>(v7223)
  t468 = extract<31:24>(v7223)
  t469 = extract<23:16>(v7223)
  t470 = extract<15:8>(v7223)
  t471 = extract<63:56>(v7273)
  t472 = extract<55:48>(v7273)
  t473 = extract<47:40>(v7273)
  t474 = extract<39:32>(v7273)
  t475 = extract<31:24>(v7273)
  t476 = extract<23:16>(v7273)
  t477 = extract<15:8>(v7273)
  t478 = extract<63:56>(v7645)
  t479 = extract<55:48>(v7645)
  t480 = extract<47:40>(v7645)
  t481 = extract<39:32>(v7645)
  t482 = extract<31:24>(v7645)
  t483 = extract<23:16>(v7645)
  t484 = extract<15:8>(v7645)
  t485 = (0x1 & concat(v7071, v7072, v7073, v7074))
  t486 = extract<63:56>(v7929)
  t487 = extract<55:48>(v7929)
  t488 = extract<47:40>(v7929)
  t489 = extract<39:32>(v7929)
  t490 = extract<31:24>(v7929)
  t491 = extract<23:16>(v7929)
  t492 = extract<15:8>(v7929)
  t493 = extract<63:56>(v8120)
  t494 = extract<55:48>(v8120)
  t495 = extract<47:40>(v8120)
  t496 = extract<39:32>(v8120)
  t497 = extract<31:24>(v8120)
  t498 = extract<23:16>(v8120)
  t499 = extract<15:8>(v8120)
  t500 = extract<63:56>(v8163)
  t501 = extract<55:48>(v8163)
  t502 = extract<47:40>(v8163)
  t503 = extract<39:32>(v8163)
  t504 = extract<31:24>(v8163)
  t505 = extract<23:16>(v8163)
  t506 = extract<15:8>(v8163)
  t507 = extract<7:0>(v8468)
  t508 = (0x2 * extract<7:0>(v8468))
  t509 = (0x3 * extract<7:0>(v8468))
  t510 = (0x4 * extract<7:0>(v8468))
  t511 = (0x5 * extract<7:0>(v8468))
  t512 = (0x6 * extract<7:0>(v8468))
  t513 = (0x7 * extract<7:0>(v8468))
  t514 = (0x8 * extract<7:0>(v8468))
  t515 = (0x9 * extract<7:0>(v8468))
  t516 = (0xa * extract<7:0>(v8468))
  t517 = (0xb * extract<7:0>(v8468))
  t518 = (0xc * extract<7:0>(v8468))
  t519 = (0xd * extract<7:0>(v8468))
  t520 = (0xe * extract<7:0>(v8468))
  t521 = (0xf * extract<7:0>(v8468))
  t522 = (0x10 * extract<7:0>(v8468))
  t523 = (0x11 * extract<7:0>(v8468))
  t524 = (0x12 * extract<7:0>(v8468))
  t525 = (0x13 * extract<7:0>(v8468))
  t526 = (0x14 * extract<7:0>(v8468))
  t527 = (0x15 * extract<7:0>(v8468))
  t528 = (0x16 * extract<7:0>(v8468))
  t529 = (0x17 * extract<7:0>(v8468))
  t530 = (0x18 * extract<7:0>(v8468))
  t531 = (0x19 * extract<7:0>(v8468))
  t532 = (0x1a * extract<7:0>(v8468))
  t533 = (0x1b * extract<7:0>(v8468))
  t534 = (0x1c * extract<7:0>(v8468))
  t535 = (0x1d * extract<7:0>(v8468))
  t536 = (0x1e * extract<7:0>(v8468))
  t537 = (0x1f * extract<7:0>(v8468))
  t538 = (0x20 * extract<7:0>(v8468))
  t539 = (0x21 * extract<7:0>(v8468))
  t540 = (0x22 * extract<7:0>(v8468))
  t541 = (0x23 * extract<7:0>(v8468))
  t542 = (0x24 * extract<7:0>(v8468))
  t543 = (0x25 * extract<7:0>(v8468))
  t544 = (0x26 * extract<7:0>(v8468))
  t545 = (0x27 * extract<7:0>(v8468))
  t546 = (0x28 * extract<7:0>(v8468))
  t547 = (0x29 * extract<7:0>(v8468))
  t548 = (0x2a * extract<7:0>(v8468))
  t549 = (0x2b * extract<7:0>(v8468))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140224470: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415e5785: mov rbp, rsp
    rbp = v2783;

    // 0x1415e578f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1415e579a: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1415e57a3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1415e57ac: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1415e57b4: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1415e57fa: mov r14, rsi
    r14 = v2915;

    // 0x1415e5804: mov rdx, rcx
    rdx = v2921;

    // 0x1415e5817: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1415e5826: imul rsi, r14
    rsi = v2941;

    // 0x1415e5830: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1415e583f: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1415e584b: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1415e5866: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1415e5875: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x1415e5899: mov rdi, rsi
    rdi = v3062;

    // 0x1415e58ad: imul r15, r8
    r15 = t1;

    // 0x1415e58b1: lea r8, [rsi + r15]
    r8 = v3079;

    // 0x1415e58b5: and r8, rax
    r8 = t2;

    // 0x1415e58b8: lea r9, [rsi + r15]
    r9 = v3079;

    // 0x1415e58bc: add r9, 8
    r9 = t3;

    // 0x1415e58c4: mov rdx, r15
    rdx = v3079;

    // 0x1415e58c7: shr rdx, 0x25
    rdx = t4;

    // 0x1415e58cb: add esi, edx
    rsi = t5;

    // 0x1415e58d3: seta r10b
    r10 = t6;

    // 0x1415e58d7: and r9, rax
    r9 = t7;

    // 0x1415e58de: adc r10d, esi
    r10 = t8;

    // 0x1415e58e1: shl r10, 0x25
    r10 = t9;

    // 0x1415e58e5: or r10, r9
    r10 = t10;

    // 0x1415e58ec: sub rsi, r10
    rsi = t11;

    // 0x1415e58ef: imul rsi, r14
    rsi = v3184;

    // 0x1415e5915: imul rdi, r14
    rdi = v3217;

    // 0x1415e5919: mov r10, r14
    r10 = v2917;

    // 0x1415e5942: mov rcx, rdi
    rcx = v3271;

    // 0x1415e5949: add ecx, edx
    rcx = t12;

    // 0x1415e594b: mov rdx, rdi
    rdx = v3271;

    // 0x1415e5958: lea rsi, [rdi + r15]
    rsi = v3079;

    // 0x1415e595c: and rsi, rax
    rsi = t13;

    // 0x1415e5965: seta r14b
    r14 = t14;

    // 0x1415e5969: lea rdx, [rdi + r15]
    rdx = v3079;

    // 0x1415e596d: add rdx, 8
    rdx = t15;

    // 0x1415e5971: and rdx, rax
    rdx = t16;

    // 0x1415e5978: adc r14d, ecx
    r14 = t17;

    // 0x1415e597b: shl r14, 0x25
    r14 = t18;

    // 0x1415e597f: or r14, rdx
    r14 = t19;

    // 0x1415e59b2: sub rdx, r14
    rdx = t20;

    // 0x1415e59b5: imul rdx, r10
    rdx = v3458;

    // 0x1415e5a73: mov rdx, r11
    rdx = v2844;

    // 0x1415e5a7c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3047;

    // 0x1415e5a94: mov r13, r11
    r13 = v3806;

    // 0x1415e5a9e: mov rcx, r13
    rcx = v3824;

    // 0x1415e5aa5: mov rax, r13
    rax = v3824;

    // 0x1415e5ac3: mov rdx, rax
    rdx = v3870;

    // 0x1415e5ad0: mov r9, r11
    r9 = v3806;

    // 0x1415e5ada: mov rcx, r9
    rcx = v3887;

    // 0x1415e5ae1: mov r13, r9
    r13 = v3887;

    // 0x1415e5b17: mov r9, rdx
    r9 = v3874;

    // 0x1415e5b41: mov rdi, r11
    rdi = v3806;

    // 0x1415e5b4b: mov rcx, rdi
    rcx = v4064;

    // 0x1415e5b52: mov r8, rdi
    r8 = v4064;

    // 0x1415e5b9c: mov rcx, r11
    rcx = v4176;

    // 0x1415e5ba3: mov r8, r11
    r8 = v4176;

    // 0x1415e5baa: shr r8, cl
    r8 = v4191;

    // 0x1415e5bad: mov rcx, qword ptr [rbp - 8]
    rcx = v3466;

    // 0x1415e5bea: add r10, r12
    r10 = v3996;

    // 0x1415e5bed: imul r10, qword ptr [rbp - 0x18]
    r10 = v4285;

    // 0x1415e5bff: mov r9, qword ptr [rbp - 0x20]
    r9 = v2846;

    // 0x1415e5c17: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2844;

    // 0x1415e5c27: mov r8, qword ptr [rbp - 0x78]
    r8 = v2995;

    // 0x1415e5c2b: mov rcx, r8
    rcx = v4353;

    // 0x1415e5c3c: mov rax, rcx
    rax = v4357;

    // 0x1415e5c42: mov rdi, rax
    rdi = v4368;

    // 0x1415e5c5b: imul rax, r13
    rax = v4377;

    // 0x1415e5c8e: add rax, rdi
    rax = v4373;

    // 0x1415e5cbf: mov rdi, rax
    rdi = v4453;

    // 0x1415e5ccb: mov r15, rax
    r15 = v4453;

    // 0x1415e5cff: mov r11, rax
    r11 = v4453;

    // 0x1415e5d63: mov rcx, rdi
    rcx = v4785;

    // 0x1415e5d83: imul rdx, r13
    rdx = v4823;

    // 0x1415e5d94: mov r11, qword ptr [rbp - 0x38]
    r11 = v3196;

    // 0x1415e5d98: mov rsi, r11
    rsi = v4855;

    // 0x1415e5d9b: xor rsi, r9
    rsi = v4853;

    // 0x1415e5da2: mov rcx, rsi
    rcx = v4866;

    // 0x1415e5da9: mov rdi, rsi
    rdi = v4866;

    // 0x1415e5dbd: mov r10, r11
    r10 = v4855;

    // 0x1415e5dc0: xor r10, r8
    r10 = v4895;

    // 0x1415e5dc7: mov rcx, r10
    rcx = v4906;

    // 0x1415e5dce: mov rdx, r10
    rdx = v4906;

    // 0x1415e5e00: mov rdi, r11
    rdi = v4855;

    // 0x1415e5e03: xor rdi, rsi
    rdi = v4974;

    // 0x1415e5e0a: mov rcx, rdi
    rcx = v4985;

    // 0x1415e5e11: mov r8, rdi
    r8 = v4985;

    // 0x1415e5e32: mov r9, rcx
    r9 = v5034;

    // 0x1415e5e46: mov rdi, r11
    rdi = v4855;

    // 0x1415e5e49: xor rdi, rsi
    rdi = v5054;

    // 0x1415e5e50: mov rcx, rdi
    rcx = v5065;

    // 0x1415e5e57: mov r8, rdi
    r8 = v5065;

    // 0x1415e5e92: mov r8, r11
    r8 = v4855;

    // 0x1415e5e95: xor r8, rsi
    r8 = v5148;

    // 0x1415e5e9c: mov rcx, r8
    rcx = v5159;

    // 0x1415e5e9f: mov r9, r8
    r9 = v5159;

    // 0x1415e5ed5: mov r14, rcx
    r14 = v5230;

    // 0x1415e5ee6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3079;

    // 0x1415e5eed: mov rsi, rdx
    rsi = v5252;

    // 0x1415e5ef0: xor rsi, r9
    rsi = t21;

    // 0x1415e5ef3: imul rsi, r9
    rsi = t22;

    // 0x1415e5ef7: mov rcx, rsi
    rcx = v5263;

    // 0x1415e5efa: shr rcx, 0x3c
    rcx = t23;

    // 0x1415e5efe: mov rdi, rsi
    rdi = v5263;

    // 0x1415e5f01: shr rdi, 0x20
    rdi = t24;

    // 0x1415e5f05: shr rdi, cl
    rdi = t25;

    // 0x1415e5f12: mov r11, rdx
    r11 = v5252;

    // 0x1415e5f15: mov r15, rdx
    r15 = v5252;

    // 0x1415e5f18: xor r11, r8
    r11 = t26;

    // 0x1415e5f1b: imul r11, r8
    r11 = t27;

    // 0x1415e5f1f: mov rcx, r11
    rcx = v5305;

    // 0x1415e5f22: shr rcx, 0x3c
    rcx = t28;

    // 0x1415e5f26: mov rdx, r11
    rdx = v5305;

    // 0x1415e5f29: shr rdx, 0x20
    rdx = t29;

    // 0x1415e5f2d: shr rdx, cl
    rdx = t30;

    // 0x1415e5f30: xor rdi, rsi
    rdi = t31;

    // 0x1415e5f33: imul rdi, r9
    rdi = t32;

    // 0x1415e5f37: xor rdx, r11
    rdx = t33;

    // 0x1415e5f3a: imul rdx, r8
    rdx = t34;

    // 0x1415e5f3e: xor rdi, rdx
    rdi = t35;

    // 0x1415e5f4b: xor rsi, rdi
    rsi = t36;

    // 0x1415e5f58: mov r8, r15
    r8 = v5296;

    // 0x1415e5f5b: xor r8, rdi
    r8 = t37;

    // 0x1415e5f5e: imul r8, rdi
    r8 = t38;

    // 0x1415e5f62: mov rcx, r8
    rcx = v5383;

    // 0x1415e5f65: shr rcx, 0x3c
    rcx = t39;

    // 0x1415e5f69: mov r9, r8
    r9 = v5383;

    // 0x1415e5f6c: shr r9, 0x20
    r9 = t40;

    // 0x1415e5f70: shr r9, cl
    r9 = t41;

    // 0x1415e5f73: xor r9, r8
    r9 = t42;

    // 0x1415e5f76: imul r9, rdi
    r9 = t43;

    // 0x1415e5f7a: xor r9, rdx
    r9 = t44;

    // 0x1415e5f87: xor rcx, r9
    rcx = t45;

    // 0x1415e5f90: or rcx, rsi
    rcx = t46;

    // 0x1415e5f97: sete dil
    rdi = t47;

    // 0x1415e5fa5: mov r8, r15
    r8 = v5296;

    // 0x1415e5fa8: xor r8, rsi
    r8 = t48;

    // 0x1415e5fab: imul r8, rsi
    r8 = t49;

    // 0x1415e5faf: mov rcx, r8
    rcx = v5481;

    // 0x1415e5fb2: shr rcx, 0x3c
    rcx = t50;

    // 0x1415e5fb6: mov r9, r8
    r9 = v5481;

    // 0x1415e5fb9: shr r9, 0x20
    r9 = t51;

    // 0x1415e5fbd: shr r9, cl
    r9 = t52;

    // 0x1415e5fc0: mov rcx, qword ptr [rbp - 8]
    rcx = v4402;

    // 0x1415e5fc8: xor r9, r8
    r9 = t53;

    // 0x1415e5fcb: imul r9, rsi
    r9 = t54;

    // 0x1415e5fcf: xor r9, rdx
    r9 = t55;

    // 0x1415e5fde: xor rcx, r9
    rcx = t56;

    // 0x1415e5fe8: sete al
    rax = t57;

    // 0x1415e5feb: mov r8, rax
    r8 = v5568;

    // 0x1415e5ff8: mov rsi, r15
    rsi = v5296;

    // 0x1415e5ffb: xor rsi, rax
    rsi = t58;

    // 0x1415e5ffe: imul rsi, rax
    rsi = t59;

    // 0x1415e6002: mov rcx, rsi
    rcx = v5583;

    // 0x1415e6005: shr rcx, 0x3c
    rcx = t60;

    // 0x1415e6009: mov r9, rsi
    r9 = v5583;

    // 0x1415e600c: shr r9, 0x20
    r9 = t61;

    // 0x1415e6010: shr r9, cl
    r9 = t62;

    // 0x1415e6013: and r8d, edi
    r8 = t63;

    // 0x1415e601a: xor r9, rsi
    r9 = t64;

    // 0x1415e601d: imul r9, rax
    r9 = t65;

    // 0x1415e6021: xor r9, rdx
    r9 = t66;

    // 0x1415e602b: mov rax, r9
    rax = v5642;

    // 0x1415e602e: sub rax, r10
    rax = v5660;

    // 0x1415e603b: add rdx, rax
    rdx = t67;

    // 0x1415e603e: imul rdx, r8
    rdx = t68;

    // 0x1415e604c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3806;

    // 0x1415e6057: mov rcx, rdi
    rcx = v5695;

    // 0x1415e605e: mov rsi, rdi
    rsi = v5695;

    // 0x1415e6068: add rdx, r10
    rdx = v5680;

    // 0x1415e6076: mov rax, qword ptr [rbp - 0x20]
    rax = v2846;

    // 0x1415e607a: mov r12, qword ptr [rbp - 0x18]
    r12 = v2917;

    // 0x1415e608f: sub rdi, rdx
    rdi = t69;

    // 0x1415e6092: imul rdi, rax
    rdi = v5774;

    // 0x1415e6096: sub rsi, rdx
    rsi = t70;

    // 0x1415e6099: sub rsi, rdi
    rsi = t71;

    // 0x1415e60a6: mov r15, qword ptr [rbp - 0x28]
    r15 = v3008;

    // 0x1415e60aa: mov r10, r15
    r10 = v5804;

    // 0x1415e60ad: xor r10, r9
    r10 = t72;

    // 0x1415e60b0: imul r10, r9
    r10 = t73;

    // 0x1415e60b4: mov rcx, r10
    rcx = v5815;

    // 0x1415e60b7: shr rcx, 0x3c
    rcx = t74;

    // 0x1415e60bb: mov rax, r10
    rax = v5815;

    // 0x1415e60be: shr rax, 0x20
    rax = t75;

    // 0x1415e60c2: shr rax, cl
    rax = t76;

    // 0x1415e60cf: add r8, rsi
    r8 = t77;

    // 0x1415e60d2: xor rax, r10
    rax = t78;

    // 0x1415e60d5: imul rax, r9
    rax = t79;

    // 0x1415e60e3: mov r9, r15
    r9 = v5804;

    // 0x1415e60e6: xor r9, rsi
    r9 = t80;

    // 0x1415e60e9: imul r9, rsi
    r9 = t81;

    // 0x1415e60ed: mov rcx, r9
    rcx = v5876;

    // 0x1415e60f0: shr rcx, 0x3c
    rcx = t82;

    // 0x1415e60f4: mov r10, r9
    r10 = v5876;

    // 0x1415e60f7: shr r10, 0x20
    r10 = t83;

    // 0x1415e60fb: shr r10, cl
    r10 = t84;

    // 0x1415e60fe: xor r10, r9
    r10 = t85;

    // 0x1415e6101: imul r10, rsi
    r10 = t86;

    // 0x1415e6105: xor r10, rax
    r10 = t87;

    // 0x1415e6112: xor r9, r10
    r9 = t88;

    // 0x1415e611f: mov r10, r15
    r10 = v5804;

    // 0x1415e6122: xor r10, rsi
    r10 = t89;

    // 0x1415e6125: imul r10, rsi
    r10 = t90;

    // 0x1415e6129: mov rcx, r10
    rcx = v5943;

    // 0x1415e612c: shr rcx, 0x3c
    rcx = t91;

    // 0x1415e6130: mov r11, r10
    r11 = v5943;

    // 0x1415e6133: shr r11, 0x20
    r11 = t92;

    // 0x1415e6137: shr r11, cl
    r11 = t93;

    // 0x1415e613a: xor r11, r10
    r11 = t94;

    // 0x1415e613d: imul r11, rsi
    r11 = t95;

    // 0x1415e6141: xor r11, rax
    r11 = t96;

    // 0x1415e614e: xor rcx, r11
    rcx = t97;

    // 0x1415e6151: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4263;

    // 0x1415e6160: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2805;

    // 0x1415e6167: add rsi, rdx
    rsi = t98;

    // 0x1415e616a: lea r11, [rdi + r8]
    r11 = v5782;

    // 0x1415e616e: add rsi, r11
    rsi = t99;

    // 0x1415e6171: or rcx, r9
    rcx = t100;

    // 0x1415e6174: sete bl
    rbx = t101;

    // 0x1415e6181: mov r10, r15
    r10 = v5804;

    // 0x1415e6184: xor r10, r9
    r10 = t102;

    // 0x1415e6187: imul r10, r9
    r10 = t103;

    // 0x1415e618b: mov rcx, r10
    rcx = v6063;

    // 0x1415e618e: shr rcx, 0x3c
    rcx = t104;

    // 0x1415e6192: mov r14, r10
    r14 = v6063;

    // 0x1415e6195: shr r14, 0x20
    r14 = t105;

    // 0x1415e6199: shr r14, cl
    r14 = t106;

    // 0x1415e619c: xor r14, r10
    r14 = t107;

    // 0x1415e619f: imul r14, r9
    r14 = t108;

    // 0x1415e61a3: mov r9, r12
    r9 = v5752;

    // 0x1415e61a6: and r9b, bl
    r9 = t109;

    // 0x1415e61a9: xor r14, rax
    r14 = t110;

    // 0x1415e61bc: sete r10b
    r10 = t111;

    // 0x1415e61c0: mov r14, r10
    r14 = v6136;

    // 0x1415e61c3: movzx r9d, r9b
    r9 = t112;

    // 0x1415e61d1: mov rbx, r15
    rbx = v5804;

    // 0x1415e61d4: xor rbx, r10
    rbx = t113;

    // 0x1415e61d7: imul rbx, r10
    rbx = t114;

    // 0x1415e61db: mov rcx, rbx
    rcx = v6155;

    // 0x1415e61de: shr rcx, 0x3c
    rcx = t115;

    // 0x1415e61e2: mov r15, rbx
    r15 = v6155;

    // 0x1415e61e5: shr r15, 0x20
    r15 = t116;

    // 0x1415e61e9: shr r15, cl
    r15 = t117;

    // 0x1415e61ec: and r14d, r9d
    r14 = t118;

    // 0x1415e61f3: xor r15, rbx
    r15 = t119;

    // 0x1415e61f6: imul r15, r10
    r15 = t120;

    // 0x1415e61fa: xor r15, rax
    r15 = t121;

    // 0x1415e6201: mov rax, r15
    rax = v6214;

    // 0x1415e6204: sub rax, rdx
    rax = t122;

    // 0x1415e6207: sub rax, rdi
    rax = t123;

    // 0x1415e620a: sub rax, r8
    rax = v6242;

    // 0x1415e6217: add r15, rax
    r15 = t124;

    // 0x1415e621a: imul r15, r14
    r15 = t125;

    // 0x1415e621e: add r11, rdx
    r11 = t126;

    // 0x1415e6221: add r11, r15
    r11 = t127;

    // 0x1415e622e: sub r10, r11
    r10 = t128;

    // 0x1415e623b: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2995;

    // 0x1415e623f: mov r11, rbx
    r11 = v6300;

    // 0x1415e6242: xor r11, r9
    r11 = v6298;

    // 0x1415e6249: mov rcx, r11
    rcx = v6311;

    // 0x1415e6250: mov rax, r11
    rax = v6311;

    // 0x1415e6267: mov r13, rbx
    r13 = v6300;

    // 0x1415e626a: mov r12, rbx
    r12 = v6300;

    // 0x1415e626d: xor r13, r14
    r13 = v6347;

    // 0x1415e6274: mov rcx, r13
    rcx = v6360;

    // 0x1415e627b: mov r11, r13
    r11 = v6360;

    // 0x1415e629d: mov r14, rbx
    r14 = v6300;

    // 0x1415e62a0: xor r14, r9
    r14 = v6411;

    // 0x1415e62a7: mov rcx, r14
    rcx = v6422;

    // 0x1415e62ae: mov r13, r14
    r13 = v6422;

    // 0x1415e62dc: add rsi, r15
    rsi = t129;

    // 0x1415e62df: mov r11, qword ptr [rbp - 0x20]
    r11 = v2846;

    // 0x1415e62e3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4316;

    // 0x1415e62f2: imul r10, r11
    r10 = v6290;

    // 0x1415e62f6: add rsi, r10
    rsi = t130;

    // 0x1415e630d: mov rbx, r12
    rbx = v6351;

    // 0x1415e6310: mov r11, r12
    r11 = v6351;

    // 0x1415e6313: xor r11, r9
    r11 = v6547;

    // 0x1415e631a: mov rcx, r11
    rcx = v6560;

    // 0x1415e6321: mov r14, r11
    r14 = v6560;

    // 0x1415e6353: mov r14, rbx
    r14 = v6549;

    // 0x1415e6356: xor r14, r9
    r14 = v6626;

    // 0x1415e635d: mov rcx, r14
    rcx = v6637;

    // 0x1415e6364: mov r11, r14
    r11 = v6637;

    // 0x1415e6386: mov rax, r11
    rax = v6686;

    // 0x1415e6389: sub rax, rdx
    rax = t131;

    // 0x1415e638c: sub rax, rdi
    rax = t132;

    // 0x1415e638f: sub rax, r8
    rax = v6714;

    // 0x1415e6392: sub rax, r15
    rax = t133;

    // 0x1415e6395: sub rax, r10
    rax = t134;

    // 0x1415e63a2: add rcx, rax
    rcx = t135;

    // 0x1415e63a9: add rcx, rsi
    rcx = v6523;

    // 0x1415e63b0: mov r10, qword ptr [rbp - 0x60]
    r10 = v2818;

    // 0x1415e63be: imul rax, r10
    rax = t136;

    // 0x1415e63cc: add rax, rcx
    rax = t137;

    // 0x1415e63cf: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5230;

    // 0x1415e63d3: or rdx, qword ptr [rbp - 8]
    rdx = v5613;

    // 0x1415e63d7: imul rdx, rax
    rdx = t138;

    // 0x1415e63db: mov rax, rcx
    rax = v6787;

    // 0x1415e63de: sub rax, rdx
    rax = t139;

    // 0x1415e63e1: mov r13, qword ptr [rbp - 0x40]
    r13 = v5754;

    // 0x1415e63e5: imul rax, r13
    rax = v6812;

    // 0x1415e63e9: add rax, rdx
    rax = t140;

    // 0x1415e63f6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2846;

    // 0x1415e640a: mov rdx, rax
    rdx = v6826;

    // 0x1415e640d: neg rdx
    rdx = t141;

    // 0x1415e6410: mov rsi, rdx
    rsi = v6857;

    // 0x1415e6413: sub rsi, r10
    rsi = t142;

    // 0x1415e6416: add rdi, rsi
    rdi = t143;

    // 0x1415e6419: mov r14, qword ptr [rbp - 0x30]
    r14 = v6001;

    // 0x1415e6421: sub rdx, rdi
    rdx = v6857;

    // 0x1415e6424: add rdx, rcx
    rdx = t144;

    // 0x1415e6427: mov r8, rdx
    r8 = v6897;

    // 0x1415e642a: mov r11, qword ptr [rbp - 0x28]
    r11 = v6185;

    // 0x1415e642e: imul r8, r11
    r8 = t145;

    // 0x1415e6432: mov r15, qword ptr [rbp - 0x100]
    r15 = v2949;

    // 0x1415e6439: add rsi, r15
    rsi = t146;

    // 0x1415e643c: sub rsi, rdi
    rsi = v6915;

    // 0x1415e643f: sub rsi, r8
    rsi = t147;

    // 0x1415e6442: add rsi, rcx
    rsi = t148;

    // 0x1415e6445: add rax, r10
    rax = t149;

    // 0x1415e6448: add rax, rdi
    rax = v6947;

    // 0x1415e644b: sub rdx, r8
    rdx = t150;

    // 0x1415e644e: add rax, r8
    rax = t151;

    // 0x1415e6451: mov r9, qword ptr [rbp - 0x18]
    r9 = v6506;

    // 0x1415e6455: imul rsi, r9
    rsi = v6939;

    // 0x1415e6459: sub rdx, rsi
    rdx = t152;

    // 0x1415e645c: add rax, rsi
    rax = t153;

    // 0x1415e6469: add rcx, rax
    rcx = t154;

    // 0x1415e6470: add rcx, rdx
    rcx = v7003;

    // 0x1415e6477: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2831;

    // 0x1415e647b: mov rcx, rsi
    rcx = v7034;

    // 0x1415e647e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3271;

    // 0x1415e6485: sub rcx, rdi
    rcx = v7036;

    // 0x1415e648a: mov rax, qword ptr [rbp - 0xb0]
    rax = v5550;

    // 0x1415e6491: or rax, qword ptr [rbp - 0x50]
    rax = t155;

    // 0x1415e6495: setne dl
    rdx = t156;

    // 0x1415e649c: mov rax, rdx
    rax = v7064;

    // 0x1415e649f: or rax, r13
    rax = t157;

    // 0x1415e64a2: imul rax, rcx
    rax = t158;

    // 0x1415e64a6: add rdi, rax
    rdi = v7086;

    // 0x1415e64b3: mov r10, rbx
    r10 = v6836;

    // 0x1415e64b9: sub rdx, rdi
    rdx = t159;

    // 0x1415e64bc: mov r8, rdi
    r8 = v7090;

    // 0x1415e64c9: add rdi, rdx
    rdi = t160;

    // 0x1415e64d0: mov rbx, r14
    rbx = v6883;

    // 0x1415e64d3: add rax, rdi
    rax = v7086;

    // 0x1415e64d6: sub rcx, rax
    rcx = t161;

    // 0x1415e64e3: imul rax, rsi
    rax = t162;

    // 0x1415e64e7: or r11, r9
    r11 = t163;

    // 0x1415e64ee: imul rcx, r11
    rcx = t164;

    // 0x1415e64f2: sub rax, r8
    rax = t165;

    // 0x1415e64f5: sub rax, rcx
    rax = t166;

    // 0x1415e64f8: sub rax, rdi
    rax = v7187;

    // 0x1415e64fb: add rdi, r8
    rdi = v7117;

    // 0x1415e64fe: add rdi, rcx
    rdi = t167;

    // 0x1415e6505: add rdi, rax
    rdi = v7211;

    // 0x1415e6512: mov rax, r15
    rax = v6913;

    // 0x1415e6515: imul r8, r15
    r8 = t168;

    // 0x1415e6522: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3398;

    // 0x1415e6532: mov r15, r12
    r15 = v6668;

    // 0x1415e6535: add r8, rax
    r8 = v7233;

    // 0x1415e6550: mov r9, qword ptr [rbp - 0x88]
    r9 = v3079;

    // 0x1415e6557: mov rdx, r9
    rdx = v7289;

    // 0x1415e655a: xor rdx, r14
    rdx = t169;

    // 0x1415e655d: imul rdx, r14
    rdx = t170;

    // 0x1415e6561: mov rcx, rdx
    rcx = v7300;

    // 0x1415e6564: shr rcx, 0x3c
    rcx = t171;

    // 0x1415e6568: mov rax, rdx
    rax = v7300;

    // 0x1415e656b: shr rax, 0x20
    rax = t172;

    // 0x1415e656f: shr rax, cl
    rax = t173;

    // 0x1415e6580: xor rax, rdx
    rax = t174;

    // 0x1415e6583: imul rax, r14
    rax = t175;

    // 0x1415e6591: mov rsi, r9
    rsi = v7289;

    // 0x1415e6594: xor rsi, rdx
    rsi = t176;

    // 0x1415e6597: imul rsi, rdx
    rsi = t177;

    // 0x1415e659b: mov rcx, rsi
    rcx = v7357;

    // 0x1415e659e: mov r9, rsi
    r9 = v7357;

    // 0x1415e65a1: shr rcx, 0x3c
    rcx = t178;

    // 0x1415e65a5: shr rsi, 0x20
    rsi = t179;

    // 0x1415e65a9: shr rsi, cl
    rsi = t180;

    // 0x1415e65ac: xor rsi, r9
    rsi = t181;

    // 0x1415e65af: imul rsi, rdx
    rsi = t182;

    // 0x1415e65b3: xor rsi, rax
    rsi = t183;

    // 0x1415e65c0: xor rax, rsi
    rax = t184;

    // 0x1415e65c3: add rax, qword ptr [rbp - 0x90]
    rax = t185;

    // 0x1415e65d4: imul rdx, rax
    rdx = t186;

    // 0x1415e65e2: add rcx, rdx
    rcx = t187;

    // 0x1415e65e5: add r10, r13
    r10 = v7331;

    // 0x1415e65ed: sub r13, r10
    r13 = v7331;

    // 0x1415e65f0: add rcx, r13
    rcx = v7429;

    // 0x1415e65f3: imul rcx, qword ptr [rbp - 8]
    rcx = t188;

    // 0x1415e6602: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3047;

    // 0x1415e660a: sub r13, rcx
    r13 = t189;

    // 0x1415e660d: add rax, r13
    rax = t190;

    // 0x1415e6610: mov r12, qword ptr [rbp - 0x40]
    r12 = v5754;

    // 0x1415e6614: imul rax, r12
    rax = v7485;

    // 0x1415e6618: sub r13, rax
    r13 = t191;

    // 0x1415e661b: add rdx, r13
    rdx = t192;

    // 0x1415e6622: sub r13, rdx
    r13 = v7499;

    // 0x1415e6625: mov r9, qword ptr [rbp - 0x78]
    r9 = v2995;

    // 0x1415e6629: add r9, r13
    r9 = v7519;

    // 0x1415e662c: imul r9, qword ptr [rbp - 0x28]
    r9 = t193;

    // 0x1415e6631: sub r13, r9
    r13 = t194;

    // 0x1415e663e: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4785;

    // 0x1415e6649: add r14, r13
    r14 = t195;

    // 0x1415e664c: add rsi, r13
    rsi = t196;

    // 0x1415e664f: add r10, r11
    r10 = v7283;

    // 0x1415e6652: add r10, rcx
    r10 = v7465;

    // 0x1415e6655: add r10, rax
    r10 = t197;

    // 0x1415e6658: add r10, rdx
    r10 = v7589;

    // 0x1415e665b: add r10, r9
    r10 = t198;

    // 0x1415e665e: imul r14, qword ptr [rbp - 0x18]
    r14 = v7557;

    // 0x1415e6663: sub rsi, r14
    rsi = t199;

    // 0x1415e6666: add r10, r14
    r10 = t200;

    // 0x1415e666d: add r10, rsi
    r10 = v7625;

    // 0x1415e6670: mov rsi, r10
    rsi = v7637;

    // 0x1415e6673: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5208;

    // 0x1415e668f: mov r9, qword ptr [rbp - 0x110]
    r9 = v3021;

    // 0x1415e66a4: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2673;

    // 0x1415e66ab: mov r10, qword ptr [rbp - 0x10]
    r10 = v6760;

    // 0x1415e66b2: mov r10, qword ptr [rbp - 0x60]
    r10 = v7015;

    // 0x1415e66cc: mov r10, rdx
    r10 = v7680;

    // 0x1415e66d3: and r13d, dword ptr [rbp - 0x50]
    r13 = t201;

    // 0x1415e66d7: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2874;

    // 0x1415e66de: mov r8, r15
    r8 = v7271;

    // 0x1415e66e1: or rsi, r15
    rsi = v7271;

    // 0x1415e66e4: mov r15, qword ptr [rbp - 0x70]
    r15 = v7157;

    // 0x1415e66e8: or rsi, r15
    rsi = v7764;

    // 0x1415e66eb: mov r11, r12
    r11 = v7493;

    // 0x1415e66ee: or r15, r12
    r15 = t202;

    // 0x1415e66f1: mov r12, rbx
    r12 = v7133;

    // 0x1415e66f4: or r15, rbx
    r15 = v7775;

    // 0x1415e66f7: or r15, r13
    r15 = t203;

    // 0x1415e670c: add rdx, rax
    rdx = v7662;

    // 0x1415e6721: add r15, rax
    r15 = v7818;

    // 0x1415e6728: mov r13, r8
    r13 = v7755;

    // 0x1415e672b: add r15, rdx
    r15 = v7808;

    // 0x1415e6743: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3034;

    // 0x1415e674a: sub rdx, rax
    rdx = t204;

    // 0x1415e6757: add rcx, rdx
    rcx = t205;

    // 0x1415e675a: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4138;

    // 0x1415e6765: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4246;

    // 0x1415e676f: mov rdx, rsi
    rdx = v7766;

    // 0x1415e6772: or rdx, rdi
    rdx = t206;

    // 0x1415e6775: imul rdx, rcx
    rdx = t207;

    // 0x1415e6786: add rcx, rdx
    rcx = t208;

    // 0x1415e679a: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2805;

    // 0x1415e67a4: add rcx, qword ptr [rbp - 0xb8]
    rcx = t209;

    // 0x1415e67ab: mov r9, qword ptr [rbp - 8]
    r9 = v5613;

    // 0x1415e67af: imul rcx, r9
    rcx = t210;

    // 0x1415e67bd: sub rax, rcx
    rax = t211;

    // 0x1415e67c0: imul rax, r11
    rax = v7976;

    // 0x1415e67c4: add rax, rcx
    rax = t212;

    // 0x1415e67c7: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3047;

    // 0x1415e67cb: sub rdx, rax
    rdx = t213;

    // 0x1415e67d8: add rcx, rdx
    rcx = t214;

    // 0x1415e67e8: imul rdx, r11
    rdx = v8018;

    // 0x1415e67ec: mov r14, qword ptr [rbp - 0x58]
    r14 = v6214;

    // 0x1415e67f0: sub r14, rdx
    r14 = t215;

    // 0x1415e6803: sub rdi, rax
    rdi = t216;

    // 0x1415e6806: add rdi, qword ptr [rbp - 0xa8]
    rdi = t217;

    // 0x1415e680d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6185;

    // 0x1415e6811: imul rcx, rbx
    rcx = t218;

    // 0x1415e6815: sub rdi, rcx
    rdi = t219;

    // 0x1415e6822: add r8, rdi
    r8 = t220;

    // 0x1415e6825: add rcx, rax
    rcx = t221;

    // 0x1415e6832: add rax, rcx
    rax = t222;

    // 0x1415e6839: add rax, r8
    rax = v8108;

    // 0x1415e684d: add rax, r14
    rax = t223;

    // 0x1415e685d: imul rax, rbx
    rax = t224;

    // 0x1415e6861: add rcx, rax
    rcx = t225;

    // 0x1415e688d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5230;

    // 0x1415e68ad: add rcx, rdx
    rcx = v8220;

    // 0x1415e68b0: imul rcx, r9
    rcx = t226;

    // 0x1415e68b4: sub rdx, rcx
    rdx = t227;

    // 0x1415e68c1: add rsi, rdx
    rsi = t228;

    // 0x1415e68c4: imul rsi, r11
    rsi = v8244;

    // 0x1415e68c8: sub rdx, rsi
    rdx = t229;

    // 0x1415e68d5: add rdi, rdx
    rdi = t230;

    // 0x1415e68dc: sub rdx, rdi
    rdx = v8256;

    // 0x1415e68df: imul rbx, rdx
    rbx = t231;

    // 0x1415e68e3: sub rdx, rbx
    rdx = t232;

    // 0x1415e68f0: add r8, rdx
    r8 = t233;

    // 0x1415e68f3: imul r8, qword ptr [rbp - 0x18]
    r8 = v8300;

    // 0x1415e68f8: sub rdx, r8
    rdx = t234;

    // 0x1415e6905: add r9, rdx
    r9 = t235;

    // 0x1415e690c: add rax, qword ptr [rbp - 0xa0]
    rax = v2982;

    // 0x1415e6913: add rax, rcx
    rax = t236;

    // 0x1415e6916: add rax, rsi
    rax = t237;

    // 0x1415e6919: add rax, rdi
    rax = v8350;

    // 0x1415e691c: add rax, rbx
    rax = t238;

    // 0x1415e691f: add rax, r8
    rax = t239;

    // 0x1415e6922: add rax, r9
    rax = v8374;

    // 0x1415e692f: add rcx, rax
    rcx = t240;

    // 0x1415e6932: add rcx, qword ptr [rbp - 0x10]
    rcx = t241;

    // 0x1415e6936: mov r12, r10
    r12 = v7741;

    // 0x1415e6940: pop rbp
    rbp = v2057;

    // 0x140403e63: mov rsp, r12
    rsp = v8408;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7695;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7223;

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
    rsi = v7273;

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
    rax = v7645;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7840;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7929;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140403e73: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t242;
    *(uint8_t*)0x7fff001fee4e = t243;
    *(uint8_t*)0x7fff001fee4d = t244;
    *(uint8_t*)0x7fff001fee4c = t245;
    *(uint8_t*)0x7fff001fee4b = t246;
    *(uint8_t*)0x7fff001fee4a = t247;
    *(uint8_t*)0x7fff001fee49 = t248;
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
    *(uint8_t*)0x7fff001fee77 = t249;
    *(uint8_t*)0x7fff001fee76 = t250;
    *(uint8_t*)0x7fff001fee75 = t251;
    *(uint8_t*)0x7fff001fee74 = t252;
    *(uint8_t*)0x7fff001fee73 = t253;
    *(uint8_t*)0x7fff001fee72 = t254;
    *(uint8_t*)0x7fff001fee71 = t255;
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
    *(uint8_t*)0x7fff001fee97 = t256;
    *(uint8_t*)0x7fff001fee96 = t257;
    *(uint8_t*)0x7fff001fee95 = t258;
    *(uint8_t*)0x7fff001fee94 = t259;
    *(uint8_t*)0x7fff001fee93 = t260;
    *(uint8_t*)0x7fff001fee92 = t261;
    *(uint8_t*)0x7fff001fee91 = t262;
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
    *(uint8_t*)0x7fff001feecf = t263;
    *(uint8_t*)0x7fff001feece = t264;
    *(uint8_t*)0x7fff001feecd = t265;
    *(uint8_t*)0x7fff001feecc = t266;
    *(uint8_t*)0x7fff001feecb = t267;
    *(uint8_t*)0x7fff001feeca = t268;
    *(uint8_t*)0x7fff001feec9 = t269;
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
    *(uint8_t*)0x7fff001fee27 = t270;
    *(uint8_t*)0x7fff001fee26 = t271;
    *(uint8_t*)0x7fff001fee25 = t272;
    *(uint8_t*)0x7fff001fee24 = t273;
    *(uint8_t*)0x7fff001fee23 = t274;
    *(uint8_t*)0x7fff001fee22 = t275;
    *(uint8_t*)0x7fff001fee21 = t276;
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
    *(uint8_t*)0x7fff001fef2f = t277;
    *(uint8_t*)0x7fff001fef2e = t278;
    *(uint8_t*)0x7fff001fef2d = t279;
    *(uint8_t*)0x7fff001fef2c = t280;
    *(uint8_t*)0x7fff001fef2b = t281;
    *(uint8_t*)0x7fff001fef2a = t282;
    *(uint8_t*)0x7fff001fef29 = t283;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t284;
    *(uint8_t*)0x7fff001fef3e = t285;
    *(uint8_t*)0x7fff001fef3d = t286;
    *(uint8_t*)0x7fff001fef3c = t287;
    *(uint8_t*)0x7fff001fef3b = t288;
    *(uint8_t*)0x7fff001fef3a = t289;
    *(uint8_t*)0x7fff001fef39 = t290;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t291;
    *(uint8_t*)0x7fff001fef46 = t292;
    *(uint8_t*)0x7fff001fef45 = t293;
    *(uint8_t*)0x7fff001fef44 = t294;
    *(uint8_t*)0x7fff001fef43 = t295;
    *(uint8_t*)0x7fff001fef42 = t296;
    *(uint8_t*)0x7fff001fef41 = t297;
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
    *(uint8_t*)0x7fff001fef67 = t298;
    *(uint8_t*)0x7fff001fef66 = t299;
    *(uint8_t*)0x7fff001fef65 = t300;
    *(uint8_t*)0x7fff001fef64 = t301;
    *(uint8_t*)0x7fff001fef63 = t302;
    *(uint8_t*)0x7fff001fef62 = t303;
    *(uint8_t*)0x7fff001fef61 = t304;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t305;
    *(uint8_t*)0x7fff001fef96 = t306;
    *(uint8_t*)0x7fff001fef95 = t307;
    *(uint8_t*)0x7fff001fef94 = t308;
    *(uint8_t*)0x7fff001fef93 = t309;
    *(uint8_t*)0x7fff001fef92 = t310;
    *(uint8_t*)0x7fff001fef91 = t311;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t312;
    *(uint8_t*)0x7fff001fef9e = t313;
    *(uint8_t*)0x7fff001fef9d = t314;
    *(uint8_t*)0x7fff001fef9c = t315;
    *(uint8_t*)0x7fff001fef9b = t316;
    *(uint8_t*)0x7fff001fef9a = t317;
    *(uint8_t*)0x7fff001fef99 = t318;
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
    *(uint8_t*)0x7fff001fefb7 = t319;
    *(uint8_t*)0x7fff001fefb6 = t320;
    *(uint8_t*)0x7fff001fefb5 = t321;
    *(uint8_t*)0x7fff001fefb4 = t322;
    *(uint8_t*)0x7fff001fefb3 = t323;
    *(uint8_t*)0x7fff001fefb2 = t324;
    *(uint8_t*)0x7fff001fefb1 = t325;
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

    // 0x14047dbf1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140224481: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022448f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1402244a4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1415e5784: push rbp
    *(uint8_t*)0x7fff001fee37 = t298;
    *(uint8_t*)0x7fff001fee36 = t299;
    *(uint8_t*)0x7fff001fee35 = t300;
    *(uint8_t*)0x7fff001fee34 = t301;
    *(uint8_t*)0x7fff001fee33 = t302;
    *(uint8_t*)0x7fff001fee32 = t303;
    *(uint8_t*)0x7fff001fee31 = t304;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415e5793: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x3d;
    *(uint8_t*)0x7fff001fed9e = 0x69;
    *(uint8_t*)0x7fff001fed9d = 0xd5;
    *(uint8_t*)0x7fff001fed9c = 0x75;
    *(uint8_t*)0x7fff001fed9b = 0xb0;
    *(uint8_t*)0x7fff001fed9a = 0x90;
    *(uint8_t*)0x7fff001fed99 = 0x3a;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x1415e579f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t326;
    *(uint8_t*)0x7fff001fedd6 = t327;
    *(uint8_t*)0x7fff001fedd5 = t328;
    *(uint8_t*)0x7fff001fedd4 = t329;
    *(uint8_t*)0x7fff001fedd3 = t330;
    *(uint8_t*)0x7fff001fedd2 = t331;
    *(uint8_t*)0x7fff001fedd1 = t332;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x1415e57a8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t333;
    *(uint8_t*)0x7fff001fedc6 = t334;
    *(uint8_t*)0x7fff001fedc5 = t335;
    *(uint8_t*)0x7fff001fedc4 = t336;
    *(uint8_t*)0x7fff001fedc3 = t337;
    *(uint8_t*)0x7fff001fedc2 = t338;
    *(uint8_t*)0x7fff001fedc1 = t339;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x1415e57d5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x629f56b8e0c1a80d;

    // 0x1415e57dc: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2874;

    // 0x1415e57ef: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x629f56b8e0c1a80e;

    // 0x1415e57f2: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0xfd;
    *(uint8_t*)0x7fff001fee16 = 0xba;
    *(uint8_t*)0x7fff001fee15 = 0xd6;
    *(uint8_t*)0x7fff001fee14 = 0x2f;
    *(uint8_t*)0x7fff001fee13 = 0x4e;
    *(uint8_t*)0x7fff001fee12 = 0x3f;
    *(uint8_t*)0x7fff001fee11 = 0x47;
    *(uint64_t*)0x7fff001fee10 = v2846;

    // 0x1415e581f: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t340;
    *(uint8_t*)0x7fff001fed36 = t341;
    *(uint8_t*)0x7fff001fed35 = t342;
    *(uint8_t*)0x7fff001fed34 = t343;
    *(uint8_t*)0x7fff001fed33 = t344;
    *(uint8_t*)0x7fff001fed32 = t345;
    *(uint8_t*)0x7fff001fed31 = t346;
    *(uint64_t*)0x7fff001fed30 = v2949;

    // 0x1415e5838: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2982;

    // 0x1415e5847: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2995;

    // 0x1415e5853: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t347;
    *(uint8_t*)0x7fff001fee0e = t348;
    *(uint8_t*)0x7fff001fee0d = t349;
    *(uint8_t*)0x7fff001fee0c = t350;
    *(uint8_t*)0x7fff001fee0b = t351;
    *(uint8_t*)0x7fff001fee0a = t352;
    *(uint8_t*)0x7fff001fee09 = t353;
    *(uint64_t*)0x7fff001fee08 = v3008;

    // 0x1415e585f: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3021;

    // 0x1415e586e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t354;
    *(uint8_t*)0x7fff001fed1e = t355;
    *(uint8_t*)0x7fff001fed1d = t356;
    *(uint8_t*)0x7fff001fed1c = t357;
    *(uint8_t*)0x7fff001fed1b = t358;
    *(uint8_t*)0x7fff001fed1a = t359;
    *(uint8_t*)0x7fff001fed19 = t360;
    *(uint64_t*)0x7fff001fed18 = v3034;

    // 0x1415e587d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x90;
    *(uint8_t*)0x7fff001fedb6 = 0x4d;
    *(uint8_t*)0x7fff001fedb5 = 0xf;
    *(uint8_t*)0x7fff001fedb4 = 0xad;
    *(uint8_t*)0x7fff001fedb3 = 0xb7;
    *(uint8_t*)0x7fff001fedb2 = 0x77;
    *(uint8_t*)0x7fff001fedb1 = 0x6a;
    *(uint64_t*)0x7fff001fedb0 = v3047;

    // 0x1415e58cb: add esi, edx
    *(bytes<0>*)<sym> = t361;

    // 0x1415e58d0: cmp rdi, r8
    *(bytes<0>*)<sym> = t362;

    // 0x1415e58da: cmp r9, 8
    *(bytes<0>*)<sym> = t363;

    // 0x1415e58de: adc r10d, esi
    *(bytes<0>*)<sym> = t364;

    // 0x1415e591c: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x1415e5923: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2844;

    // 0x1415e593b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3271;

    // 0x1415e5949: add ecx, edx
    *(bytes<0>*)<sym> = t361;

    // 0x1415e5951: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t365;
    *(uint8_t*)0x7fff001fedae = t366;
    *(uint8_t*)0x7fff001fedad = t367;
    *(uint8_t*)0x7fff001fedac = t368;
    *(uint8_t*)0x7fff001fedab = t369;
    *(uint8_t*)0x7fff001fedaa = t370;
    *(uint8_t*)0x7fff001feda9 = t371;
    *(uint64_t*)0x7fff001feda8 = v3079;

    // 0x1415e5962: cmp rdx, rsi
    *(bytes<0>*)<sym> = t372;

    // 0x1415e5974: cmp rdx, 8
    *(bytes<0>*)<sym> = t373;

    // 0x1415e5978: adc r14d, ecx
    *(bytes<0>*)<sym> = t374;

    // 0x1415e59b9: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t375;
    *(uint8_t*)0x7fff001fee2e = t376;
    *(uint8_t*)0x7fff001fee2d = t377;
    *(uint8_t*)0x7fff001fee2c = t378;
    *(uint8_t*)0x7fff001fee2b = t379;
    *(uint8_t*)0x7fff001fee2a = t380;
    *(uint8_t*)0x7fff001fee29 = t381;
    *(uint64_t*)0x7fff001fee28 = v3466;

    // 0x1415e59de: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415e59e8: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415e59ea: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1415e5a15: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3196;

    // 0x1415e5a25: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3398;

    // 0x1415e5a37: cmp r15b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415e5a40: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415e5a4d: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415e5a59: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415e5b2f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4029;

    // 0x1415e5b3d: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3806;

    // 0x1415e5b66: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4004;

    // 0x1415e5b7c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4138;

    // 0x1415e5bb1: mov byte ptr [rcx + r14], sil
    *(uint8_t*)0x7fff001fede8 = 0x0;

    // 0x1415e5bcb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8171607e9d407407;

    // 0x1415e5bd1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4246;

    // 0x1415e5be2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4263;

    // 0x1415e5c03: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1c4703571c5cad98;

    // 0x1415e5c5f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4402;

    // 0x1415e5c63: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4316;

    // 0x1415e5cdc: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415e5ce3: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x7c8ba93;

    // 0x1415e5d22: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415e5d2c: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x39f73d6;

    // 0x1415e5d55: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0xb4;
    *(uint8_t*)0x7fff001fed5e = 0x73;
    *(uint8_t*)0x7fff001fed5d = 0xee;
    *(uint8_t*)0x7fff001fed5c = 0x7a;
    *(uint8_t*)0x7fff001fed5b = 0xc7;
    *(uint8_t*)0x7fff001fed5a = 0xc8;
    *(uint8_t*)0x7fff001fed59 = 0xba;
    *(uint64_t*)0x7fff001fed58 = v4785;

    // 0x1415e5e35: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x37;
    *(uint8_t*)0x7fff001fed6e = 0xd1;
    *(uint8_t*)0x7fff001fed6d = 0x8d;
    *(uint8_t*)0x7fff001fed6c = 0xe8;
    *(uint8_t*)0x7fff001fed6b = 0xc0;
    *(uint8_t*)0x7fff001fed6a = 0x5c;
    *(uint8_t*)0x7fff001fed69 = 0x7b;
    *(uint64_t*)0x7fff001fed68 = v5034;

    // 0x1415e5e78: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x34;
    *(uint8_t*)0x7fff001fed66 = 0xa7;
    *(uint8_t*)0x7fff001fed65 = 0xe9;
    *(uint8_t*)0x7fff001fed64 = 0xcb;
    *(uint8_t*)0x7fff001fed63 = 0x5c;
    *(uint8_t*)0x7fff001fed62 = 0xba;
    *(uint8_t*)0x7fff001fed61 = 0xdb;
    *(uint64_t*)0x7fff001fed60 = v5114;

    // 0x1415e5ec4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xc1;
    *(uint8_t*)0x7fff001fed76 = 0xfd;
    *(uint8_t*)0x7fff001fed75 = 0xe4;
    *(uint8_t*)0x7fff001fed74 = 0xf;
    *(uint8_t*)0x7fff001fed73 = 0xeb;
    *(uint8_t*)0x7fff001fed72 = 0x7d;
    *(uint8_t*)0x7fff001fed71 = 0x47;
    *(uint64_t*)0x7fff001fed70 = v5208;

    // 0x1415e5ed8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5230;

    // 0x1415e5f93: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t382;
    *(uint8_t*)0x7fff001fede6 = t383;
    *(uint8_t*)0x7fff001fede5 = t384;
    *(uint8_t*)0x7fff001fede4 = t385;
    *(uint8_t*)0x7fff001fede3 = t386;
    *(uint8_t*)0x7fff001fede2 = t387;
    *(uint8_t*)0x7fff001fede1 = t388;
    *(uint64_t*)0x7fff001fede0 = v5450;

    // 0x1415e5fc4: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4845;

    // 0x1415e5fe1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t389;
    *(uint8_t*)0x7fff001fed86 = t390;
    *(uint8_t*)0x7fff001fed85 = t391;
    *(uint8_t*)0x7fff001fed84 = t392;
    *(uint8_t*)0x7fff001fed83 = t393;
    *(uint8_t*)0x7fff001fed82 = t394;
    *(uint8_t*)0x7fff001fed81 = t395;
    *(uint64_t*)0x7fff001fed80 = v5550;

    // 0x1415e6013: and r8d, edi
    *(bytes<0>*)<sym> = t396;

    // 0x1415e6016: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t397;
    *(uint8_t*)0x7fff001fee2e = t398;
    *(uint8_t*)0x7fff001fee2d = t399;
    *(uint8_t*)0x7fff001fee2c = t400;
    *(uint8_t*)0x7fff001fee2b = t401;
    *(uint8_t*)0x7fff001fee2a = t402;
    *(uint8_t*)0x7fff001fee29 = t403;
    *(uint64_t*)0x7fff001fee28 = v5613;

    // 0x1415e6024: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t404;
    *(uint8_t*)0x7fff001fed7e = t405;
    *(uint8_t*)0x7fff001fed7d = t406;
    *(uint8_t*)0x7fff001fed7c = t407;
    *(uint8_t*)0x7fff001fed7b = t408;
    *(uint8_t*)0x7fff001fed7a = t409;
    *(uint8_t*)0x7fff001fed79 = t410;
    *(uint64_t*)0x7fff001fed78 = v5642;

    // 0x1415e6081: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5754;

    // 0x1415e6158: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6001;

    // 0x1415e61b9: cmp r14, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x1415e61c3: movzx r9d, r9b
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x1415e61ec: and r14d, r9d
    *(bytes<0>*)<sym> = t414;

    // 0x1415e61ef: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t415;
    *(uint8_t*)0x7fff001fee0e = t416;
    *(uint8_t*)0x7fff001fee0d = t417;
    *(uint8_t*)0x7fff001fee0c = t418;
    *(uint8_t*)0x7fff001fee0b = t419;
    *(uint8_t*)0x7fff001fee0a = t420;
    *(uint8_t*)0x7fff001fee09 = t421;
    *(uint64_t*)0x7fff001fee08 = v6185;

    // 0x1415e61fd: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t422;
    *(uint8_t*)0x7fff001fedde = t423;
    *(uint8_t*)0x7fff001feddd = t424;
    *(uint8_t*)0x7fff001feddc = t425;
    *(uint8_t*)0x7fff001feddb = t426;
    *(uint8_t*)0x7fff001fedda = t427;
    *(uint8_t*)0x7fff001fedd9 = t428;
    *(uint64_t*)0x7fff001fedd8 = v6214;

    // 0x1415e62ee: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6506;

    // 0x1415e6342: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd591a729e07b578b;

    // 0x1415e637f: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x86;
    *(uint8_t*)0x7fff001fed8e = 0x7;
    *(uint8_t*)0x7fff001fed8d = 0x4d;
    *(uint8_t*)0x7fff001fed8c = 0xe6;
    *(uint8_t*)0x7fff001fed8b = 0x24;
    *(uint8_t*)0x7fff001fed8a = 0xad;
    *(uint8_t*)0x7fff001fed89 = 0x4d;
    *(uint64_t*)0x7fff001fed88 = v6686;

    // 0x1415e63ac: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t429;
    *(uint8_t*)0x7fff001fee26 = t430;
    *(uint8_t*)0x7fff001fee25 = t431;
    *(uint8_t*)0x7fff001fee24 = t432;
    *(uint8_t*)0x7fff001fee23 = t433;
    *(uint8_t*)0x7fff001fee22 = t434;
    *(uint8_t*)0x7fff001fee21 = t435;
    *(uint64_t*)0x7fff001fee20 = v6760;

    // 0x1415e6473: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t436;
    *(uint8_t*)0x7fff001fedd6 = t437;
    *(uint8_t*)0x7fff001fedd5 = t438;
    *(uint8_t*)0x7fff001fedd4 = t439;
    *(uint8_t*)0x7fff001fedd3 = t440;
    *(uint8_t*)0x7fff001fedd2 = t441;
    *(uint8_t*)0x7fff001fedd1 = t442;
    *(uint64_t*)0x7fff001fedd0 = v7015;

    // 0x1415e6498: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7064;

    // 0x1415e64ea: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t443;
    *(uint8_t*)0x7fff001fedc6 = t444;
    *(uint8_t*)0x7fff001fedc5 = t445;
    *(uint8_t*)0x7fff001fedc4 = t446;
    *(uint8_t*)0x7fff001fedc3 = t447;
    *(uint8_t*)0x7fff001fedc2 = t448;
    *(uint8_t*)0x7fff001fedc1 = t449;
    *(uint64_t*)0x7fff001fedc0 = v7157;

    // 0x1415e66af: mov qword ptr [rdx], r10
    *(uint8_t*)0x7fff001fee47 = t450;
    *(uint8_t*)0x7fff001fee46 = t451;
    *(uint8_t*)0x7fff001fee45 = t452;
    *(uint8_t*)0x7fff001fee44 = t453;
    *(uint8_t*)0x7fff001fee43 = t454;
    *(uint8_t*)0x7fff001fee42 = t455;
    *(uint8_t*)0x7fff001fee41 = t456;
    *(uint64_t*)0x7fff001fee40 = v7682;

    // 0x1415e66b6: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
    *(uint64_t*)0x7fff001fee48 = v7695;

    // 0x1415e66ba: mov qword ptr [rdx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t464;
    *(uint8_t*)0x7fff001fee76 = t465;
    *(uint8_t*)0x7fff001fee75 = t466;
    *(uint8_t*)0x7fff001fee74 = t467;
    *(uint8_t*)0x7fff001fee73 = t468;
    *(uint8_t*)0x7fff001fee72 = t469;
    *(uint8_t*)0x7fff001fee71 = t470;
    *(uint64_t*)0x7fff001fee70 = v7223;

    // 0x1415e66be: mov qword ptr [rdx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t471;
    *(uint8_t*)0x7fff001feece = t472;
    *(uint8_t*)0x7fff001feecd = t473;
    *(uint8_t*)0x7fff001feecc = t474;
    *(uint8_t*)0x7fff001feecb = t475;
    *(uint8_t*)0x7fff001feeca = t476;
    *(uint8_t*)0x7fff001feec9 = t477;
    *(uint64_t*)0x7fff001feec8 = v7273;

    // 0x1415e66c5: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t478;
    *(uint8_t*)0x7fff001fef36 = t479;
    *(uint8_t*)0x7fff001fef35 = t480;
    *(uint8_t*)0x7fff001fef34 = t481;
    *(uint8_t*)0x7fff001fef33 = t482;
    *(uint8_t*)0x7fff001fef32 = t483;
    *(uint8_t*)0x7fff001fef31 = t484;
    *(uint64_t*)0x7fff001fef30 = v7645;

    // 0x1415e66d3: and r13d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t485;

    // 0x1415e672e: mov qword ptr [r10 + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7840;

    // 0x1415e6789: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
    *(uint64_t*)0x7fff001fefb0 = v7929;

    // 0x1415e683c: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t493;
    *(uint8_t*)0x7fff001fefde = t494;
    *(uint8_t*)0x7fff001fefdd = t495;
    *(uint8_t*)0x7fff001fefdc = t496;
    *(uint8_t*)0x7fff001fefdb = t497;
    *(uint8_t*)0x7fff001fefda = t498;
    *(uint8_t*)0x7fff001fefd9 = t499;
    *(uint64_t*)0x7fff001fefd8 = v8120;

    // 0x1415e6864: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t500;
    *(uint8_t*)0x7fff001fefe6 = t501;
    *(uint8_t*)0x7fff001fefe5 = t502;
    *(uint8_t*)0x7fff001fefe4 = t503;
    *(uint8_t*)0x7fff001fefe3 = t504;
    *(uint8_t*)0x7fff001fefe2 = t505;
    *(uint8_t*)0x7fff001fefe1 = t506;
    *(uint64_t*)0x7fff001fefe0 = v8163;

    // 0x1415e6875: mov qword ptr [r10 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xc0;
    *(uint8_t*)0x7fff001fefee = 0xbc;
    *(uint8_t*)0x7fff001fefed = 0x68;
    *(uint8_t*)0x7fff001fefec = 0x69;
    *(uint8_t*)0x7fff001fefeb = 0x85;
    *(uint8_t*)0x7fff001fefea = 0x67;
    *(uint8_t*)0x7fff001fefe9 = 0xeb;
    *(uint64_t*)0x7fff001fefe8 = v8182;

    // 0x1415e687c: mov qword ptr [r10 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = 0x5e;
    *(uint8_t*)0x7fff001feff6 = 0x18;
    *(uint8_t*)0x7fff001feff5 = 0x1a;
    *(uint8_t*)0x7fff001feff4 = 0xe5;
    *(uint8_t*)0x7fff001feff3 = 0x1f;
    *(uint8_t*)0x7fff001feff2 = 0x26;
    *(uint8_t*)0x7fff001feff1 = 0xe6;
    *(uint64_t*)0x7fff001feff0 = v8050;

    // 0x140403e66: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x140403e6b;

    // 0x140403e73: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x140403e77;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t507;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t507;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t508;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t508;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t509;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t509;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t510;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t510;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t512;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t512;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t513;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t513;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t514;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t514;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t515;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t515;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t516;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t516;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t517;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t517;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t518;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t518;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t519;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t519;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t520;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t520;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t521;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t521;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t522;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t522;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t523;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t523;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;
```
