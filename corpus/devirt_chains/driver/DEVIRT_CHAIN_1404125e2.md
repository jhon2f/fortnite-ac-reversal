# Devirtualized pseudocode — chain driver_1404125e2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404125e2` |
| seed | `0xc01ad9801d5a2474` |
| insns_emulated | `4000` |
| expected_insns | `1594` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18019e1e3c56dcb7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1506 |
| raw mem_writes | 6285 |
| stmts after lifting | 7791 |
| constant-only writes before fold | 6450 |
| constant-only writes after fold  | 6450 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 5680 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x18019e1e3c56cabd
   rcx = 0xe99ef570709fa4c5
   rdx = 0xa2a26577d6495520
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0x18019e1e3c56dcb9
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3635)
    t2 = (v3850 + v3857)
    t3 = (v3859 - v3841)
    t4 = (v3875 + v3867)
    t5 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t6 = (v5001 - v4321)
    t7 = zext<?>(v5296)
    t8 = (v5301 ^ v5299)
    t9 = (v5305 * v5299)
   t10 = (v5316 >> 0x3c)
   t11 = (v5325 >> 0x20)
   t12 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
   t13 = (v5334 ^ v5312)
   t14 = (v5351 * v5299)
   t15 = (v5364 ^ v5362)
   t16 = (v5368 * v5362)
   t17 = (v5379 >> 0x3c)
   t18 = (v5388 >> 0x20)
   t19 = (v5390 >> (zext<64>(extract<7:0>(v5381)) & 0x3f))
   t20 = (v5397 ^ v5375)
   t21 = (v5404 * v5362)
   t22 = (v5411 ^ v5358)
   t23 = (v5470 ^ v5463)
   t24 = concat(extract<63:8>(v5375), ((v5477 == 1) ? 0x1 : 0x0))
   t25 = (v5498 ^ v5496)
   t26 = (v5513 * v5496)
   t27 = (v5524 >> 0x3c)
   t28 = (v5533 >> 0x20)
   t29 = (v5535 >> (zext<64>(extract<7:0>(v5526)) & 0x3f))
   t30 = zext<?>(v5549)
   t31 = (v5542 ^ v5520)
   t32 = (v5563 * v5496)
   t33 = (v5570 ^ v5358)
   t34 = (v5581 ^ v5574)
   t35 = concat(0x51ceaea535122d, ((v5588 == 1) ? 0x1 : 0x0))
   t36 = (v5500 ^ v5607)
   t37 = (v5609 * v5607)
   t38 = (v5620 >> 0x3c)
   t39 = (v5629 >> 0x20)
   t40 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
   t41 = (v5638 ^ v5616)
   t42 = (v5654 * v5607)
   t43 = zext<?>(v5665)
   t44 = concat(extract<63:8>(v5666), (((v5588 == 1) ? 0x1 : 0x0) & ((v5477 == 1) ? 0x1 : 0x0)))
   t45 = (v5661 ^ v5358)
   t46 = (v5684 ^ v5675)
   t47 = concat(0x0, ((v5691 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v5716)
   t49 = zext<?>(v5719)
   t50 = (v5343 * v5720)
   t51 = (v5727 + v5733)
   t52 = (v5743 + v5455)
   t53 = (v5899 * v5720)
   t54 = (v5932 + v5916)
   t55 = (v6549 ^ v6547)
   t56 = (v6551 * v6547)
   t57 = (v6562 >> 0x3c)
   t58 = (v6571 >> 0x20)
   t59 = (v6573 >> (zext<64>(extract<7:0>(v6564)) & 0x3f))
   t60 = (v6580 ^ v6558)
   t61 = (v6609 * v6547)
   t62 = (v6616 ^ v5682)
   t63 = (v6685 + v6677)
   t64 = (v7224 ^ v7220)
   t65 = (v7226 * v7220)
   t66 = (v7237 >> 0x3c)
   t67 = (v7246 >> 0x20)
   t68 = (v7248 >> (zext<64>(extract<7:0>(v7239)) & 0x3f))
   t69 = (v7255 ^ v7233)
   t70 = (v7274 * v7220)
   t71 = (v7287 ^ v7285)
   t72 = (v7291 * v7285)
   t73 = (v7302 >> 0x3c)
   t74 = (v7311 >> 0x20)
   t75 = (v7313 >> (zext<64>(extract<7:0>(v7304)) & 0x3f))
   t76 = (v7320 ^ v7298)
   t77 = (v7327 * v7285)
   t78 = (v7281 ^ v7334)
   t79 = concat(0x4496255efdf3ca, ((v7404 == 1) ? 0x1 : 0x0))
   t80 = (v7414 ^ v7412)
   t81 = (v7416 * v7412)
   t82 = (v7427 >> 0x3c)
   t83 = (v7436 >> 0x20)
   t84 = (v7438 >> (zext<64>(extract<7:0>(v7429)) & 0x3f))
   t85 = (v7445 ^ v7423)
   t86 = (v7452 * v7412)
   t87 = (v7459 ^ v7334)
   t88 = concat(0x0, ((v7478 == 1) ? 0x1 : 0x0))
   t89 = (v7488 ^ v7486)
   t90 = (v7490 * v7486)
   t91 = (v7501 >> 0x3c)
   t92 = (v7510 >> 0x20)
   t93 = (v7512 >> (zext<64>(extract<7:0>(v7503)) & 0x3f))
   t94 = (v7519 ^ v7497)
   t95 = (v7526 * v7486)
   t96 = (v7533 ^ v7334)
   t97 = concat(0x0, ((v7552 == 1) ? 0x1 : 0x0))
   t98 = (v7562 ^ v7560)
   t99 = (v7564 * v7560)
  t100 = (v7575 >> 0x3c)
  t101 = (v7584 >> 0x20)
  t102 = (v7586 >> (zext<64>(extract<7:0>(v7577)) & 0x3f))
  t103 = (v7593 ^ v7571)
  t104 = (v7600 * v7560)
  t105 = (v7607 ^ v7334)
  t106 = (v7702 + v7652)
  t107 = concat(0x0, (((v7478 == 1) ? 0x1 : 0x0) & ((v7404 == 1) ? 0x1 : 0x0)))
  t108 = concat(0x0, ((((v7478 == 1) ? 0x1 : 0x0) & ((v7404 == 1) ? 0x1 : 0x0)) & ((v7552 == 1) ? 0x1 : 0x0)))
  t109 = zext<?>(v7789)
  t110 = (v8270 - v8263)
  t111 = (v8272 + v8280)
  t112 = (v8603 & v8605)
  t113 = (v8607 + v8607)
  t114 = (v8605 + v8622)
  t115 = (v8624 - v8614)
  t116 = (v8636 - v8596)
  t117 = (v8626 & v8677)
  t118 = (v8686 >> 0x26)
  t119 = (v8695 >> 0x25)
  t120 = zext<?>(v8704)
  t121 = zext<?>(v8720)
  t122 = (v8628 & v8677)
  t123 = zext<?>(v8744)
  t124 = zext<?>(v8753)
  t125 = (v8754 << 0x26)
  t126 = (v8762 | v8729)
  t127 = (v8787 - v8596)
  t128 = (v8967 - v8969)
  t129 = (v9010 * v8969)
  t130 = (v9012 - v9006)
  t131 = (v8971 - v9006)
  t132 = (v9006 + v8969)
  t133 = (v9125 - v9118)
  t134 = (v9135 + v9127)
  t135 = (v9147 + v9175)
  t136 = (v9412 - v9419)
  t137 = (v9429 + v9421)
  t138 = -(v9445)
  t139 = (v9499 - v9419)
  t140 = (v9622 - v9613)
  t141 = (v9632 + v9624)
  t142 = (v9644 + v9654)
  t143 = (v9666 | v5472)
  t144 = (v9706 - v9708)
  t145 = (v9718 + v9708)
  t146 = (v9730 - v9732)
  t147 = (v9668 | v5686)
  t148 = concat(extract<63:8>(v9603), ((v9747 == 0) ? 0x1 : 0x0))
  t149 = concat(extract<63:8>(v9603), (((v9747 == 0) ? 0x1 : 0x0) | 0x1))
  t150 = zext<?>(v9883)
  t151 = zext<?>(v9888)
  t152 = zext<?>(v9898)
  t153 = (v9906 * v9734)
  t154 = (v9917 - v9732)
  t155 = (v9913 + v9732)
  t156 = (v9919 - v9913)
  t157 = (v9734 - v9913)
  t158 = (v10015 * v10017)
  t159 = (v10029 * v10027)
  t160 = (v10033 + v10019)
  t161 = (v10045 * v10017)
  t162 = (v10053 + v10047)
  t163 = (v10031 * v10013)
  t164 = (v10072 + v10060)
  t165 = (v10082 * v10027)
  t166 = (v10074 + v10068)
  t167 = (v10084 + v10068)
  t168 = (v10147 - v10149)
  t169 = (v10159 + v10149)
  t170 = zext<?>(v10182)
  t171 = extract<63:0>(v3635)
  t172 = -(v10185)
  t173 = extract<63:0>(v10182)
  t174 = -((v10197 + zext<?>(v10191)))
  t175 = zext<?>(v10238)
  t176 = concat(extract<63:8>(v10239), (((v5691 == 1) ? 0x1 : 0x0) & ((v5477 == 1) ? 0x1 : 0x0)))
  t177 = concat(extract<63:8>(v10239), ((((v5691 == 1) ? 0x1 : 0x0) & ((v5477 == 1) ? 0x1 : 0x0)) & ((v5588 == 1) ? 0x1 : 0x0)))
  t178 = zext<?>(v10256)
  t179 = concat(0x0, (((v7478 == 1) ? 0x1 : 0x0) & ((v7552 == 1) ? 0x1 : 0x0)))
  t180 = concat(0x0, ((((v7478 == 1) ? 0x1 : 0x0) & ((v7552 == 1) ? 0x1 : 0x0)) & ((v7404 == 1) ? 0x1 : 0x0)))
  t181 = zext<?>(v10330)
  t182 = (v10197 + zext<?>(v10398))
  t183 = (v10451 - v10443)
  t184 = (v10453 + v10461)
  t185 = (v10515 + v10507)
  t186 = (v10794 + v7611)
  t187 = zext<?>(v11125)
  t188 = extract<63:56>(v2048)
  t189 = extract<55:48>(v2048)
  t190 = extract<47:40>(v2048)
  t191 = extract<39:32>(v2048)
  t192 = extract<31:24>(v2048)
  t193 = extract<23:16>(v2048)
  t194 = extract<15:8>(v2048)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2057)
  t245 = extract<55:48>(v2057)
  t246 = extract<47:40>(v2057)
  t247 = extract<39:32>(v2057)
  t248 = extract<31:24>(v2057)
  t249 = extract<23:16>(v2057)
  t250 = extract<15:8>(v2057)
  t251 = extract<63:56>(v2403)
  t252 = extract<55:48>(v2403)
  t253 = extract<47:40>(v2403)
  t254 = extract<39:32>(v2403)
  t255 = extract<31:24>(v2403)
  t256 = extract<23:16>(v2403)
  t257 = extract<15:8>(v2403)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v3045)
  t273 = extract<55:48>(v3045)
  t274 = extract<47:40>(v3045)
  t275 = extract<39:32>(v3045)
  t276 = extract<31:24>(v3045)
  t277 = extract<23:16>(v3045)
  t278 = extract<15:8>(v3045)
  t279 = extract<63:56>(v3058)
  t280 = extract<55:48>(v3058)
  t281 = extract<47:40>(v3058)
  t282 = extract<39:32>(v3058)
  t283 = extract<31:24>(v3058)
  t284 = extract<23:16>(v3058)
  t285 = extract<15:8>(v3058)
  t286 = extract<63:56>(v3071)
  t287 = extract<55:48>(v3071)
  t288 = extract<47:40>(v3071)
  t289 = extract<39:32>(v3071)
  t290 = extract<31:24>(v3071)
  t291 = extract<23:16>(v3071)
  t292 = extract<15:8>(v3071)
  t293 = extract<63:56>(v3084)
  t294 = extract<55:48>(v3084)
  t295 = extract<47:40>(v3084)
  t296 = extract<39:32>(v3084)
  t297 = extract<31:24>(v3084)
  t298 = extract<23:16>(v3084)
  t299 = extract<15:8>(v3084)
  t300 = extract<63:56>(v3112)
  t301 = extract<55:48>(v3112)
  t302 = extract<47:40>(v3112)
  t303 = extract<39:32>(v3112)
  t304 = extract<31:24>(v3112)
  t305 = extract<23:16>(v3112)
  t306 = extract<15:8>(v3112)
  t307 = extract<63:56>(v3138)
  t308 = extract<55:48>(v3138)
  t309 = extract<47:40>(v3138)
  t310 = extract<39:32>(v3138)
  t311 = extract<31:24>(v3138)
  t312 = extract<23:16>(v3138)
  t313 = extract<15:8>(v3138)
  t314 = extract<63:56>(v3151)
  t315 = extract<55:48>(v3151)
  t316 = extract<47:40>(v3151)
  t317 = extract<39:32>(v3151)
  t318 = extract<31:24>(v3151)
  t319 = extract<23:16>(v3151)
  t320 = extract<15:8>(v3151)
  t321 = extract<63:56>(v3164)
  t322 = extract<55:48>(v3164)
  t323 = extract<47:40>(v3164)
  t324 = extract<39:32>(v3164)
  t325 = extract<31:24>(v3164)
  t326 = extract<23:16>(v3164)
  t327 = extract<15:8>(v3164)
  t328 = extract<63:56>(v3177)
  t329 = extract<55:48>(v3177)
  t330 = extract<47:40>(v3177)
  t331 = extract<39:32>(v3177)
  t332 = extract<31:24>(v3177)
  t333 = extract<23:16>(v3177)
  t334 = extract<15:8>(v3177)
  t335 = extract<63:56>(v3190)
  t336 = extract<55:48>(v3190)
  t337 = extract<47:40>(v3190)
  t338 = extract<39:32>(v3190)
  t339 = extract<31:24>(v3190)
  t340 = extract<23:16>(v3190)
  t341 = extract<15:8>(v3190)
  t342 = extract<63:56>(v3229)
  t343 = extract<55:48>(v3229)
  t344 = extract<47:40>(v3229)
  t345 = extract<39:32>(v3229)
  t346 = extract<31:24>(v3229)
  t347 = extract<23:16>(v3229)
  t348 = extract<15:8>(v3229)
  t349 = concat(v1079, v1077, v1075, v1073, v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057, v1055, v1053, v1051, v1049)
  t350 = extract<63:56>(v4413)
  t351 = extract<55:48>(v4413)
  t352 = extract<47:40>(v4413)
  t353 = extract<39:32>(v4413)
  t354 = extract<31:24>(v4413)
  t355 = extract<23:16>(v4413)
  t356 = extract<15:8>(v4413)
  t357 = extract<63:56>(v4457)
  t358 = extract<55:48>(v4457)
  t359 = extract<47:40>(v4457)
  t360 = extract<39:32>(v4457)
  t361 = extract<31:24>(v4457)
  t362 = extract<23:16>(v4457)
  t363 = extract<15:8>(v4457)
  t364 = extract<63:56>(v4501)
  t365 = extract<55:48>(v4501)
  t366 = extract<47:40>(v4501)
  t367 = extract<39:32>(v4501)
  t368 = extract<31:24>(v4501)
  t369 = extract<23:16>(v4501)
  t370 = extract<15:8>(v4501)
  t371 = extract<63:56>(v4598)
  t372 = extract<55:48>(v4598)
  t373 = extract<47:40>(v4598)
  t374 = extract<39:32>(v4598)
  t375 = extract<31:24>(v4598)
  t376 = extract<23:16>(v4598)
  t377 = extract<15:8>(v4598)
  t378 = extract<63:56>(v4642)
  t379 = extract<55:48>(v4642)
  t380 = extract<47:40>(v4642)
  t381 = extract<39:32>(v4642)
  t382 = extract<31:24>(v4642)
  t383 = extract<23:16>(v4642)
  t384 = extract<15:8>(v4642)
  t385 = extract<63:56>(v3857)
  t386 = extract<55:48>(v3857)
  t387 = extract<47:40>(v3857)
  t388 = extract<39:32>(v3857)
  t389 = extract<31:24>(v3857)
  t390 = extract<23:16>(v3857)
  t391 = extract<15:8>(v3857)
  t392 = extract<63:56>(v4728)
  t393 = extract<55:48>(v4728)
  t394 = extract<47:40>(v4728)
  t395 = extract<39:32>(v4728)
  t396 = extract<31:24>(v4728)
  t397 = extract<23:16>(v4728)
  t398 = extract<15:8>(v4728)
  t399 = extract<63:56>(v4772)
  t400 = extract<55:48>(v4772)
  t401 = extract<47:40>(v4772)
  t402 = extract<39:32>(v4772)
  t403 = extract<31:24>(v4772)
  t404 = extract<23:16>(v4772)
  t405 = extract<15:8>(v4772)
  t406 = zext<?>(v3081)
  t407 = extract<63:56>(v5472)
  t408 = extract<55:48>(v5472)
  t409 = extract<47:40>(v5472)
  t410 = extract<39:32>(v5472)
  t411 = extract<31:24>(v5472)
  t412 = extract<23:16>(v5472)
  t413 = extract<15:8>(v5472)
  t414 = ((v5477 == 1) ? 0x1 : 0x0)
  t415 = extract<63:56>(v5366)
  t416 = extract<55:48>(v5366)
  t417 = extract<47:40>(v5366)
  t418 = extract<39:32>(v5366)
  t419 = extract<31:24>(v5296)
  t420 = extract<23:16>(v5296)
  t421 = extract<15:8>(v5296)
  t422 = concat(v1047, v1045, v1043, v1041)
  t423 = extract<63:56>(v5550)
  t424 = extract<55:48>(v5550)
  t425 = extract<47:40>(v5550)
  t426 = extract<39:32>(v5550)
  t427 = extract<63:56>(v5583)
  t428 = extract<55:48>(v5583)
  t429 = extract<47:40>(v5583)
  t430 = extract<39:32>(v5583)
  t431 = extract<31:24>(v5583)
  t432 = extract<23:16>(v5583)
  t433 = extract<15:8>(v5583)
  t434 = extract<31:0>(v5601)
  t435 = extract<63:56>(v5686)
  t436 = extract<55:48>(v5686)
  t437 = extract<47:40>(v5686)
  t438 = extract<39:32>(v5686)
  t439 = extract<31:24>(v5686)
  t440 = extract<23:16>(v5686)
  t441 = extract<15:8>(v5686)
  t442 = ((v5691 == 1) ? 0x1 : 0x0)
  t443 = extract<31:0>(v5706)
  t444 = (((v5588 == 1) ? 0x1 : 0x0) & ((v5477 == 1) ? 0x1 : 0x0))
  t445 = zext<?>(v5715)
  t446 = (v5716 & extract<31:0>(v5706))
  t447 = (v7389 - v7396)
  t448 = ((v7404 == 1) ? 0x1 : 0x0)
  t449 = (v7463 - v7470)
  t450 = ((v7478 == 1) ? 0x1 : 0x0)
  t451 = (v7537 - v7544)
  t452 = ((v7552 == 1) ? 0x1 : 0x0)
  t453 = extract<63:56>(v7611)
  t454 = extract<55:48>(v7611)
  t455 = extract<47:40>(v7611)
  t456 = extract<39:32>(v7611)
  t457 = extract<31:24>(v7611)
  t458 = extract<23:16>(v7611)
  t459 = extract<15:8>(v7611)
  t460 = ((((v7478 == 1) ? 0x1 : 0x0) & ((v7404 == 1) ? 0x1 : 0x0)) & ((v7552 == 1) ? 0x1 : 0x0))
  t461 = zext<?>(v7788)
  t462 = (extract<31:0>(v8697) & 0x162e9a9)
  t463 = (v8679 - v8622)
  t464 = (extract<31:0>(v8688) + zext<?>(v8714))
  t465 = (v8679 - v8729)
  t466 = (v8720 - (v8704 + zext<?>(v8738)))
  t467 = (v8744 + 0xb174d4)
  t468 = extract<63:56>(v8769)
  t469 = extract<55:48>(v8769)
  t470 = extract<47:40>(v8769)
  t471 = extract<39:32>(v8769)
  t472 = extract<31:24>(v8769)
  t473 = extract<23:16>(v8769)
  t474 = extract<15:8>(v8769)
  t475 = extract<63:56>(v9095)
  t476 = extract<55:48>(v9095)
  t477 = extract<47:40>(v9095)
  t478 = extract<39:32>(v9095)
  t479 = extract<31:24>(v9095)
  t480 = extract<23:16>(v9095)
  t481 = extract<15:8>(v9095)
  t482 = extract<63:56>(v9179)
  t483 = extract<55:48>(v9179)
  t484 = extract<47:40>(v9179)
  t485 = extract<39:32>(v9179)
  t486 = extract<31:24>(v9179)
  t487 = extract<23:16>(v9179)
  t488 = extract<15:8>(v9179)
  t489 = extract<63:56>(v9801)
  t490 = extract<55:48>(v9801)
  t491 = extract<47:40>(v9801)
  t492 = extract<39:32>(v9801)
  t493 = extract<31:24>(v9801)
  t494 = extract<23:16>(v9801)
  t495 = extract<15:8>(v9801)
  t496 = extract<63:56>(v9814)
  t497 = extract<55:48>(v9814)
  t498 = extract<47:40>(v9814)
  t499 = extract<39:32>(v9814)
  t500 = extract<31:24>(v9814)
  t501 = extract<23:16>(v9814)
  t502 = extract<15:8>(v9814)
  t503 = extract<63:56>(v9603)
  t504 = extract<55:48>(v9603)
  t505 = extract<47:40>(v9603)
  t506 = extract<39:32>(v9603)
  t507 = extract<63:56>(v9658)
  t508 = extract<55:48>(v9658)
  t509 = extract<47:40>(v9658)
  t510 = extract<39:32>(v9658)
  t511 = extract<31:24>(v9658)
  t512 = extract<23:16>(v9658)
  t513 = extract<15:8>(v9658)
  t514 = extract<63:56>(v9722)
  t515 = extract<55:48>(v9722)
  t516 = extract<47:40>(v9722)
  t517 = extract<39:32>(v9722)
  t518 = extract<31:24>(v9722)
  t519 = extract<23:16>(v9722)
  t520 = extract<15:8>(v9722)
  t521 = (((v9747 == 0) ? 0x1 : 0x0) | 0x1)
  t522 = zext<?>(v9882)
  t523 = (0x1 & v9883)
  t524 = (0x1 & v9888)
  t525 = extract<63:56>(v9973)
  t526 = extract<55:48>(v9973)
  t527 = extract<47:40>(v9973)
  t528 = extract<39:32>(v9973)
  t529 = extract<31:24>(v9973)
  t530 = extract<23:16>(v9973)
  t531 = extract<15:8>(v9973)
  t532 = extract<63:56>(v10128)
  t533 = extract<55:48>(v10128)
  t534 = extract<47:40>(v10128)
  t535 = extract<39:32>(v10128)
  t536 = extract<31:24>(v10128)
  t537 = extract<23:16>(v10128)
  t538 = extract<15:8>(v10128)
  t539 = extract<63:56>(v10163)
  t540 = extract<55:48>(v10163)
  t541 = extract<47:40>(v10163)
  t542 = extract<39:32>(v10163)
  t543 = extract<31:24>(v10163)
  t544 = extract<23:16>(v10163)
  t545 = extract<15:8>(v10163)
  t546 = concat(extract<31:0>((v3635 >> 0x60)), extract<31:0>((v3635 >> 0x40)), extract<31:0>((v3635 >> 0x60)), extract<31:0>((v3635 >> 0x40)))
  t547 = ((((v5691 == 1) ? 0x1 : 0x0) & ((v5477 == 1) ? 0x1 : 0x0)) & ((v5588 == 1) ? 0x1 : 0x0))
  t548 = zext<?>(v10255)
  t549 = ((((v7478 == 1) ? 0x1 : 0x0) & ((v7552 == 1) ? 0x1 : 0x0)) & ((v7404 == 1) ? 0x1 : 0x0))
  t550 = zext<?>(v10329)
  t551 = extract<63:56>(v10404)
  t552 = extract<55:48>(v10404)
  t553 = extract<47:40>(v10404)
  t554 = extract<39:32>(v10404)
  t555 = extract<31:24>(v10404)
  t556 = extract<23:16>(v10404)
  t557 = extract<15:8>(v10404)
  t558 = concat(v10424, v10425, v10426, v10427, v10428, v10429, v10430, v10431, v10413, v10414, v10415, v10416, v10417, v10418, v10419, v10420)
  t559 = extract<63:56>(v11107)
  t560 = extract<55:48>(v11107)
  t561 = extract<47:40>(v11107)
  t562 = extract<39:32>(v11107)
  t563 = extract<31:24>(v11107)
  t564 = extract<23:16>(v11107)
  t565 = extract<15:8>(v11107)
  t566 = extract<63:56>(v11083)
  t567 = extract<55:48>(v11083)
  t568 = extract<47:40>(v11083)
  t569 = extract<39:32>(v11083)
  t570 = extract<31:24>(v11083)
  t571 = extract<23:16>(v11083)
  t572 = extract<15:8>(v11083)
  t573 = extract<63:56>(v11105)
  t574 = extract<55:48>(v11105)
  t575 = extract<47:40>(v11105)
  t576 = extract<39:32>(v11105)
  t577 = extract<31:24>(v11105)
  t578 = extract<23:16>(v11105)
  t579 = extract<15:8>(v11105)
  t580 = extract<63:56>(v11091)
  t581 = extract<55:48>(v11091)
  t582 = extract<47:40>(v11091)
  t583 = extract<39:32>(v11091)
  t584 = extract<31:24>(v11091)
  t585 = extract<23:16>(v11091)
  t586 = extract<15:8>(v11091)
  t587 = extract<63:56>(v11123)
  t588 = extract<55:48>(v11123)
  t589 = extract<47:40>(v11123)
  t590 = extract<39:32>(v11123)
  t591 = extract<31:24>(v11123)
  t592 = extract<23:16>(v11123)
  t593 = extract<15:8>(v11123)
  t594 = extract<63:56>(v11113)
  t595 = extract<55:48>(v11113)
  t596 = extract<47:40>(v11113)
  t597 = extract<39:32>(v11113)
  t598 = extract<31:24>(v11113)
  t599 = extract<23:16>(v11113)
  t600 = extract<15:8>(v11113)
  t601 = extract<63:56>(v11121)
  t602 = extract<55:48>(v11121)
  t603 = extract<47:40>(v11121)
  t604 = extract<39:32>(v11121)
  t605 = extract<31:24>(v11121)
  t606 = extract<23:16>(v11121)
  t607 = extract<15:8>(v11121)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401d8bb0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142756a39: mov rbp, rsp
    rbp = v2770;

    // 0x142756a60: mov rdi, r9
    rdi = v2792;

    // 0x142756a78: mov rbx, rdi
    rbx = v2825;

    // 0x142756a7b: mov rsi, rcx
    rsi = v2865;

    // 0x142756a85: mov rsi, r9
    rsi = v2792;

    // 0x142756a8c: mov rdi, rsi
    rdi = v2887;

    // 0x142756a9f: mov r14, rdi
    r14 = v2894;

    // 0x142756abd: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142756af7: mov rcx, r13
    rcx = v3014;

    // 0x142756b01: mov rdi, rdx
    rdi = v3012;

    // 0x142756b04: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x142756b0f: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142756b18: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142756b24: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142756b2d: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142756b39: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142756b41: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142756b50: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142756b5f: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142756b6e: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x142756b7d: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x142756b8c: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142756b9b: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142756baa: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142756bd7: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142756bf6: mov rsi, r13
    rsi = v3014;

    // 0x142756bfc: mov rdx, rsi
    rdx = v3255;

    // 0x142756bff: mov r10, rsi
    r10 = v3255;

    // 0x142756c19: add rcx, rsi
    rcx = v3289;

    // 0x142756c43: mov rsi, rcx
    rsi = v3344;

    // 0x142756c68: mov rcx, r13
    rcx = v3014;

    // 0x142756c87: mov rcx, r10
    rcx = v3265;

    // 0x142756c9e: mov rsi, rdi
    rsi = v3030;

    // 0x142756ca4: add rax, rdx
    rax = v3476;

    // 0x142756ccf: mov rdi, rdx
    rdi = v3529;

    // 0x142756cf8: mov rcx, r13
    rcx = v3014;

    // 0x142756d02: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = t1;

    // 0x142756d14: mov r12, r10
    r12 = v3265;

    // 0x142756d1b: mov rcx, r10
    rcx = v3265;

    // 0x142756d35: add rax, rdx
    rax = v3684;

    // 0x142756d61: mov rdi, rcx
    rdi = v3751;

    // 0x142756d86: mov rcx, r13
    rcx = v3014;

    // 0x142756d9d: mov r15, r8
    r15 = v2963;

    // 0x142756db0: mov r14, qword ptr [rbp - 0x118]
    r14 = v3164;

    // 0x142756db7: add rdx, r14
    rdx = t2;

    // 0x142756dba: sub rdx, rcx
    rdx = t3;

    // 0x142756dc7: add rdi, rdx
    rdi = t4;

    // 0x142756de2: mov r10, r8
    r10 = v3906;

    // 0x142756de5: mov rdx, r12
    rdx = v3647;

    // 0x142756deb: sub rdx, rdi
    rdx = v3912;

    // 0x142756dfe: add rcx, rdi
    rcx = v3938;

    // 0x142756e05: mov r12, r10
    r12 = v3908;

    // 0x142756e0f: add rcx, r8
    rcx = v3946;

    // 0x142756eab: mov rcx, r11
    rcx = v3097;

    // 0x142756ec5: mov rdi, rsi
    rdi = v3474;

    // 0x142756ec8: mov rcx, r13
    rcx = v3014;

    // 0x142756ece: sub rcx, rax
    rcx = v4293;

    // 0x142756ed1: add rax, r9
    rax = v2792;

    // 0x142756ed8: mov rbx, qword ptr [rcx + rax]
    rbx = t5;

    // 0x142756f16: mov rax, r11
    rax = v3097;

    // 0x142756f30: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3151;

    // 0x142756f5c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3071;

    // 0x142756f85: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3138;

    // 0x142756fdd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3084;

    // 0x142757006: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3190;

    // 0x142757057: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3177;

    // 0x142757083: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3045;

    // 0x1427570d7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3265;

    // 0x1427570db: mov rcx, rsi
    rcx = v4855;

    // 0x1427570ee: mov r12, rdi
    r12 = v4289;

    // 0x142757109: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3099;

    // 0x142757110: mov rdi, r10
    rdi = v4903;

    // 0x142757120: sub rcx, rdx
    rcx = v4934;

    // 0x142757133: add rax, rdx
    rax = v4960;

    // 0x14275713e: add rax, rdi
    rax = v4968;

    // 0x142757141: mov rcx, r14
    rcx = v4796;

    // 0x142757155: sub rcx, rbx
    rcx = t6;

    // 0x14275715c: add rcx, rbx
    rcx = v4321;

    // 0x14275716f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2867;

    // 0x142757184: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2927;

    // 0x1427571ce: mov rdi, r11
    rdi = v3097;

    // 0x1427571d4: add r8, rcx
    r8 = v5190;

    // 0x1427571fe: mov r9, rax
    r9 = v5235;

    // 0x142757215: mov rcx, r11
    rcx = v3097;

    // 0x142757229: movzx eax, byte ptr [rbp - 0x40]
    rax = t7;

    // 0x142757237: mov r14, rax
    r14 = v5297;

    // 0x14275723a: mov r10, rax
    r10 = v5297;

    // 0x14275723d: xor r14, rsi
    r14 = t8;

    // 0x142757240: imul r14, rsi
    r14 = t9;

    // 0x142757244: mov rcx, r14
    rcx = v5312;

    // 0x142757247: shr rcx, 0x3c
    rcx = t10;

    // 0x14275724b: mov rdx, r14
    rdx = v5312;

    // 0x14275724e: shr rdx, 0x20
    rdx = t11;

    // 0x142757252: shr rdx, cl
    rdx = t12;

    // 0x142757262: xor rdx, r14
    rdx = t13;

    // 0x142757265: imul rdx, rsi
    rdx = t14;

    // 0x142757273: mov rbx, r10
    rbx = v5303;

    // 0x142757276: mov r11, r10
    r11 = v5303;

    // 0x142757279: xor rbx, rsi
    rbx = t15;

    // 0x14275727c: imul rbx, rsi
    rbx = t16;

    // 0x142757280: mov rcx, rbx
    rcx = v5375;

    // 0x142757283: shr rcx, 0x3c
    rcx = t17;

    // 0x142757287: mov r14, rbx
    r14 = v5375;

    // 0x14275728a: shr r14, 0x20
    r14 = t18;

    // 0x14275728e: shr r14, cl
    r14 = t19;

    // 0x142757291: xor r14, rbx
    r14 = t20;

    // 0x142757294: imul r14, rsi
    r14 = t21;

    // 0x142757298: mov rsi, r12
    rsi = v5215;

    // 0x1427572c6: xor r14, rdx
    r14 = t22;

    // 0x1427572d3: xor rcx, r14
    rcx = t23;

    // 0x1427572dd: sete bl
    rbx = t24;

    // 0x1427572ed: mov r9, r11
    r9 = v5366;

    // 0x1427572f0: mov rdi, r11
    rdi = v5366;

    // 0x1427572f7: xor r9, r14
    r9 = t25;

    // 0x1427572fa: imul r9, r14
    r9 = t26;

    // 0x1427572fe: mov rcx, r9
    rcx = v5520;

    // 0x142757301: shr rcx, 0x3c
    rcx = t27;

    // 0x142757305: mov r11, r9
    r11 = v5520;

    // 0x142757308: shr r11, 0x20
    r11 = t28;

    // 0x14275730c: shr r11, cl
    r11 = t29;

    // 0x14275730f: mov r13d, dword ptr [rsi + r13]
    r13 = t30;

    // 0x14275731a: xor r11, r9
    r11 = t31;

    // 0x14275731d: imul r11, r14
    r11 = t32;

    // 0x142757321: xor r11, rdx
    r11 = t33;

    // 0x14275732e: xor rcx, r11
    rcx = t34;

    // 0x142757338: sete r14b
    r14 = t35;

    // 0x14275734a: xor rdi, rsi
    rdi = t36;

    // 0x14275734d: imul rdi, rsi
    rdi = t37;

    // 0x142757351: mov rcx, rdi
    rcx = v5616;

    // 0x142757354: shr rcx, 0x3c
    rcx = t38;

    // 0x142757358: mov r11, rdi
    r11 = v5616;

    // 0x14275735b: shr r11, 0x20
    r11 = t39;

    // 0x14275735f: shr r11, cl
    r11 = t40;

    // 0x142757370: xor r11, rdi
    r11 = t41;

    // 0x142757373: imul r11, rsi
    r11 = t42;

    // 0x142757377: mov ecx, r14d
    rcx = t43;

    // 0x14275737a: and cl, bl
    rcx = t44;

    // 0x14275737c: xor r11, rdx
    r11 = t45;

    // 0x14275737f: mov rdi, rdx
    rdi = v5358;

    // 0x14275738c: xor rdx, r11
    rdx = t46;

    // 0x14275739b: sete dl
    rdx = t47;

    // 0x1427573a4: movzx r14d, cl
    r14 = t48;

    // 0x1427573a8: and r14d, edx
    r14 = t49;

    // 0x1427573ab: imul rax, r14
    rax = t50;

    // 0x1427573bc: mov r13, r10
    r13 = v5455;

    // 0x1427573bf: add rax, rcx
    rax = t51;

    // 0x1427573c2: add rax, r10
    rax = t52;

    // 0x1427573d6: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4289;

    // 0x1427573e1: mov r11, qword ptr [rbp - 0x10]
    r11 = v3265;

    // 0x1427573e8: sub rcx, rax
    rcx = v5784;

    // 0x1427573eb: mov r9, qword ptr [rbp - 0x98]
    r9 = v3908;

    // 0x1427573f9: sub rdx, rax
    rdx = v5806;

    // 0x1427573fc: sub rdx, rcx
    rdx = v5814;

    // 0x14275740c: mov r10, qword ptr [rbp - 0x110]
    r10 = v3097;

    // 0x142757416: add r12, rax
    r12 = v5842;

    // 0x142757419: add r12, rcx
    r12 = v5850;

    // 0x14275741c: mov r8, qword ptr [rbp - 0x80]
    r8 = v4370;

    // 0x142757424: add r12, rsi
    r12 = v5858;

    // 0x142757452: imul rcx, r14
    rcx = t53;

    // 0x142757463: mov rsi, r13
    rsi = v5741;

    // 0x142757469: add rsi, rcx
    rsi = t54;

    // 0x142757473: sub rax, rsi
    rax = v5948;

    // 0x142757476: add rsi, rdx
    rsi = v5909;

    // 0x14275748d: sub rcx, rax
    rcx = v5989;

    // 0x1427574a0: add rsi, rax
    rsi = v6015;

    // 0x1427574a7: add rsi, rdx
    rsi = v6023;

    // 0x1427574ec: mov r13, r15
    r13 = v3839;

    // 0x1427574f2: sub rcx, rsi
    rcx = v6105;

    // 0x142757509: add rax, rsi
    rax = v6131;

    // 0x142757519: mov r9, rcx
    r9 = v6149;

    // 0x14275752a: mov r11, qword ptr [rbp - 0x18]
    r11 = v3428;

    // 0x14275752e: mov rsi, r11
    rsi = v6165;

    // 0x142757531: xor rsi, rax
    rsi = v6163;

    // 0x142757538: mov rcx, rsi
    rcx = v6176;

    // 0x14275753f: mov r8, rsi
    r8 = v6176;

    // 0x142757549: add r9, rdx
    r9 = v6157;

    // 0x142757564: mov rsi, r11
    rsi = v6165;

    // 0x142757567: xor rsi, rdx
    rsi = v6235;

    // 0x14275756e: mov rcx, rsi
    rcx = v6246;

    // 0x142757575: mov rax, rsi
    rax = v6246;

    // 0x1427575a0: mov r9, r11
    r9 = v6165;

    // 0x1427575a3: xor r9, rsi
    r9 = v6303;

    // 0x1427575aa: mov rcx, r9
    rcx = v6314;

    // 0x1427575b1: mov r8, r9
    r8 = v6314;

    // 0x1427575cf: mov r9, r11
    r9 = v6165;

    // 0x1427575d2: xor r9, rsi
    r9 = v6361;

    // 0x1427575d9: mov rcx, r9
    rcx = v6372;

    // 0x1427575e0: mov r10, r9
    r10 = v6372;

    // 0x142757622: mov r9, r11
    r9 = v6165;

    // 0x142757625: xor r9, rsi
    r9 = v6453;

    // 0x14275762c: mov rcx, r9
    rcx = v6464;

    // 0x142757633: mov r8, r9
    r8 = v6464;

    // 0x14275765e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5429;

    // 0x142757662: mov rax, qword ptr [rcx + rax]
    rax = v4815;

    // 0x14275767b: mov r8, qword ptr [rbp - 0x30]
    r8 = v5366;

    // 0x14275767f: xor r8, rax
    r8 = t55;

    // 0x142757682: imul r8, rax
    r8 = t56;

    // 0x142757686: mov rcx, r8
    rcx = v6558;

    // 0x142757689: shr rcx, 0x3c
    rcx = t57;

    // 0x14275768d: mov rsi, r8
    rsi = v6558;

    // 0x142757690: shr rsi, 0x20
    rsi = t58;

    // 0x142757694: shr rsi, cl
    rsi = t59;

    // 0x1427576af: xor rsi, r8
    rsi = t60;

    // 0x1427576b2: imul rsi, rax
    rsi = t61;

    // 0x1427576b6: xor rsi, rdi
    rsi = t62;

    // 0x1427576c0: mov r12, r13
    r12 = v6103;

    // 0x1427576c3: mov r8, rbx
    r8 = v5776;

    // 0x1427576d7: sub rax, rdx
    rax = v6655;

    // 0x1427576de: add rax, rdx
    rax = v6627;

    // 0x1427576e1: sub rsi, rax
    rsi = v6620;

    // 0x1427576ee: add rdx, rsi
    rdx = t63;

    // 0x1427576fb: mov rsi, r15
    rsi = v6589;

    // 0x1427576fe: xor rsi, r10
    rsi = v6695;

    // 0x142757705: mov rcx, rsi
    rcx = v6706;

    // 0x14275770c: mov rdi, rsi
    rdi = v6706;

    // 0x142757723: mov r11, r15
    r11 = v6589;

    // 0x142757726: xor r11, r9
    r11 = v6742;

    // 0x14275772d: mov rcx, r11
    rcx = v6753;

    // 0x142757734: mov rsi, r11
    rsi = v6753;

    // 0x142757750: mov r11, rbx
    r11 = v5776;

    // 0x142757785: mov r9, r15
    r9 = v6589;

    // 0x142757788: xor r9, rdi
    r9 = v6864;

    // 0x14275778f: mov rcx, r9
    rcx = v6875;

    // 0x142757796: mov r10, r9
    r10 = v6875;

    // 0x1427577de: mov r9, r15
    r9 = v6589;

    // 0x1427577e5: xor r9, rdi
    r9 = v6970;

    // 0x1427577ec: mov rcx, r9
    rcx = v6992;

    // 0x1427577f3: mov r10, r9
    r10 = v6992;

    // 0x142757841: mov r9, r15
    r9 = v6589;

    // 0x142757844: xor r9, rdi
    r9 = v7101;

    // 0x14275784b: mov rcx, r9
    rcx = v7112;

    // 0x142757852: mov r8, r9
    r8 = v7112;

    // 0x14275786d: add rdx, rax
    rdx = v6669;

    // 0x142757870: mov rcx, r8
    rcx = v7152;

    // 0x142757873: sub rcx, rdx
    rcx = v7178;

    // 0x142757889: mov rax, rcx
    rax = v7200;

    // 0x14275789a: mov r14, qword ptr [rbp - 0x88]
    r14 = v3112;

    // 0x1427578a1: mov r9, r14
    r9 = v7222;

    // 0x1427578a4: xor r9, rsi
    r9 = t64;

    // 0x1427578a7: imul r9, rsi
    r9 = t65;

    // 0x1427578ab: mov rcx, r9
    rcx = v7233;

    // 0x1427578ae: shr rcx, 0x3c
    rcx = t66;

    // 0x1427578b2: mov rdi, r9
    rdi = v7233;

    // 0x1427578b5: shr rdi, 0x20
    rdi = t67;

    // 0x1427578b9: shr rdi, cl
    rdi = t68;

    // 0x1427578c0: add r13, rdx
    r13 = v7170;

    // 0x1427578c3: xor rdi, r9
    rdi = t69;

    // 0x1427578c6: imul rdi, rsi
    rdi = t70;

    // 0x1427578d4: mov r9, r14
    r9 = v7222;

    // 0x1427578d7: mov rax, r14
    rax = v7222;

    // 0x1427578da: xor r9, rsi
    r9 = t71;

    // 0x1427578dd: imul r9, rsi
    r9 = t72;

    // 0x1427578e1: mov rcx, r9
    rcx = v7298;

    // 0x1427578e4: shr rcx, 0x3c
    rcx = t73;

    // 0x1427578e8: mov rdx, r9
    rdx = v7298;

    // 0x1427578eb: shr rdx, 0x20
    rdx = t74;

    // 0x1427578ef: shr rdx, cl
    rdx = t75;

    // 0x1427578f2: xor rdx, r9
    rdx = t76;

    // 0x1427578f5: imul rdx, rsi
    rdx = t77;

    // 0x1427578f9: mov r14, r12
    r14 = v6633;

    // 0x142757906: mov r8, qword ptr [rbp - 0x98]
    r8 = v3908;

    // 0x14275791a: sub rsi, r13
    rsi = v7362;

    // 0x142757928: xor rdi, rdx
    rdi = t78;

    // 0x142757938: sete r12b
    r12 = t79;

    // 0x14275794a: mov r9, rax
    r9 = v7289;

    // 0x14275794d: xor r9, rdi
    r9 = t80;

    // 0x142757950: imul r9, rdi
    r9 = t81;

    // 0x142757954: mov rcx, r9
    rcx = v7423;

    // 0x142757957: shr rcx, 0x3c
    rcx = t82;

    // 0x14275795b: mov r10, r9
    r10 = v7423;

    // 0x14275795e: shr r10, 0x20
    r10 = t83;

    // 0x142757962: shr r10, cl
    r10 = t84;

    // 0x142757965: xor r10, r9
    r10 = t85;

    // 0x142757968: imul r10, rdi
    r10 = t86;

    // 0x14275796c: xor r10, rdx
    r10 = t87;

    // 0x14275797c: sete r15b
    r15 = t88;

    // 0x14275798e: mov r9, rax
    r9 = v7289;

    // 0x142757991: xor r9, rdi
    r9 = t89;

    // 0x142757994: imul r9, rdi
    r9 = t90;

    // 0x142757998: mov rcx, r9
    rcx = v7497;

    // 0x14275799b: shr rcx, 0x3c
    rcx = t91;

    // 0x14275799f: mov r10, r9
    r10 = v7497;

    // 0x1427579a2: shr r10, 0x20
    r10 = t92;

    // 0x1427579a6: shr r10, cl
    r10 = t93;

    // 0x1427579a9: xor r10, r9
    r10 = t94;

    // 0x1427579ac: imul r10, rdi
    r10 = t95;

    // 0x1427579b0: xor r10, rdx
    r10 = t96;

    // 0x1427579c0: sete bl
    rbx = t97;

    // 0x1427579d0: mov r9, rax
    r9 = v7289;

    // 0x1427579d3: xor r9, rdi
    r9 = t98;

    // 0x1427579d6: imul r9, rdi
    r9 = t99;

    // 0x1427579da: mov rcx, r9
    rcx = v7571;

    // 0x1427579dd: shr rcx, 0x3c
    rcx = t100;

    // 0x1427579e1: mov r10, r9
    r10 = v7571;

    // 0x1427579e4: shr r10, 0x20
    r10 = t101;

    // 0x1427579e8: shr r10, cl
    r10 = t102;

    // 0x1427579eb: xor r10, r9
    r10 = t103;

    // 0x1427579ee: imul r10, rdi
    r10 = t104;

    // 0x1427579f2: xor r10, rdx
    r10 = t105;

    // 0x1427579fc: mov rdi, r10
    rdi = v7611;

    // 0x1427579ff: sub rdi, r13
    rdi = v7629;

    // 0x142757a02: mov rdx, rsi
    rdx = v7385;

    // 0x142757a09: sub rdi, rsi
    rdi = v7631;

    // 0x142757a16: mov rax, qword ptr [rbp - 0xf0]
    rax = v6532;

    // 0x142757a1d: mov r10, rax
    r10 = v7662;

    // 0x142757a27: mov rcx, r10
    rcx = v7673;

    // 0x142757a2e: mov r11, r10
    r11 = v7673;

    // 0x142757a42: add rsi, rdi
    rsi = t106;

    // 0x142757a56: mov r10, rax
    r10 = v7662;

    // 0x142757a60: mov rcx, r10
    rcx = v7734;

    // 0x142757a67: mov rdi, r10
    rdi = v7734;

    // 0x142757a78: and r15b, r12b
    r15 = t107;

    // 0x142757a7b: and r15b, bl
    r15 = t108;

    // 0x142757a7e: movzx ecx, r15b
    rcx = t109;

    // 0x142757a93: mov r8, qword ptr [rbp - 0x80]
    r8 = v4370;

    // 0x142757a9e: add r12, r13
    r12 = v7266;

    // 0x142757aab: sub r10, r12
    r10 = v7835;

    // 0x142757ae1: mov r11, rax
    r11 = v7662;

    // 0x142757ae4: mov rdx, rax
    rdx = v7662;

    // 0x142757aee: mov rcx, r11
    rcx = v7908;

    // 0x142757af5: mov rbx, r11
    rbx = v7908;

    // 0x142757b26: mov r11, rdx
    r11 = v7899;

    // 0x142757b30: mov rcx, r11
    rcx = v7982;

    // 0x142757b37: mov r15, r11
    r15 = v7982;

    // 0x142757b3e: shr r15, cl
    r15 = v7997;

    // 0x142757b78: mov r15, rdx
    r15 = v7899;

    // 0x142757b7b: mov r14, rdx
    r14 = v7899;

    // 0x142757b85: mov rcx, r15
    rcx = v8086;

    // 0x142757b8c: mov r8, r15
    r8 = v8086;

    // 0x142757ba7: mov rcx, r8
    rcx = v8126;

    // 0x142757baa: sub rcx, r13
    rcx = v8144;

    // 0x142757bad: sub rcx, qword ptr [rbp - 0x48]
    rcx = v8146;

    // 0x142757bb1: sub rcx, rsi
    rcx = v8154;

    // 0x142757bb4: sub rcx, r10
    rcx = v8162;

    // 0x142757bc4: add r12, qword ptr [rbp - 0x140]
    r12 = v3032;

    // 0x142757bcb: add r12, r10
    r12 = v8188;

    // 0x142757bd8: mov r9, rcx
    r9 = v8206;

    // 0x142757bef: add r12, rax
    r12 = v8232;

    // 0x142757c00: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6633;

    // 0x142757c0a: mov rax, qword ptr [rbp - 0x60]
    rax = v3045;

    // 0x142757c0e: sub rax, rdx
    rax = t110;

    // 0x142757c1b: add rax, rsi
    rax = t111;

    // 0x142757c1e: mov rcx, rax
    rcx = v8282;

    // 0x142757c21: mov r8, rax
    r8 = v8282;

    // 0x142757c24: mov r12, qword ptr [rbp - 0x30]
    r12 = v6637;

    // 0x142757c2c: add rdx, rcx
    rdx = v8263;

    // 0x142757c32: mov rax, qword ptr [rbp - 0x38]
    rax = v6589;

    // 0x142757c36: add rax, rsi
    rax = v8308;

    // 0x142757c39: mov r10, qword ptr [rbp - 0x28]
    r10 = v6797;

    // 0x142757c41: add rcx, rax
    rcx = v8328;

    // 0x142757c44: sub r8, rcx
    r8 = v8292;

    // 0x142757c4f: mov rdi, r14
    rdi = v8077;

    // 0x142757c58: sub rdi, rax
    rdi = v8374;

    // 0x142757c5b: add rax, rdx
    rax = v8300;

    // 0x142757c5e: mov r14, qword ptr [rbp - 0x10]
    r14 = v7372;

    // 0x142757c62: or r14, qword ptr [rbp - 0x100]
    r14 = v7792;

    // 0x142757c69: mov r13, qword ptr [rbp - 0x20]
    r13 = v7200;

    // 0x142757c6d: mov rcx, r13
    rcx = v8407;

    // 0x142757c70: or rcx, r14
    rcx = v8400;

    // 0x142757c7b: sub rdi, rcx
    rdi = v8382;

    // 0x142757c7e: sub r8, rcx
    r8 = v8340;

    // 0x142757c81: add rax, rcx
    rax = v8390;

    // 0x142757c89: sub r8, rdi
    r8 = v8441;

    // 0x142757c8c: add rax, rdi
    rax = v8449;

    // 0x142757ca0: add rcx, r8
    rcx = v8479;

    // 0x142757caa: mov rax, qword ptr [rbp - 0x108]
    rax = v2792;

    // 0x142757cc1: mov rax, qword ptr [rbp - 0x50]
    rax = v2867;

    // 0x142757cd4: mov rax, qword ptr [rbp - 0x58]
    rax = v2927;

    // 0x142757cf9: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3229;

    // 0x142757d00: and rax, rcx
    rax = t112;

    // 0x142757d03: add rax, rax
    rax = t113;

    // 0x142757d10: lea rdi, [rcx + rbx]
    rdi = t114;

    // 0x142757d14: mov r15, rdi
    r15 = v8624;

    // 0x142757d17: sub rdi, rax
    rdi = t115;

    // 0x142757d1a: mov r11, qword ptr [rbp - 0x138]
    r11 = v3058;

    // 0x142757d21: sub r11, rsi
    r11 = t116;

    // 0x142757d24: mov r9, r14
    r9 = v8400;

    // 0x142757d27: or r9, r12
    r9 = v8294;

    // 0x142757d2a: mov r12, r10
    r12 = v8326;

    // 0x142757d2d: or r9, r10
    r9 = v8326;

    // 0x142757d30: or r9, r13
    r9 = v8407;

    // 0x142757d33: mov r10, r9
    r10 = v8664;

    // 0x142757d44: and r15, r8
    r15 = t117;

    // 0x142757d47: mov rdx, rcx
    rdx = v8605;

    // 0x142757d4a: shr rdx, 0x26
    rdx = t118;

    // 0x142757d4e: mov rax, rcx
    rax = v8605;

    // 0x142757d51: shr rax, 0x25
    rax = t119;

    // 0x142757d55: and eax, 0x162e9a9
    rax = t120;

    // 0x142757d5d: adc edx, 0
    rdx = t121;

    // 0x142757d60: and rdi, r8
    rdi = t122;

    // 0x142757d66: sbb edx, eax
    rdx = t123;

    // 0x142757d68: add edx, 0xb174d4
    rdx = t124;

    // 0x142757d6e: shl rdx, 0x26
    rdx = t125;

    // 0x142757d72: or rdx, rdi
    rdx = t126;

    // 0x142757d79: mov rax, rdx
    rax = v8769;

    // 0x142757d7c: sub rax, rsi
    rax = t127;

    // 0x142757d7f: add rsi, r10
    rsi = v8596;

    // 0x142757d82: sub rax, r10
    rax = v8789;

    // 0x142757d85: sub r11, r10
    r11 = v8638;

    // 0x142757d88: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7845;

    // 0x142757d90: add rsi, rax
    rsi = v8797;

    // 0x142757d93: sub r11, rax
    r11 = v8813;

    // 0x142757d96: mov r10, qword ptr [rbp - 0xe0]
    r10 = v8206;

    // 0x142757da1: add r11, rsi
    r11 = v8827;

    // 0x142757dab: mov rsi, r14
    rsi = v8400;

    // 0x142757dae: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2982;

    // 0x142757db5: or rsi, rcx
    rsi = v8868;

    // 0x142757dbc: mov rax, rdi
    rax = v8859;

    // 0x142757dbf: or rax, rbx
    rax = v8821;

    // 0x142757dc2: or rax, r12
    rax = v8655;

    // 0x142757dc5: or rax, rsi
    rax = v8870;

    // 0x142757dc8: or rax, r10
    rax = v8904;

    // 0x142757dcb: or rax, r13
    rax = v8911;

    // 0x142757dd8: imul rsi, rax
    rsi = v8925;

    // 0x142757de9: imul rax, qword ptr [rbp - 0x108]
    rax = v2792;

    // 0x142757df5: mov r15, qword ptr [rbp - 0x90]
    r15 = v4340;

    // 0x142757dfc: or r15, rdi
    r15 = v8956;

    // 0x142757dff: mov rsi, rdi
    rsi = v8859;

    // 0x142757e02: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3071;

    // 0x142757e06: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3138;

    // 0x142757e0d: sub rdi, rdx
    rdi = t128;

    // 0x142757e10: or rsi, rcx
    rsi = v8868;

    // 0x142757e17: mov rax, r12
    rax = v8655;

    // 0x142757e1a: or rax, rsi
    rax = v8979;

    // 0x142757e1d: imul rax, rdi
    rax = v8971;

    // 0x142757e2b: imul rsi, rdx
    rsi = t129;

    // 0x142757e2f: sub rsi, rax
    rsi = t130;

    // 0x142757e32: sub rdi, rax
    rdi = t131;

    // 0x142757e35: add rax, rdx
    rax = t132;

    // 0x142757e3c: add rax, rsi
    rax = v9032;

    // 0x142757e3f: sub rdi, rsi
    rdi = v9024;

    // 0x142757e42: mov r12, r14
    r12 = v8400;

    // 0x142757e49: mov rsi, r14
    rsi = v8400;

    // 0x142757e4c: or rsi, rbx
    rsi = v8821;

    // 0x142757e4f: mov r13, r10
    r13 = v8843;

    // 0x142757e52: or rsi, r10
    rsi = v8843;

    // 0x142757e59: add rdi, rax
    rdi = v9044;

    // 0x142757e6a: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v6633;

    // 0x142757e74: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3084;

    // 0x142757e78: sub rcx, rax
    rcx = t133;

    // 0x142757e85: add r8, rcx
    r8 = t134;

    // 0x142757e95: mov rax, r15
    rax = v8958;

    // 0x142757e98: or rax, r10
    rax = v9155;

    // 0x142757ea2: imul r8, rax
    r8 = v9137;

    // 0x142757ea6: add rcx, r8
    rcx = t135;

    // 0x142757ead: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3112;

    // 0x142757eb4: mov r10, qword ptr [rbp - 0x38]
    r10 = v6589;

    // 0x142757eb8: sub rsi, r10
    rsi = v9198;

    // 0x142757ebf: mov rax, qword ptr [rbp - 0xf0]
    rax = v6532;

    // 0x142757ec6: mov r14, rax
    r14 = v9214;

    // 0x142757edd: mov rdi, rax
    rdi = v9214;

    // 0x142757f0b: mov r14, qword ptr [rbp - 0x178]
    r14 = v6035;

    // 0x142757f12: mov r15, qword ptr [rbp - 0x168]
    r15 = v6205;

    // 0x142757f24: sub rdi, r10
    rdi = v9274;

    // 0x142757f2a: sub rdi, r9
    rdi = v9337;

    // 0x142757f2d: mov rcx, rsi
    rcx = v9202;

    // 0x142757f30: sub rcx, r9
    rcx = v9353;

    // 0x142757f37: mov r9, qword ptr [rbp - 0x18]
    r9 = v7845;

    // 0x142757f3f: add rax, rdi
    rax = v9367;

    // 0x142757f42: sub rcx, rdi
    rcx = v9355;

    // 0x142757f49: add rcx, rax
    rcx = v9371;

    // 0x142757f60: mov r15, qword ptr [rbp - 0x190]
    r15 = v5550;

    // 0x142757f67: sub rcx, r15
    rcx = t136;

    // 0x142757f74: add rax, rcx
    rax = t137;

    // 0x142757f77: mov rcx, rax
    rcx = v9431;

    // 0x142757f7f: lea r8, [rcx + r15]
    r8 = v9419;

    // 0x142757f83: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3125;

    // 0x142757f8a: sub rsi, r8
    rsi = t138;

    // 0x142757f8d: mov rdx, rsi
    rdx = v9449;

    // 0x142757f95: sub rax, rcx
    rax = v9431;

    // 0x142757f98: sub rax, rdx
    rax = v9463;

    // 0x142757fa0: sub rsi, rdx
    rsi = v9449;

    // 0x142757fa3: sub rsi, rax
    rsi = v9483;

    // 0x142757fa6: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v5001;

    // 0x142757fad: sub r14, r15
    r14 = t139;

    // 0x142757fb0: sub r14, rcx
    r14 = v9501;

    // 0x142757fb3: add r8, rdx
    r8 = v9445;

    // 0x142757fb6: sub r14, rdx
    r14 = v9509;

    // 0x142757fb9: mov rcx, rsi
    rcx = v9491;

    // 0x142757fc0: sub r14, rcx
    r14 = v9525;

    // 0x142757fc3: sub r14, rax
    r14 = v9539;

    // 0x142757fc6: add rax, r8
    rax = v9517;

    // 0x142757fc9: sub rsi, rcx
    rsi = v9491;

    // 0x142757fcc: add rax, rcx
    rax = v9555;

    // 0x142757fd3: sub rsi, r14
    rsi = v9563;

    // 0x142757fd6: add rax, r14
    rax = v9571;

    // 0x142757fdd: add rax, rsi
    rax = v9591;

    // 0x142757fed: mov r15, rbx
    r15 = v9116;

    // 0x142757ff0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3138;

    // 0x142757ff7: sub rsi, rcx
    rsi = t140;

    // 0x142758004: add rdx, rsi
    rdx = t141;

    // 0x142758014: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9157;

    // 0x14275801b: imul rdx, rsi
    rdx = v9634;

    // 0x14275801f: add r8, rdx
    r8 = t142;

    // 0x142758022: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v5583;

    // 0x142758029: or r12, qword ptr [rbp - 0x1b0]
    r12 = t143;

    // 0x142758030: mov r10, qword ptr [rbp - 0x158]
    r10 = v6946;

    // 0x142758040: mov rdi, qword ptr [rbp - 0x160]
    rdi = v6845;

    // 0x142758049: mov r13, qword ptr [rbp - 0x120]
    r13 = v2982;

    // 0x142758055: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3151;

    // 0x14275805c: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3229;

    // 0x142758063: sub rcx, rbx
    rcx = t144;

    // 0x142758066: imul rcx, rsi
    rcx = v9710;

    // 0x14275806a: add rcx, rbx
    rcx = t145;

    // 0x14275806d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3164;

    // 0x142758074: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v4321;

    // 0x14275807b: sub rsi, rbx
    rsi = t146;

    // 0x14275807e: or r12, qword ptr [rbp - 0x1a0]
    r12 = t147;

    // 0x142758085: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x14275808c: mov r14, qword ptr [rbp - 0x48]
    r14 = v8240;

    // 0x142758094: mov r14, qword ptr [rbp - 0x148]
    r14 = v8491;

    // 0x1427580a5: mov r9, qword ptr [rbp - 0x68]
    r9 = v8941;

    // 0x1427580ae: mov r9, qword ptr [rbp - 0x40]
    r9 = v9095;

    // 0x1427580b7: mov r9, qword ptr [rbp - 0x78]
    r9 = v9179;

    // 0x1427580c3: mov r9, qword ptr [rbp - 0x88]
    r9 = v9391;

    // 0x1427580ea: setne al
    rax = t148;

    // 0x1427580ed: or al, r13b
    rax = t149;

    // 0x1427580f0: movzx eax, al
    rax = t150;

    // 0x1427580f3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8979;

    // 0x1427580f7: and ecx, eax
    rcx = t151;

    // 0x1427580fc: and eax, ecx
    rax = t152;

    // 0x1427580fe: or rax, qword ptr [rbp - 0x10]
    rax = v9899;

    // 0x142758102: imul rax, rsi
    rax = t153;

    // 0x142758106: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3058;

    // 0x14275810d: sub rdx, rbx
    rdx = t154;

    // 0x142758110: lea rcx, [rax + rbx]
    rcx = t155;

    // 0x142758114: sub rdx, rax
    rdx = t156;

    // 0x142758117: sub rsi, rax
    rsi = t157;

    // 0x14275811a: mov r13, qword ptr [rbp - 0x18]
    r13 = v7845;

    // 0x142758122: add rcx, rdx
    rcx = v9927;

    // 0x142758125: sub rsi, rdx
    rsi = v9937;

    // 0x142758128: mov r14, qword ptr [rbp - 0xe0]
    r14 = v8206;

    // 0x142758133: add rsi, rcx
    rsi = v9951;

    // 0x142758149: or rdi, r10
    rdi = v9999;

    // 0x14275815a: mov r8, qword ptr [rbp - 0x130]
    r8 = v3177;

    // 0x142758161: imul rdx, r8
    rdx = t158;

    // 0x142758165: imul rdi, r8
    rdi = v10017;

    // 0x142758173: mov rax, rdi
    rax = v10023;

    // 0x142758176: mov r9, rdi
    r9 = v10023;

    // 0x142758179: imul rax, rsi
    rax = t159;

    // 0x14275817d: add rax, rdx
    rax = t160;

    // 0x142758184: imul rdx, r8
    rdx = t161;

    // 0x142758195: add rdi, rdx
    rdi = t162;

    // 0x142758198: imul r9, rcx
    r9 = t163;

    // 0x1427581a6: add rcx, rdi
    rcx = t164;

    // 0x1427581a9: mov rdx, r8
    rdx = v10017;

    // 0x1427581ac: imul rdx, rsi
    rdx = t165;

    // 0x1427581b0: add rcx, r9
    rcx = t166;

    // 0x1427581b3: add rdx, r9
    rdx = t167;

    // 0x1427581ba: add rax, rcx
    rax = v10037;

    // 0x1427581bd: sub rdx, rcx
    rdx = v10096;

    // 0x1427581c4: add rdx, rax
    rdx = v10108;

    // 0x1427581cf: mov rax, qword ptr [rbp - 0x128]
    rax = v3190;

    // 0x1427581d6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8769;

    // 0x1427581da: sub rax, rcx
    rax = t168;

    // 0x1427581dd: imul rax, qword ptr [rbp - 0x90]
    rax = v10151;

    // 0x1427581e5: add rax, rcx
    rax = t169;

    // 0x1427581f0: pshufd xmm1, xmm0, 0xee
    zmm1 = t170;

    // 0x1427581f5: movq rsi, xmm0
    rsi = t171;

    // 0x1427581fa: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v3216;

    // 0x142758201: sub r9, rsi
    r9 = t172;

    // 0x142758204: movq rdi, xmm1
    rdi = t173;

    // 0x142758209: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v3203;

    // 0x142758210: sbb r8, rdi
    r8 = t174;

    // 0x142758213: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4289;

    // 0x142758230: mov eax, dword ptr [rbp - 0xd4]
    rax = t175;

    // 0x142758236: and al, byte ptr [rbp - 7]
    rax = t176;

    // 0x142758239: and al, byte ptr [rbp - 8]
    rax = t177;

    // 0x14275823c: movzx ecx, al
    rcx = t178;

    // 0x14275823f: mov rax, rdx
    rax = v10209;

    // 0x14275824f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4370;

    // 0x142758266: mov dl, byte ptr [rbp - 3]
    rdx = t88;

    // 0x142758269: and dl, byte ptr [rbp - 2]
    rdx = t179;

    // 0x14275826c: and dl, byte ptr [rbp - 4]
    rdx = t180;

    // 0x14275826f: mov r10, qword ptr [rbp - 0x98]
    r10 = v3908;

    // 0x142758279: movzx edx, dl
    rdx = t181;

    // 0x14275828e: mov rax, rcx
    rax = v10370;

    // 0x142758298: add rdx, r8
    rdx = v10384;

    // 0x14275829b: add rax, rsi
    rax = v10185;

    // 0x14275829e: adc rdx, rdi
    rdx = t182;

    // 0x1427582c5: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3229;

    // 0x1427582cc: sub rbx, rax
    rbx = t183;

    // 0x1427582d9: add rbx, rcx
    rbx = t184;

    // 0x1427582e6: mov r9, qword ptr [rbp - 0x198]
    r9 = v6591;

    // 0x1427582fb: add rdx, rsi
    rdx = v10479;

    // 0x1427582fe: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6637;

    // 0x14275830d: sub rcx, rdi
    rcx = v10499;

    // 0x142758310: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3151;

    // 0x142758317: add r8, rcx
    r8 = t185;

    // 0x14275831a: mov r11, qword ptr [rbp - 0x28]
    r11 = v6797;

    // 0x142758322: add rdi, r8
    rdi = v10527;

    // 0x142758325: sub rcx, r8
    rcx = v10507;

    // 0x142758328: add rcx, qword ptr [rbp - 0x38]
    rcx = v10539;

    // 0x14275832c: mov r8, rbx
    r8 = v10463;

    // 0x14275832f: sub r8, rdi
    r8 = v10555;

    // 0x142758332: add rdi, rax
    rdi = v10443;

    // 0x142758335: mov rax, qword ptr [rbp - 0x60]
    rax = v8411;

    // 0x14275833d: sub rcx, rax
    rcx = v10547;

    // 0x142758340: sub r8, rax
    r8 = v10557;

    // 0x142758343: add rdi, rax
    rdi = v10565;

    // 0x14275834a: sub r8, rcx
    r8 = v10587;

    // 0x14275834d: add rdi, rcx
    rdi = v10595;

    // 0x142758361: add rax, r8
    rax = v10625;

    // 0x14275838a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7200;

    // 0x142758392: mov r8, qword ptr [rbp - 0x140]
    r8 = v3032;

    // 0x14275839c: sub rcx, rax
    rcx = v10683;

    // 0x1427583ac: mov r15, qword ptr [rbp - 0x10]
    r15 = v8400;

    // 0x1427583b4: mov rcx, qword ptr [rbp - 0x150]
    rcx = v8126;

    // 0x1427583bb: sub rcx, rax
    rcx = v10715;

    // 0x1427583be: sub rcx, rdi
    rcx = v10717;

    // 0x1427583c1: mov r10, rcx
    r10 = v10725;

    // 0x1427583d1: add rax, r8
    rax = v10681;

    // 0x1427583d4: add rax, rdi
    rax = v10745;

    // 0x1427583e8: add rdi, rcx
    rdi = v10763;

    // 0x1427583fd: add rax, qword ptr [rbp - 0x180]
    rax = t186;

    // 0x14275840c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3099;

    // 0x142758423: add rcx, rax
    rcx = v10820;

    // 0x14275843c: sub rsi, rdx
    rsi = v10475;

    // 0x142758449: add rcx, rsi
    rcx = v10861;

    // 0x142758450: sub rsi, rcx
    rsi = v10853;

    // 0x14275845d: add rdi, rsi
    rdi = v10883;

    // 0x142758464: sub rsi, rdi
    rsi = v10875;

    // 0x142758471: add r8, rsi
    r8 = v10905;

    // 0x142758478: sub rsi, r8
    rsi = v10897;

    // 0x142758485: add r9, rsi
    r9 = v10927;

    // 0x14275848c: sub rsi, r9
    rsi = v10919;

    // 0x142758499: add rsi, r11
    rsi = v10949;

    // 0x1427584a7: add rax, r10
    rax = v10808;

    // 0x1427584aa: add rax, rdx
    rax = v10971;

    // 0x1427584ad: add rax, rcx
    rax = v10979;

    // 0x1427584b0: add rax, rdi
    rax = v10987;

    // 0x1427584b3: add rax, r8
    rax = v10995;

    // 0x1427584b6: add rax, r9
    rax = v11003;

    // 0x1427584b9: add rax, rsi
    rax = v11011;

    // 0x1427584d4: pop rbp
    rbp = v2057;

    // 0x140448d3b: mov rsp, r12
    rsp = v9749;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9764;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8849;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9788;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9801;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9814;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9827;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9603;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9658;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9722;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9973;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10128;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10163;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t187;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10637;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003c5bf: mov r14, r8
    r14 = v11077;

    // 0x14003c5c2: mov rsi, rdx
    rsi = v11128;

    // 0x14003c5c5: mov r15, rcx
    r15 = v11071;

    // 0x14003c5d2: mov rdx, r9
    rdx = v11101;

    // 0x14003c5d9: mov rdi, rdx
    rdi = v11264;

    // 0x14003c5e0: mov rcx, rdx
    rcx = v11264;

    // 0x14003c5f4: xor rdi, rdx
    rdi = v11286;

    // 0x14003c5fb: xor rdi, r9
    rdi = v11302;

    // 0x14003c61d: xor rdx, rax
    rdx = v11334;

    // 0x14003c620: imul rdx, r15
    rdx = 0xa2a26577d6495520;

    // 0x14003c63c: xor rbp, r9
    rbp = v11353;

    // 0x14003c63f: xor rbp, rax
    rbp = v11355;

    // 0x14003c642: imul r12, rdi
    r12 = 0x0;

    // 0x14003c64d: sub rax, r12
    rax = v11373;

    // 0x14003c650: mov rcx, rbp
    rcx = v11362;

    // 0x14003c653: mov r8, rsi
    r8 = v11256;

    // 0x14003c656: call rax
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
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
    *(uint8_t*)0x7fff001fee77 = t195;
    *(uint8_t*)0x7fff001fee76 = t196;
    *(uint8_t*)0x7fff001fee75 = t197;
    *(uint8_t*)0x7fff001fee74 = t198;
    *(uint8_t*)0x7fff001fee73 = t199;
    *(uint8_t*)0x7fff001fee72 = t200;
    *(uint8_t*)0x7fff001fee71 = t201;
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
    *(uint8_t*)0x7fff001fee97 = t202;
    *(uint8_t*)0x7fff001fee96 = t203;
    *(uint8_t*)0x7fff001fee95 = t204;
    *(uint8_t*)0x7fff001fee94 = t205;
    *(uint8_t*)0x7fff001fee93 = t206;
    *(uint8_t*)0x7fff001fee92 = t207;
    *(uint8_t*)0x7fff001fee91 = t208;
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
    *(uint8_t*)0x7fff001feecf = t209;
    *(uint8_t*)0x7fff001feece = t210;
    *(uint8_t*)0x7fff001feecd = t211;
    *(uint8_t*)0x7fff001feecc = t212;
    *(uint8_t*)0x7fff001feecb = t213;
    *(uint8_t*)0x7fff001feeca = t214;
    *(uint8_t*)0x7fff001feec9 = t215;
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
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001fef2f = t223;
    *(uint8_t*)0x7fff001fef2e = t224;
    *(uint8_t*)0x7fff001fef2d = t225;
    *(uint8_t*)0x7fff001fef2c = t226;
    *(uint8_t*)0x7fff001fef2b = t227;
    *(uint8_t*)0x7fff001fef2a = t228;
    *(uint8_t*)0x7fff001fef29 = t229;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t230;
    *(uint8_t*)0x7fff001fef3e = t231;
    *(uint8_t*)0x7fff001fef3d = t232;
    *(uint8_t*)0x7fff001fef3c = t233;
    *(uint8_t*)0x7fff001fef3b = t234;
    *(uint8_t*)0x7fff001fef3a = t235;
    *(uint8_t*)0x7fff001fef39 = t236;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t237;
    *(uint8_t*)0x7fff001fef46 = t238;
    *(uint8_t*)0x7fff001fef45 = t239;
    *(uint8_t*)0x7fff001fef44 = t240;
    *(uint8_t*)0x7fff001fef43 = t241;
    *(uint8_t*)0x7fff001fef42 = t242;
    *(uint8_t*)0x7fff001fef41 = t243;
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
    *(uint8_t*)0x7fff001fef67 = t244;
    *(uint8_t*)0x7fff001fef66 = t245;
    *(uint8_t*)0x7fff001fef65 = t246;
    *(uint8_t*)0x7fff001fef64 = t247;
    *(uint8_t*)0x7fff001fef63 = t248;
    *(uint8_t*)0x7fff001fef62 = t249;
    *(uint8_t*)0x7fff001fef61 = t250;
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
    *(uint8_t*)0x7fff001fef97 = t251;
    *(uint8_t*)0x7fff001fef96 = t252;
    *(uint8_t*)0x7fff001fef95 = t253;
    *(uint8_t*)0x7fff001fef94 = t254;
    *(uint8_t*)0x7fff001fef93 = t255;
    *(uint8_t*)0x7fff001fef92 = t256;
    *(uint8_t*)0x7fff001fef91 = t257;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t258;
    *(uint8_t*)0x7fff001fef9e = t259;
    *(uint8_t*)0x7fff001fef9d = t260;
    *(uint8_t*)0x7fff001fef9c = t261;
    *(uint8_t*)0x7fff001fef9b = t262;
    *(uint8_t*)0x7fff001fef9a = t263;
    *(uint8_t*)0x7fff001fef99 = t264;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404125f9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401d8bc1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401d8bd2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142756a38: push rbp
    *(uint8_t*)0x7fff001fee37 = t244;
    *(uint8_t*)0x7fff001fee36 = t245;
    *(uint8_t*)0x7fff001fee35 = t246;
    *(uint8_t*)0x7fff001fee34 = t247;
    *(uint8_t*)0x7fff001fee33 = t248;
    *(uint8_t*)0x7fff001fee32 = t249;
    *(uint8_t*)0x7fff001fee31 = t250;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142756a52: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x400;

    // 0x142756a6b: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142756a70: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x400;

    // 0x142756a91: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142756ab6: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x142756ad1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xff42fad7d35aec9b;

    // 0x142756ad7: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2982;

    // 0x142756aea: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xff42fad7d35aec9c;

    // 0x142756b08: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x8c;
    *(uint8_t*)0x7fff001fecf6 = 0xaf;
    *(uint8_t*)0x7fff001fecf5 = 0x92;
    *(uint8_t*)0x7fff001fecf4 = 0xab;
    *(uint8_t*)0x7fff001fecf3 = 0x86;
    *(uint8_t*)0x7fff001fecf2 = 0x63;
    *(uint8_t*)0x7fff001fecf1 = 0x2b;
    *(uint64_t*)0x7fff001fecf0 = v3032;

    // 0x142756b14: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t272;
    *(uint8_t*)0x7fff001fedd6 = t273;
    *(uint8_t*)0x7fff001fedd5 = t274;
    *(uint8_t*)0x7fff001fedd4 = t275;
    *(uint8_t*)0x7fff001fedd3 = t276;
    *(uint8_t*)0x7fff001fedd2 = t277;
    *(uint8_t*)0x7fff001fedd1 = t278;
    *(uint64_t*)0x7fff001fedd0 = v3045;

    // 0x142756b1d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t279;
    *(uint8_t*)0x7fff001fecfe = t280;
    *(uint8_t*)0x7fff001fecfd = t281;
    *(uint8_t*)0x7fff001fecfc = t282;
    *(uint8_t*)0x7fff001fecfb = t283;
    *(uint8_t*)0x7fff001fecfa = t284;
    *(uint8_t*)0x7fff001fecf9 = t285;
    *(uint64_t*)0x7fff001fecf8 = v3058;

    // 0x142756b29: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t286;
    *(uint8_t*)0x7fff001fedf6 = t287;
    *(uint8_t*)0x7fff001fedf5 = t288;
    *(uint8_t*)0x7fff001fedf4 = t289;
    *(uint8_t*)0x7fff001fedf3 = t290;
    *(uint8_t*)0x7fff001fedf2 = t291;
    *(uint8_t*)0x7fff001fedf1 = t292;
    *(uint64_t*)0x7fff001fedf0 = v3071;

    // 0x142756b35: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t293;
    *(uint8_t*)0x7fff001fedbe = t294;
    *(uint8_t*)0x7fff001fedbd = t295;
    *(uint8_t*)0x7fff001fedbc = t296;
    *(uint8_t*)0x7fff001fedbb = t297;
    *(uint8_t*)0x7fff001fedba = t298;
    *(uint8_t*)0x7fff001fedb9 = t299;
    *(uint64_t*)0x7fff001fedb8 = v3084;

    // 0x142756b49: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3099;

    // 0x142756b58: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t300;
    *(uint8_t*)0x7fff001fedae = t301;
    *(uint8_t*)0x7fff001fedad = t302;
    *(uint8_t*)0x7fff001fedac = t303;
    *(uint8_t*)0x7fff001fedab = t304;
    *(uint8_t*)0x7fff001fedaa = t305;
    *(uint8_t*)0x7fff001feda9 = t306;
    *(uint64_t*)0x7fff001feda8 = v3112;

    // 0x142756b67: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3125;

    // 0x142756b76: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t307;
    *(uint8_t*)0x7fff001fed8e = t308;
    *(uint8_t*)0x7fff001fed8d = t309;
    *(uint8_t*)0x7fff001fed8c = t310;
    *(uint8_t*)0x7fff001fed8b = t311;
    *(uint8_t*)0x7fff001fed8a = t312;
    *(uint8_t*)0x7fff001fed89 = t313;
    *(uint64_t*)0x7fff001fed88 = v3138;

    // 0x142756b85: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t314;
    *(uint8_t*)0x7fff001fed7e = t315;
    *(uint8_t*)0x7fff001fed7d = t316;
    *(uint8_t*)0x7fff001fed7c = t317;
    *(uint8_t*)0x7fff001fed7b = t318;
    *(uint8_t*)0x7fff001fed7a = t319;
    *(uint8_t*)0x7fff001fed79 = t320;
    *(uint64_t*)0x7fff001fed78 = v3151;

    // 0x142756b94: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t321;
    *(uint8_t*)0x7fff001fed1e = t322;
    *(uint8_t*)0x7fff001fed1d = t323;
    *(uint8_t*)0x7fff001fed1c = t324;
    *(uint8_t*)0x7fff001fed1b = t325;
    *(uint8_t*)0x7fff001fed1a = t326;
    *(uint8_t*)0x7fff001fed19 = t327;
    *(uint64_t*)0x7fff001fed18 = v3164;

    // 0x142756ba3: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t328;
    *(uint8_t*)0x7fff001fed06 = t329;
    *(uint8_t*)0x7fff001fed05 = t330;
    *(uint8_t*)0x7fff001fed04 = t331;
    *(uint8_t*)0x7fff001fed03 = t332;
    *(uint8_t*)0x7fff001fed02 = t333;
    *(uint8_t*)0x7fff001fed01 = t334;
    *(uint64_t*)0x7fff001fed00 = v3177;

    // 0x142756bb2: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t335;
    *(uint8_t*)0x7fff001fed0e = t336;
    *(uint8_t*)0x7fff001fed0d = t337;
    *(uint8_t*)0x7fff001fed0c = t338;
    *(uint8_t*)0x7fff001fed0b = t339;
    *(uint8_t*)0x7fff001fed0a = t340;
    *(uint8_t*)0x7fff001fed09 = t341;
    *(uint64_t*)0x7fff001fed08 = v3190;

    // 0x142756bc1: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3203;

    // 0x142756bd0: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3216;

    // 0x142756bdf: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t342;
    *(uint8_t*)0x7fff001fed86 = t343;
    *(uint8_t*)0x7fff001fed85 = t344;
    *(uint8_t*)0x7fff001fed84 = t345;
    *(uint8_t*)0x7fff001fed83 = t346;
    *(uint8_t*)0x7fff001fed82 = t347;
    *(uint8_t*)0x7fff001fed81 = t348;
    *(uint64_t*)0x7fff001fed80 = v3229;

    // 0x142756c26: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint32_t*)0x7fff001ff090 = 0x0;

    // 0x142756c3b: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x400;

    // 0x142756c4f: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142756c76: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3428;

    // 0x142756cb1: mov dword ptr [rcx + rax], r12d
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint32_t*)0x7fff001ff094 = 0x0;

    // 0x142756cc2: cmp eax, 0xc
    *(bytes<0>*)<sym> = 0x400;

    // 0x142756ccb: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v2867;

    // 0x142756cdb: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142756cea: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2927;

    // 0x142756d02: movdqu xmm0, xmmword ptr [rcx + rax]
    *(bytes<0>*)<sym> = t349;

    // 0x142756d17: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3265;

    // 0x142756d42: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff24a = v1079;
    *(uint8_t*)0x7fff001ff249 = v1077;
    *(uint8_t*)0x7fff001ff248 = v1075;
    *(uint8_t*)0x7fff001ff247 = v1073;
    *(uint8_t*)0x7fff001ff246 = v1071;
    *(uint8_t*)0x7fff001ff245 = v1069;
    *(uint8_t*)0x7fff001ff244 = v1067;
    *(uint8_t*)0x7fff001ff243 = v1065;
    *(uint8_t*)0x7fff001ff242 = v1063;
    *(uint8_t*)0x7fff001ff241 = v1061;
    *(uint8_t*)0x7fff001ff240 = v1059;
    *(uint8_t*)0x7fff001ff23f = v1057;
    *(uint8_t*)0x7fff001ff23e = v1055;
    *(uint8_t*)0x7fff001ff23d = v1053;
    *(uint8_t*)0x7fff001ff23c = v1051;
    *(uint128_t*)0x7fff001ff23b = v3635;

    // 0x142756d59: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x400;

    // 0x142756d6d: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142756ddb: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x8a6f886afd676bb0;

    // 0x142756e08: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3908;

    // 0x142756e29: cmp dl, r8b
    *(bytes<0>*)<sym> = 0xff;

    // 0x142756e33: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xff;

    // 0x142756e5a: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142756e66: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142756e71: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142756e85: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x12;

    // 0x142756e9b: mov byte ptr [rdx + rcx], al
    *(uint8_t*)0x7fff001ff24b = 0x0;

    // 0x142756ee8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7e20fde2a800e81f;

    // 0x142756eee: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4340;

    // 0x142756f02: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7e20fde2a800e820;

    // 0x142756f37: mov qword ptr [rdx + r13], rcx
    *(uint8_t*)0x7fff001fec47 = t350;
    *(uint8_t*)0x7fff001fec46 = t351;
    *(uint8_t*)0x7fff001fec45 = t352;
    *(uint8_t*)0x7fff001fec44 = t353;
    *(uint8_t*)0x7fff001fec43 = t354;
    *(uint8_t*)0x7fff001fec42 = t355;
    *(uint8_t*)0x7fff001fec41 = t356;
    *(uint64_t*)0x7fff001fec40 = v4413;

    // 0x142756f60: mov qword ptr [rdx + r13], rcx
    *(uint8_t*)0x7fff001fec47 = t357;
    *(uint8_t*)0x7fff001fec46 = t358;
    *(uint8_t*)0x7fff001fec45 = t359;
    *(uint8_t*)0x7fff001fec44 = t360;
    *(uint8_t*)0x7fff001fec43 = t361;
    *(uint8_t*)0x7fff001fec42 = t362;
    *(uint8_t*)0x7fff001fec41 = t363;
    *(uint64_t*)0x7fff001fec40 = v4457;

    // 0x142756f8c: mov qword ptr [rdx + r13], rcx
    *(uint8_t*)0x7fff001fec47 = t364;
    *(uint8_t*)0x7fff001fec46 = t365;
    *(uint8_t*)0x7fff001fec45 = t366;
    *(uint8_t*)0x7fff001fec44 = t367;
    *(uint8_t*)0x7fff001fec43 = t368;
    *(uint8_t*)0x7fff001fec42 = t369;
    *(uint8_t*)0x7fff001fec41 = t370;
    *(uint64_t*)0x7fff001fec40 = v4501;

    // 0x142756fb1: mov qword ptr [rdx + r13], r9
    *(uint64_t*)0x7fff001fec40 = v2792;

    // 0x142756fb5: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x142756fe1: mov qword ptr [rdx + r13], rcx
    *(uint8_t*)0x7fff001fec47 = t371;
    *(uint8_t*)0x7fff001fec46 = t372;
    *(uint8_t*)0x7fff001fec45 = t373;
    *(uint8_t*)0x7fff001fec44 = t374;
    *(uint8_t*)0x7fff001fec43 = t375;
    *(uint8_t*)0x7fff001fec42 = t376;
    *(uint8_t*)0x7fff001fec41 = t377;
    *(uint64_t*)0x7fff001fec40 = v4598;

    // 0x14275700d: mov qword ptr [rdx + r13], rcx
    *(uint8_t*)0x7fff001fec47 = t378;
    *(uint8_t*)0x7fff001fec46 = t379;
    *(uint8_t*)0x7fff001fec45 = t380;
    *(uint8_t*)0x7fff001fec44 = t381;
    *(uint8_t*)0x7fff001fec43 = t382;
    *(uint8_t*)0x7fff001fec42 = t383;
    *(uint8_t*)0x7fff001fec41 = t384;
    *(uint64_t*)0x7fff001fec40 = v4642;

    // 0x142757032: mov qword ptr [rdx + r13], r14
    *(uint8_t*)0x7fff001fec47 = t385;
    *(uint8_t*)0x7fff001fec46 = t386;
    *(uint8_t*)0x7fff001fec45 = t387;
    *(uint8_t*)0x7fff001fec44 = t388;
    *(uint8_t*)0x7fff001fec43 = t389;
    *(uint8_t*)0x7fff001fec42 = t390;
    *(uint8_t*)0x7fff001fec41 = t391;
    *(uint64_t*)0x7fff001fec40 = v3857;

    // 0x14275705e: mov qword ptr [rdx + r13], rcx
    *(uint8_t*)0x7fff001fec47 = t392;
    *(uint8_t*)0x7fff001fec46 = t393;
    *(uint8_t*)0x7fff001fec45 = t394;
    *(uint8_t*)0x7fff001fec44 = t395;
    *(uint8_t*)0x7fff001fec43 = t396;
    *(uint8_t*)0x7fff001fec42 = t397;
    *(uint8_t*)0x7fff001fec41 = t398;
    *(uint64_t*)0x7fff001fec40 = v4728;

    // 0x142757087: mov qword ptr [rdx + r13], rcx
    *(uint8_t*)0x7fff001fec47 = t399;
    *(uint8_t*)0x7fff001fec46 = t400;
    *(uint8_t*)0x7fff001fec45 = t401;
    *(uint8_t*)0x7fff001fec44 = t402;
    *(uint8_t*)0x7fff001fec43 = t403;
    *(uint8_t*)0x7fff001fec42 = t404;
    *(uint8_t*)0x7fff001fec41 = t405;
    *(uint64_t*)0x7fff001fec40 = v4772;

    // 0x1427570c6: mov qword ptr [rax + r13], rdx
    *(uint8_t*)0x7fff001fec47 = 0xa1;
    *(uint8_t*)0x7fff001fec46 = 0xc9;
    *(uint8_t*)0x7fff001fec45 = 0xaa;
    *(uint8_t*)0x7fff001fec44 = 0x2c;
    *(uint8_t*)0x7fff001fec43 = 0x77;
    *(uint8_t*)0x7fff001fec42 = 0xc9;
    *(uint8_t*)0x7fff001fec41 = 0x89;
    *(uint64_t*)0x7fff001fec40 = v4815;

    // 0x1427570f1: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4289;

    // 0x142757116: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4907;

    // 0x142757136: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4370;

    // 0x142757147: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x5e;
    *(uint8_t*)0x7fff001fec7e = 0x4a;
    *(uint8_t*)0x7fff001fec7d = 0xca;
    *(uint8_t*)0x7fff001fec7c = 0x12;
    *(uint8_t*)0x7fff001fec7b = 0x58;
    *(uint8_t*)0x7fff001fec7a = 0xfb;
    *(uint8_t*)0x7fff001fec79 = 0x66;
    *(uint64_t*)0x7fff001fec78 = v5001;

    // 0x14275714e: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = v1039;
    *(uint8_t*)0x7fff001fec76 = v1037;
    *(uint8_t*)0x7fff001fec75 = v1035;
    *(uint8_t*)0x7fff001fec74 = v1033;
    *(uint8_t*)0x7fff001fec73 = v1031;
    *(uint8_t*)0x7fff001fec72 = v1029;
    *(uint8_t*)0x7fff001fec71 = v1027;
    *(uint64_t*)0x7fff001fec70 = v4321;

    // 0x14275716b: cmp r13d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x8;

    // 0x142757181: cmp edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142757195: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001ff253 = v1039;
    *(uint8_t*)0x7fff001ff252 = v1037;
    *(uint8_t*)0x7fff001ff251 = v1035;
    *(uint8_t*)0x7fff001ff250 = v1033;
    *(uint8_t*)0x7fff001ff24f = v1031;
    *(uint8_t*)0x7fff001ff24e = v1029;
    *(uint8_t*)0x7fff001ff24d = v1027;
    *(uint64_t*)0x7fff001ff24c = v5043;

    // 0x142757218: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v3097;

    // 0x142757222: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5269;

    // 0x142757229: movzx eax, byte ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t406;

    // 0x1427572ab: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5429;

    // 0x1427572d6: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t407;
    *(uint8_t*)0x7fff001fec86 = t408;
    *(uint8_t*)0x7fff001fec85 = t409;
    *(uint8_t*)0x7fff001fec84 = t410;
    *(uint8_t*)0x7fff001fec83 = t411;
    *(uint8_t*)0x7fff001fec82 = t412;
    *(uint8_t*)0x7fff001fec81 = t413;
    *(uint64_t*)0x7fff001fec80 = v5472;

    // 0x1427572e0: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = t414;
    *(uint8_t*)0x7fff001fee29 = t414;

    // 0x1427572f3: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t415;
    *(uint8_t*)0x7fff001fee06 = t416;
    *(uint8_t*)0x7fff001fee05 = t417;
    *(uint8_t*)0x7fff001fee04 = t418;
    *(uint8_t*)0x7fff001fee03 = t419;
    *(uint8_t*)0x7fff001fee02 = t420;
    *(uint8_t*)0x7fff001fee01 = t421;
    *(uint64_t*)0x7fff001fee00 = v5366;

    // 0x14275730f: mov r13d, dword ptr [rsi + r13]
    *(bytes<0>*)<sym> = t422;

    // 0x142757313: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = t423;
    *(uint8_t*)0x7fff001feca6 = t424;
    *(uint8_t*)0x7fff001feca5 = t425;
    *(uint8_t*)0x7fff001feca4 = t426;
    *(uint8_t*)0x7fff001feca3 = v1047;
    *(uint8_t*)0x7fff001feca2 = v1045;
    *(uint8_t*)0x7fff001feca1 = v1043;
    *(uint64_t*)0x7fff001feca0 = v5550;

    // 0x142757331: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t427;
    *(uint8_t*)0x7fff001fec8e = t428;
    *(uint8_t*)0x7fff001fec8d = t429;
    *(uint8_t*)0x7fff001fec8c = t430;
    *(uint8_t*)0x7fff001fec8b = t431;
    *(uint8_t*)0x7fff001fec8a = t432;
    *(uint8_t*)0x7fff001fec89 = t433;
    *(uint64_t*)0x7fff001fec88 = v5583;

    // 0x14275736c: mov dword ptr [rcx + r8], r13d
    *(uint8_t*)0x7fff001ff257 = v1047;
    *(uint8_t*)0x7fff001ff256 = v1045;
    *(uint8_t*)0x7fff001ff255 = v1043;
    *(uint8_t*)0x7fff001ff254 = v1041;
    *(uint32_t*)0x7fff001ff254 = v5549;

    // 0x142757377: mov ecx, r14d
    *(bytes<0>*)<sym> = t434;

    // 0x14275738f: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t435;
    *(uint8_t*)0x7fff001fec96 = t436;
    *(uint8_t*)0x7fff001fec95 = t437;
    *(uint8_t*)0x7fff001fec94 = t438;
    *(uint8_t*)0x7fff001fec93 = t439;
    *(uint8_t*)0x7fff001fec92 = t440;
    *(uint8_t*)0x7fff001fec91 = t441;
    *(uint64_t*)0x7fff001fec90 = v5686;

    // 0x14275739e: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t442;
    *(uint32_t*)0x7fff001fed5c = t443;

    // 0x1427573a4: movzx r14d, cl
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x1427573a8: and r14d, edx
    *(bytes<0>*)<sym> = t446;

    // 0x1427574aa: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x69;
    *(uint8_t*)0x7fff001fecbe = 0xbc;
    *(uint8_t*)0x7fff001fecbd = 0x2c;
    *(uint8_t*)0x7fff001fecbc = 0xac;
    *(uint8_t*)0x7fff001fecbb = 0x72;
    *(uint8_t*)0x7fff001fecba = 0x1c;
    *(uint8_t*)0x7fff001fecb9 = 0xb7;
    *(uint64_t*)0x7fff001fecb8 = v6035;

    // 0x14275754c: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x3;
    *(uint8_t*)0x7fff001fecc9 = 0xc5;
    *(uint64_t*)0x7fff001fecc8 = v6205;

    // 0x142757654: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1930ee88f02ff946;

    // 0x142757666: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa1;
    *(uint8_t*)0x7fff001fed46 = 0xc9;
    *(uint8_t*)0x7fff001fed45 = 0xaa;
    *(uint8_t*)0x7fff001fed44 = 0x2c;
    *(uint8_t*)0x7fff001fed43 = 0x77;
    *(uint8_t*)0x7fff001fed42 = 0xc9;
    *(uint8_t*)0x7fff001fed41 = 0x89;
    *(uint64_t*)0x7fff001fed40 = v6532;

    // 0x1427576a8: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6591;

    // 0x1427576c9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6637;

    // 0x14275774c: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6797;

    // 0x142757767: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf60de65e999f2a43;

    // 0x14275776e: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6845;

    // 0x142757778: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1427577b9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd95691c885111c57;

    // 0x1427577c0: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6946;

    // 0x1427577ce: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1427577e1: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6589;

    // 0x14275781c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9b03db905fa84954;

    // 0x142757823: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7077;

    // 0x142757831: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x142757866: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x76;
    *(uint8_t*)0x7fff001fecae = 0xb1;
    *(uint8_t*)0x7fff001fecad = 0xc6;
    *(uint8_t*)0x7fff001fecac = 0xe5;
    *(uint8_t*)0x7fff001fecab = 0x22;
    *(uint8_t*)0x7fff001fecaa = 0x46;
    *(uint8_t*)0x7fff001feca9 = 0xd7;
    *(uint64_t*)0x7fff001feca8 = v7152;

    // 0x14275788c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7200;

    // 0x1427578fc: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x44;
    *(uint8_t*)0x7fff001fed4e = 0x96;
    *(uint8_t*)0x7fff001fed4d = 0x25;
    *(uint8_t*)0x7fff001fed4c = 0x5e;
    *(uint8_t*)0x7fff001fed4b = 0xfd;
    *(uint8_t*)0x7fff001fed4a = 0xf3;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v6633;

    // 0x142757920: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7372;

    // 0x142757935: cmp rdi, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x14275793c: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t448;
    *(uint8_t*)0x7fff001fee2c = t448;

    // 0x142757979: cmp r10, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x142757980: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t450;
    *(uint8_t*)0x7fff001fee2d = t450;

    // 0x1427579bd: cmp r10, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x1427579c3: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t452;
    *(uint8_t*)0x7fff001fee2e = t452;

    // 0x1427579f5: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t453;
    *(uint8_t*)0x7fff001fecb6 = t454;
    *(uint8_t*)0x7fff001fecb5 = t455;
    *(uint8_t*)0x7fff001fecb4 = t456;
    *(uint8_t*)0x7fff001fecb3 = t457;
    *(uint8_t*)0x7fff001fecb2 = t458;
    *(uint8_t*)0x7fff001fecb1 = t459;
    *(uint64_t*)0x7fff001fecb0 = v7611;

    // 0x142757a05: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v7385;

    // 0x142757a7e: movzx ecx, r15b
    *(bytes<0>*)<sym> = t460;
    *(bytes<0>*)<sym> = t461;

    // 0x142757a85: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7792;

    // 0x142757ab1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7845;

    // 0x142757ac9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6cb4cc260dd898a5;

    // 0x142757ad0: mov dword ptr [rbp - 0xc8], r14d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142757b13: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb5c4e000fa2b9501;

    // 0x142757b19: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142757b5f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf89bbe3f5812cf36;

    // 0x142757b68: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x142757ba0: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x6c;
    *(uint8_t*)0x7fff001fece6 = 0x90;
    *(uint8_t*)0x7fff001fece5 = 0xc9;
    *(uint8_t*)0x7fff001fece4 = 0x76;
    *(uint8_t*)0x7fff001fece3 = 0x8d;
    *(uint8_t*)0x7fff001fece2 = 0x4f;
    *(uint8_t*)0x7fff001fece1 = 0x30;
    *(uint64_t*)0x7fff001fece0 = v8126;

    // 0x142757bdb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8206;

    // 0x142757bf2: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x57;
    *(uint8_t*)0x7fff001fedee = 0x57;
    *(uint8_t*)0x7fff001feded = 0xc6;
    *(uint8_t*)0x7fff001fedec = 0xa6;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0xd5;
    *(uint8_t*)0x7fff001fede9 = 0x2f;
    *(uint64_t*)0x7fff001fede8 = v8240;

    // 0x142757c73: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8411;

    // 0x142757ca3: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x1;
    *(uint64_t*)0x7fff001fece8 = v8491;

    // 0x142757cbe: cmp esi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x21e;

    // 0x142757cd1: cmp ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142757d55: and eax, 0x162e9a9
    *(bytes<0>*)<sym> = t462;

    // 0x142757d5a: cmp r15, rbx
    *(bytes<0>*)<sym> = t463;

    // 0x142757d5d: adc edx, 0
    *(bytes<0>*)<sym> = t464;

    // 0x142757d63: cmp r15, rdi
    *(bytes<0>*)<sym> = t465;

    // 0x142757d66: sbb edx, eax
    *(bytes<0>*)<sym> = t466;

    // 0x142757d68: add edx, 0xb174d4
    *(bytes<0>*)<sym> = t467;

    // 0x142757d75: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t468;
    *(uint8_t*)0x7fff001fede6 = t469;
    *(uint8_t*)0x7fff001fede5 = t470;
    *(uint8_t*)0x7fff001fede4 = t471;
    *(uint8_t*)0x7fff001fede3 = t472;
    *(uint8_t*)0x7fff001fede2 = t473;
    *(uint8_t*)0x7fff001fede1 = t474;
    *(uint64_t*)0x7fff001fede0 = v8769;

    // 0x142757db8: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8870;

    // 0x142757df1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v8941;

    // 0x142757e13: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8979;

    // 0x142757e45: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8400;

    // 0x142757e5c: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t475;
    *(uint8_t*)0x7fff001fedf6 = t476;
    *(uint8_t*)0x7fff001fedf5 = t477;
    *(uint8_t*)0x7fff001fedf4 = t478;
    *(uint8_t*)0x7fff001fedf3 = t479;
    *(uint8_t*)0x7fff001fedf2 = t480;
    *(uint8_t*)0x7fff001fedf1 = t481;
    *(uint64_t*)0x7fff001fedf0 = v9095;

    // 0x142757e9b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9157;

    // 0x142757ea9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t482;
    *(uint8_t*)0x7fff001fedbe = t483;
    *(uint8_t*)0x7fff001fedbd = t484;
    *(uint8_t*)0x7fff001fedbc = t485;
    *(uint8_t*)0x7fff001fedbb = t486;
    *(uint8_t*)0x7fff001fedba = t487;
    *(uint8_t*)0x7fff001fedb9 = t488;
    *(uint64_t*)0x7fff001fedb8 = v9179;

    // 0x142757eef: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xffffffec77c98904;

    // 0x142757efb: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x142757f19: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v9301;

    // 0x142757f4c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9391;

    // 0x142758090: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x57;
    *(uint8_t*)0x7fff001fee46 = 0x57;
    *(uint8_t*)0x7fff001fee45 = 0xc6;
    *(uint8_t*)0x7fff001fee44 = 0xa6;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0xd5;
    *(uint8_t*)0x7fff001fee41 = 0x2f;
    *(uint64_t*)0x7fff001fee40 = v9751;

    // 0x14275809b: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x1;
    *(uint64_t*)0x7fff001fee48 = v9764;

    // 0x1427580a0: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x6;
    *(uint64_t*)0x7fff001fee70 = v8849;

    // 0x1427580a9: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9788;

    // 0x1427580b2: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t489;
    *(uint8_t*)0x7fff001fee96 = t490;
    *(uint8_t*)0x7fff001fee95 = t491;
    *(uint8_t*)0x7fff001fee94 = t492;
    *(uint8_t*)0x7fff001fee93 = t493;
    *(uint8_t*)0x7fff001fee92 = t494;
    *(uint8_t*)0x7fff001fee91 = t495;
    *(uint64_t*)0x7fff001fee90 = v9801;

    // 0x1427580bb: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t496;
    *(uint8_t*)0x7fff001feece = t497;
    *(uint8_t*)0x7fff001feecd = t498;
    *(uint8_t*)0x7fff001feecc = t499;
    *(uint8_t*)0x7fff001feecb = t500;
    *(uint8_t*)0x7fff001feeca = t501;
    *(uint8_t*)0x7fff001feec9 = t502;
    *(uint64_t*)0x7fff001feec8 = v9814;

    // 0x1427580ca: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9827;

    // 0x1427580d2: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t503;
    *(uint8_t*)0x7fff001fef36 = t504;
    *(uint8_t*)0x7fff001fef35 = t505;
    *(uint8_t*)0x7fff001fef34 = t506;
    *(uint8_t*)0x7fff001fef33 = v1047;
    *(uint8_t*)0x7fff001fef32 = v1045;
    *(uint8_t*)0x7fff001fef31 = v1043;
    *(uint64_t*)0x7fff001fef30 = v9603;

    // 0x1427580da: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t507;
    *(uint8_t*)0x7fff001fef3e = t508;
    *(uint8_t*)0x7fff001fef3d = t509;
    *(uint8_t*)0x7fff001fef3c = t510;
    *(uint8_t*)0x7fff001fef3b = t511;
    *(uint8_t*)0x7fff001fef3a = t512;
    *(uint8_t*)0x7fff001fef39 = t513;
    *(uint64_t*)0x7fff001fef38 = v9658;

    // 0x1427580e2: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t514;
    *(uint8_t*)0x7fff001fef46 = t515;
    *(uint8_t*)0x7fff001fef45 = t516;
    *(uint8_t*)0x7fff001fef44 = t517;
    *(uint8_t*)0x7fff001fef43 = t518;
    *(uint8_t*)0x7fff001fef42 = t519;
    *(uint8_t*)0x7fff001fef41 = t520;
    *(uint64_t*)0x7fff001fef40 = v9722;

    // 0x1427580f0: movzx eax, al
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x1427580f7: and ecx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x1427580fc: and eax, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x142758136: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t525;
    *(uint8_t*)0x7fff001fef66 = t526;
    *(uint8_t*)0x7fff001fef65 = t527;
    *(uint8_t*)0x7fff001fef64 = t528;
    *(uint8_t*)0x7fff001fef63 = t529;
    *(uint8_t*)0x7fff001fef62 = t530;
    *(uint8_t*)0x7fff001fef61 = t531;
    *(uint64_t*)0x7fff001fef60 = v9973;

    // 0x1427581c7: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t532;
    *(uint8_t*)0x7fff001fef96 = t533;
    *(uint8_t*)0x7fff001fef95 = t534;
    *(uint8_t*)0x7fff001fef94 = t535;
    *(uint8_t*)0x7fff001fef93 = t536;
    *(uint8_t*)0x7fff001fef92 = t537;
    *(uint8_t*)0x7fff001fef91 = t538;
    *(uint64_t*)0x7fff001fef90 = v10128;

    // 0x1427581e8: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t539;
    *(uint8_t*)0x7fff001fef9e = t540;
    *(uint8_t*)0x7fff001fef9d = t541;
    *(uint8_t*)0x7fff001fef9c = t542;
    *(uint8_t*)0x7fff001fef9b = t543;
    *(uint8_t*)0x7fff001fef9a = t544;
    *(uint8_t*)0x7fff001fef99 = t545;
    *(uint64_t*)0x7fff001fef98 = v10163;

    // 0x1427581f0: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t546;

    // 0x142758230: mov eax, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t443;

    // 0x14275823c: movzx ecx, al
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x142758279: movzx edx, dl
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x1427582a1: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = v1063;
    *(uint8_t*)0x7fff001fefa6 = v1061;
    *(uint8_t*)0x7fff001fefa5 = v1059;
    *(uint8_t*)0x7fff001fefa4 = v1057;
    *(uint8_t*)0x7fff001fefa3 = v1055;
    *(uint8_t*)0x7fff001fefa2 = v1053;
    *(uint8_t*)0x7fff001fefa1 = v1051;
    *(uint64_t*)0x7fff001fefa0 = v10396;

    // 0x1427582a9: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t551;
    *(uint8_t*)0x7fff001fefae = t552;
    *(uint8_t*)0x7fff001fefad = t553;
    *(uint8_t*)0x7fff001fefac = t554;
    *(uint8_t*)0x7fff001fefab = t555;
    *(uint8_t*)0x7fff001fefaa = t556;
    *(uint8_t*)0x7fff001fefa9 = t557;
    *(uint64_t*)0x7fff001fefa8 = v10404;

    // 0x142758364: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v10637;

    // 0x1427583eb: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v10775;

    // 0x142758426: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10828;

    // 0x140448d3e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x8d;
    *(uint64_t*)0x7fff001fee38 = 0x140448d43;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t558;

    // 0x140448d4b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x8d;
    *(uint64_t*)0x7fff001feff8 = 0x140448d4f;

    // 0x14003c5af: push r15
    *(uint8_t*)0x7fff001feff7 = t559;
    *(uint8_t*)0x7fff001feff6 = t560;
    *(uint8_t*)0x7fff001feff5 = t561;
    *(uint8_t*)0x7fff001feff4 = t562;
    *(uint8_t*)0x7fff001feff3 = t563;
    *(uint8_t*)0x7fff001feff2 = t564;
    *(uint8_t*)0x7fff001feff1 = t565;
    *(uint64_t*)0x7fff001feff0 = v11107;

    // 0x14003c5b1: push r14
    *(uint8_t*)0x7fff001fefef = t566;
    *(uint8_t*)0x7fff001fefee = t567;
    *(uint8_t*)0x7fff001fefed = t568;
    *(uint8_t*)0x7fff001fefec = t569;
    *(uint8_t*)0x7fff001fefeb = t570;
    *(uint8_t*)0x7fff001fefea = t571;
    *(uint8_t*)0x7fff001fefe9 = t572;
    *(uint64_t*)0x7fff001fefe8 = v11083;

    // 0x14003c5b3: push r13
    *(uint8_t*)0x7fff001fefe7 = t573;
    *(uint8_t*)0x7fff001fefe6 = t574;
    *(uint8_t*)0x7fff001fefe5 = t575;
    *(uint8_t*)0x7fff001fefe4 = t576;
    *(uint8_t*)0x7fff001fefe3 = t577;
    *(uint8_t*)0x7fff001fefe2 = t578;
    *(uint8_t*)0x7fff001fefe1 = t579;
    *(uint64_t*)0x7fff001fefe0 = v11105;

    // 0x14003c5b5: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11081;

    // 0x14003c5b7: push rsi
    *(uint8_t*)0x7fff001fefd7 = t580;
    *(uint8_t*)0x7fff001fefd6 = t581;
    *(uint8_t*)0x7fff001fefd5 = t582;
    *(uint8_t*)0x7fff001fefd4 = t583;
    *(uint8_t*)0x7fff001fefd3 = t584;
    *(uint8_t*)0x7fff001fefd2 = t585;
    *(uint8_t*)0x7fff001fefd1 = t586;
    *(uint64_t*)0x7fff001fefd0 = v11091;

    // 0x14003c5b8: push rdi
    *(uint8_t*)0x7fff001fefcf = t587;
    *(uint8_t*)0x7fff001fefce = t588;
    *(uint8_t*)0x7fff001fefcd = t589;
    *(uint8_t*)0x7fff001fefcc = t590;
    *(uint8_t*)0x7fff001fefcb = t591;
    *(uint8_t*)0x7fff001fefca = t592;
    *(uint8_t*)0x7fff001fefc9 = t593;
    *(uint64_t*)0x7fff001fefc8 = v11123;

    // 0x14003c5b9: push rbp
    *(uint8_t*)0x7fff001fefc7 = t594;
    *(uint8_t*)0x7fff001fefc6 = t595;
    *(uint8_t*)0x7fff001fefc5 = t596;
    *(uint8_t*)0x7fff001fefc4 = t597;
    *(uint8_t*)0x7fff001fefc3 = t598;
    *(uint8_t*)0x7fff001fefc2 = t599;
    *(uint8_t*)0x7fff001fefc1 = t600;
    *(uint64_t*)0x7fff001fefc0 = v11113;

    // 0x14003c5ba: push rbx
    *(uint8_t*)0x7fff001fefbf = t601;
    *(uint8_t*)0x7fff001fefbe = t602;
    *(uint8_t*)0x7fff001fefbd = t603;
    *(uint8_t*)0x7fff001fefbc = t604;
    *(uint8_t*)0x7fff001fefbb = t605;
    *(uint8_t*)0x7fff001fefba = t606;
    *(uint8_t*)0x7fff001fefb9 = t607;
    *(uint64_t*)0x7fff001fefb8 = v11121;

    // 0x14003c600: mov byte ptr [rsi], al
    *(uint8_t*)0x7fff001ff048 = 0x0;

    // 0x14003c602: mov byte ptr [rsi + 0x1f], al
    *(uint8_t*)0x7fff001ff067 = 0x0;

    // 0x14003c656: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0xc6;
    *(uint64_t*)0x7fff001fef38 = 0x14003c658;

    // 0x18019e1e3c56dcb7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = 0x86;
```
