# Devirtualized pseudocode — chain driver_14048ef17

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048ef17` |
| seed | `0xb8a309d2c3712174` |
| insns_emulated | `3990` |
| expected_insns | `1201` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9146189b3632135` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1105 |
| raw mem_writes | 6913 |
| stmts after lifting | 2648 |
| constant-only writes before fold | 1432 |
| constant-only writes after fold  | 1432 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 789 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.02 |

## Final register state (meta.final_regs)

```
   rax = 0xb9146189b3630be7
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb9146189b3632137
```

## CSE common sub-expressions

```
    t1 = (v3033 ^ v3029)
    t2 = (v3035 * v3029)
    t3 = (v3046 >> 0x3c)
    t4 = (v3055 >> 0x20)
    t5 = (v3057 >> (zext<64>(extract<7:0>(v3048)) & 0x3f))
    t6 = (v3064 ^ v3042)
    t7 = (v3071 * v3029)
    t8 = (v3084 ^ v3082)
    t9 = (v3088 * v3082)
   t10 = (v3099 >> 0x3c)
   t11 = (v3108 >> 0x20)
   t12 = (v3110 >> (zext<64>(extract<7:0>(v3101)) & 0x3f))
   t13 = (v3117 ^ v3095)
   t14 = (v3124 * v3082)
   t15 = (v3131 ^ v3078)
   t16 = (v3146 ^ v3144)
   t17 = (v3159 * v3144)
   t18 = (v3170 >> 0x3c)
   t19 = (v3179 >> 0x20)
   t20 = (v3181 >> (zext<64>(extract<7:0>(v3172)) & 0x3f))
   t21 = (v3195 ^ v3135)
   t22 = (v3188 ^ v3166)
   t23 = (v3204 * v3144)
   t24 = (v3211 ^ v3142)
   t25 = (v3235 ^ v3233)
   t26 = (v3237 * v3233)
   t27 = (v3248 >> 0x3c)
   t28 = (v3257 >> 0x20)
   t29 = (v3259 >> (zext<64>(extract<7:0>(v3250)) & 0x3f))
   t30 = (v3273 ^ v3215)
   t31 = (v3266 ^ v3244)
   t32 = (v3293 * v3233)
   t33 = (v3300 ^ v3142)
   t34 = (v3326 ^ v3319)
   t35 = concat(0x0, ((v3340 == 1) ? 0x1 : 0x0))
   t36 = (v3643 | v3197)
   t37 = (v3335 | v3645)
   t38 = concat(extract<63:8>(v3197), ((v3713 == 0) ? 0x1 : 0x0))
   t39 = concat(extract<63:8>(v3197), (((v3713 == 0) ? 0x1 : 0x0) | 0x1))
   t40 = concat(extract<63:8>(v3197), ((((v3713 == 0) ? 0x1 : 0x0) | 0x1) & 0xe1))
   t41 = zext<?>(v3732)
   t42 = (v3742 * v3735)
   t43 = (v3748 * v3735)
   t44 = (v3754 * v3735)
   t45 = (v3760 * v3735)
   t46 = (v3766 * v3735)
   t47 = (v3772 * v3735)
   t48 = (v3778 + v3774)
   t49 = ((v3799 + v3768) + zext<?>(v3782))
   t50 = (v3820 + v3762)
   t51 = ((v3841 + v3756) + zext<?>(v3824))
   t52 = (v3862 + v3750)
   t53 = ((v3883 + v3744) + zext<?>(v3866))
   t54 = (v4743 & v4745)
   t55 = (v4730 >> 0x1a)
   t56 = (v4754 & v4745)
   t57 = zext<?>(v4877)
   t58 = (v4905 >> 0x15)
   t59 = zext<?>(v4954)
   t60 = zext<?>(v4962)
   t61 = (v4970 >> 0x16)
   t62 = zext<?>(v5008)
   t63 = concat(0x0, (((~(v5026) & ~(v5030)) == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v5058)
   t65 = zext<?>(v5069)
   t66 = zext<?>(v5095)
   t67 = (v5085 << 0x16)
   t68 = (v5110 | v4963)
   t69 = (v5124 >> 0x2c)
   t70 = concat(0x0, (((~(v5142) & ~(v5146)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5150)
   t72 = concat(0x0, ((v5171 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v5175)
   t74 = zext<?>(v5183)
   t75 = zext<?>(v5197)
   t76 = (v5195 >> 0x34)
   t77 = (v5330 >> 0x2b)
   t78 = zext<?>(v5426)
   t79 = zext<?>(v5443)
   t80 = (v5460 & v5117)
   t81 = (v5452 << 0x2c)
   t82 = (v5462 - v5476)
   t83 = (v5478 + v5469)
   t84 = (v5529 ^ v5527)
   t85 = (v5533 * v5527)
   t86 = (v5544 >> 0x3c)
   t87 = (v5553 >> 0x20)
   t88 = (v5555 >> (zext<64>(extract<7:0>(v5546)) & 0x3f))
   t89 = (v5562 ^ v5540)
   t90 = (v5581 * v5527)
   t91 = (v5594 ^ v5592)
   t92 = (v5598 * v5592)
   t93 = (v5609 >> 0x3c)
   t94 = (v5618 >> 0x20)
   t95 = (v5620 >> (zext<64>(extract<7:0>(v5611)) & 0x3f))
   t96 = (v5636 ^ v5634)
   t97 = (v5640 * v5634)
   t98 = (v5651 >> 0x3c)
   t99 = (v5660 >> 0x20)
  t100 = (v5662 >> (zext<64>(extract<7:0>(v5653)) & 0x3f))
  t101 = (v5627 ^ v5605)
  t102 = (v5676 * v5592)
  t103 = (v5669 ^ v5647)
  t104 = (v5687 * v5634)
  t105 = (v5683 ^ v5588)
  t106 = (v5716 + v5698)
  t107 = (v5694 ^ v5588)
  t108 = (v5733 ^ v5726)
  t109 = concat(0x0, ((v5747 == 0) ? 0x1 : 0x0))
  t110 = (v5764 ^ v5762)
  t111 = (v5779 * v5762)
  t112 = (v5790 >> 0x3c)
  t113 = (v5799 >> 0x20)
  t114 = (v5801 >> (zext<64>(extract<7:0>(v5792)) & 0x3f))
  t115 = (v5808 ^ v5786)
  t116 = (v5815 * v5762)
  t117 = (v5822 ^ v5588)
  t118 = (v5833 ^ v5826)
  t119 = concat(0x0, ((v5847 == 0) ? 0x1 : 0x0))
  t120 = (v5842 | v5742)
  t121 = concat(0x0, ((v5874 == 1) ? 0x1 : 0x0))
  t122 = (v5766 ^ v6035)
  t123 = (v6037 * v6035)
  t124 = (v6048 >> 0x3c)
  t125 = (v6057 >> 0x20)
  t126 = (v6059 >> (zext<64>(extract<7:0>(v6050)) & 0x3f))
  t127 = (v6066 ^ v6044)
  t128 = (v6088 * v6035)
  t129 = (v6095 ^ v5588)
  t130 = concat(0x0, ((v6121 == 0) ? 0x1 : 0x0))
  t131 = concat(0x0, ((v6121 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v6140)
  t133 = (v5718 * v6141)
  t134 = (v6398 - v6370)
  t135 = (v6616 - v6608)
  t136 = (v6626 + v6618)
  t137 = (v6661 - v6640)
  t138 = concat(0x0, ((v6685 == 1) ? 0x1 : 0x0))
  t139 = (v6709 ^ v6707)
  t140 = (v6711 * v6707)
  t141 = (v6722 >> 0x3c)
  t142 = (v6731 >> 0x20)
  t143 = (v6733 >> (zext<64>(extract<7:0>(v6724)) & 0x3f))
  t144 = (v6740 ^ v6718)
  t145 = (v6747 * v6707)
  t146 = (v6754 ^ v3142)
  t147 = (v6776 - v6640)
  t148 = (v6794 + v6786)
  t149 = (v6855 - v6640)
  t150 = (v6947 - v6879)
  t151 = (v6973 + v6965)
  t152 = (v6879 + v5876)
  t153 = (v6999 + v6991)
  t154 = (v5889 - v7032)
  t155 = (v7042 * v7034)
  t156 = (v7044 + v7032)
  t157 = -(v7096)
  t158 = (v7034 - v7110)
  t159 = (v5930 - v7096)
  t160 = (v7287 - v7285)
  t161 = (v7422 + v7285)
  t162 = (v7458 + v5945)
  t163 = (v7473 - v7465)
  t164 = (v7483 + v7475)
  t165 = (v7532 + v7465)
  t166 = (v7534 + v7562)
  t167 = (v7587 | v7594)
  t168 = (v7596 | v5749)
  t169 = (v7624 * v7617)
  t170 = (v7630 + v7626)
  t171 = (v7632 * v4730)
  t172 = (v7805 * v7813)
  t173 = (v7803 + v7815)
  t174 = -(v7819)
  t175 = (v7912 - v7904)
  t176 = (v8025 | v7594)
  t177 = (v8027 | v5749)
  t178 = (v8043 * v8045)
  t179 = (v8051 * v8045)
  t180 = (v8064 * v8062)
  t181 = (v8066 + v8047)
  t182 = (v8058 * v8041)
  t183 = (v8082 * v8045)
  t184 = (v8088 + v8078)
  t185 = (v8108 * v7813)
  t186 = (v8116 + v8112)
  t187 = (v8149 + v8141)
  t188 = (v8171 + v8163)
  t189 = (v8193 + v8185)
  t190 = (v8215 + v8207)
  t191 = (v8239 + v8231)
  t192 = (v8273 * v8275)
  t193 = (v8277 + v8078)
  t194 = (v8330 * v7617)
  t195 = (v8336 + v8332)
  t196 = (v8338 * v5945)
  t197 = (v8361 * v8110)
  t198 = (v8363 * v8369)
  t199 = (v8375 * v8371)
  t200 = (v8381 * v8371)
  t201 = (v8387 * v8369)
  t202 = (v8389 + v8383)
  t203 = (v8377 + v8369)
  t204 = (v8421 - v8369)
  t205 = (v8431 + v8423)
  t206 = (v8445 + v8423)
  t207 = (v8472 + v8464)
  t208 = (v8560 - v8553)
  t209 = (v8570 + v8562)
  t210 = (v8586 + v8580)
  t211 = (v8756 - v8754)
  t212 = (v8766 + v8758)
  t213 = (v8784 - v8780)
  t214 = (v8786 - v8782)
  t215 = (v8365 + v8806)
  t216 = (v8806 - v8780)
  t217 = (v8816 + v6758)
  t218 = (v8840 + v8832)
  t219 = (v8854 + v8782)
  t220 = (v8880 + v8872)
  t221 = (v8978 + v8970)
  t222 = (v8980 + v7013)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2058)
  t245 = extract<55:48>(v2058)
  t246 = extract<47:40>(v2058)
  t247 = extract<39:32>(v2058)
  t248 = extract<31:24>(v2058)
  t249 = extract<23:16>(v2058)
  t250 = extract<15:8>(v2058)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2051)
  t259 = extract<55:48>(v2051)
  t260 = extract<47:40>(v2051)
  t261 = extract<39:32>(v2051)
  t262 = extract<31:24>(v2051)
  t263 = extract<23:16>(v2051)
  t264 = extract<15:8>(v2051)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2403)
  t287 = extract<55:48>(v2403)
  t288 = extract<47:40>(v2403)
  t289 = extract<39:32>(v2403)
  t290 = extract<31:24>(v2403)
  t291 = extract<23:16>(v2403)
  t292 = extract<15:8>(v2403)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2049)
  t301 = extract<55:48>(v2049)
  t302 = extract<47:40>(v2049)
  t303 = extract<39:32>(v2049)
  t304 = extract<31:24>(v2049)
  t305 = extract<23:16>(v2049)
  t306 = extract<15:8>(v2049)
  t307 = extract<63:56>(v3086)
  t308 = extract<55:48>(v3086)
  t309 = extract<47:40>(v3086)
  t310 = extract<39:32>(v3086)
  t311 = extract<31:24>(v3086)
  t312 = extract<23:16>(v3086)
  t313 = extract<15:8>(v3086)
  t314 = extract<63:56>(v3142)
  t315 = extract<55:48>(v3142)
  t316 = extract<47:40>(v3142)
  t317 = extract<39:32>(v3142)
  t318 = extract<31:24>(v3142)
  t319 = extract<23:16>(v3142)
  t320 = extract<15:8>(v3142)
  t321 = extract<63:56>(v3275)
  t322 = extract<55:48>(v3275)
  t323 = extract<47:40>(v3275)
  t324 = extract<39:32>(v3275)
  t325 = extract<31:24>(v3275)
  t326 = extract<23:16>(v3275)
  t327 = extract<15:8>(v3275)
  t328 = extract<63:56>(v3645)
  t329 = extract<55:48>(v3645)
  t330 = extract<47:40>(v3645)
  t331 = extract<39:32>(v3645)
  t332 = extract<31:24>(v3645)
  t333 = extract<23:16>(v3645)
  t334 = extract<15:8>(v3645)
  t335 = ((((v3713 == 0) ? 0x1 : 0x0) | 0x1) & 0xe1)
  t336 = zext<?>(v3731)
  t337 = extract<63:56>(v3780)
  t338 = extract<55:48>(v3780)
  t339 = extract<47:40>(v3780)
  t340 = extract<39:32>(v3780)
  t341 = extract<31:24>(v3780)
  t342 = extract<23:16>(v3780)
  t343 = extract<15:8>(v3780)
  t344 = extract<63:56>(v3801)
  t345 = extract<55:48>(v3801)
  t346 = extract<47:40>(v3801)
  t347 = extract<39:32>(v3801)
  t348 = extract<31:24>(v3801)
  t349 = extract<23:16>(v3801)
  t350 = extract<15:8>(v3801)
  t351 = extract<63:56>(v3822)
  t352 = extract<55:48>(v3822)
  t353 = extract<47:40>(v3822)
  t354 = extract<39:32>(v3822)
  t355 = extract<31:24>(v3822)
  t356 = extract<23:16>(v3822)
  t357 = extract<15:8>(v3822)
  t358 = extract<63:56>(v3843)
  t359 = extract<55:48>(v3843)
  t360 = extract<47:40>(v3843)
  t361 = extract<39:32>(v3843)
  t362 = extract<31:24>(v3843)
  t363 = extract<23:16>(v3843)
  t364 = extract<15:8>(v3843)
  t365 = extract<63:56>(v3864)
  t366 = extract<55:48>(v3864)
  t367 = extract<47:40>(v3864)
  t368 = extract<39:32>(v3864)
  t369 = extract<31:24>(v3864)
  t370 = extract<23:16>(v3864)
  t371 = extract<15:8>(v3864)
  t372 = extract<63:56>(v3885)
  t373 = extract<55:48>(v3885)
  t374 = extract<47:40>(v3885)
  t375 = extract<39:32>(v3885)
  t376 = extract<31:24>(v3885)
  t377 = extract<23:16>(v3885)
  t378 = extract<15:8>(v3885)
  t379 = extract<63:56>(v4730)
  t380 = extract<55:48>(v4730)
  t381 = extract<47:40>(v4730)
  t382 = extract<39:32>(v4730)
  t383 = extract<31:24>(v4730)
  t384 = extract<23:16>(v4730)
  t385 = extract<15:8>(v4730)
  t386 = extract<31:0>(v4873)
  t387 = (v4877 & 0x3fffff)
  t388 = extract<63:56>(v4873)
  t389 = extract<55:48>(v4873)
  t390 = extract<47:40>(v4873)
  t391 = extract<39:32>(v4873)
  t392 = extract<31:24>(v4873)
  t393 = extract<23:16>(v4873)
  t394 = extract<15:8>(v4873)
  t395 = extract<31:0>(v4983)
  t396 = -(v4954)
  t397 = (v5008 + extract<31:0>(v5032))
  t398 = (v5058 & 0x3fffff)
  t399 = extract<31:24>(v5095)
  t400 = extract<23:16>(v5095)
  t401 = extract<15:8>(v5095)
  t402 = -(v5069)
  t403 = (extract<31:0>(v4983) + extract<31:0>(v5032))
  t404 = (v5150 & 0x3fffff)
  t405 = (extract<31:0>(v5173) & extract<31:0>(v5032))
  t406 = (v5175 | extract<31:0>(v5148))
  t407 = extract<31:0>(v5195)
  t408 = extract<31:0>(v5126)
  t409 = (v5426 + v5183)
  t410 = extract<63:56>(v5486)
  t411 = extract<55:48>(v5486)
  t412 = extract<47:40>(v5486)
  t413 = extract<39:32>(v5486)
  t414 = extract<31:24>(v5486)
  t415 = extract<23:16>(v5486)
  t416 = extract<15:8>(v5486)
  t417 = extract<63:56>(v5698)
  t418 = extract<55:48>(v5698)
  t419 = extract<47:40>(v5698)
  t420 = extract<39:32>(v5698)
  t421 = extract<31:24>(v5698)
  t422 = extract<23:16>(v5698)
  t423 = extract<15:8>(v5698)
  t424 = extract<63:56>(v5638)
  t425 = extract<55:48>(v5638)
  t426 = extract<47:40>(v5638)
  t427 = extract<39:32>(v5638)
  t428 = extract<31:24>(v5638)
  t429 = extract<23:16>(v5638)
  t430 = extract<15:8>(v5638)
  t431 = extract<63:56>(v5904)
  t432 = extract<55:48>(v5904)
  t433 = extract<47:40>(v5904)
  t434 = extract<39:32>(v5904)
  t435 = extract<31:24>(v5904)
  t436 = extract<23:16>(v5904)
  t437 = extract<15:8>(v5904)
  t438 = extract<63:56>(v5932)
  t439 = extract<55:48>(v5932)
  t440 = extract<47:40>(v5932)
  t441 = extract<39:32>(v5932)
  t442 = extract<31:24>(v5932)
  t443 = extract<23:16>(v5932)
  t444 = extract<15:8>(v5932)
  t445 = extract<63:56>(v5945)
  t446 = extract<55:48>(v5945)
  t447 = extract<47:40>(v5945)
  t448 = extract<39:32>(v5945)
  t449 = extract<31:24>(v5945)
  t450 = extract<23:16>(v5945)
  t451 = extract<15:8>(v5945)
  t452 = extract<63:56>(v5958)
  t453 = extract<55:48>(v5958)
  t454 = extract<47:40>(v5958)
  t455 = extract<39:32>(v5958)
  t456 = extract<31:24>(v5958)
  t457 = extract<23:16>(v5958)
  t458 = extract<15:8>(v5958)
  t459 = extract<63:56>(v5984)
  t460 = extract<55:48>(v5984)
  t461 = extract<47:40>(v5984)
  t462 = extract<39:32>(v5984)
  t463 = extract<31:24>(v5984)
  t464 = extract<23:16>(v5984)
  t465 = extract<15:8>(v5984)
  t466 = (v6099 - v6106)
  t467 = (extract<31:0>(v6138) & extract<31:0>(v6033))
  t468 = extract<63:56>(v6141)
  t469 = extract<55:48>(v6141)
  t470 = extract<47:40>(v6141)
  t471 = extract<39:32>(v6141)
  t472 = extract<31:24>(v6140)
  t473 = extract<23:16>(v6140)
  t474 = extract<15:8>(v6140)
  t475 = extract<63:56>(v6758)
  t476 = extract<55:48>(v6758)
  t477 = extract<47:40>(v6758)
  t478 = extract<39:32>(v6758)
  t479 = extract<31:24>(v6758)
  t480 = extract<23:16>(v6758)
  t481 = extract<15:8>(v6758)
  t482 = extract<63:56>(v7013)
  t483 = extract<55:48>(v7013)
  t484 = extract<47:40>(v7013)
  t485 = extract<39:32>(v7013)
  t486 = extract<31:24>(v7013)
  t487 = extract<23:16>(v7013)
  t488 = extract<15:8>(v7013)
  t489 = extract<63:56>(v7335)
  t490 = extract<55:48>(v7335)
  t491 = extract<47:40>(v7335)
  t492 = extract<39:32>(v7335)
  t493 = extract<31:24>(v7335)
  t494 = extract<23:16>(v7335)
  t495 = extract<15:8>(v7335)
  t496 = extract<63:56>(v7239)
  t497 = extract<55:48>(v7239)
  t498 = extract<47:40>(v7239)
  t499 = extract<39:32>(v7239)
  t500 = extract<31:24>(v7239)
  t501 = extract<23:16>(v7239)
  t502 = extract<15:8>(v7239)
  t503 = extract<63:56>(v7437)
  t504 = extract<55:48>(v7437)
  t505 = extract<47:40>(v7437)
  t506 = extract<39:32>(v7437)
  t507 = extract<31:24>(v7437)
  t508 = extract<23:16>(v7437)
  t509 = extract<15:8>(v7437)
  t510 = extract<63:56>(v7566)
  t511 = extract<55:48>(v7566)
  t512 = extract<47:40>(v7566)
  t513 = extract<39:32>(v7566)
  t514 = extract<31:24>(v7566)
  t515 = extract<23:16>(v7566)
  t516 = extract<15:8>(v7566)
  t517 = extract<63:56>(v7640)
  t518 = extract<55:48>(v7640)
  t519 = extract<47:40>(v7640)
  t520 = extract<39:32>(v7640)
  t521 = extract<31:24>(v7640)
  t522 = extract<23:16>(v7640)
  t523 = extract<15:8>(v7640)
  t524 = extract<63:56>(v7776)
  t525 = extract<55:48>(v7776)
  t526 = extract<47:40>(v7776)
  t527 = extract<39:32>(v7776)
  t528 = extract<31:24>(v7776)
  t529 = extract<23:16>(v7776)
  t530 = extract<15:8>(v7776)
  t531 = extract<63:56>(v8006)
  t532 = extract<55:48>(v8006)
  t533 = extract<47:40>(v8006)
  t534 = extract<39:32>(v8006)
  t535 = extract<31:24>(v8006)
  t536 = extract<23:16>(v8006)
  t537 = extract<15:8>(v8006)
  t538 = extract<63:56>(v8309)
  t539 = extract<55:48>(v8309)
  t540 = extract<47:40>(v8309)
  t541 = extract<39:32>(v8309)
  t542 = extract<31:24>(v8309)
  t543 = extract<23:16>(v8309)
  t544 = extract<15:8>(v8309)
  t545 = extract<63:56>(v8346)
  t546 = extract<55:48>(v8346)
  t547 = extract<47:40>(v8346)
  t548 = extract<39:32>(v8346)
  t549 = extract<31:24>(v8346)
  t550 = extract<23:16>(v8346)
  t551 = extract<15:8>(v8346)
  t552 = extract<63:56>(v8530)
  t553 = extract<55:48>(v8530)
  t554 = extract<47:40>(v8530)
  t555 = extract<39:32>(v8530)
  t556 = extract<31:24>(v8530)
  t557 = extract<23:16>(v8530)
  t558 = extract<15:8>(v8530)
  t559 = extract<63:56>(v8594)
  t560 = extract<55:48>(v8594)
  t561 = extract<47:40>(v8594)
  t562 = extract<39:32>(v8594)
  t563 = extract<31:24>(v8594)
  t564 = extract<23:16>(v8594)
  t565 = extract<15:8>(v8594)
  t566 = extract<63:56>(v8682)
  t567 = extract<55:48>(v8682)
  t568 = extract<47:40>(v8682)
  t569 = extract<39:32>(v8682)
  t570 = extract<31:24>(v8682)
  t571 = extract<23:16>(v8682)
  t572 = extract<15:8>(v8682)
  t573 = extract<63:56>(v8890)
  t574 = extract<55:48>(v8890)
  t575 = extract<47:40>(v8890)
  t576 = extract<39:32>(v8890)
  t577 = extract<31:24>(v8890)
  t578 = extract<23:16>(v8890)
  t579 = extract<15:8>(v8890)
  t580 = extract<7:0>(v9054)
  t581 = (0x2 * extract<7:0>(v9054))
  t582 = (0x3 * extract<7:0>(v9054))
  t583 = (0x4 * extract<7:0>(v9054))
  t584 = (0x5 * extract<7:0>(v9054))
  t585 = (0x6 * extract<7:0>(v9054))
  t586 = (0x7 * extract<7:0>(v9054))
  t587 = (0x8 * extract<7:0>(v9054))
  t588 = (0x9 * extract<7:0>(v9054))
  t589 = (0xa * extract<7:0>(v9054))
  t590 = (0xb * extract<7:0>(v9054))
  t591 = (0xc * extract<7:0>(v9054))
  t592 = (0xd * extract<7:0>(v9054))
  t593 = (0xe * extract<7:0>(v9054))
  t594 = (0xf * extract<7:0>(v9054))
  t595 = (0x10 * extract<7:0>(v9054))
  t596 = (0x11 * extract<7:0>(v9054))
  t597 = (0x12 * extract<7:0>(v9054))
  t598 = (0x13 * extract<7:0>(v9054))
  t599 = (0x14 * extract<7:0>(v9054))
  t600 = (0x15 * extract<7:0>(v9054))
  t601 = (0x16 * extract<7:0>(v9054))
  t602 = (0x17 * extract<7:0>(v9054))
  t603 = (0x18 * extract<7:0>(v9054))
  t604 = (0x19 * extract<7:0>(v9054))
  t605 = (0x1a * extract<7:0>(v9054))
  t606 = (0x1b * extract<7:0>(v9054))
  t607 = (0x1c * extract<7:0>(v9054))
  t608 = (0x1d * extract<7:0>(v9054))
  t609 = (0x1e * extract<7:0>(v9054))
  t610 = (0x1f * extract<7:0>(v9054))
  t611 = (0x20 * extract<7:0>(v9054))
  t612 = (0x21 * extract<7:0>(v9054))
  t613 = (0x22 * extract<7:0>(v9054))
  t614 = (0x23 * extract<7:0>(v9054))
  t615 = (0x24 * extract<7:0>(v9054))
  t616 = (0x25 * extract<7:0>(v9054))
  t617 = (0x26 * extract<7:0>(v9054))
  t618 = (0x27 * extract<7:0>(v9054))
  t619 = (0x28 * extract<7:0>(v9054))
  t620 = (0x29 * extract<7:0>(v9054))
  t621 = (0x2a * extract<7:0>(v9054))
  t622 = (0x2b * extract<7:0>(v9054))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14116d66f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140dc90f6: mov rbp, rsp
    rbp = v2770;

    // 0x140dc9100: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140dc910f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140dc914c: mov r10, r8
    r10 = v2847;

    // 0x140dc9169: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x140dc9171: mov rdx, r12
    rdx = v2673;

    // 0x140dc9193: mov rsi, r8
    rsi = v2924;

    // 0x140dc9196: or rsi, r10
    rsi = v2937;

    // 0x140dc91a3: mov rdi, r14
    rdi = v2954;

    // 0x140dc91b6: imul rax, rsi
    rax = v2968;

    // 0x140dc91e1: mov r8, r9
    r8 = v2892;

    // 0x140dc91e4: mov rdi, r9
    rdi = v2892;

    // 0x140dc91e7: xor rdi, rsi
    rdi = t1;

    // 0x140dc91ea: imul rdi, rsi
    rdi = t2;

    // 0x140dc91ee: mov rcx, rdi
    rcx = v3042;

    // 0x140dc91f1: shr rcx, 0x3c
    rcx = t3;

    // 0x140dc91f5: mov r9, rdi
    r9 = v3042;

    // 0x140dc91f8: shr r9, 0x20
    r9 = t4;

    // 0x140dc91fc: shr r9, cl
    r9 = t5;

    // 0x140dc91ff: xor r9, rdi
    r9 = t6;

    // 0x140dc9202: imul r9, rsi
    r9 = t7;

    // 0x140dc9210: mov rdi, r8
    rdi = v3031;

    // 0x140dc9213: mov r11, r8
    r11 = v3031;

    // 0x140dc9216: xor rdi, rsi
    rdi = t8;

    // 0x140dc9219: imul rdi, rsi
    rdi = t9;

    // 0x140dc921d: mov rcx, rdi
    rcx = v3095;

    // 0x140dc9220: shr rcx, 0x3c
    rcx = t10;

    // 0x140dc9224: mov r8, rdi
    r8 = v3095;

    // 0x140dc9227: shr r8, 0x20
    r8 = t11;

    // 0x140dc922b: shr r8, cl
    r8 = t12;

    // 0x140dc922e: xor r8, rdi
    r8 = t13;

    // 0x140dc9231: imul r8, rsi
    r8 = t14;

    // 0x140dc9235: xor r8, r9
    r8 = t15;

    // 0x140dc9238: mov rbx, r9
    rbx = v3078;

    // 0x140dc9245: mov r10, r11
    r10 = v3086;

    // 0x140dc924f: xor r10, r9
    r10 = t16;

    // 0x140dc9252: imul r10, r9
    r10 = t17;

    // 0x140dc9256: mov rcx, r10
    rcx = v3166;

    // 0x140dc9259: shr rcx, 0x3c
    rcx = t18;

    // 0x140dc925d: mov rdi, r10
    rdi = v3166;

    // 0x140dc9260: shr rdi, 0x20
    rdi = t19;

    // 0x140dc9264: shr rdi, cl
    rdi = t20;

    // 0x140dc9271: xor rsi, r8
    rsi = t21;

    // 0x140dc9274: xor rdi, r10
    rdi = t22;

    // 0x140dc9277: imul rdi, r9
    rdi = t23;

    // 0x140dc927b: xor rdi, rbx
    rdi = t24;

    // 0x140dc928f: mov r9, r11
    r9 = v3086;

    // 0x140dc9292: xor r9, r8
    r9 = t25;

    // 0x140dc9295: imul r9, r8
    r9 = t26;

    // 0x140dc9299: mov rcx, r9
    rcx = v3244;

    // 0x140dc929c: shr rcx, 0x3c
    rcx = t27;

    // 0x140dc92a0: mov r10, r9
    r10 = v3244;

    // 0x140dc92a3: shr r10, 0x20
    r10 = t28;

    // 0x140dc92a7: shr r10, cl
    r10 = t29;

    // 0x140dc92b4: xor rax, rdi
    rax = t30;

    // 0x140dc92bb: xor r10, r9
    r10 = t31;

    // 0x140dc92be: imul r10, r8
    r10 = t32;

    // 0x140dc92ce: xor r10, rbx
    r10 = t33;

    // 0x140dc92dd: xor rdi, r10
    rdi = t34;

    // 0x140dc92e0: sete al
    rax = t35;

    // 0x140dc92ea: mov r13, qword ptr [rdx + 0xf0]
    r13 = v2406;

    // 0x140dc92fb: mov r9, r13
    r9 = v3355;

    // 0x140dc92fe: xor r9, r8
    r9 = v3357;

    // 0x140dc9305: mov rcx, r9
    rcx = v3368;

    // 0x140dc930c: mov rax, r9
    rax = v3368;

    // 0x140dc9320: mov r11, r13
    r11 = v3355;

    // 0x140dc9323: xor r11, r10
    r11 = v3397;

    // 0x140dc932a: mov rcx, r11
    rcx = v3408;

    // 0x140dc9331: mov rbx, r11
    rbx = v3408;

    // 0x140dc934c: mov r11, rax
    r11 = v3444;

    // 0x140dc936c: mov r9, r13
    r9 = v3355;

    // 0x140dc936f: xor r9, r8
    r9 = v3484;

    // 0x140dc9376: mov rcx, r9
    rcx = v3495;

    // 0x140dc937d: mov r10, r9
    r10 = v3495;

    // 0x140dc9384: shr r10, cl
    r10 = v3510;

    // 0x140dc93b5: mov r9, r13
    r9 = v3355;

    // 0x140dc93b8: xor r9, r8
    r9 = v3569;

    // 0x140dc93bf: mov rcx, r9
    rcx = v3580;

    // 0x140dc93c6: mov r10, r9
    r10 = v3580;

    // 0x140dc93f2: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3275;

    // 0x140dc93f6: or rdx, rsi
    rdx = t36;

    // 0x140dc940a: mov r11, qword ptr [rbp - 0x28]
    r11 = v3016;

    // 0x140dc941c: or rdi, rdx
    rdi = t37;

    // 0x140dc941f: setne sil
    rsi = t38;

    // 0x140dc9423: or sil, al
    rsi = t39;

    // 0x140dc9426: and sil, bl
    rsi = t40;

    // 0x140dc9429: movzx esi, sil
    rsi = t41;

    // 0x140dc942d: or rsi, rcx
    rsi = v3733;

    // 0x140dc943a: imul rcx, rsi
    rcx = t42;

    // 0x140dc9448: imul rdx, rsi
    rdx = t43;

    // 0x140dc9456: imul rdi, rsi
    rdi = t44;

    // 0x140dc9464: imul r8, rsi
    r8 = t45;

    // 0x140dc9472: imul r9, rsi
    r9 = t46;

    // 0x140dc9480: imul r10, rsi
    r10 = t47;

    // 0x140dc948e: add rsi, r10
    rsi = t48;

    // 0x140dc94a2: adc rsi, r9
    rsi = t49;

    // 0x140dc94b6: add rax, r8
    rax = t50;

    // 0x140dc94ca: adc rsi, rdi
    rsi = t51;

    // 0x140dc94de: add rax, rdx
    rax = t52;

    // 0x140dc94ef: adc rax, rcx
    rax = t53;

    // 0x140dc9506: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2792;

    // 0x140dc952d: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x140dc9531: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140dc9539: mov rdi, rcx
    rdi = v3952;

    // 0x140dc9542: mov rax, qword ptr [rbp - 0x10]
    rax = v2879;

    // 0x140dc954a: sub rdi, rsi
    rdi = v3964;

    // 0x140dc955a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2847;

    // 0x140dc9562: add r8, rsi
    r8 = v3974;

    // 0x140dc959a: add r9, rdx
    r9 = v4012;

    // 0x140dc95c4: sub rax, rdx
    rax = v4108;

    // 0x140dc95d7: add r9, rdx
    r9 = v4134;

    // 0x140dc95da: mov r14, r11
    r14 = v3688;

    // 0x140dc95e1: add r9, rsi
    r9 = v4142;

    // 0x140dc95ed: mov r15, r13
    r15 = v3355;

    // 0x140dc95f0: mov r10, r13
    r10 = v3355;

    // 0x140dc95f6: mov rcx, r13
    rcx = v3355;

    // 0x140dc960e: mov r13, rcx
    r13 = v4208;

    // 0x140dc9611: mov rcx, rdi
    rcx = v4215;

    // 0x140dc961f: mov rax, rbx
    rax = v4230;

    // 0x140dc9631: add rax, rdx
    rax = v4243;

    // 0x140dc9634: mov r11, rax
    r11 = v4258;

    // 0x140dc9637: add rax, rcx
    rax = v4223;

    // 0x140dc9644: mov rdx, rax
    rdx = v4268;

    // 0x140dc964a: add rdx, rdx
    rdx = v4280;

    // 0x140dc964d: mov r9, rax
    r9 = v4268;

    // 0x140dc9650: add rax, rcx
    rax = v4276;

    // 0x140dc9653: mov rsi, rax
    rsi = v4297;

    // 0x140dc9656: sub rax, rdx
    rax = v4297;

    // 0x140dc96a8: lea rdx, [r8 + rbp]
    rdx = v2782;

    // 0x140dc96da: mov r14, r12
    r14 = v3950;

    // 0x140dc96e4: mov rcx, r13
    rcx = v4219;

    // 0x140dc9718: mov r8, r9
    r8 = v4435;

    // 0x140dc9796: mov r13, qword ptr [r14 + 0x50]
    r13 = v2054;

    // 0x140dc97a1: mov r9, r13
    r9 = v4730;

    // 0x140dc97a9: and r9, rsi
    r9 = t54;

    // 0x140dc97ac: shr r13, 0x1a
    r13 = t55;

    // 0x140dc97b0: and r13, rsi
    r13 = t56;

    // 0x140dc97b7: mov rax, r10
    rax = v4181;

    // 0x140dc97be: mov rsi, rax
    rsi = v4781;

    // 0x140dc97c9: mov rax, r10
    rax = v4798;

    // 0x140dc97cc: mov rdi, r10
    rdi = v4798;

    // 0x140dc97d7: mov rcx, r9
    rcx = v4813;

    // 0x140dc97de: add rcx, rsi
    rcx = v4785;

    // 0x140dc97e1: mov rsi, rcx
    rsi = v4826;

    // 0x140dc97e4: add rcx, rax
    rcx = v4806;

    // 0x140dc97f8: mov r11, rcx
    r11 = v4836;

    // 0x140dc97fe: mov r14, qword ptr [r14 + 0xf8]
    r14 = v2053;

    // 0x140dc9807: lea r12d, [rcx + r14]
    r12 = t57;

    // 0x140dc9810: mov r10d, r12d
    r10 = t57;

    // 0x140dc9813: sub r12d, ecx
    r12 = t57;

    // 0x140dc9816: mov rax, r14
    rax = v4873;

    // 0x140dc9819: shr rax, 0x15
    rax = t58;

    // 0x140dc981d: mov r8, r11
    r8 = v4866;

    // 0x140dc9837: and r10d, esi
    r10 = t59;

    // 0x140dc983a: and r12d, esi
    r12 = t60;

    // 0x140dc983d: mov rax, r14
    rax = v4873;

    // 0x140dc9847: shr rax, 0x16
    rax = t61;

    // 0x140dc984b: mov r15, r11
    r15 = v4866;

    // 0x140dc9857: add r15d, eax
    r15 = t62;

    // 0x140dc985f: seta cl
    rcx = t63;

    // 0x140dc9870: add r15d, ecx
    r15 = t64;

    // 0x140dc9873: mov r10d, r15d
    r10 = t64;

    // 0x140dc9876: and r10d, esi
    r10 = t65;

    // 0x140dc9879: sub r15d, r8d
    r15 = t64;

    // 0x140dc987c: sub r15d, ebx
    r15 = t64;

    // 0x140dc987f: mov ebx, r15d
    rbx = t64;

    // 0x140dc9882: and ebx, esi
    rbx = t66;

    // 0x140dc988a: shl r15, 0x16
    r15 = t67;

    // 0x140dc988e: or r15, r12
    r15 = t68;

    // 0x140dc9891: mov r12, r14
    r12 = v4873;

    // 0x140dc9894: shr r12, 0x2c
    r12 = t69;

    // 0x140dc989d: seta sil
    rsi = t70;

    // 0x140dc98a1: add eax, ecx
    rax = t71;

    // 0x140dc98aa: sete bl
    rbx = t72;

    // 0x140dc98ad: and ebx, ecx
    rbx = t73;

    // 0x140dc98af: or ebx, esi
    rbx = t74;

    // 0x140dc98b6: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4730;

    // 0x140dc98bd: mov edx, esi
    rdx = t75;

    // 0x140dc98c6: shr rsi, 0x34
    rsi = t76;

    // 0x140dc98ce: mov r14, r11
    r14 = v4866;

    // 0x140dc98d5: mov rcx, rdi
    rcx = v4804;

    // 0x140dc98e2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4846;

    // 0x140dc990a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4873;

    // 0x140dc9911: shr rsi, 0x2b
    rsi = t77;

    // 0x140dc9946: add r14d, r12d
    r14 = t78;

    // 0x140dc9949: add r14d, ecx
    r14 = t78;

    // 0x140dc994c: add r14d, ebx
    r14 = t79;

    // 0x140dc994f: sub r14d, edi
    r14 = t79;

    // 0x140dc995c: and r11, r15
    r11 = t80;

    // 0x140dc995f: shl r14, 0x2c
    r14 = t81;

    // 0x140dc9963: mov rax, qword ptr [rbp - 0xe8]
    rax = v4677;

    // 0x140dc996a: sub r11, rax
    r11 = t82;

    // 0x140dc996d: add r11, r14
    r11 = t83;

    // 0x140dc9977: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4930;

    // 0x140dc997b: sub r11, rcx
    r11 = v5486;

    // 0x140dc997e: add rax, rcx
    rax = v5476;

    // 0x140dc9981: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x140dc9985: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140dc9997: mov rsi, rcx
    rsi = v5525;

    // 0x140dc999a: mov rdi, rcx
    rdi = v5525;

    // 0x140dc999d: xor rsi, rdx
    rsi = t84;

    // 0x140dc99a0: imul rsi, rdx
    rsi = t85;

    // 0x140dc99a4: mov rcx, rsi
    rcx = v5540;

    // 0x140dc99a7: shr rcx, 0x3c
    rcx = t86;

    // 0x140dc99ab: mov r9, rsi
    r9 = v5540;

    // 0x140dc99ae: shr r9, 0x20
    r9 = t87;

    // 0x140dc99b2: shr r9, cl
    r9 = t88;

    // 0x140dc99ba: add r11, rax
    r11 = v5515;

    // 0x140dc99bd: xor r9, rsi
    r9 = t89;

    // 0x140dc99c0: imul r9, rdx
    r9 = t90;

    // 0x140dc99ce: mov rdx, rdi
    rdx = v5531;

    // 0x140dc99d1: mov r10, rdi
    r10 = v5531;

    // 0x140dc99d4: xor rdx, rax
    rdx = t91;

    // 0x140dc99d7: imul rdx, rax
    rdx = t92;

    // 0x140dc99db: mov rcx, rdx
    rcx = v5605;

    // 0x140dc99de: shr rcx, 0x3c
    rcx = t93;

    // 0x140dc99e2: mov rdi, rdx
    rdi = v5605;

    // 0x140dc99e5: shr rdi, 0x20
    rdi = t94;

    // 0x140dc99e9: shr rdi, cl
    rdi = t95;

    // 0x140dc99f6: mov r8, r10
    r8 = v5596;

    // 0x140dc99f9: mov rbx, r10
    rbx = v5596;

    // 0x140dc99fc: xor r8, rsi
    r8 = t96;

    // 0x140dc99ff: imul r8, rsi
    r8 = t97;

    // 0x140dc9a03: mov rcx, r8
    rcx = v5647;

    // 0x140dc9a06: shr rcx, 0x3c
    rcx = t98;

    // 0x140dc9a0a: mov r10, r8
    r10 = v5647;

    // 0x140dc9a0d: shr r10, 0x20
    r10 = t99;

    // 0x140dc9a11: shr r10, cl
    r10 = t100;

    // 0x140dc9a14: xor rdi, rdx
    rdi = t101;

    // 0x140dc9a17: imul rdi, rax
    rdi = t102;

    // 0x140dc9a1b: xor r10, r8
    r10 = t103;

    // 0x140dc9a1e: imul r10, rsi
    r10 = t104;

    // 0x140dc9a22: xor rdi, r9
    rdi = t105;

    // 0x140dc9a36: add r15, rdi
    r15 = t106;

    // 0x140dc9a39: xor r10, r9
    r10 = t107;

    // 0x140dc9a48: xor rax, r10
    rax = t108;

    // 0x140dc9a4b: setne cl
    rcx = t109;

    // 0x140dc9a5c: mov r8, rbx
    r8 = v5638;

    // 0x140dc9a5f: mov r14, rbx
    r14 = v5638;

    // 0x140dc9a69: xor r8, rsi
    r8 = t110;

    // 0x140dc9a6c: imul r8, rsi
    r8 = t111;

    // 0x140dc9a70: mov rcx, r8
    rcx = v5786;

    // 0x140dc9a73: shr rcx, 0x3c
    rcx = t112;

    // 0x140dc9a77: mov r10, r8
    r10 = v5786;

    // 0x140dc9a7a: shr r10, 0x20
    r10 = t113;

    // 0x140dc9a7e: shr r10, cl
    r10 = t114;

    // 0x140dc9a81: xor r10, r8
    r10 = t115;

    // 0x140dc9a84: imul r10, rsi
    r10 = t116;

    // 0x140dc9a88: xor r10, r9
    r10 = t117;

    // 0x140dc9a97: xor rcx, r10
    rcx = t118;

    // 0x140dc9a9a: setne sil
    rsi = t119;

    // 0x140dc9aa7: or rcx, rax
    rcx = t120;

    // 0x140dc9aaa: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140dc9ab5: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140dc9ac6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140dc9adb: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140dc9ae3: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140dc9af2: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140dc9afe: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140dc9b1c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140dc9b44: mov rax, qword ptr [rbp - 0x18]
    rax = v2980;

    // 0x140dc9b4c: mov rax, qword ptr [rbp - 0x80]
    rax = v4384;

    // 0x140dc9b50: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4411;

    // 0x140dc9b5c: sete bl
    rbx = t121;

    // 0x140dc9b69: xor r14, r10
    r14 = t122;

    // 0x140dc9b6c: imul r14, r10
    r14 = t123;

    // 0x140dc9b70: mov rcx, r14
    rcx = v6044;

    // 0x140dc9b73: shr rcx, 0x3c
    rcx = t124;

    // 0x140dc9b77: mov r12, r14
    r12 = v6044;

    // 0x140dc9b7a: shr r12, 0x20
    r12 = t125;

    // 0x140dc9b7e: shr r12, cl
    r12 = t126;

    // 0x140dc9b8b: mov rax, qword ptr [rbp - 0x68]
    rax = v4156;

    // 0x140dc9b93: xor r12, r14
    r12 = t127;

    // 0x140dc9b96: imul r12, r10
    r12 = t128;

    // 0x140dc9b9a: xor r12, r9
    r12 = t129;

    // 0x140dc9bac: setne al
    rax = t130;

    // 0x140dc9bb8: sete al
    rax = t131;

    // 0x140dc9bbb: and eax, ebx
    rax = t132;

    // 0x140dc9bcb: mov rbx, rsi
    rbx = v6014;

    // 0x140dc9bce: xor rbx, r11
    rbx = v6159;

    // 0x140dc9bd5: mov rcx, rbx
    rcx = v6170;

    // 0x140dc9bdc: mov r10, rbx
    r10 = v6170;

    // 0x140dc9bf3: mov r12, rsi
    r12 = v6014;

    // 0x140dc9bf6: xor r12, r14
    r12 = v6206;

    // 0x140dc9bfd: mov rcx, r12
    rcx = v6217;

    // 0x140dc9c04: mov rbx, r12
    rbx = v6217;

    // 0x140dc9c26: mov r14, rsi
    r14 = v6014;

    // 0x140dc9c29: mov r9, rsi
    r9 = v6014;

    // 0x140dc9c2c: xor r14, r11
    r14 = v6268;

    // 0x140dc9c33: mov rcx, r14
    rcx = v6281;

    // 0x140dc9c3a: mov r12, r14
    r12 = v6281;

    // 0x140dc9c51: mov r13, rcx
    r13 = v6312;

    // 0x140dc9c79: imul r15, rax
    r15 = t133;

    // 0x140dc9c7d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2805;

    // 0x140dc9c86: mov rax, qword ptr [rbp - 0x10]
    rax = v2879;

    // 0x140dc9c9a: sub rbx, r15
    rbx = t134;

    // 0x140dc9ca1: mov rcx, r13
    rcx = v6319;

    // 0x140dc9cb5: mov r12, r9
    r12 = v6272;

    // 0x140dc9cbc: xor r12, r14
    r12 = v6423;

    // 0x140dc9cc3: mov rcx, r12
    rcx = v6445;

    // 0x140dc9cca: mov r13, r12
    r13 = v6445;

    // 0x140dc9cde: mov rdx, rax
    rdx = v6485;

    // 0x140dc9d00: mov r13, r9
    r13 = v6272;

    // 0x140dc9d03: xor r13, r12
    r13 = v6519;

    // 0x140dc9d0a: mov rcx, r13
    rcx = v6530;

    // 0x140dc9d11: mov r14, r13
    r14 = v6530;

    // 0x140dc9d35: add rbx, r15
    rbx = v6370;

    // 0x140dc9d38: mov rcx, r14
    rcx = v6590;

    // 0x140dc9d3b: sub rcx, rbx
    rcx = t135;

    // 0x140dc9d48: add rdx, rcx
    rdx = t136;

    // 0x140dc9d4f: add rdx, rbx
    rdx = v6608;

    // 0x140dc9d52: mov rax, qword ptr [rbp - 0x38]
    rax = v2847;

    // 0x140dc9d5b: mov r15, rsi
    r15 = v6374;

    // 0x140dc9d68: sub r10, rdx
    r10 = t137;

    // 0x140dc9d72: mov rsi, rcx
    rsi = v6671;

    // 0x140dc9d7a: sete cl
    rcx = t138;

    // 0x140dc9d82: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3342;

    // 0x140dc9d96: mov r12, qword ptr [rbp - 0x98]
    r12 = v3086;

    // 0x140dc9d9d: xor r12, rbx
    r12 = t139;

    // 0x140dc9da0: imul r12, rbx
    r12 = t140;

    // 0x140dc9da4: mov rcx, r12
    rcx = v6718;

    // 0x140dc9da7: shr rcx, 0x3c
    rcx = t141;

    // 0x140dc9dab: mov rax, r12
    rax = v6718;

    // 0x140dc9dae: shr rax, 0x20
    rax = t142;

    // 0x140dc9db2: shr rax, cl
    rax = t143;

    // 0x140dc9db5: xor rax, r12
    rax = t144;

    // 0x140dc9db8: imul rax, rbx
    rax = t145;

    // 0x140dc9dbc: xor rax, qword ptr [rbp - 0xd0]
    rax = t146;

    // 0x140dc9dca: mov rcx, rax
    rcx = v6758;

    // 0x140dc9dcd: sub rcx, rdx
    rcx = t147;

    // 0x140dc9dd0: sub rcx, r10
    rcx = v6778;

    // 0x140dc9ddd: add rbx, rcx
    rbx = t148;

    // 0x140dc9dea: mov rax, qword ptr [rbp - 0x88]
    rax = v3355;

    // 0x140dc9df1: xor rax, r13
    rax = v6804;

    // 0x140dc9df8: mov rcx, rax
    rcx = v6815;

    // 0x140dc9dff: mov r12, rax
    r12 = v6815;

    // 0x140dc9e26: add rcx, rdx
    rcx = v6640;

    // 0x140dc9e29: sub r12, rdx
    r12 = t149;

    // 0x140dc9e2c: sub r12, r10
    r12 = v6887;

    // 0x140dc9e2f: sub r12, rbx
    r12 = v6895;

    // 0x140dc9e42: mov rax, qword ptr [rbp - 0x28]
    rax = v3016;

    // 0x140dc9e49: mov r10, r15
    r10 = v6659;

    // 0x140dc9e59: sub rdx, rcx
    rdx = t150;

    // 0x140dc9e63: mov rbx, rax
    rbx = v6957;

    // 0x140dc9e66: sub r12, rdx
    r12 = v6903;

    // 0x140dc9e73: add rax, r12
    rax = t151;

    // 0x140dc9e76: add rcx, qword ptr [rbp - 0x90]
    rcx = t152;

    // 0x140dc9e7d: add rcx, rdx
    rcx = v6983;

    // 0x140dc9e8a: add rdx, rcx
    rdx = t153;

    // 0x140dc9e91: add rdx, rax
    rdx = v7001;

    // 0x140dc9e98: mov r15, qword ptr [rbp - 0x58]
    r15 = v5917;

    // 0x140dc9e9c: sub rdi, r15
    rdi = t154;

    // 0x140dc9e9f: mov rax, qword ptr [rbp - 0x50]
    rax = v6141;

    // 0x140dc9ea3: imul rax, rdi
    rax = t155;

    // 0x140dc9ea7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6561;

    // 0x140dc9eab: or rcx, qword ptr [rbp - 0x18]
    rcx = v6380;

    // 0x140dc9eaf: mov rdx, rcx
    rdx = v7050;

    // 0x140dc9ebf: mov r10, qword ptr [rbp - 0x60]
    r10 = v6272;

    // 0x140dc9ec6: lea rcx, [rax + r15]
    rcx = t156;

    // 0x140dc9eca: sub r10, rcx
    r10 = t157;

    // 0x140dc9ed1: add rax, r10
    rax = v7044;

    // 0x140dc9ed4: sub rdi, rax
    rdi = t158;

    // 0x140dc9ed7: mov rdx, r14
    rdx = v6700;

    // 0x140dc9eda: or rdx, rsi
    rdx = v6677;

    // 0x140dc9ee4: mov rax, rdi
    rax = v7118;

    // 0x140dc9eeb: sub r8, rcx
    r8 = t159;

    // 0x140dc9eee: sub r8, rax
    r8 = v7152;

    // 0x140dc9ef1: sub r8, r10
    r8 = v7160;

    // 0x140dc9ef4: add r10, rcx
    r10 = v7096;

    // 0x140dc9ef7: sub rdi, rax
    rdi = v7118;

    // 0x140dc9efa: add r10, rax
    r10 = v7176;

    // 0x140dc9efd: mov r12, rbx
    r12 = v6963;

    // 0x140dc9f04: sub rdi, r8
    rdi = v7184;

    // 0x140dc9f07: add r10, r8
    r10 = v7192;

    // 0x140dc9f0e: mov r15, r9
    r15 = v6931;

    // 0x140dc9f15: add r10, rdi
    r10 = v7214;

    // 0x140dc9f18: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3885;

    // 0x140dc9f1f: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5891;

    // 0x140dc9f2a: mov rax, qword ptr [rbp - 0x78]
    rax = v3864;

    // 0x140dc9f31: add rdx, rcx
    rdx = v7251;

    // 0x140dc9f34: add rdx, qword ptr [rbp - 0x148]
    rdx = v4333;

    // 0x140dc9f42: mov r8, qword ptr [rbp - 0x98]
    r8 = v3086;

    // 0x140dc9f49: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5904;

    // 0x140dc9f50: sub rcx, r8
    rcx = t160;

    // 0x140dc9f53: or rbx, rsi
    rbx = v6677;

    // 0x140dc9f56: mov r14, rsi
    r14 = v6677;

    // 0x140dc9f64: mov rsi, qword ptr [rbp - 0x178]
    rsi = v2924;

    // 0x140dc9f75: mov r11, qword ptr [rbp - 0x40]
    r11 = v2673;

    // 0x140dc9f79: mov r13, qword ptr [rbp - 0x30]
    r13 = v7013;

    // 0x140dc9f95: mov rax, qword ptr [rbp - 0xb0]
    rax = v6700;

    // 0x140dc9f9c: or rax, r15
    rax = v7226;

    // 0x140dc9f9f: or rbx, rax
    rbx = v7399;

    // 0x140dc9fa6: or r15, rbx
    r15 = v7413;

    // 0x140dc9fa9: imul rcx, r15
    rcx = v7289;

    // 0x140dc9fb1: add rcx, r8
    rcx = t161;

    // 0x140dc9fc9: add rdx, qword ptr [rbp - 0x20]
    rdx = t162;

    // 0x140dc9fcd: mov r8, qword ptr [rbp - 0x58]
    r8 = v5917;

    // 0x140dc9fd1: sub r8, rdx
    r8 = t163;

    // 0x140dc9fde: add rdi, r8
    rdi = t164;

    // 0x140dc9fe1: or r9, rsi
    r9 = v7317;

    // 0x140dc9fe4: or r9, r14
    r9 = v7493;

    // 0x140dc9fee: or r9, r12
    r9 = v7500;

    // 0x140dc9ff1: or r9, rax
    r9 = v7518;

    // 0x140dc9ffe: add rax, rdx
    rax = t165;

    // 0x140dca001: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6561;

    // 0x140dca005: or r9, rdx
    r9 = v7525;

    // 0x140dca00f: imul rdi, r9
    rdi = v7485;

    // 0x140dca013: add rax, rdi
    rax = t166;

    // 0x140dca01a: mov r9, qword ptr [rbp - 0x18]
    r9 = v6380;

    // 0x140dca01e: or r9, qword ptr [rbp - 0x68]
    r9 = v6123;

    // 0x140dca022: mov r13, qword ptr [rbp - 0x128]
    r13 = v5849;

    // 0x140dca029: or r9, r13
    r9 = t167;

    // 0x140dca02c: or r9, qword ptr [rbp - 0x70]
    r9 = t168;

    // 0x140dca030: or r9, rbx
    r9 = v7603;

    // 0x140dca033: or r9, rdx
    r9 = v7610;

    // 0x140dca040: imul rcx, r9
    rcx = t169;

    // 0x140dca04e: add rdx, rcx
    rdx = t170;

    // 0x140dca051: imul rdx, qword ptr [rbp - 0xf0]
    rdx = t171;

    // 0x140dca05d: mov rax, r11
    rax = v7333;

    // 0x140dca060: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6272;

    // 0x140dca064: mov rcx, rsi
    rcx = v7657;

    // 0x140dca082: and r10, r11
    r10 = v7681;

    // 0x140dca08f: mov rcx, rsi
    rcx = v7657;

    // 0x140dca0a0: or rbx, rcx
    rbx = v7717;

    // 0x140dca0a3: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5932;

    // 0x140dca0aa: sub rcx, rbx
    rcx = v7762;

    // 0x140dca0ad: imul rcx, r15
    rcx = v7764;

    // 0x140dca0b1: add rcx, rbx
    rcx = v7772;

    // 0x140dca0c5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3355;

    // 0x140dca0d0: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4677;

    // 0x140dca0da: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6141;

    // 0x140dca0de: imul rdx, rbx
    rdx = t172;

    // 0x140dca0e2: add rsi, rdx
    rsi = t173;

    // 0x140dca101: sub rcx, rsi
    rcx = t174;

    // 0x140dca104: mov rdi, rcx
    rdi = v7839;

    // 0x140dca107: mov r15, qword ptr [rbp - 0x28]
    r15 = v7050;

    // 0x140dca10f: sub r10, rsi
    r10 = t174;

    // 0x140dca112: sub r10, rdi
    r10 = v7855;

    // 0x140dca11d: sub r8, rsi
    r8 = t174;

    // 0x140dca120: sub r8, rdi
    r8 = v7886;

    // 0x140dca127: add rdi, rdx
    rdi = v7815;

    // 0x140dca12a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5486;

    // 0x140dca131: sub rdx, rdi
    rdx = t175;

    // 0x140dca134: sub r8, r10
    r8 = v7894;

    // 0x140dca137: sub rdx, r10
    rdx = v7914;

    // 0x140dca13a: mov rdi, rdx
    rdi = v7930;

    // 0x140dca13d: lea rdx, [r11 + rsi]
    rdx = v7819;

    // 0x140dca141: sub rcx, r11
    rcx = v7839;

    // 0x140dca144: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6700;

    // 0x140dca14f: add rdx, r8
    rdx = v7940;

    // 0x140dca152: mov rsi, rdi
    rsi = v7938;

    // 0x140dca155: sub rsi, r8
    rsi = v7964;

    // 0x140dca158: sub rcx, r8
    rcx = v7942;

    // 0x140dca15f: add rdx, rsi
    rdx = v7956;

    // 0x140dca162: sub rcx, rsi
    rcx = v7974;

    // 0x140dca16a: add rcx, rdx
    rcx = v7986;

    // 0x140dca174: mov r10, qword ptr [rbp - 0x68]
    r10 = v6123;

    // 0x140dca178: or r10, r13
    r10 = t176;

    // 0x140dca17b: or r10, qword ptr [rbp - 0x70]
    r10 = t177;

    // 0x140dca18d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4873;

    // 0x140dca194: imul rdi, rsi
    rdi = t178;

    // 0x140dca198: or r10, r15
    r10 = v8034;

    // 0x140dca19b: imul r10, rsi
    r10 = t179;

    // 0x140dca1a9: mov rdx, r10
    rdx = v8058;

    // 0x140dca1ac: imul rdx, r15
    rdx = t180;

    // 0x140dca1b0: add rdx, rdi
    rdx = t181;

    // 0x140dca1b3: imul r10, rcx
    r10 = t182;

    // 0x140dca1bb: imul rdi, rsi
    rdi = t183;

    // 0x140dca1bf: add rdi, qword ptr [rbp - 0x80]
    rdi = v8084;

    // 0x140dca1c3: add rdi, r10
    rdi = t184;

    // 0x140dca1d8: mov r8, rbx
    r8 = v7813;

    // 0x140dca1db: imul r12, rbx
    r12 = t185;

    // 0x140dca1e9: add rcx, r12
    rcx = t186;

    // 0x140dca1f5: sub r12, rcx
    r12 = v8112;

    // 0x140dca202: add r13, r12
    r13 = t187;

    // 0x140dca20a: sub r12, r13
    r12 = v8141;

    // 0x140dca217: add r15, r12
    r15 = t188;

    // 0x140dca21e: sub r12, r15
    r12 = v8163;

    // 0x140dca22b: add r14, r12
    r14 = t189;

    // 0x140dca232: sub r12, r14
    r12 = v8185;

    // 0x140dca23f: add rbx, r12
    rbx = t190;

    // 0x140dca242: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7200;

    // 0x140dca24d: sub r12, rbx
    r12 = v8207;

    // 0x140dca25a: add rax, r12
    rax = t191;

    // 0x140dca25d: mov r12, qword ptr [rbp - 0x38]
    r12 = v6931;

    // 0x140dca26c: or r12, rcx
    r12 = v8225;

    // 0x140dca26f: mov rcx, rsi
    rcx = v8045;

    // 0x140dca27c: imul rcx, rsi
    rcx = t192;

    // 0x140dca280: add rcx, r10
    rcx = t193;

    // 0x140dca283: add rdx, rdi
    rdx = v8070;

    // 0x140dca286: sub rcx, rdi
    rcx = v8281;

    // 0x140dca28d: add rcx, rdx
    rcx = v8289;

    // 0x140dca290: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2673;

    // 0x140dca2a5: imul rdx, r9
    rdx = t194;

    // 0x140dca2b3: add rax, rdx
    rax = t195;

    // 0x140dca2b6: imul rax, qword ptr [rbp - 0x20]
    rax = t196;

    // 0x140dca2cc: mov rax, r8
    rax = v8110;

    // 0x140dca2cf: imul rdi, r8
    rdi = t197;

    // 0x140dca2d3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5958;

    // 0x140dca2da: imul rax, rcx
    rax = t198;

    // 0x140dca2e8: imul r8, rax
    r8 = t199;

    // 0x140dca2f6: imul r9, rax
    r9 = t200;

    // 0x140dca304: imul rax, rcx
    rax = t201;

    // 0x140dca308: add rax, r9
    rax = t202;

    // 0x140dca310: add r8, rcx
    r8 = t203;

    // 0x140dca313: sub r9, rax
    r9 = v8383;

    // 0x140dca316: mov rsi, r9
    rsi = v8413;

    // 0x140dca319: sub rsi, rcx
    rsi = t204;

    // 0x140dca326: add rdx, rsi
    rdx = t205;

    // 0x140dca333: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2805;

    // 0x140dca33d: add rcx, rsi
    rcx = t206;

    // 0x140dca345: sub rcx, rdx
    rcx = v8452;

    // 0x140dca352: add rsi, rcx
    rsi = t207;

    // 0x140dca359: sub r9, rdx
    r9 = v8413;

    // 0x140dca35c: sub r9, rsi
    r9 = v8486;

    // 0x140dca363: add rax, r8
    rax = v8405;

    // 0x140dca366: add rax, rdx
    rax = v8506;

    // 0x140dca369: add rax, rsi
    rax = v8514;

    // 0x140dca36c: add rax, r9
    rax = v8522;

    // 0x140dca36f: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x140dca388: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5638;

    // 0x140dca38f: sub rdx, rax
    rdx = t208;

    // 0x140dca39c: add rcx, rdx
    rcx = t209;

    // 0x140dca39f: imul rcx, qword ptr [rbp - 0x98]
    rcx = v8572;

    // 0x140dca3b4: add rdx, rcx
    rdx = t210;

    // 0x140dca3bf: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3843;

    // 0x140dca3c6: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5971;

    // 0x140dca3d1: mov rax, qword ptr [rbp - 0x100]
    rax = v3822;

    // 0x140dca3db: add rdx, rcx
    rdx = v8617;

    // 0x140dca3de: add rdx, qword ptr [rbp - 0x180]
    rdx = v4350;

    // 0x140dca3f5: mov rax, qword ptr [rbp - 0x168]
    rax = v5984;

    // 0x140dca3fc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6020;

    // 0x140dca400: sub rax, rcx
    rax = v8666;

    // 0x140dca403: imul rax, qword ptr [rbp - 0x78]
    rax = v8670;

    // 0x140dca408: add rax, rcx
    rax = v8678;

    // 0x140dca413: mov rax, qword ptr [rbp - 0xa0]
    rax = v3780;

    // 0x140dca41a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5997;

    // 0x140dca424: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3801;

    // 0x140dca42f: add rdx, rcx
    rdx = v8712;

    // 0x140dca432: add rdx, qword ptr [rbp - 0x188]
    rdx = v4367;

    // 0x140dca449: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5698;

    // 0x140dca450: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6590;

    // 0x140dca457: sub rcx, r8
    rcx = t211;

    // 0x140dca464: add rax, rcx
    rax = t212;

    // 0x140dca46c: lea rcx, [r8 + rax]
    rcx = v8754;

    // 0x140dca470: mov r9, qword ptr [rbp - 0x90]
    r9 = v5876;

    // 0x140dca481: sub rsi, rcx
    rsi = t213;

    // 0x140dca484: sub rsi, r9
    rsi = t214;

    // 0x140dca48c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2792;

    // 0x140dca493: add rdi, rdx
    rdi = t215;

    // 0x140dca496: sub rdx, rcx
    rdx = t216;

    // 0x140dca499: add rdx, qword ptr [rbp - 0xd0]
    rdx = t217;

    // 0x140dca4a0: sub rdx, rsi
    rdx = v8824;

    // 0x140dca4ad: add rcx, rdx
    rcx = t218;

    // 0x140dca4b4: mov rdx, r8
    rdx = v8754;

    // 0x140dca4b7: add rdx, r9
    rdx = t219;

    // 0x140dca4ba: add rdx, rax
    rdx = v8856;

    // 0x140dca4bd: add rdx, rsi
    rdx = v8864;

    // 0x140dca4ca: add rax, rdx
    rax = t220;

    // 0x140dca4cd: add rax, rcx
    rax = v8882;

    // 0x140dca4ed: add rdi, qword ptr [rbp - 0x18]
    rdi = v8808;

    // 0x140dca4f1: add rdi, r13
    rdi = v8930;

    // 0x140dca4f4: add rdi, r15
    rdi = v8938;

    // 0x140dca4f7: add rdi, r14
    rdi = v8946;

    // 0x140dca4fa: add rdi, rbx
    rdi = v8954;

    // 0x140dca4fd: add rdi, qword ptr [rbp - 0x88]
    rdi = v8962;

    // 0x140dca50e: add rax, rdi
    rax = t221;

    // 0x140dca511: add rax, qword ptr [rbp - 0x30]
    rax = t222;

    // 0x140dca51c: pop rbp
    rbp = v2057;

    // 0x14048de83: mov rsp, r12
    rsp = v8538;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7239;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7437;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7566;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7640;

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
    r9 = v7776;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8006;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8309;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8346;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8530;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8594;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8682;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048de93: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t230;
    *(uint8_t*)0x7fff001fee76 = t231;
    *(uint8_t*)0x7fff001fee75 = t232;
    *(uint8_t*)0x7fff001fee74 = t233;
    *(uint8_t*)0x7fff001fee73 = t234;
    *(uint8_t*)0x7fff001fee72 = t235;
    *(uint8_t*)0x7fff001fee71 = t236;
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
    *(uint8_t*)0x7fff001fee97 = t237;
    *(uint8_t*)0x7fff001fee96 = t238;
    *(uint8_t*)0x7fff001fee95 = t239;
    *(uint8_t*)0x7fff001fee94 = t240;
    *(uint8_t*)0x7fff001fee93 = t241;
    *(uint8_t*)0x7fff001fee92 = t242;
    *(uint8_t*)0x7fff001fee91 = t243;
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
    *(uint8_t*)0x7fff001feecf = t244;
    *(uint8_t*)0x7fff001feece = t245;
    *(uint8_t*)0x7fff001feecd = t246;
    *(uint8_t*)0x7fff001feecc = t247;
    *(uint8_t*)0x7fff001feecb = t248;
    *(uint8_t*)0x7fff001feeca = t249;
    *(uint8_t*)0x7fff001feec9 = t250;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t265;
    *(uint8_t*)0x7fff001fef3e = t266;
    *(uint8_t*)0x7fff001fef3d = t267;
    *(uint8_t*)0x7fff001fef3c = t268;
    *(uint8_t*)0x7fff001fef3b = t269;
    *(uint8_t*)0x7fff001fef3a = t270;
    *(uint8_t*)0x7fff001fef39 = t271;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t272;
    *(uint8_t*)0x7fff001fef46 = t273;
    *(uint8_t*)0x7fff001fef45 = t274;
    *(uint8_t*)0x7fff001fef44 = t275;
    *(uint8_t*)0x7fff001fef43 = t276;
    *(uint8_t*)0x7fff001fef42 = t277;
    *(uint8_t*)0x7fff001fef41 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef97 = t286;
    *(uint8_t*)0x7fff001fef96 = t287;
    *(uint8_t*)0x7fff001fef95 = t288;
    *(uint8_t*)0x7fff001fef94 = t289;
    *(uint8_t*)0x7fff001fef93 = t290;
    *(uint8_t*)0x7fff001fef92 = t291;
    *(uint8_t*)0x7fff001fef91 = t292;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t293;
    *(uint8_t*)0x7fff001fef9e = t294;
    *(uint8_t*)0x7fff001fef9d = t295;
    *(uint8_t*)0x7fff001fef9c = t296;
    *(uint8_t*)0x7fff001fef9b = t297;
    *(uint8_t*)0x7fff001fef9a = t298;
    *(uint8_t*)0x7fff001fef99 = t299;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t300;
    *(uint8_t*)0x7fff001fefb6 = t301;
    *(uint8_t*)0x7fff001fefb5 = t302;
    *(uint8_t*)0x7fff001fefb4 = t303;
    *(uint8_t*)0x7fff001fefb3 = t304;
    *(uint8_t*)0x7fff001fefb2 = t305;
    *(uint8_t*)0x7fff001fefb1 = t306;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14048ef2e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14116d680: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14116d691: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140dc90f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140dc9108: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x140dc912e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xce7927ac4efb08ab;

    // 0x140dc9145: cmp r15, rax
    *(bytes<0>*)<sym> = 0xce7927ac4efb08ac;

    // 0x140dc914f: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2847;

    // 0x140dc915f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xef14f86ed738bb08;

    // 0x140dc9165: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x140dc9174: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x140dc9185: cmp r15, rax
    *(bytes<0>*)<sym> = 0xef14f86ed738bb07;

    // 0x140dc918c: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2924;

    // 0x140dc91bd: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2980;

    // 0x140dc91cd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5b9ce5efc7e3dd22;

    // 0x140dc91d3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3016;

    // 0x140dc9248: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t307;
    *(uint8_t*)0x7fff001fed9e = t308;
    *(uint8_t*)0x7fff001fed9d = t309;
    *(uint8_t*)0x7fff001fed9c = t310;
    *(uint8_t*)0x7fff001fed9b = t311;
    *(uint8_t*)0x7fff001fed9a = t312;
    *(uint8_t*)0x7fff001fed99 = t313;
    *(uint64_t*)0x7fff001fed98 = v3086;

    // 0x140dc927e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t314;
    *(uint8_t*)0x7fff001fed66 = t315;
    *(uint8_t*)0x7fff001fed65 = t316;
    *(uint8_t*)0x7fff001fed64 = t317;
    *(uint8_t*)0x7fff001fed63 = t318;
    *(uint8_t*)0x7fff001fed62 = t319;
    *(uint8_t*)0x7fff001fed61 = t320;
    *(uint64_t*)0x7fff001fed60 = v3142;

    // 0x140dc92b7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t321;
    *(uint8_t*)0x7fff001fee06 = t322;
    *(uint8_t*)0x7fff001fee05 = t323;
    *(uint8_t*)0x7fff001fee04 = t324;
    *(uint8_t*)0x7fff001fee03 = t325;
    *(uint8_t*)0x7fff001fee02 = t326;
    *(uint8_t*)0x7fff001fee01 = t327;
    *(uint64_t*)0x7fff001fee00 = v3275;

    // 0x140dc92cb: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0xe0;

    // 0x140dc92e3: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3342;

    // 0x140dc9359: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd775335829380e72;

    // 0x140dc935f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140dc938e: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v3466;

    // 0x140dc93a2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x51ee2c685d49eb0b;

    // 0x140dc93a8: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140dc93e4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xef736fa5d8cff8c2;

    // 0x140dc93f9: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t328;
    *(uint8_t*)0x7fff001fee06 = t329;
    *(uint8_t*)0x7fff001fee05 = t330;
    *(uint8_t*)0x7fff001fee04 = t331;
    *(uint8_t*)0x7fff001fee03 = t332;
    *(uint8_t*)0x7fff001fee02 = t333;
    *(uint8_t*)0x7fff001fee01 = t334;
    *(uint64_t*)0x7fff001fee00 = v3645;

    // 0x140dc9429: movzx esi, sil
    *(bytes<0>*)<sym> = t335;
    *(bytes<0>*)<sym> = t336;

    // 0x140dc9491: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t337;
    *(uint8_t*)0x7fff001fed96 = t338;
    *(uint8_t*)0x7fff001fed95 = t339;
    *(uint8_t*)0x7fff001fed94 = t340;
    *(uint8_t*)0x7fff001fed93 = t341;
    *(uint8_t*)0x7fff001fed92 = t342;
    *(uint8_t*)0x7fff001fed91 = t343;
    *(uint64_t*)0x7fff001fed90 = v3780;

    // 0x140dc94a5: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t344;
    *(uint8_t*)0x7fff001fec9e = t345;
    *(uint8_t*)0x7fff001fec9d = t346;
    *(uint8_t*)0x7fff001fec9c = t347;
    *(uint8_t*)0x7fff001fec9b = t348;
    *(uint8_t*)0x7fff001fec9a = t349;
    *(uint8_t*)0x7fff001fec99 = t350;
    *(uint64_t*)0x7fff001fec98 = v3801;

    // 0x140dc94b9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t351;
    *(uint8_t*)0x7fff001fed36 = t352;
    *(uint8_t*)0x7fff001fed35 = t353;
    *(uint8_t*)0x7fff001fed34 = t354;
    *(uint8_t*)0x7fff001fed33 = t355;
    *(uint8_t*)0x7fff001fed32 = t356;
    *(uint8_t*)0x7fff001fed31 = t357;
    *(uint64_t*)0x7fff001fed30 = v3822;

    // 0x140dc94cd: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t358;
    *(uint8_t*)0x7fff001feca6 = t359;
    *(uint8_t*)0x7fff001feca5 = t360;
    *(uint8_t*)0x7fff001feca4 = t361;
    *(uint8_t*)0x7fff001feca3 = t362;
    *(uint8_t*)0x7fff001feca2 = t363;
    *(uint8_t*)0x7fff001feca1 = t364;
    *(uint64_t*)0x7fff001feca0 = v3843;

    // 0x140dc94e1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t365;
    *(uint8_t*)0x7fff001fedbe = t366;
    *(uint8_t*)0x7fff001fedbd = t367;
    *(uint8_t*)0x7fff001fedbc = t368;
    *(uint8_t*)0x7fff001fedbb = t369;
    *(uint8_t*)0x7fff001fedba = t370;
    *(uint8_t*)0x7fff001fedb9 = t371;
    *(uint64_t*)0x7fff001fedb8 = v3864;

    // 0x140dc94f2: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t372;
    *(uint8_t*)0x7fff001fecc6 = t373;
    *(uint8_t*)0x7fff001fecc5 = t374;
    *(uint8_t*)0x7fff001fecc4 = t375;
    *(uint8_t*)0x7fff001fecc3 = t376;
    *(uint8_t*)0x7fff001fecc2 = t377;
    *(uint8_t*)0x7fff001fecc1 = t378;
    *(uint64_t*)0x7fff001fecc0 = v3885;

    // 0x140dc957f: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x2c;
    *(uint8_t*)0x7fff001fed8e = 0xe8;
    *(uint8_t*)0x7fff001fed8d = 0x91;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0xe7;
    *(uint8_t*)0x7fff001fed8a = 0x4d;
    *(uint8_t*)0x7fff001fed89 = 0x56;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x140dc95e4: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4156;

    // 0x140dc95f9: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v3355;

    // 0x140dc962d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4243;

    // 0x140dc9673: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4333;

    // 0x140dc968a: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4350;

    // 0x140dc96a1: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4367;

    // 0x140dc96b3: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4384;

    // 0x140dc96be: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4411;

    // 0x140dc96d4: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc96e7: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v4219;

    // 0x140dc9704: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v4512;

    // 0x140dc9721: cmp qword ptr [rbp - 0x20], r11
    *(bytes<0>*)<sym> = v4243;

    // 0x140dc9729: cmp r9, r11
    *(bytes<0>*)<sym> = v4435;

    // 0x140dc9750: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc9767: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xb9;
    *(uint8_t*)0x7fff001fed4e = 0x14;
    *(uint8_t*)0x7fff001fed4d = 0x61;
    *(uint8_t*)0x7fff001fed4c = 0x89;
    *(uint8_t*)0x7fff001fed4b = 0xb3;
    *(uint8_t*)0x7fff001fed4a = 0x63;
    *(uint8_t*)0x7fff001fed49 = 0xb;
    *(uint64_t*)0x7fff001fed48 = v4677;

    // 0x140dc979a: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t379;
    *(uint8_t*)0x7fff001fed46 = t380;
    *(uint8_t*)0x7fff001fed45 = t381;
    *(uint8_t*)0x7fff001fed44 = t382;
    *(uint8_t*)0x7fff001fed43 = t383;
    *(uint8_t*)0x7fff001fed42 = t384;
    *(uint8_t*)0x7fff001fed41 = t385;
    *(uint64_t*)0x7fff001fed40 = v4730;

    // 0x140dc97b3: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4181;

    // 0x140dc97c1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4781;

    // 0x140dc97f4: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4846;

    // 0x140dc9807: lea r12d, [rcx + r14]
    *(bytes<0>*)<sym> = t386;

    // 0x140dc982c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4930;

    // 0x140dc9837: and r10d, esi
    *(bytes<0>*)<sym> = t387;

    // 0x140dc983a: and r12d, esi
    *(bytes<0>*)<sym> = t387;

    // 0x140dc9840: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t388;
    *(uint8_t*)0x7fff001fed3e = t389;
    *(uint8_t*)0x7fff001fed3d = t390;
    *(uint8_t*)0x7fff001fed3c = t391;
    *(uint8_t*)0x7fff001fed3b = t392;
    *(uint8_t*)0x7fff001fed3a = t393;
    *(uint8_t*)0x7fff001fed39 = t394;
    *(uint64_t*)0x7fff001fed38 = v4873;

    // 0x140dc9857: add r15d, eax
    *(bytes<0>*)<sym> = t395;

    // 0x140dc985c: cmp ebx, r10d
    *(bytes<0>*)<sym> = t396;

    // 0x140dc9864: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc986a: mov dword ptr [rbp - 0xd8], ebx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140dc9870: add r15d, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x140dc9876: and r10d, esi
    *(bytes<0>*)<sym> = t398;

    // 0x140dc9882: and ebx, esi
    *(bytes<0>*)<sym> = t398;

    // 0x140dc9884: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = t399;
    *(uint8_t*)0x7fff001fed6a = t400;
    *(uint8_t*)0x7fff001fed69 = t401;
    *(uint32_t*)0x7fff001fed68 = v5095;

    // 0x140dc989a: cmp edx, r10d
    *(bytes<0>*)<sym> = t402;

    // 0x140dc98a1: add eax, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x140dc98a5: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t404;

    // 0x140dc98ad: and ebx, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x140dc98af: or ebx, esi
    *(bytes<0>*)<sym> = t406;

    // 0x140dc98bd: mov edx, esi
    *(bytes<0>*)<sym> = t407;

    // 0x140dc98e6: cmp qword ptr [rbp - 0x60], rdi
    *(bytes<0>*)<sym> = v4781;

    // 0x140dc98f8: cmp r11, rdi
    *(bytes<0>*)<sym> = v4866;

    // 0x140dc991c: cmp dword ptr [rbp - 0xc8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc9935: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc9946: add r14d, r12d
    *(bytes<0>*)<sym> = t408;

    // 0x140dc994c: add r14d, ebx
    *(bytes<0>*)<sym> = t409;

    // 0x140dc9970: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t410;
    *(uint8_t*)0x7fff001fecfe = t411;
    *(uint8_t*)0x7fff001fecfd = t412;
    *(uint8_t*)0x7fff001fecfc = t413;
    *(uint8_t*)0x7fff001fecfb = t414;
    *(uint8_t*)0x7fff001fecfa = t415;
    *(uint8_t*)0x7fff001fecf9 = t416;
    *(uint64_t*)0x7fff001fecf8 = v5486;

    // 0x140dc9a25: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t417;
    *(uint8_t*)0x7fff001fed5e = t418;
    *(uint8_t*)0x7fff001fed5d = t419;
    *(uint8_t*)0x7fff001fed5c = t420;
    *(uint8_t*)0x7fff001fed5b = t421;
    *(uint8_t*)0x7fff001fed5a = t422;
    *(uint8_t*)0x7fff001fed59 = t423;
    *(uint64_t*)0x7fff001fed58 = v5698;

    // 0x140dc9a4e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5749;

    // 0x140dc9a62: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t424;
    *(uint8_t*)0x7fff001fecde = t425;
    *(uint8_t*)0x7fff001fecdd = t426;
    *(uint8_t*)0x7fff001fecdc = t427;
    *(uint8_t*)0x7fff001fecdb = t428;
    *(uint8_t*)0x7fff001fecda = t429;
    *(uint8_t*)0x7fff001fecd9 = t430;
    *(uint64_t*)0x7fff001fecd8 = v5638;

    // 0x140dc9a9e: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5849;

    // 0x140dc9aae: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x75;
    *(uint8_t*)0x7fff001feda6 = 0xd3;
    *(uint8_t*)0x7fff001feda5 = 0xe2;
    *(uint8_t*)0x7fff001feda4 = 0x6a;
    *(uint8_t*)0x7fff001feda3 = 0xe3;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xba;
    *(uint64_t*)0x7fff001feda0 = v5876;

    // 0x140dc9abf: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5891;

    // 0x140dc9acb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t431;
    *(uint8_t*)0x7fff001fed16 = t432;
    *(uint8_t*)0x7fff001fed15 = t433;
    *(uint8_t*)0x7fff001fed14 = t434;
    *(uint8_t*)0x7fff001fed13 = t435;
    *(uint8_t*)0x7fff001fed12 = t436;
    *(uint8_t*)0x7fff001fed11 = t437;
    *(uint64_t*)0x7fff001fed10 = v5904;

    // 0x140dc9ad7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v5917;

    // 0x140dc9aeb: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t438;
    *(uint8_t*)0x7fff001fed06 = t439;
    *(uint8_t*)0x7fff001fed05 = t440;
    *(uint8_t*)0x7fff001fed04 = t441;
    *(uint8_t*)0x7fff001fed03 = t442;
    *(uint8_t*)0x7fff001fed02 = t443;
    *(uint8_t*)0x7fff001fed01 = t444;
    *(uint64_t*)0x7fff001fed00 = v5932;

    // 0x140dc9afa: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t445;
    *(uint8_t*)0x7fff001fee16 = t446;
    *(uint8_t*)0x7fff001fee15 = t447;
    *(uint8_t*)0x7fff001fee14 = t448;
    *(uint8_t*)0x7fff001fee13 = t449;
    *(uint8_t*)0x7fff001fee12 = t450;
    *(uint8_t*)0x7fff001fee11 = t451;
    *(uint64_t*)0x7fff001fee10 = v5945;

    // 0x140dc9b06: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t452;
    *(uint8_t*)0x7fff001fece6 = t453;
    *(uint8_t*)0x7fff001fece5 = t454;
    *(uint8_t*)0x7fff001fece4 = t455;
    *(uint8_t*)0x7fff001fece3 = t456;
    *(uint8_t*)0x7fff001fece2 = t457;
    *(uint8_t*)0x7fff001fece1 = t458;
    *(uint64_t*)0x7fff001fece0 = v5958;

    // 0x140dc9b15: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5971;

    // 0x140dc9b24: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t459;
    *(uint8_t*)0x7fff001fecce = t460;
    *(uint8_t*)0x7fff001feccd = t461;
    *(uint8_t*)0x7fff001feccc = t462;
    *(uint8_t*)0x7fff001feccb = t463;
    *(uint8_t*)0x7fff001fecca = t464;
    *(uint8_t*)0x7fff001fecc9 = t465;
    *(uint64_t*)0x7fff001fecc8 = v5984;

    // 0x140dc9b33: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5997;

    // 0x140dc9b58: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6020;

    // 0x140dc9b8f: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0xb9;
    *(uint8_t*)0x7fff001ff00e = 0x14;
    *(uint8_t*)0x7fff001ff00d = 0x61;
    *(uint8_t*)0x7fff001ff00c = 0x89;
    *(uint8_t*)0x7fff001ff00b = 0xb3;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v5573;

    // 0x140dc9ba9: cmp r12, rcx
    *(bytes<0>*)<sym> = t466;

    // 0x140dc9baf: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6123;

    // 0x140dc9bbb: and eax, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x140dc9bbd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t468;
    *(uint8_t*)0x7fff001fede6 = t469;
    *(uint8_t*)0x7fff001fede5 = t470;
    *(uint8_t*)0x7fff001fede4 = t471;
    *(uint8_t*)0x7fff001fede3 = t472;
    *(uint8_t*)0x7fff001fede2 = t473;
    *(uint8_t*)0x7fff001fede1 = t474;
    *(uint64_t*)0x7fff001fede0 = v6141;

    // 0x140dc9c54: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x7f;
    *(uint8_t*)0x7fff001fed2e = 0x3b;
    *(uint8_t*)0x7fff001fed2d = 0x71;
    *(uint8_t*)0x7fff001fed2c = 0x23;
    *(uint8_t*)0x7fff001fed2b = 0x7c;
    *(uint8_t*)0x7fff001fed2a = 0xba;
    *(uint8_t*)0x7fff001fed29 = 0x13;
    *(uint64_t*)0x7fff001fed28 = v6312;

    // 0x140dc9c72: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xa4;
    *(uint8_t*)0x7fff001fed26 = 0x71;
    *(uint8_t*)0x7fff001fed25 = 0xdc;
    *(uint8_t*)0x7fff001fed24 = 0xb9;
    *(uint8_t*)0x7fff001fed23 = 0xc6;
    *(uint8_t*)0x7fff001fed22 = 0x9b;
    *(uint8_t*)0x7fff001fed21 = 0xe;
    *(uint64_t*)0x7fff001fed20 = v6352;

    // 0x140dc9c8c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6380;

    // 0x140dc9cb8: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6272;

    // 0x140dc9d20: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6561;

    // 0x140dc9d2e: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0xe3;
    *(uint8_t*)0x7fff001fecf6 = 0x65;
    *(uint8_t*)0x7fff001fecf5 = 0x8;
    *(uint8_t*)0x7fff001fecf4 = 0xbe;
    *(uint8_t*)0x7fff001fecf3 = 0x5f;
    *(uint8_t*)0x7fff001fecf2 = 0xc1;
    *(uint8_t*)0x7fff001fecf1 = 0xf;
    *(uint64_t*)0x7fff001fecf0 = v6590;

    // 0x140dc9d75: cmp qword ptr [rbp - 0x30], 0
    *(bytes<0>*)<sym> = v3645;

    // 0x140dc9dc3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t475;
    *(uint8_t*)0x7fff001fed66 = t476;
    *(uint8_t*)0x7fff001fed65 = t477;
    *(uint8_t*)0x7fff001fed64 = t478;
    *(uint8_t*)0x7fff001fed63 = t479;
    *(uint8_t*)0x7fff001fed62 = t480;
    *(uint8_t*)0x7fff001fed61 = t481;
    *(uint64_t*)0x7fff001fed60 = v6758;

    // 0x140dc9e17: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6700;

    // 0x140dc9e94: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t482;
    *(uint8_t*)0x7fff001fee06 = t483;
    *(uint8_t*)0x7fff001fee05 = t484;
    *(uint8_t*)0x7fff001fee04 = t485;
    *(uint8_t*)0x7fff001fee03 = t486;
    *(uint8_t*)0x7fff001fee02 = t487;
    *(uint8_t*)0x7fff001fee01 = t488;
    *(uint64_t*)0x7fff001fee00 = v7013;

    // 0x140dc9eb2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7050;

    // 0x140dc9edd: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7128;

    // 0x140dc9f11: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6931;

    // 0x140dc9f7d: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t489;
    *(uint8_t*)0x7fff001fee46 = t490;
    *(uint8_t*)0x7fff001fee45 = t491;
    *(uint8_t*)0x7fff001fee44 = t492;
    *(uint8_t*)0x7fff001fee43 = t493;
    *(uint8_t*)0x7fff001fee42 = t494;
    *(uint8_t*)0x7fff001fee41 = t495;
    *(uint64_t*)0x7fff001fee40 = v7335;

    // 0x140dc9f80: mov qword ptr [r11 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t496;
    *(uint8_t*)0x7fff001fee4e = t497;
    *(uint8_t*)0x7fff001fee4d = t498;
    *(uint8_t*)0x7fff001fee4c = t499;
    *(uint8_t*)0x7fff001fee4b = t500;
    *(uint8_t*)0x7fff001fee4a = t501;
    *(uint8_t*)0x7fff001fee49 = t502;
    *(uint64_t*)0x7fff001fee48 = v7239;

    // 0x140dc9f84: mov qword ptr [r11 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7270;

    // 0x140dc9f88: mov qword ptr [r11 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7257;

    // 0x140dc9fad: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7415;

    // 0x140dc9fb4: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t503;
    *(uint8_t*)0x7fff001fee76 = t504;
    *(uint8_t*)0x7fff001fee75 = t505;
    *(uint8_t*)0x7fff001fee74 = t506;
    *(uint8_t*)0x7fff001fee73 = t507;
    *(uint8_t*)0x7fff001fee72 = t508;
    *(uint8_t*)0x7fff001fee71 = t509;
    *(uint64_t*)0x7fff001fee70 = v7437;

    // 0x140dc9fe7: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7200;

    // 0x140dca008: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7544;

    // 0x140dca016: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t510;
    *(uint8_t*)0x7fff001fee8e = t511;
    *(uint8_t*)0x7fff001fee8d = t512;
    *(uint8_t*)0x7fff001fee8c = t513;
    *(uint8_t*)0x7fff001fee8b = t514;
    *(uint8_t*)0x7fff001fee8a = t515;
    *(uint8_t*)0x7fff001fee89 = t516;
    *(uint64_t*)0x7fff001fee88 = v7566;

    // 0x140dca059: mov qword ptr [r11 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t517;
    *(uint8_t*)0x7fff001fee96 = t518;
    *(uint8_t*)0x7fff001fee95 = t519;
    *(uint8_t*)0x7fff001fee94 = t520;
    *(uint8_t*)0x7fff001fee93 = t521;
    *(uint8_t*)0x7fff001fee92 = t522;
    *(uint8_t*)0x7fff001fee91 = t523;
    *(uint64_t*)0x7fff001fee90 = v7640;

    // 0x140dca087: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca095: cmp r10, rcx
    *(bytes<0>*)<sym> = v7683;

    // 0x140dca0b4: mov qword ptr [rax + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t524;
    *(uint8_t*)0x7fff001fef2e = t525;
    *(uint8_t*)0x7fff001fef2d = t526;
    *(uint8_t*)0x7fff001fef2c = t527;
    *(uint8_t*)0x7fff001fef2b = t528;
    *(uint8_t*)0x7fff001fef2a = t529;
    *(uint8_t*)0x7fff001fef29 = t530;
    *(uint64_t*)0x7fff001fef28 = v7776;

    // 0x140dca119: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7304;

    // 0x140dca16d: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t531;
    *(uint8_t*)0x7fff001fef36 = t532;
    *(uint8_t*)0x7fff001fef35 = t533;
    *(uint8_t*)0x7fff001fef34 = t534;
    *(uint8_t*)0x7fff001fef33 = t535;
    *(uint8_t*)0x7fff001fef32 = t536;
    *(uint8_t*)0x7fff001fef31 = t537;
    *(uint64_t*)0x7fff001fef30 = v8006;

    // 0x140dca1f1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8126;

    // 0x140dca265: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8251;

    // 0x140dca294: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t538;
    *(uint8_t*)0x7fff001fef3e = t539;
    *(uint8_t*)0x7fff001fef3d = t540;
    *(uint8_t*)0x7fff001fef3c = t541;
    *(uint8_t*)0x7fff001fef3b = t542;
    *(uint8_t*)0x7fff001fef3a = t543;
    *(uint8_t*)0x7fff001fef39 = t544;
    *(uint64_t*)0x7fff001fef38 = v8309;

    // 0x140dca2bb: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t545;
    *(uint8_t*)0x7fff001fef46 = t546;
    *(uint8_t*)0x7fff001fef45 = t547;
    *(uint8_t*)0x7fff001fef44 = t548;
    *(uint8_t*)0x7fff001fef43 = t549;
    *(uint8_t*)0x7fff001fef42 = t550;
    *(uint8_t*)0x7fff001fef41 = t551;
    *(uint64_t*)0x7fff001fef40 = v8346;

    // 0x140dca373: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
    *(uint64_t*)0x7fff001fef60 = v8530;

    // 0x140dca3b7: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t559;
    *(uint8_t*)0x7fff001fef9e = t560;
    *(uint8_t*)0x7fff001fef9d = t561;
    *(uint8_t*)0x7fff001fef9c = t562;
    *(uint8_t*)0x7fff001fef9b = t563;
    *(uint8_t*)0x7fff001fef9a = t564;
    *(uint8_t*)0x7fff001fef99 = t565;
    *(uint64_t*)0x7fff001fef98 = v8594;

    // 0x140dca3e5: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8636;

    // 0x140dca3ed: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8623;

    // 0x140dca40b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t566;
    *(uint8_t*)0x7fff001fefb6 = t567;
    *(uint8_t*)0x7fff001fefb5 = t568;
    *(uint8_t*)0x7fff001fefb4 = t569;
    *(uint8_t*)0x7fff001fefb3 = t570;
    *(uint8_t*)0x7fff001fefb2 = t571;
    *(uint8_t*)0x7fff001fefb1 = t572;
    *(uint64_t*)0x7fff001fefb0 = v8682;

    // 0x140dca439: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8724;

    // 0x140dca441: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8705;

    // 0x140dca4d0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t573;
    *(uint8_t*)0x7fff001fefde = t574;
    *(uint8_t*)0x7fff001fefdd = t575;
    *(uint8_t*)0x7fff001fefdc = t576;
    *(uint8_t*)0x7fff001fefdb = t577;
    *(uint8_t*)0x7fff001fefda = t578;
    *(uint8_t*)0x7fff001fefd9 = t579;
    *(uint64_t*)0x7fff001fefd8 = v8890;

    // 0x140dca4e5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8a;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x81;
    *(uint8_t*)0x7fff001fefe4 = 0xbb;
    *(uint8_t*)0x7fff001fefe3 = 0xfc;
    *(uint8_t*)0x7fff001fefe2 = 0xc4;
    *(uint8_t*)0x7fff001fefe1 = 0xe1;
    *(uint64_t*)0x7fff001fefe0 = v8911;

    // 0x14048de86: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x14048de8b;

    // 0x14048de93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x14048de97;

    // 0xb9146189b3630be7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t580;
    *(uint8_t*)0xb9146189b3630be7 = t580;

    // 0xb9146189b3630be9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t581;
    *(uint8_t*)0xb9146189b3630be7 = t581;

    // 0xb9146189b3630beb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t582;
    *(uint8_t*)0xb9146189b3630be7 = t582;

    // 0xb9146189b3630bed: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t583;
    *(uint8_t*)0xb9146189b3630be7 = t583;

    // 0xb9146189b3630bef: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t584;
    *(uint8_t*)0xb9146189b3630be7 = t584;

    // 0xb9146189b3630bf1: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t585;
    *(uint8_t*)0xb9146189b3630be7 = t585;

    // 0xb9146189b3630bf3: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t586;
    *(uint8_t*)0xb9146189b3630be7 = t586;

    // 0xb9146189b3630bf5: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t587;
    *(uint8_t*)0xb9146189b3630be7 = t587;

    // 0xb9146189b3630bf7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t588;
    *(uint8_t*)0xb9146189b3630be7 = t588;

    // 0xb9146189b3630bf9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t589;
    *(uint8_t*)0xb9146189b3630be7 = t589;

    // 0xb9146189b3630bfb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t590;
    *(uint8_t*)0xb9146189b3630be7 = t590;

    // 0xb9146189b3630bfd: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t591;
    *(uint8_t*)0xb9146189b3630be7 = t591;

    // 0xb9146189b3630bff: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t592;
    *(uint8_t*)0xb9146189b3630be7 = t592;

    // 0xb9146189b3630c01: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t593;
    *(uint8_t*)0xb9146189b3630be7 = t593;

    // 0xb9146189b3630c03: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t594;
    *(uint8_t*)0xb9146189b3630be7 = t594;

    // 0xb9146189b3630c05: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t595;
    *(uint8_t*)0xb9146189b3630be7 = t595;

    // 0xb9146189b3630c07: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t596;
    *(uint8_t*)0xb9146189b3630be7 = t596;

    // 0xb9146189b3630c09: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t597;
    *(uint8_t*)0xb9146189b3630be7 = t597;

    // 0xb9146189b3630c0b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t598;
    *(uint8_t*)0xb9146189b3630be7 = t598;

    // 0xb9146189b3630c0d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t599;
    *(uint8_t*)0xb9146189b3630be7 = t599;

    // 0xb9146189b3630c0f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t600;
    *(uint8_t*)0xb9146189b3630be7 = t600;

    // 0xb9146189b3630c11: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t601;
    *(uint8_t*)0xb9146189b3630be7 = t601;

    // 0xb9146189b3630c13: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t602;
    *(uint8_t*)0xb9146189b3630be7 = t602;

    // 0xb9146189b3630c15: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t603;
    *(uint8_t*)0xb9146189b3630be7 = t603;

    // 0xb9146189b3630c17: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t604;
    *(uint8_t*)0xb9146189b3630be7 = t604;

    // 0xb9146189b3630c19: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t605;
    *(uint8_t*)0xb9146189b3630be7 = t605;

    // 0xb9146189b3630c1b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t606;
    *(uint8_t*)0xb9146189b3630be7 = t606;

    // 0xb9146189b3630c1d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t607;
    *(uint8_t*)0xb9146189b3630be7 = t607;

    // 0xb9146189b3630c1f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t608;
    *(uint8_t*)0xb9146189b3630be7 = t608;

    // 0xb9146189b3630c21: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t609;
    *(uint8_t*)0xb9146189b3630be7 = t609;

    // 0xb9146189b3630c23: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t610;
    *(uint8_t*)0xb9146189b3630be7 = t610;

    // 0xb9146189b3630c25: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t611;
    *(uint8_t*)0xb9146189b3630be7 = t611;

    // 0xb9146189b3630c27: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t612;
    *(uint8_t*)0xb9146189b3630be7 = t612;

    // 0xb9146189b3630c29: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t613;
    *(uint8_t*)0xb9146189b3630be7 = t613;

    // 0xb9146189b3630c2b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t614;
    *(uint8_t*)0xb9146189b3630be7 = t614;

    // 0xb9146189b3630c2d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t615;
    *(uint8_t*)0xb9146189b3630be7 = t615;

    // 0xb9146189b3630c2f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t616;
    *(uint8_t*)0xb9146189b3630be7 = t616;

    // 0xb9146189b3630c31: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t617;
    *(uint8_t*)0xb9146189b3630be7 = t617;

    // 0xb9146189b3630c33: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t618;
    *(uint8_t*)0xb9146189b3630be7 = t618;

    // 0xb9146189b3630c35: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t619;
    *(uint8_t*)0xb9146189b3630be7 = t619;

    // 0xb9146189b3630c37: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t620;
    *(uint8_t*)0xb9146189b3630be7 = t620;

    // 0xb9146189b3630c39: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t621;
    *(uint8_t*)0xb9146189b3630be7 = t621;

    // 0xb9146189b3630c3b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t622;
    *(uint8_t*)0xb9146189b3630be7 = t622;
```
