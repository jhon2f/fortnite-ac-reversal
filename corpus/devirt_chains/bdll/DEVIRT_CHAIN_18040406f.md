# Devirtualized pseudocode — chain bdll_18040406f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040406f` |
| seed | `0xeada67ec394c7d6d` |
| insns_emulated | `4000` |
| expected_insns | `1726` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x89c42310d31981d9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1620 |
| raw mem_writes | 6133 |
| stmts after lifting | 3497 |
| constant-only writes before fold | 2115 |
| constant-only writes after fold  | 2115 |
| byte-stores coalesced | 177 |
| stmts killed by DCE | 1283 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.93 |

## Final register state (meta.final_regs)

```
   rax = 0x36c0c486711b3e8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x89c42310d31981db
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2908)
    t2 = (v2913 ^ v2911)
    t3 = (v2915 * v2911)
    t4 = (v2926 >> 0x3c)
    t5 = (v2965 >> 0x20)
    t6 = zext<?>(v2976)
    t7 = (v2969 >> (zext<64>(extract<7:0>(v2928)) & 0x3f))
    t8 = (v2979 ^ v2922)
    t9 = (v3002 * v2911)
   t10 = (v3015 ^ v3013)
   t11 = (v3017 * v3013)
   t12 = (v3028 >> 0x3c)
   t13 = (v3037 >> 0x20)
   t14 = zext<?>(v3048)
   t15 = (v3041 >> (zext<64>(extract<7:0>(v3030)) & 0x3f))
   t16 = (v3051 ^ v3024)
   t17 = (v3058 * v3013)
   t18 = (v3071 + v3069)
   t19 = (v3065 ^ v3009)
   t20 = concat(0x0, ((v3173 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3177)
   t22 = (v3189 ^ v3187)
   t23 = (v3202 * v3187)
   t24 = (v3213 >> 0x3c)
   t25 = (v3222 >> 0x20)
   t26 = zext<?>(v3237)
   t27 = (v3230 >> (zext<64>(extract<7:0>(v3215)) & 0x3f))
   t28 = (v3240 ^ v3209)
   t29 = (v3247 * v3187)
   t30 = (v3254 ^ v3009)
   t31 = concat(0x40227d8f0f409e, ((v3284 == 1) ? 0x1 : 0x0))
   t32 = (v3294 ^ v3292)
   t33 = (v3296 * v3292)
   t34 = (v3307 >> 0x3c)
   t35 = (v3316 >> 0x20)
   t36 = zext<?>(v3327)
   t37 = (v3320 >> (zext<64>(extract<7:0>(v3309)) & 0x3f))
   t38 = (v3330 ^ v3303)
   t39 = (v3515 * v3292)
   t40 = concat(0x40227d8f0f409e, (((v3284 == 1) ? 0x1 : 0x0) & ((v3173 == 1) ? 0x1 : 0x0)))
   t41 = (v3522 ^ v3009)
   t42 = concat(0x0, ((v3548 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3562)
   t44 = zext<?>(v3565)
   t45 = (v3573 * v3566)
   t46 = (v3583 - v3575)
   t47 = (v3575 + v3607)
   t48 = (v3698 * v3579)
   t49 = (v3704 - v3700)
   t50 = (v3722 + v3700)
   t51 = (v3795 * v3579)
   t52 = (v3803 - v3797)
   t53 = (v3819 + v3797)
   t54 = (v3866 * v3801)
   t55 = (v3883 - v3868)
   t56 = (v3899 + v3868)
   t57 = (v4053 * v3801)
   t58 = (v4055 - v4063)
   t59 = (v4077 + v4063)
   t60 = (v5286 ^ v5284)
   t61 = (v5288 * v5284)
   t62 = (v5299 >> 0x3c)
   t63 = (v5308 >> 0x20)
   t64 = zext<?>(v5319)
   t65 = (v5312 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
   t66 = (v5322 ^ v5295)
   t67 = (v5329 * v5284)
   t68 = (v5336 ^ v3009)
   t69 = (v5379 + v5371)
   t70 = (v5381 * v3801)
   t71 = (v5541 - v5401)
   t72 = (v5898 - v5401)
   t73 = (v5916 + v5908)
   t74 = (v6693 - v6630)
   t75 = (v6708 + v6700)
   t76 = (v6836 - v6820)
   t77 = (v6820 + v3337)
   t78 = (v6874 + v6866)
   t79 = (v6915 - v6913)
   t80 = (v6927 * v6917)
   t81 = (v6913 + v6945)
   t82 = (v6951 - v6958)
   t83 = (v6985 + v6977)
   t84 = (v6917 - v7012)
   t85 = zext<?>(v7188)
   t86 = zext<?>(v7212)
   t87 = zext<?>(v7215)
   t88 = zext<?>(v7222)
   t89 = (v7186 >> 0x17)
   t90 = zext<?>(v7247)
   t91 = zext<?>(v7287)
   t92 = zext<?>(v7292)
   t93 = zext<?>(v7300)
   t94 = zext<?>(v7308)
   t95 = (v7318 >> 0x18)
   t96 = zext<?>(v7338)
   t97 = zext<?>(v7341)
   t98 = concat(0x0, (((~(v7358) & ~(v7362)) == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, (((~(v7375) & ~(v7379)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v7383)
  t101 = zext<?>(v7394)
  t102 = zext<?>(v7403)
  t103 = (v7404 << 0x18)
  t104 = (v7309 | v7414)
  t105 = (v7430 >> 0x2f)
  t106 = zext<?>(v7448)
  t107 = zext<?>(v7458)
  t108 = zext<?>(v7466)
  t109 = (v7428 >> 0x30)
  t110 = concat(0x0, (((~(v7497) & ~(v7501)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7505)
  t112 = concat(0x0, ((v7526 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v7530)
  t114 = zext<?>(v7538)
  t115 = concat(0x0, (((~(v7555) & ~(v7559)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v7563)
  t117 = zext<?>(v7572)
  t118 = concat(0x0, ((v7593 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v7597)
  t120 = zext<?>(v7605)
  t121 = zext<?>(v7613)
  t122 = zext<?>(v7622)
  t123 = zext<?>(v7631)
  t124 = zext<?>(v7640)
  t125 = (v7641 << 0x30)
  t126 = (v7421 & v7656)
  t127 = (v7658 | v7649)
  t128 = (v7721 - v7705)
  t129 = (v7793 ^ v7789)
  t130 = (v7795 * v7789)
  t131 = (v7806 >> 0x3c)
  t132 = concat(extract<63:8>(v7474), 0x20)
  t133 = zext<?>(v7819)
  t134 = (v7815 >> 0x20)
  t135 = zext<?>(v7829)
  t136 = (v7822 >> (zext<64>(extract<7:0>(v7808)) & 0x3f))
  t137 = (v7832 ^ v7802)
  t138 = (v7867 ^ v7865)
  t139 = (v7869 * v7865)
  t140 = (v7880 >> 0x3c)
  t141 = zext<?>(v7893)
  t142 = (v7889 >> 0x20)
  t143 = zext<?>(v7903)
  t144 = (v7896 >> (zext<64>(extract<7:0>(v7882)) & 0x3f))
  t145 = (v7858 * v7789)
  t146 = (v7906 ^ v7891)
  t147 = (v7917 * v7865)
  t148 = (v7924 ^ v7913)
  t149 = (v7935 ^ v7928)
  t150 = (v7944 + v7937)
  t151 = (v7963 - v7956)
  t152 = (v7965 + v7973)
  t153 = (v7946 ^ v3454)
  t154 = (v8012 * v3801)
  t155 = (v7975 - v8032)
  t156 = -(v8028)
  t157 = (v8028 + v7996)
  t158 = (v8351 - v8343)
  t159 = (v8353 + v8361)
  t160 = (v8377 - v8343)
  t161 = (v8405 + v8397)
  t162 = (v8453 + v8445)
  t163 = (v8501 ^ v3454)
  t164 = (v8516 ^ v7928)
  t165 = (v8525 + v8518)
  t166 = (v8535 - v8509)
  t167 = (v8559 - v8551)
  t168 = (v8527 + v8561)
  t169 = (v8569 * v3801)
  t170 = (v8551 + v8577)
  t171 = (v8591 - v8581)
  t172 = (v8606 + v8598)
  t173 = (v8624 - v8616)
  t174 = (v8678 - v8664)
  t175 = (v8704 + v8696)
  t176 = (v8834 - v8832)
  t177 = (v9077 - v9079)
  t178 = (v9070 - v9150)
  t179 = (v9154 + v9162)
  t180 = -(v9196)
  t181 = (v9228 + v9220)
  t182 = (v9265 - v9263)
  t183 = (v9267 + v9275)
  t184 = (v9298 * v9277)
  t185 = (v9263 + v9305)
  t186 = (v9319 - v9309)
  t187 = (v9329 + v9321)
  t188 = (v9277 - v9317)
  t189 = (v9317 + v3607)
  t190 = (v9510 * v9502)
  t191 = (v9490 + v9512)
  t192 = -(v9527)
  t193 = (v9546 + v9500)
  t194 = (v9502 - v9512)
  t195 = -(v10680)
  t196 = (v10688 + v10696)
  t197 = (v10739 + v3677)
  t198 = (v10836 - v10829)
  t199 = (v10846 + v10838)
  t200 = (v10829 + v10856)
  t201 = (v10868 - v10860)
  t202 = (v10878 + v10870)
  t203 = -(v10894)
  t204 = (v10946 + v10938)
  t205 = zext<?>(v11028)
  t206 = concat(extract<63:8>(v11029), (((v3548 == 1) ? 0x1 : 0x0) & ((v3284 == 1) ? 0x1 : 0x0)))
  t207 = zext<?>(v11039)
  t208 = zext<?>(v11042)
  t209 = zext<?>(v11045)
  t210 = concat(extract<63:8>(v10960), 0x1)
  t211 = (v11408 * v3801)
  t212 = -(v11416)
  t213 = (v11420 + v11428)
  t214 = (v11444 + v11436)
  t215 = (v11458 + v11466)
  t216 = (v11428 + v11481)
  t217 = (v11561 + v11466)
  t218 = (v11581 + v11416)
  t219 = (v11621 + v11235)
  t220 = (v11639 + v11629)
  t221 = (v11831 * v11829)
  t222 = (v11837 >> 0x20)
  t223 = (v11846 >> 0x3c)
  t224 = (v11839 >> (zext<64>(extract<7:0>(v11848)) & 0x3f))
  t225 = (v11855 ^ v11833)
  t226 = (v11864 * v11829)
  t227 = (v11871 ^ v11827)
  t228 = (v11882 * v11875)
  t229 = -(v11884)
  t230 = (v11900 * v11875)
  t231 = -(v11902)
  t232 = (v11918 * v11875)
  t233 = -(v11920)
  t234 = (v11936 * v11875)
  t235 = (v11942 ^ v11827)
  t236 = (v11944 ^ v11938)
  t237 = (v11958 * v11875)
  t238 = (v11964 - v11960)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2050)
  t247 = extract<55:48>(v2050)
  t248 = extract<47:40>(v2050)
  t249 = extract<39:32>(v2050)
  t250 = extract<31:24>(v2050)
  t251 = extract<23:16>(v2050)
  t252 = extract<15:8>(v2050)
  t253 = extract<63:56>(v2056)
  t254 = extract<55:48>(v2056)
  t255 = extract<47:40>(v2056)
  t256 = extract<39:32>(v2056)
  t257 = extract<31:24>(v2056)
  t258 = extract<23:16>(v2056)
  t259 = extract<15:8>(v2056)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v2055)
  t275 = extract<55:48>(v2055)
  t276 = extract<47:40>(v2055)
  t277 = extract<39:32>(v2055)
  t278 = extract<31:24>(v2055)
  t279 = extract<23:16>(v2055)
  t280 = extract<15:8>(v2055)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2247)
  t296 = extract<55:48>(v2247)
  t297 = extract<47:40>(v2247)
  t298 = extract<39:32>(v2247)
  t299 = extract<31:24>(v2247)
  t300 = extract<23:16>(v2247)
  t301 = extract<15:8>(v2247)
  t302 = extract<63:56>(v2058)
  t303 = extract<55:48>(v2058)
  t304 = extract<47:40>(v2058)
  t305 = extract<39:32>(v2058)
  t306 = extract<31:24>(v2058)
  t307 = extract<23:16>(v2058)
  t308 = extract<15:8>(v2058)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2057)
  t317 = extract<55:48>(v2057)
  t318 = extract<47:40>(v2057)
  t319 = extract<39:32>(v2057)
  t320 = extract<31:24>(v2057)
  t321 = extract<23:16>(v2057)
  t322 = extract<15:8>(v2057)
  t323 = extract<63:56>(v2851)
  t324 = extract<55:48>(v2851)
  t325 = extract<47:40>(v2851)
  t326 = extract<39:32>(v2851)
  t327 = extract<31:24>(v2851)
  t328 = extract<23:16>(v2851)
  t329 = extract<15:8>(v2851)
  t330 = extract<7:0>(v2851)
  t331 = zext<?>(v2907)
  t332 = extract<31:0>(v2928)
  t333 = extract<31:0>(v3030)
  t334 = extract<63:56>(v3073)
  t335 = extract<55:48>(v3073)
  t336 = extract<47:40>(v3073)
  t337 = extract<39:32>(v3073)
  t338 = extract<31:24>(v3073)
  t339 = extract<23:16>(v3073)
  t340 = extract<15:8>(v3073)
  t341 = (v3151 - v3158)
  t342 = extract<31:0>(v3175)
  t343 = ((v3173 == 1) ? 0x1 : 0x0)
  t344 = extract<63:56>(v2909)
  t345 = extract<55:48>(v2909)
  t346 = extract<47:40>(v2909)
  t347 = extract<39:32>(v2909)
  t348 = extract<31:24>(v2908)
  t349 = extract<23:16>(v2908)
  t350 = extract<15:8>(v2908)
  t351 = extract<31:0>(v3215)
  t352 = extract<63:56>(v3009)
  t353 = extract<55:48>(v3009)
  t354 = extract<47:40>(v3009)
  t355 = extract<39:32>(v3009)
  t356 = extract<31:24>(v3009)
  t357 = extract<23:16>(v3009)
  t358 = extract<15:8>(v3009)
  t359 = (v3258 - v3276)
  t360 = ((v3284 == 1) ? 0x1 : 0x0)
  t361 = extract<31:0>(v3309)
  t362 = extract<63:56>(v3350)
  t363 = extract<55:48>(v3350)
  t364 = extract<47:40>(v3350)
  t365 = extract<39:32>(v3350)
  t366 = extract<31:24>(v3350)
  t367 = extract<23:16>(v3350)
  t368 = extract<15:8>(v3350)
  t369 = extract<63:56>(v3376)
  t370 = extract<55:48>(v3376)
  t371 = extract<47:40>(v3376)
  t372 = extract<39:32>(v3376)
  t373 = extract<31:24>(v3376)
  t374 = extract<23:16>(v3376)
  t375 = extract<15:8>(v3376)
  t376 = extract<63:56>(v3389)
  t377 = extract<55:48>(v3389)
  t378 = extract<47:40>(v3389)
  t379 = extract<39:32>(v3389)
  t380 = extract<31:24>(v3389)
  t381 = extract<23:16>(v3389)
  t382 = extract<15:8>(v3389)
  t383 = extract<63:56>(v3402)
  t384 = extract<55:48>(v3402)
  t385 = extract<47:40>(v3402)
  t386 = extract<39:32>(v3402)
  t387 = extract<31:24>(v3402)
  t388 = extract<23:16>(v3402)
  t389 = extract<15:8>(v3402)
  t390 = extract<63:56>(v3415)
  t391 = extract<55:48>(v3415)
  t392 = extract<47:40>(v3415)
  t393 = extract<39:32>(v3415)
  t394 = extract<31:24>(v3415)
  t395 = extract<23:16>(v3415)
  t396 = extract<15:8>(v3415)
  t397 = extract<63:56>(v3428)
  t398 = extract<55:48>(v3428)
  t399 = extract<47:40>(v3428)
  t400 = extract<39:32>(v3428)
  t401 = extract<31:24>(v3428)
  t402 = extract<23:16>(v3428)
  t403 = extract<15:8>(v3428)
  t404 = extract<63:56>(v3454)
  t405 = extract<55:48>(v3454)
  t406 = extract<47:40>(v3454)
  t407 = extract<39:32>(v3454)
  t408 = extract<31:24>(v3454)
  t409 = extract<23:16>(v3454)
  t410 = extract<15:8>(v3454)
  t411 = (v3533 - v3540)
  t412 = ((v3548 == 1) ? 0x1 : 0x0)
  t413 = extract<31:0>(v3552)
  t414 = (((v3284 == 1) ? 0x1 : 0x0) & ((v3173 == 1) ? 0x1 : 0x0))
  t415 = zext<?>(v3561)
  t416 = (v3562 & extract<31:0>(v3552))
  t417 = extract<63:56>(v3801)
  t418 = extract<55:48>(v3801)
  t419 = extract<47:40>(v3801)
  t420 = extract<39:32>(v3801)
  t421 = extract<31:24>(v3565)
  t422 = extract<23:16>(v3565)
  t423 = extract<15:8>(v3565)
  t424 = extract<31:0>(v5301)
  t425 = extract<63:56>(v5401)
  t426 = extract<55:48>(v5401)
  t427 = extract<47:40>(v5401)
  t428 = extract<39:32>(v5401)
  t429 = extract<31:24>(v5401)
  t430 = extract<23:16>(v5401)
  t431 = extract<15:8>(v5401)
  t432 = extract<63:56>(v6888)
  t433 = extract<55:48>(v6888)
  t434 = extract<47:40>(v6888)
  t435 = extract<39:32>(v6888)
  t436 = extract<31:24>(v6888)
  t437 = extract<23:16>(v6888)
  t438 = extract<15:8>(v6888)
  t439 = extract<63:56>(v6927)
  t440 = extract<55:48>(v6927)
  t441 = extract<47:40>(v6927)
  t442 = extract<39:32>(v6927)
  t443 = extract<63:56>(v6958)
  t444 = extract<55:48>(v6958)
  t445 = extract<47:40>(v6958)
  t446 = extract<39:32>(v6958)
  t447 = extract<31:24>(v6958)
  t448 = extract<23:16>(v6958)
  t449 = extract<15:8>(v6958)
  t450 = (0x6cec0916 & extract<31:0>(v7186))
  t451 = extract<31:0>((v7189 * 0x2))
  t452 = extract<31:0>((v7176 + v7186))
  t453 = (v7215 - v7212)
  t454 = (extract<31:0>(v7231) & 0x6f5026d9)
  t455 = extract<31:0>(v7218)
  t456 = (v7287 & 0xffffff)
  t457 = (v7215 & 0xffffff)
  t458 = (v7222 & 0xffffff)
  t459 = extract<31:0>((v7331 + v7322))
  t460 = (extract<31:0>(v7322) & 0xffffff)
  t461 = (v7292 - v7300)
  t462 = (v7308 - v7300)
  t463 = (v7338 + extract<31:0>(v7364))
  t464 = (v7383 - v7247)
  t465 = (v7394 - extract<31:0>(v7381))
  t466 = (extract<31:0>(v7432) & 0x1476f)
  t467 = (v7383 & 0xffffff)
  t468 = (v7403 & 0xffffff)
  t469 = (v7341 - v7458)
  t470 = (0xb7a8136c + extract<31:0>(v7364))
  t471 = (v7505 & 0xffffff)
  t472 = (extract<31:0>(v7528) & extract<31:0>(v7364))
  t473 = (v7530 | extract<31:0>(v7503))
  t474 = (v7466 - v7458)
  t475 = (v7247 + extract<31:0>(v7381))
  t476 = -(v7563)
  t477 = (v7572 & 0xffffff)
  t478 = (extract<31:0>(v7595) & extract<31:0>(v7381))
  t479 = (v7597 | extract<31:0>(v7561))
  t480 = (v7605 + v7448)
  t481 = (0xa3b7 + extract<31:0>(v7474))
  t482 = (v7622 + v7538)
  t483 = (v7631 - v7613)
  t484 = extract<63:56>(v7665)
  t485 = extract<55:48>(v7665)
  t486 = extract<47:40>(v7665)
  t487 = extract<39:32>(v7665)
  t488 = extract<31:24>(v7665)
  t489 = extract<23:16>(v7665)
  t490 = extract<15:8>(v7665)
  t491 = extract<31:0>(v7817)
  t492 = extract<31:0>(v7808)
  t493 = extract<63:56>(v7839)
  t494 = extract<55:48>(v7839)
  t495 = extract<47:40>(v7839)
  t496 = extract<39:32>(v7839)
  t497 = extract<31:24>(v7839)
  t498 = extract<23:16>(v7839)
  t499 = extract<15:8>(v7839)
  t500 = extract<31:0>(v7882)
  t501 = extract<63:56>(v8469)
  t502 = extract<55:48>(v8469)
  t503 = extract<47:40>(v8469)
  t504 = extract<39:32>(v8469)
  t505 = extract<31:24>(v8469)
  t506 = extract<23:16>(v8469)
  t507 = extract<15:8>(v8469)
  t508 = extract<63:56>(v8784)
  t509 = extract<55:48>(v8784)
  t510 = extract<47:40>(v8784)
  t511 = extract<39:32>(v8784)
  t512 = extract<31:24>(v8784)
  t513 = extract<23:16>(v8784)
  t514 = extract<15:8>(v8784)
  t515 = extract<63:56>(v8848)
  t516 = extract<55:48>(v8848)
  t517 = extract<47:40>(v8848)
  t518 = extract<39:32>(v8848)
  t519 = extract<31:24>(v8848)
  t520 = extract<23:16>(v8848)
  t521 = extract<15:8>(v8848)
  t522 = extract<63:56>(v9093)
  t523 = extract<55:48>(v9093)
  t524 = extract<47:40>(v9093)
  t525 = extract<39:32>(v9093)
  t526 = extract<31:24>(v9093)
  t527 = extract<23:16>(v9093)
  t528 = extract<15:8>(v9093)
  t529 = extract<63:56>(v9244)
  t530 = extract<55:48>(v9244)
  t531 = extract<47:40>(v9244)
  t532 = extract<39:32>(v9244)
  t533 = extract<31:24>(v9244)
  t534 = extract<23:16>(v9244)
  t535 = extract<15:8>(v9244)
  t536 = extract<63:56>(v9409)
  t537 = extract<55:48>(v9409)
  t538 = extract<47:40>(v9409)
  t539 = extract<39:32>(v9409)
  t540 = extract<31:24>(v9409)
  t541 = extract<23:16>(v9409)
  t542 = extract<15:8>(v9409)
  t543 = extract<63:56>(v9512)
  t544 = extract<55:48>(v9512)
  t545 = extract<47:40>(v9512)
  t546 = extract<39:32>(v9512)
  t547 = extract<31:24>(v9512)
  t548 = extract<23:16>(v9512)
  t549 = extract<15:8>(v9512)
  t550 = extract<63:56>(v9527)
  t551 = extract<55:48>(v9527)
  t552 = extract<47:40>(v9527)
  t553 = extract<39:32>(v9527)
  t554 = extract<31:24>(v9527)
  t555 = extract<23:16>(v9527)
  t556 = extract<15:8>(v9527)
  t557 = extract<63:56>(v9554)
  t558 = extract<55:48>(v9554)
  t559 = extract<47:40>(v9554)
  t560 = extract<39:32>(v9554)
  t561 = extract<31:24>(v9554)
  t562 = extract<23:16>(v9554)
  t563 = extract<15:8>(v9554)
  t564 = (((v3548 == 1) ? 0x1 : 0x0) & ((v3284 == 1) ? 0x1 : 0x0))
  t565 = zext<?>(v11038)
  t566 = (v11042 & v11039)
  t567 = extract<63:56>(v11235)
  t568 = extract<55:48>(v11235)
  t569 = extract<47:40>(v11235)
  t570 = extract<39:32>(v11235)
  t571 = extract<31:24>(v11235)
  t572 = extract<23:16>(v11235)
  t573 = extract<15:8>(v11235)
  t574 = extract<63:56>(v11248)
  t575 = extract<55:48>(v11248)
  t576 = extract<47:40>(v11248)
  t577 = extract<39:32>(v11248)
  t578 = extract<31:24>(v11248)
  t579 = extract<23:16>(v11248)
  t580 = extract<15:8>(v11248)
  t581 = extract<63:56>(v11261)
  t582 = extract<55:48>(v11261)
  t583 = extract<47:40>(v11261)
  t584 = extract<39:32>(v11261)
  t585 = extract<31:24>(v11261)
  t586 = extract<23:16>(v11261)
  t587 = extract<15:8>(v11261)
  t588 = extract<63:56>(v11274)
  t589 = extract<55:48>(v11274)
  t590 = extract<47:40>(v11274)
  t591 = extract<39:32>(v11274)
  t592 = extract<31:24>(v11274)
  t593 = extract<23:16>(v11274)
  t594 = extract<15:8>(v11274)
  t595 = extract<63:56>(v11287)
  t596 = extract<55:48>(v11287)
  t597 = extract<47:40>(v11287)
  t598 = extract<39:32>(v11287)
  t599 = extract<31:24>(v11287)
  t600 = extract<23:16>(v11287)
  t601 = extract<15:8>(v11287)
  t602 = extract<63:56>(v11300)
  t603 = extract<55:48>(v11300)
  t604 = extract<47:40>(v11300)
  t605 = extract<39:32>(v11300)
  t606 = extract<31:24>(v11300)
  t607 = extract<23:16>(v11300)
  t608 = extract<15:8>(v11300)
  t609 = extract<63:56>(v11313)
  t610 = extract<55:48>(v11313)
  t611 = extract<47:40>(v11313)
  t612 = extract<39:32>(v11313)
  t613 = extract<31:24>(v11313)
  t614 = extract<23:16>(v11313)
  t615 = extract<15:8>(v11313)
  t616 = extract<63:56>(v11326)
  t617 = extract<55:48>(v11326)
  t618 = extract<47:40>(v11326)
  t619 = extract<39:32>(v11326)
  t620 = extract<31:24>(v11326)
  t621 = extract<23:16>(v11326)
  t622 = extract<15:8>(v11326)
  t623 = extract<63:56>(v10819)
  t624 = extract<55:48>(v10819)
  t625 = extract<47:40>(v10819)
  t626 = extract<39:32>(v10819)
  t627 = extract<31:24>(v10819)
  t628 = extract<23:16>(v10819)
  t629 = extract<15:8>(v10819)
  t630 = extract<63:56>(v10960)
  t631 = extract<55:48>(v10960)
  t632 = extract<47:40>(v10960)
  t633 = extract<39:32>(v10960)
  t634 = extract<31:24>(v10960)
  t635 = extract<23:16>(v10960)
  t636 = extract<15:8>(v10960)
  t637 = extract<63:56>(v11703)
  t638 = extract<55:48>(v11703)
  t639 = extract<47:40>(v11703)
  t640 = extract<39:32>(v11703)
  t641 = extract<31:24>(v11703)
  t642 = extract<23:16>(v11703)
  t643 = extract<15:8>(v11703)
  t644 = extract<63:56>(v11707)
  t645 = extract<55:48>(v11707)
  t646 = extract<47:40>(v11707)
  t647 = extract<39:32>(v11707)
  t648 = extract<31:24>(v11707)
  t649 = extract<23:16>(v11707)
  t650 = extract<15:8>(v11707)
  t651 = extract<63:56>(v11723)
  t652 = extract<55:48>(v11723)
  t653 = extract<47:40>(v11723)
  t654 = extract<39:32>(v11723)
  t655 = extract<31:24>(v11723)
  t656 = extract<23:16>(v11723)
  t657 = extract<15:8>(v11723)
  t658 = extract<63:56>(v11681)
  t659 = extract<55:48>(v11681)
  t660 = extract<47:40>(v11681)
  t661 = extract<39:32>(v11681)
  t662 = extract<31:24>(v11681)
  t663 = extract<23:16>(v11681)
  t664 = extract<15:8>(v11681)
  t665 = extract<63:56>(v11715)
  t666 = extract<55:48>(v11715)
  t667 = extract<47:40>(v11715)
  t668 = extract<39:32>(v11715)
  t669 = extract<31:24>(v11715)
  t670 = extract<23:16>(v11715)
  t671 = extract<15:8>(v11715)
  t672 = extract<7:0>(v11960)
  t673 = (0x2 * extract<7:0>(v11960))
  t674 = (0x3 * extract<7:0>(v11960))
  t675 = (0x4 * extract<7:0>(v11960))
  t676 = (0x5 * extract<7:0>(v11960))
  t677 = (0x6 * extract<7:0>(v11960))
  t678 = (0x7 * extract<7:0>(v11960))
  t679 = (0x8 * extract<7:0>(v11960))
  t680 = (0x9 * extract<7:0>(v11960))
  t681 = (0xa * extract<7:0>(v11960))
  t682 = (0xb * extract<7:0>(v11960))
  t683 = (0xc * extract<7:0>(v11960))
  t684 = (0xd * extract<7:0>(v11960))
  t685 = (0xe * extract<7:0>(v11960))
  t686 = (0xf * extract<7:0>(v11960))
  t687 = (0x10 * extract<7:0>(v11960))
  t688 = (0x11 * extract<7:0>(v11960))
  t689 = (0x12 * extract<7:0>(v11960))
  t690 = (0x13 * extract<7:0>(v11960))
  t691 = (0x14 * extract<7:0>(v11960))
  t692 = (0x15 * extract<7:0>(v11960))
  t693 = (0x16 * extract<7:0>(v11960))
  t694 = (0x17 * extract<7:0>(v11960))
  t695 = (0x18 * extract<7:0>(v11960))
  t696 = (0x19 * extract<7:0>(v11960))
  t697 = (0x1a * extract<7:0>(v11960))
  t698 = (0x1b * extract<7:0>(v11960))
  t699 = (0x1c * extract<7:0>(v11960))
  t700 = (0x1d * extract<7:0>(v11960))
  t701 = (0x1e * extract<7:0>(v11960))
  t702 = (0x1f * extract<7:0>(v11960))
  t703 = (0x20 * extract<7:0>(v11960))
  t704 = (0x21 * extract<7:0>(v11960))
  t705 = (0x22 * extract<7:0>(v11960))
  t706 = (0x23 * extract<7:0>(v11960))
  t707 = (0x24 * extract<7:0>(v11960))
  t708 = (0x25 * extract<7:0>(v11960))
  t709 = (0x26 * extract<7:0>(v11960))
  t710 = (0x27 * extract<7:0>(v11960))
  t711 = (0x28 * extract<7:0>(v11960))
  t712 = (0x29 * extract<7:0>(v11960))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813cb260: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812a2d1c: mov rbp, rsp
    rbp = v2770;

    // 0x1812a2d26: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1812a2d2e: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1812a2d66: mov rsi, rdx
    rsi = v2836;

    // 0x1812a2d70: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1812a2da1: movzx edx, dl
    rdx = t1;

    // 0x1812a2dae: mov r10, rdx
    r10 = v2909;

    // 0x1812a2db1: xor r10, r8
    r10 = t2;

    // 0x1812a2db4: imul r10, r8
    r10 = t3;

    // 0x1812a2db8: mov rsi, r10
    rsi = v2922;

    // 0x1812a2dbb: shr rsi, 0x3c
    rsi = t4;

    // 0x1812a2dc2: mov r15, rdi
    r15 = v2794;

    // 0x1812a2dd1: mov rdi, r10
    rdi = v2922;

    // 0x1812a2dd7: shr rdi, cl
    rdi = t5;

    // 0x1812a2dda: mov ecx, esi
    rcx = t6;

    // 0x1812a2ddc: shr rdi, cl
    rdi = t7;

    // 0x1812a2de2: add r9, rax
    r9 = v2986;

    // 0x1812a2de5: xor rdi, r10
    rdi = t8;

    // 0x1812a2de8: imul rdi, r8
    rdi = t9;

    // 0x1812a2df6: mov r8, rdx
    r8 = v2909;

    // 0x1812a2df9: xor r8, rax
    r8 = t10;

    // 0x1812a2dfc: imul r8, rax
    r8 = t11;

    // 0x1812a2e00: mov rsi, r8
    rsi = v3024;

    // 0x1812a2e03: shr rsi, 0x3c
    rsi = t12;

    // 0x1812a2e07: mov r11, r8
    r11 = v3024;

    // 0x1812a2e0d: shr r11, cl
    r11 = t13;

    // 0x1812a2e10: mov ecx, esi
    rcx = t14;

    // 0x1812a2e12: shr r11, cl
    r11 = t15;

    // 0x1812a2e15: xor r11, r8
    r11 = t16;

    // 0x1812a2e18: imul r11, rax
    r11 = t17;

    // 0x1812a2e26: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1812a2e2e: add rcx, rax
    rcx = t18;

    // 0x1812a2e67: xor r11, rdi
    r11 = t19;

    // 0x1812a2e79: sete cl
    rcx = t20;

    // 0x1812a2e7c: mov r13d, ecx
    r13 = t21;

    // 0x1812a2e8f: mov r11, rdx
    r11 = v2909;

    // 0x1812a2e96: xor r11, rax
    r11 = t22;

    // 0x1812a2e99: imul r11, rax
    r11 = t23;

    // 0x1812a2e9d: mov rsi, r11
    rsi = v3209;

    // 0x1812a2ea0: shr rsi, 0x3c
    rsi = t24;

    // 0x1812a2ea4: mov rbx, r11
    rbx = v3209;

    // 0x1812a2eae: shr rbx, cl
    rbx = t25;

    // 0x1812a2eb1: mov ecx, esi
    rcx = t26;

    // 0x1812a2eb3: shr rbx, cl
    rbx = t27;

    // 0x1812a2eb6: xor rbx, r11
    rbx = t28;

    // 0x1812a2eb9: imul rbx, rax
    rbx = t29;

    // 0x1812a2ebd: xor rbx, rdi
    rbx = t30;

    // 0x1812a2ed1: sete al
    rax = t31;

    // 0x1812a2ee1: mov rbx, rdx
    rbx = v2909;

    // 0x1812a2ee4: xor rbx, r15
    rbx = t32;

    // 0x1812a2ee7: imul rbx, r15
    rbx = t33;

    // 0x1812a2eeb: mov rsi, rbx
    rsi = v3303;

    // 0x1812a2eee: shr rsi, 0x3c
    rsi = t34;

    // 0x1812a2ef2: mov r11, rbx
    r11 = v3303;

    // 0x1812a2ef8: shr r11, cl
    r11 = t35;

    // 0x1812a2efb: mov ecx, esi
    rcx = t36;

    // 0x1812a2efd: shr r11, cl
    r11 = t37;

    // 0x1812a2f00: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1812a2f0b: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1812a2f14: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1812a2f20: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1812a2f2c: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1812a2f3b: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1812a2f4a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1812a2f56: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1812a2f74: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1812a2f80: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1812a2fbb: xor r11, rbx
    r11 = t38;

    // 0x1812a2fbe: imul r11, r15
    r11 = t39;

    // 0x1812a2fc2: and al, r13b
    rax = t40;

    // 0x1812a2fc5: xor r11, rdi
    r11 = t41;

    // 0x1812a2fda: sete dl
    rdx = t42;

    // 0x1812a2fe3: movzx ecx, al
    rcx = t43;

    // 0x1812a2fe6: and ecx, edx
    rcx = t44;

    // 0x1812a2fec: imul rax, rcx
    rax = t45;

    // 0x1812a2ff0: mov r9, rcx
    r9 = v3566;

    // 0x1812a2ff3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2866;

    // 0x1812a2ffa: sub r10, rax
    r10 = t46;

    // 0x1812a2ffd: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2836;

    // 0x1812a301d: add rax, rcx
    rax = t47;

    // 0x1812a302a: mov r15, qword ptr [rbp - 0x58]
    r15 = v2794;

    // 0x1812a3049: mov rdx, rcx
    rdx = v3658;

    // 0x1812a306a: imul rsi, r9
    rsi = t48;

    // 0x1812a3071: sub rcx, rsi
    rcx = t49;

    // 0x1812a3074: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x1812a307b: add rax, rsi
    rax = t50;

    // 0x1812a3082: add rax, rcx
    rax = v3730;

    // 0x1812a3093: mov r11, rdx
    r11 = v3677;

    // 0x1812a30bb: imul rsi, r9
    rsi = t51;

    // 0x1812a30bf: mov r10, r9
    r10 = v3579;

    // 0x1812a30c5: sub rax, rsi
    rax = t52;

    // 0x1812a30cb: add rcx, rsi
    rcx = t53;

    // 0x1812a30d2: add rcx, rax
    rcx = v3827;

    // 0x1812a30f3: imul r9, r10
    r9 = t54;

    // 0x1812a3101: sub rsi, r9
    rsi = t55;

    // 0x1812a3107: add rax, r9
    rax = t56;

    // 0x1812a310e: add rax, rsi
    rax = v3907;

    // 0x1812a3192: imul rsi, r10
    rsi = t57;

    // 0x1812a3196: sub rcx, rsi
    rcx = t58;

    // 0x1812a3199: mov r9, rbx
    r9 = v3720;

    // 0x1812a319f: add rax, rsi
    rax = t59;

    // 0x1812a31a6: add rax, rcx
    rax = v4085;

    // 0x1812a323a: mov rdi, r8
    rdi = v4238;

    // 0x1812a323d: xor rdi, rax
    rdi = v4240;

    // 0x1812a3244: mov rsi, rdi
    rsi = v4251;

    // 0x1812a324e: mov rdx, r15
    rdx = v3636;

    // 0x1812a3257: mov r14, rdi
    r14 = v4251;

    // 0x1812a325c: shr r14, cl
    r14 = v4283;

    // 0x1812a3275: mov r15, r8
    r15 = v4238;

    // 0x1812a3278: xor r15, rax
    r15 = v4314;

    // 0x1812a327f: mov rsi, r15
    rsi = v4325;

    // 0x1812a3286: mov rdi, r15
    rdi = v4325;

    // 0x1812a328b: shr rdi, cl
    rdi = v4338;

    // 0x1812a32b4: mov r15, r8
    r15 = v4238;

    // 0x1812a32b7: xor r15, r14
    r15 = v4385;

    // 0x1812a32be: mov rsi, r15
    rsi = v4396;

    // 0x1812a32cc: mov r12, r15
    r12 = v4396;

    // 0x1812a32d1: shr r12, cl
    r12 = v4420;

    // 0x1812a32fa: mov r12, r8
    r12 = v4238;

    // 0x1812a32fd: xor r12, r15
    r12 = v4467;

    // 0x1812a3304: mov rsi, r12
    rsi = v4478;

    // 0x1812a330b: mov r13, r12
    r13 = v4478;

    // 0x1812a3310: shr r13, cl
    r13 = v4491;

    // 0x1812a3338: mov rax, r8
    rax = v4238;

    // 0x1812a333f: mov rdi, r8
    rdi = v4238;

    // 0x1812a33ec: mov rdi, rcx
    rdi = v4823;

    // 0x1812a33fc: imul r10, rax
    r10 = v4209;

    // 0x1812a340a: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3467;

    // 0x1812a3411: mov r9, r13
    r9 = v4859;

    // 0x1812a3414: xor r9, rax
    r9 = v4857;

    // 0x1812a341b: mov rsi, r9
    rsi = v4870;

    // 0x1812a3422: mov r11, r9
    r11 = v4870;

    // 0x1812a3435: mov r8, rdi
    r8 = v4905;

    // 0x1812a3442: mov r15, r13
    r15 = v4859;

    // 0x1812a3445: xor r15, r14
    r15 = v4915;

    // 0x1812a344c: mov rsi, r15
    rsi = v4926;

    // 0x1812a3453: mov r10, r15
    r10 = v4926;

    // 0x1812a345f: shr r10, cl
    r10 = v4945;

    // 0x1812a347d: mov r14, r13
    r14 = v4859;

    // 0x1812a3480: xor r14, rax
    r14 = v4990;

    // 0x1812a3487: mov rsi, r14
    rsi = v5001;

    // 0x1812a348e: mov r15, r14
    r15 = v5001;

    // 0x1812a34af: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2836;

    // 0x1812a34de: mov r11, r13
    r11 = v4859;

    // 0x1812a34e1: xor r11, rax
    r11 = v5095;

    // 0x1812a34e8: mov rsi, r11
    rsi = v5106;

    // 0x1812a34ef: mov r14, r11
    r14 = v5106;

    // 0x1812a34fc: shr r14, cl
    r14 = v5125;

    // 0x1812a352d: mov r11, r13
    r11 = v4859;

    // 0x1812a3530: xor r11, rax
    r11 = v5187;

    // 0x1812a3537: mov rsi, r11
    rsi = v5198;

    // 0x1812a353e: mov r14, r11
    r14 = v5198;

    // 0x1812a357c: mov r11, qword ptr [rbp - 0x20]
    r11 = v2909;

    // 0x1812a3580: xor r11, r10
    r11 = t60;

    // 0x1812a3583: imul r11, r10
    r11 = t61;

    // 0x1812a3587: mov rsi, r11
    rsi = v5295;

    // 0x1812a358a: shr rsi, 0x3c
    rsi = t62;

    // 0x1812a358e: mov r14, r11
    r14 = v5295;

    // 0x1812a3594: shr r14, cl
    r14 = t63;

    // 0x1812a3597: mov ecx, esi
    rcx = t64;

    // 0x1812a3599: shr r14, cl
    r14 = t65;

    // 0x1812a359c: xor r14, r11
    r14 = t66;

    // 0x1812a359f: imul r14, r10
    r14 = t67;

    // 0x1812a35a3: xor r14, qword ptr [rbp - 0x40]
    r14 = t68;

    // 0x1812a35b7: sub r14, r9
    r14 = v5340;

    // 0x1812a35c4: add rax, r14
    rax = t69;

    // 0x1812a35c7: imul rax, qword ptr [rbp - 0x90]
    rax = t70;

    // 0x1812a35cf: add rax, r9
    rax = v5389;

    // 0x1812a35d2: mov r10, rax
    r10 = v5393;

    // 0x1812a35df: mov rdi, r13
    rdi = v4859;

    // 0x1812a35e2: mov r9, r13
    r9 = v4859;

    // 0x1812a35e5: xor r9, rdx
    r9 = v5403;

    // 0x1812a35ec: mov rsi, r9
    rsi = v5416;

    // 0x1812a35f3: mov rax, r9
    rax = v5416;

    // 0x1812a35fb: shr rax, cl
    rax = v5429;

    // 0x1812a3614: mov r9, rdi
    r9 = v5405;

    // 0x1812a3617: mov r8, rdi
    r8 = v5405;

    // 0x1812a361a: xor r9, rdx
    r9 = v5462;

    // 0x1812a3621: mov rsi, r9
    rsi = v5475;

    // 0x1812a3628: mov r11, r9
    r11 = v5475;

    // 0x1812a362d: shr r11, cl
    r11 = v5488;

    // 0x1812a363c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2794;

    // 0x1812a3640: mov rdx, r12
    rdx = v5055;

    // 0x1812a3656: sub r9, r10
    r9 = t71;

    // 0x1812a3690: mov r14, r8
    r14 = v5466;

    // 0x1812a3693: xor r14, rax
    r14 = v5611;

    // 0x1812a369a: mov rsi, r14
    rsi = v5622;

    // 0x1812a36a1: mov r15, r14
    r15 = v5622;

    // 0x1812a36a6: shr r15, cl
    r15 = v5635;

    // 0x1812a36e3: mov r14, r8
    r14 = v5466;

    // 0x1812a36e6: xor r14, r15
    r14 = v5711;

    // 0x1812a36ed: mov rsi, r14
    rsi = v5722;

    // 0x1812a36f4: mov r12, r14
    r12 = v5722;

    // 0x1812a36f9: shr r12, cl
    r12 = v5735;

    // 0x1812a373d: mov r14, r8
    r14 = v5466;

    // 0x1812a3740: xor r14, rax
    r14 = v5825;

    // 0x1812a3747: mov rsi, r14
    rsi = v5836;

    // 0x1812a374e: mov rdi, r14
    rdi = v5836;

    // 0x1812a3754: shr rdi, cl
    rdi = v5849;

    // 0x1812a376d: mov rax, rdi
    rax = v5880;

    // 0x1812a3770: sub rax, r10
    rax = t72;

    // 0x1812a3773: sub rax, r9
    rax = v5900;

    // 0x1812a3780: add r14, rax
    r14 = t73;

    // 0x1812a3788: mov rax, qword ptr [rbp - 0xd0]
    rax = v4221;

    // 0x1812a37a1: mov rsi, rax
    rsi = v5928;

    // 0x1812a37c2: mov rax, rsi
    rax = v5945;

    // 0x1812a37d7: mov r8, rax
    r8 = v5992;

    // 0x1812a382a: or rcx, r11
    rcx = v6140;

    // 0x1812a388c: or rax, r12
    rax = v6286;

    // 0x1812a3899: mov r15, rax
    r15 = v6293;

    // 0x1812a389c: mov r8, rax
    r8 = v6293;

    // 0x1812a389f: xor r15, rdi
    r15 = v6300;

    // 0x1812a38a6: mov rsi, r15
    rsi = v6313;

    // 0x1812a38ad: mov r11, r15
    r11 = v6313;

    // 0x1812a38b6: shr r11, cl
    r11 = v6326;

    // 0x1812a38c8: mov rsi, rax
    rsi = v6293;

    // 0x1812a38cb: xor rsi, r12
    rsi = v6348;

    // 0x1812a38d2: mov rax, rsi
    rax = v6359;

    // 0x1812a38d9: mov r13, rsi
    r13 = v6359;

    // 0x1812a38de: shr r13, cl
    r13 = v6372;

    // 0x1812a391b: mov rdi, r8
    rdi = v6304;

    // 0x1812a391e: xor rdi, rax
    rdi = v6449;

    // 0x1812a3925: mov rsi, rdi
    rsi = v6460;

    // 0x1812a392c: mov r15, rdi
    r15 = v6460;

    // 0x1812a3931: shr r15, cl
    r15 = v6473;

    // 0x1812a3968: mov rdi, r8
    rdi = v6304;

    // 0x1812a396b: xor rdi, rax
    rdi = v6539;

    // 0x1812a3972: mov rsi, rdi
    rsi = v6550;

    // 0x1812a3979: mov r15, rdi
    r15 = v6550;

    // 0x1812a397e: shr r15, cl
    r15 = v6563;

    // 0x1812a39a5: add r9, qword ptr [rbp - 0x10]
    r9 = v5401;

    // 0x1812a39a9: add r9, r14
    r9 = v6622;

    // 0x1812a39b6: mov rdi, r8
    rdi = v6304;

    // 0x1812a39b9: xor rdi, rax
    rdi = v6638;

    // 0x1812a39c0: mov rsi, rdi
    rsi = v6649;

    // 0x1812a39c7: mov r10, rdi
    r10 = v6649;

    // 0x1812a39cc: shr r10, cl
    r10 = v6662;

    // 0x1812a39de: sub r10, r9
    r10 = t74;

    // 0x1812a39eb: add rax, r10
    rax = t75;

    // 0x1812a39f3: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2836;

    // 0x1812a3a08: mov rdx, rsi
    rdx = v6745;

    // 0x1812a3a12: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4840;

    // 0x1812a3a32: mov rcx, rdx
    rcx = v6752;

    // 0x1812a3a39: add r9, rcx
    r9 = v6630;

    // 0x1812a3a3c: sub rax, rcx
    rax = v6710;

    // 0x1812a3a49: sub rcx, r9
    rcx = t76;

    // 0x1812a3a50: sub rax, rcx
    rax = v6828;

    // 0x1812a3a53: add r9, qword ptr [rbp - 0x180]
    r9 = t77;

    // 0x1812a3a5a: add r9, rcx
    r9 = v6858;

    // 0x1812a3a67: add rcx, r9
    rcx = t78;

    // 0x1812a3a6e: add rcx, rax
    rcx = v6876;

    // 0x1812a3a7f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5057;

    // 0x1812a3a87: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3415;

    // 0x1812a3a8b: mov r15, qword ptr [rbp - 0x30]
    r15 = v3350;

    // 0x1812a3a8f: sub r15, rdx
    r15 = t79;

    // 0x1812a3a92: mov rax, qword ptr [rbp - 0x90]
    rax = v3801;

    // 0x1812a3a99: or rax, qword ptr [rbp - 0x100]
    rax = v6925;

    // 0x1812a3aa4: imul rax, r15
    rax = t80;

    // 0x1812a3ab6: add rdx, rax
    rdx = t81;

    // 0x1812a3ac0: sub rcx, rdx
    rcx = t82;

    // 0x1812a3acd: add r13, rcx
    r13 = t83;

    // 0x1812a3ad0: mov rcx, r13
    rcx = v6987;

    // 0x1812a3ae2: add rax, rcx
    rax = v6945;

    // 0x1812a3ae5: sub r15, rax
    r15 = t84;

    // 0x1812a3af9: mov rdi, r8
    rdi = v6304;

    // 0x1812a3afc: xor rdi, rax
    rdi = v7028;

    // 0x1812a3b03: mov rsi, rdi
    rsi = v7050;

    // 0x1812a3b0a: mov rdx, rdi
    rdx = v7050;

    // 0x1812a3b0f: shr rdx, cl
    rdx = v7063;

    // 0x1812a3b24: xor r8, rdi
    r8 = v7090;

    // 0x1812a3b2b: mov rsi, r8
    rsi = v7099;

    // 0x1812a3b32: mov r9, r8
    r9 = v7099;

    // 0x1812a3b37: shr r9, cl
    r9 = v7112;

    // 0x1812a3b6d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3454;

    // 0x1812a3b71: and eax, esi
    rax = t85;

    // 0x1812a3b80: lea eax, [rdx + rax*2]
    rax = t86;

    // 0x1812a3b83: lea r8d, [rcx + rsi]
    r8 = t87;

    // 0x1812a3b87: mov r9, rsi
    r9 = v7186;

    // 0x1812a3b8a: mov edx, r8d
    rdx = t87;

    // 0x1812a3b8d: sub r8d, eax
    r8 = t88;

    // 0x1812a3b90: shr rsi, 0x17
    rsi = t89;

    // 0x1812a3b94: mov rax, rcx
    rax = v7176;

    // 0x1812a3b9b: and esi, eax
    rsi = t90;

    // 0x1812a3bbb: mov edi, r9d
    rdi = t91;

    // 0x1812a3bc3: and edi, eax
    rdi = t92;

    // 0x1812a3bc5: and edx, eax
    rdx = t93;

    // 0x1812a3bc7: and r8d, eax
    r8 = t94;

    // 0x1812a3bcf: mov rax, r9
    rax = v7218;

    // 0x1812a3bd2: mov r10, r9
    r10 = v7218;

    // 0x1812a3bd5: shr rax, 0x18
    rax = t95;

    // 0x1812a3bd9: mov r12, rcx
    r12 = v7176;

    // 0x1812a3be0: lea r9d, [r12 + rax]
    r9 = t96;

    // 0x1812a3be4: and eax, ebx
    rax = t97;

    // 0x1812a3beb: seta r11b
    r11 = t98;

    // 0x1812a3bf5: seta r14b
    r14 = t99;

    // 0x1812a3bf9: add r9d, r11d
    r9 = t100;

    // 0x1812a3bfc: mov edi, r9d
    rdi = t100;

    // 0x1812a3bff: sub r9d, esi
    r9 = t101;

    // 0x1812a3c02: sub r9d, r14d
    r9 = t102;

    // 0x1812a3c05: mov r15d, r9d
    r15 = t102;

    // 0x1812a3c08: shl r9, 0x18
    r9 = t103;

    // 0x1812a3c0c: or r8, r9
    r8 = t104;

    // 0x1812a3c0f: mov rbx, r10
    rbx = v7320;

    // 0x1812a3c12: mov rdx, r10
    rdx = v7320;

    // 0x1812a3c15: shr rdx, 0x2f
    rdx = t105;

    // 0x1812a3c19: mov r9, rcx
    r9 = v7176;

    // 0x1812a3c20: and edx, ecx
    rdx = t106;

    // 0x1812a3c27: and edi, ecx
    rdi = t107;

    // 0x1812a3c29: and r15d, ecx
    r15 = t108;

    // 0x1812a3c2c: shr rbx, 0x30
    rbx = t109;

    // 0x1812a3c38: seta cl
    rcx = t110;

    // 0x1812a3c3b: add r12d, r11d
    r12 = t111;

    // 0x1812a3c47: sete al
    rax = t112;

    // 0x1812a3c4a: and eax, r11d
    rax = t113;

    // 0x1812a3c4d: or eax, ecx
    rax = t114;

    // 0x1812a3c54: seta cl
    rcx = t115;

    // 0x1812a3c57: add esi, r14d
    rsi = t116;

    // 0x1812a3c5a: neg esi
    rsi = t117;

    // 0x1812a3c64: sete dil
    rdi = t118;

    // 0x1812a3c68: and edi, r14d
    rdi = t119;

    // 0x1812a3c6b: or edi, ecx
    rdi = t120;

    // 0x1812a3c6d: add edi, edx
    rdi = t121;

    // 0x1812a3c6f: add r9d, ebx
    r9 = t122;

    // 0x1812a3c72: add r9d, eax
    r9 = t123;

    // 0x1812a3c75: sub r9d, edi
    r9 = t124;

    // 0x1812a3c78: shl r9, 0x30
    r9 = t125;

    // 0x1812a3c86: and r8, rax
    r8 = t126;

    // 0x1812a3c89: or r8, r9
    r8 = t127;

    // 0x1812a3c90: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6958;

    // 0x1812a3c97: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6997;

    // 0x1812a3c9e: add rcx, rdx
    rcx = v7683;

    // 0x1812a3ca1: sub r13, rdx
    r13 = v6987;

    // 0x1812a3ca4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7272;

    // 0x1812a3ca8: add rcx, rdx
    rcx = v7687;

    // 0x1812a3cab: sub r13, rdx
    r13 = v7695;

    // 0x1812a3cae: mov rax, r8
    rax = v7665;

    // 0x1812a3cb1: sub rax, rcx
    rax = t128;

    // 0x1812a3cb4: mov rdx, rcx
    rdx = v7705;

    // 0x1812a3cb7: mov rcx, rax
    rcx = v7723;

    // 0x1812a3cc2: sub r13, rcx
    r13 = v7713;

    // 0x1812a3cc5: sub rax, rcx
    rax = v7723;

    // 0x1812a3cc8: add rcx, rdx
    rcx = v7731;

    // 0x1812a3cd0: sub rax, r13
    rax = v7747;

    // 0x1812a3cd3: add rcx, r13
    rcx = v7755;

    // 0x1812a3cd6: mov r10, rcx
    r10 = v7775;

    // 0x1812a3ceb: mov r9, qword ptr [rbp - 0x20]
    r9 = v2909;

    // 0x1812a3cef: mov r8, r9
    r8 = v7791;

    // 0x1812a3cf2: xor r8, rdx
    r8 = t129;

    // 0x1812a3cf5: imul r8, rdx
    r8 = t130;

    // 0x1812a3cf9: mov rsi, r8
    rsi = v7802;

    // 0x1812a3cfc: shr rsi, 0x3c
    rsi = t131;

    // 0x1812a3d00: mov rdi, r8
    rdi = v7802;

    // 0x1812a3d03: mov bl, byte ptr [rbp - 0x70]
    rbx = t132;

    // 0x1812a3d06: mov ecx, ebx
    rcx = t133;

    // 0x1812a3d08: shr rdi, cl
    rdi = t134;

    // 0x1812a3d0b: mov ecx, esi
    rcx = t135;

    // 0x1812a3d0d: shr rdi, cl
    rdi = t136;

    // 0x1812a3d10: add r10, rax
    r10 = v7783;

    // 0x1812a3d1a: xor rdi, r8
    rdi = t137;

    // 0x1812a3d27: mov rcx, r9
    rcx = v7791;

    // 0x1812a3d2a: xor rcx, rax
    rcx = t138;

    // 0x1812a3d2d: imul rcx, rax
    rcx = t139;

    // 0x1812a3d31: mov rsi, rcx
    rsi = v7876;

    // 0x1812a3d34: shr rsi, 0x3c
    rsi = t140;

    // 0x1812a3d38: mov r10, rcx
    r10 = v7876;

    // 0x1812a3d3b: mov r8, rcx
    r8 = v7876;

    // 0x1812a3d3e: mov ecx, ebx
    rcx = t141;

    // 0x1812a3d40: shr r10, cl
    r10 = t142;

    // 0x1812a3d43: mov ecx, esi
    rcx = t143;

    // 0x1812a3d45: shr r10, cl
    r10 = t144;

    // 0x1812a3d48: imul rdi, rdx
    rdi = t145;

    // 0x1812a3d4c: xor r10, r8
    r10 = t146;

    // 0x1812a3d4f: imul r10, rax
    r10 = t147;

    // 0x1812a3d53: xor r10, rdi
    r10 = t148;

    // 0x1812a3d60: xor rax, r10
    rax = t149;

    // 0x1812a3d6d: add rsi, rax
    rsi = t150;

    // 0x1812a3d7e: mov r11, qword ptr [rbp - 0x128]
    r11 = v3376;

    // 0x1812a3d85: sub r11, r15
    r11 = t151;

    // 0x1812a3d92: add r11, rbx
    r11 = t152;

    // 0x1812a3d95: mov rax, qword ptr [rbp - 0x100]
    rax = v5349;

    // 0x1812a3da0: xor rsi, qword ptr [rbp - 0x38]
    rsi = t153;

    // 0x1812a3da4: add r15, rax
    r15 = v7956;

    // 0x1812a3daa: add rsi, rbx
    rsi = v7989;

    // 0x1812a3dad: add rbx, qword ptr [rbp - 0x60]
    rbx = v7257;

    // 0x1812a3db1: imul rsi, qword ptr [rbp - 0x90]
    rsi = t154;

    // 0x1812a3db9: add rax, rsi
    rax = v8028;

    // 0x1812a3dbc: sub r11, rax
    r11 = t155;

    // 0x1812a3dda: sub rbx, rsi
    rbx = t156;

    // 0x1812a3de5: sub r11, rbx
    r11 = v8040;

    // 0x1812a3dfc: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2792;

    // 0x1812a3e0b: mov r12, rdi
    r12 = v8113;

    // 0x1812a3e12: mov r14, r8
    r14 = v8059;

    // 0x1812a3e3b: mov r13, qword ptr [rbp - 0x28]
    r13 = v2792;

    // 0x1812a3e3f: mov rcx, r13
    rcx = v8201;

    // 0x1812a3e86: add rsi, r15
    rsi = t157;

    // 0x1812a3e89: add rsi, rbx
    rsi = v8327;

    // 0x1812a3e8c: add rsi, r11
    rsi = v8335;

    // 0x1812a3e8f: mov rdx, r9
    rdx = v8309;

    // 0x1812a3e92: sub rdx, rsi
    rdx = t158;

    // 0x1812a3e9f: add rdx, rax
    rdx = t159;

    // 0x1812a3ea2: mov rax, r13
    rax = v8201;

    // 0x1812a3ea5: mov rdi, r13
    rdi = v8201;

    // 0x1812a3eb6: mov r8, rdx
    r8 = v8363;

    // 0x1812a3eb9: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6745;

    // 0x1812a3ec4: sub rdi, rsi
    rdi = t160;

    // 0x1812a3ec7: sub rdi, r8
    rdi = v8389;

    // 0x1812a3ed4: add r9, rdi
    r9 = t161;

    // 0x1812a3ed7: sub rdx, r8
    rdx = v8363;

    // 0x1812a3eda: add r8, rsi
    r8 = v8343;

    // 0x1812a3edd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6774;

    // 0x1812a3ee5: sub rdx, r9
    rdx = v8415;

    // 0x1812a3ee8: add r8, r9
    r8 = v8423;

    // 0x1812a3ef5: add rsi, r8
    rsi = t162;

    // 0x1812a3ef8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6796;

    // 0x1812a3f03: add rsi, rdx
    rsi = v8455;

    // 0x1812a3f17: mov r11, qword ptr [rbp - 0x58]
    r11 = v2794;

    // 0x1812a3f2b: xor rsi, qword ptr [rbp - 0x38]
    rsi = t163;

    // 0x1812a3f39: xor rdx, r10
    rdx = t164;

    // 0x1812a3f46: add rdi, rdx
    rdi = t165;

    // 0x1812a3f49: mov r10, qword ptr [rbp - 0x130]
    r10 = v3389;

    // 0x1812a3f50: sub r10, rsi
    r10 = t166;

    // 0x1812a3f53: mov r8, qword ptr [rbp - 0x100]
    r8 = v5349;

    // 0x1812a3f5e: add rsi, r8
    rsi = v8509;

    // 0x1812a3f61: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3363;

    // 0x1812a3f68: sub rdx, rsi
    rdx = t167;

    // 0x1812a3f6b: add rdi, rdx
    rdi = t168;

    // 0x1812a3f6e: imul rdi, qword ptr [rbp - 0x90]
    rdi = t169;

    // 0x1812a3f76: add rsi, rdi
    rsi = t170;

    // 0x1812a3f86: sub r9, rsi
    r9 = t171;

    // 0x1812a3f93: add rdx, r9
    rdx = t172;

    // 0x1812a3f96: add rdi, r8
    rdi = v8577;

    // 0x1812a3f99: mov r8, r10
    r8 = v8537;

    // 0x1812a3f9c: sub r8, rdi
    r8 = t173;

    // 0x1812a3f9f: mov rdi, rdx
    rdi = v8608;

    // 0x1812a3fa2: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5523;

    // 0x1812a3fad: add rsi, rdi
    rsi = v8581;

    // 0x1812a3fb0: sub r8, rdi
    r8 = v8626;

    // 0x1812a3fb3: mov r15, qword ptr [rbp - 0xe0]
    r15 = v6098;

    // 0x1812a3fbe: add rsi, r8
    rsi = v8642;

    // 0x1812a3fc1: mov r9, r8
    r9 = v8660;

    // 0x1812a3fce: mov r12, qword ptr [rbp - 0x68]
    r12 = v7147;

    // 0x1812a3fd9: sub r8, rsi
    r8 = t174;

    // 0x1812a3fe6: add r10, r8
    r10 = t175;

    // 0x1812a3fe9: sub rdx, rdi
    rdx = v8608;

    // 0x1812a3fec: sub rdx, r9
    rdx = v8714;

    // 0x1812a3fef: mov rdi, r14
    rdi = v8383;

    // 0x1812a3ff6: add rsi, rdi
    rsi = v8664;

    // 0x1812a3ff9: sub rdx, rdi
    rdx = v8722;

    // 0x1812a3ffc: sub r10, rdi
    r10 = v8706;

    // 0x1812a4003: add rsi, rdx
    rsi = v8736;

    // 0x1812a4006: sub r10, rdx
    r10 = v8752;

    // 0x1812a400d: add r10, rsi
    r10 = v8764;

    // 0x1812a4017: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4840;

    // 0x1812a402f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3402;

    // 0x1812a4036: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7665;

    // 0x1812a403a: sub rdi, rdx
    rdi = t176;

    // 0x1812a4041: add rdi, rdx
    rdi = v8832;

    // 0x1812a4072: mov r9, r8
    r9 = v8878;

    // 0x1812a408b: mov rax, qword ptr [rbp - 0x20]
    rax = v8113;

    // 0x1812a40d9: mov rcx, rdi
    rcx = v9070;

    // 0x1812a40dc: mov rax, qword ptr [rbp - 0x48]
    rax = v3415;

    // 0x1812a40e0: sub rcx, rax
    rcx = t177;

    // 0x1812a40e7: add rcx, rax
    rcx = v9079;

    // 0x1812a40fd: or rax, r15
    rax = v9123;

    // 0x1812a4107: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3073;

    // 0x1812a410e: imul rcx, rax
    rcx = v9148;

    // 0x1812a4112: sub rdi, rcx
    rdi = t178;

    // 0x1812a411f: add rdi, rax
    rdi = t179;

    // 0x1812a4122: mov rax, rdi
    rax = v9164;

    // 0x1812a4125: mov rbx, r14
    rbx = v8383;

    // 0x1812a412c: add rcx, rax
    rcx = v9150;

    // 0x1812a412f: sub rdi, rax
    rdi = v9164;

    // 0x1812a4132: mov rax, rcx
    rax = v9180;

    // 0x1812a4135: neg rax
    rax = t180;

    // 0x1812a4138: mov r9, qword ptr [rbp - 0x10]
    r9 = v6774;

    // 0x1812a4140: sub rdi, rax
    rdi = v9188;

    // 0x1812a4143: add rax, rcx
    rax = v9180;

    // 0x1812a4150: add rcx, rax
    rcx = t181;

    // 0x1812a4153: mov r14, qword ptr [rbp - 0x88]
    r14 = v6796;

    // 0x1812a415e: add rcx, rdi
    rcx = v9230;

    // 0x1812a4168: mov rax, qword ptr [rbp - 0x50]
    rax = v3132;

    // 0x1812a416c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3428;

    // 0x1812a4173: sub rdx, rax
    rdx = t182;

    // 0x1812a4180: add rdx, rcx
    rdx = t183;

    // 0x1812a4183: mov rdi, r13
    rdi = v8636;

    // 0x1812a4186: mov rcx, r13
    rcx = v8636;

    // 0x1812a4189: or rcx, r15
    rcx = v8658;

    // 0x1812a418c: mov r8, qword ptr [rbp - 0x80]
    r8 = v6927;

    // 0x1812a4190: or rcx, r8
    rcx = v9296;

    // 0x1812a4193: imul rcx, rdx
    rcx = t184;

    // 0x1812a4197: add rax, rcx
    rax = t185;

    // 0x1812a419a: mov r10, rcx
    r10 = v9305;

    // 0x1812a419d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8678;

    // 0x1812a41a1: sub rcx, rax
    rcx = t186;

    // 0x1812a41ae: add rax, rcx
    rax = t187;

    // 0x1812a41b1: sub rdx, r10
    rdx = t188;

    // 0x1812a41b4: add r10, qword ptr [rbp - 0xa0]
    r10 = t189;

    // 0x1812a41bb: mov rcx, rbx
    rcx = v9174;

    // 0x1812a41c2: sub rdx, rcx
    rdx = v9339;

    // 0x1812a41c5: sub rax, rcx
    rax = v9331;

    // 0x1812a41c8: add r10, rcx
    r10 = v9347;

    // 0x1812a41cf: sub rax, rdx
    rax = v9369;

    // 0x1812a41d2: add r10, rdx
    r10 = v9377;

    // 0x1812a41d9: add r10, rax
    r10 = v9397;

    // 0x1812a41e3: mov rax, qword ptr [rbp - 0xb8]
    rax = v3441;

    // 0x1812a41ea: mov r13, qword ptr [rbp - 0x30]
    r13 = v8309;

    // 0x1812a41f5: add r13, rax
    r13 = v9428;

    // 0x1812a4228: mov rax, qword ptr [rbp - 0xf0]
    rax = v3467;

    // 0x1812a422f: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3638;

    // 0x1812a4246: mov rdx, r8
    rdx = v9296;

    // 0x1812a4249: imul rdx, rax
    rdx = t190;

    // 0x1812a4251: add rcx, rdx
    rcx = t191;

    // 0x1812a425b: sub rsi, rcx
    rsi = t192;

    // 0x1812a425e: add rsi, r9
    rsi = t193;

    // 0x1812a4273: sub rax, rdx
    rax = t194;

    // 0x1812a4276: sub rax, rsi
    rax = v9588;

    // 0x1812a429c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5947;

    // 0x1812a42ce: mov r13, rdx
    r13 = v9643;

    // 0x1812a42e9: mov r8, qword ptr [rbp - 0xc0]
    r8 = v6012;

    // 0x1812a4308: mov rax, r12
    rax = v9480;

    // 0x1812a4355: mov rax, qword ptr [rbp - 0x20]
    rax = v9692;

    // 0x1812a43a6: mov r9, qword ptr [rbp - 0xb8]
    r9 = v9763;

    // 0x1812a43ad: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9746;

    // 0x1812a43b7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9823;

    // 0x1812a43c8: mov rax, qword ptr [rbp - 0xa8]
    rax = v9867;

    // 0x1812a43cf: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9935;

    // 0x1812a43ec: or rdx, r14
    rdx = v10107;

    // 0x1812a43f2: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v6179;

    // 0x1812a4442: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6012;

    // 0x1812a44a0: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9746;

    // 0x1812a44e2: mov rax, qword ptr [rbp - 0xa8]
    rax = v9867;

    // 0x1812a456f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v9604;

    // 0x1812a4576: mov rdi, qword ptr [rbp - 0x198]
    rdi = v9573;

    // 0x1812a4581: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9527;

    // 0x1812a4588: add rcx, rax
    rcx = v10678;

    // 0x1812a458b: sub rdx, rcx
    rdx = t195;

    // 0x1812a4598: add rdx, rcx
    rdx = t196;

    // 0x1812a459f: add rdx, r15
    rdx = v10698;

    // 0x1812a45a2: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9554;

    // 0x1812a45a9: sub rcx, rdi
    rcx = v10721;

    // 0x1812a45ac: sub rcx, rsi
    rcx = v10723;

    // 0x1812a45af: mov r10, qword ptr [rbp - 0x80]
    r10 = v9512;

    // 0x1812a45b3: add r10, qword ptr [rbp - 0x1e0]
    r10 = t197;

    // 0x1812a45ba: add r10, rax
    r10 = v10741;

    // 0x1812a45bd: mov rax, rdx
    rax = v10713;

    // 0x1812a45c0: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6745;

    // 0x1812a45cb: sub rcx, rax
    rcx = v10731;

    // 0x1812a45ce: sub rdx, rax
    rdx = v10713;

    // 0x1812a45d1: add r10, rax
    r10 = v10749;

    // 0x1812a45d4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6774;

    // 0x1812a45d8: mov rax, rcx
    rax = v10765;

    // 0x1812a45df: sub rdx, rax
    rdx = v10773;

    // 0x1812a45e2: add r10, rax
    r10 = v10781;

    // 0x1812a45e5: mov r8, qword ptr [rbp - 0x88]
    r8 = v6796;

    // 0x1812a45f0: add r10, rdx
    r10 = v10805;

    // 0x1812a4601: mov rdx, qword ptr [rbp - 0x218]
    rdx = v2851;

    // 0x1812a4608: sub rdx, rcx
    rdx = t198;

    // 0x1812a4615: add rax, rdx
    rax = t199;

    // 0x1812a4618: imul rax, qword ptr [rbp - 0x1a0]
    rax = v10848;

    // 0x1812a4620: add rcx, rax
    rcx = t200;

    // 0x1812a4623: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8678;

    // 0x1812a4627: sub rsi, rcx
    rsi = t201;

    // 0x1812a4634: add rdx, rsi
    rdx = t202;

    // 0x1812a4637: mov rsi, r9
    rsi = v10759;

    // 0x1812a463e: add rax, rsi
    rax = v10856;

    // 0x1812a4641: sub rdx, rsi
    rdx = v10880;

    // 0x1812a4644: add rsi, rcx
    rsi = v10860;

    // 0x1812a4647: neg rax
    rax = t203;

    // 0x1812a464e: sub rdx, rax
    rdx = v10902;

    // 0x1812a4651: add rsi, rax
    rsi = v10910;

    // 0x1812a465e: add rcx, rsi
    rcx = t204;

    // 0x1812a4665: add rcx, rdx
    rcx = v10948;

    // 0x1812a4668: mov rsi, qword ptr [rbp - 0x208]
    rsi = v3493;

    // 0x1812a4680: mov rdi, qword ptr [rbp - 0x210]
    rdi = v3480;

    // 0x1812a46ae: mov eax, dword ptr [rbp - 0x170]
    rax = t205;

    // 0x1812a46b4: and al, byte ptr [rbp - 3]
    rax = t206;

    // 0x1812a46b7: movzx eax, al
    rax = t207;

    // 0x1812a46ba: mov esi, dword ptr [rbp - 0x174]
    rsi = t208;

    // 0x1812a46c0: and esi, eax
    rsi = t209;

    // 0x1812a46c2: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5523;

    // 0x1812a46cc: or esi, ebx
    rsi = t209;

    // 0x1812a46dc: mov rax, qword ptr [rbp - 0xf8]
    rax = v2836;

    // 0x1812a46ee: or r8d, esi
    r8 = t209;

    // 0x1812a46ff: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4840;

    // 0x1812a4708: or r8d, esi
    r8 = t209;

    // 0x1812a4716: or esi, r8d
    rsi = t209;

    // 0x1812a471e: or eax, esi
    rax = t209;

    // 0x1812a4727: add rdx, rdi
    rdx = v11172;

    // 0x1812a472a: add rax, qword ptr [rbp - 0x1f8]
    rax = v3956;

    // 0x1812a4738: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v5682;

    // 0x1812a4750: mov r15, qword ptr [rbp - 0x1c0]
    r15 = v5880;

    // 0x1812a4761: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v2673;

    // 0x1812a4768: mov r13, qword ptr [rbp - 0x1b8]
    r13 = v6888;

    // 0x1812a4773: mov rdi, qword ptr [rbp - 0x120]
    rdi = v7839;

    // 0x1812a477f: mov rdi, qword ptr [rbp - 0x128]
    rdi = v8469;

    // 0x1812a478b: mov rdi, qword ptr [rbp - 0x130]
    rdi = v8784;

    // 0x1812a479a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8848;

    // 0x1812a47a6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9093;

    // 0x1812a47b2: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9244;

    // 0x1812a47c1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9409;

    // 0x1812a47d0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9444;

    // 0x1812a47fc: setne cl
    rcx = t210;

    // 0x1812a4809: mov r14, qword ptr [rbp - 0x100]
    r14 = v5349;

    // 0x1812a481e: add rdi, rax
    rdi = v11406;

    // 0x1812a4821: imul rdi, qword ptr [rbp - 0x90]
    rdi = t211;

    // 0x1812a4829: sub rax, rdi
    rax = t212;

    // 0x1812a4836: lea r8, [rax + rdx]
    r8 = t213;

    // 0x1812a483e: sub rax, r8
    rax = v11420;

    // 0x1812a484b: add r9, rax
    r9 = t214;

    // 0x1812a4856: sub rax, r9
    rax = v11436;

    // 0x1812a4863: lea r10, [rax + r11]
    r10 = t215;

    // 0x1812a486f: or cl, byte ptr [rbp - 1]
    rcx = t210;

    // 0x1812a4872: sub rax, r10
    rax = v11458;

    // 0x1812a4875: add rdx, rax
    rdx = t216;

    // 0x1812a4878: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6774;

    // 0x1812a4885: imul rcx, rsi
    rcx = v11218;

    // 0x1812a4889: mov rbx, r15
    rbx = v11216;

    // 0x1812a48b9: sub rax, rdx
    rax = v11481;

    // 0x1812a48bc: add rax, r11
    rax = t217;

    // 0x1812a48c7: add rcx, qword ptr [rbp - 0x188]
    rcx = v3363;

    // 0x1812a48ce: add rcx, rdi
    rcx = t218;

    // 0x1812a48d1: add rcx, r8
    rcx = v11589;

    // 0x1812a48d4: add rcx, r9
    rcx = v11597;

    // 0x1812a48d7: add rcx, r10
    rcx = v11605;

    // 0x1812a48da: add rcx, rdx
    rcx = v11613;

    // 0x1812a48dd: add rcx, r13
    rcx = t219;

    // 0x1812a48ea: add rdx, rax
    rdx = v11637;

    // 0x1812a48ed: add rdx, rcx
    rdx = t220;

    // 0x1812a48f7: pop rbp
    rbp = v2057;

    // 0x1803e8dbd: mov rsp, r12
    rsp = v11233;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11248;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11261;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11274;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11287;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11300;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11313;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11326;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11339;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v10819;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10960;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801987f6: mov rdi, rcx
    rdi = v11695;

    // 0x180198803: mov r8, rcx
    r8 = v11695;

    // 0x180198806: imul r8, rax
    r8 = t221;

    // 0x18019880a: mov r14, r8
    r14 = v11833;

    // 0x18019880d: shr r14, 0x20
    r14 = t222;

    // 0x180198811: mov rcx, r8
    rcx = v11833;

    // 0x180198814: shr rcx, 0x3c
    rcx = t223;

    // 0x180198818: shr r14, cl
    r14 = t224;

    // 0x18019881b: mov rsi, rdx
    rsi = v11697;

    // 0x18019881e: xor r14, r8
    r14 = t225;

    // 0x180198821: imul r14, rax
    r14 = t226;

    // 0x180198825: xor r14, rdi
    r14 = t227;

    // 0x180198832: imul rax, r14
    rax = t228;

    // 0x18019883d: neg rax
    rax = t229;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t230;

    // 0x180198859: neg rax
    rax = t231;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t232;

    // 0x180198875: neg rax
    rax = t233;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t234;

    // 0x180198894: xor r8, rdi
    r8 = t235;

    // 0x180198897: xor r8, rax
    r8 = t236;

    // 0x1801988a4: imul rax, r14
    rax = t237;

    // 0x1801988af: sub r9, rax
    r9 = t238;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t239;
    *(uint8_t*)0x7fff001fee4e = t240;
    *(uint8_t*)0x7fff001fee4d = t241;
    *(uint8_t*)0x7fff001fee4c = t242;
    *(uint8_t*)0x7fff001fee4b = t243;
    *(uint8_t*)0x7fff001fee4a = t244;
    *(uint8_t*)0x7fff001fee49 = t245;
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
    *(uint8_t*)0x7fff001fee7f = t246;
    *(uint8_t*)0x7fff001fee7e = t247;
    *(uint8_t*)0x7fff001fee7d = t248;
    *(uint8_t*)0x7fff001fee7c = t249;
    *(uint8_t*)0x7fff001fee7b = t250;
    *(uint8_t*)0x7fff001fee7a = t251;
    *(uint8_t*)0x7fff001fee79 = t252;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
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
    *(uint8_t*)0x7fff001feebf = t260;
    *(uint8_t*)0x7fff001feebe = t261;
    *(uint8_t*)0x7fff001feebd = t262;
    *(uint8_t*)0x7fff001feebc = t263;
    *(uint8_t*)0x7fff001feebb = t264;
    *(uint8_t*)0x7fff001feeba = t265;
    *(uint8_t*)0x7fff001feeb9 = t266;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t267;
    *(uint8_t*)0x7fff001feec6 = t268;
    *(uint8_t*)0x7fff001feec5 = t269;
    *(uint8_t*)0x7fff001feec4 = t270;
    *(uint8_t*)0x7fff001feec3 = t271;
    *(uint8_t*)0x7fff001feec2 = t272;
    *(uint8_t*)0x7fff001feec1 = t273;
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
    *(uint8_t*)0x7fff001feee7 = t274;
    *(uint8_t*)0x7fff001feee6 = t275;
    *(uint8_t*)0x7fff001feee5 = t276;
    *(uint8_t*)0x7fff001feee4 = t277;
    *(uint8_t*)0x7fff001feee3 = t278;
    *(uint8_t*)0x7fff001feee2 = t279;
    *(uint8_t*)0x7fff001feee1 = t280;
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
    *(uint8_t*)0x7fff001feeff = t281;
    *(uint8_t*)0x7fff001feefe = t282;
    *(uint8_t*)0x7fff001feefd = t283;
    *(uint8_t*)0x7fff001feefc = t284;
    *(uint8_t*)0x7fff001feefb = t285;
    *(uint8_t*)0x7fff001feefa = t286;
    *(uint8_t*)0x7fff001feef9 = t287;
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
    *(uint8_t*)0x7fff001fef0f = t288;
    *(uint8_t*)0x7fff001fef0e = t289;
    *(uint8_t*)0x7fff001fef0d = t290;
    *(uint8_t*)0x7fff001fef0c = t291;
    *(uint8_t*)0x7fff001fef0b = t292;
    *(uint8_t*)0x7fff001fef0a = t293;
    *(uint8_t*)0x7fff001fef09 = t294;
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
    *(uint8_t*)0x7fff001fef37 = t295;
    *(uint8_t*)0x7fff001fef36 = t296;
    *(uint8_t*)0x7fff001fef35 = t297;
    *(uint8_t*)0x7fff001fef34 = t298;
    *(uint8_t*)0x7fff001fef33 = t299;
    *(uint8_t*)0x7fff001fef32 = t300;
    *(uint8_t*)0x7fff001fef31 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef7f = t309;
    *(uint8_t*)0x7fff001fef7e = t310;
    *(uint8_t*)0x7fff001fef7d = t311;
    *(uint8_t*)0x7fff001fef7c = t312;
    *(uint8_t*)0x7fff001fef7b = t313;
    *(uint8_t*)0x7fff001fef7a = t314;
    *(uint8_t*)0x7fff001fef79 = t315;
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
    *(uint8_t*)0x7fff001fefbf = t316;
    *(uint8_t*)0x7fff001fefbe = t317;
    *(uint8_t*)0x7fff001fefbd = t318;
    *(uint8_t*)0x7fff001fefbc = t319;
    *(uint8_t*)0x7fff001fefbb = t320;
    *(uint8_t*)0x7fff001fefba = t321;
    *(uint8_t*)0x7fff001fefb9 = t322;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180404086: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813cb271: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813cb282: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812a2d1b: push rbp
    *(uint8_t*)0x7fff001fee37 = t316;
    *(uint8_t*)0x7fff001fee36 = t317;
    *(uint8_t*)0x7fff001fee35 = t318;
    *(uint8_t*)0x7fff001fee34 = t319;
    *(uint8_t*)0x7fff001fee33 = t320;
    *(uint8_t*)0x7fff001fee32 = t321;
    *(uint8_t*)0x7fff001fee31 = t322;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812a2d4d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe868c77dbbd40f55;

    // 0x1812a2d50: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1812a2d60: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe868c77dbbd40f56;

    // 0x1812a2d69: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2836;

    // 0x1812a2d78: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t323;
    *(uint8_t*)0x7fff001fec1e = t324;
    *(uint8_t*)0x7fff001fec1d = t325;
    *(uint8_t*)0x7fff001fec1c = t326;
    *(uint8_t*)0x7fff001fec1b = t327;
    *(uint8_t*)0x7fff001fec1a = t328;
    *(uint8_t*)0x7fff001fec19 = t329;
    *(uint64_t*)0x7fff001fec18 = v2851;

    // 0x1812a2d89: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x1812a2da1: movzx edx, dl
    *(bytes<0>*)<sym> = t330;
    *(bytes<0>*)<sym> = t331;

    // 0x1812a2dc5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x41;
    *(uint8_t*)0x7fff001fedde = 0x51;
    *(uint8_t*)0x7fff001feddd = 0xfc;
    *(uint8_t*)0x7fff001feddc = 0x25;
    *(uint8_t*)0x7fff001feddb = 0x4b;
    *(uint8_t*)0x7fff001fedda = 0xc5;
    *(uint8_t*)0x7fff001fedd9 = 0xcd;
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x1812a2dda: mov ecx, esi
    *(bytes<0>*)<sym> = t332;

    // 0x1812a2e10: mov ecx, esi
    *(bytes<0>*)<sym> = t333;

    // 0x1812a2e31: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t334;
    *(uint8_t*)0x7fff001fed86 = t335;
    *(uint8_t*)0x7fff001fed85 = t336;
    *(uint8_t*)0x7fff001fed84 = t337;
    *(uint8_t*)0x7fff001fed83 = t338;
    *(uint8_t*)0x7fff001fed82 = t339;
    *(uint8_t*)0x7fff001fed81 = t340;
    *(uint64_t*)0x7fff001fed80 = v3073;

    // 0x1812a2e4c: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1812a2e63: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3132;

    // 0x1812a2e76: cmp r11, rax
    *(bytes<0>*)<sym> = t341;

    // 0x1812a2e7c: mov r13d, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x1812a2e7f: mov dword ptr [rbp - 0x174], ecx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = t343;
    *(uint32_t*)0x7fff001fecbc = t342;

    // 0x1812a2e92: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t344;
    *(uint8_t*)0x7fff001fee16 = t345;
    *(uint8_t*)0x7fff001fee15 = t346;
    *(uint8_t*)0x7fff001fee14 = t347;
    *(uint8_t*)0x7fff001fee13 = t348;
    *(uint8_t*)0x7fff001fee12 = t349;
    *(uint8_t*)0x7fff001fee11 = t350;
    *(uint64_t*)0x7fff001fee10 = v2909;

    // 0x1812a2eb1: mov ecx, esi
    *(bytes<0>*)<sym> = t351;

    // 0x1812a2ec0: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t352;
    *(uint8_t*)0x7fff001fedf6 = t353;
    *(uint8_t*)0x7fff001fedf5 = t354;
    *(uint8_t*)0x7fff001fedf4 = t355;
    *(uint8_t*)0x7fff001fedf3 = t356;
    *(uint8_t*)0x7fff001fedf2 = t357;
    *(uint8_t*)0x7fff001fedf1 = t358;
    *(uint64_t*)0x7fff001fedf0 = v3009;

    // 0x1812a2ece: cmp rbx, rax
    *(bytes<0>*)<sym> = t359;

    // 0x1812a2ed4: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = t360;
    *(uint8_t*)0x7fff001fee2d = t360;

    // 0x1812a2efb: mov ecx, esi
    *(bytes<0>*)<sym> = t361;

    // 0x1812a2f04: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xa;
    *(uint8_t*)0x7fff001fecb6 = 0xf9;
    *(uint8_t*)0x7fff001fecb5 = 0x45;
    *(uint8_t*)0x7fff001fecb4 = 0x4b;
    *(uint8_t*)0x7fff001fecb3 = 0x8a;
    *(uint8_t*)0x7fff001fecb2 = 0xe9;
    *(uint8_t*)0x7fff001fecb1 = 0xc3;
    *(uint64_t*)0x7fff001fecb0 = v3337;

    // 0x1812a2f10: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t362;
    *(uint8_t*)0x7fff001fee06 = t363;
    *(uint8_t*)0x7fff001fee05 = t364;
    *(uint8_t*)0x7fff001fee04 = t365;
    *(uint8_t*)0x7fff001fee03 = t366;
    *(uint8_t*)0x7fff001fee02 = t367;
    *(uint8_t*)0x7fff001fee01 = t368;
    *(uint64_t*)0x7fff001fee00 = v3350;

    // 0x1812a2f19: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v3363;

    // 0x1812a2f25: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t369;
    *(uint8_t*)0x7fff001fed0e = t370;
    *(uint8_t*)0x7fff001fed0d = t371;
    *(uint8_t*)0x7fff001fed0c = t372;
    *(uint8_t*)0x7fff001fed0b = t373;
    *(uint8_t*)0x7fff001fed0a = t374;
    *(uint8_t*)0x7fff001fed09 = t375;
    *(uint64_t*)0x7fff001fed08 = v3376;

    // 0x1812a2f34: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t376;
    *(uint8_t*)0x7fff001fed06 = t377;
    *(uint8_t*)0x7fff001fed05 = t378;
    *(uint8_t*)0x7fff001fed04 = t379;
    *(uint8_t*)0x7fff001fed03 = t380;
    *(uint8_t*)0x7fff001fed02 = t381;
    *(uint8_t*)0x7fff001fed01 = t382;
    *(uint64_t*)0x7fff001fed00 = v3389;

    // 0x1812a2f43: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t383;
    *(uint8_t*)0x7fff001fed9e = t384;
    *(uint8_t*)0x7fff001fed9d = t385;
    *(uint8_t*)0x7fff001fed9c = t386;
    *(uint8_t*)0x7fff001fed9b = t387;
    *(uint8_t*)0x7fff001fed9a = t388;
    *(uint8_t*)0x7fff001fed99 = t389;
    *(uint64_t*)0x7fff001fed98 = v3402;

    // 0x1812a2f52: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t390;
    *(uint8_t*)0x7fff001fedee = t391;
    *(uint8_t*)0x7fff001feded = t392;
    *(uint8_t*)0x7fff001fedec = t393;
    *(uint8_t*)0x7fff001fedeb = t394;
    *(uint8_t*)0x7fff001fedea = t395;
    *(uint8_t*)0x7fff001fede9 = t396;
    *(uint64_t*)0x7fff001fede8 = v3415;

    // 0x1812a2f5e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t397;
    *(uint8_t*)0x7fff001fed8e = t398;
    *(uint8_t*)0x7fff001fed8d = t399;
    *(uint8_t*)0x7fff001fed8c = t400;
    *(uint8_t*)0x7fff001fed8b = t401;
    *(uint8_t*)0x7fff001fed8a = t402;
    *(uint8_t*)0x7fff001fed89 = t403;
    *(uint64_t*)0x7fff001fed88 = v3428;

    // 0x1812a2f6d: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3441;

    // 0x1812a2f7c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t404;
    *(uint8_t*)0x7fff001fedfe = t405;
    *(uint8_t*)0x7fff001fedfd = t406;
    *(uint8_t*)0x7fff001fedfc = t407;
    *(uint8_t*)0x7fff001fedfb = t408;
    *(uint8_t*)0x7fff001fedfa = t409;
    *(uint8_t*)0x7fff001fedf9 = t410;
    *(uint64_t*)0x7fff001fedf8 = v3454;

    // 0x1812a2f88: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v3467;

    // 0x1812a2f97: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3480;

    // 0x1812a2fa6: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3493;

    // 0x1812a2fb7: mov dword ptr [rcx + r9], edx
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint32_t*)0x7fff001ff180 = 0x0;

    // 0x1812a2fd2: cmp r11, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x1812a2fdd: mov dword ptr [rbp - 0x170], edx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = t412;
    *(uint32_t*)0x7fff001fecc0 = t413;

    // 0x1812a2fe3: movzx ecx, al
    *(bytes<0>*)<sym> = t414;
    *(bytes<0>*)<sym> = t415;

    // 0x1812a2fe6: and ecx, edx
    *(bytes<0>*)<sym> = t416;

    // 0x1812a3016: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3607;

    // 0x1812a3031: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v3638;

    // 0x1812a3045: mov qword ptr [r10 + rax], rcx
    *(uint64_t*)0x7fff001febf0 = v3658;

    // 0x1812a308f: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001febf0 = v3677;

    // 0x1812a3096: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0xc2;
    *(uint8_t*)0x7fff001fec56 = 0xfd;
    *(uint8_t*)0x7fff001fec55 = 0xbc;
    *(uint8_t*)0x7fff001fec54 = 0xd9;
    *(uint8_t*)0x7fff001fec53 = 0xd0;
    *(uint8_t*)0x7fff001fec52 = 0x3c;
    *(uint8_t*)0x7fff001fec51 = 0xa8;
    *(uint64_t*)0x7fff001fec50 = v3677;

    // 0x1812a30f7: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t417;
    *(uint8_t*)0x7fff001feda6 = t418;
    *(uint8_t*)0x7fff001feda5 = t419;
    *(uint8_t*)0x7fff001feda4 = t420;
    *(uint8_t*)0x7fff001feda3 = t421;
    *(uint8_t*)0x7fff001feda2 = t422;
    *(uint8_t*)0x7fff001feda1 = t423;
    *(uint64_t*)0x7fff001feda0 = v3801;

    // 0x1812a311e: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0xff;
    *(uint8_t*)0x7fff001fec46 = 0x5a;
    *(uint8_t*)0x7fff001fec45 = 0xbf;
    *(uint8_t*)0x7fff001fec44 = 0x5f;
    *(uint8_t*)0x7fff001fec43 = 0x8f;
    *(uint8_t*)0x7fff001fec42 = 0xb4;
    *(uint8_t*)0x7fff001fec41 = 0x15;
    *(uint64_t*)0x7fff001fec40 = v3929;

    // 0x1812a3134: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3956;

    // 0x1812a313f: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3975;

    // 0x1812a3150: mov qword ptr [rsi + rcx], r11
    *(uint64_t*)0x7fff001febf0 = v3763;

    // 0x1812a31b3: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint128_t*)0x7fff001febf0 = 0x0;

    // 0x1812a3221: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4221;

    // 0x1812a32c5: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v2673;

    // 0x1812a334e: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a3376: cmp r15d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a3386: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a339a: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a33f5: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4840;

    // 0x1812a34ba: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5057;

    // 0x1812a34cb: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb44339d55598b107;

    // 0x1812a34d1: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1812a3515: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9555c18cf39118af;

    // 0x1812a351d: mov dword ptr [rbp - 0x16c], ecx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1812a3566: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8865ce140eafc5ee;

    // 0x1812a356c: mov dword ptr [rbp - 0x168], edx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1812a3597: mov ecx, esi
    *(bytes<0>*)<sym> = t424;

    // 0x1812a35ac: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5349;

    // 0x1812a3645: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5523;

    // 0x1812a3659: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v5401;

    // 0x1812a3673: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x4f;
    *(uint8_t*)0x7fff001fec5e = 0x25;
    *(uint8_t*)0x7fff001fec5d = 0x8b;
    *(uint8_t*)0x7fff001fec5c = 0x66;
    *(uint8_t*)0x7fff001fec5b = 0x61;
    *(uint8_t*)0x7fff001fec5a = 0x80;
    *(uint8_t*)0x7fff001fec59 = 0x7a;
    *(uint64_t*)0x7fff001fec58 = v5582;

    // 0x1812a3680: mov dword ptr [rbp - 0x164], esi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x1812a36c7: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x27;
    *(uint8_t*)0x7fff001fec66 = 0x90;
    *(uint8_t*)0x7fff001fec65 = 0xa3;
    *(uint8_t*)0x7fff001fec64 = 0x94;
    *(uint8_t*)0x7fff001fec63 = 0xe9;
    *(uint8_t*)0x7fff001fec62 = 0xb9;
    *(uint8_t*)0x7fff001fec61 = 0xac;
    *(uint64_t*)0x7fff001fec60 = v5682;

    // 0x1812a36d3: mov dword ptr [rbp - 0x160], ecx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1812a3723: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x3e;
    *(uint8_t*)0x7fff001fec6e = 0x30;
    *(uint8_t*)0x7fff001fec6d = 0xb;
    *(uint8_t*)0x7fff001fec6c = 0x3e;
    *(uint8_t*)0x7fff001fec6b = 0x56;
    *(uint8_t*)0x7fff001fec6a = 0x7b;
    *(uint8_t*)0x7fff001fec69 = 0x34;
    *(uint64_t*)0x7fff001fec68 = v5798;

    // 0x1812a372d: mov dword ptr [rbp - 0x15c], ebx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x1812a3766: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x35;
    *(uint8_t*)0x7fff001fec76 = 0xe8;
    *(uint8_t*)0x7fff001fec75 = 0x73;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x69;
    *(uint8_t*)0x7fff001fec72 = 0xcd;
    *(uint8_t*)0x7fff001fec71 = 0x11;
    *(uint64_t*)0x7fff001fec70 = v5880;

    // 0x1812a37bb: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5947;

    // 0x1812a37f1: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6012;

    // 0x1812a380d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6098;

    // 0x1812a381c: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a3841: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6179;

    // 0x1812a384f: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v6199;

    // 0x1812a386f: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a3875: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a3903: cmp r13, rax
    *(bytes<0>*)<sym> = 0x26ce32e427eeca16;

    // 0x1812a390b: mov dword ptr [rbp - 0x154], ecx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x1812a394f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x15806211141eed19;

    // 0x1812a3958: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1812a399c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe7923c0c550616b;

    // 0x1812a39fc: mov dword ptr [rbp - 0x150], r15d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1812a3a0b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6745;

    // 0x1812a3a20: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6774;

    // 0x1812a3a2b: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6796;

    // 0x1812a3a71: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t432;
    *(uint8_t*)0x7fff001fec7e = t433;
    *(uint8_t*)0x7fff001fec7d = t434;
    *(uint8_t*)0x7fff001fec7c = t435;
    *(uint8_t*)0x7fff001fec7b = t436;
    *(uint8_t*)0x7fff001fec7a = t437;
    *(uint8_t*)0x7fff001fec79 = t438;
    *(uint64_t*)0x7fff001fec78 = v6888;

    // 0x1812a3aa0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t439;
    *(uint8_t*)0x7fff001fedb6 = t440;
    *(uint8_t*)0x7fff001fedb5 = t441;
    *(uint8_t*)0x7fff001fedb4 = t442;
    *(uint8_t*)0x7fff001fedb3 = t421;
    *(uint8_t*)0x7fff001fedb2 = t422;
    *(uint8_t*)0x7fff001fedb1 = t423;
    *(uint64_t*)0x7fff001fedb0 = v6927;

    // 0x1812a3ab9: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t443;
    *(uint8_t*)0x7fff001fed16 = t444;
    *(uint8_t*)0x7fff001fed15 = t445;
    *(uint8_t*)0x7fff001fed14 = t446;
    *(uint8_t*)0x7fff001fed13 = t447;
    *(uint8_t*)0x7fff001fed12 = t448;
    *(uint8_t*)0x7fff001fed11 = t449;
    *(uint64_t*)0x7fff001fed10 = v6958;

    // 0x1812a3adb: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v6997;

    // 0x1812a3af2: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v6304;

    // 0x1812a3b4d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x93;
    *(uint8_t*)0x7fff001fedce = 0xc;
    *(uint8_t*)0x7fff001fedcd = 0xd1;
    *(uint8_t*)0x7fff001fedcc = 0xb2;
    *(uint64_t*)0x7fff001fedc8 = v7147;

    // 0x1812a3b71: and eax, esi
    *(bytes<0>*)<sym> = t450;

    // 0x1812a3b77: mov dword ptr [rbp - 0x110], edx
    *(uint32_t*)0x7fff001fed20 = 0xf4;

    // 0x1812a3b80: lea eax, [rdx + rax*2]
    *(bytes<0>*)<sym> = t451;

    // 0x1812a3b83: lea r8d, [rcx + rsi]
    *(bytes<0>*)<sym> = t452;

    // 0x1812a3b8d: sub r8d, eax
    *(bytes<0>*)<sym> = t453;

    // 0x1812a3b9b: and esi, eax
    *(bytes<0>*)<sym> = t454;

    // 0x1812a3bab: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v7257;

    // 0x1812a3bb7: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v7272;

    // 0x1812a3bbb: mov edi, r9d
    *(bytes<0>*)<sym> = t455;

    // 0x1812a3bc3: and edi, eax
    *(bytes<0>*)<sym> = t456;

    // 0x1812a3bc5: and edx, eax
    *(bytes<0>*)<sym> = t457;

    // 0x1812a3bc7: and r8d, eax
    *(bytes<0>*)<sym> = t458;

    // 0x1812a3be0: lea r9d, [r12 + rax]
    *(bytes<0>*)<sym> = t459;

    // 0x1812a3be4: and eax, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x1812a3be9: cmp edi, edx
    *(bytes<0>*)<sym> = t461;

    // 0x1812a3bf2: cmp r8d, edx
    *(bytes<0>*)<sym> = t462;

    // 0x1812a3bf9: add r9d, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x1812a3bff: sub r9d, esi
    *(bytes<0>*)<sym> = t464;

    // 0x1812a3c02: sub r9d, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x1812a3c20: and edx, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x1812a3c27: and edi, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x1812a3c29: and r15d, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x1812a3c36: cmp eax, edi
    *(bytes<0>*)<sym> = t469;

    // 0x1812a3c3b: add r12d, r11d
    *(bytes<0>*)<sym> = t470;

    // 0x1812a3c40: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t471;

    // 0x1812a3c4a: and eax, r11d
    *(bytes<0>*)<sym> = t472;

    // 0x1812a3c4d: or eax, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x1812a3c51: cmp r15d, edi
    *(bytes<0>*)<sym> = t474;

    // 0x1812a3c57: add esi, r14d
    *(bytes<0>*)<sym> = t475;

    // 0x1812a3c5a: neg esi
    *(bytes<0>*)<sym> = t476;

    // 0x1812a3c5e: test esi, 0xffffff
    *(bytes<0>*)<sym> = t477;

    // 0x1812a3c68: and edi, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x1812a3c6b: or edi, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x1812a3c6d: add edi, edx
    *(bytes<0>*)<sym> = t480;

    // 0x1812a3c6f: add r9d, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x1812a3c72: add r9d, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1812a3c75: sub r9d, edi
    *(bytes<0>*)<sym> = t483;

    // 0x1812a3c8c: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t484;
    *(uint8_t*)0x7fff001fedbe = t485;
    *(uint8_t*)0x7fff001fedbd = t486;
    *(uint8_t*)0x7fff001fedbc = t487;
    *(uint8_t*)0x7fff001fedbb = t488;
    *(uint8_t*)0x7fff001fedba = t489;
    *(uint8_t*)0x7fff001fedb9 = t490;
    *(uint64_t*)0x7fff001fedb8 = v7665;

    // 0x1812a3d06: mov ecx, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x1812a3d0b: mov ecx, esi
    *(bytes<0>*)<sym> = t492;

    // 0x1812a3d13: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t493;
    *(uint8_t*)0x7fff001fed16 = t494;
    *(uint8_t*)0x7fff001fed15 = t495;
    *(uint8_t*)0x7fff001fed14 = t496;
    *(uint8_t*)0x7fff001fed13 = t497;
    *(uint8_t*)0x7fff001fed12 = t498;
    *(uint8_t*)0x7fff001fed11 = t499;
    *(uint64_t*)0x7fff001fed10 = v7839;

    // 0x1812a3d3e: mov ecx, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x1812a3d43: mov ecx, esi
    *(bytes<0>*)<sym> = t500;

    // 0x1812a3e0e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8113;

    // 0x1812a3e21: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x1812a3e46: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8205;

    // 0x1812a3e54: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x800100;

    // 0x1812a3e5d: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x1812a3e82: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v8309;

    // 0x1812a3f06: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t501;
    *(uint8_t*)0x7fff001fed0e = t502;
    *(uint8_t*)0x7fff001fed0d = t503;
    *(uint8_t*)0x7fff001fed0c = t504;
    *(uint8_t*)0x7fff001fed0b = t505;
    *(uint8_t*)0x7fff001fed0a = t506;
    *(uint8_t*)0x7fff001fed09 = t507;
    *(uint64_t*)0x7fff001fed08 = v8469;

    // 0x1812a3fd5: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x18;
    *(uint8_t*)0x7fff001fedc6 = 0xec;
    *(uint8_t*)0x7fff001fedc5 = 0x8c;
    *(uint8_t*)0x7fff001fedc4 = 0x76;
    *(uint8_t*)0x7fff001fedc3 = 0xac;
    *(uint8_t*)0x7fff001fedc2 = 0x55;
    *(uint8_t*)0x7fff001fedc1 = 0x6a;
    *(uint64_t*)0x7fff001fedc0 = v8678;

    // 0x1812a4010: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t508;
    *(uint8_t*)0x7fff001fed06 = t509;
    *(uint8_t*)0x7fff001fed05 = t510;
    *(uint8_t*)0x7fff001fed04 = t511;
    *(uint8_t*)0x7fff001fed03 = t512;
    *(uint8_t*)0x7fff001fed02 = t513;
    *(uint8_t*)0x7fff001fed01 = t514;
    *(uint64_t*)0x7fff001fed00 = v8784;

    // 0x1812a4044: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t515;
    *(uint8_t*)0x7fff001fedbe = t516;
    *(uint8_t*)0x7fff001fedbd = t517;
    *(uint8_t*)0x7fff001fedbc = t518;
    *(uint8_t*)0x7fff001fedbb = t519;
    *(uint8_t*)0x7fff001fedba = t520;
    *(uint8_t*)0x7fff001fedb9 = t521;
    *(uint64_t*)0x7fff001fedb8 = v8848;

    // 0x1812a4086: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x1812a40aa: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xff800100;

    // 0x1812a40b3: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x1812a40ea: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t522;
    *(uint8_t*)0x7fff001fedd6 = t523;
    *(uint8_t*)0x7fff001fedd5 = t524;
    *(uint8_t*)0x7fff001fedd4 = t525;
    *(uint8_t*)0x7fff001fedd3 = t526;
    *(uint8_t*)0x7fff001fedd2 = t527;
    *(uint8_t*)0x7fff001fedd1 = t528;
    *(uint64_t*)0x7fff001fedd0 = v9093;

    // 0x1812a4100: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9130;

    // 0x1812a4161: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t529;
    *(uint8_t*)0x7fff001fed26 = t530;
    *(uint8_t*)0x7fff001fed25 = t531;
    *(uint8_t*)0x7fff001fed24 = t532;
    *(uint8_t*)0x7fff001fed23 = t533;
    *(uint8_t*)0x7fff001fed22 = t534;
    *(uint8_t*)0x7fff001fed21 = t535;
    *(uint64_t*)0x7fff001fed20 = v9244;

    // 0x1812a41dc: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t536;
    *(uint8_t*)0x7fff001fed2e = t537;
    *(uint8_t*)0x7fff001fed2d = t538;
    *(uint8_t*)0x7fff001fed2c = t539;
    *(uint8_t*)0x7fff001fed2b = t540;
    *(uint8_t*)0x7fff001fed2a = t541;
    *(uint8_t*)0x7fff001fed29 = t542;
    *(uint64_t*)0x7fff001fed28 = v9409;

    // 0x1812a41f8: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v9444;

    // 0x1812a424d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t543;
    *(uint8_t*)0x7fff001fedb6 = t544;
    *(uint8_t*)0x7fff001fedb5 = t545;
    *(uint8_t*)0x7fff001fedb4 = t546;
    *(uint8_t*)0x7fff001fedb3 = t547;
    *(uint8_t*)0x7fff001fedb2 = t548;
    *(uint8_t*)0x7fff001fedb1 = t549;
    *(uint64_t*)0x7fff001fedb0 = v9512;

    // 0x1812a4254: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t550;
    *(uint8_t*)0x7fff001fecfe = t551;
    *(uint8_t*)0x7fff001fecfd = t552;
    *(uint8_t*)0x7fff001fecfc = t553;
    *(uint8_t*)0x7fff001fecfb = t554;
    *(uint8_t*)0x7fff001fecfa = t555;
    *(uint8_t*)0x7fff001fecf9 = t556;
    *(uint64_t*)0x7fff001fecf8 = v9527;

    // 0x1812a4261: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t557;
    *(uint8_t*)0x7fff001fed1e = t558;
    *(uint8_t*)0x7fff001fed1d = t559;
    *(uint8_t*)0x7fff001fed1c = t560;
    *(uint8_t*)0x7fff001fed1b = t561;
    *(uint8_t*)0x7fff001fed1a = t562;
    *(uint8_t*)0x7fff001fed19 = t563;
    *(uint64_t*)0x7fff001fed18 = v9554;

    // 0x1812a426c: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9573;

    // 0x1812a427d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9604;

    // 0x1812a42ca: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v9692;

    // 0x1812a42f4: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9746;

    // 0x1812a4301: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9763;

    // 0x1812a430f: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1c;
    *(uint8_t*)0x7fff001feca3 = 0x56;
    *(uint8_t*)0x7fff001feca2 = 0x4c;
    *(uint8_t*)0x7fff001feca1 = 0x59;
    *(uint64_t*)0x7fff001feca0 = v9780;

    // 0x1812a4325: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9823;

    // 0x1812a433d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9867;

    // 0x1812a435c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9909;

    // 0x1812a436f: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9935;

    // 0x1812a438a: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a4391: mov dword ptr [rbp - 0x148], r11d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1812a439a: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a43a0: mov dword ptr [rbp - 0x144], ebx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x1812a43fd: mov dword ptr [rbp - 0x14c], eax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x1812a440d: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1812a4423: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1812a4437: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1812a4450: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1812a445c: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1812a4465: mov dword ptr [rbp - 0xc0], ebx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1812a446f: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1812a4487: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1812a448d: shr dword ptr [rbp - 0xb0], 0xc
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1812a4498: shr dword ptr [rbp - 0x68], 0xc
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1812a44b0: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a44d0: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a4501: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a4549: cmp r11d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a4550: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a4559: cmp dword ptr [rbp - 0xd0], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a46ae: mov eax, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = t413;

    // 0x1812a46b7: movzx eax, al
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x1812a46ba: mov esi, dword ptr [rbp - 0x174]
    *(bytes<0>*)<sym> = t342;

    // 0x1812a46c0: and esi, eax
    *(bytes<0>*)<sym> = t566;

    // 0x1812a476f: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t567;
    *(uint8_t*)0x7fff001fee46 = t568;
    *(uint8_t*)0x7fff001fee45 = t569;
    *(uint8_t*)0x7fff001fee44 = t570;
    *(uint8_t*)0x7fff001fee43 = t571;
    *(uint8_t*)0x7fff001fee42 = t572;
    *(uint8_t*)0x7fff001fee41 = t573;
    *(uint64_t*)0x7fff001fee40 = v11235;

    // 0x1812a477a: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t574;
    *(uint8_t*)0x7fff001fee7e = t575;
    *(uint8_t*)0x7fff001fee7d = t576;
    *(uint8_t*)0x7fff001fee7c = t577;
    *(uint8_t*)0x7fff001fee7b = t578;
    *(uint8_t*)0x7fff001fee7a = t579;
    *(uint8_t*)0x7fff001fee79 = t580;
    *(uint64_t*)0x7fff001fee78 = v11248;

    // 0x1812a4786: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t581;
    *(uint8_t*)0x7fff001feebe = t582;
    *(uint8_t*)0x7fff001feebd = t583;
    *(uint8_t*)0x7fff001feebc = t584;
    *(uint8_t*)0x7fff001feebb = t585;
    *(uint8_t*)0x7fff001feeba = t586;
    *(uint8_t*)0x7fff001feeb9 = t587;
    *(uint64_t*)0x7fff001feeb8 = v11261;

    // 0x1812a4792: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t588;
    *(uint8_t*)0x7fff001feec6 = t589;
    *(uint8_t*)0x7fff001feec5 = t590;
    *(uint8_t*)0x7fff001feec4 = t591;
    *(uint8_t*)0x7fff001feec3 = t592;
    *(uint8_t*)0x7fff001feec2 = t593;
    *(uint8_t*)0x7fff001feec1 = t594;
    *(uint64_t*)0x7fff001feec0 = v11274;

    // 0x1812a479e: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t595;
    *(uint8_t*)0x7fff001feee6 = t596;
    *(uint8_t*)0x7fff001feee5 = t597;
    *(uint8_t*)0x7fff001feee4 = t598;
    *(uint8_t*)0x7fff001feee3 = t599;
    *(uint8_t*)0x7fff001feee2 = t600;
    *(uint8_t*)0x7fff001feee1 = t601;
    *(uint64_t*)0x7fff001feee0 = v11287;

    // 0x1812a47aa: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t602;
    *(uint8_t*)0x7fff001feefe = t603;
    *(uint8_t*)0x7fff001feefd = t604;
    *(uint8_t*)0x7fff001feefc = t605;
    *(uint8_t*)0x7fff001feefb = t606;
    *(uint8_t*)0x7fff001feefa = t607;
    *(uint8_t*)0x7fff001feef9 = t608;
    *(uint64_t*)0x7fff001feef8 = v11300;

    // 0x1812a47b9: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t609;
    *(uint8_t*)0x7fff001fef0e = t610;
    *(uint8_t*)0x7fff001fef0d = t611;
    *(uint8_t*)0x7fff001fef0c = t612;
    *(uint8_t*)0x7fff001fef0b = t613;
    *(uint8_t*)0x7fff001fef0a = t614;
    *(uint8_t*)0x7fff001fef09 = t615;
    *(uint64_t*)0x7fff001fef08 = v11313;

    // 0x1812a47c8: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t616;
    *(uint8_t*)0x7fff001fef36 = t617;
    *(uint8_t*)0x7fff001fef35 = t618;
    *(uint8_t*)0x7fff001fef34 = t619;
    *(uint8_t*)0x7fff001fef33 = t620;
    *(uint8_t*)0x7fff001fef32 = t621;
    *(uint8_t*)0x7fff001fef31 = t622;
    *(uint64_t*)0x7fff001fef30 = v11326;

    // 0x1812a47d4: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v11339;

    // 0x1812a47dc: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t623;
    *(uint8_t*)0x7fff001fefb6 = t624;
    *(uint8_t*)0x7fff001fefb5 = t625;
    *(uint8_t*)0x7fff001fefb4 = t626;
    *(uint8_t*)0x7fff001fefb3 = t627;
    *(uint8_t*)0x7fff001fefb2 = t628;
    *(uint8_t*)0x7fff001fefb1 = t629;
    *(uint64_t*)0x7fff001fefb0 = v10819;

    // 0x1812a47e4: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t630;
    *(uint8_t*)0x7fff001fefbe = t631;
    *(uint8_t*)0x7fff001fefbd = t632;
    *(uint8_t*)0x7fff001fefbc = t633;
    *(uint8_t*)0x7fff001fefbb = t634;
    *(uint8_t*)0x7fff001fefba = t635;
    *(uint8_t*)0x7fff001fefb9 = t636;
    *(uint64_t*)0x7fff001fefb8 = v10960;

    // 0x1812a47ec: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11189;

    // 0x1812a47f4: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v11197;

    // 0x1812a48a3: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v11536;

    // 0x1803e8dc0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x8d;
    *(uint64_t*)0x7fff001fee38 = 0x1803e8dc5;

    // 0x1803e8dcd: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x8d;
    *(uint64_t*)0x7fff001feff8 = 0x1803e8dd2;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t637;
    *(uint8_t*)0x7fff001feff6 = t638;
    *(uint8_t*)0x7fff001feff5 = t639;
    *(uint8_t*)0x7fff001feff4 = t640;
    *(uint8_t*)0x7fff001feff3 = t641;
    *(uint8_t*)0x7fff001feff2 = t642;
    *(uint8_t*)0x7fff001feff1 = t643;
    *(uint64_t*)0x7fff001feff0 = v11703;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t644;
    *(uint8_t*)0x7fff001fefee = t645;
    *(uint8_t*)0x7fff001fefed = t646;
    *(uint8_t*)0x7fff001fefec = t647;
    *(uint8_t*)0x7fff001fefeb = t648;
    *(uint8_t*)0x7fff001fefea = t649;
    *(uint8_t*)0x7fff001fefe9 = t650;
    *(uint64_t*)0x7fff001fefe8 = v11707;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t651;
    *(uint8_t*)0x7fff001fefe6 = t652;
    *(uint8_t*)0x7fff001fefe5 = t653;
    *(uint8_t*)0x7fff001fefe4 = t654;
    *(uint8_t*)0x7fff001fefe3 = t655;
    *(uint8_t*)0x7fff001fefe2 = t656;
    *(uint8_t*)0x7fff001fefe1 = t657;
    *(uint64_t*)0x7fff001fefe0 = v11723;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t658;
    *(uint8_t*)0x7fff001fefde = t659;
    *(uint8_t*)0x7fff001fefdd = t660;
    *(uint8_t*)0x7fff001fefdc = t661;
    *(uint8_t*)0x7fff001fefdb = t662;
    *(uint8_t*)0x7fff001fefda = t663;
    *(uint8_t*)0x7fff001fefd9 = t664;
    *(uint64_t*)0x7fff001fefd8 = v11681;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t665;
    *(uint8_t*)0x7fff001fefd6 = t666;
    *(uint8_t*)0x7fff001fefd5 = t667;
    *(uint8_t*)0x7fff001fefd4 = t668;
    *(uint8_t*)0x7fff001fefd3 = t669;
    *(uint8_t*)0x7fff001fefd2 = t670;
    *(uint8_t*)0x7fff001fefd1 = t671;
    *(uint64_t*)0x7fff001fefd0 = v11715;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x89c42310d31970e9: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t672;
    *(uint8_t*)0x36c0c486711b3e8 = t672;

    // 0x89c42310d31970eb: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t673;
    *(uint8_t*)0x36c0c486711b3e8 = t673;

    // 0x89c42310d31970ed: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t674;
    *(uint8_t*)0x36c0c486711b3e8 = t674;

    // 0x89c42310d31970ef: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t675;
    *(uint8_t*)0x36c0c486711b3e8 = t675;

    // 0x89c42310d31970f1: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t676;
    *(uint8_t*)0x36c0c486711b3e8 = t676;

    // 0x89c42310d31970f3: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t677;
    *(uint8_t*)0x36c0c486711b3e8 = t677;

    // 0x89c42310d31970f5: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t678;
    *(uint8_t*)0x36c0c486711b3e8 = t678;

    // 0x89c42310d31970f7: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t679;
    *(uint8_t*)0x36c0c486711b3e8 = t679;

    // 0x89c42310d31970f9: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t680;
    *(uint8_t*)0x36c0c486711b3e8 = t680;

    // 0x89c42310d31970fb: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t681;
    *(uint8_t*)0x36c0c486711b3e8 = t681;

    // 0x89c42310d31970fd: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t682;
    *(uint8_t*)0x36c0c486711b3e8 = t682;

    // 0x89c42310d31970ff: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t683;
    *(uint8_t*)0x36c0c486711b3e8 = t683;

    // 0x89c42310d3197101: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t684;
    *(uint8_t*)0x36c0c486711b3e8 = t684;

    // 0x89c42310d3197103: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t685;
    *(uint8_t*)0x36c0c486711b3e8 = t685;

    // 0x89c42310d3197105: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t686;
    *(uint8_t*)0x36c0c486711b3e8 = t686;

    // 0x89c42310d3197107: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t687;
    *(uint8_t*)0x36c0c486711b3e8 = t687;

    // 0x89c42310d3197109: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t688;
    *(uint8_t*)0x36c0c486711b3e8 = t688;

    // 0x89c42310d319710b: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t689;
    *(uint8_t*)0x36c0c486711b3e8 = t689;

    // 0x89c42310d319710d: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t690;
    *(uint8_t*)0x36c0c486711b3e8 = t690;

    // 0x89c42310d319710f: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t691;
    *(uint8_t*)0x36c0c486711b3e8 = t691;

    // 0x89c42310d3197111: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t692;
    *(uint8_t*)0x36c0c486711b3e8 = t692;

    // 0x89c42310d3197113: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t693;
    *(uint8_t*)0x36c0c486711b3e8 = t693;

    // 0x89c42310d3197115: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t694;
    *(uint8_t*)0x36c0c486711b3e8 = t694;

    // 0x89c42310d3197117: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t695;
    *(uint8_t*)0x36c0c486711b3e8 = t695;

    // 0x89c42310d3197119: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t696;
    *(uint8_t*)0x36c0c486711b3e8 = t696;

    // 0x89c42310d319711b: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t697;
    *(uint8_t*)0x36c0c486711b3e8 = t697;

    // 0x89c42310d319711d: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t698;
    *(uint8_t*)0x36c0c486711b3e8 = t698;

    // 0x89c42310d319711f: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t699;
    *(uint8_t*)0x36c0c486711b3e8 = t699;

    // 0x89c42310d3197121: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t700;
    *(uint8_t*)0x36c0c486711b3e8 = t700;

    // 0x89c42310d3197123: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t701;
    *(uint8_t*)0x36c0c486711b3e8 = t701;

    // 0x89c42310d3197125: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t702;
    *(uint8_t*)0x36c0c486711b3e8 = t702;

    // 0x89c42310d3197127: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t703;
    *(uint8_t*)0x36c0c486711b3e8 = t703;

    // 0x89c42310d3197129: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t704;
    *(uint8_t*)0x36c0c486711b3e8 = t704;

    // 0x89c42310d319712b: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t705;
    *(uint8_t*)0x36c0c486711b3e8 = t705;

    // 0x89c42310d319712d: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t706;
    *(uint8_t*)0x36c0c486711b3e8 = t706;

    // 0x89c42310d319712f: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t707;
    *(uint8_t*)0x36c0c486711b3e8 = t707;

    // 0x89c42310d3197131: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t708;
    *(uint8_t*)0x36c0c486711b3e8 = t708;

    // 0x89c42310d3197133: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t709;
    *(uint8_t*)0x36c0c486711b3e8 = t709;

    // 0x89c42310d3197135: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t710;
    *(uint8_t*)0x36c0c486711b3e8 = t710;

    // 0x89c42310d3197137: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t711;
    *(uint8_t*)0x36c0c486711b3e8 = t711;

    // 0x89c42310d3197139: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t712;
    *(uint8_t*)0x36c0c486711b3e8 = t712;
```
