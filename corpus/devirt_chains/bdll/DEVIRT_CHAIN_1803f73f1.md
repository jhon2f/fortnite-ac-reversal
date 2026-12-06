# Devirtualized pseudocode — chain bdll_1803f73f1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f73f1` |
| seed | `0xa6ac3a9a02583f5a` |
| insns_emulated | `4000` |
| expected_insns | `1334` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x72df84da6c9339e1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1276 |
| raw mem_writes | 6737 |
| stmts after lifting | 2985 |
| constant-only writes before fold | 1851 |
| constant-only writes after fold  | 1851 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 1057 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x553d045547ea9ced
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x72df84da6c9339e3
```

## CSE common sub-expressions

```
    t1 = (v3558 + v3332)
    t2 = (v3626 - v3616)
    t3 = (v3636 + v3628)
    t4 = (v3655 + v3616)
    t5 = (v3822 - v3330)
    t6 = (v5591 & v5587)
    t7 = (v5593 * 0x2)
    t8 = (v5587 + v5589)
    t9 = (v5622 - v5620)
   t10 = (v5642 & v5640)
   t11 = (v5630 & v5640)
   t12 = (v5632 & v5640)
   t13 = (v5665 >> 0x22)
   t14 = (v5589 >> 0x21)
   t15 = zext<?>(v5681)
   t16 = concat(0x0, (((~(v5698) & ~(v5702)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v5706)
   t18 = zext<?>(v5722)
   t19 = zext<?>(v5731)
   t20 = zext<?>(v5740)
   t21 = (v5741 << 0x22)
   t22 = (v5749 | v5658)
   t23 = (v6083 - v5756)
   t24 = (v6132 - v6101)
   t25 = (v6155 + v6147)
   t26 = (v6183 ^ v6179)
   t27 = (v6185 * v6179)
   t28 = (v6196 >> 0x3c)
   t29 = (v6205 >> 0x20)
   t30 = (v6207 >> (zext<64>(extract<7:0>(v6198)) & 0x3f))
   t31 = (v6214 ^ v6192)
   t32 = (v6240 * v6179)
   t33 = (v6253 ^ v6251)
   t34 = (v6255 * v6251)
   t35 = (v6266 >> 0x3c)
   t36 = (v6275 >> 0x20)
   t37 = (v6277 >> (zext<64>(extract<7:0>(v6268)) & 0x3f))
   t38 = (v6284 ^ v6262)
   t39 = (v6291 * v6251)
   t40 = (v6298 ^ v6247)
   t41 = (v6309 + v6302)
   t42 = (v6321 ^ v6319)
   t43 = (v6323 * v6319)
   t44 = (v6334 >> 0x3c)
   t45 = (v6343 >> 0x20)
   t46 = (v6345 >> (zext<64>(extract<7:0>(v6336)) & 0x3f))
   t47 = (v6352 ^ v6330)
   t48 = (v6359 * v6319)
   t49 = (v6366 ^ v6247)
   t50 = (v6379 ^ v6377)
   t51 = (v6381 * v6377)
   t52 = (v6392 >> 0x3c)
   t53 = (v6401 >> 0x20)
   t54 = (v6403 >> (zext<64>(extract<7:0>(v6394)) & 0x3f))
   t55 = (v6417 ^ v6370)
   t56 = (v6410 ^ v6388)
   t57 = (v6426 * v6377)
   t58 = (v6433 ^ v6247)
   t59 = (v6444 ^ v6437)
   t60 = (v6446 | v6419)
   t61 = concat(0x0, ((v6465 == 1) ? 0x1 : 0x0))
   t62 = (v6471 ^ v6469)
   t63 = (v6473 * v6469)
   t64 = (v6484 >> 0x3c)
   t65 = (v6493 >> 0x20)
   t66 = (v6495 >> (zext<64>(extract<7:0>(v6486)) & 0x3f))
   t67 = (v6502 ^ v6480)
   t68 = (v6509 * v6469)
   t69 = (v6516 ^ v6247)
   t70 = concat(0x0, ((v6535 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v6541)
   t72 = (v6311 * v6542)
   t73 = (v6588 - v6560)
   t74 = (v6679 - v6642)
   t75 = (v6693 ^ v6689)
   t76 = (v6695 * v6689)
   t77 = (v6706 >> 0x3c)
   t78 = (v6715 >> 0x20)
   t79 = (v6717 >> (zext<64>(extract<7:0>(v6708)) & 0x3f))
   t80 = (v6731 + v6681)
   t81 = (v6724 ^ v6702)
   t82 = (v6741 * v6689)
   t83 = (v6754 ^ v6752)
   t84 = (v6756 * v6752)
   t85 = (v6767 >> 0x3c)
   t86 = (v6776 >> 0x20)
   t87 = (v6778 >> (zext<64>(extract<7:0>(v6769)) & 0x3f))
   t88 = (v6785 ^ v6763)
   t89 = (v6792 * v6752)
   t90 = (v6799 ^ v6748)
   t91 = (v6810 ^ v6803)
   t92 = (v6821 ^ v6819)
   t93 = (v6823 * v6819)
   t94 = (v6834 >> 0x3c)
   t95 = (v6843 >> 0x20)
   t96 = (v6845 >> (zext<64>(extract<7:0>(v6836)) & 0x3f))
   t97 = (v6852 ^ v6830)
   t98 = (v6859 * v6819)
   t99 = (v6866 ^ v6748)
  t100 = (v6879 ^ v6877)
  t101 = (v6881 * v6877)
  t102 = (v6892 >> 0x3c)
  t103 = (v6901 >> 0x20)
  t104 = (v6903 >> (zext<64>(extract<7:0>(v6894)) & 0x3f))
  t105 = (v6917 ^ v6870)
  t106 = (v6919 | v6812)
  t107 = (v6910 ^ v6888)
  t108 = (v6933 * v6877)
  t109 = (v6940 ^ v6748)
  t110 = (v6951 ^ v6944)
  t111 = (v7010 - v6997)
  t112 = -(v6997)
  t113 = (v6953 | v6926)
  t114 = concat(0x0, ((v7059 == 1) ? 0x1 : 0x0))
  t115 = (v7065 ^ v7063)
  t116 = (v7067 * v7063)
  t117 = (v7078 >> 0x3c)
  t118 = (v7087 >> 0x20)
  t119 = (v7089 >> (zext<64>(extract<7:0>(v7080)) & 0x3f))
  t120 = (v7096 ^ v7074)
  t121 = (v7103 * v7063)
  t122 = (v7110 ^ v6748)
  t123 = (v7132 - v6642)
  t124 = (v7169 + v7161)
  t125 = (v7222 + v7214)
  t126 = (v7666 - v6642)
  t127 = (v7710 + v7702)
  t128 = (v6642 + v3187)
  t129 = (v7752 + v7744)
  t130 = (v7807 - v7805)
  t131 = (v7866 + v7805)
  t132 = (v8189 - v8191)
  t133 = (v8237 + v8255)
  t134 = (v8255 - v8191)
  t135 = (v8356 * v8358)
  t136 = (v8358 - v8315)
  t137 = (v8364 + v8372)
  t138 = (v8410 - v8315)
  t139 = (v8426 + v8372)
  t140 = (v8490 - v8507)
  t141 = (v8521 * v8507)
  t142 = (v8718 + v3345)
  t143 = (v8755 + v8712)
  t144 = (v9384 + v7114)
  t145 = (v9386 + v9410)
  t146 = (v9583 * v9585)
  t147 = (v9591 * v9585)
  t148 = (v9597 + v9593)
  t149 = (v9619 + v9611)
  t150 = (v9641 + v9633)
  t151 = (v9663 + v9655)
  t152 = (v9685 + v9677)
  t153 = (v9707 + v9699)
  t154 = (v9587 + v3226)
  t155 = (v9777 + v9769)
  t156 = (v9779 + v9065)
  t157 = (v9985 * v9983)
  t158 = (v9991 >> 0x20)
  t159 = (v10000 >> 0x3c)
  t160 = (v9993 >> (zext<64>(extract<7:0>(v10002)) & 0x3f))
  t161 = (v10009 ^ v9987)
  t162 = (v10016 * v9983)
  t163 = (v10023 ^ v9981)
  t164 = (v10034 * v10027)
  t165 = -(v10036)
  t166 = (v10052 * v10027)
  t167 = -(v10054)
  t168 = (v10070 * v10027)
  t169 = -(v10072)
  t170 = (v10088 * v10027)
  t171 = -(v10090)
  t172 = (v10106 * v10027)
  t173 = (v10112 ^ v9981)
  t174 = (v10114 ^ v10108)
  t175 = (v10128 * v10027)
  t176 = (v10134 - v10130)
  t177 = extract<63:56>(v2059)
  t178 = extract<55:48>(v2059)
  t179 = extract<47:40>(v2059)
  t180 = extract<39:32>(v2059)
  t181 = extract<31:24>(v2059)
  t182 = extract<23:16>(v2059)
  t183 = extract<15:8>(v2059)
  t184 = extract<63:56>(v2050)
  t185 = extract<55:48>(v2050)
  t186 = extract<47:40>(v2050)
  t187 = extract<39:32>(v2050)
  t188 = extract<31:24>(v2050)
  t189 = extract<23:16>(v2050)
  t190 = extract<15:8>(v2050)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2048)
  t199 = extract<55:48>(v2048)
  t200 = extract<47:40>(v2048)
  t201 = extract<39:32>(v2048)
  t202 = extract<31:24>(v2048)
  t203 = extract<23:16>(v2048)
  t204 = extract<15:8>(v2048)
  t205 = extract<63:56>(v2049)
  t206 = extract<55:48>(v2049)
  t207 = extract<47:40>(v2049)
  t208 = extract<39:32>(v2049)
  t209 = extract<31:24>(v2049)
  t210 = extract<23:16>(v2049)
  t211 = extract<15:8>(v2049)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2051)
  t227 = extract<55:48>(v2051)
  t228 = extract<47:40>(v2051)
  t229 = extract<39:32>(v2051)
  t230 = extract<31:24>(v2051)
  t231 = extract<23:16>(v2051)
  t232 = extract<15:8>(v2051)
  t233 = extract<63:56>(v2247)
  t234 = extract<55:48>(v2247)
  t235 = extract<47:40>(v2247)
  t236 = extract<39:32>(v2247)
  t237 = extract<31:24>(v2247)
  t238 = extract<23:16>(v2247)
  t239 = extract<15:8>(v2247)
  t240 = extract<63:56>(v2058)
  t241 = extract<55:48>(v2058)
  t242 = extract<47:40>(v2058)
  t243 = extract<39:32>(v2058)
  t244 = extract<31:24>(v2058)
  t245 = extract<23:16>(v2058)
  t246 = extract<15:8>(v2058)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v3200)
  t262 = extract<55:48>(v3200)
  t263 = extract<47:40>(v3200)
  t264 = extract<39:32>(v3200)
  t265 = extract<31:24>(v3200)
  t266 = extract<23:16>(v3200)
  t267 = extract<15:8>(v3200)
  t268 = extract<63:56>(v3213)
  t269 = extract<55:48>(v3213)
  t270 = extract<47:40>(v3213)
  t271 = extract<39:32>(v3213)
  t272 = extract<31:24>(v3213)
  t273 = extract<23:16>(v3213)
  t274 = extract<15:8>(v3213)
  t275 = extract<63:56>(v3265)
  t276 = extract<55:48>(v3265)
  t277 = extract<47:40>(v3265)
  t278 = extract<39:32>(v3265)
  t279 = extract<31:24>(v3265)
  t280 = extract<23:16>(v3265)
  t281 = extract<15:8>(v3265)
  t282 = extract<63:56>(v3278)
  t283 = extract<55:48>(v3278)
  t284 = extract<47:40>(v3278)
  t285 = extract<39:32>(v3278)
  t286 = extract<31:24>(v3278)
  t287 = extract<23:16>(v3278)
  t288 = extract<15:8>(v3278)
  t289 = extract<63:56>(v3291)
  t290 = extract<55:48>(v3291)
  t291 = extract<47:40>(v3291)
  t292 = extract<39:32>(v3291)
  t293 = extract<31:24>(v3291)
  t294 = extract<23:16>(v3291)
  t295 = extract<15:8>(v3291)
  t296 = extract<63:56>(v3304)
  t297 = extract<55:48>(v3304)
  t298 = extract<47:40>(v3304)
  t299 = extract<39:32>(v3304)
  t300 = extract<31:24>(v3304)
  t301 = extract<23:16>(v3304)
  t302 = extract<15:8>(v3304)
  t303 = extract<63:56>(v3317)
  t304 = extract<55:48>(v3317)
  t305 = extract<47:40>(v3317)
  t306 = extract<39:32>(v3317)
  t307 = extract<31:24>(v3317)
  t308 = extract<23:16>(v3317)
  t309 = extract<15:8>(v3317)
  t310 = extract<63:56>(v3332)
  t311 = extract<55:48>(v3332)
  t312 = extract<47:40>(v3332)
  t313 = extract<39:32>(v3332)
  t314 = extract<31:24>(v3332)
  t315 = extract<23:16>(v3332)
  t316 = extract<15:8>(v3332)
  t317 = extract<63:56>(v3345)
  t318 = extract<55:48>(v3345)
  t319 = extract<47:40>(v3345)
  t320 = extract<39:32>(v3345)
  t321 = extract<31:24>(v3345)
  t322 = extract<23:16>(v3345)
  t323 = extract<15:8>(v3345)
  t324 = extract<63:56>(v3397)
  t325 = extract<55:48>(v3397)
  t326 = extract<47:40>(v3397)
  t327 = extract<39:32>(v3397)
  t328 = extract<31:24>(v3397)
  t329 = extract<23:16>(v3397)
  t330 = extract<15:8>(v3397)
  t331 = (extract<31:0>(v5674) & 0x188f8f10)
  t332 = (v5658 - v5651)
  t333 = (extract<31:0>(v5704) | v5681)
  t334 = (v5651 - v5644)
  t335 = (extract<31:0>(v5667) + zext<?>(v5716))
  t336 = (v5722 - v5706)
  t337 = (v5731 + 0xc47c788)
  t338 = extract<63:56>(v5756)
  t339 = extract<55:48>(v5756)
  t340 = extract<47:40>(v5756)
  t341 = extract<39:32>(v5756)
  t342 = extract<31:24>(v5756)
  t343 = extract<23:16>(v5756)
  t344 = extract<15:8>(v5756)
  t345 = extract<63:56>(v6221)
  t346 = extract<55:48>(v6221)
  t347 = extract<47:40>(v6221)
  t348 = extract<39:32>(v6221)
  t349 = extract<31:24>(v6221)
  t350 = extract<23:16>(v6221)
  t351 = extract<15:8>(v6221)
  t352 = (v6520 - v6527)
  t353 = (extract<31:0>(v6539) & extract<31:0>(v6467))
  t354 = extract<63:56>(v6542)
  t355 = extract<55:48>(v6542)
  t356 = extract<47:40>(v6542)
  t357 = extract<39:32>(v6542)
  t358 = extract<31:24>(v6541)
  t359 = extract<23:16>(v6541)
  t360 = extract<15:8>(v6541)
  t361 = extract<63:56>(v7114)
  t362 = extract<55:48>(v7114)
  t363 = extract<47:40>(v7114)
  t364 = extract<39:32>(v7114)
  t365 = extract<31:24>(v7114)
  t366 = extract<23:16>(v7114)
  t367 = extract<15:8>(v7114)
  t368 = extract<63:56>(v7527)
  t369 = extract<55:48>(v7527)
  t370 = extract<47:40>(v7527)
  t371 = extract<39:32>(v7527)
  t372 = extract<31:24>(v7527)
  t373 = extract<23:16>(v7527)
  t374 = extract<15:8>(v7527)
  t375 = extract<63:56>(v7786)
  t376 = extract<55:48>(v7786)
  t377 = extract<47:40>(v7786)
  t378 = extract<39:32>(v7786)
  t379 = extract<31:24>(v7786)
  t380 = extract<23:16>(v7786)
  t381 = extract<15:8>(v7786)
  t382 = extract<63:56>(v7924)
  t383 = extract<55:48>(v7924)
  t384 = extract<47:40>(v7924)
  t385 = extract<39:32>(v7924)
  t386 = extract<31:24>(v7924)
  t387 = extract<23:16>(v7924)
  t388 = extract<15:8>(v7924)
  t389 = extract<63:56>(v8492)
  t390 = extract<55:48>(v8492)
  t391 = extract<47:40>(v8492)
  t392 = extract<39:32>(v8492)
  t393 = extract<31:24>(v8492)
  t394 = extract<23:16>(v8492)
  t395 = extract<15:8>(v8492)
  t396 = extract<63:56>(v8598)
  t397 = extract<55:48>(v8598)
  t398 = extract<47:40>(v8598)
  t399 = extract<39:32>(v8598)
  t400 = extract<31:24>(v8598)
  t401 = extract<23:16>(v8598)
  t402 = extract<15:8>(v8598)
  t403 = extract<63:56>(v9065)
  t404 = extract<55:48>(v9065)
  t405 = extract<47:40>(v9065)
  t406 = extract<39:32>(v9065)
  t407 = extract<31:24>(v9065)
  t408 = extract<23:16>(v9065)
  t409 = extract<15:8>(v9065)
  t410 = extract<63:56>(v9078)
  t411 = extract<55:48>(v9078)
  t412 = extract<47:40>(v9078)
  t413 = extract<39:32>(v9078)
  t414 = extract<31:24>(v9078)
  t415 = extract<23:16>(v9078)
  t416 = extract<15:8>(v9078)
  t417 = extract<63:56>(v9117)
  t418 = extract<55:48>(v9117)
  t419 = extract<47:40>(v9117)
  t420 = extract<39:32>(v9117)
  t421 = extract<31:24>(v9117)
  t422 = extract<23:16>(v9117)
  t423 = extract<15:8>(v9117)
  t424 = extract<63:56>(v8651)
  t425 = extract<55:48>(v8651)
  t426 = extract<47:40>(v8651)
  t427 = extract<39:32>(v8651)
  t428 = extract<31:24>(v8651)
  t429 = extract<23:16>(v8651)
  t430 = extract<15:8>(v8651)
  t431 = extract<63:56>(v9163)
  t432 = extract<55:48>(v9163)
  t433 = extract<47:40>(v9163)
  t434 = extract<39:32>(v9163)
  t435 = extract<31:24>(v9163)
  t436 = extract<23:16>(v9163)
  t437 = extract<15:8>(v9163)
  t438 = extract<63:56>(v8759)
  t439 = extract<55:48>(v8759)
  t440 = extract<47:40>(v8759)
  t441 = extract<39:32>(v8759)
  t442 = extract<31:24>(v8759)
  t443 = extract<23:16>(v8759)
  t444 = extract<15:8>(v8759)
  t445 = extract<63:56>(v9253)
  t446 = extract<55:48>(v9253)
  t447 = extract<47:40>(v9253)
  t448 = extract<39:32>(v9253)
  t449 = extract<31:24>(v9253)
  t450 = extract<23:16>(v9253)
  t451 = extract<15:8>(v9253)
  t452 = extract<63:56>(v9843)
  t453 = extract<55:48>(v9843)
  t454 = extract<47:40>(v9843)
  t455 = extract<39:32>(v9843)
  t456 = extract<31:24>(v9843)
  t457 = extract<23:16>(v9843)
  t458 = extract<15:8>(v9843)
  t459 = extract<63:56>(v9847)
  t460 = extract<55:48>(v9847)
  t461 = extract<47:40>(v9847)
  t462 = extract<39:32>(v9847)
  t463 = extract<31:24>(v9847)
  t464 = extract<23:16>(v9847)
  t465 = extract<15:8>(v9847)
  t466 = extract<63:56>(v9863)
  t467 = extract<55:48>(v9863)
  t468 = extract<47:40>(v9863)
  t469 = extract<39:32>(v9863)
  t470 = extract<31:24>(v9863)
  t471 = extract<23:16>(v9863)
  t472 = extract<15:8>(v9863)
  t473 = extract<63:56>(v9821)
  t474 = extract<55:48>(v9821)
  t475 = extract<47:40>(v9821)
  t476 = extract<39:32>(v9821)
  t477 = extract<31:24>(v9821)
  t478 = extract<23:16>(v9821)
  t479 = extract<15:8>(v9821)
  t480 = extract<7:0>(v10130)
  t481 = (0x2 * extract<7:0>(v10130))
  t482 = (0x3 * extract<7:0>(v10130))
  t483 = (0x4 * extract<7:0>(v10130))
  t484 = (0x5 * extract<7:0>(v10130))
  t485 = (0x6 * extract<7:0>(v10130))
  t486 = (0x7 * extract<7:0>(v10130))
  t487 = (0x8 * extract<7:0>(v10130))
  t488 = (0x9 * extract<7:0>(v10130))
  t489 = (0xa * extract<7:0>(v10130))
  t490 = (0xb * extract<7:0>(v10130))
  t491 = (0xc * extract<7:0>(v10130))
  t492 = (0xd * extract<7:0>(v10130))
  t493 = (0xe * extract<7:0>(v10130))
  t494 = (0xf * extract<7:0>(v10130))
  t495 = (0x10 * extract<7:0>(v10130))
  t496 = (0x11 * extract<7:0>(v10130))
  t497 = (0x12 * extract<7:0>(v10130))
  t498 = (0x13 * extract<7:0>(v10130))
  t499 = (0x14 * extract<7:0>(v10130))
  t500 = (0x15 * extract<7:0>(v10130))
  t501 = (0x16 * extract<7:0>(v10130))
  t502 = (0x17 * extract<7:0>(v10130))
  t503 = (0x18 * extract<7:0>(v10130))
  t504 = (0x19 * extract<7:0>(v10130))
  t505 = (0x1a * extract<7:0>(v10130))
  t506 = (0x1b * extract<7:0>(v10130))
  t507 = (0x1c * extract<7:0>(v10130))
  t508 = (0x1d * extract<7:0>(v10130))
  t509 = (0x1e * extract<7:0>(v10130))
  t510 = (0x1f * extract<7:0>(v10130))
  t511 = (0x20 * extract<7:0>(v10130))
  t512 = (0x21 * extract<7:0>(v10130))
  t513 = (0x22 * extract<7:0>(v10130))
  t514 = (0x23 * extract<7:0>(v10130))
  t515 = (0x24 * extract<7:0>(v10130))
  t516 = (0x25 * extract<7:0>(v10130))
  t517 = (0x26 * extract<7:0>(v10130))
  t518 = (0x27 * extract<7:0>(v10130))
  t519 = (0x28 * extract<7:0>(v10130))
  t520 = (0x29 * extract<7:0>(v10130))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181707b7b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d261f8: mov rbp, rsp
    rbp = v2770;

    // 0x180d26202: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180d2620a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180d2624a: mov rdi, rdx
    rdi = v2852;

    // 0x180d26257: mov rcx, rdx
    rcx = v2858;

    // 0x180d2625a: mov r9, rdx
    r9 = v2858;

    // 0x180d26275: mov r8, rdi
    r8 = v2854;

    // 0x180d2627f: add rax, rdx
    rax = v2916;

    // 0x180d2629e: mov rdi, r9
    rdi = v2868;

    // 0x180d262fa: sub rdi, rcx
    rdi = v3051;

    // 0x180d2630d: add rdx, rcx
    rdx = v3077;

    // 0x180d26314: add rdx, r8
    rdx = v3085;

    // 0x180d2633b: mov r14, rdi
    r14 = v3107;

    // 0x180d26376: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180d26381: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180d2638d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180d26396: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180d263ba: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180d263c6: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180d263d5: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180d263e1: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180d263f0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180d26407: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x180d26416: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180d26443: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180d26452: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180d26495: mov r9, rsi
    r9 = v3029;

    // 0x180d264bd: add rdi, rsi
    rdi = v3475;

    // 0x180d2651a: mov rdi, rsi
    rdi = v3612;

    // 0x180d2651d: add rax, r13
    rax = t1;

    // 0x180d26527: mov rdx, r8
    rdx = v3624;

    // 0x180d2652a: sub rdx, rax
    rdx = t2;

    // 0x180d26537: add rsi, rdx
    rsi = t3;

    // 0x180d2653a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2822;

    // 0x180d26541: or rdx, rdi
    rdx = v3646;

    // 0x180d26544: imul rsi, rdx
    rsi = v3638;

    // 0x180d26548: mov rbx, rdx
    rbx = v3648;

    // 0x180d2654f: add rsi, rax
    rsi = t4;

    // 0x180d26571: mov rsi, r11
    rsi = v2792;

    // 0x180d26577: mov r14, r8
    r14 = v3624;

    // 0x180d2657d: mov r8, rsi
    r8 = v3706;

    // 0x180d265a3: mov r13, r15
    r13 = v2794;

    // 0x180d265ad: sub rdx, rsi
    rdx = v3773;

    // 0x180d265c5: add r8, rsi
    r8 = v3747;

    // 0x180d265c8: mov r15, rcx
    r15 = v3397;

    // 0x180d265cb: sub r15, r10
    r15 = t5;

    // 0x180d265d2: add r15, r10
    r15 = v3330;

    // 0x180d26600: mov rcx, r14
    rcx = v3714;

    // 0x180d26603: sub rcx, rax
    rcx = v3892;

    // 0x180d26606: imul rcx, rbx
    rcx = v3894;

    // 0x180d2660e: lea rdi, [r8 + rbp]
    rdi = v2782;

    // 0x180d2663b: mov rdi, rcx
    rdi = v3906;

    // 0x180d2663e: mov r11, rcx
    r11 = v3906;

    // 0x180d2664c: mov r10, rax
    r10 = v3682;

    // 0x180d2667e: or r13, r14
    r13 = v4080;

    // 0x180d26691: mov r12, r11
    r12 = v3979;

    // 0x180d26698: mov r14, rax
    r14 = v3682;

    // 0x180d266c3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3910;

    // 0x180d266f8: or r13, rdi
    r13 = v4280;

    // 0x180d26705: mov r9, r13
    r9 = v4296;

    // 0x180d26708: xor r9, r8
    r9 = v4303;

    // 0x180d2670f: mov rcx, r9
    rcx = v4314;

    // 0x180d26716: mov rdi, r9
    rdi = v4314;

    // 0x180d2672a: mov r10, r13
    r10 = v4296;

    // 0x180d2672d: xor r10, rax
    r10 = v4343;

    // 0x180d26734: mov rcx, r10
    rcx = v4354;

    // 0x180d2673b: mov r11, r10
    r11 = v4354;

    // 0x180d26774: mov r8, r13
    r8 = v4296;

    // 0x180d26777: xor r8, rdi
    r8 = v4421;

    // 0x180d2677e: mov rcx, r8
    rcx = v4443;

    // 0x180d26785: mov r9, r8
    r9 = v4443;

    // 0x180d267af: or rcx, rax
    rcx = v4414;

    // 0x180d267cf: mov rdi, r13
    rdi = v4296;

    // 0x180d267d2: xor rdi, rax
    rdi = v4546;

    // 0x180d267d9: mov rcx, rdi
    rcx = v4557;

    // 0x180d267e0: mov r8, rdi
    r8 = v4557;

    // 0x180d26813: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3706;

    // 0x180d2682b: imul rsi, rdx
    rsi = v3884;

    // 0x180d2682f: mov r8, rdx
    r8 = v4662;

    // 0x180d26843: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2794;

    // 0x180d26852: sub rcx, rax
    rcx = v4705;

    // 0x180d26867: add rdx, rax
    rdx = v4713;

    // 0x180d2686a: lea rax, [rdx + rbp]
    rax = v2782;

    // 0x180d2687c: mov rdx, qword ptr [rdx + rax]
    rdx = v3836;

    // 0x180d2689a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3855;

    // 0x180d268a1: imul rcx, r8
    rcx = v4792;

    // 0x180d268b3: imul rax, qword ptr [rbp - 0x58]
    rax = v4812;

    // 0x180d268d7: mov rcx, rdx
    rcx = v4769;

    // 0x180d268f7: mov r10, rcx
    r10 = v4888;

    // 0x180d268fe: mov rax, rcx
    rax = v4888;

    // 0x180d26954: mov r9, rcx
    r9 = v4888;

    // 0x180d2695f: mov rax, rcx
    rax = v4888;

    // 0x180d269da: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3226;

    // 0x180d26a02: mov r8, qword ptr [rbp - 0x78]
    r8 = v2794;

    // 0x180d26a0c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4662;

    // 0x180d26a10: imul rdi, rsi
    rdi = v5334;

    // 0x180d26a1a: imul rax, qword ptr [rbp - 0x58]
    rax = v5356;

    // 0x180d26a36: mov rax, r8
    rax = v5325;

    // 0x180d26a3c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3855;

    // 0x180d26a5d: mov rdi, rax
    rdi = v5405;

    // 0x180d26a70: imul rdx, rsi
    rdx = v5426;

    // 0x180d26a7c: lea rcx, [r8 + rax]
    rcx = v5436;

    // 0x180d26a80: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2858;

    // 0x180d26aa9: sub rsi, rdx
    rsi = v5510;

    // 0x180d26abd: add r8, rax
    r8 = v5540;

    // 0x180d26ac0: add r8, rdx
    r8 = v5548;

    // 0x180d26ac8: add r8, rcx
    r8 = v5556;

    // 0x180d26adc: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3200;

    // 0x180d26ae3: mov rcx, rbx
    rcx = v5589;

    // 0x180d26ae6: and rcx, rax
    rcx = t6;

    // 0x180d26ae9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4866;

    // 0x180d26af4: lea rdx, [rdx + rcx*2]
    rdx = t7;

    // 0x180d26af8: add rax, rbx
    rax = t8;

    // 0x180d26afb: mov rcx, rax
    rcx = v5622;

    // 0x180d26afe: sub rax, rdx
    rax = t9;

    // 0x180d26b0b: mov rsi, rbx
    rsi = v5589;

    // 0x180d26b0e: and rsi, rdx
    rsi = t10;

    // 0x180d26b11: and rcx, rdx
    rcx = t11;

    // 0x180d26b14: and rax, rdx
    rax = t12;

    // 0x180d26b17: mov r12, rbx
    r12 = v5589;

    // 0x180d26b1a: shr r12, 0x22
    r12 = t13;

    // 0x180d26b1e: shr rbx, 0x21
    rbx = t14;

    // 0x180d26b22: and ebx, 0x188f8f10
    rbx = t15;

    // 0x180d26b2d: seta dl
    rdx = t16;

    // 0x180d26b30: or edx, ebx
    rdx = t17;

    // 0x180d26b35: adc r12d, 0
    r12 = t18;

    // 0x180d26b39: sub r12d, edx
    r12 = t19;

    // 0x180d26b3c: add r12d, 0xc47c788
    r12 = t20;

    // 0x180d26b43: shl r12, 0x22
    r12 = t21;

    // 0x180d26b47: or r12, rax
    r12 = t22;

    // 0x180d26b4f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4888;

    // 0x180d26b7b: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4943;

    // 0x180d26bb9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5097;

    // 0x180d26c0e: mov rax, rbx
    rax = v5908;

    // 0x180d26c33: mov rdx, r12
    rdx = v5756;

    // 0x180d26c3d: sub rax, r12
    rax = t23;

    // 0x180d26c40: mov r10, qword ptr [rbp - 0x38]
    r10 = v2854;

    // 0x180d26c52: mov r12, qword ptr [rbp - 0x78]
    r12 = v2794;

    // 0x180d26c59: sub rcx, rdx
    rcx = t24;

    // 0x180d26c5c: sub rcx, rax
    rcx = v6139;

    // 0x180d26c69: add rsi, rcx
    rsi = t25;

    // 0x180d26c6c: add rax, rdx
    rax = v6101;

    // 0x180d26c74: mov r8, rsi
    r8 = v6173;

    // 0x180d26c81: mov r11, qword ptr [rbp - 0x70]
    r11 = v3291;

    // 0x180d26c85: mov rdi, r11
    rdi = v6181;

    // 0x180d26c88: xor rdi, rsi
    rdi = t26;

    // 0x180d26c8b: imul rdi, rsi
    rdi = t27;

    // 0x180d26c8f: mov rcx, rdi
    rcx = v6192;

    // 0x180d26c92: shr rcx, 0x3c
    rcx = t28;

    // 0x180d26c96: mov rdx, rdi
    rdx = v6192;

    // 0x180d26c99: shr rdx, 0x20
    rdx = t29;

    // 0x180d26c9d: shr rdx, cl
    rdx = t30;

    // 0x180d26ca0: add r8, rax
    r8 = v6165;

    // 0x180d26ca7: xor rdx, rdi
    rdx = t31;

    // 0x180d26caa: imul rdx, rsi
    rdx = t32;

    // 0x180d26cb8: mov rsi, r11
    rsi = v6181;

    // 0x180d26cbb: xor rsi, rax
    rsi = t33;

    // 0x180d26cbe: imul rsi, rax
    rsi = t34;

    // 0x180d26cc2: mov rcx, rsi
    rcx = v6262;

    // 0x180d26cc5: shr rcx, 0x3c
    rcx = t35;

    // 0x180d26cc9: mov rdi, rsi
    rdi = v6262;

    // 0x180d26ccc: shr rdi, 0x20
    rdi = t36;

    // 0x180d26cd0: shr rdi, cl
    rdi = t37;

    // 0x180d26cd3: xor rdi, rsi
    rdi = t38;

    // 0x180d26cd6: imul rdi, rax
    rdi = t39;

    // 0x180d26cda: xor rdi, rdx
    rdi = t40;

    // 0x180d26ce7: add rax, rdi
    rax = t41;

    // 0x180d26cf4: mov r8, r11
    r8 = v6181;

    // 0x180d26cf7: xor r8, rdi
    r8 = t42;

    // 0x180d26cfa: imul r8, rdi
    r8 = t43;

    // 0x180d26cfe: mov rcx, r8
    rcx = v6330;

    // 0x180d26d01: shr rcx, 0x3c
    rcx = t44;

    // 0x180d26d05: mov rsi, r8
    rsi = v6330;

    // 0x180d26d08: shr rsi, 0x20
    rsi = t45;

    // 0x180d26d0c: shr rsi, cl
    rsi = t46;

    // 0x180d26d0f: xor rsi, r8
    rsi = t47;

    // 0x180d26d12: imul rsi, rdi
    rsi = t48;

    // 0x180d26d16: xor rsi, rdx
    rsi = t49;

    // 0x180d26d23: mov r8, r11
    r8 = v6181;

    // 0x180d26d26: xor r8, rdi
    r8 = t50;

    // 0x180d26d29: imul r8, rdi
    r8 = t51;

    // 0x180d26d2d: mov rcx, r8
    rcx = v6388;

    // 0x180d26d30: shr rcx, 0x3c
    rcx = t52;

    // 0x180d26d34: mov r9, r8
    r9 = v6388;

    // 0x180d26d37: shr r9, 0x20
    r9 = t53;

    // 0x180d26d3b: shr r9, cl
    r9 = t54;

    // 0x180d26d48: xor rcx, rsi
    rcx = t55;

    // 0x180d26d4b: xor r9, r8
    r9 = t56;

    // 0x180d26d4e: imul r9, rdi
    r9 = t57;

    // 0x180d26d52: xor r9, rdx
    r9 = t58;

    // 0x180d26d5f: xor rdi, r9
    rdi = t59;

    // 0x180d26d64: or rdi, rcx
    rdi = t60;

    // 0x180d26d67: sete sil
    rsi = t61;

    // 0x180d26d75: mov r9, r11
    r9 = v6181;

    // 0x180d26d78: xor r9, rdi
    r9 = t62;

    // 0x180d26d7b: imul r9, rdi
    r9 = t63;

    // 0x180d26d7f: mov rcx, r9
    rcx = v6480;

    // 0x180d26d82: shr rcx, 0x3c
    rcx = t64;

    // 0x180d26d86: mov r8, r9
    r8 = v6480;

    // 0x180d26d89: shr r8, 0x20
    r8 = t65;

    // 0x180d26d8d: shr r8, cl
    r8 = t66;

    // 0x180d26d90: xor r8, r9
    r8 = t67;

    // 0x180d26d93: imul r8, rdi
    r8 = t68;

    // 0x180d26d97: xor r8, rdx
    r8 = t69;

    // 0x180d26dac: sete cl
    rcx = t70;

    // 0x180d26daf: and ecx, esi
    rcx = t71;

    // 0x180d26db8: imul rax, rcx
    rax = t72;

    // 0x180d26dc2: mov rdx, rcx
    rdx = v6566;

    // 0x180d26dc9: mov rbx, r10
    rbx = v6122;

    // 0x180d26dd6: sub r8, rax
    r8 = t73;

    // 0x180d26de3: mov r9, qword ptr [rbp - 0x98]
    r9 = v4296;

    // 0x180d26dea: xor r9, rsi
    r9 = v6598;

    // 0x180d26df1: mov rcx, r9
    rcx = v6609;

    // 0x180d26df8: mov rdi, r9
    rdi = v6609;

    // 0x180d26e06: add r8, rax
    r8 = v6560;

    // 0x180d26e1e: mov rsi, rdi
    rsi = v6661;

    // 0x180d26e21: sub rsi, r8
    rsi = t74;

    // 0x180d26e2e: mov r14, qword ptr [rbp - 0x60]
    r14 = v3213;

    // 0x180d26e32: mov r9, r14
    r9 = v6691;

    // 0x180d26e35: xor r9, rdi
    r9 = t75;

    // 0x180d26e38: imul r9, rdi
    r9 = t76;

    // 0x180d26e3c: mov rcx, r9
    rcx = v6702;

    // 0x180d26e3f: shr rcx, 0x3c
    rcx = t77;

    // 0x180d26e43: mov rax, r9
    rax = v6702;

    // 0x180d26e46: shr rax, 0x20
    rax = t78;

    // 0x180d26e4a: shr rax, cl
    rax = t79;

    // 0x180d26e57: add r13, rsi
    r13 = t80;

    // 0x180d26e5a: xor rax, r9
    rax = t81;

    // 0x180d26e5d: imul rax, rdi
    rax = t82;

    // 0x180d26e6b: mov rdi, r14
    rdi = v6691;

    // 0x180d26e6e: xor rdi, rsi
    rdi = t83;

    // 0x180d26e71: imul rdi, rsi
    rdi = t84;

    // 0x180d26e75: mov rcx, rdi
    rcx = v6763;

    // 0x180d26e78: shr rcx, 0x3c
    rcx = t85;

    // 0x180d26e7c: mov r9, rdi
    r9 = v6763;

    // 0x180d26e7f: shr r9, 0x20
    r9 = t86;

    // 0x180d26e83: shr r9, cl
    r9 = t87;

    // 0x180d26e86: xor r9, rdi
    r9 = t88;

    // 0x180d26e89: imul r9, rsi
    r9 = t89;

    // 0x180d26e8d: xor r9, rax
    r9 = t90;

    // 0x180d26e9a: xor rsi, r9
    rsi = t91;

    // 0x180d26ea7: mov r10, r14
    r10 = v6691;

    // 0x180d26eaa: xor r10, r9
    r10 = t92;

    // 0x180d26ead: imul r10, r9
    r10 = t93;

    // 0x180d26eb1: mov rcx, r10
    rcx = v6830;

    // 0x180d26eb4: shr rcx, 0x3c
    rcx = t94;

    // 0x180d26eb8: mov rdi, r10
    rdi = v6830;

    // 0x180d26ebb: shr rdi, 0x20
    rdi = t95;

    // 0x180d26ebf: shr rdi, cl
    rdi = t96;

    // 0x180d26ec2: xor rdi, r10
    rdi = t97;

    // 0x180d26ec5: imul rdi, r9
    rdi = t98;

    // 0x180d26ec9: xor rdi, rax
    rdi = t99;

    // 0x180d26ed6: mov r10, r14
    r10 = v6691;

    // 0x180d26ed9: xor r10, r9
    r10 = t100;

    // 0x180d26edc: imul r10, r9
    r10 = t101;

    // 0x180d26ee0: mov rcx, r10
    rcx = v6888;

    // 0x180d26ee3: shr rcx, 0x3c
    rcx = t102;

    // 0x180d26ee7: mov r11, r10
    r11 = v6888;

    // 0x180d26eea: shr r11, 0x20
    r11 = t103;

    // 0x180d26eee: shr r11, cl
    r11 = t104;

    // 0x180d26efb: xor rcx, rdi
    rcx = t105;

    // 0x180d26efe: or rcx, rsi
    rcx = t106;

    // 0x180d26f01: xor r11, r10
    r11 = t107;

    // 0x180d26f04: imul r11, r9
    r11 = t108;

    // 0x180d26f08: xor r11, rax
    r11 = t109;

    // 0x180d26f15: xor rsi, r11
    rsi = t110;

    // 0x180d26f18: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4662;

    // 0x180d26f26: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3614;

    // 0x180d26f30: mov rbx, r12
    rbx = v6130;

    // 0x180d26f33: lea r9, [r8 + r13]
    r9 = v6642;

    // 0x180d26f48: sub r11, r9
    r11 = t111;

    // 0x180d26f4b: neg r9
    r9 = t112;

    // 0x180d26f5a: mov rdi, r11
    rdi = v7041;

    // 0x180d26f60: or rsi, rcx
    rsi = t113;

    // 0x180d26f63: sete r11b
    r11 = t114;

    // 0x180d26f71: mov r10, r14
    r10 = v6691;

    // 0x180d26f74: xor r10, rsi
    r10 = t115;

    // 0x180d26f77: imul r10, rsi
    r10 = t116;

    // 0x180d26f7b: mov rcx, r10
    rcx = v7074;

    // 0x180d26f7e: shr rcx, 0x3c
    rcx = t117;

    // 0x180d26f82: mov r14, r10
    r14 = v7074;

    // 0x180d26f85: shr r14, 0x20
    r14 = t118;

    // 0x180d26f89: shr r14, cl
    r14 = t119;

    // 0x180d26f8c: xor r14, r10
    r14 = t120;

    // 0x180d26f8f: imul r14, rsi
    r14 = t121;

    // 0x180d26f93: xor r14, rax
    r14 = t122;

    // 0x180d26f9d: mov rax, r14
    rax = v7114;

    // 0x180d26fa0: sub rax, r8
    rax = t123;

    // 0x180d26fa3: sub rax, r13
    rax = v7134;

    // 0x180d26fad: sub rax, rdi
    rax = v7142;

    // 0x180d26fba: add r12, rax
    r12 = t124;

    // 0x180d26fd0: sub r9, rax
    r9 = v7020;

    // 0x180d26fdd: add r13, r9
    r13 = t125;

    // 0x180d26fea: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3384;

    // 0x180d26ff1: mov rax, rdx
    rax = v7234;

    // 0x180d26ff4: xor rax, r10
    rax = v7232;

    // 0x180d26ffb: mov rcx, rax
    rcx = v7245;

    // 0x180d27002: mov r9, rax
    r9 = v7245;

    // 0x180d27019: mov r14, rdx
    r14 = v7234;

    // 0x180d2701c: xor r14, r11
    r14 = v7281;

    // 0x180d27023: mov rcx, r14
    rcx = v7292;

    // 0x180d2702a: mov rax, r14
    rax = v7292;

    // 0x180d27041: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3029;

    // 0x180d27074: mov r14, rdx
    r14 = v7234;

    // 0x180d27077: mov r10, rdx
    r10 = v7234;

    // 0x180d2707a: xor r10, r9
    r10 = v7390;

    // 0x180d27081: mov rcx, r10
    rcx = v7403;

    // 0x180d27088: mov r11, r10
    r11 = v7403;

    // 0x180d270b3: mov r9, qword ptr [rbp - 0x68]
    r9 = v5384;

    // 0x180d270d2: mov r11, r14
    r11 = v7392;

    // 0x180d270d5: mov rdi, r14
    rdi = v7392;

    // 0x180d270d8: xor r11, r10
    r11 = v7483;

    // 0x180d270df: mov rcx, r11
    rcx = v7496;

    // 0x180d270e6: mov r14, r11
    r14 = v7496;

    // 0x180d270fa: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6221;

    // 0x180d270fe: mov r9, qword ptr [rbp - 0x88]
    r9 = v5568;

    // 0x180d27113: mov r9, r15
    r9 = v7388;

    // 0x180d2713d: mov rbx, rdi
    rbx = v7487;

    // 0x180d27140: xor rbx, r11
    rbx = v7597;

    // 0x180d27147: mov rcx, rbx
    rcx = v7608;

    // 0x180d2714e: mov rdx, rbx
    rdx = v7608;

    // 0x180d27166: mov rax, rdx
    rax = v7648;

    // 0x180d27169: sub rax, r8
    rax = t126;

    // 0x180d2716c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6980;

    // 0x180d27173: sub rax, rdx
    rax = v7668;

    // 0x180d27176: sub rax, qword ptr [rbp - 0x130]
    rax = v7678;

    // 0x180d2717d: sub rax, r12
    rax = v7686;

    // 0x180d27180: sub rax, r13
    rax = v7694;

    // 0x180d2718d: add rcx, rax
    rcx = t127;

    // 0x180d27190: add r8, qword ptr [rbp - 0x110]
    r8 = t128;

    // 0x180d27197: add r8, rdx
    r8 = v7720;

    // 0x180d2719a: add r8, qword ptr [rbp - 0x48]
    r8 = v7728;

    // 0x180d2719e: add r8, r13
    r8 = v7736;

    // 0x180d271ab: add rax, r8
    rax = t129;

    // 0x180d271bd: add rax, rcx
    rax = v7754;

    // 0x180d271c4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4888;

    // 0x180d271cb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3213;

    // 0x180d271cf: sub rcx, rdi
    rcx = t130;

    // 0x180d271d2: or rdx, qword ptr [rbp - 0x30]
    rdx = v7347;

    // 0x180d271dd: mov rax, qword ptr [rbp - 0xd8]
    rax = v3582;

    // 0x180d271e4: mov r11, qword ptr [rbp - 0x10]
    r11 = v5602;

    // 0x180d271e8: or rax, r11
    rax = v7835;

    // 0x180d271eb: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7179;

    // 0x180d271ef: or rax, rbx
    rax = v7839;

    // 0x180d271f2: or rax, rdx
    rax = v7848;

    // 0x180d271f5: imul rax, rcx
    rax = v7809;

    // 0x180d271f9: mov r14, rax
    r14 = v7862;

    // 0x180d27206: mov rax, qword ptr [rbp - 0x128]
    rax = v7464;

    // 0x180d2721b: mov r10, rax
    r10 = v7870;

    // 0x180d27221: mov r12, rax
    r12 = v7880;

    // 0x180d27224: mov r8, rdx
    r8 = v7881;

    // 0x180d27242: mov rax, r10
    rax = v7878;

    // 0x180d27248: mov rcx, rax
    rcx = v7907;

    // 0x180d2724b: mov r10, rdx
    r10 = v7908;

    // 0x180d27251: add r14, rdi
    r14 = t131;

    // 0x180d2725b: add rcx, qword ptr [rbp - 0xc0]
    rcx = v7912;

    // 0x180d27262: adc r10, qword ptr [rbp - 0xc8]
    r10 = v7916;

    // 0x180d2726d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3029;

    // 0x180d27278: mov rsi, r9
    rsi = v7555;

    // 0x180d2727d: mov r15, qword ptr [rbp - 0x78]
    r15 = v2794;

    // 0x180d272aa: mov r9, rax
    r9 = v8046;

    // 0x180d272b4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3614;

    // 0x180d272be: mov rax, r11
    rax = v7837;

    // 0x180d272c1: or rax, qword ptr [rbp - 0xf0]
    rax = v2822;

    // 0x180d272cc: or rax, rdx
    rax = v8088;

    // 0x180d272cf: or rax, rbx
    rax = v8106;

    // 0x180d272d2: or rax, rsi
    rax = v8113;

    // 0x180d272d5: or rax, r9
    rax = v8120;

    // 0x180d272d8: imul r10, rax
    r10 = v7951;

    // 0x180d272dc: mul rcx
    rax = v7943;

    // 0x180d272df: add rdx, r10
    rdx = v8134;

    // 0x180d272f6: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3265;

    // 0x180d272fd: mov r9, qword ptr [rbp - 0x138]
    r9 = v5756;

    // 0x180d27304: sub r14, r9
    r14 = t132;

    // 0x180d27307: mov r8, qword ptr [rbp - 0x20]
    r8 = v6962;

    // 0x180d2730b: or r8, qword ptr [rbp - 0x58]
    r8 = v6566;

    // 0x180d2730f: mov rdx, r8
    rdx = v8203;

    // 0x180d27323: mov r12, qword ptr [rbp - 0x80]
    r12 = v2792;

    // 0x180d27337: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3906;

    // 0x180d2733e: add rsi, rcx
    rsi = v8237;

    // 0x180d27341: mov rax, qword ptr [rbp - 0x150]
    rax = v3317;

    // 0x180d27348: add rcx, rax
    rcx = t133;

    // 0x180d2734b: sub rax, r9
    rax = t134;

    // 0x180d2734e: lea r11, [rdx + r9]
    r11 = v8191;

    // 0x180d27352: sub rax, rdx
    rax = v8265;

    // 0x180d27355: sub r14, rdx
    r14 = v8193;

    // 0x180d27358: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7028;

    // 0x180d27360: add r11, rax
    r11 = v8273;

    // 0x180d27363: sub r14, rax
    r14 = v8283;

    // 0x180d273a2: mov r13, qword ptr [rbp - 0x160]
    r13 = v3278;

    // 0x180d273a9: imul rax, r13
    rax = t135;

    // 0x180d273ad: sub r13, r9
    r13 = t136;

    // 0x180d273ba: add r13, r15
    r13 = t137;

    // 0x180d273c1: lea rbx, [r9 + r8]
    rbx = v8315;

    // 0x180d273cb: mov rsi, rdi
    rsi = v8291;

    // 0x180d273d2: sub rax, rdx
    rax = v8360;

    // 0x180d273d5: sub rax, r9
    rax = t138;

    // 0x180d273d8: sub rax, r8
    rax = v8418;

    // 0x180d273db: add rax, r15
    rax = t139;

    // 0x180d273de: sub r13, rdx
    r13 = v8374;

    // 0x180d273e1: sub r13, r8
    r13 = v8442;

    // 0x180d273e4: mov r8, qword ptr [rbp - 0x198]
    r8 = v2999;

    // 0x180d273eb: or r8, qword ptr [rbp - 0x10]
    r8 = v8458;

    // 0x180d273ef: or r8, qword ptr [rbp - 0x68]
    r8 = v8460;

    // 0x180d273fd: imul r9, r8
    r9 = v8474;

    // 0x180d2740e: mov r15, qword ptr [rbp - 0x158]
    r15 = v3332;

    // 0x180d27415: imul rdi, r15
    rdi = v8490;

    // 0x180d2741d: mov r12, qword ptr [rbp - 0x178]
    r12 = v3304;

    // 0x180d27424: sub r15, r12
    r15 = t140;

    // 0x180d27435: imul r9, r12
    r9 = t141;

    // 0x180d27439: sub r9, r15
    r9 = v8523;

    // 0x180d2743c: mov r8, qword ptr [rbp - 0x28]
    r8 = v7179;

    // 0x180d27444: add r9, r15
    r9 = v8517;

    // 0x180d2744b: sub r13, rax
    r13 = v8450;

    // 0x180d2744e: mov r15, qword ptr [rbp - 0x90]
    r15 = v7817;

    // 0x180d27459: add r12, r9
    r12 = v8507;

    // 0x180d27463: or r15, r8
    r15 = v8535;

    // 0x180d2746a: add r14, r11
    r14 = v8297;

    // 0x180d27474: add rdx, rbx
    rdx = v8386;

    // 0x180d27477: add rdx, rax
    rdx = v8617;

    // 0x180d27487: add r14, r13
    r14 = v8635;

    // 0x180d2748a: add r9, r12
    r9 = v8567;

    // 0x180d2748d: mov rax, qword ptr [rbp - 0xe0]
    rax = v8341;

    // 0x180d27494: sub rcx, rax
    rcx = v8257;

    // 0x180d27497: add rax, r10
    rax = v8227;

    // 0x180d274a7: mov r10, r15
    r10 = v8587;

    // 0x180d274aa: or r10, rsi
    r10 = v8404;

    // 0x180d274b1: add r13, rcx
    r13 = v8679;

    // 0x180d274be: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6083;

    // 0x180d274d7: add rcx, qword ptr [rbp - 0x188]
    rcx = t142;

    // 0x180d274de: mov r11, rsi
    r11 = v8404;

    // 0x180d274e1: or r11, qword ptr [rbp - 0x60]
    r11 = v8088;

    // 0x180d274e5: or r15, r11
    r15 = v8732;

    // 0x180d274e8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6962;

    // 0x180d274ec: or r15, rbx
    r15 = v8739;

    // 0x180d274ef: imul r15, rcx
    r15 = v8722;

    // 0x180d274f3: add r15, rax
    r15 = t143;

    // 0x180d274f6: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3371;

    // 0x180d27504: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3358;

    // 0x180d27528: mov rsi, rax
    rsi = v8799;

    // 0x180d2752b: mov rax, qword ptr [rbp - 0x88]
    rax = v7990;

    // 0x180d2754b: add rdx, rsi
    rdx = v8846;

    // 0x180d2754e: add rax, qword ptr [rbp - 0x1b0]
    rax = v3475;

    // 0x180d27566: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3384;

    // 0x180d27571: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4888;

    // 0x180d2757b: or r11, rbx
    r11 = v8732;

    // 0x180d2757e: imul r11, rsi
    r11 = v8889;

    // 0x180d27585: sub rcx, r11
    rcx = v8883;

    // 0x180d27596: mov r12, qword ptr [rbp - 0x80]
    r12 = v2792;

    // 0x180d2759e: sub rsi, r11
    rsi = v8932;

    // 0x180d275a1: sub rsi, rcx
    rsi = v8936;

    // 0x180d275b1: mov rsi, r12
    rsi = v8930;

    // 0x180d275b4: sub rsi, r11
    rsi = v8962;

    // 0x180d275c3: sub rsi, rcx
    rsi = v8972;

    // 0x180d275c6: sub rsi, rdi
    rsi = v8984;

    // 0x180d275c9: mov r12, rsi
    r12 = v8992;

    // 0x180d275d9: add rcx, r11
    rcx = v8908;

    // 0x180d275dc: add rcx, rdi
    rcx = v8980;

    // 0x180d275df: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7764;

    // 0x180d275e7: add rcx, rsi
    rcx = v9030;

    // 0x180d275ea: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3397;

    // 0x180d275f1: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3682;

    // 0x180d275f8: sub rsi, rdi
    rsi = v9042;

    // 0x180d275fb: mov r11, qword ptr [rbp - 0x140]
    r11 = v4613;

    // 0x180d27602: or r11, qword ptr [rbp - 0x148]
    r11 = v4517;

    // 0x180d27609: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x180d27610: mov r11, qword ptr [rbp - 0x48]
    r11 = v7786;

    // 0x180d27618: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7924;

    // 0x180d27624: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8151;

    // 0x180d27630: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8170;

    // 0x180d2763c: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8598;

    // 0x180d27660: mov r8, qword ptr [rbp - 0x10]
    r8 = v8492;

    // 0x180d2768f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2822;

    // 0x180d2769b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8088;

    // 0x180d276a1: or rcx, r10
    rcx = v9235;

    // 0x180d276a4: imul rcx, rsi
    rcx = v9046;

    // 0x180d276a8: add rcx, rdi
    rcx = v9249;

    // 0x180d276b3: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3116;

    // 0x180d276ba: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3423;

    // 0x180d276c1: sub rcx, rdi
    rcx = v9272;

    // 0x180d276ce: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v3410;

    // 0x180d276d5: sbb rdx, rsi
    rdx = v9284;

    // 0x180d276f2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8017;

    // 0x180d276fe: add rax, rdi
    rax = v9274;

    // 0x180d2771e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3187;

    // 0x180d27739: add rcx, qword ptr [rbp - 0x98]
    rcx = t144;

    // 0x180d27740: mov r8, qword ptr [rbp - 0x20]
    r8 = v6962;

    // 0x180d27755: sub rsi, rax
    rsi = v9366;

    // 0x180d27758: add rcx, rsi
    rcx = t145;

    // 0x180d2775f: mov r9, qword ptr [rbp - 0x28]
    r9 = v7179;

    // 0x180d27767: add rax, rcx
    rax = v9436;

    // 0x180d2776a: sub rsi, rcx
    rsi = v9426;

    // 0x180d27777: sub rcx, rax
    rcx = v9456;

    // 0x180d2777a: mov r10, qword ptr [rbp - 0x30]
    r10 = v7347;

    // 0x180d27782: sub rsi, rcx
    rsi = v9448;

    // 0x180d27792: add rcx, rax
    rcx = v9440;

    // 0x180d2779f: add rax, rcx
    rax = v9498;

    // 0x180d277a6: add rax, rdi
    rax = v9500;

    // 0x180d277c9: add rcx, rax
    rcx = v9537;

    // 0x180d277e2: add rdx, rax
    rdx = v9402;

    // 0x180d277f7: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6542;

    // 0x180d277fe: imul rax, rcx
    rax = t146;

    // 0x180d2780c: imul rdx, rcx
    rdx = t147;

    // 0x180d2781a: add rcx, rdx
    rcx = t148;

    // 0x180d27822: sub rdx, rcx
    rdx = v9593;

    // 0x180d2782f: add rsi, rdx
    rsi = t149;

    // 0x180d27836: sub rdx, rsi
    rdx = v9611;

    // 0x180d27843: add rdi, rdx
    rdi = t150;

    // 0x180d2784b: sub rdx, rdi
    rdx = v9633;

    // 0x180d27858: add r8, rdx
    r8 = t151;

    // 0x180d2785f: sub rdx, r8
    rdx = v9655;

    // 0x180d2786c: add r9, rdx
    r9 = t152;

    // 0x180d27873: sub rdx, r9
    rdx = v9677;

    // 0x180d27880: add r10, rdx
    r10 = t153;

    // 0x180d27887: add rax, qword ptr [rbp - 0x108]
    rax = t154;

    // 0x180d2788e: add rax, rcx
    rax = v9721;

    // 0x180d27891: add rax, rsi
    rax = v9729;

    // 0x180d27894: add rax, rdi
    rax = v9737;

    // 0x180d27897: add rax, r8
    rax = v9745;

    // 0x180d2789a: add rax, r9
    rax = v9753;

    // 0x180d2789d: add rax, r10
    rax = v9761;

    // 0x180d278aa: add rcx, rax
    rcx = t155;

    // 0x180d278ad: add rcx, r11
    rcx = t156;

    // 0x180d278b7: pop rbp
    rbp = v2057;

    // 0x1803ad829: mov rsp, r12
    rsp = v9063;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9078;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9117;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8643;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8651;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8700;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9163;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8759;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9034;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9253;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9837;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9835;

    // 0x180185aad: mov rdx, rcx
    rdx = v9835;

    // 0x180185ab0: imul rdx, rax
    rdx = t157;

    // 0x180185ab4: mov r15, rdx
    r15 = v9987;

    // 0x180185ab7: shr r15, 0x20
    r15 = t158;

    // 0x180185abb: mov rcx, rdx
    rcx = v9987;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t159;

    // 0x180185ac2: shr r15, cl
    r15 = t160;

    // 0x180185ac5: xor r15, rdx
    r15 = t161;

    // 0x180185ac8: imul r15, rax
    r15 = t162;

    // 0x180185acc: xor r15, rbx
    r15 = t163;

    // 0x180185ad9: imul rax, r15
    rax = t164;

    // 0x180185ae4: neg rax
    rax = t165;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t166;

    // 0x180185b00: neg rax
    rax = t167;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t168;

    // 0x180185b1c: neg rax
    rax = t169;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t170;

    // 0x180185b38: neg rax
    rax = t171;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t172;

    // 0x180185b57: xor r8, rbx
    r8 = t173;

    // 0x180185b5a: xor r8, rax
    r8 = t174;

    // 0x180185b67: imul rax, r15
    rax = t175;

    // 0x180185b72: sub r9, rax
    r9 = t176;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t177;
    *(uint8_t*)0x7fff001fee4e = t178;
    *(uint8_t*)0x7fff001fee4d = t179;
    *(uint8_t*)0x7fff001fee4c = t180;
    *(uint8_t*)0x7fff001fee4b = t181;
    *(uint8_t*)0x7fff001fee4a = t182;
    *(uint8_t*)0x7fff001fee49 = t183;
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
    *(uint8_t*)0x7fff001fee7f = t184;
    *(uint8_t*)0x7fff001fee7e = t185;
    *(uint8_t*)0x7fff001fee7d = t186;
    *(uint8_t*)0x7fff001fee7c = t187;
    *(uint8_t*)0x7fff001fee7b = t188;
    *(uint8_t*)0x7fff001fee7a = t189;
    *(uint8_t*)0x7fff001fee79 = t190;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t198;
    *(uint8_t*)0x7fff001feebe = t199;
    *(uint8_t*)0x7fff001feebd = t200;
    *(uint8_t*)0x7fff001feebc = t201;
    *(uint8_t*)0x7fff001feebb = t202;
    *(uint8_t*)0x7fff001feeba = t203;
    *(uint8_t*)0x7fff001feeb9 = t204;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t205;
    *(uint8_t*)0x7fff001feec6 = t206;
    *(uint8_t*)0x7fff001feec5 = t207;
    *(uint8_t*)0x7fff001feec4 = t208;
    *(uint8_t*)0x7fff001feec3 = t209;
    *(uint8_t*)0x7fff001feec2 = t210;
    *(uint8_t*)0x7fff001feec1 = t211;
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
    *(uint8_t*)0x7fff001feee7 = t212;
    *(uint8_t*)0x7fff001feee6 = t213;
    *(uint8_t*)0x7fff001feee5 = t214;
    *(uint8_t*)0x7fff001feee4 = t215;
    *(uint8_t*)0x7fff001feee3 = t216;
    *(uint8_t*)0x7fff001feee2 = t217;
    *(uint8_t*)0x7fff001feee1 = t218;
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
    *(uint8_t*)0x7fff001feeff = t219;
    *(uint8_t*)0x7fff001feefe = t220;
    *(uint8_t*)0x7fff001feefd = t221;
    *(uint8_t*)0x7fff001feefc = t222;
    *(uint8_t*)0x7fff001feefb = t223;
    *(uint8_t*)0x7fff001feefa = t224;
    *(uint8_t*)0x7fff001feef9 = t225;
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
    *(uint8_t*)0x7fff001fef0f = t226;
    *(uint8_t*)0x7fff001fef0e = t227;
    *(uint8_t*)0x7fff001fef0d = t228;
    *(uint8_t*)0x7fff001fef0c = t229;
    *(uint8_t*)0x7fff001fef0b = t230;
    *(uint8_t*)0x7fff001fef0a = t231;
    *(uint8_t*)0x7fff001fef09 = t232;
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
    *(uint8_t*)0x7fff001fef37 = t233;
    *(uint8_t*)0x7fff001fef36 = t234;
    *(uint8_t*)0x7fff001fef35 = t235;
    *(uint8_t*)0x7fff001fef34 = t236;
    *(uint8_t*)0x7fff001fef33 = t237;
    *(uint8_t*)0x7fff001fef32 = t238;
    *(uint8_t*)0x7fff001fef31 = t239;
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
    *(uint8_t*)0x7fff001fef67 = t240;
    *(uint8_t*)0x7fff001fef66 = t241;
    *(uint8_t*)0x7fff001fef65 = t242;
    *(uint8_t*)0x7fff001fef64 = t243;
    *(uint8_t*)0x7fff001fef63 = t244;
    *(uint8_t*)0x7fff001fef62 = t245;
    *(uint8_t*)0x7fff001fef61 = t246;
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
    *(uint8_t*)0x7fff001fef7f = t247;
    *(uint8_t*)0x7fff001fef7e = t248;
    *(uint8_t*)0x7fff001fef7d = t249;
    *(uint8_t*)0x7fff001fef7c = t250;
    *(uint8_t*)0x7fff001fef7b = t251;
    *(uint8_t*)0x7fff001fef7a = t252;
    *(uint8_t*)0x7fff001fef79 = t253;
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
    *(uint8_t*)0x7fff001fefbf = t254;
    *(uint8_t*)0x7fff001fefbe = t255;
    *(uint8_t*)0x7fff001fefbd = t256;
    *(uint8_t*)0x7fff001fefbc = t257;
    *(uint8_t*)0x7fff001fefbb = t258;
    *(uint8_t*)0x7fff001fefba = t259;
    *(uint8_t*)0x7fff001fefb9 = t260;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f7408: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181707b8c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181707b9d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d261f7: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d2622b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb57c20b02a72dfb5;

    // 0x180d26231: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2822;

    // 0x180d26244: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb57c20b02a72dfb6;

    // 0x180d2625d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2858;

    // 0x180d26278: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2854;

    // 0x180d262c2: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x76017a988dfbad45;

    // 0x180d262c9: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2999;

    // 0x180d262dc: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x76017a988dfbad46;

    // 0x180d262f0: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x26;
    *(uint8_t*)0x7fff001fec76 = 0xd8;
    *(uint8_t*)0x7fff001fec75 = 0xbe;
    *(uint8_t*)0x7fff001fec74 = 0x2;
    *(uint8_t*)0x7fff001fec73 = 0xbc;
    *(uint8_t*)0x7fff001fec72 = 0x67;
    *(uint8_t*)0x7fff001fec71 = 0x86;
    *(uint64_t*)0x7fff001fec70 = v3033;

    // 0x180d26331: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0xb1;
    *(uint8_t*)0x7fff001fec5e = 0x7b;
    *(uint8_t*)0x7fff001fec5d = 0xe8;
    *(uint8_t*)0x7fff001fec5c = 0x2e;
    *(uint8_t*)0x7fff001fec5b = 0xd6;
    *(uint8_t*)0x7fff001fec5a = 0xdc;
    *(uint8_t*)0x7fff001fec59 = 0x7f;
    *(uint64_t*)0x7fff001fec58 = v3116;

    // 0x180d2633e: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0xa8;
    *(uint8_t*)0x7fff001fecb6 = 0x3b;
    *(uint8_t*)0x7fff001fecb5 = 0xc;
    *(uint8_t*)0x7fff001fecb4 = 0xc;
    *(uint8_t*)0x7fff001fecb3 = 0x46;
    *(uint8_t*)0x7fff001fecb2 = 0xd6;
    *(uint8_t*)0x7fff001fecb1 = 0x6f;
    *(uint64_t*)0x7fff001fecb0 = v3107;

    // 0x180d2637a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x63;
    *(uint8_t*)0x7fff001fed26 = 0xb8;
    *(uint8_t*)0x7fff001fed25 = 0xf5;
    *(uint8_t*)0x7fff001fed24 = 0xf6;
    *(uint8_t*)0x7fff001fed23 = 0x5b;
    *(uint8_t*)0x7fff001fed22 = 0x92;
    *(uint8_t*)0x7fff001fed21 = 0x51;
    *(uint64_t*)0x7fff001fed20 = v3187;

    // 0x180d26386: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t261;
    *(uint8_t*)0x7fff001fed86 = t262;
    *(uint8_t*)0x7fff001fed85 = t263;
    *(uint8_t*)0x7fff001fed84 = t264;
    *(uint8_t*)0x7fff001fed83 = t265;
    *(uint8_t*)0x7fff001fed82 = t266;
    *(uint8_t*)0x7fff001fed81 = t267;
    *(uint64_t*)0x7fff001fed80 = v3200;

    // 0x180d26392: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t268;
    *(uint8_t*)0x7fff001fedd6 = t269;
    *(uint8_t*)0x7fff001fedd5 = t270;
    *(uint8_t*)0x7fff001fedd4 = t271;
    *(uint8_t*)0x7fff001fedd3 = t272;
    *(uint8_t*)0x7fff001fedd2 = t273;
    *(uint8_t*)0x7fff001fedd1 = t274;
    *(uint64_t*)0x7fff001fedd0 = v3213;

    // 0x180d2639b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v3226;

    // 0x180d263a7: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3239;

    // 0x180d263b3: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3252;

    // 0x180d263bf: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t275;
    *(uint8_t*)0x7fff001fed4e = t276;
    *(uint8_t*)0x7fff001fed4d = t277;
    *(uint8_t*)0x7fff001fed4c = t278;
    *(uint8_t*)0x7fff001fed4b = t279;
    *(uint8_t*)0x7fff001fed4a = t280;
    *(uint8_t*)0x7fff001fed49 = t281;
    *(uint64_t*)0x7fff001fed48 = v3265;

    // 0x180d263ce: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t282;
    *(uint8_t*)0x7fff001fecd6 = t283;
    *(uint8_t*)0x7fff001fecd5 = t284;
    *(uint8_t*)0x7fff001fecd4 = t285;
    *(uint8_t*)0x7fff001fecd3 = t286;
    *(uint8_t*)0x7fff001fecd2 = t287;
    *(uint8_t*)0x7fff001fecd1 = t288;
    *(uint64_t*)0x7fff001fecd0 = v3278;

    // 0x180d263dd: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t289;
    *(uint8_t*)0x7fff001fedc6 = t290;
    *(uint8_t*)0x7fff001fedc5 = t291;
    *(uint8_t*)0x7fff001fedc4 = t292;
    *(uint8_t*)0x7fff001fedc3 = t293;
    *(uint8_t*)0x7fff001fedc2 = t294;
    *(uint8_t*)0x7fff001fedc1 = t295;
    *(uint64_t*)0x7fff001fedc0 = v3291;

    // 0x180d263e9: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t296;
    *(uint8_t*)0x7fff001fecbe = t297;
    *(uint8_t*)0x7fff001fecbd = t298;
    *(uint8_t*)0x7fff001fecbc = t299;
    *(uint8_t*)0x7fff001fecbb = t300;
    *(uint8_t*)0x7fff001fecba = t301;
    *(uint8_t*)0x7fff001fecb9 = t302;
    *(uint64_t*)0x7fff001fecb8 = v3304;

    // 0x180d263f8: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t303;
    *(uint8_t*)0x7fff001fece6 = t304;
    *(uint8_t*)0x7fff001fece5 = t305;
    *(uint8_t*)0x7fff001fece4 = t306;
    *(uint8_t*)0x7fff001fece3 = t307;
    *(uint8_t*)0x7fff001fece2 = t308;
    *(uint8_t*)0x7fff001fece1 = t309;
    *(uint64_t*)0x7fff001fece0 = v3317;

    // 0x180d2640f: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = t310;
    *(uint8_t*)0x7fff001fecde = t311;
    *(uint8_t*)0x7fff001fecdd = t312;
    *(uint8_t*)0x7fff001fecdc = t313;
    *(uint8_t*)0x7fff001fecdb = t314;
    *(uint8_t*)0x7fff001fecda = t315;
    *(uint8_t*)0x7fff001fecd9 = t316;
    *(uint64_t*)0x7fff001fecd8 = v3332;

    // 0x180d2641e: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t317;
    *(uint8_t*)0x7fff001fecae = t318;
    *(uint8_t*)0x7fff001fecad = t319;
    *(uint8_t*)0x7fff001fecac = t320;
    *(uint8_t*)0x7fff001fecab = t321;
    *(uint8_t*)0x7fff001fecaa = t322;
    *(uint8_t*)0x7fff001feca9 = t323;
    *(uint64_t*)0x7fff001feca8 = v3345;

    // 0x180d2642d: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3358;

    // 0x180d2643c: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3371;

    // 0x180d2644b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3384;

    // 0x180d2645a: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t324;
    *(uint8_t*)0x7fff001feca6 = t325;
    *(uint8_t*)0x7fff001feca5 = t326;
    *(uint8_t*)0x7fff001feca4 = t327;
    *(uint8_t*)0x7fff001feca3 = t328;
    *(uint8_t*)0x7fff001feca2 = t329;
    *(uint8_t*)0x7fff001feca1 = t330;
    *(uint64_t*)0x7fff001feca0 = v3397;

    // 0x180d26469: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3410;

    // 0x180d26478: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3423;

    // 0x180d26489: mov dword ptr [r9 + rax], ebx
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint32_t*)0x7fff001ff0a8 = 0x0;

    // 0x180d26498: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3029;

    // 0x180d264ab: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3475;

    // 0x180d264b6: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3494;

    // 0x180d264db: movdqu xmmword ptr [rax + rdx], xmm1
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint8_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint128_t*)0x7fff001ff0b0 = 0x0;

    // 0x180d264f9: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x94272d2ceda962cd;

    // 0x180d26500: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3582;

    // 0x180d26513: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x94272d2ceda962ce;

    // 0x180d2654b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3648;

    // 0x180d2656d: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180d26580: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3706;

    // 0x180d265a6: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x61;
    *(uint8_t*)0x7fff001fedbe = 0x90;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0xc8;
    *(uint8_t*)0x7fff001fedbb = 0x64;
    *(uint8_t*)0x7fff001fedba = 0x1c;
    *(uint8_t*)0x7fff001fedb9 = 0xf;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x180d265bd: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3614;

    // 0x180d265ec: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3855;

    // 0x180d26619: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3910;

    // 0x180d26641: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3906;

    // 0x180d2664f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3682;

    // 0x180d2665d: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d26666: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d2668a: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x180d266a1: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d266bc: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d266c7: mov qword ptr [r8 + rcx], r15
    *(uint64_t*)0x7fff001fed10 = v3836;

    // 0x180d266d1: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d2676d: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v4296;

    // 0x180d26799: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4401;

    // 0x180d267b2: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4517;

    // 0x180d267bf: mov dword ptr [rbp - 0xf4], edi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x180d26803: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4613;

    // 0x180d2680d: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x180d26832: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4662;

    // 0x180d268cb: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4866;

    // 0x180d26905: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4943;

    // 0x180d26917: cmp edx, 0xf1760e
    *(bytes<0>*)<sym> = 0x400;

    // 0x180d26924: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x180d2694d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v4888;

    // 0x180d2695b: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v5077;

    // 0x180d26966: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5097;

    // 0x180d26976: cmp edx, 0xda1153
    *(bytes<0>*)<sym> = 0xff600000;

    // 0x180d26985: test ebx, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x180d26995: cmp edi, edx
    *(bytes<0>*)<sym> = 0x800000;

    // 0x180d269a1: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x800000;

    // 0x180d26a28: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5384;

    // 0x180d26acb: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5568;

    // 0x180d26af0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5602;

    // 0x180d26b22: and ebx, 0x188f8f10
    *(bytes<0>*)<sym> = t331;

    // 0x180d26b2a: cmp rax, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x180d26b30: or edx, ebx
    *(bytes<0>*)<sym> = t333;

    // 0x180d26b32: cmp rcx, rsi
    *(bytes<0>*)<sym> = t334;

    // 0x180d26b35: adc r12d, 0
    *(bytes<0>*)<sym> = t335;

    // 0x180d26b39: sub r12d, edx
    *(bytes<0>*)<sym> = t336;

    // 0x180d26b3c: add r12d, 0xc47c788
    *(bytes<0>*)<sym> = t337;

    // 0x180d26b8b: cmp edx, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x180d26b92: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x180d26bc5: cmp edx, 0x8d344f
    *(bytes<0>*)<sym> = 0x600000;

    // 0x180d26bd2: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x180d26be5: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d26bf5: mov qword ptr [rdx + r13], r14
    *(uint8_t*)0x7fff001fed17 = 0xdf;
    *(uint8_t*)0x7fff001fed16 = 0x16;
    *(uint8_t*)0x7fff001fed15 = 0xba;
    *(uint8_t*)0x7fff001fed14 = 0x11;
    *(uint8_t*)0x7fff001fed13 = 0x53;
    *(uint8_t*)0x7fff001fed12 = 0xf1;
    *(uint8_t*)0x7fff001fed11 = 0x72;
    *(uint64_t*)0x7fff001fed10 = v5284;

    // 0x180d26c2c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x44;
    *(uint8_t*)0x7fff001fed8e = 0x48;
    *(uint8_t*)0x7fff001fed8d = 0xed;
    *(uint8_t*)0x7fff001fed8c = 0x34;
    *(uint8_t*)0x7fff001fed8b = 0x4f;
    *(uint8_t*)0x7fff001fed8a = 0x19;
    *(uint8_t*)0x7fff001fed89 = 0x13;
    *(uint64_t*)0x7fff001fed88 = v6083;

    // 0x180d26c36: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = t338;
    *(uint8_t*)0x7fff001fecfe = t339;
    *(uint8_t*)0x7fff001fecfd = t340;
    *(uint8_t*)0x7fff001fecfc = t341;
    *(uint8_t*)0x7fff001fecfb = t342;
    *(uint8_t*)0x7fff001fecfa = t343;
    *(uint8_t*)0x7fff001fecf9 = t344;
    *(uint64_t*)0x7fff001fecf8 = v5756;

    // 0x180d26ca3: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t345;
    *(uint8_t*)0x7fff001fede6 = t346;
    *(uint8_t*)0x7fff001fede5 = t347;
    *(uint8_t*)0x7fff001fede4 = t348;
    *(uint8_t*)0x7fff001fede3 = t349;
    *(uint8_t*)0x7fff001fede2 = t350;
    *(uint8_t*)0x7fff001fede1 = t351;
    *(uint64_t*)0x7fff001fede0 = v6221;

    // 0x180d26da4: cmp r8, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x180d26daf: and ecx, esi
    *(bytes<0>*)<sym> = t353;

    // 0x180d26db1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t354;
    *(uint8_t*)0x7fff001fed86 = t355;
    *(uint8_t*)0x7fff001fed85 = t356;
    *(uint8_t*)0x7fff001fed84 = t357;
    *(uint8_t*)0x7fff001fed83 = t358;
    *(uint8_t*)0x7fff001fed82 = t359;
    *(uint8_t*)0x7fff001fed81 = t360;
    *(uint64_t*)0x7fff001fed80 = v6542;

    // 0x180d26dc5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6566;

    // 0x180d26e17: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x87;
    *(uint8_t*)0x7fff001fed96 = 0xc1;
    *(uint8_t*)0x7fff001fed95 = 0x57;
    *(uint8_t*)0x7fff001fed94 = 0x4;
    *(uint8_t*)0x7fff001fed93 = 0x1e;
    *(uint8_t*)0x7fff001fed92 = 0x5d;
    *(uint8_t*)0x7fff001fed91 = 0x9c;
    *(uint64_t*)0x7fff001fed90 = v6661;

    // 0x180d26f1e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6962;

    // 0x180d26f37: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v6980;

    // 0x180d26f52: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7028;

    // 0x180d26f96: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t361;
    *(uint8_t*)0x7fff001fed9e = t362;
    *(uint8_t*)0x7fff001fed9d = t363;
    *(uint8_t*)0x7fff001fed9c = t364;
    *(uint8_t*)0x7fff001fed9b = t365;
    *(uint8_t*)0x7fff001fed9a = t366;
    *(uint8_t*)0x7fff001fed99 = t367;
    *(uint64_t*)0x7fff001fed98 = v7114;

    // 0x180d26fa6: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7045;

    // 0x180d26fc0: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7179;

    // 0x180d26fcc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7201;

    // 0x180d2704b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7347;

    // 0x180d27063: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2346ea93f3262bdb;

    // 0x180d270a6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4af3a2e2cfc27d22;

    // 0x180d270bb: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x53;
    *(uint8_t*)0x7fff001fed0a = 0xf1;
    *(uint8_t*)0x7fff001fed09 = 0x72;
    *(uint64_t*)0x7fff001fed08 = v7464;

    // 0x180d270c5: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180d27105: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001ff08f = t368;
    *(uint8_t*)0x7fff001ff08e = t369;
    *(uint8_t*)0x7fff001ff08d = t370;
    *(uint8_t*)0x7fff001ff08c = t371;
    *(uint8_t*)0x7fff001ff08b = t372;
    *(uint8_t*)0x7fff001ff08a = t373;
    *(uint8_t*)0x7fff001ff089 = t374;
    *(uint64_t*)0x7fff001ff088 = v7527;

    // 0x180d2712c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f913bdbbb4ead0c;

    // 0x180d27162: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xbf;
    *(uint8_t*)0x7fff001fede6 = 0xe3;
    *(uint8_t*)0x7fff001fede5 = 0x72;
    *(uint8_t*)0x7fff001fede4 = 0xd9;
    *(uint8_t*)0x7fff001fede3 = 0x61;
    *(uint8_t*)0x7fff001fede2 = 0xb9;
    *(uint8_t*)0x7fff001fede1 = 0xf6;
    *(uint64_t*)0x7fff001fede0 = v7648;

    // 0x180d271b9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7764;

    // 0x180d271c0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v7786;

    // 0x180d271d6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7817;

    // 0x180d27254: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t382;
    *(uint8_t*)0x7fff001fed5e = t383;
    *(uint8_t*)0x7fff001fed5d = t384;
    *(uint8_t*)0x7fff001fed5c = t385;
    *(uint8_t*)0x7fff001fed5b = t386;
    *(uint8_t*)0x7fff001fed5a = t387;
    *(uint8_t*)0x7fff001fed59 = t388;
    *(uint64_t*)0x7fff001fed58 = v7924;

    // 0x180d2728b: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7990;

    // 0x180d27294: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8017;

    // 0x180d272ad: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8046;

    // 0x180d272ba: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8068;

    // 0x180d272c8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8088;

    // 0x180d272e5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8151;

    // 0x180d272ef: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8170;

    // 0x180d27391: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8341;

    // 0x180d27419: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
    *(uint64_t*)0x7fff001fee20 = v8492;

    // 0x180d2746d: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t396;
    *(uint8_t*)0x7fff001fed4e = t397;
    *(uint8_t*)0x7fff001fed4d = t398;
    *(uint8_t*)0x7fff001fed4c = t399;
    *(uint8_t*)0x7fff001fed4b = t400;
    *(uint8_t*)0x7fff001fed4a = t401;
    *(uint8_t*)0x7fff001fed49 = t402;
    *(uint64_t*)0x7fff001fed48 = v8598;

    // 0x180d27614: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t403;
    *(uint8_t*)0x7fff001fee46 = t404;
    *(uint8_t*)0x7fff001fee45 = t405;
    *(uint8_t*)0x7fff001fee44 = t406;
    *(uint8_t*)0x7fff001fee43 = t407;
    *(uint8_t*)0x7fff001fee42 = t408;
    *(uint8_t*)0x7fff001fee41 = t409;
    *(uint64_t*)0x7fff001fee40 = v9065;

    // 0x180d2761f: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t410;
    *(uint8_t*)0x7fff001fee7e = t411;
    *(uint8_t*)0x7fff001fee7d = t412;
    *(uint8_t*)0x7fff001fee7c = t413;
    *(uint8_t*)0x7fff001fee7b = t414;
    *(uint8_t*)0x7fff001fee7a = t415;
    *(uint8_t*)0x7fff001fee79 = t416;
    *(uint64_t*)0x7fff001fee78 = v9078;

    // 0x180d2762b: mov qword ptr [r12 + 0x68], r8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9091;

    // 0x180d27637: mov qword ptr [r12 + 0x70], r8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v9104;

    // 0x180d27643: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t417;
    *(uint8_t*)0x7fff001feebe = t418;
    *(uint8_t*)0x7fff001feebd = t419;
    *(uint8_t*)0x7fff001feebc = t420;
    *(uint8_t*)0x7fff001feebb = t421;
    *(uint8_t*)0x7fff001feeba = t422;
    *(uint8_t*)0x7fff001feeb9 = t423;
    *(uint64_t*)0x7fff001feeb8 = v9117;

    // 0x180d27648: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8643;

    // 0x180d27650: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t424;
    *(uint8_t*)0x7fff001fef0e = t425;
    *(uint8_t*)0x7fff001fef0d = t426;
    *(uint8_t*)0x7fff001fef0c = t427;
    *(uint8_t*)0x7fff001fef0b = t428;
    *(uint8_t*)0x7fff001fef0a = t429;
    *(uint8_t*)0x7fff001fef09 = t430;
    *(uint64_t*)0x7fff001fef08 = v8651;

    // 0x180d27658: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v8700;

    // 0x180d27664: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t431;
    *(uint8_t*)0x7fff001fef66 = t432;
    *(uint8_t*)0x7fff001fef65 = t433;
    *(uint8_t*)0x7fff001fef64 = t434;
    *(uint8_t*)0x7fff001fef63 = t435;
    *(uint8_t*)0x7fff001fef62 = t436;
    *(uint8_t*)0x7fff001fef61 = t437;
    *(uint64_t*)0x7fff001fef60 = v9163;

    // 0x180d2766c: mov qword ptr [r12 + 0x138], r15
    *(uint8_t*)0x7fff001fef7f = t438;
    *(uint8_t*)0x7fff001fef7e = t439;
    *(uint8_t*)0x7fff001fef7d = t440;
    *(uint8_t*)0x7fff001fef7c = t441;
    *(uint8_t*)0x7fff001fef7b = t442;
    *(uint8_t*)0x7fff001fef7a = t443;
    *(uint8_t*)0x7fff001fef79 = t444;
    *(uint64_t*)0x7fff001fef78 = v8759;

    // 0x180d27674: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v8871;

    // 0x180d2767c: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8863;

    // 0x180d27684: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9034;

    // 0x180d276ab: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t445;
    *(uint8_t*)0x7fff001fefbe = t446;
    *(uint8_t*)0x7fff001fefbd = t447;
    *(uint8_t*)0x7fff001fefbc = t448;
    *(uint8_t*)0x7fff001fefbb = t449;
    *(uint8_t*)0x7fff001fefba = t450;
    *(uint8_t*)0x7fff001fefb9 = t451;
    *(uint64_t*)0x7fff001fefb8 = v9253;

    // 0x180d27704: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v9334;

    // 0x180d2770c: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9326;

    // 0x180d277a9: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9512;

    // 0x180d277cc: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9539;

    // 0x180d277e5: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9564;

    // 0x1803ad82c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1803ad831;

    // 0x1803ad839: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x1803ad83e;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t452;
    *(uint8_t*)0x7fff001feff6 = t453;
    *(uint8_t*)0x7fff001feff5 = t454;
    *(uint8_t*)0x7fff001feff4 = t455;
    *(uint8_t*)0x7fff001feff3 = t456;
    *(uint8_t*)0x7fff001feff2 = t457;
    *(uint8_t*)0x7fff001feff1 = t458;
    *(uint64_t*)0x7fff001feff0 = v9843;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t459;
    *(uint8_t*)0x7fff001fefee = t460;
    *(uint8_t*)0x7fff001fefed = t461;
    *(uint8_t*)0x7fff001fefec = t462;
    *(uint8_t*)0x7fff001fefeb = t463;
    *(uint8_t*)0x7fff001fefea = t464;
    *(uint8_t*)0x7fff001fefe9 = t465;
    *(uint64_t*)0x7fff001fefe8 = v9847;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9857;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t466;
    *(uint8_t*)0x7fff001fefde = t467;
    *(uint8_t*)0x7fff001fefdd = t468;
    *(uint8_t*)0x7fff001fefdc = t469;
    *(uint8_t*)0x7fff001fefdb = t470;
    *(uint8_t*)0x7fff001fefda = t471;
    *(uint8_t*)0x7fff001fefd9 = t472;
    *(uint64_t*)0x7fff001fefd8 = v9863;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t473;
    *(uint8_t*)0x7fff001fefd6 = t474;
    *(uint8_t*)0x7fff001fefd5 = t475;
    *(uint8_t*)0x7fff001fefd4 = t476;
    *(uint8_t*)0x7fff001fefd3 = t477;
    *(uint8_t*)0x7fff001fefd2 = t478;
    *(uint8_t*)0x7fff001fefd1 = t479;
    *(uint64_t*)0x7fff001fefd0 = v9821;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x7f;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x1f;
    *(uint8_t*)0x7fff001fefc9 = 0xf0;
    *(uint64_t*)0x7fff001fefc8 = v9855;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0x72df84da6c9325ed: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t480;
    *(uint8_t*)0x553d045547ea9ced = t480;

    // 0x72df84da6c9325ef: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t481;
    *(uint8_t*)0x553d045547ea9ced = t481;

    // 0x72df84da6c9325f1: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t482;
    *(uint8_t*)0x553d045547ea9ced = t482;

    // 0x72df84da6c9325f3: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t483;
    *(uint8_t*)0x553d045547ea9ced = t483;

    // 0x72df84da6c9325f5: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t484;
    *(uint8_t*)0x553d045547ea9ced = t484;

    // 0x72df84da6c9325f7: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t485;
    *(uint8_t*)0x553d045547ea9ced = t485;

    // 0x72df84da6c9325f9: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t486;
    *(uint8_t*)0x553d045547ea9ced = t486;

    // 0x72df84da6c9325fb: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t487;
    *(uint8_t*)0x553d045547ea9ced = t487;

    // 0x72df84da6c9325fd: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t488;
    *(uint8_t*)0x553d045547ea9ced = t488;

    // 0x72df84da6c9325ff: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t489;
    *(uint8_t*)0x553d045547ea9ced = t489;

    // 0x72df84da6c932601: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t490;
    *(uint8_t*)0x553d045547ea9ced = t490;

    // 0x72df84da6c932603: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t491;
    *(uint8_t*)0x553d045547ea9ced = t491;

    // 0x72df84da6c932605: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t492;
    *(uint8_t*)0x553d045547ea9ced = t492;

    // 0x72df84da6c932607: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t493;
    *(uint8_t*)0x553d045547ea9ced = t493;

    // 0x72df84da6c932609: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t494;
    *(uint8_t*)0x553d045547ea9ced = t494;

    // 0x72df84da6c93260b: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t495;
    *(uint8_t*)0x553d045547ea9ced = t495;

    // 0x72df84da6c93260d: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t496;
    *(uint8_t*)0x553d045547ea9ced = t496;

    // 0x72df84da6c93260f: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t497;
    *(uint8_t*)0x553d045547ea9ced = t497;

    // 0x72df84da6c932611: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t498;
    *(uint8_t*)0x553d045547ea9ced = t498;

    // 0x72df84da6c932613: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t499;
    *(uint8_t*)0x553d045547ea9ced = t499;

    // 0x72df84da6c932615: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t500;
    *(uint8_t*)0x553d045547ea9ced = t500;

    // 0x72df84da6c932617: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t501;
    *(uint8_t*)0x553d045547ea9ced = t501;

    // 0x72df84da6c932619: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t502;
    *(uint8_t*)0x553d045547ea9ced = t502;

    // 0x72df84da6c93261b: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t503;
    *(uint8_t*)0x553d045547ea9ced = t503;

    // 0x72df84da6c93261d: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t504;
    *(uint8_t*)0x553d045547ea9ced = t504;

    // 0x72df84da6c93261f: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t505;
    *(uint8_t*)0x553d045547ea9ced = t505;

    // 0x72df84da6c932621: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t506;
    *(uint8_t*)0x553d045547ea9ced = t506;

    // 0x72df84da6c932623: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t507;
    *(uint8_t*)0x553d045547ea9ced = t507;

    // 0x72df84da6c932625: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t508;
    *(uint8_t*)0x553d045547ea9ced = t508;

    // 0x72df84da6c932627: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t509;
    *(uint8_t*)0x553d045547ea9ced = t509;

    // 0x72df84da6c932629: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t510;
    *(uint8_t*)0x553d045547ea9ced = t510;

    // 0x72df84da6c93262b: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t511;
    *(uint8_t*)0x553d045547ea9ced = t511;

    // 0x72df84da6c93262d: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t512;
    *(uint8_t*)0x553d045547ea9ced = t512;

    // 0x72df84da6c93262f: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t513;
    *(uint8_t*)0x553d045547ea9ced = t513;

    // 0x72df84da6c932631: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t514;
    *(uint8_t*)0x553d045547ea9ced = t514;

    // 0x72df84da6c932633: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t515;
    *(uint8_t*)0x553d045547ea9ced = t515;

    // 0x72df84da6c932635: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t516;
    *(uint8_t*)0x553d045547ea9ced = t516;

    // 0x72df84da6c932637: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t517;
    *(uint8_t*)0x553d045547ea9ced = t517;

    // 0x72df84da6c932639: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t518;
    *(uint8_t*)0x553d045547ea9ced = t518;

    // 0x72df84da6c93263b: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t519;
    *(uint8_t*)0x553d045547ea9ced = t519;

    // 0x72df84da6c93263d: add byte ptr [rax], al
    *(uint8_t*)0x553d045547ea9ced = t520;
    *(uint8_t*)0x553d045547ea9ced = t520;
```
