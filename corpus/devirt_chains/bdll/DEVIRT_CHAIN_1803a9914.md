# Devirtualized pseudocode — chain bdll_1803a9914

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a9914` |
| seed | `0x1f9b3252192e3408` |
| insns_emulated | `3644` |
| expected_insns | `1243` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x19e461f496f273a7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1229 |
| raw mem_writes | 5888 |
| stmts after lifting | 2645 |
| constant-only writes before fold | 1521 |
| constant-only writes after fold  | 1521 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 896 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.88 |

## Final register state (meta.final_regs)

```
   rax = 0xa1ffbbfdc2a0e82a
   rcx = 0x62a1ddfc64b0680f
   rdx = 0x32ce0b5b8e000000
   r12 = 0xd52c30f44f0de287
   r13 = 0xf168dd4e683cc8e3
   rsp = 0x7fff001fef78
   rip = 0x19e461f496f273a9
```

## CSE common sub-expressions

```
    t1 = (v3558 * v2975)
    t2 = zext<?>(v3592)
    t3 = zext<?>(v3595)
    t4 = zext<?>(v3603)
    t5 = zext<?>(v3630)
    t6 = zext<?>(v3646)
    t7 = zext<?>(v3689)
    t8 = zext<?>(v3715)
    t9 = zext<?>(v3740)
   t10 = zext<?>(v3800)
   t11 = zext<?>(v3808)
   t12 = zext<?>(v3816)
   t13 = zext<?>(v3862)
   t14 = concat(extract<63:16>(v3863), extract<15:0>(v3862))
   t15 = zext<?>(v3909)
   t16 = zext<?>(v3918)
   t17 = zext<?>(v3926)
   t18 = (v4874 + v3066)
   t19 = (v4876 + v4856)
   t20 = (v6114 ^ v6110)
   t21 = (v6116 * v6110)
   t22 = (v6127 >> 0x3c)
   t23 = (v6136 >> 0x20)
   t24 = (v6138 >> (zext<64>(extract<7:0>(v6129)) & 0x3f))
   t25 = (v6145 ^ v6123)
   t26 = (v6162 * v6110)
   t27 = (v6175 ^ v6173)
   t28 = (v6177 * v6173)
   t29 = (v6188 >> 0x3c)
   t30 = (v6197 >> 0x20)
   t31 = (v6199 >> (zext<64>(extract<7:0>(v6190)) & 0x3f))
   t32 = (v6206 ^ v6184)
   t33 = (v6213 * v6173)
   t34 = (v6220 ^ v6169)
   t35 = (v6231 ^ v6224)
   t36 = (v6242 ^ v6240)
   t37 = (v6244 * v6240)
   t38 = (v6255 >> 0x3c)
   t39 = (v6264 >> 0x20)
   t40 = (v6266 >> (zext<64>(extract<7:0>(v6257)) & 0x3f))
   t41 = (v6273 ^ v6251)
   t42 = (v6280 * v6240)
   t43 = (v6287 ^ v6169)
   t44 = (v6298 ^ v6291)
   t45 = (v6300 | v6233)
   t46 = concat(extract<63:8>(v6251), ((v6348 == 1) ? 0x1 : 0x0))
   t47 = (v6354 ^ v6352)
   t48 = (v6356 * v6352)
   t49 = (v6367 >> 0x3c)
   t50 = (v6376 >> 0x20)
   t51 = (v6378 >> (zext<64>(extract<7:0>(v6369)) & 0x3f))
   t52 = (v6385 ^ v6363)
   t53 = (v6392 * v6352)
   t54 = concat(extract<63:8>(v6251), 0x0)
   t55 = (v6399 ^ v6169)
   t56 = concat(0x0, ((v6432 == 1) ? 0x1 : 0x0))
   t57 = (v6112 ^ v6436)
   t58 = (v6438 * v6436)
   t59 = (v6449 >> 0x3c)
   t60 = (v6458 >> 0x20)
   t61 = (v6460 >> (zext<64>(extract<7:0>(v6451)) & 0x3f))
   t62 = (v6467 ^ v6445)
   t63 = (v6483 * v6436)
   t64 = (v6490 ^ v6169)
   t65 = (v6512 - v5864)
   t66 = (v6544 + v6536)
   t67 = -(v6764)
   t68 = (v6756 ^ v3053)
   t69 = (v6806 >> 0x1b)
   t70 = (v6836 - v6817)
   t71 = (v6838 + v6827)
   t72 = (v6808 - v6817)
   t73 = -(v6866)
   t74 = (v6846 - v6862)
   t75 = (v6904 + v6896)
   t76 = (v6862 + v6817)
   t77 = (v6990 * v6992)
   t78 = (v7040 * v6992)
   t79 = zext<?>(v7154)
   t80 = zext<?>(v7157)
   t81 = zext<?>(v7165)
   t82 = (v7173 + v7042)
   t83 = (v7195 + v7271)
   t84 = (v7271 & 0xffffffffffff0000)
   t85 = (v7282 + v7275)
   t86 = (v7284 + v7195)
   t87 = (v7195 + v7241)
   t88 = (v7195 + v2805)
   t89 = (v7314 + v7348)
   t90 = (v7330 - v7348)
   t91 = (v7338 - v7348)
   t92 = zext<?>(v7457)
   t93 = zext<?>(v7465)
   t94 = zext<?>(v7494)
   t95 = zext<?>(v7502)
   t96 = zext<?>(v7525)
   t97 = zext<?>(v7572)
   t98 = zext<?>(v7580)
   t99 = zext<?>(v7595)
  t100 = concat(0x0, (((~(v7612) & ~(v7616)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7637)
  t102 = (v7690 << 0x1b)
  t103 = (v7581 | v7692)
  t104 = concat(0x0, (((~(v7715) & ~(v7719)) == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, ((v7735 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v7739)
  t107 = zext<?>(v7747)
  t108 = (v7699 & v7847)
  t109 = (v7839 << 0x36)
  t110 = (v7849 - v7863)
  t111 = (v7865 + v7856)
  t112 = (v6799 & v3066)
  t113 = (v7881 - v7894)
  t114 = -(v7914)
  t115 = (v7942 - v7894)
  t116 = (v7949 - v7910)
  t117 = (v7973 + v7965)
  t118 = (v7910 + v7894)
  t119 = (v8065 - v8058)
  t120 = (v8117 + v8067)
  t121 = (v8254 + v8058)
  t122 = (v8207 - v8258)
  t123 = (v8274 + v8266)
  t124 = (v8284 + v8258)
  t125 = (v8319 ^ v3053)
  t126 = (v8341 - v8343)
  t127 = (v8327 - v8343)
  t128 = (v8685 + v4884)
  t129 = (v8926 + v8918)
  t130 = zext<?>(v9347)
  t131 = (v9345 << 0x1b)
  t132 = (v9352 | v9179)
  t133 = (v9368 * v9366)
  t134 = (v9374 >> 0x20)
  t135 = (v9383 >> 0x3c)
  t136 = (v9376 >> (zext<64>(extract<7:0>(v9385)) & 0x3f))
  t137 = (v9392 ^ v9370)
  t138 = (v9401 * v9366)
  t139 = (v9408 ^ v9359)
  t140 = (v9423 * v9412)
  t141 = (v9429 ^ v9425)
  t142 = (v9350 * v9412)
  t143 = (v9460 ^ v9399)
  t144 = (v9482 | v9464)
  t145 = (v9491 * v9412)
  t146 = (v9497 ^ v9493)
  t147 = (v9499 + v9431)
  t148 = zext<?>(v9522)
  t149 = (v9520 << (zext<64>(extract<7:0>(v9431)) & 0x3f))
  t150 = (v9532 * v9412)
  t151 = (v9538 ^ v9359)
  t152 = (v9540 ^ v9534)
  t153 = (v9554 * v9412)
  t154 = (v9560 - v9556)
  t155 = extract<63:56>(v2059)
  t156 = extract<55:48>(v2059)
  t157 = extract<47:40>(v2059)
  t158 = extract<39:32>(v2059)
  t159 = extract<31:24>(v2059)
  t160 = extract<23:16>(v2059)
  t161 = extract<15:8>(v2059)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2049)
  t184 = extract<55:48>(v2049)
  t185 = extract<47:40>(v2049)
  t186 = extract<39:32>(v2049)
  t187 = extract<31:24>(v2049)
  t188 = extract<23:16>(v2049)
  t189 = extract<15:8>(v2049)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2051)
  t205 = extract<55:48>(v2051)
  t206 = extract<47:40>(v2051)
  t207 = extract<39:32>(v2051)
  t208 = extract<31:24>(v2051)
  t209 = extract<23:16>(v2051)
  t210 = extract<15:8>(v2051)
  t211 = extract<63:56>(v2247)
  t212 = extract<55:48>(v2247)
  t213 = extract<47:40>(v2247)
  t214 = extract<39:32>(v2247)
  t215 = extract<31:24>(v2247)
  t216 = extract<23:16>(v2247)
  t217 = extract<15:8>(v2247)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2805)
  t240 = extract<55:48>(v2805)
  t241 = extract<47:40>(v2805)
  t242 = extract<39:32>(v2805)
  t243 = extract<31:24>(v2805)
  t244 = extract<23:16>(v2805)
  t245 = extract<15:8>(v2805)
  t246 = extract<63:56>(v2818)
  t247 = extract<55:48>(v2818)
  t248 = extract<47:40>(v2818)
  t249 = extract<39:32>(v2818)
  t250 = extract<31:24>(v2818)
  t251 = extract<23:16>(v2818)
  t252 = extract<15:8>(v2818)
  t253 = extract<63:56>(v2975)
  t254 = extract<55:48>(v2975)
  t255 = extract<47:40>(v2975)
  t256 = extract<39:32>(v2975)
  t257 = extract<31:24>(v2975)
  t258 = extract<23:16>(v2975)
  t259 = extract<15:8>(v2975)
  t260 = extract<63:56>(v2988)
  t261 = extract<55:48>(v2988)
  t262 = extract<47:40>(v2988)
  t263 = extract<39:32>(v2988)
  t264 = extract<31:24>(v2988)
  t265 = extract<23:16>(v2988)
  t266 = extract<15:8>(v2988)
  t267 = extract<63:56>(v3001)
  t268 = extract<55:48>(v3001)
  t269 = extract<47:40>(v3001)
  t270 = extract<39:32>(v3001)
  t271 = extract<31:24>(v3001)
  t272 = extract<23:16>(v3001)
  t273 = extract<15:8>(v3001)
  t274 = extract<63:56>(v3014)
  t275 = extract<55:48>(v3014)
  t276 = extract<47:40>(v3014)
  t277 = extract<39:32>(v3014)
  t278 = extract<31:24>(v3014)
  t279 = extract<23:16>(v3014)
  t280 = extract<15:8>(v3014)
  t281 = extract<63:56>(v3027)
  t282 = extract<55:48>(v3027)
  t283 = extract<47:40>(v3027)
  t284 = extract<39:32>(v3027)
  t285 = extract<31:24>(v3027)
  t286 = extract<23:16>(v3027)
  t287 = extract<15:8>(v3027)
  t288 = extract<63:56>(v3053)
  t289 = extract<55:48>(v3053)
  t290 = extract<47:40>(v3053)
  t291 = extract<39:32>(v3053)
  t292 = extract<31:24>(v3053)
  t293 = extract<23:16>(v3053)
  t294 = extract<15:8>(v3053)
  t295 = extract<63:56>(v3066)
  t296 = extract<55:48>(v3066)
  t297 = extract<47:40>(v3066)
  t298 = extract<39:32>(v3066)
  t299 = extract<31:24>(v3066)
  t300 = extract<23:16>(v3066)
  t301 = extract<15:8>(v3066)
  t302 = extract<63:56>(v3560)
  t303 = extract<55:48>(v3560)
  t304 = extract<47:40>(v3560)
  t305 = extract<39:32>(v3560)
  t306 = extract<31:24>(v3560)
  t307 = extract<23:16>(v3560)
  t308 = extract<15:8>(v3560)
  t309 = extract<31:0>(v3560)
  t310 = (v3592 << 0x19)
  t311 = (v3595 ^ extract<31:0>(v3560))
  t312 = (v3603 >> 0x3)
  t313 = (v3630 ^ v3603)
  t314 = (v3646 << 0x1d)
  t315 = (v3689 ^ v3646)
  t316 = (v3715 * 0x736ef2f3)
  t317 = extract<63:56>(v3741)
  t318 = extract<55:48>(v3741)
  t319 = extract<47:40>(v3741)
  t320 = extract<39:32>(v3741)
  t321 = extract<31:24>(v3740)
  t322 = extract<23:16>(v3740)
  t323 = extract<15:8>(v3740)
  t324 = (v3740 & 0x7ffff)
  t325 = (v3740 >> 0x13)
  t326 = extract<31:0>(v3901)
  t327 = (v3909 << 0x13)
  t328 = (v3918 | v3816)
  t329 = extract<63:56>(v4884)
  t330 = extract<55:48>(v4884)
  t331 = extract<47:40>(v4884)
  t332 = extract<39:32>(v4884)
  t333 = extract<31:24>(v4884)
  t334 = extract<23:16>(v4884)
  t335 = extract<15:8>(v4884)
  t336 = extract<31:24>(v3926)
  t337 = extract<23:16>(v3926)
  t338 = extract<15:8>(v3926)
  t339 = extract<63:56>(v4892)
  t340 = extract<55:48>(v4892)
  t341 = extract<47:40>(v4892)
  t342 = extract<39:32>(v4892)
  t343 = extract<31:24>(v4892)
  t344 = extract<23:16>(v4892)
  t345 = extract<15:8>(v4892)
  t346 = (v6410 - v6417)
  t347 = extract<63:56>(v6494)
  t348 = extract<55:48>(v6494)
  t349 = extract<47:40>(v6494)
  t350 = extract<39:32>(v6494)
  t351 = extract<31:24>(v6494)
  t352 = extract<23:16>(v6494)
  t353 = extract<15:8>(v6494)
  t354 = extract<31:0>(v7152)
  t355 = (v7154 << 0x15)
  t356 = (v7157 ^ extract<31:0>(v7152))
  t357 = (v7165 >> 0x1f)
  t358 = (v7457 ^ v7165)
  t359 = (v7465 << 0x9)
  t360 = (v7494 ^ v7465)
  t361 = (v7502 * 0xabce8d67)
  t362 = (v7525 & 0x7ffffff)
  t363 = (v7525 >> 0x1b)
  t364 = -(v7572)
  t365 = extract<63:56>(v7624)
  t366 = extract<55:48>(v7624)
  t367 = extract<47:40>(v7624)
  t368 = extract<39:32>(v7624)
  t369 = extract<31:24>(v7624)
  t370 = extract<23:16>(v7624)
  t371 = extract<15:8>(v7624)
  t372 = (v7595 + extract<31:0>(v7618))
  t373 = -(v7637)
  t374 = (extract<31:0>(v7737) & extract<31:0>(v7618))
  t375 = (v7739 | extract<31:0>(v7721))
  t376 = extract<63:56>(v6982)
  t377 = extract<55:48>(v6982)
  t378 = extract<47:40>(v6982)
  t379 = extract<39:32>(v6982)
  t380 = extract<31:24>(v6982)
  t381 = extract<23:16>(v6982)
  t382 = extract<15:8>(v6982)
  t383 = extract<63:56>(v7430)
  t384 = extract<55:48>(v7430)
  t385 = extract<47:40>(v7430)
  t386 = extract<39:32>(v7430)
  t387 = extract<31:24>(v7430)
  t388 = extract<23:16>(v7430)
  t389 = extract<15:8>(v7430)
  t390 = extract<63:56>(v8035)
  t391 = extract<55:48>(v8035)
  t392 = extract<47:40>(v8035)
  t393 = extract<39:32>(v8035)
  t394 = extract<31:24>(v8035)
  t395 = extract<23:16>(v8035)
  t396 = extract<15:8>(v8035)
  t397 = extract<63:56>(v8298)
  t398 = extract<55:48>(v8298)
  t399 = extract<47:40>(v8298)
  t400 = extract<39:32>(v8298)
  t401 = extract<31:24>(v8298)
  t402 = extract<23:16>(v8298)
  t403 = extract<15:8>(v8298)
  t404 = extract<63:56>(v8431)
  t405 = extract<55:48>(v8431)
  t406 = extract<47:40>(v8431)
  t407 = extract<39:32>(v8431)
  t408 = extract<31:24>(v8431)
  t409 = extract<23:16>(v8431)
  t410 = extract<15:8>(v8431)
  t411 = extract<63:56>(v8689)
  t412 = extract<55:48>(v8689)
  t413 = extract<47:40>(v8689)
  t414 = extract<39:32>(v8689)
  t415 = extract<31:24>(v8689)
  t416 = extract<23:16>(v8689)
  t417 = extract<15:8>(v8689)
  t418 = extract<63:56>(v9185)
  t419 = extract<55:48>(v9185)
  t420 = extract<47:40>(v9185)
  t421 = extract<39:32>(v9185)
  t422 = extract<31:24>(v9185)
  t423 = extract<23:16>(v9185)
  t424 = extract<15:8>(v9185)
  t425 = extract<63:56>(v9189)
  t426 = extract<55:48>(v9189)
  t427 = extract<47:40>(v9189)
  t428 = extract<39:32>(v9189)
  t429 = extract<31:24>(v9189)
  t430 = extract<23:16>(v9189)
  t431 = extract<15:8>(v9189)
  t432 = extract<63:56>(v9209)
  t433 = extract<55:48>(v9209)
  t434 = extract<47:40>(v9209)
  t435 = extract<39:32>(v9209)
  t436 = extract<31:24>(v9209)
  t437 = extract<23:16>(v9209)
  t438 = extract<15:8>(v9209)
  t439 = extract<63:56>(v9205)
  t440 = extract<55:48>(v9205)
  t441 = extract<47:40>(v9205)
  t442 = extract<39:32>(v9205)
  t443 = extract<31:24>(v9205)
  t444 = extract<23:16>(v9205)
  t445 = extract<15:8>(v9205)
  t446 = extract<63:56>(v9163)
  t447 = extract<55:48>(v9163)
  t448 = extract<47:40>(v9163)
  t449 = extract<39:32>(v9163)
  t450 = extract<31:24>(v9163)
  t451 = extract<23:16>(v9163)
  t452 = extract<15:8>(v9163)
  t453 = extract<63:56>(v9219)
  t454 = extract<55:48>(v9219)
  t455 = extract<47:40>(v9219)
  t456 = extract<39:32>(v9219)
  t457 = extract<31:24>(v9219)
  t458 = extract<23:16>(v9219)
  t459 = extract<15:8>(v9219)
  t460 = extract<63:56>(v9197)
  t461 = extract<55:48>(v9197)
  t462 = extract<47:40>(v9197)
  t463 = extract<39:32>(v9197)
  t464 = extract<31:24>(v9197)
  t465 = extract<23:16>(v9197)
  t466 = extract<15:8>(v9197)
  t467 = extract<31:0>(v9177)
  t468 = extract<63:56>(v9191)
  t469 = extract<55:48>(v9191)
  t470 = extract<47:40>(v9191)
  t471 = extract<39:32>(v9191)
  t472 = extract<31:24>(v9191)
  t473 = extract<23:16>(v9191)
  t474 = extract<15:8>(v9191)
  t475 = extract<63:56>(v9438)
  t476 = extract<55:48>(v9438)
  t477 = extract<47:40>(v9438)
  t478 = extract<39:32>(v9438)
  t479 = extract<31:24>(v9438)
  t480 = extract<23:16>(v9438)
  t481 = extract<15:8>(v9438)
  t482 = (v9484 - v9499)
  t483 = extract<15:8>(v9177)
  t484 = extract<7:0>(v9177)
  t485 = extract<15:0>(v9177)
  t486 = extract<31:0>(v9431)
  t487 = extract<7:0>(v9556)
  t488 = (0x2 * extract<7:0>(v9556))
  t489 = (0x3 * extract<7:0>(v9556))
  t490 = (0x4 * extract<7:0>(v9556))
  t491 = (0x5 * extract<7:0>(v9556))
  t492 = (0x6 * extract<7:0>(v9556))
  t493 = (0x7 * extract<7:0>(v9556))
  t494 = (0x8 * extract<7:0>(v9556))
  t495 = (0x9 * extract<7:0>(v9556))
  t496 = (0xa * extract<7:0>(v9556))
  t497 = (0xb * extract<7:0>(v9556))
  t498 = (0xc * extract<7:0>(v9556))
  t499 = (0xd * extract<7:0>(v9556))
  t500 = (0xe * extract<7:0>(v9556))
  t501 = (0xf * extract<7:0>(v9556))
  t502 = (0x10 * extract<7:0>(v9556))
  t503 = (0x11 * extract<7:0>(v9556))
  t504 = (0x12 * extract<7:0>(v9556))
  t505 = (0x13 * extract<7:0>(v9556))
  t506 = (0x14 * extract<7:0>(v9556))
  t507 = (0x15 * extract<7:0>(v9556))
  t508 = (0x16 * extract<7:0>(v9556))
  t509 = (0x17 * extract<7:0>(v9556))
  t510 = (0x18 * extract<7:0>(v9556))
  t511 = (0x19 * extract<7:0>(v9556))
  t512 = (0x1a * extract<7:0>(v9556))
  t513 = (0x1b * extract<7:0>(v9556))
  t514 = (0x1c * extract<7:0>(v9556))
  t515 = (0x1d * extract<7:0>(v9556))
  t516 = (0x1e * extract<7:0>(v9556))
  t517 = (0x1f * extract<7:0>(v9556))
  t518 = (0x20 * extract<7:0>(v9556))
  t519 = (0x21 * extract<7:0>(v9556))
  t520 = (0x22 * extract<7:0>(v9556))
  t521 = (0x23 * extract<7:0>(v9556))
  t522 = (0x24 * extract<7:0>(v9556))
  t523 = (0x25 * extract<7:0>(v9556))
  t524 = (0x26 * extract<7:0>(v9556))
  t525 = (0x27 * extract<7:0>(v9556))
  t526 = (0x28 * extract<7:0>(v9556))
  t527 = (0x29 * extract<7:0>(v9556))
  t528 = (0x2a * extract<7:0>(v9556))
  t529 = (0x2b * extract<7:0>(v9556))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18003117d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813e6a08: mov rbp, rsp
    rbp = v2770;

    // 0x1813e6a12: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1813e6a1d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1813e6a29: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1813e6a32: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1813e6a6f: mov r8, rsi
    r8 = v2884;

    // 0x1813e6a76: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1813e6a89: mov rdx, rax
    rdx = v2914;

    // 0x1813e6a9c: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1813e6aa8: imul rsi, r8
    rsi = v2934;

    // 0x1813e6ab2: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1813e6abe: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1813e6acd: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1813e6adc: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1813e6aeb: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1813e6b09: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1813e6b18: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1813e6b27: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1813e6b6d: mov r14, r10
    r14 = v3094;

    // 0x1813e6b7a: mov rsi, rdx
    rsi = v3109;

    // 0x1813e6bab: or r9, r14
    r9 = v3209;

    // 0x1813e6bb5: mov r8, rdx
    r8 = v3109;

    // 0x1813e6bef: or r9, rbx
    r9 = v3309;

    // 0x1813e6bf6: sub r10, r9
    r10 = v3332;

    // 0x1813e6bf9: mov r14, qword ptr [rbp - 0x10]
    r14 = v2884;

    // 0x1813e6bfd: imul r10, r14
    r10 = v3334;

    // 0x1813e6c0f: mov r13, qword ptr [rbp - 0x28]
    r13 = v2831;

    // 0x1813e6c26: imul r10, r14
    r10 = v3371;

    // 0x1813e6c2a: mov r11, qword ptr [rbp - 0x58]
    r11 = v2899;

    // 0x1813e6c4e: mov r9, rax
    r9 = v3403;

    // 0x1813e6c51: mov r12, rax
    r12 = v3403;

    // 0x1813e6c70: or r10, rsi
    r10 = v3473;

    // 0x1813e6c73: mov rsi, r12
    rsi = v3418;

    // 0x1813e6ca1: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t1;

    // 0x1813e6cb6: mov edx, edi
    rdx = t2;

    // 0x1813e6cb8: shl edx, cl
    rdx = t3;

    // 0x1813e6cba: xor edx, edi
    rdx = t4;

    // 0x1813e6cc5: mov edi, edx
    rdi = t4;

    // 0x1813e6cc7: shr edi, cl
    rdi = t5;

    // 0x1813e6ccb: xor edi, edx
    rdi = t6;

    // 0x1813e6ce7: mov r8d, edi
    r8 = t6;

    // 0x1813e6cea: shl r8d, cl
    r8 = t7;

    // 0x1813e6ced: or r10, rax
    r10 = v3654;

    // 0x1813e6cf4: xor r8d, edi
    r8 = t8;

    // 0x1813e6d04: imul r8d, eax
    r8 = t9;

    // 0x1813e6d08: mov ecx, r8d
    rcx = t9;

    // 0x1813e6d0e: lea eax, [r8 + r15]
    rax = t9;

    // 0x1813e6d19: mov esi, eax
    rsi = t9;

    // 0x1813e6d1b: sub eax, ecx
    rax = t9;

    // 0x1813e6d1d: sub eax, ecx
    rax = t9;

    // 0x1813e6d24: mov edi, r8d
    rdi = t9;

    // 0x1813e6d2b: and edi, edx
    rdi = t10;

    // 0x1813e6d2d: and esi, edx
    rsi = t11;

    // 0x1813e6d2f: and eax, edx
    rax = t12;

    // 0x1813e6d35: mov rdx, r12
    rdx = v3824;

    // 0x1813e6d38: sub rdx, r10
    rdx = v3826;

    // 0x1813e6d3b: imul rdx, r14
    rdx = v3828;

    // 0x1813e6d49: mov r15d, r8d
    r15 = t9;

    // 0x1813e6d4c: shr r15d, 0x13
    r15 = t13;

    // 0x1813e6d5b: adc r15w, bx
    r15 = t14;

    // 0x1813e6d5f: sub r15d, ecx
    r15 = t15;

    // 0x1813e6d62: shl r15d, 0x13
    r15 = t16;

    // 0x1813e6d66: or r15d, eax
    r15 = t17;

    // 0x1813e6da4: mov r14, r11
    r14 = v3383;

    // 0x1813e6daa: mov rsi, rax
    rsi = v3991;

    // 0x1813e6dc1: mov r8, rcx
    r8 = v4009;

    // 0x1813e6dc4: mov r11, rcx
    r11 = v4009;

    // 0x1813e6dc7: xor r8, rdi
    r8 = v4011;

    // 0x1813e6dce: mov rcx, r8
    rcx = v4024;

    // 0x1813e6dd5: mov rdx, r8
    rdx = v4024;

    // 0x1813e6dfd: mov rdi, r11
    rdi = v4015;

    // 0x1813e6e00: xor rdi, rsi
    rdi = v4074;

    // 0x1813e6e07: mov rcx, rdi
    rcx = v4085;

    // 0x1813e6e0e: mov r8, rdi
    r8 = v4085;

    // 0x1813e6e39: mov r8, r11
    r8 = v4015;

    // 0x1813e6e43: xor r8, rsi
    r8 = v4141;

    // 0x1813e6e4a: mov rcx, r8
    rcx = v4163;

    // 0x1813e6e51: mov rbx, r8
    rbx = v4163;

    // 0x1813e6e78: or rcx, rdi
    rcx = v4134;

    // 0x1813e6e89: mov r8, r11
    r8 = v4015;

    // 0x1813e6e8c: xor r8, rdi
    r8 = v4246;

    // 0x1813e6e93: mov rcx, r8
    rcx = v4257;

    // 0x1813e6e9a: mov rbx, r8
    rbx = v4257;

    // 0x1813e6ec5: mov rsi, rcx
    rsi = v4318;

    // 0x1813e6ec8: mov rdx, r14
    rdx = v3989;

    // 0x1813e6ecb: mov rcx, r14
    rcx = v3989;

    // 0x1813e6ee1: imul r10, rsi
    r10 = v4055;

    // 0x1813e6ee5: mov rdi, rsi
    rdi = v4325;

    // 0x1813e6ef8: mov r8, rax
    r8 = v3991;

    // 0x1813e6f1b: imul r9, rdi
    r9 = v4392;

    // 0x1813e6f50: mov r8, rax
    r8 = v3991;

    // 0x1813e6f73: imul rbx, rdi
    rbx = v4489;

    // 0x1813e6fb5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3403;

    // 0x1813e6fb9: mov r8, rdx
    r8 = v4585;

    // 0x1813e6fbc: xor r8, rax
    r8 = v4583;

    // 0x1813e6fc3: mov rcx, r8
    rcx = v4596;

    // 0x1813e6fca: mov r11, r8
    r11 = v4596;

    // 0x1813e6fd4: imul rsi, rdi
    rsi = v4557;

    // 0x1813e6ff3: mov rsi, rdx
    rsi = v4585;

    // 0x1813e6ff6: mov rdi, rdx
    rdi = v4585;

    // 0x1813e6ff9: xor rsi, rax
    rsi = v4659;

    // 0x1813e7000: mov rcx, rsi
    rcx = v4672;

    // 0x1813e7007: mov rbx, rsi
    rbx = v4672;

    // 0x1813e701b: mov r11, rdx
    r11 = v4585;

    // 0x1813e701e: xor r11, r8
    r11 = v4701;

    // 0x1813e7025: mov rcx, r11
    rcx = v4712;

    // 0x1813e702c: mov r13, r11
    r13 = v4712;

    // 0x1813e705e: mov r8, rdx
    r8 = v4585;

    // 0x1813e7061: xor r8, rsi
    r8 = v4779;

    // 0x1813e7068: mov rcx, r8
    rcx = v4790;

    // 0x1813e706f: mov r11, r8
    r11 = v4790;

    // 0x1813e7076: shr r11, cl
    r11 = v4805;

    // 0x1813e7090: mov r11, qword ptr [rbp - 0x30]
    r11 = v3965;

    // 0x1813e70a2: mov r8, qword ptr [rbp - 0x28]
    r8 = v2831;

    // 0x1813e70ba: add rsi, qword ptr [rbp - 0xc0]
    rsi = t18;

    // 0x1813e70c1: add rsi, rdx
    rsi = t19;

    // 0x1813e70c4: mov rdx, rsi
    rdx = v4884;

    // 0x1813e710a: mov r12, qword ptr [rbp - 0x98]
    r12 = v4644;

    // 0x1813e713b: mov r12, rdi
    r12 = v4663;

    // 0x1813e713e: xor r12, rax
    r12 = v5023;

    // 0x1813e7145: mov rcx, r12
    rcx = v5034;

    // 0x1813e714c: mov r11, r12
    r11 = v5034;

    // 0x1813e7156: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3697;

    // 0x1813e715a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3836;

    // 0x1813e7186: mov r14, rcx
    r14 = v5122;

    // 0x1813e7197: mov r15, qword ptr [rbp - 0x90]
    r15 = v3079;

    // 0x1813e71ac: mov rdi, rcx
    rdi = v5132;

    // 0x1813e71af: mov rbx, rcx
    rbx = v5132;

    // 0x1813e71b2: xor rdi, rax
    rdi = v5136;

    // 0x1813e71b9: mov rcx, rdi
    rcx = v5149;

    // 0x1813e71c0: mov rdx, rdi
    rdx = v5149;

    // 0x1813e71ca: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4449;

    // 0x1813e71ea: mov rsi, rbx
    rsi = v5140;

    // 0x1813e71ed: xor rsi, rax
    rsi = v5220;

    // 0x1813e71f4: mov rcx, rsi
    rcx = v5231;

    // 0x1813e71fb: mov rdi, rsi
    rdi = v5231;

    // 0x1813e7236: mov rdi, rbx
    rdi = v5140;

    // 0x1813e7239: xor rdi, rax
    rdi = v5311;

    // 0x1813e7240: mov rcx, rdi
    rcx = v5322;

    // 0x1813e7247: mov r10, rdi
    r10 = v5322;

    // 0x1813e7251: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4909;

    // 0x1813e728e: mov rdi, rbx
    rdi = v5140;

    // 0x1813e7298: xor rdi, rsi
    rdi = v5427;

    // 0x1813e729f: mov rcx, rdi
    rcx = v5449;

    // 0x1813e72a6: mov r9, rdi
    r9 = v5449;

    // 0x1813e72da: mov r10, rsi
    r10 = v5533;

    // 0x1813e72e7: mov rdi, rbx
    rdi = v5140;

    // 0x1813e72ea: xor rdi, rsi
    rdi = v5537;

    // 0x1813e72f1: mov rcx, rdi
    rcx = v5548;

    // 0x1813e72f8: mov r9, rdi
    r9 = v5548;

    // 0x1813e7313: sub r9, r8
    r9 = v5606;

    // 0x1813e7331: mov rdi, r15
    rdi = v5130;

    // 0x1813e7334: xor rdi, rax
    rdi = v5635;

    // 0x1813e733b: mov rcx, rdi
    rcx = v5646;

    // 0x1813e7342: mov rdx, rdi
    rdx = v5646;

    // 0x1813e734c: add rbx, r8
    rbx = v5271;

    // 0x1813e7360: mov rdi, r15
    rdi = v5130;

    // 0x1813e7363: xor rdi, rax
    rdi = v5694;

    // 0x1813e736a: mov rcx, rdi
    rcx = v5705;

    // 0x1813e7371: mov r8, rdi
    r8 = v5705;

    // 0x1813e739c: mov r8, r15
    r8 = v5130;

    // 0x1813e739f: mov r10, r15
    r10 = v5130;

    // 0x1813e73a2: xor r8, rdi
    r8 = v5761;

    // 0x1813e73a9: mov rcx, r8
    rcx = v5774;

    // 0x1813e73b0: mov r9, r8
    r9 = v5774;

    // 0x1813e73d1: mov r15, qword ptr [rbp - 0x28]
    r15 = v2831;

    // 0x1813e73d8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2884;

    // 0x1813e73ec: sub r8, rbx
    r8 = v5854;

    // 0x1813e73ef: imul r8, rdi
    r8 = v5856;

    // 0x1813e7403: mov r9, r10
    r9 = v5765;

    // 0x1813e7406: mov r11, r10
    r11 = v5765;

    // 0x1813e7409: xor r9, rdi
    r9 = v5877;

    // 0x1813e7410: mov rcx, r9
    rcx = v5890;

    // 0x1813e7417: mov r10, r9
    r10 = v5890;

    // 0x1813e742b: mov r14, rsi
    r14 = v5930;

    // 0x1813e7443: mov r9, rcx
    r9 = v5963;

    // 0x1813e7450: mov rdi, r11
    rdi = v5881;

    // 0x1813e7453: xor rdi, rax
    rdi = v5967;

    // 0x1813e745a: mov rcx, rdi
    rcx = v5978;

    // 0x1813e7461: mov rsi, rdi
    rsi = v5978;

    // 0x1813e7487: mov rax, rsi
    rax = v6038;

    // 0x1813e748a: sub rax, rbx
    rax = v6056;

    // 0x1813e74a1: mov rax, qword ptr [rbp - 0xd0]
    rax = v2792;

    // 0x1813e74a8: lea rdi, [rbx + rax]
    rdi = v6088;

    // 0x1813e74ac: lea r10, [r8 + rsi]
    r10 = v5864;

    // 0x1813e74b3: add r10, rbx
    r10 = v6092;

    // 0x1813e74c0: mov rax, qword ptr [rbp - 0x88]
    rax = v3014;

    // 0x1813e74c7: mov r14, rax
    r14 = v6112;

    // 0x1813e74ca: xor r14, r11
    r14 = t20;

    // 0x1813e74cd: imul r14, r11
    r14 = t21;

    // 0x1813e74d1: mov rcx, r14
    rcx = v6123;

    // 0x1813e74d4: shr rcx, 0x3c
    rcx = t22;

    // 0x1813e74d8: mov r9, r14
    r9 = v6123;

    // 0x1813e74db: shr r9, 0x20
    r9 = t23;

    // 0x1813e74df: shr r9, cl
    r9 = t24;

    // 0x1813e74ef: xor r9, r14
    r9 = t25;

    // 0x1813e74f2: imul r9, r11
    r9 = t26;

    // 0x1813e7500: mov r11, rax
    r11 = v6112;

    // 0x1813e7503: xor r11, r10
    r11 = t27;

    // 0x1813e7506: imul r11, r10
    r11 = t28;

    // 0x1813e750a: mov rcx, r11
    rcx = v6184;

    // 0x1813e750d: shr rcx, 0x3c
    rcx = t29;

    // 0x1813e7511: mov r14, r11
    r14 = v6184;

    // 0x1813e7514: shr r14, 0x20
    r14 = t30;

    // 0x1813e7518: shr r14, cl
    r14 = t31;

    // 0x1813e751b: xor r14, r11
    r14 = t32;

    // 0x1813e751e: imul r14, r10
    r14 = t33;

    // 0x1813e7522: xor r14, r9
    r14 = t34;

    // 0x1813e752f: xor r10, r14
    r10 = t35;

    // 0x1813e753c: mov r14, rax
    r14 = v6112;

    // 0x1813e753f: xor r14, r11
    r14 = t36;

    // 0x1813e7542: imul r14, r11
    r14 = t37;

    // 0x1813e7546: mov rcx, r14
    rcx = v6251;

    // 0x1813e7549: shr rcx, 0x3c
    rcx = t38;

    // 0x1813e754d: mov r12, r14
    r12 = v6251;

    // 0x1813e7550: shr r12, 0x20
    r12 = t39;

    // 0x1813e7554: shr r12, cl
    r12 = t40;

    // 0x1813e7557: xor r12, r14
    r12 = t41;

    // 0x1813e755a: imul r12, r11
    r12 = t42;

    // 0x1813e755e: xor r12, r9
    r12 = t43;

    // 0x1813e756b: xor rcx, r12
    rcx = t44;

    // 0x1813e7571: mov r13, qword ptr [rbp - 0x30]
    r13 = v3965;

    // 0x1813e7584: add rdi, rdx
    rdi = v6094;

    // 0x1813e7587: or rcx, r10
    rcx = t45;

    // 0x1813e758a: sete r14b
    r14 = t46;

    // 0x1813e7598: mov r11, rax
    r11 = v6112;

    // 0x1813e759b: xor r11, r10
    r11 = t47;

    // 0x1813e759e: imul r11, r10
    r11 = t48;

    // 0x1813e75a2: mov rcx, r11
    rcx = v6363;

    // 0x1813e75a5: shr rcx, 0x3c
    rcx = t49;

    // 0x1813e75a9: mov r12, r11
    r12 = v6363;

    // 0x1813e75ac: shr r12, 0x20
    r12 = t50;

    // 0x1813e75b0: shr r12, cl
    r12 = t51;

    // 0x1813e75b3: xor r12, r11
    r12 = t52;

    // 0x1813e75b6: imul r12, r10
    r12 = t53;

    // 0x1813e75ba: and r14b, r13b
    r14 = t54;

    // 0x1813e75bd: xor r12, r9
    r12 = t55;

    // 0x1813e75d0: sete r15b
    r15 = t56;

    // 0x1813e75de: xor rax, r11
    rax = t57;

    // 0x1813e75e1: imul rax, r11
    rax = t58;

    // 0x1813e75e5: mov rcx, rax
    rcx = v6445;

    // 0x1813e75e8: shr rcx, 0x3c
    rcx = t59;

    // 0x1813e75ec: mov r12, rax
    r12 = v6445;

    // 0x1813e75ef: shr r12, 0x20
    r12 = t60;

    // 0x1813e75f3: shr r12, cl
    r12 = t61;

    // 0x1813e75fd: xor r12, rax
    r12 = t62;

    // 0x1813e7600: imul r12, r11
    r12 = t63;

    // 0x1813e7604: xor r12, r9
    r12 = t64;

    // 0x1813e760e: sub r12, rbx
    r12 = v6494;

    // 0x1813e7611: sub r12, r8
    r12 = t65;

    // 0x1813e7614: sub r12, rsi
    r12 = v6520;

    // 0x1813e7617: sub r12, rdx
    r12 = v6528;

    // 0x1813e7624: add r14, r12
    r14 = t66;

    // 0x1813e7631: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4015;

    // 0x1813e7638: xor r12, r11
    r12 = v6554;

    // 0x1813e763f: mov rcx, r12
    rcx = v6565;

    // 0x1813e7646: mov rax, r12
    rax = v6565;

    // 0x1813e7650: mov r10, qword ptr [rbp - 0x50]
    r10 = v4361;

    // 0x1813e7666: mov rcx, rax
    rcx = v6614;

    // 0x1813e7669: sub rcx, rbx
    rcx = v6632;

    // 0x1813e766f: sub rcx, rsi
    rcx = v6642;

    // 0x1813e7672: sub rcx, rdx
    rcx = v6650;

    // 0x1813e7680: add rdi, r14
    rdi = v6335;

    // 0x1813e7683: sub rcx, r14
    rcx = v6658;

    // 0x1813e7697: mov rbx, r10
    rbx = v6596;

    // 0x1813e769e: add rax, rdi
    rax = v6681;

    // 0x1813e76af: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2831;

    // 0x1813e76c3: mov rax, qword ptr [rbp - 0x80]
    rax = v2818;

    // 0x1813e76c7: mov r11, qword ptr [rbp - 0x18]
    r11 = v3403;

    // 0x1813e76cb: sub r11, rax
    r11 = t67;

    // 0x1813e76d5: mov rsi, rdx
    rsi = v6745;

    // 0x1813e76de: xor r8, qword ptr [rbp - 0xc8]
    r8 = t68;

    // 0x1813e76e5: mov r10, r8
    r10 = v6799;

    // 0x1813e76e8: shr r10, cl
    r10 = t69;

    // 0x1813e76eb: mov rdx, rax
    rdx = v6764;

    // 0x1813e76ee: add rdx, r11
    rdx = v6815;

    // 0x1813e76fe: mov r9, qword ptr [rbp - 0x58]
    r9 = v2899;

    // 0x1813e7702: mov rcx, r9
    rcx = v6834;

    // 0x1813e7705: sub rcx, rdx
    rcx = t70;

    // 0x1813e7708: add rcx, rax
    rcx = t71;

    // 0x1813e770b: sub r10, rdx
    r10 = t72;

    // 0x1813e770e: imul r10, qword ptr [rbp - 0x40]
    r10 = v6854;

    // 0x1813e7713: add r11, r10
    r11 = v6862;

    // 0x1813e7716: neg r11
    r11 = t73;

    // 0x1813e7719: mov rax, r11
    rax = v6874;

    // 0x1813e7721: sub rcx, r10
    rcx = t74;

    // 0x1813e7724: sub rcx, rax
    rcx = v6888;

    // 0x1813e7731: add rdi, rcx
    rdi = t75;

    // 0x1813e7734: add r10, rdx
    r10 = t76;

    // 0x1813e7737: sub r11, rax
    r11 = v6874;

    // 0x1813e773a: add r10, rax
    r10 = v6914;

    // 0x1813e773d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6318;

    // 0x1813e7745: sub r11, rdi
    r11 = v6922;

    // 0x1813e7748: add r10, rdi
    r10 = v6930;

    // 0x1813e774b: or rbx, r15
    rbx = v6476;

    // 0x1813e7756: add r10, r11
    r10 = v6952;

    // 0x1813e7763: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3741;

    // 0x1813e7767: imul r11, rdi
    r11 = t77;

    // 0x1813e7775: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5140;

    // 0x1813e777c: mov r14, rbx
    r14 = v7000;

    // 0x1813e777f: xor r14, rdx
    r14 = v6998;

    // 0x1813e7786: mov rcx, r14
    rcx = v7011;

    // 0x1813e778d: mov rax, r14
    rax = v7011;

    // 0x1813e77a1: imul r12, rdi
    r12 = t78;

    // 0x1813e77af: xor rbx, r13
    rbx = v7046;

    // 0x1813e77b6: mov rcx, rbx
    rcx = v7055;

    // 0x1813e77bd: mov rdi, rbx
    rdi = v7055;

    // 0x1813e77d5: mov rcx, rdi
    rcx = v7102;

    // 0x1813e77db: mov rbx, rcx
    rbx = v7108;

    // 0x1813e77ec: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3560;

    // 0x1813e77f0: mov r14d, edx
    r14 = t79;

    // 0x1813e77f3: shl r14d, cl
    r14 = t80;

    // 0x1813e77f6: xor r14d, edx
    r14 = t81;

    // 0x1813e77f9: mov rcx, rdx
    rcx = v7152;

    // 0x1813e77fc: add rcx, r12
    rcx = t82;

    // 0x1813e7804: add r11, rcx
    r11 = v6994;

    // 0x1813e7807: sub r12, rcx
    r12 = v7042;

    // 0x1813e782b: mov rdi, rdx
    rdi = v7233;

    // 0x1813e7832: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2831;

    // 0x1813e7842: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2975;

    // 0x1813e7849: lea rbx, [r12 + rdx]
    rbx = t83;

    // 0x1813e784d: and rdx, 0xffffffffffff0000
    rdx = t84;

    // 0x1813e7857: add rcx, rdx
    rcx = t85;

    // 0x1813e785a: add rcx, r12
    rcx = t86;

    // 0x1813e785d: lea r13, [r12 + rdi]
    r13 = t87;

    // 0x1813e7861: add r12, qword ptr [rbp - 0x130]
    r12 = t88;

    // 0x1813e786d: add r11, r13
    r11 = v7187;

    // 0x1813e7870: sub rcx, r13
    rcx = v7292;

    // 0x1813e7873: sub rbx, r13
    rbx = v7273;

    // 0x1813e7876: sub r12, r13
    r12 = v7302;

    // 0x1813e7879: mov r15, qword ptr [rbp - 0x40]
    r15 = v5836;

    // 0x1813e787d: imul rcx, r15
    rcx = v7322;

    // 0x1813e7881: add r11, rcx
    r11 = t89;

    // 0x1813e7884: sub rbx, rcx
    rbx = t90;

    // 0x1813e7887: sub r12, rcx
    r12 = t91;

    // 0x1813e788a: mov rcx, rbx
    rcx = v7360;

    // 0x1813e7892: add r11, rcx
    r11 = v7352;

    // 0x1813e7895: sub r12, rcx
    r12 = v7368;

    // 0x1813e7898: sub rbx, rcx
    rbx = v7360;

    // 0x1813e789f: add r11, r12
    r11 = v7382;

    // 0x1813e78a2: sub rbx, r12
    rbx = v7398;

    // 0x1813e78aa: add rbx, r11
    rbx = v7410;

    // 0x1813e78b5: mov r12d, r14d
    r12 = t81;

    // 0x1813e78b8: shr r12d, cl
    r12 = t92;

    // 0x1813e78bb: xor r12d, r14d
    r12 = t93;

    // 0x1813e78c5: mov r11d, r12d
    r11 = t93;

    // 0x1813e78ca: shl r11d, cl
    r11 = t94;

    // 0x1813e78cd: xor r11d, r12d
    r11 = t95;

    // 0x1813e78de: imul r11d, r14d
    r11 = t96;

    // 0x1813e78e2: mov ecx, r11d
    rcx = t96;

    // 0x1813e78e5: mov r9, qword ptr [rbp - 0x110]
    r9 = v3348;

    // 0x1813e78ef: lea eax, [r11 + r9]
    rax = t96;

    // 0x1813e78f3: mov r13d, eax
    r13 = t96;

    // 0x1813e78f6: sub eax, ecx
    rax = t96;

    // 0x1813e78f8: sub eax, ecx
    rax = t96;

    // 0x1813e7905: and r13d, edx
    r13 = t97;

    // 0x1813e7908: and eax, edx
    rax = t98;

    // 0x1813e790e: shr r11d, 0x1b
    r11 = t99;

    // 0x1813e7918: seta r12b
    r12 = t100;

    // 0x1813e791c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4962;

    // 0x1813e7927: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3014;

    // 0x1813e7932: add r11d, r12d
    r11 = t101;

    // 0x1813e7945: lea edi, [r11 + r9]
    rdi = t101;

    // 0x1813e7949: mov esi, edi
    rsi = t101;

    // 0x1813e794b: sub esi, ecx
    rsi = t101;

    // 0x1813e794d: mov r13, rsi
    r13 = v7682;

    // 0x1813e7950: shl r13, 0x1b
    r13 = t102;

    // 0x1813e7954: or rax, r13
    rax = t103;

    // 0x1813e795c: seta dl
    rdx = t104;

    // 0x1813e7965: sete r13b
    r13 = t105;

    // 0x1813e7969: and r13d, r12d
    r13 = t106;

    // 0x1813e796c: or r13d, edx
    r13 = t107;

    // 0x1813e7973: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2673;

    // 0x1813e797a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6724;

    // 0x1813e7999: sub r13d, esi
    r13 = t107;

    // 0x1813e79a6: and rax, rcx
    rax = t108;

    // 0x1813e79a9: shl r13, 0x36
    r13 = t109;

    // 0x1813e79ad: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2988;

    // 0x1813e79b4: sub rax, rdi
    rax = t110;

    // 0x1813e79b7: add rax, r13
    rax = t111;

    // 0x1813e79ba: and r8, qword ptr [rbp - 0xc0]
    r8 = t112;

    // 0x1813e79c1: mov r14, qword ptr [rbp - 0x20]
    r14 = v5577;

    // 0x1813e79c9: add rdi, rax
    rdi = v7863;

    // 0x1813e79cc: sub r8, rdi
    r8 = t113;

    // 0x1813e79cf: imul r8, r15
    r8 = v7902;

    // 0x1813e79d3: add rax, r8
    rax = v7910;

    // 0x1813e79d6: neg rax
    rax = t114;

    // 0x1813e79d9: mov rcx, rax
    rcx = v7922;

    // 0x1813e79dc: mov r12, qword ptr [rbp - 0x38]
    r12 = v6009;

    // 0x1813e79ee: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2831;

    // 0x1813e79f5: sub rdx, rdi
    rdx = t115;

    // 0x1813e79f8: sub rdx, r8
    rdx = t116;

    // 0x1813e79fb: sub rdx, rcx
    rdx = v7957;

    // 0x1813e7a08: add rsi, rdx
    rsi = t117;

    // 0x1813e7a0b: add r8, rdi
    r8 = t118;

    // 0x1813e7a0e: sub rax, rcx
    rax = v7922;

    // 0x1813e7a11: add r8, rcx
    r8 = v7983;

    // 0x1813e7a14: mov r11, qword ptr [rbp - 0x10]
    r11 = v6318;

    // 0x1813e7a1c: sub rax, rsi
    rax = v7991;

    // 0x1813e7a1f: add r8, rsi
    r8 = v7999;

    // 0x1813e7a22: mov r15, qword ptr [rbp - 0x18]
    r15 = v6960;

    // 0x1813e7a2a: add r8, rax
    r8 = v8021;

    // 0x1813e7a34: mov r13, r9
    r13 = v7770;

    // 0x1813e7a44: mov r9, qword ptr [rbp - 0x140]
    r9 = v3001;

    // 0x1813e7a4b: sub r9, rdx
    r9 = t119;

    // 0x1813e7a58: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4015;

    // 0x1813e7a5f: mov r8, r10
    r8 = v8077;

    // 0x1813e7a62: xor r8, rdi
    r8 = v8075;

    // 0x1813e7a69: mov rcx, r8
    rcx = v8088;

    // 0x1813e7a70: mov rax, r8
    rax = v8088;

    // 0x1813e7a84: add rsi, r9
    rsi = t120;

    // 0x1813e7a98: mov r8, r10
    r8 = v8077;

    // 0x1813e7a9b: xor r8, rdi
    r8 = v8138;

    // 0x1813e7aa2: mov rcx, r8
    rcx = v8149;

    // 0x1813e7aa5: mov r9, r8
    r9 = v8149;

    // 0x1813e7af3: mov r10, qword ptr [rbp - 0xa0]
    r10 = v6476;

    // 0x1813e7afa: or rax, r10
    rax = v8238;

    // 0x1813e7afd: imul rsi, rax
    rsi = v8119;

    // 0x1813e7b01: add rsi, rdx
    rsi = t121;

    // 0x1813e7b04: sub rcx, rsi
    rcx = t122;

    // 0x1813e7b11: add rdx, rcx
    rdx = t123;

    // 0x1813e7b1e: add rcx, rsi
    rcx = t124;

    // 0x1813e7b26: add rcx, rdx
    rcx = v8286;

    // 0x1813e7b3d: xor rcx, qword ptr [rbp - 0xc8]
    rcx = t125;

    // 0x1813e7b47: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3027;

    // 0x1813e7b4e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3014;

    // 0x1813e7b55: sub rdi, rsi
    rdi = t126;

    // 0x1813e7b5e: or rdx, r12
    rdx = v7932;

    // 0x1813e7b61: mov r8, r12
    r8 = v7932;

    // 0x1813e7b68: sub rcx, rsi
    rcx = t127;

    // 0x1813e7b6b: add rsi, rdx
    rsi = v8343;

    // 0x1813e7b6e: sub rcx, rdx
    rcx = v8375;

    // 0x1813e7b71: sub rdi, rdx
    rdi = v8345;

    // 0x1813e7b78: add rsi, rcx
    rsi = v8383;

    // 0x1813e7b7b: sub rdi, rcx
    rdi = v8399;

    // 0x1813e7b82: add rdi, rsi
    rdi = v8411;

    // 0x1813e7b8c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3040;

    // 0x1813e7ba8: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5520;

    // 0x1813e7bb6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5398;

    // 0x1813e7bd1: mov r9, qword ptr [rbp - 0x48]
    r9 = v5191;

    // 0x1813e7bd9: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6038;

    // 0x1813e7be0: sub rdi, r12
    rdi = v8512;

    // 0x1813e7bf0: mov r15, r8
    r15 = v8369;

    // 0x1813e7c0f: add r8, r11
    r8 = v8544;

    // 0x1813e7c16: sub r11, r8
    r11 = v8540;

    // 0x1813e7c23: add rbx, r11
    rbx = v8566;

    // 0x1813e7c26: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5836;

    // 0x1813e7c2a: imul rbx, rdx
    rbx = v8568;

    // 0x1813e7c42: or r15, rdx
    r15 = v8576;

    // 0x1813e7c45: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6318;

    // 0x1813e7c49: or rdi, r10
    rdi = v8245;

    // 0x1813e7c4c: or rdi, r15
    rdi = v8604;

    // 0x1813e7c52: mov r10, qword ptr [rbp - 0x50]
    r10 = v6596;

    // 0x1813e7c56: or rdi, r10
    rdi = v8627;

    // 0x1813e7c59: imul rdi, r13
    rdi = v8470;

    // 0x1813e7c61: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x1813e7c80: or rax, r10
    rax = v8247;

    // 0x1813e7c83: imul rax, rcx
    rax = v8670;

    // 0x1813e7c87: add rax, qword ptr [rbp - 0x118]
    rax = t128;

    // 0x1813e7c95: mov r10, rdx
    r10 = v8655;

    // 0x1813e7ca6: mov r13, qword ptr [rbp - 0x90]
    r13 = v3079;

    // 0x1813e7cbb: add rax, rcx
    rax = v8712;

    // 0x1813e7cbe: mov rdx, rcx
    rdx = v8723;

    // 0x1813e7ccb: lea rdi, [rdx + rcx]
    rdi = v8737;

    // 0x1813e7cd3: sub rax, rdi
    rax = v8727;

    // 0x1813e7cec: sub rcx, rdx
    rcx = v8737;

    // 0x1813e7cef: add rdx, r13
    rdx = v8719;

    // 0x1813e7cf2: mov rax, qword ptr [rbp - 0x128]
    rax = v4933;

    // 0x1813e7cf9: sub rax, rdx
    rax = v8785;

    // 0x1813e7cfc: imul r15, rcx
    r15 = v8769;

    // 0x1813e7d03: mov rdx, rax
    rdx = v8799;

    // 0x1813e7d13: add rdi, r13
    rdi = v8719;

    // 0x1813e7d16: add rdi, r9
    rdi = v8763;

    // 0x1813e7d1c: add rdi, r15
    rdi = v8795;

    // 0x1813e7d1f: mov r9, qword ptr [rbp - 0x10]
    r9 = v6318;

    // 0x1813e7d27: sub rcx, rax
    rcx = v8835;

    // 0x1813e7d2a: add rdi, rax
    rdi = v8843;

    // 0x1813e7d3a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6960;

    // 0x1813e7d42: add rax, rcx
    rax = v8885;

    // 0x1813e7d4c: add rsi, r12
    rsi = v8508;

    // 0x1813e7d4f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6494;

    // 0x1813e7d56: sub rcx, rsi
    rcx = v8916;

    // 0x1813e7d63: add rax, rcx
    rax = t129;

    // 0x1813e7d6e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6614;

    // 0x1813e7d72: sub rcx, rsi
    rcx = v8940;

    // 0x1813e7d75: sub rcx, rax
    rcx = v8942;

    // 0x1813e7d78: mov rdx, rcx
    rdx = v8950;

    // 0x1813e7d8d: add rsi, qword ptr [rbp - 0xd0]
    rsi = v2792;

    // 0x1813e7d94: add rsi, rax
    rsi = v8974;

    // 0x1813e7da4: add rax, rcx
    rax = v8992;

    // 0x1813e7db8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5191;

    // 0x1813e7dc0: add rcx, qword ptr [rbp - 0x158]
    rcx = v2942;

    // 0x1813e7dc7: sub r11, r14
    r11 = v8582;

    // 0x1813e7ddb: sub r11, rdx
    r11 = v9035;

    // 0x1813e7de5: add r8, rcx
    r8 = v9027;

    // 0x1813e7deb: add r8, r14
    r8 = v9085;

    // 0x1813e7dee: add r8, rdx
    r8 = v9093;

    // 0x1813e7df1: add r8, r11
    r8 = v9101;

    // 0x1813e7e05: mov r12, r10
    r12 = v8708;

    // 0x1813e7e0f: pop rbp
    rbp = v2057;

    // 0x1803968f5: mov rsp, r12
    rsp = v9135;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6982;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7430;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8035;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8298;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8431;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8647;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8689;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8889;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180015ba4: mov rdi, r8
    rdi = v9169;

    // 0x180015ba7: mov r10d, ecx
    r10 = t130;

    // 0x180015bb4: shl rdi, 0x1b
    rdi = t131;

    // 0x180015bb8: or rdi, rdx
    rdi = t132;

    // 0x180015bc5: mov r8, rdi
    r8 = v9359;

    // 0x180015bc8: imul r8, rdx
    r8 = t133;

    // 0x180015bcc: mov r13, r8
    r13 = v9370;

    // 0x180015bcf: shr r13, 0x20
    r13 = t134;

    // 0x180015bd3: mov rcx, r8
    rcx = v9370;

    // 0x180015bd6: shr rcx, 0x3c
    rcx = t135;

    // 0x180015bda: shr r13, cl
    r13 = t136;

    // 0x180015be7: xor r13, r8
    r13 = t137;

    // 0x180015bea: imul r13, rdx
    r13 = t138;

    // 0x180015bee: xor r13, rdi
    r13 = t139;

    // 0x180015bf1: mov rbx, qword ptr [r9 + 0x10]
    rbx = 0x0;

    // 0x180015bf5: mov rbp, qword ptr [r9 + 0x18]
    rbp = 0x0;

    // 0x180015c03: imul rcx, r13
    rcx = t140;

    // 0x180015c11: xor r15, rcx
    r15 = t141;

    // 0x180015c14: lea rcx, [rbx + r15]
    rcx = v9431;

    // 0x180015c46: imul r12, r13
    r12 = t142;

    // 0x180015c4a: xor r12, rax
    r12 = t143;

    // 0x180015c52: mov rax, rcx
    rax = v9438;

    // 0x180015c55: or rax, r12
    rax = t144;

    // 0x180015c62: imul rcx, r13
    rcx = t145;

    // 0x180015c70: xor r14, rcx
    r14 = t146;

    // 0x180015c9f: lea rdx, [r14 + r15]
    rdx = t147;

    // 0x180015ca3: mov ecx, r15d
    rcx = t148;

    // 0x180015ca6: shl rdx, cl
    rdx = t149;

    // 0x180015cb3: imul rax, r13
    rax = t150;

    // 0x180015cc1: xor rcx, rdi
    rcx = t151;

    // 0x180015cc4: xor rcx, rax
    rcx = t152;

    // 0x180015cd1: imul rax, r13
    rax = t153;

    // 0x180015cdc: sub r8, rax
    r8 = t154;

    // 0x180015cdf: call r8
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee7f = t162;
    *(uint8_t*)0x7fff001fee7e = t163;
    *(uint8_t*)0x7fff001fee7d = t164;
    *(uint8_t*)0x7fff001fee7c = t165;
    *(uint8_t*)0x7fff001fee7b = t166;
    *(uint8_t*)0x7fff001fee7a = t167;
    *(uint8_t*)0x7fff001fee79 = t168;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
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
    *(uint8_t*)0x7fff001feebf = t176;
    *(uint8_t*)0x7fff001feebe = t177;
    *(uint8_t*)0x7fff001feebd = t178;
    *(uint8_t*)0x7fff001feebc = t179;
    *(uint8_t*)0x7fff001feebb = t180;
    *(uint8_t*)0x7fff001feeba = t181;
    *(uint8_t*)0x7fff001feeb9 = t182;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t183;
    *(uint8_t*)0x7fff001feec6 = t184;
    *(uint8_t*)0x7fff001feec5 = t185;
    *(uint8_t*)0x7fff001feec4 = t186;
    *(uint8_t*)0x7fff001feec3 = t187;
    *(uint8_t*)0x7fff001feec2 = t188;
    *(uint8_t*)0x7fff001feec1 = t189;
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
    *(uint8_t*)0x7fff001feee7 = t190;
    *(uint8_t*)0x7fff001feee6 = t191;
    *(uint8_t*)0x7fff001feee5 = t192;
    *(uint8_t*)0x7fff001feee4 = t193;
    *(uint8_t*)0x7fff001feee3 = t194;
    *(uint8_t*)0x7fff001feee2 = t195;
    *(uint8_t*)0x7fff001feee1 = t196;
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
    *(uint8_t*)0x7fff001feeff = t197;
    *(uint8_t*)0x7fff001feefe = t198;
    *(uint8_t*)0x7fff001feefd = t199;
    *(uint8_t*)0x7fff001feefc = t200;
    *(uint8_t*)0x7fff001feefb = t201;
    *(uint8_t*)0x7fff001feefa = t202;
    *(uint8_t*)0x7fff001feef9 = t203;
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
    *(uint8_t*)0x7fff001fef0f = t204;
    *(uint8_t*)0x7fff001fef0e = t205;
    *(uint8_t*)0x7fff001fef0d = t206;
    *(uint8_t*)0x7fff001fef0c = t207;
    *(uint8_t*)0x7fff001fef0b = t208;
    *(uint8_t*)0x7fff001fef0a = t209;
    *(uint8_t*)0x7fff001fef09 = t210;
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
    *(uint8_t*)0x7fff001fef37 = t211;
    *(uint8_t*)0x7fff001fef36 = t212;
    *(uint8_t*)0x7fff001fef35 = t213;
    *(uint8_t*)0x7fff001fef34 = t214;
    *(uint8_t*)0x7fff001fef33 = t215;
    *(uint8_t*)0x7fff001fef32 = t216;
    *(uint8_t*)0x7fff001fef31 = t217;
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
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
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
    *(uint8_t*)0x7fff001fef7f = t225;
    *(uint8_t*)0x7fff001fef7e = t226;
    *(uint8_t*)0x7fff001fef7d = t227;
    *(uint8_t*)0x7fff001fef7c = t228;
    *(uint8_t*)0x7fff001fef7b = t229;
    *(uint8_t*)0x7fff001fef7a = t230;
    *(uint8_t*)0x7fff001fef79 = t231;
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
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t232;
    *(uint8_t*)0x7fff001fefbe = t233;
    *(uint8_t*)0x7fff001fefbd = t234;
    *(uint8_t*)0x7fff001fefbc = t235;
    *(uint8_t*)0x7fff001fefbb = t236;
    *(uint8_t*)0x7fff001fefba = t237;
    *(uint8_t*)0x7fff001fefb9 = t238;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a992b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18003118e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18003119f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813e6a07: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813e6a16: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x9e;
    *(uint8_t*)0x7fff001fed66 = 0xc3;
    *(uint8_t*)0x7fff001fed65 = 0x6f;
    *(uint8_t*)0x7fff001fed64 = 0x5a;
    *(uint8_t*)0x7fff001fed63 = 0x6e;
    *(uint8_t*)0x7fff001fed62 = 0xe3;
    *(uint8_t*)0x7fff001fed61 = 0x6a;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1813e6a22: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t239;
    *(uint8_t*)0x7fff001fed06 = t240;
    *(uint8_t*)0x7fff001fed05 = t241;
    *(uint8_t*)0x7fff001fed04 = t242;
    *(uint8_t*)0x7fff001fed03 = t243;
    *(uint8_t*)0x7fff001fed02 = t244;
    *(uint8_t*)0x7fff001fed01 = t245;
    *(uint64_t*)0x7fff001fed00 = v2805;

    // 0x1813e6a2e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t246;
    *(uint8_t*)0x7fff001fedb6 = t247;
    *(uint8_t*)0x7fff001fedb5 = t248;
    *(uint8_t*)0x7fff001fedb4 = t249;
    *(uint8_t*)0x7fff001fedb3 = t250;
    *(uint8_t*)0x7fff001fedb2 = t251;
    *(uint8_t*)0x7fff001fedb1 = t252;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x1813e6a3a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xe3;
    *(uint8_t*)0x7fff001fee0e = 0x71;
    *(uint8_t*)0x7fff001fee0d = 0x19;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0xa2;
    *(uint8_t*)0x7fff001fee0a = 0xc1;
    *(uint8_t*)0x7fff001fee09 = 0x75;
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x1813e6a55: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1be30bb145545313;

    // 0x1813e6a58: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1813e6a68: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1be30bb145545314;

    // 0x1813e6a72: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2884;

    // 0x1813e6a7e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2899;

    // 0x1813e6aa1: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v2942;

    // 0x1813e6ab7: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t253;
    *(uint8_t*)0x7fff001fed86 = t254;
    *(uint8_t*)0x7fff001fed85 = t255;
    *(uint8_t*)0x7fff001fed84 = t256;
    *(uint8_t*)0x7fff001fed83 = t257;
    *(uint8_t*)0x7fff001fed82 = t258;
    *(uint8_t*)0x7fff001fed81 = t259;
    *(uint64_t*)0x7fff001fed80 = v2975;

    // 0x1813e6ac6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t260;
    *(uint8_t*)0x7fff001fecfe = t261;
    *(uint8_t*)0x7fff001fecfd = t262;
    *(uint8_t*)0x7fff001fecfc = t263;
    *(uint8_t*)0x7fff001fecfb = t264;
    *(uint8_t*)0x7fff001fecfa = t265;
    *(uint8_t*)0x7fff001fecf9 = t266;
    *(uint64_t*)0x7fff001fecf8 = v2988;

    // 0x1813e6ad5: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t267;
    *(uint8_t*)0x7fff001fecf6 = t268;
    *(uint8_t*)0x7fff001fecf5 = t269;
    *(uint8_t*)0x7fff001fecf4 = t270;
    *(uint8_t*)0x7fff001fecf3 = t271;
    *(uint8_t*)0x7fff001fecf2 = t272;
    *(uint8_t*)0x7fff001fecf1 = t273;
    *(uint64_t*)0x7fff001fecf0 = v3001;

    // 0x1813e6ae4: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t274;
    *(uint8_t*)0x7fff001fedae = t275;
    *(uint8_t*)0x7fff001fedad = t276;
    *(uint8_t*)0x7fff001fedac = t277;
    *(uint8_t*)0x7fff001fedab = t278;
    *(uint8_t*)0x7fff001fedaa = t279;
    *(uint8_t*)0x7fff001feda9 = t280;
    *(uint64_t*)0x7fff001feda8 = v3014;

    // 0x1813e6af3: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t281;
    *(uint8_t*)0x7fff001fecee = t282;
    *(uint8_t*)0x7fff001feced = t283;
    *(uint8_t*)0x7fff001fecec = t284;
    *(uint8_t*)0x7fff001feceb = t285;
    *(uint8_t*)0x7fff001fecea = t286;
    *(uint8_t*)0x7fff001fece9 = t287;
    *(uint64_t*)0x7fff001fece8 = v3027;

    // 0x1813e6b02: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3040;

    // 0x1813e6b11: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t288;
    *(uint8_t*)0x7fff001fed6e = t289;
    *(uint8_t*)0x7fff001fed6d = t290;
    *(uint8_t*)0x7fff001fed6c = t291;
    *(uint8_t*)0x7fff001fed6b = t292;
    *(uint8_t*)0x7fff001fed6a = t293;
    *(uint8_t*)0x7fff001fed69 = t294;
    *(uint64_t*)0x7fff001fed68 = v3053;

    // 0x1813e6b20: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t295;
    *(uint8_t*)0x7fff001fed76 = t296;
    *(uint8_t*)0x7fff001fed75 = t297;
    *(uint8_t*)0x7fff001fed74 = t298;
    *(uint8_t*)0x7fff001fed73 = t299;
    *(uint8_t*)0x7fff001fed72 = t300;
    *(uint8_t*)0x7fff001fed71 = t301;
    *(uint64_t*)0x7fff001fed70 = v3066;

    // 0x1813e6b2f: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3079;

    // 0x1813e6b8f: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6b9d: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1813e6bc2: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6bcb: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6c54: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3403;

    // 0x1813e6c5e: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6c81: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6c89: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6ca9: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t302;
    *(uint8_t*)0x7fff001fedbe = t303;
    *(uint8_t*)0x7fff001fedbd = t304;
    *(uint8_t*)0x7fff001fedbc = t305;
    *(uint8_t*)0x7fff001fedbb = t306;
    *(uint8_t*)0x7fff001fedba = t307;
    *(uint8_t*)0x7fff001fedb9 = t308;
    *(uint64_t*)0x7fff001fedb8 = v3560;

    // 0x1813e6cb6: mov edx, edi
    *(bytes<0>*)<sym> = t309;

    // 0x1813e6cb8: shl edx, cl
    *(bytes<0>*)<sym> = t310;

    // 0x1813e6cba: xor edx, edi
    *(bytes<0>*)<sym> = t311;

    // 0x1813e6cc7: shr edi, cl
    *(bytes<0>*)<sym> = t312;

    // 0x1813e6ccb: xor edi, edx
    *(bytes<0>*)<sym> = t313;

    // 0x1813e6cea: shl r8d, cl
    *(bytes<0>*)<sym> = t314;

    // 0x1813e6cf0: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3697;

    // 0x1813e6cf4: xor r8d, edi
    *(bytes<0>*)<sym> = t315;

    // 0x1813e6d04: imul r8d, eax
    *(bytes<0>*)<sym> = t316;

    // 0x1813e6d12: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3348;

    // 0x1813e6d27: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t317;
    *(uint8_t*)0x7fff001fedc6 = t318;
    *(uint8_t*)0x7fff001fedc5 = t319;
    *(uint8_t*)0x7fff001fedc4 = t320;
    *(uint8_t*)0x7fff001fedc3 = t321;
    *(uint8_t*)0x7fff001fedc2 = t322;
    *(uint8_t*)0x7fff001fedc1 = t323;
    *(uint64_t*)0x7fff001fedc0 = v3741;

    // 0x1813e6d2b: and edi, edx
    *(bytes<0>*)<sym> = t324;

    // 0x1813e6d2d: and esi, edx
    *(bytes<0>*)<sym> = t324;

    // 0x1813e6d2f: and eax, edx
    *(bytes<0>*)<sym> = t324;

    // 0x1813e6d3f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3836;

    // 0x1813e6d4c: shr r15d, 0x13
    *(bytes<0>*)<sym> = t325;

    // 0x1813e6d53: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6d59: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6d5f: sub r15d, ecx
    *(bytes<0>*)<sym> = t326;

    // 0x1813e6d62: shl r15d, 0x13
    *(bytes<0>*)<sym> = t327;

    // 0x1813e6d66: or r15d, eax
    *(bytes<0>*)<sym> = t328;

    // 0x1813e6d73: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfa9dd7d9fec0fba1;

    // 0x1813e6d76: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1813e6d86: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfa9dd7d9fec0fba2;

    // 0x1813e6d8c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3965;

    // 0x1813e6e3c: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4015;

    // 0x1813e6e65: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4070;

    // 0x1813e6eb8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6f3f: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4449;

    // 0x1813e6f77: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4361;

    // 0x1813e6fe2: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4644;

    // 0x1813e70a9: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x30;
    *(uint8_t*)0x7fff001fed16 = 0x6a;
    *(uint8_t*)0x7fff001fed15 = 0xb9;
    *(uint8_t*)0x7fff001fed14 = 0x5c;
    *(uint8_t*)0x7fff001fed13 = 0x74;
    *(uint8_t*)0x7fff001fed12 = 0xb6;
    *(uint8_t*)0x7fff001fed11 = 0x79;
    *(uint64_t*)0x7fff001fed10 = v4856;

    // 0x1813e70c7: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t329;
    *(uint8_t*)0x7fff001fed1e = t330;
    *(uint8_t*)0x7fff001fed1d = t331;
    *(uint8_t*)0x7fff001fed1c = t332;
    *(uint8_t*)0x7fff001fed1b = t333;
    *(uint8_t*)0x7fff001fed1a = t334;
    *(uint8_t*)0x7fff001fed19 = t335;
    *(uint64_t*)0x7fff001fed18 = v4884;

    // 0x1813e70d6: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v4909;

    // 0x1813e70eb: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x61;
    *(uint8_t*)0x7fff001fed0e = 0x3b;
    *(uint8_t*)0x7fff001fed0d = 0x87;
    *(uint8_t*)0x7fff001fed0c = 0x75;
    *(uint8_t*)0x7fff001fed0b = 0xeb;
    *(uint8_t*)0x7fff001fed0a = 0xf4;
    *(uint8_t*)0x7fff001fed09 = 0xef;
    *(uint64_t*)0x7fff001fed08 = v4933;

    // 0x1813e7103: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4962;

    // 0x1813e7114: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0xc5;
    *(uint8_t*)0x7fff001fed9e = 0xd0;
    *(uint8_t*)0x7fff001fed9d = 0xa;
    *(uint8_t*)0x7fff001fed9c = 0xd1;
    *(uint8_t*)0x7fff001fed9b = 0x51;
    *(uint8_t*)0x7fff001fed9a = 0x9;
    *(uint8_t*)0x7fff001fed99 = 0xf2;
    *(uint64_t*)0x7fff001fed98 = v4979;

    // 0x1813e715e: mov dword ptr [rdi + rcx], r15d
    *(uint8_t*)0x7fff001fedd3 = t336;
    *(uint8_t*)0x7fff001fedd2 = t337;
    *(uint8_t*)0x7fff001fedd1 = t338;
    *(uint32_t*)0x7fff001fedd0 = v3926;

    // 0x1813e7178: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf10233fcc8c8939a;

    // 0x1813e717f: mov qword ptr [r14 + r11], rdx
    *(uint8_t*)0x7fff001fedd7 = t339;
    *(uint8_t*)0x7fff001fedd6 = t340;
    *(uint8_t*)0x7fff001fedd5 = t341;
    *(uint8_t*)0x7fff001fedd4 = t342;
    *(uint8_t*)0x7fff001fedd3 = t343;
    *(uint8_t*)0x7fff001fedd2 = t344;
    *(uint8_t*)0x7fff001fedd1 = t345;
    *(uint64_t*)0x7fff001fedd0 = v4892;

    // 0x1813e71ce: mov qword ptr [r10 + r11], rcx
    *(uint64_t*)0x7fff001fedd0 = v5178;

    // 0x1813e71d5: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5191;

    // 0x1813e7225: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5298;

    // 0x1813e7255: mov qword ptr [rcx + r11], r13
    *(uint64_t*)0x7fff001fedd0 = v4954;

    // 0x1813e7275: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5398;

    // 0x1813e7291: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5140;

    // 0x1813e72c8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x61df949105d6bff8;

    // 0x1813e72cf: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5520;

    // 0x1813e7305: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5577;

    // 0x1813e73de: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5836;

    // 0x1813e743d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9950dbb7b664bb89;

    // 0x1813e7472: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6009;

    // 0x1813e7480: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x6a;
    *(uint8_t*)0x7fff001fed46 = 0x61;
    *(uint8_t*)0x7fff001fed45 = 0x1;
    *(uint8_t*)0x7fff001fed44 = 0xf;
    *(uint8_t*)0x7fff001fed43 = 0xc6;
    *(uint8_t*)0x7fff001fed42 = 0xe3;
    *(uint8_t*)0x7fff001fed41 = 0xbe;
    *(uint64_t*)0x7fff001fed40 = v6038;

    // 0x1813e757c: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6318;

    // 0x1813e75cd: cmp r12, rcx
    *(bytes<0>*)<sym> = t346;

    // 0x1813e7607: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t347;
    *(uint8_t*)0x7fff001fed4e = t348;
    *(uint8_t*)0x7fff001fed4d = t349;
    *(uint8_t*)0x7fff001fed4c = t350;
    *(uint8_t*)0x7fff001fed4b = t351;
    *(uint8_t*)0x7fff001fed4a = t352;
    *(uint8_t*)0x7fff001fed49 = t353;
    *(uint64_t*)0x7fff001fed48 = v6494;

    // 0x1813e7662: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x93;
    *(uint8_t*)0x7fff001fedce = 0x75;
    *(uint8_t*)0x7fff001fedcd = 0x80;
    *(uint8_t*)0x7fff001fedcc = 0x74;
    *(uint8_t*)0x7fff001fedcb = 0x52;
    *(uint8_t*)0x7fff001fedca = 0x66;
    *(uint8_t*)0x7fff001fedc9 = 0x91;
    *(uint64_t*)0x7fff001fedc8 = v6614;

    // 0x1813e7675: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6476;

    // 0x1813e769a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6596;

    // 0x1813e76a1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x7d;
    *(uint8_t*)0x7fff001fee06 = 0xa3;
    *(uint8_t*)0x7fff001fee05 = 0xc7;
    *(uint8_t*)0x7fff001fee04 = 0xe8;
    *(uint8_t*)0x7fff001fee03 = 0x1c;
    *(uint8_t*)0x7fff001fee02 = 0x8d;
    *(uint8_t*)0x7fff001fee01 = 0xa5;
    *(uint64_t*)0x7fff001fee00 = v6724;

    // 0x1813e774e: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6960;

    // 0x1813e77de: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xcd;
    *(uint8_t*)0x7fff001fedb6 = 0x51;
    *(uint8_t*)0x7fff001fedb5 = 0xf4;
    *(uint8_t*)0x7fff001fedb4 = 0xd9;
    *(uint8_t*)0x7fff001fedb3 = 0xc4;
    *(uint8_t*)0x7fff001fedb2 = 0x5f;
    *(uint8_t*)0x7fff001fedb1 = 0xc9;
    *(uint64_t*)0x7fff001fedb0 = v7108;

    // 0x1813e77f0: mov r14d, edx
    *(bytes<0>*)<sym> = t354;

    // 0x1813e77f3: shl r14d, cl
    *(bytes<0>*)<sym> = t355;

    // 0x1813e77f6: xor r14d, edx
    *(bytes<0>*)<sym> = t356;

    // 0x1813e7817: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x50;
    *(uint8_t*)0x7fff001fedc6 = 0x89;
    *(uint8_t*)0x7fff001fedc5 = 0xbc;
    *(uint8_t*)0x7fff001fedc4 = 0xfd;
    *(uint8_t*)0x7fff001fedc3 = 0x39;
    *(uint8_t*)0x7fff001fedc2 = 0x46;
    *(uint8_t*)0x7fff001fedc1 = 0x81;
    *(uint64_t*)0x7fff001fedc0 = v7205;

    // 0x1813e782e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x95;
    *(uint8_t*)0x7fff001fedbe = 0xf5;
    *(uint8_t*)0x7fff001fedbd = 0xaa;
    *(uint8_t*)0x7fff001fedbc = 0x16;
    *(uint8_t*)0x7fff001fedbb = 0x4b;
    *(uint8_t*)0x7fff001fedba = 0xd1;
    *(uint8_t*)0x7fff001fedb9 = 0x31;
    *(uint64_t*)0x7fff001fedb8 = v7233;

    // 0x1813e78b8: shr r12d, cl
    *(bytes<0>*)<sym> = t357;

    // 0x1813e78bb: xor r12d, r14d
    *(bytes<0>*)<sym> = t358;

    // 0x1813e78ca: shl r11d, cl
    *(bytes<0>*)<sym> = t359;

    // 0x1813e78cd: xor r11d, r12d
    *(bytes<0>*)<sym> = t360;

    // 0x1813e78de: imul r11d, r14d
    *(bytes<0>*)<sym> = t361;

    // 0x1813e7905: and r13d, edx
    *(bytes<0>*)<sym> = t362;

    // 0x1813e7908: and eax, edx
    *(bytes<0>*)<sym> = t362;

    // 0x1813e790e: shr r11d, 0x1b
    *(bytes<0>*)<sym> = t363;

    // 0x1813e7915: cmp r14d, r13d
    *(bytes<0>*)<sym> = t364;

    // 0x1813e792e: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001fedd7 = t365;
    *(uint8_t*)0x7fff001fedd6 = t366;
    *(uint8_t*)0x7fff001fedd5 = t367;
    *(uint8_t*)0x7fff001fedd4 = t368;
    *(uint8_t*)0x7fff001fedd3 = t369;
    *(uint8_t*)0x7fff001fedd2 = t370;
    *(uint8_t*)0x7fff001fedd1 = t371;
    *(uint64_t*)0x7fff001fedd0 = v7624;

    // 0x1813e7932: add r11d, r12d
    *(bytes<0>*)<sym> = t372;

    // 0x1813e793b: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e7959: cmp r9d, edi
    *(bytes<0>*)<sym> = t373;

    // 0x1813e7962: test r11d, r11d
    *(bytes<0>*)<sym> = v7637;

    // 0x1813e7969: and r13d, r12d
    *(bytes<0>*)<sym> = t374;

    // 0x1813e796c: or r13d, edx
    *(bytes<0>*)<sym> = t375;

    // 0x1813e7971: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e797e: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = 0x7d;
    *(uint8_t*)0x7fff001fee46 = 0xa3;
    *(uint8_t*)0x7fff001fee45 = 0xc7;
    *(uint8_t*)0x7fff001fee44 = 0xe8;
    *(uint8_t*)0x7fff001fee43 = 0x1c;
    *(uint8_t*)0x7fff001fee42 = 0x8d;
    *(uint8_t*)0x7fff001fee41 = 0xa5;
    *(uint64_t*)0x7fff001fee40 = v7772;

    // 0x1813e7981: mov qword ptr [r9 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t376;
    *(uint8_t*)0x7fff001fee7e = t377;
    *(uint8_t*)0x7fff001fee7d = t378;
    *(uint8_t*)0x7fff001fee7c = t379;
    *(uint8_t*)0x7fff001fee7b = t380;
    *(uint8_t*)0x7fff001fee7a = t381;
    *(uint8_t*)0x7fff001fee79 = t382;
    *(uint64_t*)0x7fff001fee78 = v6982;

    // 0x1813e7985: mov qword ptr [r9 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t383;
    *(uint8_t*)0x7fff001feebe = t384;
    *(uint8_t*)0x7fff001feebd = t385;
    *(uint8_t*)0x7fff001feebc = t386;
    *(uint8_t*)0x7fff001feebb = t387;
    *(uint8_t*)0x7fff001feeba = t388;
    *(uint8_t*)0x7fff001feeb9 = t389;
    *(uint64_t*)0x7fff001feeb8 = v7430;

    // 0x1813e798e: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e7a2d: mov qword ptr [r9 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t390;
    *(uint8_t*)0x7fff001feec6 = t391;
    *(uint8_t*)0x7fff001feec5 = t392;
    *(uint8_t*)0x7fff001feec4 = t393;
    *(uint8_t*)0x7fff001feec3 = t394;
    *(uint8_t*)0x7fff001feec2 = t395;
    *(uint8_t*)0x7fff001feec1 = t396;
    *(uint64_t*)0x7fff001feec0 = v8035;

    // 0x1813e7b29: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t397;
    *(uint8_t*)0x7fff001feee6 = t398;
    *(uint8_t*)0x7fff001feee5 = t399;
    *(uint8_t*)0x7fff001feee4 = t400;
    *(uint8_t*)0x7fff001feee3 = t401;
    *(uint8_t*)0x7fff001feee2 = t402;
    *(uint8_t*)0x7fff001feee1 = t403;
    *(uint64_t*)0x7fff001feee0 = v8298;

    // 0x1813e7b85: mov qword ptr [r13 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t404;
    *(uint8_t*)0x7fff001fef0e = t405;
    *(uint8_t*)0x7fff001fef0d = t406;
    *(uint8_t*)0x7fff001fef0c = t407;
    *(uint8_t*)0x7fff001fef0b = t408;
    *(uint8_t*)0x7fff001fef0a = t409;
    *(uint8_t*)0x7fff001fef09 = t410;
    *(uint64_t*)0x7fff001fef08 = v8431;

    // 0x1813e7c68: mov qword ptr [rdx + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8647;

    // 0x1813e7c8e: mov qword ptr [rdx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t411;
    *(uint8_t*)0x7fff001fef7e = t412;
    *(uint8_t*)0x7fff001fef7d = t413;
    *(uint8_t*)0x7fff001fef7c = t414;
    *(uint8_t*)0x7fff001fef7b = t415;
    *(uint8_t*)0x7fff001fef7a = t416;
    *(uint8_t*)0x7fff001fef79 = t417;
    *(uint64_t*)0x7fff001fef78 = v8689;

    // 0x1813e7d45: mov qword ptr [r10 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8889;

    // 0x1813e7da7: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9000;

    // 0x1803968f8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1803968fd;

    // 0x180396905: call 0x180015b94
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x18039690a;

    // 0x180015b94: push r15
    *(uint8_t*)0x7fff001feff7 = t418;
    *(uint8_t*)0x7fff001feff6 = t419;
    *(uint8_t*)0x7fff001feff5 = t420;
    *(uint8_t*)0x7fff001feff4 = t421;
    *(uint8_t*)0x7fff001feff3 = t422;
    *(uint8_t*)0x7fff001feff2 = t423;
    *(uint8_t*)0x7fff001feff1 = t424;
    *(uint64_t*)0x7fff001feff0 = v9185;

    // 0x180015b96: push r14
    *(uint8_t*)0x7fff001fefef = t425;
    *(uint8_t*)0x7fff001fefee = t426;
    *(uint8_t*)0x7fff001fefed = t427;
    *(uint8_t*)0x7fff001fefec = t428;
    *(uint8_t*)0x7fff001fefeb = t429;
    *(uint8_t*)0x7fff001fefea = t430;
    *(uint8_t*)0x7fff001fefe9 = t431;
    *(uint64_t*)0x7fff001fefe8 = v9189;

    // 0x180015b98: push r13
    *(uint8_t*)0x7fff001fefe7 = t432;
    *(uint8_t*)0x7fff001fefe6 = t433;
    *(uint8_t*)0x7fff001fefe5 = t434;
    *(uint8_t*)0x7fff001fefe4 = t435;
    *(uint8_t*)0x7fff001fefe3 = t436;
    *(uint8_t*)0x7fff001fefe2 = t437;
    *(uint8_t*)0x7fff001fefe1 = t438;
    *(uint64_t*)0x7fff001fefe0 = v9209;

    // 0x180015b9a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9199;

    // 0x180015b9c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t439;
    *(uint8_t*)0x7fff001fefd6 = t440;
    *(uint8_t*)0x7fff001fefd5 = t441;
    *(uint8_t*)0x7fff001fefd4 = t442;
    *(uint8_t*)0x7fff001fefd3 = t443;
    *(uint8_t*)0x7fff001fefd2 = t444;
    *(uint8_t*)0x7fff001fefd1 = t445;
    *(uint64_t*)0x7fff001fefd0 = v9205;

    // 0x180015b9d: push rdi
    *(uint8_t*)0x7fff001fefcf = t446;
    *(uint8_t*)0x7fff001fefce = t447;
    *(uint8_t*)0x7fff001fefcd = t448;
    *(uint8_t*)0x7fff001fefcc = t449;
    *(uint8_t*)0x7fff001fefcb = t450;
    *(uint8_t*)0x7fff001fefca = t451;
    *(uint8_t*)0x7fff001fefc9 = t452;
    *(uint64_t*)0x7fff001fefc8 = v9163;

    // 0x180015b9e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t453;
    *(uint8_t*)0x7fff001fefc6 = t454;
    *(uint8_t*)0x7fff001fefc5 = t455;
    *(uint8_t*)0x7fff001fefc4 = t456;
    *(uint8_t*)0x7fff001fefc3 = t457;
    *(uint8_t*)0x7fff001fefc2 = t458;
    *(uint8_t*)0x7fff001fefc1 = t459;
    *(uint64_t*)0x7fff001fefc0 = v9219;

    // 0x180015b9f: push rbx
    *(uint8_t*)0x7fff001fefbf = t460;
    *(uint8_t*)0x7fff001fefbe = t461;
    *(uint8_t*)0x7fff001fefbd = t462;
    *(uint8_t*)0x7fff001fefbc = t463;
    *(uint8_t*)0x7fff001fefbb = t464;
    *(uint8_t*)0x7fff001fefba = t465;
    *(uint8_t*)0x7fff001fefb9 = t466;
    *(uint64_t*)0x7fff001fefb8 = v9197;

    // 0x180015ba7: mov r10d, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x180015c18: cmp rbx, rbp
    *(bytes<0>*)<sym> = v9419;

    // 0x180015c41: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fefb7 = t468;
    *(uint8_t*)0x7fff001fefb6 = t469;
    *(uint8_t*)0x7fff001fefb5 = t470;
    *(uint8_t*)0x7fff001fefb4 = t471;
    *(uint8_t*)0x7fff001fefb3 = t472;
    *(uint8_t*)0x7fff001fefb2 = t473;
    *(uint8_t*)0x7fff001fefb1 = t474;
    *(uint64_t*)0x7fff001fefb0 = v9191;

    // 0x180015c4d: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fefaf = t475;
    *(uint8_t*)0x7fff001fefae = t476;
    *(uint8_t*)0x7fff001fefad = t477;
    *(uint8_t*)0x7fff001fefac = t478;
    *(uint8_t*)0x7fff001fefab = t479;
    *(uint8_t*)0x7fff001fefaa = t480;
    *(uint8_t*)0x7fff001fefa9 = t481;
    *(uint64_t*)0x7fff001fefa8 = v9438;

    // 0x180015c73: cmp rax, r14
    *(bytes<0>*)<sym> = t482;

    // 0x180015c76: mov word ptr [rsp + 0x26], r10w
    *(uint8_t*)0x7fff001fefa7 = t483;
    *(uint8_t*)0x7fff001fefa6 = t484;
    *(uint16_t*)0x7fff001fefa6 = t485;

    // 0x180015ca3: mov ecx, r15d
    *(bytes<0>*)<sym> = t486;

    // 0x180015cdf: call r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x1;
    *(uint8_t*)0x7fff001fef79 = 0x5c;
    *(uint64_t*)0x7fff001fef78 = 0x180015ce2;

    // 0x19e461f496f261db: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t487;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t487;

    // 0x19e461f496f261dd: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t488;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t488;

    // 0x19e461f496f261df: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t489;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t489;

    // 0x19e461f496f261e1: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t490;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t490;

    // 0x19e461f496f261e3: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t491;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t491;

    // 0x19e461f496f261e5: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t492;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t492;

    // 0x19e461f496f261e7: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t493;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t493;

    // 0x19e461f496f261e9: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t494;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t494;

    // 0x19e461f496f261eb: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t495;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t495;

    // 0x19e461f496f261ed: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t496;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t496;

    // 0x19e461f496f261ef: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t497;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t497;

    // 0x19e461f496f261f1: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t498;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t498;

    // 0x19e461f496f261f3: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t499;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t499;

    // 0x19e461f496f261f5: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t500;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t500;

    // 0x19e461f496f261f7: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t501;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t501;

    // 0x19e461f496f261f9: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t502;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t502;

    // 0x19e461f496f261fb: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t503;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t503;

    // 0x19e461f496f261fd: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t504;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t504;

    // 0x19e461f496f261ff: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t505;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t505;

    // 0x19e461f496f26201: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t506;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t506;

    // 0x19e461f496f26203: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t507;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t507;

    // 0x19e461f496f26205: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t508;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t508;

    // 0x19e461f496f26207: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t509;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t509;

    // 0x19e461f496f26209: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t510;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t510;

    // 0x19e461f496f2620b: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t511;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t511;

    // 0x19e461f496f2620d: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t512;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t512;

    // 0x19e461f496f2620f: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t513;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t513;

    // 0x19e461f496f26211: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t514;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t514;

    // 0x19e461f496f26213: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t515;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t515;

    // 0x19e461f496f26215: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t516;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t516;

    // 0x19e461f496f26217: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t517;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t517;

    // 0x19e461f496f26219: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t518;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t518;

    // 0x19e461f496f2621b: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t519;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t519;

    // 0x19e461f496f2621d: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t520;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t520;

    // 0x19e461f496f2621f: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t521;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t521;

    // 0x19e461f496f26221: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t522;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t522;

    // 0x19e461f496f26223: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t523;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t523;

    // 0x19e461f496f26225: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t524;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t524;

    // 0x19e461f496f26227: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t525;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t525;

    // 0x19e461f496f26229: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t526;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t526;

    // 0x19e461f496f2622b: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t527;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t527;

    // 0x19e461f496f2622d: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t528;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t528;

    // 0x19e461f496f2622f: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t529;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t529;
```
