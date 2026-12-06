# Devirtualized pseudocode — chain driver_1403f2687

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f2687` |
| seed | `0x1b0e77da8fc8094d` |
| insns_emulated | `3770` |
| expected_insns | `1232` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd2398a20ef73b489` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1152 |
| raw mem_writes | 6293 |
| stmts after lifting | 2577 |
| constant-only writes before fold | 1379 |
| constant-only writes after fold  | 1379 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 772 |
| CSE duplicate RHS avoided | 90 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.80 |

## Final register state (meta.final_regs)

```
   rax = 0xd2398a20ef73a131
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd2398a20ef73b48b
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2930)
    t2 = zext<?>(v2936)
    t3 = (v2941 ^ v2939)
    t4 = (v2945 * v2939)
    t5 = (v2956 >> 0x3c)
    t6 = (v2982 >> 0x24)
    t7 = zext<?>(v2993)
    t8 = (v2986 >> (zext<64>(extract<7:0>(v2958)) & 0x3f))
    t9 = (v2996 ^ v2952)
   t10 = (v3030 * v2939)
   t11 = (v3043 ^ v3041)
   t12 = (v3045 * v3041)
   t13 = (v3056 >> 0x3c)
   t14 = (v3065 >> 0x24)
   t15 = zext<?>(v3076)
   t16 = (v3069 >> (zext<64>(extract<7:0>(v3058)) & 0x3f))
   t17 = (v3079 ^ v3052)
   t18 = (v3086 * v3041)
   t19 = (v3093 ^ v3037)
   t20 = (v3104 ^ v3097)
   t21 = (v3126 ^ v3124)
   t22 = (v3141 * v3124)
   t23 = (v3152 >> 0x3c)
   t24 = (v3161 >> 0x24)
   t25 = zext<?>(v3174)
   t26 = (v3167 >> (zext<64>(extract<7:0>(v3154)) & 0x3f))
   t27 = (v3177 ^ v3148)
   t28 = (v3184 * v3124)
   t29 = (v3191 ^ v3037)
   t30 = (v3213 ^ v3195)
   t31 = (v3235 ^ v3233)
   t32 = (v3237 * v3233)
   t33 = (v3248 >> 0x3c)
   t34 = (v3257 >> 0x24)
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
   t45 = (v3789 >> 0x4)
   t46 = zext<?>(v3800)
   t47 = (v3793 >> (zext<64>(extract<7:0>(v3765)) & 0x3f))
   t48 = (v3803 ^ v3759)
   t49 = (v3810 * v3746)
   t50 = (v3823 ^ v3821)
   t51 = (v3827 * v3821)
   t52 = (v3838 >> 0x3c)
   t53 = (v3847 >> 0x4)
   t54 = zext<?>(v3858)
   t55 = (v3851 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t56 = (v3861 ^ v3834)
   t57 = (v3868 * v3821)
   t58 = (v3875 ^ v3817)
   t59 = (v3886 ^ v3879)
   t60 = (v3897 ^ v3895)
   t61 = (v3912 * v3895)
   t62 = (v3923 >> 0x3c)
   t63 = (v3932 >> 0x4)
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
   t75 = (v4054 >> 0x4)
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
   t89 = (v4640 | v4622)
   t90 = (v4656 * v4649)
   t91 = (v4673 + v4658)
   t92 = (v4683 * v4649)
   t93 = (v4689 + v4685)
   t94 = concat(0x0, ((v4993 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4999)
   t96 = (v4964 * v5000)
   t97 = (v5028 + v5036)
   t98 = (v5056 - v5048)
   t99 = (v5072 + v5064)
  t100 = (v5082 + v5048)
  t101 = (v5090 + v5098)
  t102 = zext<?>(v5197)
  t103 = zext<?>(v5260)
  t104 = zext<?>(v5268)
  t105 = zext<?>(v5276)
  t106 = zext<?>(v5321)
  t107 = zext<?>(v5331)
  t108 = zext<?>(v5412)
  t109 = zext<?>(v5420)
  t110 = zext<?>(v5435)
  t111 = zext<?>(v5443)
  t112 = zext<?>(v5469)
  t113 = zext<?>(v5479)
  t114 = zext<?>(v5635)
  t115 = zext<?>(v5659)
  t116 = zext<?>(v5667)
  t117 = zext<?>(v5677)
  t118 = zext<?>(v5685)
  t119 = zext<?>(v5722)
  t120 = concat(extract<63:8>(v5686), 0x0)
  t121 = concat(extract<63:8>(v5723), extract<7:0>(v5722))
  t122 = zext<?>(v5888)
  t123 = zext<?>(v5891)
  t124 = zext<?>(v5901)
  t125 = zext<?>(v5909)
  t126 = (v6380 * v5000)
  t127 = (v6468 + v6464)
  t128 = (v6484 + v6476)
  t129 = (v6509 - v6496)
  t130 = (v6525 + v6517)
  t131 = (v6448 + v6496)
  t132 = (v6544 - v6496)
  t133 = (v6552 + v6568)
  t134 = (v6560 - v6568)
  t135 = (v6599 + v6591)
  t136 = concat(extract<63:8>(v7231), 0xa)
  t137 = zext<?>(v7349)
  t138 = (v7370 ^ v7368)
  t139 = (v7372 * v7368)
  t140 = (v7383 >> 0x3c)
  t141 = concat(extract<63:8>(v7379), 0x24)
  t142 = (v7392 >> 0x24)
  t143 = zext<?>(v7405)
  t144 = (v7398 >> (zext<64>(extract<7:0>(v7385)) & 0x3f))
  t145 = (v7408 ^ v7394)
  t146 = (v7415 * v7368)
  t147 = (v7422 ^ v3037)
  t148 = (v7455 - v7447)
  t149 = (v7465 + v7457)
  t150 = (v7467 * v7350)
  t151 = (v7475 + v7447)
  t152 = (v7489 ^ v7487)
  t153 = (v7491 * v7487)
  t154 = (v7502 >> 0x3c)
  t155 = concat(extract<63:8>(v7457), 0xc4)
  t156 = (v7511 >> 0x4)
  t157 = zext<?>(v7522)
  t158 = (v7515 >> (zext<64>(extract<7:0>(v7504)) & 0x3f))
  t159 = (v7525 ^ v7498)
  t160 = (v7532 * v7487)
  t161 = (v7539 ^ v3817)
  t162 = (v7550 - v7479)
  t163 = (v7543 - v7479)
  t164 = (v7564 - v7560)
  t165 = (v7580 + v7572)
  t166 = concat(extract<63:8>(v7523), 0x20)
  t167 = (v7582 * v4200)
  t168 = (v7560 + v7701)
  t169 = (v7705 + v7479)
  t170 = (v7694 - v7479)
  t171 = (v7715 - v7560)
  t172 = (v7723 - v7701)
  t173 = (v7739 - v7707)
  t174 = (v7707 + v4731)
  t175 = (v7749 + v7757)
  t176 = (v7731 - v7757)
  t177 = (v7777 + v7769)
  t178 = zext<?>(v7806)
  t179 = zext<?>(v7820)
  t180 = zext<?>(v7823)
  t181 = zext<?>(v7924)
  t182 = zext<?>(v7951)
  t183 = zext<?>(v7959)
  t184 = (v7967 * v7960)
  t185 = (v7973 * v7960)
  t186 = (v7981 + v7975)
  t187 = (v8003 + v8029)
  t188 = (v8041 + v8011)
  t189 = (v8043 - v8029)
  t190 = (v8011 + v8059)
  t191 = (v8061 - v8029)
  t192 = (v8011 + v3825)
  t193 = (v8071 - v8029)
  t194 = (v8051 * v8087)
  t195 = (v8033 + v8089)
  t196 = (v8063 - v8089)
  t197 = (v8079 - v8089)
  t198 = (v8101 * v8117)
  t199 = (v8093 + v8119)
  t200 = (v8109 - v8119)
  t201 = (v8141 + v8123)
  t202 = (v8199 + v8191)
  t203 = (v8201 * v8087)
  t204 = (v8254 * v8087)
  t205 = (v8087 | v7340)
  t206 = (v8273 * v8275)
  t207 = (v8281 * v8277)
  t208 = (v8283 + v8275)
  t209 = zext<?>(v8295)
  t210 = (v8296 - v8275)
  t211 = (v8306 * v8277)
  t212 = (v8298 + v8308)
  t213 = (v8312 * v8117)
  t214 = (v8287 + v8320)
  t215 = (v8308 - v8320)
  t216 = (v8340 + v8324)
  t217 = (v8363 * v8365)
  t218 = (v8371 + v8367)
  t219 = (v8373 * v3825)
  t220 = (v8400 * v8266)
  t221 = (v8266 * v8414)
  t222 = (v8420 * v8416)
  t223 = (v8426 * v8416)
  t224 = (v8422 + v8414)
  t225 = (v8442 - v8432)
  t226 = (v8452 + v8444)
  t227 = (v8454 + v8428)
  t228 = (v8462 * v8117)
  t229 = (v8434 + v8470)
  t230 = (v8428 - v8470)
  t231 = (v8492 + v8474)
  t232 = (v8525 - v8412)
  t233 = (v8533 - v8412)
  t234 = (v8541 * v8117)
  t235 = (v8549 - v8565)
  t236 = (v8557 + v8565)
  t237 = (v8585 + v8577)
  t238 = (v8587 + v8595)
  t239 = (v8644 * v8365)
  t240 = (v8650 + v8646)
  t241 = (v8652 * v4783)
  t242 = (v8675 * v8365)
  t243 = (v8681 + v8677)
  t244 = (v8683 * v4796)
  t245 = (v8706 - v8708)
  t246 = (v8710 + v7863)
  t247 = (v8728 + v8726)
  t248 = (v8730 * v8117)
  t249 = (v8742 - v8708)
  t250 = (v8738 + v8708)
  t251 = (v8744 - v8738)
  t252 = (v8762 + v8754)
  t253 = (v8772 + v8752)
  t254 = (v8805 + v8209)
  t255 = (v8244 - v8262)
  t256 = (v8846 + v8838)
  t257 = (v8838 - v8856)
  t258 = (v8868 + v8860)
  t259 = (v8870 * v4200)
  t260 = (v8860 - v8878)
  t261 = (v8890 + v8882)
  t262 = (v8882 - v8900)
  t263 = (v8912 + v8904)
  t264 = (v8934 + v8262)
  t265 = (v8942 + v8856)
  t266 = (v8950 + v8878)
  t267 = (v8958 + v8900)
  t268 = (v8982 + v8974)
  t269 = (v8984 + v7932)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2054)
  t285 = extract<55:48>(v2054)
  t286 = extract<47:40>(v2054)
  t287 = extract<39:32>(v2054)
  t288 = extract<31:24>(v2054)
  t289 = extract<23:16>(v2054)
  t290 = extract<15:8>(v2054)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2056)
  t299 = extract<55:48>(v2056)
  t300 = extract<47:40>(v2056)
  t301 = extract<39:32>(v2056)
  t302 = extract<31:24>(v2056)
  t303 = extract<23:16>(v2056)
  t304 = extract<15:8>(v2056)
  t305 = extract<63:56>(v2051)
  t306 = extract<55:48>(v2051)
  t307 = extract<47:40>(v2051)
  t308 = extract<39:32>(v2051)
  t309 = extract<31:24>(v2051)
  t310 = extract<23:16>(v2051)
  t311 = extract<15:8>(v2051)
  t312 = extract<63:56>(v2053)
  t313 = extract<55:48>(v2053)
  t314 = extract<47:40>(v2053)
  t315 = extract<39:32>(v2053)
  t316 = extract<31:24>(v2053)
  t317 = extract<23:16>(v2053)
  t318 = extract<15:8>(v2053)
  t319 = extract<63:56>(v2055)
  t320 = extract<55:48>(v2055)
  t321 = extract<47:40>(v2055)
  t322 = extract<39:32>(v2055)
  t323 = extract<31:24>(v2055)
  t324 = extract<23:16>(v2055)
  t325 = extract<15:8>(v2055)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2403)
  t334 = extract<55:48>(v2403)
  t335 = extract<47:40>(v2403)
  t336 = extract<39:32>(v2403)
  t337 = extract<31:24>(v2403)
  t338 = extract<23:16>(v2403)
  t339 = extract<15:8>(v2403)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v2792)
  t355 = extract<55:48>(v2792)
  t356 = extract<47:40>(v2792)
  t357 = extract<39:32>(v2792)
  t358 = extract<31:24>(v2792)
  t359 = extract<23:16>(v2792)
  t360 = extract<15:8>(v2792)
  t361 = (extract<31:0>(v2792) * 0x1c5deff5)
  t362 = extract<7:0>(v2930)
  t363 = zext<?>(v2935)
  t364 = extract<31:0>(v2958)
  t365 = extract<31:0>(v3058)
  t366 = extract<63:56>(v3106)
  t367 = extract<55:48>(v3106)
  t368 = extract<47:40>(v3106)
  t369 = extract<39:32>(v3106)
  t370 = extract<31:24>(v3106)
  t371 = extract<23:16>(v3106)
  t372 = extract<15:8>(v3106)
  t373 = extract<63:56>(v2943)
  t374 = extract<55:48>(v2943)
  t375 = extract<47:40>(v2943)
  t376 = extract<39:32>(v2943)
  t377 = extract<31:24>(v2936)
  t378 = extract<23:16>(v2936)
  t379 = extract<15:8>(v2936)
  t380 = extract<31:0>(v3154)
  t381 = extract<63:56>(v3037)
  t382 = extract<55:48>(v3037)
  t383 = extract<47:40>(v3037)
  t384 = extract<39:32>(v3037)
  t385 = extract<31:24>(v3037)
  t386 = extract<23:16>(v3037)
  t387 = extract<15:8>(v3037)
  t388 = extract<63:56>(v3215)
  t389 = extract<55:48>(v3215)
  t390 = extract<47:40>(v3215)
  t391 = extract<39:32>(v3215)
  t392 = extract<31:24>(v3215)
  t393 = extract<23:16>(v3215)
  t394 = extract<15:8>(v3215)
  t395 = extract<31:0>(v3250)
  t396 = extract<63:56>(v3305)
  t397 = extract<55:48>(v3305)
  t398 = extract<47:40>(v3305)
  t399 = extract<39:32>(v3305)
  t400 = extract<31:24>(v3305)
  t401 = extract<23:16>(v3305)
  t402 = extract<15:8>(v3305)
  t403 = extract<31:0>(v3765)
  t404 = extract<31:0>(v3840)
  t405 = extract<63:56>(v3825)
  t406 = extract<55:48>(v3825)
  t407 = extract<47:40>(v3825)
  t408 = extract<39:32>(v3825)
  t409 = extract<31:24>(v3825)
  t410 = extract<23:16>(v3825)
  t411 = extract<15:8>(v3825)
  t412 = extract<31:0>(v3925)
  t413 = extract<63:56>(v3817)
  t414 = extract<55:48>(v3817)
  t415 = extract<47:40>(v3817)
  t416 = extract<39:32>(v3817)
  t417 = extract<31:24>(v3817)
  t418 = extract<23:16>(v3817)
  t419 = extract<15:8>(v3817)
  t420 = extract<31:0>(v4047)
  t421 = (v4095 - v4102)
  t422 = (0x1 & ((v4026 == 1) ? 0x1 : 0x0))
  t423 = zext<?>(v4195)
  t424 = (extract<31:0>(v4119) & v4196)
  t425 = extract<63:56>(v4200)
  t426 = extract<55:48>(v4200)
  t427 = extract<47:40>(v4200)
  t428 = extract<39:32>(v4200)
  t429 = extract<31:24>(v4199)
  t430 = extract<23:16>(v4199)
  t431 = extract<15:8>(v4199)
  t432 = extract<63:56>((v3305 | v4570))
  t433 = extract<55:48>((v3305 | v4570))
  t434 = extract<47:40>((v3305 | v4570))
  t435 = extract<39:32>((v3305 | v4570))
  t436 = extract<31:24>((v3305 | v4570))
  t437 = extract<23:16>((v3305 | v4570))
  t438 = extract<15:8>((v3305 | v4570))
  t439 = (v3305 | v4570)
  t440 = ((v4600 == 0) ? 0x1 : 0x0)
  t441 = zext<?>(v4611)
  t442 = extract<63:56>(v4622)
  t443 = extract<55:48>(v4622)
  t444 = extract<47:40>(v4622)
  t445 = extract<39:32>(v4622)
  t446 = extract<31:24>(v4622)
  t447 = extract<23:16>(v4622)
  t448 = extract<15:8>(v4622)
  t449 = extract<63:56>(v4649)
  t450 = extract<55:48>(v4649)
  t451 = extract<47:40>(v4649)
  t452 = extract<39:32>(v4649)
  t453 = extract<31:24>(v4649)
  t454 = extract<23:16>(v4649)
  t455 = extract<15:8>(v4649)
  t456 = extract<63:56>(v4744)
  t457 = extract<55:48>(v4744)
  t458 = extract<47:40>(v4744)
  t459 = extract<39:32>(v4744)
  t460 = extract<31:24>(v4744)
  t461 = extract<23:16>(v4744)
  t462 = extract<15:8>(v4744)
  t463 = extract<63:56>(v4770)
  t464 = extract<55:48>(v4770)
  t465 = extract<47:40>(v4770)
  t466 = extract<39:32>(v4770)
  t467 = extract<31:24>(v4770)
  t468 = extract<23:16>(v4770)
  t469 = extract<15:8>(v4770)
  t470 = extract<63:56>(v4783)
  t471 = extract<55:48>(v4783)
  t472 = extract<47:40>(v4783)
  t473 = extract<39:32>(v4783)
  t474 = extract<31:24>(v4783)
  t475 = extract<23:16>(v4783)
  t476 = extract<15:8>(v4783)
  t477 = extract<63:56>(v4796)
  t478 = extract<55:48>(v4796)
  t479 = extract<47:40>(v4796)
  t480 = extract<39:32>(v4796)
  t481 = extract<31:24>(v4796)
  t482 = extract<23:16>(v4796)
  t483 = extract<15:8>(v4796)
  t484 = extract<63:56>(v4809)
  t485 = extract<55:48>(v4809)
  t486 = extract<47:40>(v4809)
  t487 = extract<39:32>(v4809)
  t488 = extract<31:24>(v4809)
  t489 = extract<23:16>(v4809)
  t490 = extract<15:8>(v4809)
  t491 = (extract<31:0>(v4997) & extract<31:0>(v4995))
  t492 = extract<63:56>(v5000)
  t493 = extract<55:48>(v5000)
  t494 = extract<47:40>(v5000)
  t495 = extract<39:32>(v5000)
  t496 = extract<31:24>(v4999)
  t497 = extract<23:16>(v4999)
  t498 = extract<15:8>(v4999)
  t499 = (extract<31:0>(v4744) * 0x4c67a933)
  t500 = (v5197 & 0x3ff)
  t501 = extract<63:56>(v5198)
  t502 = extract<55:48>(v5198)
  t503 = extract<47:40>(v5198)
  t504 = extract<39:32>(v5198)
  t505 = extract<31:24>(v5197)
  t506 = extract<23:16>(v5197)
  t507 = extract<15:8>(v5197)
  t508 = (v5197 >> 0xa)
  t509 = (v5321 & 0x3ff)
  t510 = (v5321 << 0xa)
  t511 = (v5412 | v5276)
  t512 = extract<31:24>(v5420)
  t513 = extract<23:16>(v5420)
  t514 = extract<15:8>(v5420)
  t515 = (v5197 >> 0x14)
  t516 = (v5469 & 0x3ff)
  t517 = (0x3ff & v5469)
  t518 = (v5469 << 0x14)
  t519 = (v5420 & 0xfffff)
  t520 = (v5677 | v5667)
  t521 = extract<31:24>(v5685)
  t522 = extract<23:16>(v5685)
  t523 = extract<15:8>(v5685)
  t524 = (v5197 >> 0x1e)
  t525 = extract<7:0>(v5722)
  t526 = zext<?>(v5887)
  t527 = (v5888 << 0x1e)
  t528 = (v5685 & 0x3fffffff)
  t529 = (v5901 | v5891)
  t530 = extract<31:24>(v5909)
  t531 = extract<23:16>(v5909)
  t532 = extract<15:8>(v5909)
  t533 = extract<63:56>(v6572)
  t534 = extract<55:48>(v6572)
  t535 = extract<47:40>(v6572)
  t536 = extract<39:32>(v6572)
  t537 = extract<31:24>(v6572)
  t538 = extract<23:16>(v6572)
  t539 = extract<15:8>(v6572)
  t540 = (v4999 & 0x1)
  t541 = extract<63:56>(v7350)
  t542 = extract<55:48>(v7350)
  t543 = extract<47:40>(v7350)
  t544 = extract<39:32>(v7350)
  t545 = extract<31:24>(v7349)
  t546 = extract<23:16>(v7349)
  t547 = extract<15:8>(v7349)
  t548 = extract<31:0>(v7385)
  t549 = extract<31:0>(v7504)
  t550 = (0x9a5417d7 * v5197)
  t551 = extract<31:0>((v7813 + v7807))
  t552 = (v7820 + 0x1562190d)
  t553 = (v7823 << 0x1a)
  t554 = extract<63:56>(v7932)
  t555 = extract<55:48>(v7932)
  t556 = extract<47:40>(v7932)
  t557 = extract<39:32>(v7932)
  t558 = extract<31:24>(v7932)
  t559 = extract<23:16>(v7932)
  t560 = extract<15:8>(v7932)
  t561 = (v7823 >> 0x1c)
  t562 = (v7924 | v7951)
  t563 = extract<63:56>(v8145)
  t564 = extract<55:48>(v8145)
  t565 = extract<47:40>(v8145)
  t566 = extract<39:32>(v8145)
  t567 = extract<31:24>(v8145)
  t568 = extract<23:16>(v8145)
  t569 = extract<15:8>(v8145)
  t570 = extract<63:56>(v8209)
  t571 = extract<55:48>(v8209)
  t572 = extract<47:40>(v8209)
  t573 = extract<39:32>(v8209)
  t574 = extract<31:24>(v8209)
  t575 = extract<23:16>(v8209)
  t576 = extract<15:8>(v8209)
  t577 = extract<31:0>(v4796)
  t578 = extract<63:56>(v8344)
  t579 = extract<55:48>(v8344)
  t580 = extract<47:40>(v8344)
  t581 = extract<39:32>(v8344)
  t582 = extract<31:24>(v8344)
  t583 = extract<23:16>(v8344)
  t584 = extract<15:8>(v8344)
  t585 = extract<63:56>(v8381)
  t586 = extract<55:48>(v8381)
  t587 = extract<47:40>(v8381)
  t588 = extract<39:32>(v8381)
  t589 = extract<31:24>(v8381)
  t590 = extract<23:16>(v8381)
  t591 = extract<15:8>(v8381)
  t592 = extract<63:56>(v8496)
  t593 = extract<55:48>(v8496)
  t594 = extract<47:40>(v8496)
  t595 = extract<39:32>(v8496)
  t596 = extract<31:24>(v8496)
  t597 = extract<23:16>(v8496)
  t598 = extract<15:8>(v8496)
  t599 = extract<63:56>(v8599)
  t600 = extract<55:48>(v8599)
  t601 = extract<47:40>(v8599)
  t602 = extract<39:32>(v8599)
  t603 = extract<31:24>(v8599)
  t604 = extract<23:16>(v8599)
  t605 = extract<15:8>(v8599)
  t606 = extract<63:56>(v8660)
  t607 = extract<55:48>(v8660)
  t608 = extract<47:40>(v8660)
  t609 = extract<39:32>(v8660)
  t610 = extract<31:24>(v8660)
  t611 = extract<23:16>(v8660)
  t612 = extract<15:8>(v8660)
  t613 = extract<63:56>(v8691)
  t614 = extract<55:48>(v8691)
  t615 = extract<47:40>(v8691)
  t616 = extract<39:32>(v8691)
  t617 = extract<31:24>(v8691)
  t618 = extract<23:16>(v8691)
  t619 = extract<15:8>(v8691)
  t620 = extract<63:56>(v8776)
  t621 = extract<55:48>(v8776)
  t622 = extract<47:40>(v8776)
  t623 = extract<39:32>(v8776)
  t624 = extract<31:24>(v8776)
  t625 = extract<23:16>(v8776)
  t626 = extract<15:8>(v8776)
  t627 = extract<63:56>(v8813)
  t628 = extract<55:48>(v8813)
  t629 = extract<47:40>(v8813)
  t630 = extract<39:32>(v8813)
  t631 = extract<31:24>(v8813)
  t632 = extract<23:16>(v8813)
  t633 = extract<15:8>(v8813)
  t634 = extract<7:0>(v9060)
  t635 = (0x2 * extract<7:0>(v9060))
  t636 = (0x3 * extract<7:0>(v9060))
  t637 = (0x4 * extract<7:0>(v9060))
  t638 = (0x5 * extract<7:0>(v9060))
  t639 = (0x6 * extract<7:0>(v9060))
  t640 = (0x7 * extract<7:0>(v9060))
  t641 = (0x8 * extract<7:0>(v9060))
  t642 = (0x9 * extract<7:0>(v9060))
  t643 = (0xa * extract<7:0>(v9060))
  t644 = (0xb * extract<7:0>(v9060))
  t645 = (0xc * extract<7:0>(v9060))
  t646 = (0xd * extract<7:0>(v9060))
  t647 = (0xe * extract<7:0>(v9060))
  t648 = (0xf * extract<7:0>(v9060))
  t649 = (0x10 * extract<7:0>(v9060))
  t650 = (0x11 * extract<7:0>(v9060))
  t651 = (0x12 * extract<7:0>(v9060))
  t652 = (0x13 * extract<7:0>(v9060))
  t653 = (0x14 * extract<7:0>(v9060))
  t654 = (0x15 * extract<7:0>(v9060))
  t655 = (0x16 * extract<7:0>(v9060))
  t656 = (0x17 * extract<7:0>(v9060))
  t657 = (0x18 * extract<7:0>(v9060))
  t658 = (0x19 * extract<7:0>(v9060))
  t659 = (0x1a * extract<7:0>(v9060))
  t660 = (0x1b * extract<7:0>(v9060))
  t661 = (0x1c * extract<7:0>(v9060))
  t662 = (0x1d * extract<7:0>(v9060))
  t663 = (0x1e * extract<7:0>(v9060))
  t664 = (0x1f * extract<7:0>(v9060))
  t665 = (0x20 * extract<7:0>(v9060))
  t666 = (0x21 * extract<7:0>(v9060))
  t667 = (0x22 * extract<7:0>(v9060))
  t668 = (0x23 * extract<7:0>(v9060))
  t669 = (0x24 * extract<7:0>(v9060))
  t670 = (0x25 * extract<7:0>(v9060))
  t671 = (0x26 * extract<7:0>(v9060))
  t672 = (0x27 * extract<7:0>(v9060))
  t673 = (0x28 * extract<7:0>(v9060))
  t674 = (0x29 * extract<7:0>(v9060))
  t675 = (0x2a * extract<7:0>(v9060))
  t676 = (0x2b * extract<7:0>(v9060))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142acdd3c: mov rax, qword ptr [r12]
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
    rdx = t89;

    // 0x1425739a0: or rdx, rax
    rdx = v4642;

    // 0x1425739ad: imul rax, rdx
    rax = t90;

    // 0x1425739c2: add rcx, rax
    rcx = t91;

    // 0x1425739cf: imul rax, rdx
    rax = t92;

    // 0x1425739dd: add rdx, rax
    rdx = t93;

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
    rbx = t94;

    // 0x142573b09: mov r14, qword ptr [rbp - 0x40]
    r14 = v3323;

    // 0x142573b0d: and r14d, ebx
    r14 = t95;

    // 0x142573b24: imul r10, r14
    r10 = t96;

    // 0x142573b28: add r8, r10
    r8 = t97;

    // 0x142573b2b: imul r8, rdx
    r8 = v5040;

    // 0x142573b2f: mov rbx, rdx
    rbx = v4910;

    // 0x142573b32: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2876;

    // 0x142573b39: sub rdx, r8
    rdx = t98;

    // 0x142573b46: add r9, rdx
    r9 = t99;

    // 0x142573b4c: add rax, r8
    rax = t100;

    // 0x142573b4f: imul r9, qword ptr [rbp - 0x38]
    r9 = v5074;

    // 0x142573b54: add rax, r9
    rax = t101;

    // 0x142573b6c: mov rax, rdx
    rax = v5112;

    // 0x142573b72: add rcx, rdx
    rcx = v5112;

    // 0x142573b85: or rdx, rcx
    rdx = v5142;

    // 0x142573b8f: imul r10d, r15d, 0x4c67a933
    r10 = t102;

    // 0x142573b9c: lea eax, [r12 + r10]
    rax = t102;

    // 0x142573ba0: mov esi, eax
    rsi = t102;

    // 0x142573ba2: sub eax, r9d
    rax = t102;

    // 0x142573ba5: sub eax, r9d
    rax = t102;

    // 0x142573baf: sub rcx, rdx
    rcx = v5231;

    // 0x142573bb2: imul rcx, rbx
    rcx = v5233;

    // 0x142573bc2: mov r8d, r10d
    r8 = t102;

    // 0x142573bc5: and r8d, edi
    r8 = t103;

    // 0x142573bc8: and esi, edi
    rsi = t104;

    // 0x142573bca: and eax, edi
    rax = t105;

    // 0x142573bcf: mov r14, r12
    r14 = v4916;

    // 0x142573bd9: mov edx, r10d
    rdx = t102;

    // 0x142573bdc: mov r12, r10
    r12 = v5198;

    // 0x142573be3: shr edx, 0xa
    rdx = t106;

    // 0x142573be6: lea r10d, [rcx + rdx]
    r10 = t106;

    // 0x142573bea: and edx, edi
    rdx = t107;

    // 0x142573c06: mov esi, r10d
    rsi = t106;

    // 0x142573c09: add esi, ebx
    rsi = t106;

    // 0x142573c0b: mov r10d, esi
    r10 = t106;

    // 0x142573c0e: sub esi, r13d
    rsi = t106;

    // 0x142573c11: sub esi, r8d
    rsi = t106;

    // 0x142573c14: mov r11d, esi
    r11 = t106;

    // 0x142573c17: shl esi, 0xa
    rsi = t108;

    // 0x142573c1a: or esi, eax
    rsi = t109;

    // 0x142573c1f: and r10d, edi
    r10 = t110;

    // 0x142573c22: and r11d, edi
    r11 = t111;

    // 0x142573c30: shr r12d, 0x14
    r12 = t112;

    // 0x142573c34: lea eax, [r14 + r12]
    rax = t112;

    // 0x142573c38: and r12d, edi
    r12 = t113;

    // 0x142573c8a: add eax, ecx
    rax = t112;

    // 0x142573c8c: mov r10d, eax
    r10 = t112;

    // 0x142573c8f: and r10d, edi
    r10 = t114;

    // 0x142573c92: sub eax, dword ptr [rbp - 0x14]
    rax = t112;

    // 0x142573c95: sub eax, r13d
    rax = t112;

    // 0x142573c98: and edi, eax
    rdi = t115;

    // 0x142573c9a: shl eax, 0x14
    rax = t116;

    // 0x142573c9d: mov r11d, dword ptr [rbp - 0x10]
    r11 = t109;

    // 0x142573ca1: and r11d, 0xfffff
    r11 = t117;

    // 0x142573ca8: or r11d, eax
    r11 = t118;

    // 0x142573caf: mov rax, qword ptr [rbp - 0x20]
    rax = v4916;

    // 0x142573cba: mov rax, qword ptr [rbp - 0x28]
    rax = v5198;

    // 0x142573cbe: shr eax, 0x1e
    rax = t119;

    // 0x142573cc9: seta r11b
    r11 = t120;

    // 0x142573d0e: add al, byte ptr [rbp - 0x20]
    rax = t121;

    // 0x142573d11: add al, cl
    rax = t121;

    // 0x142573d13: sub al, dl
    rax = t121;

    // 0x142573d15: movzx eax, al
    rax = t122;

    // 0x142573d18: shl eax, 0x1e
    rax = t123;

    // 0x142573d1b: mov ecx, dword ptr [rbp - 0x10]
    rcx = t118;

    // 0x142573d1e: and ecx, 0x3fffffff
    rcx = t124;

    // 0x142573d24: or ecx, eax
    rcx = t125;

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
    rax = t126;

    // 0x142573f1b: add rsi, rax
    rsi = t127;

    // 0x142573f28: add rax, rsi
    rax = t128;

    // 0x142573f2b: mov r11, qword ptr [rbp - 0x48]
    r11 = v2861;

    // 0x142573f2f: imul rax, r11
    rax = v6486;

    // 0x142573f43: sub rcx, rax
    rcx = t129;

    // 0x142573f50: add rsi, rcx
    rsi = t130;

    // 0x142573f63: add rdi, rax
    rdi = t131;

    // 0x142573f66: sub rcx, rax
    rcx = t132;

    // 0x142573f69: imul rsi, qword ptr [rbp - 0x38]
    rsi = v6527;

    // 0x142573f6e: add rdi, rsi
    rdi = t133;

    // 0x142573f78: sub rcx, rsi
    rcx = t134;

    // 0x142573f85: add r13, rcx
    r13 = t135;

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

    // 0x142573fe8: imul r13, qword ptr [rbp - 0x58]
    r13 = v6601;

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
    rdi = t125;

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

    // 0x142574171: imul rcx, qword ptr [rbp - 0x58]
    rcx = v7193;

    // 0x142574189: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6572;

    // 0x14257419f: xor r15, rsi
    r15 = v7244;

    // 0x1425741a6: mov rax, r15
    rax = v7253;

    // 0x1425741ad: mov rbx, r15
    rbx = v7253;

    // 0x1425741b0: mov cl, byte ptr [rbp - 0x14]
    rcx = t136;

    // 0x1425741d2: mov r12, qword ptr [rbp - 0x20]
    r12 = v6288;

    // 0x1425741dc: mov rax, qword ptr [rbp - 0x108]
    rax = v3724;

    // 0x1425741eb: mov rax, qword ptr [rbp - 0x48]
    rax = v2861;

    // 0x1425741f1: mov r11, qword ptr [rbp - 0x40]
    r11 = v5000;

    // 0x1425741f5: and r11d, eax
    r11 = t137;

    // 0x142574206: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2943;

    // 0x14257420d: xor rcx, r10
    rcx = t138;

    // 0x142574210: imul rcx, r10
    rcx = t139;

    // 0x142574214: mov rax, rcx
    rax = v7379;

    // 0x142574217: shr rax, 0x3c
    rax = t140;

    // 0x14257421b: mov r8, rcx
    r8 = v7379;

    // 0x14257421e: mov rdx, rcx
    rdx = v7379;

    // 0x142574221: mov cl, byte ptr [rbp - 2]
    rcx = t141;

    // 0x142574224: shr r8, cl
    r8 = t142;

    // 0x142574227: mov ecx, eax
    rcx = t143;

    // 0x142574229: shr r8, cl
    r8 = t144;

    // 0x14257422c: xor r8, rdx
    r8 = t145;

    // 0x14257422f: imul r8, r10
    r8 = t146;

    // 0x142574233: xor r8, qword ptr [rbp - 0x128]
    r8 = t147;

    // 0x142574244: sub rax, rdi
    rax = v7433;

    // 0x142574247: imul rax, rsi
    rax = v7435;

    // 0x14257424b: add rax, rdi
    rax = v7443;

    // 0x14257424e: mov rcx, r8
    rcx = v7426;

    // 0x142574251: sub rcx, rax
    rcx = t148;

    // 0x14257425e: add r10, rcx
    r10 = t149;

    // 0x142574261: imul r10, r11
    r10 = t150;

    // 0x142574265: add r10, rax
    r10 = t151;

    // 0x142574272: mov r11, qword ptr [rbp - 0x98]
    r11 = v3825;

    // 0x142574279: xor r11, rdi
    r11 = t152;

    // 0x14257427c: imul r11, rdi
    r11 = t153;

    // 0x142574280: mov rax, r11
    rax = v7498;

    // 0x142574283: shr rax, 0x3c
    rax = t154;

    // 0x142574287: mov r15, r11
    r15 = v7498;

    // 0x14257428a: mov cl, byte ptr [rbp - 1]
    rcx = t155;

    // 0x14257428d: shr r15, cl
    r15 = t156;

    // 0x142574290: mov ecx, eax
    rcx = t157;

    // 0x142574292: shr r15, cl
    r15 = t158;

    // 0x142574295: xor r15, r11
    r15 = t159;

    // 0x142574298: imul r15, rdi
    r15 = t160;

    // 0x14257429c: xor r15, qword ptr [rbp - 0x100]
    r15 = t161;

    // 0x1425742ad: sub rdi, r10
    rdi = t162;

    // 0x1425742b0: imul rdi, qword ptr [rbp - 0xc0]
    rdi = v7552;

    // 0x1425742b8: sub r15, r10
    r15 = t163;

    // 0x1425742bb: sub r15, rdi
    r15 = t164;

    // 0x1425742c8: add r14, r15
    r14 = t165;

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
    rcx = t166;

    // 0x14257432f: imul r14, qword ptr [rbp - 0xc8]
    r14 = t167;

    // 0x142574337: lea r15, [rdi + r14]
    r15 = t168;

    // 0x14257433b: add r15, r10
    r15 = t169;

    // 0x14257433e: sub r13, r10
    r13 = t170;

    // 0x142574341: sub r13, rdi
    r13 = t171;

    // 0x142574344: sub r13, r14
    r13 = t172;

    // 0x142574351: sub rax, r15
    rax = t173;

    // 0x142574354: add r15, qword ptr [rbp - 0x78]
    r15 = t174;

    // 0x142574358: imul rax, qword ptr [rbp - 0xd0]
    rax = v7741;

    // 0x142574360: add r15, rax
    r15 = t175;

    // 0x142574363: sub r13, rax
    r13 = t176;

    // 0x142574370: add r12, r13
    r12 = t177;

    // 0x142574373: mov rax, qword ptr [rbp - 0x50]
    rax = v3997;

    // 0x142574385: imul ecx, dword ptr [rbp - 0x28]
    rcx = t178;

    // 0x142574391: lea r13d, [rdi + rcx]
    r13 = t179;

    // 0x142574395: add r13d, 0x1562190d
    r13 = t180;

    // 0x1425743ec: mov eax, r13d
    rax = t180;

    // 0x1425743ef: shl r13d, cl
    r13 = t181;

    // 0x1425743f2: add r12, r15
    r12 = v7761;

    // 0x1425743f9: shr eax, 0x1c
    rax = t182;

    // 0x1425743fc: or r13d, eax
    r13 = t183;

    // 0x142574409: imul rax, r13
    rax = t184;

    // 0x142574417: imul rcx, r13
    rcx = t185;

    // 0x142574428: add r15, rcx
    r15 = t186;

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
    rax = t187;

    // 0x142574449: mov r10, qword ptr [rbp - 0x110]
    r10 = v4744;

    // 0x142574450: add r10, rcx
    r10 = t188;

    // 0x142574453: sub r10, r14
    r10 = t189;

    // 0x142574456: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4783;

    // 0x14257445a: lea r15, [rcx + rdi]
    r15 = t190;

    // 0x14257445e: sub r15, r14
    r15 = t191;

    // 0x142574461: add rcx, qword ptr [rbp - 0x98]
    rcx = t192;

    // 0x142574468: sub rcx, r14
    rcx = t193;

    // 0x14257446b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7350;

    // 0x14257446f: imul r10, rdx
    r10 = t194;

    // 0x142574473: add rax, r10
    rax = t195;

    // 0x142574476: sub r15, r10
    r15 = t196;

    // 0x142574479: sub rcx, r10
    rcx = t197;

    // 0x14257447c: mov r10, qword ptr [rbp - 0x138]
    r10 = v4622;

    // 0x142574483: imul r15, r10
    r15 = t198;

    // 0x142574487: add rax, r15
    rax = t199;

    // 0x14257448a: sub rcx, r15
    rcx = t200;

    // 0x14257448d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4526;

    // 0x142574494: imul rcx, rdi
    rcx = v8131;

    // 0x142574498: add rcx, rax
    rcx = t201;

    // 0x14257449b: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x1425744ba: sub r8, r15
    r8 = v7426;

    // 0x1425744c7: add rcx, r8
    rcx = t202;

    // 0x1425744ca: imul rcx, rdx
    rcx = t203;

    // 0x1425744ea: add r12, r8
    r12 = v8230;

    // 0x1425744ed: imul r12, rsi
    r12 = v8232;

    // 0x142574501: imul r14, rdx
    r14 = t204;

    // 0x142574505: or rdx, rsi
    rdx = t205;

    // 0x142574508: mov rsi, rdx
    rsi = v8266;

    // 0x14257450b: mov rax, qword ptr [rbp - 0x168]
    rax = v2792;

    // 0x142574512: imul rsi, rax
    rsi = t206;

    // 0x142574520: imul r13, rsi
    r13 = t207;

    // 0x142574524: add r13, rax
    r13 = t208;

    // 0x142574527: mov ecx, dword ptr [rbp - 0x70]
    rcx = t209;

    // 0x14257452a: sub rcx, rax
    rcx = t210;

    // 0x142574537: imul rax, rsi
    rax = t211;

    // 0x14257453b: add rcx, rax
    rcx = t212;

    // 0x14257453e: imul rcx, r10
    rcx = t213;

    // 0x142574542: add r13, rcx
    r13 = t214;

    // 0x142574545: sub rax, rcx
    rax = t215;

    // 0x142574548: imul rax, rdi
    rax = v8332;

    // 0x14257454c: add rax, r13
    rax = t216;

    // 0x14257455d: mov rbx, qword ptr [rbp - 0x148]
    rbx = v4649;

    // 0x142574564: imul rax, rbx
    rax = t217;

    // 0x142574572: add rcx, rax
    rcx = t218;

    // 0x142574575: imul rcx, qword ptr [rbp - 0x98]
    rcx = t219;

    // 0x14257458e: mov rax, qword ptr [rbp - 0x58]
    rax = v7614;

    // 0x142574592: add rax, rsi
    rax = v8396;

    // 0x142574595: imul rax, rdx
    rax = t220;

    // 0x142574599: mov r13, rax
    r13 = v8408;

    // 0x14257459c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4770;

    // 0x1425745a3: imul rdx, rdi
    rdx = t221;

    // 0x1425745b1: imul rax, rdx
    rax = t222;

    // 0x1425745bf: imul rcx, rdx
    rcx = t223;

    // 0x1425745c3: mov rdx, rdi
    rdx = v8414;

    // 0x1425745c6: add rax, rdi
    rax = t224;

    // 0x1425745c9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7843;

    // 0x1425745cd: sub rdi, rdx
    rdi = t225;

    // 0x1425745da: add rdx, rdi
    rdx = t226;

    // 0x1425745dd: add rdx, rcx
    rdx = t227;

    // 0x1425745e0: imul rdx, r10
    rdx = t228;

    // 0x1425745e4: add rax, rdx
    rax = t229;

    // 0x1425745e7: sub rcx, rdx
    rcx = t230;

    // 0x1425745ea: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4526;

    // 0x1425745f1: imul rcx, rdx
    rcx = v8482;

    // 0x1425745f5: add rcx, rax
    rcx = t231;

    // 0x1425745ff: sub rsi, r9
    rsi = v8396;

    // 0x142574602: mov rax, qword ptr [rbp - 0x10]
    rax = v6897;

    // 0x14257460d: sub rax, r13
    rax = t232;

    // 0x142574610: sub rsi, r13
    rsi = t233;

    // 0x142574613: add r9, r13
    r9 = v8412;

    // 0x142574616: imul rax, r10
    rax = t234;

    // 0x14257461a: sub rsi, rax
    rsi = t235;

    // 0x14257461d: add r9, rax
    r9 = t236;

    // 0x14257462a: add rax, r9
    rax = t237;

    // 0x14257462d: imul rsi, rdx
    rsi = v8569;

    // 0x142574631: add rax, rsi
    rax = t238;

    // 0x14257463b: mov rax, qword ptr [rbp - 0x158]
    rax = v4701;

    // 0x142574649: mov rax, qword ptr [rbp - 0x150]
    rax = v4716;

    // 0x142574661: imul rax, rbx
    rax = t239;

    // 0x14257466f: add rcx, rax
    rcx = t240;

    // 0x142574672: imul rcx, qword ptr [rbp - 0x68]
    rcx = t241;

    // 0x142574688: imul rax, rbx
    rax = t242;

    // 0x142574696: add rcx, rax
    rcx = t243;

    // 0x142574699: imul rcx, qword ptr [rbp - 0x70]
    rcx = t244;

    // 0x1425746a5: mov rax, qword ptr [rbp - 0x80]
    rax = v2805;

    // 0x1425746a9: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4809;

    // 0x1425746b0: sub rax, rsi
    rax = t245;

    // 0x1425746b3: add rax, qword ptr [rbp - 0x60]
    rax = t246;

    // 0x1425746b7: mov rcx, rax
    rcx = v8718;

    // 0x1425746c4: add rax, rcx
    rax = t247;

    // 0x1425746c7: imul rax, r10
    rax = t248;

    // 0x1425746cb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7883;

    // 0x1425746cf: sub rdi, rsi
    rdi = t249;

    // 0x1425746d2: lea rcx, [rax + rsi]
    rcx = t250;

    // 0x1425746d6: sub rdi, rax
    rdi = t251;

    // 0x1425746e3: add rax, rdi
    rax = t252;

    // 0x1425746e6: imul rax, rdx
    rax = v8764;

    // 0x1425746ea: add rax, rcx
    rax = t253;

    // 0x1425746f4: add r15, qword ptr [rbp - 0x78]
    r15 = v4731;

    // 0x142574705: add rax, qword ptr [rbp - 0x50]
    rax = t254;

    // 0x14257471f: sub r8, r14
    r8 = t255;

    // 0x14257472c: add rsi, r8
    rsi = t256;

    // 0x14257472f: imul rsi, qword ptr [rbp - 0xc0]
    rsi = v8848;

    // 0x142574737: sub r8, rsi
    r8 = t257;

    // 0x142574744: add rax, r8
    rax = t258;

    // 0x142574747: imul rax, qword ptr [rbp - 0xc8]
    rax = t259;

    // 0x14257474f: sub r8, rax
    r8 = t260;

    // 0x14257475c: add rcx, r8
    rcx = t261;

    // 0x14257475f: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v8892;

    // 0x142574767: sub r8, rcx
    r8 = t262;

    // 0x142574774: add r10, r8
    r10 = t263;

    // 0x14257477f: add rdx, qword ptr [rbp - 0xa8]
    rdx = v4757;

    // 0x142574789: add rdx, r14
    rdx = t264;

    // 0x14257478c: add rdx, rsi
    rdx = t265;

    // 0x14257478f: add rdx, rax
    rdx = t266;

    // 0x142574792: add rdx, rcx
    rdx = t267;

    // 0x142574795: add rdx, r10
    rdx = v8966;

    // 0x1425747a2: add rax, rdx
    rax = t268;

    // 0x1425747a5: add rax, qword ptr [rbp - 0x30]
    rax = t269;

    // 0x1425747a9: mov r12, r11
    r12 = v8153;

    // 0x1425747b3: pop rbp
    rbp = v2057;

    // 0x1403ab611: mov rsp, r12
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

    // 0x1403ab621: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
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
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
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
    *(uint8_t*)0x7fff001fee97 = t284;
    *(uint8_t*)0x7fff001fee96 = t285;
    *(uint8_t*)0x7fff001fee95 = t286;
    *(uint8_t*)0x7fff001fee94 = t287;
    *(uint8_t*)0x7fff001fee93 = t288;
    *(uint8_t*)0x7fff001fee92 = t289;
    *(uint8_t*)0x7fff001fee91 = t290;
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
    *(uint8_t*)0x7fff001feecf = t291;
    *(uint8_t*)0x7fff001feece = t292;
    *(uint8_t*)0x7fff001feecd = t293;
    *(uint8_t*)0x7fff001feecc = t294;
    *(uint8_t*)0x7fff001feecb = t295;
    *(uint8_t*)0x7fff001feeca = t296;
    *(uint8_t*)0x7fff001feec9 = t297;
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
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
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
    *(uint8_t*)0x7fff001fef2f = t305;
    *(uint8_t*)0x7fff001fef2e = t306;
    *(uint8_t*)0x7fff001fef2d = t307;
    *(uint8_t*)0x7fff001fef2c = t308;
    *(uint8_t*)0x7fff001fef2b = t309;
    *(uint8_t*)0x7fff001fef2a = t310;
    *(uint8_t*)0x7fff001fef29 = t311;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t312;
    *(uint8_t*)0x7fff001fef3e = t313;
    *(uint8_t*)0x7fff001fef3d = t314;
    *(uint8_t*)0x7fff001fef3c = t315;
    *(uint8_t*)0x7fff001fef3b = t316;
    *(uint8_t*)0x7fff001fef3a = t317;
    *(uint8_t*)0x7fff001fef39 = t318;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t319;
    *(uint8_t*)0x7fff001fef46 = t320;
    *(uint8_t*)0x7fff001fef45 = t321;
    *(uint8_t*)0x7fff001fef44 = t322;
    *(uint8_t*)0x7fff001fef43 = t323;
    *(uint8_t*)0x7fff001fef42 = t324;
    *(uint8_t*)0x7fff001fef41 = t325;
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
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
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
    *(uint8_t*)0x7fff001fef97 = t333;
    *(uint8_t*)0x7fff001fef96 = t334;
    *(uint8_t*)0x7fff001fef95 = t335;
    *(uint8_t*)0x7fff001fef94 = t336;
    *(uint8_t*)0x7fff001fef93 = t337;
    *(uint8_t*)0x7fff001fef92 = t338;
    *(uint8_t*)0x7fff001fef91 = t339;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t340;
    *(uint8_t*)0x7fff001fef9e = t341;
    *(uint8_t*)0x7fff001fef9d = t342;
    *(uint8_t*)0x7fff001fef9c = t343;
    *(uint8_t*)0x7fff001fef9b = t344;
    *(uint8_t*)0x7fff001fef9a = t345;
    *(uint8_t*)0x7fff001fef99 = t346;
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
    *(uint8_t*)0x7fff001fefb7 = t347;
    *(uint8_t*)0x7fff001fefb6 = t348;
    *(uint8_t*)0x7fff001fefb5 = t349;
    *(uint8_t*)0x7fff001fefb4 = t350;
    *(uint8_t*)0x7fff001fefb3 = t351;
    *(uint8_t*)0x7fff001fefb2 = t352;
    *(uint8_t*)0x7fff001fefb1 = t353;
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

    // 0x1403f269e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142acdd4d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142acdd5e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425733ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425733bc: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t354;
    *(uint8_t*)0x7fff001fecce = t355;
    *(uint8_t*)0x7fff001feccd = t356;
    *(uint8_t*)0x7fff001feccc = t357;
    *(uint8_t*)0x7fff001feccb = t358;
    *(uint8_t*)0x7fff001fecca = t359;
    *(uint8_t*)0x7fff001fecc9 = t360;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x1425733ec: cmp r14, rax
    *(bytes<0>*)<sym> = 0x674be1cc0fcaf029;

    // 0x1425733f3: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142573402: cmp r14, rax
    *(bytes<0>*)<sym> = 0x674be1cc0fcaf02a;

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
    *(bytes<0>*)<sym> = t361;

    // 0x14257343c: movzx eax, al
    *(bytes<0>*)<sym> = t362;
    *(bytes<0>*)<sym> = t363;

    // 0x14257346e: mov ecx, eax
    *(bytes<0>*)<sym> = t364;

    // 0x142573479: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3011;

    // 0x1425734a7: mov ecx, eax
    *(bytes<0>*)<sym> = t365;

    // 0x1425734c3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t366;
    *(uint8_t*)0x7fff001fedbe = t367;
    *(uint8_t*)0x7fff001fedbd = t368;
    *(uint8_t*)0x7fff001fedbc = t369;
    *(uint8_t*)0x7fff001fedbb = t370;
    *(uint8_t*)0x7fff001fedba = t371;
    *(uint8_t*)0x7fff001fedb9 = t372;
    *(uint64_t*)0x7fff001fedb8 = v3106;

    // 0x1425734d7: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t373;
    *(uint8_t*)0x7fff001fed06 = t374;
    *(uint8_t*)0x7fff001fed05 = t375;
    *(uint8_t*)0x7fff001fed04 = t376;
    *(uint8_t*)0x7fff001fed03 = t377;
    *(uint8_t*)0x7fff001fed02 = t378;
    *(uint8_t*)0x7fff001fed01 = t379;
    *(uint64_t*)0x7fff001fed00 = v2943;

    // 0x1425734f7: mov ecx, eax
    *(bytes<0>*)<sym> = t380;

    // 0x142573506: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t381;
    *(uint8_t*)0x7fff001fed0e = t382;
    *(uint8_t*)0x7fff001fed0d = t383;
    *(uint8_t*)0x7fff001fed0c = t384;
    *(uint8_t*)0x7fff001fed0b = t385;
    *(uint8_t*)0x7fff001fed0a = t386;
    *(uint8_t*)0x7fff001fed09 = t387;
    *(uint64_t*)0x7fff001fed08 = v3037;

    // 0x14257351a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t388;
    *(uint8_t*)0x7fff001fedc6 = t389;
    *(uint8_t*)0x7fff001fedc5 = t390;
    *(uint8_t*)0x7fff001fedc4 = t391;
    *(uint8_t*)0x7fff001fedc3 = t392;
    *(uint8_t*)0x7fff001fedc2 = t393;
    *(uint8_t*)0x7fff001fedc1 = t394;
    *(uint64_t*)0x7fff001fedc0 = v3215;

    // 0x142573542: mov ecx, eax
    *(bytes<0>*)<sym> = t395;

    // 0x142573560: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t396;
    *(uint8_t*)0x7fff001fedce = t397;
    *(uint8_t*)0x7fff001fedcd = t398;
    *(uint8_t*)0x7fff001fedcc = t399;
    *(uint8_t*)0x7fff001fedcb = t400;
    *(uint8_t*)0x7fff001fedca = t401;
    *(uint8_t*)0x7fff001fedc9 = t402;
    *(uint64_t*)0x7fff001fedc8 = v3305;

    // 0x142573567: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3323;

    // 0x14257357a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4b996d34f9322ffa;

    // 0x142573580: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3355;

    // 0x142573590: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9598723472125a4;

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
    *(uint8_t*)0x7fff001fee2e = 0x24;

    // 0x1425736a4: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3679;

    // 0x1425736c2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x38;
    *(uint8_t*)0x7fff001fed2e = 0xb7;
    *(uint8_t*)0x7fff001fed2d = 0x9d;
    *(uint8_t*)0x7fff001fed2c = 0xa2;
    *(uint8_t*)0x7fff001fed2b = 0x69;
    *(uint8_t*)0x7fff001fed2a = 0x86;
    *(uint8_t*)0x7fff001fed29 = 0x37;
    *(uint64_t*)0x7fff001fed28 = v3724;

    // 0x142573703: mov ecx, eax
    *(bytes<0>*)<sym> = t403;

    // 0x142573735: mov ecx, eax
    *(bytes<0>*)<sym> = t404;

    // 0x142573761: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t405;
    *(uint8_t*)0x7fff001fed9e = t406;
    *(uint8_t*)0x7fff001fed9d = t407;
    *(uint8_t*)0x7fff001fed9c = t408;
    *(uint8_t*)0x7fff001fed9b = t409;
    *(uint8_t*)0x7fff001fed9a = t410;
    *(uint8_t*)0x7fff001fed99 = t411;
    *(uint64_t*)0x7fff001fed98 = v3825;

    // 0x14257377b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xc4;

    // 0x142573781: mov ecx, eax
    *(bytes<0>*)<sym> = t412;

    // 0x142573790: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t413;
    *(uint8_t*)0x7fff001fed36 = t414;
    *(uint8_t*)0x7fff001fed35 = t415;
    *(uint8_t*)0x7fff001fed34 = t416;
    *(uint8_t*)0x7fff001fed33 = t417;
    *(uint8_t*)0x7fff001fed32 = t418;
    *(uint8_t*)0x7fff001fed31 = t419;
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
    *(bytes<0>*)<sym> = t420;

    // 0x142573807: cmp r15, rax
    *(bytes<0>*)<sym> = t421;

    // 0x14257382f: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3997;

    // 0x142573846: movzx eax, r11b
    *(bytes<0>*)<sym> = t422;
    *(bytes<0>*)<sym> = t423;

    // 0x14257384a: and r8d, eax
    *(bytes<0>*)<sym> = t424;

    // 0x14257384d: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t425;
    *(uint8_t*)0x7fff001fed6e = t426;
    *(uint8_t*)0x7fff001fed6d = t427;
    *(uint8_t*)0x7fff001fed6c = t428;
    *(uint8_t*)0x7fff001fed6b = t429;
    *(uint8_t*)0x7fff001fed6a = t430;
    *(uint8_t*)0x7fff001fed69 = t431;
    *(uint64_t*)0x7fff001fed68 = v4200;

    // 0x1425738bd: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x20;

    // 0x1425738d2: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x4d;
    *(uint8_t*)0x7fff001fed16 = 0x3;
    *(uint8_t*)0x7fff001fed15 = 0xce;
    *(uint8_t*)0x7fff001fed14 = 0xce;
    *(uint8_t*)0x7fff001fed13 = 0x4d;
    *(uint8_t*)0x7fff001fed12 = 0xf4;
    *(uint8_t*)0x7fff001fed11 = 0x31;
    *(uint64_t*)0x7fff001fed10 = v4291;

    // 0x142573939: cmp r12, rax
    *(bytes<0>*)<sym> = 0x12e8e004df4c53a5;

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
    *(uint8_t*)0x7fff001fedcf = t432;
    *(uint8_t*)0x7fff001fedce = t433;
    *(uint8_t*)0x7fff001fedcd = t434;
    *(uint8_t*)0x7fff001fedcc = t435;
    *(uint8_t*)0x7fff001fedcb = t436;
    *(uint8_t*)0x7fff001fedca = t437;
    *(uint8_t*)0x7fff001fedc9 = t438;
    *(uint64_t*)0x7fff001fedc8 = t439;

    // 0x14257398a: movzx eax, dl
    *(bytes<0>*)<sym> = t440;
    *(bytes<0>*)<sym> = t441;

    // 0x142573993: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = t442;
    *(uint8_t*)0x7fff001fecfe = t443;
    *(uint8_t*)0x7fff001fecfd = t444;
    *(uint8_t*)0x7fff001fecfc = t445;
    *(uint8_t*)0x7fff001fecfb = t446;
    *(uint8_t*)0x7fff001fecfa = t447;
    *(uint8_t*)0x7fff001fecf9 = t448;
    *(uint64_t*)0x7fff001fecf8 = v4622;

    // 0x1425739b1: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t449;
    *(uint8_t*)0x7fff001fecee = t450;
    *(uint8_t*)0x7fff001feced = t451;
    *(uint8_t*)0x7fff001fecec = t452;
    *(uint8_t*)0x7fff001feceb = t453;
    *(uint8_t*)0x7fff001fecea = t454;
    *(uint8_t*)0x7fff001fece9 = t455;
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
    *(uint8_t*)0x7fff001fed27 = t456;
    *(uint8_t*)0x7fff001fed26 = t457;
    *(uint8_t*)0x7fff001fed25 = t458;
    *(uint8_t*)0x7fff001fed24 = t459;
    *(uint8_t*)0x7fff001fed23 = t460;
    *(uint8_t*)0x7fff001fed22 = t461;
    *(uint8_t*)0x7fff001fed21 = t462;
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
    *(uint8_t*)0x7fff001fecf7 = t463;
    *(uint8_t*)0x7fff001fecf6 = t464;
    *(uint8_t*)0x7fff001fecf5 = t465;
    *(uint8_t*)0x7fff001fecf4 = t466;
    *(uint8_t*)0x7fff001fecf3 = t467;
    *(uint8_t*)0x7fff001fecf2 = t468;
    *(uint8_t*)0x7fff001fecf1 = t469;
    *(uint64_t*)0x7fff001fecf0 = v4770;

    // 0x142573a3a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t470;
    *(uint8_t*)0x7fff001fedce = t471;
    *(uint8_t*)0x7fff001fedcd = t472;
    *(uint8_t*)0x7fff001fedcc = t473;
    *(uint8_t*)0x7fff001fedcb = t474;
    *(uint8_t*)0x7fff001fedca = t475;
    *(uint8_t*)0x7fff001fedc9 = t476;
    *(uint64_t*)0x7fff001fedc8 = v4783;

    // 0x142573a45: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t477;
    *(uint8_t*)0x7fff001fedc6 = t478;
    *(uint8_t*)0x7fff001fedc5 = t479;
    *(uint8_t*)0x7fff001fedc4 = t480;
    *(uint8_t*)0x7fff001fedc3 = t481;
    *(uint8_t*)0x7fff001fedc2 = t482;
    *(uint8_t*)0x7fff001fedc1 = t483;
    *(uint64_t*)0x7fff001fedc0 = v4796;

    // 0x142573a50: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t484;
    *(uint8_t*)0x7fff001fecd6 = t485;
    *(uint8_t*)0x7fff001fecd5 = t486;
    *(uint8_t*)0x7fff001fecd4 = t487;
    *(uint8_t*)0x7fff001fecd3 = t488;
    *(uint8_t*)0x7fff001fecd2 = t489;
    *(uint8_t*)0x7fff001fecd1 = t490;
    *(uint64_t*)0x7fff001fecd0 = v4809;

    // 0x142573a99: cmp r10, r9
    *(bytes<0>*)<sym> = v4847;

    // 0x142573ada: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4933;

    // 0x142573b03: test r14, r14
    *(bytes<0>*)<sym> = v4570;

    // 0x142573b0d: and r14d, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x142573b10: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t492;
    *(uint8_t*)0x7fff001fedf6 = t493;
    *(uint8_t*)0x7fff001fedf5 = t494;
    *(uint8_t*)0x7fff001fedf4 = t495;
    *(uint8_t*)0x7fff001fedf3 = t496;
    *(uint8_t*)0x7fff001fedf2 = t497;
    *(uint8_t*)0x7fff001fedf1 = t498;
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
    *(bytes<0>*)<sym> = t499;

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
    *(bytes<0>*)<sym> = t500;

    // 0x142573bc8: and esi, edi
    *(bytes<0>*)<sym> = t500;

    // 0x142573bca: and eax, edi
    *(bytes<0>*)<sym> = t500;

    // 0x142573bd2: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4916;

    // 0x142573bdf: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t501;
    *(uint8_t*)0x7fff001fee0e = t502;
    *(uint8_t*)0x7fff001fee0d = t503;
    *(uint8_t*)0x7fff001fee0c = t504;
    *(uint8_t*)0x7fff001fee0b = t505;
    *(uint8_t*)0x7fff001fee0a = t506;
    *(uint8_t*)0x7fff001fee09 = t507;
    *(uint64_t*)0x7fff001fee08 = v5198;

    // 0x142573be3: shr edx, 0xa
    *(bytes<0>*)<sym> = t508;

    // 0x142573bea: and edx, edi
    *(bytes<0>*)<sym> = t509;

    // 0x142573bf5: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573bff: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573c17: shl esi, 0xa
    *(bytes<0>*)<sym> = t510;

    // 0x142573c1a: or esi, eax
    *(bytes<0>*)<sym> = t511;

    // 0x142573c1c: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = t512;
    *(uint8_t*)0x7fff001fee22 = t513;
    *(uint8_t*)0x7fff001fee21 = t514;
    *(uint32_t*)0x7fff001fee20 = v5420;

    // 0x142573c1f: and r10d, edi
    *(bytes<0>*)<sym> = t509;

    // 0x142573c22: and r11d, edi
    *(bytes<0>*)<sym> = t509;

    // 0x142573c29: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5451;

    // 0x142573c30: shr r12d, 0x14
    *(bytes<0>*)<sym> = t515;

    // 0x142573c38: and r12d, edi
    *(bytes<0>*)<sym> = t516;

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
    *(bytes<0>*)<sym> = t516;

    // 0x142573c98: and edi, eax
    *(bytes<0>*)<sym> = t517;

    // 0x142573c9a: shl eax, 0x14
    *(bytes<0>*)<sym> = t518;

    // 0x142573ca1: and r11d, 0xfffff
    *(bytes<0>*)<sym> = t519;

    // 0x142573ca8: or r11d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x142573cab: mov dword ptr [rbp - 0x10], r11d
    *(uint8_t*)0x7fff001fee23 = t521;
    *(uint8_t*)0x7fff001fee22 = t522;
    *(uint8_t*)0x7fff001fee21 = t523;
    *(uint32_t*)0x7fff001fee20 = v5685;

    // 0x142573cb6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5702;

    // 0x142573cbe: shr eax, 0x1e
    *(bytes<0>*)<sym> = t524;

    // 0x142573cc5: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573cd9: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573ce8: cmp di, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573cfc: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142573d15: movzx eax, al
    *(bytes<0>*)<sym> = t525;
    *(bytes<0>*)<sym> = t526;

    // 0x142573d18: shl eax, 0x1e
    *(bytes<0>*)<sym> = t527;

    // 0x142573d1e: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t528;

    // 0x142573d24: or ecx, eax
    *(bytes<0>*)<sym> = t529;

    // 0x142573d26: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint32_t*)0x7fff001fee20 = v5909;

    // 0x142573dfe: mov byte ptr [rbp - 0x14], bl
    *(uint8_t*)0x7fff001fee1c = 0xa;

    // 0x142573e65: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8415cd062861aaaa;

    // 0x142573e99: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xaa;
    *(uint8_t*)0x7fff001fedae = 0x3e;
    *(uint8_t*)0x7fff001fedad = 0x9f;
    *(uint8_t*)0x7fff001fedac = 0x31;
    *(uint8_t*)0x7fff001fedab = 0xd2;
    *(uint8_t*)0x7fff001fedaa = 0x7a;
    *(uint8_t*)0x7fff001feda9 = 0x49;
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
    *(uint8_t*)0x7fff001fed4f = t533;
    *(uint8_t*)0x7fff001fed4e = t534;
    *(uint8_t*)0x7fff001fed4d = t535;
    *(uint8_t*)0x7fff001fed4c = t536;
    *(uint8_t*)0x7fff001fed4b = t537;
    *(uint8_t*)0x7fff001fed4a = t538;
    *(uint8_t*)0x7fff001fed49 = t539;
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
    *(uint8_t*)0x7fff001fed93 = t530;
    *(uint8_t*)0x7fff001fed92 = t531;
    *(uint8_t*)0x7fff001fed91 = t532;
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
    *(uint8_t*)0x7fff001fed97 = 0xaa;
    *(uint8_t*)0x7fff001fed96 = 0x3e;
    *(uint8_t*)0x7fff001fed95 = 0x9f;
    *(uint8_t*)0x7fff001fed94 = 0x31;
    *(uint8_t*)0x7fff001fed93 = 0xd2;
    *(uint8_t*)0x7fff001fed92 = 0x7a;
    *(uint8_t*)0x7fff001fed91 = 0x49;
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
    *(uint8_t*)0x7fff001ff00f = 0xd2;
    *(uint8_t*)0x7fff001ff00e = 0x39;
    *(uint8_t*)0x7fff001ff00d = 0x8a;
    *(uint8_t*)0x7fff001ff00c = 0x20;
    *(uint8_t*)0x7fff001ff00b = 0xef;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0xa1;
    *(uint64_t*)0x7fff001ff008 = v7223;

    // 0x1425741f5: and r11d, eax
    *(bytes<0>*)<sym> = t540;

    // 0x1425741f8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t541;
    *(uint8_t*)0x7fff001fedf6 = t542;
    *(uint8_t*)0x7fff001fedf5 = t543;
    *(uint8_t*)0x7fff001fedf4 = t544;
    *(uint8_t*)0x7fff001fedf3 = t545;
    *(uint8_t*)0x7fff001fedf2 = t546;
    *(uint8_t*)0x7fff001fedf1 = t547;
    *(uint64_t*)0x7fff001fedf0 = v7350;

    // 0x142574227: mov ecx, eax
    *(bytes<0>*)<sym> = t548;

    // 0x142574290: mov ecx, eax
    *(bytes<0>*)<sym> = t549;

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
    *(bytes<0>*)<sym> = t550;

    // 0x142574391: lea r13d, [rdi + rcx]
    *(bytes<0>*)<sym> = t551;

    // 0x142574395: add r13d, 0x1562190d
    *(bytes<0>*)<sym> = t552;

    // 0x1425743b6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x51;
    *(uint8_t*)0x7fff001fedee = 0xc3;
    *(uint8_t*)0x7fff001feded = 0xa4;
    *(uint8_t*)0x7fff001fedec = 0x50;
    *(uint8_t*)0x7fff001fedeb = 0xa0;
    *(uint8_t*)0x7fff001fedea = 0x92;
    *(uint8_t*)0x7fff001fede9 = 0x93;
    *(uint64_t*)0x7fff001fede8 = v7843;

    // 0x1425743c7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x90;
    *(uint8_t*)0x7fff001fedd6 = 0x36;
    *(uint8_t*)0x7fff001fedd5 = 0xb0;
    *(uint8_t*)0x7fff001fedd4 = 0x48;
    *(uint8_t*)0x7fff001fedd3 = 0x55;
    *(uint8_t*)0x7fff001fedd2 = 0x91;
    *(uint8_t*)0x7fff001fedd1 = 0x99;
    *(uint64_t*)0x7fff001fedd0 = v7863;

    // 0x1425743d8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x91;
    *(uint8_t*)0x7fff001fee0e = 0xba;
    *(uint8_t*)0x7fff001fee0d = 0xc8;
    *(uint8_t*)0x7fff001fee0c = 0x2e;
    *(uint8_t*)0x7fff001fee0b = 0x89;
    *(uint8_t*)0x7fff001fee0a = 0xf3;
    *(uint8_t*)0x7fff001fee09 = 0xc6;
    *(uint64_t*)0x7fff001fee08 = v7883;

    // 0x1425743ef: shl r13d, cl
    *(bytes<0>*)<sym> = t553;

    // 0x1425743f5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t554;
    *(uint8_t*)0x7fff001fee06 = t555;
    *(uint8_t*)0x7fff001fee05 = t556;
    *(uint8_t*)0x7fff001fee04 = t557;
    *(uint8_t*)0x7fff001fee03 = t558;
    *(uint8_t*)0x7fff001fee02 = t559;
    *(uint8_t*)0x7fff001fee01 = t560;
    *(uint64_t*)0x7fff001fee00 = v7932;

    // 0x1425743f9: shr eax, 0x1c
    *(bytes<0>*)<sym> = t561;

    // 0x1425743fc: or r13d, eax
    *(bytes<0>*)<sym> = t562;

    // 0x1425744a2: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = t554;
    *(uint8_t*)0x7fff001fee46 = t555;
    *(uint8_t*)0x7fff001fee45 = t556;
    *(uint8_t*)0x7fff001fee44 = t557;
    *(uint8_t*)0x7fff001fee43 = t558;
    *(uint8_t*)0x7fff001fee42 = t559;
    *(uint8_t*)0x7fff001fee41 = t560;
    *(uint64_t*)0x7fff001fee40 = v7932;

    // 0x1425744a5: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t563;
    *(uint8_t*)0x7fff001fee4e = t564;
    *(uint8_t*)0x7fff001fee4d = t565;
    *(uint8_t*)0x7fff001fee4c = t566;
    *(uint8_t*)0x7fff001fee4b = t567;
    *(uint8_t*)0x7fff001fee4a = t568;
    *(uint8_t*)0x7fff001fee49 = t569;
    *(uint64_t*)0x7fff001fee48 = v8145;

    // 0x1425744ce: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t570;
    *(uint8_t*)0x7fff001fede6 = t571;
    *(uint8_t*)0x7fff001fede5 = t572;
    *(uint8_t*)0x7fff001fede4 = t573;
    *(uint8_t*)0x7fff001fede3 = t574;
    *(uint8_t*)0x7fff001fede2 = t575;
    *(uint8_t*)0x7fff001fede1 = t576;
    *(uint64_t*)0x7fff001fede0 = v8209;

    // 0x142574527: mov ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t577;

    // 0x14257454f: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t578;
    *(uint8_t*)0x7fff001fee76 = t579;
    *(uint8_t*)0x7fff001fee75 = t580;
    *(uint8_t*)0x7fff001fee74 = t581;
    *(uint8_t*)0x7fff001fee73 = t582;
    *(uint8_t*)0x7fff001fee72 = t583;
    *(uint8_t*)0x7fff001fee71 = t584;
    *(uint64_t*)0x7fff001fee70 = v8344;

    // 0x14257457d: mov qword ptr [r11 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t585;
    *(uint8_t*)0x7fff001feece = t586;
    *(uint8_t*)0x7fff001feecd = t587;
    *(uint8_t*)0x7fff001feecc = t588;
    *(uint8_t*)0x7fff001feecb = t589;
    *(uint8_t*)0x7fff001feeca = t590;
    *(uint8_t*)0x7fff001feec9 = t591;
    *(uint64_t*)0x7fff001feec8 = v8381;

    // 0x1425745f8: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t592;
    *(uint8_t*)0x7fff001fef2e = t593;
    *(uint8_t*)0x7fff001fef2d = t594;
    *(uint8_t*)0x7fff001fef2c = t595;
    *(uint8_t*)0x7fff001fef2b = t596;
    *(uint8_t*)0x7fff001fef2a = t597;
    *(uint8_t*)0x7fff001fef29 = t598;
    *(uint64_t*)0x7fff001fef28 = v8496;

    // 0x142574634: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t599;
    *(uint8_t*)0x7fff001fef36 = t600;
    *(uint8_t*)0x7fff001fef35 = t601;
    *(uint8_t*)0x7fff001fef34 = t602;
    *(uint8_t*)0x7fff001fef33 = t603;
    *(uint8_t*)0x7fff001fef32 = t604;
    *(uint8_t*)0x7fff001fef31 = t605;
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
    *(uint8_t*)0x7fff001fef97 = t606;
    *(uint8_t*)0x7fff001fef96 = t607;
    *(uint8_t*)0x7fff001fef95 = t608;
    *(uint8_t*)0x7fff001fef94 = t609;
    *(uint8_t*)0x7fff001fef93 = t610;
    *(uint8_t*)0x7fff001fef92 = t611;
    *(uint8_t*)0x7fff001fef91 = t612;
    *(uint64_t*)0x7fff001fef90 = v8660;

    // 0x14257469e: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t613;
    *(uint8_t*)0x7fff001fef9e = t614;
    *(uint8_t*)0x7fff001fef9d = t615;
    *(uint8_t*)0x7fff001fef9c = t616;
    *(uint8_t*)0x7fff001fef9b = t617;
    *(uint8_t*)0x7fff001fef9a = t618;
    *(uint8_t*)0x7fff001fef99 = t619;
    *(uint64_t*)0x7fff001fef98 = v8691;

    // 0x1425746ed: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t620;
    *(uint8_t*)0x7fff001fefb6 = t621;
    *(uint8_t*)0x7fff001fefb5 = t622;
    *(uint8_t*)0x7fff001fefb4 = t623;
    *(uint8_t*)0x7fff001fefb3 = t624;
    *(uint8_t*)0x7fff001fefb2 = t625;
    *(uint8_t*)0x7fff001fefb1 = t626;
    *(uint64_t*)0x7fff001fefb0 = v8776;

    // 0x142574709: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t627;
    *(uint8_t*)0x7fff001fefde = t628;
    *(uint8_t*)0x7fff001fefdd = t629;
    *(uint8_t*)0x7fff001fefdc = t630;
    *(uint8_t*)0x7fff001fefdb = t631;
    *(uint8_t*)0x7fff001fefda = t632;
    *(uint8_t*)0x7fff001fefd9 = t633;
    *(uint64_t*)0x7fff001fefd8 = v8813;

    // 0x1403ab614: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x1403ab619;

    // 0x1403ab621: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x1403ab625;

    // 0xd2398a20ef73a131: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t634;
    *(uint8_t*)0xd2398a20ef73a131 = t634;

    // 0xd2398a20ef73a133: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t635;
    *(uint8_t*)0xd2398a20ef73a131 = t635;

    // 0xd2398a20ef73a135: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t636;
    *(uint8_t*)0xd2398a20ef73a131 = t636;

    // 0xd2398a20ef73a137: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t637;
    *(uint8_t*)0xd2398a20ef73a131 = t637;

    // 0xd2398a20ef73a139: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t638;
    *(uint8_t*)0xd2398a20ef73a131 = t638;

    // 0xd2398a20ef73a13b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t639;
    *(uint8_t*)0xd2398a20ef73a131 = t639;

    // 0xd2398a20ef73a13d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t640;
    *(uint8_t*)0xd2398a20ef73a131 = t640;

    // 0xd2398a20ef73a13f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t641;
    *(uint8_t*)0xd2398a20ef73a131 = t641;

    // 0xd2398a20ef73a141: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t642;
    *(uint8_t*)0xd2398a20ef73a131 = t642;

    // 0xd2398a20ef73a143: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t643;
    *(uint8_t*)0xd2398a20ef73a131 = t643;

    // 0xd2398a20ef73a145: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t644;
    *(uint8_t*)0xd2398a20ef73a131 = t644;

    // 0xd2398a20ef73a147: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t645;
    *(uint8_t*)0xd2398a20ef73a131 = t645;

    // 0xd2398a20ef73a149: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t646;
    *(uint8_t*)0xd2398a20ef73a131 = t646;

    // 0xd2398a20ef73a14b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t647;
    *(uint8_t*)0xd2398a20ef73a131 = t647;

    // 0xd2398a20ef73a14d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t648;
    *(uint8_t*)0xd2398a20ef73a131 = t648;

    // 0xd2398a20ef73a14f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t649;
    *(uint8_t*)0xd2398a20ef73a131 = t649;

    // 0xd2398a20ef73a151: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t650;
    *(uint8_t*)0xd2398a20ef73a131 = t650;

    // 0xd2398a20ef73a153: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t651;
    *(uint8_t*)0xd2398a20ef73a131 = t651;

    // 0xd2398a20ef73a155: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t652;
    *(uint8_t*)0xd2398a20ef73a131 = t652;

    // 0xd2398a20ef73a157: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t653;
    *(uint8_t*)0xd2398a20ef73a131 = t653;

    // 0xd2398a20ef73a159: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t654;
    *(uint8_t*)0xd2398a20ef73a131 = t654;

    // 0xd2398a20ef73a15b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t655;
    *(uint8_t*)0xd2398a20ef73a131 = t655;

    // 0xd2398a20ef73a15d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t656;
    *(uint8_t*)0xd2398a20ef73a131 = t656;

    // 0xd2398a20ef73a15f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t657;
    *(uint8_t*)0xd2398a20ef73a131 = t657;

    // 0xd2398a20ef73a161: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t658;
    *(uint8_t*)0xd2398a20ef73a131 = t658;

    // 0xd2398a20ef73a163: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t659;
    *(uint8_t*)0xd2398a20ef73a131 = t659;

    // 0xd2398a20ef73a165: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t660;
    *(uint8_t*)0xd2398a20ef73a131 = t660;

    // 0xd2398a20ef73a167: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t661;
    *(uint8_t*)0xd2398a20ef73a131 = t661;

    // 0xd2398a20ef73a169: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t662;
    *(uint8_t*)0xd2398a20ef73a131 = t662;

    // 0xd2398a20ef73a16b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t663;
    *(uint8_t*)0xd2398a20ef73a131 = t663;

    // 0xd2398a20ef73a16d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t664;
    *(uint8_t*)0xd2398a20ef73a131 = t664;

    // 0xd2398a20ef73a16f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t665;
    *(uint8_t*)0xd2398a20ef73a131 = t665;

    // 0xd2398a20ef73a171: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t666;
    *(uint8_t*)0xd2398a20ef73a131 = t666;

    // 0xd2398a20ef73a173: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t667;
    *(uint8_t*)0xd2398a20ef73a131 = t667;

    // 0xd2398a20ef73a175: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t668;
    *(uint8_t*)0xd2398a20ef73a131 = t668;

    // 0xd2398a20ef73a177: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t669;
    *(uint8_t*)0xd2398a20ef73a131 = t669;

    // 0xd2398a20ef73a179: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t670;
    *(uint8_t*)0xd2398a20ef73a131 = t670;

    // 0xd2398a20ef73a17b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t671;
    *(uint8_t*)0xd2398a20ef73a131 = t671;

    // 0xd2398a20ef73a17d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t672;
    *(uint8_t*)0xd2398a20ef73a131 = t672;

    // 0xd2398a20ef73a17f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t673;
    *(uint8_t*)0xd2398a20ef73a131 = t673;

    // 0xd2398a20ef73a181: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t674;
    *(uint8_t*)0xd2398a20ef73a131 = t674;

    // 0xd2398a20ef73a183: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t675;
    *(uint8_t*)0xd2398a20ef73a131 = t675;

    // 0xd2398a20ef73a185: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t676;
    *(uint8_t*)0xd2398a20ef73a131 = t676;
```
