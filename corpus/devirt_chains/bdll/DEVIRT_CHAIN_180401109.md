# Devirtualized pseudocode — chain bdll_180401109

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180401109` |
| seed | `0x7e6c65db0cab69a3` |
| insns_emulated | `1600` |
| expected_insns | `798` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1803a8951)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803a8951` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1414 |
| raw mem_writes | 1864 |
| stmts after lifting | 3278 |
| constant-only writes before fold | 1871 |
| constant-only writes after fold  | 1871 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 1381 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xeac
   rcx = 0x17fffb669
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803a8951
```

## CSE common sub-expressions

```
    t1 = (v2999 ^ v2997)
    t2 = (v3001 * v2997)
    t3 = (v3012 >> 0x3c)
    t4 = (v3021 >> 0x20)
    t5 = (v3023 >> (zext<64>(extract<7:0>(v3014)) & 0x3f))
    t6 = (v3030 ^ v3008)
    t7 = (v3037 * v2997)
    t8 = (v3052 ^ v3050)
    t9 = (v3054 * v3050)
   t10 = (v3065 >> 0x3c)
   t11 = (v3074 >> 0x20)
   t12 = (v3076 >> (zext<64>(extract<7:0>(v3067)) & 0x3f))
   t13 = (v3083 ^ v3061)
   t14 = (v3099 ^ v3097)
   t15 = (v3101 * v3097)
   t16 = (v3112 >> 0x3c)
   t17 = (v3121 >> 0x20)
   t18 = (v3123 >> (zext<64>(extract<7:0>(v3114)) & 0x3f))
   t19 = (v3090 * v3050)
   t20 = (v3130 ^ v3108)
   t21 = (v3141 * v3097)
   t22 = (v3148 ^ v3137)
   t23 = (v3161 ^ v3159)
   t24 = (v3163 * v3159)
   t25 = (v3174 >> 0x3c)
   t26 = (v3183 >> 0x20)
   t27 = (v3185 >> (zext<64>(extract<7:0>(v3176)) & 0x3f))
   t28 = (v3199 ^ v3152)
   t29 = (v3192 ^ v3170)
   t30 = (v3208 * v3159)
   t31 = (v3215 ^ v3137)
   t32 = (v3226 ^ v3219)
   t33 = zext<?>(v3288)
   t34 = (v3048 ^ v3137)
   t35 = (v3322 + v3304)
   t36 = (v3228 | v3201)
   t37 = concat(0x0, ((v3344 == 1) ? 0x1 : 0x0))
   t38 = (v2805 ^ v3348)
   t39 = (v3350 * v3348)
   t40 = (v3361 >> 0x3c)
   t41 = (v3370 >> 0x20)
   t42 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t43 = (v3379 ^ v3357)
   t44 = (v3386 * v3348)
   t45 = (v3393 ^ v3137)
   t46 = concat(0x0, ((v3412 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3418)
   t48 = (v3324 * v3426)
   t49 = (v3672 - v3648)
   t50 = concat(extract<63:8>(v3426), 0x0)
   t51 = (v3682 + v3648)
   t52 = (v3857 - v3864)
   t53 = (v3880 + v3872)
   t54 = (v4108 - v3906)
   t55 = (v4314 - v3906)
   t56 = (v4343 + v4324)
   t57 = (v4584 - v4576)
   t58 = (v4867 - v3906)
   t59 = (v4917 + v4909)
   t60 = (v4576 + v4708)
   t61 = (v4943 + v4935)
   t62 = (v5351 | v3419)
   t63 = (v5423 - v5342)
   t64 = (v5425 * v5416)
   t65 = (v5433 + v5342)
   t66 = (v5555 * v5557)
   t67 = (v5557 - v5548)
   t68 = (v5393 * v5563)
   t69 = (v5548 + v5571)
   t70 = (v5587 - v5575)
   t71 = (v5602 + v5594)
   t72 = (v5563 - v5625)
   t73 = (v5559 - v5575)
   t74 = (v5710 * v5712)
   t75 = (v5712 - v5701)
   t76 = (v5718 + v5726)
   t77 = (v5736 * v5738)
   t78 = (v5701 + v5740)
   t79 = (v5746 - v5753)
   t80 = (v5769 + v5761)
   t81 = (v5740 + v5781)
   t82 = (v5728 - v5785)
   t83 = (v5714 - v5753)
   t84 = (v5807 - v5781)
   t85 = (v5823 + v5726)
   t86 = (v5781 + v5753)
   t87 = (v5883 + v5875)
   t88 = (v5928 ^ v5920)
   t89 = (v5738 * v5957)
   t90 = (v5969 - v5965)
   t91 = (v5930 + v5971)
   t92 = (v5965 + v5987)
   t93 = (v5957 - v5991)
   t94 = (v6020 - v5987)
   t95 = (v5991 + v5937)
   t96 = concat(extract<63:8>(v5971), 0x0)
   t97 = concat(extract<63:8>(v5691), 0x1)
   t98 = concat(extract<63:8>(v5691), 0x0)
   t99 = (v6325 - v6327)
  t100 = (v6327 + v6337)
  t101 = (v6528 + v6339)
  t102 = (v6565 * v6573)
  t103 = (v6579 + v6575)
  t104 = (v6575 - v6589)
  t105 = (v6601 + v6593)
  t106 = (v6623 + v6615)
  t107 = (v6573 * v6637)
  t108 = (v6637 + v6643)
  t109 = (v6671 + v6663)
  t110 = (v6639 + v6359)
  t111 = (v6685 + v6589)
  t112 = (v6733 + v6725)
  t113 = (v6735 + v4957)
  t114 = (v7693 ^ v7691)
  t115 = (v7695 * v7691)
  t116 = (v7706 >> 0x3c)
  t117 = (v7715 >> 0x20)
  t118 = (v7717 >> (zext<64>(extract<7:0>(v7708)) & 0x3f))
  t119 = (v7724 ^ v7702)
  t120 = (v7740 ^ v7738)
  t121 = (v7742 * v7738)
  t122 = (v7753 >> 0x3c)
  t123 = (v7762 >> 0x20)
  t124 = (v7764 >> (zext<64>(extract<7:0>(v7755)) & 0x3f))
  t125 = (v7731 * v7691)
  t126 = (v7771 ^ v7749)
  t127 = (v7782 * v7738)
  t128 = (v7789 ^ v7778)
  t129 = (v7802 ^ v7800)
  t130 = (v7806 * v7800)
  t131 = (v7817 >> 0x3c)
  t132 = (v7826 >> 0x20)
  t133 = (v7828 >> (zext<64>(extract<7:0>(v7819)) & 0x3f))
  t134 = (v7842 ^ v7793)
  t135 = (v7835 ^ v7813)
  t136 = (v7851 * v7800)
  t137 = (v7877 ^ v7778)
  t138 = (v7888 ^ v7881)
  t139 = (v7890 | v7844)
  t140 = concat(0x0, ((v7909 == 1) ? 0x1 : 0x0))
  t141 = (v7915 ^ v7913)
  t142 = (v7928 * v7913)
  t143 = (v7939 >> 0x3c)
  t144 = (v7948 >> 0x20)
  t145 = (v7950 >> (zext<64>(extract<7:0>(v7941)) & 0x3f))
  t146 = (v7957 ^ v7935)
  t147 = (v7964 * v7913)
  t148 = (v7971 ^ v7778)
  t149 = concat(0x0, ((v7990 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v7996)
  t151 = (v8025 ^ v8023)
  t152 = (v8027 * v8023)
  t153 = (v8038 >> 0x3c)
  t154 = (v8047 >> 0x20)
  t155 = (v8049 >> (zext<64>(extract<7:0>(v8040)) & 0x3f))
  t156 = (v8056 ^ v8034)
  t157 = (v8073 * v8023)
  t158 = (v8080 ^ v7778)
  t159 = (v8145 * v8004)
  t160 = (v8143 - v8164)
  t161 = (v8187 + v8179)
  t162 = (v8326 + v8086)
  t163 = (v8328 * v8004)
  t164 = (v8508 - v8336)
  t165 = (v8815 - v8807)
  t166 = (v8825 + v8817)
  t167 = (v8843 & v8839)
  t168 = (v8869 - v8297)
  t169 = (v8841 >> 0x24)
  t170 = (v8871 & v8839)
  t171 = zext<?>(v8908)
  t172 = zext<?>(v8925)
  t173 = zext<?>(v8934)
  t174 = (v8935 << 0x24)
  t175 = (v8943 | v8893)
  t176 = (v8959 ^ v8957)
  t177 = (v8961 * v8957)
  t178 = (v8972 >> 0x3c)
  t179 = (v8981 >> 0x20)
  t180 = (v8983 >> (zext<64>(extract<7:0>(v8974)) & 0x3f))
  t181 = (v8999 ^ v8997)
  t182 = (v9001 * v8997)
  t183 = (v9012 >> 0x3c)
  t184 = (v9021 >> 0x20)
  t185 = (v9023 >> (zext<64>(extract<7:0>(v9014)) & 0x3f))
  t186 = (v8990 ^ v8968)
  t187 = (v9037 * v8957)
  t188 = (v9030 ^ v9008)
  t189 = (v9048 * v8997)
  t190 = (v9055 ^ v9044)
  t191 = (v9066 ^ v9059)
  t192 = (v9077 ^ v9075)
  t193 = (v9079 * v9075)
  t194 = (v9090 >> 0x3c)
  t195 = (v9099 >> 0x20)
  t196 = (v9101 >> (zext<64>(extract<7:0>(v9092)) & 0x3f))
  t197 = (v9108 ^ v9086)
  t198 = (v9115 * v9075)
  t199 = (v9122 ^ v9044)
  t200 = (v9133 ^ v9126)
  t201 = (v9135 | v9068)
  t202 = concat(extract<63:8>(v9068), ((v9147 == 1) ? 0x1 : 0x0))
  t203 = concat(extract<63:8>(v9068), 0x0)
  t204 = (v9160 ^ v9158)
  t205 = (v9162 * v9158)
  t206 = (v9173 >> 0x3c)
  t207 = (v9182 >> 0x20)
  t208 = (v9184 >> (zext<64>(extract<7:0>(v9175)) & 0x3f))
  t209 = (v9191 ^ v9169)
  t210 = (v9198 * v9158)
  t211 = (v9205 ^ v9044)
  t212 = concat(0x0, ((v9231 == 1) ? 0x1 : 0x0))
  t213 = (v9245 ^ v9243)
  t214 = (v9247 * v9243)
  t215 = (v9258 >> 0x3c)
  t216 = (v9267 >> 0x20)
  t217 = (v9269 >> (zext<64>(extract<7:0>(v9260)) & 0x3f))
  t218 = (v9276 ^ v9254)
  t219 = (v9303 * v9243)
  t220 = (v9310 ^ v9044)
  t221 = (v9340 - v9332)
  t222 = (v9390 + v9342)
  t223 = (v9564 - v9562)
  t224 = (v9744 - v9332)
  t225 = (v9775 + v9767)
  t226 = (v9562 + v8219)
  t227 = (v9801 + v9793)
  t228 = -(v9847)
  t229 = (v9900 & v9902)
  t230 = (v9904 + v9904)
  t231 = (v9919 + v9902)
  t232 = (v9921 - v9911)
  t233 = (v9923 & v9933)
  t234 = (v9942 >> 0x24)
  t235 = (v9951 >> 0x23)
  t236 = zext<?>(v9960)
  t237 = zext<?>(v9976)
  t238 = (v9925 & v9933)
  t239 = zext<?>(v10000)
  t240 = zext<?>(v10009)
  t241 = (v10010 << 0x24)
  t242 = (v9985 - v10025)
  t243 = (v10027 + v10018)
  t244 = (v10087 - v10070)
  t245 = (v10097 + v10089)
  t246 = concat(extract<63:8>(v9332), 0x1)
  t247 = concat(extract<63:8>(v10089), 0x1)
  t248 = (v10172 + v10079)
  t249 = (v10079 ^ v9902)
  t250 = (v9902 - v10195)
  t251 = (v10214 - v7591)
  t252 = (v10224 + v10216)
  t253 = (v10226 * v10234)
  t254 = (v10240 - v10236)
  t255 = (v10250 + v10242)
  t256 = (v10260 * v10195)
  t257 = (v10210 + v10195)
  t258 = (v10195 - v10285)
  t259 = (v10262 - v10301)
  t260 = (v10338 * v10234)
  t261 = (v10344 + v10340)
  t262 = (v10377 + v10369)
  t263 = (v10400 - v10398)
  t264 = (v10414 + v8124)
  t265 = (v10424 - v10398)
  t266 = (v10434 + v10398)
  t267 = (v10492 + v10490)
  t268 = -(v10301)
  t269 = (v10614 + v10606)
  t270 = (v10636 + v10628)
  t271 = (v10723 ^ v10721)
  t272 = (v10725 * v10721)
  t273 = (v10736 >> 0x3c)
  t274 = (v10745 >> 0x20)
  t275 = (v10747 >> (zext<64>(extract<7:0>(v10738)) & 0x3f))
  t276 = (v10754 ^ v10732)
  t277 = (v8950 ^ v10781)
  t278 = (v10783 * v10781)
  t279 = (v10794 >> 0x3c)
  t280 = (v10803 >> 0x20)
  t281 = (v10805 >> (zext<64>(extract<7:0>(v10796)) & 0x3f))
  t282 = (v10774 * v10721)
  t283 = (v10812 ^ v10790)
  t284 = (v10823 * v10781)
  t285 = (v10830 ^ v10819)
  t286 = (v10841 ^ v10834)
  t287 = (v10866 + v10236)
  t288 = (v10843 - v10874)
  t289 = (v10890 + v10882)
  t290 = (v10236 + v10854)
  t291 = (v10920 + v10912)
  t292 = (v10951 + v9314)
  t293 = (v10978 * v8004)
  t294 = (v10992 + v10984)
  t295 = (v10980 + v10850)
  t296 = (v11054 + v11046)
  t297 = (v11056 + v9828)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2049)
  t327 = extract<55:48>(v2049)
  t328 = extract<47:40>(v2049)
  t329 = extract<39:32>(v2049)
  t330 = extract<31:24>(v2049)
  t331 = extract<23:16>(v2049)
  t332 = extract<15:8>(v2049)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2054)
  t341 = extract<55:48>(v2054)
  t342 = extract<47:40>(v2054)
  t343 = extract<39:32>(v2054)
  t344 = extract<31:24>(v2054)
  t345 = extract<23:16>(v2054)
  t346 = extract<15:8>(v2054)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2247)
  t355 = extract<55:48>(v2247)
  t356 = extract<47:40>(v2247)
  t357 = extract<39:32>(v2247)
  t358 = extract<31:24>(v2247)
  t359 = extract<23:16>(v2247)
  t360 = extract<15:8>(v2247)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2053)
  t369 = extract<55:48>(v2053)
  t370 = extract<47:40>(v2053)
  t371 = extract<39:32>(v2053)
  t372 = extract<31:24>(v2053)
  t373 = extract<23:16>(v2053)
  t374 = extract<15:8>(v2053)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = (0xe5037757 * extract<31:0>(v2247))
  t383 = extract<63:56>(v3289)
  t384 = extract<55:48>(v3289)
  t385 = extract<47:40>(v3289)
  t386 = extract<39:32>(v3289)
  t387 = extract<31:24>(v3288)
  t388 = extract<23:16>(v3288)
  t389 = extract<15:8>(v3288)
  t390 = extract<63:56>(v3304)
  t391 = extract<55:48>(v3304)
  t392 = extract<47:40>(v3304)
  t393 = extract<39:32>(v3304)
  t394 = extract<31:24>(v3304)
  t395 = extract<23:16>(v3304)
  t396 = extract<15:8>(v3304)
  t397 = (v3397 - v3404)
  t398 = (extract<31:0>(v3416) & extract<31:0>(v3346))
  t399 = extract<63:56>(v3419)
  t400 = extract<55:48>(v3419)
  t401 = extract<47:40>(v3419)
  t402 = extract<39:32>(v3419)
  t403 = extract<31:24>(v3418)
  t404 = extract<23:16>(v3418)
  t405 = extract<15:8>(v3418)
  t406 = extract<63:56>(v4721)
  t407 = extract<55:48>(v4721)
  t408 = extract<47:40>(v4721)
  t409 = extract<39:32>(v4721)
  t410 = extract<31:24>(v4721)
  t411 = extract<23:16>(v4721)
  t412 = extract<15:8>(v4721)
  t413 = extract<63:56>(v4747)
  t414 = extract<55:48>(v4747)
  t415 = extract<47:40>(v4747)
  t416 = extract<39:32>(v4747)
  t417 = extract<31:24>(v4747)
  t418 = extract<23:16>(v4747)
  t419 = extract<15:8>(v4747)
  t420 = extract<63:56>(v4760)
  t421 = extract<55:48>(v4760)
  t422 = extract<47:40>(v4760)
  t423 = extract<39:32>(v4760)
  t424 = extract<31:24>(v4760)
  t425 = extract<23:16>(v4760)
  t426 = extract<15:8>(v4760)
  t427 = extract<63:56>(v4957)
  t428 = extract<55:48>(v4957)
  t429 = extract<47:40>(v4957)
  t430 = extract<39:32>(v4957)
  t431 = extract<31:24>(v4957)
  t432 = extract<23:16>(v4957)
  t433 = extract<15:8>(v4957)
  t434 = extract<63:56>(v5437)
  t435 = extract<55:48>(v5437)
  t436 = extract<47:40>(v5437)
  t437 = extract<39:32>(v5437)
  t438 = extract<31:24>(v5437)
  t439 = extract<23:16>(v5437)
  t440 = extract<15:8>(v5437)
  t441 = extract<63:56>(v6134)
  t442 = extract<55:48>(v6134)
  t443 = extract<47:40>(v6134)
  t444 = extract<39:32>(v6134)
  t445 = extract<31:24>(v6134)
  t446 = extract<23:16>(v6134)
  t447 = extract<15:8>(v6134)
  t448 = extract<63:56>(v6147)
  t449 = extract<55:48>(v6147)
  t450 = extract<47:40>(v6147)
  t451 = extract<39:32>(v6147)
  t452 = extract<31:24>(v6147)
  t453 = extract<23:16>(v6147)
  t454 = extract<15:8>(v6147)
  t455 = extract<63:56>(v5691)
  t456 = extract<55:48>(v5691)
  t457 = extract<47:40>(v5691)
  t458 = extract<39:32>(v5691)
  t459 = extract<31:24>(v5691)
  t460 = extract<23:16>(v5691)
  t461 = extract<15:8>(v5691)
  t462 = extract<63:56>(v5899)
  t463 = extract<55:48>(v5899)
  t464 = extract<47:40>(v5899)
  t465 = extract<39:32>(v5899)
  t466 = extract<31:24>(v5899)
  t467 = extract<23:16>(v5899)
  t468 = extract<15:8>(v5899)
  t469 = extract<63:56>(v6064)
  t470 = extract<55:48>(v6064)
  t471 = extract<47:40>(v6064)
  t472 = extract<39:32>(v6064)
  t473 = extract<31:24>(v6064)
  t474 = extract<23:16>(v6064)
  t475 = extract<15:8>(v6064)
  t476 = extract<63:56>(v6544)
  t477 = extract<55:48>(v6544)
  t478 = extract<47:40>(v6544)
  t479 = extract<39:32>(v6544)
  t480 = extract<31:24>(v6544)
  t481 = extract<23:16>(v6544)
  t482 = extract<15:8>(v6544)
  t483 = extract<63:56>(v6777)
  t484 = extract<55:48>(v6777)
  t485 = extract<47:40>(v6777)
  t486 = extract<39:32>(v6777)
  t487 = extract<31:24>(v6777)
  t488 = extract<23:16>(v6777)
  t489 = extract<15:8>(v6777)
  t490 = extract<63:56>(v6831)
  t491 = extract<55:48>(v6831)
  t492 = extract<47:40>(v6831)
  t493 = extract<39:32>(v6831)
  t494 = extract<31:24>(v6831)
  t495 = extract<23:16>(v6831)
  t496 = extract<15:8>(v6831)
  t497 = extract<63:56>(v6783)
  t498 = extract<55:48>(v6783)
  t499 = extract<47:40>(v6783)
  t500 = extract<39:32>(v6783)
  t501 = extract<31:24>(v6783)
  t502 = extract<23:16>(v6783)
  t503 = extract<15:8>(v6783)
  t504 = extract<63:56>(v6909)
  t505 = extract<55:48>(v6909)
  t506 = extract<47:40>(v6909)
  t507 = extract<39:32>(v6909)
  t508 = extract<31:24>(v6909)
  t509 = extract<23:16>(v6909)
  t510 = extract<15:8>(v6909)
  t511 = extract<63:56>(v6811)
  t512 = extract<55:48>(v6811)
  t513 = extract<47:40>(v6811)
  t514 = extract<39:32>(v6811)
  t515 = extract<31:24>(v6811)
  t516 = extract<23:16>(v6811)
  t517 = extract<15:8>(v6811)
  t518 = extract<63:56>(v6793)
  t519 = extract<55:48>(v6793)
  t520 = extract<47:40>(v6793)
  t521 = extract<39:32>(v6793)
  t522 = extract<31:24>(v6793)
  t523 = extract<23:16>(v6793)
  t524 = extract<15:8>(v6793)
  t525 = extract<63:56>(v6799)
  t526 = extract<55:48>(v6799)
  t527 = extract<47:40>(v6799)
  t528 = extract<39:32>(v6799)
  t529 = extract<31:24>(v6799)
  t530 = extract<23:16>(v6799)
  t531 = extract<15:8>(v6799)
  t532 = extract<63:56>(v6803)
  t533 = extract<55:48>(v6803)
  t534 = extract<47:40>(v6803)
  t535 = extract<39:32>(v6803)
  t536 = extract<31:24>(v6803)
  t537 = extract<23:16>(v6803)
  t538 = extract<15:8>(v6803)
  t539 = extract<63:56>(v7036)
  t540 = extract<55:48>(v7036)
  t541 = extract<47:40>(v7036)
  t542 = extract<39:32>(v7036)
  t543 = extract<31:24>(v7036)
  t544 = extract<23:16>(v7036)
  t545 = extract<15:8>(v7036)
  t546 = extract<63:56>(v6805)
  t547 = extract<55:48>(v6805)
  t548 = extract<47:40>(v6805)
  t549 = extract<39:32>(v6805)
  t550 = extract<31:24>(v6805)
  t551 = extract<23:16>(v6805)
  t552 = extract<15:8>(v6805)
  t553 = extract<63:56>(v7033)
  t554 = extract<55:48>(v7033)
  t555 = extract<47:40>(v7033)
  t556 = extract<39:32>(v7033)
  t557 = extract<31:24>(v7033)
  t558 = extract<23:16>(v7033)
  t559 = extract<15:8>(v7033)
  t560 = extract<63:56>(v6819)
  t561 = extract<55:48>(v6819)
  t562 = extract<47:40>(v6819)
  t563 = extract<39:32>(v6819)
  t564 = extract<31:24>(v6819)
  t565 = extract<23:16>(v6819)
  t566 = extract<15:8>(v6819)
  t567 = extract<63:56>(v6823)
  t568 = extract<55:48>(v6823)
  t569 = extract<47:40>(v6823)
  t570 = extract<39:32>(v6823)
  t571 = extract<31:24>(v6823)
  t572 = extract<23:16>(v6823)
  t573 = extract<15:8>(v6823)
  t574 = extract<63:56>(v7197)
  t575 = extract<55:48>(v7197)
  t576 = extract<47:40>(v7197)
  t577 = extract<39:32>(v7197)
  t578 = extract<31:24>(v7197)
  t579 = extract<23:16>(v7197)
  t580 = extract<15:8>(v7197)
  t581 = extract<63:56>(v6833)
  t582 = extract<55:48>(v6833)
  t583 = extract<47:40>(v6833)
  t584 = extract<39:32>(v6833)
  t585 = extract<31:24>(v6833)
  t586 = extract<23:16>(v6833)
  t587 = extract<15:8>(v6833)
  t588 = extract<63:56>(v7804)
  t589 = extract<55:48>(v7804)
  t590 = extract<47:40>(v7804)
  t591 = extract<39:32>(v7804)
  t592 = extract<31:24>(v7804)
  t593 = extract<23:16>(v7804)
  t594 = extract<15:8>(v7804)
  t595 = (v7975 - v7982)
  t596 = (extract<31:0>(v7994) & extract<31:0>(v7911))
  t597 = extract<63:56>(v8086)
  t598 = extract<55:48>(v8086)
  t599 = extract<47:40>(v8086)
  t600 = extract<39:32>(v8086)
  t601 = extract<31:24>(v8086)
  t602 = extract<23:16>(v8086)
  t603 = extract<15:8>(v8086)
  t604 = extract<63:56>(v8004)
  t605 = extract<55:48>(v8004)
  t606 = extract<47:40>(v8004)
  t607 = extract<39:32>(v8004)
  t608 = extract<31:24>(v7996)
  t609 = extract<23:16>(v7996)
  t610 = extract<15:8>(v7996)
  t611 = extract<63:56>(v8164)
  t612 = extract<55:48>(v8164)
  t613 = extract<47:40>(v8164)
  t614 = extract<39:32>(v8164)
  t615 = extract<31:24>(v8164)
  t616 = extract<23:16>(v8164)
  t617 = extract<15:8>(v8164)
  t618 = extract<63:56>(v8189)
  t619 = extract<55:48>(v8189)
  t620 = extract<47:40>(v8189)
  t621 = extract<39:32>(v8189)
  t622 = extract<31:24>(v8189)
  t623 = extract<23:16>(v8189)
  t624 = extract<15:8>(v8189)
  t625 = extract<63:56>(v8179)
  t626 = extract<55:48>(v8179)
  t627 = extract<47:40>(v8179)
  t628 = extract<39:32>(v8179)
  t629 = extract<31:24>(v8179)
  t630 = extract<23:16>(v8179)
  t631 = extract<15:8>(v8179)
  t632 = extract<63:56>(v8232)
  t633 = extract<55:48>(v8232)
  t634 = extract<47:40>(v8232)
  t635 = extract<39:32>(v8232)
  t636 = extract<31:24>(v8232)
  t637 = extract<23:16>(v8232)
  t638 = extract<15:8>(v8232)
  t639 = extract<63:56>(v8245)
  t640 = extract<55:48>(v8245)
  t641 = extract<47:40>(v8245)
  t642 = extract<39:32>(v8245)
  t643 = extract<31:24>(v8245)
  t644 = extract<23:16>(v8245)
  t645 = extract<15:8>(v8245)
  t646 = extract<63:56>(v8258)
  t647 = extract<55:48>(v8258)
  t648 = extract<47:40>(v8258)
  t649 = extract<39:32>(v8258)
  t650 = extract<31:24>(v8258)
  t651 = extract<23:16>(v8258)
  t652 = extract<15:8>(v8258)
  t653 = extract<63:56>(v8271)
  t654 = extract<55:48>(v8271)
  t655 = extract<47:40>(v8271)
  t656 = extract<39:32>(v8271)
  t657 = extract<31:24>(v8271)
  t658 = extract<23:16>(v8271)
  t659 = extract<15:8>(v8271)
  t660 = extract<63:56>(v8284)
  t661 = extract<55:48>(v8284)
  t662 = extract<47:40>(v8284)
  t663 = extract<39:32>(v8284)
  t664 = extract<31:24>(v8284)
  t665 = extract<23:16>(v8284)
  t666 = extract<15:8>(v8284)
  t667 = extract<63:56>(v8303)
  t668 = extract<55:48>(v8303)
  t669 = extract<47:40>(v8303)
  t670 = extract<39:32>(v8303)
  t671 = extract<31:24>(v8303)
  t672 = extract<23:16>(v8303)
  t673 = extract<15:8>(v8303)
  t674 = (v8893 - v8845)
  t675 = (extract<31:0>(v8879) + zext<?>(v8902))
  t676 = (v8908 + 0xffffffff)
  t677 = (v8925 - 0x9d46a3d)
  t678 = (v9209 - v9216)
  t679 = extract<63:56>(v9314)
  t680 = extract<55:48>(v9314)
  t681 = extract<47:40>(v9314)
  t682 = extract<39:32>(v9314)
  t683 = extract<31:24>(v9314)
  t684 = extract<23:16>(v9314)
  t685 = extract<15:8>(v9314)
  t686 = extract<63:56>(v9828)
  t687 = extract<55:48>(v9828)
  t688 = extract<47:40>(v9828)
  t689 = extract<39:32>(v9828)
  t690 = extract<31:24>(v9828)
  t691 = extract<23:16>(v9828)
  t692 = extract<15:8>(v9828)
  t693 = extract<63:56>(v9868)
  t694 = extract<55:48>(v9868)
  t695 = extract<47:40>(v9868)
  t696 = extract<39:32>(v9868)
  t697 = extract<31:24>(v9868)
  t698 = extract<23:16>(v9868)
  t699 = extract<15:8>(v9868)
  t700 = (extract<31:0>(v9953) & 0x41a50f5)
  t701 = (v9935 - v9919)
  t702 = (extract<31:0>(v9944) + zext<?>(v9970))
  t703 = (v9935 - v9985)
  t704 = (v9976 - (v9960 + zext<?>(v9994)))
  t705 = (v10000 + 0x20d287a)
  t706 = extract<63:56>(v10047)
  t707 = extract<55:48>(v10047)
  t708 = extract<47:40>(v10047)
  t709 = extract<39:32>(v10047)
  t710 = extract<31:24>(v10047)
  t711 = extract<23:16>(v10047)
  t712 = extract<15:8>(v10047)
  t713 = extract<63:56>(v10176)
  t714 = extract<55:48>(v10176)
  t715 = extract<47:40>(v10176)
  t716 = extract<39:32>(v10176)
  t717 = extract<31:24>(v10176)
  t718 = extract<23:16>(v10176)
  t719 = extract<15:8>(v10176)
  t720 = extract<63:56>(v10266)
  t721 = extract<55:48>(v10266)
  t722 = extract<47:40>(v10266)
  t723 = extract<39:32>(v10266)
  t724 = extract<31:24>(v10266)
  t725 = extract<23:16>(v10266)
  t726 = extract<15:8>(v10266)
  t727 = extract<63:56>(v10506)
  t728 = extract<55:48>(v10506)
  t729 = extract<47:40>(v10506)
  t730 = extract<39:32>(v10506)
  t731 = extract<31:24>(v10506)
  t732 = extract<23:16>(v10506)
  t733 = extract<15:8>(v10506)
  t734 = extract<63:56>(v10585)
  t735 = extract<55:48>(v10585)
  t736 = extract<47:40>(v10585)
  t737 = extract<39:32>(v10585)
  t738 = extract<31:24>(v10585)
  t739 = extract<23:16>(v10585)
  t740 = extract<15:8>(v10585)
  t741 = extract<63:56>(v10693)
  t742 = extract<55:48>(v10693)
  t743 = extract<47:40>(v10693)
  t744 = extract<39:32>(v10693)
  t745 = extract<31:24>(v10693)
  t746 = extract<23:16>(v10693)
  t747 = extract<15:8>(v10693)
  t748 = extract<63:56>(v10708)
  t749 = extract<55:48>(v10708)
  t750 = extract<47:40>(v10708)
  t751 = extract<39:32>(v10708)
  t752 = extract<31:24>(v10708)
  t753 = extract<23:16>(v10708)
  t754 = extract<15:8>(v10708)
  t755 = extract<63:56>(v10761)
  t756 = extract<55:48>(v10761)
  t757 = extract<47:40>(v10761)
  t758 = extract<39:32>(v10761)
  t759 = extract<31:24>(v10761)
  t760 = extract<23:16>(v10761)
  t761 = extract<15:8>(v10761)
  t762 = extract<63:56>(v10930)
  t763 = extract<55:48>(v10930)
  t764 = extract<47:40>(v10930)
  t765 = extract<39:32>(v10930)
  t766 = extract<31:24>(v10930)
  t767 = extract<23:16>(v10930)
  t768 = extract<15:8>(v10930)
  t769 = extract<63:56>(v10959)
  t770 = extract<55:48>(v10959)
  t771 = extract<47:40>(v10959)
  t772 = extract<39:32>(v10959)
  t773 = extract<31:24>(v10959)
  t774 = extract<23:16>(v10959)
  t775 = extract<15:8>(v10959)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808d3553: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18061050c: mov rbp, rsp
    rbp = v2783;

    // 0x180610516: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18061051b: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x180610523: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x18061053b: mov rcx, rsi
    rcx = v2807;

    // 0x18061053e: mov r8, rsi
    r8 = v2807;

    // 0x18061055e: mov rcx, r8
    rcx = v2833;

    // 0x180610581: mov rbx, r9
    rbx = v2944;

    // 0x1806105b5: mov rdi, rdx
    rdi = v2805;

    // 0x1806105b8: xor rdi, rsi
    rdi = t1;

    // 0x1806105bb: imul rdi, rsi
    rdi = t2;

    // 0x1806105bf: mov rcx, rdi
    rcx = v3008;

    // 0x1806105c2: shr rcx, 0x3c
    rcx = t3;

    // 0x1806105c6: mov r8, rdi
    r8 = v3008;

    // 0x1806105c9: shr r8, 0x20
    r8 = t4;

    // 0x1806105cd: shr r8, cl
    r8 = t5;

    // 0x1806105d0: xor r8, rdi
    r8 = t6;

    // 0x1806105d3: imul r8, rsi
    r8 = t7;

    // 0x1806105d7: mov r11, r8
    r11 = v3044;

    // 0x1806105e4: mov r8, rdx
    r8 = v2805;

    // 0x1806105e7: xor r8, rsi
    r8 = t8;

    // 0x1806105ea: imul r8, rsi
    r8 = t9;

    // 0x1806105ee: mov rcx, r8
    rcx = v3061;

    // 0x1806105f1: shr rcx, 0x3c
    rcx = t10;

    // 0x1806105f5: mov rdi, r8
    rdi = v3061;

    // 0x1806105f8: shr rdi, 0x20
    rdi = t11;

    // 0x1806105fc: shr rdi, cl
    rdi = t12;

    // 0x1806105ff: xor rdi, r8
    rdi = t13;

    // 0x18061060c: mov r10, rdx
    r10 = v2805;

    // 0x18061060f: xor r10, r9
    r10 = t14;

    // 0x180610612: imul r10, r9
    r10 = t15;

    // 0x180610616: mov rcx, r10
    rcx = v3108;

    // 0x180610619: shr rcx, 0x3c
    rcx = t16;

    // 0x18061061d: mov r8, r10
    r8 = v3108;

    // 0x180610620: shr r8, 0x20
    r8 = t17;

    // 0x180610624: shr r8, cl
    r8 = t18;

    // 0x180610627: imul rdi, rsi
    rdi = t19;

    // 0x18061062b: xor r8, r10
    r8 = t20;

    // 0x18061062e: imul r8, r9
    r8 = t21;

    // 0x180610632: xor r8, rdi
    r8 = t22;

    // 0x18061063f: mov r9, rdx
    r9 = v2805;

    // 0x180610642: xor r9, rsi
    r9 = t23;

    // 0x180610645: imul r9, rsi
    r9 = t24;

    // 0x180610649: mov rcx, r9
    rcx = v3170;

    // 0x18061064c: shr rcx, 0x3c
    rcx = t25;

    // 0x180610650: mov r10, r9
    r10 = v3170;

    // 0x180610653: shr r10, 0x20
    r10 = t26;

    // 0x180610657: shr r10, cl
    r10 = t27;

    // 0x180610664: xor rcx, r8
    rcx = t28;

    // 0x180610667: xor r10, r9
    r10 = t29;

    // 0x18061066a: imul r10, rsi
    r10 = t30;

    // 0x18061066e: xor r10, rdi
    r10 = t31;

    // 0x18061067b: xor r8, r10
    r8 = t32;

    // 0x180610688: imul rsi, rax
    rsi = v3237;

    // 0x1806106a3: imul esi, dword ptr [r12 + 0xf0]
    rsi = t33;

    // 0x1806106b3: xor r11, rdi
    r11 = t34;

    // 0x1806106c7: add rsi, r11
    rsi = t35;

    // 0x1806106cc: or r8, rcx
    r8 = t36;

    // 0x1806106cf: sete bl
    rbx = t37;

    // 0x1806106dc: xor rdx, r8
    rdx = t38;

    // 0x1806106df: imul rdx, r8
    rdx = t39;

    // 0x1806106e3: mov rcx, rdx
    rcx = v3357;

    // 0x1806106e6: shr rcx, 0x3c
    rcx = t40;

    // 0x1806106ea: mov r9, rdx
    r9 = v3357;

    // 0x1806106ed: shr r9, 0x20
    r9 = t41;

    // 0x1806106f1: shr r9, cl
    r9 = t42;

    // 0x1806106f4: xor r9, rdx
    r9 = t43;

    // 0x1806106f7: imul r9, r8
    r9 = t44;

    // 0x1806106fb: xor r9, rdi
    r9 = t45;

    // 0x180610710: sete cl
    rcx = t46;

    // 0x180610713: and ecx, ebx
    rcx = t47;

    // 0x180610715: mov rbx, rcx
    rbx = v3419;

    // 0x18061071c: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x18061072e: mov rdx, r15
    rdx = v3439;

    // 0x180610731: xor rdx, r8
    rdx = v3441;

    // 0x180610738: mov rcx, rdx
    rcx = v3452;

    // 0x18061073f: mov rdi, rdx
    rdi = v3452;

    // 0x180610756: mov r10, r15
    r10 = v3439;

    // 0x180610759: xor r10, r9
    r10 = v3488;

    // 0x180610760: mov rcx, r10
    rcx = v3499;

    // 0x180610767: mov rdx, r10
    rdx = v3499;

    // 0x18061076e: shr rdx, cl
    rdx = v3514;

    // 0x180610789: mov r9, r15
    r9 = v3439;

    // 0x18061078c: xor r9, r8
    r9 = v3550;

    // 0x180610793: mov rcx, r9
    rcx = v3561;

    // 0x18061079a: mov r10, r9
    r10 = v3561;

    // 0x1806107a1: shr r10, cl
    r10 = v3576;

    // 0x1806107d6: imul rsi, rbx
    rsi = t48;

    // 0x1806107ee: sub rdi, rsi
    rdi = t49;

    // 0x1806107f1: imul rdi, r9
    rdi = v3674;

    // 0x1806107f8: sete bl
    rbx = t50;

    // 0x180610805: mov r9, r15
    r9 = v3439;

    // 0x180610808: xor r9, r8
    r9 = v3695;

    // 0x18061080f: mov rcx, r9
    rcx = v3706;

    // 0x180610816: mov r10, r9
    r10 = v3706;

    // 0x18061084d: mov r10, rcx
    r10 = v3786;

    // 0x18061085e: mov r8, r15
    r8 = v3439;

    // 0x180610861: xor r8, rax
    r8 = v3806;

    // 0x180610868: mov rcx, r8
    rcx = v3817;

    // 0x18061086f: mov r9, r8
    r9 = v3817;

    // 0x180610883: add rdi, rsi
    rdi = t51;

    // 0x180610886: sub r9, rdi
    r9 = t52;

    // 0x180610893: add r13, r9
    r13 = t53;

    // 0x1806108aa: add r13, rdi
    r13 = v3864;

    // 0x1806108b7: mov rdi, r15
    rdi = v3439;

    // 0x1806108ba: xor rdi, rsi
    rdi = v3914;

    // 0x1806108c1: mov rcx, rdi
    rcx = v3925;

    // 0x1806108c8: mov rax, rdi
    rax = v3925;

    // 0x1806108dc: mov r10, r15
    r10 = v3439;

    // 0x1806108df: xor r10, r9
    r10 = v3954;

    // 0x1806108e6: mov rcx, r10
    rcx = v3965;

    // 0x1806108ed: mov r11, r10
    r11 = v3965;

    // 0x18061091f: mov r9, r15
    r9 = v3439;

    // 0x180610922: xor r9, rdi
    r9 = v4032;

    // 0x180610929: mov rcx, r9
    rcx = v4043;

    // 0x180610930: mov r10, r9
    r10 = v4043;

    // 0x180610960: sub r12, r13
    r12 = t54;

    // 0x18061097e: mov rdi, r15
    rdi = v3439;

    // 0x180610981: xor rdi, rsi
    rdi = v4144;

    // 0x180610988: mov rcx, rdi
    rcx = v4155;

    // 0x18061098f: mov r10, rdi
    r10 = v4155;

    // 0x180610996: shr r10, cl
    r10 = v4170;

    // 0x1806109bf: mov rdi, rdx
    rdi = v4225;

    // 0x1806109d0: mov rsi, r15
    rsi = v3439;

    // 0x1806109d3: xor rsi, rdx
    rsi = v4245;

    // 0x1806109da: mov rcx, rsi
    rcx = v4256;

    // 0x1806109e1: mov r10, rsi
    r10 = v4256;

    // 0x1806109fc: mov rax, r10
    rax = v4296;

    // 0x1806109ff: sub rax, r13
    rax = t55;

    // 0x180610a02: sub rax, r12
    rax = v4316;

    // 0x180610a13: add r8, rax
    r8 = t56;

    // 0x180610a39: mov r10, r15
    r10 = v3439;

    // 0x180610a3c: xor r10, rax
    r10 = v4380;

    // 0x180610a43: mov rcx, r10
    rcx = v4391;

    // 0x180610a4a: mov rdx, r10
    rdx = v4391;

    // 0x180610a65: mov r11, r15
    r11 = v3439;

    // 0x180610a68: xor r11, r10
    r11 = v4431;

    // 0x180610a6f: mov rcx, r11
    rcx = v4442;

    // 0x180610a76: mov rdi, r11
    rdi = v4442;

    // 0x180610aa1: mov r10, r15
    r10 = v3439;

    // 0x180610aa4: xor r10, rdx
    r10 = v4498;

    // 0x180610aab: mov rcx, r10
    rcx = v4509;

    // 0x180610ab2: mov rbx, r10
    rbx = v4509;

    // 0x180610add: add rdx, r13
    rdx = v3906;

    // 0x180610aea: sub r10, rdx
    r10 = t57;

    // 0x180610b08: mov r14, r15
    r14 = v3439;

    // 0x180610b12: xor r14, r11
    r14 = v4620;

    // 0x180610b19: mov rcx, r14
    rcx = v4642;

    // 0x180610b20: mov r12, r14
    r12 = v4642;

    // 0x180610b44: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2673;

    // 0x180610b48: mov r12, qword ptr [rsi]
    r12 = v2710;

    // 0x180610b52: mov rax, qword ptr [rsi + 0x38]
    rax = v2050;

    // 0x180610b5a: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x180610b65: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x180610b6d: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x180610b78: mov r9, qword ptr [rsi + 0xc0]
    r9 = v2398;

    // 0x180610b8d: mov rax, qword ptr [rbp - 0x10]
    rax = v2944;

    // 0x180610b91: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3245;

    // 0x180610bb5: xor r15, r11
    r15 = v4818;

    // 0x180610bbc: mov rcx, r15
    rcx = v4827;

    // 0x180610bc3: mov rax, r15
    rax = v4827;

    // 0x180610bde: sub rax, r13
    rax = t58;

    // 0x180610be1: sub rax, qword ptr [rbp - 0x68]
    rax = v4885;

    // 0x180610be5: sub rax, r8
    rax = v4893;

    // 0x180610be8: sub rax, r10
    rax = v4901;

    // 0x180610bf5: add rcx, rax
    rcx = t59;

    // 0x180610bf8: add rdx, r12
    rdx = t60;

    // 0x180610bfb: add rdx, r10
    rdx = v4927;

    // 0x180610c08: add rax, rdx
    rax = t61;

    // 0x180610c0f: add rax, rcx
    rax = v4945;

    // 0x180610c19: mov r15, r9
    r15 = v4773;

    // 0x180610c3e: mov r10, r14
    r10 = v4792;

    // 0x180610c45: mov r13, r9
    r13 = v4773;

    // 0x180610c98: mov r11, r15
    r11 = v4978;

    // 0x180610cf5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3786;

    // 0x180610cf9: or rdi, qword ptr [rbp - 0x28]
    rdi = v3654;

    // 0x180610d01: mov r14, qword ptr [rbp - 0x48]
    r14 = v4594;

    // 0x180610d05: mov rax, r14
    rax = v5369;

    // 0x180610d08: mov r10, qword ptr [rbp - 0x50]
    r10 = v4118;

    // 0x180610d0c: or rax, r10
    rax = v5373;

    // 0x180610d13: or rdi, qword ptr [rbp - 0x40]
    rdi = t62;

    // 0x180610d17: or rax, qword ptr [rbp - 0x10]
    rax = v4800;

    // 0x180610d1b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4225;

    // 0x180610d1f: or rax, rcx
    rax = v5407;

    // 0x180610d22: or rax, rdi
    rax = v5393;

    // 0x180610d25: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4721;

    // 0x180610d29: sub rdx, rsi
    rdx = t63;

    // 0x180610d2c: imul rdx, rax
    rdx = t64;

    // 0x180610d30: add rdx, rsi
    rdx = t65;

    // 0x180610d4d: mov rax, r13
    rax = v5484;

    // 0x180610d70: or rsi, rax
    rsi = v5532;

    // 0x180610d7d: mov rax, qword ptr [rbp - 0x70]
    rax = v4747;

    // 0x180610d81: imul rdx, rax
    rdx = t66;

    // 0x180610d85: sub rax, rsi
    rax = t67;

    // 0x180610d88: imul rdi, rax
    rdi = t68;

    // 0x180610d8c: add rsi, rdi
    rsi = t69;

    // 0x180610d99: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2809;

    // 0x180610da0: sub r8, rsi
    r8 = t70;

    // 0x180610dad: add r9, r8
    r9 = t71;

    // 0x180610db0: mov r13, rcx
    r13 = v5407;

    // 0x180610db3: or r13, r10
    r13 = v5373;

    // 0x180610dba: add rdi, r9
    rdi = v5571;

    // 0x180610dbd: sub rax, rdi
    rax = t72;

    // 0x180610dc0: sub rdx, rsi
    rdx = t73;

    // 0x180610dc3: add rsi, r9
    rsi = v5575;

    // 0x180610dc6: sub rdx, r9
    rdx = v5641;

    // 0x180610dcd: add rsi, rax
    rsi = v5649;

    // 0x180610dd0: sub rdx, rax
    rdx = v5657;

    // 0x180610dd3: mov r15, qword ptr [rbp - 0x10]
    r15 = v4800;

    // 0x180610ddb: add rdx, rsi
    rdx = v5669;

    // 0x180610deb: mov rcx, rbx
    rcx = v5585;

    // 0x180610df8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4760;

    // 0x180610dfc: imul rsi, rdi
    rsi = t74;

    // 0x180610e00: sub rdi, rax
    rdi = t75;

    // 0x180610e0d: add rdi, r12
    rdi = t76;

    // 0x180610e10: mov r10, rdi
    r10 = v5728;

    // 0x180610e13: mov r9, qword ptr [rbp - 0x40]
    r9 = v3419;

    // 0x180610e17: imul r10, r9
    r10 = t77;

    // 0x180610e28: add rax, r10
    rax = t78;

    // 0x180610e2b: sub r11, rax
    r11 = t79;

    // 0x180610e38: add r8, r11
    r8 = t80;

    // 0x180610e3b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5351;

    // 0x180610e3f: imul r8, rbx
    r8 = v5771;

    // 0x180610e43: add r10, r8
    r10 = t81;

    // 0x180610e46: sub rdi, r10
    rdi = t82;

    // 0x180610e49: mov r10, r13
    r10 = v5614;

    // 0x180610e50: sub rsi, rax
    rsi = t83;

    // 0x180610e53: sub rsi, r8
    rsi = t84;

    // 0x180610e56: sub rsi, r10
    rsi = v5815;

    // 0x180610e59: add rsi, r12
    rsi = t85;

    // 0x180610e5c: add r8, rax
    r8 = t86;

    // 0x180610e5f: sub rdi, r10
    rdi = v5793;

    // 0x180610e62: add r8, r10
    r8 = v5839;

    // 0x180610e69: sub rdi, rsi
    rdi = v5847;

    // 0x180610e6c: add r8, rsi
    r8 = v5855;

    // 0x180610e79: add rsi, r8
    rsi = t87;

    // 0x180610e80: mov r12, r15
    r12 = v5685;

    // 0x180610e83: add rsi, rdi
    rsi = v5885;

    // 0x180610e93: mov r15, rcx
    r15 = v5708;

    // 0x180610ea3: mov rax, qword ptr [rbp - 0xd0]
    rax = v3289;

    // 0x180610eaa: xor rax, rdi
    rax = t88;

    // 0x180610ead: mov r11, qword ptr [rbp - 0x60]
    r11 = v2807;

    // 0x180610eb1: mov r14, r11
    r14 = v5937;

    // 0x180610ec1: mov r8, qword ptr [rbp - 0x88]
    r8 = v3439;

    // 0x180610ecf: imul r9, r8
    r9 = t89;

    // 0x180610ed3: mov r10, r14
    r10 = v5941;

    // 0x180610ed6: sub r10, r9
    r10 = t90;

    // 0x180610ed9: add rax, r10
    rax = t91;

    // 0x180610edc: imul rax, rbx
    rax = v5979;

    // 0x180610ee0: add r9, rax
    r9 = t92;

    // 0x180610ee3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5375;

    // 0x180610ee7: or rcx, qword ptr [rbp - 0x38]
    rcx = v4225;

    // 0x180610eeb: sub r8, r9
    r8 = t93;

    // 0x180610ef2: add rdi, r10
    rdi = v5971;

    // 0x180610ef5: sub rdi, rax
    rdi = t94;

    // 0x180610ef8: add r9, r11
    r9 = t95;

    // 0x180610efb: add r9, r8
    r9 = v6036;

    // 0x180610efe: sub rdi, r8
    rdi = v6028;

    // 0x180610f05: add rdi, r9
    rdi = v6044;

    // 0x180610f08: mov rax, qword ptr [rbp - 0xb8]
    rax = v3762;

    // 0x180610f28: mov r9, qword ptr [rbp - 0x90]
    r9 = v4775;

    // 0x180610f2f: mov rcx, r9
    rcx = v6094;

    // 0x180610f42: mov r10b, byte ptr [rbp - 1]
    r10 = t96;

    // 0x180610f50: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x180610f54: mov rax, qword ptr [rbp - 0x18]
    rax = v4957;

    // 0x180610f5c: mov rax, qword ptr [rbp - 0x30]
    rax = v5437;

    // 0x180610f7a: setne dl
    rdx = t97;

    // 0x180610f7d: or dl, r10b
    rdx = t97;

    // 0x180610f80: and dl, bl
    rdx = t98;

    // 0x180610f85: or rdx, r13
    rdx = v5614;

    // 0x180610f9a: sub rsi, rdx
    rsi = v6220;

    // 0x180610fa3: mov rax, qword ptr [rbp - 0x48]
    rax = v4594;

    // 0x180610fab: sub rcx, rsi
    rcx = v6108;

    // 0x180610fae: sub rcx, rdx
    rcx = v6258;

    // 0x180610fb1: add rdx, r8
    rdx = v6083;

    // 0x180610fb4: add rdx, rsi
    rdx = v6274;

    // 0x180610fc4: mov r15, qword ptr [rbp - 0x10]
    r15 = v4800;

    // 0x180610fcc: add rsi, rcx
    rsi = v6292;

    // 0x180610fe1: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3304;

    // 0x180610fe8: sub rcx, r9
    rcx = t99;

    // 0x180610feb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4708;

    // 0x180610ff2: add r9, rdx
    r9 = t100;

    // 0x180610ff5: mov r8, qword ptr [rbp - 0x60]
    r8 = v2807;

    // 0x180611006: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4734;

    // 0x180611013: mov r10, qword ptr [rbp - 0x50]
    r10 = v4118;

    // 0x18061101b: sub rdx, rsi
    rdx = v6349;

    // 0x180611032: add r8, rsi
    r8 = v6347;

    // 0x180611035: sub r14, rsi
    r14 = v5941;

    // 0x180611038: mov r11, qword ptr [rbp - 0x38]
    r11 = v4225;

    // 0x180611040: sub r14, rdi
    r14 = v6417;

    // 0x180611057: add r8, rdi
    r8 = v6409;

    // 0x18061105a: sub rdx, rdi
    rdx = v6449;

    // 0x18061105d: mov rdi, rax
    rdi = v6252;

    // 0x180611064: add r8, rsi
    r8 = v6457;

    // 0x180611067: sub rdx, rsi
    rdx = v6465;

    // 0x18061107b: add rax, r8
    rax = v6479;

    // 0x180611090: add rax, r9
    rax = t101;

    // 0x180611097: mov r8, rdi
    r8 = v6473;

    // 0x18061109a: add rax, rcx
    rax = v6530;

    // 0x1806110b6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3419;

    // 0x1806110ba: imul r9, rdx
    r9 = t102;

    // 0x1806110c8: add rax, r9
    rax = t103;

    // 0x1806110cb: imul rax, qword ptr [rbp - 0x20]
    rax = v6581;

    // 0x1806110d0: sub r9, rax
    r9 = t104;

    // 0x1806110dd: add rcx, r9
    rcx = t105;

    // 0x1806110e4: sub r9, rcx
    r9 = v6593;

    // 0x1806110f1: add rsi, r9
    rsi = t106;

    // 0x180611102: imul rdx, rdi
    rdx = t107;

    // 0x180611106: sub r9, rsi
    r9 = v6615;

    // 0x180611109: add rdi, r9
    rdi = t108;

    // 0x180611110: sub r9, rdi
    r9 = v6643;

    // 0x18061111d: add r8, r9
    r8 = t109;

    // 0x180611124: add rdx, rbx
    rdx = t110;

    // 0x180611127: add rdx, rax
    rdx = t111;

    // 0x18061112a: add rdx, rcx
    rdx = v6693;

    // 0x18061112d: add rdx, rsi
    rdx = v6701;

    // 0x180611130: add rdx, rdi
    rdx = v6709;

    // 0x180611133: add rdx, r8
    rdx = v6717;

    // 0x180611140: add rax, rdx
    rax = t112;

    // 0x180611143: add rax, qword ptr [rbp - 0x18]
    rax = t113;

    // 0x18061114e: pop rbp
    rbp = v2057;

    // 0x18039db35: mov rsp, r12
    rsp = v6132;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6147;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5691;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5899;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6064;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6306;

    // 0x180390143: pop rax
    rax = v6831;

    // 0x18039025e: pop rbx
    rbx = v6811;

    // 0x18039025f: pop rax
    rax = v6909;

    // 0x1803901b4: pop rax
    rax = v7036;

    // 0x180f77ccb: mov rax, qword ptr [r12]
    rax = v7463;

    // 0x180756d4c: mov rbp, rsp
    rbp = v7569;

    // 0x180756d56: mov rsi, qword ptr [r12 + 0x50]
    rsi = v7020;

    // 0x180756d5f: mov rbx, qword ptr [r12 + 0x120]
    rbx = v6819;

    // 0x180756d67: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v7530;

    // 0x180756dce: mov r9, rbx
    r9 = v7604;

    // 0x180756dd1: xor r9, r8
    r9 = t114;

    // 0x180756dd4: imul r9, r8
    r9 = t115;

    // 0x180756dd8: mov rcx, r9
    rcx = v7702;

    // 0x180756ddb: shr rcx, 0x3c
    rcx = t116;

    // 0x180756ddf: mov rdi, r9
    rdi = v7702;

    // 0x180756de2: shr rdi, 0x20
    rdi = t117;

    // 0x180756de6: shr rdi, cl
    rdi = t118;

    // 0x180756de9: xor rdi, r9
    rdi = t119;

    // 0x180756df6: mov r11, rbx
    r11 = v7604;

    // 0x180756df9: xor r11, r10
    r11 = t120;

    // 0x180756dfc: imul r11, r10
    r11 = t121;

    // 0x180756e00: mov rcx, r11
    rcx = v7749;

    // 0x180756e03: shr rcx, 0x3c
    rcx = t122;

    // 0x180756e07: mov r9, r11
    r9 = v7749;

    // 0x180756e0a: shr r9, 0x20
    r9 = t123;

    // 0x180756e0e: shr r9, cl
    r9 = t124;

    // 0x180756e11: imul rdi, r8
    rdi = t125;

    // 0x180756e15: xor r9, r11
    r9 = t126;

    // 0x180756e18: imul r9, r10
    r9 = t127;

    // 0x180756e1c: xor r9, rdi
    r9 = t128;

    // 0x180756e29: mov r10, rbx
    r10 = v7604;

    // 0x180756e2c: mov r14, rbx
    r14 = v7604;

    // 0x180756e2f: xor r10, r8
    r10 = t129;

    // 0x180756e32: imul r10, r8
    r10 = t130;

    // 0x180756e36: mov rcx, r10
    rcx = v7813;

    // 0x180756e39: shr rcx, 0x3c
    rcx = t131;

    // 0x180756e3d: mov r11, r10
    r11 = v7813;

    // 0x180756e40: shr r11, 0x20
    r11 = t132;

    // 0x180756e44: shr r11, cl
    r11 = t133;

    // 0x180756e51: xor rcx, r9
    rcx = t134;

    // 0x180756e54: xor r11, r10
    r11 = t135;

    // 0x180756e63: imul r11, r8
    r11 = t136;

    // 0x180756e67: xor r11, rdi
    r11 = t137;

    // 0x180756e74: xor r8, r11
    r8 = t138;

    // 0x180756e79: or r8, rcx
    r8 = t139;

    // 0x180756e7c: sete bl
    rbx = t140;

    // 0x180756e89: mov r9, r14
    r9 = v7804;

    // 0x180756e90: xor r9, r8
    r9 = t141;

    // 0x180756e93: imul r9, r8
    r9 = t142;

    // 0x180756e97: mov rcx, r9
    rcx = v7935;

    // 0x180756e9a: shr rcx, 0x3c
    rcx = t143;

    // 0x180756e9e: mov r10, r9
    r10 = v7935;

    // 0x180756ea1: shr r10, 0x20
    r10 = t144;

    // 0x180756ea5: shr r10, cl
    r10 = t145;

    // 0x180756ea8: xor r10, r9
    r10 = t146;

    // 0x180756eab: imul r10, r8
    r10 = t147;

    // 0x180756eaf: xor r10, rdi
    r10 = t148;

    // 0x180756ec4: sete cl
    rcx = t149;

    // 0x180756ec7: and ecx, ebx
    rcx = t150;

    // 0x180756ec9: mov r10, rcx
    r10 = v7997;

    // 0x180756ee6: mov r9, r14
    r9 = v7804;

    // 0x180756ee9: xor r9, rsi
    r9 = t151;

    // 0x180756eec: imul r9, rsi
    r9 = t152;

    // 0x180756ef0: mov rcx, r9
    rcx = v8034;

    // 0x180756ef3: shr rcx, 0x3c
    rcx = t153;

    // 0x180756ef7: mov r11, r9
    r11 = v8034;

    // 0x180756efa: shr r11, 0x20
    r11 = t154;

    // 0x180756efe: shr r11, cl
    r11 = t155;

    // 0x180756f0e: xor r11, r9
    r11 = t156;

    // 0x180756f11: imul r11, rsi
    r11 = t157;

    // 0x180756f15: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6843;

    // 0x180756f1a: xor r11, rdi
    r11 = t158;

    // 0x180756f53: imul rcx, r10
    rcx = t159;

    // 0x180756f5e: sub rdi, rcx
    rdi = t160;

    // 0x180756f61: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v6813;

    // 0x180756f69: add rcx, rdi
    rcx = t161;

    // 0x180756f7a: mov rcx, qword ptr [r12]
    rcx = v7496;

    // 0x180756f82: mov rcx, qword ptr [r12 + 8]
    rcx = v6777;

    // 0x180756f8b: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6783;

    // 0x180756f97: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6793;

    // 0x180756fa3: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7033;

    // 0x180756fb2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7197;

    // 0x180756fbe: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7515;

    // 0x180756fca: mov rax, qword ptr [rax + rcx]
    rax = v4131;

    // 0x180756fce: add rax, rdi
    rax = v8179;

    // 0x180756fe6: add rax, r11
    rax = t162;

    // 0x180756fe9: imul rax, r10
    rax = t163;

    // 0x18075700e: mov rbx, r15
    rbx = v7606;

    // 0x180757023: mov r9, rsi
    r9 = v8297;

    // 0x18075702d: mov rcx, r9
    rcx = v8397;

    // 0x180757034: mov rdi, r9
    rdi = v8397;

    // 0x18075704b: mov r15, rsi
    r15 = v8297;

    // 0x180757055: mov rcx, r15
    rcx = v8444;

    // 0x18075705c: mov r9, r15
    r9 = v8444;

    // 0x180757087: sub r11, rax
    r11 = t164;

    // 0x1807570ac: mov r15, rsi
    r15 = v8297;

    // 0x1807570b6: mov rcx, r15
    rcx = v8553;

    // 0x1807570c1: mov r12, r15
    r12 = v8553;

    // 0x1807570f7: mov r15, rsi
    r15 = v8297;

    // 0x180757101: mov rcx, r15
    rcx = v8644;

    // 0x180757108: mov r12, r15
    r12 = v8644;

    // 0x180757141: mov r15, r10
    r15 = v8718;

    // 0x180757155: mov r10, rsi
    r10 = v8297;

    // 0x18075715f: mov rcx, r10
    rcx = v8749;

    // 0x180757166: mov rbx, r10
    rbx = v8749;

    // 0x18075717e: add r11, rax
    r11 = v8336;

    // 0x180757181: mov rax, rbx
    rax = v8789;

    // 0x180757184: sub rax, r11
    rax = t165;

    // 0x180757191: add rbx, rax
    rbx = t166;

    // 0x1807571a2: mov r10, qword ptr [rbp - 0x10]
    r10 = v8284;

    // 0x1807571a6: mov rax, r10
    rax = v8841;

    // 0x1807571a9: and rax, r9
    rax = t167;

    // 0x1807571ac: mov rcx, rsi
    rcx = v8297;

    // 0x1807571b5: mov rdi, r10
    rdi = v8841;

    // 0x1807571b8: sub rdi, rsi
    rdi = t168;

    // 0x1807571bb: shr r10, 0x24
    r10 = t169;

    // 0x1807571c3: and rdi, r9
    rdi = t170;

    // 0x1807571c9: adc r10d, 0
    r10 = t171;

    // 0x1807571d1: adc r10d, -1
    r10 = t172;

    // 0x1807571d5: sub r10d, esi
    r10 = t173;

    // 0x1807571d8: shl r10, 0x24
    r10 = t174;

    // 0x1807571dc: or r10, rdi
    r10 = t175;

    // 0x1807571e9: mov rdi, r10
    rdi = v8950;

    // 0x1807571ec: xor rdi, rsi
    rdi = t176;

    // 0x1807571ef: imul rdi, rsi
    rdi = t177;

    // 0x1807571f3: mov rcx, rdi
    rcx = v8968;

    // 0x1807571f6: shr rcx, 0x3c
    rcx = t178;

    // 0x1807571fa: mov rax, rdi
    rax = v8968;

    // 0x1807571fd: shr rax, 0x20
    rax = t179;

    // 0x180757201: shr rax, cl
    rax = t180;

    // 0x18075720e: mov r13, r10
    r13 = v8950;

    // 0x180757211: xor r13, r12
    r13 = t181;

    // 0x180757214: imul r13, r12
    r13 = t182;

    // 0x180757218: mov rcx, r13
    rcx = v9008;

    // 0x18075721b: shr rcx, 0x3c
    rcx = t183;

    // 0x18075721f: mov r9, r13
    r9 = v9008;

    // 0x180757222: shr r9, 0x20
    r9 = t184;

    // 0x180757226: shr r9, cl
    r9 = t185;

    // 0x180757229: xor rax, rdi
    rax = t186;

    // 0x18075722c: imul rax, rsi
    rax = t187;

    // 0x180757230: xor r9, r13
    r9 = t188;

    // 0x180757233: imul r9, r12
    r9 = t189;

    // 0x180757237: xor r9, rax
    r9 = t190;

    // 0x180757244: xor rsi, r9
    rsi = t191;

    // 0x180757251: mov r9, r10
    r9 = v8950;

    // 0x180757254: xor r9, rdi
    r9 = t192;

    // 0x180757257: imul r9, rdi
    r9 = t193;

    // 0x18075725b: mov rcx, r9
    rcx = v9086;

    // 0x18075725e: shr rcx, 0x3c
    rcx = t194;

    // 0x180757262: mov r12, r9
    r12 = v9086;

    // 0x180757265: shr r12, 0x20
    r12 = t195;

    // 0x180757269: shr r12, cl
    r12 = t196;

    // 0x18075726c: xor r12, r9
    r12 = t197;

    // 0x18075726f: imul r12, rdi
    r12 = t198;

    // 0x180757273: xor r12, rax
    r12 = t199;

    // 0x180757280: xor rcx, r12
    rcx = t200;

    // 0x180757283: or rcx, rsi
    rcx = t201;

    // 0x180757286: sete sil
    rsi = t202;

    // 0x18075728a: and sil, r8b
    rsi = t203;

    // 0x180757297: mov r8, r10
    r8 = v8950;

    // 0x18075729a: xor r8, rdi
    r8 = t204;

    // 0x18075729d: imul r8, rdi
    r8 = t205;

    // 0x1807572a1: mov rcx, r8
    rcx = v9169;

    // 0x1807572a4: shr rcx, 0x3c
    rcx = t206;

    // 0x1807572a8: mov r9, r8
    r9 = v9169;

    // 0x1807572ab: shr r9, 0x20
    r9 = t207;

    // 0x1807572af: shr r9, cl
    r9 = t208;

    // 0x1807572b2: xor r9, r8
    r9 = t209;

    // 0x1807572b5: imul r9, rdi
    r9 = t210;

    // 0x1807572b9: xor r9, rax
    r9 = t211;

    // 0x1807572d0: mov rdi, qword ptr [rdx + rcx]
    rdi = v4131;

    // 0x1807572d4: mov r15, qword ptr [r14 + rcx]
    r15 = v4131;

    // 0x1807572d8: sete r8b
    r8 = t212;

    // 0x1807572dc: mov r14, r8
    r14 = v9239;

    // 0x1807572e9: mov r8, r10
    r8 = v8950;

    // 0x1807572ec: xor r8, rdx
    r8 = t213;

    // 0x1807572ef: imul r8, rdx
    r8 = t214;

    // 0x1807572f3: mov rcx, r8
    rcx = v9254;

    // 0x1807572f6: shr rcx, 0x3c
    rcx = t215;

    // 0x1807572fa: mov r9, r8
    r9 = v9254;

    // 0x1807572fd: shr r9, 0x20
    r9 = t216;

    // 0x180757301: shr r9, cl
    r9 = t217;

    // 0x18075730f: xor r9, r8
    r9 = t218;

    // 0x180757312: imul r9, rdx
    r9 = t219;

    // 0x180757316: xor r9, rax
    r9 = t220;

    // 0x180757320: add rbx, r11
    rbx = v8807;

    // 0x180757323: mov rax, r9
    rax = v9314;

    // 0x180757326: sub rax, rbx
    rax = t221;

    // 0x180757333: mov r9, r15
    r9 = v9237;

    // 0x180757336: xor r9, rsi
    r9 = v9350;

    // 0x18075733d: mov rcx, r9
    rcx = v9361;

    // 0x180757344: mov r8, r9
    r8 = v9361;

    // 0x180757358: add rdx, rax
    rdx = t222;

    // 0x18075736c: mov r9, r15
    r9 = v9237;

    // 0x18075736f: xor r9, rax
    r9 = v9411;

    // 0x180757376: mov rcx, r9
    rcx = v9422;

    // 0x18075737d: mov rsi, r9
    rsi = v9422;

    // 0x18075739b: mov rax, r15
    rax = v9237;

    // 0x18075739e: xor rax, r11
    rax = v9469;

    // 0x1807573a5: mov rcx, rax
    rcx = v9480;

    // 0x1807573ac: mov r9, rax
    r9 = v9480;

    // 0x1807573de: mov r8, qword ptr [rbp - 0x18]
    r8 = v7606;

    // 0x1807573e5: mov r12, qword ptr [rbp - 0x20]
    r12 = v7625;

    // 0x1807573ec: lea r8, [rbx + rdx]
    r8 = v9332;

    // 0x1807573fa: sub r11, r8
    r11 = t223;

    // 0x180757419: mov r14, r15
    r14 = v9237;

    // 0x18075741c: xor r14, r9
    r14 = v9600;

    // 0x180757423: mov rcx, r14
    rcx = v9611;

    // 0x18075742a: mov r13, r14
    r13 = v9611;

    // 0x18075745f: mov r14, r15
    r14 = v9237;

    // 0x180757462: xor r14, r9
    r14 = v9684;

    // 0x180757469: mov rcx, r14
    rcx = v9695;

    // 0x180757470: mov r13, r14
    r13 = v9695;

    // 0x18075748a: sub r13, rbx
    r13 = t224;

    // 0x18075748d: sub r13, rdx
    r13 = v9751;

    // 0x180757490: sub r13, r11
    r13 = v9759;

    // 0x18075749d: add rax, r13
    rax = t225;

    // 0x1807574a0: add r8, qword ptr [rbp - 0x58]
    r8 = t226;

    // 0x1807574a4: add r8, r11
    r8 = v9785;

    // 0x1807574b1: add rdx, r8
    rdx = t227;

    // 0x1807574b4: mov r11, r12
    r11 = v9726;

    // 0x1807574bf: add rdx, rax
    rdx = v9803;

    // 0x1807574c6: mov rax, qword ptr [rbp - 0x78]
    rax = v8232;

    // 0x1807574ca: sub rdi, rax
    rdi = t228;

    // 0x1807574cd: or r11, qword ptr [rbp - 0x48]
    r11 = v9574;

    // 0x1807574d5: add rdi, rax
    rdi = v9847;

    // 0x1807574d8: mov r12, qword ptr [rbp - 0x40]
    r12 = v7459;

    // 0x1807574ef: mov r13, qword ptr [rbp - 0x30]
    r13 = v7804;

    // 0x1807574f3: and rcx, r13
    rcx = t229;

    // 0x1807574f6: add rcx, rcx
    rcx = t230;

    // 0x180757503: lea rax, [rdx + r13]
    rax = t231;

    // 0x180757507: mov rsi, rax
    rsi = v9921;

    // 0x18075750a: sub rax, rcx
    rax = t232;

    // 0x180757517: and rsi, r8
    rsi = t233;

    // 0x18075751a: mov rcx, r13
    rcx = v9902;

    // 0x18075751d: shr rcx, 0x24
    rcx = t234;

    // 0x180757521: mov rdi, r13
    rdi = v9902;

    // 0x180757524: shr rdi, 0x23
    rdi = t235;

    // 0x180757528: and edi, 0x41a50f5
    rdi = t236;

    // 0x180757531: adc ecx, 0
    rcx = t237;

    // 0x180757534: and rax, r8
    rax = t238;

    // 0x18075753a: sbb ecx, edi
    rcx = t239;

    // 0x18075753c: add ecx, 0x20d287a
    rcx = t240;

    // 0x180757542: shl rcx, 0x24
    rcx = t241;

    // 0x180757546: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8245;

    // 0x18075754d: sub rax, rdx
    rax = t242;

    // 0x180757550: add rax, rcx
    rax = t243;

    // 0x180757557: add rax, rdx
    rax = v10025;

    // 0x180757569: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7606;

    // 0x18075757d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8284;

    // 0x180757581: sub rsi, rcx
    rsi = t244;

    // 0x18075758e: add rdi, rsi
    rdi = t245;

    // 0x180757599: mov bl, byte ptr [rbp - 4]
    rbx = t246;

    // 0x18075759c: mov sil, byte ptr [rbp - 2]
    rsi = t247;

    // 0x1807575a0: or sil, bl
    rsi = t247;

    // 0x1807575b2: or rcx, qword ptr [rbp - 0x38]
    rcx = v10156;

    // 0x1807575b6: or rcx, r11
    rcx = v10158;

    // 0x1807575b9: imul rdi, rcx
    rdi = v10099;

    // 0x1807575bd: add rdi, r8
    rdi = t248;

    // 0x1807575c4: xor r8, r13
    r8 = t249;

    // 0x1807575c7: sub r13, r8
    r13 = t250;

    // 0x1807575ca: imul r13, rcx
    r13 = v10202;

    // 0x1807575ce: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8086;

    // 0x1807575d5: sub rcx, qword ptr [rbp - 0x60]
    rcx = t251;

    // 0x1807575e3: add rbx, rcx
    rbx = t252;

    // 0x1807575e6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8004;

    // 0x1807575ea: imul rbx, rdx
    rbx = t253;

    // 0x1807575ee: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8789;

    // 0x1807575f2: sub rcx, rbx
    rcx = t254;

    // 0x1807575ff: add rsi, rcx
    rsi = t255;

    // 0x18075760c: imul r9, r8
    r9 = t256;

    // 0x180757610: add r13, r8
    r13 = t257;

    // 0x180757617: mov r13, qword ptr [rbp - 0x28]
    r13 = v8258;

    // 0x18075761b: sub r8, r13
    r8 = t258;

    // 0x18075761e: mov rax, qword ptr [rbp - 0xa0]
    rax = v8490;

    // 0x180757629: add r13, r8
    r13 = v10285;

    // 0x18075762c: sub r9, r13
    r9 = t259;

    // 0x18075762f: mov r14, qword ptr [rbp - 0x88]
    r14 = v8718;

    // 0x18075764c: imul rdi, rdx
    rdi = t260;

    // 0x18075765a: add rcx, rdi
    rcx = t261;

    // 0x180757665: sub rdi, rcx
    rdi = v10340;

    // 0x180757672: add r12, rdi
    r12 = t262;

    // 0x180757679: or r14, rax
    r14 = v10295;

    // 0x18075767c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8106;

    // 0x180757683: mov rax, qword ptr [rbp - 0xc0]
    rax = v8189;

    // 0x18075768a: sub rax, rsi
    rax = t263;

    // 0x180757691: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8179;

    // 0x180757698: add rdx, qword ptr [rbp - 0xd8]
    rdx = t264;

    // 0x18075769f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8303;

    // 0x1807576a6: sub rcx, rsi
    rcx = t265;

    // 0x1807576a9: mov r14, qword ptr [rbp - 0xc8]
    r14 = v8164;

    // 0x1807576b0: add r14, rsi
    r14 = t266;

    // 0x1807576b3: sub rdx, rax
    rdx = v10416;

    // 0x1807576b6: sub rcx, rax
    rcx = v10426;

    // 0x1807576b9: add r14, rax
    r14 = v10436;

    // 0x1807576bc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9285;

    // 0x1807576c4: sub rcx, rdx
    rcx = v10452;

    // 0x1807576c7: add r14, rdx
    r14 = v10460;

    // 0x1807576ca: mov rdx, r14
    rdx = v10482;

    // 0x1807576d7: add r14, rdx
    r14 = t267;

    // 0x1807576de: add r14, rcx
    r14 = v10494;

    // 0x1807576e1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7459;

    // 0x1807576e9: sub r15, r13
    r15 = t268;

    // 0x1807576ec: lea r14, [r9 + r13]
    r14 = v10301;

    // 0x1807576f0: add r8, r9
    r8 = v10319;

    // 0x1807576f3: sub r15, r9
    r15 = v10527;

    // 0x1807576fd: add r14, r8
    r14 = v10535;

    // 0x180757700: sub r15, r8
    r15 = v10545;

    // 0x180757707: add r15, r14
    r15 = v10565;

    // 0x180757711: mov r8, rcx
    r8 = v10514;

    // 0x180757714: sub rdi, r12
    rdi = v10369;

    // 0x180757721: add rdx, rdi
    rdx = t269;

    // 0x180757724: imul rdx, rsi
    rdx = 0x0;

    // 0x180757728: sub rdi, rdx
    rdi = v10606;

    // 0x180757735: add r11, rdi
    r11 = t270;

    // 0x180757738: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9574;

    // 0x18075773c: imul r11, rcx
    r11 = 0x0;

    // 0x180757746: or rcx, rsi
    rcx = v10659;

    // 0x180757749: mov rax, qword ptr [rbp - 0x70]
    rax = v9726;

    // 0x18075774d: or rcx, rax
    rcx = v10661;

    // 0x18075775a: imul r14, rcx
    r14 = v10677;

    // 0x18075776b: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v8271;

    // 0x18075777a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10266;

    // 0x18075778f: mov r15, r10
    r15 = v8950;

    // 0x180757792: xor r15, r14
    r15 = t271;

    // 0x180757795: imul r15, r14
    r15 = t272;

    // 0x180757799: mov rcx, r15
    rcx = v10732;

    // 0x18075779c: shr rcx, 0x3c
    rcx = t273;

    // 0x1807577a0: mov r13, r15
    r13 = v10732;

    // 0x1807577a3: shr r13, 0x20
    r13 = t274;

    // 0x1807577a7: shr r13, cl
    r13 = t275;

    // 0x1807577aa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10176;

    // 0x1807577b5: xor r13, r15
    r13 = t276;

    // 0x1807577c2: xor r10, r15
    r10 = t277;

    // 0x1807577c5: imul r10, r15
    r10 = t278;

    // 0x1807577c9: mov rcx, r10
    rcx = v10790;

    // 0x1807577cc: shr rcx, 0x3c
    rcx = t279;

    // 0x1807577d0: mov r9, r10
    r9 = v10790;

    // 0x1807577d3: shr r9, 0x20
    r9 = t280;

    // 0x1807577d7: shr r9, cl
    r9 = t281;

    // 0x1807577da: imul r13, r14
    r13 = t282;

    // 0x1807577de: xor r9, r10
    r9 = t283;

    // 0x1807577e1: imul r9, r15
    r9 = t284;

    // 0x1807577e5: xor r9, r13
    r9 = t285;

    // 0x1807577f2: xor rcx, r9
    rcx = t286;

    // 0x1807577f5: mov r14, qword ptr [rbp - 0x60]
    r14 = v7591;

    // 0x1807577f9: mov r15, qword ptr [rbp - 0x58]
    r15 = v8219;

    // 0x1807577fd: lea r9, [r14 + r15]
    r9 = 0xe51d240d00e58936;

    // 0x180757801: mov r13, qword ptr [rbp - 0x10]
    r13 = v10323;

    // 0x180757805: add r15, r13
    r15 = v10852;

    // 0x18075780b: add r15, rbx
    r15 = t287;

    // 0x18075780e: sub rcx, r15
    rcx = t288;

    // 0x18075781b: add r10, rcx
    r10 = t289;

    // 0x18075781e: imul r10, rsi
    r10 = 0x0;

    // 0x180757822: add rbx, r9
    rbx = t290;

    // 0x180757825: add rbx, r13
    rbx = v10904;

    // 0x180757832: add rcx, rbx
    rcx = t291;

    // 0x180757835: add rcx, r10
    rcx = v10922;

    // 0x18075784c: add rcx, qword ptr [rbp - 0x98]
    rcx = t292;

    // 0x180757864: imul rcx, qword ptr [rbp - 0x50]
    rcx = t293;

    // 0x180757869: sub rdi, r11
    rdi = v10628;

    // 0x180757876: add rsi, rdi
    rsi = t294;

    // 0x180757879: imul rsi, rax
    rsi = 0x0;

    // 0x18075787d: add rcx, r14
    rcx = t295;

    // 0x180757880: add rcx, qword ptr [rbp - 0x28]
    rcx = v11006;

    // 0x180757884: add rcx, r12
    rcx = v11014;

    // 0x180757887: add rcx, rdx
    rcx = v11022;

    // 0x18075788a: add rcx, r11
    rcx = v11030;

    // 0x18075788d: add rcx, rsi
    rcx = v11038;

    // 0x18075789a: add rax, rcx
    rax = t296;

    // 0x18075789d: add rax, qword ptr [rbp - 0x20]
    rax = t297;

    // 0x1807578a1: mov r12, r8
    r12 = v10604;

    // 0x1807578ab: pop rbp
    rbp = v6833;
    rsp = 0x7fff001fee38;

    // 0x1803a8944: mov rbp, qword ptr [r12 + 0x198]
    rbp = v10930;

    // 0x1803a894c: mov rax, qword ptr [r12 + 0x78]
    rax = v10506;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t305;
    *(uint8_t*)0x7fff001fee7e = t306;
    *(uint8_t*)0x7fff001fee7d = t307;
    *(uint8_t*)0x7fff001fee7c = t308;
    *(uint8_t*)0x7fff001fee7b = t309;
    *(uint8_t*)0x7fff001fee7a = t310;
    *(uint8_t*)0x7fff001fee79 = t311;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t319;
    *(uint8_t*)0x7fff001feebe = t320;
    *(uint8_t*)0x7fff001feebd = t321;
    *(uint8_t*)0x7fff001feebc = t322;
    *(uint8_t*)0x7fff001feebb = t323;
    *(uint8_t*)0x7fff001feeba = t324;
    *(uint8_t*)0x7fff001feeb9 = t325;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t326;
    *(uint8_t*)0x7fff001feec6 = t327;
    *(uint8_t*)0x7fff001feec5 = t328;
    *(uint8_t*)0x7fff001feec4 = t329;
    *(uint8_t*)0x7fff001feec3 = t330;
    *(uint8_t*)0x7fff001feec2 = t331;
    *(uint8_t*)0x7fff001feec1 = t332;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t333;
    *(uint8_t*)0x7fff001feee6 = t334;
    *(uint8_t*)0x7fff001feee5 = t335;
    *(uint8_t*)0x7fff001feee4 = t336;
    *(uint8_t*)0x7fff001feee3 = t337;
    *(uint8_t*)0x7fff001feee2 = t338;
    *(uint8_t*)0x7fff001feee1 = t339;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t340;
    *(uint8_t*)0x7fff001feefe = t341;
    *(uint8_t*)0x7fff001feefd = t342;
    *(uint8_t*)0x7fff001feefc = t343;
    *(uint8_t*)0x7fff001feefb = t344;
    *(uint8_t*)0x7fff001feefa = t345;
    *(uint8_t*)0x7fff001feef9 = t346;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t347;
    *(uint8_t*)0x7fff001fef0e = t348;
    *(uint8_t*)0x7fff001fef0d = t349;
    *(uint8_t*)0x7fff001fef0c = t350;
    *(uint8_t*)0x7fff001fef0b = t351;
    *(uint8_t*)0x7fff001fef0a = t352;
    *(uint8_t*)0x7fff001fef09 = t353;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t354;
    *(uint8_t*)0x7fff001fef36 = t355;
    *(uint8_t*)0x7fff001fef35 = t356;
    *(uint8_t*)0x7fff001fef34 = t357;
    *(uint8_t*)0x7fff001fef33 = t358;
    *(uint8_t*)0x7fff001fef32 = t359;
    *(uint8_t*)0x7fff001fef31 = t360;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t368;
    *(uint8_t*)0x7fff001fef7e = t369;
    *(uint8_t*)0x7fff001fef7d = t370;
    *(uint8_t*)0x7fff001fef7c = t371;
    *(uint8_t*)0x7fff001fef7b = t372;
    *(uint8_t*)0x7fff001fef7a = t373;
    *(uint8_t*)0x7fff001fef79 = t374;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t375;
    *(uint8_t*)0x7fff001fefbe = t376;
    *(uint8_t*)0x7fff001fefbd = t377;
    *(uint8_t*)0x7fff001fefbc = t378;
    *(uint8_t*)0x7fff001fefbb = t379;
    *(uint8_t*)0x7fff001fefba = t380;
    *(uint8_t*)0x7fff001fefb9 = t381;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180401120: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808d3564: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808d3572: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1808d3587: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18061050b: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180610541: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x18061054d: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180610565: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180610584: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2944;

    // 0x180610592: cmp r14, rax
    *(bytes<0>*)<sym> = 0x199d63adc600f965;

    // 0x1806105a5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x199d63adc600f966;

    // 0x18061068c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3245;

    // 0x18061069f: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1806106a3: imul esi, dword ptr [r12 + 0xf0]
    *(bytes<0>*)<sym> = t382;

    // 0x1806106ac: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t383;
    *(uint8_t*)0x7fff001fed66 = t384;
    *(uint8_t*)0x7fff001fed65 = t385;
    *(uint8_t*)0x7fff001fed64 = t386;
    *(uint8_t*)0x7fff001fed63 = t387;
    *(uint8_t*)0x7fff001fed62 = t388;
    *(uint8_t*)0x7fff001fed61 = t389;
    *(uint64_t*)0x7fff001fed60 = v3289;

    // 0x1806106b6: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t390;
    *(uint8_t*)0x7fff001fed5e = t391;
    *(uint8_t*)0x7fff001fed5d = t392;
    *(uint8_t*)0x7fff001fed5c = t393;
    *(uint8_t*)0x7fff001fed5b = t394;
    *(uint8_t*)0x7fff001fed5a = t395;
    *(uint8_t*)0x7fff001fed59 = t396;
    *(uint64_t*)0x7fff001fed58 = v3304;

    // 0x180610708: cmp r9, rcx
    *(bytes<0>*)<sym> = t397;

    // 0x180610713: and ecx, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x180610718: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t399;
    *(uint8_t*)0x7fff001fedf6 = t400;
    *(uint8_t*)0x7fff001fedf5 = t401;
    *(uint8_t*)0x7fff001fedf4 = t402;
    *(uint8_t*)0x7fff001fedf3 = t403;
    *(uint8_t*)0x7fff001fedf2 = t404;
    *(uint8_t*)0x7fff001fedf1 = t405;
    *(uint64_t*)0x7fff001fedf0 = v3419;

    // 0x1806107b1: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3592;

    // 0x1806107cf: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v3630;

    // 0x1806107e0: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3654;

    // 0x180610839: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3762;

    // 0x180610850: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3786;

    // 0x1806108a4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf21b3dfbc3e52838;

    // 0x180610966: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4118;

    // 0x1806109af: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd7974578f87dbecd;

    // 0x1806109c2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4225;

    // 0x1806109f5: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v4296;

    // 0x180610a05: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4131;

    // 0x180610a24: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb0d3f1f2c6941150;

    // 0x180610a27: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v2809;

    // 0x180610af0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4594;

    // 0x180610b0b: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v3439;

    // 0x180610b41: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x28f3aab9ded4109;

    // 0x180610b4b: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v4708;

    // 0x180610b56: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t406;
    *(uint8_t*)0x7fff001fee06 = t407;
    *(uint8_t*)0x7fff001fee05 = t408;
    *(uint8_t*)0x7fff001fee04 = t409;
    *(uint8_t*)0x7fff001fee03 = t410;
    *(uint8_t*)0x7fff001fee02 = t411;
    *(uint8_t*)0x7fff001fee01 = t412;
    *(uint64_t*)0x7fff001fee00 = v4721;

    // 0x180610b5e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4734;

    // 0x180610b69: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t413;
    *(uint8_t*)0x7fff001fedc6 = t414;
    *(uint8_t*)0x7fff001fedc5 = t415;
    *(uint8_t*)0x7fff001fedc4 = t416;
    *(uint8_t*)0x7fff001fedc3 = t417;
    *(uint8_t*)0x7fff001fedc2 = t418;
    *(uint8_t*)0x7fff001fedc1 = t419;
    *(uint64_t*)0x7fff001fedc0 = v4747;

    // 0x180610b74: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t420;
    *(uint8_t*)0x7fff001fedb6 = t421;
    *(uint8_t*)0x7fff001fedb5 = t422;
    *(uint8_t*)0x7fff001fedb4 = t423;
    *(uint8_t*)0x7fff001fedb3 = t424;
    *(uint8_t*)0x7fff001fedb2 = t425;
    *(uint8_t*)0x7fff001fedb1 = t426;
    *(uint64_t*)0x7fff001fedb0 = v4760;

    // 0x180610b86: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4775;

    // 0x180610ba7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4800;

    // 0x180610bd7: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4867;

    // 0x180610c12: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t427;
    *(uint8_t*)0x7fff001fee1e = t428;
    *(uint8_t*)0x7fff001fee1d = t429;
    *(uint8_t*)0x7fff001fee1c = t430;
    *(uint8_t*)0x7fff001fee1b = t431;
    *(uint8_t*)0x7fff001fee1a = t432;
    *(uint8_t*)0x7fff001fee19 = t433;
    *(uint64_t*)0x7fff001fee18 = v4957;

    // 0x180610c4e: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180610c56: test eax, eax
    *(bytes<0>*)<sym> = 0x1fe01000;

    // 0x180610c74: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xd8;

    // 0x180610ca2: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180610cb0: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180610cb9: test eax, eax
    *(bytes<0>*)<sym> = 0x1ffc0007;

    // 0x180610cc5: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180610cfd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5351;

    // 0x180610d0f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5375;

    // 0x180610d33: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t434;
    *(uint8_t*)0x7fff001fee06 = t435;
    *(uint8_t*)0x7fff001fee05 = t436;
    *(uint8_t*)0x7fff001fee04 = t437;
    *(uint8_t*)0x7fff001fee03 = t438;
    *(uint8_t*)0x7fff001fee02 = t439;
    *(uint8_t*)0x7fff001fee01 = t440;
    *(uint64_t*)0x7fff001fee00 = v5437;

    // 0x180610d45: cmp esi, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180610d57: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x180610f58: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t441;
    *(uint8_t*)0x7fff001fee46 = t442;
    *(uint8_t*)0x7fff001fee45 = t443;
    *(uint8_t*)0x7fff001fee44 = t444;
    *(uint8_t*)0x7fff001fee43 = t445;
    *(uint8_t*)0x7fff001fee42 = t446;
    *(uint8_t*)0x7fff001fee41 = t447;
    *(uint64_t*)0x7fff001fee40 = v6134;

    // 0x180610f60: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t448;
    *(uint8_t*)0x7fff001fee7e = t449;
    *(uint8_t*)0x7fff001fee7d = t450;
    *(uint8_t*)0x7fff001fee7c = t451;
    *(uint8_t*)0x7fff001fee7b = t452;
    *(uint8_t*)0x7fff001fee7a = t453;
    *(uint8_t*)0x7fff001fee79 = t454;
    *(uint64_t*)0x7fff001fee78 = v6147;

    // 0x180610f65: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t455;
    *(uint8_t*)0x7fff001feebe = t456;
    *(uint8_t*)0x7fff001feebd = t457;
    *(uint8_t*)0x7fff001feebc = t458;
    *(uint8_t*)0x7fff001feebb = t459;
    *(uint8_t*)0x7fff001feeba = t460;
    *(uint8_t*)0x7fff001feeb9 = t461;
    *(uint64_t*)0x7fff001feeb8 = v5691;

    // 0x180610f6a: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t462;
    *(uint8_t*)0x7fff001feec6 = t463;
    *(uint8_t*)0x7fff001feec5 = t464;
    *(uint8_t*)0x7fff001feec4 = t465;
    *(uint8_t*)0x7fff001feec3 = t466;
    *(uint8_t*)0x7fff001feec2 = t467;
    *(uint8_t*)0x7fff001feec1 = t468;
    *(uint64_t*)0x7fff001feec0 = v5899;

    // 0x180610f72: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t469;
    *(uint8_t*)0x7fff001fefb6 = t470;
    *(uint8_t*)0x7fff001fefb5 = t471;
    *(uint8_t*)0x7fff001fefb4 = t472;
    *(uint8_t*)0x7fff001fefb3 = t473;
    *(uint8_t*)0x7fff001fefb2 = t474;
    *(uint8_t*)0x7fff001fefb1 = t475;
    *(uint64_t*)0x7fff001fefb0 = v6064;

    // 0x180610fcf: mov qword ptr [r12 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v6306;

    // 0x18061107e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6509;

    // 0x18061109d: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t476;
    *(uint8_t*)0x7fff001fefe6 = t477;
    *(uint8_t*)0x7fff001fefe5 = t478;
    *(uint8_t*)0x7fff001fefe4 = t479;
    *(uint8_t*)0x7fff001fefe3 = t480;
    *(uint8_t*)0x7fff001fefe2 = t481;
    *(uint8_t*)0x7fff001fefe1 = t482;
    *(uint64_t*)0x7fff001fefe0 = v6544;

    // 0x18039db4f: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x18039db54;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t483;
    *(uint8_t*)0x7fff001fee4e = t484;
    *(uint8_t*)0x7fff001fee4d = t485;
    *(uint8_t*)0x7fff001fee4c = t486;
    *(uint8_t*)0x7fff001fee4b = t487;
    *(uint8_t*)0x7fff001fee4a = t488;
    *(uint8_t*)0x7fff001fee49 = t489;
    *(uint64_t*)0x7fff001fee48 = v6777;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t490;
    *(uint8_t*)0x7fff001fee36 = t491;
    *(uint8_t*)0x7fff001fee35 = t492;
    *(uint8_t*)0x7fff001fee34 = t493;
    *(uint8_t*)0x7fff001fee33 = t494;
    *(uint8_t*)0x7fff001fee32 = t495;
    *(uint8_t*)0x7fff001fee31 = t496;
    *(uint64_t*)0x7fff001fee30 = v6831;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6895;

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
    *(uint8_t*)0x7fff001fee7f = t497;
    *(uint8_t*)0x7fff001fee7e = t498;
    *(uint8_t*)0x7fff001fee7d = t499;
    *(uint8_t*)0x7fff001fee7c = t500;
    *(uint8_t*)0x7fff001fee7b = t501;
    *(uint8_t*)0x7fff001fee7a = t502;
    *(uint8_t*)0x7fff001fee79 = t503;
    *(uint64_t*)0x7fff001fee78 = v6783;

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
    *(uint8_t*)0x7fff001fee2f = t504;
    *(uint8_t*)0x7fff001fee2e = t505;
    *(uint8_t*)0x7fff001fee2d = t506;
    *(uint8_t*)0x7fff001fee2c = t507;
    *(uint8_t*)0x7fff001fee2b = t508;
    *(uint8_t*)0x7fff001fee2a = t509;
    *(uint8_t*)0x7fff001fee29 = t510;
    *(uint64_t*)0x7fff001fee28 = v6909;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t511;
    *(uint8_t*)0x7fff001fee26 = t512;
    *(uint8_t*)0x7fff001fee25 = t513;
    *(uint8_t*)0x7fff001fee24 = t514;
    *(uint8_t*)0x7fff001fee23 = t515;
    *(uint8_t*)0x7fff001fee22 = t516;
    *(uint8_t*)0x7fff001fee21 = t517;
    *(uint64_t*)0x7fff001fee20 = v6811;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7020;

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
    *(uint64_t*)0x7fff001feeb8 = v6843;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t518;
    *(uint8_t*)0x7fff001feec6 = t519;
    *(uint8_t*)0x7fff001feec5 = t520;
    *(uint8_t*)0x7fff001feec4 = t521;
    *(uint8_t*)0x7fff001feec3 = t522;
    *(uint8_t*)0x7fff001feec2 = t523;
    *(uint8_t*)0x7fff001feec1 = t524;
    *(uint64_t*)0x7fff001feec0 = v6793;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6844;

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
    *(uint8_t*)0x7fff001feee7 = t525;
    *(uint8_t*)0x7fff001feee6 = t526;
    *(uint8_t*)0x7fff001feee5 = t527;
    *(uint8_t*)0x7fff001feee4 = t528;
    *(uint8_t*)0x7fff001feee3 = t529;
    *(uint8_t*)0x7fff001feee2 = t530;
    *(uint8_t*)0x7fff001feee1 = t531;
    *(uint64_t*)0x7fff001feee0 = v6799;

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
    *(uint8_t*)0x7fff001feeff = t532;
    *(uint8_t*)0x7fff001feefe = t533;
    *(uint8_t*)0x7fff001feefd = t534;
    *(uint8_t*)0x7fff001feefc = t535;
    *(uint8_t*)0x7fff001feefb = t536;
    *(uint8_t*)0x7fff001feefa = t537;
    *(uint8_t*)0x7fff001feef9 = t538;
    *(uint64_t*)0x7fff001feef8 = v6803;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t539;
    *(uint8_t*)0x7fff001fee36 = t540;
    *(uint8_t*)0x7fff001fee35 = t541;
    *(uint8_t*)0x7fff001fee34 = t542;
    *(uint8_t*)0x7fff001fee33 = t543;
    *(uint8_t*)0x7fff001fee32 = t544;
    *(uint8_t*)0x7fff001fee31 = t545;
    *(uint64_t*)0x7fff001fee30 = v7036;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7184;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t546;
    *(uint8_t*)0x7fff001fef0e = t547;
    *(uint8_t*)0x7fff001fef0d = t548;
    *(uint8_t*)0x7fff001fef0c = t549;
    *(uint8_t*)0x7fff001fef0b = t550;
    *(uint8_t*)0x7fff001fef0a = t551;
    *(uint8_t*)0x7fff001fef09 = t552;
    *(uint64_t*)0x7fff001fef08 = v6805;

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
    *(uint8_t*)0x7fff001fef37 = t553;
    *(uint8_t*)0x7fff001fef36 = t554;
    *(uint8_t*)0x7fff001fef35 = t555;
    *(uint8_t*)0x7fff001fef34 = t556;
    *(uint8_t*)0x7fff001fef33 = t557;
    *(uint8_t*)0x7fff001fef32 = t558;
    *(uint8_t*)0x7fff001fef31 = t559;
    *(uint64_t*)0x7fff001fef30 = v7033;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6813;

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
    *(uint8_t*)0x7fff001fef67 = t560;
    *(uint8_t*)0x7fff001fef66 = t561;
    *(uint8_t*)0x7fff001fef65 = t562;
    *(uint8_t*)0x7fff001fef64 = t563;
    *(uint8_t*)0x7fff001fef63 = t564;
    *(uint8_t*)0x7fff001fef62 = t565;
    *(uint8_t*)0x7fff001fef61 = t566;
    *(uint64_t*)0x7fff001fef60 = v6819;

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
    *(uint8_t*)0x7fff001fef7f = t567;
    *(uint8_t*)0x7fff001fef7e = t568;
    *(uint8_t*)0x7fff001fef7d = t569;
    *(uint8_t*)0x7fff001fef7c = t570;
    *(uint8_t*)0x7fff001fef7b = t571;
    *(uint8_t*)0x7fff001fef7a = t572;
    *(uint8_t*)0x7fff001fef79 = t573;
    *(uint64_t*)0x7fff001fef78 = v6823;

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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t574;
    *(uint8_t*)0x7fff001fefb6 = t575;
    *(uint8_t*)0x7fff001fefb5 = t576;
    *(uint8_t*)0x7fff001fefb4 = t577;
    *(uint8_t*)0x7fff001fefb3 = t578;
    *(uint8_t*)0x7fff001fefb2 = t579;
    *(uint8_t*)0x7fff001fefb1 = t580;
    *(uint64_t*)0x7fff001fefb0 = v7197;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t581;
    *(uint8_t*)0x7fff001fefbe = t582;
    *(uint8_t*)0x7fff001fefbd = t583;
    *(uint8_t*)0x7fff001fefbc = t584;
    *(uint8_t*)0x7fff001fefbb = t585;
    *(uint8_t*)0x7fff001fefba = t586;
    *(uint8_t*)0x7fff001fefb9 = t587;
    *(uint64_t*)0x7fff001fefb8 = v6833;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0xff;
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xff;
    *(uint64_t*)0x7fff001fefd0 = v6837;

    // 0x18039db5e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7463;

    // 0x180f77cdc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7496;

    // 0x180f77cea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7515;

    // 0x180f77cff: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7530;

    // 0x180756d4b: push rbp
    *(uint8_t*)0x7fff001fee37 = t581;
    *(uint8_t*)0x7fff001fee36 = t582;
    *(uint8_t*)0x7fff001fee35 = t583;
    *(uint8_t*)0x7fff001fee34 = t584;
    *(uint8_t*)0x7fff001fee33 = t585;
    *(uint8_t*)0x7fff001fee32 = t586;
    *(uint8_t*)0x7fff001fee31 = t587;
    *(uint64_t*)0x7fff001fee30 = v6833;

    // 0x180756d5b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xb6;
    *(uint64_t*)0x7fff001fedd0 = v7591;

    // 0x180756d7c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x71bf5d584fb70a3a;

    // 0x180756e5f: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v7625;

    // 0x180756e8c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t588;
    *(uint8_t*)0x7fff001fee06 = t589;
    *(uint8_t*)0x7fff001fee05 = t590;
    *(uint8_t*)0x7fff001fee04 = t591;
    *(uint8_t*)0x7fff001fee03 = t592;
    *(uint8_t*)0x7fff001fee02 = t593;
    *(uint8_t*)0x7fff001fee01 = t594;
    *(uint64_t*)0x7fff001fee00 = v7804;

    // 0x180756ebc: cmp r10, rcx
    *(bytes<0>*)<sym> = t595;

    // 0x180756ec7: and ecx, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x180756f1d: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t597;
    *(uint8_t*)0x7fff001fed8e = t598;
    *(uint8_t*)0x7fff001fed8d = t599;
    *(uint8_t*)0x7fff001fed8c = t600;
    *(uint8_t*)0x7fff001fed8b = t601;
    *(uint8_t*)0x7fff001fed8a = t602;
    *(uint8_t*)0x7fff001fed89 = t603;
    *(uint64_t*)0x7fff001fed88 = v8086;

    // 0x180756f31: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x2a;
    *(uint8_t*)0x7fff001fed66 = 0xd;
    *(uint8_t*)0x7fff001fed65 = 0x28;
    *(uint8_t*)0x7fff001fed64 = 0x7f;
    *(uint8_t*)0x7fff001fed63 = 0xf4;
    *(uint8_t*)0x7fff001fed62 = 0x8;
    *(uint8_t*)0x7fff001fed61 = 0x1f;
    *(uint64_t*)0x7fff001fed60 = v8106;

    // 0x180756f3b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xd5;
    *(uint8_t*)0x7fff001fed5e = 0xf2;
    *(uint8_t*)0x7fff001fed5d = 0xd7;
    *(uint8_t*)0x7fff001fed5c = 0x81;
    *(uint8_t*)0x7fff001fed5b = 0x8c;
    *(uint8_t*)0x7fff001fed5a = 0x31;
    *(uint8_t*)0x7fff001fed59 = 0xbb;
    *(uint64_t*)0x7fff001fed58 = v8124;

    // 0x180756f4f: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t604;
    *(uint8_t*)0x7fff001fede6 = t605;
    *(uint8_t*)0x7fff001fede5 = t606;
    *(uint8_t*)0x7fff001fede4 = t607;
    *(uint8_t*)0x7fff001fede3 = t608;
    *(uint8_t*)0x7fff001fede2 = t609;
    *(uint8_t*)0x7fff001fede1 = t610;
    *(uint64_t*)0x7fff001fede0 = v8004;

    // 0x180756f57: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t611;
    *(uint8_t*)0x7fff001fed6e = t612;
    *(uint8_t*)0x7fff001fed6d = t613;
    *(uint8_t*)0x7fff001fed6c = t614;
    *(uint8_t*)0x7fff001fed6b = t615;
    *(uint8_t*)0x7fff001fed6a = t616;
    *(uint8_t*)0x7fff001fed69 = t617;
    *(uint64_t*)0x7fff001fed68 = v8164;

    // 0x180756f6c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t618;
    *(uint8_t*)0x7fff001fed76 = t619;
    *(uint8_t*)0x7fff001fed75 = t620;
    *(uint8_t*)0x7fff001fed74 = t621;
    *(uint8_t*)0x7fff001fed73 = t622;
    *(uint8_t*)0x7fff001fed72 = t623;
    *(uint8_t*)0x7fff001fed71 = t624;
    *(uint64_t*)0x7fff001fed70 = v8189;

    // 0x180756f73: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t625;
    *(uint8_t*)0x7fff001fed86 = t626;
    *(uint8_t*)0x7fff001fed85 = t627;
    *(uint8_t*)0x7fff001fed84 = t628;
    *(uint8_t*)0x7fff001fed83 = t629;
    *(uint8_t*)0x7fff001fed82 = t630;
    *(uint8_t*)0x7fff001fed81 = t631;
    *(uint64_t*)0x7fff001fed80 = v8179;

    // 0x180756f7e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xe5;
    *(uint8_t*)0x7fff001fedde = 0x1d;
    *(uint8_t*)0x7fff001feddd = 0x24;
    *(uint8_t*)0x7fff001feddc = 0xb;
    *(uint8_t*)0x7fff001feddb = 0x80;
    *(uint8_t*)0x7fff001fedda = 0xe5;
    *(uint8_t*)0x7fff001fedd9 = 0xd2;
    *(uint64_t*)0x7fff001fedd8 = v8219;

    // 0x180756f87: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t632;
    *(uint8_t*)0x7fff001fedbe = t633;
    *(uint8_t*)0x7fff001fedbd = t634;
    *(uint8_t*)0x7fff001fedbc = t635;
    *(uint8_t*)0x7fff001fedbb = t636;
    *(uint8_t*)0x7fff001fedba = t637;
    *(uint8_t*)0x7fff001fedb9 = t638;
    *(uint64_t*)0x7fff001fedb8 = v8232;

    // 0x180756f90: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t639;
    *(uint8_t*)0x7fff001feda6 = t640;
    *(uint8_t*)0x7fff001feda5 = t641;
    *(uint8_t*)0x7fff001feda4 = t642;
    *(uint8_t*)0x7fff001feda3 = t643;
    *(uint8_t*)0x7fff001feda2 = t644;
    *(uint8_t*)0x7fff001feda1 = t645;
    *(uint64_t*)0x7fff001feda0 = v8245;

    // 0x180756f9f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t646;
    *(uint8_t*)0x7fff001fee0e = t647;
    *(uint8_t*)0x7fff001fee0d = t648;
    *(uint8_t*)0x7fff001fee0c = t649;
    *(uint8_t*)0x7fff001fee0b = t650;
    *(uint8_t*)0x7fff001fee0a = t651;
    *(uint8_t*)0x7fff001fee09 = t652;
    *(uint64_t*)0x7fff001fee08 = v8258;

    // 0x180756fab: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t653;
    *(uint8_t*)0x7fff001fed56 = t654;
    *(uint8_t*)0x7fff001fed55 = t655;
    *(uint8_t*)0x7fff001fed54 = t656;
    *(uint8_t*)0x7fff001fed53 = t657;
    *(uint8_t*)0x7fff001fed52 = t658;
    *(uint8_t*)0x7fff001fed51 = t659;
    *(uint64_t*)0x7fff001fed50 = v8271;

    // 0x180756fba: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t660;
    *(uint8_t*)0x7fff001fee26 = t661;
    *(uint8_t*)0x7fff001fee25 = t662;
    *(uint8_t*)0x7fff001fee24 = t663;
    *(uint8_t*)0x7fff001fee23 = t664;
    *(uint8_t*)0x7fff001fee22 = t665;
    *(uint8_t*)0x7fff001fee21 = t666;
    *(uint64_t*)0x7fff001fee20 = v8284;

    // 0x180756fd1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t667;
    *(uint8_t*)0x7fff001fed7e = t668;
    *(uint8_t*)0x7fff001fed7d = t669;
    *(uint8_t*)0x7fff001fed7c = t670;
    *(uint8_t*)0x7fff001fed7b = t671;
    *(uint8_t*)0x7fff001fed7a = t672;
    *(uint8_t*)0x7fff001fed79 = t673;
    *(uint64_t*)0x7fff001fed78 = v8303;

    // 0x180756ff7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe5fe081623c0c4df;

    // 0x180756ffa: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18075700b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe5fe081623c0c4e0;

    // 0x180757011: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v7606;

    // 0x180757076: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8490;

    // 0x18075709e: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1807570bd: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v7459;

    // 0x180757129: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc45908cbada3c1fe;

    // 0x180757136: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180757144: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8718;

    // 0x18075717a: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x95;
    *(uint8_t*)0x7fff001fedb6 = 0x97;
    *(uint8_t*)0x7fff001fedb5 = 0xbe;
    *(uint8_t*)0x7fff001fedb4 = 0x40;
    *(uint8_t*)0x7fff001fedb3 = 0xca;
    *(uint8_t*)0x7fff001fedb2 = 0xd;
    *(uint8_t*)0x7fff001fedb1 = 0x8f;
    *(uint64_t*)0x7fff001fedb0 = v8789;

    // 0x1807571c6: cmp rdi, rax
    *(bytes<0>*)<sym> = t674;

    // 0x1807571c9: adc r10d, 0
    *(bytes<0>*)<sym> = t675;

    // 0x1807571cd: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x2b8309172;

    // 0x1807571d1: adc r10d, -1
    *(bytes<0>*)<sym> = t676;

    // 0x1807571d5: sub r10d, esi
    *(bytes<0>*)<sym> = t677;

    // 0x1807572c9: cmp r9, rcx
    *(bytes<0>*)<sym> = t678;

    // 0x18075730b: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9285;

    // 0x180757319: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t679;
    *(uint8_t*)0x7fff001fed9e = t680;
    *(uint8_t*)0x7fff001fed9d = t681;
    *(uint8_t*)0x7fff001fed9c = t682;
    *(uint8_t*)0x7fff001fed9b = t683;
    *(uint8_t*)0x7fff001fed9a = t684;
    *(uint8_t*)0x7fff001fed99 = t685;
    *(uint64_t*)0x7fff001fed98 = v9314;

    // 0x180757401: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9574;

    // 0x18075744e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2c58cf94b7097da7;

    // 0x1807574b7: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9726;

    // 0x1807574c2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t686;
    *(uint8_t*)0x7fff001fee16 = t687;
    *(uint8_t*)0x7fff001fee15 = t688;
    *(uint8_t*)0x7fff001fee14 = t689;
    *(uint8_t*)0x7fff001fee13 = t690;
    *(uint8_t*)0x7fff001fee12 = t691;
    *(uint8_t*)0x7fff001fee11 = t692;
    *(uint64_t*)0x7fff001fee10 = v9828;

    // 0x1807574dc: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t686;
    *(uint8_t*)0x7fff001fee46 = t687;
    *(uint8_t*)0x7fff001fee45 = t688;
    *(uint8_t*)0x7fff001fee44 = t689;
    *(uint8_t*)0x7fff001fee43 = t690;
    *(uint8_t*)0x7fff001fee42 = t691;
    *(uint8_t*)0x7fff001fee41 = t692;
    *(uint64_t*)0x7fff001fee40 = v9828;

    // 0x1807574e0: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t693;
    *(uint8_t*)0x7fff001fee4e = t694;
    *(uint8_t*)0x7fff001fee4d = t695;
    *(uint8_t*)0x7fff001fee4c = t696;
    *(uint8_t*)0x7fff001fee4b = t697;
    *(uint8_t*)0x7fff001fee4a = t698;
    *(uint8_t*)0x7fff001fee49 = t699;
    *(uint64_t*)0x7fff001fee48 = v9868;

    // 0x180757528: and edi, 0x41a50f5
    *(bytes<0>*)<sym> = t700;

    // 0x18075752e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t701;

    // 0x180757531: adc ecx, 0
    *(bytes<0>*)<sym> = t702;

    // 0x180757537: cmp rsi, rax
    *(bytes<0>*)<sym> = t703;

    // 0x18075753a: sbb ecx, edi
    *(bytes<0>*)<sym> = t704;

    // 0x18075753c: add ecx, 0x20d287a
    *(bytes<0>*)<sym> = t705;

    // 0x18075755a: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t706;
    *(uint8_t*)0x7fff001fee7e = t707;
    *(uint8_t*)0x7fff001fee7d = t708;
    *(uint8_t*)0x7fff001fee7c = t709;
    *(uint8_t*)0x7fff001fee7b = t710;
    *(uint8_t*)0x7fff001fee7a = t711;
    *(uint8_t*)0x7fff001fee79 = t712;
    *(uint64_t*)0x7fff001fee78 = v10047;

    // 0x1807575a6: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1807575c0: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t713;
    *(uint8_t*)0x7fff001fee1e = t714;
    *(uint8_t*)0x7fff001fee1d = t715;
    *(uint8_t*)0x7fff001fee1c = t716;
    *(uint8_t*)0x7fff001fee1b = t717;
    *(uint8_t*)0x7fff001fee1a = t718;
    *(uint8_t*)0x7fff001fee19 = t719;
    *(uint64_t*)0x7fff001fee18 = v10176;

    // 0x180757613: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t720;
    *(uint8_t*)0x7fff001fee06 = t721;
    *(uint8_t*)0x7fff001fee05 = t722;
    *(uint8_t*)0x7fff001fee04 = t723;
    *(uint8_t*)0x7fff001fee03 = t724;
    *(uint8_t*)0x7fff001fee02 = t725;
    *(uint8_t*)0x7fff001fee01 = t726;
    *(uint64_t*)0x7fff001fee00 = v10266;

    // 0x18075763e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10323;

    // 0x180757661: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10354;

    // 0x1807576e5: mov qword ptr [rcx + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t727;
    *(uint8_t*)0x7fff001feebe = t728;
    *(uint8_t*)0x7fff001feebd = t729;
    *(uint8_t*)0x7fff001feebc = t730;
    *(uint8_t*)0x7fff001feebb = t731;
    *(uint8_t*)0x7fff001feeba = t732;
    *(uint8_t*)0x7fff001feeb9 = t733;
    *(uint64_t*)0x7fff001feeb8 = v10506;

    // 0x18075770a: mov qword ptr [rcx + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t734;
    *(uint8_t*)0x7fff001feec6 = t735;
    *(uint8_t*)0x7fff001feec5 = t736;
    *(uint8_t*)0x7fff001feec4 = t737;
    *(uint8_t*)0x7fff001feec3 = t738;
    *(uint8_t*)0x7fff001feec2 = t739;
    *(uint8_t*)0x7fff001feec1 = t740;
    *(uint64_t*)0x7fff001feec0 = v10585;

    // 0x180757773: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t741;
    *(uint8_t*)0x7fff001fef36 = t742;
    *(uint8_t*)0x7fff001fef35 = t743;
    *(uint8_t*)0x7fff001fef34 = t744;
    *(uint8_t*)0x7fff001fef33 = t745;
    *(uint8_t*)0x7fff001fef32 = t746;
    *(uint8_t*)0x7fff001fef31 = t747;
    *(uint64_t*)0x7fff001fef30 = v10693;

    // 0x18075777e: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t748;
    *(uint8_t*)0x7fff001fef66 = t749;
    *(uint8_t*)0x7fff001fef65 = t750;
    *(uint8_t*)0x7fff001fef64 = t751;
    *(uint8_t*)0x7fff001fef63 = t752;
    *(uint8_t*)0x7fff001fef62 = t753;
    *(uint8_t*)0x7fff001fef61 = t754;
    *(uint64_t*)0x7fff001fef60 = v10708;

    // 0x1807577ae: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t755;
    *(uint8_t*)0x7fff001fefb6 = t756;
    *(uint8_t*)0x7fff001fefb5 = t757;
    *(uint8_t*)0x7fff001fefb4 = t758;
    *(uint8_t*)0x7fff001fefb3 = t759;
    *(uint8_t*)0x7fff001fefb2 = t760;
    *(uint8_t*)0x7fff001fefb1 = t761;
    *(uint64_t*)0x7fff001fefb0 = v10761;

    // 0x180757838: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t762;
    *(uint8_t*)0x7fff001fefde = t763;
    *(uint8_t*)0x7fff001fefdd = t764;
    *(uint8_t*)0x7fff001fefdc = t765;
    *(uint8_t*)0x7fff001fefdb = t766;
    *(uint8_t*)0x7fff001fefda = t767;
    *(uint8_t*)0x7fff001fefd9 = t768;
    *(uint64_t*)0x7fff001fefd8 = v10930;

    // 0x180757853: mov qword ptr [r8 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t769;
    *(uint8_t*)0x7fff001fefe6 = t770;
    *(uint8_t*)0x7fff001fefe5 = t771;
    *(uint8_t*)0x7fff001fefe4 = t772;
    *(uint8_t*)0x7fff001fefe3 = t773;
    *(uint8_t*)0x7fff001fefe2 = t774;
    *(uint8_t*)0x7fff001fefe1 = t775;
    *(uint64_t*)0x7fff001fefe0 = v10959;
```
