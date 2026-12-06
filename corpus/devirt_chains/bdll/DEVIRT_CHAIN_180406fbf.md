# Devirtualized pseudocode — chain bdll_180406fbf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180406fbf` |
| seed | `0x2b3ea848112910d7` |
| insns_emulated | `3911` |
| expected_insns | `1175` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed3948980` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1151 |
| raw mem_writes | 6696 |
| stmts after lifting | 2713 |
| constant-only writes before fold | 1300 |
| constant-only writes after fold  | 1300 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 738 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x8a4e753cbffe7114
   r13 = 0x90ee114c7adda13d
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed3948982
```

## CSE common sub-expressions

```
    t1 = (v2882 ^ v2880)
    t2 = (v2884 * v2880)
    t3 = (v2895 >> 0x3c)
    t4 = (v2904 >> 0x20)
    t5 = (v2906 >> (zext<64>(extract<7:0>(v2897)) & 0x3f))
    t6 = (v2913 ^ v2891)
    t7 = (v2929 ^ v2927)
    t8 = (v2931 * v2927)
    t9 = (v2942 >> 0x3c)
   t10 = (v2951 >> 0x20)
   t11 = (v2953 >> (zext<64>(extract<7:0>(v2944)) & 0x3f))
   t12 = (v2920 * v2880)
   t13 = (v2960 ^ v2938)
   t14 = (v2971 * v2927)
   t15 = (v2978 ^ v2967)
   t16 = (v2991 ^ v2989)
   t17 = (v2993 * v2989)
   t18 = (v3004 >> 0x3c)
   t19 = (v3013 >> 0x20)
   t20 = (v3015 >> (zext<64>(extract<7:0>(v3006)) & 0x3f))
   t21 = (v3022 ^ v3000)
   t22 = (v3029 * v2989)
   t23 = (v3036 ^ v2967)
   t24 = (v3049 ^ v3047)
   t25 = (v3064 * v3047)
   t26 = (v3075 >> 0x3c)
   t27 = (v3084 >> 0x20)
   t28 = (v3086 >> (zext<64>(extract<7:0>(v3077)) & 0x3f))
   t29 = (v3093 ^ v3071)
   t30 = (v3100 * v3047)
   t31 = (v3107 ^ v2967)
   t32 = concat(0x0, ((v3140 == 0) ? 0x1 : 0x0))
   t33 = concat(0x0, ((v3140 == 1) ? 0x1 : 0x0))
   t34 = (v3159 ^ v3040)
   t35 = concat(0x0, ((v3173 == 0) ? 0x1 : 0x0))
   t36 = (v3188 ^ v2982)
   t37 = concat(0x0, ((v3202 == 0) ? 0x1 : 0x0))
   t38 = (v3197 | v3168)
   t39 = concat(0x0, ((v3229 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3233)
   t41 = (v3275 >> 0x15)
   t42 = (v3297 ^ v3295)
   t43 = (v3299 * v3295)
   t44 = (v3310 >> 0x3c)
   t45 = (v3319 >> 0x20)
   t46 = (v3321 >> (zext<64>(extract<7:0>(v3312)) & 0x3f))
   t47 = (v3328 ^ v3306)
   t48 = (v3345 * v3295)
   t49 = (v3352 ^ v2967)
   t50 = (v3417 + v3398)
   t51 = (v3449 * v3288)
   t52 = (v3477 * v3462)
   t53 = (v3479 - v3288)
   t54 = (v3502 + v3483)
   t55 = (v3527 + v3363)
   t56 = (v3529 * v3234)
   t57 = (v3580 ^ v3578)
   t58 = (v3584 * v3578)
   t59 = (v3595 >> 0x3c)
   t60 = (v3604 >> 0x20)
   t61 = (v3606 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
   t62 = (v3613 ^ v3591)
   t63 = (v3629 ^ v3627)
   t64 = (v3631 * v3627)
   t65 = (v3642 >> 0x3c)
   t66 = (v3651 >> 0x20)
   t67 = (v3653 >> (zext<64>(extract<7:0>(v3644)) & 0x3f))
   t68 = (v3620 * v3578)
   t69 = (v3660 ^ v3638)
   t70 = (v3671 * v3627)
   t71 = (v3667 ^ v3678)
   t72 = (v3691 ^ v3689)
   t73 = (v3693 * v3689)
   t74 = (v3704 >> 0x3c)
   t75 = (v3713 >> 0x20)
   t76 = (v3715 >> (zext<64>(extract<7:0>(v3706)) & 0x3f))
   t77 = (v3729 ^ v3682)
   t78 = (v3722 ^ v3700)
   t79 = (v3751 * v3689)
   t80 = (v3758 ^ v3678)
   t81 = (v3769 ^ v3762)
   t82 = (v3809 - v3537)
   t83 = (v3823 | v3771)
   t84 = concat(extract<63:8>(v3771), ((v3830 == 1) ? 0x1 : 0x0))
   t85 = (v3836 ^ v3834)
   t86 = (v3851 * v3834)
   t87 = (v3862 >> 0x3c)
   t88 = (v3873 >> 0x20)
   t89 = (v3875 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
   t90 = (v3882 ^ v3858)
   t91 = (v3889 * v3834)
   t92 = concat(0x0, (0x1 & ((v3830 == 1) ? 0x1 : 0x0)))
   t93 = (v3896 ^ v3678)
   t94 = (v3914 ^ v3907)
   t95 = concat(0x0, ((v3928 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v3946)
   t97 = (v3951 ^ v3949)
   t98 = (v3953 * v3949)
   t99 = (v3964 >> 0x3c)
  t100 = (v3973 >> 0x20)
  t101 = (v3975 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
  t102 = zext<?>(v3989)
  t103 = (v3982 ^ v3960)
  t104 = (v4008 * v3949)
  t105 = (v4015 ^ v3678)
  t106 = (v3819 + v3537)
  t107 = (v4045 - v4037)
  t108 = (v4055 + v4047)
  t109 = (v4057 * v3990)
  t110 = concat(extract<63:8>(v3960), 0x1)
  t111 = (v4065 + v4037)
  t112 = (v4298 - v4081)
  t113 = zext<?>(v4537)
  t114 = (v4667 - v4081)
  t115 = (v4669 - v4325)
  t116 = (v4696 + v4688)
  t117 = (v4081 + v4325)
  t118 = (v4742 - v4734)
  t119 = (v4777 - v4769)
  t120 = (v4081 + v4433)
  t121 = (v5886 + v4325)
  t122 = (v5918 + v5910)
  t123 = (v5964 | v3731)
  t124 = (v5966 | v3771)
  t125 = concat(extract<63:8>(v5986), ((v5991 == 0) ? 0x1 : 0x0))
  t126 = concat(extract<63:8>(v5986), (((v5991 == 0) ? 0x1 : 0x0) & 0x1a))
  t127 = zext<?>(v6048)
  t128 = (v6049 | v6029)
  t129 = (v6069 * v3419)
  t130 = zext<?>(v6082)
  t131 = zext<?>(v6087)
  t132 = zext<?>(v6095)
  t133 = zext<?>(v6102)
  t134 = (v6076 + v6113)
  t135 = zext<?>(v6142)
  t136 = zext<?>(v6145)
  t137 = zext<?>(v6153)
  t138 = zext<?>(v6161)
  t139 = (v6169 >> 0x1b)
  t140 = zext<?>(v6180)
  t141 = zext<?>(v6183)
  t142 = (v6191 >> 0x1b)
  t143 = zext<?>(v6202)
  t144 = zext<?>(v6205)
  t145 = concat(0x0, (((~(v6222) & ~(v6226)) == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, (((~(v6239) & ~(v6243)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6247)
  t148 = zext<?>(v6258)
  t149 = zext<?>(v6266)
  t150 = zext<?>(v6275)
  t151 = zext<?>(v6284)
  t152 = (v6276 << 0x1b)
  t153 = (v6162 | v6292)
  t154 = (v6171 >> 0x36)
  t155 = (v6313 >> 0x36)
  t156 = zext<?>(v6322)
  t157 = zext<?>(v6325)
  t158 = concat(0x0, (((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v6350)
  t160 = concat(0x0, ((v6371 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6375)
  t162 = zext<?>(v6383)
  t163 = concat(0x0, (((~(v6400) & ~(v6404)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v6408)
  t165 = zext<?>(v6417)
  t166 = concat(0x0, ((v6438 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v6442)
  t168 = zext<?>(v6450)
  t169 = zext<?>(v6458)
  t170 = zext<?>(v6467)
  t171 = zext<?>(v6476)
  t172 = zext<?>(v6485)
  t173 = (v6494 & v6299)
  t174 = (v6486 << 0x36)
  t175 = (v6496 | v6503)
  t176 = (v6517 * v6519)
  t177 = (v6525 * v6521)
  t178 = (v6527 + v6510)
  t179 = (v6565 | v3791)
  t180 = (v6574 * v6576)
  t181 = (v6582 * v6531)
  t182 = (v6584 - v6552)
  t183 = (v6578 + v6588)
  t184 = (v6596 * v6567)
  t185 = (v6544 + v6604)
  t186 = (v6588 - v6604)
  t187 = (v6635 + v6616)
  t188 = (v6608 + v6645)
  t189 = (v6616 - v6645)
  t190 = concat(extract<63:8>(v6299), 0x1)
  t191 = (v6899 + v6657)
  t192 = (v6890 + v6657)
  t193 = (v6966 + v6968)
  t194 = (v6970 * v6567)
  t195 = (v6976 + v6966)
  t196 = (v6978 - v6972)
  t197 = (v6998 - v6972)
  t198 = (v7000 - v6994)
  t199 = (v7022 * v3462)
  t200 = (v7024 + v3288)
  t201 = (v7028 + v6972)
  t202 = (v6966 + v7048)
  t203 = (v7055 - v6972)
  t204 = (v7036 + v6994)
  t205 = (v7074 - v6994)
  t206 = (v7108 + v7116)
  t207 = (v6519 * v7151)
  t208 = (v7157 * v7153)
  t209 = (v7163 * v7153)
  t210 = (v7165 - v7151)
  t211 = (v7159 + v7151)
  t212 = (v7185 * v6968)
  t213 = (v7169 + v6968)
  t214 = (v7191 * v6567)
  t215 = (v7197 ^ v3582)
  t216 = (v7206 * v7199)
  t217 = (v7199 + v7169)
  t218 = (v7212 - v7193)
  t219 = (v7208 + v7169)
  t220 = (v7228 - v7193)
  t221 = (v7187 + v7169)
  t222 = (v7244 - v7193)
  t223 = (v7169 + v7048)
  t224 = (v7260 - v7193)
  t225 = (v7177 + v7193)
  t226 = (v7236 - v7284)
  t227 = (v7252 - v7284)
  t228 = (v7268 - v7284)
  t229 = (v7276 + v7284)
  t230 = (v7354 + v7370)
  t231 = (v7403 | v3142)
  t232 = (v7412 | v7405)
  t233 = (v7440 - v7448)
  t234 = (v7458 + v7450)
  t235 = (v7460 * v6567)
  t236 = (v7468 + v7448)
  t237 = (v7491 - v7472)
  t238 = (v7501 + v7493)
  t239 = (v7513 * v7515)
  t240 = (v7613 + v7517)
  t241 = (v7615 * v6567)
  t242 = (v7517 - v7623)
  t243 = (v7646 + v7638)
  t244 = (v7515 * v7714)
  t245 = (v7638 - v7656)
  t246 = (v7714 + v7720)
  t247 = (v7751 | v7525)
  t248 = (v7775 | v7758)
  t249 = (v7891 * v7893)
  t250 = (v7895 + v7899)
  t251 = (v7909 - v7899)
  t252 = (v7919 * v7893)
  t253 = (v7921 + v7911)
  t254 = (v7933 | v6567)
  t255 = (v7925 * v7942)
  t256 = (v7962 + v7901)
  t257 = (v7985 - v7987)
  t258 = (v7989 * v7758)
  t259 = (v7997 + v7987)
  t260 = (v8048 - v8001)
  t261 = (v8060 + v8052)
  t262 = (v8011 - v8001)
  t263 = (v8070 + v8044)
  t264 = (v8106 + v8098)
  t265 = (v8141 + v3582)
  t266 = (v8143 * v6051)
  t267 = (v8189 - v8151)
  t268 = (v8205 + v8197)
  t269 = (v8151 + v6113)
  t270 = (v8250 * v8258)
  t271 = (v8283 * v8285)
  t272 = (v8287 + v8291)
  t273 = (v8301 - v8291)
  t274 = (v8311 * v8285)
  t275 = (v8313 + v8303)
  t276 = (v8317 * v8258)
  t277 = (v8325 + v8293)
  t278 = (v8481 - v8477)
  t279 = (v8477 + v8508)
  t280 = (v7716 + v8529)
  t281 = (v8529 - v8510)
  t282 = (v8547 + v8501)
  t283 = (v8585 + v8577)
  t284 = (v8595 + v4019)
  t285 = (v8597 * v3990)
  t286 = (v8619 + v8611)
  t287 = (v8643 + v8635)
  t288 = (v8657 - v8605)
  t289 = (v8735 + v8727)
  t290 = (v8531 + v8605)
  t291 = (v8772 + v8764)
  t292 = (v8539 + v7623)
  t293 = (v8801 + v7656)
  t294 = (v8833 + v5945)
  t295 = (v8849 + v8841)
  t296 = (v9085 * v9083)
  t297 = (v9091 >> 0x20)
  t298 = (v9100 >> 0x3c)
  t299 = (v9093 >> (zext<64>(extract<7:0>(v9102)) & 0x3f))
  t300 = (v9109 ^ v9087)
  t301 = (v9120 * v9083)
  t302 = (v9129 ^ v9067)
  t303 = (v9159 * v9081)
  t304 = -(v9161)
  t305 = (v9188 * v9133)
  t306 = -(v9190)
  t307 = (v9206 * v9133)
  t308 = -(v9208)
  t309 = (v9235 * v9079)
  t310 = -(v9237)
  t311 = (v9127 * v9133)
  t312 = (v9118 ^ v9067)
  t313 = (v9257 ^ v9253)
  t314 = (v9271 * v9077)
  t315 = (v9277 - v9273)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2056)
  t331 = extract<55:48>(v2056)
  t332 = extract<47:40>(v2056)
  t333 = extract<39:32>(v2056)
  t334 = extract<31:24>(v2056)
  t335 = extract<23:16>(v2056)
  t336 = extract<15:8>(v2056)
  t337 = extract<63:56>(v2048)
  t338 = extract<55:48>(v2048)
  t339 = extract<47:40>(v2048)
  t340 = extract<39:32>(v2048)
  t341 = extract<31:24>(v2048)
  t342 = extract<23:16>(v2048)
  t343 = extract<15:8>(v2048)
  t344 = extract<63:56>(v2049)
  t345 = extract<55:48>(v2049)
  t346 = extract<47:40>(v2049)
  t347 = extract<39:32>(v2049)
  t348 = extract<31:24>(v2049)
  t349 = extract<23:16>(v2049)
  t350 = extract<15:8>(v2049)
  t351 = extract<63:56>(v2055)
  t352 = extract<55:48>(v2055)
  t353 = extract<47:40>(v2055)
  t354 = extract<39:32>(v2055)
  t355 = extract<31:24>(v2055)
  t356 = extract<23:16>(v2055)
  t357 = extract<15:8>(v2055)
  t358 = extract<63:56>(v2054)
  t359 = extract<55:48>(v2054)
  t360 = extract<47:40>(v2054)
  t361 = extract<39:32>(v2054)
  t362 = extract<31:24>(v2054)
  t363 = extract<23:16>(v2054)
  t364 = extract<15:8>(v2054)
  t365 = extract<63:56>(v2051)
  t366 = extract<55:48>(v2051)
  t367 = extract<47:40>(v2051)
  t368 = extract<39:32>(v2051)
  t369 = extract<31:24>(v2051)
  t370 = extract<23:16>(v2051)
  t371 = extract<15:8>(v2051)
  t372 = extract<63:56>(v2247)
  t373 = extract<55:48>(v2247)
  t374 = extract<47:40>(v2247)
  t375 = extract<39:32>(v2247)
  t376 = extract<31:24>(v2247)
  t377 = extract<23:16>(v2247)
  t378 = extract<15:8>(v2247)
  t379 = extract<63:56>(v2058)
  t380 = extract<55:48>(v2058)
  t381 = extract<47:40>(v2058)
  t382 = extract<39:32>(v2058)
  t383 = extract<31:24>(v2058)
  t384 = extract<23:16>(v2058)
  t385 = extract<15:8>(v2058)
  t386 = extract<63:56>(v2053)
  t387 = extract<55:48>(v2053)
  t388 = extract<47:40>(v2053)
  t389 = extract<39:32>(v2053)
  t390 = extract<31:24>(v2053)
  t391 = extract<23:16>(v2053)
  t392 = extract<15:8>(v2053)
  t393 = extract<63:56>(v2057)
  t394 = extract<55:48>(v2057)
  t395 = extract<47:40>(v2057)
  t396 = extract<39:32>(v2057)
  t397 = extract<31:24>(v2057)
  t398 = extract<23:16>(v2057)
  t399 = extract<15:8>(v2057)
  t400 = extract<63:56>(v2794)
  t401 = extract<55:48>(v2794)
  t402 = extract<47:40>(v2794)
  t403 = extract<39:32>(v2794)
  t404 = extract<31:24>(v2794)
  t405 = extract<23:16>(v2794)
  t406 = extract<15:8>(v2794)
  t407 = (v3111 - v3118)
  t408 = (extract<31:0>(v3157) & extract<31:0>(v3231))
  t409 = extract<63:56>(v3275)
  t410 = extract<55:48>(v3275)
  t411 = extract<47:40>(v3275)
  t412 = extract<39:32>(v3275)
  t413 = extract<31:24>(v3275)
  t414 = extract<23:16>(v3275)
  t415 = extract<15:8>(v3275)
  t416 = extract<63:56>(v3356)
  t417 = extract<55:48>(v3356)
  t418 = extract<47:40>(v3356)
  t419 = extract<39:32>(v3356)
  t420 = extract<31:24>(v3356)
  t421 = extract<23:16>(v3356)
  t422 = extract<15:8>(v3356)
  t423 = extract<63:56>(v3419)
  t424 = extract<55:48>(v3419)
  t425 = extract<47:40>(v3419)
  t426 = extract<39:32>(v3419)
  t427 = extract<31:24>(v3419)
  t428 = extract<23:16>(v3419)
  t429 = extract<15:8>(v3419)
  t430 = extract<63:56>(v3234)
  t431 = extract<55:48>(v3234)
  t432 = extract<47:40>(v3234)
  t433 = extract<39:32>(v3234)
  t434 = extract<31:24>(v3233)
  t435 = extract<23:16>(v3233)
  t436 = extract<15:8>(v3233)
  t437 = extract<63:56>(v3288)
  t438 = extract<55:48>(v3288)
  t439 = extract<47:40>(v3288)
  t440 = extract<39:32>(v3288)
  t441 = extract<31:24>(v3288)
  t442 = extract<23:16>(v3288)
  t443 = extract<15:8>(v3288)
  t444 = extract<63:56>(v3462)
  t445 = extract<55:48>(v3462)
  t446 = extract<47:40>(v3462)
  t447 = extract<39:32>(v3462)
  t448 = extract<31:24>(v3462)
  t449 = extract<23:16>(v3462)
  t450 = extract<15:8>(v3462)
  t451 = extract<63:56>(v3483)
  t452 = extract<55:48>(v3483)
  t453 = extract<47:40>(v3483)
  t454 = extract<39:32>(v3483)
  t455 = extract<31:24>(v3483)
  t456 = extract<23:16>(v3483)
  t457 = extract<15:8>(v3483)
  t458 = extract<63:56>(v3504)
  t459 = extract<55:48>(v3504)
  t460 = extract<47:40>(v3504)
  t461 = extract<39:32>(v3504)
  t462 = extract<31:24>(v3504)
  t463 = extract<23:16>(v3504)
  t464 = extract<15:8>(v3504)
  t465 = extract<63:56>(v3731)
  t466 = extract<55:48>(v3731)
  t467 = extract<47:40>(v3731)
  t468 = extract<39:32>(v3731)
  t469 = extract<31:24>(v3731)
  t470 = extract<23:16>(v3731)
  t471 = extract<15:8>(v3731)
  t472 = extract<63:56>(v3771)
  t473 = extract<55:48>(v3771)
  t474 = extract<47:40>(v3771)
  t475 = extract<39:32>(v3771)
  t476 = extract<31:24>(v3771)
  t477 = extract<23:16>(v3771)
  t478 = extract<15:8>(v3771)
  t479 = extract<63:56>(v3582)
  t480 = extract<55:48>(v3582)
  t481 = extract<47:40>(v3582)
  t482 = extract<39:32>(v3582)
  t483 = extract<31:24>(v3582)
  t484 = extract<23:16>(v3582)
  t485 = extract<15:8>(v3582)
  t486 = extract<63:56>(v3923)
  t487 = extract<55:48>(v3923)
  t488 = extract<47:40>(v3923)
  t489 = extract<39:32>(v3923)
  t490 = extract<31:24>(v3923)
  t491 = extract<23:16>(v3923)
  t492 = extract<15:8>(v3923)
  t493 = (0x1 & ((v3830 == 1) ? 0x1 : 0x0))
  t494 = zext<?>(v3945)
  t495 = (extract<31:0>(v3943) & v3946)
  t496 = extract<63:56>(v3990)
  t497 = extract<55:48>(v3990)
  t498 = extract<47:40>(v3990)
  t499 = extract<39:32>(v3990)
  t500 = extract<31:24>(v3989)
  t501 = extract<23:16>(v3989)
  t502 = extract<15:8>(v3989)
  t503 = extract<63:56>(v4019)
  t504 = extract<55:48>(v4019)
  t505 = extract<47:40>(v4019)
  t506 = extract<39:32>(v4019)
  t507 = extract<31:24>(v4019)
  t508 = extract<23:16>(v4019)
  t509 = extract<15:8>(v4019)
  t510 = extract<63:56>(v4446)
  t511 = extract<55:48>(v4446)
  t512 = extract<47:40>(v4446)
  t513 = extract<39:32>(v4446)
  t514 = extract<31:24>(v4446)
  t515 = extract<23:16>(v4446)
  t516 = extract<15:8>(v4446)
  t517 = extract<63:56>(v4472)
  t518 = extract<55:48>(v4472)
  t519 = extract<47:40>(v4472)
  t520 = extract<39:32>(v4472)
  t521 = extract<31:24>(v4472)
  t522 = extract<23:16>(v4472)
  t523 = extract<15:8>(v4472)
  t524 = extract<63:56>(v4498)
  t525 = extract<55:48>(v4498)
  t526 = extract<47:40>(v4498)
  t527 = extract<39:32>(v4498)
  t528 = extract<31:24>(v4498)
  t529 = extract<23:16>(v4498)
  t530 = extract<15:8>(v4498)
  t531 = extract<63:56>(v4524)
  t532 = extract<55:48>(v4524)
  t533 = extract<47:40>(v4524)
  t534 = extract<39:32>(v4524)
  t535 = extract<31:24>(v4524)
  t536 = extract<23:16>(v4524)
  t537 = extract<15:8>(v4524)
  t538 = extract<31:0>(v2057)
  t539 = extract<63:56>(v4538)
  t540 = extract<55:48>(v4538)
  t541 = extract<47:40>(v4538)
  t542 = extract<39:32>(v4538)
  t543 = extract<63:56>(v4325)
  t544 = extract<55:48>(v4325)
  t545 = extract<47:40>(v4325)
  t546 = extract<39:32>(v4325)
  t547 = extract<31:24>(v4325)
  t548 = extract<23:16>(v4325)
  t549 = extract<15:8>(v4325)
  t550 = extract<63:56>(v4779)
  t551 = extract<55:48>(v4779)
  t552 = extract<47:40>(v4779)
  t553 = extract<39:32>(v4779)
  t554 = extract<31:24>(v4779)
  t555 = extract<23:16>(v4779)
  t556 = extract<15:8>(v4779)
  t557 = extract<63:56>(v5945)
  t558 = extract<55:48>(v5945)
  t559 = extract<47:40>(v5945)
  t560 = extract<39:32>(v5945)
  t561 = extract<31:24>(v5945)
  t562 = extract<23:16>(v5945)
  t563 = extract<15:8>(v5945)
  t564 = (((v5991 == 0) ? 0x1 : 0x0) & 0x1a)
  t565 = zext<?>(v6047)
  t566 = extract<63:56>(v6051)
  t567 = extract<55:48>(v6051)
  t568 = extract<47:40>(v6051)
  t569 = extract<39:32>(v6051)
  t570 = extract<31:24>(v6051)
  t571 = extract<23:16>(v6051)
  t572 = extract<15:8>(v6051)
  t573 = extract<31:0>(v6080)
  t574 = (v6082 | extract<31:0>(v6085))
  t575 = extract<31:0>((v6080 + v6085))
  t576 = (v6095 - v6087)
  t577 = (v6142 & 0x7ffffff)
  t578 = (v6095 & 0x7ffffff)
  t579 = (v6102 & 0x7ffffff)
  t580 = extract<31:0>(v6173)
  t581 = (v6180 & 0x7ffffff)
  t582 = extract<31:0>((v6173 + v6195))
  t583 = (extract<31:0>(v6173) | extract<31:0>(v6195))
  t584 = (v6145 - v6153)
  t585 = (v6161 - v6153)
  t586 = (v6202 + extract<31:0>(v6228))
  t587 = (v6247 & 0x7ffffff)
  t588 = (v6247 - v6205)
  t589 = (v6266 - extract<31:0>(v6245))
  t590 = (0x7ffffff & v6275)
  t591 = extract<31:0>(v6306)
  t592 = (v6322 | extract<31:0>(v6315))
  t593 = (v6183 - v6258)
  t594 = (extract<31:0>(v6195) + extract<31:0>(v6228))
  t595 = (v6350 & 0x7ffffff)
  t596 = (extract<31:0>(v6373) & extract<31:0>(v6228))
  t597 = (v6375 | extract<31:0>(v6348))
  t598 = (v6284 - v6258)
  t599 = (v6205 + extract<31:0>(v6245))
  t600 = -(v6408)
  t601 = (v6417 & 0x7ffffff)
  t602 = (extract<31:0>(v6440) & extract<31:0>(v6245))
  t603 = (v6442 | extract<31:0>(v6406))
  t604 = (v6450 + v6325)
  t605 = (extract<31:0>(v6306) + extract<31:0>(v6315))
  t606 = (v6467 + v6383)
  t607 = (v6476 - v6458)
  t608 = extract<63:56>(v6521)
  t609 = extract<55:48>(v6521)
  t610 = extract<47:40>(v6521)
  t611 = extract<39:32>(v6521)
  t612 = extract<31:24>(v6521)
  t613 = extract<23:16>(v6521)
  t614 = extract<15:8>(v6521)
  t615 = extract<63:56>(v6510)
  t616 = extract<55:48>(v6510)
  t617 = extract<47:40>(v6510)
  t618 = extract<39:32>(v6510)
  t619 = extract<31:24>(v6510)
  t620 = extract<23:16>(v6510)
  t621 = extract<15:8>(v6510)
  t622 = extract<63:56>(v6812)
  t623 = extract<55:48>(v6812)
  t624 = extract<47:40>(v6812)
  t625 = extract<39:32>(v6812)
  t626 = extract<31:24>(v6812)
  t627 = extract<23:16>(v6812)
  t628 = extract<15:8>(v6812)
  t629 = extract<63:56>(v6132)
  t630 = extract<55:48>(v6132)
  t631 = extract<47:40>(v6132)
  t632 = extract<39:32>(v6132)
  t633 = extract<31:24>(v6132)
  t634 = extract<23:16>(v6132)
  t635 = extract<15:8>(v6132)
  t636 = extract<63:56>(v6947)
  t637 = extract<55:48>(v6947)
  t638 = extract<47:40>(v6947)
  t639 = extract<39:32>(v6947)
  t640 = extract<31:24>(v6947)
  t641 = extract<23:16>(v6947)
  t642 = extract<15:8>(v6947)
  t643 = extract<63:56>(v7130)
  t644 = extract<55:48>(v7130)
  t645 = extract<47:40>(v7130)
  t646 = extract<39:32>(v7130)
  t647 = extract<31:24>(v7130)
  t648 = extract<23:16>(v7130)
  t649 = extract<15:8>(v7130)
  t650 = extract<63:56>(v7384)
  t651 = extract<55:48>(v7384)
  t652 = extract<47:40>(v7384)
  t653 = extract<39:32>(v7384)
  t654 = extract<31:24>(v7384)
  t655 = extract<23:16>(v7384)
  t656 = extract<15:8>(v7384)
  t657 = extract<63:56>(v7472)
  t658 = extract<55:48>(v7472)
  t659 = extract<47:40>(v7472)
  t660 = extract<39:32>(v7472)
  t661 = extract<31:24>(v7472)
  t662 = extract<23:16>(v7472)
  t663 = extract<15:8>(v7472)
  t664 = extract<63:56>(v6567)
  t665 = extract<55:48>(v6567)
  t666 = extract<47:40>(v6567)
  t667 = extract<39:32>(v6567)
  t668 = extract<31:24>(v6567)
  t669 = extract<23:16>(v6567)
  t670 = extract<15:8>(v6567)
  t671 = extract<63:56>(v7623)
  t672 = extract<55:48>(v7623)
  t673 = extract<47:40>(v7623)
  t674 = extract<39:32>(v7623)
  t675 = extract<31:24>(v7623)
  t676 = extract<23:16>(v7623)
  t677 = extract<15:8>(v7623)
  t678 = extract<63:56>(v7656)
  t679 = extract<55:48>(v7656)
  t680 = extract<47:40>(v7656)
  t681 = extract<39:32>(v7656)
  t682 = extract<31:24>(v7656)
  t683 = extract<23:16>(v7656)
  t684 = extract<15:8>(v7656)
  t685 = extract<63:56>(v7942)
  t686 = extract<55:48>(v7942)
  t687 = extract<47:40>(v7942)
  t688 = extract<39:32>(v7942)
  t689 = extract<31:24>(v7942)
  t690 = extract<23:16>(v7942)
  t691 = extract<15:8>(v7942)
  t692 = extract<63:56>(v7966)
  t693 = extract<55:48>(v7966)
  t694 = extract<47:40>(v7966)
  t695 = extract<39:32>(v7966)
  t696 = extract<31:24>(v7966)
  t697 = extract<23:16>(v7966)
  t698 = extract<15:8>(v7966)
  t699 = extract<63:56>(v8120)
  t700 = extract<55:48>(v8120)
  t701 = extract<47:40>(v8120)
  t702 = extract<39:32>(v8120)
  t703 = extract<31:24>(v8120)
  t704 = extract<23:16>(v8120)
  t705 = extract<15:8>(v8120)
  t706 = extract<63:56>(v8229)
  t707 = extract<55:48>(v8229)
  t708 = extract<47:40>(v8229)
  t709 = extract<39:32>(v8229)
  t710 = extract<31:24>(v8229)
  t711 = extract<23:16>(v8229)
  t712 = extract<15:8>(v8229)
  t713 = extract<63:56>(v8264)
  t714 = extract<55:48>(v8264)
  t715 = extract<47:40>(v8264)
  t716 = extract<39:32>(v8264)
  t717 = extract<31:24>(v8264)
  t718 = extract<23:16>(v8264)
  t719 = extract<15:8>(v8264)
  t720 = extract<63:56>(v8329)
  t721 = extract<55:48>(v8329)
  t722 = extract<47:40>(v8329)
  t723 = extract<39:32>(v8329)
  t724 = extract<31:24>(v8329)
  t725 = extract<23:16>(v8329)
  t726 = extract<15:8>(v8329)
  t727 = extract<63:56>(v8510)
  t728 = extract<55:48>(v8510)
  t729 = extract<47:40>(v8510)
  t730 = extract<39:32>(v8510)
  t731 = extract<31:24>(v8510)
  t732 = extract<23:16>(v8510)
  t733 = extract<15:8>(v8510)
  t734 = extract<63:56>(v8745)
  t735 = extract<55:48>(v8745)
  t736 = extract<47:40>(v8745)
  t737 = extract<39:32>(v8745)
  t738 = extract<31:24>(v8745)
  t739 = extract<23:16>(v8745)
  t740 = extract<15:8>(v8745)
  t741 = extract<63:56>(v8782)
  t742 = extract<55:48>(v8782)
  t743 = extract<47:40>(v8782)
  t744 = extract<39:32>(v8782)
  t745 = extract<31:24>(v8782)
  t746 = extract<23:16>(v8782)
  t747 = extract<15:8>(v8782)
  t748 = extract<63:56>(v8907)
  t749 = extract<55:48>(v8907)
  t750 = extract<47:40>(v8907)
  t751 = extract<39:32>(v8907)
  t752 = extract<31:24>(v8907)
  t753 = extract<23:16>(v8907)
  t754 = extract<15:8>(v8907)
  t755 = extract<63:56>(v8911)
  t756 = extract<55:48>(v8911)
  t757 = extract<47:40>(v8911)
  t758 = extract<39:32>(v8911)
  t759 = extract<31:24>(v8911)
  t760 = extract<23:16>(v8911)
  t761 = extract<15:8>(v8911)
  t762 = extract<63:56>(v8931)
  t763 = extract<55:48>(v8931)
  t764 = extract<47:40>(v8931)
  t765 = extract<39:32>(v8931)
  t766 = extract<31:24>(v8931)
  t767 = extract<23:16>(v8931)
  t768 = extract<15:8>(v8931)
  t769 = extract<63:56>(v8921)
  t770 = extract<55:48>(v8921)
  t771 = extract<47:40>(v8921)
  t772 = extract<39:32>(v8921)
  t773 = extract<31:24>(v8921)
  t774 = extract<23:16>(v8921)
  t775 = extract<15:8>(v8921)
  t776 = extract<63:56>(v8927)
  t777 = extract<55:48>(v8927)
  t778 = extract<47:40>(v8927)
  t779 = extract<39:32>(v8927)
  t780 = extract<31:24>(v8927)
  t781 = extract<23:16>(v8927)
  t782 = extract<15:8>(v8927)
  t783 = extract<63:56>(v8885)
  t784 = extract<55:48>(v8885)
  t785 = extract<47:40>(v8885)
  t786 = extract<39:32>(v8885)
  t787 = extract<31:24>(v8885)
  t788 = extract<23:16>(v8885)
  t789 = extract<15:8>(v8885)
  t790 = extract<63:56>(v8941)
  t791 = extract<55:48>(v8941)
  t792 = extract<47:40>(v8941)
  t793 = extract<39:32>(v8941)
  t794 = extract<31:24>(v8941)
  t795 = extract<23:16>(v8941)
  t796 = extract<15:8>(v8941)
  t797 = extract<63:56>(v8919)
  t798 = extract<55:48>(v8919)
  t799 = extract<47:40>(v8919)
  t800 = extract<39:32>(v8919)
  t801 = extract<31:24>(v8919)
  t802 = extract<23:16>(v8919)
  t803 = extract<15:8>(v8919)
  t804 = extract<63:56>(v9069)
  t805 = extract<55:48>(v9069)
  t806 = extract<47:40>(v9069)
  t807 = extract<39:32>(v9069)
  t808 = extract<31:24>(v9069)
  t809 = extract<23:16>(v9069)
  t810 = extract<15:8>(v9069)
  t811 = extract<7:0>(v9273)
  t812 = (0x2 * extract<7:0>(v9273))
  t813 = (0x3 * extract<7:0>(v9273))
  t814 = (0x4 * extract<7:0>(v9273))
  t815 = (0x5 * extract<7:0>(v9273))
  t816 = (0x6 * extract<7:0>(v9273))
  t817 = (0x7 * extract<7:0>(v9273))
  t818 = (0x8 * extract<7:0>(v9273))
  t819 = (0x9 * extract<7:0>(v9273))
  t820 = (0xa * extract<7:0>(v9273))
  t821 = (0xb * extract<7:0>(v9273))
  t822 = (0xc * extract<7:0>(v9273))
  t823 = (0xd * extract<7:0>(v9273))
  t824 = (0xe * extract<7:0>(v9273))
  t825 = (0xf * extract<7:0>(v9273))
  t826 = (0x10 * extract<7:0>(v9273))
  t827 = (0x11 * extract<7:0>(v9273))
  t828 = (0x12 * extract<7:0>(v9273))
  t829 = (0x13 * extract<7:0>(v9273))
  t830 = (0x14 * extract<7:0>(v9273))
  t831 = (0x15 * extract<7:0>(v9273))
  t832 = (0x16 * extract<7:0>(v9273))
  t833 = (0x17 * extract<7:0>(v9273))
  t834 = (0x18 * extract<7:0>(v9273))
  t835 = (0x19 * extract<7:0>(v9273))
  t836 = (0x1a * extract<7:0>(v9273))
  t837 = (0x1b * extract<7:0>(v9273))
  t838 = (0x1c * extract<7:0>(v9273))
  t839 = (0x1d * extract<7:0>(v9273))
  t840 = (0x1e * extract<7:0>(v9273))
  t841 = (0x1f * extract<7:0>(v9273))
  t842 = (0x20 * extract<7:0>(v9273))
  t843 = (0x21 * extract<7:0>(v9273))
  t844 = (0x22 * extract<7:0>(v9273))
  t845 = (0x23 * extract<7:0>(v9273))
  t846 = (0x24 * extract<7:0>(v9273))
  t847 = (0x25 * extract<7:0>(v9273))
  t848 = (0x26 * extract<7:0>(v9273))
  t849 = (0x27 * extract<7:0>(v9273))
  t850 = (0x28 * extract<7:0>(v9273))
  t851 = (0x29 * extract<7:0>(v9273))
  t852 = (0x2a * extract<7:0>(v9273))
  t853 = (0x2b * extract<7:0>(v9273))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801fb1e3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c1cb37: mov rbp, rsp
    rbp = v2770;

    // 0x180c1cb41: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180c1cb49: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180c1cb51: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180c1cbaa: mov r9, rsi
    r9 = v2794;

    // 0x180c1cbad: xor r9, rdi
    r9 = t1;

    // 0x180c1cbb0: imul r9, rdi
    r9 = t2;

    // 0x180c1cbb4: mov rcx, r9
    rcx = v2891;

    // 0x180c1cbb7: shr rcx, 0x3c
    rcx = t3;

    // 0x180c1cbbb: mov r8, r9
    r8 = v2891;

    // 0x180c1cbbe: shr r8, 0x20
    r8 = t4;

    // 0x180c1cbc2: shr r8, cl
    r8 = t5;

    // 0x180c1cbc5: xor r8, r9
    r8 = t6;

    // 0x180c1cbd2: mov r11, rsi
    r11 = v2794;

    // 0x180c1cbd5: xor r11, r10
    r11 = t7;

    // 0x180c1cbd8: imul r11, r10
    r11 = t8;

    // 0x180c1cbdc: mov rcx, r11
    rcx = v2938;

    // 0x180c1cbdf: shr rcx, 0x3c
    rcx = t9;

    // 0x180c1cbe3: mov r9, r11
    r9 = v2938;

    // 0x180c1cbe6: shr r9, 0x20
    r9 = t10;

    // 0x180c1cbea: shr r9, cl
    r9 = t11;

    // 0x180c1cbed: imul r8, rdi
    r8 = t12;

    // 0x180c1cbf1: xor r9, r11
    r9 = t13;

    // 0x180c1cbf4: imul r9, r10
    r9 = t14;

    // 0x180c1cbf8: xor r9, r8
    r9 = t15;

    // 0x180c1cc05: mov r11, rsi
    r11 = v2794;

    // 0x180c1cc08: xor r11, r10
    r11 = t16;

    // 0x180c1cc0b: imul r11, r10
    r11 = t17;

    // 0x180c1cc0f: mov rcx, r11
    rcx = v3000;

    // 0x180c1cc12: shr rcx, 0x3c
    rcx = t18;

    // 0x180c1cc16: mov rdi, r11
    rdi = v3000;

    // 0x180c1cc19: shr rdi, 0x20
    rdi = t19;

    // 0x180c1cc1d: shr rdi, cl
    rdi = t20;

    // 0x180c1cc20: xor rdi, r11
    rdi = t21;

    // 0x180c1cc23: imul rdi, r10
    rdi = t22;

    // 0x180c1cc27: xor rdi, r8
    rdi = t23;

    // 0x180c1cc34: mov r11, rsi
    r11 = v2794;

    // 0x180c1cc37: mov r13, rsi
    r13 = v2794;

    // 0x180c1cc41: xor r11, r10
    r11 = t24;

    // 0x180c1cc44: imul r11, r10
    r11 = t25;

    // 0x180c1cc48: mov rcx, r11
    rcx = v3071;

    // 0x180c1cc4b: shr rcx, 0x3c
    rcx = t26;

    // 0x180c1cc4f: mov rbx, r11
    rbx = v3071;

    // 0x180c1cc52: shr rbx, 0x20
    rbx = t27;

    // 0x180c1cc56: shr rbx, cl
    rbx = t28;

    // 0x180c1cc59: xor rbx, r11
    rbx = t29;

    // 0x180c1cc5c: imul rbx, r10
    rbx = t30;

    // 0x180c1cc60: xor rbx, r8
    rbx = t31;

    // 0x180c1cc74: setne sil
    rsi = t32;

    // 0x180c1cc7f: sete al
    rax = t33;

    // 0x180c1cc82: mov r11, rax
    r11 = v3155;

    // 0x180c1cc91: xor rcx, rdi
    rcx = t34;

    // 0x180c1cc94: setne al
    rax = t35;

    // 0x180c1cca7: xor rdi, r9
    rdi = t36;

    // 0x180c1ccaa: setne al
    rax = t37;

    // 0x180c1ccb6: or rdi, rcx
    rdi = t38;

    // 0x180c1ccb9: sete bl
    rbx = t39;

    // 0x180c1ccbc: and r11d, ebx
    r11 = t40;

    // 0x180c1ccd8: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180c1cce7: shr rsi, cl
    rsi = t41;

    // 0x180c1ccf4: mov r10, r13
    r10 = v3051;

    // 0x180c1ccf7: xor r10, rdx
    r10 = t42;

    // 0x180c1ccfa: imul r10, rdx
    r10 = t43;

    // 0x180c1ccfe: mov rcx, r10
    rcx = v3306;

    // 0x180c1cd01: shr rcx, 0x3c
    rcx = t44;

    // 0x180c1cd05: mov rax, r10
    rax = v3306;

    // 0x180c1cd08: shr rax, 0x20
    rax = t45;

    // 0x180c1cd0c: shr rax, cl
    rax = t46;

    // 0x180c1cd1c: xor rax, r10
    rax = t47;

    // 0x180c1cd1f: imul rax, rdx
    rax = t48;

    // 0x180c1cd23: xor rax, r8
    rax = t49;

    // 0x180c1cd26: mov rdi, rax
    rdi = v3356;

    // 0x180c1cd58: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c1cd5d: add rax, rcx
    rax = t50;

    // 0x180c1cd68: mov rax, r11
    rax = v3234;

    // 0x180c1cd72: imul rax, rsi
    rax = t51;

    // 0x180c1cd87: imul rcx, rax
    rcx = t52;

    // 0x180c1cd8b: sub rcx, rsi
    rcx = t53;

    // 0x180c1cd95: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180c1cd9a: add rax, rcx
    rax = t54;

    // 0x180c1cdaf: add rdx, rdi
    rdx = t55;

    // 0x180c1cdb2: imul rdx, r11
    rdx = t56;

    // 0x180c1cdd6: mov rax, r14
    rax = v2796;

    // 0x180c1cddc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180c1cdee: mov r8, rcx
    r8 = v3576;

    // 0x180c1cdf1: mov rsi, rcx
    rsi = v3576;

    // 0x180c1cdf4: xor r8, rdi
    r8 = t57;

    // 0x180c1cdf7: imul r8, rdi
    r8 = t58;

    // 0x180c1cdfb: mov rcx, r8
    rcx = v3591;

    // 0x180c1cdfe: shr rcx, 0x3c
    rcx = t59;

    // 0x180c1ce02: mov r11, r8
    r11 = v3591;

    // 0x180c1ce05: shr r11, 0x20
    r11 = t60;

    // 0x180c1ce09: shr r11, cl
    r11 = t61;

    // 0x180c1ce0c: xor r11, r8
    r11 = t62;

    // 0x180c1ce19: mov r14, rsi
    r14 = v3582;

    // 0x180c1ce1c: xor r14, r8
    r14 = t63;

    // 0x180c1ce1f: imul r14, r8
    r14 = t64;

    // 0x180c1ce23: mov rcx, r14
    rcx = v3638;

    // 0x180c1ce26: shr rcx, 0x3c
    rcx = t65;

    // 0x180c1ce2a: mov r10, r14
    r10 = v3638;

    // 0x180c1ce2d: shr r10, 0x20
    r10 = t66;

    // 0x180c1ce31: shr r10, cl
    r10 = t67;

    // 0x180c1ce34: imul r11, rdi
    r11 = t68;

    // 0x180c1ce38: xor r10, r14
    r10 = t69;

    // 0x180c1ce3b: imul r10, r8
    r10 = t70;

    // 0x180c1ce3f: xor r11, r10
    r11 = t71;

    // 0x180c1ce4c: mov r8, rsi
    r8 = v3582;

    // 0x180c1ce4f: xor r8, rdi
    r8 = t72;

    // 0x180c1ce52: imul r8, rdi
    r8 = t73;

    // 0x180c1ce56: mov rcx, r8
    rcx = v3700;

    // 0x180c1ce59: shr rcx, 0x3c
    rcx = t74;

    // 0x180c1ce5d: mov r14, r8
    r14 = v3700;

    // 0x180c1ce60: shr r14, 0x20
    r14 = t75;

    // 0x180c1ce64: shr r14, cl
    r14 = t76;

    // 0x180c1ce71: xor rcx, r11
    rcx = t77;

    // 0x180c1ce74: mov r9, rcx
    r9 = v3731;

    // 0x180c1ce7b: xor r14, r8
    r14 = t78;

    // 0x180c1ce7e: imul r14, rdi
    r14 = t79;

    // 0x180c1ce82: xor r14, r10
    r14 = t80;

    // 0x180c1ce8f: xor rdi, r14
    rdi = t81;

    // 0x180c1cea8: sub r11, rdx
    r11 = t82;

    // 0x180c1ceab: imul r11, rcx
    r11 = v3811;

    // 0x180c1ceaf: mov rcx, r9
    rcx = v3738;

    // 0x180c1ceb2: or rcx, rdi
    rcx = t83;

    // 0x180c1ceb5: sete dil
    rdi = t84;

    // 0x180c1cec3: mov r14, rsi
    r14 = v3582;

    // 0x180c1cec6: mov r9, rsi
    r9 = v3582;

    // 0x180c1ced0: xor r14, r8
    r14 = t85;

    // 0x180c1ced3: imul r14, r8
    r14 = t86;

    // 0x180c1ced7: mov rcx, r14
    rcx = v3858;

    // 0x180c1ceda: shr rcx, 0x3c
    rcx = t87;

    // 0x180c1cede: mov rsi, r12
    rsi = v2673;

    // 0x180c1cee1: mov r12, r14
    r12 = v3858;

    // 0x180c1cee4: shr r12, 0x20
    r12 = t88;

    // 0x180c1cee8: shr r12, cl
    r12 = t89;

    // 0x180c1ceeb: xor r12, r14
    r12 = t90;

    // 0x180c1ceee: imul r12, r8
    r12 = t91;

    // 0x180c1cef2: and bl, dil
    rbx = t92;

    // 0x180c1cef5: xor r12, r10
    r12 = t93;

    // 0x180c1cf04: xor rdi, r12
    rdi = t94;

    // 0x180c1cf0b: sete cl
    rcx = t95;

    // 0x180c1cf0e: mov r14, rcx
    r14 = v3941;

    // 0x180c1cf11: movzx edi, bl
    rdi = t96;

    // 0x180c1cf1e: mov rbx, r9
    rbx = v3838;

    // 0x180c1cf21: xor rbx, r8
    rbx = t97;

    // 0x180c1cf24: imul rbx, r8
    rbx = t98;

    // 0x180c1cf28: mov rcx, rbx
    rcx = v3960;

    // 0x180c1cf2b: shr rcx, 0x3c
    rcx = t99;

    // 0x180c1cf2f: mov r9, rbx
    r9 = v3960;

    // 0x180c1cf32: shr r9, 0x20
    r9 = t100;

    // 0x180c1cf36: shr r9, cl
    r9 = t101;

    // 0x180c1cf39: and r14d, edi
    r14 = t102;

    // 0x180c1cf43: xor r9, rbx
    r9 = t103;

    // 0x180c1cf46: imul r9, r8
    r9 = t104;

    // 0x180c1cf4a: xor r9, r10
    r9 = t105;

    // 0x180c1cf54: add r11, rdx
    r11 = t106;

    // 0x180c1cf57: mov rcx, r9
    rcx = v4019;

    // 0x180c1cf5a: sub rcx, r11
    rcx = t107;

    // 0x180c1cf67: add r9, rcx
    r9 = t108;

    // 0x180c1cf6a: imul r9, r14
    r9 = t109;

    // 0x180c1cf7b: seta bl
    rbx = t110;

    // 0x180c1cf7e: add r9, r11
    r9 = t111;

    // 0x180c1cf81: mov rdx, qword ptr [rsi + 0x170]
    rdx = v2411;

    // 0x180c1cf92: mov r11, rdx
    r11 = v4089;

    // 0x180c1cf95: xor r11, r8
    r11 = v4091;

    // 0x180c1cf9c: mov rcx, r11
    rcx = v4102;

    // 0x180c1cfa3: mov rdi, r11
    rdi = v4102;

    // 0x180c1cfb7: mov r12, rdx
    r12 = v4089;

    // 0x180c1cfba: xor r12, r14
    r12 = v4131;

    // 0x180c1cfc1: mov rcx, r12
    rcx = v4142;

    // 0x180c1cfc8: mov r10, r12
    r10 = v4142;

    // 0x180c1cffa: mov r11, rdx
    r11 = v4089;

    // 0x180c1cffd: xor r11, rdi
    r11 = v4209;

    // 0x180c1d004: mov rcx, r11
    rcx = v4220;

    // 0x180c1d00b: mov r14, r11
    r14 = v4220;

    // 0x180c1d02f: mov rdi, rax
    rdi = v3572;

    // 0x180c1d043: sub r14, r9
    r14 = t112;

    // 0x180c1d04e: imul r14, rax
    r14 = v4300;

    // 0x180c1d052: mov r15, r14
    r15 = v4321;

    // 0x180c1d066: mov r14, rdx
    r14 = v4089;

    // 0x180c1d070: xor r14, r11
    r14 = v4336;

    // 0x180c1d077: mov rcx, r14
    rcx = v4358;

    // 0x180c1d07e: mov r12, r14
    r12 = v4358;

    // 0x180c1d0a9: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x180c1d0b3: mov rax, qword ptr [rsi + 0x38]
    rax = v2050;

    // 0x180c1d0be: mov rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x180c1d0c9: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x180c1d0e5: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x180c1d101: mov rax, qword ptr [rsi + 0x138]
    rax = v2053;

    // 0x180c1d10f: mov eax, dword ptr [rsi + 0x178]
    rax = t113;

    // 0x180c1d131: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2854;

    // 0x180c1d14b: mov r11, rcx
    r11 = v4578;

    // 0x180c1d15f: mov r8, rdx
    r8 = v4089;

    // 0x180c1d162: xor r8, rax
    r8 = v4598;

    // 0x180c1d169: mov rcx, r8
    rcx = v4609;

    // 0x180c1d170: mov rdx, r8
    rdx = v4609;

    // 0x180c1d18b: mov rax, rdx
    rax = v4649;

    // 0x180c1d18e: sub rax, r9
    rax = t114;

    // 0x180c1d195: sub rax, r15
    rax = t115;

    // 0x180c1d1a2: add r8, rax
    r8 = t116;

    // 0x180c1d1af: mov rdx, qword ptr [rbp - 8]
    rdx = v2815;

    // 0x180c1d1b5: lea rcx, [r9 + r15]
    rcx = t117;

    // 0x180c1d1b9: add rcx, r8
    rcx = v4732;

    // 0x180c1d1c6: sub r14, rcx
    r14 = t118;

    // 0x180c1d1d4: add rcx, r14
    rcx = v4734;

    // 0x180c1d1e1: sub rax, rcx
    rax = t119;

    // 0x180c1d1f2: mov r11, rsi
    r11 = v4570;

    // 0x180c1d1f5: xor r11, r8
    r11 = v4798;

    // 0x180c1d1fc: mov rcx, r11
    rcx = v4809;

    // 0x180c1d203: mov rax, r11
    rax = v4809;

    // 0x180c1d217: mov r12, rsi
    r12 = v4570;

    // 0x180c1d21a: xor r12, r15
    r12 = v4838;

    // 0x180c1d221: mov rcx, r12
    rcx = v4849;

    // 0x180c1d228: mov r13, r12
    r13 = v4849;

    // 0x180c1d25a: mov r15, rsi
    r15 = v4570;

    // 0x180c1d25d: xor r15, r11
    r15 = v4916;

    // 0x180c1d264: mov rcx, r15
    rcx = v4927;

    // 0x180c1d26b: mov r12, r15
    r12 = v4927;

    // 0x180c1d296: mov r12, rsi
    r12 = v4570;

    // 0x180c1d299: xor r12, r15
    r12 = v4983;

    // 0x180c1d2a0: mov rcx, r12
    rcx = v4994;

    // 0x180c1d2a7: mov r13, r12
    r13 = v4994;

    // 0x180c1d2de: mov rax, rsi
    rax = v4570;

    // 0x180c1d331: mov r8, rdx
    r8 = v5215;

    // 0x180c1d334: xor r8, rsi
    r8 = v5222;

    // 0x180c1d33b: mov rcx, r8
    rcx = v5233;

    // 0x180c1d342: mov r15, r8
    r15 = v5233;

    // 0x180c1d35d: mov r8, rdx
    r8 = v5215;

    // 0x180c1d360: xor r8, rsi
    r8 = v5273;

    // 0x180c1d367: mov rcx, r8
    rcx = v5284;

    // 0x180c1d36e: mov r11, r8
    r11 = v5284;

    // 0x180c1d399: mov r12, rdx
    r12 = v5215;

    // 0x180c1d39c: xor r12, r11
    r12 = v5340;

    // 0x180c1d3a3: mov rcx, r12
    rcx = v5351;

    // 0x180c1d3aa: mov r8, r12
    r8 = v5351;

    // 0x180c1d3c8: mov rax, rdx
    rax = v5215;

    // 0x180c1d3cb: xor rax, r11
    rax = v5398;

    // 0x180c1d3d2: mov rcx, rax
    rcx = v5409;

    // 0x180c1d3d9: mov r12, rax
    r12 = v5409;

    // 0x180c1d48d: mov rdx, qword ptr [rbp - 8]
    rdx = v5196;

    // 0x180c1d506: add r9, qword ptr [rbp - 0xa8]
    r9 = t120;

    // 0x180c1d50d: add r9, qword ptr [rbp - 0x40]
    r9 = t121;

    // 0x180c1d511: add r9, qword ptr [rbp - 0x50]
    r9 = v5894;

    // 0x180c1d515: add r9, r14
    r9 = v5902;

    // 0x180c1d522: add rax, r9
    rax = t122;

    // 0x180c1d525: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4779;

    // 0x180c1d534: add rax, rsi
    rax = v5920;

    // 0x180c1d53b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3923;

    // 0x180c1d53f: or rcx, qword ptr [rbp - 0x60]
    rcx = t123;

    // 0x180c1d543: mov rax, qword ptr [rbp - 0x28]
    rax = v3572;

    // 0x180c1d54e: or rcx, qword ptr [rbp - 0x70]
    rcx = t124;

    // 0x180c1d552: setne cl
    rcx = t125;

    // 0x180c1d555: or cl, bl
    rcx = t125;

    // 0x180c1d557: and cl, al
    rcx = t126;

    // 0x180c1d559: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4578;

    // 0x180c1d560: or rsi, qword ptr [rbp - 0x18]
    rsi = v4752;

    // 0x180c1d568: or rsi, qword ptr [rbp - 0x30]
    rsi = v4308;

    // 0x180c1d570: movzx eax, cl
    rax = t127;

    // 0x180c1d573: or rax, rsi
    rax = t128;

    // 0x180c1d57a: or r15, rax
    r15 = v6051;

    // 0x180c1d57d: imul r15, qword ptr [rbp - 0x68]
    r15 = t129;

    // 0x180c1d582: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2794;

    // 0x180c1d589: mov eax, esi
    rax = t130;

    // 0x180c1d58b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3275;

    // 0x180c1d592: or eax, ecx
    rax = t131;

    // 0x180c1d594: lea r9d, [rsi + rcx]
    r9 = t132;

    // 0x180c1d598: mov r8, rcx
    r8 = v6085;

    // 0x180c1d59b: mov edx, r9d
    rdx = t132;

    // 0x180c1d59e: sub r9d, eax
    r9 = t133;

    // 0x180c1d5b6: add r15, rax
    r15 = t134;

    // 0x180c1d5be: mov edi, esi
    rdi = t135;

    // 0x180c1d5c0: and edi, ebx
    rdi = t136;

    // 0x180c1d5c2: and edx, ebx
    rdx = t137;

    // 0x180c1d5c4: and r9d, ebx
    r9 = t138;

    // 0x180c1d5c7: mov rcx, rsi
    rcx = v6080;

    // 0x180c1d5ca: mov r10, rsi
    r10 = v6080;

    // 0x180c1d5cd: shr rcx, 0x1b
    rcx = t139;

    // 0x180c1d5d1: mov r11d, ecx
    r11 = t140;

    // 0x180c1d5d4: and r11d, ebx
    r11 = t141;

    // 0x180c1d5d7: mov r13, r8
    r13 = v6098;

    // 0x180c1d5da: mov rax, r8
    rax = v6098;

    // 0x180c1d5dd: shr r13, 0x1b
    r13 = t142;

    // 0x180c1d5e1: lea r8d, [rcx + r13]
    r8 = t143;

    // 0x180c1d5e5: or ecx, r13d
    rcx = t144;

    // 0x180c1d5ec: seta sil
    rsi = t145;

    // 0x180c1d5f6: seta r14b
    r14 = t146;

    // 0x180c1d5fa: add r8d, esi
    r8 = t147;

    // 0x180c1d5fd: mov edx, r8d
    rdx = t147;

    // 0x180c1d600: and edx, ebx
    rdx = t148;

    // 0x180c1d602: sub r8d, ecx
    r8 = t149;

    // 0x180c1d605: sub r8d, r14d
    r8 = t150;

    // 0x180c1d608: and ebx, r8d
    rbx = t151;

    // 0x180c1d60b: shl r8, 0x1b
    r8 = t152;

    // 0x180c1d60f: or r9, r8
    r9 = t153;

    // 0x180c1d612: shr r10, 0x36
    r10 = t154;

    // 0x180c1d616: mov rdi, rax
    rdi = v6193;

    // 0x180c1d619: shr rdi, 0x36
    rdi = t155;

    // 0x180c1d61d: mov r8d, r10d
    r8 = t156;

    // 0x180c1d620: or r8d, edi
    r8 = t157;

    // 0x180c1d628: seta al
    rax = t158;

    // 0x180c1d62b: add r13d, esi
    r13 = t159;

    // 0x180c1d638: sete r11b
    r11 = t160;

    // 0x180c1d63c: and r11d, esi
    r11 = t161;

    // 0x180c1d63f: or r11d, eax
    r11 = t162;

    // 0x180c1d646: seta al
    rax = t163;

    // 0x180c1d649: add ecx, r14d
    rcx = t164;

    // 0x180c1d64c: neg ecx
    rcx = t165;

    // 0x180c1d656: sete dl
    rdx = t166;

    // 0x180c1d659: and edx, r14d
    rdx = t167;

    // 0x180c1d65c: or edx, eax
    rdx = t168;

    // 0x180c1d65e: add edx, r8d
    rdx = t169;

    // 0x180c1d661: add r10d, edi
    r10 = t170;

    // 0x180c1d664: add r10d, r11d
    r10 = t171;

    // 0x180c1d667: sub r10d, edx
    r10 = t172;

    // 0x180c1d674: and rcx, r9
    rcx = t173;

    // 0x180c1d677: shl r10, 0x36
    r10 = t174;

    // 0x180c1d67b: or rcx, r10
    rcx = t175;

    // 0x180c1d67e: mov rdx, rcx
    rdx = v6510;

    // 0x180c1d681: mov r13, qword ptr [rbp - 0x10]
    r13 = v3234;

    // 0x180c1d685: imul rdx, r13
    rdx = t176;

    // 0x180c1d693: imul rax, rdx
    rax = t177;

    // 0x180c1d697: mov rsi, rdx
    rsi = v6521;

    // 0x180c1d69e: add rax, rcx
    rax = t178;

    // 0x180c1d6a1: mov rdi, rcx
    rdi = v6510;

    // 0x180c1d6a8: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3990;

    // 0x180c1d6af: or r10, qword ptr [rbp - 0x38]
    r10 = t179;

    // 0x180c1d6bd: mov r8, qword ptr [rbp - 0x120]
    r8 = v4446;

    // 0x180c1d6c4: imul rdx, r8
    rdx = t180;

    // 0x180c1d6d2: imul rcx, rsi
    rcx = t181;

    // 0x180c1d6d6: sub rcx, rdi
    rcx = t182;

    // 0x180c1d6d9: add rdx, rcx
    rdx = t183;

    // 0x180c1d6dc: imul rdx, r10
    rdx = t184;

    // 0x180c1d6e0: add rax, rdx
    rax = t185;

    // 0x180c1d6e3: sub rcx, rdx
    rcx = t186;

    // 0x180c1d6e6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4578;

    // 0x180c1d6ed: mov r14, qword ptr [rbp - 0x30]
    r14 = v4308;

    // 0x180c1d6f1: or rdx, r14
    rdx = v6626;

    // 0x180c1d6f4: mov rsi, r8
    rsi = v6576;

    // 0x180c1d6f7: add rsi, rcx
    rsi = t187;

    // 0x180c1d6fa: imul rsi, rdx
    rsi = v6637;

    // 0x180c1d6fe: add rax, rsi
    rax = t188;

    // 0x180c1d701: sub rcx, rsi
    rcx = t189;

    // 0x180c1d709: mov rsi, qword ptr [rbp - 8]
    rsi = v5691;

    // 0x180c1d72a: mov rdi, rsi
    rdi = v6721;

    // 0x180c1d731: or r12, rdi
    r12 = v6676;

    // 0x180c1d734: mov r8, qword ptr [rbp - 0x118]
    r8 = v5481;

    // 0x180c1d75c: sete r9b
    r9 = t190;

    // 0x180c1d766: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3871;

    // 0x180c1d76d: mov r8, qword ptr [rbp - 0x40]
    r8 = v5945;

    // 0x180c1d778: mov r8, rsi
    r8 = v6810;

    // 0x180c1d7a1: or rdx, rsi
    rdx = v6874;

    // 0x180c1d7b2: add rsi, rcx
    rsi = t191;

    // 0x180c1d7b5: add rdx, rcx
    rdx = t192;

    // 0x180c1d7b8: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4752;

    // 0x180c1d7c0: add rax, rsi
    rax = v6649;

    // 0x180c1d7c3: sub rdx, rsi
    rdx = v6911;

    // 0x180c1d7c6: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5879;

    // 0x180c1d7d1: add rdx, rax
    rdx = v6925;

    // 0x180c1d7d8: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3483;

    // 0x180c1d7df: mov r11, qword ptr [rbp - 0x128]
    r11 = v4472;

    // 0x180c1d7e6: lea rax, [rdi + r11]
    rax = t193;

    // 0x180c1d7ea: imul rax, r10
    rax = t194;

    // 0x180c1d7ee: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4511;

    // 0x180c1d7f5: add rcx, rdi
    rcx = t195;

    // 0x180c1d7f8: sub rcx, rax
    rcx = t196;

    // 0x180c1d7fb: imul rcx, r14
    rcx = v6986;

    // 0x180c1d7ff: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3504;

    // 0x180c1d803: sub rdx, rax
    rdx = t197;

    // 0x180c1d806: sub rdx, rcx
    rdx = t198;

    // 0x180c1d80e: mov rsi, rdx
    rsi = v7016;

    // 0x180c1d81b: imul rdx, qword ptr [rbp - 0x108]
    rdx = t199;

    // 0x180c1d823: add rdx, qword ptr [rbp - 0x100]
    rdx = t200;

    // 0x180c1d82a: add rdx, rax
    rdx = t201;

    // 0x180c1d837: mov r9, qword ptr [rbp - 0x28]
    r9 = v3572;

    // 0x180c1d83e: add rdi, r12
    rdi = t202;

    // 0x180c1d845: sub rdi, rax
    rdi = t203;

    // 0x180c1d848: add rdx, rcx
    rdx = t204;

    // 0x180c1d84b: sub rdi, rcx
    rdi = t205;

    // 0x180c1d84e: add rdx, rsi
    rdx = v7082;

    // 0x180c1d851: mov rax, rdi
    rax = v7090;

    // 0x180c1d854: sub rax, rsi
    rax = v7106;

    // 0x180c1d861: add rax, rcx
    rax = t206;

    // 0x180c1d868: add rax, rdx
    rax = v7098;

    // 0x180c1d86b: mov r9, r8
    r9 = v6836;

    // 0x180c1d872: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4538;

    // 0x180c1d879: imul r13, rdx
    r13 = t207;

    // 0x180c1d887: imul rax, r13
    rax = t208;

    // 0x180c1d895: imul rcx, r13
    rcx = t209;

    // 0x180c1d899: sub rcx, rdx
    rcx = t210;

    // 0x180c1d89c: add rax, rdx
    rax = t211;

    // 0x180c1d8a9: imul rdx, r11
    rdx = t212;

    // 0x180c1d8ad: lea rsi, [rcx + r11]
    rsi = t213;

    // 0x180c1d8b1: imul rsi, r10
    rsi = t214;

    // 0x180c1d8b5: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2794;

    // 0x180c1d8bc: xor rdi, qword ptr [rbp - 0xf8]
    rdi = t215;

    // 0x180c1d8cd: imul r8, rdi
    r8 = t216;

    // 0x180c1d8d1: add rdi, rcx
    rdi = t217;

    // 0x180c1d8d4: sub rdi, rsi
    rdi = t218;

    // 0x180c1d8d7: add r8, rcx
    r8 = t219;

    // 0x180c1d8da: sub r8, rsi
    r8 = t220;

    // 0x180c1d8dd: add rdx, rcx
    rdx = t221;

    // 0x180c1d8e0: sub rdx, rsi
    rdx = t222;

    // 0x180c1d8e3: add rcx, r12
    rcx = t223;

    // 0x180c1d8e6: sub rcx, rsi
    rcx = t224;

    // 0x180c1d8e9: add rax, rsi
    rax = t225;

    // 0x180c1d8ec: imul rdi, r14
    rdi = v7220;

    // 0x180c1d8f0: sub r8, rdi
    r8 = t226;

    // 0x180c1d8f3: sub rdx, rdi
    rdx = t227;

    // 0x180c1d8f6: sub rcx, rdi
    rcx = t228;

    // 0x180c1d8f9: add rax, rdi
    rax = t229;

    // 0x180c1d8fc: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4578;

    // 0x180c1d907: sub rdx, r8
    rdx = v7296;

    // 0x180c1d90a: sub rcx, r8
    rcx = v7304;

    // 0x180c1d90d: add rax, r8
    rax = v7312;

    // 0x180c1d914: sub rcx, rdx
    rcx = v7334;

    // 0x180c1d917: add rax, rdx
    rax = v7342;

    // 0x180c1d924: add rcx, rdx
    rcx = t230;

    // 0x180c1d92b: add rax, rcx
    rax = v7362;

    // 0x180c1d935: mov rax, qword ptr [rbp - 0x160]
    rax = v3204;

    // 0x180c1d93c: or rax, qword ptr [rbp - 0x88]
    rax = t231;

    // 0x180c1d943: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3175;

    // 0x180c1d947: or rdx, rax
    rdx = t232;

    // 0x180c1d958: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4459;

    // 0x180c1d969: mov rax, qword ptr [rbp - 0x90]
    rax = v3356;

    // 0x180c1d970: sub rcx, rax
    rcx = t233;

    // 0x180c1d97d: add r8, rcx
    r8 = t234;

    // 0x180c1d980: imul r8, r10
    r8 = t235;

    // 0x180c1d984: add r8, rax
    r8 = t236;

    // 0x180c1d98b: mov rax, qword ptr [rbp - 0x148]
    rax = v4649;

    // 0x180c1d992: sub rax, r8
    rax = t237;

    // 0x180c1d99f: add rcx, rax
    rcx = t238;

    // 0x180c1d9a2: mov r8, rcx
    r8 = v7503;

    // 0x180c1d9af: mov r11, qword ptr [rbp - 0x10]
    r11 = v3234;

    // 0x180c1d9b3: imul r13, r11
    r13 = t239;

    // 0x180c1d9b7: mov rax, qword ptr [rbp - 0x38]
    rax = v3791;

    // 0x180c1d9bb: mov rsi, r14
    rsi = v6626;

    // 0x180c1d9be: or rax, r14
    rax = v7521;

    // 0x180c1d9c1: mov r15, r11
    r15 = v7515;

    // 0x180c1d9c4: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4089;

    // 0x180c1d9f2: add r14, r9
    r14 = v7559;

    // 0x180c1d9fd: sub r9, r14
    r9 = v7559;

    // 0x180c1da00: mov rcx, r9
    rcx = v7586;

    // 0x180c1da07: mov r15, rcx
    r15 = v7596;

    // 0x180c1da18: add rcx, r13
    rcx = t240;

    // 0x180c1da1b: imul rcx, r10
    rcx = t241;

    // 0x180c1da23: sub r13, rcx
    r13 = t242;

    // 0x180c1da30: add rcx, r13
    rcx = t243;

    // 0x180c1da33: imul rcx, rsi
    rcx = v7648;

    // 0x180c1da49: add r10, r9
    r10 = v7586;

    // 0x180c1da4c: sub r10, r15
    r10 = v7677;

    // 0x180c1da4f: mov r15, rdi
    r15 = v7320;

    // 0x180c1da68: imul r11, rsi
    r11 = t244;

    // 0x180c1da6c: sub r13, rcx
    r13 = t245;

    // 0x180c1da6f: add rsi, r13
    rsi = t246;

    // 0x180c1da7d: or r15, qword ptr [rbp - 0xb0]
    r15 = v3990;

    // 0x180c1da84: or r15, rax
    r15 = t247;

    // 0x180c1da96: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4485;

    // 0x180c1daa1: mov rax, rdx
    rax = v7414;

    // 0x180c1daa4: or rax, r15
    rax = t248;

    // 0x180c1dabd: add rdx, rcx
    rdx = v7771;

    // 0x180c1dac8: add rax, rdi
    rax = v7804;

    // 0x180c1dad5: mov r8, qword ptr [rbp - 0x138]
    r8 = v5215;

    // 0x180c1dae0: add rcx, rax
    rcx = v7812;

    // 0x180c1dae7: add rdx, rcx
    rdx = v7836;

    // 0x180c1daea: add rax, r8
    rax = v7822;

    // 0x180c1daed: sub rax, rcx
    rax = v7848;

    // 0x180c1daf0: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5879;

    // 0x180c1dafb: add rax, rdx
    rax = v7840;

    // 0x180c1dafe: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3871;

    // 0x180c1db16: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3462;

    // 0x180c1db1d: imul rax, rsi
    rax = t249;

    // 0x180c1db21: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3288;

    // 0x180c1db28: add rax, rcx
    rax = t250;

    // 0x180c1db2b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3275;

    // 0x180c1db32: sub rdx, rcx
    rdx = t251;

    // 0x180c1db3f: imul rcx, rsi
    rcx = t252;

    // 0x180c1db43: add rcx, rdx
    rcx = t253;

    // 0x180c1db46: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6029;

    // 0x180c1db4a: or rdx, qword ptr [rbp - 0x48]
    rdx = t254;

    // 0x180c1db4e: or rdx, r12
    rdx = v7935;

    // 0x180c1db55: mov rsi, r12
    rsi = v7864;

    // 0x180c1db58: imul rcx, rdx
    rcx = t255;

    // 0x180c1db5c: add rcx, rax
    rcx = t256;

    // 0x180c1db66: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4498;

    // 0x180c1db6d: mov rax, qword ptr [rbp - 0x168]
    rax = v4524;

    // 0x180c1db74: sub rdx, rax
    rdx = t257;

    // 0x180c1db77: imul rdx, r15
    rdx = t258;

    // 0x180c1db7b: add rdx, rax
    rdx = t259;

    // 0x180c1db9c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5665;

    // 0x180c1dba3: imul r8, rcx
    r8 = v8028;

    // 0x180c1dbab: mov r15, r8
    r15 = v8038;

    // 0x180c1dbbc: sub r8, rdx
    r8 = t260;

    // 0x180c1dbc9: add rcx, r8
    rcx = t261;

    // 0x180c1dbcc: sub rax, rdx
    rax = t262;

    // 0x180c1dbcf: add rax, r15
    rax = t263;

    // 0x180c1dbd6: add rdx, rcx
    rdx = v8001;

    // 0x180c1dbd9: sub rax, rcx
    rax = v8078;

    // 0x180c1dbe6: add rcx, rax
    rcx = t264;

    // 0x180c1dbed: add rcx, rdx
    rcx = v8090;

    // 0x180c1dbf7: mov r12, rdi
    r12 = v7878;

    // 0x180c1dbfa: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3398;

    // 0x180c1dc01: add rdx, qword ptr [rbp - 0xf8]
    rdx = t265;

    // 0x180c1dc08: imul rdx, qword ptr [rbp - 0x70]
    rdx = t266;

    // 0x180c1dc17: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4089;

    // 0x180c1dc22: add r15, r9
    r15 = v7586;

    // 0x180c1dc25: sub r9, r8
    r9 = v7586;

    // 0x180c1dc28: mov rax, qword ptr [rbp - 0x78]
    rax = v7048;

    // 0x180c1dc2c: add r9, rax
    r9 = v8179;

    // 0x180c1dc36: sub rax, rdx
    rax = t267;

    // 0x180c1dc43: add rcx, rax
    rcx = t268;

    // 0x180c1dc46: add rdx, qword ptr [rbp - 0x68]
    rdx = t269;

    // 0x180c1dc4e: mov rdi, rsi
    rdi = v7960;

    // 0x180c1dc51: add rdx, rcx
    rdx = v8215;

    // 0x180c1dc5c: mov rax, qword ptr [rbp - 0xe8]
    rax = v4511;

    // 0x180c1dc63: sub rax, r8
    rax = v8248;

    // 0x180c1dc66: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7942;

    // 0x180c1dc6a: imul rax, rbx
    rax = t270;

    // 0x180c1dc6e: add rax, r8
    rax = v8260;

    // 0x180c1dc83: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6521;

    // 0x180c1dc87: imul rax, rsi
    rax = t271;

    // 0x180c1dc8b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6510;

    // 0x180c1dc8f: add rax, rcx
    rax = t272;

    // 0x180c1dc92: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2794;

    // 0x180c1dc99: sub rdx, rcx
    rdx = t273;

    // 0x180c1dca6: imul rcx, rsi
    rcx = t274;

    // 0x180c1dcaa: add rcx, rdx
    rcx = t275;

    // 0x180c1dcad: imul rcx, rbx
    rcx = t276;

    // 0x180c1dcb1: add rcx, rax
    rcx = t277;

    // 0x180c1dcce: add rax, r8
    rax = v8157;

    // 0x180c1dcd1: add rax, r14
    rax = v7582;

    // 0x180c1dcd4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7596;

    // 0x180c1dcd8: add rax, rcx
    rax = v8370;

    // 0x180c1dcdb: sub r15, rcx
    r15 = v8163;

    // 0x180c1dcde: sub r9, rcx
    r9 = v8181;

    // 0x180c1dce1: add rax, r10
    rax = v7695;

    // 0x180c1dce4: sub r15, r10
    r15 = v8380;

    // 0x180c1dce7: sub r9, r10
    r9 = v8388;

    // 0x180c1dcea: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4752;

    // 0x180c1dcf2: add rax, r15
    rax = v8422;

    // 0x180c1dcf5: sub r9, r15
    r9 = v8412;

    // 0x180c1dd09: mov r10, rdi
    r10 = v8227;

    // 0x180c1dd0c: add r9, rax
    r9 = v8426;

    // 0x180c1dd17: mov rbx, qword ptr [rbp - 8]
    rbx = v7472;

    // 0x180c1dd1b: mov r8, qword ptr [rbp - 0x10]
    r8 = v7699;

    // 0x180c1dd29: sub rax, rbx
    rax = t278;

    // 0x180c1dd2c: sub rax, r8
    rax = v8483;

    // 0x180c1dd3d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4433;

    // 0x180c1dd44: add rbx, rdi
    rbx = t279;

    // 0x180c1dd4b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4459;

    // 0x180c1dd55: add r11, rdx
    r11 = t280;

    // 0x180c1dd58: sub rdx, rbx
    rdx = t281;

    // 0x180c1dd5b: add rdx, rcx
    rdx = t282;

    // 0x180c1dd5e: mov r9, rsi
    r9 = v8420;

    // 0x180c1dd65: sub rdx, r8
    rdx = v8555;

    // 0x180c1dd68: sub rdx, rax
    rdx = v8569;

    // 0x180c1dd75: add rsi, rdx
    rsi = t283;

    // 0x180c1dd82: add r8, qword ptr [rbp - 0x180]
    r8 = t284;

    // 0x180c1dd89: imul r8, qword ptr [rbp - 0xb0]
    r8 = t285;

    // 0x180c1dd91: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7736;

    // 0x180c1dd98: sub r13, rbx
    r13 = v7720;

    // 0x180c1dda5: add rcx, r13
    rcx = t286;

    // 0x180c1ddac: mov r15, r9
    r15 = v8563;

    // 0x180c1ddaf: sub r13, rcx
    r13 = v8611;

    // 0x180c1ddbc: add rdx, r13
    rdx = t287;

    // 0x180c1ddca: sub r9, r8
    r9 = t288;

    // 0x180c1ddd5: or r10, r15
    r10 = v8633;

    // 0x180c1ddd8: mov r15, qword ptr [rbp - 0x178]
    r15 = v4551;

    // 0x180c1dddf: mov r14, qword ptr [rbp - 0x150]
    r14 = v4570;

    // 0x180c1dde6: sub r14, r15
    r14 = v8684;

    // 0x180c1dded: add r10, r15
    r10 = v8682;

    // 0x180c1ddf8: mov r10, qword ptr [rbp - 8]
    r10 = v8510;

    // 0x180c1ddfc: add r10, qword ptr [rbp - 0x10]
    r10 = v8717;

    // 0x180c1de00: add r10, rax
    r10 = v8719;

    // 0x180c1de0d: add rax, r10
    rax = t289;

    // 0x180c1de10: add rax, rsi
    rax = v8737;

    // 0x180c1de1b: add rdi, r8
    rdi = t290;

    // 0x180c1de28: add rax, rdi
    rax = t291;

    // 0x180c1de2b: add rax, r9
    rax = v8774;

    // 0x180c1de36: add r11, qword ptr [rbp - 0x38]
    r11 = t292;

    // 0x180c1de3a: add r11, qword ptr [rbp - 0x30]
    r11 = t293;

    // 0x180c1de3e: add r11, rbx
    r11 = v8809;

    // 0x180c1de41: add r11, rcx
    r11 = v8817;

    // 0x180c1de44: add r11, rdx
    r11 = v8825;

    // 0x180c1de47: add r11, qword ptr [rbp - 0x40]
    r11 = t294;

    // 0x180c1de55: add rax, r11
    rax = t295;

    // 0x180c1de5f: pop rbp
    rbp = v2057;

    // 0x1803c3b66: mov rsp, r12
    rsp = v8139;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6132;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6947;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7130;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7384;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7870;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7966;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8120;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8229;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8264;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8329;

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
    rax = v8458;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8698;

    // 0x180185c29: mov r15, rdx
    r15 = v8901;

    // 0x180185c2c: mov r8, rcx
    r8 = v8899;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c39: movabs rdi, 0xda8aa3bc54ba75a2
    rdi = 0xda8aa3bc54ba75a2;

    // 0x180185c43: movabs rbx, 0xb38b666b71c4bab4
    rbx = 0xb38b666b71c4bab4;

    // 0x180185c57: movabs r13, 0x90ee114c7adda13d
    r13 = 0x90ee114c7adda13d;

    // 0x180185c61: movabs r12, 0x8a4e753cbffe7114
    r12 = 0x8a4e753cbffe7114;

    // 0x180185c75: mov rax, r15
    rax = v9067;

    // 0x180185c78: imul rax, rdx
    rax = t296;

    // 0x180185c7c: mov rbp, rax
    rbp = v9087;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t297;

    // 0x180185c83: mov rcx, rax
    rcx = v9087;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t298;

    // 0x180185c8a: shr rbp, cl
    rbp = t299;

    // 0x180185c8d: movabs rsi, 0x8a11b9ae6918ccfd
    rsi = 0x8a11b9ae6918ccfd;

    // 0x180185ca1: xor rbp, rax
    rbp = t300;

    // 0x180185cae: imul rbp, rdx
    rbp = t301;

    // 0x180185cb2: xor rbp, r15
    rbp = t302;

    // 0x180185cc3: mov rcx, rbp
    rcx = v9133;

    // 0x180185cc6: imul rcx, r12
    rcx = t303;

    // 0x180185cd1: neg rcx
    rcx = t304;

    // 0x180185ce7: imul rcx, rbp
    rcx = t305;

    // 0x180185cf2: neg rcx
    rcx = t306;

    // 0x180185cf5: mov rcx, qword ptr [rdx + rcx]
    rcx = 0x0;

    // 0x180185d03: imul rdx, rbp
    rdx = t307;

    // 0x180185d0e: neg rdx
    rdx = t308;

    // 0x180185d1a: mov rdx, rbp
    rdx = v9133;

    // 0x180185d1d: imul rdx, r13
    rdx = t309;

    // 0x180185d28: neg rdx
    rdx = t310;

    // 0x180185d2b: mov rdx, qword ptr [r8 + rdx]
    rdx = 0x0;

    // 0x180185d2f: imul rax, rbp
    rax = t311;

    // 0x180185d33: xor r14, r15
    r14 = t312;

    // 0x180185d36: xor r14, rax
    r14 = t313;

    // 0x180185d39: mov rax, rbp
    rax = v9133;

    // 0x180185d3c: imul rax, r9
    rax = t314;

    // 0x180185d47: sub r9, rax
    r9 = t315;

    // 0x180185d4a: mov r8, r14
    r8 = v9264;

    // 0x180185d4d: call r9
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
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
    *(uint8_t*)0x7fff001fee7f = t323;
    *(uint8_t*)0x7fff001fee7e = t324;
    *(uint8_t*)0x7fff001fee7d = t325;
    *(uint8_t*)0x7fff001fee7c = t326;
    *(uint8_t*)0x7fff001fee7b = t327;
    *(uint8_t*)0x7fff001fee7a = t328;
    *(uint8_t*)0x7fff001fee79 = t329;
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
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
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
    *(uint8_t*)0x7fff001feebf = t337;
    *(uint8_t*)0x7fff001feebe = t338;
    *(uint8_t*)0x7fff001feebd = t339;
    *(uint8_t*)0x7fff001feebc = t340;
    *(uint8_t*)0x7fff001feebb = t341;
    *(uint8_t*)0x7fff001feeba = t342;
    *(uint8_t*)0x7fff001feeb9 = t343;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t344;
    *(uint8_t*)0x7fff001feec6 = t345;
    *(uint8_t*)0x7fff001feec5 = t346;
    *(uint8_t*)0x7fff001feec4 = t347;
    *(uint8_t*)0x7fff001feec3 = t348;
    *(uint8_t*)0x7fff001feec2 = t349;
    *(uint8_t*)0x7fff001feec1 = t350;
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
    *(uint8_t*)0x7fff001feee7 = t351;
    *(uint8_t*)0x7fff001feee6 = t352;
    *(uint8_t*)0x7fff001feee5 = t353;
    *(uint8_t*)0x7fff001feee4 = t354;
    *(uint8_t*)0x7fff001feee3 = t355;
    *(uint8_t*)0x7fff001feee2 = t356;
    *(uint8_t*)0x7fff001feee1 = t357;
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
    *(uint8_t*)0x7fff001feeff = t358;
    *(uint8_t*)0x7fff001feefe = t359;
    *(uint8_t*)0x7fff001feefd = t360;
    *(uint8_t*)0x7fff001feefc = t361;
    *(uint8_t*)0x7fff001feefb = t362;
    *(uint8_t*)0x7fff001feefa = t363;
    *(uint8_t*)0x7fff001feef9 = t364;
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
    *(uint8_t*)0x7fff001fef0f = t365;
    *(uint8_t*)0x7fff001fef0e = t366;
    *(uint8_t*)0x7fff001fef0d = t367;
    *(uint8_t*)0x7fff001fef0c = t368;
    *(uint8_t*)0x7fff001fef0b = t369;
    *(uint8_t*)0x7fff001fef0a = t370;
    *(uint8_t*)0x7fff001fef09 = t371;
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
    *(uint8_t*)0x7fff001fef37 = t372;
    *(uint8_t*)0x7fff001fef36 = t373;
    *(uint8_t*)0x7fff001fef35 = t374;
    *(uint8_t*)0x7fff001fef34 = t375;
    *(uint8_t*)0x7fff001fef33 = t376;
    *(uint8_t*)0x7fff001fef32 = t377;
    *(uint8_t*)0x7fff001fef31 = t378;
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
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t386;
    *(uint8_t*)0x7fff001fef7e = t387;
    *(uint8_t*)0x7fff001fef7d = t388;
    *(uint8_t*)0x7fff001fef7c = t389;
    *(uint8_t*)0x7fff001fef7b = t390;
    *(uint8_t*)0x7fff001fef7a = t391;
    *(uint8_t*)0x7fff001fef79 = t392;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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
    *(uint8_t*)0x7fff001fefbf = t393;
    *(uint8_t*)0x7fff001fefbe = t394;
    *(uint8_t*)0x7fff001fefbd = t395;
    *(uint8_t*)0x7fff001fefbc = t396;
    *(uint8_t*)0x7fff001fefbb = t397;
    *(uint8_t*)0x7fff001fefba = t398;
    *(uint8_t*)0x7fff001fefb9 = t399;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180406fd6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801fb1f4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801fb205: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c1cb36: push rbp
    *(uint8_t*)0x7fff001fee37 = t393;
    *(uint8_t*)0x7fff001fee36 = t394;
    *(uint8_t*)0x7fff001fee35 = t395;
    *(uint8_t*)0x7fff001fee34 = t396;
    *(uint8_t*)0x7fff001fee33 = t397;
    *(uint8_t*)0x7fff001fee32 = t398;
    *(uint8_t*)0x7fff001fee31 = t399;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c1cb66: cmp r14, rax
    *(bytes<0>*)<sym> = 0xeb59838c9da1e8da;

    // 0x180c1cb98: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x180c1cb9c: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2815;

    // 0x180c1cc3a: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t400;
    *(uint8_t*)0x7fff001fed96 = t401;
    *(uint8_t*)0x7fff001fed95 = t402;
    *(uint8_t*)0x7fff001fed94 = t403;
    *(uint8_t*)0x7fff001fed93 = t404;
    *(uint8_t*)0x7fff001fed92 = t405;
    *(uint8_t*)0x7fff001fed91 = t406;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x180c1cc71: cmp rbx, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x180c1cc78: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3142;

    // 0x180c1cc97: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3175;

    // 0x180c1ccad: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3204;

    // 0x180c1ccbc: and r11d, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x180c1cce0: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t409;
    *(uint8_t*)0x7fff001fed66 = t410;
    *(uint8_t*)0x7fff001fed65 = t411;
    *(uint8_t*)0x7fff001fed64 = t412;
    *(uint8_t*)0x7fff001fed63 = t413;
    *(uint8_t*)0x7fff001fed62 = t414;
    *(uint8_t*)0x7fff001fed61 = t415;
    *(uint64_t*)0x7fff001fed60 = v3275;

    // 0x180c1cd29: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t416;
    *(uint8_t*)0x7fff001feda6 = t417;
    *(uint8_t*)0x7fff001feda5 = t418;
    *(uint8_t*)0x7fff001feda4 = t419;
    *(uint8_t*)0x7fff001feda3 = t420;
    *(uint8_t*)0x7fff001feda2 = t421;
    *(uint8_t*)0x7fff001feda1 = t422;
    *(uint64_t*)0x7fff001feda0 = v3356;

    // 0x180c1cd3d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x50;
    *(uint8_t*)0x7fff001fed26 = 0x89;
    *(uint8_t*)0x7fff001fed25 = 0x1d;
    *(uint8_t*)0x7fff001fed24 = 0x6c;
    *(uint8_t*)0x7fff001fed23 = 0x55;
    *(uint8_t*)0x7fff001fed22 = 0x78;
    *(uint8_t*)0x7fff001fed21 = 0x1d;
    *(uint64_t*)0x7fff001fed20 = v3378;

    // 0x180c1cd51: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x15;
    *(uint8_t*)0x7fff001fecae = 0x22;
    *(uint8_t*)0x7fff001fecad = 0x96;
    *(uint8_t*)0x7fff001fecac = 0x5;
    *(uint8_t*)0x7fff001fecab = 0x70;
    *(uint8_t*)0x7fff001fecaa = 0x14;
    *(uint8_t*)0x7fff001feca9 = 0x2b;
    *(uint64_t*)0x7fff001feca8 = v3398;

    // 0x180c1cd60: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t423;
    *(uint8_t*)0x7fff001fedce = t424;
    *(uint8_t*)0x7fff001fedcd = t425;
    *(uint8_t*)0x7fff001fedcc = t426;
    *(uint8_t*)0x7fff001fedcb = t427;
    *(uint8_t*)0x7fff001fedca = t428;
    *(uint8_t*)0x7fff001fedc9 = t429;
    *(uint64_t*)0x7fff001fedc8 = v3419;

    // 0x180c1cd64: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t430;
    *(uint8_t*)0x7fff001fee26 = t431;
    *(uint8_t*)0x7fff001fee25 = t432;
    *(uint8_t*)0x7fff001fee24 = t433;
    *(uint8_t*)0x7fff001fee23 = t434;
    *(uint8_t*)0x7fff001fee22 = t435;
    *(uint8_t*)0x7fff001fee21 = t436;
    *(uint64_t*)0x7fff001fee20 = v3234;

    // 0x180c1cd6b: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t437;
    *(uint8_t*)0x7fff001fed36 = t438;
    *(uint8_t*)0x7fff001fed35 = t439;
    *(uint8_t*)0x7fff001fed34 = t440;
    *(uint8_t*)0x7fff001fed33 = t441;
    *(uint8_t*)0x7fff001fed32 = t442;
    *(uint8_t*)0x7fff001fed31 = t443;
    *(uint64_t*)0x7fff001fed30 = v3288;

    // 0x180c1cd76: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t444;
    *(uint8_t*)0x7fff001fed2e = t445;
    *(uint8_t*)0x7fff001fed2d = t446;
    *(uint8_t*)0x7fff001fed2c = t447;
    *(uint8_t*)0x7fff001fed2b = t448;
    *(uint8_t*)0x7fff001fed2a = t449;
    *(uint8_t*)0x7fff001fed29 = t450;
    *(uint64_t*)0x7fff001fed28 = v3462;

    // 0x180c1cd8e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t451;
    *(uint8_t*)0x7fff001fecf6 = t452;
    *(uint8_t*)0x7fff001fecf5 = t453;
    *(uint8_t*)0x7fff001fecf4 = t454;
    *(uint8_t*)0x7fff001fecf3 = t455;
    *(uint8_t*)0x7fff001fecf2 = t456;
    *(uint8_t*)0x7fff001fecf1 = t457;
    *(uint64_t*)0x7fff001fecf0 = v3483;

    // 0x180c1cd9d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t458;
    *(uint8_t*)0x7fff001fedbe = t459;
    *(uint8_t*)0x7fff001fedbd = t460;
    *(uint8_t*)0x7fff001fedbc = t461;
    *(uint8_t*)0x7fff001fedbb = t462;
    *(uint8_t*)0x7fff001fedba = t463;
    *(uint8_t*)0x7fff001fedb9 = t464;
    *(uint64_t*)0x7fff001fedb8 = v3504;

    // 0x180c1cdc0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x12e91558dd83df9d;

    // 0x180c1cdd3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x12e91558dd83df9e;

    // 0x180c1ce77: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t465;
    *(uint8_t*)0x7fff001fedd6 = t466;
    *(uint8_t*)0x7fff001fedd5 = t467;
    *(uint8_t*)0x7fff001fedd4 = t468;
    *(uint8_t*)0x7fff001fedd3 = t469;
    *(uint8_t*)0x7fff001fedd2 = t470;
    *(uint8_t*)0x7fff001fedd1 = t471;
    *(uint64_t*)0x7fff001fedd0 = v3731;

    // 0x180c1ce92: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t472;
    *(uint8_t*)0x7fff001fedc6 = t473;
    *(uint8_t*)0x7fff001fedc5 = t474;
    *(uint8_t*)0x7fff001fedc4 = t475;
    *(uint8_t*)0x7fff001fedc3 = t476;
    *(uint8_t*)0x7fff001fedc2 = t477;
    *(uint8_t*)0x7fff001fedc1 = t478;
    *(uint64_t*)0x7fff001fedc0 = v3771;

    // 0x180c1ce9a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3791;

    // 0x180c1cec9: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t479;
    *(uint8_t*)0x7fff001fed3e = t480;
    *(uint8_t*)0x7fff001fed3d = t481;
    *(uint8_t*)0x7fff001fed3c = t482;
    *(uint8_t*)0x7fff001fed3b = t483;
    *(uint8_t*)0x7fff001fed3a = t484;
    *(uint8_t*)0x7fff001fed39 = t485;
    *(uint64_t*)0x7fff001fed38 = v3582;

    // 0x180c1cf07: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t486;
    *(uint8_t*)0x7fff001fedde = t487;
    *(uint8_t*)0x7fff001feddd = t488;
    *(uint8_t*)0x7fff001feddc = t489;
    *(uint8_t*)0x7fff001feddb = t490;
    *(uint8_t*)0x7fff001fedda = t491;
    *(uint8_t*)0x7fff001fedd9 = t492;
    *(uint64_t*)0x7fff001fedd8 = v3923;

    // 0x180c1cf11: movzx edi, bl
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x180c1cf39: and r14d, edi
    *(bytes<0>*)<sym> = t495;

    // 0x180c1cf3c: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t496;
    *(uint8_t*)0x7fff001fed86 = t497;
    *(uint8_t*)0x7fff001fed85 = t498;
    *(uint8_t*)0x7fff001fed84 = t499;
    *(uint8_t*)0x7fff001fed83 = t500;
    *(uint8_t*)0x7fff001fed82 = t501;
    *(uint8_t*)0x7fff001fed81 = t502;
    *(uint64_t*)0x7fff001fed80 = v3990;

    // 0x180c1cf4d: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t503;
    *(uint8_t*)0x7fff001fecb6 = t504;
    *(uint8_t*)0x7fff001fecb5 = t505;
    *(uint8_t*)0x7fff001fecb4 = t506;
    *(uint8_t*)0x7fff001fecb3 = t507;
    *(uint8_t*)0x7fff001fecb2 = t508;
    *(uint8_t*)0x7fff001fecb1 = t509;
    *(uint64_t*)0x7fff001fecb0 = v4019;

    // 0x180c1cf78: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x106d88f8ea687826;

    // 0x180c1d032: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x6c;
    *(uint8_t*)0x7fff001fee0e = 0x9d;
    *(uint8_t*)0x7fff001fee0d = 0xde;
    *(uint8_t*)0x7fff001fee0c = 0x58;
    *(uint8_t*)0x7fff001fee0b = 0xb9;
    *(uint8_t*)0x7fff001fee0a = 0x6a;
    *(uint8_t*)0x7fff001fee09 = 0xd8;
    *(uint64_t*)0x7fff001fee08 = v3572;

    // 0x180c1d04a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4308;

    // 0x180c1d069: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4089;

    // 0x180c1d09f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe471d6b10e58a9e6;

    // 0x180c1d0a2: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v3871;

    // 0x180c1d0ac: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x1e;
    *(uint8_t*)0x7fff001fed8e = 0x1b;
    *(uint8_t*)0x7fff001fed8d = 0xb0;
    *(uint8_t*)0x7fff001fed8c = 0xfe;
    *(uint8_t*)0x7fff001fed8b = 0x7a;
    *(uint8_t*)0x7fff001fed8a = 0x54;
    *(uint8_t*)0x7fff001fed89 = 0x2;
    *(uint64_t*)0x7fff001fed88 = v4433;

    // 0x180c1d0b7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t510;
    *(uint8_t*)0x7fff001fed16 = t511;
    *(uint8_t*)0x7fff001fed15 = t512;
    *(uint8_t*)0x7fff001fed14 = t513;
    *(uint8_t*)0x7fff001fed13 = t514;
    *(uint8_t*)0x7fff001fed12 = t515;
    *(uint8_t*)0x7fff001fed11 = t516;
    *(uint64_t*)0x7fff001fed10 = v4446;

    // 0x180c1d0c2: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v4459;

    // 0x180c1d0d0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t517;
    *(uint8_t*)0x7fff001fed0e = t518;
    *(uint8_t*)0x7fff001fed0d = t519;
    *(uint8_t*)0x7fff001fed0c = t520;
    *(uint8_t*)0x7fff001fed0b = t521;
    *(uint8_t*)0x7fff001fed0a = t522;
    *(uint8_t*)0x7fff001fed09 = t523;
    *(uint64_t*)0x7fff001fed08 = v4472;

    // 0x180c1d0de: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4485;

    // 0x180c1d0ec: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t524;
    *(uint8_t*)0x7fff001fecc6 = t525;
    *(uint8_t*)0x7fff001fecc5 = t526;
    *(uint8_t*)0x7fff001fecc4 = t527;
    *(uint8_t*)0x7fff001fecc3 = t528;
    *(uint8_t*)0x7fff001fecc2 = t529;
    *(uint8_t*)0x7fff001fecc1 = t530;
    *(uint64_t*)0x7fff001fecc0 = v4498;

    // 0x180c1d0fa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v4511;

    // 0x180c1d108: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t531;
    *(uint8_t*)0x7fff001fecce = t532;
    *(uint8_t*)0x7fff001feccd = t533;
    *(uint8_t*)0x7fff001feccc = t534;
    *(uint8_t*)0x7fff001feccb = t535;
    *(uint8_t*)0x7fff001fecca = t536;
    *(uint8_t*)0x7fff001fecc9 = t537;
    *(uint64_t*)0x7fff001fecc8 = v4524;

    // 0x180c1d10f: mov eax, dword ptr [rsi + 0x178]
    *(bytes<0>*)<sym> = t538;

    // 0x180c1d115: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t539;
    *(uint8_t*)0x7fff001fed06 = t540;
    *(uint8_t*)0x7fff001fed05 = t541;
    *(uint8_t*)0x7fff001fed04 = t542;
    *(uint8_t*)0x7fff001fed03 = t397;
    *(uint8_t*)0x7fff001fed02 = t398;
    *(uint8_t*)0x7fff001fed01 = t399;
    *(uint64_t*)0x7fff001fed00 = v4538;

    // 0x180c1d123: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4551;

    // 0x180c1d14e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4578;

    // 0x180c1d184: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0xc;
    *(uint8_t*)0x7fff001fecee = 0xc9;
    *(uint8_t*)0x7fff001feced = 0xf2;
    *(uint8_t*)0x7fff001fecec = 0xa4;
    *(uint8_t*)0x7fff001feceb = 0x19;
    *(uint8_t*)0x7fff001fecea = 0x45;
    *(uint8_t*)0x7fff001fece9 = 0x2c;
    *(uint64_t*)0x7fff001fece8 = v4649;

    // 0x180c1d191: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t543;
    *(uint8_t*)0x7fff001fedf6 = t544;
    *(uint8_t*)0x7fff001fedf5 = t545;
    *(uint8_t*)0x7fff001fedf4 = t546;
    *(uint8_t*)0x7fff001fedf3 = t547;
    *(uint8_t*)0x7fff001fedf2 = t548;
    *(uint8_t*)0x7fff001fedf1 = t549;
    *(uint64_t*)0x7fff001fedf0 = v4325;

    // 0x180c1d1a9: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4706;

    // 0x180c1d1cc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4752;

    // 0x180c1d1e4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t550;
    *(uint8_t*)0x7fff001fedee = t551;
    *(uint8_t*)0x7fff001feded = t552;
    *(uint8_t*)0x7fff001fedec = t553;
    *(uint8_t*)0x7fff001fedeb = t554;
    *(uint8_t*)0x7fff001fedea = t555;
    *(uint8_t*)0x7fff001fede9 = t556;
    *(uint64_t*)0x7fff001fede8 = v4779;

    // 0x180c1d2e1: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4570;

    // 0x180c1d2fc: cmp esi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180c1d307: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d320: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5196;

    // 0x180c1d40d: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5481;

    // 0x180c1d416: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5215;

    // 0x180c1d422: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d461: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d467: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d486: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5665;

    // 0x180c1d4a0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5691;

    // 0x180c1d4bd: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x63;
    *(uint32_t*)0x7fff001fed7c = 0x63;

    // 0x180c1d4dc: cmp edi, eax
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x180c1d4e4: test ecx, ecx
    *(bytes<0>*)<sym> = 0x7ffc0;

    // 0x180c1d4ea: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x63;

    // 0x180c1d4f1: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfff80201;

    // 0x180c1d52d: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5879;

    // 0x180c1d537: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t557;
    *(uint8_t*)0x7fff001fedf6 = t558;
    *(uint8_t*)0x7fff001fedf5 = t559;
    *(uint8_t*)0x7fff001fedf4 = t560;
    *(uint8_t*)0x7fff001fedf3 = t561;
    *(uint8_t*)0x7fff001fedf2 = t562;
    *(uint8_t*)0x7fff001fedf1 = t563;
    *(uint64_t*)0x7fff001fedf0 = v5945;

    // 0x180c1d564: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6011;

    // 0x180c1d56c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6029;

    // 0x180c1d570: movzx eax, cl
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x180c1d576: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t566;
    *(uint8_t*)0x7fff001fedc6 = t567;
    *(uint8_t*)0x7fff001fedc5 = t568;
    *(uint8_t*)0x7fff001fedc4 = t569;
    *(uint8_t*)0x7fff001fedc3 = t570;
    *(uint8_t*)0x7fff001fedc2 = t571;
    *(uint8_t*)0x7fff001fedc1 = t572;
    *(uint64_t*)0x7fff001fedc0 = v6051;

    // 0x180c1d589: mov eax, esi
    *(bytes<0>*)<sym> = t573;

    // 0x180c1d592: or eax, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x180c1d594: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t575;

    // 0x180c1d59e: sub r9d, eax
    *(bytes<0>*)<sym> = t576;

    // 0x180c1d5b2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xea;
    *(uint8_t*)0x7fff001fedce = 0xdd;
    *(uint8_t*)0x7fff001fedcd = 0x69;
    *(uint8_t*)0x7fff001fedcc = 0xfa;
    *(uint8_t*)0x7fff001fedcb = 0x8f;
    *(uint8_t*)0x7fff001fedca = 0xeb;
    *(uint8_t*)0x7fff001fedc9 = 0xd4;
    *(uint64_t*)0x7fff001fedc8 = v6113;

    // 0x180c1d5be: mov edi, esi
    *(bytes<0>*)<sym> = t573;

    // 0x180c1d5c0: and edi, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x180c1d5c2: and edx, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x180c1d5c4: and r9d, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x180c1d5d1: mov r11d, ecx
    *(bytes<0>*)<sym> = t580;

    // 0x180c1d5d4: and r11d, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x180c1d5e1: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t582;

    // 0x180c1d5e5: or ecx, r13d
    *(bytes<0>*)<sym> = t583;

    // 0x180c1d5ea: cmp edi, edx
    *(bytes<0>*)<sym> = t584;

    // 0x180c1d5f3: cmp r9d, edx
    *(bytes<0>*)<sym> = t585;

    // 0x180c1d5fa: add r8d, esi
    *(bytes<0>*)<sym> = t586;

    // 0x180c1d600: and edx, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x180c1d602: sub r8d, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x180c1d605: sub r8d, r14d
    *(bytes<0>*)<sym> = t589;

    // 0x180c1d608: and ebx, r8d
    *(bytes<0>*)<sym> = t590;

    // 0x180c1d61d: mov r8d, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x180c1d620: or r8d, edi
    *(bytes<0>*)<sym> = t592;

    // 0x180c1d625: cmp r11d, edx
    *(bytes<0>*)<sym> = t593;

    // 0x180c1d62b: add r13d, esi
    *(bytes<0>*)<sym> = t594;

    // 0x180c1d631: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t595;

    // 0x180c1d63c: and r11d, esi
    *(bytes<0>*)<sym> = t596;

    // 0x180c1d63f: or r11d, eax
    *(bytes<0>*)<sym> = t597;

    // 0x180c1d644: cmp ebx, edx
    *(bytes<0>*)<sym> = t598;

    // 0x180c1d649: add ecx, r14d
    *(bytes<0>*)<sym> = t599;

    // 0x180c1d64c: neg ecx
    *(bytes<0>*)<sym> = t600;

    // 0x180c1d650: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t601;

    // 0x180c1d659: and edx, r14d
    *(bytes<0>*)<sym> = t602;

    // 0x180c1d65c: or edx, eax
    *(bytes<0>*)<sym> = t603;

    // 0x180c1d65e: add edx, r8d
    *(bytes<0>*)<sym> = t604;

    // 0x180c1d661: add r10d, edi
    *(bytes<0>*)<sym> = t605;

    // 0x180c1d664: add r10d, r11d
    *(bytes<0>*)<sym> = t606;

    // 0x180c1d667: sub r10d, edx
    *(bytes<0>*)<sym> = t607;

    // 0x180c1d69a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t608;
    *(uint8_t*)0x7fff001fedd6 = t609;
    *(uint8_t*)0x7fff001fedd5 = t610;
    *(uint8_t*)0x7fff001fedd4 = t611;
    *(uint8_t*)0x7fff001fedd3 = t612;
    *(uint8_t*)0x7fff001fedd2 = t613;
    *(uint8_t*)0x7fff001fedd1 = t614;
    *(uint64_t*)0x7fff001fedd0 = v6521;

    // 0x180c1d6a4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t615;
    *(uint8_t*)0x7fff001fedde = t616;
    *(uint8_t*)0x7fff001feddd = t617;
    *(uint8_t*)0x7fff001feddc = t618;
    *(uint8_t*)0x7fff001feddb = t619;
    *(uint8_t*)0x7fff001fedda = t620;
    *(uint8_t*)0x7fff001fedd9 = t621;
    *(uint64_t*)0x7fff001fedd8 = v6510;

    // 0x180c1d719: cmp esi, edx
    *(bytes<0>*)<sym> = 0x63;

    // 0x180c1d720: cmp r12d, esi
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x180c1d745: cmp dword ptr [rbp - 0xb4], 0x63
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d763: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d771: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t622;
    *(uint8_t*)0x7fff001fee46 = t623;
    *(uint8_t*)0x7fff001fee45 = t624;
    *(uint8_t*)0x7fff001fee44 = t625;
    *(uint8_t*)0x7fff001fee43 = t626;
    *(uint8_t*)0x7fff001fee42 = t627;
    *(uint8_t*)0x7fff001fee41 = t628;
    *(uint64_t*)0x7fff001fee40 = v6812;

    // 0x180c1d774: mov qword ptr [rsi + 8], r15
    *(uint8_t*)0x7fff001fee4f = t629;
    *(uint8_t*)0x7fff001fee4e = t630;
    *(uint8_t*)0x7fff001fee4d = t631;
    *(uint8_t*)0x7fff001fee4c = t632;
    *(uint8_t*)0x7fff001fee4b = t633;
    *(uint8_t*)0x7fff001fee4a = t634;
    *(uint8_t*)0x7fff001fee49 = t635;
    *(uint64_t*)0x7fff001fee48 = v6132;

    // 0x180c1d7d4: mov qword ptr [r8 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t636;
    *(uint8_t*)0x7fff001fee7e = t637;
    *(uint8_t*)0x7fff001fee7d = t638;
    *(uint8_t*)0x7fff001fee7c = t639;
    *(uint8_t*)0x7fff001fee7b = t640;
    *(uint8_t*)0x7fff001fee7a = t641;
    *(uint8_t*)0x7fff001fee79 = t642;
    *(uint64_t*)0x7fff001fee78 = v6947;

    // 0x180c1d841: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0xe5;
    *(uint8_t*)0x7fff001fedbe = 0xfd;
    *(uint8_t*)0x7fff001fedbd = 0xe8;
    *(uint8_t*)0x7fff001fedbc = 0x94;
    *(uint8_t*)0x7fff001fedbb = 0xf1;
    *(uint8_t*)0x7fff001fedba = 0xc2;
    *(uint8_t*)0x7fff001fedb9 = 0xb9;
    *(uint64_t*)0x7fff001fedb8 = v7048;

    // 0x180c1d86e: mov qword ptr [r8 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t643;
    *(uint8_t*)0x7fff001feebe = t644;
    *(uint8_t*)0x7fff001feebd = t645;
    *(uint8_t*)0x7fff001feebc = t646;
    *(uint8_t*)0x7fff001feebb = t647;
    *(uint8_t*)0x7fff001feeba = t648;
    *(uint8_t*)0x7fff001feeb9 = t649;
    *(uint64_t*)0x7fff001feeb8 = v7130;

    // 0x180c1d92e: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t650;
    *(uint8_t*)0x7fff001feec6 = t651;
    *(uint8_t*)0x7fff001feec5 = t652;
    *(uint8_t*)0x7fff001feec4 = t653;
    *(uint8_t*)0x7fff001feec3 = t654;
    *(uint8_t*)0x7fff001feec2 = t655;
    *(uint8_t*)0x7fff001feec1 = t656;
    *(uint64_t*)0x7fff001feec0 = v7384;

    // 0x180c1d987: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t657;
    *(uint8_t*)0x7fff001fee2e = t658;
    *(uint8_t*)0x7fff001fee2d = t659;
    *(uint8_t*)0x7fff001fee2c = t660;
    *(uint8_t*)0x7fff001fee2b = t661;
    *(uint8_t*)0x7fff001fee2a = t662;
    *(uint8_t*)0x7fff001fee29 = t663;
    *(uint64_t*)0x7fff001fee28 = v7472;

    // 0x180c1d9cf: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7536;

    // 0x180c1d9f5: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t664;
    *(uint8_t*)0x7fff001fedee = t665;
    *(uint8_t*)0x7fff001feded = t666;
    *(uint8_t*)0x7fff001fedec = t667;
    *(uint8_t*)0x7fff001fedeb = t668;
    *(uint8_t*)0x7fff001fedea = t669;
    *(uint8_t*)0x7fff001fede9 = t670;
    *(uint64_t*)0x7fff001fede8 = v6567;

    // 0x180c1da0a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7596;

    // 0x180c1da1f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t671;
    *(uint8_t*)0x7fff001fedfe = t672;
    *(uint8_t*)0x7fff001fedfd = t673;
    *(uint8_t*)0x7fff001fedfc = t674;
    *(uint8_t*)0x7fff001fedfb = t675;
    *(uint8_t*)0x7fff001fedfa = t676;
    *(uint8_t*)0x7fff001fedf9 = t677;
    *(uint64_t*)0x7fff001fedf8 = v7623;

    // 0x180c1da37: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t678;
    *(uint8_t*)0x7fff001fee06 = t679;
    *(uint8_t*)0x7fff001fee05 = t680;
    *(uint8_t*)0x7fff001fee04 = t681;
    *(uint8_t*)0x7fff001fee03 = t682;
    *(uint8_t*)0x7fff001fee02 = t683;
    *(uint8_t*)0x7fff001fee01 = t684;
    *(uint64_t*)0x7fff001fee00 = v7656;

    // 0x180c1da5a: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7699;

    // 0x180c1da76: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7736;

    // 0x180c1db05: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7870;

    // 0x180c1db51: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t685;
    *(uint8_t*)0x7fff001fee16 = t686;
    *(uint8_t*)0x7fff001fee15 = t687;
    *(uint8_t*)0x7fff001fee14 = t688;
    *(uint8_t*)0x7fff001fee13 = t689;
    *(uint8_t*)0x7fff001fee12 = t690;
    *(uint8_t*)0x7fff001fee11 = t691;
    *(uint64_t*)0x7fff001fee10 = v7942;

    // 0x180c1db5f: mov qword ptr [rdi + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t692;
    *(uint8_t*)0x7fff001feefe = t693;
    *(uint8_t*)0x7fff001feefd = t694;
    *(uint8_t*)0x7fff001feefc = t695;
    *(uint8_t*)0x7fff001feefb = t696;
    *(uint8_t*)0x7fff001feefa = t697;
    *(uint8_t*)0x7fff001feef9 = t698;
    *(uint64_t*)0x7fff001feef8 = v7966;

    // 0x180c1dbf0: mov qword ptr [rdi + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t699;
    *(uint8_t*)0x7fff001fef0e = t700;
    *(uint8_t*)0x7fff001fef0d = t701;
    *(uint8_t*)0x7fff001fef0c = t702;
    *(uint8_t*)0x7fff001fef0b = t703;
    *(uint8_t*)0x7fff001fef0a = t704;
    *(uint8_t*)0x7fff001fef09 = t705;
    *(uint64_t*)0x7fff001fef08 = v8120;

    // 0x180c1dc54: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t706;
    *(uint8_t*)0x7fff001fef36 = t707;
    *(uint8_t*)0x7fff001fef35 = t708;
    *(uint8_t*)0x7fff001fef34 = t709;
    *(uint8_t*)0x7fff001fef33 = t710;
    *(uint8_t*)0x7fff001fef32 = t711;
    *(uint8_t*)0x7fff001fef31 = t712;
    *(uint64_t*)0x7fff001fef30 = v8229;

    // 0x180c1dc71: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t713;
    *(uint8_t*)0x7fff001fef3e = t714;
    *(uint8_t*)0x7fff001fef3d = t715;
    *(uint8_t*)0x7fff001fef3c = t716;
    *(uint8_t*)0x7fff001fef3b = t717;
    *(uint8_t*)0x7fff001fef3a = t718;
    *(uint8_t*)0x7fff001fef39 = t719;
    *(uint64_t*)0x7fff001fef38 = v8264;

    // 0x180c1dcb4: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t720;
    *(uint8_t*)0x7fff001fef66 = t721;
    *(uint8_t*)0x7fff001fef65 = t722;
    *(uint8_t*)0x7fff001fef64 = t723;
    *(uint8_t*)0x7fff001fef63 = t724;
    *(uint8_t*)0x7fff001fef62 = t725;
    *(uint8_t*)0x7fff001fef61 = t726;
    *(uint64_t*)0x7fff001fef60 = v8329;

    // 0x180c1dd0f: mov qword ptr [r12 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v8458;

    // 0x180c1dd47: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t727;
    *(uint8_t*)0x7fff001fee2e = t728;
    *(uint8_t*)0x7fff001fee2d = t729;
    *(uint8_t*)0x7fff001fee2c = t730;
    *(uint8_t*)0x7fff001fee2b = t731;
    *(uint8_t*)0x7fff001fee2a = t732;
    *(uint8_t*)0x7fff001fee29 = t733;
    *(uint64_t*)0x7fff001fee28 = v8510;

    // 0x180c1ddf0: mov qword ptr [r12 + 0x190], r10
    *(uint64_t*)0x7fff001fefd0 = v8698;

    // 0x180c1de13: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t734;
    *(uint8_t*)0x7fff001fefde = t735;
    *(uint8_t*)0x7fff001fefdd = t736;
    *(uint8_t*)0x7fff001fefdc = t737;
    *(uint8_t*)0x7fff001fefdb = t738;
    *(uint8_t*)0x7fff001fefda = t739;
    *(uint8_t*)0x7fff001fefd9 = t740;
    *(uint64_t*)0x7fff001fefd8 = v8745;

    // 0x180c1de2e: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t741;
    *(uint8_t*)0x7fff001fefe6 = t742;
    *(uint8_t*)0x7fff001fefe5 = t743;
    *(uint8_t*)0x7fff001fefe4 = t744;
    *(uint8_t*)0x7fff001fefe3 = t745;
    *(uint8_t*)0x7fff001fefe2 = t746;
    *(uint8_t*)0x7fff001fefe1 = t747;
    *(uint64_t*)0x7fff001fefe0 = v8782;

    // 0x1803c3b69: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x1803c3b6e;

    // 0x1803c3b76: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x1803c3b7b;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t748;
    *(uint8_t*)0x7fff001feff6 = t749;
    *(uint8_t*)0x7fff001feff5 = t750;
    *(uint8_t*)0x7fff001feff4 = t751;
    *(uint8_t*)0x7fff001feff3 = t752;
    *(uint8_t*)0x7fff001feff2 = t753;
    *(uint8_t*)0x7fff001feff1 = t754;
    *(uint64_t*)0x7fff001feff0 = v8907;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t755;
    *(uint8_t*)0x7fff001fefee = t756;
    *(uint8_t*)0x7fff001fefed = t757;
    *(uint8_t*)0x7fff001fefec = t758;
    *(uint8_t*)0x7fff001fefeb = t759;
    *(uint8_t*)0x7fff001fefea = t760;
    *(uint8_t*)0x7fff001fefe9 = t761;
    *(uint64_t*)0x7fff001fefe8 = v8911;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t762;
    *(uint8_t*)0x7fff001fefe6 = t763;
    *(uint8_t*)0x7fff001fefe5 = t764;
    *(uint8_t*)0x7fff001fefe4 = t765;
    *(uint8_t*)0x7fff001fefe3 = t766;
    *(uint8_t*)0x7fff001fefe2 = t767;
    *(uint8_t*)0x7fff001fefe1 = t768;
    *(uint64_t*)0x7fff001fefe0 = v8931;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = t769;
    *(uint8_t*)0x7fff001fefde = t770;
    *(uint8_t*)0x7fff001fefdd = t771;
    *(uint8_t*)0x7fff001fefdc = t772;
    *(uint8_t*)0x7fff001fefdb = t773;
    *(uint8_t*)0x7fff001fefda = t774;
    *(uint8_t*)0x7fff001fefd9 = t775;
    *(uint64_t*)0x7fff001fefd8 = v8921;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t776;
    *(uint8_t*)0x7fff001fefd6 = t777;
    *(uint8_t*)0x7fff001fefd5 = t778;
    *(uint8_t*)0x7fff001fefd4 = t779;
    *(uint8_t*)0x7fff001fefd3 = t780;
    *(uint8_t*)0x7fff001fefd2 = t781;
    *(uint8_t*)0x7fff001fefd1 = t782;
    *(uint64_t*)0x7fff001fefd0 = v8927;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t783;
    *(uint8_t*)0x7fff001fefce = t784;
    *(uint8_t*)0x7fff001fefcd = t785;
    *(uint8_t*)0x7fff001fefcc = t786;
    *(uint8_t*)0x7fff001fefcb = t787;
    *(uint8_t*)0x7fff001fefca = t788;
    *(uint8_t*)0x7fff001fefc9 = t789;
    *(uint64_t*)0x7fff001fefc8 = v8885;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t790;
    *(uint8_t*)0x7fff001fefc6 = t791;
    *(uint8_t*)0x7fff001fefc5 = t792;
    *(uint8_t*)0x7fff001fefc4 = t793;
    *(uint8_t*)0x7fff001fefc3 = t794;
    *(uint8_t*)0x7fff001fefc2 = t795;
    *(uint8_t*)0x7fff001fefc1 = t796;
    *(uint64_t*)0x7fff001fefc0 = v8941;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t797;
    *(uint8_t*)0x7fff001fefbe = t798;
    *(uint8_t*)0x7fff001fefbd = t799;
    *(uint8_t*)0x7fff001fefbc = t800;
    *(uint8_t*)0x7fff001fefbb = t801;
    *(uint8_t*)0x7fff001fefba = t802;
    *(uint8_t*)0x7fff001fefb9 = t803;
    *(uint64_t*)0x7fff001fefb8 = v8919;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v9069;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t804;
    *(uint8_t*)0x7fff001fef9e = t805;
    *(uint8_t*)0x7fff001fef9d = t806;
    *(uint8_t*)0x7fff001fef9c = t807;
    *(uint8_t*)0x7fff001fef9b = t808;
    *(uint8_t*)0x7fff001fef9a = t809;
    *(uint8_t*)0x7fff001fef99 = t810;
    *(uint64_t*)0x7fff001fef98 = v9069;

    // 0x180185cd8: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9175;

    // 0x180185d15: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9222;

    // 0x180185d4d: call r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5d;
    *(uint64_t*)0x7fff001fef68 = 0x180185d50;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0xa7a9e26ed3947570: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0xa7a9e26ed3947572: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;
```
