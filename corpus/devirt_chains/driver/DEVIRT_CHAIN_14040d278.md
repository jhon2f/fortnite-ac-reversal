# Devirtualized pseudocode — chain driver_14040d278

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040d278` |
| seed | `0xa551bae95af12a85` |
| insns_emulated | `3876` |
| expected_insns | `1232` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbf64aef43f9f4f8a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1152 |
| raw mem_writes | 6505 |
| stmts after lifting | 2577 |
| constant-only writes before fold | 1387 |
| constant-only writes after fold  | 1387 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 780 |
| CSE duplicate RHS avoided | 90 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0xbf64aef43f9f3b5e
   rcx = 0x0
   rdx = 0x7fff001ff570
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbf64aef43f9f4f8c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2930)
    t2 = zext<?>(v2936)
    t3 = (v2941 ^ v2939)
    t4 = (v2945 * v2939)
    t5 = (v2956 >> 0x3c)
    t6 = (v2982 >> 0x18)
    t7 = zext<?>(v2993)
    t8 = (v2986 >> (zext<64>(extract<7:0>(v2958)) & 0x3f))
    t9 = (v2996 ^ v2952)
   t10 = (v3030 * v2939)
   t11 = (v3043 ^ v3041)
   t12 = (v3045 * v3041)
   t13 = (v3056 >> 0x3c)
   t14 = (v3065 >> 0x18)
   t15 = zext<?>(v3076)
   t16 = (v3069 >> (zext<64>(extract<7:0>(v3058)) & 0x3f))
   t17 = (v3079 ^ v3052)
   t18 = (v3086 * v3041)
   t19 = (v3093 ^ v3037)
   t20 = (v3104 ^ v3097)
   t21 = (v3126 ^ v3124)
   t22 = (v3141 * v3124)
   t23 = (v3152 >> 0x3c)
   t24 = (v3161 >> 0x18)
   t25 = zext<?>(v3174)
   t26 = (v3167 >> (zext<64>(extract<7:0>(v3154)) & 0x3f))
   t27 = (v3177 ^ v3148)
   t28 = (v3184 * v3124)
   t29 = (v3191 ^ v3037)
   t30 = (v3213 ^ v3195)
   t31 = (v3235 ^ v3233)
   t32 = (v3237 * v3233)
   t33 = (v3248 >> 0x3c)
   t34 = (v3257 >> 0x18)
   t35 = zext<?>(v3268)
   t36 = (v3261 >> (zext<64>(extract<7:0>(v3250)) & 0x3f))
   t37 = (v3271 ^ v3244)
   t38 = (v3278 * v3233)
   t39 = (v3285 ^ v3037)
   t40 = (v3296 ^ v3289)
   t41 = concat(0x0, ((v3310 == 1) ? 0x1 : 0x0))
   t42 = (v3748 ^ v3746)
   t43 = (v3752 * v3746)
   t44 = (v3763 >> 0x3c)
   t45 = (v3789 >> 0x20)
   t46 = zext<?>(v3800)
   t47 = (v3793 >> (zext<64>(extract<7:0>(v3765)) & 0x3f))
   t48 = (v3803 ^ v3759)
   t49 = (v3810 * v3746)
   t50 = (v3823 ^ v3821)
   t51 = (v3827 * v3821)
   t52 = (v3838 >> 0x3c)
   t53 = (v3847 >> 0x20)
   t54 = zext<?>(v3858)
   t55 = (v3851 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t56 = (v3861 ^ v3834)
   t57 = (v3868 * v3821)
   t58 = (v3875 ^ v3817)
   t59 = (v3886 ^ v3879)
   t60 = (v3897 ^ v3895)
   t61 = (v3912 * v3895)
   t62 = (v3923 >> 0x3c)
   t63 = (v3932 >> 0x20)
   t64 = zext<?>(v3947)
   t65 = (v3940 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t66 = (v3950 ^ v3919)
   t67 = (v3957 * v3895)
   t68 = (v3964 ^ v3817)
   t69 = (v3986 ^ v3968)
   t70 = (v3988 | v3888)
   t71 = concat(0xad4b4da718edaa, ((v4026 == 1) ? 0x1 : 0x0))
   t72 = (v4032 ^ v4030)
   t73 = (v4034 * v4030)
   t74 = (v4045 >> 0x3c)
   t75 = (v4054 >> 0x20)
   t76 = zext<?>(v4065)
   t77 = (v4058 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t78 = (v4068 ^ v4041)
   t79 = (v4075 * v4030)
   t80 = concat(0x0, (0x1 & ((v4026 == 1) ? 0x1 : 0x0)))
   t81 = (v4082 ^ v3817)
   t82 = concat(0x0, ((v4117 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4196)
   t84 = zext<?>(v4199)
   t85 = (v4568 | v3106)
   t86 = concat(0x0, ((v4600 == 0) ? 0x1 : 0x0))
   t87 = zext<?>(v4612)
   t88 = (v4008 | v4200)
   t89 = (v4656 * v4649)
   t90 = (v4673 + v4658)
   t91 = (v4683 * v4649)
   t92 = (v4689 + v4685)
   t93 = concat(0x0, ((v4993 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4999)
   t95 = (v4964 * v5000)
   t96 = (v5028 + v5036)
   t97 = (v5056 - v5048)
   t98 = (v5072 + v5064)
   t99 = (v5082 + v5048)
  t100 = (v5090 + v5098)
  t101 = zext<?>(v5197)
  t102 = zext<?>(v5260)
  t103 = zext<?>(v5268)
  t104 = zext<?>(v5276)
  t105 = zext<?>(v5321)
  t106 = zext<?>(v5331)
  t107 = zext<?>(v5412)
  t108 = zext<?>(v5420)
  t109 = zext<?>(v5435)
  t110 = zext<?>(v5443)
  t111 = zext<?>(v5469)
  t112 = zext<?>(v5479)
  t113 = zext<?>(v5635)
  t114 = zext<?>(v5659)
  t115 = zext<?>(v5667)
  t116 = zext<?>(v5677)
  t117 = zext<?>(v5685)
  t118 = zext<?>(v5722)
  t119 = concat(extract<63:8>(v5686), 0x0)
  t120 = concat(extract<63:8>(v5723), extract<7:0>(v5722))
  t121 = zext<?>(v5888)
  t122 = zext<?>(v5891)
  t123 = zext<?>(v5901)
  t124 = zext<?>(v5909)
  t125 = (v6380 * v5000)
  t126 = (v6468 + v6464)
  t127 = (v6484 + v6476)
  t128 = (v6509 - v6496)
  t129 = (v6525 + v6517)
  t130 = (v6448 + v6496)
  t131 = (v6544 - v6496)
  t132 = (v6552 + v6568)
  t133 = (v6560 - v6568)
  t134 = (v6599 + v6591)
  t135 = concat(extract<63:8>(v7231), 0x4e)
  t136 = zext<?>(v7349)
  t137 = (v7370 ^ v7368)
  t138 = (v7372 * v7368)
  t139 = (v7383 >> 0x3c)
  t140 = concat(extract<63:8>(v7379), 0xd8)
  t141 = (v7392 >> 0x18)
  t142 = zext<?>(v7405)
  t143 = (v7398 >> (zext<64>(extract<7:0>(v7385)) & 0x3f))
  t144 = (v7408 ^ v7394)
  t145 = (v7415 * v7368)
  t146 = (v7422 ^ v3037)
  t147 = (v7455 - v7447)
  t148 = (v7465 + v7457)
  t149 = (v7467 * v7350)
  t150 = (v7475 + v7447)
  t151 = (v7489 ^ v7487)
  t152 = (v7491 * v7487)
  t153 = (v7502 >> 0x3c)
  t154 = concat(extract<63:8>(v7457), 0x20)
  t155 = (v7511 >> 0x20)
  t156 = zext<?>(v7522)
  t157 = (v7515 >> (zext<64>(extract<7:0>(v7504)) & 0x3f))
  t158 = (v7525 ^ v7498)
  t159 = (v7532 * v7487)
  t160 = (v7539 ^ v3817)
  t161 = (v7550 - v7479)
  t162 = (v7543 - v7479)
  t163 = (v7564 - v7560)
  t164 = (v7580 + v7572)
  t165 = concat(extract<63:8>(v7523), 0x54)
  t166 = (v7582 * v4200)
  t167 = (v7560 + v7701)
  t168 = (v7705 + v7479)
  t169 = (v7694 - v7479)
  t170 = (v7715 - v7560)
  t171 = (v7723 - v7701)
  t172 = (v7739 - v7707)
  t173 = (v7707 + v4731)
  t174 = (v7777 + v7769)
  t175 = zext<?>(v7806)
  t176 = zext<?>(v7820)
  t177 = zext<?>(v7823)
  t178 = zext<?>(v7924)
  t179 = zext<?>(v7951)
  t180 = zext<?>(v7959)
  t181 = (v7967 * v7960)
  t182 = (v7973 * v7960)
  t183 = (v7981 + v7975)
  t184 = (v8003 + v8029)
  t185 = (v8041 + v8011)
  t186 = (v8043 - v8029)
  t187 = (v8011 + v8059)
  t188 = (v8061 - v8029)
  t189 = (v8011 + v3825)
  t190 = (v8071 - v8029)
  t191 = (v8051 * v8087)
  t192 = (v8033 + v8089)
  t193 = (v8063 - v8089)
  t194 = (v8079 - v8089)
  t195 = (v8101 * v8117)
  t196 = (v8093 + v8119)
  t197 = (v8109 - v8119)
  t198 = (v8199 + v8191)
  t199 = (v8201 * v8087)
  t200 = (v8254 * v8087)
  t201 = (v8087 | v7340)
  t202 = (v8273 * v8275)
  t203 = (v8281 * v8277)
  t204 = (v8283 + v8275)
  t205 = zext<?>(v8295)
  t206 = (v8296 - v8275)
  t207 = (v8306 * v8277)
  t208 = (v8298 + v8308)
  t209 = (v8312 * v8117)
  t210 = (v8287 + v8320)
  t211 = (v8308 - v8320)
  t212 = (v8363 * v8365)
  t213 = (v8371 + v8367)
  t214 = (v8373 * v3825)
  t215 = (v8400 * v8266)
  t216 = (v8266 * v8414)
  t217 = (v8420 * v8416)
  t218 = (v8426 * v8416)
  t219 = (v8422 + v8414)
  t220 = (v8442 - v8432)
  t221 = (v8452 + v8444)
  t222 = (v8454 + v8428)
  t223 = (v8462 * v8117)
  t224 = (v8434 + v8470)
  t225 = (v8428 - v8470)
  t226 = (v8525 - v8412)
  t227 = (v8533 - v8412)
  t228 = (v8541 * v8117)
  t229 = (v8549 - v8565)
  t230 = (v8557 + v8565)
  t231 = (v8585 + v8577)
  t232 = (v8644 * v8365)
  t233 = (v8650 + v8646)
  t234 = (v8652 * v4783)
  t235 = (v8675 * v8365)
  t236 = (v8681 + v8677)
  t237 = (v8683 * v4796)
  t238 = (v8706 - v8708)
  t239 = (v8710 + v7863)
  t240 = (v8728 + v8726)
  t241 = (v8730 * v8117)
  t242 = (v8742 - v8708)
  t243 = (v8738 + v8708)
  t244 = (v8744 - v8738)
  t245 = (v8762 + v8754)
  t246 = (v8805 + v8209)
  t247 = (v8244 - v8262)
  t248 = (v8846 + v8838)
  t249 = (v8838 - v8856)
  t250 = (v8868 + v8860)
  t251 = (v8870 * v4200)
  t252 = (v8860 - v8878)
  t253 = (v8890 + v8882)
  t254 = (v8912 + v8904)
  t255 = (v8934 + v8262)
  t256 = (v8942 + v8856)
  t257 = (v8950 + v8878)
  t258 = (v8982 + v8974)
  t259 = (v8984 + v7932)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2050)
  t268 = extract<55:48>(v2050)
  t269 = extract<47:40>(v2050)
  t270 = extract<39:32>(v2050)
  t271 = extract<31:24>(v2050)
  t272 = extract<23:16>(v2050)
  t273 = extract<15:8>(v2050)
  t274 = extract<63:56>(v2054)
  t275 = extract<55:48>(v2054)
  t276 = extract<47:40>(v2054)
  t277 = extract<39:32>(v2054)
  t278 = extract<31:24>(v2054)
  t279 = extract<23:16>(v2054)
  t280 = extract<15:8>(v2054)
  t281 = extract<63:56>(v2058)
  t282 = extract<55:48>(v2058)
  t283 = extract<47:40>(v2058)
  t284 = extract<39:32>(v2058)
  t285 = extract<31:24>(v2058)
  t286 = extract<23:16>(v2058)
  t287 = extract<15:8>(v2058)
  t288 = extract<63:56>(v2056)
  t289 = extract<55:48>(v2056)
  t290 = extract<47:40>(v2056)
  t291 = extract<39:32>(v2056)
  t292 = extract<31:24>(v2056)
  t293 = extract<23:16>(v2056)
  t294 = extract<15:8>(v2056)
  t295 = extract<63:56>(v2051)
  t296 = extract<55:48>(v2051)
  t297 = extract<47:40>(v2051)
  t298 = extract<39:32>(v2051)
  t299 = extract<31:24>(v2051)
  t300 = extract<23:16>(v2051)
  t301 = extract<15:8>(v2051)
  t302 = extract<63:56>(v2053)
  t303 = extract<55:48>(v2053)
  t304 = extract<47:40>(v2053)
  t305 = extract<39:32>(v2053)
  t306 = extract<31:24>(v2053)
  t307 = extract<23:16>(v2053)
  t308 = extract<15:8>(v2053)
  t309 = extract<63:56>(v2055)
  t310 = extract<55:48>(v2055)
  t311 = extract<47:40>(v2055)
  t312 = extract<39:32>(v2055)
  t313 = extract<31:24>(v2055)
  t314 = extract<23:16>(v2055)
  t315 = extract<15:8>(v2055)
  t316 = extract<63:56>(v2057)
  t317 = extract<55:48>(v2057)
  t318 = extract<47:40>(v2057)
  t319 = extract<39:32>(v2057)
  t320 = extract<31:24>(v2057)
  t321 = extract<23:16>(v2057)
  t322 = extract<15:8>(v2057)
  t323 = extract<63:56>(v2403)
  t324 = extract<55:48>(v2403)
  t325 = extract<47:40>(v2403)
  t326 = extract<39:32>(v2403)
  t327 = extract<31:24>(v2403)
  t328 = extract<23:16>(v2403)
  t329 = extract<15:8>(v2403)
  t330 = extract<63:56>(v2059)
  t331 = extract<55:48>(v2059)
  t332 = extract<47:40>(v2059)
  t333 = extract<39:32>(v2059)
  t334 = extract<31:24>(v2059)
  t335 = extract<23:16>(v2059)
  t336 = extract<15:8>(v2059)
  t337 = extract<63:56>(v2049)
  t338 = extract<55:48>(v2049)
  t339 = extract<47:40>(v2049)
  t340 = extract<39:32>(v2049)
  t341 = extract<31:24>(v2049)
  t342 = extract<23:16>(v2049)
  t343 = extract<15:8>(v2049)
  t344 = extract<63:56>(v2792)
  t345 = extract<55:48>(v2792)
  t346 = extract<47:40>(v2792)
  t347 = extract<39:32>(v2792)
  t348 = extract<31:24>(v2792)
  t349 = extract<23:16>(v2792)
  t350 = extract<15:8>(v2792)
  t351 = (extract<31:0>(v2792) * 0x1c5deff5)
  t352 = extract<7:0>(v2930)
  t353 = zext<?>(v2935)
  t354 = extract<31:0>(v2958)
  t355 = extract<31:0>(v3058)
  t356 = extract<63:56>(v3106)
  t357 = extract<55:48>(v3106)
  t358 = extract<47:40>(v3106)
  t359 = extract<39:32>(v3106)
  t360 = extract<31:24>(v3106)
  t361 = extract<23:16>(v3106)
  t362 = extract<15:8>(v3106)
  t363 = extract<63:56>(v2943)
  t364 = extract<55:48>(v2943)
  t365 = extract<47:40>(v2943)
  t366 = extract<39:32>(v2943)
  t367 = extract<31:24>(v2936)
  t368 = extract<23:16>(v2936)
  t369 = extract<15:8>(v2936)
  t370 = extract<31:0>(v3154)
  t371 = extract<63:56>(v3037)
  t372 = extract<55:48>(v3037)
  t373 = extract<47:40>(v3037)
  t374 = extract<39:32>(v3037)
  t375 = extract<31:24>(v3037)
  t376 = extract<23:16>(v3037)
  t377 = extract<15:8>(v3037)
  t378 = extract<63:56>(v3215)
  t379 = extract<55:48>(v3215)
  t380 = extract<47:40>(v3215)
  t381 = extract<39:32>(v3215)
  t382 = extract<31:24>(v3215)
  t383 = extract<23:16>(v3215)
  t384 = extract<15:8>(v3215)
  t385 = extract<31:0>(v3250)
  t386 = extract<63:56>(v3305)
  t387 = extract<55:48>(v3305)
  t388 = extract<47:40>(v3305)
  t389 = extract<39:32>(v3305)
  t390 = extract<31:24>(v3305)
  t391 = extract<23:16>(v3305)
  t392 = extract<15:8>(v3305)
  t393 = extract<31:0>(v3765)
  t394 = extract<31:0>(v3840)
  t395 = extract<63:56>(v3825)
  t396 = extract<55:48>(v3825)
  t397 = extract<47:40>(v3825)
  t398 = extract<39:32>(v3825)
  t399 = extract<31:24>(v3825)
  t400 = extract<23:16>(v3825)
  t401 = extract<15:8>(v3825)
  t402 = extract<31:0>(v3925)
  t403 = extract<63:56>(v3817)
  t404 = extract<55:48>(v3817)
  t405 = extract<47:40>(v3817)
  t406 = extract<39:32>(v3817)
  t407 = extract<31:24>(v3817)
  t408 = extract<23:16>(v3817)
  t409 = extract<15:8>(v3817)
  t410 = extract<31:0>(v4047)
  t411 = (v4095 - v4102)
  t412 = (0x1 & ((v4026 == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v4195)
  t414 = (extract<31:0>(v4119) & v4196)
  t415 = extract<63:56>(v4200)
  t416 = extract<55:48>(v4200)
  t417 = extract<47:40>(v4200)
  t418 = extract<39:32>(v4200)
  t419 = extract<31:24>(v4199)
  t420 = extract<23:16>(v4199)
  t421 = extract<15:8>(v4199)
  t422 = extract<63:56>((v3305 | v4570))
  t423 = extract<55:48>((v3305 | v4570))
  t424 = extract<47:40>((v3305 | v4570))
  t425 = extract<39:32>((v3305 | v4570))
  t426 = extract<31:24>((v3305 | v4570))
  t427 = extract<23:16>((v3305 | v4570))
  t428 = extract<15:8>((v3305 | v4570))
  t429 = (v3305 | v4570)
  t430 = ((v4600 == 0) ? 0x1 : 0x0)
  t431 = zext<?>(v4611)
  t432 = extract<63:56>(v4622)
  t433 = extract<55:48>(v4622)
  t434 = extract<47:40>(v4622)
  t435 = extract<39:32>(v4622)
  t436 = extract<31:24>(v4622)
  t437 = extract<23:16>(v4622)
  t438 = extract<15:8>(v4622)
  t439 = extract<63:56>(v4649)
  t440 = extract<55:48>(v4649)
  t441 = extract<47:40>(v4649)
  t442 = extract<39:32>(v4649)
  t443 = extract<31:24>(v4649)
  t444 = extract<23:16>(v4649)
  t445 = extract<15:8>(v4649)
  t446 = extract<63:56>(v4744)
  t447 = extract<55:48>(v4744)
  t448 = extract<47:40>(v4744)
  t449 = extract<39:32>(v4744)
  t450 = extract<31:24>(v4744)
  t451 = extract<23:16>(v4744)
  t452 = extract<15:8>(v4744)
  t453 = extract<63:56>(v4770)
  t454 = extract<55:48>(v4770)
  t455 = extract<47:40>(v4770)
  t456 = extract<39:32>(v4770)
  t457 = extract<31:24>(v4770)
  t458 = extract<23:16>(v4770)
  t459 = extract<15:8>(v4770)
  t460 = extract<63:56>(v4783)
  t461 = extract<55:48>(v4783)
  t462 = extract<47:40>(v4783)
  t463 = extract<39:32>(v4783)
  t464 = extract<31:24>(v4783)
  t465 = extract<23:16>(v4783)
  t466 = extract<15:8>(v4783)
  t467 = extract<63:56>(v4796)
  t468 = extract<55:48>(v4796)
  t469 = extract<47:40>(v4796)
  t470 = extract<39:32>(v4796)
  t471 = extract<31:24>(v4796)
  t472 = extract<23:16>(v4796)
  t473 = extract<15:8>(v4796)
  t474 = extract<63:56>(v4809)
  t475 = extract<55:48>(v4809)
  t476 = extract<47:40>(v4809)
  t477 = extract<39:32>(v4809)
  t478 = extract<31:24>(v4809)
  t479 = extract<23:16>(v4809)
  t480 = extract<15:8>(v4809)
  t481 = (extract<31:0>(v4997) & extract<31:0>(v4995))
  t482 = extract<63:56>(v5000)
  t483 = extract<55:48>(v5000)
  t484 = extract<47:40>(v5000)
  t485 = extract<39:32>(v5000)
  t486 = extract<31:24>(v4999)
  t487 = extract<23:16>(v4999)
  t488 = extract<15:8>(v4999)
  t489 = (extract<31:0>(v4744) * 0x4c67a933)
  t490 = (v5197 & 0x3ff)
  t491 = extract<63:56>(v5198)
  t492 = extract<55:48>(v5198)
  t493 = extract<47:40>(v5198)
  t494 = extract<39:32>(v5198)
  t495 = extract<31:24>(v5197)
  t496 = extract<23:16>(v5197)
  t497 = extract<15:8>(v5197)
  t498 = (v5197 >> 0xa)
  t499 = (v5321 & 0x3ff)
  t500 = (v5321 << 0xa)
  t501 = (v5412 | v5276)
  t502 = extract<31:24>(v5420)
  t503 = extract<23:16>(v5420)
  t504 = extract<15:8>(v5420)
  t505 = (v5197 >> 0x14)
  t506 = (v5469 & 0x3ff)
  t507 = (0x3ff & v5469)
  t508 = (v5469 << 0x14)
  t509 = (v5420 & 0xfffff)
  t510 = (v5677 | v5667)
  t511 = extract<31:24>(v5685)
  t512 = extract<23:16>(v5685)
  t513 = extract<15:8>(v5685)
  t514 = (v5197 >> 0x1e)
  t515 = extract<7:0>(v5722)
  t516 = zext<?>(v5887)
  t517 = (v5888 << 0x1e)
  t518 = (v5685 & 0x3fffffff)
  t519 = (v5901 | v5891)
  t520 = extract<31:24>(v5909)
  t521 = extract<23:16>(v5909)
  t522 = extract<15:8>(v5909)
  t523 = extract<63:56>(v6572)
  t524 = extract<55:48>(v6572)
  t525 = extract<47:40>(v6572)
  t526 = extract<39:32>(v6572)
  t527 = extract<31:24>(v6572)
  t528 = extract<23:16>(v6572)
  t529 = extract<15:8>(v6572)
  t530 = (v4999 & 0x1)
  t531 = extract<63:56>(v7350)
  t532 = extract<55:48>(v7350)
  t533 = extract<47:40>(v7350)
  t534 = extract<39:32>(v7350)
  t535 = extract<31:24>(v7349)
  t536 = extract<23:16>(v7349)
  t537 = extract<15:8>(v7349)
  t538 = extract<31:0>(v7385)
  t539 = extract<31:0>(v7504)
  t540 = (0x2cf6302b * v5197)
  t541 = extract<31:0>((v7813 + v7807))
  t542 = (v7820 + 0x1562190d)
  t543 = (v7823 << 0x16)
  t544 = extract<63:56>(v7932)
  t545 = extract<55:48>(v7932)
  t546 = extract<47:40>(v7932)
  t547 = extract<39:32>(v7932)
  t548 = extract<31:24>(v7932)
  t549 = extract<23:16>(v7932)
  t550 = extract<15:8>(v7932)
  t551 = (v7823 >> 0x1c)
  t552 = (v7924 | v7951)
  t553 = extract<63:56>(v8145)
  t554 = extract<55:48>(v8145)
  t555 = extract<47:40>(v8145)
  t556 = extract<39:32>(v8145)
  t557 = extract<31:24>(v8145)
  t558 = extract<23:16>(v8145)
  t559 = extract<15:8>(v8145)
  t560 = extract<63:56>(v8209)
  t561 = extract<55:48>(v8209)
  t562 = extract<47:40>(v8209)
  t563 = extract<39:32>(v8209)
  t564 = extract<31:24>(v8209)
  t565 = extract<23:16>(v8209)
  t566 = extract<15:8>(v8209)
  t567 = extract<31:0>(v4796)
  t568 = extract<63:56>(v8344)
  t569 = extract<55:48>(v8344)
  t570 = extract<47:40>(v8344)
  t571 = extract<39:32>(v8344)
  t572 = extract<31:24>(v8344)
  t573 = extract<23:16>(v8344)
  t574 = extract<15:8>(v8344)
  t575 = extract<63:56>(v8381)
  t576 = extract<55:48>(v8381)
  t577 = extract<47:40>(v8381)
  t578 = extract<39:32>(v8381)
  t579 = extract<31:24>(v8381)
  t580 = extract<23:16>(v8381)
  t581 = extract<15:8>(v8381)
  t582 = extract<63:56>(v8496)
  t583 = extract<55:48>(v8496)
  t584 = extract<47:40>(v8496)
  t585 = extract<39:32>(v8496)
  t586 = extract<31:24>(v8496)
  t587 = extract<23:16>(v8496)
  t588 = extract<15:8>(v8496)
  t589 = extract<63:56>(v8599)
  t590 = extract<55:48>(v8599)
  t591 = extract<47:40>(v8599)
  t592 = extract<39:32>(v8599)
  t593 = extract<31:24>(v8599)
  t594 = extract<23:16>(v8599)
  t595 = extract<15:8>(v8599)
  t596 = extract<63:56>(v8660)
  t597 = extract<55:48>(v8660)
  t598 = extract<47:40>(v8660)
  t599 = extract<39:32>(v8660)
  t600 = extract<31:24>(v8660)
  t601 = extract<23:16>(v8660)
  t602 = extract<15:8>(v8660)
  t603 = extract<63:56>(v8691)
  t604 = extract<55:48>(v8691)
  t605 = extract<47:40>(v8691)
  t606 = extract<39:32>(v8691)
  t607 = extract<31:24>(v8691)
  t608 = extract<23:16>(v8691)
  t609 = extract<15:8>(v8691)
  t610 = extract<63:56>(v8776)
  t611 = extract<55:48>(v8776)
  t612 = extract<47:40>(v8776)
  t613 = extract<39:32>(v8776)
  t614 = extract<31:24>(v8776)
  t615 = extract<23:16>(v8776)
  t616 = extract<15:8>(v8776)
  t617 = extract<63:56>(v8813)
  t618 = extract<55:48>(v8813)
  t619 = extract<47:40>(v8813)
  t620 = extract<39:32>(v8813)
  t621 = extract<31:24>(v8813)
  t622 = extract<23:16>(v8813)
  t623 = extract<15:8>(v8813)
  t624 = extract<7:0>(v9060)
  t625 = (0x2 * extract<7:0>(v9060))
  t626 = (0x3 * extract<7:0>(v9060))
  t627 = (0x4 * extract<7:0>(v9060))
  t628 = (0x5 * extract<7:0>(v9060))
  t629 = (0x6 * extract<7:0>(v9060))
  t630 = (0x7 * extract<7:0>(v9060))
  t631 = (0x8 * extract<7:0>(v9060))
  t632 = (0x9 * extract<7:0>(v9060))
  t633 = (0xa * extract<7:0>(v9060))
  t634 = (0xb * extract<7:0>(v9060))
  t635 = (0xc * extract<7:0>(v9060))
  t636 = (0xd * extract<7:0>(v9060))
  t637 = (0xe * extract<7:0>(v9060))
  t638 = (0xf * extract<7:0>(v9060))
  t639 = (0x10 * extract<7:0>(v9060))
  t640 = (0x11 * extract<7:0>(v9060))
  t641 = (0x12 * extract<7:0>(v9060))
  t642 = (0x13 * extract<7:0>(v9060))
  t643 = (0x14 * extract<7:0>(v9060))
  t644 = (0x15 * extract<7:0>(v9060))
  t645 = (0x16 * extract<7:0>(v9060))
  t646 = (0x17 * extract<7:0>(v9060))
  t647 = (0x18 * extract<7:0>(v9060))
  t648 = (0x19 * extract<7:0>(v9060))
  t649 = (0x1a * extract<7:0>(v9060))
  t650 = (0x1b * extract<7:0>(v9060))
  t651 = (0x1c * extract<7:0>(v9060))
  t652 = (0x1d * extract<7:0>(v9060))
  t653 = (0x1e * extract<7:0>(v9060))
  t654 = (0x1f * extract<7:0>(v9060))
  t655 = (0x20 * extract<7:0>(v9060))
  t656 = (0x21 * extract<7:0>(v9060))
  t657 = (0x22 * extract<7:0>(v9060))
  t658 = (0x23 * extract<7:0>(v9060))
  t659 = (0x24 * extract<7:0>(v9060))
  t660 = (0x25 * extract<7:0>(v9060))
  t661 = (0x26 * extract<7:0>(v9060))
  t662 = (0x27 * extract<7:0>(v9060))
  t663 = (0x28 * extract<7:0>(v9060))
  t664 = (0x29 * extract<7:0>(v9060))
  t665 = (0x2a * extract<7:0>(v9060))
  t666 = (0x2b * extract<7:0>(v9060))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d40ab6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425733ad: mov rbp, rsp
    rbp = v2770;

    // 0x1425733b7: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1425733c3: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1425733cb: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14257341f: mov rax, rdx
    rax = v2876;

    // 0x142573432: imul r8, rsi
    r8 = v2918;

    // 0x142573436: imul eax, ecx, 0x1c5deff5
    rax = t1;

    // 0x14257343c: movzx eax, al
    rax = t2;

    // 0x142573449: mov r10, rax
    r10 = v2937;

    // 0x14257344c: mov r11, rax
    r11 = v2937;

    // 0x14257344f: xor r10, r9
    r10 = t3;

    // 0x142573452: imul r10, r9
    r10 = t4;

    // 0x142573456: mov rax, r10
    rax = v2952;

    // 0x142573459: shr rax, 0x3c
    rax = t5;

    // 0x142573466: mov rdx, r10
    rdx = v2952;

    // 0x14257346b: shr rdx, cl
    rdx = t6;

    // 0x14257346e: mov ecx, eax
    rcx = t7;

    // 0x142573470: shr rdx, cl
    rdx = t8;

    // 0x14257347d: xor rdx, r10
    rdx = t9;

    // 0x142573480: imul rdx, r9
    rdx = t10;

    // 0x14257348e: mov r9, r11
    r9 = v2943;

    // 0x142573491: xor r9, r8
    r9 = t11;

    // 0x142573494: imul r9, r8
    r9 = t12;

    // 0x142573498: mov rax, r9
    rax = v3052;

    // 0x14257349b: shr rax, 0x3c
    rax = t13;

    // 0x14257349f: mov r10, r9
    r10 = v3052;

    // 0x1425734a4: shr r10, cl
    r10 = t14;

    // 0x1425734a7: mov ecx, eax
    rcx = t15;

    // 0x1425734a9: shr r10, cl
    r10 = t16;

    // 0x1425734ac: xor r10, r9
    r10 = t17;

    // 0x1425734af: imul r10, r8
    r10 = t18;

    // 0x1425734b3: xor r10, rdx
    r10 = t19;

    // 0x1425734c0: xor rax, r10
    rax = t20;

    // 0x1425734d1: mov r10, r11
    r10 = v2943;

    // 0x1425734d4: mov rsi, r11
    rsi = v2943;

    // 0x1425734de: xor r10, r8
    r10 = t21;

    // 0x1425734e1: imul r10, r8
    r10 = t22;

    // 0x1425734e5: mov rax, r10
    rax = v3148;

    // 0x1425734e8: shr rax, 0x3c
    rax = t23;

    // 0x1425734ec: mov r11, r10
    r11 = v3148;

    // 0x1425734f4: shr r11, cl
    r11 = t24;

    // 0x1425734f7: mov ecx, eax
    rcx = t25;

    // 0x1425734f9: shr r11, cl
    r11 = t26;

    // 0x1425734fc: xor r11, r10
    r11 = t27;

    // 0x1425734ff: imul r11, r8
    r11 = t28;

    // 0x142573503: xor r11, rdx
    r11 = t29;

    // 0x142573517: xor rax, r11
    rax = t30;

    // 0x142573528: mov r11, rsi
    r11 = v3128;

    // 0x14257352b: xor r11, r10
    r11 = t31;

    // 0x14257352e: imul r11, r10
    r11 = t32;

    // 0x142573532: mov rax, r11
    rax = v3244;

    // 0x142573535: shr rax, 0x3c
    rax = t33;

    // 0x142573539: mov rbx, r11
    rbx = v3244;

    // 0x14257353f: shr rbx, cl
    rbx = t34;

    // 0x142573542: mov ecx, eax
    rcx = t35;

    // 0x142573544: shr rbx, cl
    rbx = t36;

    // 0x142573547: xor rbx, r11
    rbx = t37;

    // 0x14257354a: imul rbx, r10
    rbx = t38;

    // 0x14257354e: xor rbx, rdx
    rbx = t39;

    // 0x14257355d: xor rcx, rbx
    rcx = t40;

    // 0x142573564: sete al
    rax = t41;

    // 0x142573577: mov r8, r14
    r8 = v2807;

    // 0x14257359a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1425735c2: mov rbx, r11
    rbx = v3415;

    // 0x1425735c5: xor rbx, r15
    rbx = v3419;

    // 0x1425735cc: mov rax, rbx
    rax = v3430;

    // 0x1425735d3: mov r14, rbx
    r14 = v3430;

    // 0x1425735e7: mov rdi, r12
    rdi = v2673;

    // 0x1425735fb: mov r13, r11
    r13 = v3415;

    // 0x1425735fe: xor r13, r12
    r13 = v3485;

    // 0x142573605: mov rax, r13
    rax = v3496;

    // 0x14257360c: mov rbx, r13
    rbx = v3496;

    // 0x142573632: mov r12, r11
    r12 = v3415;

    // 0x142573635: xor r12, r15
    r12 = v3551;

    // 0x14257363c: mov rax, r12
    rax = v3562;

    // 0x142573643: mov r13, r12
    r13 = v3562;

    // 0x142573679: mov rsi, rax
    rsi = v3628;

    // 0x142573686: xor r11, r14
    r11 = v3637;

    // 0x14257368d: mov rax, r11
    rax = v3646;

    // 0x142573694: mov r15, r11
    r15 = v3646;

    // 0x1425736cd: mov rax, qword ptr [rdi + 0x88]
    rax = v2058;

    // 0x1425736de: mov r11, rax
    r11 = v3744;

    // 0x1425736e1: mov r14, rax
    r14 = v3744;

    // 0x1425736e4: xor r11, r9
    r11 = t42;

    // 0x1425736e7: imul r11, r9
    r11 = t43;

    // 0x1425736eb: mov rax, r11
    rax = v3759;

    // 0x1425736ee: shr rax, 0x3c
    rax = t44;

    // 0x1425736fb: mov rdx, r11
    rdx = v3759;

    // 0x142573700: shr rdx, cl
    rdx = t45;

    // 0x142573703: mov ecx, eax
    rcx = t46;

    // 0x142573705: shr rdx, cl
    rdx = t47;

    // 0x142573708: xor rdx, r11
    rdx = t48;

    // 0x14257370b: imul rdx, r9
    rdx = t49;

    // 0x142573719: mov r11, r14
    r11 = v3750;

    // 0x14257371c: mov r15, r14
    r15 = v3750;

    // 0x14257371f: xor r11, r9
    r11 = t50;

    // 0x142573722: imul r11, r9
    r11 = t51;

    // 0x142573726: mov rax, r11
    rax = v3834;

    // 0x142573729: shr rax, 0x3c
    rax = t52;

    // 0x14257372d: mov r14, r11
    r14 = v3834;

    // 0x142573732: shr r14, cl
    r14 = t53;

    // 0x142573735: mov ecx, eax
    rcx = t54;

    // 0x142573737: shr r14, cl
    r14 = t55;

    // 0x14257373a: xor r14, r11
    r14 = t56;

    // 0x14257373d: imul r14, r9
    r14 = t57;

    // 0x142573741: xor r14, rdx
    r14 = t58;

    // 0x14257374e: xor r11, r14
    r11 = t59;

    // 0x14257375b: mov r14, r15
    r14 = v3825;

    // 0x14257375e: mov rsi, r15
    rsi = v3825;

    // 0x142573768: xor r14, r9
    r14 = t60;

    // 0x14257376b: imul r14, r9
    r14 = t61;

    // 0x14257376f: mov rax, r14
    rax = v3919;

    // 0x142573772: shr rax, 0x3c
    rax = t62;

    // 0x142573776: mov r15, r14
    r15 = v3919;

    // 0x14257377e: shr r15, cl
    r15 = t63;

    // 0x142573781: mov ecx, eax
    rcx = t64;

    // 0x142573783: shr r15, cl
    r15 = t65;

    // 0x142573786: xor r15, r14
    r15 = t66;

    // 0x142573789: imul r15, r9
    r15 = t67;

    // 0x14257378d: xor r15, rdx
    r15 = t68;

    // 0x1425737a1: xor rax, r15
    rax = t69;

    // 0x1425737a7: mov rdi, r8
    rdi = v3345;

    // 0x1425737aa: mov r8, qword ptr [rbp - 0x38]
    r8 = v3355;

    // 0x1425737b1: mov r13, rcx
    r13 = v4001;

    // 0x1425737bb: or rax, r11
    rax = t70;

    // 0x1425737be: sete r9b
    r9 = t71;

    // 0x1425737cc: mov r14, rsi
    r14 = v3899;

    // 0x1425737cf: xor r14, r11
    r14 = t72;

    // 0x1425737d2: imul r14, r11
    r14 = t73;

    // 0x1425737d6: mov rax, r14
    rax = v4041;

    // 0x1425737d9: shr rax, 0x3c
    rax = t74;

    // 0x1425737dd: mov r15, r14
    r15 = v4041;

    // 0x1425737e2: shr r15, cl
    r15 = t75;

    // 0x1425737e5: mov ecx, eax
    rcx = t76;

    // 0x1425737e7: shr r15, cl
    r15 = t77;

    // 0x1425737ea: xor r15, r14
    r15 = t78;

    // 0x1425737ed: imul r15, r11
    r15 = t79;

    // 0x1425737f4: and r11b, r9b
    r11 = t80;

    // 0x1425737f7: xor r15, rdx
    r15 = t81;

    // 0x14257380a: sete r8b
    r8 = t82;

    // 0x142573818: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3398;

    // 0x14257381c: mov r15, rsi
    r15 = v4123;

    // 0x14257381f: xor r15, r9
    r15 = v4121;

    // 0x142573826: mov rax, r15
    rax = v4134;

    // 0x142573839: mov r14, r15
    r14 = v4134;

    // 0x142573846: movzx eax, r11b
    rax = t83;

    // 0x14257384a: and r8d, eax
    r8 = t84;

    // 0x142573865: mov r11, rsi
    r11 = v4123;

    // 0x142573868: xor r11, r9
    r11 = v4229;

    // 0x14257386f: mov rax, r11
    rax = v4240;

    // 0x142573876: mov r15, r11
    r15 = v4240;

    // 0x14257388d: mov r12, r15
    r12 = v4280;

    // 0x1425738a7: mov r11, rsi
    r11 = v4123;

    // 0x1425738aa: xor r11, r9
    r11 = v4302;

    // 0x1425738b1: mov rax, r11
    rax = v4313;

    // 0x1425738b8: mov r14, r11
    r14 = v4313;

    // 0x1425738c5: shr r14, cl
    r14 = v4334;

    // 0x1425738cf: mov rdx, r12
    rdx = v4291;

    // 0x1425738e9: mov r9, qword ptr [rbp - 0x58]
    r9 = v3385;

    // 0x142573904: mov r15, rsi
    r15 = v4123;

    // 0x142573907: xor r15, rdi
    r15 = v4410;

    // 0x14257390e: mov rax, r15
    rax = v4421;

    // 0x142573915: mov r12, r15
    r12 = v4421;

    // 0x14257391f: shr r12, cl
    r12 = v4438;

    // 0x14257395c: or rcx, rax
    rcx = v4513;

    // 0x142573973: mov r14, qword ptr [rbp - 0x70]
    r14 = v3215;

    // 0x142573977: or r14, qword ptr [rbp - 0x78]
    r14 = t85;

    // 0x142573985: setne al
    rax = t86;

    // 0x142573988: or dl, al
    rdx = t86;

    // 0x14257398a: movzx eax, dl
    rax = t87;

    // 0x142573990: or r13, r8
    r13 = t88;

    // 0x14257399a: mov rdx, rcx
    rdx = v4526;

    // 0x14257399d: or rdx, r13
    rdx = v4622;

    // 0x1425739a0: or rdx, rax
    rdx = v4642;

    // 0x1425739ad: imul rax, rdx
    rax = t89;

    // 0x1425739c2: add rcx, rax
    rcx = t90;

    // 0x1425739cf: imul rax, rdx
    rax = t91;

    // 0x1425739dd: add rdx, rax
    rdx = t92;

    // 0x1425739e0: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x142573a05: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142573a0c: mov r15, qword ptr [rax + 8]
    r15 = v2048;

    // 0x142573a17: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x142573a25: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142573a33: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x142573a3e: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x142573a49: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142573a61: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3011;

    // 0x142573a73: mov r9, rax
    r9 = v4826;

    // 0x142573a92: mov rdi, rcx
    rdi = v4841;

    // 0x142573aa2: or rax, r10
    rax = v4847;

    // 0x142573aac: sub r9, rax
    r9 = v4900;

    // 0x142573aaf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2861;

    // 0x142573ab3: imul r9, rdx
    r9 = v4902;

    // 0x142573ac5: mov r8, qword ptr [rbp - 0x50]
    r8 = v3997;

    // 0x142573ad3: mov r11, qword ptr [rbp - 0x80]
    r11 = v2805;

    // 0x142573ae1: mov rax, rsi
    rax = v4933;

    // 0x142573b06: sete bl
    rbx = t93;

    // 0x142573b09: mov r14, qword ptr [rbp - 0x40]
    r14 = v3323;

    // 0x142573b0d: and r14d, ebx
    r14 = t94;

    // 0x142573b24: imul r10, r14
    r10 = t95;

    // 0x142573b28: add r8, r10
    r8 = t96;

    // 0x142573b2b: imul r8, rdx
    r8 = v5040;

    // 0x142573b2f: mov rbx, rdx
    rbx = v4910;

    // 0x142573b32: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2876;

    // 0x142573b39: sub rdx, r8
    rdx = t97;

    // 0x142573b46: add r9, rdx
    r9 = t98;

    // 0x142573b4c: add rax, r8
    rax = t99;

    // 0x142573b4f: imul r9, qword ptr [rbp - 0x38]
    r9 = v5074;

    // 0x142573b54: add rax, r9
    rax = t100;

    // 0x142573b6c: mov rax, rdx
    rax = v5112;

    // 0x142573b72: add rcx, rdx
    rcx = v5112;

    // 0x142573b85: or rdx, rcx
    rdx = v5142;

    // 0x142573b8f: imul r10d, r15d, 0x4c67a933
    r10 = t101;

    // 0x142573b9c: lea eax, [r12 + r10]
    rax = t101;

    // 0x142573ba0: mov esi, eax
    rsi = t101;

    // 0x142573ba2: sub eax, r9d
    rax = t101;

    // 0x142573ba5: sub eax, r9d
    rax = t101;

    // 0x142573baf: sub rcx, rdx
    rcx = v5231;

    // 0x142573bb2: imul rcx, rbx
    rcx = v5233;

    // 0x142573bc2: mov r8d, r10d
    r8 = t101;

    // 0x142573bc5: and r8d, edi
    r8 = t102;

    // 0x142573bc8: and esi, edi
    rsi = t103;

    // 0x142573bca: and eax, edi
    rax = t104;

    // 0x142573bcf: mov r14, r12
    r14 = v4916;

    // 0x142573bd9: mov edx, r10d
    rdx = t101;

    // 0x142573bdc: mov r12, r10
    r12 = v5198;

    // 0x142573be3: shr edx, 0xa
    rdx = t105;

    // 0x142573be6: lea r10d, [rcx + rdx]
    r10 = t105;

    // 0x142573bea: and edx, edi
    rdx = t106;

    // 0x142573c06: mov esi, r10d
    rsi = t105;

    // 0x142573c09: add esi, ebx
    rsi = t105;

    // 0x142573c0b: mov r10d, esi
    r10 = t105;

    // 0x142573c0e: sub esi, r13d
    rsi = t105;

    // 0x142573c11: sub esi, r8d
    rsi = t105;

    // 0x142573c14: mov r11d, esi
    r11 = t105;

    // 0x142573c17: shl esi, 0xa
    rsi = t107;

    // 0x142573c1a: or esi, eax
    rsi = t108;

    // 0x142573c1f: and r10d, edi
    r10 = t109;

    // 0x142573c22: and r11d, edi
    r11 = t110;

    // 0x142573c30: shr r12d, 0x14
    r12 = t111;

    // 0x142573c34: lea eax, [r14 + r12]
    rax = t111;

    // 0x142573c38: and r12d, edi
    r12 = t112;

    // 0x142573c8a: add eax, ecx
    rax = t111;

    // 0x142573c8c: mov r10d, eax
    r10 = t111;

    // 0x142573c8f: and r10d, edi
    r10 = t113;

    // 0x142573c92: sub eax, dword ptr [rbp - 0x14]
    rax = t111;

    // 0x142573c95: sub eax, r13d
    rax = t111;

    // 0x142573c98: and edi, eax
    rdi = t114;

    // 0x142573c9a: shl eax, 0x14
    rax = t115;

    // 0x142573c9d: mov r11d, dword ptr [rbp - 0x10]
    r11 = t108;

    // 0x142573ca1: and r11d, 0xfffff
    r11 = t116;

    // 0x142573ca8: or r11d, eax
    r11 = t117;

    // 0x142573caf: mov rax, qword ptr [rbp - 0x20]
    rax = v4916;

    // 0x142573cba: mov rax, qword ptr [rbp - 0x28]
    rax = v5198;

    // 0x142573cbe: shr eax, 0x1e
    rax = t118;

    // 0x142573cc9: seta r11b
    r11 = t119;

    // 0x142573d0e: add al, byte ptr [rbp - 0x20]
    rax = t120;

    // 0x142573d11: add al, cl
    rax = t120;

    // 0x142573d13: sub al, dl
    rax = t120;

    // 0x142573d15: movzx eax, al
    rax = t121;

    // 0x142573d18: shl eax, 0x1e
    rax = t122;

    // 0x142573d1b: mov ecx, dword ptr [rbp - 0x10]
    rcx = t117;

    // 0x142573d1e: and ecx, 0x3fffffff
    rcx = t123;

    // 0x142573d24: or ecx, eax
    rcx = t124;

    // 0x142573d29: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2805;

    // 0x142573d41: mov r13, qword ptr [rbp - 0x50]
    r13 = v3997;

    // 0x142573d71: mov r8, r15
    r8 = v5967;

    // 0x142573d74: xor r8, rdi
    r8 = v5971;

    // 0x142573d7b: mov rax, r8
    rax = v5982;

    // 0x142573d8b: mov rsi, r8
    rsi = v5982;

    // 0x142573da9: mov r8, r15
    r8 = v5967;

    // 0x142573dac: xor r8, rdi
    r8 = v6043;

    // 0x142573db3: mov rax, r8
    rax = v6054;

    // 0x142573dba: mov r12, r8
    r12 = v6054;

    // 0x142573de8: mov r8, r15
    r8 = v5967;

    // 0x142573deb: xor r8, rsi
    r8 = v6114;

    // 0x142573df2: mov rax, r8
    rax = v6125;

    // 0x142573df9: mov r9, r8
    r9 = v6125;

    // 0x142573e33: mov r8, r15
    r8 = v5967;

    // 0x142573e36: xor r8, rdi
    r8 = v6205;

    // 0x142573e3d: mov rax, r8
    rax = v6216;

    // 0x142573e44: mov r9, r8
    r9 = v6216;

    // 0x142573e72: mov rdi, rax
    rdi = v6281;

    // 0x142573e8c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4757;

    // 0x142573ead: mov rbx, r13
    rbx = v5938;

    // 0x142573ecd: mov r9, qword ptr [rbp - 0x90]
    r9 = v4933;

    // 0x142573ee4: mov r9, rdi
    r9 = v6288;

    // 0x142573ef9: sub r10, r14
    r10 = v6407;

    // 0x142573efc: mov rdi, r11
    rdi = v5926;

    // 0x142573eff: add r14, r11
    r14 = v5926;

    // 0x142573f0d: add rdi, rcx
    rdi = v6423;

    // 0x142573f10: sub rdx, rcx
    rdx = v5928;

    // 0x142573f13: imul rax, qword ptr [rbp - 0x40]
    rax = t125;

    // 0x142573f1b: add rsi, rax
    rsi = t126;

    // 0x142573f28: add rax, rsi
    rax = t127;

    // 0x142573f2b: mov r11, qword ptr [rbp - 0x48]
    r11 = v2861;

    // 0x142573f2f: imul rax, r11
    rax = v6486;

    // 0x142573f43: sub rcx, rax
    rcx = t128;

    // 0x142573f50: add rsi, rcx
    rsi = t129;

    // 0x142573f63: add rdi, rax
    rdi = t130;

    // 0x142573f66: sub rcx, rax
    rcx = t131;

    // 0x142573f69: imul rsi, qword ptr [rbp - 0x38]
    rsi = v6527;

    // 0x142573f6e: add rdi, rsi
    rdi = t132;

    // 0x142573f78: sub rcx, rsi
    rcx = t133;

    // 0x142573f85: add r13, rcx
    r13 = t134;

    // 0x142573fb3: mov rax, r8
    rax = v6301;

    // 0x142573fbc: mov r8, qword ptr [rbp - 0x30]
    r8 = v3398;

    // 0x142573fc0: mov rcx, r8
    rcx = v6663;

    // 0x142573fd1: mov rax, rcx
    rax = v6667;

    // 0x142573fd7: mov rsi, rax
    rsi = v6678;

    // 0x142573fdd: imul r10, r11
    r10 = v6415;

    // 0x142573fed: imul r14, r11
    r14 = v6655;

    // 0x142573ffe: mov r11, r8
    r11 = v6663;

    // 0x14257400e: mov rcx, rax
    rcx = v6723;

    // 0x142574011: add rcx, rsi
    rcx = v6683;

    // 0x142574016: mov rax, qword ptr [rbp - 0xf8]
    rax = v5179;

    // 0x14257401d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5241;

    // 0x142574024: mov edi, dword ptr [rbp - 0x10]
    rdi = t124;

    // 0x142574037: add rsi, rsi
    rsi = v6761;

    // 0x142574044: lea r10, [rcx + r8]
    r10 = v6776;

    // 0x142574048: mov rdi, r10
    rdi = v6778;

    // 0x14257404b: sub r10, rsi
    r10 = v6778;

    // 0x142574054: mov rax, rcx
    rax = v6730;

    // 0x1425740a6: imul r8, qword ptr [rbp - 0x38]
    r8 = v6933;

    // 0x1425740ab: mov r9, r11
    r9 = v6719;

    // 0x1425740bc: mov rax, r9
    rax = v6941;

    // 0x1425740c2: mov r10, rax
    r10 = v6952;

    // 0x1425740dc: mov rax, rsi
    rax = v6971;

    // 0x1425740e2: add rax, r10
    rax = v6957;

    // 0x1425740f2: mov r11, rax
    r11 = v6987;

    // 0x1425740f8: add r11, r11
    r11 = v7007;

    // 0x1425740fb: lea rsi, [rax + r9]
    rsi = v7003;

    // 0x1425740ff: mov r10, rsi
    r10 = v7022;

    // 0x142574102: sub rsi, r11
    rsi = v7022;

    // 0x142574105: mov r11, rax
    r11 = v6987;

    // 0x14257413e: mov rax, qword ptr [rbp - 0x88]
    rax = v6311;

    // 0x142574145: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6425;

    // 0x14257414c: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6687;

    // 0x142574186: add rax, rcx
    rax = v7215;

    // 0x142574189: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6572;

    // 0x14257419f: xor r15, rsi
    r15 = v7244;

    // 0x1425741a6: mov rax, r15
    rax = v7253;

    // 0x1425741ad: mov rbx, r15
    rbx = v7253;

    // 0x1425741b0: mov cl, byte ptr [rbp - 0x14]
    rcx = t135;

    // 0x1425741d2: mov r12, qword ptr [rbp - 0x20]
    r12 = v6288;

    // 0x1425741dc: mov rax, qword ptr [rbp - 0x108]
    rax = v3724;

    // 0x1425741eb: mov rax, qword ptr [rbp - 0x48]
    rax = v2861;

    // 0x1425741f1: mov r11, qword ptr [rbp - 0x40]
    r11 = v5000;

    // 0x1425741f5: and r11d, eax
    r11 = t136;

    // 0x142574206: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2943;

    // 0x14257420d: xor rcx, r10
    rcx = t137;

    // 0x142574210: imul rcx, r10
    rcx = t138;

    // 0x142574214: mov rax, rcx
    rax = v7379;

    // 0x142574217: shr rax, 0x3c
    rax = t139;

    // 0x14257421b: mov r8, rcx
    r8 = v7379;

    // 0x14257421e: mov rdx, rcx
    rdx = v7379;

    // 0x142574221: mov cl, byte ptr [rbp - 2]
    rcx = t140;

    // 0x142574224: shr r8, cl
    r8 = t141;

    // 0x142574227: mov ecx, eax
    rcx = t142;

    // 0x142574229: shr r8, cl
    r8 = t143;

    // 0x14257422c: xor r8, rdx
    r8 = t144;

    // 0x14257422f: imul r8, r10
    r8 = t145;

    // 0x142574233: xor r8, qword ptr [rbp - 0x128]
    r8 = t146;

    // 0x142574244: sub rax, rdi
    rax = v7433;

    // 0x142574247: imul rax, rsi
    rax = v7435;

    // 0x14257424b: add rax, rdi
    rax = v7443;

    // 0x14257424e: mov rcx, r8
    rcx = v7426;

    // 0x142574251: sub rcx, rax
    rcx = t147;

    // 0x14257425e: add r10, rcx
    r10 = t148;

    // 0x142574261: imul r10, r11
    r10 = t149;

    // 0x142574265: add r10, rax
    r10 = t150;

    // 0x142574272: mov r11, qword ptr [rbp - 0x98]
    r11 = v3825;

    // 0x142574279: xor r11, rdi
    r11 = t151;

    // 0x14257427c: imul r11, rdi
    r11 = t152;

    // 0x142574280: mov rax, r11
    rax = v7498;

    // 0x142574283: shr rax, 0x3c
    rax = t153;

    // 0x142574287: mov r15, r11
    r15 = v7498;

    // 0x14257428a: mov cl, byte ptr [rbp - 1]
    rcx = t154;

    // 0x14257428d: shr r15, cl
    r15 = t155;

    // 0x142574290: mov ecx, eax
    rcx = t156;

    // 0x142574292: shr r15, cl
    r15 = t157;

    // 0x142574295: xor r15, r11
    r15 = t158;

    // 0x142574298: imul r15, rdi
    r15 = t159;

    // 0x14257429c: xor r15, qword ptr [rbp - 0x100]
    r15 = t160;

    // 0x1425742ad: sub rdi, r10
    rdi = t161;

    // 0x1425742b0: imul rdi, qword ptr [rbp - 0xc0]
    rdi = v7552;

    // 0x1425742b8: sub r15, r10
    r15 = t162;

    // 0x1425742bb: sub r15, rdi
    r15 = t163;

    // 0x1425742c8: add r14, r15
    r14 = t164;

    // 0x1425742d5: mov r15, qword ptr [rbp - 0x30]
    r15 = v3398;

    // 0x1425742d9: sub r9, r15
    r9 = v7590;

    // 0x1425742e0: mov rdx, r12
    rdx = v7314;

    // 0x1425742f1: sub rax, r9
    rax = v7610;

    // 0x1425742f8: add r9, r15
    r9 = v7592;

    // 0x142574305: xor r15, r12
    r15 = v7641;

    // 0x14257430c: mov rax, r15
    rax = v7650;

    // 0x142574313: mov r13, r15
    r13 = v7650;

    // 0x142574316: mov cl, byte ptr [rbp - 3]
    rcx = t165;

    // 0x14257432f: imul r14, qword ptr [rbp - 0xc8]
    r14 = t166;

    // 0x142574337: lea r15, [rdi + r14]
    r15 = t167;

    // 0x14257433b: add r15, r10
    r15 = t168;

    // 0x14257433e: sub r13, r10
    r13 = t169;

    // 0x142574341: sub r13, rdi
    r13 = t170;

    // 0x142574344: sub r13, r14
    r13 = t171;

    // 0x142574351: sub rax, r15
    rax = t172;

    // 0x142574354: add r15, qword ptr [rbp - 0x78]
    r15 = t173;

    // 0x142574360: add r15, rax
    r15 = v7749;

    // 0x142574363: sub r13, rax
    r13 = v7731;

    // 0x142574370: add r12, r13
    r12 = t174;

    // 0x142574373: mov rax, qword ptr [rbp - 0x50]
    rax = v3997;

    // 0x142574385: imul ecx, dword ptr [rbp - 0x28]
    rcx = t175;

    // 0x142574391: lea r13d, [rdi + rcx]
    r13 = t176;

    // 0x142574395: add r13d, 0x1562190d
    r13 = t177;

    // 0x1425743ec: mov eax, r13d
    rax = t177;

    // 0x1425743ef: shl r13d, cl
    r13 = t178;

    // 0x1425743f2: add r12, r15
    r12 = v7761;

    // 0x1425743f9: shr eax, 0x1c
    rax = t179;

    // 0x1425743fc: or r13d, eax
    r13 = t180;

    // 0x142574409: imul rax, r13
    rax = t181;

    // 0x142574417: imul rcx, r13
    rcx = t182;

    // 0x142574428: add r15, rcx
    r15 = t183;

    // 0x14257442b: mov r13, rdx
    r13 = v7606;

    // 0x142574432: add rax, r15
    rax = v7969;

    // 0x142574435: sub rcx, r15
    rcx = v7975;

    // 0x142574438: mov r14, qword ptr [rbp - 0x118]
    r14 = v5112;

    // 0x14257443f: add r14, rcx
    r14 = v8011;

    // 0x142574442: imul r14, rsi
    r14 = v8021;

    // 0x142574446: add rax, r14
    rax = t184;

    // 0x142574449: mov r10, qword ptr [rbp - 0x110]
    r10 = v4744;

    // 0x142574450: add r10, rcx
    r10 = t185;

    // 0x142574453: sub r10, r14
    r10 = t186;

    // 0x142574456: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4783;

    // 0x14257445a: lea r15, [rcx + rdi]
    r15 = t187;

    // 0x14257445e: sub r15, r14
    r15 = t188;

    // 0x142574461: add rcx, qword ptr [rbp - 0x98]
    rcx = t189;

    // 0x142574468: sub rcx, r14
    rcx = t190;

    // 0x14257446b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7350;

    // 0x14257446f: imul r10, rdx
    r10 = t191;

    // 0x142574473: add rax, r10
    rax = t192;

    // 0x142574476: sub r15, r10
    r15 = t193;

    // 0x142574479: sub rcx, r10
    rcx = t194;

    // 0x14257447c: mov r10, qword ptr [rbp - 0x138]
    r10 = v4622;

    // 0x142574483: imul r15, r10
    r15 = t195;

    // 0x142574487: add rax, r15
    rax = t196;

    // 0x14257448a: sub rcx, r15
    rcx = t197;

    // 0x14257448d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4526;

    // 0x142574498: add rcx, rax
    rcx = v8123;

    // 0x14257449b: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x1425744ba: sub r8, r15
    r8 = v7426;

    // 0x1425744c7: add rcx, r8
    rcx = t198;

    // 0x1425744ca: imul rcx, rdx
    rcx = t199;

    // 0x1425744ea: add r12, r8
    r12 = v8230;

    // 0x1425744ed: imul r12, rsi
    r12 = v8232;

    // 0x142574501: imul r14, rdx
    r14 = t200;

    // 0x142574505: or rdx, rsi
    rdx = t201;

    // 0x142574508: mov rsi, rdx
    rsi = v8266;

    // 0x14257450b: mov rax, qword ptr [rbp - 0x168]
    rax = v2792;

    // 0x142574512: imul rsi, rax
    rsi = t202;

    // 0x142574520: imul r13, rsi
    r13 = t203;

    // 0x142574524: add r13, rax
    r13 = t204;

    // 0x142574527: mov ecx, dword ptr [rbp - 0x70]
    rcx = t205;

    // 0x14257452a: sub rcx, rax
    rcx = t206;

    // 0x142574537: imul rax, rsi
    rax = t207;

    // 0x14257453b: add rcx, rax
    rcx = t208;

    // 0x14257453e: imul rcx, r10
    rcx = t209;

    // 0x142574542: add r13, rcx
    r13 = t210;

    // 0x142574545: sub rax, rcx
    rax = t211;

    // 0x14257454c: add rax, r13
    rax = v8324;

    // 0x14257455d: mov rbx, qword ptr [rbp - 0x148]
    rbx = v4649;

    // 0x142574564: imul rax, rbx
    rax = t212;

    // 0x142574572: add rcx, rax
    rcx = t213;

    // 0x142574575: imul rcx, qword ptr [rbp - 0x98]
    rcx = t214;

    // 0x14257458e: mov rax, qword ptr [rbp - 0x58]
    rax = v7614;

    // 0x142574592: add rax, rsi
    rax = v8396;

    // 0x142574595: imul rax, rdx
    rax = t215;

    // 0x142574599: mov r13, rax
    r13 = v8408;

    // 0x14257459c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4770;

    // 0x1425745a3: imul rdx, rdi
    rdx = t216;

    // 0x1425745b1: imul rax, rdx
    rax = t217;

    // 0x1425745bf: imul rcx, rdx
    rcx = t218;

    // 0x1425745c3: mov rdx, rdi
    rdx = v8414;

    // 0x1425745c6: add rax, rdi
    rax = t219;

    // 0x1425745c9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7843;

    // 0x1425745cd: sub rdi, rdx
    rdi = t220;

    // 0x1425745da: add rdx, rdi
    rdx = t221;

    // 0x1425745dd: add rdx, rcx
    rdx = t222;

    // 0x1425745e0: imul rdx, r10
    rdx = t223;

    // 0x1425745e4: add rax, rdx
    rax = t224;

    // 0x1425745e7: sub rcx, rdx
    rcx = t225;

    // 0x1425745ea: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4526;

    // 0x1425745f5: add rcx, rax
    rcx = v8474;

    // 0x1425745ff: sub rsi, r9
    rsi = v8396;

    // 0x142574602: mov rax, qword ptr [rbp - 0x10]
    rax = v6897;

    // 0x14257460d: sub rax, r13
    rax = t226;

    // 0x142574610: sub rsi, r13
    rsi = t227;

    // 0x142574613: add r9, r13
    r9 = v8412;

    // 0x142574616: imul rax, r10
    rax = t228;

    // 0x14257461a: sub rsi, rax
    rsi = t229;

    // 0x14257461d: add r9, rax
    r9 = t230;

    // 0x14257462a: add rax, r9
    rax = t231;

    // 0x142574631: add rax, rsi
    rax = v8587;

    // 0x14257463b: mov rax, qword ptr [rbp - 0x158]
    rax = v4701;

    // 0x142574649: mov rax, qword ptr [rbp - 0x150]
    rax = v4716;

    // 0x142574661: imul rax, rbx
    rax = t232;

    // 0x14257466f: add rcx, rax
    rcx = t233;

    // 0x142574672: imul rcx, qword ptr [rbp - 0x68]
    rcx = t234;

    // 0x142574688: imul rax, rbx
    rax = t235;

    // 0x142574696: add rcx, rax
    rcx = t236;

    // 0x142574699: imul rcx, qword ptr [rbp - 0x70]
    rcx = t237;

    // 0x1425746a5: mov rax, qword ptr [rbp - 0x80]
    rax = v2805;

    // 0x1425746a9: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4809;

    // 0x1425746b0: sub rax, rsi
    rax = t238;

    // 0x1425746b3: add rax, qword ptr [rbp - 0x60]
    rax = t239;

    // 0x1425746b7: mov rcx, rax
    rcx = v8718;

    // 0x1425746c4: add rax, rcx
    rax = t240;

    // 0x1425746c7: imul rax, r10
    rax = t241;

    // 0x1425746cb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7883;

    // 0x1425746cf: sub rdi, rsi
    rdi = t242;

    // 0x1425746d2: lea rcx, [rax + rsi]
    rcx = t243;

    // 0x1425746d6: sub rdi, rax
    rdi = t244;

    // 0x1425746e3: add rax, rdi
    rax = t245;

    // 0x1425746ea: add rax, rcx
    rax = v8752;

    // 0x1425746f4: add r15, qword ptr [rbp - 0x78]
    r15 = v4731;

    // 0x142574705: add rax, qword ptr [rbp - 0x50]
    rax = t246;

    // 0x14257471f: sub r8, r14
    r8 = t247;

    // 0x14257472c: add rsi, r8
    rsi = t248;

    // 0x14257472f: imul rsi, qword ptr [rbp - 0xc0]
    rsi = v8848;

    // 0x142574737: sub r8, rsi
    r8 = t249;

    // 0x142574744: add rax, r8
    rax = t250;

    // 0x142574747: imul rax, qword ptr [rbp - 0xc8]
    rax = t251;

    // 0x14257474f: sub r8, rax
    r8 = t252;

    // 0x14257475c: add rcx, r8
    rcx = t253;

    // 0x142574767: sub r8, rcx
    r8 = v8882;

    // 0x142574774: add r10, r8
    r10 = t254;

    // 0x14257477f: add rdx, qword ptr [rbp - 0xa8]
    rdx = v4757;

    // 0x142574789: add rdx, r14
    rdx = t255;

    // 0x14257478c: add rdx, rsi
    rdx = t256;

    // 0x14257478f: add rdx, rax
    rdx = t257;

    // 0x142574792: add rdx, rcx
    rdx = v8958;

    // 0x142574795: add rdx, r10
    rdx = v8966;

    // 0x1425747a2: add rax, rdx
    rax = t258;

    // 0x1425747a5: add rax, qword ptr [rbp - 0x30]
    rax = t259;

    // 0x1425747a9: mov r12, r11
    r12 = v8153;

    // 0x1425747b3: pop rbp
    rbp = v2057;

    // 0x14041e2da: mov rsp, r12
    rsp = v9000;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8145;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8344;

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
    rsi = v8381;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8496;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8599;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8618;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8631;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8660;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8691;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8776;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041e2ea: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t260;
    *(uint8_t*)0x7fff001fee4e = t261;
    *(uint8_t*)0x7fff001fee4d = t262;
    *(uint8_t*)0x7fff001fee4c = t263;
    *(uint8_t*)0x7fff001fee4b = t264;
    *(uint8_t*)0x7fff001fee4a = t265;
    *(uint8_t*)0x7fff001fee49 = t266;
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
    *(uint8_t*)0x7fff001fee77 = t267;
    *(uint8_t*)0x7fff001fee76 = t268;
    *(uint8_t*)0x7fff001fee75 = t269;
    *(uint8_t*)0x7fff001fee74 = t270;
    *(uint8_t*)0x7fff001fee73 = t271;
    *(uint8_t*)0x7fff001fee72 = t272;
    *(uint8_t*)0x7fff001fee71 = t273;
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
    *(uint8_t*)0x7fff001fee97 = t274;
    *(uint8_t*)0x7fff001fee96 = t275;
    *(uint8_t*)0x7fff001fee95 = t276;
    *(uint8_t*)0x7fff001fee94 = t277;
    *(uint8_t*)0x7fff001fee93 = t278;
    *(uint8_t*)0x7fff001fee92 = t279;
    *(uint8_t*)0x7fff001fee91 = t280;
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
    *(uint8_t*)0x7fff001feecf = t281;
    *(uint8_t*)0x7fff001feece = t282;
    *(uint8_t*)0x7fff001feecd = t283;
    *(uint8_t*)0x7fff001feecc = t284;
    *(uint8_t*)0x7fff001feecb = t285;
    *(uint8_t*)0x7fff001feeca = t286;
    *(uint8_t*)0x7fff001feec9 = t287;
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
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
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
    *(uint8_t*)0x7fff001fef2f = t295;
    *(uint8_t*)0x7fff001fef2e = t296;
    *(uint8_t*)0x7fff001fef2d = t297;
    *(uint8_t*)0x7fff001fef2c = t298;
    *(uint8_t*)0x7fff001fef2b = t299;
    *(uint8_t*)0x7fff001fef2a = t300;
    *(uint8_t*)0x7fff001fef29 = t301;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t302;
    *(uint8_t*)0x7fff001fef3e = t303;
    *(uint8_t*)0x7fff001fef3d = t304;
    *(uint8_t*)0x7fff001fef3c = t305;
    *(uint8_t*)0x7fff001fef3b = t306;
    *(uint8_t*)0x7fff001fef3a = t307;
    *(uint8_t*)0x7fff001fef39 = t308;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t309;
    *(uint8_t*)0x7fff001fef46 = t310;
    *(uint8_t*)0x7fff001fef45 = t311;
    *(uint8_t*)0x7fff001fef44 = t312;
    *(uint8_t*)0x7fff001fef43 = t313;
    *(uint8_t*)0x7fff001fef42 = t314;
    *(uint8_t*)0x7fff001fef41 = t315;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t316;
    *(uint8_t*)0x7fff001fef66 = t317;
    *(uint8_t*)0x7fff001fef65 = t318;
    *(uint8_t*)0x7fff001fef64 = t319;
    *(uint8_t*)0x7fff001fef63 = t320;
    *(uint8_t*)0x7fff001fef62 = t321;
    *(uint8_t*)0x7fff001fef61 = t322;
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
    *(uint8_t*)0x7fff001fef97 = t323;
    *(uint8_t*)0x7fff001fef96 = t324;
    *(uint8_t*)0x7fff001fef95 = t325;
    *(uint8_t*)0x7fff001fef94 = t326;
    *(uint8_t*)0x7fff001fef93 = t327;
    *(uint8_t*)0x7fff001fef92 = t328;
    *(uint8_t*)0x7fff001fef91 = t329;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t330;
    *(uint8_t*)0x7fff001fef9e = t331;
    *(uint8_t*)0x7fff001fef9d = t332;
    *(uint8_t*)0x7fff001fef9c = t333;
    *(uint8_t*)0x7fff001fef9b = t334;
    *(uint8_t*)0x7fff001fef9a = t335;
    *(uint8_t*)0x7fff001fef99 = t336;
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
    *(uint8_t*)0x7fff001fefb7 = t337;
    *(uint8_t*)0x7fff001fefb6 = t338;
    *(uint8_t*)0x7fff001fefb5 = t339;
    *(uint8_t*)0x7fff001fefb4 = t340;
    *(uint8_t*)0x7fff001fefb3 = t341;
    *(uint8_t*)0x7fff001fefb2 = t342;
    *(uint8_t*)0x7fff001fefb1 = t343;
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

    // 0x14040d28f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d40ac7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d40ad8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425733ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t316;
    *(uint8_t*)0x7fff001fee36 = t317;
    *(uint8_t*)0x7fff001fee35 = t318;
    *(uint8_t*)0x7fff001fee34 = t319;
    *(uint8_t*)0x7fff001fee33 = t320;
    *(uint8_t*)0x7fff001fee32 = t321;
    *(uint8_t*)0x7fff001fee31 = t322;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425733bc: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t344;
    *(uint8_t*)0x7fff001fecce = t345;
    *(uint8_t*)0x7fff001feccd = t346;
    *(uint8_t*)0x7fff001feccc = t347;
    *(uint8_t*)0x7fff001feccb = t348;
    *(uint8_t*)0x7fff001fecca = t349;
    *(uint8_t*)0x7fff001fecc9 = t350;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x1425733ec: cmp r14, rax
    *(bytes<0>*)<sym> = 0x303848f503311565;

    // 0x1425733f3: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142573402: cmp r14, rax
    *(bytes<0>*)<sym> = 0x303848f503311566;

    // 0x142573409: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2861;

    // 0x142573417: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x14257341b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2876;

    // 0x142573436: imul eax, ecx, 0x1c5deff5
    *(bytes<0>*)<sym> = t351;

    // 0x14257343c: movzx eax, al
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x14257346e: mov ecx, eax
    *(bytes<0>*)<sym> = t354;

    // 0x142573479: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3011;

    // 0x1425734a7: mov ecx, eax
    *(bytes<0>*)<sym> = t355;

    // 0x1425734c3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t356;
    *(uint8_t*)0x7fff001fedbe = t357;
    *(uint8_t*)0x7fff001fedbd = t358;
    *(uint8_t*)0x7fff001fedbc = t359;
    *(uint8_t*)0x7fff001fedbb = t360;
    *(uint8_t*)0x7fff001fedba = t361;
    *(uint8_t*)0x7fff001fedb9 = t362;
    *(uint64_t*)0x7fff001fedb8 = v3106;

    // 0x1425734d7: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t363;
    *(uint8_t*)0x7fff001fed06 = t364;
    *(uint8_t*)0x7fff001fed05 = t365;
    *(uint8_t*)0x7fff001fed04 = t366;
    *(uint8_t*)0x7fff001fed03 = t367;
    *(uint8_t*)0x7fff001fed02 = t368;
    *(uint8_t*)0x7fff001fed01 = t369;
    *(uint64_t*)0x7fff001fed00 = v2943;

    // 0x1425734f7: mov ecx, eax
    *(bytes<0>*)<sym> = t370;

    // 0x142573506: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t371;
    *(uint8_t*)0x7fff001fed0e = t372;
    *(uint8_t*)0x7fff001fed0d = t373;
    *(uint8_t*)0x7fff001fed0c = t374;
    *(uint8_t*)0x7fff001fed0b = t375;
    *(uint8_t*)0x7fff001fed0a = t376;
    *(uint8_t*)0x7fff001fed09 = t377;
    *(uint64_t*)0x7fff001fed08 = v3037;

    // 0x14257351a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t378;
    *(uint8_t*)0x7fff001fedc6 = t379;
    *(uint8_t*)0x7fff001fedc5 = t380;
    *(uint8_t*)0x7fff001fedc4 = t381;
    *(uint8_t*)0x7fff001fedc3 = t382;
    *(uint8_t*)0x7fff001fedc2 = t383;
    *(uint8_t*)0x7fff001fedc1 = t384;
    *(uint64_t*)0x7fff001fedc0 = v3215;

    // 0x142573542: mov ecx, eax
    *(bytes<0>*)<sym> = t385;

    // 0x142573560: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t386;
    *(uint8_t*)0x7fff001fedce = t387;
    *(uint8_t*)0x7fff001fedcd = t388;
    *(uint8_t*)0x7fff001fedcc = t389;
    *(uint8_t*)0x7fff001fedcb = t390;
    *(uint8_t*)0x7fff001fedca = t391;
    *(uint8_t*)0x7fff001fedc9 = t392;
    *(uint64_t*)0x7fff001fedc8 = v3305;

    // 0x142573567: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3323;

    // 0x14257357a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1485d45dec985536;

    // 0x142573580: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3355;

    // 0x142573590: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd245ee4c3a874ae0;

    // 0x142573596: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3385;

    // 0x1425735a2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3398;

    // 0x1425735ea: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x142573649: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0xd8;

    // 0x1425736a4: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3679;

    // 0x1425736c2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x87;
    *(uint8_t*)0x7fff001fed2e = 0x61;
    *(uint8_t*)0x7fff001fed2d = 0xdb;
    *(uint8_t*)0x7fff001fed2c = 0xf1;
    *(uint8_t*)0x7fff001fed2b = 0x18;
    *(uint8_t*)0x7fff001fed2a = 0xe5;
    *(uint8_t*)0x7fff001fed29 = 0x22;
    *(uint64_t*)0x7fff001fed28 = v3724;

    // 0x142573703: mov ecx, eax
    *(bytes<0>*)<sym> = t393;

    // 0x142573735: mov ecx, eax
    *(bytes<0>*)<sym> = t394;

    // 0x142573761: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t395;
    *(uint8_t*)0x7fff001fed9e = t396;
    *(uint8_t*)0x7fff001fed9d = t397;
    *(uint8_t*)0x7fff001fed9c = t398;
    *(uint8_t*)0x7fff001fed9b = t399;
    *(uint8_t*)0x7fff001fed9a = t400;
    *(uint8_t*)0x7fff001fed99 = t401;
    *(uint64_t*)0x7fff001fed98 = v3825;

    // 0x14257377b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x142573781: mov ecx, eax
    *(bytes<0>*)<sym> = t402;

    // 0x142573790: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t403;
    *(uint8_t*)0x7fff001fed36 = t404;
    *(uint8_t*)0x7fff001fed35 = t405;
    *(uint8_t*)0x7fff001fed34 = t406;
    *(uint8_t*)0x7fff001fed33 = t407;
    *(uint8_t*)0x7fff001fed32 = t408;
    *(uint8_t*)0x7fff001fed31 = t409;
    *(uint64_t*)0x7fff001fed30 = v3817;

    // 0x1425737b4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4001;

    // 0x1425737e5: mov ecx, eax
    *(bytes<0>*)<sym> = t410;

    // 0x142573807: cmp r15, rax
    *(bytes<0>*)<sym> = t411;

    // 0x14257382f: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3997;

    // 0x142573846: movzx eax, r11b
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x14257384a: and r8d, eax
    *(bytes<0>*)<sym> = t414;

    // 0x14257384d: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t415;
    *(uint8_t*)0x7fff001fed6e = t416;
    *(uint8_t*)0x7fff001fed6d = t417;
    *(uint8_t*)0x7fff001fed6c = t418;
    *(uint8_t*)0x7fff001fed6b = t419;
    *(uint8_t*)0x7fff001fed6a = t420;
    *(uint8_t*)0x7fff001fed69 = t421;
    *(uint64_t*)0x7fff001fed68 = v4200;

    // 0x1425738bd: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x54;

    // 0x1425738d2: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0xad;
    *(uint8_t*)0x7fff001fed16 = 0x94;
    *(uint8_t*)0x7fff001fed15 = 0x7d;
    *(uint8_t*)0x7fff001fed14 = 0x50;
    *(uint8_t*)0x7fff001fed13 = 0x86;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xb;
    *(uint64_t*)0x7fff001fed10 = v4291;

    // 0x142573939: cmp r12, rax
    *(bytes<0>*)<sym> = 0x18df7f20b7c8277d;

    // 0x14257394a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4495;

    // 0x142573955: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4513;

    // 0x14257395f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4526;

    // 0x142573968: cmp qword ptr [rbp - 0x60], 0
    *(bytes<0>*)<sym> = v3679;

    // 0x142573981: or qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t422;
    *(uint8_t*)0x7fff001fedce = t423;
    *(uint8_t*)0x7fff001fedcd = t424;
    *(uint8_t*)0x7fff001fedcc = t425;
    *(uint8_t*)0x7fff001fedcb = t426;
    *(uint8_t*)0x7fff001fedca = t427;
    *(uint8_t*)0x7fff001fedc9 = t428;
    *(uint64_t*)0x7fff001fedc8 = t429;

    // 0x14257398a: movzx eax, dl
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x142573993: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = t432;
    *(uint8_t*)0x7fff001fecfe = t433;
    *(uint8_t*)0x7fff001fecfd = t434;
    *(uint8_t*)0x7fff001fecfc = t435;
    *(uint8_t*)0x7fff001fecfb = t436;
    *(uint8_t*)0x7fff001fecfa = t437;
    *(uint8_t*)0x7fff001fecf9 = t438;
    *(uint64_t*)0x7fff001fecf8 = v4622;

    // 0x1425739b1: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t439;
    *(uint8_t*)0x7fff001fecee = t440;
    *(uint8_t*)0x7fff001feced = t441;
    *(uint8_t*)0x7fff001fecec = t442;
    *(uint8_t*)0x7fff001feceb = t443;
    *(uint8_t*)0x7fff001fecea = t444;
    *(uint8_t*)0x7fff001fece9 = t445;
    *(uint64_t*)0x7fff001fece8 = v4649;

    // 0x1425739ef: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4701;

    // 0x1425739fe: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4716;

    // 0x142573a08: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x9;
    *(uint8_t*)0x7fff001fedbe = 0x85;
    *(uint8_t*)0x7fff001fedbd = 0xbb;
    *(uint8_t*)0x7fff001fedbc = 0xe7;
    *(uint8_t*)0x7fff001fedbb = 0xa2;
    *(uint8_t*)0x7fff001fedba = 0x1;
    *(uint8_t*)0x7fff001fedb9 = 0xdb;
    *(uint64_t*)0x7fff001fedb8 = v4731;

    // 0x142573a10: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t446;
    *(uint8_t*)0x7fff001fed26 = t447;
    *(uint8_t*)0x7fff001fed25 = t448;
    *(uint8_t*)0x7fff001fed24 = t449;
    *(uint8_t*)0x7fff001fed23 = t450;
    *(uint8_t*)0x7fff001fed22 = t451;
    *(uint8_t*)0x7fff001fed21 = t452;
    *(uint64_t*)0x7fff001fed20 = v4744;

    // 0x142573a1e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v4757;

    // 0x142573a2c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t453;
    *(uint8_t*)0x7fff001fecf6 = t454;
    *(uint8_t*)0x7fff001fecf5 = t455;
    *(uint8_t*)0x7fff001fecf4 = t456;
    *(uint8_t*)0x7fff001fecf3 = t457;
    *(uint8_t*)0x7fff001fecf2 = t458;
    *(uint8_t*)0x7fff001fecf1 = t459;
    *(uint64_t*)0x7fff001fecf0 = v4770;

    // 0x142573a3a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t460;
    *(uint8_t*)0x7fff001fedce = t461;
    *(uint8_t*)0x7fff001fedcd = t462;
    *(uint8_t*)0x7fff001fedcc = t463;
    *(uint8_t*)0x7fff001fedcb = t464;
    *(uint8_t*)0x7fff001fedca = t465;
    *(uint8_t*)0x7fff001fedc9 = t466;
    *(uint64_t*)0x7fff001fedc8 = v4783;

    // 0x142573a45: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t467;
    *(uint8_t*)0x7fff001fedc6 = t468;
    *(uint8_t*)0x7fff001fedc5 = t469;
    *(uint8_t*)0x7fff001fedc4 = t470;
    *(uint8_t*)0x7fff001fedc3 = t471;
    *(uint8_t*)0x7fff001fedc2 = t472;
    *(uint8_t*)0x7fff001fedc1 = t473;
    *(uint64_t*)0x7fff001fedc0 = v4796;

    // 0x142573a50: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t474;
    *(uint8_t*)0x7fff001fecd6 = t475;
    *(uint8_t*)0x7fff001fecd5 = t476;
    *(uint8_t*)0x7fff001fecd4 = t477;
    *(uint8_t*)0x7fff001fecd3 = t478;
    *(uint8_t*)0x7fff001fecd2 = t479;
    *(uint8_t*)0x7fff001fecd1 = t480;
    *(uint64_t*)0x7fff001fecd0 = v4809;

    // 0x142573a99: cmp r10, r9
    *(bytes<0>*)<sym> = v4847;

    // 0x142573ada: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4933;

    // 0x142573b03: test r14, r14
    *(bytes<0>*)<sym> = v4570;

    // 0x142573b0d: and r14d, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x142573b10: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t482;
    *(uint8_t*)0x7fff001fedf6 = t483;
    *(uint8_t*)0x7fff001fedf5 = t484;
    *(uint8_t*)0x7fff001fedf4 = t485;
    *(uint8_t*)0x7fff001fedf3 = t486;
    *(uint8_t*)0x7fff001fedf2 = t487;
    *(uint8_t*)0x7fff001fedf1 = t488;
    *(uint64_t*)0x7fff001fedf0 = v5000;

    // 0x142573b65: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5112;

    // 0x142573b7c: cmp rcx, rax
    *(bytes<0>*)<sym> = v5142;

    // 0x142573b88: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5179;

    // 0x142573b8f: imul r10d, r15d, 0x4c67a933
    *(bytes<0>*)<sym> = t489;

    // 0x142573bb6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xed;
    *(uint64_t*)0x7fff001fed40 = v5241;

    // 0x142573bc5: and r8d, edi
    *(bytes<0>*)<sym> = t490;

    // 0x142573bc8: and esi, edi
    *(bytes<0>*)<sym> = t490;

    // 0x142573bca: and eax, edi
    *(bytes<0>*)<sym> = t490;

    // 0x142573bd2: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4916;

    // 0x142573bdf: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t491;
    *(uint8_t*)0x7fff001fee0e = t492;
    *(uint8_t*)0x7fff001fee0d = t493;
    *(uint8_t*)0x7fff001fee0c = t494;
    *(uint8_t*)0x7fff001fee0b = t495;
    *(uint8_t*)0x7fff001fee0a = t496;
    *(uint8_t*)0x7fff001fee09 = t497;
    *(uint64_t*)0x7fff001fee08 = v5198;

    // 0x142573be3: shr edx, 0xa
    *(bytes<0>*)<sym> = t498;

    // 0x142573bea: and edx, edi
    *(bytes<0>*)<sym> = t499;

    // 0x142573bf5: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573bff: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573c17: shl esi, 0xa
    *(bytes<0>*)<sym> = t500;

    // 0x142573c1a: or esi, eax
    *(bytes<0>*)<sym> = t501;

    // 0x142573c1c: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = t502;
    *(uint8_t*)0x7fff001fee22 = t503;
    *(uint8_t*)0x7fff001fee21 = t504;
    *(uint32_t*)0x7fff001fee20 = v5420;

    // 0x142573c1f: and r10d, edi
    *(bytes<0>*)<sym> = t499;

    // 0x142573c22: and r11d, edi
    *(bytes<0>*)<sym> = t499;

    // 0x142573c29: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5451;

    // 0x142573c30: shr r12d, 0x14
    *(bytes<0>*)<sym> = t505;

    // 0x142573c38: and r12d, edi
    *(bytes<0>*)<sym> = t506;

    // 0x142573c41: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x142573c47: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573c53: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573c67: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573c77: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573c8f: and r10d, edi
    *(bytes<0>*)<sym> = t506;

    // 0x142573c98: and edi, eax
    *(bytes<0>*)<sym> = t507;

    // 0x142573c9a: shl eax, 0x14
    *(bytes<0>*)<sym> = t508;

    // 0x142573ca1: and r11d, 0xfffff
    *(bytes<0>*)<sym> = t509;

    // 0x142573ca8: or r11d, eax
    *(bytes<0>*)<sym> = t510;

    // 0x142573cab: mov dword ptr [rbp - 0x10], r11d
    *(uint8_t*)0x7fff001fee23 = t511;
    *(uint8_t*)0x7fff001fee22 = t512;
    *(uint8_t*)0x7fff001fee21 = t513;
    *(uint32_t*)0x7fff001fee20 = v5685;

    // 0x142573cb6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5702;

    // 0x142573cbe: shr eax, 0x1e
    *(bytes<0>*)<sym> = t514;

    // 0x142573cc5: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573cd9: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573ce8: cmp di, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573cfc: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573d15: movzx eax, al
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x142573d18: shl eax, 0x1e
    *(bytes<0>*)<sym> = t517;

    // 0x142573d1e: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t518;

    // 0x142573d24: or ecx, eax
    *(bytes<0>*)<sym> = t519;

    // 0x142573d26: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t520;
    *(uint8_t*)0x7fff001fee22 = t521;
    *(uint8_t*)0x7fff001fee21 = t522;
    *(uint32_t*)0x7fff001fee20 = v5909;

    // 0x142573dfe: mov byte ptr [rbp - 0x14], bl
    *(uint8_t*)0x7fff001fee1c = 0x4e;

    // 0x142573e65: cmp r9, rax
    *(bytes<0>*)<sym> = 0xaffee24aab50aeb2;

    // 0x142573e99: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x61;
    *(uint8_t*)0x7fff001fedae = 0xa;
    *(uint8_t*)0x7fff001fedad = 0xf6;
    *(uint8_t*)0x7fff001fedac = 0x5e;
    *(uint8_t*)0x7fff001fedab = 0xe5;
    *(uint8_t*)0x7fff001fedaa = 0x58;
    *(uint8_t*)0x7fff001feda9 = 0x6c;
    *(uint64_t*)0x7fff001feda8 = v6311;

    // 0x142573ee7: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6288;

    // 0x142573f02: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xec;
    *(uint64_t*)0x7fff001feda0 = v6425;

    // 0x142573f71: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t523;
    *(uint8_t*)0x7fff001fed4e = t524;
    *(uint8_t*)0x7fff001fed4d = t525;
    *(uint8_t*)0x7fff001fed4c = t526;
    *(uint8_t*)0x7fff001fed4b = t527;
    *(uint8_t*)0x7fff001fed4a = t528;
    *(uint8_t*)0x7fff001fed49 = t529;
    *(uint64_t*)0x7fff001fed48 = v6572;

    // 0x142573fe1: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6687;

    // 0x142574027: mov dword ptr [rsi + rax], edi
    *(uint8_t*)0x7fff001fed93 = t520;
    *(uint8_t*)0x7fff001fed92 = t521;
    *(uint8_t*)0x7fff001fed91 = t522;
    *(uint32_t*)0x7fff001fed90 = v5909;

    // 0x142574074: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14257407d: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14257408e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xbf;
    *(uint8_t*)0x7fff001fee26 = 0x64;
    *(uint8_t*)0x7fff001fee25 = 0xae;
    *(uint8_t*)0x7fff001fee24 = 0xf4;
    *(uint8_t*)0x7fff001fee23 = 0x3f;
    *(uint8_t*)0x7fff001fee22 = 0x9f;
    *(uint8_t*)0x7fff001fee21 = 0x3b;
    *(uint64_t*)0x7fff001fee20 = v6897;

    // 0x14257412e: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142574138: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142574153: mov qword ptr [r9 + rdi], rax
    *(uint8_t*)0x7fff001fed97 = 0x61;
    *(uint8_t*)0x7fff001fed96 = 0xa;
    *(uint8_t*)0x7fff001fed95 = 0xf6;
    *(uint8_t*)0x7fff001fed94 = 0x5e;
    *(uint8_t*)0x7fff001fed93 = 0xe5;
    *(uint8_t*)0x7fff001fed92 = 0x58;
    *(uint8_t*)0x7fff001fed91 = 0x6c;
    *(uint64_t*)0x7fff001fed90 = v7127;

    // 0x142574167: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xd2;
    *(uint8_t*)0x7fff001fedfe = 0x39;
    *(uint8_t*)0x7fff001fedfd = 0x8a;
    *(uint8_t*)0x7fff001fedfc = 0x20;
    *(uint8_t*)0x7fff001fedfb = 0xef;
    *(uint8_t*)0x7fff001fedfa = 0x73;
    *(uint8_t*)0x7fff001fedf9 = 0xa1;
    *(uint64_t*)0x7fff001fedf8 = v7167;

    // 0x142574190: mov qword ptr [r13 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xbf;
    *(uint8_t*)0x7fff001ff00e = 0x64;
    *(uint8_t*)0x7fff001ff00d = 0xae;
    *(uint8_t*)0x7fff001ff00c = 0xf4;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0x9f;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v7223;

    // 0x1425741f5: and r11d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x1425741f8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t531;
    *(uint8_t*)0x7fff001fedf6 = t532;
    *(uint8_t*)0x7fff001fedf5 = t533;
    *(uint8_t*)0x7fff001fedf4 = t534;
    *(uint8_t*)0x7fff001fedf3 = t535;
    *(uint8_t*)0x7fff001fedf2 = t536;
    *(uint8_t*)0x7fff001fedf1 = t537;
    *(uint64_t*)0x7fff001fedf0 = v7350;

    // 0x142574227: mov ecx, eax
    *(bytes<0>*)<sym> = t538;

    // 0x142574290: mov ecx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x1425742f4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7614;

    // 0x142574385: imul ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t540;

    // 0x142574391: lea r13d, [rdi + rcx]
    *(bytes<0>*)<sym> = t541;

    // 0x142574395: add r13d, 0x1562190d
    *(bytes<0>*)<sym> = t542;

    // 0x1425743b6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x18;
    *(uint8_t*)0x7fff001fedee = 0xf7;
    *(uint8_t*)0x7fff001feded = 0xcd;
    *(uint8_t*)0x7fff001fedec = 0x3f;
    *(uint8_t*)0x7fff001fedeb = 0xd3;
    *(uint8_t*)0x7fff001fedea = 0xf4;
    *(uint8_t*)0x7fff001fede9 = 0xb4;
    *(uint64_t*)0x7fff001fede8 = v7843;

    // 0x1425743c7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xd9;
    *(uint8_t*)0x7fff001fedd6 = 0x2;
    *(uint8_t*)0x7fff001fedd5 = 0xd9;
    *(uint8_t*)0x7fff001fedd4 = 0x27;
    *(uint8_t*)0x7fff001fedd3 = 0x26;
    *(uint8_t*)0x7fff001fedd2 = 0xf7;
    *(uint8_t*)0x7fff001fedd1 = 0xbe;
    *(uint64_t*)0x7fff001fedd0 = v7863;

    // 0x1425743d8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xd8;
    *(uint8_t*)0x7fff001fee0e = 0x8e;
    *(uint8_t*)0x7fff001fee0d = 0xa1;
    *(uint8_t*)0x7fff001fee0c = 0x41;
    *(uint8_t*)0x7fff001fee0b = 0xfa;
    *(uint8_t*)0x7fff001fee0a = 0x95;
    *(uint8_t*)0x7fff001fee09 = 0xe1;
    *(uint64_t*)0x7fff001fee08 = v7883;

    // 0x1425743ef: shl r13d, cl
    *(bytes<0>*)<sym> = t543;

    // 0x1425743f5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t544;
    *(uint8_t*)0x7fff001fee06 = t545;
    *(uint8_t*)0x7fff001fee05 = t546;
    *(uint8_t*)0x7fff001fee04 = t547;
    *(uint8_t*)0x7fff001fee03 = t548;
    *(uint8_t*)0x7fff001fee02 = t549;
    *(uint8_t*)0x7fff001fee01 = t550;
    *(uint64_t*)0x7fff001fee00 = v7932;

    // 0x1425743f9: shr eax, 0x1c
    *(bytes<0>*)<sym> = t551;

    // 0x1425743fc: or r13d, eax
    *(bytes<0>*)<sym> = t552;

    // 0x1425744a2: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = t544;
    *(uint8_t*)0x7fff001fee46 = t545;
    *(uint8_t*)0x7fff001fee45 = t546;
    *(uint8_t*)0x7fff001fee44 = t547;
    *(uint8_t*)0x7fff001fee43 = t548;
    *(uint8_t*)0x7fff001fee42 = t549;
    *(uint8_t*)0x7fff001fee41 = t550;
    *(uint64_t*)0x7fff001fee40 = v7932;

    // 0x1425744a5: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t553;
    *(uint8_t*)0x7fff001fee4e = t554;
    *(uint8_t*)0x7fff001fee4d = t555;
    *(uint8_t*)0x7fff001fee4c = t556;
    *(uint8_t*)0x7fff001fee4b = t557;
    *(uint8_t*)0x7fff001fee4a = t558;
    *(uint8_t*)0x7fff001fee49 = t559;
    *(uint64_t*)0x7fff001fee48 = v8145;

    // 0x1425744ce: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t560;
    *(uint8_t*)0x7fff001fede6 = t561;
    *(uint8_t*)0x7fff001fede5 = t562;
    *(uint8_t*)0x7fff001fede4 = t563;
    *(uint8_t*)0x7fff001fede3 = t564;
    *(uint8_t*)0x7fff001fede2 = t565;
    *(uint8_t*)0x7fff001fede1 = t566;
    *(uint64_t*)0x7fff001fede0 = v8209;

    // 0x142574527: mov ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t567;

    // 0x14257454f: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t568;
    *(uint8_t*)0x7fff001fee76 = t569;
    *(uint8_t*)0x7fff001fee75 = t570;
    *(uint8_t*)0x7fff001fee74 = t571;
    *(uint8_t*)0x7fff001fee73 = t572;
    *(uint8_t*)0x7fff001fee72 = t573;
    *(uint8_t*)0x7fff001fee71 = t574;
    *(uint64_t*)0x7fff001fee70 = v8344;

    // 0x14257457d: mov qword ptr [r11 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t575;
    *(uint8_t*)0x7fff001feece = t576;
    *(uint8_t*)0x7fff001feecd = t577;
    *(uint8_t*)0x7fff001feecc = t578;
    *(uint8_t*)0x7fff001feecb = t579;
    *(uint8_t*)0x7fff001feeca = t580;
    *(uint8_t*)0x7fff001feec9 = t581;
    *(uint64_t*)0x7fff001feec8 = v8381;

    // 0x1425745f8: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t582;
    *(uint8_t*)0x7fff001fef2e = t583;
    *(uint8_t*)0x7fff001fef2d = t584;
    *(uint8_t*)0x7fff001fef2c = t585;
    *(uint8_t*)0x7fff001fef2b = t586;
    *(uint8_t*)0x7fff001fef2a = t587;
    *(uint8_t*)0x7fff001fef29 = t588;
    *(uint64_t*)0x7fff001fef28 = v8496;

    // 0x142574634: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t589;
    *(uint8_t*)0x7fff001fef36 = t590;
    *(uint8_t*)0x7fff001fef35 = t591;
    *(uint8_t*)0x7fff001fef34 = t592;
    *(uint8_t*)0x7fff001fef33 = t593;
    *(uint8_t*)0x7fff001fef32 = t594;
    *(uint8_t*)0x7fff001fef31 = t595;
    *(uint64_t*)0x7fff001fef30 = v8599;

    // 0x142574642: mov qword ptr [r11 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8618;

    // 0x142574650: mov qword ptr [r11 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8631;

    // 0x142574677: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t596;
    *(uint8_t*)0x7fff001fef96 = t597;
    *(uint8_t*)0x7fff001fef95 = t598;
    *(uint8_t*)0x7fff001fef94 = t599;
    *(uint8_t*)0x7fff001fef93 = t600;
    *(uint8_t*)0x7fff001fef92 = t601;
    *(uint8_t*)0x7fff001fef91 = t602;
    *(uint64_t*)0x7fff001fef90 = v8660;

    // 0x14257469e: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t603;
    *(uint8_t*)0x7fff001fef9e = t604;
    *(uint8_t*)0x7fff001fef9d = t605;
    *(uint8_t*)0x7fff001fef9c = t606;
    *(uint8_t*)0x7fff001fef9b = t607;
    *(uint8_t*)0x7fff001fef9a = t608;
    *(uint8_t*)0x7fff001fef99 = t609;
    *(uint64_t*)0x7fff001fef98 = v8691;

    // 0x1425746ed: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t610;
    *(uint8_t*)0x7fff001fefb6 = t611;
    *(uint8_t*)0x7fff001fefb5 = t612;
    *(uint8_t*)0x7fff001fefb4 = t613;
    *(uint8_t*)0x7fff001fefb3 = t614;
    *(uint8_t*)0x7fff001fefb2 = t615;
    *(uint8_t*)0x7fff001fefb1 = t616;
    *(uint64_t*)0x7fff001fefb0 = v8776;

    // 0x142574709: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t617;
    *(uint8_t*)0x7fff001fefde = t618;
    *(uint8_t*)0x7fff001fefdd = t619;
    *(uint8_t*)0x7fff001fefdc = t620;
    *(uint8_t*)0x7fff001fefdb = t621;
    *(uint8_t*)0x7fff001fefda = t622;
    *(uint8_t*)0x7fff001fefd9 = t623;
    *(uint64_t*)0x7fff001fefd8 = v8813;

    // 0x14041e2dd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xe2;
    *(uint64_t*)0x7fff001fee38 = 0x14041e2e2;

    // 0x14041e2ea: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x14041e2ee;

    // 0xbf64aef43f9f3b5e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t624;
    *(uint8_t*)0xbf64aef43f9f3b5e = t624;

    // 0xbf64aef43f9f3b60: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t625;
    *(uint8_t*)0xbf64aef43f9f3b5e = t625;

    // 0xbf64aef43f9f3b62: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t626;
    *(uint8_t*)0xbf64aef43f9f3b5e = t626;

    // 0xbf64aef43f9f3b64: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t627;
    *(uint8_t*)0xbf64aef43f9f3b5e = t627;

    // 0xbf64aef43f9f3b66: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t628;
    *(uint8_t*)0xbf64aef43f9f3b5e = t628;

    // 0xbf64aef43f9f3b68: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t629;
    *(uint8_t*)0xbf64aef43f9f3b5e = t629;

    // 0xbf64aef43f9f3b6a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t630;
    *(uint8_t*)0xbf64aef43f9f3b5e = t630;

    // 0xbf64aef43f9f3b6c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t631;
    *(uint8_t*)0xbf64aef43f9f3b5e = t631;

    // 0xbf64aef43f9f3b6e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t632;
    *(uint8_t*)0xbf64aef43f9f3b5e = t632;

    // 0xbf64aef43f9f3b70: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t633;
    *(uint8_t*)0xbf64aef43f9f3b5e = t633;

    // 0xbf64aef43f9f3b72: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t634;
    *(uint8_t*)0xbf64aef43f9f3b5e = t634;

    // 0xbf64aef43f9f3b74: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t635;
    *(uint8_t*)0xbf64aef43f9f3b5e = t635;

    // 0xbf64aef43f9f3b76: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t636;
    *(uint8_t*)0xbf64aef43f9f3b5e = t636;

    // 0xbf64aef43f9f3b78: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t637;
    *(uint8_t*)0xbf64aef43f9f3b5e = t637;

    // 0xbf64aef43f9f3b7a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t638;
    *(uint8_t*)0xbf64aef43f9f3b5e = t638;

    // 0xbf64aef43f9f3b7c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t639;
    *(uint8_t*)0xbf64aef43f9f3b5e = t639;

    // 0xbf64aef43f9f3b7e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t640;
    *(uint8_t*)0xbf64aef43f9f3b5e = t640;

    // 0xbf64aef43f9f3b80: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t641;
    *(uint8_t*)0xbf64aef43f9f3b5e = t641;

    // 0xbf64aef43f9f3b82: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t642;
    *(uint8_t*)0xbf64aef43f9f3b5e = t642;

    // 0xbf64aef43f9f3b84: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t643;
    *(uint8_t*)0xbf64aef43f9f3b5e = t643;

    // 0xbf64aef43f9f3b86: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t644;
    *(uint8_t*)0xbf64aef43f9f3b5e = t644;

    // 0xbf64aef43f9f3b88: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t645;
    *(uint8_t*)0xbf64aef43f9f3b5e = t645;

    // 0xbf64aef43f9f3b8a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t646;
    *(uint8_t*)0xbf64aef43f9f3b5e = t646;

    // 0xbf64aef43f9f3b8c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t647;
    *(uint8_t*)0xbf64aef43f9f3b5e = t647;

    // 0xbf64aef43f9f3b8e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t648;
    *(uint8_t*)0xbf64aef43f9f3b5e = t648;

    // 0xbf64aef43f9f3b90: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t649;
    *(uint8_t*)0xbf64aef43f9f3b5e = t649;

    // 0xbf64aef43f9f3b92: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t650;
    *(uint8_t*)0xbf64aef43f9f3b5e = t650;

    // 0xbf64aef43f9f3b94: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t651;
    *(uint8_t*)0xbf64aef43f9f3b5e = t651;

    // 0xbf64aef43f9f3b96: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t652;
    *(uint8_t*)0xbf64aef43f9f3b5e = t652;

    // 0xbf64aef43f9f3b98: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t653;
    *(uint8_t*)0xbf64aef43f9f3b5e = t653;

    // 0xbf64aef43f9f3b9a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t654;
    *(uint8_t*)0xbf64aef43f9f3b5e = t654;

    // 0xbf64aef43f9f3b9c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t655;
    *(uint8_t*)0xbf64aef43f9f3b5e = t655;

    // 0xbf64aef43f9f3b9e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t656;
    *(uint8_t*)0xbf64aef43f9f3b5e = t656;

    // 0xbf64aef43f9f3ba0: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t657;
    *(uint8_t*)0xbf64aef43f9f3b5e = t657;

    // 0xbf64aef43f9f3ba2: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t658;
    *(uint8_t*)0xbf64aef43f9f3b5e = t658;

    // 0xbf64aef43f9f3ba4: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t659;
    *(uint8_t*)0xbf64aef43f9f3b5e = t659;

    // 0xbf64aef43f9f3ba6: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t660;
    *(uint8_t*)0xbf64aef43f9f3b5e = t660;

    // 0xbf64aef43f9f3ba8: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t661;
    *(uint8_t*)0xbf64aef43f9f3b5e = t661;

    // 0xbf64aef43f9f3baa: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t662;
    *(uint8_t*)0xbf64aef43f9f3b5e = t662;

    // 0xbf64aef43f9f3bac: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t663;
    *(uint8_t*)0xbf64aef43f9f3b5e = t663;

    // 0xbf64aef43f9f3bae: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t664;
    *(uint8_t*)0xbf64aef43f9f3b5e = t664;

    // 0xbf64aef43f9f3bb0: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t665;
    *(uint8_t*)0xbf64aef43f9f3b5e = t665;

    // 0xbf64aef43f9f3bb2: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t666;
    *(uint8_t*)0xbf64aef43f9f3b5e = t666;
```
