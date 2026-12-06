# Devirtualized pseudocode — chain driver_14045d9ca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045d9ca` |
| seed | `0x6ba3060f5c4252dc` |
| insns_emulated | `4000` |
| expected_insns | `1010` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14006c9ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2900 |
| raw mem_writes | 7682 |
| stmts after lifting | 10582 |
| constant-only writes before fold | 7632 |
| constant-only writes after fold  | 7632 |
| byte-stores coalesced | 881 |
| stmts killed by DCE | 6533 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001fefa8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001fecd0
   r13 = 0x7fff001fec90
   rsp = 0x7fff001fec90
   rip = 0x14006c9be
```

## CSE common sub-expressions

```
    t1 = (0x1 + v2792)
    t2 = (v2792 >> 0x25)
    t3 = (v2827 & v2818)
    t4 = zext<?>(v2844)
    t5 = (v2845 << 0x25)
    t6 = (v2853 | v2829)
    t7 = zext<?>(v2873)
    t8 = zext<?>(v2876)
    t9 = (v2886 ^ v2884)
   t10 = (v2888 * v2884)
   t11 = (v2899 >> 0x3c)
   t12 = (v2908 >> 0x20)
   t13 = (v2910 >> (zext<64>(extract<7:0>(v2901)) & 0x3f))
   t14 = (v2869 - v2860)
   t15 = (v2917 ^ v2895)
   t16 = (v2932 * v2884)
   t17 = (v2945 ^ v2943)
   t18 = (v2947 * v2943)
   t19 = (v2958 >> 0x3c)
   t20 = (v2967 >> 0x20)
   t21 = (v2969 >> (zext<64>(extract<7:0>(v2960)) & 0x3f))
   t22 = (v2976 ^ v2954)
   t23 = (v2983 * v2943)
   t24 = (v2990 ^ v2939)
   t25 = (v3001 ^ v2994)
   t26 = (v3012 ^ v3010)
   t27 = (v3014 * v3010)
   t28 = (v3025 >> 0x3c)
   t29 = (v3034 >> 0x20)
   t30 = (v3036 >> (zext<64>(extract<7:0>(v3027)) & 0x3f))
   t31 = (v3043 ^ v3021)
   t32 = (v3050 * v3010)
   t33 = (v3057 ^ v2939)
   t34 = (v3081 ^ v3061)
   t35 = (v3083 | v3003)
   t36 = concat(0x0, ((v3102 == 1) ? 0x1 : 0x0))
   t37 = (v3108 ^ v3106)
   t38 = (v3110 * v3106)
   t39 = (v3121 >> 0x3c)
   t40 = (v3130 >> 0x20)
   t41 = (v3132 >> (zext<64>(extract<7:0>(v3123)) & 0x3f))
   t42 = (v3139 ^ v3117)
   t43 = (v3148 * v3106)
   t44 = (v3155 ^ v3068)
   t45 = concat(0x0, ((v3174 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3180)
   t47 = (v2924 * v3181)
   t48 = (v3256 - v2860)
   t49 = (v2860 + v3199)
   t50 = (v3260 - v3199)
   t51 = (v3835 - v3837)
   t52 = (v3839 - v3828)
   t53 = (v3855 + v3847)
   t54 = (v3959 - v3869)
   t55 = (v3963 + v3828)
   t56 = (v3979 + v3971)
   t57 = (v2877 ^ v4941)
   t58 = (v4943 * v4941)
   t59 = (v4954 >> 0x3c)
   t60 = (v4963 >> 0x20)
   t61 = (v4965 >> (zext<64>(extract<7:0>(v4956)) & 0x3f))
   t62 = (v4972 ^ v4950)
   t63 = (v4979 * v4941)
   t64 = (v4986 ^ v2939)
   t65 = (v5001 ^ v4997)
   t66 = (v5003 * v4997)
   t67 = (v5014 >> 0x3c)
   t68 = (v5023 >> 0x20)
   t69 = (v5025 >> (zext<64>(extract<7:0>(v5016)) & 0x3f))
   t70 = (v5039 + v4990)
   t71 = (v5032 ^ v5010)
   t72 = (v5060 * v4997)
   t73 = (v5073 ^ v5071)
   t74 = (v5075 * v5071)
   t75 = (v5086 >> 0x3c)
   t76 = (v5095 >> 0x20)
   t77 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
   t78 = (v5104 ^ v5082)
   t79 = (v5111 * v5071)
   t80 = (v5118 ^ v5067)
   t81 = (v5129 ^ v5122)
   t82 = (v5140 ^ v5138)
   t83 = (v5142 * v5138)
   t84 = (v5153 >> 0x3c)
   t85 = (v5162 >> 0x20)
   t86 = (v5164 >> (zext<64>(extract<7:0>(v5155)) & 0x3f))
   t87 = (v5171 ^ v5149)
   t88 = (v5178 * v5138)
   t89 = (v5185 ^ v5067)
   t90 = (v5196 ^ v5189)
   t91 = (v5041 - v5205)
   t92 = (v5209 * v3181)
   t93 = (v5198 | v5131)
   t94 = concat(0x0, ((v5233 == 1) ? 0x1 : 0x0))
   t95 = (v5239 ^ v5237)
   t96 = (v5241 * v5237)
   t97 = (v5252 >> 0x3c)
   t98 = (v5261 >> 0x20)
   t99 = (v5263 >> (zext<64>(extract<7:0>(v5254)) & 0x3f))
  t100 = (v5270 ^ v5248)
  t101 = (v5277 * v5237)
  t102 = (v5284 ^ v5067)
  t103 = concat(0x0, ((v5303 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5309)
  t105 = (v5332 ^ v5330)
  t106 = (v5334 * v5330)
  t107 = (v5345 >> 0x3c)
  t108 = (v5354 >> 0x20)
  t109 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
  t110 = (v5363 ^ v5341)
  t111 = (v5370 * v5330)
  t112 = (v5377 ^ v5067)
  t113 = (v5217 + v5205)
  t114 = (v5407 - v5399)
  t115 = (v5417 + v5409)
  t116 = (v5419 * v5317)
  t117 = (v5431 - v5399)
  t118 = (v5433 - v5427)
  t119 = (v5938 - v5399)
  t120 = (v5940 - v5427)
  t121 = (v5948 - v5573)
  t122 = (v5964 + v5956)
  t123 = (v6065 - v5399)
  t124 = (v6067 - v5427)
  t125 = (v6075 - v5573)
  t126 = (v6099 + v6091)
  t127 = (v6091 - v6109)
  t128 = (v6121 + v6113)
  t129 = (v5399 + v3312)
  t130 = (v6131 + v5427)
  t131 = (v6139 + v5573)
  t132 = (v6155 + v6109)
  t133 = (v6171 + v6163)
  t134 = -(v6217)
  t135 = (v6229 + v6259)
  t136 = -(v6259)
  t137 = -(v6295)
  t138 = (v6307 + v6337)
  t139 = -(v6337)
  t140 = -(v6382)
  t141 = (v6394 + v6526)
  t142 = -(v6526)
  t143 = (v6988 + v6986)
  t144 = (v6990 + v6971)
  t145 = (v7101 * v7094)
  t146 = (v7107 * v7094)
  t147 = (v7094 * v6992)
  t148 = (v7088 - v7113)
  t149 = (v7125 + v7117)
  t150 = (v7149 - v7145)
  t151 = (v7151 * v7092)
  t152 = (v7159 + v7145)
  t153 = (v7171 - v7163)
  t154 = (v7181 + v7173)
  t155 = (v7183 * v7191)
  t156 = (v7197 - v7163)
  t157 = (v7199 - v7193)
  t158 = (v7221 - v7163)
  t159 = (v7223 - v7193)
  t160 = (v7233 - v7217)
  t161 = (v7249 + v7241)
  t162 = (v7127 * v7191)
  t163 = (v7263 + v7109)
  t164 = (v7265 * v7191)
  t165 = (v7109 - v7273)
  t166 = (v7302 + v7294)
  t167 = (v7294 - v7312)
  t168 = (v7326 + v7318)
  t169 = (v6992 - v7113)
  t170 = (v7354 - v7259)
  t171 = (v7374 * v3416)
  t172 = (v7376 - v7113)
  t173 = (v7380 + v6971)
  t174 = (v7388 - v7259)
  t175 = (v7396 - v7370)
  t176 = (v7404 + v7412)
  t177 = (v7113 + v6954)
  t178 = (v7422 + v7259)
  t179 = (v7430 + v7370)
  t180 = (v7446 + v7438)
  t181 = (v7494 - v7492)
  t182 = (v7496 - v7485)
  t183 = (v7514 + v7512)
  t184 = (v7485 + v7492)
  t185 = (v7554 + v7546)
  t186 = (v7583 - v7231)
  t187 = (v7585 - v7193)
  t188 = (v7593 - v7217)
  t189 = (v7619 + v7617)
  t190 = (v7231 + v7629)
  t191 = (v7631 + v7193)
  t192 = (v7639 + v7217)
  t193 = (v7663 + v7655)
  t194 = (v7733 + v7725)
  t195 = (v7725 - v7743)
  t196 = (v7747 + v7755)
  t197 = (v7103 + v3377)
  t198 = (v7769 + v7273)
  t199 = (v7777 + v7312)
  t200 = (v7793 + v7743)
  t201 = (v7817 + v7809)
  t202 = (v7819 + v6194)
  t203 = zext<?>(v8643)
  t204 = zext<?>(v8720)
  t205 = zext<?>(v8797)
  t206 = zext<?>(v8950)
  t207 = zext<?>(v9179)
  t208 = zext<?>(v9218)
  t209 = zext<?>(v9295)
  t210 = zext<?>(v9410)
  t211 = zext<?>(v9449)
  t212 = zext<?>(v9488)
  t213 = zext<?>(v9838)
  t214 = zext<?>(v9841)
  t215 = zext<?>(v9865)
  t216 = ((v9919 == 0) ? v9892 : v9921)
  t217 = zext<?>(v9936)
  t218 = ((v9919 == 0) ? v9937 : v9644)
  t219 = ((v9919 == 1) ? v9646 : v9952)
  t220 = (v9866 + v9978)
  t221 = ((v9919 == 1) ? v9661 : v9866)
  t222 = ((v9919 == 0) ? v9646 : v9680)
  t223 = ((v9919 == 1) ? v9682 : v9821)
  t224 = ((v9919 == 1) ? v9695 : v9646)
  t225 = ((v9919 == 1) ? v9978 : v9980)
  t226 = ((v9919 == 0) ? v9904 : v9906)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2403)
  t291 = extract<55:48>(v2403)
  t292 = extract<47:40>(v2403)
  t293 = extract<39:32>(v2403)
  t294 = extract<31:24>(v2403)
  t295 = extract<23:16>(v2403)
  t296 = extract<15:8>(v2403)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v2792)
  t312 = extract<55:48>(v2792)
  t313 = extract<47:40>(v2792)
  t314 = extract<39:32>(v2792)
  t315 = extract<31:24>(v2792)
  t316 = extract<23:16>(v2792)
  t317 = extract<15:8>(v2792)
  t318 = extract<63:56>(v2805)
  t319 = extract<55:48>(v2805)
  t320 = extract<47:40>(v2805)
  t321 = extract<39:32>(v2805)
  t322 = extract<31:24>(v2805)
  t323 = extract<23:16>(v2805)
  t324 = extract<15:8>(v2805)
  t325 = (v2829 - 0x1)
  t326 = (extract<31:0>(v2820) + zext<?>(v2838))
  t327 = extract<31:0>(v2805)
  t328 = (v2873 & 0x3)
  t329 = extract<63:56>(v2939)
  t330 = extract<55:48>(v2939)
  t331 = extract<47:40>(v2939)
  t332 = extract<39:32>(v2939)
  t333 = extract<31:24>(v2939)
  t334 = extract<23:16>(v2939)
  t335 = extract<15:8>(v2939)
  t336 = (v3159 - v3166)
  t337 = (extract<31:0>(v3178) & extract<31:0>(v3104))
  t338 = extract<63:56>(v3181)
  t339 = extract<55:48>(v3181)
  t340 = extract<47:40>(v3181)
  t341 = extract<39:32>(v3181)
  t342 = extract<31:24>(v3180)
  t343 = extract<23:16>(v3180)
  t344 = extract<15:8>(v3180)
  t345 = extract<63:56>(v3325)
  t346 = extract<55:48>(v3325)
  t347 = extract<47:40>(v3325)
  t348 = extract<39:32>(v3325)
  t349 = extract<31:24>(v3325)
  t350 = extract<23:16>(v3325)
  t351 = extract<15:8>(v3325)
  t352 = extract<63:56>(v3338)
  t353 = extract<55:48>(v3338)
  t354 = extract<47:40>(v3338)
  t355 = extract<39:32>(v3338)
  t356 = extract<31:24>(v3338)
  t357 = extract<23:16>(v3338)
  t358 = extract<15:8>(v3338)
  t359 = extract<63:56>(v3390)
  t360 = extract<55:48>(v3390)
  t361 = extract<47:40>(v3390)
  t362 = extract<39:32>(v3390)
  t363 = extract<31:24>(v3390)
  t364 = extract<23:16>(v3390)
  t365 = extract<15:8>(v3390)
  t366 = extract<63:56>(v3416)
  t367 = extract<55:48>(v3416)
  t368 = extract<47:40>(v3416)
  t369 = extract<39:32>(v3416)
  t370 = extract<31:24>(v3416)
  t371 = extract<23:16>(v3416)
  t372 = extract<15:8>(v3416)
  t373 = extract<63:56>(v3429)
  t374 = extract<55:48>(v3429)
  t375 = extract<47:40>(v3429)
  t376 = extract<39:32>(v3429)
  t377 = extract<31:24>(v3429)
  t378 = extract<23:16>(v3429)
  t379 = extract<15:8>(v3429)
  t380 = extract<63:56>(v4011)
  t381 = extract<55:48>(v4011)
  t382 = extract<47:40>(v4011)
  t383 = extract<39:32>(v4011)
  t384 = extract<31:24>(v4011)
  t385 = extract<23:16>(v4011)
  t386 = extract<15:8>(v4011)
  t387 = extract<63:56>(v4701)
  t388 = extract<55:48>(v4701)
  t389 = extract<47:40>(v4701)
  t390 = extract<39:32>(v4701)
  t391 = extract<31:24>(v4701)
  t392 = extract<23:16>(v4701)
  t393 = extract<15:8>(v4701)
  t394 = extract<63:56>(v5041)
  t395 = extract<55:48>(v5041)
  t396 = extract<47:40>(v5041)
  t397 = extract<39:32>(v5041)
  t398 = extract<31:24>(v5041)
  t399 = extract<23:16>(v5041)
  t400 = extract<15:8>(v5041)
  t401 = (v5288 - v5295)
  t402 = (extract<31:0>(v5307) & extract<31:0>(v5235))
  t403 = extract<63:56>(v5310)
  t404 = extract<55:48>(v5310)
  t405 = extract<47:40>(v5310)
  t406 = extract<39:32>(v5310)
  t407 = extract<31:24>(v5309)
  t408 = extract<23:16>(v5309)
  t409 = extract<15:8>(v5309)
  t410 = extract<63:56>(v5381)
  t411 = extract<55:48>(v5381)
  t412 = extract<47:40>(v5381)
  t413 = extract<39:32>(v5381)
  t414 = extract<31:24>(v5381)
  t415 = extract<23:16>(v5381)
  t416 = extract<15:8>(v5381)
  t417 = extract<63:56>(v6194)
  t418 = extract<55:48>(v6194)
  t419 = extract<47:40>(v6194)
  t420 = extract<39:32>(v6194)
  t421 = extract<31:24>(v6194)
  t422 = extract<23:16>(v6194)
  t423 = extract<15:8>(v6194)
  t424 = extract<63:56>(v7016)
  t425 = extract<55:48>(v7016)
  t426 = extract<47:40>(v7016)
  t427 = extract<39:32>(v7016)
  t428 = extract<31:24>(v7016)
  t429 = extract<23:16>(v7016)
  t430 = extract<15:8>(v7016)
  t431 = extract<63:56>(v6285)
  t432 = extract<55:48>(v6285)
  t433 = extract<47:40>(v6285)
  t434 = extract<39:32>(v6285)
  t435 = extract<31:24>(v6285)
  t436 = extract<23:16>(v6285)
  t437 = extract<15:8>(v6285)
  t438 = extract<63:56>(v6361)
  t439 = extract<55:48>(v6361)
  t440 = extract<47:40>(v6361)
  t441 = extract<39:32>(v6361)
  t442 = extract<31:24>(v6361)
  t443 = extract<23:16>(v6361)
  t444 = extract<15:8>(v6361)
  t445 = extract<63:56>(v6550)
  t446 = extract<55:48>(v6550)
  t447 = extract<47:40>(v6550)
  t448 = extract<39:32>(v6550)
  t449 = extract<31:24>(v6550)
  t450 = extract<23:16>(v6550)
  t451 = extract<15:8>(v6550)
  t452 = extract<63:56>(v6948)
  t453 = extract<55:48>(v6948)
  t454 = extract<47:40>(v6948)
  t455 = extract<39:32>(v6948)
  t456 = extract<31:24>(v6948)
  t457 = extract<23:16>(v6948)
  t458 = extract<15:8>(v6948)
  t459 = extract<63:56>(v7273)
  t460 = extract<55:48>(v7273)
  t461 = extract<47:40>(v7273)
  t462 = extract<39:32>(v7273)
  t463 = extract<31:24>(v7273)
  t464 = extract<23:16>(v7273)
  t465 = extract<15:8>(v7273)
  t466 = extract<63:56>(v7462)
  t467 = extract<55:48>(v7462)
  t468 = extract<47:40>(v7462)
  t469 = extract<39:32>(v7462)
  t470 = extract<31:24>(v7462)
  t471 = extract<23:16>(v7462)
  t472 = extract<15:8>(v7462)
  t473 = extract<63:56>(v7564)
  t474 = extract<55:48>(v7564)
  t475 = extract<47:40>(v7564)
  t476 = extract<39:32>(v7564)
  t477 = extract<31:24>(v7564)
  t478 = extract<23:16>(v7564)
  t479 = extract<15:8>(v7564)
  t480 = extract<63:56>(v7677)
  t481 = extract<55:48>(v7677)
  t482 = extract<47:40>(v7677)
  t483 = extract<39:32>(v7677)
  t484 = extract<31:24>(v7677)
  t485 = extract<23:16>(v7677)
  t486 = extract<15:8>(v7677)
  t487 = extract<63:56>(v7863)
  t488 = extract<55:48>(v7863)
  t489 = extract<47:40>(v7863)
  t490 = extract<39:32>(v7863)
  t491 = extract<31:24>(v7863)
  t492 = extract<23:16>(v7863)
  t493 = extract<15:8>(v7863)
  t494 = extract<63:56>(v7869)
  t495 = extract<55:48>(v7869)
  t496 = extract<47:40>(v7869)
  t497 = extract<39:32>(v7869)
  t498 = extract<31:24>(v7869)
  t499 = extract<23:16>(v7869)
  t500 = extract<15:8>(v7869)
  t501 = extract<63:56>(v7875)
  t502 = extract<55:48>(v7875)
  t503 = extract<47:40>(v7875)
  t504 = extract<39:32>(v7875)
  t505 = extract<31:24>(v7875)
  t506 = extract<23:16>(v7875)
  t507 = extract<15:8>(v7875)
  t508 = extract<63:56>(v7883)
  t509 = extract<55:48>(v7883)
  t510 = extract<47:40>(v7883)
  t511 = extract<39:32>(v7883)
  t512 = extract<31:24>(v7883)
  t513 = extract<23:16>(v7883)
  t514 = extract<15:8>(v7883)
  t515 = extract<63:56>(v7913)
  t516 = extract<55:48>(v7913)
  t517 = extract<47:40>(v7913)
  t518 = extract<39:32>(v7913)
  t519 = extract<31:24>(v7913)
  t520 = extract<23:16>(v7913)
  t521 = extract<15:8>(v7913)
  t522 = extract<63:56>(v7893)
  t523 = extract<55:48>(v7893)
  t524 = extract<47:40>(v7893)
  t525 = extract<39:32>(v7893)
  t526 = extract<31:24>(v7893)
  t527 = extract<23:16>(v7893)
  t528 = extract<15:8>(v7893)
  t529 = extract<63:56>(v7897)
  t530 = extract<55:48>(v7897)
  t531 = extract<47:40>(v7897)
  t532 = extract<39:32>(v7897)
  t533 = extract<31:24>(v7897)
  t534 = extract<23:16>(v7897)
  t535 = extract<15:8>(v7897)
  t536 = extract<63:56>(v7899)
  t537 = extract<55:48>(v7899)
  t538 = extract<47:40>(v7899)
  t539 = extract<39:32>(v7899)
  t540 = extract<31:24>(v7899)
  t541 = extract<23:16>(v7899)
  t542 = extract<15:8>(v7899)
  t543 = extract<63:56>(v7905)
  t544 = extract<55:48>(v7905)
  t545 = extract<47:40>(v7905)
  t546 = extract<39:32>(v7905)
  t547 = extract<31:24>(v7905)
  t548 = extract<23:16>(v7905)
  t549 = extract<15:8>(v7905)
  t550 = extract<63:56>(v8285)
  t551 = extract<55:48>(v8285)
  t552 = extract<47:40>(v8285)
  t553 = extract<39:32>(v8285)
  t554 = extract<31:24>(v8285)
  t555 = extract<23:16>(v8285)
  t556 = extract<15:8>(v8285)
  t557 = extract<63:56>(v7915)
  t558 = extract<55:48>(v7915)
  t559 = extract<47:40>(v7915)
  t560 = extract<39:32>(v7915)
  t561 = extract<31:24>(v7915)
  t562 = extract<23:16>(v7915)
  t563 = extract<15:8>(v7915)
  t564 = extract<63:56>(v7919)
  t565 = extract<55:48>(v7919)
  t566 = extract<47:40>(v7919)
  t567 = extract<39:32>(v7919)
  t568 = extract<31:24>(v7919)
  t569 = extract<23:16>(v7919)
  t570 = extract<15:8>(v7919)
  t571 = concat(v7976, v7977, v7978, v7979, v7980, v7981, v7982, v7983, v7957, v7958, v7959, v7960, v7961, v7962, v7963, v7964)
  t572 = concat(v8006, v8007, v8008, v8009, v8010, v8011, v8012, v8013, v7987, v7988, v7989, v7990, v7991, v7992, v7993, v7994)
  t573 = concat(v8047, v8048, v8049, v8050, v8051, v8052, v8053, v8054, v8036, v8037, v8038, v8039, v8040, v8041, v8042, v8043)
  t574 = concat(v8153, v8154, v8155, v8156, v8157, v8158, v8159, v8160, v8115, v8116, v8117, v8118, v8119, v8120, v8121, v8122)
  t575 = concat(v8343, v8344, v8345, v8346, v8347, v8348, v8349, v8350, v8332, v8333, v8334, v8335, v8336, v8337, v8338, v8339)
  t576 = concat(v8365, v8366, v8367, v8368, v8369, v8370, v8371, v8372, v8354, v8355, v8356, v8357, v8358, v8359, v8360, v8361)
  t577 = concat(v8406, v8407, v8408, v8409, v8410, v8411, v8412, v8413, v8387, v8388, v8389, v8390, v8391, v8392, v8393, v8394)
  t578 = concat(v8466, v8467, v8468, v8469, v8470, v8471, v8472, v8473, v8447, v8448, v8449, v8450, v8451, v8452, v8453, v8454)
  t579 = concat(v8496, v8497, v8498, v8499, v8500, v8501, v8502, v8503, v8477, v8478, v8479, v8480, v8481, v8482, v8483, v8484)
  t580 = concat(v8507, v8508, v8509, v8510, v8511, v8512, v8513, v8514, v8488, v8489, v8490, v8491, v8492, v8493, v8494, v8495)
  t581 = extract<63:56>(v9661)
  t582 = extract<55:48>(v9661)
  t583 = extract<47:40>(v9661)
  t584 = extract<39:32>(v9661)
  t585 = extract<31:24>(v9661)
  t586 = extract<23:16>(v9661)
  t587 = extract<15:8>(v9661)
  t588 = extract<63:56>(v9682)
  t589 = extract<55:48>(v9682)
  t590 = extract<47:40>(v9682)
  t591 = extract<39:32>(v9682)
  t592 = extract<31:24>(v9682)
  t593 = extract<23:16>(v9682)
  t594 = extract<15:8>(v9682)
  t595 = extract<63:56>(v9695)
  t596 = extract<55:48>(v9695)
  t597 = extract<47:40>(v9695)
  t598 = extract<39:32>(v9695)
  t599 = extract<31:24>(v9695)
  t600 = extract<23:16>(v9695)
  t601 = extract<15:8>(v9695)
  t602 = extract<63:56>(v9714)
  t603 = extract<55:48>(v9714)
  t604 = extract<47:40>(v9714)
  t605 = extract<39:32>(v9714)
  t606 = extract<31:24>(v9714)
  t607 = extract<23:16>(v9714)
  t608 = extract<15:8>(v9714)
  t609 = extract<63:56>(v9674)
  t610 = extract<55:48>(v9674)
  t611 = extract<47:40>(v9674)
  t612 = extract<39:32>(v9674)
  t613 = extract<31:24>(v9674)
  t614 = extract<23:16>(v9674)
  t615 = extract<15:8>(v9674)
  t616 = extract<63:56>(v9712)
  t617 = extract<55:48>(v9712)
  t618 = extract<47:40>(v9712)
  t619 = extract<39:32>(v9712)
  t620 = extract<31:24>(v9712)
  t621 = extract<23:16>(v9712)
  t622 = extract<15:8>(v9712)
  t623 = extract<63:56>(v9708)
  t624 = extract<55:48>(v9708)
  t625 = extract<47:40>(v9708)
  t626 = extract<39:32>(v9708)
  t627 = extract<31:24>(v9708)
  t628 = extract<23:16>(v9708)
  t629 = extract<15:8>(v9708)
  t630 = extract<63:56>(v9710)
  t631 = extract<55:48>(v9710)
  t632 = extract<47:40>(v9710)
  t633 = extract<39:32>(v9710)
  t634 = extract<31:24>(v9710)
  t635 = extract<23:16>(v9710)
  t636 = extract<15:8>(v9710)
  t637 = (extract<31:0>(v9680) - 0xfce)
  t638 = ((v9832 == 1) ? extract<31:0>(v9680) : 0xfce)
  t639 = (v9838 + 0xffffffce)
  t640 = (extract<31:0>(v9680) - 0x33)
  t641 = ((v9859 == 0) ? v9841 : 0x0)
  t642 = extract<31:0>(v9644)
  t643 = extract<63:56>(v9939)
  t644 = extract<55:48>(v9939)
  t645 = extract<47:40>(v9939)
  t646 = extract<39:32>(v9939)
  t647 = extract<31:24>(v9939)
  t648 = extract<23:16>(v9939)
  t649 = extract<15:8>(v9939)
  t650 = extract<63:56>(v9954)
  t651 = extract<55:48>(v9954)
  t652 = extract<47:40>(v9954)
  t653 = extract<39:32>(v9954)
  t654 = extract<31:24>(v9954)
  t655 = extract<23:16>(v9954)
  t656 = extract<15:8>(v9954)
  t657 = extract<63:56>(v9937)
  t658 = extract<55:48>(v9937)
  t659 = extract<47:40>(v9937)
  t660 = extract<39:32>(v9937)
  t661 = extract<31:24>(v9644)
  t662 = extract<23:16>(v9644)
  t663 = extract<15:8>(v9644)
  t664 = extract<63:56>(v9982)
  t665 = extract<55:48>(v9982)
  t666 = extract<47:40>(v9982)
  t667 = extract<39:32>(v9982)
  t668 = extract<31:24>(v9982)
  t669 = extract<23:16>(v9982)
  t670 = extract<15:8>(v9982)
  t671 = extract<63:56>(v9980)
  t672 = extract<55:48>(v9980)
  t673 = extract<47:40>(v9980)
  t674 = extract<39:32>(v9980)
  t675 = extract<31:24>(v9980)
  t676 = extract<23:16>(v9980)
  t677 = extract<15:8>(v9980)
  t678 = extract<63:56>(v10017)
  t679 = extract<55:48>(v10017)
  t680 = extract<47:40>(v10017)
  t681 = extract<39:32>(v10017)
  t682 = extract<31:24>(v10017)
  t683 = extract<23:16>(v10017)
  t684 = extract<15:8>(v10017)
  t685 = extract<63:56>(v10041)
  t686 = extract<55:48>(v10041)
  t687 = extract<47:40>(v10041)
  t688 = extract<39:32>(v10041)
  t689 = extract<31:24>(v10041)
  t690 = extract<23:16>(v10041)
  t691 = extract<15:8>(v10041)
  t692 = extract<63:56>(v10054)
  t693 = extract<55:48>(v10054)
  t694 = extract<47:40>(v10054)
  t695 = extract<39:32>(v10054)
  t696 = extract<31:24>(v10054)
  t697 = extract<23:16>(v10054)
  t698 = extract<15:8>(v10054)
  t699 = extract<63:56>(v9978)
  t700 = extract<55:48>(v9978)
  t701 = extract<47:40>(v9978)
  t702 = extract<39:32>(v9978)
  t703 = extract<31:24>(v9978)
  t704 = extract<23:16>(v9978)
  t705 = extract<15:8>(v9978)
  t706 = extract<63:56>(v10089)
  t707 = extract<55:48>(v10089)
  t708 = extract<47:40>(v10089)
  t709 = extract<39:32>(v10089)
  t710 = extract<31:24>(v10089)
  t711 = extract<23:16>(v10089)
  t712 = extract<15:8>(v10089)
  t713 = extract<63:56>(v10237)
  t714 = extract<55:48>(v10237)
  t715 = extract<47:40>(v10237)
  t716 = extract<39:32>(v10237)
  t717 = extract<63:56>(v10247)
  t718 = extract<55:48>(v10247)
  t719 = extract<47:40>(v10247)
  t720 = extract<39:32>(v10247)
  t721 = extract<31:24>(v10247)
  t722 = extract<23:16>(v10247)
  t723 = extract<15:8>(v10247)
  t724 = extract<63:56>(v10261)
  t725 = extract<55:48>(v10261)
  t726 = extract<47:40>(v10261)
  t727 = extract<39:32>(v10261)
  t728 = extract<31:24>(v10261)
  t729 = extract<23:16>(v10261)
  t730 = extract<15:8>(v10261)
  t731 = extract<63:56>(v10269)
  t732 = extract<55:48>(v10269)
  t733 = extract<47:40>(v10269)
  t734 = extract<39:32>(v10269)
  t735 = extract<31:24>(v10269)
  t736 = extract<23:16>(v10269)
  t737 = extract<15:8>(v10269)
  t738 = extract<63:56>(v10279)
  t739 = extract<55:48>(v10279)
  t740 = extract<47:40>(v10279)
  t741 = extract<39:32>(v10279)
  t742 = extract<31:24>(v10279)
  t743 = extract<23:16>(v10279)
  t744 = extract<15:8>(v10279)
  t745 = extract<63:56>(v11815)
  t746 = extract<55:48>(v11815)
  t747 = extract<47:40>(v11815)
  t748 = extract<39:32>(v11815)
  t749 = extract<31:24>(v11815)
  t750 = extract<23:16>(v11815)
  t751 = extract<15:8>(v11815)
  t752 = extract<63:56>(v12254)
  t753 = extract<55:48>(v12254)
  t754 = extract<47:40>(v12254)
  t755 = extract<39:32>(v12254)
  t756 = extract<31:24>(v12254)
  t757 = extract<23:16>(v12254)
  t758 = extract<15:8>(v12254)
  t759 = extract<63:56>(v12693)
  t760 = extract<55:48>(v12693)
  t761 = extract<47:40>(v12693)
  t762 = extract<39:32>(v12693)
  t763 = extract<31:24>(v12693)
  t764 = extract<23:16>(v12693)
  t765 = extract<15:8>(v12693)
  t766 = extract<63:56>(v13132)
  t767 = extract<55:48>(v13132)
  t768 = extract<47:40>(v13132)
  t769 = extract<39:32>(v13132)
  t770 = extract<31:24>(v13132)
  t771 = extract<23:16>(v13132)
  t772 = extract<15:8>(v13132)
  t773 = extract<63:56>(v13571)
  t774 = extract<55:48>(v13571)
  t775 = extract<47:40>(v13571)
  t776 = extract<39:32>(v13571)
  t777 = extract<31:24>(v13571)
  t778 = extract<23:16>(v13571)
  t779 = extract<15:8>(v13571)
  t780 = extract<63:56>(v14010)
  t781 = extract<55:48>(v14010)
  t782 = extract<47:40>(v14010)
  t783 = extract<39:32>(v14010)
  t784 = extract<31:24>(v14010)
  t785 = extract<23:16>(v14010)
  t786 = extract<15:8>(v14010)
  t787 = extract<63:56>(v14449)
  t788 = extract<55:48>(v14449)
  t789 = extract<47:40>(v14449)
  t790 = extract<39:32>(v14449)
  t791 = extract<31:24>(v14449)
  t792 = extract<23:16>(v14449)
  t793 = extract<15:8>(v14449)
  t794 = extract<63:56>(v14888)
  t795 = extract<55:48>(v14888)
  t796 = extract<47:40>(v14888)
  t797 = extract<39:32>(v14888)
  t798 = extract<31:24>(v14888)
  t799 = extract<23:16>(v14888)
  t800 = extract<15:8>(v14888)
  t801 = extract<63:56>(v15327)
  t802 = extract<55:48>(v15327)
  t803 = extract<47:40>(v15327)
  t804 = extract<39:32>(v15327)
  t805 = extract<31:24>(v15327)
  t806 = extract<23:16>(v15327)
  t807 = extract<15:8>(v15327)
  t808 = extract<63:56>(v15766)
  t809 = extract<55:48>(v15766)
  t810 = extract<47:40>(v15766)
  t811 = extract<39:32>(v15766)
  t812 = extract<31:24>(v15766)
  t813 = extract<23:16>(v15766)
  t814 = extract<15:8>(v15766)
  t815 = extract<63:56>(v16205)
  t816 = extract<55:48>(v16205)
  t817 = extract<47:40>(v16205)
  t818 = extract<39:32>(v16205)
  t819 = extract<31:24>(v16205)
  t820 = extract<23:16>(v16205)
  t821 = extract<15:8>(v16205)
  t822 = extract<63:56>(v16644)
  t823 = extract<55:48>(v16644)
  t824 = extract<47:40>(v16644)
  t825 = extract<39:32>(v16644)
  t826 = extract<31:24>(v16644)
  t827 = extract<23:16>(v16644)
  t828 = extract<15:8>(v16644)
  t829 = extract<63:56>(v17083)
  t830 = extract<55:48>(v17083)
  t831 = extract<47:40>(v17083)
  t832 = extract<39:32>(v17083)
  t833 = extract<31:24>(v17083)
  t834 = extract<23:16>(v17083)
  t835 = extract<15:8>(v17083)
  t836 = extract<63:56>(v17522)
  t837 = extract<55:48>(v17522)
  t838 = extract<47:40>(v17522)
  t839 = extract<39:32>(v17522)
  t840 = extract<31:24>(v17522)
  t841 = extract<23:16>(v17522)
  t842 = extract<15:8>(v17522)
  t843 = extract<63:56>(v17961)
  t844 = extract<55:48>(v17961)
  t845 = extract<47:40>(v17961)
  t846 = extract<39:32>(v17961)
  t847 = extract<31:24>(v17961)
  t848 = extract<23:16>(v17961)
  t849 = extract<15:8>(v17961)
  t850 = extract<63:56>(v18400)
  t851 = extract<55:48>(v18400)
  t852 = extract<47:40>(v18400)
  t853 = extract<39:32>(v18400)
  t854 = extract<31:24>(v18400)
  t855 = extract<23:16>(v18400)
  t856 = extract<15:8>(v18400)
  t857 = extract<63:56>(v18839)
  t858 = extract<55:48>(v18839)
  t859 = extract<47:40>(v18839)
  t860 = extract<39:32>(v18839)
  t861 = extract<31:24>(v18839)
  t862 = extract<23:16>(v18839)
  t863 = extract<15:8>(v18839)
  t864 = extract<63:56>(v19278)
  t865 = extract<55:48>(v19278)
  t866 = extract<47:40>(v19278)
  t867 = extract<39:32>(v19278)
  t868 = extract<31:24>(v19278)
  t869 = extract<23:16>(v19278)
  t870 = extract<15:8>(v19278)
  t871 = extract<63:56>(v19717)
  t872 = extract<55:48>(v19717)
  t873 = extract<47:40>(v19717)
  t874 = extract<39:32>(v19717)
  t875 = extract<31:24>(v19717)
  t876 = extract<23:16>(v19717)
  t877 = extract<15:8>(v19717)
  t878 = extract<63:56>(v20156)
  t879 = extract<55:48>(v20156)
  t880 = extract<47:40>(v20156)
  t881 = extract<39:32>(v20156)
  t882 = extract<31:24>(v20156)
  t883 = extract<23:16>(v20156)
  t884 = extract<15:8>(v20156)
  t885 = extract<63:56>(v20595)
  t886 = extract<55:48>(v20595)
  t887 = extract<47:40>(v20595)
  t888 = extract<39:32>(v20595)
  t889 = extract<31:24>(v20595)
  t890 = extract<23:16>(v20595)
  t891 = extract<15:8>(v20595)
  t892 = extract<63:56>(v21034)
  t893 = extract<55:48>(v21034)
  t894 = extract<47:40>(v21034)
  t895 = extract<39:32>(v21034)
  t896 = extract<31:24>(v21034)
  t897 = extract<23:16>(v21034)
  t898 = extract<15:8>(v21034)
  t899 = extract<63:56>(v21473)
  t900 = extract<55:48>(v21473)
  t901 = extract<47:40>(v21473)
  t902 = extract<39:32>(v21473)
  t903 = extract<31:24>(v21473)
  t904 = extract<23:16>(v21473)
  t905 = extract<15:8>(v21473)
  t906 = extract<63:56>(v21912)
  t907 = extract<55:48>(v21912)
  t908 = extract<47:40>(v21912)
  t909 = extract<39:32>(v21912)
  t910 = extract<31:24>(v21912)
  t911 = extract<23:16>(v21912)
  t912 = extract<15:8>(v21912)
  t913 = extract<63:56>(v22351)
  t914 = extract<55:48>(v22351)
  t915 = extract<47:40>(v22351)
  t916 = extract<39:32>(v22351)
  t917 = extract<31:24>(v22351)
  t918 = extract<23:16>(v22351)
  t919 = extract<15:8>(v22351)
  t920 = extract<63:56>(v22790)
  t921 = extract<55:48>(v22790)
  t922 = extract<47:40>(v22790)
  t923 = extract<39:32>(v22790)
  t924 = extract<31:24>(v22790)
  t925 = extract<23:16>(v22790)
  t926 = extract<15:8>(v22790)
  t927 = extract<63:56>(v23229)
  t928 = extract<55:48>(v23229)
  t929 = extract<47:40>(v23229)
  t930 = extract<39:32>(v23229)
  t931 = extract<31:24>(v23229)
  t932 = extract<23:16>(v23229)
  t933 = extract<15:8>(v23229)
  t934 = extract<63:56>(v23668)
  t935 = extract<55:48>(v23668)
  t936 = extract<47:40>(v23668)
  t937 = extract<39:32>(v23668)
  t938 = extract<31:24>(v23668)
  t939 = extract<23:16>(v23668)
  t940 = extract<15:8>(v23668)
  t941 = extract<63:56>(v24107)
  t942 = extract<55:48>(v24107)
  t943 = extract<47:40>(v24107)
  t944 = extract<39:32>(v24107)
  t945 = extract<31:24>(v24107)
  t946 = extract<23:16>(v24107)
  t947 = extract<15:8>(v24107)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d4c2d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415d424d: mov rbp, rsp
    rbp = v2770;

    // 0x1415d4257: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1415d4263: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1415d426f: lea rax, [rdi + 1]
    rax = t1;

    // 0x1415d4273: shr rdi, 0x25
    rdi = t2;

    // 0x1415d4281: and rcx, rax
    rcx = t3;

    // 0x1415d4288: adc edi, 0
    rdi = t4;

    // 0x1415d428b: shl rdi, 0x25
    rdi = t5;

    // 0x1415d428f: or rdi, rcx
    rdi = t6;

    // 0x1415d4299: mov r9, r15
    r9 = v2867;

    // 0x1415d429c: mov rax, r12
    rax = v2673;

    // 0x1415d429f: mov r12d, edx
    r12 = t7;

    // 0x1415d42a2: and r12d, 3
    r12 = t8;

    // 0x1415d42b0: mov r11, r12
    r11 = v2877;

    // 0x1415d42b3: xor r11, r10
    r11 = t9;

    // 0x1415d42b6: imul r11, r10
    r11 = t10;

    // 0x1415d42ba: mov rcx, r11
    rcx = v2895;

    // 0x1415d42bd: shr rcx, 0x3c
    rcx = t11;

    // 0x1415d42c1: mov rdx, r11
    rdx = v2895;

    // 0x1415d42c4: shr rdx, 0x20
    rdx = t12;

    // 0x1415d42c8: shr rdx, cl
    rdx = t13;

    // 0x1415d42cb: sub r9, rdi
    r9 = t14;

    // 0x1415d42ce: xor rdx, r11
    rdx = t15;

    // 0x1415d42d1: imul rdx, r10
    rdx = t16;

    // 0x1415d42df: mov r11, r12
    r11 = v2877;

    // 0x1415d42e2: xor r11, r10
    r11 = t17;

    // 0x1415d42e5: imul r11, r10
    r11 = t18;

    // 0x1415d42e9: mov rcx, r11
    rcx = v2954;

    // 0x1415d42ec: shr rcx, 0x3c
    rcx = t19;

    // 0x1415d42f0: mov rbx, r11
    rbx = v2954;

    // 0x1415d42f3: shr rbx, 0x20
    rbx = t20;

    // 0x1415d42f7: shr rbx, cl
    rbx = t21;

    // 0x1415d42fa: xor rbx, r11
    rbx = t22;

    // 0x1415d42fd: imul rbx, r10
    rbx = t23;

    // 0x1415d4301: xor rbx, rdx
    rbx = t24;

    // 0x1415d430e: xor r10, rbx
    r10 = t25;

    // 0x1415d431b: mov rbx, r12
    rbx = v2877;

    // 0x1415d431e: xor rbx, r11
    rbx = t26;

    // 0x1415d4321: imul rbx, r11
    rbx = t27;

    // 0x1415d4325: mov rcx, rbx
    rcx = v3021;

    // 0x1415d4328: shr rcx, 0x3c
    rcx = t28;

    // 0x1415d432c: mov r14, rbx
    r14 = v3021;

    // 0x1415d432f: shr r14, 0x20
    r14 = t29;

    // 0x1415d4333: shr r14, cl
    r14 = t30;

    // 0x1415d4336: xor r14, rbx
    r14 = t31;

    // 0x1415d4339: imul r14, r11
    r14 = t32;

    // 0x1415d433d: xor r14, rdx
    r14 = t33;

    // 0x1415d4340: mov rsi, rdx
    rsi = v2939;

    // 0x1415d4351: xor rcx, r14
    rcx = t34;

    // 0x1415d4356: or rcx, r10
    rcx = t35;

    // 0x1415d4359: sete bl
    rbx = t36;

    // 0x1415d4366: mov r11, r12
    r11 = v2877;

    // 0x1415d4369: xor r11, r10
    r11 = t37;

    // 0x1415d436c: imul r11, r10
    r11 = t38;

    // 0x1415d4370: mov rcx, r11
    rcx = v3117;

    // 0x1415d4373: shr rcx, 0x3c
    rcx = t39;

    // 0x1415d4377: mov r14, r11
    r14 = v3117;

    // 0x1415d437a: shr r14, 0x20
    r14 = t40;

    // 0x1415d437e: shr r14, cl
    r14 = t41;

    // 0x1415d4381: mov rdx, qword ptr [rax + 0x198]
    rdx = v2731;

    // 0x1415d4388: xor r14, r11
    r14 = t42;

    // 0x1415d438b: imul r14, r10
    r14 = t43;

    // 0x1415d438f: xor r14, rsi
    r14 = t44;

    // 0x1415d43a4: sete cl
    rcx = t45;

    // 0x1415d43a7: and ecx, ebx
    rcx = t46;

    // 0x1415d43ad: imul r9, rcx
    r9 = t47;

    // 0x1415d43db: mov r10, rdx
    r10 = v3146;

    // 0x1415d43e9: mov rcx, rdx
    rcx = v3254;

    // 0x1415d43ec: mov r13, rdx
    r13 = v3254;

    // 0x1415d43ef: sub rcx, rdi
    rcx = t48;

    // 0x1415d43f2: add rdi, r9
    rdi = t49;

    // 0x1415d43f5: sub rcx, r9
    rcx = t50;

    // 0x1415d43f8: imul rcx, rsi
    rcx = v3276;

    // 0x1415d43fc: mov r8, rsi
    r8 = v3252;

    // 0x1415d440a: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x1415d4411: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x1415d441c: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x1415d442f: mov rdx, qword ptr [rax + 0xa8]
    rdx = v2315;

    // 0x1415d443a: mov r9, qword ptr [rax + 0xc0]
    r9 = v2390;

    // 0x1415d4448: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x1415d4456: mov r11, qword ptr [rax + 0xf0]
    r11 = v2406;

    // 0x1415d4464: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x1415d4472: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x1415d44a9: mov rbx, rdx
    rbx = v3480;

    // 0x1415d44ac: xor rbx, r11
    rbx = v3482;

    // 0x1415d44b3: mov rcx, rbx
    rcx = v3493;

    // 0x1415d44ba: mov rsi, rbx
    rsi = v3493;

    // 0x1415d44e2: mov r11, rdx
    r11 = v3480;

    // 0x1415d44e5: xor r11, r9
    r11 = v3543;

    // 0x1415d44ec: mov rcx, r11
    rcx = v3554;

    // 0x1415d44f3: mov rbx, r11
    rbx = v3554;

    // 0x1415d451e: mov rbx, rdx
    rbx = v3480;

    // 0x1415d4528: xor rbx, r11
    rbx = v3610;

    // 0x1415d452f: mov rcx, rbx
    rcx = v3632;

    // 0x1415d4536: mov r14, rbx
    r14 = v3632;

    // 0x1415d455e: mov rbx, r15
    rbx = v2867;

    // 0x1415d4567: mov rcx, r11
    rcx = v3692;

    // 0x1415d456a: or rcx, r9
    rcx = v3603;

    // 0x1415d457b: xor rdx, r13
    rdx = v3727;

    // 0x1415d4582: mov rcx, rdx
    rcx = v3736;

    // 0x1415d4589: mov rax, rdx
    rax = v3736;

    // 0x1415d45b9: imul rdi, rax
    rdi = v3524;

    // 0x1415d45cd: mov rax, r15
    rax = v2867;

    // 0x1415d45d0: mov r13, qword ptr [rbp - 0x78]
    r13 = v2792;

    // 0x1415d45d4: sub rax, r13
    rax = t51;

    // 0x1415d45d7: sub rax, r14
    rax = t52;

    // 0x1415d45e4: add rbx, rax
    rbx = t53;

    // 0x1415d45e7: imul rdi, r8
    rdi = v3818;

    // 0x1415d4616: or rcx, r9
    rcx = v3603;

    // 0x1415d461d: mov rdx, rax
    rdx = v3926;

    // 0x1415d4624: or rcx, r11
    rcx = v3692;

    // 0x1415d462d: mov rax, r13
    rax = v3837;

    // 0x1415d4630: mov r13, rsi
    r13 = v3869;

    // 0x1415d4633: sub rax, rsi
    rax = t54;

    // 0x1415d4636: add rax, r14
    rax = t55;

    // 0x1415d4643: add rsi, rax
    rsi = t56;

    // 0x1415d4654: add rsi, rbx
    rsi = v3981;

    // 0x1415d4668: mov rdi, r15
    rdi = v2867;

    // 0x1415d466b: mov r11, qword ptr [rbp - 0x90]
    r11 = v3377;

    // 0x1415d4675: mov rdx, rdi
    rdx = v4043;

    // 0x1415d4688: mov rdx, r11
    rdx = v4041;

    // 0x1415d46a2: add rsi, r9
    rsi = v4091;

    // 0x1415d46a5: mov r14, rsi
    r14 = v4103;

    // 0x1415d46d9: add rdx, r9
    rdx = v4150;

    // 0x1415d46ed: mov r8, qword ptr [rbp - 0x68]
    r8 = v3364;

    // 0x1415d46f4: mov rdx, r15
    rdx = v4192;

    // 0x1415d471e: add rdx, rdi
    rdx = v4238;

    // 0x1415d4721: mov r13, rdx
    r13 = v4250;

    // 0x1415d4731: mov rdx, r15
    rdx = v4192;

    // 0x1415d4758: add rbx, rdi
    rbx = v4299;

    // 0x1415d4793: add rcx, rdx
    rcx = v4371;

    // 0x1415d4796: mov r15, rcx
    r15 = v4379;

    // 0x1415d47b3: mov r8, rcx
    r8 = v4400;

    // 0x1415d47c0: mov r10, qword ptr [rbp - 0x30]
    r10 = v3442;

    // 0x1415d47c4: mov rdi, r10
    rdi = v4412;

    // 0x1415d47c7: xor rdi, rdx
    rdi = v4410;

    // 0x1415d47ce: mov rcx, rdi
    rcx = v4423;

    // 0x1415d47d5: mov rsi, rdi
    rsi = v4423;

    // 0x1415d47f7: mov rax, r10
    rax = v4412;

    // 0x1415d47fa: xor rax, r8
    rax = v4482;

    // 0x1415d4801: mov rcx, rax
    rcx = v4493;

    // 0x1415d4808: mov rdi, rax
    rdi = v4493;

    // 0x1415d481f: mov rdx, r10
    rdx = v4412;

    // 0x1415d4822: mov r9, r10
    r9 = v4412;

    // 0x1415d4825: xor rdx, rax
    rdx = v4529;

    // 0x1415d482c: mov rcx, rdx
    rcx = v4542;

    // 0x1415d4833: mov r10, rdx
    r10 = v4542;

    // 0x1415d4855: mov rdx, r9
    rdx = v4533;

    // 0x1415d4858: mov r11, r9
    r11 = v4533;

    // 0x1415d485b: xor rdx, rax
    rdx = v4593;

    // 0x1415d4862: mov rcx, rdx
    rcx = v4606;

    // 0x1415d4869: mov r8, rdx
    r8 = v4606;

    // 0x1415d4880: mov r9, rcx
    r9 = v4637;

    // 0x1415d48a1: mov rcx, rax
    rcx = v4677;

    // 0x1415d48ab: mov rax, qword ptr [rbp - 0x18]
    rax = v3252;

    // 0x1415d48af: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4011;

    // 0x1415d48b3: imul rdx, rax
    rdx = v4699;

    // 0x1415d48bb: imul r14, rax
    r14 = v4111;

    // 0x1415d48c3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4162;

    // 0x1415d48c7: imul rdx, rax
    rdx = v4731;

    // 0x1415d48cf: imul r13, rax
    r13 = v4258;

    // 0x1415d48da: imul rbx, rax
    rbx = v4311;

    // 0x1415d48e5: imul r15, rax
    r15 = v4387;

    // 0x1415d4906: mov rax, rcx
    rax = v4684;

    // 0x1415d4909: or rax, r9
    rax = v4644;

    // 0x1415d4919: mov rdx, r11
    rdx = v4597;

    // 0x1415d491c: xor rdx, rax
    rdx = v4839;

    // 0x1415d4923: mov rcx, rdx
    rcx = v4850;

    // 0x1415d492a: mov r8, rdx
    r8 = v4850;

    // 0x1415d495c: mov r9, rax
    r9 = v4921;

    // 0x1415d4970: xor r12, rax
    r12 = t57;

    // 0x1415d4973: imul r12, rax
    r12 = t58;

    // 0x1415d4977: mov rcx, r12
    rcx = v4950;

    // 0x1415d497a: shr rcx, 0x3c
    rcx = t59;

    // 0x1415d497e: mov rdi, r12
    rdi = v4950;

    // 0x1415d4981: shr rdi, 0x20
    rdi = t60;

    // 0x1415d4985: shr rdi, cl
    rdi = t61;

    // 0x1415d4988: xor rdi, r12
    rdi = t62;

    // 0x1415d498b: imul rdi, rax
    rdi = t63;

    // 0x1415d498f: xor rdi, qword ptr [rbp - 0x38]
    rdi = t64;

    // 0x1415d499d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2805;

    // 0x1415d49a1: mov rsi, rbx
    rsi = v4999;

    // 0x1415d49a4: xor rsi, rdx
    rsi = t65;

    // 0x1415d49a7: imul rsi, rdx
    rsi = t66;

    // 0x1415d49ab: mov rcx, rsi
    rcx = v5010;

    // 0x1415d49ae: shr rcx, 0x3c
    rcx = t67;

    // 0x1415d49b2: mov rax, rsi
    rax = v5010;

    // 0x1415d49b5: shr rax, 0x20
    rax = t68;

    // 0x1415d49b9: shr rax, cl
    rax = t69;

    // 0x1415d49c6: add r14, rdi
    r14 = t70;

    // 0x1415d49d0: xor rax, rsi
    rax = t71;

    // 0x1415d49d3: imul rax, rdx
    rax = t72;

    // 0x1415d49e1: mov rsi, rbx
    rsi = v4999;

    // 0x1415d49e4: xor rsi, rdx
    rsi = t73;

    // 0x1415d49e7: imul rsi, rdx
    rsi = t74;

    // 0x1415d49eb: mov rcx, rsi
    rcx = v5082;

    // 0x1415d49ee: shr rcx, 0x3c
    rcx = t75;

    // 0x1415d49f2: mov r8, rsi
    r8 = v5082;

    // 0x1415d49f5: shr r8, 0x20
    r8 = t76;

    // 0x1415d49f9: shr r8, cl
    r8 = t77;

    // 0x1415d49fc: xor r8, rsi
    r8 = t78;

    // 0x1415d49ff: imul r8, rdx
    r8 = t79;

    // 0x1415d4a03: xor r8, rax
    r8 = t80;

    // 0x1415d4a10: xor rdi, r8
    rdi = t81;

    // 0x1415d4a1d: mov rsi, rbx
    rsi = v4999;

    // 0x1415d4a20: xor rsi, rdx
    rsi = t82;

    // 0x1415d4a23: imul rsi, rdx
    rsi = t83;

    // 0x1415d4a27: mov rcx, rsi
    rcx = v5149;

    // 0x1415d4a2a: shr rcx, 0x3c
    rcx = t84;

    // 0x1415d4a2e: mov r8, rsi
    r8 = v5149;

    // 0x1415d4a31: shr r8, 0x20
    r8 = t85;

    // 0x1415d4a35: shr r8, cl
    r8 = t86;

    // 0x1415d4a38: xor r8, rsi
    r8 = t87;

    // 0x1415d4a3b: imul r8, rdx
    r8 = t88;

    // 0x1415d4a3f: xor r8, rax
    r8 = t89;

    // 0x1415d4a4c: xor rcx, r8
    rcx = t90;

    // 0x1415d4a4f: imul r10, r9
    r10 = v4813;

    // 0x1415d4a53: sub r14, r10
    r14 = t91;

    // 0x1415d4a56: imul r14, qword ptr [rbp - 0x40]
    r14 = t92;

    // 0x1415d4a5d: or rcx, rdi
    rcx = t93;

    // 0x1415d4a60: sete sil
    rsi = t94;

    // 0x1415d4a6e: mov rdi, rbx
    rdi = v4999;

    // 0x1415d4a71: xor rdi, rdx
    rdi = t95;

    // 0x1415d4a74: imul rdi, rdx
    rdi = t96;

    // 0x1415d4a78: mov rcx, rdi
    rcx = v5248;

    // 0x1415d4a7b: shr rcx, 0x3c
    rcx = t97;

    // 0x1415d4a7f: mov r8, rdi
    r8 = v5248;

    // 0x1415d4a82: shr r8, 0x20
    r8 = t98;

    // 0x1415d4a86: shr r8, cl
    r8 = t99;

    // 0x1415d4a89: xor r8, rdi
    r8 = t100;

    // 0x1415d4a8c: imul r8, rdx
    r8 = t101;

    // 0x1415d4a90: xor r8, rax
    r8 = t102;

    // 0x1415d4aa5: sete cl
    rcx = t103;

    // 0x1415d4aa8: and ecx, esi
    rcx = t104;

    // 0x1415d4aaa: mov r8, rcx
    r8 = v5310;

    // 0x1415d4abb: mov rsi, rbx
    rsi = v4999;

    // 0x1415d4abe: xor rsi, rdx
    rsi = t105;

    // 0x1415d4ac1: imul rsi, rdx
    rsi = t106;

    // 0x1415d4ac5: mov rcx, rsi
    rcx = v5341;

    // 0x1415d4ac8: shr rcx, 0x3c
    rcx = t107;

    // 0x1415d4acc: mov rdi, rsi
    rdi = v5341;

    // 0x1415d4acf: shr rdi, 0x20
    rdi = t108;

    // 0x1415d4ad3: shr rdi, cl
    rdi = t109;

    // 0x1415d4ad6: xor rdi, rsi
    rdi = t110;

    // 0x1415d4ad9: imul rdi, rdx
    rdi = t111;

    // 0x1415d4add: xor rdi, rax
    rdi = t112;

    // 0x1415d4ae7: add r14, r10
    r14 = t113;

    // 0x1415d4aea: mov rax, rdi
    rax = v5381;

    // 0x1415d4aed: sub rax, r14
    rax = t114;

    // 0x1415d4afa: add rbx, rax
    rbx = t115;

    // 0x1415d4afd: imul rbx, r8
    rbx = t116;

    // 0x1415d4b0b: sub r13, r14
    r13 = t117;

    // 0x1415d4b0e: sub r13, rbx
    r13 = t118;

    // 0x1415d4b1b: mov r15, qword ptr [rbp - 0x60]
    r15 = v3351;

    // 0x1415d4b1f: mov rsi, r15
    rsi = v5451;

    // 0x1415d4b29: mov rcx, rsi
    rcx = v5462;

    // 0x1415d4b30: mov rax, rsi
    rax = v5462;

    // 0x1415d4b44: mov r11, r15
    r11 = v5451;

    // 0x1415d4b4e: mov rcx, r11
    rcx = v5502;

    // 0x1415d4b55: mov r12, r11
    r12 = v5502;

    // 0x1415d4b6d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3250;

    // 0x1415d4b7b: imul r13, rcx
    r13 = v5441;

    // 0x1415d4ba5: mov r10, r15
    r10 = v5451;

    // 0x1415d4baf: mov rcx, r10
    rcx = v5624;

    // 0x1415d4bb6: mov r11, r10
    r11 = v5624;

    // 0x1415d4bed: mov r11, r15
    r11 = v5451;

    // 0x1415d4bf7: mov rcx, r11
    rcx = v5711;

    // 0x1415d4bfe: mov r12, r11
    r12 = v5711;

    // 0x1415d4c3c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4701;

    // 0x1415d4c44: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4716;

    // 0x1415d4c4c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4733;

    // 0x1415d4c54: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4748;

    // 0x1415d4c67: mov rdi, r8
    rdi = v5837;

    // 0x1415d4c7b: mov rcx, r15
    rcx = v5850;

    // 0x1415d4c82: mov r8, r15
    r8 = v5850;

    // 0x1415d4c8c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4763;

    // 0x1415d4c97: mov r9, r11
    r9 = v5808;

    // 0x1415d4c9a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4452;

    // 0x1415d4c9e: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4778;

    // 0x1415d4cb7: mov rcx, r8
    rcx = v5920;

    // 0x1415d4cba: sub rcx, r14
    rcx = t119;

    // 0x1415d4cbd: sub rcx, rbx
    rcx = t120;

    // 0x1415d4cc0: sub rcx, r13
    rcx = t121;

    // 0x1415d4ccd: add rax, rcx
    rax = t122;

    // 0x1415d4cd0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3252;

    // 0x1415d4cd6: mov r8, qword ptr [rbp - 0x48]
    r8 = v3796;

    // 0x1415d4ce7: mov r12, qword ptr [rbp - 0x100]
    r12 = v3480;

    // 0x1415d4cee: xor r12, r15
    r12 = v5992;

    // 0x1415d4cf5: mov rcx, r12
    rcx = v6003;

    // 0x1415d4cfc: mov r11, r12
    r11 = v6003;

    // 0x1415d4d1c: mov rcx, r11
    rcx = v6043;

    // 0x1415d4d1f: sub rcx, r14
    rcx = t123;

    // 0x1415d4d22: sub rcx, rbx
    rcx = t124;

    // 0x1415d4d25: sub rcx, r13
    rcx = t125;

    // 0x1415d4d28: sub rcx, rax
    rcx = v6083;

    // 0x1415d4d35: add r15, rcx
    r15 = t126;

    // 0x1415d4d38: imul r15, r8
    r15 = v6101;

    // 0x1415d4d3c: sub rcx, r15
    rcx = t127;

    // 0x1415d4d49: add r12, rcx
    r12 = t128;

    // 0x1415d4d4c: add r14, qword ptr [rbp - 0x80]
    r14 = t129;

    // 0x1415d4d50: add r14, rbx
    r14 = t130;

    // 0x1415d4d53: add r14, r13
    r14 = t131;

    // 0x1415d4d56: add r14, rax
    r14 = v6147;

    // 0x1415d4d59: add r14, r15
    r14 = t132;

    // 0x1415d4d66: add rcx, r14
    rcx = t133;

    // 0x1415d4d69: mov r11, qword ptr [rbp - 0x70]
    r11 = v3926;

    // 0x1415d4d74: add rcx, r12
    rcx = v6173;

    // 0x1415d4d7b: mov r9, rdi
    r9 = v5976;

    // 0x1415d4d7e: mov rcx, rdi
    rcx = v5976;

    // 0x1415d4d81: mov rax, qword ptr [rbp - 0x130]
    rax = v3325;

    // 0x1415d4d9a: add rdi, rax
    rdi = v6217;

    // 0x1415d4d9d: sub rdx, rax
    rdx = t134;

    // 0x1415d4dae: add rdx, rax
    rdx = v6237;

    // 0x1415d4db1: imul rdx, r8
    rdx = v6251;

    // 0x1415d4db5: mov rbx, r8
    rbx = v5985;

    // 0x1415d4db8: add rdi, rdx
    rdi = t135;

    // 0x1415d4dbb: sub rax, rdx
    rax = t136;

    // 0x1415d4dc2: add rax, rdi
    rax = v6265;

    // 0x1415d4dc5: mov rcx, r9
    rcx = v6213;

    // 0x1415d4dc8: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3338;

    // 0x1415d4de1: add rdx, rdi
    rdx = v6295;

    // 0x1415d4de4: sub rsi, rdi
    rsi = t137;

    // 0x1415d4df5: add rsi, r15
    rsi = v6315;

    // 0x1415d4df8: imul rsi, r8
    rsi = v6329;

    // 0x1415d4dfc: add rdx, rsi
    rdx = t138;

    // 0x1415d4dff: sub r15, rsi
    r15 = t139;

    // 0x1415d4e06: add r15, rdx
    r15 = v6341;

    // 0x1415d4e09: mov rdx, r9
    rdx = v6213;

    // 0x1415d4e10: mov r14, qword ptr [rbp - 0x140]
    r14 = v3390;

    // 0x1415d4e29: add rcx, r14
    rcx = v6382;

    // 0x1415d4e31: mov rdi, r10
    rdi = v5812;

    // 0x1415d4e34: or rdi, rsi
    rdi = v6402;

    // 0x1415d4e3a: add rdi, r10
    rdi = v6413;

    // 0x1415d4e44: add r10, rsi
    r10 = v6402;

    // 0x1415d4e73: mov rdx, r12
    rdx = v6489;

    // 0x1415d4e76: sub rdx, r14
    rdx = t140;

    // 0x1415d4e79: add rdx, rsi
    rdx = v6495;

    // 0x1415d4e80: add rdx, r8
    rdx = v6503;

    // 0x1415d4e83: imul rdx, rbx
    rdx = v6518;

    // 0x1415d4e87: add rcx, rdx
    rcx = t141;

    // 0x1415d4e8a: sub r12, rdx
    r12 = t142;

    // 0x1415d4e91: add r12, rcx
    r12 = v6530;

    // 0x1415d4e9e: mov r8, qword ptr [rbp - 0x148]
    r8 = v3403;

    // 0x1415d4ea9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5310;

    // 0x1415d4ebf: add rcx, rdx
    rcx = v6562;

    // 0x1415d4ee2: add rdx, rsi
    rdx = v6588;

    // 0x1415d4eea: add rcx, rdx
    rcx = v6608;

    // 0x1415d4eed: sub rsi, rdx
    rsi = v6588;

    // 0x1415d4f02: add rdx, rsi
    rdx = v6620;

    // 0x1415d4f05: add r8, rsi
    r8 = v6620;

    // 0x1415d4f1c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5824;

    // 0x1415d4f20: add rsi, r8
    rsi = v6646;

    // 0x1415d4f23: add r10, r8
    r10 = v6658;

    // 0x1415d4f2a: add rcx, rdx
    rcx = v6680;

    // 0x1415d4f2d: sub rsi, rdx
    rsi = v6664;

    // 0x1415d4f30: sub r10, rdx
    r10 = v6672;

    // 0x1415d4f3b: add rcx, rsi
    rcx = v6719;

    // 0x1415d4f3e: sub r10, rsi
    r10 = v6700;

    // 0x1415d4f49: add r10, rcx
    r10 = v6723;

    // 0x1415d4f4c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5687;

    // 0x1415d4f53: or rcx, qword ptr [rbp - 0xa8]
    rcx = v6762;

    // 0x1415d4f5a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5774;

    // 0x1415d4f64: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5600;

    // 0x1415d4f71: or rcx, r11
    rcx = v6789;

    // 0x1415d4f74: mov rdx, rcx
    rdx = v6796;

    // 0x1415d4f81: imul rcx, rdx
    rcx = v6805;

    // 0x1415d4f9c: mov r14, qword ptr [rbp - 0x30]
    r14 = v3442;

    // 0x1415d4fa0: mov rdi, r14
    rdi = v6823;

    // 0x1415d4fa3: xor rdi, rdx
    rdi = v6821;

    // 0x1415d4faa: mov rcx, rdi
    rcx = v6834;

    // 0x1415d4fb1: mov rsi, rdi
    rsi = v6834;

    // 0x1415d4fc8: xor r14, rdi
    r14 = v6870;

    // 0x1415d4fcf: mov rcx, r14
    rcx = v6879;

    // 0x1415d4fd6: mov r8, r14
    r8 = v6879;

    // 0x1415d4ffb: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4899;

    // 0x1415d5002: or rdi, qword ptr [rbp - 0xf0]
    rdi = v4637;

    // 0x1415d5009: imul rbx, qword ptr [rbp - 0x78]
    rbx = v2792;

    // 0x1415d503c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3416;

    // 0x1415d5043: lea r9, [rcx + rsi]
    r9 = t143;

    // 0x1415d5047: add r9, r8
    r9 = t144;

    // 0x1415d504d: or rdi, qword ptr [rbp - 0x110]
    rdi = v4677;

    // 0x1415d5054: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2871;

    // 0x1415d505b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6194;

    // 0x1415d5091: mov rax, qword ptr [rbp - 0x40]
    rax = v3181;

    // 0x1415d5095: or r8, rax
    r8 = v7092;

    // 0x1415d50a2: imul rbx, r8
    rbx = t145;

    // 0x1415d50b0: imul r10, r8
    r10 = t146;

    // 0x1415d50b4: imul r8, r9
    r8 = t147;

    // 0x1415d50b8: sub rcx, r8
    rcx = t148;

    // 0x1415d50c5: add rdx, rcx
    rdx = t149;

    // 0x1415d50d6: imul rcx, qword ptr [rbp - 0x120]
    rcx = v7137;

    // 0x1415d50de: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5041;

    // 0x1415d50e5: sub rdi, rcx
    rdi = t150;

    // 0x1415d50e8: imul rdi, rax
    rdi = t151;

    // 0x1415d50ec: add rdi, rcx
    rdi = t152;

    // 0x1415d50ef: mov rax, qword ptr [rbp - 0x108]
    rax = v5381;

    // 0x1415d50f6: sub rax, rdi
    rax = t153;

    // 0x1415d5103: add r15, rax
    r15 = t154;

    // 0x1415d5106: mov rax, qword ptr [rbp - 0x38]
    rax = v5310;

    // 0x1415d510a: imul r15, rax
    r15 = t155;

    // 0x1415d5118: sub r12, rdi
    r12 = t156;

    // 0x1415d511b: sub r12, r15
    r12 = t157;

    // 0x1415d511e: mov r14, qword ptr [rbp - 0x28]
    r14 = v5555;

    // 0x1415d5122: imul r12, r14
    r12 = v7207;

    // 0x1415d5126: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5920;

    // 0x1415d512a: sub rsi, rdi
    rsi = t158;

    // 0x1415d512d: mov rcx, rdi
    rcx = v7163;

    // 0x1415d5130: sub rsi, r15
    rsi = t159;

    // 0x1415d5133: sub rsi, r12
    rsi = t160;

    // 0x1415d5140: add r13, rsi
    r13 = t161;

    // 0x1415d5143: imul rdx, rax
    rdx = t162;

    // 0x1415d5151: add rsi, r10
    rsi = t163;

    // 0x1415d5154: imul rsi, rax
    rsi = t164;

    // 0x1415d515c: mov rax, qword ptr [rbp - 0x58]
    rax = v6213;

    // 0x1415d5164: sub r10, rsi
    r10 = t165;

    // 0x1415d5171: add r11, r10
    r11 = t166;

    // 0x1415d5174: imul r11, r14
    r11 = v7304;

    // 0x1415d5178: mov rsi, r14
    rsi = v7215;

    // 0x1415d517b: sub r10, r11
    r10 = t167;

    // 0x1415d5188: add r14, r10
    r14 = t168;

    // 0x1415d518f: or rax, rsi
    rax = v7316;

    // 0x1415d5196: sub r9, r8
    r9 = t169;

    // 0x1415d5199: sub r9, rdx
    r9 = t170;

    // 0x1415d519c: imul r9, rax
    r9 = v7362;

    // 0x1415d51aa: imul rax, qword ptr [rbp - 0xa0]
    rax = t171;

    // 0x1415d51b2: sub rax, r8
    rax = t172;

    // 0x1415d51b5: add rax, qword ptr [rbp - 0x30]
    rax = t173;

    // 0x1415d51b9: sub rax, rdx
    rax = t174;

    // 0x1415d51bc: sub rax, r9
    rax = t175;

    // 0x1415d51c9: add rax, rsi
    rax = t176;

    // 0x1415d51cc: add r8, qword ptr [rbp - 0x18]
    r8 = t177;

    // 0x1415d51d0: add r8, rdx
    r8 = t178;

    // 0x1415d51d3: add r8, r9
    r8 = t179;

    // 0x1415d51e0: add rdx, r8
    rdx = t180;

    // 0x1415d51e3: mov r9, qword ptr [rbp - 0x70]
    r9 = v6183;

    // 0x1415d51eb: add rdx, rax
    rdx = v7448;

    // 0x1415d51ee: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2871;

    // 0x1415d520d: mov r8, qword ptr [rbp - 0x78]
    r8 = v2792;

    // 0x1415d5211: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3429;

    // 0x1415d5218: sub rdx, r8
    rdx = t181;

    // 0x1415d521b: sub rdx, rax
    rdx = t182;

    // 0x1415d521e: mov rsi, rdx
    rsi = v7504;

    // 0x1415d522b: add rdx, rsi
    rdx = t183;

    // 0x1415d522e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3220;

    // 0x1415d523d: or rsi, r9
    rsi = v7456;

    // 0x1415d5244: add rax, r8
    rax = t184;

    // 0x1415d5251: add rdx, rax
    rdx = t185;

    // 0x1415d5254: add rdx, rsi
    rdx = v7556;

    // 0x1415d525e: mov rax, qword ptr [rbp - 0x20]
    rax = v6043;

    // 0x1415d5262: sub rax, rcx
    rax = t186;

    // 0x1415d5265: sub rax, r15
    rax = t187;

    // 0x1415d5268: sub rax, r12
    rax = t188;

    // 0x1415d526b: sub rax, r13
    rax = v7601;

    // 0x1415d526e: mov rdx, rax
    rdx = v7609;

    // 0x1415d527b: add rax, rdx
    rax = t189;

    // 0x1415d527e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3312;

    // 0x1415d5282: add rcx, rsi
    rcx = t190;

    // 0x1415d5285: add rcx, r15
    rcx = t191;

    // 0x1415d5288: add rcx, r12
    rcx = t192;

    // 0x1415d528b: add rcx, r13
    rcx = v7647;

    // 0x1415d5298: add rdx, rcx
    rdx = t193;

    // 0x1415d529f: add rdx, rax
    rdx = v7665;

    // 0x1415d52c1: sub r10, r14
    r10 = v7318;

    // 0x1415d52ce: add rax, r10
    rax = t194;

    // 0x1415d52d1: imul rax, qword ptr [rbp - 0x48]
    rax = v7735;

    // 0x1415d52d6: sub r10, rax
    r10 = t195;

    // 0x1415d52e3: add r10, rcx
    r10 = t196;

    // 0x1415d52ea: add rbx, qword ptr [rbp - 0x90]
    rbx = t197;

    // 0x1415d52f1: add rbx, qword ptr [rbp - 0x40]
    rbx = t198;

    // 0x1415d52f5: add rbx, r11
    rbx = t199;

    // 0x1415d52f8: add rbx, r14
    rbx = v7785;

    // 0x1415d52fb: add rbx, rax
    rbx = t200;

    // 0x1415d52fe: add rbx, r10
    rbx = v7801;

    // 0x1415d530b: add rax, rbx
    rax = t201;

    // 0x1415d530e: add rax, qword ptr [rbp - 0x10]
    rax = t202;

    // 0x1415d5312: mov r12, rdi
    r12 = v7470;

    // 0x1415d531c: pop rbp
    rbp = v2057;

    // 0x1403de191: mov rsp, r12
    rsp = v7835;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6285;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6361;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6550;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6754;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6948;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7462;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7564;

    // 0x14038d2f8: pop rax
    rax = v7895;

    // 0x14038d313: pop rax
    rax = v8163;

    // 0x14038d3d5: pop rbx
    rbx = v7913;

    // 0x14038d3d6: pop rax
    rax = v8210;

    // 0x142240c54: mov rax, qword ptr [r12 + 0xb8]
    rax = v8272;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8588;

    // 0x14038efcd: mov rsp, r12
    rsp = v8555;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t203;
    zmm0 = t204;
    zmm0 = t205;
    zmm0 = t206;
    zmm0 = t207;
    zmm0 = t208;
    zmm0 = t209;
    zmm0 = t210;
    zmm0 = t211;
    zmm0 = t212;

    // 0x14038f004: mov r12, rsp
    r12 = v8628;

    // 0x140076b80: mov rbp, rsp
    rbp = v9622;

    // 0x140076b87: mov r11, qword ptr [r12]
    r11 = v7863;

    // 0x140076b8b: mov rdx, qword ptr [r12 + 0x28]
    rdx = v7869;

    // 0x140076b99: mov rax, qword ptr [r12 + 0x48]
    rax = v7875;

    // 0x140076ba2: mov rbx, qword ptr [r12 + 0x80]
    rbx = v7883;

    // 0x140076bba: mov r8, qword ptr [r12 + 0xe0]
    r8 = v7893;

    // 0x140076bc2: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v7897;

    // 0x140076bce: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v7899;

    // 0x140076bda: mov r14, qword ptr [r12 + 0x118]
    r14 = v7905;

    // 0x140076be2: mov r15, qword ptr [r12 + 0x148]
    r15 = v8285;

    // 0x140076bea: mov r13, qword ptr [r12 + 0x150]
    r13 = v7915;

    // 0x140076bf2: mov r10, qword ptr [r12 + 0x168]
    r10 = v7919;

    // 0x140076c0a: mov rax, qword ptr [rbp - 8]
    rax = v9648;

    // 0x140076c22: mov rbx, qword ptr [r9 + 0x28]
    rbx = v5824;

    // 0x140076c30: xor r14, rbx
    r14 = v9819;

    // 0x140076c3c: cmovb r15d, r8d
    r15 = t213;

    // 0x140076c40: add r15d, -0x32
    r15 = t214;

    // 0x140076c4a: cmovae eax, r15d
    rax = t215;

    // 0x140076c91: cmovne r15, rdi
    r15 = t216;

    // 0x140076c98: mov esi, r11d
    rsi = t217;

    // 0x140076c9b: cmovne r11, rsi
    r11 = t218;

    // 0x140076ca3: mov rdi, r14
    rdi = v9821;

    // 0x140076ca6: cmove rdi, rdx
    rdi = t219;

    // 0x140076cb4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9714;

    // 0x140076cb8: lea rsi, [rax + rdi]
    rsi = t220;

    // 0x140076cbc: cmove rax, qword ptr [rbp - 0x18]
    rax = t221;

    // 0x140076cd6: cmovne r8, rdx
    r8 = t222;

    // 0x140076cea: cmove r14, qword ptr [rbp - 0x20]
    r14 = t223;

    // 0x140076cf7: cmove rdx, qword ptr [rbp - 0x28]
    rdx = t224;

    // 0x140076d14: cmove rsi, rdi
    rsi = t225;

    // 0x140076d20: cmovne rcx, r10
    rcx = t226;

    // 0x140076d28: pop rbp
    rbp = v7905;

    // 0x141fcefb0: mov rax, qword ptr [r12 + 0xa0]
    rax = v9894;

    // 0x1403c32b5: mov rsp, r12
    rsp = v9603;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10134;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v9937;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10134;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v9980;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10017;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v9879;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10041;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10175;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v7905;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9817;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v9978;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10175;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v10227;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x14038d2f8: pop rax
    rax = v10305;

    // 0x14038d313: pop rax
    rax = v10905;

    // 0x14038d3d5: pop rbx
    rbx = v10277;

    // 0x14038d3d6: pop rax
    rax = v10952;

    // 0x14038d3b5: lea r12, [rsp + 8]
    r12 = 0x7fff001fecd0;

    // 0x1416f7225: mov rax, qword ptr [r12 + 0x48]
    rax = v10239;

    // 0x1416f722a: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v10939;

    // 0x1416f7232: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c844: mov rbp, rsp
    rbp = v11381;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v11323;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v10263;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v11027;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v10560;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v10404;

    // 0x14006c89e: mov r10, rdi
    r10 = v11409;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v11487;

    // 0x14006c8df: cmovne r13, r15
    r13 = v11487;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v11487;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v11463;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11409;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v11403;

    // 0x14006c970: cmovne rdi, r15
    rdi = v11487;

    // 0x14006c97e: cmovne r8, r15
    r8 = v11487;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v11437;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v11450;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v11424;

    // 0x14006c9ce: pop rbp
    rbp = v10269;

    // 0x14006c844: mov rbp, rsp
    rbp = v11820;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v11612;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v11763;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v11413;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v11739;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v11792;

    // 0x14006c89e: mov r10, rdi
    r10 = v11848;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v11926;

    // 0x14006c8df: cmovne r13, r15
    r13 = v11926;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v11926;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v11902;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11848;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v11842;

    // 0x14006c970: cmovne rdi, r15
    rdi = v11926;

    // 0x14006c97e: cmovne r8, r15
    r8 = v11926;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v11876;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v11889;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v11863;

    // 0x14006c9ce: pop rbp
    rbp = v11815;

    // 0x14006c844: mov rbp, rsp
    rbp = v12259;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v12051;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v12202;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v11852;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v12178;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v12231;

    // 0x14006c89e: mov r10, rdi
    r10 = v12287;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v12365;

    // 0x14006c8df: cmovne r13, r15
    r13 = v12365;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v12365;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v12341;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v12287;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v12281;

    // 0x14006c970: cmovne rdi, r15
    rdi = v12365;

    // 0x14006c97e: cmovne r8, r15
    r8 = v12365;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v12315;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v12328;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v12302;

    // 0x14006c9ce: pop rbp
    rbp = v12254;

    // 0x14006c844: mov rbp, rsp
    rbp = v12698;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v12490;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v12641;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v12291;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v12617;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v12670;

    // 0x14006c89e: mov r10, rdi
    r10 = v12726;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v12804;

    // 0x14006c8df: cmovne r13, r15
    r13 = v12804;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v12804;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v12780;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v12726;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v12720;

    // 0x14006c970: cmovne rdi, r15
    rdi = v12804;

    // 0x14006c97e: cmovne r8, r15
    r8 = v12804;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v12754;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v12767;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v12741;

    // 0x14006c9ce: pop rbp
    rbp = v12693;

    // 0x14006c844: mov rbp, rsp
    rbp = v13137;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v12929;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v13080;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v12730;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v13056;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v13109;

    // 0x14006c89e: mov r10, rdi
    r10 = v13165;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v13243;

    // 0x14006c8df: cmovne r13, r15
    r13 = v13243;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v13243;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v13219;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13165;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v13159;

    // 0x14006c970: cmovne rdi, r15
    rdi = v13243;

    // 0x14006c97e: cmovne r8, r15
    r8 = v13243;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v13193;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v13206;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v13180;

    // 0x14006c9ce: pop rbp
    rbp = v13132;

    // 0x14006c844: mov rbp, rsp
    rbp = v13576;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v13368;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v13519;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v13169;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v13495;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v13548;

    // 0x14006c89e: mov r10, rdi
    r10 = v13604;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v13682;

    // 0x14006c8df: cmovne r13, r15
    r13 = v13682;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v13682;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v13658;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13604;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v13598;

    // 0x14006c970: cmovne rdi, r15
    rdi = v13682;

    // 0x14006c97e: cmovne r8, r15
    r8 = v13682;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v13632;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v13645;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v13619;

    // 0x14006c9ce: pop rbp
    rbp = v13571;

    // 0x14006c844: mov rbp, rsp
    rbp = v14015;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v13807;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v13958;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v13608;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v13934;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v13987;

    // 0x14006c89e: mov r10, rdi
    r10 = v14043;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v14121;

    // 0x14006c8df: cmovne r13, r15
    r13 = v14121;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v14121;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v14097;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14043;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v14037;

    // 0x14006c970: cmovne rdi, r15
    rdi = v14121;

    // 0x14006c97e: cmovne r8, r15
    r8 = v14121;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v14071;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v14084;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v14058;

    // 0x14006c9ce: pop rbp
    rbp = v14010;

    // 0x14006c844: mov rbp, rsp
    rbp = v14454;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v14246;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v14397;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v14047;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v14373;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v14426;

    // 0x14006c89e: mov r10, rdi
    r10 = v14482;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v14560;

    // 0x14006c8df: cmovne r13, r15
    r13 = v14560;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v14560;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v14536;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14482;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v14476;

    // 0x14006c970: cmovne rdi, r15
    rdi = v14560;

    // 0x14006c97e: cmovne r8, r15
    r8 = v14560;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v14510;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v14523;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v14497;

    // 0x14006c9ce: pop rbp
    rbp = v14449;

    // 0x14006c844: mov rbp, rsp
    rbp = v14893;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v14685;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v14836;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v14486;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v14812;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v14865;

    // 0x14006c89e: mov r10, rdi
    r10 = v14921;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v14999;

    // 0x14006c8df: cmovne r13, r15
    r13 = v14999;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v14999;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v14975;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14921;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v14915;

    // 0x14006c970: cmovne rdi, r15
    rdi = v14999;

    // 0x14006c97e: cmovne r8, r15
    r8 = v14999;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v14949;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v14962;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v14936;

    // 0x14006c9ce: pop rbp
    rbp = v14888;

    // 0x14006c844: mov rbp, rsp
    rbp = v15332;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v15124;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v15275;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v14925;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v15251;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v15304;

    // 0x14006c89e: mov r10, rdi
    r10 = v15360;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v15438;

    // 0x14006c8df: cmovne r13, r15
    r13 = v15438;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v15438;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v15414;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v15360;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v15354;

    // 0x14006c970: cmovne rdi, r15
    rdi = v15438;

    // 0x14006c97e: cmovne r8, r15
    r8 = v15438;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v15388;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v15401;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v15375;

    // 0x14006c9ce: pop rbp
    rbp = v15327;

    // 0x14006c844: mov rbp, rsp
    rbp = v15771;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v15563;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v15714;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v15364;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v15690;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v15743;

    // 0x14006c89e: mov r10, rdi
    r10 = v15799;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v15877;

    // 0x14006c8df: cmovne r13, r15
    r13 = v15877;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v15877;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v15853;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v15799;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v15793;

    // 0x14006c970: cmovne rdi, r15
    rdi = v15877;

    // 0x14006c97e: cmovne r8, r15
    r8 = v15877;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v15827;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v15840;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v15814;

    // 0x14006c9ce: pop rbp
    rbp = v15766;

    // 0x14006c844: mov rbp, rsp
    rbp = v16210;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v16002;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v16153;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v15803;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v16129;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v16182;

    // 0x14006c89e: mov r10, rdi
    r10 = v16238;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v16316;

    // 0x14006c8df: cmovne r13, r15
    r13 = v16316;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v16316;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v16292;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v16238;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v16232;

    // 0x14006c970: cmovne rdi, r15
    rdi = v16316;

    // 0x14006c97e: cmovne r8, r15
    r8 = v16316;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v16266;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v16279;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v16253;

    // 0x14006c9ce: pop rbp
    rbp = v16205;

    // 0x14006c844: mov rbp, rsp
    rbp = v16649;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v16441;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v16592;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v16242;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v16568;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v16621;

    // 0x14006c89e: mov r10, rdi
    r10 = v16677;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v16755;

    // 0x14006c8df: cmovne r13, r15
    r13 = v16755;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v16755;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v16731;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v16677;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v16671;

    // 0x14006c970: cmovne rdi, r15
    rdi = v16755;

    // 0x14006c97e: cmovne r8, r15
    r8 = v16755;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v16705;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v16718;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v16692;

    // 0x14006c9ce: pop rbp
    rbp = v16644;

    // 0x14006c844: mov rbp, rsp
    rbp = v17088;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v16880;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v17031;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v16681;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v17007;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v17060;

    // 0x14006c89e: mov r10, rdi
    r10 = v17116;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v17194;

    // 0x14006c8df: cmovne r13, r15
    r13 = v17194;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v17194;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v17170;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v17116;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v17110;

    // 0x14006c970: cmovne rdi, r15
    rdi = v17194;

    // 0x14006c97e: cmovne r8, r15
    r8 = v17194;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v17144;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v17157;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v17131;

    // 0x14006c9ce: pop rbp
    rbp = v17083;

    // 0x14006c844: mov rbp, rsp
    rbp = v17527;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v17319;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v17470;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v17120;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v17446;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v17499;

    // 0x14006c89e: mov r10, rdi
    r10 = v17555;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v17633;

    // 0x14006c8df: cmovne r13, r15
    r13 = v17633;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v17633;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v17609;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v17555;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v17549;

    // 0x14006c970: cmovne rdi, r15
    rdi = v17633;

    // 0x14006c97e: cmovne r8, r15
    r8 = v17633;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v17583;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v17596;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v17570;

    // 0x14006c9ce: pop rbp
    rbp = v17522;

    // 0x14006c844: mov rbp, rsp
    rbp = v17966;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v17758;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v17909;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v17559;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v17885;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v17938;

    // 0x14006c89e: mov r10, rdi
    r10 = v17994;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v18072;

    // 0x14006c8df: cmovne r13, r15
    r13 = v18072;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v18072;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v18048;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v17994;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v17988;

    // 0x14006c970: cmovne rdi, r15
    rdi = v18072;

    // 0x14006c97e: cmovne r8, r15
    r8 = v18072;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v18022;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v18035;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v18009;

    // 0x14006c9ce: pop rbp
    rbp = v17961;

    // 0x14006c844: mov rbp, rsp
    rbp = v18405;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v18197;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v18348;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v17998;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v18324;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v18377;

    // 0x14006c89e: mov r10, rdi
    r10 = v18433;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v18511;

    // 0x14006c8df: cmovne r13, r15
    r13 = v18511;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v18511;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v18487;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v18433;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v18427;

    // 0x14006c970: cmovne rdi, r15
    rdi = v18511;

    // 0x14006c97e: cmovne r8, r15
    r8 = v18511;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v18461;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v18474;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v18448;

    // 0x14006c9ce: pop rbp
    rbp = v18400;

    // 0x14006c844: mov rbp, rsp
    rbp = v18844;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v18636;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v18787;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v18437;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v18763;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v18816;

    // 0x14006c89e: mov r10, rdi
    r10 = v18872;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v18950;

    // 0x14006c8df: cmovne r13, r15
    r13 = v18950;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v18950;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v18926;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v18872;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v18866;

    // 0x14006c970: cmovne rdi, r15
    rdi = v18950;

    // 0x14006c97e: cmovne r8, r15
    r8 = v18950;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v18900;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v18913;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v18887;

    // 0x14006c9ce: pop rbp
    rbp = v18839;

    // 0x14006c844: mov rbp, rsp
    rbp = v19283;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v19075;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v19226;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v18876;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v19202;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v19255;

    // 0x14006c89e: mov r10, rdi
    r10 = v19311;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v19389;

    // 0x14006c8df: cmovne r13, r15
    r13 = v19389;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v19389;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v19365;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v19311;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v19305;

    // 0x14006c970: cmovne rdi, r15
    rdi = v19389;

    // 0x14006c97e: cmovne r8, r15
    r8 = v19389;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v19339;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v19352;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v19326;

    // 0x14006c9ce: pop rbp
    rbp = v19278;

    // 0x14006c844: mov rbp, rsp
    rbp = v19722;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v19514;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v19665;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v19315;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v19641;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v19694;

    // 0x14006c89e: mov r10, rdi
    r10 = v19750;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v19828;

    // 0x14006c8df: cmovne r13, r15
    r13 = v19828;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v19828;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v19804;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v19750;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v19744;

    // 0x14006c970: cmovne rdi, r15
    rdi = v19828;

    // 0x14006c97e: cmovne r8, r15
    r8 = v19828;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v19778;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v19791;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v19765;

    // 0x14006c9ce: pop rbp
    rbp = v19717;

    // 0x14006c844: mov rbp, rsp
    rbp = v20161;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v19953;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v20104;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v19754;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v20080;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v20133;

    // 0x14006c89e: mov r10, rdi
    r10 = v20189;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v20267;

    // 0x14006c8df: cmovne r13, r15
    r13 = v20267;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v20267;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v20243;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v20189;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v20183;

    // 0x14006c970: cmovne rdi, r15
    rdi = v20267;

    // 0x14006c97e: cmovne r8, r15
    r8 = v20267;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v20217;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v20230;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v20204;

    // 0x14006c9ce: pop rbp
    rbp = v20156;

    // 0x14006c844: mov rbp, rsp
    rbp = v20600;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v20392;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v20543;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v20193;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v20519;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v20572;

    // 0x14006c89e: mov r10, rdi
    r10 = v20628;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v20706;

    // 0x14006c8df: cmovne r13, r15
    r13 = v20706;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v20706;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v20682;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v20628;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v20622;

    // 0x14006c970: cmovne rdi, r15
    rdi = v20706;

    // 0x14006c97e: cmovne r8, r15
    r8 = v20706;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v20656;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v20669;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v20643;

    // 0x14006c9ce: pop rbp
    rbp = v20595;

    // 0x14006c844: mov rbp, rsp
    rbp = v21039;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v20831;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v20982;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v20632;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v20958;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v21011;

    // 0x14006c89e: mov r10, rdi
    r10 = v21067;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v21145;

    // 0x14006c8df: cmovne r13, r15
    r13 = v21145;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v21145;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v21121;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v21067;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v21061;

    // 0x14006c970: cmovne rdi, r15
    rdi = v21145;

    // 0x14006c97e: cmovne r8, r15
    r8 = v21145;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v21095;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v21108;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v21082;

    // 0x14006c9ce: pop rbp
    rbp = v21034;

    // 0x14006c844: mov rbp, rsp
    rbp = v21478;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v21270;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v21421;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v21071;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v21397;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v21450;

    // 0x14006c89e: mov r10, rdi
    r10 = v21506;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v21584;

    // 0x14006c8df: cmovne r13, r15
    r13 = v21584;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v21584;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v21560;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v21506;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v21500;

    // 0x14006c970: cmovne rdi, r15
    rdi = v21584;

    // 0x14006c97e: cmovne r8, r15
    r8 = v21584;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v21534;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v21547;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v21521;

    // 0x14006c9ce: pop rbp
    rbp = v21473;

    // 0x14006c844: mov rbp, rsp
    rbp = v21917;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v21709;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v21860;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v21510;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v21836;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v21889;

    // 0x14006c89e: mov r10, rdi
    r10 = v21945;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v22023;

    // 0x14006c8df: cmovne r13, r15
    r13 = v22023;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v22023;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v21999;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v21945;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v21939;

    // 0x14006c970: cmovne rdi, r15
    rdi = v22023;

    // 0x14006c97e: cmovne r8, r15
    r8 = v22023;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v21973;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v21986;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v21960;

    // 0x14006c9ce: pop rbp
    rbp = v21912;

    // 0x14006c844: mov rbp, rsp
    rbp = v22356;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v22148;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v22299;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v21949;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v22275;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v22328;

    // 0x14006c89e: mov r10, rdi
    r10 = v22384;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v22462;

    // 0x14006c8df: cmovne r13, r15
    r13 = v22462;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v22462;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v22438;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v22384;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v22378;

    // 0x14006c970: cmovne rdi, r15
    rdi = v22462;

    // 0x14006c97e: cmovne r8, r15
    r8 = v22462;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v22412;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v22425;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v22399;

    // 0x14006c9ce: pop rbp
    rbp = v22351;

    // 0x14006c844: mov rbp, rsp
    rbp = v22795;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v22587;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v22738;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v22388;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v22714;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v22767;

    // 0x14006c89e: mov r10, rdi
    r10 = v22823;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v22901;

    // 0x14006c8df: cmovne r13, r15
    r13 = v22901;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v22901;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v22877;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v22823;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v22817;

    // 0x14006c970: cmovne rdi, r15
    rdi = v22901;

    // 0x14006c97e: cmovne r8, r15
    r8 = v22901;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v22851;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v22864;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v22838;

    // 0x14006c9ce: pop rbp
    rbp = v22790;

    // 0x14006c844: mov rbp, rsp
    rbp = v23234;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v23026;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v23177;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v22827;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v23153;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v23206;

    // 0x14006c89e: mov r10, rdi
    r10 = v23262;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v23340;

    // 0x14006c8df: cmovne r13, r15
    r13 = v23340;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v23340;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v23316;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v23262;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v23256;

    // 0x14006c970: cmovne rdi, r15
    rdi = v23340;

    // 0x14006c97e: cmovne r8, r15
    r8 = v23340;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v23290;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v23303;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v23277;

    // 0x14006c9ce: pop rbp
    rbp = v23229;

    // 0x14006c844: mov rbp, rsp
    rbp = v23673;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v23465;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v23616;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v23266;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v23592;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v23645;

    // 0x14006c89e: mov r10, rdi
    r10 = v23701;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v23779;

    // 0x14006c8df: cmovne r13, r15
    r13 = v23779;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v23779;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v23755;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v23701;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v23695;

    // 0x14006c970: cmovne rdi, r15
    rdi = v23779;

    // 0x14006c97e: cmovne r8, r15
    r8 = v23779;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v23729;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v23742;

    // 0x14006c9c6: mov rax, qword ptr [rbp - 0x18]
    rax = v23716;

    // 0x14006c9ce: pop rbp
    rbp = v23668;

    // 0x14006c844: mov rbp, rsp
    rbp = v24112;

    // 0x14006c847: sub rsp, 0x30
    rsp = 0x7fff001fec90;

    // 0x14006c84b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v10239;

    // 0x14006c850: mov r11, qword ptr [r12 + 0xa0]
    r11 = v10939;

    // 0x14006c858: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11014;

    // 0x14006c860: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v23904;

    // 0x14006c868: mov rax, qword ptr [r12 + 0xf8]
    rax = v24055;

    // 0x14006c870: mov rcx, qword ptr [r12 + 0x148]
    rcx = v23705;

    // 0x14006c889: mov rsi, qword ptr [r12 + 0x28]
    rsi = v24031;

    // 0x14006c892: mov rsi, qword ptr [r12 + 0x168]
    rsi = v24084;

    // 0x14006c89e: mov r10, rdi
    r10 = v24140;

    // 0x14006c8cf: lea r15, [rbp - 0x30]
    r15 = 0x7fff001fec90;

    // 0x14006c8d3: cmovne r14, r15
    r14 = v24218;

    // 0x14006c8df: cmovne r13, r15
    r13 = v24218;

    // 0x14006c8ef: cmovne r8, r15
    r8 = v24218;

    // 0x14006c93e: or esi, r10d
    rsi = 0x1013a8e0;

    // 0x14006c941: mov r10, qword ptr [rbp - 0x20]
    r10 = v24194;

    // 0x14006c945: mov rdi, qword ptr [r11 + 0x38]
    rdi = v11323;

    // 0x14006c949: xor r9d, dword ptr [rdi + rax*4]
    r9 = 0xc48a8b;

    // 0x14006c94d: mov rdi, qword ptr [r11 + 0x30]
    rdi = v11317;

    // 0x14006c955: mov rdi, qword ptr [rbp - 0x28]
    rdi = v24140;

    // 0x14006c960: mov rdi, qword ptr [r8]
    rdi = v24134;

    // 0x14006c970: cmovne rdi, r15
    rdi = v24218;

    // 0x14006c97e: cmovne r8, r15
    r8 = v24218;

    // 0x14006c982: xor bl, 5
    rbx = 0x7fff001feefa;

    // 0x14006c996: mov rdx, qword ptr [rbp - 8]
    rdx = v24168;

    // 0x14006c9ba: mov rax, qword ptr [rbp - 0x10]
    rax = v24181;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t241;
    *(uint8_t*)0x7fff001fee96 = t242;
    *(uint8_t*)0x7fff001fee95 = t243;
    *(uint8_t*)0x7fff001fee94 = t244;
    *(uint8_t*)0x7fff001fee93 = t245;
    *(uint8_t*)0x7fff001fee92 = t246;
    *(uint8_t*)0x7fff001fee91 = t247;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t269;
    *(uint8_t*)0x7fff001fef3e = t270;
    *(uint8_t*)0x7fff001fef3d = t271;
    *(uint8_t*)0x7fff001fef3c = t272;
    *(uint8_t*)0x7fff001fef3b = t273;
    *(uint8_t*)0x7fff001fef3a = t274;
    *(uint8_t*)0x7fff001fef39 = t275;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t276;
    *(uint8_t*)0x7fff001fef46 = t277;
    *(uint8_t*)0x7fff001fef45 = t278;
    *(uint8_t*)0x7fff001fef44 = t279;
    *(uint8_t*)0x7fff001fef43 = t280;
    *(uint8_t*)0x7fff001fef42 = t281;
    *(uint8_t*)0x7fff001fef41 = t282;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14045d9e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d4c3e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d4c4f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415d424c: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415d425f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t311;
    *(uint8_t*)0x7fff001fedbe = t312;
    *(uint8_t*)0x7fff001fedbd = t313;
    *(uint8_t*)0x7fff001fedbc = t314;
    *(uint8_t*)0x7fff001fedbb = t315;
    *(uint8_t*)0x7fff001fedba = t316;
    *(uint8_t*)0x7fff001fedb9 = t317;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1415d426b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t318;
    *(uint8_t*)0x7fff001fee0e = t319;
    *(uint8_t*)0x7fff001fee0d = t320;
    *(uint8_t*)0x7fff001fee0c = t321;
    *(uint8_t*)0x7fff001fee0b = t322;
    *(uint8_t*)0x7fff001fee0a = t323;
    *(uint8_t*)0x7fff001fee09 = t324;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1415d4284: cmp rcx, 1
    *(bytes<0>*)<sym> = t325;

    // 0x1415d4288: adc edi, 0
    *(bytes<0>*)<sym> = t326;

    // 0x1415d429f: mov r12d, edx
    *(bytes<0>*)<sym> = t327;

    // 0x1415d42a2: and r12d, 3
    *(bytes<0>*)<sym> = t328;

    // 0x1415d4343: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t329;
    *(uint8_t*)0x7fff001fedfe = t330;
    *(uint8_t*)0x7fff001fedfd = t331;
    *(uint8_t*)0x7fff001fedfc = t332;
    *(uint8_t*)0x7fff001fedfb = t333;
    *(uint8_t*)0x7fff001fedfa = t334;
    *(uint8_t*)0x7fff001fedf9 = t335;
    *(uint64_t*)0x7fff001fedf8 = v2939;

    // 0x1415d439c: cmp r14, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x1415d43a7: and ecx, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x1415d43a9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t338;
    *(uint8_t*)0x7fff001fedf6 = t339;
    *(uint8_t*)0x7fff001fedf5 = t340;
    *(uint8_t*)0x7fff001fedf4 = t341;
    *(uint8_t*)0x7fff001fedf3 = t342;
    *(uint8_t*)0x7fff001fedf2 = t343;
    *(uint8_t*)0x7fff001fedf1 = t344;
    *(uint64_t*)0x7fff001fedf0 = v3181;

    // 0x1415d43be: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4eb88e6fbdc66ceb;

    // 0x1415d43c5: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v3220;

    // 0x1415d43d8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4eb88e6fbdc66cec;

    // 0x1415d43ff: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3252;

    // 0x1415d4403: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2871;

    // 0x1415d440d: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3312;

    // 0x1415d4415: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t345;
    *(uint8_t*)0x7fff001fed06 = t346;
    *(uint8_t*)0x7fff001fed05 = t347;
    *(uint8_t*)0x7fff001fed04 = t348;
    *(uint8_t*)0x7fff001fed03 = t349;
    *(uint8_t*)0x7fff001fed02 = t350;
    *(uint8_t*)0x7fff001fed01 = t351;
    *(uint64_t*)0x7fff001fed00 = v3325;

    // 0x1415d4420: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t352;
    *(uint8_t*)0x7fff001fecfe = t353;
    *(uint8_t*)0x7fff001fecfd = t354;
    *(uint8_t*)0x7fff001fecfc = t355;
    *(uint8_t*)0x7fff001fecfb = t356;
    *(uint8_t*)0x7fff001fecfa = t357;
    *(uint8_t*)0x7fff001fecf9 = t358;
    *(uint64_t*)0x7fff001fecf8 = v3338;

    // 0x1415d442b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3351;

    // 0x1415d4436: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3364;

    // 0x1415d4441: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3377;

    // 0x1415d444f: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t359;
    *(uint8_t*)0x7fff001fecf6 = t360;
    *(uint8_t*)0x7fff001fecf5 = t361;
    *(uint8_t*)0x7fff001fecf4 = t362;
    *(uint8_t*)0x7fff001fecf3 = t363;
    *(uint8_t*)0x7fff001fecf2 = t364;
    *(uint8_t*)0x7fff001fecf1 = t365;
    *(uint64_t*)0x7fff001fecf0 = v3390;

    // 0x1415d445d: mov qword ptr [rbp - 0x148], r11
    *(uint64_t*)0x7fff001fece8 = v3403;

    // 0x1415d446b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t366;
    *(uint8_t*)0x7fff001fed96 = t367;
    *(uint8_t*)0x7fff001fed95 = t368;
    *(uint8_t*)0x7fff001fed94 = t369;
    *(uint8_t*)0x7fff001fed93 = t370;
    *(uint8_t*)0x7fff001fed92 = t371;
    *(uint8_t*)0x7fff001fed91 = t372;
    *(uint64_t*)0x7fff001fed90 = v3416;

    // 0x1415d4479: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t373;
    *(uint8_t*)0x7fff001fece6 = t374;
    *(uint8_t*)0x7fff001fece5 = t375;
    *(uint8_t*)0x7fff001fece4 = t376;
    *(uint8_t*)0x7fff001fece3 = t377;
    *(uint8_t*)0x7fff001fece2 = t378;
    *(uint8_t*)0x7fff001fece1 = t379;
    *(uint64_t*)0x7fff001fece0 = v3429;

    // 0x1415d4484: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3442;

    // 0x1415d4521: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3480;

    // 0x1415d454a: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v3539;

    // 0x1415d45b5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3796;

    // 0x1415d460f: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3900;

    // 0x1415d4620: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3926;

    // 0x1415d4657: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t380;
    *(uint8_t*)0x7fff001fee16 = t381;
    *(uint8_t*)0x7fff001fee15 = t382;
    *(uint8_t*)0x7fff001fee14 = t383;
    *(uint8_t*)0x7fff001fee13 = t384;
    *(uint8_t*)0x7fff001fee12 = t385;
    *(uint8_t*)0x7fff001fee11 = t386;
    *(uint64_t*)0x7fff001fee10 = v4011;

    // 0x1415d46dc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4162;

    // 0x1415d4765: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3250;

    // 0x1415d47e2: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4452;

    // 0x1415d4883: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4637;

    // 0x1415d48a4: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4677;

    // 0x1415d48b7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t387;
    *(uint8_t*)0x7fff001fee16 = t388;
    *(uint8_t*)0x7fff001fee15 = t389;
    *(uint8_t*)0x7fff001fee14 = t390;
    *(uint8_t*)0x7fff001fee13 = t391;
    *(uint8_t*)0x7fff001fee12 = t392;
    *(uint8_t*)0x7fff001fee11 = t393;
    *(uint64_t*)0x7fff001fee10 = v4701;

    // 0x1415d48bf: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4716;

    // 0x1415d48cb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4733;

    // 0x1415d48d3: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v4748;

    // 0x1415d48de: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v4763;

    // 0x1415d48e9: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v4778;

    // 0x1415d48f3: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4793;

    // 0x1415d494b: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4899;

    // 0x1415d495f: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v4921;

    // 0x1415d49c9: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t394;
    *(uint8_t*)0x7fff001fed1e = t395;
    *(uint8_t*)0x7fff001fed1d = t396;
    *(uint8_t*)0x7fff001fed1c = t397;
    *(uint8_t*)0x7fff001fed1b = t398;
    *(uint8_t*)0x7fff001fed1a = t399;
    *(uint8_t*)0x7fff001fed19 = t400;
    *(uint64_t*)0x7fff001fed18 = v5041;

    // 0x1415d4a9d: cmp r8, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x1415d4aa8: and ecx, esi
    *(bytes<0>*)<sym> = t402;

    // 0x1415d4aad: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t403;
    *(uint8_t*)0x7fff001fedfe = t404;
    *(uint8_t*)0x7fff001fedfd = t405;
    *(uint8_t*)0x7fff001fedfc = t406;
    *(uint8_t*)0x7fff001fedfb = t407;
    *(uint8_t*)0x7fff001fedfa = t408;
    *(uint8_t*)0x7fff001fedf9 = t409;
    *(uint64_t*)0x7fff001fedf8 = v5310;

    // 0x1415d4ae0: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t410;
    *(uint8_t*)0x7fff001fed2e = t411;
    *(uint8_t*)0x7fff001fed2d = t412;
    *(uint8_t*)0x7fff001fed2c = t413;
    *(uint8_t*)0x7fff001fed2b = t414;
    *(uint8_t*)0x7fff001fed2a = t415;
    *(uint8_t*)0x7fff001fed29 = t416;
    *(uint64_t*)0x7fff001fed28 = v5381;

    // 0x1415d4b77: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5555;

    // 0x1415d4b94: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5600;

    // 0x1415d4bdc: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5687;

    // 0x1415d4c25: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5774;

    // 0x1415d4c5f: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v5824;

    // 0x1415d4c93: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5824;

    // 0x1415d4ca5: mov qword ptr [r11 + r9], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xa7;
    *(uint64_t*)0x7fff001ff008 = v5894;

    // 0x1415d4cb3: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v5920;

    // 0x1415d4d14: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v6043;

    // 0x1415d4d77: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t417;
    *(uint8_t*)0x7fff001fee26 = t418;
    *(uint8_t*)0x7fff001fee25 = t419;
    *(uint8_t*)0x7fff001fee24 = t420;
    *(uint8_t*)0x7fff001fee23 = t421;
    *(uint8_t*)0x7fff001fee22 = t422;
    *(uint8_t*)0x7fff001fee21 = t423;
    *(uint64_t*)0x7fff001fee20 = v6194;

    // 0x1415d4e0c: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v6213;

    // 0x1415d4e4a: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d4e51: cmp r10, rdi
    *(bytes<0>*)<sym> = v6437;

    // 0x1415d4f33: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v6263;

    // 0x1415d4f41: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v6183;

    // 0x1415d501c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6954;

    // 0x1415d502e: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6971;

    // 0x1415d505f: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t424;
    *(uint8_t*)0x7fff001fee46 = t425;
    *(uint8_t*)0x7fff001fee45 = t426;
    *(uint8_t*)0x7fff001fee44 = t427;
    *(uint8_t*)0x7fff001fee43 = t428;
    *(uint8_t*)0x7fff001fee42 = t429;
    *(uint8_t*)0x7fff001fee41 = t430;
    *(uint64_t*)0x7fff001fee40 = v7016;

    // 0x1415d5062: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
    *(uint64_t*)0x7fff001fee48 = v6285;

    // 0x1415d5066: mov qword ptr [rcx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t438;
    *(uint8_t*)0x7fff001fee76 = t439;
    *(uint8_t*)0x7fff001fee75 = t440;
    *(uint8_t*)0x7fff001fee74 = t441;
    *(uint8_t*)0x7fff001fee73 = t442;
    *(uint8_t*)0x7fff001fee72 = t443;
    *(uint8_t*)0x7fff001fee71 = t444;
    *(uint64_t*)0x7fff001fee70 = v6361;

    // 0x1415d506a: mov qword ptr [rcx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t445;
    *(uint8_t*)0x7fff001fef2e = t446;
    *(uint8_t*)0x7fff001fef2d = t447;
    *(uint8_t*)0x7fff001fef2c = t448;
    *(uint8_t*)0x7fff001fef2b = t449;
    *(uint8_t*)0x7fff001fef2a = t450;
    *(uint8_t*)0x7fff001fef29 = t451;
    *(uint64_t*)0x7fff001fef28 = v6550;

    // 0x1415d5071: mov qword ptr [rcx + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v6754;

    // 0x1415d5078: mov qword ptr [rcx + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t452;
    *(uint8_t*)0x7fff001fef3e = t453;
    *(uint8_t*)0x7fff001fef3d = t454;
    *(uint8_t*)0x7fff001fef3c = t455;
    *(uint8_t*)0x7fff001fef3b = t456;
    *(uint8_t*)0x7fff001fef3a = t457;
    *(uint8_t*)0x7fff001fef39 = t458;
    *(uint64_t*)0x7fff001fef38 = v6948;

    // 0x1415d5158: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t459;
    *(uint8_t*)0x7fff001fedf6 = t460;
    *(uint8_t*)0x7fff001fedf5 = t461;
    *(uint8_t*)0x7fff001fedf4 = t462;
    *(uint8_t*)0x7fff001fedf3 = t463;
    *(uint8_t*)0x7fff001fedf2 = t464;
    *(uint8_t*)0x7fff001fedf1 = t465;
    *(uint64_t*)0x7fff001fedf0 = v7273;

    // 0x1415d51f5: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t466;
    *(uint8_t*)0x7fff001fef96 = t467;
    *(uint8_t*)0x7fff001fef95 = t468;
    *(uint8_t*)0x7fff001fef94 = t469;
    *(uint8_t*)0x7fff001fef93 = t470;
    *(uint8_t*)0x7fff001fef92 = t471;
    *(uint8_t*)0x7fff001fef91 = t472;
    *(uint64_t*)0x7fff001fef90 = v7462;

    // 0x1415d5257: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t473;
    *(uint8_t*)0x7fff001fefb6 = t474;
    *(uint8_t*)0x7fff001fefb5 = t475;
    *(uint8_t*)0x7fff001fefb4 = t476;
    *(uint8_t*)0x7fff001fefb3 = t477;
    *(uint8_t*)0x7fff001fefb2 = t478;
    *(uint8_t*)0x7fff001fefb1 = t479;
    *(uint64_t*)0x7fff001fefb0 = v7564;

    // 0x1415d52a2: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t480;
    *(uint8_t*)0x7fff001fefde = t481;
    *(uint8_t*)0x7fff001fefdd = t482;
    *(uint8_t*)0x7fff001fefdc = t483;
    *(uint8_t*)0x7fff001fefdb = t484;
    *(uint8_t*)0x7fff001fefda = t485;
    *(uint8_t*)0x7fff001fefd9 = t486;
    *(uint64_t*)0x7fff001fefd8 = v7677;

    // 0x1415d52ba: mov qword ptr [rdi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7706;

    // 0x1403de1a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x1403de1a5;

    // 0x14045be2c: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x14045be31;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t487;
    *(uint8_t*)0x7fff001fee3e = t488;
    *(uint8_t*)0x7fff001fee3d = t489;
    *(uint8_t*)0x7fff001fee3c = t490;
    *(uint8_t*)0x7fff001fee3b = t491;
    *(uint8_t*)0x7fff001fee3a = t492;
    *(uint8_t*)0x7fff001fee39 = t493;
    *(uint64_t*)0x7fff001fee38 = v7863;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t494;
    *(uint8_t*)0x7fff001fee66 = t495;
    *(uint8_t*)0x7fff001fee65 = t496;
    *(uint8_t*)0x7fff001fee64 = t497;
    *(uint8_t*)0x7fff001fee63 = t498;
    *(uint8_t*)0x7fff001fee62 = t499;
    *(uint8_t*)0x7fff001fee61 = t500;
    *(uint64_t*)0x7fff001fee60 = v7869;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x60;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x4;
    *(uint64_t*)0x7fff001fee78 = v7873;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t501;
    *(uint8_t*)0x7fff001fee86 = t502;
    *(uint8_t*)0x7fff001fee85 = t503;
    *(uint8_t*)0x7fff001fee84 = t504;
    *(uint8_t*)0x7fff001fee83 = t505;
    *(uint8_t*)0x7fff001fee82 = t506;
    *(uint8_t*)0x7fff001fee81 = t507;
    *(uint64_t*)0x7fff001fee80 = v7875;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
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

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t508;
    *(uint8_t*)0x7fff001feebe = t509;
    *(uint8_t*)0x7fff001feebd = t510;
    *(uint8_t*)0x7fff001feebc = t511;
    *(uint8_t*)0x7fff001feebb = t512;
    *(uint8_t*)0x7fff001feeba = t513;
    *(uint8_t*)0x7fff001feeb9 = t514;
    *(uint64_t*)0x7fff001feeb8 = v7883;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v7895;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v8149;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v8163;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x7f;
    *(uint8_t*)0x7fff001feedc = 0xff;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x1f;
    *(uint8_t*)0x7fff001feed9 = 0xef;
    *(uint64_t*)0x7fff001feed8 = v8197;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v8210;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t515;
    *(uint8_t*)0x7fff001fee1e = t516;
    *(uint8_t*)0x7fff001fee1d = t517;
    *(uint8_t*)0x7fff001fee1c = t518;
    *(uint8_t*)0x7fff001fee1b = t519;
    *(uint8_t*)0x7fff001fee1a = t520;
    *(uint8_t*)0x7fff001fee19 = t521;
    *(uint64_t*)0x7fff001fee18 = v7913;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v8272;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t522;
    *(uint8_t*)0x7fff001fef1e = t523;
    *(uint8_t*)0x7fff001fef1d = t524;
    *(uint8_t*)0x7fff001fef1c = t525;
    *(uint8_t*)0x7fff001fef1b = t526;
    *(uint8_t*)0x7fff001fef1a = t527;
    *(uint8_t*)0x7fff001fef19 = t528;
    *(uint64_t*)0x7fff001fef18 = v7893;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v8288;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t529;
    *(uint8_t*)0x7fff001fef2e = t530;
    *(uint8_t*)0x7fff001fef2d = t531;
    *(uint8_t*)0x7fff001fef2c = t532;
    *(uint8_t*)0x7fff001fef2b = t533;
    *(uint8_t*)0x7fff001fef2a = t534;
    *(uint8_t*)0x7fff001fef29 = t535;
    *(uint64_t*)0x7fff001fef28 = v7897;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t536;
    *(uint8_t*)0x7fff001fef36 = t537;
    *(uint8_t*)0x7fff001fef35 = t538;
    *(uint8_t*)0x7fff001fef34 = t539;
    *(uint8_t*)0x7fff001fef33 = t540;
    *(uint8_t*)0x7fff001fef32 = t541;
    *(uint8_t*)0x7fff001fef31 = t542;
    *(uint64_t*)0x7fff001fef30 = v7899;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v7901;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t543;
    *(uint8_t*)0x7fff001fef56 = t544;
    *(uint8_t*)0x7fff001fef55 = t545;
    *(uint8_t*)0x7fff001fef54 = t546;
    *(uint8_t*)0x7fff001fef53 = t547;
    *(uint8_t*)0x7fff001fef52 = t548;
    *(uint8_t*)0x7fff001fef51 = t549;
    *(uint64_t*)0x7fff001fef50 = v7905;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v7907;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t550;
    *(uint8_t*)0x7fff001fef86 = t551;
    *(uint8_t*)0x7fff001fef85 = t552;
    *(uint8_t*)0x7fff001fef84 = t553;
    *(uint8_t*)0x7fff001fef83 = t554;
    *(uint8_t*)0x7fff001fef82 = t555;
    *(uint8_t*)0x7fff001fef81 = t556;
    *(uint64_t*)0x7fff001fef80 = v8285;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t557;
    *(uint8_t*)0x7fff001fef8e = t558;
    *(uint8_t*)0x7fff001fef8d = t559;
    *(uint8_t*)0x7fff001fef8c = t560;
    *(uint8_t*)0x7fff001fef8b = t561;
    *(uint8_t*)0x7fff001fef8a = t562;
    *(uint8_t*)0x7fff001fef89 = t563;
    *(uint64_t*)0x7fff001fef88 = v7915;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t564;
    *(uint8_t*)0x7fff001fefa6 = t565;
    *(uint8_t*)0x7fff001fefa5 = t566;
    *(uint8_t*)0x7fff001fefa4 = t567;
    *(uint8_t*)0x7fff001fefa3 = t568;
    *(uint8_t*)0x7fff001fefa2 = t569;
    *(uint8_t*)0x7fff001fefa1 = t570;
    *(uint64_t*)0x7fff001fefa0 = v7919;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x142240c6f: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v8588;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8610;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t571;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = v7976;
    *(uint8_t*)0x7fff001fecde = v7977;
    *(uint8_t*)0x7fff001fecdd = v7978;
    *(uint8_t*)0x7fff001fecdc = v7979;
    *(uint8_t*)0x7fff001fecdb = v7980;
    *(uint8_t*)0x7fff001fecda = v7981;
    *(uint8_t*)0x7fff001fecd9 = v7982;
    *(uint8_t*)0x7fff001fecd7 = v7957;
    *(uint8_t*)0x7fff001fecd6 = v7958;
    *(uint8_t*)0x7fff001fecd5 = v7959;
    *(uint8_t*)0x7fff001fecd4 = v7960;
    *(uint8_t*)0x7fff001fecd3 = v7961;
    *(uint8_t*)0x7fff001fecd2 = v7962;
    *(uint8_t*)0x7fff001fecd1 = v7963;
    *(uint128_t*)0x7fff001fecd0 = v8643;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t572;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = v8006;
    *(uint8_t*)0x7fff001fecfe = v8007;
    *(uint8_t*)0x7fff001fecfd = v8008;
    *(uint8_t*)0x7fff001fecfc = v8009;
    *(uint8_t*)0x7fff001fecfb = v8010;
    *(uint8_t*)0x7fff001fecfa = v8011;
    *(uint8_t*)0x7fff001fecf9 = v8012;
    *(uint8_t*)0x7fff001fecf7 = v7987;
    *(uint8_t*)0x7fff001fecf6 = v7988;
    *(uint8_t*)0x7fff001fecf5 = v7989;
    *(uint8_t*)0x7fff001fecf4 = v7990;
    *(uint8_t*)0x7fff001fecf3 = v7991;
    *(uint8_t*)0x7fff001fecf2 = v7992;
    *(uint8_t*)0x7fff001fecf1 = v7993;
    *(uint128_t*)0x7fff001fecf0 = v8720;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t573;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = v8047;
    *(uint8_t*)0x7fff001fed1e = v8048;
    *(uint8_t*)0x7fff001fed1d = v8049;
    *(uint8_t*)0x7fff001fed1c = v8050;
    *(uint8_t*)0x7fff001fed1b = v8051;
    *(uint8_t*)0x7fff001fed1a = v8052;
    *(uint8_t*)0x7fff001fed19 = v8053;
    *(uint8_t*)0x7fff001fed17 = v8036;
    *(uint8_t*)0x7fff001fed16 = v8037;
    *(uint8_t*)0x7fff001fed15 = v8038;
    *(uint8_t*)0x7fff001fed14 = v8039;
    *(uint8_t*)0x7fff001fed13 = v8040;
    *(uint8_t*)0x7fff001fed12 = v8041;
    *(uint8_t*)0x7fff001fed11 = v8042;
    *(uint128_t*)0x7fff001fed10 = v8797;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t574;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v8153;
    *(uint8_t*)0x7fff001fed5e = v8154;
    *(uint8_t*)0x7fff001fed5d = v8155;
    *(uint8_t*)0x7fff001fed5c = v8156;
    *(uint8_t*)0x7fff001fed5b = v8157;
    *(uint8_t*)0x7fff001fed5a = v8158;
    *(uint8_t*)0x7fff001fed59 = v8159;
    *(uint8_t*)0x7fff001fed57 = v8115;
    *(uint8_t*)0x7fff001fed56 = v8116;
    *(uint8_t*)0x7fff001fed55 = v8117;
    *(uint8_t*)0x7fff001fed54 = v8118;
    *(uint8_t*)0x7fff001fed53 = v8119;
    *(uint8_t*)0x7fff001fed52 = v8120;
    *(uint8_t*)0x7fff001fed51 = v8121;
    *(uint128_t*)0x7fff001fed50 = v8950;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t575;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v8343;
    *(uint8_t*)0x7fff001fedbe = v8344;
    *(uint8_t*)0x7fff001fedbd = v8345;
    *(uint8_t*)0x7fff001fedbc = v8346;
    *(uint8_t*)0x7fff001fedbb = v8347;
    *(uint8_t*)0x7fff001fedba = v8348;
    *(uint8_t*)0x7fff001fedb9 = v8349;
    *(uint8_t*)0x7fff001fedb7 = v8332;
    *(uint8_t*)0x7fff001fedb6 = v8333;
    *(uint8_t*)0x7fff001fedb5 = v8334;
    *(uint8_t*)0x7fff001fedb4 = v8335;
    *(uint8_t*)0x7fff001fedb3 = v8336;
    *(uint8_t*)0x7fff001fedb2 = v8337;
    *(uint8_t*)0x7fff001fedb1 = v8338;
    *(uint128_t*)0x7fff001fedb0 = v9179;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t576;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v8365;
    *(uint8_t*)0x7fff001fedce = v8366;
    *(uint8_t*)0x7fff001fedcd = v8367;
    *(uint8_t*)0x7fff001fedcc = v8368;
    *(uint8_t*)0x7fff001fedcb = v8369;
    *(uint8_t*)0x7fff001fedca = v8370;
    *(uint8_t*)0x7fff001fedc9 = v8371;
    *(uint8_t*)0x7fff001fedc7 = v8354;
    *(uint8_t*)0x7fff001fedc6 = v8355;
    *(uint8_t*)0x7fff001fedc5 = v8356;
    *(uint8_t*)0x7fff001fedc4 = v8357;
    *(uint8_t*)0x7fff001fedc3 = v8358;
    *(uint8_t*)0x7fff001fedc2 = v8359;
    *(uint8_t*)0x7fff001fedc1 = v8360;
    *(uint128_t*)0x7fff001fedc0 = v9218;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t577;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v8406;
    *(uint8_t*)0x7fff001fedee = v8407;
    *(uint8_t*)0x7fff001feded = v8408;
    *(uint8_t*)0x7fff001fedec = v8409;
    *(uint8_t*)0x7fff001fedeb = v8410;
    *(uint8_t*)0x7fff001fedea = v8411;
    *(uint8_t*)0x7fff001fede9 = v8412;
    *(uint8_t*)0x7fff001fede7 = v8387;
    *(uint8_t*)0x7fff001fede6 = v8388;
    *(uint8_t*)0x7fff001fede5 = v8389;
    *(uint8_t*)0x7fff001fede4 = v8390;
    *(uint8_t*)0x7fff001fede3 = v8391;
    *(uint8_t*)0x7fff001fede2 = v8392;
    *(uint8_t*)0x7fff001fede1 = v8393;
    *(uint128_t*)0x7fff001fede0 = v9295;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t578;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v8466;
    *(uint8_t*)0x7fff001fee1e = v8467;
    *(uint8_t*)0x7fff001fee1d = v8468;
    *(uint8_t*)0x7fff001fee1c = v8469;
    *(uint8_t*)0x7fff001fee1b = v8470;
    *(uint8_t*)0x7fff001fee1a = v8471;
    *(uint8_t*)0x7fff001fee19 = v8472;
    *(uint8_t*)0x7fff001fee17 = v8447;
    *(uint8_t*)0x7fff001fee16 = v8448;
    *(uint8_t*)0x7fff001fee15 = v8449;
    *(uint8_t*)0x7fff001fee14 = v8450;
    *(uint8_t*)0x7fff001fee13 = v8451;
    *(uint8_t*)0x7fff001fee12 = v8452;
    *(uint8_t*)0x7fff001fee11 = v8453;
    *(uint128_t*)0x7fff001fee10 = v9410;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t579;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v8496;
    *(uint8_t*)0x7fff001fee2e = v8497;
    *(uint8_t*)0x7fff001fee2d = v8498;
    *(uint8_t*)0x7fff001fee2c = v8499;
    *(uint8_t*)0x7fff001fee2b = v8500;
    *(uint8_t*)0x7fff001fee2a = v8501;
    *(uint8_t*)0x7fff001fee29 = v8502;
    *(uint8_t*)0x7fff001fee27 = v8477;
    *(uint8_t*)0x7fff001fee26 = v8478;
    *(uint8_t*)0x7fff001fee25 = v8479;
    *(uint8_t*)0x7fff001fee24 = v8480;
    *(uint8_t*)0x7fff001fee23 = v8481;
    *(uint8_t*)0x7fff001fee22 = v8482;
    *(uint8_t*)0x7fff001fee21 = v8483;
    *(uint128_t*)0x7fff001fee20 = v9449;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t580;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v8507;
    *(uint8_t*)0x7fff001fee3e = v8508;
    *(uint8_t*)0x7fff001fee3d = v8509;
    *(uint8_t*)0x7fff001fee3c = v8510;
    *(uint8_t*)0x7fff001fee3b = v8511;
    *(uint8_t*)0x7fff001fee3a = v8512;
    *(uint8_t*)0x7fff001fee39 = v8513;
    *(uint8_t*)0x7fff001fee37 = v8488;
    *(uint8_t*)0x7fff001fee36 = v8489;
    *(uint8_t*)0x7fff001fee35 = v8490;
    *(uint8_t*)0x7fff001fee34 = v8491;
    *(uint8_t*)0x7fff001fee33 = v8492;
    *(uint8_t*)0x7fff001fee32 = v8493;
    *(uint8_t*)0x7fff001fee31 = v8494;
    *(uint128_t*)0x7fff001fee30 = v9488;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;
    *(bytes<0>*)<sym> = 0x0;

    // 0x140076b7f: push rbp
    *(uint8_t*)0x7fff001fecc7 = t543;
    *(uint8_t*)0x7fff001fecc6 = t544;
    *(uint8_t*)0x7fff001fecc5 = t545;
    *(uint8_t*)0x7fff001fecc4 = t546;
    *(uint8_t*)0x7fff001fecc3 = t547;
    *(uint8_t*)0x7fff001fecc2 = t548;
    *(uint8_t*)0x7fff001fecc1 = t549;
    *(uint64_t*)0x7fff001fecc0 = v7905;

    // 0x140076b95: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fecb8 = v9648;

    // 0x140076b9e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fecaf = t581;
    *(uint8_t*)0x7fff001fecae = t582;
    *(uint8_t*)0x7fff001fecad = t583;
    *(uint8_t*)0x7fff001fecac = t584;
    *(uint8_t*)0x7fff001fecab = t585;
    *(uint8_t*)0x7fff001fecaa = t586;
    *(uint8_t*)0x7fff001feca9 = t587;
    *(uint64_t*)0x7fff001feca8 = v9661;

    // 0x140076bca: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001feca7 = t588;
    *(uint8_t*)0x7fff001feca6 = t589;
    *(uint8_t*)0x7fff001feca5 = t590;
    *(uint8_t*)0x7fff001feca4 = t591;
    *(uint8_t*)0x7fff001feca3 = t592;
    *(uint8_t*)0x7fff001feca2 = t593;
    *(uint8_t*)0x7fff001feca1 = t594;
    *(uint64_t*)0x7fff001feca0 = v9682;

    // 0x140076bd6: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fec9f = t595;
    *(uint8_t*)0x7fff001fec9e = t596;
    *(uint8_t*)0x7fff001fec9d = t597;
    *(uint8_t*)0x7fff001fec9c = t598;
    *(uint8_t*)0x7fff001fec9b = t599;
    *(uint8_t*)0x7fff001fec9a = t600;
    *(uint8_t*)0x7fff001fec99 = t601;
    *(uint64_t*)0x7fff001fec98 = v9695;

    // 0x140076bfa: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fecb7 = t602;
    *(uint8_t*)0x7fff001fecb6 = t603;
    *(uint8_t*)0x7fff001fecb5 = t604;
    *(uint8_t*)0x7fff001fecb4 = t605;
    *(uint8_t*)0x7fff001fecb3 = t606;
    *(uint8_t*)0x7fff001fecb2 = t607;
    *(uint8_t*)0x7fff001fecb1 = t608;
    *(uint64_t*)0x7fff001fecb0 = v9714;

    // 0x140076bfe: mov qword ptr [r9 - 8], rsi
    *(uint8_t*)0x7fff001feff7 = t595;
    *(uint8_t*)0x7fff001feff6 = t596;
    *(uint8_t*)0x7fff001feff5 = t597;
    *(uint8_t*)0x7fff001feff4 = t598;
    *(uint8_t*)0x7fff001feff3 = t599;
    *(uint8_t*)0x7fff001feff2 = t600;
    *(uint8_t*)0x7fff001feff1 = t601;
    *(uint64_t*)0x7fff001feff0 = v9695;

    // 0x140076c02: mov qword ptr [r9 - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t581;
    *(uint8_t*)0x7fff001fefee = t582;
    *(uint8_t*)0x7fff001fefed = t583;
    *(uint8_t*)0x7fff001fefec = t584;
    *(uint8_t*)0x7fff001fefeb = t585;
    *(uint8_t*)0x7fff001fefea = t586;
    *(uint8_t*)0x7fff001fefe9 = t587;
    *(uint64_t*)0x7fff001fefe8 = v9661;

    // 0x140076c06: mov qword ptr [r9 - 0x18], rdi
    *(uint8_t*)0x7fff001fefe7 = t588;
    *(uint8_t*)0x7fff001fefe6 = t589;
    *(uint8_t*)0x7fff001fefe5 = t590;
    *(uint8_t*)0x7fff001fefe4 = t591;
    *(uint8_t*)0x7fff001fefe3 = t592;
    *(uint8_t*)0x7fff001fefe2 = t593;
    *(uint8_t*)0x7fff001fefe1 = t594;
    *(uint64_t*)0x7fff001fefe0 = v9682;

    // 0x140076c0e: mov qword ptr [r9 - 0x20], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9760;

    // 0x140076c12: mov qword ptr [r9 - 0x28], rbx
    *(uint8_t*)0x7fff001fefd7 = t609;
    *(uint8_t*)0x7fff001fefd6 = t610;
    *(uint8_t*)0x7fff001fefd5 = t611;
    *(uint8_t*)0x7fff001fefd4 = t612;
    *(uint8_t*)0x7fff001fefd3 = t613;
    *(uint8_t*)0x7fff001fefd2 = t614;
    *(uint8_t*)0x7fff001fefd1 = t615;
    *(uint64_t*)0x7fff001fefd0 = v9674;

    // 0x140076c16: mov qword ptr [r9 - 0x30], r13
    *(uint8_t*)0x7fff001fefcf = t616;
    *(uint8_t*)0x7fff001fefce = t617;
    *(uint8_t*)0x7fff001fefcd = t618;
    *(uint8_t*)0x7fff001fefcc = t619;
    *(uint8_t*)0x7fff001fefcb = t620;
    *(uint8_t*)0x7fff001fefca = t621;
    *(uint8_t*)0x7fff001fefc9 = t622;
    *(uint64_t*)0x7fff001fefc8 = v9712;

    // 0x140076c1a: mov qword ptr [r9 - 0x38], r14
    *(uint8_t*)0x7fff001fefc7 = t623;
    *(uint8_t*)0x7fff001fefc6 = t624;
    *(uint8_t*)0x7fff001fefc5 = t625;
    *(uint8_t*)0x7fff001fefc4 = t626;
    *(uint8_t*)0x7fff001fefc3 = t627;
    *(uint8_t*)0x7fff001fefc2 = t628;
    *(uint8_t*)0x7fff001fefc1 = t629;
    *(uint64_t*)0x7fff001fefc0 = v9708;

    // 0x140076c1e: mov qword ptr [r9 - 0x40], r15
    *(uint8_t*)0x7fff001fefbf = t630;
    *(uint8_t*)0x7fff001fefbe = t631;
    *(uint8_t*)0x7fff001fefbd = t632;
    *(uint8_t*)0x7fff001fefbc = t633;
    *(uint8_t*)0x7fff001fefbb = t634;
    *(uint8_t*)0x7fff001fefba = t635;
    *(uint8_t*)0x7fff001fefb9 = t636;
    *(uint64_t*)0x7fff001fefb8 = v9710;

    // 0x140076c39: cmp r8d, r15d
    *(bytes<0>*)<sym> = t637;

    // 0x140076c3c: cmovb r15d, r8d
    *(bytes<0>*)<sym> = t638;

    // 0x140076c40: add r15d, -0x32
    *(bytes<0>*)<sym> = t639;

    // 0x140076c46: cmp r8d, 0x33
    *(bytes<0>*)<sym> = t640;

    // 0x140076c4a: cmovae eax, r15d
    *(bytes<0>*)<sym> = t641;

    // 0x140076c4e: mov qword ptr [r9 - 0x108], 0xeacc96d
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0xe;
    *(uint8_t*)0x7fff001feef2 = 0xac;
    *(uint8_t*)0x7fff001feef1 = 0xc9;
    *(uint64_t*)0x7fff001feef0 = 0xeacc96d;

    // 0x140076c60: mov qword ptr [rcx + 0x373f55], r13
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v9879;

    // 0x140076c8a: test rdx, rdx
    *(bytes<0>*)<sym> = v9646;

    // 0x140076c95: mov qword ptr [r15], rsi
    *(uint64_t*)0x7fff001fec90 = v9902;

    // 0x140076c98: mov esi, r11d
    *(bytes<0>*)<sym> = t642;

    // 0x140076c9f: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fecd7 = t643;
    *(uint8_t*)0x7fff001fecd6 = t644;
    *(uint8_t*)0x7fff001fecd5 = t645;
    *(uint8_t*)0x7fff001fecd4 = t646;
    *(uint8_t*)0x7fff001fecd3 = t647;
    *(uint8_t*)0x7fff001fecd2 = t648;
    *(uint8_t*)0x7fff001fecd1 = t649;
    *(uint64_t*)0x7fff001fecd0 = v9939;

    // 0x140076caa: mov qword ptr [r12 + 0x28], rdi
    *(uint8_t*)0x7fff001fecff = t650;
    *(uint8_t*)0x7fff001fecfe = t651;
    *(uint8_t*)0x7fff001fecfd = t652;
    *(uint8_t*)0x7fff001fecfc = t653;
    *(uint8_t*)0x7fff001fecfb = t654;
    *(uint8_t*)0x7fff001fecfa = t655;
    *(uint8_t*)0x7fff001fecf9 = t656;
    *(uint64_t*)0x7fff001fecf8 = v9954;

    // 0x140076caf: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fed17 = t657;
    *(uint8_t*)0x7fff001fed16 = t658;
    *(uint8_t*)0x7fff001fed15 = t659;
    *(uint8_t*)0x7fff001fed14 = t660;
    *(uint8_t*)0x7fff001fed13 = t661;
    *(uint8_t*)0x7fff001fed12 = t662;
    *(uint8_t*)0x7fff001fed11 = t663;
    *(uint64_t*)0x7fff001fed10 = v9937;

    // 0x140076cc1: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fed1f = t664;
    *(uint8_t*)0x7fff001fed1e = t665;
    *(uint8_t*)0x7fff001fed1d = t666;
    *(uint8_t*)0x7fff001fed1c = t667;
    *(uint8_t*)0x7fff001fed1b = t668;
    *(uint8_t*)0x7fff001fed1a = t669;
    *(uint8_t*)0x7fff001fed19 = t670;
    *(uint64_t*)0x7fff001fed18 = v9982;

    // 0x140076cc6: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001fed57 = t671;
    *(uint8_t*)0x7fff001fed56 = t672;
    *(uint8_t*)0x7fff001fed55 = t673;
    *(uint8_t*)0x7fff001fed54 = t674;
    *(uint8_t*)0x7fff001fed53 = t675;
    *(uint8_t*)0x7fff001fed52 = t676;
    *(uint8_t*)0x7fff001fed51 = t677;
    *(uint64_t*)0x7fff001fed50 = v9980;

    // 0x140076cce: mov qword ptr [r12 + 0xa0], r9
    *(uint64_t*)0x7fff001fed70 = v9894;

    // 0x140076cda: mov qword ptr [r12 + 0xe0], r8
    *(uint8_t*)0x7fff001fedb7 = t678;
    *(uint8_t*)0x7fff001fedb6 = t679;
    *(uint8_t*)0x7fff001fedb5 = t680;
    *(uint8_t*)0x7fff001fedb4 = t681;
    *(uint8_t*)0x7fff001fedb3 = t682;
    *(uint8_t*)0x7fff001fedb2 = t683;
    *(uint8_t*)0x7fff001fedb1 = t684;
    *(uint64_t*)0x7fff001fedb0 = v10017;

    // 0x140076ce2: mov qword ptr [r12 + 0xe8], r13
    *(uint64_t*)0x7fff001fedb8 = v9879;

    // 0x140076cef: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fedc7 = t685;
    *(uint8_t*)0x7fff001fedc6 = t686;
    *(uint8_t*)0x7fff001fedc5 = t687;
    *(uint8_t*)0x7fff001fedc4 = t688;
    *(uint8_t*)0x7fff001fedc3 = t689;
    *(uint8_t*)0x7fff001fedc2 = t690;
    *(uint8_t*)0x7fff001fedc1 = t691;
    *(uint64_t*)0x7fff001fedc0 = v10041;

    // 0x140076cfc: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fedcf = t692;
    *(uint8_t*)0x7fff001fedce = t693;
    *(uint8_t*)0x7fff001fedcd = t694;
    *(uint8_t*)0x7fff001fedcc = t695;
    *(uint8_t*)0x7fff001fedcb = t696;
    *(uint8_t*)0x7fff001fedca = t697;
    *(uint8_t*)0x7fff001fedc9 = t698;
    *(uint64_t*)0x7fff001fedc8 = v10054;

    // 0x140076d04: mov qword ptr [r12 + 0x148], rbx
    *(uint64_t*)0x7fff001fee18 = v9817;

    // 0x140076d0c: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fee27 = t699;
    *(uint8_t*)0x7fff001fee26 = t700;
    *(uint8_t*)0x7fff001fee25 = t701;
    *(uint8_t*)0x7fff001fee24 = t702;
    *(uint8_t*)0x7fff001fee23 = t703;
    *(uint8_t*)0x7fff001fee22 = t704;
    *(uint8_t*)0x7fff001fee21 = t705;
    *(uint64_t*)0x7fff001fee20 = v9978;

    // 0x140076d18: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fee3f = t706;
    *(uint8_t*)0x7fff001fee3e = t707;
    *(uint8_t*)0x7fff001fee3d = t708;
    *(uint8_t*)0x7fff001fee3c = t709;
    *(uint8_t*)0x7fff001fee3b = t710;
    *(uint8_t*)0x7fff001fee3a = t711;
    *(uint8_t*)0x7fff001fee39 = t712;
    *(uint64_t*)0x7fff001fee38 = v10089;

    // 0x141fcefc7: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x27;
    *(uint8_t*)0x7fff001fee99 = 0xc2;
    *(uint64_t*)0x7fff001fee98 = v10121;

    // 0x141fcefcf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fecd0 = v10134;

    // 0x141fcefdc: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fed18 = v10134;

    // 0x141fcefe3: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v10175;

    // 0x141fcefeb: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v10175;

    // 0x1403c32c5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x3c;
    *(uint8_t*)0x7fff001fee89 = 0x32;
    *(uint64_t*)0x7fff001fee88 = 0x1403c32c9;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x79;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xfffffffffffffd99;

    // 0x14027c238: movups xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001feeff = 0x0;

    // 0x14027c249: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x78;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14027c279: movaps xmmword ptr [r9], xmm0
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14027c27d: movaps xmmword ptr [r9 + 0x10], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14027c282: movaps xmmword ptr [r9 + 0x20], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14027c287: movups xmmword ptr [rdx], xmm0
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x1403c32d1: call 0x14038d2b0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x3c;
    *(uint8_t*)0x7fff001fecc9 = 0x32;
    *(uint64_t*)0x7fff001fecc8 = 0x1403c32d6;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fecd0 = v10552;

    // 0x14038d2b5: movups xmmword ptr [rsp + 0x10], xmm2
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint128_t*)0x7fff001fecd8 = 0x0;

    // 0x14038d2ba: movups xmmword ptr [rsp + 0x20], xmm12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint128_t*)0x7fff001fece8 = 0x0;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fecf8 = v10560;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fed17 = t713;
    *(uint8_t*)0x7fff001fed16 = t714;
    *(uint8_t*)0x7fff001fed15 = t715;
    *(uint8_t*)0x7fff001fed14 = t716;
    *(uint8_t*)0x7fff001fed13 = t661;
    *(uint8_t*)0x7fff001fed12 = t662;
    *(uint8_t*)0x7fff001fed11 = t663;
    *(uint64_t*)0x7fff001fed10 = v10237;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v10239;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fed57 = t717;
    *(uint8_t*)0x7fff001fed56 = t718;
    *(uint8_t*)0x7fff001fed55 = t719;
    *(uint8_t*)0x7fff001fed54 = t720;
    *(uint8_t*)0x7fff001fed53 = t721;
    *(uint8_t*)0x7fff001fed52 = t722;
    *(uint8_t*)0x7fff001fed51 = t723;
    *(uint64_t*)0x7fff001fed50 = v10247;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fecc0 = v10305;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10891;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fecc0 = v10905;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v10939;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fecb8 = v10952;

    // 0x14038d3bc: push rbx
    *(uint64_t*)0x7fff001fecb0 = v10277;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v11014;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint64_t*)0x7fff001fedb0 = v10408;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fedb8 = v11030;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fedc7 = t724;
    *(uint8_t*)0x7fff001fedc6 = t725;
    *(uint8_t*)0x7fff001fedc5 = t726;
    *(uint8_t*)0x7fff001fedc4 = t727;
    *(uint8_t*)0x7fff001fedc3 = t728;
    *(uint8_t*)0x7fff001fedc2 = t729;
    *(uint8_t*)0x7fff001fedc1 = t730;
    *(uint64_t*)0x7fff001fedc0 = v10261;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint64_t*)0x7fff001fedc8 = v10263;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10265;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fedef = t731;
    *(uint8_t*)0x7fff001fedee = t732;
    *(uint8_t*)0x7fff001feded = t733;
    *(uint8_t*)0x7fff001fedec = t734;
    *(uint8_t*)0x7fff001fedeb = t735;
    *(uint8_t*)0x7fff001fedea = t736;
    *(uint8_t*)0x7fff001fede9 = t737;
    *(uint64_t*)0x7fff001fede8 = v10269;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10271;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint64_t*)0x7fff001fee18 = v11027;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fee27 = t738;
    *(uint8_t*)0x7fff001fee26 = t739;
    *(uint8_t*)0x7fff001fee25 = t740;
    *(uint8_t*)0x7fff001fee24 = t741;
    *(uint8_t*)0x7fff001fee23 = t742;
    *(uint8_t*)0x7fff001fee22 = t743;
    *(uint8_t*)0x7fff001fee21 = t744;
    *(uint64_t*)0x7fff001fee20 = v10279;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint128_t*)0x7fff001fee28 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint64_t*)0x7fff001fee38 = v10404;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x1416f7241: mov qword ptr [rcx + 0x38], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x2f;
    *(uint8_t*)0x7fff001feec9 = 0xe1;
    *(uint64_t*)0x7fff001feec8 = v11323;

    // 0x1416f7245: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xee;
    *(uint64_t*)0x7fff001feec0 = v11317;

    // 0x1416f724e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fecd0 = v11347;

    // 0x1416f7252: mov qword ptr [r12 + 0xe8], rsi
    *(uint64_t*)0x7fff001fedb8 = v11323;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t731;
    *(uint8_t*)0x7fff001fecc6 = t732;
    *(uint8_t*)0x7fff001fecc5 = t733;
    *(uint8_t*)0x7fff001fecc4 = t734;
    *(uint8_t*)0x7fff001fecc3 = t735;
    *(uint8_t*)0x7fff001fecc2 = t736;
    *(uint8_t*)0x7fff001fecc1 = t737;
    *(uint64_t*)0x7fff001fecc0 = v10269;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd3;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v11424;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v11437;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v11450;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v11409;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd3;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd3;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd3;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v11463;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef02 = 0x11;
    *(uint8_t*)0x7fff001fef01 = 0x31;
    *(uint32_t*)0x7fff001feeff = 0x1131482e;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v11632;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v11403;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd3;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd3;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v11709;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v11605;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v11739;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v11612;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v11763;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v11413;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v11792;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t745;
    *(uint8_t*)0x7fff001fecc6 = t746;
    *(uint8_t*)0x7fff001fecc5 = t747;
    *(uint8_t*)0x7fff001fecc4 = t748;
    *(uint8_t*)0x7fff001fecc3 = t749;
    *(uint8_t*)0x7fff001fecc2 = t750;
    *(uint8_t*)0x7fff001fecc1 = t751;
    *(uint64_t*)0x7fff001fecc0 = v11815;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd4;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v11863;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v11876;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v11889;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v11848;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd4;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd4;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd4;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v11902;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef06 = 0x8;
    *(uint8_t*)0x7fff001fef05 = 0x51;
    *(uint8_t*)0x7fff001fef04 = 0x31;
    *(uint8_t*)0x7fff001fef03 = 0x48;
    *(uint32_t*)0x7fff001fef03 = 0x8513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v12071;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v11842;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd4;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd4;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v12148;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v12044;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v12178;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v12051;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v12202;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v11852;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v12231;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t752;
    *(uint8_t*)0x7fff001fecc6 = t753;
    *(uint8_t*)0x7fff001fecc5 = t754;
    *(uint8_t*)0x7fff001fecc4 = t755;
    *(uint8_t*)0x7fff001fecc3 = t756;
    *(uint8_t*)0x7fff001fecc2 = t757;
    *(uint8_t*)0x7fff001fecc1 = t758;
    *(uint64_t*)0x7fff001fecc0 = v12254;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd5;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v12302;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v12315;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v12328;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v12287;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd5;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd5;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd5;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v12341;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef0a = 0x10;
    *(uint8_t*)0x7fff001fef09 = 0x51;
    *(uint8_t*)0x7fff001fef07 = 0x48;
    *(uint32_t*)0x7fff001fef07 = 0x10513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v12510;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v12281;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd5;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd5;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v12587;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v12483;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v12617;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v12490;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v12641;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v12291;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v12670;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t759;
    *(uint8_t*)0x7fff001fecc6 = t760;
    *(uint8_t*)0x7fff001fecc5 = t761;
    *(uint8_t*)0x7fff001fecc4 = t762;
    *(uint8_t*)0x7fff001fecc3 = t763;
    *(uint8_t*)0x7fff001fecc2 = t764;
    *(uint8_t*)0x7fff001fecc1 = t765;
    *(uint64_t*)0x7fff001fecc0 = v12693;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd6;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v12741;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v12754;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v12767;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v12726;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd6;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd6;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd6;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v12780;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef0e = 0x18;
    *(uint8_t*)0x7fff001fef0d = 0x51;
    *(uint8_t*)0x7fff001fef0c = 0x31;
    *(uint8_t*)0x7fff001fef0b = 0x48;
    *(uint32_t*)0x7fff001fef0b = 0x18513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v12949;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v12720;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd6;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd6;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v13026;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v12922;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v13056;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v12929;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v13080;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v12730;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v13109;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t766;
    *(uint8_t*)0x7fff001fecc6 = t767;
    *(uint8_t*)0x7fff001fecc5 = t768;
    *(uint8_t*)0x7fff001fecc4 = t769;
    *(uint8_t*)0x7fff001fecc3 = t770;
    *(uint8_t*)0x7fff001fecc2 = t771;
    *(uint8_t*)0x7fff001fecc1 = t772;
    *(uint64_t*)0x7fff001fecc0 = v13132;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd7;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v13180;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v13193;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v13206;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v13165;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd7;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd7;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd7;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v13219;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef12 = 0x20;
    *(uint8_t*)0x7fff001fef11 = 0x51;
    *(uint8_t*)0x7fff001fef0f = 0x48;
    *(uint32_t*)0x7fff001fef0f = 0x20513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v13388;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v13159;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd7;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd7;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v13465;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v13361;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v13495;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v13368;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v13519;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v13169;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v13548;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t773;
    *(uint8_t*)0x7fff001fecc6 = t774;
    *(uint8_t*)0x7fff001fecc5 = t775;
    *(uint8_t*)0x7fff001fecc4 = t776;
    *(uint8_t*)0x7fff001fecc3 = t777;
    *(uint8_t*)0x7fff001fecc2 = t778;
    *(uint8_t*)0x7fff001fecc1 = t779;
    *(uint64_t*)0x7fff001fecc0 = v13571;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd8;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v13619;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v13632;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v13645;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v13604;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd8;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd8;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd8;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v13658;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef16 = 0x28;
    *(uint8_t*)0x7fff001fef15 = 0x51;
    *(uint8_t*)0x7fff001fef14 = 0x31;
    *(uint8_t*)0x7fff001fef13 = 0x48;
    *(uint32_t*)0x7fff001fef13 = 0x28513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v13827;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v13598;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd8;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd8;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v13904;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v13800;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v13934;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v13807;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v13958;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v13608;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v13987;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t780;
    *(uint8_t*)0x7fff001fecc6 = t781;
    *(uint8_t*)0x7fff001fecc5 = t782;
    *(uint8_t*)0x7fff001fecc4 = t783;
    *(uint8_t*)0x7fff001fecc3 = t784;
    *(uint8_t*)0x7fff001fecc2 = t785;
    *(uint8_t*)0x7fff001fecc1 = t786;
    *(uint64_t*)0x7fff001fecc0 = v14010;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd9;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v14058;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v14071;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v14084;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v14043;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd9;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd9;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd9;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v14097;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef1a = 0x30;
    *(uint8_t*)0x7fff001fef19 = 0x51;
    *(uint8_t*)0x7fff001fef17 = 0x48;
    *(uint32_t*)0x7fff001fef17 = 0x30513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v14266;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v14037;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd9;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffd9;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v14343;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v14239;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v14373;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v14246;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v14397;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v14047;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v14426;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t787;
    *(uint8_t*)0x7fff001fecc6 = t788;
    *(uint8_t*)0x7fff001fecc5 = t789;
    *(uint8_t*)0x7fff001fecc4 = t790;
    *(uint8_t*)0x7fff001fecc3 = t791;
    *(uint8_t*)0x7fff001fecc2 = t792;
    *(uint8_t*)0x7fff001fecc1 = t793;
    *(uint64_t*)0x7fff001fecc0 = v14449;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffda;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v14497;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v14510;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v14523;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v14482;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffda;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffda;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffda;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v14536;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef1e = 0x38;
    *(uint8_t*)0x7fff001fef1d = 0x51;
    *(uint8_t*)0x7fff001fef1c = 0x31;
    *(uint8_t*)0x7fff001fef1b = 0x48;
    *(uint32_t*)0x7fff001fef1b = 0x38513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v14705;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v14476;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffda;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffda;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v14782;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v14678;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v14812;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v14685;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v14836;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v14486;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v14865;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t794;
    *(uint8_t*)0x7fff001fecc6 = t795;
    *(uint8_t*)0x7fff001fecc5 = t796;
    *(uint8_t*)0x7fff001fecc4 = t797;
    *(uint8_t*)0x7fff001fecc3 = t798;
    *(uint8_t*)0x7fff001fecc2 = t799;
    *(uint8_t*)0x7fff001fecc1 = t800;
    *(uint64_t*)0x7fff001fecc0 = v14888;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdb;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v14936;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v14949;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v14962;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v14921;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdb;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdb;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdb;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v14975;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef22 = 0x40;
    *(uint8_t*)0x7fff001fef21 = 0x51;
    *(uint8_t*)0x7fff001fef1f = 0x48;
    *(uint32_t*)0x7fff001fef1f = 0x40513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v15144;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v14915;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdb;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdb;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v15221;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v15117;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v15251;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v15124;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v15275;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v14925;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v15304;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t801;
    *(uint8_t*)0x7fff001fecc6 = t802;
    *(uint8_t*)0x7fff001fecc5 = t803;
    *(uint8_t*)0x7fff001fecc4 = t804;
    *(uint8_t*)0x7fff001fecc3 = t805;
    *(uint8_t*)0x7fff001fecc2 = t806;
    *(uint8_t*)0x7fff001fecc1 = t807;
    *(uint64_t*)0x7fff001fecc0 = v15327;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdc;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v15375;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v15388;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v15401;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v15360;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdc;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdc;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdc;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v15414;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef26 = 0x48;
    *(uint8_t*)0x7fff001fef25 = 0x51;
    *(uint8_t*)0x7fff001fef24 = 0x31;
    *(uint8_t*)0x7fff001fef23 = 0x48;
    *(uint32_t*)0x7fff001fef23 = 0x48513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v15583;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v15354;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdc;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdc;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v15660;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v15556;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v15690;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v15563;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v15714;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v15364;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v15743;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t808;
    *(uint8_t*)0x7fff001fecc6 = t809;
    *(uint8_t*)0x7fff001fecc5 = t810;
    *(uint8_t*)0x7fff001fecc4 = t811;
    *(uint8_t*)0x7fff001fecc3 = t812;
    *(uint8_t*)0x7fff001fecc2 = t813;
    *(uint8_t*)0x7fff001fecc1 = t814;
    *(uint64_t*)0x7fff001fecc0 = v15766;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v15814;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v15827;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v15840;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v15799;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v15853;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef2a = 0x50;
    *(uint8_t*)0x7fff001fef29 = 0x51;
    *(uint8_t*)0x7fff001fef27 = 0x48;
    *(uint32_t*)0x7fff001fef27 = 0x50513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v16022;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v15793;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v16099;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v15995;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v16129;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v16002;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v16153;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v15803;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v16182;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t815;
    *(uint8_t*)0x7fff001fecc6 = t816;
    *(uint8_t*)0x7fff001fecc5 = t817;
    *(uint8_t*)0x7fff001fecc4 = t818;
    *(uint8_t*)0x7fff001fecc3 = t819;
    *(uint8_t*)0x7fff001fecc2 = t820;
    *(uint8_t*)0x7fff001fecc1 = t821;
    *(uint64_t*)0x7fff001fecc0 = v16205;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v16253;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v16266;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v16279;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v16238;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v16292;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef2e = 0x58;
    *(uint8_t*)0x7fff001fef2d = 0x51;
    *(uint8_t*)0x7fff001fef2c = 0x31;
    *(uint8_t*)0x7fff001fef2b = 0x48;
    *(uint32_t*)0x7fff001fef2b = 0x58513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v16461;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v16232;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v16538;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v16434;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v16568;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v16441;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v16592;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v16242;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v16621;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t822;
    *(uint8_t*)0x7fff001fecc6 = t823;
    *(uint8_t*)0x7fff001fecc5 = t824;
    *(uint8_t*)0x7fff001fecc4 = t825;
    *(uint8_t*)0x7fff001fecc3 = t826;
    *(uint8_t*)0x7fff001fecc2 = t827;
    *(uint8_t*)0x7fff001fecc1 = t828;
    *(uint64_t*)0x7fff001fecc0 = v16644;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v16692;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v16705;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v16718;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v16677;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v16731;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef32 = 0x60;
    *(uint8_t*)0x7fff001fef31 = 0x51;
    *(uint8_t*)0x7fff001fef2f = 0x48;
    *(uint32_t*)0x7fff001fef2f = 0x60513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v16900;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v16671;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v16977;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v16873;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v17007;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v16880;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v17031;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v16681;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v17060;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t829;
    *(uint8_t*)0x7fff001fecc6 = t830;
    *(uint8_t*)0x7fff001fecc5 = t831;
    *(uint8_t*)0x7fff001fecc4 = t832;
    *(uint8_t*)0x7fff001fecc3 = t833;
    *(uint8_t*)0x7fff001fecc2 = t834;
    *(uint8_t*)0x7fff001fecc1 = t835;
    *(uint64_t*)0x7fff001fecc0 = v17083;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v17131;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v17144;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v17157;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v17116;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v17170;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef36 = 0x68;
    *(uint8_t*)0x7fff001fef35 = 0x51;
    *(uint8_t*)0x7fff001fef34 = 0x31;
    *(uint8_t*)0x7fff001fef33 = 0x48;
    *(uint32_t*)0x7fff001fef33 = 0x68513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v17339;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v17110;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v17416;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v17312;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v17446;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v17319;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v17470;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v17120;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v17499;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t836;
    *(uint8_t*)0x7fff001fecc6 = t837;
    *(uint8_t*)0x7fff001fecc5 = t838;
    *(uint8_t*)0x7fff001fecc4 = t839;
    *(uint8_t*)0x7fff001fecc3 = t840;
    *(uint8_t*)0x7fff001fecc2 = t841;
    *(uint8_t*)0x7fff001fecc1 = t842;
    *(uint64_t*)0x7fff001fecc0 = v17522;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v17570;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v17583;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v17596;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v17555;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v17609;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef3a = 0x70;
    *(uint8_t*)0x7fff001fef39 = 0x51;
    *(uint8_t*)0x7fff001fef37 = 0x48;
    *(uint32_t*)0x7fff001fef37 = 0x70513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v17778;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v17549;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v17855;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v17751;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v17885;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v17758;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v17909;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v17559;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v17938;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t843;
    *(uint8_t*)0x7fff001fecc6 = t844;
    *(uint8_t*)0x7fff001fecc5 = t845;
    *(uint8_t*)0x7fff001fecc4 = t846;
    *(uint8_t*)0x7fff001fecc3 = t847;
    *(uint8_t*)0x7fff001fecc2 = t848;
    *(uint8_t*)0x7fff001fecc1 = t849;
    *(uint64_t*)0x7fff001fecc0 = v17961;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v18009;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v18022;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v18035;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v17994;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v18048;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef3e = 0x78;
    *(uint8_t*)0x7fff001fef3d = 0x51;
    *(uint8_t*)0x7fff001fef3c = 0x31;
    *(uint8_t*)0x7fff001fef3b = 0x48;
    *(uint32_t*)0x7fff001fef3b = 0x78513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v18217;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v17988;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v18294;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v18190;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v18324;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v18197;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v18348;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v17998;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v18377;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t850;
    *(uint8_t*)0x7fff001fecc6 = t851;
    *(uint8_t*)0x7fff001fecc5 = t852;
    *(uint8_t*)0x7fff001fecc4 = t853;
    *(uint8_t*)0x7fff001fecc3 = t854;
    *(uint8_t*)0x7fff001fecc2 = t855;
    *(uint8_t*)0x7fff001fecc1 = t856;
    *(uint64_t*)0x7fff001fecc0 = v18400;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v18448;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v18461;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v18474;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v18433;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v18487;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef42 = 0x78;
    *(uint8_t*)0x7fff001fef41 = 0xc1;
    *(uint8_t*)0x7fff001fef3f = 0x48;
    *(uint32_t*)0x7fff001fef3f = 0x78c18348;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v18656;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v18427;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v18733;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v18629;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v18763;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v18636;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v18787;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v18437;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v18816;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t857;
    *(uint8_t*)0x7fff001fecc6 = t858;
    *(uint8_t*)0x7fff001fecc5 = t859;
    *(uint8_t*)0x7fff001fecc4 = t860;
    *(uint8_t*)0x7fff001fecc3 = t861;
    *(uint8_t*)0x7fff001fecc2 = t862;
    *(uint8_t*)0x7fff001fecc1 = t863;
    *(uint64_t*)0x7fff001fecc0 = v18839;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v18887;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v18900;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v18913;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v18872;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v18926;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef46 = 0x8;
    *(uint8_t*)0x7fff001fef45 = 0x51;
    *(uint8_t*)0x7fff001fef44 = 0x31;
    *(uint8_t*)0x7fff001fef43 = 0x48;
    *(uint32_t*)0x7fff001fef43 = 0x8513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v19095;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v18866;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v19172;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v19068;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v19202;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v19075;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v19226;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v18876;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v19255;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t864;
    *(uint8_t*)0x7fff001fecc6 = t865;
    *(uint8_t*)0x7fff001fecc5 = t866;
    *(uint8_t*)0x7fff001fecc4 = t867;
    *(uint8_t*)0x7fff001fecc3 = t868;
    *(uint8_t*)0x7fff001fecc2 = t869;
    *(uint8_t*)0x7fff001fecc1 = t870;
    *(uint64_t*)0x7fff001fecc0 = v19278;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v19326;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v19339;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v19352;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v19311;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v19365;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef4a = 0x10;
    *(uint8_t*)0x7fff001fef49 = 0x51;
    *(uint8_t*)0x7fff001fef47 = 0x48;
    *(uint32_t*)0x7fff001fef47 = 0x10513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v19534;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v19305;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v19611;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v19507;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v19641;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v19514;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v19665;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v19315;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v19694;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t871;
    *(uint8_t*)0x7fff001fecc6 = t872;
    *(uint8_t*)0x7fff001fecc5 = t873;
    *(uint8_t*)0x7fff001fecc4 = t874;
    *(uint8_t*)0x7fff001fecc3 = t875;
    *(uint8_t*)0x7fff001fecc2 = t876;
    *(uint8_t*)0x7fff001fecc1 = t877;
    *(uint64_t*)0x7fff001fecc0 = v19717;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v19765;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v19778;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v19791;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v19750;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v19804;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef4e = 0x18;
    *(uint8_t*)0x7fff001fef4d = 0x51;
    *(uint8_t*)0x7fff001fef4c = 0x31;
    *(uint8_t*)0x7fff001fef4b = 0x48;
    *(uint32_t*)0x7fff001fef4b = 0x18513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v19973;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v19744;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v20050;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v19946;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v20080;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v19953;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v20104;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v19754;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v20133;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t878;
    *(uint8_t*)0x7fff001fecc6 = t879;
    *(uint8_t*)0x7fff001fecc5 = t880;
    *(uint8_t*)0x7fff001fecc4 = t881;
    *(uint8_t*)0x7fff001fecc3 = t882;
    *(uint8_t*)0x7fff001fecc2 = t883;
    *(uint8_t*)0x7fff001fecc1 = t884;
    *(uint64_t*)0x7fff001fecc0 = v20156;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v20204;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v20217;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v20230;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v20189;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v20243;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef52 = 0x20;
    *(uint8_t*)0x7fff001fef51 = 0x51;
    *(uint8_t*)0x7fff001fef4f = 0x48;
    *(uint32_t*)0x7fff001fef4f = 0x20513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v20412;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v20183;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v20489;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v20385;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v20519;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v20392;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v20543;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v20193;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v20572;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t885;
    *(uint8_t*)0x7fff001fecc6 = t886;
    *(uint8_t*)0x7fff001fecc5 = t887;
    *(uint8_t*)0x7fff001fecc4 = t888;
    *(uint8_t*)0x7fff001fecc3 = t889;
    *(uint8_t*)0x7fff001fecc2 = t890;
    *(uint8_t*)0x7fff001fecc1 = t891;
    *(uint64_t*)0x7fff001fecc0 = v20595;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v20643;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v20656;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v20669;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v20628;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v20682;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef56 = 0x28;
    *(uint8_t*)0x7fff001fef55 = 0x51;
    *(uint8_t*)0x7fff001fef54 = 0x31;
    *(uint8_t*)0x7fff001fef53 = 0x48;
    *(uint32_t*)0x7fff001fef53 = 0x28513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v20851;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v20622;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v20928;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v20824;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v20958;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v20831;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v20982;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v20632;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v21011;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t892;
    *(uint8_t*)0x7fff001fecc6 = t893;
    *(uint8_t*)0x7fff001fecc5 = t894;
    *(uint8_t*)0x7fff001fecc4 = t895;
    *(uint8_t*)0x7fff001fecc3 = t896;
    *(uint8_t*)0x7fff001fecc2 = t897;
    *(uint8_t*)0x7fff001fecc1 = t898;
    *(uint64_t*)0x7fff001fecc0 = v21034;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v21082;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v21095;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v21108;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v21067;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v21121;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef5a = 0x30;
    *(uint8_t*)0x7fff001fef59 = 0x51;
    *(uint8_t*)0x7fff001fef57 = 0x48;
    *(uint32_t*)0x7fff001fef57 = 0x30513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v21290;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v21061;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v21367;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v21263;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v21397;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v21270;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v21421;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v21071;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v21450;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t899;
    *(uint8_t*)0x7fff001fecc6 = t900;
    *(uint8_t*)0x7fff001fecc5 = t901;
    *(uint8_t*)0x7fff001fecc4 = t902;
    *(uint8_t*)0x7fff001fecc3 = t903;
    *(uint8_t*)0x7fff001fecc2 = t904;
    *(uint8_t*)0x7fff001fecc1 = t905;
    *(uint64_t*)0x7fff001fecc0 = v21473;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v21521;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v21534;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v21547;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v21506;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v21560;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef5e = 0x38;
    *(uint8_t*)0x7fff001fef5d = 0x51;
    *(uint8_t*)0x7fff001fef5c = 0x31;
    *(uint8_t*)0x7fff001fef5b = 0x48;
    *(uint32_t*)0x7fff001fef5b = 0x38513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v21729;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v21500;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v21806;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v21702;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v21836;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v21709;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v21860;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v21510;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v21889;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t906;
    *(uint8_t*)0x7fff001fecc6 = t907;
    *(uint8_t*)0x7fff001fecc5 = t908;
    *(uint8_t*)0x7fff001fecc4 = t909;
    *(uint8_t*)0x7fff001fecc3 = t910;
    *(uint8_t*)0x7fff001fecc2 = t911;
    *(uint8_t*)0x7fff001fecc1 = t912;
    *(uint64_t*)0x7fff001fecc0 = v21912;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v21960;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v21973;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v21986;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v21945;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v21999;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef62 = 0x40;
    *(uint8_t*)0x7fff001fef61 = 0x51;
    *(uint8_t*)0x7fff001fef5f = 0x48;
    *(uint32_t*)0x7fff001fef5f = 0x40513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v22168;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v21939;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v22245;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v22141;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v22275;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v22148;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v22299;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v21949;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v22328;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t913;
    *(uint8_t*)0x7fff001fecc6 = t914;
    *(uint8_t*)0x7fff001fecc5 = t915;
    *(uint8_t*)0x7fff001fecc4 = t916;
    *(uint8_t*)0x7fff001fecc3 = t917;
    *(uint8_t*)0x7fff001fecc2 = t918;
    *(uint8_t*)0x7fff001fecc1 = t919;
    *(uint64_t*)0x7fff001fecc0 = v22351;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v22399;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v22412;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v22425;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v22384;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v22438;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef66 = 0x48;
    *(uint8_t*)0x7fff001fef65 = 0x51;
    *(uint8_t*)0x7fff001fef64 = 0x31;
    *(uint8_t*)0x7fff001fef63 = 0x48;
    *(uint32_t*)0x7fff001fef63 = 0x48513148;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v22607;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v22378;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v22684;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v22580;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v22714;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v22587;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v22738;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v22388;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v22767;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t920;
    *(uint8_t*)0x7fff001fecc6 = t921;
    *(uint8_t*)0x7fff001fecc5 = t922;
    *(uint8_t*)0x7fff001fecc4 = t923;
    *(uint8_t*)0x7fff001fecc3 = t924;
    *(uint8_t*)0x7fff001fecc2 = t925;
    *(uint8_t*)0x7fff001fecc1 = t926;
    *(uint64_t*)0x7fff001fecc0 = v22790;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v22838;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v22851;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v22864;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v22823;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v22877;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef6a = 0x78;
    *(uint8_t*)0x7fff001fef69 = 0xe9;
    *(uint8_t*)0x7fff001fef67 = 0x48;
    *(uint32_t*)0x7fff001fef67 = 0x78e98348;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v23046;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v22817;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v23123;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v23019;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v23153;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v23026;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v23177;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v22827;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v23206;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t927;
    *(uint8_t*)0x7fff001fecc6 = t928;
    *(uint8_t*)0x7fff001fecc5 = t929;
    *(uint8_t*)0x7fff001fecc4 = t930;
    *(uint8_t*)0x7fff001fecc3 = t931;
    *(uint8_t*)0x7fff001fecc2 = t932;
    *(uint8_t*)0x7fff001fecc1 = t933;
    *(uint64_t*)0x7fff001fecc0 = v23229;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v23277;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v23290;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v23303;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v23262;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v23316;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef6e = 0x8b;
    *(uint8_t*)0x7fff001fef6d = 0x48;
    *(uint8_t*)0x7fff001fef6c = 0x11;
    *(uint8_t*)0x7fff001fef6b = 0x31;
    *(uint32_t*)0x7fff001fef6b = 0x8b481131;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v23485;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v23256;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v23562;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v23458;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v23592;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v23465;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v23616;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v23266;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fee38 = v23645;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t934;
    *(uint8_t*)0x7fff001fecc6 = t935;
    *(uint8_t*)0x7fff001fecc5 = t936;
    *(uint8_t*)0x7fff001fecc4 = t937;
    *(uint8_t*)0x7fff001fecc3 = t938;
    *(uint8_t*)0x7fff001fecc2 = t939;
    *(uint8_t*)0x7fff001fecc1 = t940;
    *(uint64_t*)0x7fff001fecc0 = v23668;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feca8 = v23716;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fecb8 = v23729;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fecb0 = v23742;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fec98 = v23701;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feca0 = v23755;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef72 = 0xd1;
    *(uint8_t*)0x7fff001fef71 = 0x8b;
    *(uint8_t*)0x7fff001fef6f = 0xc2;
    *(uint32_t*)0x7fff001fef6f = 0xd18b48c2;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v23924;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v23695;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec90 = v24001;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fecd0 = v23897;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint64_t*)0x7fff001fecf8 = v24031;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fedb8 = v23904;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fedc8 = v24055;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee18 = v23705;

    // 0x14006c9be: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x7f;
    *(uint8_t*)0x7fff001fee3c = 0xff;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x1f;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = v24084;

    // 0x14006c843: push rbp
    *(uint8_t*)0x7fff001fecc7 = t941;
    *(uint8_t*)0x7fff001fecc6 = t942;
    *(uint8_t*)0x7fff001fecc5 = t943;
    *(uint8_t*)0x7fff001fecc4 = t944;
    *(uint8_t*)0x7fff001fecc3 = t945;
    *(uint8_t*)0x7fff001fecc2 = t946;
    *(uint8_t*)0x7fff001fecc1 = t947;
    *(uint64_t*)0x7fff001fecc0 = v24107;

    // 0x14006c878: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14006c885: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x39;
    *(uint8_t*)0x7fff001feca9 = 0x94;
    *(uint64_t*)0x7fff001feca8 = v24155;

    // 0x14006c88e: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v24168;

    // 0x14006c89a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xef;
    *(uint64_t*)0x7fff001fecb0 = v24181;

    // 0x14006c8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x2f;
    *(uint8_t*)0x7fff001fec99 = 0xe1;
    *(uint64_t*)0x7fff001fec98 = v24140;

    // 0x14006c8cb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14006c8db: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14006c8eb: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14006c911: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x2f;
    *(uint8_t*)0x7fff001feca1 = 0xe1;
    *(uint64_t*)0x7fff001feca0 = v24194;

    // 0x14006c951: mov dword ptr [rdi + rax*4], r9d
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0xc4;
    *(uint8_t*)0x7fff001fef74 = 0x8a;
    *(uint8_t*)0x7fff001fef73 = 0x8b;
    *(uint32_t*)0x7fff001fef73 = 0xc48a8b;

    // 0x14006c959: mov qword ptr [r8], rdi
    *(uint64_t*)0x7fff001fec90 = v24363;

    // 0x14006c95c: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fec90 = v24134;

    // 0x14006c96c: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14006c97a: cmp rax, 0x2d
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14006c98f: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x10;
    *(uint8_t*)0x7fff001fec91 = 0xa6;
    *(uint64_t*)0x7fff001fec90 = v24440;

    // 0x14006c992: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x10;
    *(uint8_t*)0x7fff001fecd2 = 0x13;
    *(uint8_t*)0x7fff001fecd1 = 0xa8;
    *(uint64_t*)0x7fff001fecd0 = v24336;

    // 0x14006c99a: mov qword ptr [r12 + 0x28], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v24470;

    // 0x14006c99f: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x2f;
    *(uint8_t*)0x7fff001fedb9 = 0xe1;
    *(uint64_t*)0x7fff001fedb8 = v24343;

    // 0x14006c9aa: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v24494;

    // 0x14006c9b2: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v24144;
```
