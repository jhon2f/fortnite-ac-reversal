# Devirtualized pseudocode — chain driver_1403ca57d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ca57d` |
| seed | `0x40c4b7524805599f` |
| insns_emulated | `3696` |
| expected_insns | `1201` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1302` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1105 |
| raw mem_writes | 6328 |
| stmts after lifting | 2651 |
| constant-only writes before fold | 1357 |
| constant-only writes after fold  | 1357 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 762 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1304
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
   t39 = concat(extract<63:8>(v3197), (((v3713 == 0) ? 0x1 : 0x0) & 0x64))
   t40 = zext<?>(v3732)
   t41 = (v3733 | v3690)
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
   t84 = (v5486 - v5505)
   t85 = (v5529 ^ v5527)
   t86 = (v5533 * v5527)
   t87 = (v5544 >> 0x3c)
   t88 = (v5553 >> 0x20)
   t89 = (v5555 >> (zext<64>(extract<7:0>(v5546)) & 0x3f))
   t90 = (v5569 + v5515)
   t91 = (v5562 ^ v5540)
   t92 = (v5581 * v5527)
   t93 = (v5594 ^ v5592)
   t94 = (v5598 * v5592)
   t95 = (v5609 >> 0x3c)
   t96 = (v5618 >> 0x20)
   t97 = (v5620 >> (zext<64>(extract<7:0>(v5611)) & 0x3f))
   t98 = (v5636 ^ v5634)
   t99 = (v5640 * v5634)
  t100 = (v5651 >> 0x3c)
  t101 = (v5660 >> 0x20)
  t102 = (v5662 >> (zext<64>(extract<7:0>(v5653)) & 0x3f))
  t103 = (v5627 ^ v5605)
  t104 = (v5676 * v5592)
  t105 = (v5669 ^ v5647)
  t106 = (v5687 * v5634)
  t107 = (v5683 ^ v5588)
  t108 = (v5716 + v5698)
  t109 = (v5694 ^ v5588)
  t110 = (v5733 ^ v5726)
  t111 = concat(0x0, ((v5747 == 0) ? 0x1 : 0x0))
  t112 = (v5764 ^ v5762)
  t113 = (v5779 * v5762)
  t114 = (v5790 >> 0x3c)
  t115 = (v5799 >> 0x20)
  t116 = (v5801 >> (zext<64>(extract<7:0>(v5792)) & 0x3f))
  t117 = (v5808 ^ v5786)
  t118 = (v5815 * v5762)
  t119 = (v5822 ^ v5588)
  t120 = (v5833 ^ v5826)
  t121 = concat(0x0, ((v5847 == 0) ? 0x1 : 0x0))
  t122 = (v5842 | v5742)
  t123 = concat(0x0, ((v5874 == 1) ? 0x1 : 0x0))
  t124 = (v5766 ^ v6035)
  t125 = (v6037 * v6035)
  t126 = (v6048 >> 0x3c)
  t127 = (v6057 >> 0x20)
  t128 = (v6059 >> (zext<64>(extract<7:0>(v6050)) & 0x3f))
  t129 = (v6066 ^ v6044)
  t130 = (v6088 * v6035)
  t131 = (v6095 ^ v5588)
  t132 = concat(0x0, ((v6121 == 0) ? 0x1 : 0x0))
  t133 = concat(0x0, ((v6121 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v6140)
  t135 = (v5718 * v6141)
  t136 = (v6398 - v6370)
  t137 = (v6408 + v6370)
  t138 = (v6616 - v6608)
  t139 = (v6626 + v6618)
  t140 = (v6661 - v6640)
  t141 = concat(0x0, ((v6685 == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, (((v6685 == 1) ? 0x1 : 0x0) & 0x1))
  t143 = zext<?>(v6697)
  t144 = zext<?>(v6702)
  t145 = (v6712 ^ v6710)
  t146 = (v6714 * v6710)
  t147 = (v6725 >> 0x3c)
  t148 = (v6734 >> 0x20)
  t149 = (v6736 >> (zext<64>(extract<7:0>(v6727)) & 0x3f))
  t150 = (v6743 ^ v6721)
  t151 = (v6750 * v6710)
  t152 = (v6757 ^ v3142)
  t153 = (v6779 - v6640)
  t154 = (v6781 - v6673)
  t155 = (v6797 + v6789)
  t156 = (v6799 * v6703)
  t157 = (v6673 + v6876)
  t158 = (v6880 + v6640)
  t159 = (v6858 - v6640)
  t160 = (v6890 - v6673)
  t161 = (v6898 - v6876)
  t162 = (v6950 - v6882)
  t163 = (v6906 - v6962)
  t164 = (v6976 + v6968)
  t165 = (v6882 + v5876)
  t166 = (v6986 + v6962)
  t167 = (v7002 + v6994)
  t168 = (v5889 - v7035)
  t169 = (v7045 * v7037)
  t170 = (v7047 + v7035)
  t171 = -(v7099)
  t172 = (v7047 + v7109)
  t173 = (v7037 - v7113)
  t174 = (v7129 | v6677)
  t175 = (v7149 * v7131)
  t176 = (v5930 - v7099)
  t177 = (v7155 - v7151)
  t178 = (v7163 - v7109)
  t179 = (v7109 + v7099)
  t180 = (v7121 - v7151)
  t181 = (v7179 + v7151)
  t182 = (v7187 - v7205)
  t183 = (v7195 + v7205)
  t184 = (v7290 - v7288)
  t185 = (v7300 | v7402)
  t186 = (v7292 * v7418)
  t187 = (v7425 + v7288)
  t188 = (v7461 + v5945)
  t189 = (v7476 - v7468)
  t190 = (v7486 + v7478)
  t191 = (v7521 | v7402)
  t192 = (v7535 + v7468)
  t193 = (v7488 * v7547)
  t194 = (v7537 + v7565)
  t195 = (v7588 | v6123)
  t196 = (v7590 | v7597)
  t197 = (v7599 | v5749)
  t198 = (v7606 | v7409)
  t199 = (v7627 * v7620)
  t200 = (v7633 + v7629)
  t201 = (v7635 * v4730)
  t202 = (v7767 * v7418)
  t203 = (v7808 * v7816)
  t204 = (v7806 + v7818)
  t205 = -(v7822)
  t206 = (v7858 - v7854)
  t207 = (v7889 - v7854)
  t208 = (v7854 + v7874)
  t209 = (v7854 + v7818)
  t210 = (v7915 - v7907)
  t211 = (v7897 - v7874)
  t212 = (v7917 - v7874)
  t213 = (v7905 + v7822)
  t214 = (v7842 - v7905)
  t215 = (v7925 * v7953)
  t216 = (v7943 + v7955)
  t217 = (v7967 - v7955)
  t218 = (v7945 - v7955)
  t219 = (v7959 + v7985)
  t220 = (v7977 - v7985)
  t221 = (v8028 | v7597)
  t222 = (v8030 | v5749)
  t223 = (v8046 * v8048)
  t224 = (v8037 | v7852)
  t225 = (v8054 * v8048)
  t226 = (v8067 * v8065)
  t227 = (v8069 + v8050)
  t228 = (v8061 * v8044)
  t229 = (v8085 * v8048)
  t230 = (v8091 + v8081)
  t231 = (v8099 * v7131)
  t232 = (v8111 * v7816)
  t233 = (v8119 + v8115)
  t234 = (v8115 - v8129)
  t235 = (v8152 + v8144)
  t236 = (v8174 + v8166)
  t237 = (v8166 - v8184)
  t238 = (v8196 + v8188)
  t239 = (v8198 * v7953)
  t240 = (v8188 - v8206)
  t241 = (v8218 + v8210)
  t242 = (v8210 - v8230)
  t243 = (v8242 + v8234)
  t244 = (v8276 * v8278)
  t245 = (v8280 + v8081)
  t246 = (v8073 + v8107)
  t247 = (v8284 - v8107)
  t248 = (v8308 + v8292)
  t249 = (v8333 * v7620)
  t250 = (v8339 + v8335)
  t251 = (v8341 * v5945)
  t252 = (v8364 * v8113)
  t253 = (v8366 * v8372)
  t254 = (v8378 * v8374)
  t255 = (v8384 * v8374)
  t256 = (v8390 * v8372)
  t257 = (v8392 + v8386)
  t258 = (v8380 + v8372)
  t259 = (v8386 - v8404)
  t260 = (v8424 - v8372)
  t261 = (v8434 + v8426)
  t262 = (v8448 + v8426)
  t263 = (v8455 - v8463)
  t264 = (v8475 + v8467)
  t265 = (v8477 * v7953)
  t266 = (v8416 - v8463)
  t267 = (v8489 - v8485)
  t268 = (v8404 + v8408)
  t269 = (v8509 + v8463)
  t270 = (v8517 + v8485)
  t271 = (v8525 + v8505)
  t272 = (v8563 - v8556)
  t273 = (v8573 + v8565)
  t274 = (v8575 * v7547)
  t275 = (v8589 + v8583)
  t276 = (v8673 * v7418)
  t277 = (v8759 - v8757)
  t278 = (v8769 + v8761)
  t279 = (v8787 - v8783)
  t280 = (v8789 - v8785)
  t281 = (v8368 + v8809)
  t282 = (v8809 - v8783)
  t283 = (v8819 + v6761)
  t284 = (v8827 - v8805)
  t285 = (v8843 + v8835)
  t286 = (v8845 * v7953)
  t287 = (v8857 + v8785)
  t288 = (v8867 + v8805)
  t289 = (v8883 + v8875)
  t290 = (v8885 + v8853)
  t291 = (v8811 + v8129)
  t292 = (v8941 + v8184)
  t293 = (v8949 + v8206)
  t294 = (v8957 + v8230)
  t295 = (v8981 + v8973)
  t296 = (v8983 + v7016)
  t297 = extract<63:56>(v2048)
  t298 = extract<55:48>(v2048)
  t299 = extract<47:40>(v2048)
  t300 = extract<39:32>(v2048)
  t301 = extract<31:24>(v2048)
  t302 = extract<23:16>(v2048)
  t303 = extract<15:8>(v2048)
  t304 = extract<63:56>(v2050)
  t305 = extract<55:48>(v2050)
  t306 = extract<47:40>(v2050)
  t307 = extract<39:32>(v2050)
  t308 = extract<31:24>(v2050)
  t309 = extract<23:16>(v2050)
  t310 = extract<15:8>(v2050)
  t311 = extract<63:56>(v2054)
  t312 = extract<55:48>(v2054)
  t313 = extract<47:40>(v2054)
  t314 = extract<39:32>(v2054)
  t315 = extract<31:24>(v2054)
  t316 = extract<23:16>(v2054)
  t317 = extract<15:8>(v2054)
  t318 = extract<63:56>(v2058)
  t319 = extract<55:48>(v2058)
  t320 = extract<47:40>(v2058)
  t321 = extract<39:32>(v2058)
  t322 = extract<31:24>(v2058)
  t323 = extract<23:16>(v2058)
  t324 = extract<15:8>(v2058)
  t325 = extract<63:56>(v2056)
  t326 = extract<55:48>(v2056)
  t327 = extract<47:40>(v2056)
  t328 = extract<39:32>(v2056)
  t329 = extract<31:24>(v2056)
  t330 = extract<23:16>(v2056)
  t331 = extract<15:8>(v2056)
  t332 = extract<63:56>(v2051)
  t333 = extract<55:48>(v2051)
  t334 = extract<47:40>(v2051)
  t335 = extract<39:32>(v2051)
  t336 = extract<31:24>(v2051)
  t337 = extract<23:16>(v2051)
  t338 = extract<15:8>(v2051)
  t339 = extract<63:56>(v2053)
  t340 = extract<55:48>(v2053)
  t341 = extract<47:40>(v2053)
  t342 = extract<39:32>(v2053)
  t343 = extract<31:24>(v2053)
  t344 = extract<23:16>(v2053)
  t345 = extract<15:8>(v2053)
  t346 = extract<63:56>(v2055)
  t347 = extract<55:48>(v2055)
  t348 = extract<47:40>(v2055)
  t349 = extract<39:32>(v2055)
  t350 = extract<31:24>(v2055)
  t351 = extract<23:16>(v2055)
  t352 = extract<15:8>(v2055)
  t353 = extract<63:56>(v2057)
  t354 = extract<55:48>(v2057)
  t355 = extract<47:40>(v2057)
  t356 = extract<39:32>(v2057)
  t357 = extract<31:24>(v2057)
  t358 = extract<23:16>(v2057)
  t359 = extract<15:8>(v2057)
  t360 = extract<63:56>(v2403)
  t361 = extract<55:48>(v2403)
  t362 = extract<47:40>(v2403)
  t363 = extract<39:32>(v2403)
  t364 = extract<31:24>(v2403)
  t365 = extract<23:16>(v2403)
  t366 = extract<15:8>(v2403)
  t367 = extract<63:56>(v2059)
  t368 = extract<55:48>(v2059)
  t369 = extract<47:40>(v2059)
  t370 = extract<39:32>(v2059)
  t371 = extract<31:24>(v2059)
  t372 = extract<23:16>(v2059)
  t373 = extract<15:8>(v2059)
  t374 = extract<63:56>(v2049)
  t375 = extract<55:48>(v2049)
  t376 = extract<47:40>(v2049)
  t377 = extract<39:32>(v2049)
  t378 = extract<31:24>(v2049)
  t379 = extract<23:16>(v2049)
  t380 = extract<15:8>(v2049)
  t381 = extract<63:56>(v3086)
  t382 = extract<55:48>(v3086)
  t383 = extract<47:40>(v3086)
  t384 = extract<39:32>(v3086)
  t385 = extract<31:24>(v3086)
  t386 = extract<23:16>(v3086)
  t387 = extract<15:8>(v3086)
  t388 = extract<63:56>(v3142)
  t389 = extract<55:48>(v3142)
  t390 = extract<47:40>(v3142)
  t391 = extract<39:32>(v3142)
  t392 = extract<31:24>(v3142)
  t393 = extract<23:16>(v3142)
  t394 = extract<15:8>(v3142)
  t395 = extract<63:56>(v3275)
  t396 = extract<55:48>(v3275)
  t397 = extract<47:40>(v3275)
  t398 = extract<39:32>(v3275)
  t399 = extract<31:24>(v3275)
  t400 = extract<23:16>(v3275)
  t401 = extract<15:8>(v3275)
  t402 = extract<63:56>(v3645)
  t403 = extract<55:48>(v3645)
  t404 = extract<47:40>(v3645)
  t405 = extract<39:32>(v3645)
  t406 = extract<31:24>(v3645)
  t407 = extract<23:16>(v3645)
  t408 = extract<15:8>(v3645)
  t409 = (((v3713 == 0) ? 0x1 : 0x0) & 0x64)
  t410 = zext<?>(v3731)
  t411 = extract<63:56>(v3780)
  t412 = extract<55:48>(v3780)
  t413 = extract<47:40>(v3780)
  t414 = extract<39:32>(v3780)
  t415 = extract<31:24>(v3780)
  t416 = extract<23:16>(v3780)
  t417 = extract<15:8>(v3780)
  t418 = extract<63:56>(v3801)
  t419 = extract<55:48>(v3801)
  t420 = extract<47:40>(v3801)
  t421 = extract<39:32>(v3801)
  t422 = extract<31:24>(v3801)
  t423 = extract<23:16>(v3801)
  t424 = extract<15:8>(v3801)
  t425 = extract<63:56>(v3822)
  t426 = extract<55:48>(v3822)
  t427 = extract<47:40>(v3822)
  t428 = extract<39:32>(v3822)
  t429 = extract<31:24>(v3822)
  t430 = extract<23:16>(v3822)
  t431 = extract<15:8>(v3822)
  t432 = extract<63:56>(v3843)
  t433 = extract<55:48>(v3843)
  t434 = extract<47:40>(v3843)
  t435 = extract<39:32>(v3843)
  t436 = extract<31:24>(v3843)
  t437 = extract<23:16>(v3843)
  t438 = extract<15:8>(v3843)
  t439 = extract<63:56>(v3864)
  t440 = extract<55:48>(v3864)
  t441 = extract<47:40>(v3864)
  t442 = extract<39:32>(v3864)
  t443 = extract<31:24>(v3864)
  t444 = extract<23:16>(v3864)
  t445 = extract<15:8>(v3864)
  t446 = extract<63:56>(v3885)
  t447 = extract<55:48>(v3885)
  t448 = extract<47:40>(v3885)
  t449 = extract<39:32>(v3885)
  t450 = extract<31:24>(v3885)
  t451 = extract<23:16>(v3885)
  t452 = extract<15:8>(v3885)
  t453 = extract<63:56>(v4730)
  t454 = extract<55:48>(v4730)
  t455 = extract<47:40>(v4730)
  t456 = extract<39:32>(v4730)
  t457 = extract<31:24>(v4730)
  t458 = extract<23:16>(v4730)
  t459 = extract<15:8>(v4730)
  t460 = extract<31:0>(v4873)
  t461 = (v4877 & 0x3fffff)
  t462 = extract<63:56>(v4873)
  t463 = extract<55:48>(v4873)
  t464 = extract<47:40>(v4873)
  t465 = extract<39:32>(v4873)
  t466 = extract<31:24>(v4873)
  t467 = extract<23:16>(v4873)
  t468 = extract<15:8>(v4873)
  t469 = extract<31:0>(v4983)
  t470 = -(v4954)
  t471 = (v5008 + extract<31:0>(v5032))
  t472 = (v5058 & 0x3fffff)
  t473 = extract<31:24>(v5095)
  t474 = extract<23:16>(v5095)
  t475 = extract<15:8>(v5095)
  t476 = -(v5069)
  t477 = (extract<31:0>(v4983) + extract<31:0>(v5032))
  t478 = (v5150 & 0x3fffff)
  t479 = (extract<31:0>(v5173) & extract<31:0>(v5032))
  t480 = (v5175 | extract<31:0>(v5148))
  t481 = extract<31:0>(v5195)
  t482 = extract<31:0>(v5126)
  t483 = (v5426 + v5183)
  t484 = extract<63:56>(v5486)
  t485 = extract<55:48>(v5486)
  t486 = extract<47:40>(v5486)
  t487 = extract<39:32>(v5486)
  t488 = extract<31:24>(v5486)
  t489 = extract<23:16>(v5486)
  t490 = extract<15:8>(v5486)
  t491 = extract<63:56>(v5698)
  t492 = extract<55:48>(v5698)
  t493 = extract<47:40>(v5698)
  t494 = extract<39:32>(v5698)
  t495 = extract<31:24>(v5698)
  t496 = extract<23:16>(v5698)
  t497 = extract<15:8>(v5698)
  t498 = extract<63:56>(v5638)
  t499 = extract<55:48>(v5638)
  t500 = extract<47:40>(v5638)
  t501 = extract<39:32>(v5638)
  t502 = extract<31:24>(v5638)
  t503 = extract<23:16>(v5638)
  t504 = extract<15:8>(v5638)
  t505 = extract<63:56>(v5904)
  t506 = extract<55:48>(v5904)
  t507 = extract<47:40>(v5904)
  t508 = extract<39:32>(v5904)
  t509 = extract<31:24>(v5904)
  t510 = extract<23:16>(v5904)
  t511 = extract<15:8>(v5904)
  t512 = extract<63:56>(v5932)
  t513 = extract<55:48>(v5932)
  t514 = extract<47:40>(v5932)
  t515 = extract<39:32>(v5932)
  t516 = extract<31:24>(v5932)
  t517 = extract<23:16>(v5932)
  t518 = extract<15:8>(v5932)
  t519 = extract<63:56>(v5945)
  t520 = extract<55:48>(v5945)
  t521 = extract<47:40>(v5945)
  t522 = extract<39:32>(v5945)
  t523 = extract<31:24>(v5945)
  t524 = extract<23:16>(v5945)
  t525 = extract<15:8>(v5945)
  t526 = extract<63:56>(v5958)
  t527 = extract<55:48>(v5958)
  t528 = extract<47:40>(v5958)
  t529 = extract<39:32>(v5958)
  t530 = extract<31:24>(v5958)
  t531 = extract<23:16>(v5958)
  t532 = extract<15:8>(v5958)
  t533 = extract<63:56>(v5984)
  t534 = extract<55:48>(v5984)
  t535 = extract<47:40>(v5984)
  t536 = extract<39:32>(v5984)
  t537 = extract<31:24>(v5984)
  t538 = extract<23:16>(v5984)
  t539 = extract<15:8>(v5984)
  t540 = extract<63:56>(v5573)
  t541 = extract<55:48>(v5573)
  t542 = extract<47:40>(v5573)
  t543 = extract<39:32>(v5573)
  t544 = extract<31:24>(v5573)
  t545 = extract<23:16>(v5573)
  t546 = extract<15:8>(v5573)
  t547 = (v6099 - v6106)
  t548 = (extract<31:0>(v6138) & extract<31:0>(v6033))
  t549 = extract<63:56>(v6141)
  t550 = extract<55:48>(v6141)
  t551 = extract<47:40>(v6141)
  t552 = extract<39:32>(v6141)
  t553 = extract<31:24>(v6140)
  t554 = extract<23:16>(v6140)
  t555 = extract<15:8>(v6140)
  t556 = (((v6685 == 1) ? 0x1 : 0x0) & 0x1)
  t557 = zext<?>(v6696)
  t558 = (extract<31:0>(v6700) & v6697)
  t559 = extract<63:56>(v6761)
  t560 = extract<55:48>(v6761)
  t561 = extract<47:40>(v6761)
  t562 = extract<39:32>(v6761)
  t563 = extract<31:24>(v6761)
  t564 = extract<23:16>(v6761)
  t565 = extract<15:8>(v6761)
  t566 = extract<63:56>(v6703)
  t567 = extract<55:48>(v6703)
  t568 = extract<47:40>(v6703)
  t569 = extract<39:32>(v6703)
  t570 = extract<31:24>(v6702)
  t571 = extract<23:16>(v6702)
  t572 = extract<15:8>(v6702)
  t573 = extract<63:56>(v7016)
  t574 = extract<55:48>(v7016)
  t575 = extract<47:40>(v7016)
  t576 = extract<39:32>(v7016)
  t577 = extract<31:24>(v7016)
  t578 = extract<23:16>(v7016)
  t579 = extract<15:8>(v7016)
  t580 = extract<63:56>(v7131)
  t581 = extract<55:48>(v7131)
  t582 = extract<47:40>(v7131)
  t583 = extract<39:32>(v7131)
  t584 = extract<31:24>(v7131)
  t585 = extract<23:16>(v7131)
  t586 = extract<15:8>(v7131)
  t587 = extract<63:56>(v7338)
  t588 = extract<55:48>(v7338)
  t589 = extract<47:40>(v7338)
  t590 = extract<39:32>(v7338)
  t591 = extract<31:24>(v7338)
  t592 = extract<23:16>(v7338)
  t593 = extract<15:8>(v7338)
  t594 = extract<63:56>(v7242)
  t595 = extract<55:48>(v7242)
  t596 = extract<47:40>(v7242)
  t597 = extract<39:32>(v7242)
  t598 = extract<31:24>(v7242)
  t599 = extract<23:16>(v7242)
  t600 = extract<15:8>(v7242)
  t601 = extract<63:56>(v7418)
  t602 = extract<55:48>(v7418)
  t603 = extract<47:40>(v7418)
  t604 = extract<39:32>(v7418)
  t605 = extract<31:24>(v7418)
  t606 = extract<23:16>(v7418)
  t607 = extract<15:8>(v7418)
  t608 = extract<63:56>(v7440)
  t609 = extract<55:48>(v7440)
  t610 = extract<47:40>(v7440)
  t611 = extract<39:32>(v7440)
  t612 = extract<31:24>(v7440)
  t613 = extract<23:16>(v7440)
  t614 = extract<15:8>(v7440)
  t615 = extract<63:56>(v7547)
  t616 = extract<55:48>(v7547)
  t617 = extract<47:40>(v7547)
  t618 = extract<39:32>(v7547)
  t619 = extract<31:24>(v7547)
  t620 = extract<23:16>(v7547)
  t621 = extract<15:8>(v7547)
  t622 = extract<63:56>(v7569)
  t623 = extract<55:48>(v7569)
  t624 = extract<47:40>(v7569)
  t625 = extract<39:32>(v7569)
  t626 = extract<31:24>(v7569)
  t627 = extract<23:16>(v7569)
  t628 = extract<15:8>(v7569)
  t629 = extract<63:56>(v7643)
  t630 = extract<55:48>(v7643)
  t631 = extract<47:40>(v7643)
  t632 = extract<39:32>(v7643)
  t633 = extract<31:24>(v7643)
  t634 = extract<23:16>(v7643)
  t635 = extract<15:8>(v7643)
  t636 = extract<63:56>(v7779)
  t637 = extract<55:48>(v7779)
  t638 = extract<47:40>(v7779)
  t639 = extract<39:32>(v7779)
  t640 = extract<31:24>(v7779)
  t641 = extract<23:16>(v7779)
  t642 = extract<15:8>(v7779)
  t643 = extract<63:56>(v8009)
  t644 = extract<55:48>(v8009)
  t645 = extract<47:40>(v8009)
  t646 = extract<39:32>(v8009)
  t647 = extract<31:24>(v8009)
  t648 = extract<23:16>(v8009)
  t649 = extract<15:8>(v8009)
  t650 = extract<63:56>(v8129)
  t651 = extract<55:48>(v8129)
  t652 = extract<47:40>(v8129)
  t653 = extract<39:32>(v8129)
  t654 = extract<31:24>(v8129)
  t655 = extract<23:16>(v8129)
  t656 = extract<15:8>(v8129)
  t657 = extract<63:56>(v8312)
  t658 = extract<55:48>(v8312)
  t659 = extract<47:40>(v8312)
  t660 = extract<39:32>(v8312)
  t661 = extract<31:24>(v8312)
  t662 = extract<23:16>(v8312)
  t663 = extract<15:8>(v8312)
  t664 = extract<63:56>(v8349)
  t665 = extract<55:48>(v8349)
  t666 = extract<47:40>(v8349)
  t667 = extract<39:32>(v8349)
  t668 = extract<31:24>(v8349)
  t669 = extract<23:16>(v8349)
  t670 = extract<15:8>(v8349)
  t671 = extract<63:56>(v8533)
  t672 = extract<55:48>(v8533)
  t673 = extract<47:40>(v8533)
  t674 = extract<39:32>(v8533)
  t675 = extract<31:24>(v8533)
  t676 = extract<23:16>(v8533)
  t677 = extract<15:8>(v8533)
  t678 = extract<63:56>(v8597)
  t679 = extract<55:48>(v8597)
  t680 = extract<47:40>(v8597)
  t681 = extract<39:32>(v8597)
  t682 = extract<31:24>(v8597)
  t683 = extract<23:16>(v8597)
  t684 = extract<15:8>(v8597)
  t685 = extract<63:56>(v8685)
  t686 = extract<55:48>(v8685)
  t687 = extract<47:40>(v8685)
  t688 = extract<39:32>(v8685)
  t689 = extract<31:24>(v8685)
  t690 = extract<23:16>(v8685)
  t691 = extract<15:8>(v8685)
  t692 = extract<63:56>(v8893)
  t693 = extract<55:48>(v8893)
  t694 = extract<47:40>(v8893)
  t695 = extract<39:32>(v8893)
  t696 = extract<31:24>(v8893)
  t697 = extract<23:16>(v8893)
  t698 = extract<15:8>(v8893)
  t699 = extract<7:0>(v9057)
  t700 = (0x2 * extract<7:0>(v9057))
  t701 = (0x3 * extract<7:0>(v9057))
  t702 = (0x4 * extract<7:0>(v9057))
  t703 = (0x5 * extract<7:0>(v9057))
  t704 = (0x6 * extract<7:0>(v9057))
  t705 = (0x7 * extract<7:0>(v9057))
  t706 = (0x8 * extract<7:0>(v9057))
  t707 = (0x9 * extract<7:0>(v9057))
  t708 = (0xa * extract<7:0>(v9057))
  t709 = (0xb * extract<7:0>(v9057))
  t710 = (0xc * extract<7:0>(v9057))
  t711 = (0xd * extract<7:0>(v9057))
  t712 = (0xe * extract<7:0>(v9057))
  t713 = (0xf * extract<7:0>(v9057))
  t714 = (0x10 * extract<7:0>(v9057))
  t715 = (0x11 * extract<7:0>(v9057))
  t716 = (0x12 * extract<7:0>(v9057))
  t717 = (0x13 * extract<7:0>(v9057))
  t718 = (0x14 * extract<7:0>(v9057))
  t719 = (0x15 * extract<7:0>(v9057))
  t720 = (0x16 * extract<7:0>(v9057))
  t721 = (0x17 * extract<7:0>(v9057))
  t722 = (0x18 * extract<7:0>(v9057))
  t723 = (0x19 * extract<7:0>(v9057))
  t724 = (0x1a * extract<7:0>(v9057))
  t725 = (0x1b * extract<7:0>(v9057))
  t726 = (0x1c * extract<7:0>(v9057))
  t727 = (0x1d * extract<7:0>(v9057))
  t728 = (0x1e * extract<7:0>(v9057))
  t729 = (0x1f * extract<7:0>(v9057))
  t730 = (0x20 * extract<7:0>(v9057))
  t731 = (0x21 * extract<7:0>(v9057))
  t732 = (0x22 * extract<7:0>(v9057))
  t733 = (0x23 * extract<7:0>(v9057))
  t734 = (0x24 * extract<7:0>(v9057))
  t735 = (0x25 * extract<7:0>(v9057))
  t736 = (0x26 * extract<7:0>(v9057))
  t737 = (0x27 * extract<7:0>(v9057))
  t738 = (0x28 * extract<7:0>(v9057))
  t739 = (0x29 * extract<7:0>(v9057))
  t740 = (0x2a * extract<7:0>(v9057))
  t741 = (0x2b * extract<7:0>(v9057))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a4be4b: mov rax, qword ptr [r12]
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
    rsi = v2849;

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
    rsi = t38;

    // 0x140dc9426: and sil, bl
    rsi = t39;

    // 0x140dc9429: movzx esi, sil
    rsi = t40;

    // 0x140dc942d: or rsi, rcx
    rsi = t41;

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

    // 0x140dc9546: imul rsi, rax
    rsi = v3933;

    // 0x140dc955a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2847;

    // 0x140dc955e: imul r8, rdi
    r8 = v3988;

    // 0x140dc9596: imul r9, rax
    r9 = v4049;

    // 0x140dc95b0: imul rdx, rdi
    rdx = v4087;

    // 0x140dc95da: mov r14, r11
    r14 = v3688;

    // 0x140dc95dd: imul rsi, r11
    rsi = v4126;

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

    // 0x140dc96ba: imul r8, r14
    r8 = v4403;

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

    // 0x140dc9827: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4722;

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
    r11 = t84;

    // 0x140dc9981: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x140dc9985: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140dc9997: mov rsi, rcx
    rsi = v5525;

    // 0x140dc999a: mov rdi, rcx
    rdi = v5525;

    // 0x140dc999d: xor rsi, rdx
    rsi = t85;

    // 0x140dc99a0: imul rsi, rdx
    rsi = t86;

    // 0x140dc99a4: mov rcx, rsi
    rcx = v5540;

    // 0x140dc99a7: shr rcx, 0x3c
    rcx = t87;

    // 0x140dc99ab: mov r9, rsi
    r9 = v5540;

    // 0x140dc99ae: shr r9, 0x20
    r9 = t88;

    // 0x140dc99b2: shr r9, cl
    r9 = t89;

    // 0x140dc99b5: imul r11, qword ptr [rbp - 0x28]
    r11 = v5507;

    // 0x140dc99ba: add r11, rax
    r11 = t90;

    // 0x140dc99bd: xor r9, rsi
    r9 = t91;

    // 0x140dc99c0: imul r9, rdx
    r9 = t92;

    // 0x140dc99ce: mov rdx, rdi
    rdx = v5531;

    // 0x140dc99d1: mov r10, rdi
    r10 = v5531;

    // 0x140dc99d4: xor rdx, rax
    rdx = t93;

    // 0x140dc99d7: imul rdx, rax
    rdx = t94;

    // 0x140dc99db: mov rcx, rdx
    rcx = v5605;

    // 0x140dc99de: shr rcx, 0x3c
    rcx = t95;

    // 0x140dc99e2: mov rdi, rdx
    rdi = v5605;

    // 0x140dc99e5: shr rdi, 0x20
    rdi = t96;

    // 0x140dc99e9: shr rdi, cl
    rdi = t97;

    // 0x140dc99f6: mov r8, r10
    r8 = v5596;

    // 0x140dc99f9: mov rbx, r10
    rbx = v5596;

    // 0x140dc99fc: xor r8, rsi
    r8 = t98;

    // 0x140dc99ff: imul r8, rsi
    r8 = t99;

    // 0x140dc9a03: mov rcx, r8
    rcx = v5647;

    // 0x140dc9a06: shr rcx, 0x3c
    rcx = t100;

    // 0x140dc9a0a: mov r10, r8
    r10 = v5647;

    // 0x140dc9a0d: shr r10, 0x20
    r10 = t101;

    // 0x140dc9a11: shr r10, cl
    r10 = t102;

    // 0x140dc9a14: xor rdi, rdx
    rdi = t103;

    // 0x140dc9a17: imul rdi, rax
    rdi = t104;

    // 0x140dc9a1b: xor r10, r8
    r10 = t105;

    // 0x140dc9a1e: imul r10, rsi
    r10 = t106;

    // 0x140dc9a22: xor rdi, r9
    rdi = t107;

    // 0x140dc9a36: add r15, rdi
    r15 = t108;

    // 0x140dc9a39: xor r10, r9
    r10 = t109;

    // 0x140dc9a48: xor rax, r10
    rax = t110;

    // 0x140dc9a4b: setne cl
    rcx = t111;

    // 0x140dc9a5c: mov r8, rbx
    r8 = v5638;

    // 0x140dc9a5f: mov r14, rbx
    r14 = v5638;

    // 0x140dc9a69: xor r8, rsi
    r8 = t112;

    // 0x140dc9a6c: imul r8, rsi
    r8 = t113;

    // 0x140dc9a70: mov rcx, r8
    rcx = v5786;

    // 0x140dc9a73: shr rcx, 0x3c
    rcx = t114;

    // 0x140dc9a77: mov r10, r8
    r10 = v5786;

    // 0x140dc9a7a: shr r10, 0x20
    r10 = t115;

    // 0x140dc9a7e: shr r10, cl
    r10 = t116;

    // 0x140dc9a81: xor r10, r8
    r10 = t117;

    // 0x140dc9a84: imul r10, rsi
    r10 = t118;

    // 0x140dc9a88: xor r10, r9
    r10 = t119;

    // 0x140dc9a97: xor rcx, r10
    rcx = t120;

    // 0x140dc9a9a: setne sil
    rsi = t121;

    // 0x140dc9aa7: or rcx, rax
    rcx = t122;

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
    rbx = t123;

    // 0x140dc9b69: xor r14, r10
    r14 = t124;

    // 0x140dc9b6c: imul r14, r10
    r14 = t125;

    // 0x140dc9b70: mov rcx, r14
    rcx = v6044;

    // 0x140dc9b73: shr rcx, 0x3c
    rcx = t126;

    // 0x140dc9b77: mov r12, r14
    r12 = v6044;

    // 0x140dc9b7a: shr r12, 0x20
    r12 = t127;

    // 0x140dc9b7e: shr r12, cl
    r12 = t128;

    // 0x140dc9b8b: mov rax, qword ptr [rbp - 0x68]
    rax = v4156;

    // 0x140dc9b93: xor r12, r14
    r12 = t129;

    // 0x140dc9b96: imul r12, r10
    r12 = t130;

    // 0x140dc9b9a: xor r12, r9
    r12 = t131;

    // 0x140dc9bac: setne al
    rax = t132;

    // 0x140dc9bb8: sete al
    rax = t133;

    // 0x140dc9bbb: and eax, ebx
    rax = t134;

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
    r15 = t135;

    // 0x140dc9c7d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2805;

    // 0x140dc9c86: mov rax, qword ptr [rbp - 0x10]
    rax = v2879;

    // 0x140dc9c9a: sub rbx, r15
    rbx = t136;

    // 0x140dc9c9d: imul rbx, rcx
    rbx = v6400;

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
    rbx = t137;

    // 0x140dc9d38: mov rcx, r14
    rcx = v6590;

    // 0x140dc9d3b: sub rcx, rbx
    rcx = t138;

    // 0x140dc9d48: add rdx, rcx
    rdx = t139;

    // 0x140dc9d4f: add rdx, rbx
    rdx = v6608;

    // 0x140dc9d52: mov rax, qword ptr [rbp - 0x38]
    rax = v2847;

    // 0x140dc9d5b: mov r15, rsi
    r15 = v6374;

    // 0x140dc9d68: sub r10, rdx
    r10 = t140;

    // 0x140dc9d6e: imul r10, rcx
    r10 = v6663;

    // 0x140dc9d72: mov rsi, rcx
    rsi = v6671;

    // 0x140dc9d7a: sete cl
    rcx = t141;

    // 0x140dc9d7d: and cl, al
    rcx = t142;

    // 0x140dc9d7f: movzx ecx, cl
    rcx = t143;

    // 0x140dc9d82: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3342;

    // 0x140dc9d89: and r14d, ecx
    r14 = t144;

    // 0x140dc9d96: mov r12, qword ptr [rbp - 0x98]
    r12 = v3086;

    // 0x140dc9d9d: xor r12, rbx
    r12 = t145;

    // 0x140dc9da0: imul r12, rbx
    r12 = t146;

    // 0x140dc9da4: mov rcx, r12
    rcx = v6721;

    // 0x140dc9da7: shr rcx, 0x3c
    rcx = t147;

    // 0x140dc9dab: mov rax, r12
    rax = v6721;

    // 0x140dc9dae: shr rax, 0x20
    rax = t148;

    // 0x140dc9db2: shr rax, cl
    rax = t149;

    // 0x140dc9db5: xor rax, r12
    rax = t150;

    // 0x140dc9db8: imul rax, rbx
    rax = t151;

    // 0x140dc9dbc: xor rax, qword ptr [rbp - 0xd0]
    rax = t152;

    // 0x140dc9dca: mov rcx, rax
    rcx = v6761;

    // 0x140dc9dcd: sub rcx, rdx
    rcx = t153;

    // 0x140dc9dd0: sub rcx, r10
    rcx = t154;

    // 0x140dc9ddd: add rbx, rcx
    rbx = t155;

    // 0x140dc9dea: mov rax, qword ptr [rbp - 0x88]
    rax = v3355;

    // 0x140dc9df1: xor rax, r13
    rax = v6807;

    // 0x140dc9df8: mov rcx, rax
    rcx = v6818;

    // 0x140dc9dff: mov r12, rax
    r12 = v6818;

    // 0x140dc9e1e: imul rbx, r14
    rbx = t156;

    // 0x140dc9e22: lea rcx, [r10 + rbx]
    rcx = t157;

    // 0x140dc9e26: add rcx, rdx
    rcx = t158;

    // 0x140dc9e29: sub r12, rdx
    r12 = t159;

    // 0x140dc9e2c: sub r12, r10
    r12 = t160;

    // 0x140dc9e2f: sub r12, rbx
    r12 = t161;

    // 0x140dc9e42: mov rax, qword ptr [rbp - 0x28]
    rax = v3016;

    // 0x140dc9e49: mov r10, r15
    r10 = v6659;

    // 0x140dc9e59: sub rdx, rcx
    rdx = t162;

    // 0x140dc9e5f: imul rdx, rax
    rdx = v6952;

    // 0x140dc9e63: mov rbx, rax
    rbx = v6960;

    // 0x140dc9e66: sub r12, rdx
    r12 = t163;

    // 0x140dc9e73: add rax, r12
    rax = t164;

    // 0x140dc9e76: add rcx, qword ptr [rbp - 0x90]
    rcx = t165;

    // 0x140dc9e7d: add rcx, rdx
    rcx = t166;

    // 0x140dc9e8a: add rdx, rcx
    rdx = t167;

    // 0x140dc9e91: add rdx, rax
    rdx = v7004;

    // 0x140dc9e98: mov r15, qword ptr [rbp - 0x58]
    r15 = v5917;

    // 0x140dc9e9c: sub rdi, r15
    rdi = t168;

    // 0x140dc9e9f: mov rax, qword ptr [rbp - 0x50]
    rax = v6141;

    // 0x140dc9ea3: imul rax, rdi
    rax = t169;

    // 0x140dc9ea7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6561;

    // 0x140dc9eab: or rcx, qword ptr [rbp - 0x18]
    rcx = v6380;

    // 0x140dc9eaf: mov rdx, rcx
    rdx = v7053;

    // 0x140dc9ebf: mov r10, qword ptr [rbp - 0x60]
    r10 = v6272;

    // 0x140dc9ec6: lea rcx, [rax + r15]
    rcx = t170;

    // 0x140dc9eca: sub r10, rcx
    r10 = t171;

    // 0x140dc9ecd: imul r10, rdx
    r10 = v7101;

    // 0x140dc9ed1: add rax, r10
    rax = t172;

    // 0x140dc9ed4: sub rdi, rax
    rdi = t173;

    // 0x140dc9ed7: mov rdx, r14
    rdx = v6703;

    // 0x140dc9eda: or rdx, rsi
    rdx = t174;

    // 0x140dc9ee4: mov rax, rdi
    rax = v7121;

    // 0x140dc9ee7: imul rax, rdx
    rax = t175;

    // 0x140dc9eeb: sub r8, rcx
    r8 = t176;

    // 0x140dc9eee: sub r8, rax
    r8 = t177;

    // 0x140dc9ef1: sub r8, r10
    r8 = t178;

    // 0x140dc9ef4: add r10, rcx
    r10 = t179;

    // 0x140dc9ef7: sub rdi, rax
    rdi = t180;

    // 0x140dc9efa: add r10, rax
    r10 = t181;

    // 0x140dc9efd: mov r12, rbx
    r12 = v6966;

    // 0x140dc9f00: imul r8, rbx
    r8 = v7171;

    // 0x140dc9f04: sub rdi, r8
    rdi = t182;

    // 0x140dc9f07: add r10, r8
    r10 = t183;

    // 0x140dc9f0e: mov r15, r9
    r15 = v6934;

    // 0x140dc9f15: add r10, rdi
    r10 = v7217;

    // 0x140dc9f18: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3885;

    // 0x140dc9f1f: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5891;

    // 0x140dc9f2a: mov rax, qword ptr [rbp - 0x78]
    rax = v3864;

    // 0x140dc9f31: add rdx, rcx
    rdx = v7254;

    // 0x140dc9f34: add rdx, qword ptr [rbp - 0x148]
    rdx = v4333;

    // 0x140dc9f42: mov r8, qword ptr [rbp - 0x98]
    r8 = v3086;

    // 0x140dc9f49: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5904;

    // 0x140dc9f50: sub rcx, r8
    rcx = t184;

    // 0x140dc9f53: or rbx, rsi
    rbx = v6966;

    // 0x140dc9f56: mov r14, rsi
    r14 = v6677;

    // 0x140dc9f64: mov rsi, qword ptr [rbp - 0x178]
    rsi = v2924;

    // 0x140dc9f75: mov r11, qword ptr [rbp - 0x40]
    r11 = v2673;

    // 0x140dc9f79: mov r13, qword ptr [rbp - 0x30]
    r13 = v7016;

    // 0x140dc9f95: mov rax, qword ptr [rbp - 0xb0]
    rax = v6703;

    // 0x140dc9f9c: or rax, r15
    rax = v7400;

    // 0x140dc9f9f: or rbx, rax
    rbx = t185;

    // 0x140dc9fa6: or r15, rbx
    r15 = v7409;

    // 0x140dc9fa9: imul rcx, r15
    rcx = t186;

    // 0x140dc9fb1: add rcx, r8
    rcx = t187;

    // 0x140dc9fc9: add rdx, qword ptr [rbp - 0x20]
    rdx = t188;

    // 0x140dc9fcd: mov r8, qword ptr [rbp - 0x58]
    r8 = v5917;

    // 0x140dc9fd1: sub r8, rdx
    r8 = t189;

    // 0x140dc9fde: add rdi, r8
    rdi = t190;

    // 0x140dc9fe1: or r9, rsi
    r9 = v7320;

    // 0x140dc9fe4: or r9, r14
    r9 = v7307;

    // 0x140dc9ff1: or r9, rax
    r9 = t191;

    // 0x140dc9ffe: add rax, rdx
    rax = t192;

    // 0x140dca001: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6561;

    // 0x140dca005: or r9, rdx
    r9 = v7528;

    // 0x140dca00f: imul rdi, r9
    rdi = t193;

    // 0x140dca013: add rax, rdi
    rax = t194;

    // 0x140dca01a: mov r9, qword ptr [rbp - 0x18]
    r9 = v6380;

    // 0x140dca01e: or r9, qword ptr [rbp - 0x68]
    r9 = t195;

    // 0x140dca022: mov r13, qword ptr [rbp - 0x128]
    r13 = v5849;

    // 0x140dca029: or r9, r13
    r9 = t196;

    // 0x140dca02c: or r9, qword ptr [rbp - 0x70]
    r9 = t197;

    // 0x140dca030: or r9, rbx
    r9 = t198;

    // 0x140dca033: or r9, rdx
    r9 = v7613;

    // 0x140dca040: imul rcx, r9
    rcx = t199;

    // 0x140dca04e: add rdx, rcx
    rdx = t200;

    // 0x140dca051: imul rdx, qword ptr [rbp - 0xf0]
    rdx = t201;

    // 0x140dca05d: mov rax, r11
    rax = v7336;

    // 0x140dca060: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6272;

    // 0x140dca064: mov rcx, rsi
    rcx = v7660;

    // 0x140dca082: and r10, r11
    r10 = v7684;

    // 0x140dca08f: mov rcx, rsi
    rcx = v7660;

    // 0x140dca0a0: or rbx, rcx
    rbx = v7720;

    // 0x140dca0a3: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5932;

    // 0x140dca0aa: sub rcx, rbx
    rcx = v7765;

    // 0x140dca0ad: imul rcx, r15
    rcx = t202;

    // 0x140dca0b1: add rcx, rbx
    rcx = v7775;

    // 0x140dca0c5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3355;

    // 0x140dca0d0: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4677;

    // 0x140dca0da: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6141;

    // 0x140dca0de: imul rdx, rbx
    rdx = t203;

    // 0x140dca0e2: add rsi, rdx
    rsi = t204;

    // 0x140dca101: sub rcx, rsi
    rcx = t205;

    // 0x140dca104: mov rdi, rcx
    rdi = v7842;

    // 0x140dca107: mov r15, qword ptr [rbp - 0x28]
    r15 = v7053;

    // 0x140dca10b: imul rdi, r15
    rdi = v7850;

    // 0x140dca10f: sub r10, rsi
    r10 = t205;

    // 0x140dca112: sub r10, rdi
    r10 = t206;

    // 0x140dca115: imul r10, r14
    r10 = v7866;

    // 0x140dca11d: sub r8, rsi
    r8 = t205;

    // 0x140dca120: sub r8, rdi
    r8 = t207;

    // 0x140dca123: lea r11, [rdi + r10]
    r11 = t208;

    // 0x140dca127: add rdi, rdx
    rdi = t209;

    // 0x140dca12a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5486;

    // 0x140dca131: sub rdx, rdi
    rdx = t210;

    // 0x140dca134: sub r8, r10
    r8 = t211;

    // 0x140dca137: sub rdx, r10
    rdx = t212;

    // 0x140dca13a: mov rdi, rdx
    rdi = v7933;

    // 0x140dca13d: lea rdx, [r11 + rsi]
    rdx = t213;

    // 0x140dca141: sub rcx, r11
    rcx = t214;

    // 0x140dca144: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6703;

    // 0x140dca14b: imul r8, r11
    r8 = t215;

    // 0x140dca14f: add rdx, r8
    rdx = t216;

    // 0x140dca152: mov rsi, rdi
    rsi = v7941;

    // 0x140dca155: sub rsi, r8
    rsi = t217;

    // 0x140dca158: sub rcx, r8
    rcx = t218;

    // 0x140dca15b: imul rsi, r12
    rsi = v7969;

    // 0x140dca15f: add rdx, rsi
    rdx = t219;

    // 0x140dca162: sub rcx, rsi
    rcx = t220;

    // 0x140dca16a: add rcx, rdx
    rcx = v7989;

    // 0x140dca174: mov r10, qword ptr [rbp - 0x68]
    r10 = v6123;

    // 0x140dca178: or r10, r13
    r10 = t221;

    // 0x140dca17b: or r10, qword ptr [rbp - 0x70]
    r10 = t222;

    // 0x140dca18d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4873;

    // 0x140dca194: imul rdi, rsi
    rdi = t223;

    // 0x140dca198: or r10, r15
    r10 = t224;

    // 0x140dca19b: imul r10, rsi
    r10 = t225;

    // 0x140dca1a9: mov rdx, r10
    rdx = v8061;

    // 0x140dca1ac: imul rdx, r15
    rdx = t226;

    // 0x140dca1b0: add rdx, rdi
    rdx = t227;

    // 0x140dca1b3: imul r10, rcx
    r10 = t228;

    // 0x140dca1bb: imul rdi, rsi
    rdi = t229;

    // 0x140dca1bf: add rdi, qword ptr [rbp - 0x80]
    rdi = v8087;

    // 0x140dca1c3: add rdi, r10
    rdi = t230;

    // 0x140dca1c6: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t231;

    // 0x140dca1d8: mov r8, rbx
    r8 = v7816;

    // 0x140dca1db: imul r12, rbx
    r12 = t232;

    // 0x140dca1e9: add rcx, r12
    rcx = t233;

    // 0x140dca1ec: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8121;

    // 0x140dca1f5: sub r12, rcx
    r12 = t234;

    // 0x140dca202: add r13, r12
    r13 = t235;

    // 0x140dca20a: sub r12, r13
    r12 = v8144;

    // 0x140dca217: add r15, r12
    r15 = t236;

    // 0x140dca21a: imul r15, r14
    r15 = v8176;

    // 0x140dca21e: sub r12, r15
    r12 = t237;

    // 0x140dca22b: add r14, r12
    r14 = t238;

    // 0x140dca22e: imul r14, r11
    r14 = t239;

    // 0x140dca232: sub r12, r14
    r12 = t240;

    // 0x140dca23f: add rbx, r12
    rbx = t241;

    // 0x140dca242: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7203;

    // 0x140dca249: imul rbx, rcx
    rbx = v8220;

    // 0x140dca24d: sub r12, rbx
    r12 = t242;

    // 0x140dca25a: add rax, r12
    rax = t243;

    // 0x140dca25d: mov r12, qword ptr [rbp - 0x38]
    r12 = v6934;

    // 0x140dca26c: or r12, rcx
    r12 = v8228;

    // 0x140dca26f: mov rcx, rsi
    rcx = v8048;

    // 0x140dca27c: imul rcx, rsi
    rcx = t244;

    // 0x140dca280: add rcx, r10
    rcx = t245;

    // 0x140dca283: add rdx, rdi
    rdx = t246;

    // 0x140dca286: sub rcx, rdi
    rcx = t247;

    // 0x140dca289: imul rcx, r12
    rcx = v8300;

    // 0x140dca28d: add rcx, rdx
    rcx = t248;

    // 0x140dca290: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2673;

    // 0x140dca2a5: imul rdx, r9
    rdx = t249;

    // 0x140dca2b3: add rax, rdx
    rax = t250;

    // 0x140dca2b6: imul rax, qword ptr [rbp - 0x20]
    rax = t251;

    // 0x140dca2cc: mov rax, r8
    rax = v8113;

    // 0x140dca2cf: imul rdi, r8
    rdi = t252;

    // 0x140dca2d3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5958;

    // 0x140dca2da: imul rax, rcx
    rax = t253;

    // 0x140dca2e8: imul r8, rax
    r8 = t254;

    // 0x140dca2f6: imul r9, rax
    r9 = t255;

    // 0x140dca304: imul rax, rcx
    rax = t256;

    // 0x140dca308: add rax, r9
    rax = t257;

    // 0x140dca30b: imul rax, qword ptr [rbp - 0x28]
    rax = v8396;

    // 0x140dca310: add r8, rcx
    r8 = t258;

    // 0x140dca313: sub r9, rax
    r9 = t259;

    // 0x140dca316: mov rsi, r9
    rsi = v8416;

    // 0x140dca319: sub rsi, rcx
    rsi = t260;

    // 0x140dca326: add rdx, rsi
    rdx = t261;

    // 0x140dca333: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2805;

    // 0x140dca33d: add rcx, rsi
    rcx = t262;

    // 0x140dca340: imul rdx, qword ptr [rbp - 0x48]
    rdx = v8436;

    // 0x140dca345: sub rcx, rdx
    rcx = t263;

    // 0x140dca352: add rsi, rcx
    rsi = t264;

    // 0x140dca355: imul rsi, r11
    rsi = t265;

    // 0x140dca359: sub r9, rdx
    r9 = t266;

    // 0x140dca35c: sub r9, rsi
    r9 = t267;

    // 0x140dca35f: imul r9, r12
    r9 = v8497;

    // 0x140dca363: add rax, r8
    rax = t268;

    // 0x140dca366: add rax, rdx
    rax = t269;

    // 0x140dca369: add rax, rsi
    rax = t270;

    // 0x140dca36c: add rax, r9
    rax = t271;

    // 0x140dca36f: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x140dca388: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5638;

    // 0x140dca38f: sub rdx, rax
    rdx = t272;

    // 0x140dca39c: add rcx, rdx
    rcx = t273;

    // 0x140dca39f: imul rcx, qword ptr [rbp - 0x98]
    rcx = t274;

    // 0x140dca3b4: add rdx, rcx
    rdx = t275;

    // 0x140dca3bf: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3843;

    // 0x140dca3c6: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5971;

    // 0x140dca3d1: mov rax, qword ptr [rbp - 0x100]
    rax = v3822;

    // 0x140dca3db: add rdx, rcx
    rdx = v8620;

    // 0x140dca3de: add rdx, qword ptr [rbp - 0x180]
    rdx = v4350;

    // 0x140dca3f5: mov rax, qword ptr [rbp - 0x168]
    rax = v5984;

    // 0x140dca3fc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6020;

    // 0x140dca400: sub rax, rcx
    rax = v8669;

    // 0x140dca403: imul rax, qword ptr [rbp - 0x78]
    rax = t276;

    // 0x140dca408: add rax, rcx
    rax = v8681;

    // 0x140dca413: mov rax, qword ptr [rbp - 0xa0]
    rax = v3780;

    // 0x140dca41a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5997;

    // 0x140dca424: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3801;

    // 0x140dca42f: add rdx, rcx
    rdx = v8715;

    // 0x140dca432: add rdx, qword ptr [rbp - 0x188]
    rdx = v4367;

    // 0x140dca449: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5698;

    // 0x140dca450: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6590;

    // 0x140dca457: sub rcx, r8
    rcx = t277;

    // 0x140dca464: add rax, rcx
    rax = t278;

    // 0x140dca46c: lea rcx, [r8 + rax]
    rcx = v8757;

    // 0x140dca470: mov r9, qword ptr [rbp - 0x90]
    r9 = v5876;

    // 0x140dca481: sub rsi, rcx
    rsi = t279;

    // 0x140dca484: sub rsi, r9
    rsi = t280;

    // 0x140dca487: imul rsi, qword ptr [rbp - 0x48]
    rsi = v8797;

    // 0x140dca48c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2792;

    // 0x140dca493: add rdi, rdx
    rdi = t281;

    // 0x140dca496: sub rdx, rcx
    rdx = t282;

    // 0x140dca499: add rdx, qword ptr [rbp - 0xd0]
    rdx = t283;

    // 0x140dca4a0: sub rdx, rsi
    rdx = t284;

    // 0x140dca4ad: add rcx, rdx
    rcx = t285;

    // 0x140dca4b0: imul rcx, r11
    rcx = t286;

    // 0x140dca4b4: mov rdx, r8
    rdx = v8757;

    // 0x140dca4b7: add rdx, r9
    rdx = t287;

    // 0x140dca4ba: add rdx, rax
    rdx = v8859;

    // 0x140dca4bd: add rdx, rsi
    rdx = t288;

    // 0x140dca4ca: add rax, rdx
    rax = t289;

    // 0x140dca4cd: add rax, rcx
    rax = t290;

    // 0x140dca4ed: add rdi, qword ptr [rbp - 0x18]
    rdi = t291;

    // 0x140dca4f1: add rdi, r13
    rdi = v8933;

    // 0x140dca4f4: add rdi, r15
    rdi = t292;

    // 0x140dca4f7: add rdi, r14
    rdi = t293;

    // 0x140dca4fa: add rdi, rbx
    rdi = t294;

    // 0x140dca4fd: add rdi, qword ptr [rbp - 0x88]
    rdi = v8965;

    // 0x140dca50e: add rax, rdi
    rax = t295;

    // 0x140dca511: add rax, qword ptr [rbp - 0x30]
    rax = t296;

    // 0x140dca51c: pop rbp
    rbp = v2057;

    // 0x140498256: mov rsp, r12
    rsp = v8541;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7242;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7440;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7569;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7643;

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
    r9 = v7779;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8009;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8312;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8349;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8533;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8597;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8685;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140498266: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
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
    *(uint8_t*)0x7fff001fee77 = t304;
    *(uint8_t*)0x7fff001fee76 = t305;
    *(uint8_t*)0x7fff001fee75 = t306;
    *(uint8_t*)0x7fff001fee74 = t307;
    *(uint8_t*)0x7fff001fee73 = t308;
    *(uint8_t*)0x7fff001fee72 = t309;
    *(uint8_t*)0x7fff001fee71 = t310;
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
    *(uint8_t*)0x7fff001fee97 = t311;
    *(uint8_t*)0x7fff001fee96 = t312;
    *(uint8_t*)0x7fff001fee95 = t313;
    *(uint8_t*)0x7fff001fee94 = t314;
    *(uint8_t*)0x7fff001fee93 = t315;
    *(uint8_t*)0x7fff001fee92 = t316;
    *(uint8_t*)0x7fff001fee91 = t317;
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
    *(uint8_t*)0x7fff001feecf = t318;
    *(uint8_t*)0x7fff001feece = t319;
    *(uint8_t*)0x7fff001feecd = t320;
    *(uint8_t*)0x7fff001feecc = t321;
    *(uint8_t*)0x7fff001feecb = t322;
    *(uint8_t*)0x7fff001feeca = t323;
    *(uint8_t*)0x7fff001feec9 = t324;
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
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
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
    *(uint8_t*)0x7fff001fef2f = t332;
    *(uint8_t*)0x7fff001fef2e = t333;
    *(uint8_t*)0x7fff001fef2d = t334;
    *(uint8_t*)0x7fff001fef2c = t335;
    *(uint8_t*)0x7fff001fef2b = t336;
    *(uint8_t*)0x7fff001fef2a = t337;
    *(uint8_t*)0x7fff001fef29 = t338;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t339;
    *(uint8_t*)0x7fff001fef3e = t340;
    *(uint8_t*)0x7fff001fef3d = t341;
    *(uint8_t*)0x7fff001fef3c = t342;
    *(uint8_t*)0x7fff001fef3b = t343;
    *(uint8_t*)0x7fff001fef3a = t344;
    *(uint8_t*)0x7fff001fef39 = t345;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t346;
    *(uint8_t*)0x7fff001fef46 = t347;
    *(uint8_t*)0x7fff001fef45 = t348;
    *(uint8_t*)0x7fff001fef44 = t349;
    *(uint8_t*)0x7fff001fef43 = t350;
    *(uint8_t*)0x7fff001fef42 = t351;
    *(uint8_t*)0x7fff001fef41 = t352;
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
    *(uint8_t*)0x7fff001fef67 = t353;
    *(uint8_t*)0x7fff001fef66 = t354;
    *(uint8_t*)0x7fff001fef65 = t355;
    *(uint8_t*)0x7fff001fef64 = t356;
    *(uint8_t*)0x7fff001fef63 = t357;
    *(uint8_t*)0x7fff001fef62 = t358;
    *(uint8_t*)0x7fff001fef61 = t359;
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
    *(uint8_t*)0x7fff001fef97 = t360;
    *(uint8_t*)0x7fff001fef96 = t361;
    *(uint8_t*)0x7fff001fef95 = t362;
    *(uint8_t*)0x7fff001fef94 = t363;
    *(uint8_t*)0x7fff001fef93 = t364;
    *(uint8_t*)0x7fff001fef92 = t365;
    *(uint8_t*)0x7fff001fef91 = t366;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t367;
    *(uint8_t*)0x7fff001fef9e = t368;
    *(uint8_t*)0x7fff001fef9d = t369;
    *(uint8_t*)0x7fff001fef9c = t370;
    *(uint8_t*)0x7fff001fef9b = t371;
    *(uint8_t*)0x7fff001fef9a = t372;
    *(uint8_t*)0x7fff001fef99 = t373;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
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

    // 0x1403ca594: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a4be5c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a4be6d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140dc90f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t353;
    *(uint8_t*)0x7fff001fee36 = t354;
    *(uint8_t*)0x7fff001fee35 = t355;
    *(uint8_t*)0x7fff001fee34 = t356;
    *(uint8_t*)0x7fff001fee33 = t357;
    *(uint8_t*)0x7fff001fee32 = t358;
    *(uint8_t*)0x7fff001fee31 = t359;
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
    *(bytes<0>*)<sym> = 0x8af316d9f549392f;

    // 0x140dc9145: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8af316d9f5493930;

    // 0x140dc914f: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2847;

    // 0x140dc915f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xab8ee79c7d86eb8c;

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
    *(bytes<0>*)<sym> = 0xab8ee79c7d86eb8b;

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
    *(bytes<0>*)<sym> = 0x1816d51d6e320da6;

    // 0x140dc91d3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3016;

    // 0x140dc9248: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t381;
    *(uint8_t*)0x7fff001fed9e = t382;
    *(uint8_t*)0x7fff001fed9d = t383;
    *(uint8_t*)0x7fff001fed9c = t384;
    *(uint8_t*)0x7fff001fed9b = t385;
    *(uint8_t*)0x7fff001fed9a = t386;
    *(uint8_t*)0x7fff001fed99 = t387;
    *(uint64_t*)0x7fff001fed98 = v3086;

    // 0x140dc927e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t388;
    *(uint8_t*)0x7fff001fed66 = t389;
    *(uint8_t*)0x7fff001fed65 = t390;
    *(uint8_t*)0x7fff001fed64 = t391;
    *(uint8_t*)0x7fff001fed63 = t392;
    *(uint8_t*)0x7fff001fed62 = t393;
    *(uint8_t*)0x7fff001fed61 = t394;
    *(uint64_t*)0x7fff001fed60 = v3142;

    // 0x140dc92b7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t395;
    *(uint8_t*)0x7fff001fee06 = t396;
    *(uint8_t*)0x7fff001fee05 = t397;
    *(uint8_t*)0x7fff001fee04 = t398;
    *(uint8_t*)0x7fff001fee03 = t399;
    *(uint8_t*)0x7fff001fee02 = t400;
    *(uint8_t*)0x7fff001fee01 = t401;
    *(uint64_t*)0x7fff001fee00 = v3275;

    // 0x140dc92cb: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x64;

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
    *(uint8_t*)0x7fff001fee07 = t402;
    *(uint8_t*)0x7fff001fee06 = t403;
    *(uint8_t*)0x7fff001fee05 = t404;
    *(uint8_t*)0x7fff001fee04 = t405;
    *(uint8_t*)0x7fff001fee03 = t406;
    *(uint8_t*)0x7fff001fee02 = t407;
    *(uint8_t*)0x7fff001fee01 = t408;
    *(uint64_t*)0x7fff001fee00 = v3645;

    // 0x140dc9429: movzx esi, sil
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x140dc9491: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t411;
    *(uint8_t*)0x7fff001fed96 = t412;
    *(uint8_t*)0x7fff001fed95 = t413;
    *(uint8_t*)0x7fff001fed94 = t414;
    *(uint8_t*)0x7fff001fed93 = t415;
    *(uint8_t*)0x7fff001fed92 = t416;
    *(uint8_t*)0x7fff001fed91 = t417;
    *(uint64_t*)0x7fff001fed90 = v3780;

    // 0x140dc94a5: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t418;
    *(uint8_t*)0x7fff001fec9e = t419;
    *(uint8_t*)0x7fff001fec9d = t420;
    *(uint8_t*)0x7fff001fec9c = t421;
    *(uint8_t*)0x7fff001fec9b = t422;
    *(uint8_t*)0x7fff001fec9a = t423;
    *(uint8_t*)0x7fff001fec99 = t424;
    *(uint64_t*)0x7fff001fec98 = v3801;

    // 0x140dc94b9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t425;
    *(uint8_t*)0x7fff001fed36 = t426;
    *(uint8_t*)0x7fff001fed35 = t427;
    *(uint8_t*)0x7fff001fed34 = t428;
    *(uint8_t*)0x7fff001fed33 = t429;
    *(uint8_t*)0x7fff001fed32 = t430;
    *(uint8_t*)0x7fff001fed31 = t431;
    *(uint64_t*)0x7fff001fed30 = v3822;

    // 0x140dc94cd: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t432;
    *(uint8_t*)0x7fff001feca6 = t433;
    *(uint8_t*)0x7fff001feca5 = t434;
    *(uint8_t*)0x7fff001feca4 = t435;
    *(uint8_t*)0x7fff001feca3 = t436;
    *(uint8_t*)0x7fff001feca2 = t437;
    *(uint8_t*)0x7fff001feca1 = t438;
    *(uint64_t*)0x7fff001feca0 = v3843;

    // 0x140dc94e1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t439;
    *(uint8_t*)0x7fff001fedbe = t440;
    *(uint8_t*)0x7fff001fedbd = t441;
    *(uint8_t*)0x7fff001fedbc = t442;
    *(uint8_t*)0x7fff001fedbb = t443;
    *(uint8_t*)0x7fff001fedba = t444;
    *(uint8_t*)0x7fff001fedb9 = t445;
    *(uint64_t*)0x7fff001fedb8 = v3864;

    // 0x140dc94f2: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t446;
    *(uint8_t*)0x7fff001fecc6 = t447;
    *(uint8_t*)0x7fff001fecc5 = t448;
    *(uint8_t*)0x7fff001fecc4 = t449;
    *(uint8_t*)0x7fff001fecc3 = t450;
    *(uint8_t*)0x7fff001fecc2 = t451;
    *(uint8_t*)0x7fff001fecc1 = t452;
    *(uint64_t*)0x7fff001fecc0 = v3885;

    // 0x140dc957f: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xe9;
    *(uint8_t*)0x7fff001fed8e = 0x62;
    *(uint8_t*)0x7fff001fed8d = 0x80;
    *(uint8_t*)0x7fff001fed8c = 0x2f;
    *(uint8_t*)0x7fff001fed8b = 0x8d;
    *(uint8_t*)0x7fff001fed8a = 0x9b;
    *(uint8_t*)0x7fff001fed89 = 0x87;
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
    *(uint8_t*)0x7fff001fed47 = t453;
    *(uint8_t*)0x7fff001fed46 = t454;
    *(uint8_t*)0x7fff001fed45 = t455;
    *(uint8_t*)0x7fff001fed44 = t456;
    *(uint8_t*)0x7fff001fed43 = t457;
    *(uint8_t*)0x7fff001fed42 = t458;
    *(uint8_t*)0x7fff001fed41 = t459;
    *(uint64_t*)0x7fff001fed40 = v4730;

    // 0x140dc97b3: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4181;

    // 0x140dc97c1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4781;

    // 0x140dc97f4: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4846;

    // 0x140dc9807: lea r12d, [rcx + r14]
    *(bytes<0>*)<sym> = t460;

    // 0x140dc982c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4930;

    // 0x140dc9837: and r10d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x140dc983a: and r12d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x140dc9840: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t462;
    *(uint8_t*)0x7fff001fed3e = t463;
    *(uint8_t*)0x7fff001fed3d = t464;
    *(uint8_t*)0x7fff001fed3c = t465;
    *(uint8_t*)0x7fff001fed3b = t466;
    *(uint8_t*)0x7fff001fed3a = t467;
    *(uint8_t*)0x7fff001fed39 = t468;
    *(uint64_t*)0x7fff001fed38 = v4873;

    // 0x140dc9857: add r15d, eax
    *(bytes<0>*)<sym> = t469;

    // 0x140dc985c: cmp ebx, r10d
    *(bytes<0>*)<sym> = t470;

    // 0x140dc9864: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc986a: mov dword ptr [rbp - 0xd8], ebx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140dc9870: add r15d, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x140dc9876: and r10d, esi
    *(bytes<0>*)<sym> = t472;

    // 0x140dc9882: and ebx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x140dc9884: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = t473;
    *(uint8_t*)0x7fff001fed6a = t474;
    *(uint8_t*)0x7fff001fed69 = t475;
    *(uint32_t*)0x7fff001fed68 = v5095;

    // 0x140dc989a: cmp edx, r10d
    *(bytes<0>*)<sym> = t476;

    // 0x140dc98a1: add eax, ecx
    *(bytes<0>*)<sym> = t477;

    // 0x140dc98a5: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t478;

    // 0x140dc98ad: and ebx, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x140dc98af: or ebx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x140dc98bd: mov edx, esi
    *(bytes<0>*)<sym> = t481;

    // 0x140dc98e6: cmp qword ptr [rbp - 0x60], rdi
    *(bytes<0>*)<sym> = v4781;

    // 0x140dc98f8: cmp r11, rdi
    *(bytes<0>*)<sym> = v4866;

    // 0x140dc991c: cmp dword ptr [rbp - 0xc8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc9935: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc9946: add r14d, r12d
    *(bytes<0>*)<sym> = t482;

    // 0x140dc994c: add r14d, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x140dc9970: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t484;
    *(uint8_t*)0x7fff001fecfe = t485;
    *(uint8_t*)0x7fff001fecfd = t486;
    *(uint8_t*)0x7fff001fecfc = t487;
    *(uint8_t*)0x7fff001fecfb = t488;
    *(uint8_t*)0x7fff001fecfa = t489;
    *(uint8_t*)0x7fff001fecf9 = t490;
    *(uint64_t*)0x7fff001fecf8 = v5486;

    // 0x140dc9a25: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t491;
    *(uint8_t*)0x7fff001fed5e = t492;
    *(uint8_t*)0x7fff001fed5d = t493;
    *(uint8_t*)0x7fff001fed5c = t494;
    *(uint8_t*)0x7fff001fed5b = t495;
    *(uint8_t*)0x7fff001fed5a = t496;
    *(uint8_t*)0x7fff001fed59 = t497;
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
    *(uint8_t*)0x7fff001fecdf = t498;
    *(uint8_t*)0x7fff001fecde = t499;
    *(uint8_t*)0x7fff001fecdd = t500;
    *(uint8_t*)0x7fff001fecdc = t501;
    *(uint8_t*)0x7fff001fecdb = t502;
    *(uint8_t*)0x7fff001fecda = t503;
    *(uint8_t*)0x7fff001fecd9 = t504;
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
    *(uint8_t*)0x7fff001fed17 = t505;
    *(uint8_t*)0x7fff001fed16 = t506;
    *(uint8_t*)0x7fff001fed15 = t507;
    *(uint8_t*)0x7fff001fed14 = t508;
    *(uint8_t*)0x7fff001fed13 = t509;
    *(uint8_t*)0x7fff001fed12 = t510;
    *(uint8_t*)0x7fff001fed11 = t511;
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
    *(uint8_t*)0x7fff001fed07 = t512;
    *(uint8_t*)0x7fff001fed06 = t513;
    *(uint8_t*)0x7fff001fed05 = t514;
    *(uint8_t*)0x7fff001fed04 = t515;
    *(uint8_t*)0x7fff001fed03 = t516;
    *(uint8_t*)0x7fff001fed02 = t517;
    *(uint8_t*)0x7fff001fed01 = t518;
    *(uint64_t*)0x7fff001fed00 = v5932;

    // 0x140dc9afa: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t519;
    *(uint8_t*)0x7fff001fee16 = t520;
    *(uint8_t*)0x7fff001fee15 = t521;
    *(uint8_t*)0x7fff001fee14 = t522;
    *(uint8_t*)0x7fff001fee13 = t523;
    *(uint8_t*)0x7fff001fee12 = t524;
    *(uint8_t*)0x7fff001fee11 = t525;
    *(uint64_t*)0x7fff001fee10 = v5945;

    // 0x140dc9b06: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t526;
    *(uint8_t*)0x7fff001fece6 = t527;
    *(uint8_t*)0x7fff001fece5 = t528;
    *(uint8_t*)0x7fff001fece4 = t529;
    *(uint8_t*)0x7fff001fece3 = t530;
    *(uint8_t*)0x7fff001fece2 = t531;
    *(uint8_t*)0x7fff001fece1 = t532;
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
    *(uint8_t*)0x7fff001feccf = t533;
    *(uint8_t*)0x7fff001fecce = t534;
    *(uint8_t*)0x7fff001feccd = t535;
    *(uint8_t*)0x7fff001feccc = t536;
    *(uint8_t*)0x7fff001feccb = t537;
    *(uint8_t*)0x7fff001fecca = t538;
    *(uint8_t*)0x7fff001fecc9 = t539;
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
    *(uint8_t*)0x7fff001ff00f = t540;
    *(uint8_t*)0x7fff001ff00e = t541;
    *(uint8_t*)0x7fff001ff00d = t542;
    *(uint8_t*)0x7fff001ff00c = t543;
    *(uint8_t*)0x7fff001ff00b = t544;
    *(uint8_t*)0x7fff001ff00a = t545;
    *(uint8_t*)0x7fff001ff009 = t546;
    *(uint64_t*)0x7fff001ff008 = v5573;

    // 0x140dc9ba9: cmp r12, rcx
    *(bytes<0>*)<sym> = t547;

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
    *(bytes<0>*)<sym> = t548;

    // 0x140dc9bbd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t549;
    *(uint8_t*)0x7fff001fede6 = t550;
    *(uint8_t*)0x7fff001fede5 = t551;
    *(uint8_t*)0x7fff001fede4 = t552;
    *(uint8_t*)0x7fff001fede3 = t553;
    *(uint8_t*)0x7fff001fede2 = t554;
    *(uint8_t*)0x7fff001fede1 = t555;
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

    // 0x140dc9d7f: movzx ecx, cl
    *(bytes<0>*)<sym> = t556;
    *(bytes<0>*)<sym> = t557;

    // 0x140dc9d89: and r14d, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x140dc9dc3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t559;
    *(uint8_t*)0x7fff001fed66 = t560;
    *(uint8_t*)0x7fff001fed65 = t561;
    *(uint8_t*)0x7fff001fed64 = t562;
    *(uint8_t*)0x7fff001fed63 = t563;
    *(uint8_t*)0x7fff001fed62 = t564;
    *(uint8_t*)0x7fff001fed61 = t565;
    *(uint64_t*)0x7fff001fed60 = v6761;

    // 0x140dc9e17: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t566;
    *(uint8_t*)0x7fff001fed86 = t567;
    *(uint8_t*)0x7fff001fed85 = t568;
    *(uint8_t*)0x7fff001fed84 = t569;
    *(uint8_t*)0x7fff001fed83 = t570;
    *(uint8_t*)0x7fff001fed82 = t571;
    *(uint8_t*)0x7fff001fed81 = t572;
    *(uint64_t*)0x7fff001fed80 = v6703;

    // 0x140dc9e94: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t573;
    *(uint8_t*)0x7fff001fee06 = t574;
    *(uint8_t*)0x7fff001fee05 = t575;
    *(uint8_t*)0x7fff001fee04 = t576;
    *(uint8_t*)0x7fff001fee03 = t577;
    *(uint8_t*)0x7fff001fee02 = t578;
    *(uint8_t*)0x7fff001fee01 = t579;
    *(uint64_t*)0x7fff001fee00 = v7016;

    // 0x140dc9eb2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7053;

    // 0x140dc9edd: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t580;
    *(uint8_t*)0x7fff001fed76 = t581;
    *(uint8_t*)0x7fff001fed75 = t582;
    *(uint8_t*)0x7fff001fed74 = t583;
    *(uint8_t*)0x7fff001fed73 = t584;
    *(uint8_t*)0x7fff001fed72 = t585;
    *(uint8_t*)0x7fff001fed71 = t586;
    *(uint64_t*)0x7fff001fed70 = v7131;

    // 0x140dc9f11: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6934;

    // 0x140dc9f7d: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t587;
    *(uint8_t*)0x7fff001fee46 = t588;
    *(uint8_t*)0x7fff001fee45 = t589;
    *(uint8_t*)0x7fff001fee44 = t590;
    *(uint8_t*)0x7fff001fee43 = t591;
    *(uint8_t*)0x7fff001fee42 = t592;
    *(uint8_t*)0x7fff001fee41 = t593;
    *(uint64_t*)0x7fff001fee40 = v7338;

    // 0x140dc9f80: mov qword ptr [r11 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t594;
    *(uint8_t*)0x7fff001fee4e = t595;
    *(uint8_t*)0x7fff001fee4d = t596;
    *(uint8_t*)0x7fff001fee4c = t597;
    *(uint8_t*)0x7fff001fee4b = t598;
    *(uint8_t*)0x7fff001fee4a = t599;
    *(uint8_t*)0x7fff001fee49 = t600;
    *(uint64_t*)0x7fff001fee48 = v7242;

    // 0x140dc9f84: mov qword ptr [r11 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7273;

    // 0x140dc9f88: mov qword ptr [r11 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7260;

    // 0x140dc9fad: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t601;
    *(uint8_t*)0x7fff001fedbe = t602;
    *(uint8_t*)0x7fff001fedbd = t603;
    *(uint8_t*)0x7fff001fedbc = t604;
    *(uint8_t*)0x7fff001fedbb = t605;
    *(uint8_t*)0x7fff001fedba = t606;
    *(uint8_t*)0x7fff001fedb9 = t607;
    *(uint64_t*)0x7fff001fedb8 = v7418;

    // 0x140dc9fb4: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t608;
    *(uint8_t*)0x7fff001fee76 = t609;
    *(uint8_t*)0x7fff001fee75 = t610;
    *(uint8_t*)0x7fff001fee74 = t611;
    *(uint8_t*)0x7fff001fee73 = t612;
    *(uint8_t*)0x7fff001fee72 = t613;
    *(uint8_t*)0x7fff001fee71 = t614;
    *(uint64_t*)0x7fff001fee70 = v7440;

    // 0x140dc9fe7: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7203;

    // 0x140dca008: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t615;
    *(uint8_t*)0x7fff001fed9e = t616;
    *(uint8_t*)0x7fff001fed9d = t617;
    *(uint8_t*)0x7fff001fed9c = t618;
    *(uint8_t*)0x7fff001fed9b = t619;
    *(uint8_t*)0x7fff001fed9a = t620;
    *(uint8_t*)0x7fff001fed99 = t621;
    *(uint64_t*)0x7fff001fed98 = v7547;

    // 0x140dca016: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t622;
    *(uint8_t*)0x7fff001fee8e = t623;
    *(uint8_t*)0x7fff001fee8d = t624;
    *(uint8_t*)0x7fff001fee8c = t625;
    *(uint8_t*)0x7fff001fee8b = t626;
    *(uint8_t*)0x7fff001fee8a = t627;
    *(uint8_t*)0x7fff001fee89 = t628;
    *(uint64_t*)0x7fff001fee88 = v7569;

    // 0x140dca059: mov qword ptr [r11 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t629;
    *(uint8_t*)0x7fff001fee96 = t630;
    *(uint8_t*)0x7fff001fee95 = t631;
    *(uint8_t*)0x7fff001fee94 = t632;
    *(uint8_t*)0x7fff001fee93 = t633;
    *(uint8_t*)0x7fff001fee92 = t634;
    *(uint8_t*)0x7fff001fee91 = t635;
    *(uint64_t*)0x7fff001fee90 = v7643;

    // 0x140dca087: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca095: cmp r10, rcx
    *(bytes<0>*)<sym> = v7686;

    // 0x140dca0b4: mov qword ptr [rax + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t636;
    *(uint8_t*)0x7fff001fef2e = t637;
    *(uint8_t*)0x7fff001fef2d = t638;
    *(uint8_t*)0x7fff001fef2c = t639;
    *(uint8_t*)0x7fff001fef2b = t640;
    *(uint8_t*)0x7fff001fef2a = t641;
    *(uint8_t*)0x7fff001fef29 = t642;
    *(uint64_t*)0x7fff001fef28 = v7779;

    // 0x140dca119: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7307;

    // 0x140dca16d: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t643;
    *(uint8_t*)0x7fff001fef36 = t644;
    *(uint8_t*)0x7fff001fef35 = t645;
    *(uint8_t*)0x7fff001fef34 = t646;
    *(uint8_t*)0x7fff001fef33 = t647;
    *(uint8_t*)0x7fff001fef32 = t648;
    *(uint8_t*)0x7fff001fef31 = t649;
    *(uint64_t*)0x7fff001fef30 = v8009;

    // 0x140dca1f1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t650;
    *(uint8_t*)0x7fff001fee1e = t651;
    *(uint8_t*)0x7fff001fee1d = t652;
    *(uint8_t*)0x7fff001fee1c = t653;
    *(uint8_t*)0x7fff001fee1b = t654;
    *(uint8_t*)0x7fff001fee1a = t655;
    *(uint8_t*)0x7fff001fee19 = t656;
    *(uint64_t*)0x7fff001fee18 = v8129;

    // 0x140dca265: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8254;

    // 0x140dca294: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t657;
    *(uint8_t*)0x7fff001fef3e = t658;
    *(uint8_t*)0x7fff001fef3d = t659;
    *(uint8_t*)0x7fff001fef3c = t660;
    *(uint8_t*)0x7fff001fef3b = t661;
    *(uint8_t*)0x7fff001fef3a = t662;
    *(uint8_t*)0x7fff001fef39 = t663;
    *(uint64_t*)0x7fff001fef38 = v8312;

    // 0x140dca2bb: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t664;
    *(uint8_t*)0x7fff001fef46 = t665;
    *(uint8_t*)0x7fff001fef45 = t666;
    *(uint8_t*)0x7fff001fef44 = t667;
    *(uint8_t*)0x7fff001fef43 = t668;
    *(uint8_t*)0x7fff001fef42 = t669;
    *(uint8_t*)0x7fff001fef41 = t670;
    *(uint64_t*)0x7fff001fef40 = v8349;

    // 0x140dca373: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t671;
    *(uint8_t*)0x7fff001fef66 = t672;
    *(uint8_t*)0x7fff001fef65 = t673;
    *(uint8_t*)0x7fff001fef64 = t674;
    *(uint8_t*)0x7fff001fef63 = t675;
    *(uint8_t*)0x7fff001fef62 = t676;
    *(uint8_t*)0x7fff001fef61 = t677;
    *(uint64_t*)0x7fff001fef60 = v8533;

    // 0x140dca3b7: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t678;
    *(uint8_t*)0x7fff001fef9e = t679;
    *(uint8_t*)0x7fff001fef9d = t680;
    *(uint8_t*)0x7fff001fef9c = t681;
    *(uint8_t*)0x7fff001fef9b = t682;
    *(uint8_t*)0x7fff001fef9a = t683;
    *(uint8_t*)0x7fff001fef99 = t684;
    *(uint64_t*)0x7fff001fef98 = v8597;

    // 0x140dca3e5: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8639;

    // 0x140dca3ed: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8626;

    // 0x140dca40b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t685;
    *(uint8_t*)0x7fff001fefb6 = t686;
    *(uint8_t*)0x7fff001fefb5 = t687;
    *(uint8_t*)0x7fff001fefb4 = t688;
    *(uint8_t*)0x7fff001fefb3 = t689;
    *(uint8_t*)0x7fff001fefb2 = t690;
    *(uint8_t*)0x7fff001fefb1 = t691;
    *(uint64_t*)0x7fff001fefb0 = v8685;

    // 0x140dca439: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8727;

    // 0x140dca441: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8708;

    // 0x140dca4d0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t692;
    *(uint8_t*)0x7fff001fefde = t693;
    *(uint8_t*)0x7fff001fefdd = t694;
    *(uint8_t*)0x7fff001fefdc = t695;
    *(uint8_t*)0x7fff001fefdb = t696;
    *(uint8_t*)0x7fff001fefda = t697;
    *(uint8_t*)0x7fff001fefd9 = t698;
    *(uint64_t*)0x7fff001fefd8 = v8893;

    // 0x140dca4e5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8a;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x81;
    *(uint8_t*)0x7fff001fefe4 = 0xbb;
    *(uint8_t*)0x7fff001fefe3 = 0xfc;
    *(uint8_t*)0x7fff001fefe2 = 0xc4;
    *(uint8_t*)0x7fff001fefe1 = 0xe1;
    *(uint64_t*)0x7fff001fefe0 = v8914;

    // 0x140498259: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x14049825e;

    // 0x140498266: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x82;
    *(uint64_t*)0x7fff001feff8 = 0x14049826a;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;
```
