# Devirtualized pseudocode — chain driver_14044c10e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044c10e` |
| seed | `0xddd4f1599cbdb8fd` |
| insns_emulated | `3588` |
| expected_insns | `931` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1446` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 880 |
| raw mem_writes | 6326 |
| stmts after lifting | 2100 |
| constant-only writes before fold | 1122 |
| constant-only writes after fold  | 1122 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 574 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x20
   rcx = 0xffffffffffffffff
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1448
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2855)
    t2 = (v2848 + v2857)
    t3 = (v2873 * v2818)
    t4 = zext<?>(v2891)
    t5 = (v2896 ^ v2894)
    t6 = (v2898 * v2894)
    t7 = (v2909 >> 0x3c)
    t8 = (v2918 >> 0x20)
    t9 = (v2920 >> (zext<64>(extract<7:0>(v2911)) & 0x3f))
   t10 = (v2927 + v2865)
   t11 = (v2929 ^ v2905)
   t12 = (v2944 * v2894)
   t13 = (v2957 ^ v2955)
   t14 = (v2959 * v2955)
   t15 = (v2970 >> 0x3c)
   t16 = (v2979 >> 0x20)
   t17 = (v2981 >> (zext<64>(extract<7:0>(v2972)) & 0x3f))
   t18 = (v2988 ^ v2966)
   t19 = (v2995 * v2955)
   t20 = (v2951 ^ v3002)
   t21 = (v3013 ^ v3006)
   t22 = (v3024 ^ v3022)
   t23 = (v3026 * v3022)
   t24 = (v3037 >> 0x3c)
   t25 = (v3046 >> 0x20)
   t26 = (v3048 >> (zext<64>(extract<7:0>(v3039)) & 0x3f))
   t27 = (v3055 ^ v3033)
   t28 = (v3062 * v3022)
   t29 = (v3069 ^ v3002)
   t30 = (v3080 ^ v3073)
   t31 = (v3082 | v3015)
   t32 = concat(0x0, ((v3101 == 1) ? 0x1 : 0x0))
   t33 = (v3107 ^ v3105)
   t34 = (v3109 * v3105)
   t35 = (v3120 >> 0x3c)
   t36 = (v3129 >> 0x20)
   t37 = (v3131 >> (zext<64>(extract<7:0>(v3122)) & 0x3f))
   t38 = (v3138 ^ v3116)
   t39 = (v3145 * v3105)
   t40 = (v3152 ^ v3002)
   t41 = concat(0x0, ((v3171 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3177)
   t43 = (v2936 * v3178)
   t44 = (v3256 - v3196)
   t45 = (v3196 + v2855)
   t46 = (v3534 + v3532)
   t47 = (v3536 + v3525)
   t48 = (v3651 + v2857)
   t49 = (v3666 + v3658)
   t50 = (v3678 + v2857)
   t51 = (v3668 * v3693)
   t52 = (v3685 - v3695)
   t53 = (v3707 + v3699)
   t54 = (v3717 - v3695)
   t55 = (v3695 + v3727)
   t56 = (v3729 + v3739)
   t57 = (v3719 - v3739)
   t58 = (v3814 * v3693)
   t59 = (v3842 - v3850)
   t60 = (v3862 + v3854)
   t61 = (v3872 + v3850)
   t62 = (v3248 - v3850)
   t63 = (v3874 + v3890)
   t64 = (v3882 - v3890)
   t65 = (v3976 ^ v3972)
   t66 = (v3978 * v3972)
   t67 = (v3989 >> 0x3c)
   t68 = (v3998 >> 0x20)
   t69 = (v4000 >> (zext<64>(extract<7:0>(v3991)) & 0x3f))
   t70 = (v4007 ^ v3985)
   t71 = (v4033 * v3972)
   t72 = (v4046 ^ v4044)
   t73 = (v4048 * v4044)
   t74 = (v4059 >> 0x3c)
   t75 = (v4068 >> 0x20)
   t76 = (v4070 >> (zext<64>(extract<7:0>(v4061)) & 0x3f))
   t77 = (v4077 ^ v4055)
   t78 = (v4093 ^ v4091)
   t79 = (v4095 * v4091)
   t80 = (v4106 >> 0x3c)
   t81 = (v4115 >> 0x20)
   t82 = (v4117 >> (zext<64>(extract<7:0>(v4108)) & 0x3f))
   t83 = (v4084 * v4044)
   t84 = (v4124 ^ v4102)
   t85 = (v4135 * v4091)
   t86 = (v4131 ^ v4040)
   t87 = (v4179 + v4161)
   t88 = (v4142 ^ v4040)
   t89 = (v4196 ^ v4189)
   t90 = concat(0x0, ((v4210 == 0) ? 0x1 : 0x0))
   t91 = (v4227 ^ v4225)
   t92 = (v4229 * v4225)
   t93 = (v4240 >> 0x3c)
   t94 = (v4249 >> 0x20)
   t95 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
   t96 = (v4258 ^ v4236)
   t97 = (v4265 * v4225)
   t98 = (v4272 ^ v4040)
   t99 = (v4283 ^ v4276)
  t100 = concat(0x0, ((v4297 == 0) ? 0x1 : 0x0))
  t101 = (v4292 | v4205)
  t102 = concat(0x0, ((v4324 == 1) ? 0x1 : 0x0))
  t103 = (v4330 ^ v4328)
  t104 = (v4332 * v4328)
  t105 = (v4343 >> 0x3c)
  t106 = (v4352 >> 0x20)
  t107 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
  t108 = (v4361 ^ v4339)
  t109 = (v4368 * v4328)
  t110 = (v4375 ^ v4040)
  t111 = concat(0x0, ((v4401 == 0) ? 0x1 : 0x0))
  t112 = concat(0x0, ((v4401 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v4420)
  t114 = (v2892 ^ v4439)
  t115 = (v4441 * v4439)
  t116 = (v4452 >> 0x3c)
  t117 = (v4461 >> 0x20)
  t118 = (v4463 >> (zext<64>(extract<7:0>(v4454)) & 0x3f))
  t119 = (v4470 ^ v4448)
  t120 = (v4477 * v4439)
  t121 = (v4484 ^ v3002)
  t122 = (v4181 * v4421)
  t123 = (v4488 - v4495)
  t124 = (v4507 + v4499)
  t125 = (v4509 * v3178)
  t126 = (v4517 + v4495)
  t127 = (v4740 - v4563)
  t128 = (v4922 - v4563)
  t129 = (v4929 - v4754)
  t130 = (v4987 + v4937)
  t131 = (v5001 + v4563)
  t132 = (v5033 - v5025)
  t133 = (v5395 - v4563)
  t134 = (v5397 - v4754)
  t135 = (v5471 + v5421)
  t136 = (v5832 - v4563)
  t137 = (v5834 - v4754)
  t138 = (v5876 + v5868)
  t139 = (v4563 + v5886)
  t140 = (v5888 + v5001)
  t141 = (v5920 + v5912)
  t142 = (v6007 * v6005)
  t143 = (v6083 + v6013)
  t144 = (v6121 + v6114)
  t145 = (v6137 | v4403)
  t146 = (v6146 + v4161)
  t147 = (v6148 * v6175)
  t148 = (v5886 + v6177)
  t149 = (v6200 - v6181)
  t150 = (v6167 + v6202)
  t151 = (v5388 - v6224)
  t152 = (v6240 + v6232)
  t153 = (v6267 * v6175)
  t154 = (v6273 + v6269)
  t155 = (v6275 * v6283)
  t156 = (v6269 - v6285)
  t157 = (v6308 + v6300)
  t158 = (v6300 - v6320)
  t159 = (v6343 + v6335)
  t160 = (v6378 + v6370)
  t161 = (v6402 + v6394)
  t162 = (v6445 | v6438)
  t163 = (v6447 | v6283)
  t164 = (v6454 | v6139)
  t165 = (v6506 + v6009)
  t166 = (v6129 * v6283)
  t167 = (v6513 - v6521)
  t168 = (v6533 + v6525)
  t169 = (v6552 + v6521)
  t170 = (v6562 * v2818)
  t171 = (v6569 - v6521)
  t172 = (v6554 + v6581)
  t173 = (v6573 - v6581)
  t174 = (v6662 * v6658)
  t175 = (v6650 + v6664)
  t176 = (v6676 * v6660)
  t177 = (v6682 * v6660)
  t178 = (v6678 + v6693)
  t179 = (v6689 - v6693)
  t180 = (v6759 * v6755)
  t181 = (v6773 * v6757)
  t182 = (v6779 * v6757)
  t183 = (v6775 + v6790)
  t184 = (v6786 - v6790)
  t185 = (v6862 * v6895)
  t186 = (v6870 - v6897)
  t187 = -(v6897)
  t188 = (v6901 + v6925)
  t189 = (v6917 - v6925)
  t190 = (v6999 * v6477)
  t191 = (v7005 + v7001)
  t192 = (v7007 * v3371)
  t193 = -(v7030)
  t194 = (v7034 * v6895)
  t195 = (v7046 - v7030)
  t196 = (v7048 - v7042)
  t197 = (v7064 + v7042)
  t198 = (v7030 + v7068)
  t199 = -(v7068)
  t200 = (v7115 - v7117)
  t201 = (v7147 + v7145)
  t202 = (v7173 + v7165)
  t203 = zext<?>(v7214)
  t204 = zext<?>(v7227)
  t205 = (v7369 * v4421)
  t206 = (v7383 + v7375)
  t207 = (v7371 + v7243)
  t208 = (v7397 + v6285)
  t209 = (v7405 + v6320)
  t210 = (v7453 + v7445)
  t211 = (v7455 + v5947)
  t212 = extract<63:56>(v2048)
  t213 = extract<55:48>(v2048)
  t214 = extract<47:40>(v2048)
  t215 = extract<39:32>(v2048)
  t216 = extract<31:24>(v2048)
  t217 = extract<23:16>(v2048)
  t218 = extract<15:8>(v2048)
  t219 = extract<63:56>(v2050)
  t220 = extract<55:48>(v2050)
  t221 = extract<47:40>(v2050)
  t222 = extract<39:32>(v2050)
  t223 = extract<31:24>(v2050)
  t224 = extract<23:16>(v2050)
  t225 = extract<15:8>(v2050)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2051)
  t248 = extract<55:48>(v2051)
  t249 = extract<47:40>(v2051)
  t250 = extract<39:32>(v2051)
  t251 = extract<31:24>(v2051)
  t252 = extract<23:16>(v2051)
  t253 = extract<15:8>(v2051)
  t254 = extract<63:56>(v2053)
  t255 = extract<55:48>(v2053)
  t256 = extract<47:40>(v2053)
  t257 = extract<39:32>(v2053)
  t258 = extract<31:24>(v2053)
  t259 = extract<23:16>(v2053)
  t260 = extract<15:8>(v2053)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2057)
  t269 = extract<55:48>(v2057)
  t270 = extract<47:40>(v2057)
  t271 = extract<39:32>(v2057)
  t272 = extract<31:24>(v2057)
  t273 = extract<23:16>(v2057)
  t274 = extract<15:8>(v2057)
  t275 = extract<63:56>(v2403)
  t276 = extract<55:48>(v2403)
  t277 = extract<47:40>(v2403)
  t278 = extract<39:32>(v2403)
  t279 = extract<31:24>(v2403)
  t280 = extract<23:16>(v2403)
  t281 = extract<15:8>(v2403)
  t282 = extract<63:56>(v2059)
  t283 = extract<55:48>(v2059)
  t284 = extract<47:40>(v2059)
  t285 = extract<39:32>(v2059)
  t286 = extract<31:24>(v2059)
  t287 = extract<23:16>(v2059)
  t288 = extract<15:8>(v2059)
  t289 = extract<63:56>(v2049)
  t290 = extract<55:48>(v2049)
  t291 = extract<47:40>(v2049)
  t292 = extract<39:32>(v2049)
  t293 = extract<31:24>(v2049)
  t294 = extract<23:16>(v2049)
  t295 = extract<15:8>(v2049)
  t296 = extract<63:56>(v2818)
  t297 = extract<55:48>(v2818)
  t298 = extract<47:40>(v2818)
  t299 = extract<39:32>(v2818)
  t300 = extract<31:24>(v2818)
  t301 = extract<23:16>(v2818)
  t302 = extract<15:8>(v2818)
  t303 = extract<63:56>(v2831)
  t304 = extract<55:48>(v2831)
  t305 = extract<47:40>(v2831)
  t306 = extract<39:32>(v2831)
  t307 = extract<31:24>(v2831)
  t308 = extract<23:16>(v2831)
  t309 = extract<15:8>(v2831)
  t310 = extract<63:56>(v2875)
  t311 = extract<55:48>(v2875)
  t312 = extract<47:40>(v2875)
  t313 = extract<39:32>(v2875)
  t314 = extract<31:24>(v2875)
  t315 = extract<23:16>(v2875)
  t316 = extract<15:8>(v2875)
  t317 = extract<7:0>(v2875)
  t318 = zext<?>(v2890)
  t319 = (v3156 - v3163)
  t320 = (extract<31:0>(v3175) & extract<31:0>(v3103))
  t321 = extract<63:56>(v3178)
  t322 = extract<55:48>(v3178)
  t323 = extract<47:40>(v3178)
  t324 = extract<39:32>(v3178)
  t325 = extract<31:24>(v3177)
  t326 = extract<23:16>(v3177)
  t327 = extract<15:8>(v3177)
  t328 = extract<63:56>(v3291)
  t329 = extract<55:48>(v3291)
  t330 = extract<47:40>(v3291)
  t331 = extract<39:32>(v3291)
  t332 = extract<31:24>(v3291)
  t333 = extract<23:16>(v3291)
  t334 = extract<15:8>(v3291)
  t335 = extract<63:56>(v3332)
  t336 = extract<55:48>(v3332)
  t337 = extract<47:40>(v3332)
  t338 = extract<39:32>(v3332)
  t339 = extract<31:24>(v3332)
  t340 = extract<23:16>(v3332)
  t341 = extract<15:8>(v3332)
  t342 = extract<63:56>(v3371)
  t343 = extract<55:48>(v3371)
  t344 = extract<47:40>(v3371)
  t345 = extract<39:32>(v3371)
  t346 = extract<31:24>(v3371)
  t347 = extract<23:16>(v3371)
  t348 = extract<15:8>(v3371)
  t349 = extract<63:56>(v3384)
  t350 = extract<55:48>(v3384)
  t351 = extract<47:40>(v3384)
  t352 = extract<39:32>(v3384)
  t353 = extract<31:24>(v3384)
  t354 = extract<23:16>(v3384)
  t355 = extract<15:8>(v3384)
  t356 = extract<63:56>(v3544)
  t357 = extract<55:48>(v3544)
  t358 = extract<47:40>(v3544)
  t359 = extract<39:32>(v3544)
  t360 = extract<31:24>(v3544)
  t361 = extract<23:16>(v3544)
  t362 = extract<15:8>(v3544)
  t363 = extract<63:56>(v3894)
  t364 = extract<55:48>(v3894)
  t365 = extract<47:40>(v3894)
  t366 = extract<39:32>(v3894)
  t367 = extract<31:24>(v3894)
  t368 = extract<23:16>(v3894)
  t369 = extract<15:8>(v3894)
  t370 = extract<63:56>(v4161)
  t371 = extract<55:48>(v4161)
  t372 = extract<47:40>(v4161)
  t373 = extract<39:32>(v4161)
  t374 = extract<31:24>(v4161)
  t375 = extract<23:16>(v4161)
  t376 = extract<15:8>(v4161)
  t377 = (v4379 - v4386)
  t378 = (extract<31:0>(v4418) & extract<31:0>(v4326))
  t379 = extract<63:56>(v4421)
  t380 = extract<55:48>(v4421)
  t381 = extract<47:40>(v4421)
  t382 = extract<39:32>(v4421)
  t383 = extract<31:24>(v4420)
  t384 = extract<23:16>(v4420)
  t385 = extract<15:8>(v4420)
  t386 = extract<63:56>(v5001)
  t387 = extract<55:48>(v5001)
  t388 = extract<47:40>(v5001)
  t389 = extract<39:32>(v5001)
  t390 = extract<31:24>(v5001)
  t391 = extract<23:16>(v5001)
  t392 = extract<15:8>(v5001)
  t393 = extract<63:56>(v4754)
  t394 = extract<55:48>(v4754)
  t395 = extract<47:40>(v4754)
  t396 = extract<39:32>(v4754)
  t397 = extract<31:24>(v4754)
  t398 = extract<23:16>(v4754)
  t399 = extract<15:8>(v4754)
  t400 = extract<63:56>(v5947)
  t401 = extract<55:48>(v5947)
  t402 = extract<47:40>(v5947)
  t403 = extract<39:32>(v5947)
  t404 = extract<31:24>(v5947)
  t405 = extract<23:16>(v5947)
  t406 = extract<15:8>(v5947)
  t407 = extract<63:56>(v6009)
  t408 = extract<55:48>(v6009)
  t409 = extract<47:40>(v6009)
  t410 = extract<39:32>(v6009)
  t411 = extract<31:24>(v6009)
  t412 = extract<23:16>(v6009)
  t413 = extract<15:8>(v6009)
  t414 = extract<63:56>(v6181)
  t415 = extract<55:48>(v6181)
  t416 = extract<47:40>(v6181)
  t417 = extract<39:32>(v6181)
  t418 = extract<31:24>(v6181)
  t419 = extract<23:16>(v6181)
  t420 = extract<15:8>(v6181)
  t421 = extract<63:56>(v6285)
  t422 = extract<55:48>(v6285)
  t423 = extract<47:40>(v6285)
  t424 = extract<39:32>(v6285)
  t425 = extract<31:24>(v6285)
  t426 = extract<23:16>(v6285)
  t427 = extract<15:8>(v6285)
  t428 = extract<63:56>(v6320)
  t429 = extract<55:48>(v6320)
  t430 = extract<47:40>(v6320)
  t431 = extract<39:32>(v6320)
  t432 = extract<31:24>(v6320)
  t433 = extract<23:16>(v6320)
  t434 = extract<15:8>(v6320)
  t435 = extract<63:56>(v6477)
  t436 = extract<55:48>(v6477)
  t437 = extract<47:40>(v6477)
  t438 = extract<39:32>(v6477)
  t439 = extract<31:24>(v6477)
  t440 = extract<23:16>(v6477)
  t441 = extract<15:8>(v6477)
  t442 = extract<63:56>(v6615)
  t443 = extract<55:48>(v6615)
  t444 = extract<47:40>(v6615)
  t445 = extract<39:32>(v6615)
  t446 = extract<31:24>(v6615)
  t447 = extract<23:16>(v6615)
  t448 = extract<15:8>(v6615)
  t449 = extract<63:56>(v6605)
  t450 = extract<55:48>(v6605)
  t451 = extract<47:40>(v6605)
  t452 = extract<39:32>(v6605)
  t453 = extract<31:24>(v6605)
  t454 = extract<23:16>(v6605)
  t455 = extract<15:8>(v6605)
  t456 = extract<63:56>(v6717)
  t457 = extract<55:48>(v6717)
  t458 = extract<47:40>(v6717)
  t459 = extract<39:32>(v6717)
  t460 = extract<31:24>(v6717)
  t461 = extract<23:16>(v6717)
  t462 = extract<15:8>(v6717)
  t463 = extract<63:56>(v6814)
  t464 = extract<55:48>(v6814)
  t465 = extract<47:40>(v6814)
  t466 = extract<39:32>(v6814)
  t467 = extract<31:24>(v6814)
  t468 = extract<23:16>(v6814)
  t469 = extract<15:8>(v6814)
  t470 = extract<63:56>(v6949)
  t471 = extract<55:48>(v6949)
  t472 = extract<47:40>(v6949)
  t473 = extract<39:32>(v6949)
  t474 = extract<31:24>(v6949)
  t475 = extract<23:16>(v6949)
  t476 = extract<15:8>(v6949)
  t477 = extract<63:56>(v7015)
  t478 = extract<55:48>(v7015)
  t479 = extract<47:40>(v7015)
  t480 = extract<39:32>(v7015)
  t481 = extract<31:24>(v7015)
  t482 = extract<23:16>(v7015)
  t483 = extract<15:8>(v7015)
  t484 = extract<63:56>(v7096)
  t485 = extract<55:48>(v7096)
  t486 = extract<47:40>(v7096)
  t487 = extract<39:32>(v7096)
  t488 = extract<31:24>(v7096)
  t489 = extract<23:16>(v7096)
  t490 = extract<15:8>(v7096)
  t491 = extract<63:56>(v7189)
  t492 = extract<55:48>(v7189)
  t493 = extract<47:40>(v7189)
  t494 = extract<39:32>(v7189)
  t495 = extract<31:24>(v7189)
  t496 = extract<23:16>(v7189)
  t497 = extract<15:8>(v7189)
  t498 = (0x7061b118 - extract<31:0>(v7212))
  t499 = extract<31:0>(v7212)
  t500 = extract<31:24>(v7212)
  t501 = extract<23:16>(v7212)
  t502 = extract<15:8>(v7212)
  t503 = extract<7:0>(v7529)
  t504 = (0x2 * extract<7:0>(v7529))
  t505 = (0x3 * extract<7:0>(v7529))
  t506 = (0x4 * extract<7:0>(v7529))
  t507 = (0x5 * extract<7:0>(v7529))
  t508 = (0x6 * extract<7:0>(v7529))
  t509 = (0x7 * extract<7:0>(v7529))
  t510 = (0x8 * extract<7:0>(v7529))
  t511 = (0x9 * extract<7:0>(v7529))
  t512 = (0xa * extract<7:0>(v7529))
  t513 = (0xb * extract<7:0>(v7529))
  t514 = (0xc * extract<7:0>(v7529))
  t515 = (0xd * extract<7:0>(v7529))
  t516 = (0xe * extract<7:0>(v7529))
  t517 = (0xf * extract<7:0>(v7529))
  t518 = (0x10 * extract<7:0>(v7529))
  t519 = (0x11 * extract<7:0>(v7529))
  t520 = (0x12 * extract<7:0>(v7529))
  t521 = (0x13 * extract<7:0>(v7529))
  t522 = (0x14 * extract<7:0>(v7529))
  t523 = (0x15 * extract<7:0>(v7529))
  t524 = (0x16 * extract<7:0>(v7529))
  t525 = (0x17 * extract<7:0>(v7529))
  t526 = (0x18 * extract<7:0>(v7529))
  t527 = (0x19 * extract<7:0>(v7529))
  t528 = (0x1a * extract<7:0>(v7529))
  t529 = (0x1b * extract<7:0>(v7529))
  t530 = (0x1c * extract<7:0>(v7529))
  t531 = (0x1d * extract<7:0>(v7529))
  t532 = (0x1e * extract<7:0>(v7529))
  t533 = (0x1f * extract<7:0>(v7529))
  t534 = (0x20 * extract<7:0>(v7529))
  t535 = (0x21 * extract<7:0>(v7529))
  t536 = (0x22 * extract<7:0>(v7529))
  t537 = (0x23 * extract<7:0>(v7529))
  t538 = (0x24 * extract<7:0>(v7529))
  t539 = (0x25 * extract<7:0>(v7529))
  t540 = (0x26 * extract<7:0>(v7529))
  t541 = (0x27 * extract<7:0>(v7529))
  t542 = (0x28 * extract<7:0>(v7529))
  t543 = (0x29 * extract<7:0>(v7529))
  t544 = (0x2a * extract<7:0>(v7529))
  t545 = (0x2b * extract<7:0>(v7529))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418fc2df: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142780866: mov rbp, rsp
    rbp = v2796;

    // 0x142780870: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142780879: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142780885: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v2757;

    // 0x1427808a1: sub rdi, r14
    rdi = t1;

    // 0x1427808a4: add rdx, rdi
    rdx = t2;

    // 0x1427808b1: imul rcx, rax
    rcx = t3;

    // 0x1427808bc: movzx r15d, cl
    r15 = t4;

    // 0x1427808ca: mov r10, r15
    r10 = v2892;

    // 0x1427808cd: xor r10, r9
    r10 = t5;

    // 0x1427808d0: imul r10, r9
    r10 = t6;

    // 0x1427808d4: mov rcx, r10
    rcx = v2905;

    // 0x1427808d7: shr rcx, 0x3c
    rcx = t7;

    // 0x1427808db: mov rsi, r10
    rsi = v2905;

    // 0x1427808de: shr rsi, 0x20
    rsi = t8;

    // 0x1427808ec: shr rsi, cl
    rsi = t9;

    // 0x1427808ef: add r8, rdx
    r8 = t10;

    // 0x1427808f2: xor rsi, r10
    rsi = t11;

    // 0x1427808f5: imul rsi, r9
    rsi = t12;

    // 0x142780903: mov r10, r15
    r10 = v2892;

    // 0x142780906: xor r10, r9
    r10 = t13;

    // 0x142780909: imul r10, r9
    r10 = t14;

    // 0x14278090d: mov rcx, r10
    rcx = v2966;

    // 0x142780910: shr rcx, 0x3c
    rcx = t15;

    // 0x142780914: mov rdx, r10
    rdx = v2966;

    // 0x142780917: shr rdx, 0x20
    rdx = t16;

    // 0x14278091b: shr rdx, cl
    rdx = t17;

    // 0x14278091e: xor rdx, r10
    rdx = t18;

    // 0x142780921: imul rdx, r9
    rdx = t19;

    // 0x142780925: xor rsi, rdx
    rsi = t20;

    // 0x142780932: xor r9, rsi
    r9 = t21;

    // 0x14278093f: mov r10, r15
    r10 = v2892;

    // 0x142780942: xor r10, rsi
    r10 = t22;

    // 0x142780945: imul r10, rsi
    r10 = t23;

    // 0x142780949: mov rcx, r10
    rcx = v3033;

    // 0x14278094c: shr rcx, 0x3c
    rcx = t24;

    // 0x142780950: mov r11, r10
    r11 = v3033;

    // 0x142780953: shr r11, 0x20
    r11 = t25;

    // 0x142780957: shr r11, cl
    r11 = t26;

    // 0x14278095a: xor r11, r10
    r11 = t27;

    // 0x14278095d: imul r11, rsi
    r11 = t28;

    // 0x142780961: xor r11, rdx
    r11 = t29;

    // 0x14278096e: xor rcx, r11
    rcx = t30;

    // 0x142780973: or rcx, r9
    rcx = t31;

    // 0x142780976: sete sil
    rsi = t32;

    // 0x142780984: mov r10, r15
    r10 = v2892;

    // 0x142780987: xor r10, r9
    r10 = t33;

    // 0x14278098a: imul r10, r9
    r10 = t34;

    // 0x14278098e: mov rcx, r10
    rcx = v3116;

    // 0x142780991: shr rcx, 0x3c
    rcx = t35;

    // 0x142780995: mov r11, r10
    r11 = v3116;

    // 0x142780998: shr r11, 0x20
    r11 = t36;

    // 0x14278099c: shr r11, cl
    r11 = t37;

    // 0x14278099f: xor r11, r10
    r11 = t38;

    // 0x1427809a2: imul r11, r9
    r11 = t39;

    // 0x1427809a6: xor r11, rdx
    r11 = t40;

    // 0x1427809bb: sete al
    rax = t41;

    // 0x1427809be: and eax, esi
    rax = t42;

    // 0x1427809c4: imul r8, rax
    r8 = t43;

    // 0x1427809d2: mov rsi, rbx
    rsi = v2844;

    // 0x1427809f8: mov r13, r9
    r13 = v3244;

    // 0x1427809fe: mov r11, r13
    r11 = v3248;

    // 0x142780a01: sub r11, r8
    r11 = t44;

    // 0x142780a04: add r8, r14
    r8 = t45;

    // 0x142780a07: imul r11, rax
    r11 = v3258;

    // 0x142780a0b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142780a16: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142780a2e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142780a36: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142780a45: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x142780a54: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142780a6f: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142780a7e: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x142780a8d: mov r14, qword ptr [r12 + 0x198]
    r14 = v2729;

    // 0x142780a9c: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x142780ac3: mov r11, r9
    r11 = v3445;

    // 0x142780aea: mov r10, rax
    r10 = v3490;

    // 0x142780af8: add r8, r14
    r8 = v3507;

    // 0x142780b12: mov rax, qword ptr [rbp - 0x18]
    rax = v2831;

    // 0x142780b16: add rax, r14
    rax = t46;

    // 0x142780b19: add rax, rbx
    rax = t47;

    // 0x142780b4f: add rbx, r8
    rbx = v3609;

    // 0x142780b74: add r8, rdi
    r8 = t48;

    // 0x142780b81: add r9, r8
    r9 = t49;

    // 0x142780b91: add r8, rdi
    r8 = t50;

    // 0x142780b94: mov rax, qword ptr [rbp - 0x20]
    rax = v3178;

    // 0x142780b98: imul r9, rax
    r9 = t51;

    // 0x142780b9c: sub r8, r9
    r8 = t52;

    // 0x142780ba9: add rdi, r8
    rdi = t53;

    // 0x142780bac: mov r8, r13
    r8 = v3248;

    // 0x142780baf: sub r8, r9
    r8 = t54;

    // 0x142780bb9: add r9, rbx
    r9 = t55;

    // 0x142780bbc: mov r11, qword ptr [rbp - 0x40]
    r11 = v3231;

    // 0x142780bc0: imul rdi, r11
    rdi = v3709;

    // 0x142780bc4: add r9, rdi
    r9 = t56;

    // 0x142780bc7: sub r8, rdi
    r8 = t57;

    // 0x142780c0e: imul r8, rax
    r8 = t58;

    // 0x142780c12: sub rdi, r8
    rdi = t59;

    // 0x142780c1f: add rcx, rdi
    rcx = t60;

    // 0x142780c22: mov rax, rbx
    rax = v3727;

    // 0x142780c25: add rax, r8
    rax = t61;

    // 0x142780c28: sub r13, r8
    r13 = t62;

    // 0x142780c2b: imul rcx, r11
    rcx = v3864;

    // 0x142780c2f: add rax, rcx
    rax = t63;

    // 0x142780c36: sub r13, rcx
    r13 = t64;

    // 0x142780c4d: mov rdi, r9
    rdi = v3774;

    // 0x142780c6d: imul r9, r11
    r9 = v3950;

    // 0x142780c7b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3371;

    // 0x142780c82: mov rbx, rsi
    rbx = v3974;

    // 0x142780c85: xor rbx, rdi
    rbx = t65;

    // 0x142780c88: imul rbx, rdi
    rbx = t66;

    // 0x142780c8c: mov rcx, rbx
    rcx = v3985;

    // 0x142780c8f: shr rcx, 0x3c
    rcx = t67;

    // 0x142780c93: mov r8, rbx
    r8 = v3985;

    // 0x142780c96: shr r8, 0x20
    r8 = t68;

    // 0x142780c9a: shr r8, cl
    r8 = t69;

    // 0x142780ca4: xor r8, rbx
    r8 = t70;

    // 0x142780ca7: imul r8, rdi
    r8 = t71;

    // 0x142780cb5: mov r9, rsi
    r9 = v3974;

    // 0x142780cb8: xor r9, rdi
    r9 = t72;

    // 0x142780cbb: imul r9, rdi
    r9 = t73;

    // 0x142780cbf: mov rcx, r9
    rcx = v4055;

    // 0x142780cc2: shr rcx, 0x3c
    rcx = t74;

    // 0x142780cc6: mov rax, r9
    rax = v4055;

    // 0x142780cc9: shr rax, 0x20
    rax = t75;

    // 0x142780ccd: shr rax, cl
    rax = t76;

    // 0x142780cd0: xor rax, r9
    rax = t77;

    // 0x142780cdd: mov r14, rsi
    r14 = v3974;

    // 0x142780ce0: xor r14, r9
    r14 = t78;

    // 0x142780ce3: imul r14, r9
    r14 = t79;

    // 0x142780ce7: mov rcx, r14
    rcx = v4102;

    // 0x142780cea: shr rcx, 0x3c
    rcx = t80;

    // 0x142780cee: mov r12, r14
    r12 = v4102;

    // 0x142780cf1: shr r12, 0x20
    r12 = t81;

    // 0x142780cf5: shr r12, cl
    r12 = t82;

    // 0x142780cf8: imul rax, rdi
    rax = t83;

    // 0x142780cfc: xor r12, r14
    r12 = t84;

    // 0x142780cff: imul r12, r9
    r12 = t85;

    // 0x142780d0b: xor rax, r8
    rax = t86;

    // 0x142780d1c: add rdi, rax
    rdi = t87;

    // 0x142780d1f: xor r12, r8
    r12 = t88;

    // 0x142780d2e: xor r14, r12
    r14 = t89;

    // 0x142780d31: setne al
    rax = t90;

    // 0x142780d42: mov r12, rsi
    r12 = v3974;

    // 0x142780d45: xor r12, r9
    r12 = t91;

    // 0x142780d48: imul r12, r9
    r12 = t92;

    // 0x142780d4c: mov rcx, r12
    rcx = v4236;

    // 0x142780d4f: shr rcx, 0x3c
    rcx = t93;

    // 0x142780d53: mov r13, r12
    r13 = v4236;

    // 0x142780d56: shr r13, 0x20
    r13 = t94;

    // 0x142780d5a: shr r13, cl
    r13 = t95;

    // 0x142780d5d: xor r13, r12
    r13 = t96;

    // 0x142780d60: imul r13, r9
    r13 = t97;

    // 0x142780d64: xor r13, r8
    r13 = t98;

    // 0x142780d73: xor rcx, r13
    rcx = t99;

    // 0x142780d76: setne al
    rax = t100;

    // 0x142780d80: or rcx, r14
    rcx = t101;

    // 0x142780d83: sete r9b
    r9 = t102;

    // 0x142780d91: mov r12, rsi
    r12 = v3974;

    // 0x142780d94: xor r12, r14
    r12 = t103;

    // 0x142780d97: imul r12, r14
    r12 = t104;

    // 0x142780d9b: mov rcx, r12
    rcx = v4339;

    // 0x142780d9e: shr rcx, 0x3c
    rcx = t105;

    // 0x142780da2: mov r13, r12
    r13 = v4339;

    // 0x142780da5: shr r13, 0x20
    r13 = t106;

    // 0x142780da9: shr r13, cl
    r13 = t107;

    // 0x142780dac: xor r13, r12
    r13 = t108;

    // 0x142780daf: imul r13, r14
    r13 = t109;

    // 0x142780db3: xor r13, r8
    r13 = t110;

    // 0x142780dc5: setne al
    rax = t111;

    // 0x142780dd1: sete al
    rax = t112;

    // 0x142780dd4: and eax, r9d
    rax = t113;

    // 0x142780de8: xor r15, r8
    r15 = t114;

    // 0x142780deb: imul r15, r8
    r15 = t115;

    // 0x142780def: mov rcx, r15
    rcx = v4448;

    // 0x142780df2: shr rcx, 0x3c
    rcx = t116;

    // 0x142780df6: mov r9, r15
    r9 = v4448;

    // 0x142780df9: shr r9, 0x20
    r9 = t117;

    // 0x142780dfd: shr r9, cl
    r9 = t118;

    // 0x142780e00: xor r9, r15
    r9 = t119;

    // 0x142780e03: imul r9, r8
    r9 = t120;

    // 0x142780e07: xor r9, rdx
    r9 = t121;

    // 0x142780e0a: imul rdi, rax
    rdi = t122;

    // 0x142780e0e: sub r9, rdi
    r9 = t123;

    // 0x142780e1b: add r10, r9
    r10 = t124;

    // 0x142780e1e: imul r10, qword ptr [rbp - 0x20]
    r10 = t125;

    // 0x142780e2d: mov rax, qword ptr [rbp - 8]
    rax = v3774;

    // 0x142780e31: mov r9, rax
    r9 = v4523;

    // 0x142780e34: xor r9, r8
    r9 = v4521;

    // 0x142780e3b: mov rcx, r9
    rcx = v4534;

    // 0x142780e42: mov rdx, r9
    rdx = v4534;

    // 0x142780e4c: add r10, rdi
    r10 = t126;

    // 0x142780e60: mov r8, rax
    r8 = v4523;

    // 0x142780e63: xor r8, rdi
    r8 = v4582;

    // 0x142780e6a: mov rcx, r8
    rcx = v4593;

    // 0x142780e71: mov r9, r8
    r9 = v4593;

    // 0x142780e9c: mov r9, rax
    r9 = v4523;

    // 0x142780e9f: mov rsi, rax
    rsi = v4523;

    // 0x142780ea2: xor r9, r8
    r9 = v4649;

    // 0x142780ea9: mov rcx, r9
    rcx = v4662;

    // 0x142780eb0: mov r14, r9
    r14 = v4662;

    // 0x142780ed1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3202;

    // 0x142780eeb: sub r8, r10
    r8 = t127;

    // 0x142780eee: imul r8, rax
    r8 = v4742;

    // 0x142780ef2: mov r15, r8
    r15 = v4750;

    // 0x142780f06: mov r14, rsi
    r14 = v4653;

    // 0x142780f09: xor r14, r9
    r14 = v4765;

    // 0x142780f10: mov rcx, r14
    rcx = v4776;

    // 0x142780f17: mov r12, r14
    r12 = v4776;

    // 0x142780f4a: mov r14, rsi
    r14 = v4653;

    // 0x142780f4d: xor r14, rdi
    r14 = v4849;

    // 0x142780f54: mov rcx, r14
    rcx = v4860;

    // 0x142780f5b: mov r9, r14
    r9 = v4860;

    // 0x142780f6b: mov r8, rax
    r8 = v4891;

    // 0x142780f7c: sub r9, r10
    r9 = t128;

    // 0x142780f7f: sub r9, r15
    r9 = t129;

    // 0x142780f8c: mov rax, qword ptr [rbp - 0x80]
    rax = v3410;

    // 0x142780f90: mov r12, rax
    r12 = v4947;

    // 0x142780f9a: mov rcx, r12
    rcx = v4958;

    // 0x142780fa1: mov rdi, r12
    rdi = v4958;

    // 0x142780fb5: add r11, r9
    r11 = t130;

    // 0x142780fbc: lea rcx, [r15 + r11]
    rcx = v4754;

    // 0x142780fce: add rcx, r10
    rcx = t131;

    // 0x142780fdb: sub rdx, rcx
    rdx = t132;

    // 0x142780fde: mov rsi, rdx
    rsi = v5035;

    // 0x142780ff2: mov r12, rax
    r12 = v4947;

    // 0x142780ffc: mov rcx, r12
    rcx = v5067;

    // 0x142781003: mov r9, r12
    r9 = v5067;

    // 0x142781021: mov r12, rax
    r12 = v4947;

    // 0x14278102b: mov rcx, r12
    rcx = v5125;

    // 0x142781032: mov r13, r12
    r13 = v5125;

    // 0x142781063: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3499;

    // 0x142781091: mov r12, rax
    r12 = v4947;

    // 0x14278109b: mov rcx, r12
    rcx = v5249;

    // 0x1427810a2: mov r13, r12
    r13 = v5249;

    // 0x1427810e5: mov r12, rax
    r12 = v4947;

    // 0x1427810ef: mov rcx, r12
    rcx = v5348;

    // 0x1427810f6: mov rdi, r12
    rdi = v5348;

    // 0x14278110a: mov r14, rdi
    r14 = v5388;

    // 0x14278110d: sub r14, r10
    r14 = t133;

    // 0x142781110: sub r14, r15
    r14 = t134;

    // 0x142781113: sub r14, r11
    r14 = v5405;

    // 0x142781116: sub r14, rsi
    r14 = v5413;

    // 0x142781123: mov r15, qword ptr [rbp - 0x78]
    r15 = v3345;

    // 0x142781127: mov rax, r15
    rax = v5431;

    // 0x14278112a: xor rax, r13
    rax = v5429;

    // 0x142781131: mov rcx, rax
    rcx = v5442;

    // 0x142781138: mov r12, rax
    r12 = v5442;

    // 0x14278114c: add r9, r14
    r9 = t135;

    // 0x142781160: mov r14, r15
    r14 = v5431;

    // 0x142781163: xor r14, rax
    r14 = v5492;

    // 0x14278116a: mov rcx, r14
    rcx = v5503;

    // 0x142781171: mov r13, r14
    r13 = v5503;

    // 0x1427811a7: mov rax, r15
    rax = v5431;

    // 0x1427811aa: xor rax, rdx
    rax = v5573;

    // 0x1427811b1: mov rcx, rax
    rcx = v5584;

    // 0x1427811b8: mov r12, rax
    r12 = v5584;

    // 0x1427811eb: mov rdx, r15
    rdx = v5431;

    // 0x1427811ee: xor rdx, rbx
    rdx = v5657;

    // 0x1427811f5: mov rcx, rdx
    rcx = v5668;

    // 0x1427811fc: mov r12, rdx
    r12 = v5668;

    // 0x142781206: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3894;

    // 0x14278120a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4014;

    // 0x14278120e: mov r8, qword ptr [rbp - 0x30]
    r8 = v4146;

    // 0x14278123c: xor r15, rsi
    r15 = v5751;

    // 0x142781243: mov rcx, r15
    rcx = v5760;

    // 0x14278124a: mov r12, r15
    r12 = v5760;

    // 0x142781267: mov rax, r12
    rax = v5814;

    // 0x14278126a: sub rax, r10
    rax = t136;

    // 0x14278126d: sub rax, qword ptr [rbp - 0xb0]
    rax = t137;

    // 0x142781274: sub rax, r11
    rax = v5842;

    // 0x142781277: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5214;

    // 0x14278127e: sub rax, rsi
    rax = v5850;

    // 0x142781281: sub rax, r9
    rax = v5860;

    // 0x14278128e: add rcx, rax
    rcx = t138;

    // 0x142781291: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3278;

    // 0x142781298: add r10, rdx
    r10 = t139;

    // 0x14278129b: add r10, qword ptr [rbp - 0xb8]
    r10 = t140;

    // 0x1427812a2: add r10, rsi
    r10 = v5896;

    // 0x1427812a5: add r10, r9
    r10 = v5904;

    // 0x1427812b2: add rax, r10
    rax = t141;

    // 0x1427812b9: mov r12, rbx
    r12 = v5796;

    // 0x1427812c0: add rax, rcx
    rax = v5922;

    // 0x1427812d1: mov r10, qword ptr [rbp - 8]
    r10 = v3774;

    // 0x1427812d8: add rax, rax
    rax = v5970;

    // 0x1427812e5: add r9, r10
    r9 = v5985;

    // 0x1427812e8: mov rcx, r9
    rcx = v5987;

    // 0x1427812eb: sub r9, rax
    r9 = v5987;

    // 0x1427812f8: mov rax, qword ptr [rbp - 0x70]
    rax = v2818;

    // 0x1427812fc: imul rax, rbx
    rax = t142;

    // 0x142781300: mov r11, rax
    r11 = v6009;

    // 0x142781311: mov rsi, r10
    rsi = v5968;

    // 0x14278131a: mov r8, r10
    r8 = v5968;

    // 0x142781347: add r9, r11
    r9 = t143;

    // 0x14278134a: add r9, r8
    r9 = t144;

    // 0x14278134d: mov r8, qword ptr [rbp - 0x50]
    r8 = v4212;

    // 0x142781351: or r8, qword ptr [rbp - 0x48]
    r8 = t145;

    // 0x14278135f: add rax, qword ptr [rbp - 0x58]
    rax = t146;

    // 0x14278137e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4421;

    // 0x142781385: imul rax, rsi
    rax = t147;

    // 0x142781389: add rdx, rax
    rdx = t148;

    // 0x142781390: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2831;

    // 0x142781394: sub rcx, rdx
    rcx = t149;

    // 0x142781397: add r10, rcx
    r10 = t150;

    // 0x14278139a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5201;

    // 0x1427813a5: add rax, r10
    rax = v6177;

    // 0x1427813a8: sub rdi, rax
    rdi = t151;

    // 0x1427813b5: add rax, rdi
    rax = t152;

    // 0x1427813b8: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5319;

    // 0x1427813d1: imul r11, rsi
    r11 = t153;

    // 0x1427813df: add rax, r11
    rax = t154;

    // 0x1427813e2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3178;

    // 0x1427813e6: imul rax, rcx
    rax = t155;

    // 0x1427813ee: sub r11, rax
    r11 = t156;

    // 0x1427813fb: add rsi, r11
    rsi = t157;

    // 0x1427813fe: mov rax, qword ptr [rbp - 0xd0]
    rax = v4722;

    // 0x142781405: imul rsi, rax
    rsi = v6310;

    // 0x14278140d: sub r11, rsi
    r11 = t158;

    // 0x14278141a: add rsi, r11
    rsi = t159;

    // 0x14278141d: mov r15, qword ptr [rbp - 0x40]
    r15 = v4891;

    // 0x142781429: sub r11, rsi
    r11 = v6335;

    // 0x142781436: add r13, r11
    r13 = t160;

    // 0x142781439: mov rsi, rdx
    rsi = v6218;

    // 0x142781440: sub r11, r13
    r11 = v6370;

    // 0x14278144d: add r14, r11
    r14 = t161;

    // 0x142781450: mov rdx, rdi
    rdx = v6250;

    // 0x142781457: or rdx, r12
    rdx = v5934;

    // 0x14278145a: mov rdi, rsi
    rdi = v6388;

    // 0x14278145d: mov r12, rsi
    r12 = v6388;

    // 0x142781460: or rdi, rax
    rdi = v6318;

    // 0x142781463: mov rsi, rax
    rsi = v6318;

    // 0x142781466: or rdi, rdx
    rdi = v6429;

    // 0x142781469: mov rax, qword ptr [rbp - 0x68]
    rax = v4299;

    // 0x14278146d: or rax, rdi
    rax = t162;

    // 0x142781470: or rax, rcx
    rax = t163;

    // 0x142781473: or rax, r8
    rax = t164;

    // 0x142781476: mov r8, r15
    r8 = v6353;

    // 0x142781479: or rdi, r15
    rdi = v6438;

    // 0x14278147c: or rax, r15
    rax = v6461;

    // 0x142781483: or r8, rsi
    r8 = v6436;

    // 0x142781490: mov r15, qword ptr [rbp - 0x60]
    r15 = v3202;

    // 0x142781497: add rax, qword ptr [rbp - 0x30]
    rax = t165;

    // 0x14278149b: imul r9, rcx
    r9 = t166;

    // 0x14278149f: sub rax, r9
    rax = t167;

    // 0x1427814ac: add rcx, rax
    rcx = t168;

    // 0x1427814af: mov rsi, rdx
    rsi = v6418;

    // 0x1427814b2: or rsi, r12
    rsi = v6427;

    // 0x1427814b5: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2875;

    // 0x1427814bc: add rdx, r9
    rdx = t169;

    // 0x1427814c2: imul rbx, qword ptr [rbp - 0x70]
    rbx = t170;

    // 0x1427814c7: sub rbx, r9
    rbx = t171;

    // 0x1427814ca: imul rcx, r8
    rcx = v6535;

    // 0x1427814ce: add rdx, rcx
    rdx = t172;

    // 0x1427814d1: sub rbx, rcx
    rbx = t173;

    // 0x1427814d8: add rbx, rdx
    rbx = v6585;

    // 0x1427814db: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x1427814e2: mov rax, qword ptr [rbp - 0x10]
    rax = v5947;

    // 0x142781513: mov rax, qword ptr [rbp - 0xe8]
    rax = v3291;

    // 0x14278151a: mov r9, rax
    r9 = v6660;

    // 0x14278151d: imul r9, rcx
    r9 = t174;

    // 0x142781521: add rdx, r9
    rdx = t175;

    // 0x14278152e: imul r9, rax
    r9 = t176;

    // 0x142781535: imul rcx, rax
    rcx = t177;

    // 0x142781539: imul rdx, r8
    rdx = v6668;

    // 0x14278153d: add r9, rdx
    r9 = t178;

    // 0x142781540: sub rcx, rdx
    rcx = t179;

    // 0x142781547: add rcx, r9
    rcx = v6697;

    // 0x142781573: mov rax, qword ptr [rbp - 0xf0]
    rax = v3332;

    // 0x14278157a: mov r9, rax
    r9 = v6757;

    // 0x14278157d: imul r9, rcx
    r9 = t180;

    // 0x142781581: add rdx, r9
    rdx = v6761;

    // 0x14278158e: imul r9, rax
    r9 = t181;

    // 0x142781595: imul rcx, rax
    rcx = t182;

    // 0x142781599: imul rdx, r8
    rdx = v6765;

    // 0x14278159d: add r9, rdx
    r9 = t183;

    // 0x1427815a0: sub rcx, rdx
    rcx = t184;

    // 0x1427815a7: add rcx, r9
    rcx = v6794;

    // 0x1427815d6: mov rax, qword ptr [rbp - 0x78]
    rax = v3345;

    // 0x1427815da: mov r9, rax
    r9 = v6854;

    // 0x1427815e1: add rdx, r9
    rdx = v6844;

    // 0x1427815e4: add r9, qword ptr [rbp - 0xe0]
    r9 = v3544;

    // 0x142781600: mov rax, qword ptr [rbp - 0x20]
    rax = v3178;

    // 0x142781604: imul rdx, rax
    rdx = t185;

    // 0x142781608: add r15, rdx
    r15 = v6897;

    // 0x14278160b: sub r9, rdx
    r9 = t186;

    // 0x14278160e: sub rcx, rdx
    rcx = t187;

    // 0x142781611: imul r9, r8
    r9 = v6909;

    // 0x142781615: add r15, r9
    r15 = t188;

    // 0x142781618: sub rcx, r9
    rcx = t189;

    // 0x14278161f: add rcx, r15
    rcx = v6929;

    // 0x142781634: imul rcx, rdi
    rcx = v6968;

    // 0x14278165f: imul rcx, qword ptr [rbp - 0x68]
    rcx = t190;

    // 0x14278166e: add rdx, rcx
    rdx = t191;

    // 0x142781671: imul rdx, qword ptr [rbp - 0x98]
    rdx = t192;

    // 0x142781681: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3384;

    // 0x142781688: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3423;

    // 0x14278168f: sub rdi, rdx
    rdi = t193;

    // 0x142781692: imul rdi, rax
    rdi = t194;

    // 0x142781696: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3304;

    // 0x14278169d: sub rcx, rdx
    rcx = t195;

    // 0x1427816a0: sub rcx, rdi
    rcx = t196;

    // 0x1427816a3: imul rcx, r8
    rcx = v7056;

    // 0x1427816a7: add rcx, rdi
    rcx = t197;

    // 0x1427816aa: add rdx, rcx
    rdx = t198;

    // 0x1427816ad: neg rcx
    rcx = t199;

    // 0x1427816b4: add rcx, rdx
    rcx = v7076;

    // 0x1427816bf: mov rax, qword ptr [rbp - 0x118]
    rax = v3397;

    // 0x1427816c6: mov rdx, qword ptr [rbp - 8]
    rdx = v6181;

    // 0x1427816ca: sub rax, rdx
    rax = t200;

    // 0x1427816cd: sub rax, r10
    rax = v7119;

    // 0x1427816d0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6252;

    // 0x1427816d4: sub rax, rsi
    rax = v7127;

    // 0x1427816d7: mov rcx, rax
    rcx = v7137;

    // 0x1427816e4: add rax, rcx
    rax = t201;

    // 0x1427816e7: add r10, rdx
    r10 = v7117;

    // 0x1427816ea: add r10, rsi
    r10 = v7157;

    // 0x1427816f7: add rcx, r10
    rcx = t202;

    // 0x1427816fa: mov r8, qword ptr [rbp - 0x28]
    r8 = v5796;

    // 0x142781702: add rcx, rax
    rcx = v7175;

    // 0x14278170d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3410;

    // 0x142781713: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2818;

    // 0x142781717: sub eax, ecx
    rax = t203;

    // 0x14278171d: add eax, ecx
    rax = t204;

    // 0x142781727: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3319;

    // 0x14278172e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3278;

    // 0x142781745: mov rax, rdi
    rax = v7208;

    // 0x142781799: imul rax, qword ptr [rbp - 0x88]
    rax = t205;

    // 0x1427817a1: sub r11, r14
    r11 = v6394;

    // 0x1427817ae: add rcx, r11
    rcx = t206;

    // 0x1427817b5: add rax, rsi
    rax = t207;

    // 0x1427817b8: add rax, qword ptr [rbp - 0x58]
    rax = t208;

    // 0x1427817bc: add rax, qword ptr [rbp - 0x50]
    rax = t209;

    // 0x1427817c0: add rax, qword ptr [rbp - 0x48]
    rax = v7413;

    // 0x1427817c4: add rax, r13
    rax = v7421;

    // 0x1427817c7: add rax, r14
    rax = v7429;

    // 0x1427817ca: add rax, rcx
    rax = v7437;

    // 0x1427817d7: add rcx, rax
    rcx = t210;

    // 0x1427817da: add rcx, qword ptr [rbp - 0x10]
    rcx = t211;

    // 0x1427817e5: pop rbp
    rbp = v2057;

    // 0x1403df324: mov rsp, r12
    rsp = v6613;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6605;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6717;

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
    r9 = v6814;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6949;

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
    r10 = v6984;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7015;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7096;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403df334: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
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
    *(uint8_t*)0x7fff001fee77 = t219;
    *(uint8_t*)0x7fff001fee76 = t220;
    *(uint8_t*)0x7fff001fee75 = t221;
    *(uint8_t*)0x7fff001fee74 = t222;
    *(uint8_t*)0x7fff001fee73 = t223;
    *(uint8_t*)0x7fff001fee72 = t224;
    *(uint8_t*)0x7fff001fee71 = t225;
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
    *(uint8_t*)0x7fff001fee97 = t226;
    *(uint8_t*)0x7fff001fee96 = t227;
    *(uint8_t*)0x7fff001fee95 = t228;
    *(uint8_t*)0x7fff001fee94 = t229;
    *(uint8_t*)0x7fff001fee93 = t230;
    *(uint8_t*)0x7fff001fee92 = t231;
    *(uint8_t*)0x7fff001fee91 = t232;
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
    *(uint8_t*)0x7fff001feecf = t233;
    *(uint8_t*)0x7fff001feece = t234;
    *(uint8_t*)0x7fff001feecd = t235;
    *(uint8_t*)0x7fff001feecc = t236;
    *(uint8_t*)0x7fff001feecb = t237;
    *(uint8_t*)0x7fff001feeca = t238;
    *(uint8_t*)0x7fff001feec9 = t239;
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
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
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
    *(uint8_t*)0x7fff001fef2f = t247;
    *(uint8_t*)0x7fff001fef2e = t248;
    *(uint8_t*)0x7fff001fef2d = t249;
    *(uint8_t*)0x7fff001fef2c = t250;
    *(uint8_t*)0x7fff001fef2b = t251;
    *(uint8_t*)0x7fff001fef2a = t252;
    *(uint8_t*)0x7fff001fef29 = t253;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t254;
    *(uint8_t*)0x7fff001fef3e = t255;
    *(uint8_t*)0x7fff001fef3d = t256;
    *(uint8_t*)0x7fff001fef3c = t257;
    *(uint8_t*)0x7fff001fef3b = t258;
    *(uint8_t*)0x7fff001fef3a = t259;
    *(uint8_t*)0x7fff001fef39 = t260;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t261;
    *(uint8_t*)0x7fff001fef46 = t262;
    *(uint8_t*)0x7fff001fef45 = t263;
    *(uint8_t*)0x7fff001fef44 = t264;
    *(uint8_t*)0x7fff001fef43 = t265;
    *(uint8_t*)0x7fff001fef42 = t266;
    *(uint8_t*)0x7fff001fef41 = t267;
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
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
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
    *(uint8_t*)0x7fff001fef97 = t275;
    *(uint8_t*)0x7fff001fef96 = t276;
    *(uint8_t*)0x7fff001fef95 = t277;
    *(uint8_t*)0x7fff001fef94 = t278;
    *(uint8_t*)0x7fff001fef93 = t279;
    *(uint8_t*)0x7fff001fef92 = t280;
    *(uint8_t*)0x7fff001fef91 = t281;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t282;
    *(uint8_t*)0x7fff001fef9e = t283;
    *(uint8_t*)0x7fff001fef9d = t284;
    *(uint8_t*)0x7fff001fef9c = t285;
    *(uint8_t*)0x7fff001fef9b = t286;
    *(uint8_t*)0x7fff001fef9a = t287;
    *(uint8_t*)0x7fff001fef99 = t288;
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
    *(uint8_t*)0x7fff001fefb7 = t289;
    *(uint8_t*)0x7fff001fefb6 = t290;
    *(uint8_t*)0x7fff001fefb5 = t291;
    *(uint8_t*)0x7fff001fefb4 = t292;
    *(uint8_t*)0x7fff001fefb3 = t293;
    *(uint8_t*)0x7fff001fefb2 = t294;
    *(uint8_t*)0x7fff001fefb1 = t295;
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

    // 0x14044c125: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418fc2f0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418fc2fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1418fc310: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1418fc325: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x142780865: push rbp
    *(uint8_t*)0x7fff001fee37 = t268;
    *(uint8_t*)0x7fff001fee36 = t269;
    *(uint8_t*)0x7fff001fee35 = t270;
    *(uint8_t*)0x7fff001fee34 = t271;
    *(uint8_t*)0x7fff001fee33 = t272;
    *(uint8_t*)0x7fff001fee32 = t273;
    *(uint8_t*)0x7fff001fee31 = t274;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142780875: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t296;
    *(uint8_t*)0x7fff001fedc6 = t297;
    *(uint8_t*)0x7fff001fedc5 = t298;
    *(uint8_t*)0x7fff001fedc4 = t299;
    *(uint8_t*)0x7fff001fedc3 = t300;
    *(uint8_t*)0x7fff001fedc2 = t301;
    *(uint8_t*)0x7fff001fedc1 = t302;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x142780881: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t303;
    *(uint8_t*)0x7fff001fee1e = t304;
    *(uint8_t*)0x7fff001fee1d = t305;
    *(uint8_t*)0x7fff001fee1c = t306;
    *(uint8_t*)0x7fff001fee1b = t307;
    *(uint8_t*)0x7fff001fee1a = t308;
    *(uint8_t*)0x7fff001fee19 = t309;
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x1427808b5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t310;
    *(uint8_t*)0x7fff001fed16 = t311;
    *(uint8_t*)0x7fff001fed15 = t312;
    *(uint8_t*)0x7fff001fed14 = t313;
    *(uint8_t*)0x7fff001fed13 = t314;
    *(uint8_t*)0x7fff001fed12 = t315;
    *(uint8_t*)0x7fff001fed11 = t316;
    *(uint64_t*)0x7fff001fed10 = v2875;

    // 0x1427808bc: movzx r15d, cl
    *(bytes<0>*)<sym> = t317;
    *(bytes<0>*)<sym> = t318;

    // 0x1427809b3: cmp r11, rcx
    *(bytes<0>*)<sym> = t319;

    // 0x1427809be: and eax, esi
    *(bytes<0>*)<sym> = t320;

    // 0x1427809c0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t321;
    *(uint8_t*)0x7fff001fee16 = t322;
    *(uint8_t*)0x7fff001fee15 = t323;
    *(uint8_t*)0x7fff001fee14 = t324;
    *(uint8_t*)0x7fff001fee13 = t325;
    *(uint8_t*)0x7fff001fee12 = t326;
    *(uint8_t*)0x7fff001fee11 = t327;
    *(uint64_t*)0x7fff001fee10 = v3178;

    // 0x1427809d5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9d84add89889bdd;

    // 0x1427809e7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9d84add89889bde;

    // 0x1427809ed: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3231;

    // 0x142780a0f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xe3;
    *(uint8_t*)0x7fff001feda6 = 0xe1;
    *(uint8_t*)0x7fff001feda5 = 0x78;
    *(uint8_t*)0x7fff001feda4 = 0xf7;
    *(uint8_t*)0x7fff001feda3 = 0x4d;
    *(uint8_t*)0x7fff001feda2 = 0x5b;
    *(uint8_t*)0x7fff001feda1 = 0x8e;
    *(uint64_t*)0x7fff001feda0 = v3278;

    // 0x142780a1b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t328;
    *(uint8_t*)0x7fff001fed4e = t329;
    *(uint8_t*)0x7fff001fed4d = t330;
    *(uint8_t*)0x7fff001fed4c = t331;
    *(uint8_t*)0x7fff001fed4b = t332;
    *(uint8_t*)0x7fff001fed4a = t333;
    *(uint8_t*)0x7fff001fed49 = t334;
    *(uint64_t*)0x7fff001fed48 = v3291;

    // 0x142780a27: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3304;

    // 0x142780a3e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3319;

    // 0x142780a4d: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t335;
    *(uint8_t*)0x7fff001fed46 = t336;
    *(uint8_t*)0x7fff001fed45 = t337;
    *(uint8_t*)0x7fff001fed44 = t338;
    *(uint8_t*)0x7fff001fed43 = t339;
    *(uint8_t*)0x7fff001fed42 = t340;
    *(uint8_t*)0x7fff001fed41 = t341;
    *(uint64_t*)0x7fff001fed40 = v3332;

    // 0x142780a5c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3345;

    // 0x142780a68: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3358;

    // 0x142780a77: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t342;
    *(uint8_t*)0x7fff001fed9e = t343;
    *(uint8_t*)0x7fff001fed9d = t344;
    *(uint8_t*)0x7fff001fed9c = t345;
    *(uint8_t*)0x7fff001fed9b = t346;
    *(uint8_t*)0x7fff001fed9a = t347;
    *(uint8_t*)0x7fff001fed99 = t348;
    *(uint64_t*)0x7fff001fed98 = v3371;

    // 0x142780a86: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t349;
    *(uint8_t*)0x7fff001fed2e = t350;
    *(uint8_t*)0x7fff001fed2d = t351;
    *(uint8_t*)0x7fff001fed2c = t352;
    *(uint8_t*)0x7fff001fed2b = t353;
    *(uint8_t*)0x7fff001fed2a = t354;
    *(uint8_t*)0x7fff001fed29 = t355;
    *(uint64_t*)0x7fff001fed28 = v3384;

    // 0x142780a95: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x8e;
    *(uint8_t*)0x7fff001fed1e = 0x3d;
    *(uint8_t*)0x7fff001fed1d = 0x5f;
    *(uint8_t*)0x7fff001fed1c = 0xe3;
    *(uint8_t*)0x7fff001fed1b = 0xa6;
    *(uint8_t*)0x7fff001fed1a = 0x1e;
    *(uint8_t*)0x7fff001fed19 = 0xd4;
    *(uint64_t*)0x7fff001fed18 = v3397;

    // 0x142780aa4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x7e;
    *(uint8_t*)0x7fff001fedb6 = 0x5;
    *(uint8_t*)0x7fff001fedb5 = 0x51;
    *(uint8_t*)0x7fff001fedb4 = 0x57;
    *(uint8_t*)0x7fff001fedb3 = 0x70;
    *(uint8_t*)0x7fff001fedb2 = 0x61;
    *(uint8_t*)0x7fff001fedb1 = 0xb1;
    *(uint64_t*)0x7fff001fedb0 = v3410;

    // 0x142780aac: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3423;

    // 0x142780ae2: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x989da2ca0a6923cc;

    // 0x142780b1c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t356;
    *(uint8_t*)0x7fff001fed56 = t357;
    *(uint8_t*)0x7fff001fed55 = t358;
    *(uint8_t*)0x7fff001fed54 = t359;
    *(uint8_t*)0x7fff001fed53 = t360;
    *(uint8_t*)0x7fff001fed52 = t361;
    *(uint8_t*)0x7fff001fed51 = t362;
    *(uint64_t*)0x7fff001fed50 = v3544;

    // 0x142780b23: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x142780b34: mov qword ptr [r12 + r8], rax
    *(uint8_t*)0x7fff001ff02f = t356;
    *(uint8_t*)0x7fff001ff02e = t357;
    *(uint8_t*)0x7fff001ff02d = t358;
    *(uint8_t*)0x7fff001ff02c = t359;
    *(uint8_t*)0x7fff001ff02b = t360;
    *(uint8_t*)0x7fff001ff02a = t361;
    *(uint8_t*)0x7fff001ff029 = t362;
    *(uint64_t*)0x7fff001ff028 = v3544;

    // 0x142780b63: mov dword ptr [r14 + rbx], r8d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x142780bce: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3499;

    // 0x142780bd6: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3774;

    // 0x142780c07: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x74;
    *(uint8_t*)0x7fff001fedd6 = 0xcf;
    *(uint8_t*)0x7fff001fedd5 = 0x8b;
    *(uint8_t*)0x7fff001fedd4 = 0xc3;
    *(uint8_t*)0x7fff001fedd3 = 0x20;
    *(uint8_t*)0x7fff001fedd2 = 0x30;
    *(uint8_t*)0x7fff001fedd1 = 0xbc;
    *(uint64_t*)0x7fff001fedd0 = v3202;

    // 0x142780c32: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v3894;

    // 0x142780ca0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4014;

    // 0x142780d07: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4146;

    // 0x142780d0e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t370;
    *(uint8_t*)0x7fff001fedde = t371;
    *(uint8_t*)0x7fff001feddd = t372;
    *(uint8_t*)0x7fff001feddc = t373;
    *(uint8_t*)0x7fff001feddb = t374;
    *(uint8_t*)0x7fff001fedda = t375;
    *(uint8_t*)0x7fff001fedd9 = t376;
    *(uint64_t*)0x7fff001fedd8 = v4161;

    // 0x142780d34: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4212;

    // 0x142780d79: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4299;

    // 0x142780dc2: cmp r13, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x142780dc8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4403;

    // 0x142780dd4: and eax, r9d
    *(bytes<0>*)<sym> = t378;

    // 0x142780dd7: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t379;
    *(uint8_t*)0x7fff001fedae = t380;
    *(uint8_t*)0x7fff001fedad = t381;
    *(uint8_t*)0x7fff001fedac = t382;
    *(uint8_t*)0x7fff001fedab = t383;
    *(uint8_t*)0x7fff001fedaa = t384;
    *(uint8_t*)0x7fff001feda9 = t385;
    *(uint64_t*)0x7fff001feda8 = v4421;

    // 0x142780eda: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4722;

    // 0x142780f3a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x11d341cfc0429c75;

    // 0x142780f6e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4891;

    // 0x142780fc0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t386;
    *(uint8_t*)0x7fff001fed7e = t387;
    *(uint8_t*)0x7fff001fed7d = t388;
    *(uint8_t*)0x7fff001fed7c = t389;
    *(uint8_t*)0x7fff001fed7b = t390;
    *(uint8_t*)0x7fff001fed7a = t391;
    *(uint8_t*)0x7fff001fed79 = t392;
    *(uint64_t*)0x7fff001fed78 = v5001;

    // 0x142780fc7: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t393;
    *(uint8_t*)0x7fff001fed86 = t394;
    *(uint8_t*)0x7fff001fed85 = t395;
    *(uint8_t*)0x7fff001fed84 = t396;
    *(uint8_t*)0x7fff001fed83 = t397;
    *(uint8_t*)0x7fff001fed82 = t398;
    *(uint8_t*)0x7fff001fed81 = t399;
    *(uint64_t*)0x7fff001fed80 = v4754;

    // 0x14278106e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5201;

    // 0x142781079: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5214;

    // 0x1427810c3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x413dbf93d632e1b;

    // 0x1427810d4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5319;

    // 0x142781196: cmp r12, rax
    *(bytes<0>*)<sym> = 0x445eab941c7f85b0;

    // 0x1427811db: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe298d5cdb962e6b4;

    // 0x142781212: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5699;

    // 0x14278122c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6653026aec96dd1b;

    // 0x142781263: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x1a;
    *(uint8_t*)0x7fff001fedfe = 0x31;
    *(uint8_t*)0x7fff001fedfd = 0x2;
    *(uint8_t*)0x7fff001fedfc = 0x5c;
    *(uint8_t*)0x7fff001fedfb = 0x2e;
    *(uint8_t*)0x7fff001fedfa = 0x82;
    *(uint8_t*)0x7fff001fedf9 = 0x36;
    *(uint64_t*)0x7fff001fedf8 = v5814;

    // 0x1427812bc: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5796;

    // 0x1427812c3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t400;
    *(uint8_t*)0x7fff001fee26 = t401;
    *(uint8_t*)0x7fff001fee25 = t402;
    *(uint8_t*)0x7fff001fee24 = t403;
    *(uint8_t*)0x7fff001fee23 = t404;
    *(uint8_t*)0x7fff001fee22 = t405;
    *(uint8_t*)0x7fff001fee21 = t406;
    *(uint64_t*)0x7fff001fee20 = v5947;

    // 0x142781303: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t407;
    *(uint8_t*)0x7fff001fee06 = t408;
    *(uint8_t*)0x7fff001fee05 = t409;
    *(uint8_t*)0x7fff001fee04 = t410;
    *(uint8_t*)0x7fff001fee03 = t411;
    *(uint8_t*)0x7fff001fee02 = t412;
    *(uint8_t*)0x7fff001fee01 = t413;
    *(uint64_t*)0x7fff001fee00 = v6009;

    // 0x14278132c: cmp rcx, rsi
    *(bytes<0>*)<sym> = v6037;

    // 0x142781336: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14278138c: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t414;
    *(uint8_t*)0x7fff001fee2e = t415;
    *(uint8_t*)0x7fff001fee2d = t416;
    *(uint8_t*)0x7fff001fee2c = t417;
    *(uint8_t*)0x7fff001fee2b = t418;
    *(uint8_t*)0x7fff001fee2a = t419;
    *(uint8_t*)0x7fff001fee29 = t420;
    *(uint64_t*)0x7fff001fee28 = v6181;

    // 0x1427813c3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6252;

    // 0x1427813ea: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t421;
    *(uint8_t*)0x7fff001fedde = t422;
    *(uint8_t*)0x7fff001feddd = t423;
    *(uint8_t*)0x7fff001feddc = t424;
    *(uint8_t*)0x7fff001feddb = t425;
    *(uint8_t*)0x7fff001fedda = t426;
    *(uint8_t*)0x7fff001fedd9 = t427;
    *(uint64_t*)0x7fff001fedd8 = v6285;

    // 0x142781409: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t428;
    *(uint8_t*)0x7fff001fede6 = t429;
    *(uint8_t*)0x7fff001fede5 = t430;
    *(uint8_t*)0x7fff001fede4 = t431;
    *(uint8_t*)0x7fff001fede3 = t432;
    *(uint8_t*)0x7fff001fede2 = t433;
    *(uint8_t*)0x7fff001fede1 = t434;
    *(uint64_t*)0x7fff001fede0 = v6320;

    // 0x142781425: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6355;

    // 0x14278147f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t435;
    *(uint8_t*)0x7fff001fedce = t436;
    *(uint8_t*)0x7fff001fedcd = t437;
    *(uint8_t*)0x7fff001fedcc = t438;
    *(uint8_t*)0x7fff001fedcb = t439;
    *(uint8_t*)0x7fff001fedca = t440;
    *(uint8_t*)0x7fff001fedc9 = t441;
    *(uint64_t*)0x7fff001fedc8 = v6477;

    // 0x1427814e6: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v6615;

    // 0x1427814ea: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v6605;

    // 0x14278154a: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v6717;

    // 0x1427815aa: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t463;
    *(uint8_t*)0x7fff001fef2e = t464;
    *(uint8_t*)0x7fff001fef2d = t465;
    *(uint8_t*)0x7fff001fef2c = t466;
    *(uint8_t*)0x7fff001fef2b = t467;
    *(uint8_t*)0x7fff001fef2a = t468;
    *(uint8_t*)0x7fff001fef29 = t469;
    *(uint64_t*)0x7fff001fef28 = v6814;

    // 0x142781622: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t470;
    *(uint8_t*)0x7fff001fef36 = t471;
    *(uint8_t*)0x7fff001fef35 = t472;
    *(uint8_t*)0x7fff001fef34 = t473;
    *(uint8_t*)0x7fff001fef33 = t474;
    *(uint8_t*)0x7fff001fef32 = t475;
    *(uint8_t*)0x7fff001fef31 = t476;
    *(uint64_t*)0x7fff001fef30 = v6949;

    // 0x14278164d: mov qword ptr [r12 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6984;

    // 0x142781679: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t477;
    *(uint8_t*)0x7fff001fef9e = t478;
    *(uint8_t*)0x7fff001fef9d = t479;
    *(uint8_t*)0x7fff001fef9c = t480;
    *(uint8_t*)0x7fff001fef9b = t481;
    *(uint8_t*)0x7fff001fef9a = t482;
    *(uint8_t*)0x7fff001fef99 = t483;
    *(uint64_t*)0x7fff001fef98 = v7015;

    // 0x1427816b7: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
    *(uint64_t*)0x7fff001fefb0 = v7096;

    // 0x142781705: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t491;
    *(uint8_t*)0x7fff001fefde = t492;
    *(uint8_t*)0x7fff001fefdd = t493;
    *(uint8_t*)0x7fff001fefdc = t494;
    *(uint8_t*)0x7fff001fefdb = t495;
    *(uint8_t*)0x7fff001fefda = t496;
    *(uint8_t*)0x7fff001fefd9 = t497;
    *(uint64_t*)0x7fff001fefd8 = v7189;

    // 0x142781717: sub eax, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x14278171d: add eax, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x14278171f: mov dword ptr [r12 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = t500;
    *(uint8_t*)0x7fff001fefe2 = t501;
    *(uint8_t*)0x7fff001fefe1 = t502;
    *(uint32_t*)0x7fff001fefe0 = v7227;

    // 0x142781754: mov dword ptr [r12 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x3c;
    *(uint8_t*)0x7fff001fefe5 = 0x19;
    *(uint8_t*)0x7fff001fefe4 = 0x18;
    *(uint32_t*)0x7fff001fefe4 = 0x403c1918;

    // 0x14278177b: mov dword ptr [r12 + 0x1a8], edx
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x142781787: mov dword ptr [r12 + 0x1ac], eax
    *(uint8_t*)0x7fff001fefef = 0x6a;
    *(uint8_t*)0x7fff001fefee = 0x91;
    *(uint8_t*)0x7fff001fefed = 0xdb;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint32_t*)0x7fff001fefec = 0x6a91db01;

    // 0x1403df327: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x1403df32c;

    // 0x1403df334: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x1403df338;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x20 = t503;
    *(uint8_t*)0x20 = t503;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x20 = t504;
    *(uint8_t*)0x20 = t504;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x20 = t505;
    *(uint8_t*)0x20 = t505;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x20 = t506;
    *(uint8_t*)0x20 = t506;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x20 = t507;
    *(uint8_t*)0x20 = t507;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x20 = t508;
    *(uint8_t*)0x20 = t508;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x20 = t509;
    *(uint8_t*)0x20 = t509;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x20 = t510;
    *(uint8_t*)0x20 = t510;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x20 = t511;
    *(uint8_t*)0x20 = t511;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x20 = t512;
    *(uint8_t*)0x20 = t512;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x20 = t513;
    *(uint8_t*)0x20 = t513;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x20 = t514;
    *(uint8_t*)0x20 = t514;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x20 = t515;
    *(uint8_t*)0x20 = t515;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x20 = t516;
    *(uint8_t*)0x20 = t516;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x20 = t517;
    *(uint8_t*)0x20 = t517;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x20 = t518;
    *(uint8_t*)0x20 = t518;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x20 = t519;
    *(uint8_t*)0x20 = t519;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x20 = t520;
    *(uint8_t*)0x20 = t520;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x20 = t521;
    *(uint8_t*)0x20 = t521;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x20 = t522;
    *(uint8_t*)0x20 = t522;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x20 = t523;
    *(uint8_t*)0x20 = t523;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x20 = t524;
    *(uint8_t*)0x20 = t524;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x20 = t525;
    *(uint8_t*)0x20 = t525;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x20 = t526;
    *(uint8_t*)0x20 = t526;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x20 = t527;
    *(uint8_t*)0x20 = t527;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x20 = t528;
    *(uint8_t*)0x20 = t528;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x20 = t529;
    *(uint8_t*)0x20 = t529;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x20 = t530;
    *(uint8_t*)0x20 = t530;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x20 = t531;
    *(uint8_t*)0x20 = t531;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x20 = t532;
    *(uint8_t*)0x20 = t532;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x20 = t533;
    *(uint8_t*)0x20 = t533;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x20 = t534;
    *(uint8_t*)0x20 = t534;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x20 = t535;
    *(uint8_t*)0x20 = t535;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x20 = t536;
    *(uint8_t*)0x20 = t536;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x20 = t537;
    *(uint8_t*)0x20 = t537;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x20 = t538;
    *(uint8_t*)0x20 = t538;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x20 = t539;
    *(uint8_t*)0x20 = t539;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x20 = t540;
    *(uint8_t*)0x20 = t540;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x20 = t541;
    *(uint8_t*)0x20 = t541;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x20 = t542;
    *(uint8_t*)0x20 = t542;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x20 = t543;
    *(uint8_t*)0x20 = t543;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x20 = t544;
    *(uint8_t*)0x20 = t544;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x20 = t545;
    *(uint8_t*)0x20 = t545;
```
