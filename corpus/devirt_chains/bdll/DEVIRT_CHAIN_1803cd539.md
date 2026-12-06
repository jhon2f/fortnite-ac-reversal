# Devirtualized pseudocode — chain bdll_1803cd539

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cd539` |
| seed | `0xdaa04664bdf32ddd` |
| insns_emulated | `4000` |
| expected_insns | `1700` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x45b87cacd9d3d5c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1600 |
| raw mem_writes | 6234 |
| stmts after lifting | 3532 |
| constant-only writes before fold | 2116 |
| constant-only writes after fold  | 2116 |
| byte-stores coalesced | 196 |
| stmts killed by DCE | 1238 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.93 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x45b87cacd9d3d5c6
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2792)
    t2 = (v2819 - v2800)
    t3 = (v2831 + v2823)
    t4 = (v2800 + v2792)
    t5 = (v2970 - v2963)
    t6 = (v2980 + v2972)
    t7 = (v2963 + v2792)
    t8 = (v3019 - v3012)
    t9 = (v3029 + v3021)
   t10 = (v3012 + v2792)
   t11 = (v3141 - v3134)
   t12 = (v3151 + v3143)
   t13 = (v3134 + v2792)
   t14 = (v3201 - v3194)
   t15 = (v3211 + v3203)
   t16 = (v3194 + v2792)
   t17 = (v3291 - v3284)
   t18 = (v3312 + v3304)
   t19 = (v3284 + v2792)
   t20 = (v3403 - v3396)
   t21 = (v3413 + v3405)
   t22 = (v3396 + v2792)
   t23 = (v2792 - v2807)
   t24 = (v3516 + v3495)
   t25 = (v3542 + v3534)
   t26 = (v3554 - v3573)
   t27 = (v3573 + v2807)
   t28 = (v3772 + v3577)
   t29 = (v4582 + v4575)
   t30 = (v4986 - v4979)
   t31 = (v4996 + v4988)
   t32 = (v5043 + v3495)
   t33 = (v5058 + v5050)
   t34 = (v5076 - v5068)
   t35 = (v5092 + v5074)
   t36 = (v5991 + v3495)
   t37 = (v6006 + v5998)
   t38 = (v6016 + v6058)
   t39 = (v6072 - v6058)
   t40 = (v6281 + v6074)
   t41 = concat(extract<63:8>(v6074), 0x1)
   t42 = (v6297 + v6418)
   t43 = (v6624 - v6626)
   t44 = (v6628 + v6615)
   t45 = (v6636 - v6646)
   t46 = (v6663 + v6655)
   t47 = (v6675 + v6646)
   t48 = (v6689 - v6679)
   t49 = (v6704 + v6696)
   t50 = (v6722 - v6679)
   t51 = (v6747 + v6739)
   t52 = (v6679 + v6626)
   t53 = zext<?>(v6813)
   t54 = zext<?>(v6816)
   t55 = (v6824 >> 0x17)
   t56 = concat(0x0, ((v6842 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v6850)
   t58 = (v6859 << 0x17)
   t59 = (v6817 | v6861)
   t60 = (v6875 >> 0x2e)
   t61 = concat(0x0, ((v6896 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v6900)
   t63 = zext<?>(v6908)
   t64 = (v6917 & v6868)
   t65 = (v6909 << 0x2e)
   t66 = (v6919 | v6926)
   t67 = -(v6933)
   t68 = -((v6622 + zext<?>(v7004)))
   t69 = (v7026 + v6933)
   t70 = ((v7036 + v6622) + zext<?>(v7030))
   t71 = (v7046 - v6933)
   t72 = -((v6811 + zext<?>(v7050)))
   t73 = (v7118 - v7022)
   t74 = (v7128 - (v7018 + zext<?>(v7122)))
   t75 = (v7038 + zext<?>(v7148))
   t76 = (v6445 - v6933)
   t77 = -((v6811 + zext<?>(v7181)))
   t78 = (v7179 - v7022)
   t79 = (v7202 - (v7018 + zext<?>(v7225)))
   t80 = (v7231 - zext<?>(v7241))
   t81 = (v7154 + zext<?>(v7267))
   t82 = (v7333 - v7324)
   t83 = (v7343 + v7335)
   t84 = (v7324 + v7210)
   t85 = (v7395 - v7388)
   t86 = (v7405 + v7397)
   t87 = (v7388 + v7210)
   t88 = zext<?>(v9399)
   t89 = zext<?>(v9402)
   t90 = (v9611 - v9613)
   t91 = (v9640 - v9613)
   t92 = (v9613 + v9664)
   t93 = (v9615 - v9664)
   t94 = -(v9664)
   t95 = (v9789 - v9782)
   t96 = (v9799 + v9791)
   t97 = (v9782 + v9833)
   t98 = (v9839 - v9846)
   t99 = (v9862 + v9854)
  t100 = (v9878 - v9846)
  t101 = (v9901 + v9893)
  t102 = (v9801 - v9833)
  t103 = (v9957 + v9949)
  t104 = (v9994 - v9996)
  t105 = (v10040 * v9992)
  t106 = (v10042 - v9996)
  t107 = (v10050 - v10036)
  t108 = (v10036 + v9996)
  t109 = -(v9996)
  t110 = -((v10046 + zext<?>(v10090)))
  t111 = extract<127:64>(zext<?>(v10088))
  t112 = (v10195 | v10187)
  t113 = (v10048 + v10186)
  t114 = ((v10214 + v10128) + zext<?>(v10208))
  t115 = -(v10267)
  t116 = -((v10199 + zext<?>(v10271)))
  t117 = (v10287 - v10186)
  t118 = (v10297 - (v10199 + zext<?>(v10291)))
  t119 = zext<?>(v10307)
  t120 = (v10216 + zext<?>(v10345))
  t121 = (v10279 - zext<?>(v10374))
  t122 = (v10388 + v10372)
  t123 = ((v10398 + v10380) + zext<?>(v10392))
  t124 = (v10353 + zext<?>(v10418))
  t125 = (v10372 + v10088)
  t126 = ((v10380 + v10109) + zext<?>(v10478))
  t127 = (v10484 - zext<?>(v10494))
  t128 = (v10424 + zext<?>(v10535))
  t129 = concat(extract<63:8>(v10078), 0x1)
  t130 = concat(extract<63:8>(v10078), 0x0)
  t131 = -(v10906)
  t132 = -(zext<?>(v10910))
  t133 = (v10938 + v10906)
  t134 = (v10948 + zext<?>(v10942))
  t135 = -(zext<?>(v10973))
  t136 = (v10971 - v10934)
  t137 = (v10979 - (v10930 + zext<?>(v10989)))
  t138 = (v10950 + zext<?>(v11013))
  t139 = (v10908 - v10934)
  t140 = (v10920 - (v10930 + zext<?>(v11029)))
  t141 = (v11035 - zext<?>(v11045))
  t142 = (v11019 + zext<?>(v11069))
  t143 = zext<?>(v11456)
  t144 = zext<?>(v11467)
  t145 = (v11572 * v11570)
  t146 = (v11578 >> 0x20)
  t147 = (v11587 >> 0x3c)
  t148 = (v11580 >> (zext<64>(extract<7:0>(v11589)) & 0x3f))
  t149 = (v11596 ^ v11574)
  t150 = (v11603 * v11570)
  t151 = (v11610 ^ v11568)
  t152 = (v11641 * v11614)
  t153 = -(v11643)
  t154 = (v11659 * v11614)
  t155 = -(v11661)
  t156 = (v11677 * v11614)
  t157 = -(v11679)
  t158 = (v11695 * v11614)
  t159 = (v11701 ^ v11568)
  t160 = (v11703 ^ v11697)
  t161 = (v11717 * v11614)
  t162 = (v11723 - v11719)
  t163 = extract<63:56>(v2059)
  t164 = extract<55:48>(v2059)
  t165 = extract<47:40>(v2059)
  t166 = extract<39:32>(v2059)
  t167 = extract<31:24>(v2059)
  t168 = extract<23:16>(v2059)
  t169 = extract<15:8>(v2059)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2048)
  t185 = extract<55:48>(v2048)
  t186 = extract<47:40>(v2048)
  t187 = extract<39:32>(v2048)
  t188 = extract<31:24>(v2048)
  t189 = extract<23:16>(v2048)
  t190 = extract<15:8>(v2048)
  t191 = extract<63:56>(v2049)
  t192 = extract<55:48>(v2049)
  t193 = extract<47:40>(v2049)
  t194 = extract<39:32>(v2049)
  t195 = extract<31:24>(v2049)
  t196 = extract<23:16>(v2049)
  t197 = extract<15:8>(v2049)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2054)
  t206 = extract<55:48>(v2054)
  t207 = extract<47:40>(v2054)
  t208 = extract<39:32>(v2054)
  t209 = extract<31:24>(v2054)
  t210 = extract<23:16>(v2054)
  t211 = extract<15:8>(v2054)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2247)
  t220 = extract<55:48>(v2247)
  t221 = extract<47:40>(v2247)
  t222 = extract<39:32>(v2247)
  t223 = extract<31:24>(v2247)
  t224 = extract<23:16>(v2247)
  t225 = extract<15:8>(v2247)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2057)
  t241 = extract<55:48>(v2057)
  t242 = extract<47:40>(v2057)
  t243 = extract<39:32>(v2057)
  t244 = extract<31:24>(v2057)
  t245 = extract<23:16>(v2057)
  t246 = extract<15:8>(v2057)
  t247 = extract<63:56>(v2942)
  t248 = extract<55:48>(v2942)
  t249 = extract<47:40>(v2942)
  t250 = extract<39:32>(v2942)
  t251 = extract<31:24>(v2942)
  t252 = extract<23:16>(v2942)
  t253 = extract<15:8>(v2942)
  t254 = extract<63:56>(v3051)
  t255 = extract<55:48>(v3051)
  t256 = extract<47:40>(v3051)
  t257 = extract<39:32>(v3051)
  t258 = extract<31:24>(v3051)
  t259 = extract<23:16>(v3051)
  t260 = extract<15:8>(v3051)
  t261 = extract<63:56>(v3173)
  t262 = extract<55:48>(v3173)
  t263 = extract<47:40>(v3173)
  t264 = extract<39:32>(v3173)
  t265 = extract<31:24>(v3173)
  t266 = extract<23:16>(v3173)
  t267 = extract<15:8>(v3173)
  t268 = extract<63:56>(v3233)
  t269 = extract<55:48>(v3233)
  t270 = extract<47:40>(v3233)
  t271 = extract<39:32>(v3233)
  t272 = extract<31:24>(v3233)
  t273 = extract<23:16>(v3233)
  t274 = extract<15:8>(v3233)
  t275 = extract<63:56>(v2821)
  t276 = extract<55:48>(v2821)
  t277 = extract<47:40>(v2821)
  t278 = extract<39:32>(v2821)
  t279 = extract<31:24>(v2821)
  t280 = extract<23:16>(v2821)
  t281 = extract<15:8>(v2821)
  t282 = extract<63:56>(v3345)
  t283 = extract<55:48>(v3345)
  t284 = extract<47:40>(v3345)
  t285 = extract<39:32>(v3345)
  t286 = extract<31:24>(v3345)
  t287 = extract<23:16>(v3345)
  t288 = extract<15:8>(v3345)
  t289 = extract<63:56>(v2792)
  t290 = extract<55:48>(v2792)
  t291 = extract<47:40>(v2792)
  t292 = extract<39:32>(v2792)
  t293 = extract<31:24>(v2792)
  t294 = extract<23:16>(v2792)
  t295 = extract<15:8>(v2792)
  t296 = extract<63:56>(v3446)
  t297 = extract<55:48>(v3446)
  t298 = extract<47:40>(v3446)
  t299 = extract<39:32>(v3446)
  t300 = extract<31:24>(v3446)
  t301 = extract<23:16>(v3446)
  t302 = extract<15:8>(v3446)
  t303 = extract<63:56>(v3495)
  t304 = extract<55:48>(v3495)
  t305 = extract<47:40>(v3495)
  t306 = extract<39:32>(v3495)
  t307 = extract<31:24>(v3495)
  t308 = extract<23:16>(v3495)
  t309 = extract<15:8>(v3495)
  t310 = extract<63:56>(v3577)
  t311 = extract<55:48>(v3577)
  t312 = extract<47:40>(v3577)
  t313 = extract<39:32>(v3577)
  t314 = extract<31:24>(v3577)
  t315 = extract<23:16>(v3577)
  t316 = extract<15:8>(v3577)
  t317 = extract<63:56>(v4141)
  t318 = extract<55:48>(v4141)
  t319 = extract<47:40>(v4141)
  t320 = extract<39:32>(v4141)
  t321 = extract<31:24>(v4141)
  t322 = extract<23:16>(v4141)
  t323 = extract<15:8>(v4141)
  t324 = extract<63:56>(v4292)
  t325 = extract<55:48>(v4292)
  t326 = extract<47:40>(v4292)
  t327 = extract<39:32>(v4292)
  t328 = extract<31:24>(v4292)
  t329 = extract<23:16>(v4292)
  t330 = extract<15:8>(v4292)
  t331 = extract<63:56>(v4305)
  t332 = extract<55:48>(v4305)
  t333 = extract<47:40>(v4305)
  t334 = extract<39:32>(v4305)
  t335 = extract<31:24>(v4305)
  t336 = extract<23:16>(v4305)
  t337 = extract<15:8>(v4305)
  t338 = extract<63:56>(v4318)
  t339 = extract<55:48>(v4318)
  t340 = extract<47:40>(v4318)
  t341 = extract<39:32>(v4318)
  t342 = extract<31:24>(v4318)
  t343 = extract<23:16>(v4318)
  t344 = extract<15:8>(v4318)
  t345 = extract<63:56>(v4344)
  t346 = extract<55:48>(v4344)
  t347 = extract<47:40>(v4344)
  t348 = extract<39:32>(v4344)
  t349 = extract<31:24>(v4344)
  t350 = extract<23:16>(v4344)
  t351 = extract<15:8>(v4344)
  t352 = extract<63:56>(v4359)
  t353 = extract<55:48>(v4359)
  t354 = extract<47:40>(v4359)
  t355 = extract<39:32>(v4359)
  t356 = extract<31:24>(v4359)
  t357 = extract<23:16>(v4359)
  t358 = extract<15:8>(v4359)
  t359 = extract<63:56>(v4424)
  t360 = extract<55:48>(v4424)
  t361 = extract<47:40>(v4424)
  t362 = extract<39:32>(v4424)
  t363 = extract<31:24>(v4424)
  t364 = extract<23:16>(v4424)
  t365 = extract<15:8>(v4424)
  t366 = extract<63:56>(v5159)
  t367 = extract<55:48>(v5159)
  t368 = extract<47:40>(v5159)
  t369 = extract<39:32>(v5159)
  t370 = extract<31:24>(v5159)
  t371 = extract<23:16>(v5159)
  t372 = extract<15:8>(v5159)
  t373 = extract<63:56>(v5426)
  t374 = extract<55:48>(v5426)
  t375 = extract<47:40>(v5426)
  t376 = extract<39:32>(v5426)
  t377 = extract<31:24>(v5426)
  t378 = extract<23:16>(v5426)
  t379 = extract<15:8>(v5426)
  t380 = extract<63:56>(v6312)
  t381 = extract<55:48>(v6312)
  t382 = extract<47:40>(v6312)
  t383 = extract<39:32>(v6312)
  t384 = extract<31:24>(v6312)
  t385 = extract<23:16>(v6312)
  t386 = extract<15:8>(v6312)
  t387 = extract<63:56>(v6777)
  t388 = extract<55:48>(v6777)
  t389 = extract<47:40>(v6777)
  t390 = extract<39:32>(v6777)
  t391 = extract<31:24>(v6777)
  t392 = extract<23:16>(v6777)
  t393 = extract<15:8>(v6777)
  t394 = extract<31:0>((0x10 + v6622))
  t395 = (v6813 & 0x7fffff)
  t396 = (v6816 - 0x10)
  t397 = (extract<31:0>(v6826) + extract<31:0>(v6848))
  t398 = (v6850 & 0x7fffff)
  t399 = (extract<31:0>(v6898) & extract<31:0>(v6848))
  t400 = (v6900 + extract<31:0>(v6877))
  t401 = extract<63:56>(v7048)
  t402 = extract<55:48>(v7048)
  t403 = extract<47:40>(v7048)
  t404 = extract<39:32>(v7048)
  t405 = extract<31:24>(v7048)
  t406 = extract<23:16>(v7048)
  t407 = extract<15:8>(v7048)
  t408 = extract<63:56>(v6933)
  t409 = extract<55:48>(v6933)
  t410 = extract<47:40>(v6933)
  t411 = extract<39:32>(v6933)
  t412 = extract<31:24>(v6933)
  t413 = extract<23:16>(v6933)
  t414 = extract<15:8>(v6933)
  t415 = extract<63:56>(v7082)
  t416 = extract<55:48>(v7082)
  t417 = extract<47:40>(v7082)
  t418 = extract<39:32>(v7082)
  t419 = extract<31:24>(v7082)
  t420 = extract<23:16>(v7082)
  t421 = extract<15:8>(v7082)
  t422 = extract<63:56>(v7179)
  t423 = extract<55:48>(v7179)
  t424 = extract<47:40>(v7179)
  t425 = extract<39:32>(v7179)
  t426 = extract<31:24>(v7179)
  t427 = extract<23:16>(v7179)
  t428 = extract<15:8>(v7179)
  t429 = extract<63:56>(v7202)
  t430 = extract<55:48>(v7202)
  t431 = extract<47:40>(v7202)
  t432 = extract<39:32>(v7202)
  t433 = extract<31:24>(v7202)
  t434 = extract<23:16>(v7202)
  t435 = extract<15:8>(v7202)
  t436 = extract<63:56>(v7265)
  t437 = extract<55:48>(v7265)
  t438 = extract<47:40>(v7265)
  t439 = extract<39:32>(v7265)
  t440 = extract<31:24>(v7265)
  t441 = extract<23:16>(v7265)
  t442 = extract<15:8>(v7265)
  t443 = extract<63:56>(v7284)
  t444 = extract<55:48>(v7284)
  t445 = extract<47:40>(v7284)
  t446 = extract<39:32>(v7284)
  t447 = extract<31:24>(v7284)
  t448 = extract<23:16>(v7284)
  t449 = extract<15:8>(v7284)
  t450 = extract<63:56>(v7367)
  t451 = extract<55:48>(v7367)
  t452 = extract<47:40>(v7367)
  t453 = extract<39:32>(v7367)
  t454 = extract<31:24>(v7367)
  t455 = extract<23:16>(v7367)
  t456 = extract<15:8>(v7367)
  t457 = extract<63:56>(v7427)
  t458 = extract<55:48>(v7427)
  t459 = extract<47:40>(v7427)
  t460 = extract<39:32>(v7427)
  t461 = extract<31:24>(v7427)
  t462 = extract<23:16>(v7427)
  t463 = extract<15:8>(v7427)
  t464 = concat(0x0, v7284)
  t465 = concat(0x0, v7265)
  t466 = extract<63:56>(v9759)
  t467 = extract<55:48>(v9759)
  t468 = extract<47:40>(v9759)
  t469 = extract<39:32>(v9759)
  t470 = extract<31:24>(v9759)
  t471 = extract<23:16>(v9759)
  t472 = extract<15:8>(v9759)
  t473 = extract<63:56>(v9973)
  t474 = extract<55:48>(v9973)
  t475 = extract<47:40>(v9973)
  t476 = extract<39:32>(v9973)
  t477 = extract<31:24>(v9973)
  t478 = extract<23:16>(v9973)
  t479 = extract<15:8>(v9973)
  t480 = extract<63:56>(v10088)
  t481 = extract<55:48>(v10088)
  t482 = extract<47:40>(v10088)
  t483 = extract<39:32>(v10088)
  t484 = extract<31:24>(v10088)
  t485 = extract<23:16>(v10088)
  t486 = extract<15:8>(v10088)
  t487 = extract<63:56>(v10109)
  t488 = extract<55:48>(v10109)
  t489 = extract<47:40>(v10109)
  t490 = extract<39:32>(v10109)
  t491 = extract<31:24>(v10109)
  t492 = extract<23:16>(v10109)
  t493 = extract<15:8>(v10109)
  t494 = concat(v7284, v7265)
  t495 = extract<7:0>(v7284)
  t496 = extract<63:56>(v10640)
  t497 = extract<55:48>(v10640)
  t498 = extract<47:40>(v10640)
  t499 = extract<39:32>(v10640)
  t500 = extract<31:24>(v10640)
  t501 = extract<23:16>(v10640)
  t502 = extract<15:8>(v10640)
  t503 = extract<63:56>(v10653)
  t504 = extract<55:48>(v10653)
  t505 = extract<47:40>(v10653)
  t506 = extract<39:32>(v10653)
  t507 = extract<31:24>(v10653)
  t508 = extract<23:16>(v10653)
  t509 = extract<15:8>(v10653)
  t510 = extract<63:56>(v10078)
  t511 = extract<55:48>(v10078)
  t512 = extract<47:40>(v10078)
  t513 = extract<39:32>(v10078)
  t514 = extract<31:24>(v10078)
  t515 = extract<23:16>(v10078)
  t516 = extract<15:8>(v10078)
  t517 = extract<63:56>(v10541)
  t518 = extract<55:48>(v10541)
  t519 = extract<47:40>(v10541)
  t520 = extract<39:32>(v10541)
  t521 = extract<31:24>(v10541)
  t522 = extract<23:16>(v10541)
  t523 = extract<15:8>(v10541)
  t524 = extract<63:56>(v10533)
  t525 = extract<55:48>(v10533)
  t526 = extract<47:40>(v10533)
  t527 = extract<39:32>(v10533)
  t528 = extract<31:24>(v10533)
  t529 = extract<23:16>(v10533)
  t530 = extract<15:8>(v10533)
  t531 = extract<63:56>(v11075)
  t532 = extract<55:48>(v11075)
  t533 = extract<47:40>(v11075)
  t534 = extract<39:32>(v11075)
  t535 = extract<31:24>(v11075)
  t536 = extract<23:16>(v11075)
  t537 = extract<15:8>(v11075)
  t538 = extract<63:56>(v11067)
  t539 = extract<55:48>(v11067)
  t540 = extract<47:40>(v11067)
  t541 = extract<39:32>(v11067)
  t542 = extract<31:24>(v11067)
  t543 = extract<23:16>(v11067)
  t544 = extract<15:8>(v11067)
  t545 = concat(v10678, v10679, v10680, v10681, v10682, v10683, v10684, v10685, v10689, v10690, v10691, v10692, v10693, v10694, v10695, v10696)
  t546 = concat(v11084, v11085, v11086, v11087, v11088, v11089, v11090, v11091, v11095, v11096, v11097, v11098, v11099, v11100, v11101, v11102)
  t547 = extract<63:56>(v11430)
  t548 = extract<55:48>(v11430)
  t549 = extract<47:40>(v11430)
  t550 = extract<39:32>(v11430)
  t551 = extract<31:24>(v11430)
  t552 = extract<23:16>(v11430)
  t553 = extract<15:8>(v11430)
  t554 = extract<63:56>(v11434)
  t555 = extract<55:48>(v11434)
  t556 = extract<47:40>(v11434)
  t557 = extract<39:32>(v11434)
  t558 = extract<31:24>(v11434)
  t559 = extract<23:16>(v11434)
  t560 = extract<15:8>(v11434)
  t561 = extract<63:56>(v11450)
  t562 = extract<55:48>(v11450)
  t563 = extract<47:40>(v11450)
  t564 = extract<39:32>(v11450)
  t565 = extract<31:24>(v11450)
  t566 = extract<23:16>(v11450)
  t567 = extract<15:8>(v11450)
  t568 = extract<63:56>(v11408)
  t569 = extract<55:48>(v11408)
  t570 = extract<47:40>(v11408)
  t571 = extract<39:32>(v11408)
  t572 = extract<31:24>(v11408)
  t573 = extract<23:16>(v11408)
  t574 = extract<15:8>(v11408)
  t575 = extract<63:56>(v11465)
  t576 = extract<55:48>(v11465)
  t577 = extract<47:40>(v11465)
  t578 = extract<39:32>(v11465)
  t579 = extract<31:24>(v11465)
  t580 = extract<23:16>(v11465)
  t581 = extract<15:8>(v11465)
  t582 = extract<63:56>(v11442)
  t583 = extract<55:48>(v11442)
  t584 = extract<47:40>(v11442)
  t585 = extract<39:32>(v11442)
  t586 = extract<31:24>(v11442)
  t587 = extract<23:16>(v11442)
  t588 = extract<15:8>(v11442)
  t589 = extract<7:0>(v11719)
  t590 = (0x2 * extract<7:0>(v11719))
  t591 = (0x3 * extract<7:0>(v11719))
  t592 = (0x4 * extract<7:0>(v11719))
  t593 = (0x5 * extract<7:0>(v11719))
  t594 = (0x6 * extract<7:0>(v11719))
  t595 = (0x7 * extract<7:0>(v11719))
  t596 = (0x8 * extract<7:0>(v11719))
  t597 = (0x9 * extract<7:0>(v11719))
  t598 = (0xa * extract<7:0>(v11719))
  t599 = (0xb * extract<7:0>(v11719))
  t600 = (0xc * extract<7:0>(v11719))
  t601 = (0xd * extract<7:0>(v11719))
  t602 = (0xe * extract<7:0>(v11719))
  t603 = (0xf * extract<7:0>(v11719))
  t604 = (0x10 * extract<7:0>(v11719))
  t605 = (0x11 * extract<7:0>(v11719))
  t606 = (0x12 * extract<7:0>(v11719))
  t607 = (0x13 * extract<7:0>(v11719))
  t608 = (0x14 * extract<7:0>(v11719))
  t609 = (0x15 * extract<7:0>(v11719))
  t610 = (0x16 * extract<7:0>(v11719))
  t611 = (0x17 * extract<7:0>(v11719))
  t612 = (0x18 * extract<7:0>(v11719))
  t613 = (0x19 * extract<7:0>(v11719))
  t614 = (0x1a * extract<7:0>(v11719))
  t615 = (0x1b * extract<7:0>(v11719))
  t616 = (0x1c * extract<7:0>(v11719))
  t617 = (0x1d * extract<7:0>(v11719))
  t618 = (0x1e * extract<7:0>(v11719))
  t619 = (0x1f * extract<7:0>(v11719))
  t620 = (0x20 * extract<7:0>(v11719))
  t621 = (0x21 * extract<7:0>(v11719))
  t622 = (0x22 * extract<7:0>(v11719))
  t623 = (0x23 * extract<7:0>(v11719))
  t624 = (0x24 * extract<7:0>(v11719))
  t625 = (0x25 * extract<7:0>(v11719))
  t626 = (0x26 * extract<7:0>(v11719))
  t627 = (0x27 * extract<7:0>(v11719))
  t628 = (0x28 * extract<7:0>(v11719))
  t629 = (0x29 * extract<7:0>(v11719))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c96ef5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181330cdc: mov rbp, rsp
    rbp = v2770;

    // 0x181330ce6: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x181330cee: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x181330cf6: mov r14, r12
    r14 = v2673;

    // 0x181330d0d: mov rcx, r10
    rcx = v2807;

    // 0x181330d10: sub rcx, r8
    rcx = t1;

    // 0x181330d13: mov rax, rcx
    rax = v2811;

    // 0x181330d16: mov rsi, rcx
    rsi = v2811;

    // 0x181330d19: sub rax, rbx
    rax = t2;

    // 0x181330d26: add rcx, rax
    rcx = t3;

    // 0x181330d52: mov r9, rdi
    r9 = v2888;

    // 0x181330d75: mov rdx, rax
    rdx = v2926;

    // 0x181330d78: add rbx, r8
    rbx = t4;

    // 0x181330d7b: add rbx, rcx
    rbx = v2934;

    // 0x181330d8f: mov rax, rsi
    rax = v2821;

    // 0x181330d92: sub rax, r12
    rax = t5;

    // 0x181330d9f: add rcx, rax
    rcx = t6;

    // 0x181330da6: add r12, r8
    r12 = t7;

    // 0x181330da9: add r12, rcx
    r12 = v2994;

    // 0x181330db9: mov rax, rsi
    rax = v2821;

    // 0x181330dbc: sub rax, rdi
    rax = t8;

    // 0x181330dc9: add rcx, rax
    rcx = t9;

    // 0x181330dd0: add rdi, r8
    rdi = t10;

    // 0x181330dd3: add rdi, rcx
    rdi = v3043;

    // 0x181330dea: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2234;

    // 0x181330e1d: mov rax, rsi
    rax = v2821;

    // 0x181330e20: sub rax, rdi
    rax = t11;

    // 0x181330e2d: add rcx, rax
    rcx = t12;

    // 0x181330e34: add rdi, r8
    rdi = t13;

    // 0x181330e37: add rdi, rcx
    rdi = v3165;

    // 0x181330e4e: mov rax, rsi
    rax = v2821;

    // 0x181330e51: sub rax, rdi
    rax = t14;

    // 0x181330e5e: add rcx, rax
    rcx = t15;

    // 0x181330e65: add rdi, r8
    rdi = t16;

    // 0x181330e68: add rdi, rcx
    rdi = v3225;

    // 0x181330ea0: mov rax, rsi
    rax = v2821;

    // 0x181330eaa: sub rax, rdi
    rax = t17;

    // 0x181330eb7: add rcx, rax
    rcx = t18;

    // 0x181330ec5: add rdi, r8
    rdi = t19;

    // 0x181330ec8: add rdi, rcx
    rdi = v3337;

    // 0x181330f00: mov rax, rsi
    rax = v2821;

    // 0x181330f03: sub rax, rdi
    rax = t20;

    // 0x181330f10: add rcx, rax
    rcx = t21;

    // 0x181330f1e: add rdi, r8
    rdi = t22;

    // 0x181330f21: add rdi, rcx
    rdi = v3438;

    // 0x181330f4c: sub r8, r10
    r8 = t23;

    // 0x181330f64: add rax, r8
    rax = t24;

    // 0x181330f71: add r13, rax
    r13 = t25;

    // 0x181330f74: mov rax, r10
    rax = v2807;

    // 0x181330f81: imul r13, r9
    r13 = v3544;

    // 0x181330f85: sub rax, r13
    rax = t26;

    // 0x181330f8c: add r13, r10
    r13 = t27;

    // 0x181330f8f: mov r9, qword ptr [r14 + 0x170]
    r9 = v2411;

    // 0x181330fae: mov rdx, r9
    rdx = v3604;

    // 0x181330fd6: or rdi, rax
    rdi = v3630;

    // 0x181330fdc: mov rax, r9
    rax = v3604;

    // 0x181331001: or rdi, rax
    rdi = v3765;

    // 0x18133100e: mov r11, r9
    r11 = v3604;

    // 0x181331011: xor r11, r8
    r11 = v3779;

    // 0x181331018: mov rax, r11
    rax = v3790;

    // 0x18133102a: mov rdx, r11
    rdx = v3790;

    // 0x181331049: mov r14, r9
    r14 = v3604;

    // 0x18133104c: xor r14, r11
    r14 = v3851;

    // 0x181331053: mov rax, r14
    rax = v3862;

    // 0x18133105a: mov r8, r14
    r8 = v3862;

    // 0x181331089: mov rax, r9
    rax = v3604;

    // 0x18133108c: xor rax, rsi
    rax = v3922;

    // 0x181331093: mov rdx, rax
    rdx = v3933;

    // 0x18133109a: mov r14, rax
    r14 = v3933;

    // 0x1813310af: xor r14, rax
    r14 = v3933;

    // 0x1813310d0: add rdi, qword ptr [rbp - 0x10]
    rdi = t28;

    // 0x1813310e8: mov rax, r9
    rax = v3604;

    // 0x1813310eb: xor rax, rsi
    rax = v4031;

    // 0x1813310f2: mov rdx, rax
    rdx = v4042;

    // 0x1813310f9: mov r11, rax
    r11 = v4042;

    // 0x181331104: shr r11, cl
    r11 = v4059;

    // 0x181331131: add r15, rdi
    r15 = v4007;

    // 0x181331139: add r13, r15
    r13 = v3596;

    // 0x18133114f: mov r10, qword ptr [rbp - 0x70]
    r10 = v2794;

    // 0x181331162: mov rsi, r9
    rsi = v3604;

    // 0x181331171: mov rcx, r9
    rcx = v3604;

    // 0x181331196: mov r13, qword ptr [rbp - 0x198]
    r13 = v2796;

    // 0x18133119d: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1813311a8: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x1813311b3: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x1813311c1: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v2055;

    // 0x1813311cf: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2398;

    // 0x1813311dd: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2247;

    // 0x1813311f2: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x181331238: mov rcx, qword ptr [r13 + 0x178]
    rcx = v2057;

    // 0x181331269: mov r8, qword ptr [rbp - 0x50]
    r8 = v2942;

    // 0x18133127e: or rbx, rax
    rbx = v4212;

    // 0x181331284: mov rax, rsi
    rax = v4194;

    // 0x1813312b9: or rbx, rax
    rbx = v4568;

    // 0x1813312bc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3577;

    // 0x1813312c0: add rdi, rbx
    rdi = t29;

    // 0x1813312d7: mov r9, rsi
    r9 = v4194;

    // 0x1813312da: xor r9, rdx
    r9 = v4602;

    // 0x1813312e1: mov rax, r9
    rax = v4613;

    // 0x1813312eb: mov r13, r10
    r13 = v4169;

    // 0x1813312f6: mov rbx, r9
    rbx = v4613;

    // 0x181331307: xor rbx, r9
    rbx = v4613;

    // 0x181331318: mov r11, rsi
    r11 = v4194;

    // 0x18133131b: xor r11, rdx
    r11 = v4678;

    // 0x181331322: mov rax, r11
    rax = v4689;

    // 0x181331329: mov r9, r11
    r9 = v4689;

    // 0x181331337: xor r9, r11
    r9 = v4689;

    // 0x181331358: mov rbx, rsi
    rbx = v4194;

    // 0x18133135b: xor rbx, rdx
    rbx = v4749;

    // 0x181331362: mov rax, rbx
    rax = v4760;

    // 0x181331369: mov r14, rbx
    r14 = v4760;

    // 0x18133137b: xor r14, rbx
    r14 = v4760;

    // 0x1813313a4: mov r11, rsi
    r11 = v4194;

    // 0x1813313a7: xor r11, rdx
    r11 = v4840;

    // 0x1813313ae: mov rax, r11
    rax = v4851;

    // 0x1813313b5: mov r14, r11
    r14 = v4851;

    // 0x1813313cd: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3051;

    // 0x1813313d4: mov r8, qword ptr [rbp - 0x48]
    r8 = v3113;

    // 0x1813313dc: xor r14, r11
    r14 = v4851;

    // 0x181331401: mov r14, rax
    r14 = v4933;

    // 0x181331408: add r12, rdi
    r12 = v4584;

    // 0x18133140b: sub r12, r15
    r12 = v4957;

    // 0x18133140e: mov r11, r12
    r11 = v4965;

    // 0x18133141b: mov r15, r13
    r15 = v4628;

    // 0x181331421: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4424;

    // 0x181331425: sub rcx, rax
    rcx = t30;

    // 0x181331432: add rdx, rcx
    rdx = t31;

    // 0x181331442: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2858;

    // 0x18133144a: add r9, rdx
    r9 = v5008;

    // 0x181331461: add rax, qword ptr [rbp - 0x20]
    rax = t32;

    // 0x18133146f: add rdx, rax
    rdx = t33;

    // 0x181331472: imul rdx, qword ptr [rbp - 0x80]
    rdx = v5060;

    // 0x181331477: mov rax, rsi
    rax = v4194;

    // 0x181331484: sub rax, rdx
    rax = t34;

    // 0x181331487: mov r9, rdx
    r9 = v5068;

    // 0x181331491: sub r10, rsi
    r10 = v5094;

    // 0x181331494: mov rbx, rsi
    rbx = v4194;

    // 0x18133149e: mov r8, qword ptr [rbp - 0x28]
    r8 = v4107;

    // 0x1813314a2: mov rdx, r8
    rdx = v5117;

    // 0x1813314a9: add rdx, rax
    rdx = v5084;

    // 0x1813314b0: add r10, rax
    r10 = v5084;

    // 0x1813314b3: add r9, rcx
    r9 = t35;

    // 0x1813314ba: mov rcx, rdi
    rcx = v5016;

    // 0x1813314bd: add r9, rdx
    r9 = v5145;

    // 0x1813314c4: sub r10, rdx
    r10 = v5137;

    // 0x1813314ee: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3079;

    // 0x18133150f: mov r14, rcx
    r14 = v5157;

    // 0x181331512: sub r9, rdx
    r9 = v5241;

    // 0x181331522: add rdx, rax
    rdx = v5207;

    // 0x181331532: mov rax, qword ptr [rbp - 0x38]
    rax = v4179;

    // 0x18133153a: add rsi, rdi
    rsi = v5283;

    // 0x181331566: mov r12, qword ptr [rbp - 0x60]
    r12 = v3639;

    // 0x181331576: or rdi, rdx
    rdi = v5352;

    // 0x18133157e: mov r13, qword ptr [rbp - 0x18]
    r13 = v3720;

    // 0x181331593: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3173;

    // 0x18133159a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4318;

    // 0x1813315b9: or rdi, rdx
    rdi = v5450;

    // 0x1813315c3: mov rdx, rcx
    rdx = v5464;

    // 0x1813315d7: add rdx, rdi
    rdx = v5478;

    // 0x1813315ee: mov r14, qword ptr [rbp - 0x58]
    r14 = v4221;

    // 0x1813315f6: mov r10, r9
    r10 = v5530;

    // 0x1813315fd: or rax, r10
    rax = v5504;

    // 0x18133160d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4514;

    // 0x18133162c: or rax, rdi
    rax = v5585;

    // 0x18133163a: add rcx, rax
    rcx = v5607;

    // 0x18133163d: mov rsi, rcx
    rsi = v5619;

    // 0x18133164f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4179;

    // 0x181331657: sub rsi, rdx
    rsi = v5627;

    // 0x18133166d: mov rax, qword ptr [rbp - 0x98]
    rax = v4194;

    // 0x181331690: mov r11, r10
    r11 = v5750;

    // 0x181331697: or r9, r11
    r9 = v5726;

    // 0x1813316bf: or r9, r11
    r9 = v5808;

    // 0x1813316c9: mov rdi, r10
    rdi = v5822;

    // 0x1813316d9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4107;

    // 0x1813316e1: add rdi, r9
    rdi = v5836;

    // 0x1813316e4: mov r12, qword ptr [rbp - 0x78]
    r12 = v2858;

    // 0x181331707: or rax, r9
    rax = v5866;

    // 0x18133172d: or rax, r9
    rax = v5943;

    // 0x181331730: mov rsi, r10
    rsi = v5822;

    // 0x181331739: mov r13, qword ptr [rbp - 0x10]
    r13 = v4933;

    // 0x181331741: add rsi, rax
    rsi = v5967;

    // 0x181331751: add rax, qword ptr [rbp - 0x20]
    rax = t36;

    // 0x18133175f: add r9, rax
    r9 = t37;

    // 0x181331762: mov rax, r11
    rax = v5834;

    // 0x181331765: add rdx, r11
    rdx = v5834;

    // 0x18133176f: sub rsi, rdi
    rsi = v5981;

    // 0x181331772: lea rdx, [rdi + r11]
    rdx = v5834;

    // 0x18133177a: imul r9, qword ptr [rbp - 0x80]
    r9 = v6008;

    // 0x18133177f: add rax, r9
    rax = t38;

    // 0x181331782: mov r11, rax
    r11 = v6062;

    // 0x181331785: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3554;

    // 0x18133178c: sub rbx, r9
    rbx = t39;

    // 0x18133178f: mov r14, qword ptr [rbp - 0x38]
    r14 = v4179;

    // 0x1813317c9: mov rax, qword ptr [rbp - 0x98]
    rax = v4194;

    // 0x1813317df: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3639;

    // 0x1813317ec: or rax, rdi
    rax = v6167;

    // 0x1813317f2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3720;

    // 0x18133180e: or rax, rdx
    rax = v6233;

    // 0x181331815: mov rdx, r10
    rdx = v5822;

    // 0x18133181f: add rdx, rax
    rdx = v6249;

    // 0x181331822: add rdx, rbx
    rdx = t40;

    // 0x181331825: mov rax, rbx
    rax = v6074;

    // 0x181331833: add r11, rdx
    r11 = v6070;

    // 0x181331843: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4221;

    // 0x181331849: mov r9, rcx
    r9 = v6350;

    // 0x181331850: or rsi, r9
    rsi = v6301;

    // 0x181331859: sete bl
    rbx = t41;

    // 0x181331862: mov r8, rsi
    r8 = v6367;

    // 0x18133187a: or r8, rsi
    r8 = v6402;

    // 0x181331884: add rax, r8
    rax = t42;

    // 0x181331887: mov r11, r8
    r11 = v6418;

    // 0x181331891: add r10, rax
    r10 = v6437;

    // 0x181331894: sub r10, rdx
    r10 = v6458;

    // 0x181331897: mov r8, r10
    r8 = v6466;

    // 0x1813318c1: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3079;

    // 0x1813318e2: sub rsi, rax
    rsi = v6531;

    // 0x18133190a: add rax, rsi
    rax = v6563;

    // 0x18133190d: add rax, rdx
    rax = v6586;

    // 0x181331924: mov rax, qword ptr [rbp - 0x158]
    rax = v2792;

    // 0x18133192b: mov rdx, rax
    rdx = v6622;

    // 0x18133192e: mov r9, qword ptr [rbp - 0x138]
    r9 = v4331;

    // 0x181331935: sub rdx, r9
    rdx = t43;

    // 0x181331938: add rdx, rcx
    rdx = t44;

    // 0x181331948: mov rsi, r15
    rsi = v4977;

    // 0x18133194b: sub rdx, rcx
    rdx = t45;

    // 0x181331958: add rdi, rdx
    rdi = t46;

    // 0x18133195b: mov r15, qword ptr [rbp - 0x80]
    r15 = v2888;

    // 0x18133195f: imul rdi, r15
    rdi = v6665;

    // 0x181331963: add rdi, rcx
    rdi = t47;

    // 0x181331973: sub rcx, rdi
    rcx = t48;

    // 0x181331980: add rdx, rcx
    rdx = t49;

    // 0x181331987: mov r13, r12
    r13 = v5858;

    // 0x181331997: mov r10, rsi
    r10 = v6653;

    // 0x18133199a: sub rcx, rdi
    rcx = t50;

    // 0x18133199d: sub rcx, rdx
    rcx = v6731;

    // 0x1813319aa: add rsi, rcx
    rsi = t51;

    // 0x1813319ad: add rdi, r9
    rdi = t52;

    // 0x1813319b0: add rdi, rdx
    rdi = v6757;

    // 0x1813319b7: add rdi, rsi
    rdi = v6765;

    // 0x1813319cc: mov r14, rax
    r14 = v6622;

    // 0x1813319cf: lea ecx, [rax + 0x10]
    rcx = t53;

    // 0x1813319d2: and ecx, 0x7fffff
    rcx = t54;

    // 0x1813319d8: mov rdx, rax
    rdx = v6622;

    // 0x1813319db: shr rdx, 0x17
    rdx = t55;

    // 0x1813319e4: setb sil
    rsi = t56;

    // 0x1813319e8: add edx, esi
    rdx = t57;

    // 0x1813319ea: mov rdi, rdx
    rdi = v6851;

    // 0x1813319ed: shl rdi, 0x17
    rdi = t58;

    // 0x1813319f1: or rcx, rdi
    rcx = t59;

    // 0x1813319f4: mov rdi, rax
    rdi = v6622;

    // 0x1813319f7: shr rdi, 0x2e
    rdi = t60;

    // 0x181331a04: sete r8b
    r8 = t61;

    // 0x181331a08: and r8d, esi
    r8 = t62;

    // 0x181331a0b: add r8d, edi
    r8 = t63;

    // 0x181331a18: and rbx, rcx
    rbx = t64;

    // 0x181331a1b: shl r8, 0x2e
    r8 = t65;

    // 0x181331a1f: or rbx, r8
    rbx = t66;

    // 0x181331a5a: sub rdi, rbx
    rdi = t67;

    // 0x181331a5d: sbb rsi, rax
    rsi = t68;

    // 0x181331a60: imul rsi, r15
    rsi = v7010;

    // 0x181331a64: imul rdi, r15
    rdi = v7002;

    // 0x181331a68: mov rcx, rdi
    rcx = v7022;

    // 0x181331a6b: add rcx, rbx
    rcx = t69;

    // 0x181331a6e: mov rdx, rsi
    rdx = v7018;

    // 0x181331a71: adc rdx, rax
    rdx = t70;

    // 0x181331a74: mov r15, qword ptr [rbp - 0x68]
    r15 = v6249;

    // 0x181331a78: sub r15, rbx
    r15 = t71;

    // 0x181331a89: mov rax, qword ptr [rbp - 0x98]
    rax = v4194;

    // 0x181331a90: mov r12, rax
    r12 = v7078;

    // 0x181331a93: sbb r12, r14
    r12 = t72;

    // 0x181331aa7: mov r9, qword ptr [rbp - 0x118]
    r9 = v3233;

    // 0x181331aae: mov r10, qword ptr [rbp - 0x108]
    r10 = v3263;

    // 0x181331ab9: mov r8, r15
    r8 = v7048;

    // 0x181331abc: sub r8, rdi
    r8 = t73;

    // 0x181331abf: mov r9, r12
    r9 = v7082;

    // 0x181331ac2: sbb r9, rsi
    r9 = t74;

    // 0x181331acd: add rcx, r8
    rcx = v7028;

    // 0x181331ad0: adc rdx, r9
    rdx = t75;

    // 0x181331add: mov r15, qword ptr [rbp - 0x100]
    r15 = v3345;

    // 0x181331ae4: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3375;

    // 0x181331aef: sub r11, rbx
    r11 = t76;

    // 0x181331af9: mov r10, rax
    r10 = v7078;

    // 0x181331afc: mov r15, rax
    r15 = v7078;

    // 0x181331aff: sbb r10, r14
    r10 = t77;

    // 0x181331b02: mov r12, r14
    r12 = v6811;

    // 0x181331b0c: sub r11, rdi
    r11 = t78;

    // 0x181331b0f: sbb r10, rsi
    r10 = t79;

    // 0x181331b12: sub r11, r8
    r11 = v7223;

    // 0x181331b15: sbb r10, r9
    r10 = t80;

    // 0x181331b18: mov r14, qword ptr [rbp - 0x38]
    r14 = v4179;

    // 0x181331b24: add r11, rcx
    r11 = v7146;

    // 0x181331b2e: adc r10, rdx
    r10 = t81;

    // 0x181331b42: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3446;

    // 0x181331b49: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3476;

    // 0x181331b5e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2794;

    // 0x181331b65: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2821;

    // 0x181331b6c: mov rcx, rsi
    rcx = v7331;

    // 0x181331b6f: sub rcx, rax
    rcx = t82;

    // 0x181331b7c: add rdx, rcx
    rdx = t83;

    // 0x181331b7f: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2932;

    // 0x181331b8a: add rax, r12
    rax = t84;

    // 0x181331b8d: add rax, rdx
    rax = v7359;

    // 0x181331ba4: mov rdx, rsi
    rdx = v7331;

    // 0x181331ba7: sub rdx, rax
    rdx = t85;

    // 0x181331bb4: add rcx, rdx
    rcx = t86;

    // 0x181331bbb: add rax, r12
    rax = t87;

    // 0x181331bbe: add rax, rcx
    rax = v7419;

    // 0x181331bf3: mov r8, r15
    r8 = v7200;

    // 0x181331bf6: xor r8, rdx
    r8 = v7476;

    // 0x181331bfd: mov rsi, r8
    rsi = v7487;

    // 0x181331c06: mov r12, rbx
    r12 = v7322;

    // 0x181331c11: mov r9, r8
    r9 = v7487;

    // 0x181331c2b: mov r11, r15
    r11 = v7200;

    // 0x181331c2e: xor r11, r10
    r11 = v7546;

    // 0x181331c35: mov rsi, r11
    rsi = v7557;

    // 0x181331c3c: mov r8, r11
    r8 = v7557;

    // 0x181331c61: mov r11, r15
    r11 = v7200;

    // 0x181331c64: xor r11, r10
    r11 = v7612;

    // 0x181331c6b: mov rsi, r11
    rsi = v7623;

    // 0x181331c72: mov r14, r11
    r14 = v7623;

    // 0x181331ca8: mov rbx, rax
    rbx = v7701;

    // 0x181331cbc: mov r10, r15
    r10 = v7200;

    // 0x181331cbf: xor r10, rsi
    r10 = v7716;

    // 0x181331cc6: mov r8, r10
    r8 = v7727;

    // 0x181331ccd: mov r11, r10
    r11 = v7727;

    // 0x181331d04: mov r10, r15
    r10 = v7200;

    // 0x181331d07: xor r10, rsi
    r10 = v7794;

    // 0x181331d0e: mov r8, r10
    r8 = v7805;

    // 0x181331d15: mov r11, r10
    r11 = v7805;

    // 0x181331d23: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4141;

    // 0x181331d2a: mov rax, qword ptr [rbp - 0xa8]
    rax = v5022;

    // 0x181331d31: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5316;

    // 0x181331d71: mov rsi, r15
    rsi = v7200;

    // 0x181331d74: xor rsi, r11
    rsi = v7910;

    // 0x181331d7b: mov r8, rsi
    r8 = v7921;

    // 0x181331d82: mov rbx, r12
    rbx = v7502;

    // 0x181331d8f: mov r10, rsi
    r10 = v7921;

    // 0x181331daa: mov r12, r15
    r12 = v7200;

    // 0x181331dad: xor r12, r14
    r12 = v7980;

    // 0x181331db4: mov r8, r12
    r8 = v7991;

    // 0x181331dbb: mov rsi, r12
    rsi = v7991;

    // 0x181331de1: mov r14, r15
    r14 = v7200;

    // 0x181331de4: xor r14, r11
    r14 = v8046;

    // 0x181331deb: mov r8, r14
    r8 = v8057;

    // 0x181331df2: mov r12, r14
    r12 = v8057;

    // 0x181331e0d: mov r8, rax
    r8 = v8092;

    // 0x181331e46: mov rax, qword ptr [rbp - 0x80]
    rax = v2888;

    // 0x181331e5a: sub r9, rdx
    r9 = v8196;

    // 0x181331e5d: imul r9, rcx
    r9 = v8198;

    // 0x181331e61: mov rcx, r8
    rcx = v8099;

    // 0x181331e75: mov r14, r15
    r14 = v7200;

    // 0x181331e78: xor r14, r10
    r14 = v8221;

    // 0x181331e7f: mov r8, r14
    r8 = v8232;

    // 0x181331e86: mov r12, r14
    r12 = v8232;

    // 0x181331ec7: mov r12, r15
    r12 = v7200;

    // 0x181331eca: xor r12, r11
    r12 = v8321;

    // 0x181331ed1: mov r8, r12
    r8 = v8332;

    // 0x181331ed8: mov r14, r12
    r14 = v8332;

    // 0x181331ef0: add r9, rdx
    r9 = v8206;

    // 0x181331f17: mov r8, r15
    r8 = v7200;

    // 0x181331f1a: xor r8, rdx
    r8 = v8429;

    // 0x181331f21: mov rdi, r8
    rdi = v8440;

    // 0x181331f28: mov rsi, r8
    rsi = v8440;

    // 0x181331f41: add r11, r9
    r11 = v8383;

    // 0x181331f59: mov r9, r15
    r9 = v7200;

    // 0x181331f5c: xor r9, r8
    r9 = v8509;

    // 0x181331f63: mov rdi, r9
    rdi = v8520;

    // 0x181331f6a: mov rdx, r9
    rdx = v8520;

    // 0x181331f81: mov r10, qword ptr [rbp - 0x78]
    r10 = v2858;

    // 0x181331fa3: mov r13, rdi
    r13 = v8598;

    // 0x181331fbc: mov r14, rdi
    r14 = v8628;

    // 0x181331fd0: mov r8, r15
    r8 = v7200;

    // 0x181331fd3: xor r8, rsi
    r8 = v8643;

    // 0x181331fda: mov rdi, r8
    rdi = v8654;

    // 0x181331fe1: mov r9, r8
    r9 = v8654;

    // 0x181332016: mov r8, r15
    r8 = v7200;

    // 0x181332019: xor r8, rsi
    r8 = v8721;

    // 0x181332020: mov rdi, r8
    rdi = v8732;

    // 0x181332027: mov r9, r8
    r9 = v8732;

    // 0x181332035: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5159;

    // 0x181332039: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5297;

    // 0x18133203d: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5331;

    // 0x181332048: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5685;

    // 0x181332055: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v6018;

    // 0x181332081: mov rax, qword ptr [rbp - 0x1e0]
    rax = v6101;

    // 0x181332088: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v6144;

    // 0x1813320a6: mov r9, r15
    r9 = v7200;

    // 0x1813320a9: xor r9, r8
    r9 = v8858;

    // 0x1813320b0: mov rax, r9
    rax = v8869;

    // 0x1813320b7: mov r11, r9
    r11 = v8869;

    // 0x1813320c5: mov rax, qword ptr [rbp - 0x20]
    rax = v6045;

    // 0x1813320c9: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v6084;

    // 0x1813320d3: mov rax, qword ptr [rbp - 0x28]
    rax = v6312;

    // 0x1813320d7: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v6594;

    // 0x1813320de: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v6796;

    // 0x1813320f7: mov rdx, r11
    rdx = v8941;

    // 0x1813320fa: mov r12, qword ptr [rbp - 0x18]
    r12 = v8479;

    // 0x181332101: mov rbx, r13
    rbx = v8602;

    // 0x18133210b: sub rdx, r13
    rdx = v8963;

    // 0x181332118: mov r9, r15
    r9 = v7200;

    // 0x18133211b: xor r9, r11
    r9 = v8992;

    // 0x181332122: mov rax, r9
    rax = v9003;

    // 0x181332129: mov rdi, r9
    rdi = v9003;

    // 0x181332152: mov r8, r15
    r8 = v7200;

    // 0x181332155: xor r8, rdx
    r8 = v9048;

    // 0x18133215c: mov r10, r8
    r10 = v9059;

    // 0x181332163: mov rax, r8
    rax = v9059;

    // 0x181332172: xor rdi, r9
    rdi = v9003;

    // 0x181332179: xor rax, r8
    rax = v9059;

    // 0x18133218f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x181332193: mov r11, qword ptr [rbp - 0x38]
    r11 = v4179;

    // 0x18133219e: add rdx, r12
    rdx = v8961;

    // 0x1813321df: mov r9, r15
    r9 = v7200;

    // 0x1813321e2: xor r9, rsi
    r9 = v9221;

    // 0x1813321e9: mov rax, r9
    rax = v9232;

    // 0x1813321f0: mov r10, r9
    r10 = v9232;

    // 0x1813321fe: xor r10, r9
    r10 = v9232;

    // 0x181332233: mov r10, r15
    r10 = v7200;

    // 0x181332236: xor r10, rsi
    r10 = v9320;

    // 0x18133223d: mov rax, r10
    rax = v9331;

    // 0x181332244: mov r11, r10
    r11 = v9331;

    // 0x181332252: xor r11, r10
    r11 = v9331;

    // 0x18133226c: movsd xmm1, qword ptr [rbp - 0x1b8]
    zmm1 = t88;

    // 0x181332274: movsd xmm0, qword ptr [rbp - 0x1c0]
    zmm0 = t89;

    // 0x181332291: mov r11, r15
    r11 = v7200;

    // 0x181332294: xor r11, rbx
    r11 = v9414;

    // 0x18133229b: mov rax, r11
    rax = v9425;

    // 0x1813322a2: mov rsi, r11
    rsi = v9425;

    // 0x1813322b9: mov r9, rax
    r9 = v9467;

    // 0x1813322bc: xor rsi, r11
    rsi = v9425;

    // 0x1813322ca: mov rax, rsi
    rax = v9487;

    // 0x1813322d1: sub rax, qword ptr [rbp - 0x1a8]
    rax = v9507;

    // 0x1813322d8: sub rax, r13
    rax = v9515;

    // 0x1813322db: sub rax, r8
    rax = v9523;

    // 0x1813322f2: add rdx, r8
    rdx = v9549;

    // 0x181332306: mov r10, r9
    r10 = v9474;

    // 0x181332310: add rax, rcx
    rax = v9567;

    // 0x181332317: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4292;

    // 0x18133231e: mov rdx, qword ptr [rbp - 0x200]
    rdx = v4359;

    // 0x181332325: sub rcx, rdx
    rcx = t90;

    // 0x181332328: mov r8, qword ptr [rbp - 0x58]
    r8 = v8152;

    // 0x18133232c: mov rax, r8
    rax = v9623;

    // 0x181332333: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8411;

    // 0x181332337: or rdi, qword ptr [rbp - 0x60]
    rdi = v8178;

    // 0x18133233b: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4344;

    // 0x181332342: sub rsi, rdx
    rsi = t91;

    // 0x181332345: sub rsi, rax
    rsi = v9642;

    // 0x181332348: imul rsi, rdi
    rsi = v9650;

    // 0x18133234c: mov r9, rdi
    r9 = v9633;

    // 0x18133234f: add rsi, rax
    rsi = v9658;

    // 0x181332352: add rdx, rsi
    rdx = t92;

    // 0x181332355: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9116;

    // 0x181332359: mov rdi, rbx
    rdi = v9680;

    // 0x18133235c: mov r11, qword ptr [rbp - 0x90]
    r11 = v8585;

    // 0x181332363: or rdi, r11
    rdi = v9684;

    // 0x181332366: mov rax, rdi
    rax = v9686;

    // 0x181332369: mov r12, rdi
    r12 = v9686;

    // 0x181332373: mov r14, qword ptr [rbp - 0x20]
    r14 = v9169;

    // 0x181332377: or rax, r14
    rax = v9708;

    // 0x18133237a: sub rcx, rsi
    rcx = t93;

    // 0x18133237d: neg rsi
    rsi = t94;

    // 0x181332384: add rdx, rsi
    rdx = v9672;

    // 0x181332387: mov rax, rcx
    rax = v9717;

    // 0x18133238a: sub rax, rsi
    rax = v9745;

    // 0x181332391: add rax, rdx
    rax = v9737;

    // 0x1813323a5: mov r13, qword ptr [rbp - 0x70]
    r13 = v2794;

    // 0x1813323ac: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4305;

    // 0x1813323b3: sub rdx, rcx
    rdx = t95;

    // 0x1813323c0: add rax, rdx
    rax = t96;

    // 0x1813323c3: mov rdi, r9
    rdi = v9662;

    // 0x1813323c6: mov r10, r9
    r10 = v9662;

    // 0x1813323d0: or rdi, r8
    rdi = v9809;

    // 0x1813323d3: mov r15, r8
    r15 = v9623;

    // 0x1813323d6: imul rdi, rax
    rdi = v9801;

    // 0x1813323e7: add rcx, rdi
    rcx = t97;

    // 0x1813323ea: sub r8, rcx
    r8 = t98;

    // 0x1813323f7: add rdx, r8
    rdx = t99;

    // 0x18133240b: sub r8, rcx
    r8 = t100;

    // 0x18133240e: sub r8, rdx
    r8 = v9885;

    // 0x18133241b: add r9, r8
    r9 = t101;

    // 0x18133241e: sub rax, rdi
    rax = t102;

    // 0x181332421: sub rax, rdx
    rax = v9911;

    // 0x181332424: add rdx, rcx
    rdx = v9846;

    // 0x181332427: mov rcx, r14
    rcx = v9708;

    // 0x18133242e: sub rax, r9
    rax = v9919;

    // 0x181332431: add rdx, r9
    rdx = v9927;

    // 0x18133243e: add rsi, rdx
    rsi = t103;

    // 0x181332441: mov r14, qword ptr [rbp - 0x88]
    r14 = v9474;

    // 0x18133244c: add rsi, rax
    rsi = v9959;

    // 0x181332456: mov rsi, qword ptr [rbp - 0x158]
    rsi = v2792;

    // 0x18133245d: mov rax, rsi
    rax = v9992;

    // 0x181332460: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v6933;

    // 0x181332467: sub rax, rdi
    rax = t104;

    // 0x18133246a: mov rdx, rcx
    rdx = v9935;

    // 0x18133246d: or rdx, r11
    rdx = v9684;

    // 0x181332470: or rdx, r15
    rdx = v9831;

    // 0x181332473: or rdx, rbx
    rdx = v9680;

    // 0x181332476: or rdx, r10
    rdx = v9811;

    // 0x181332479: imul rdx, rax
    rdx = v9998;

    // 0x181332487: imul rcx, rsi
    rcx = t105;

    // 0x18133248b: mov rax, rsi
    rax = v9992;

    // 0x18133248e: mov r15, rdi
    r15 = v9996;

    // 0x181332491: sub rcx, rdi
    rcx = t106;

    // 0x181332494: sub rcx, rdx
    rcx = t107;

    // 0x181332497: add rdx, rdi
    rdx = t108;

    // 0x18133249e: add rcx, rdx
    rcx = v10066;

    // 0x1813324a1: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4385;

    // 0x1813324a8: sub rdx, rdi
    rdx = t109;

    // 0x1813324b2: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4372;

    // 0x1813324b9: sbb rsi, rax
    rsi = t110;

    // 0x1813324c3: mov rdi, rax
    rdi = v10046;

    // 0x1813324d2: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v7701;

    // 0x1813324db: mov r14, r13
    r14 = v9780;

    // 0x1813324e5: mov rax, qword ptr [rbp - 0x80]
    rax = v2888;

    // 0x1813324f1: mov rax, rbx
    rax = v10177;

    // 0x1813324f4: mul rdx
    rax = v10088;
    rdx = t111;

    // 0x1813324f7: mov r10, rbx
    r10 = v10177;

    // 0x1813324fa: mov r13, rbx
    r13 = v10177;

    // 0x1813324fd: imul r10, rsi
    r10 = v10109;

    // 0x181332501: or r10, rdx
    r10 = t112;

    // 0x181332504: add r15, rax
    r15 = t113;

    // 0x181332507: mov r9, r10
    r9 = v10199;

    // 0x18133250a: adc r9, rdi
    r9 = t114;

    // 0x181332514: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2858;

    // 0x181332522: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v8628;

    // 0x18133252e: mov rdx, rax
    rdx = v10186;

    // 0x181332531: neg rdx
    rdx = t115;

    // 0x18133253a: sbb r8, r10
    r8 = t116;

    // 0x18133253d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7048;

    // 0x181332544: sub rsi, rax
    rsi = t117;

    // 0x181332547: mov r11, qword ptr [rbp - 0xc0]
    r11 = v7082;

    // 0x18133254e: sbb r11, r10
    r11 = t118;

    // 0x181332551: movlhps xmm0, xmm1
    zmm0 = t119;

    // 0x18133255e: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6777;

    // 0x18133256e: mov rax, rsi
    rax = v10289;

    // 0x181332575: add r15, rax
    r15 = v10206;

    // 0x181332578: mov rsi, rax
    rsi = v10339;

    // 0x18133257b: adc r9, r11
    r9 = t120;

    // 0x18133257e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4179;

    // 0x181332587: sub rdx, rsi
    rdx = v10269;

    // 0x18133258a: sbb r8, r11
    r8 = t121;

    // 0x18133258d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v7179;

    // 0x181332594: add rsi, rdx
    rsi = t122;

    // 0x181332597: mov r11, qword ptr [rbp - 0x108]
    r11 = v7202;

    // 0x18133259e: adc r11, r8
    r11 = t123;

    // 0x1813325a9: add r15, rsi
    r15 = v10343;

    // 0x1813325ac: adc r9, r11
    r9 = t124;

    // 0x1813325b9: mov r14, qword ptr [rbp - 0x208]
    r14 = v4357;

    // 0x1813325c0: mov r12, qword ptr [rbp - 0x100]
    r12 = v7367;

    // 0x1813325e7: add rdx, qword ptr [rbp - 0x170]
    rdx = t125;

    // 0x1813325ee: adc r8, qword ptr [rbp - 0x178]
    r8 = t126;

    // 0x1813325f5: sub rdx, rsi
    rdx = v10476;

    // 0x1813325f8: sbb r8, r11
    r8 = t127;

    // 0x181332605: mov rsi, qword ptr [rbp - 0x120]
    rsi = v7427;

    // 0x18133260c: mov r11, qword ptr [rbp - 0xf8]
    r11 = v7457;

    // 0x18133261f: add rdx, r15
    rdx = v10416;

    // 0x181332622: adc r8, r9
    r8 = t128;

    // 0x181332625: mov r12, qword ptr [rbp - 0x210]
    r12 = v4411;

    // 0x18133263d: mov rsi, qword ptr [rbp - 0x218]
    rsi = v4398;

    // 0x181332657: or rbx, rax
    rbx = v10365;

    // 0x18133265a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8301;

    // 0x181332668: mov rax, qword ptr [rbp - 0x70]
    rax = v2794;

    // 0x18133267c: mov r12, qword ptr [rbp - 0x198]
    r12 = v2796;

    // 0x181332683: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9592;

    // 0x18133268b: mov rdi, qword ptr [rbp - 0x168]
    rdi = v9759;

    // 0x181332697: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9973;

    // 0x1813326be: setne cl
    rcx = t129;

    // 0x1813326c1: or cl, r10b
    rcx = t129;

    // 0x1813326c4: and cl, al
    rcx = t130;

    // 0x1813326c9: or rax, r14
    rax = v10469;

    // 0x1813326cc: or rax, rbx
    rax = v10589;

    // 0x1813326d6: add rdx, rsi
    rdx = v10731;

    // 0x1813326d9: add rax, qword ptr [rbp - 0x138]
    rax = v6962;

    // 0x1813326f7: mov r8, qword ptr [rbp - 0x98]
    r8 = v4194;

    // 0x1813326fe: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6563;

    // 0x181332705: sub rcx, r8
    rcx = v10788;

    // 0x181332708: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v10790;

    // 0x181332710: lea rax, [rcx + r8]
    rax = v10798;

    // 0x181332714: mov rdx, rcx
    rdx = v10798;

    // 0x181332717: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6249;

    // 0x181332726: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6418;

    // 0x181332730: add rax, rcx
    rax = v10802;

    // 0x181332733: sub rsi, rcx
    rsi = v10822;

    // 0x181332736: add rcx, rdx
    rcx = v10804;

    // 0x18133274a: mov rcx, rsi
    rcx = v10838;

    // 0x181332752: add rax, rcx
    rax = v10830;

    // 0x181332755: sub rdx, rcx
    rdx = v10860;

    // 0x181332758: mov r15, qword ptr [rbp - 0x88]
    r15 = v9474;

    // 0x181332763: add rdx, rax
    rdx = v10874;

    // 0x181332766: mov r9, qword ptr [rbp - 0x220]
    r9 = v4450;

    // 0x18133276d: mov r11, qword ptr [rbp - 0x158]
    r11 = v2792;

    // 0x181332774: sub r9, r11
    r9 = t131;

    // 0x181332777: mov r10, qword ptr [rbp - 0x228]
    r10 = v4437;

    // 0x181332783: sbb r10, rsi
    r10 = t132;

    // 0x181332786: mov rdi, r13
    rdi = v10193;

    // 0x181332789: imul rdi, r10
    rdi = v10920;

    // 0x18133278d: imul r13, r9
    r13 = v10908;

    // 0x181332791: mov rax, r13
    rax = v10934;

    // 0x181332794: add rax, r11
    rax = t133;

    // 0x181332797: mov rcx, rdi
    rcx = v10930;

    // 0x18133279a: adc rcx, 0
    rcx = t134;

    // 0x1813327a6: mov rdx, r8
    rdx = v10786;

    // 0x1813327a9: sub rdx, r11
    rdx = t131;

    // 0x1813327ac: sbb rsi, rsi
    rsi = t135;

    // 0x1813327af: sub rdx, r13
    rdx = t136;

    // 0x1813327b2: sbb rsi, rdi
    rsi = t137;

    // 0x1813327bd: add rax, rdx
    rax = v10940;

    // 0x1813327c0: adc rcx, rsi
    rcx = t138;

    // 0x1813327c3: sub r9, r13
    r9 = t139;

    // 0x1813327c6: sbb r10, rdi
    r10 = t140;

    // 0x1813327c9: sub r9, rdx
    r9 = v11027;

    // 0x1813327cc: sbb r10, rsi
    r10 = t141;

    // 0x1813327d7: add r9, rax
    r9 = v11011;

    // 0x1813327da: adc r10, rcx
    r10 = t142;

    // 0x1813327ed: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8941;

    // 0x1813327f1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9487;

    // 0x18133280c: mov rdx, rcx
    rdx = v11127;

    // 0x181332820: add rcx, rax
    rcx = v11139;

    // 0x181332835: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8152;

    // 0x181332855: add rcx, rdx
    rcx = v11184;

    // 0x181332858: imul rcx, qword ptr [rbp - 0x60]
    rcx = v11186;

    // 0x181332872: sub rdx, rsi
    rdx = v11198;

    // 0x18133288a: sub rdx, rdi
    rdx = v11220;

    // 0x18133289f: sub rdx, r8
    rdx = v11242;

    // 0x1813328b4: sub rdx, r9
    rdx = v11264;

    // 0x1813328c8: add rax, qword ptr [rbp - 0x160]
    rax = v3079;

    // 0x1813328d2: add rax, rsi
    rax = v11316;

    // 0x1813328d5: add rax, rdi
    rax = v11324;

    // 0x1813328d8: add rax, r8
    rax = v11332;

    // 0x1813328db: add rax, r9
    rax = v11340;

    // 0x1813328de: add rax, r10
    rax = v11348;

    // 0x1813328f9: pop rbp
    rbp = v2057;

    // 0x1803d8307: mov rsp, r12
    rsp = v10625;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10640;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10653;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10078;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    zmm1 = t143;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10896;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t144;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198ac2: mov rbx, rcx
    rbx = v11422;

    // 0x180198acf: mov rdx, rcx
    rdx = v11422;

    // 0x180198ad2: imul rdx, rax
    rdx = t145;

    // 0x180198ad6: mov r15, rdx
    r15 = v11574;

    // 0x180198ad9: shr r15, 0x20
    r15 = t146;

    // 0x180198add: mov rcx, rdx
    rcx = v11574;

    // 0x180198ae0: shr rcx, 0x3c
    rcx = t147;

    // 0x180198ae4: shr r15, cl
    r15 = t148;

    // 0x180198ae7: xor r15, rdx
    r15 = t149;

    // 0x180198aea: imul r15, rax
    r15 = t150;

    // 0x180198aee: xor r15, rbx
    r15 = t151;

    // 0x180198af1: xor esi, esi
    rsi = 0x0;

    // 0x180198af3: lea rdi, [rsp + 0x20]
    rdi = 0x7fff001fefc0;

    // 0x180198b05: imul rax, r15
    rax = t152;

    // 0x180198b10: neg rax
    rax = t153;

    // 0x180198b13: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180198b21: imul rax, r15
    rax = t154;

    // 0x180198b2c: neg rax
    rax = t155;

    // 0x180198b2f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180198b3d: imul rax, r15
    rax = t156;

    // 0x180198b48: neg rax
    rax = t157;

    // 0x180198b4b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198b59: imul rax, r15
    rax = t158;

    // 0x180198b67: xor r8, rbx
    r8 = t159;

    // 0x180198b6a: xor r8, rax
    r8 = t160;

    // 0x180198b77: imul rax, r15
    rax = t161;

    // 0x180198b82: sub r9, rax
    r9 = t162;

    // 0x180198b85: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee7f = t170;
    *(uint8_t*)0x7fff001fee7e = t171;
    *(uint8_t*)0x7fff001fee7d = t172;
    *(uint8_t*)0x7fff001fee7c = t173;
    *(uint8_t*)0x7fff001fee7b = t174;
    *(uint8_t*)0x7fff001fee7a = t175;
    *(uint8_t*)0x7fff001fee79 = t176;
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
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001feebf = t184;
    *(uint8_t*)0x7fff001feebe = t185;
    *(uint8_t*)0x7fff001feebd = t186;
    *(uint8_t*)0x7fff001feebc = t187;
    *(uint8_t*)0x7fff001feebb = t188;
    *(uint8_t*)0x7fff001feeba = t189;
    *(uint8_t*)0x7fff001feeb9 = t190;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t191;
    *(uint8_t*)0x7fff001feec6 = t192;
    *(uint8_t*)0x7fff001feec5 = t193;
    *(uint8_t*)0x7fff001feec4 = t194;
    *(uint8_t*)0x7fff001feec3 = t195;
    *(uint8_t*)0x7fff001feec2 = t196;
    *(uint8_t*)0x7fff001feec1 = t197;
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
    *(uint8_t*)0x7fff001feee7 = t198;
    *(uint8_t*)0x7fff001feee6 = t199;
    *(uint8_t*)0x7fff001feee5 = t200;
    *(uint8_t*)0x7fff001feee4 = t201;
    *(uint8_t*)0x7fff001feee3 = t202;
    *(uint8_t*)0x7fff001feee2 = t203;
    *(uint8_t*)0x7fff001feee1 = t204;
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
    *(uint8_t*)0x7fff001feeff = t205;
    *(uint8_t*)0x7fff001feefe = t206;
    *(uint8_t*)0x7fff001feefd = t207;
    *(uint8_t*)0x7fff001feefc = t208;
    *(uint8_t*)0x7fff001feefb = t209;
    *(uint8_t*)0x7fff001feefa = t210;
    *(uint8_t*)0x7fff001feef9 = t211;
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
    *(uint8_t*)0x7fff001fef0f = t212;
    *(uint8_t*)0x7fff001fef0e = t213;
    *(uint8_t*)0x7fff001fef0d = t214;
    *(uint8_t*)0x7fff001fef0c = t215;
    *(uint8_t*)0x7fff001fef0b = t216;
    *(uint8_t*)0x7fff001fef0a = t217;
    *(uint8_t*)0x7fff001fef09 = t218;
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
    *(uint8_t*)0x7fff001fef37 = t219;
    *(uint8_t*)0x7fff001fef36 = t220;
    *(uint8_t*)0x7fff001fef35 = t221;
    *(uint8_t*)0x7fff001fef34 = t222;
    *(uint8_t*)0x7fff001fef33 = t223;
    *(uint8_t*)0x7fff001fef32 = t224;
    *(uint8_t*)0x7fff001fef31 = t225;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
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
    *(uint8_t*)0x7fff001fef7f = t233;
    *(uint8_t*)0x7fff001fef7e = t234;
    *(uint8_t*)0x7fff001fef7d = t235;
    *(uint8_t*)0x7fff001fef7c = t236;
    *(uint8_t*)0x7fff001fef7b = t237;
    *(uint8_t*)0x7fff001fef7a = t238;
    *(uint8_t*)0x7fff001fef79 = t239;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t240;
    *(uint8_t*)0x7fff001fefbe = t241;
    *(uint8_t*)0x7fff001fefbd = t242;
    *(uint8_t*)0x7fff001fefbc = t243;
    *(uint8_t*)0x7fff001fefbb = t244;
    *(uint8_t*)0x7fff001fefba = t245;
    *(uint8_t*)0x7fff001fefb9 = t246;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cd550: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c96f06: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c96f17: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181330cdb: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181330d35: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf2c7750de60fa652;

    // 0x181330d3b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2858;

    // 0x181330d4b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x26375f1da45c76a;

    // 0x181330d55: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2888;

    // 0x181330d63: cmp r15, rax
    *(bytes<0>*)<sym> = 0x26375f1da45c769;

    // 0x181330d69: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x181330d7e: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t247;
    *(uint8_t*)0x7fff001fede6 = t248;
    *(uint8_t*)0x7fff001fede5 = t249;
    *(uint8_t*)0x7fff001fede4 = t250;
    *(uint8_t*)0x7fff001fede3 = t251;
    *(uint8_t*)0x7fff001fede2 = t252;
    *(uint8_t*)0x7fff001fede1 = t253;
    *(uint64_t*)0x7fff001fede0 = v2942;

    // 0x181330dd6: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t254;
    *(uint8_t*)0x7fff001fed0e = t255;
    *(uint8_t*)0x7fff001fed0d = t256;
    *(uint8_t*)0x7fff001fed0c = t257;
    *(uint8_t*)0x7fff001fed0b = t258;
    *(uint8_t*)0x7fff001fed0a = t259;
    *(uint8_t*)0x7fff001fed09 = t260;
    *(uint64_t*)0x7fff001fed08 = v3051;

    // 0x181330dee: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2796;

    // 0x181330df5: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3079;

    // 0x181330e0c: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3113;

    // 0x181330e3a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t261;
    *(uint8_t*)0x7fff001fed06 = t262;
    *(uint8_t*)0x7fff001fed05 = t263;
    *(uint8_t*)0x7fff001fed04 = t264;
    *(uint8_t*)0x7fff001fed03 = t265;
    *(uint8_t*)0x7fff001fed02 = t266;
    *(uint8_t*)0x7fff001fed01 = t267;
    *(uint64_t*)0x7fff001fed00 = v3173;

    // 0x181330e6b: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t268;
    *(uint8_t*)0x7fff001fed1e = t269;
    *(uint8_t*)0x7fff001fed1d = t270;
    *(uint8_t*)0x7fff001fed1c = t271;
    *(uint8_t*)0x7fff001fed1b = t272;
    *(uint8_t*)0x7fff001fed1a = t273;
    *(uint8_t*)0x7fff001fed19 = t274;
    *(uint64_t*)0x7fff001fed18 = v3233;

    // 0x181330e8c: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3263;

    // 0x181330ea3: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t275;
    *(uint8_t*)0x7fff001feda6 = t276;
    *(uint8_t*)0x7fff001feda5 = t277;
    *(uint8_t*)0x7fff001feda4 = t278;
    *(uint8_t*)0x7fff001feda3 = t279;
    *(uint8_t*)0x7fff001feda2 = t280;
    *(uint8_t*)0x7fff001feda1 = t281;
    *(uint64_t*)0x7fff001feda0 = v2821;

    // 0x181330eba: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v2932;

    // 0x181330ecb: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t282;
    *(uint8_t*)0x7fff001fed36 = t283;
    *(uint8_t*)0x7fff001fed35 = t284;
    *(uint8_t*)0x7fff001fed34 = t285;
    *(uint8_t*)0x7fff001fed33 = t286;
    *(uint8_t*)0x7fff001fed32 = t287;
    *(uint8_t*)0x7fff001fed31 = t288;
    *(uint64_t*)0x7fff001fed30 = v3345;

    // 0x181330eec: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3375;

    // 0x181330f17: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t289;
    *(uint8_t*)0x7fff001fecde = t290;
    *(uint8_t*)0x7fff001fecdd = t291;
    *(uint8_t*)0x7fff001fecdc = t292;
    *(uint8_t*)0x7fff001fecdb = t293;
    *(uint8_t*)0x7fff001fecda = t294;
    *(uint8_t*)0x7fff001fecd9 = t295;
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x181330f24: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t296;
    *(uint8_t*)0x7fff001fed3e = t297;
    *(uint8_t*)0x7fff001fed3d = t298;
    *(uint8_t*)0x7fff001fed3c = t299;
    *(uint8_t*)0x7fff001fed3b = t300;
    *(uint8_t*)0x7fff001fed3a = t301;
    *(uint8_t*)0x7fff001fed39 = t302;
    *(uint64_t*)0x7fff001fed38 = v3446;

    // 0x181330f45: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3476;

    // 0x181330f4f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t303;
    *(uint8_t*)0x7fff001fee16 = t304;
    *(uint8_t*)0x7fff001fee15 = t305;
    *(uint8_t*)0x7fff001fee14 = t306;
    *(uint8_t*)0x7fff001fee13 = t307;
    *(uint8_t*)0x7fff001fee12 = t308;
    *(uint8_t*)0x7fff001fee11 = t309;
    *(uint64_t*)0x7fff001fee10 = v3495;

    // 0x181330f60: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xb1;
    *(uint8_t*)0x7fff001fedc6 = 0xa2;
    *(uint8_t*)0x7fff001fedc5 = 0xe3;
    *(uint8_t*)0x7fff001fedc4 = 0xb;
    *(uint8_t*)0x7fff001fedc3 = 0x25;
    *(uint8_t*)0x7fff001fedc2 = 0xd9;
    *(uint8_t*)0x7fff001fedc1 = 0xdf;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x181330f7a: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3554;

    // 0x181330f88: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
    *(uint64_t*)0x7fff001fee20 = v3577;

    // 0x181330fa3: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x181330fb5: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3639;

    // 0x181330fbf: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x181330fc8: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x8;

    // 0x181330fe3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3720;

    // 0x181330fe7: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133111b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5e8f70b1e0638e2b;

    // 0x181331129: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4107;

    // 0x18133113c: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t317;
    *(uint8_t*)0x7fff001fed66 = t318;
    *(uint8_t*)0x7fff001fed65 = t319;
    *(uint8_t*)0x7fff001fed64 = t320;
    *(uint8_t*)0x7fff001fed63 = t321;
    *(uint8_t*)0x7fff001fed62 = t322;
    *(uint8_t*)0x7fff001fed61 = t323;
    *(uint64_t*)0x7fff001fed60 = v4141;

    // 0x181331153: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd5acfd63c99f48e0;

    // 0x181331159: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4179;

    // 0x181331169: mov dword ptr [rbp - 0x110], edi
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x181331178: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4221;

    // 0x181331183: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18133118f: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1813311a1: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x7b;
    *(uint8_t*)0x7fff001fec96 = 0x3c;
    *(uint8_t*)0x7fff001fec95 = 0x48;
    *(uint8_t*)0x7fff001fec94 = 0x5b;
    *(uint8_t*)0x7fff001fec93 = 0x1b;
    *(uint8_t*)0x7fff001fec92 = 0x2b;
    *(uint8_t*)0x7fff001fec91 = 0x8b;
    *(uint64_t*)0x7fff001fec90 = v4279;

    // 0x1813311ac: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t324;
    *(uint8_t*)0x7fff001fecce = t325;
    *(uint8_t*)0x7fff001feccd = t326;
    *(uint8_t*)0x7fff001feccc = t327;
    *(uint8_t*)0x7fff001feccb = t328;
    *(uint8_t*)0x7fff001fecca = t329;
    *(uint8_t*)0x7fff001fecc9 = t330;
    *(uint64_t*)0x7fff001fecc8 = v4292;

    // 0x1813311ba: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t331;
    *(uint8_t*)0x7fff001fece6 = t332;
    *(uint8_t*)0x7fff001fece5 = t333;
    *(uint8_t*)0x7fff001fece4 = t334;
    *(uint8_t*)0x7fff001fece3 = t335;
    *(uint8_t*)0x7fff001fece2 = t336;
    *(uint8_t*)0x7fff001fece1 = t337;
    *(uint64_t*)0x7fff001fece0 = v4305;

    // 0x1813311c8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t338;
    *(uint8_t*)0x7fff001fed76 = t339;
    *(uint8_t*)0x7fff001fed75 = t340;
    *(uint8_t*)0x7fff001fed74 = t341;
    *(uint8_t*)0x7fff001fed73 = t342;
    *(uint8_t*)0x7fff001fed72 = t343;
    *(uint8_t*)0x7fff001fed71 = t344;
    *(uint64_t*)0x7fff001fed70 = v4318;

    // 0x1813311d6: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4331;

    // 0x1813311e4: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t345;
    *(uint8_t*)0x7fff001fecee = t346;
    *(uint8_t*)0x7fff001feced = t347;
    *(uint8_t*)0x7fff001fecec = t348;
    *(uint8_t*)0x7fff001feceb = t349;
    *(uint8_t*)0x7fff001fecea = t350;
    *(uint8_t*)0x7fff001fece9 = t351;
    *(uint64_t*)0x7fff001fece8 = v4344;

    // 0x1813311f9: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t352;
    *(uint8_t*)0x7fff001fec36 = t353;
    *(uint8_t*)0x7fff001fec35 = t354;
    *(uint8_t*)0x7fff001fec34 = t355;
    *(uint8_t*)0x7fff001fec33 = t356;
    *(uint8_t*)0x7fff001fec32 = t357;
    *(uint8_t*)0x7fff001fec31 = t358;
    *(uint64_t*)0x7fff001fec30 = v4359;

    // 0x181331207: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v4372;

    // 0x181331215: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4385;

    // 0x181331223: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4398;

    // 0x181331231: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v4411;

    // 0x18133123f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t359;
    *(uint8_t*)0x7fff001fedf6 = t360;
    *(uint8_t*)0x7fff001fedf5 = t361;
    *(uint8_t*)0x7fff001fedf4 = t362;
    *(uint8_t*)0x7fff001fedf3 = t363;
    *(uint8_t*)0x7fff001fedf2 = t364;
    *(uint8_t*)0x7fff001fedf1 = t365;
    *(uint64_t*)0x7fff001fedf0 = v4424;

    // 0x18133124a: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4437;

    // 0x181331258: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4450;

    // 0x18133126d: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x60;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x4;
    *(uint64_t*)0x30 = v4357;

    // 0x181331271: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x60;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x4;
    *(uint64_t*)0x7fff001fec28 = v4357;

    // 0x18133128b: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4514;

    // 0x181331292: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813312a1: mov dword ptr [rcx + r12], edx
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x4;
    *(uint8_t*)0x28 = 0x0;
    *(uint32_t*)0x28 = 0x400;

    // 0x1813313d8: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x1;
    *(uint8_t*)0x23 = 0x80;
    *(uint8_t*)0x22 = 0x2e;
    *(uint8_t*)0x21 = 0x9c;
    *(uint64_t*)0x20 = v4888;

    // 0x1813313f0: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb04bd30f11a05a08;

    // 0x181331404: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4933;

    // 0x18133144d: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x91;
    *(uint8_t*)0x7fff001fed8e = 0x97;
    *(uint8_t*)0x7fff001fed8d = 0x4f;
    *(uint8_t*)0x7fff001fed8c = 0xb3;
    *(uint64_t*)0x7fff001fed88 = v5022;

    // 0x181331497: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4194;

    // 0x1813314c0: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t366;
    *(uint8_t*)0x7fff001fedee = t367;
    *(uint8_t*)0x7fff001feded = t368;
    *(uint8_t*)0x7fff001fedec = t369;
    *(uint8_t*)0x7fff001fedeb = t370;
    *(uint8_t*)0x7fff001fedea = t371;
    *(uint8_t*)0x7fff001fede9 = t372;
    *(uint64_t*)0x7fff001fede8 = v5159;

    // 0x18133153d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x36;
    *(uint8_t*)0x7fff001fedf6 = 0xf7;
    *(uint8_t*)0x7fff001fedf5 = 0x52;
    *(uint8_t*)0x7fff001fedf4 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v5297;

    // 0x181331545: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5316;

    // 0x181331550: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5331;

    // 0x181331563: cmp edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x18;

    // 0x18133157b: cmp ebx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813315a1: mov qword ptr [r9 + rsi], rcx
    *(uint8_t*)0x77 = t373;
    *(uint8_t*)0x76 = t374;
    *(uint8_t*)0x75 = t375;
    *(uint8_t*)0x74 = t376;
    *(uint8_t*)0x73 = t377;
    *(uint8_t*)0x72 = t378;
    *(uint8_t*)0x71 = t379;
    *(uint64_t*)0x70 = v5426;

    // 0x1813315e7: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181331600: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133165e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5685;

    // 0x181331684: cmp r9d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133169d: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813316f3: cmp eax, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18133170c: cmp ebx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181331768: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xec;
    *(uint64_t*)0x7fff001fec48 = v6018;

    // 0x181331776: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6045;

    // 0x181331797: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v6084;

    // 0x1813317a6: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0xee;
    *(uint8_t*)0x7fff001fec52 = 0xeb;
    *(uint8_t*)0x7fff001fec51 = 0x89;
    *(uint64_t*)0x7fff001fec50 = v6101;

    // 0x1813317c2: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6144;

    // 0x1813317dc: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x10;

    // 0x1813317ef: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181331811: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6249;

    // 0x181331836: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t380;
    *(uint8_t*)0x7fff001fee0e = t381;
    *(uint8_t*)0x7fff001fee0d = t382;
    *(uint8_t*)0x7fff001fee0c = t383;
    *(uint8_t*)0x7fff001fee0b = t384;
    *(uint8_t*)0x7fff001fee0a = t385;
    *(uint8_t*)0x7fff001fee09 = t386;
    *(uint64_t*)0x7fff001fee08 = v6312;

    // 0x18133183c: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181331853: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133188a: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6418;

    // 0x1813318ff: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x50;
    *(uint8_t*)0x7fff001fecf6 = 0xdf;
    *(uint8_t*)0x7fff001fecf5 = 0xba;
    *(uint8_t*)0x7fff001fecf4 = 0xec;
    *(uint8_t*)0x7fff001fecf3 = 0x70;
    *(uint8_t*)0x7fff001fecf2 = 0xc;
    *(uint8_t*)0x7fff001fecf1 = 0x11;
    *(uint64_t*)0x7fff001fecf0 = v6563;

    // 0x181331910: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x50;
    *(uint8_t*)0x7fff001fec6e = 0xdf;
    *(uint8_t*)0x7fff001fec6d = 0xba;
    *(uint8_t*)0x7fff001fec6c = 0xec;
    *(uint8_t*)0x7fff001fec6b = 0x70;
    *(uint8_t*)0x7fff001fec6a = 0xc;
    *(uint8_t*)0x7fff001fec69 = 0x11;
    *(uint64_t*)0x7fff001fec68 = v6594;

    // 0x1813319ba: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t387;
    *(uint8_t*)0x7fff001fed56 = t388;
    *(uint8_t*)0x7fff001fed55 = t389;
    *(uint8_t*)0x7fff001fed54 = t390;
    *(uint8_t*)0x7fff001fed53 = t391;
    *(uint8_t*)0x7fff001fed52 = t392;
    *(uint8_t*)0x7fff001fed51 = t393;
    *(uint64_t*)0x7fff001fed50 = v6777;

    // 0x1813319c5: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v6796;

    // 0x1813319cf: lea ecx, [rax + 0x10]
    *(bytes<0>*)<sym> = t394;

    // 0x1813319d2: and ecx, 0x7fffff
    *(bytes<0>*)<sym> = t395;

    // 0x1813319e1: cmp ecx, 0x10
    *(bytes<0>*)<sym> = t396;

    // 0x1813319e8: add edx, esi
    *(bytes<0>*)<sym> = t397;

    // 0x1813319fe: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t398;

    // 0x181331a08: and r8d, esi
    *(bytes<0>*)<sym> = t399;

    // 0x181331a0b: add r8d, edi
    *(bytes<0>*)<sym> = t400;

    // 0x181331a2f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x50;
    *(uint8_t*)0x7fff001fed26 = 0xa7;
    *(uint8_t*)0x7fff001fed25 = 0xd7;
    *(uint8_t*)0x7fff001fed24 = 0xbb;
    *(uint8_t*)0x7fff001fed23 = 0x9c;
    *(uint8_t*)0x7fff001fed22 = 0x99;
    *(uint8_t*)0x7fff001fed21 = 0xdc;
    *(uint64_t*)0x7fff001fed20 = v6942;

    // 0x181331a43: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6962;

    // 0x181331a53: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6983;

    // 0x181331a7b: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t401;
    *(uint8_t*)0x7fff001fed6e = t402;
    *(uint8_t*)0x7fff001fed6d = t403;
    *(uint8_t*)0x7fff001fed6c = t404;
    *(uint8_t*)0x7fff001fed6b = t405;
    *(uint8_t*)0x7fff001fed6a = t406;
    *(uint8_t*)0x7fff001fed69 = t407;
    *(uint64_t*)0x7fff001fed68 = v7048;

    // 0x181331a82: mov qword ptr [rbp - 0x1f8], rbx
    *(uint8_t*)0x7fff001fec3f = t408;
    *(uint8_t*)0x7fff001fec3e = t409;
    *(uint8_t*)0x7fff001fec3d = t410;
    *(uint8_t*)0x7fff001fec3c = t411;
    *(uint8_t*)0x7fff001fec3b = t412;
    *(uint8_t*)0x7fff001fec3a = t413;
    *(uint8_t*)0x7fff001fec39 = t414;
    *(uint64_t*)0x7fff001fec38 = v6933;

    // 0x181331a96: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t415;
    *(uint8_t*)0x7fff001fed76 = t416;
    *(uint8_t*)0x7fff001fed75 = t417;
    *(uint8_t*)0x7fff001fed74 = t418;
    *(uint8_t*)0x7fff001fed73 = t419;
    *(uint8_t*)0x7fff001fed72 = t420;
    *(uint8_t*)0x7fff001fed71 = t421;
    *(uint64_t*)0x7fff001fed70 = v7082;

    // 0x181331ab5: mov qword ptr [r8 + r9], r10
    *(uint8_t*)0x7f = 0x9e;
    *(uint8_t*)0x7e = 0xfd;
    *(uint8_t*)0x7d = 0xde;
    *(uint8_t*)0x7c = 0xea;
    *(uint8_t*)0x7b = 0x16;
    *(uint8_t*)0x7a = 0xd7;
    *(uint8_t*)0x79 = 0x7a;
    *(uint64_t*)0x78 = v7105;

    // 0x181331aeb: mov qword ptr [r10 + r15], r13
    *(uint8_t*)0x87 = 0x28;
    *(uint8_t*)0x86 = 0xd7;
    *(uint8_t*)0x85 = 0x59;
    *(uint8_t*)0x84 = 0xe9;
    *(uint8_t*)0x83 = 0x9e;
    *(uint8_t*)0x82 = 0xab;
    *(uint8_t*)0x81 = 0xaa;
    *(uint64_t*)0x80 = v7166;

    // 0x181331af2: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t422;
    *(uint8_t*)0x7fff001fed1e = t423;
    *(uint8_t*)0x7fff001fed1d = t424;
    *(uint8_t*)0x7fff001fed1c = t425;
    *(uint8_t*)0x7fff001fed1b = t426;
    *(uint8_t*)0x7fff001fed1a = t427;
    *(uint8_t*)0x7fff001fed19 = t428;
    *(uint64_t*)0x7fff001fed18 = v7179;

    // 0x181331b05: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t429;
    *(uint8_t*)0x7fff001fed2e = t430;
    *(uint8_t*)0x7fff001fed2d = t431;
    *(uint8_t*)0x7fff001fed2c = t432;
    *(uint8_t*)0x7fff001fed2b = t433;
    *(uint8_t*)0x7fff001fed2a = t434;
    *(uint8_t*)0x7fff001fed29 = t435;
    *(uint64_t*)0x7fff001fed28 = v7202;

    // 0x181331b27: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = t436;
    *(uint8_t*)0x7fff001fec76 = t437;
    *(uint8_t*)0x7fff001fec75 = t438;
    *(uint8_t*)0x7fff001fec74 = t439;
    *(uint8_t*)0x7fff001fec73 = t440;
    *(uint8_t*)0x7fff001fec72 = t441;
    *(uint8_t*)0x7fff001fec71 = t442;
    *(uint64_t*)0x7fff001fec70 = v7265;

    // 0x181331b31: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = t443;
    *(uint8_t*)0x7fff001fec7e = t444;
    *(uint8_t*)0x7fff001fec7d = t445;
    *(uint8_t*)0x7fff001fec7c = t446;
    *(uint8_t*)0x7fff001fec7b = t447;
    *(uint8_t*)0x7fff001fec7a = t448;
    *(uint8_t*)0x7fff001fec79 = t449;
    *(uint64_t*)0x7fff001fec78 = v7284;

    // 0x181331b50: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x8f = 0xe5;
    *(uint8_t*)0x8e = 0x22;
    *(uint8_t*)0x8d = 0x5c;
    *(uint8_t*)0x8c = 0x77;
    *(uint8_t*)0x8b = 0x64;
    *(uint8_t*)0x8a = 0x18;
    *(uint8_t*)0x89 = 0xa5;
    *(uint64_t*)0x88 = v7307;

    // 0x181331b90: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t450;
    *(uint8_t*)0x7fff001fed36 = t451;
    *(uint8_t*)0x7fff001fed35 = t452;
    *(uint8_t*)0x7fff001fed34 = t453;
    *(uint8_t*)0x7fff001fed33 = t454;
    *(uint8_t*)0x7fff001fed32 = t455;
    *(uint8_t*)0x7fff001fed31 = t456;
    *(uint64_t*)0x7fff001fed30 = v7367;

    // 0x181331bc1: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t457;
    *(uint8_t*)0x7fff001fed16 = t458;
    *(uint8_t*)0x7fff001fed15 = t459;
    *(uint8_t*)0x7fff001fed14 = t460;
    *(uint8_t*)0x7fff001fed13 = t461;
    *(uint8_t*)0x7fff001fed12 = t462;
    *(uint8_t*)0x7fff001fed11 = t463;
    *(uint64_t*)0x7fff001fed10 = v7427;

    // 0x181331be2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7457;

    // 0x181331ca2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xea0efce906d35b08;

    // 0x181331cab: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v7701;

    // 0x181331cef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa45f3270af614d32;

    // 0x181331cf6: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181331d38: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x97 = 0x91;
    *(uint8_t*)0x96 = 0x97;
    *(uint8_t*)0x95 = 0x4f;
    *(uint8_t*)0x94 = 0xb3;
    *(uint8_t*)0x93 = 0x25;
    *(uint8_t*)0x92 = 0x9c;
    *(uint8_t*)0x91 = 0x85;
    *(uint64_t*)0x90 = v7840;

    // 0x181331d58: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x72f5123c8b5b254f;

    // 0x181331d61: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x181331e10: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x59;
    *(uint8_t*)0x7fff001fed4e = 0xe0;
    *(uint8_t*)0x7fff001fed4d = 0x79;
    *(uint8_t*)0x7fff001fed4c = 0x97;
    *(uint8_t*)0x7fff001fed4b = 0x1a;
    *(uint8_t*)0x7fff001fed4a = 0x90;
    *(uint8_t*)0x7fff001fed49 = 0xf;
    *(uint64_t*)0x7fff001fed48 = v8092;

    // 0x181331e2e: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x5a;
    *(uint8_t*)0x7fff001fed46 = 0x9a;
    *(uint8_t*)0x7fff001fed45 = 0xb4;
    *(uint8_t*)0x7fff001fed44 = 0xbd;
    *(uint8_t*)0x7fff001fed43 = 0xf7;
    *(uint8_t*)0x7fff001fed42 = 0xad;
    *(uint8_t*)0x7fff001fed41 = 0x29;
    *(uint64_t*)0x7fff001fed40 = v8132;

    // 0x181331e3c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8152;

    // 0x181331e4c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8178;

    // 0x181331eb3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x56;
    *(uint8_t*)0x7fff001fed66 = 0x44;
    *(uint8_t*)0x7fff001fed65 = 0x7;
    *(uint8_t*)0x7fff001fed64 = 0x1c;
    *(uint8_t*)0x7fff001fed63 = 0x3c;
    *(uint8_t*)0x7fff001fed62 = 0x3d;
    *(uint8_t*)0x7fff001fed61 = 0x5e;
    *(uint64_t*)0x7fff001fed60 = v8301;

    // 0x181331f09: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8411;

    // 0x181331f44: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v8479;

    // 0x181331f98: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8585;

    // 0x181331fb5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x223c1af27c46881c;

    // 0x181331fbf: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8628;

    // 0x181332003: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa785bfe50fece8bc;

    // 0x181332009: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181332044: mov qword ptr [r11 + rcx], rdi
    *(uint8_t*)0x9f = 0x36;
    *(uint8_t*)0x9e = 0xf7;
    *(uint8_t*)0x9d = 0x52;
    *(uint8_t*)0x9c = 0x4;
    *(uint8_t*)0x9b = 0xa;
    *(uint8_t*)0x9a = 0xb0;
    *(uint8_t*)0x99 = 0x4b;
    *(uint64_t*)0x98 = v8767;

    // 0x18133207e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x68daef6d5122fc85;

    // 0x181332099: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1813320d0: mov dword ptr [rcx + rax], edi
    *(uint8_t*)0x7fff001fecb3 = 0xd;
    *(uint8_t*)0x7fff001fecb2 = 0x12;
    *(uint8_t*)0x7fff001fecb1 = 0x92;
    *(uint8_t*)0x7fff001fecb0 = 0x2a;
    *(uint32_t*)0x7fff001fecb0 = 0xd12922a;

    // 0x1813320e5: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0xa7 = 0x50;
    *(uint8_t*)0xa6 = 0xdf;
    *(uint8_t*)0xa5 = 0xba;
    *(uint8_t*)0xa4 = 0xec;
    *(uint8_t*)0xa3 = 0x70;
    *(uint8_t*)0xa2 = 0xc;
    *(uint8_t*)0xa1 = 0x11;
    *(uint64_t*)0xa0 = v8915;

    // 0x1813320f3: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x7;
    *(uint8_t*)0x7fff001fedee = 0x97;
    *(uint8_t*)0x7fff001feded = 0xeb;
    *(uint8_t*)0x7fff001fedec = 0x8;
    *(uint8_t*)0x7fff001fedeb = 0xc9;
    *(uint8_t*)0x7fff001fedea = 0x23;
    *(uint8_t*)0x7fff001fede9 = 0xb4;
    *(uint64_t*)0x7fff001fede8 = v8941;

    // 0x181332104: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8602;

    // 0x181332187: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9116;

    // 0x1813321b1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9169;

    // 0x1813321c8: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x207dfda697d78273;

    // 0x1813321d2: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18133221a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe03e834faf338aaf;

    // 0x181332223: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x181332269: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd5992ede382c48a;

    // 0x18133226c: movsd xmm1, qword ptr [rbp - 0x1b8]
    *(bytes<0>*)<sym> = t464;

    // 0x181332274: movsd xmm0, qword ptr [rbp - 0x1c0]
    *(bytes<0>*)<sym> = t465;

    // 0x181332280: mov dword ptr [rbp - 0xd8], r10d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1813322c6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x85;
    *(uint8_t*)0x7fff001fede6 = 0xa8;
    *(uint8_t*)0x7fff001fede5 = 0x40;
    *(uint8_t*)0x7fff001fede4 = 0xdb;
    *(uint8_t*)0x7fff001fede3 = 0x6;
    *(uint8_t*)0x7fff001fede2 = 0x39;
    *(uint8_t*)0x7fff001fede1 = 0x5d;
    *(uint64_t*)0x7fff001fede0 = v9487;

    // 0x181332309: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9474;

    // 0x181332313: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x7;
    *(uint8_t*)0x7fff001fee1e = 0x95;
    *(uint8_t*)0x7fff001fee1d = 0xec;
    *(uint8_t*)0x7fff001fee1c = 0x15;
    *(uint8_t*)0x7fff001fee1b = 0x50;
    *(uint8_t*)0x7fff001fee1a = 0x50;
    *(uint8_t*)0x7fff001fee19 = 0x76;
    *(uint64_t*)0x7fff001fee18 = v9592;

    // 0x18133236c: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9686;

    // 0x181332394: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t466;
    *(uint8_t*)0x7fff001fecce = t467;
    *(uint8_t*)0x7fff001feccd = t468;
    *(uint8_t*)0x7fff001feccc = t469;
    *(uint8_t*)0x7fff001feccb = t470;
    *(uint8_t*)0x7fff001fecca = t471;
    *(uint8_t*)0x7fff001fecc9 = t472;
    *(uint64_t*)0x7fff001fecc8 = v9759;

    // 0x1813323c9: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9662;

    // 0x18133244f: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t473;
    *(uint8_t*)0x7fff001fece6 = t474;
    *(uint8_t*)0x7fff001fece5 = t475;
    *(uint8_t*)0x7fff001fece4 = t476;
    *(uint8_t*)0x7fff001fece3 = t477;
    *(uint8_t*)0x7fff001fece2 = t478;
    *(uint8_t*)0x7fff001fece1 = t479;
    *(uint64_t*)0x7fff001fece0 = v9973;

    // 0x1813324ab: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t480;
    *(uint8_t*)0x7fff001fecc6 = t481;
    *(uint8_t*)0x7fff001fecc5 = t482;
    *(uint8_t*)0x7fff001fecc4 = t483;
    *(uint8_t*)0x7fff001fecc3 = t484;
    *(uint8_t*)0x7fff001fecc2 = t485;
    *(uint8_t*)0x7fff001fecc1 = t486;
    *(uint64_t*)0x7fff001fecc0 = v10088;

    // 0x1813324bc: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t487;
    *(uint8_t*)0x7fff001fecbe = t488;
    *(uint8_t*)0x7fff001fecbd = t489;
    *(uint8_t*)0x7fff001fecbc = t490;
    *(uint8_t*)0x7fff001fecbb = t491;
    *(uint8_t*)0x7fff001fecba = t492;
    *(uint8_t*)0x7fff001fecb9 = t493;
    *(uint64_t*)0x7fff001fecb8 = v10109;

    // 0x181332551: movlhps xmm0, xmm1
    *(bytes<0>*)<sym> = t494;

    // 0x181332565: movups xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0xb7 = t443;
    *(uint8_t*)0xb6 = t444;
    *(uint8_t*)0xb5 = t445;
    *(uint8_t*)0xb4 = t446;
    *(uint8_t*)0xb3 = t447;
    *(uint8_t*)0xb2 = t448;
    *(uint8_t*)0xb1 = t449;
    *(uint8_t*)0xb0 = t495;
    *(uint8_t*)0xaf = t436;
    *(uint8_t*)0xae = t437;
    *(uint8_t*)0xad = t438;
    *(uint8_t*)0xac = t439;
    *(uint8_t*)0xab = t440;
    *(uint8_t*)0xaa = t441;
    *(uint8_t*)0xa9 = t442;
    *(uint128_t*)0xa8 = v10307;

    // 0x1813325c7: mov qword ptr [r10 + r12], r14
    *(uint8_t*)0xbf = 0x0;
    *(uint8_t*)0xbe = 0x0;
    *(uint8_t*)0xbd = 0x60;
    *(uint8_t*)0xbc = 0x0;
    *(uint8_t*)0xbb = 0x0;
    *(uint8_t*)0xba = 0x0;
    *(uint8_t*)0xb9 = 0x4;
    *(uint64_t*)0xb8 = v10434;

    // 0x181332613: mov qword ptr [r10 + rsi], r11
    *(uint8_t*)0xc7 = 0x0;
    *(uint8_t*)0xc6 = 0x0;
    *(uint8_t*)0xc5 = 0x0;
    *(uint8_t*)0xc4 = 0x0;
    *(uint8_t*)0xc3 = 0x0;
    *(uint8_t*)0xc2 = 0x0;
    *(uint8_t*)0xc1 = 0x0;
    *(uint64_t*)0xc0 = v10512;

    // 0x181332687: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x7;
    *(uint8_t*)0x7fff001fee46 = 0x95;
    *(uint8_t*)0x7fff001fee45 = 0xec;
    *(uint8_t*)0x7fff001fee44 = 0x15;
    *(uint8_t*)0x7fff001fee43 = 0x50;
    *(uint8_t*)0x7fff001fee42 = 0x50;
    *(uint8_t*)0x7fff001fee41 = 0x76;
    *(uint64_t*)0x7fff001fee40 = v10627;

    // 0x181332692: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t496;
    *(uint8_t*)0x7fff001feebe = t497;
    *(uint8_t*)0x7fff001feebd = t498;
    *(uint8_t*)0x7fff001feebc = t499;
    *(uint8_t*)0x7fff001feebb = t500;
    *(uint8_t*)0x7fff001feeba = t501;
    *(uint8_t*)0x7fff001feeb9 = t502;
    *(uint64_t*)0x7fff001feeb8 = v10640;

    // 0x18133269e: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t503;
    *(uint8_t*)0x7fff001feec6 = t504;
    *(uint8_t*)0x7fff001feec5 = t505;
    *(uint8_t*)0x7fff001feec4 = t506;
    *(uint8_t*)0x7fff001feec3 = t507;
    *(uint8_t*)0x7fff001feec2 = t508;
    *(uint8_t*)0x7fff001feec1 = t509;
    *(uint64_t*)0x7fff001feec0 = v10653;

    // 0x1813326a6: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t510;
    *(uint8_t*)0x7fff001feefe = t511;
    *(uint8_t*)0x7fff001feefd = t512;
    *(uint8_t*)0x7fff001feefc = t513;
    *(uint8_t*)0x7fff001feefb = t514;
    *(uint8_t*)0x7fff001feefa = t515;
    *(uint8_t*)0x7fff001feef9 = t516;
    *(uint64_t*)0x7fff001feef8 = v10078;

    // 0x1813326ae: mov qword ptr [r12 + 0x148], r8
    *(uint8_t*)0x7fff001fef8f = t517;
    *(uint8_t*)0x7fff001fef8e = t518;
    *(uint8_t*)0x7fff001fef8d = t519;
    *(uint8_t*)0x7fff001fef8c = t520;
    *(uint8_t*)0x7fff001fef8b = t521;
    *(uint8_t*)0x7fff001fef8a = t522;
    *(uint8_t*)0x7fff001fef89 = t523;
    *(uint64_t*)0x7fff001fef88 = v10541;

    // 0x1813326b6: mov qword ptr [r12 + 0x140], rdx
    *(uint8_t*)0x7fff001fef87 = t524;
    *(uint8_t*)0x7fff001fef86 = t525;
    *(uint8_t*)0x7fff001fef85 = t526;
    *(uint8_t*)0x7fff001fef84 = t527;
    *(uint8_t*)0x7fff001fef83 = t528;
    *(uint8_t*)0x7fff001fef82 = t529;
    *(uint8_t*)0x7fff001fef81 = t530;
    *(uint64_t*)0x7fff001fef80 = v10533;

    // 0x1813326e7: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v10756;

    // 0x1813326ef: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10748;

    // 0x18133279e: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x50;
    *(uint8_t*)0x7fff001fefb6 = 0xdf;
    *(uint8_t*)0x7fff001fefb5 = 0xba;
    *(uint8_t*)0x7fff001fefb4 = 0xec;
    *(uint8_t*)0x7fff001fefb3 = 0x70;
    *(uint8_t*)0x7fff001fefb2 = 0xc;
    *(uint8_t*)0x7fff001fefb1 = 0x11;
    *(uint64_t*)0x7fff001fefb0 = v10896;

    // 0x1813327dd: mov qword ptr [r12 + 0x188], r10
    *(uint8_t*)0x7fff001fefcf = t531;
    *(uint8_t*)0x7fff001fefce = t532;
    *(uint8_t*)0x7fff001fefcd = t533;
    *(uint8_t*)0x7fff001fefcc = t534;
    *(uint8_t*)0x7fff001fefcb = t535;
    *(uint8_t*)0x7fff001fefca = t536;
    *(uint8_t*)0x7fff001fefc9 = t537;
    *(uint64_t*)0x7fff001fefc8 = v11075;

    // 0x1813327e5: mov qword ptr [r12 + 0x180], r9
    *(uint8_t*)0x7fff001fefc7 = t538;
    *(uint8_t*)0x7fff001fefc6 = t539;
    *(uint8_t*)0x7fff001fefc5 = t540;
    *(uint8_t*)0x7fff001fefc4 = t541;
    *(uint8_t*)0x7fff001fefc3 = t542;
    *(uint8_t*)0x7fff001fefc2 = t543;
    *(uint8_t*)0x7fff001fefc1 = t544;
    *(uint64_t*)0x7fff001fefc0 = v11067;

    // 0x181332823: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11151;

    // 0x1803d830a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x83;
    *(uint64_t*)0x7fff001fee38 = 0x1803d830f;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t545;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t546;

    // 0x1803d8317: call 0x180198ab6
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x1803d831c;

    // 0x180198ab6: push r15
    *(uint8_t*)0x7fff001feff7 = t547;
    *(uint8_t*)0x7fff001feff6 = t548;
    *(uint8_t*)0x7fff001feff5 = t549;
    *(uint8_t*)0x7fff001feff4 = t550;
    *(uint8_t*)0x7fff001feff3 = t551;
    *(uint8_t*)0x7fff001feff2 = t552;
    *(uint8_t*)0x7fff001feff1 = t553;
    *(uint64_t*)0x7fff001feff0 = v11430;

    // 0x180198ab8: push r14
    *(uint8_t*)0x7fff001fefef = t554;
    *(uint8_t*)0x7fff001fefee = t555;
    *(uint8_t*)0x7fff001fefed = t556;
    *(uint8_t*)0x7fff001fefec = t557;
    *(uint8_t*)0x7fff001fefeb = t558;
    *(uint8_t*)0x7fff001fefea = t559;
    *(uint8_t*)0x7fff001fefe9 = t560;
    *(uint64_t*)0x7fff001fefe8 = v11434;

    // 0x180198aba: push rsi
    *(uint8_t*)0x7fff001fefe7 = t561;
    *(uint8_t*)0x7fff001fefe6 = t562;
    *(uint8_t*)0x7fff001fefe5 = t563;
    *(uint8_t*)0x7fff001fefe4 = t564;
    *(uint8_t*)0x7fff001fefe3 = t565;
    *(uint8_t*)0x7fff001fefe2 = t566;
    *(uint8_t*)0x7fff001fefe1 = t567;
    *(uint64_t*)0x7fff001fefe0 = v11450;

    // 0x180198abb: push rdi
    *(uint8_t*)0x7fff001fefdf = t568;
    *(uint8_t*)0x7fff001fefde = t569;
    *(uint8_t*)0x7fff001fefdd = t570;
    *(uint8_t*)0x7fff001fefdc = t571;
    *(uint8_t*)0x7fff001fefdb = t572;
    *(uint8_t*)0x7fff001fefda = t573;
    *(uint8_t*)0x7fff001fefd9 = t574;
    *(uint64_t*)0x7fff001fefd8 = v11408;

    // 0x180198abc: push rbp
    *(uint8_t*)0x7fff001fefd7 = t575;
    *(uint8_t*)0x7fff001fefd6 = t576;
    *(uint8_t*)0x7fff001fefd5 = t577;
    *(uint8_t*)0x7fff001fefd4 = t578;
    *(uint8_t*)0x7fff001fefd3 = t579;
    *(uint8_t*)0x7fff001fefd2 = t580;
    *(uint8_t*)0x7fff001fefd1 = t581;
    *(uint64_t*)0x7fff001fefd0 = v11465;

    // 0x180198abd: push rbx
    *(uint8_t*)0x7fff001fefcf = t582;
    *(uint8_t*)0x7fff001fefce = t583;
    *(uint8_t*)0x7fff001fefcd = t584;
    *(uint8_t*)0x7fff001fefcc = t585;
    *(uint8_t*)0x7fff001fefcb = t586;
    *(uint8_t*)0x7fff001fefca = t587;
    *(uint8_t*)0x7fff001fefc9 = t588;
    *(uint64_t*)0x7fff001fefc8 = v11442;

    // 0x180198af8: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11621;

    // 0x180198b85: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x19;
    *(uint8_t*)0x7fff001fef99 = 0x8b;
    *(uint64_t*)0x7fff001fef98 = 0x180198b88;

    // 0x45b87cacd9d3c4a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x45b87cacd9d3c4a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x45b87cacd9d3c4aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x45b87cacd9d3c4ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x45b87cacd9d3c4ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x45b87cacd9d3c4b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x45b87cacd9d3c4b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x45b87cacd9d3c4b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x45b87cacd9d3c4b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x45b87cacd9d3c4b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x45b87cacd9d3c4ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x45b87cacd9d3c4bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x45b87cacd9d3c4be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x45b87cacd9d3c4c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x45b87cacd9d3c4c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x45b87cacd9d3c4c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x45b87cacd9d3c4c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x45b87cacd9d3c4c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x45b87cacd9d3c4ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x45b87cacd9d3c4cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x45b87cacd9d3c4ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x45b87cacd9d3c4d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x45b87cacd9d3c4d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x45b87cacd9d3c4d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x45b87cacd9d3c4d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x45b87cacd9d3c4d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x45b87cacd9d3c4da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x45b87cacd9d3c4dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x45b87cacd9d3c4de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x45b87cacd9d3c4e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x45b87cacd9d3c4e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x45b87cacd9d3c4e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x45b87cacd9d3c4e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x45b87cacd9d3c4e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x45b87cacd9d3c4ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x45b87cacd9d3c4ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x45b87cacd9d3c4ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x45b87cacd9d3c4f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x45b87cacd9d3c4f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x45b87cacd9d3c4f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x45b87cacd9d3c4f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;
```
