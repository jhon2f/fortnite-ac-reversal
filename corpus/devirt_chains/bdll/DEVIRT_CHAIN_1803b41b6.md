# Devirtualized pseudocode — chain bdll_1803b41b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b41b6` |
| seed | `0xe8fbb1d1d72d1a49` |
| insns_emulated | `4009` |
| expected_insns | `1541` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5a0f0ed4c11473bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1442 |
| raw mem_writes | 6270 |
| stmts after lifting | 2980 |
| constant-only writes before fold | 1610 |
| constant-only writes after fold  | 1610 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 976 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x5a0f0ed4c11460f0
   rcx = 0x0
   rdx = 0x7fff001ff050
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x5a0f0ed4c11473be
```

## CSE common sub-expressions

```
    t1 = (v3368 ^ v3389)
    t2 = (v3664 ^ v3389)
    t3 = (v3772 ^ v3389)
    t4 = (v3891 ^ v3389)
    t5 = (v4061 ^ v3389)
    t6 = (v4042 & v4069)
    t7 = (v4083 - v4076)
    t8 = (v4069 >> 0x1e)
    t9 = (v4250 - v4243)
   t10 = (v4406 ^ v3389)
   t11 = (v4421 - v4414)
   t12 = (v4575 ^ v3389)
   t13 = (v3515 - v4583)
   t14 = (v4742 ^ v3389)
   t15 = (v4757 - v4750)
   t16 = (v4911 ^ v3389)
   t17 = (v4926 - v4919)
   t18 = zext<?>(v5088)
   t19 = (v5089 ^ v5080)
   t20 = (v5109 - v5102)
   t21 = (v5224 ^ v3389)
   t22 = (v5278 >> 0x2c)
   t23 = (v5302 - v5285)
   t24 = (v5473 - v5480)
   t25 = (v5490 + v5482)
   t26 = (v5723 - v5714)
   t27 = (v5733 + v5725)
   t28 = zext<?>(v5870)
   t29 = zext<?>(v5875)
   t30 = (v5883 >> 0x17)
   t31 = concat(0x0, ((v5903 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v5911)
   t33 = (v5920 << 0x17)
   t34 = (v5876 | v5922)
   t35 = (v5936 >> 0x2e)
   t36 = concat(0x0, ((v5957 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v5961)
   t38 = zext<?>(v5969)
   t39 = (v5970 << 0x2e)
   t40 = (v5929 & v5985)
   t41 = (v5987 | v5978)
   t42 = (v6003 - v5994)
   t43 = (v6019 - v5994)
   t44 = (v6284 & v6280)
   t45 = (v6200 + 0x8)
   t46 = (v6293 & v6280)
   t47 = (v6282 >> 0x23)
   t48 = zext<?>(v6323)
   t49 = (v6324 << 0x23)
   t50 = (v6332 | v6301)
   t51 = (v6350 ^ v6348)
   t52 = (v6352 * v6348)
   t53 = (v6363 >> 0x3c)
   t54 = (v6372 >> 0x20)
   t55 = (v6374 >> (zext<64>(extract<7:0>(v6365)) & 0x3f))
   t56 = (v6390 ^ v6388)
   t57 = (v6392 * v6388)
   t58 = (v6403 >> 0x3c)
   t59 = (v6412 >> 0x20)
   t60 = (v6414 >> (zext<64>(extract<7:0>(v6405)) & 0x3f))
   t61 = (v6381 ^ v6359)
   t62 = (v6428 * v6348)
   t63 = (v6421 ^ v6399)
   t64 = (v6439 * v6388)
   t65 = (v6452 ^ v6450)
   t66 = (v6454 * v6450)
   t67 = (v6465 >> 0x3c)
   t68 = (v6474 >> 0x20)
   t69 = (v6476 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
   t70 = (v6483 ^ v6461)
   t71 = (v6490 * v6450)
   t72 = (v6497 ^ v6446)
   t73 = (v6510 ^ v6508)
   t74 = (v6512 * v6508)
   t75 = (v6523 >> 0x3c)
   t76 = (v6532 >> 0x20)
   t77 = (v6534 >> (zext<64>(extract<7:0>(v6525)) & 0x3f))
   t78 = (v6548 ^ v6501)
   t79 = (v6541 ^ v6519)
   t80 = (v6557 * v6508)
   t81 = (v6564 ^ v6446)
   t82 = (v6575 ^ v6568)
   t83 = (v6346 - v6235)
   t84 = (v6435 ^ v6446)
   t85 = (v6633 + v6615)
   t86 = (v6577 | v6550)
   t87 = concat(0x0, ((v6655 == 1) ? 0x1 : 0x0))
   t88 = (v6661 ^ v6659)
   t89 = (v6663 * v6659)
   t90 = (v6674 >> 0x3c)
   t91 = (v6683 >> 0x20)
   t92 = (v6685 >> (zext<64>(extract<7:0>(v6676)) & 0x3f))
   t93 = (v6692 ^ v6670)
   t94 = (v6699 * v6659)
   t95 = (v6706 ^ v6446)
   t96 = concat(0x0, ((v6725 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v6731)
   t98 = (v6635 * v6739)
   t99 = (v6906 - v6856)
  t100 = (v7177 - v7169)
  t101 = (v7187 + v7179)
  t102 = (v7312 - v7304)
  t103 = (v7322 + v7314)
  t104 = (v7368 ^ v7364)
  t105 = (v7370 * v7364)
  t106 = (v7381 >> 0x3c)
  t107 = (v7390 >> 0x20)
  t108 = (v7392 >> (zext<64>(extract<7:0>(v7383)) & 0x3f))
  t109 = (v7408 ^ v7406)
  t110 = (v7410 * v7406)
  t111 = (v7421 >> 0x3c)
  t112 = (v7430 >> 0x20)
  t113 = (v7432 >> (zext<64>(extract<7:0>(v7423)) & 0x3f))
  t114 = (v7399 ^ v7377)
  t115 = (v7446 * v7364)
  t116 = (v7439 ^ v7417)
  t117 = (v7457 * v7406)
  t118 = (v7453 ^ v7464)
  t119 = (v7475 ^ v7468)
  t120 = (v7501 ^ v7497)
  t121 = (v7503 * v7497)
  t122 = (v7514 >> 0x3c)
  t123 = (v7523 >> 0x20)
  t124 = (v7525 >> (zext<64>(extract<7:0>(v7516)) & 0x3f))
  t125 = (v7532 ^ v7510)
  t126 = (v7539 * v7497)
  t127 = (v7546 ^ v7464)
  t128 = (v7557 ^ v7550)
  t129 = (v7581 ^ v7579)
  t130 = (v7585 * v7579)
  t131 = (v7596 >> 0x3c)
  t132 = (v7605 >> 0x20)
  t133 = (v7607 >> (zext<64>(extract<7:0>(v7598)) & 0x3f))
  t134 = (v7614 ^ v7592)
  t135 = (v7621 * v7579)
  t136 = (v7628 ^ v7464)
  t137 = (v7639 ^ v7632)
  t138 = (v7672 - v7356)
  t139 = (v7701 | v7484)
  t140 = (v7703 | v7648)
  t141 = concat(0x0, ((v7722 == 1) ? 0x1 : 0x0))
  t142 = (v7583 ^ v7726)
  t143 = (v7728 * v7726)
  t144 = (v7739 >> 0x3c)
  t145 = (v7748 >> 0x20)
  t146 = (v7750 >> (zext<64>(extract<7:0>(v7741)) & 0x3f))
  t147 = (v7757 ^ v7735)
  t148 = (v7780 * v7726)
  t149 = (v7787 ^ v7464)
  t150 = (v7791 - v7798)
  t151 = (v7814 + v7806)
  t152 = (v8331 - v8323)
  t153 = (v8341 + v8333)
  t154 = (v8323 + v3398)
  t155 = (v8359 + v8351)
  t156 = (v8394 - v8396)
  t157 = zext<?>(v8462)
  t158 = zext<?>(v8465)
  t159 = (v8466 + v8466)
  t160 = (v8481 + v8460)
  t161 = (v8483 - v8473)
  t162 = (v8392 - v8501)
  t163 = (v8534 * v8503)
  t164 = (v8551 & v8553)
  t165 = (v8491 & v8553)
  t166 = (v8569 >> 0x23)
  t167 = (v8578 >> 0x22)
  t168 = zext<?>(v8587)
  t169 = zext<?>(v8603)
  t170 = (v8493 & v8553)
  t171 = zext<?>(v8627)
  t172 = zext<?>(v8636)
  t173 = (v8637 << 0x23)
  t174 = (v8645 | v8612)
  t175 = (v8659 - v8501)
  t176 = (v8661 - v8547)
  t177 = (v8677 - v8547)
  t178 = (v8547 + v8501)
  t179 = (v8751 - v8753)
  t180 = (v8755 + v8763)
  t181 = (v8773 * v8765)
  t182 = (v8753 + v8775)
  t183 = -(v8787)
  t184 = (v8791 + v8763)
  t185 = (v8765 - v8775)
  t186 = (v8775 + v5832)
  t187 = -(v8857)
  t188 = (v8892 | v7559)
  t189 = (v8901 - v8652)
  t190 = concat(extract<63:8>(v8503), 0x1)
  t191 = zext<?>(v8935)
  t192 = concat(extract<63:8>(v8936), 0x45)
  t193 = (v8894 | v7477)
  t194 = concat(extract<63:8>(v8945), ((v8950 == 0) ? 0x1 : 0x0))
  t195 = concat(extract<63:8>(v8945), (((v8950 == 0) ? 0x1 : 0x0) | 0x1))
  t196 = concat(extract<63:8>(v8945), ((((v8950 == 0) ? 0x1 : 0x0) | 0x1) & 0x45))
  t197 = zext<?>(v8969)
  t198 = (v9019 * v8972)
  t199 = (v9021 + v8652)
  t200 = (v9228 * v8972)
  t201 = (v9280 + v9272)
  t202 = (v9272 + v3463)
  t203 = (v9336 - v9332)
  t204 = (v9332 + v9263)
  t205 = (v9360 + v9352)
  t206 = (v9404 - v9395)
  t207 = (v9414 + v9406)
  t208 = (v9482 + v9476)
  t209 = (v10329 * v10321)
  t210 = (v10337 - v10331)
  t211 = (v10345 + v10353)
  t212 = (v10331 + v10311)
  t213 = (v10369 - v10331)
  t214 = (v10420 * v10422)
  t215 = (v10422 + v10428)
  t216 = (v10424 - v10440)
  t217 = (v10444 + v10428)
  t218 = (v10430 - v10440)
  t219 = (v10494 + v10486)
  t220 = (v10523 - v10525)
  t221 = (v10549 - v10541)
  t222 = (v10559 + v10551)
  t223 = (v10583 - v10575)
  t224 = (v10593 + v10585)
  t225 = (v10615 - v10607)
  t226 = (v10625 + v10617)
  t227 = (v10607 + v3398)
  t228 = (v10647 + v10639)
  t229 = (v10676 * v10678)
  t230 = (v10684 * v10678)
  t231 = (v10690 + v10686)
  t232 = (v10712 + v10704)
  t233 = (v10726 + v10734)
  t234 = (v10750 + v10742)
  t235 = (v10772 + v10764)
  t236 = (v10786 + v10734)
  t237 = (v10680 + v3437)
  t238 = (v10854 + v8373)
  t239 = (v10870 + v10862)
  t240 = extract<63:56>(v2059)
  t241 = extract<55:48>(v2059)
  t242 = extract<47:40>(v2059)
  t243 = extract<39:32>(v2059)
  t244 = extract<31:24>(v2059)
  t245 = extract<23:16>(v2059)
  t246 = extract<15:8>(v2059)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2056)
  t255 = extract<55:48>(v2056)
  t256 = extract<47:40>(v2056)
  t257 = extract<39:32>(v2056)
  t258 = extract<31:24>(v2056)
  t259 = extract<23:16>(v2056)
  t260 = extract<15:8>(v2056)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2049)
  t269 = extract<55:48>(v2049)
  t270 = extract<47:40>(v2049)
  t271 = extract<39:32>(v2049)
  t272 = extract<31:24>(v2049)
  t273 = extract<23:16>(v2049)
  t274 = extract<15:8>(v2049)
  t275 = extract<63:56>(v2055)
  t276 = extract<55:48>(v2055)
  t277 = extract<47:40>(v2055)
  t278 = extract<39:32>(v2055)
  t279 = extract<31:24>(v2055)
  t280 = extract<23:16>(v2055)
  t281 = extract<15:8>(v2055)
  t282 = extract<63:56>(v2054)
  t283 = extract<55:48>(v2054)
  t284 = extract<47:40>(v2054)
  t285 = extract<39:32>(v2054)
  t286 = extract<31:24>(v2054)
  t287 = extract<23:16>(v2054)
  t288 = extract<15:8>(v2054)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2247)
  t297 = extract<55:48>(v2247)
  t298 = extract<47:40>(v2247)
  t299 = extract<39:32>(v2247)
  t300 = extract<31:24>(v2247)
  t301 = extract<23:16>(v2247)
  t302 = extract<15:8>(v2247)
  t303 = extract<63:56>(v2058)
  t304 = extract<55:48>(v2058)
  t305 = extract<47:40>(v2058)
  t306 = extract<39:32>(v2058)
  t307 = extract<31:24>(v2058)
  t308 = extract<23:16>(v2058)
  t309 = extract<15:8>(v2058)
  t310 = extract<63:56>(v2053)
  t311 = extract<55:48>(v2053)
  t312 = extract<47:40>(v2053)
  t313 = extract<39:32>(v2053)
  t314 = extract<31:24>(v2053)
  t315 = extract<23:16>(v2053)
  t316 = extract<15:8>(v2053)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v3411)
  t325 = extract<55:48>(v3411)
  t326 = extract<47:40>(v3411)
  t327 = extract<39:32>(v3411)
  t328 = extract<31:24>(v3411)
  t329 = extract<23:16>(v3411)
  t330 = extract<15:8>(v3411)
  t331 = extract<63:56>(v3424)
  t332 = extract<55:48>(v3424)
  t333 = extract<47:40>(v3424)
  t334 = extract<39:32>(v3424)
  t335 = extract<31:24>(v3424)
  t336 = extract<23:16>(v3424)
  t337 = extract<15:8>(v3424)
  t338 = extract<63:56>(v3450)
  t339 = extract<55:48>(v3450)
  t340 = extract<47:40>(v3450)
  t341 = extract<39:32>(v3450)
  t342 = extract<31:24>(v3450)
  t343 = extract<23:16>(v3450)
  t344 = extract<15:8>(v3450)
  t345 = extract<63:56>(v3463)
  t346 = extract<55:48>(v3463)
  t347 = extract<47:40>(v3463)
  t348 = extract<39:32>(v3463)
  t349 = extract<31:24>(v3463)
  t350 = extract<23:16>(v3463)
  t351 = extract<15:8>(v3463)
  t352 = extract<63:56>(v3476)
  t353 = extract<55:48>(v3476)
  t354 = extract<47:40>(v3476)
  t355 = extract<39:32>(v3476)
  t356 = extract<31:24>(v3476)
  t357 = extract<23:16>(v3476)
  t358 = extract<15:8>(v3476)
  t359 = extract<63:56>(v3489)
  t360 = extract<55:48>(v3489)
  t361 = extract<47:40>(v3489)
  t362 = extract<39:32>(v3489)
  t363 = extract<31:24>(v3489)
  t364 = extract<23:16>(v3489)
  t365 = extract<15:8>(v3489)
  t366 = extract<63:56>(v3502)
  t367 = extract<55:48>(v3502)
  t368 = extract<47:40>(v3502)
  t369 = extract<39:32>(v3502)
  t370 = extract<31:24>(v3502)
  t371 = extract<23:16>(v3502)
  t372 = extract<15:8>(v3502)
  t373 = extract<63:56>(v3517)
  t374 = extract<55:48>(v3517)
  t375 = extract<47:40>(v3517)
  t376 = extract<39:32>(v3517)
  t377 = extract<31:24>(v3517)
  t378 = extract<23:16>(v3517)
  t379 = extract<15:8>(v3517)
  t380 = extract<63:56>(v3556)
  t381 = extract<55:48>(v3556)
  t382 = extract<47:40>(v3556)
  t383 = extract<39:32>(v3556)
  t384 = extract<31:24>(v3556)
  t385 = extract<23:16>(v3556)
  t386 = extract<15:8>(v3556)
  t387 = extract<63:56>(v3391)
  t388 = extract<55:48>(v3391)
  t389 = extract<47:40>(v3391)
  t390 = extract<39:32>(v3391)
  t391 = extract<31:24>(v3391)
  t392 = extract<23:16>(v3391)
  t393 = extract<15:8>(v3391)
  t394 = extract<63:56>(v3672)
  t395 = extract<55:48>(v3672)
  t396 = extract<47:40>(v3672)
  t397 = extract<39:32>(v3672)
  t398 = extract<31:24>(v3672)
  t399 = extract<23:16>(v3672)
  t400 = extract<15:8>(v3672)
  t401 = extract<63:56>(v3780)
  t402 = extract<55:48>(v3780)
  t403 = extract<47:40>(v3780)
  t404 = extract<39:32>(v3780)
  t405 = extract<31:24>(v3780)
  t406 = extract<23:16>(v3780)
  t407 = extract<15:8>(v3780)
  t408 = extract<63:56>(v3899)
  t409 = extract<55:48>(v3899)
  t410 = extract<47:40>(v3899)
  t411 = extract<39:32>(v3899)
  t412 = extract<31:24>(v3899)
  t413 = extract<23:16>(v3899)
  t414 = extract<15:8>(v3899)
  t415 = extract<63:56>(v4097)
  t416 = extract<55:48>(v4097)
  t417 = extract<47:40>(v4097)
  t418 = extract<39:32>(v4097)
  t419 = extract<31:24>(v4097)
  t420 = extract<23:16>(v4097)
  t421 = extract<15:8>(v4097)
  t422 = extract<63:56>(v4264)
  t423 = extract<55:48>(v4264)
  t424 = extract<47:40>(v4264)
  t425 = extract<39:32>(v4264)
  t426 = extract<31:24>(v4264)
  t427 = extract<23:16>(v4264)
  t428 = extract<15:8>(v4264)
  t429 = extract<63:56>(v4435)
  t430 = extract<55:48>(v4435)
  t431 = extract<47:40>(v4435)
  t432 = extract<39:32>(v4435)
  t433 = extract<31:24>(v4435)
  t434 = extract<23:16>(v4435)
  t435 = extract<15:8>(v4435)
  t436 = extract<63:56>(v4602)
  t437 = extract<55:48>(v4602)
  t438 = extract<47:40>(v4602)
  t439 = extract<39:32>(v4602)
  t440 = extract<31:24>(v4602)
  t441 = extract<23:16>(v4602)
  t442 = extract<15:8>(v4602)
  t443 = extract<63:56>(v4771)
  t444 = extract<55:48>(v4771)
  t445 = extract<47:40>(v4771)
  t446 = extract<39:32>(v4771)
  t447 = extract<31:24>(v4771)
  t448 = extract<23:16>(v4771)
  t449 = extract<15:8>(v4771)
  t450 = extract<63:56>(v4940)
  t451 = extract<55:48>(v4940)
  t452 = extract<47:40>(v4940)
  t453 = extract<39:32>(v4940)
  t454 = extract<31:24>(v4940)
  t455 = extract<23:16>(v4940)
  t456 = extract<15:8>(v4940)
  t457 = extract<31:0>(v3389)
  t458 = extract<63:56>(v3389)
  t459 = extract<55:48>(v3389)
  t460 = extract<47:40>(v3389)
  t461 = extract<39:32>(v3389)
  t462 = extract<31:24>(v3389)
  t463 = extract<23:16>(v3389)
  t464 = extract<15:8>(v3389)
  t465 = extract<63:56>(v5123)
  t466 = extract<55:48>(v5123)
  t467 = extract<47:40>(v5123)
  t468 = extract<39:32>(v5123)
  t469 = extract<31:24>(v5123)
  t470 = extract<23:16>(v5123)
  t471 = extract<15:8>(v5123)
  t472 = extract<63:56>(v5316)
  t473 = extract<55:48>(v5316)
  t474 = extract<47:40>(v5316)
  t475 = extract<39:32>(v5316)
  t476 = extract<31:24>(v5316)
  t477 = extract<23:16>(v5316)
  t478 = extract<15:8>(v5316)
  t479 = extract<63:56>(v5553)
  t480 = extract<55:48>(v5553)
  t481 = extract<47:40>(v5553)
  t482 = extract<39:32>(v5553)
  t483 = extract<31:24>(v5553)
  t484 = extract<23:16>(v5553)
  t485 = extract<15:8>(v5553)
  t486 = extract<31:0>((0x8 + v5721))
  t487 = (v5870 & 0x7fffff)
  t488 = (v5875 - 0x8)
  t489 = (extract<31:0>(v5887) + extract<31:0>(v5909))
  t490 = (v5911 & 0x7fffff)
  t491 = (extract<31:0>(v5959) & extract<31:0>(v5909))
  t492 = (v5961 + extract<31:0>(v5938))
  t493 = extract<63:56>(v6017)
  t494 = extract<55:48>(v6017)
  t495 = extract<47:40>(v6017)
  t496 = extract<39:32>(v6017)
  t497 = extract<31:24>(v6017)
  t498 = extract<23:16>(v6017)
  t499 = extract<15:8>(v6017)
  t500 = (v6301 - v6286)
  t501 = (extract<31:0>(v6308) + zext<?>(v6317))
  t502 = extract<63:56>(v6615)
  t503 = extract<55:48>(v6615)
  t504 = extract<47:40>(v6615)
  t505 = extract<39:32>(v6615)
  t506 = extract<31:24>(v6615)
  t507 = extract<23:16>(v6615)
  t508 = extract<15:8>(v6615)
  t509 = (v6710 - v6717)
  t510 = (extract<31:0>(v6729) & extract<31:0>(v6657))
  t511 = extract<63:56>(v6732)
  t512 = extract<55:48>(v6732)
  t513 = extract<47:40>(v6732)
  t514 = extract<39:32>(v6732)
  t515 = extract<31:24>(v6731)
  t516 = extract<23:16>(v6731)
  t517 = extract<15:8>(v6731)
  t518 = extract<63:56>(v7477)
  t519 = extract<55:48>(v7477)
  t520 = extract<47:40>(v7477)
  t521 = extract<39:32>(v7477)
  t522 = extract<31:24>(v7477)
  t523 = extract<23:16>(v7477)
  t524 = extract<15:8>(v7477)
  t525 = extract<63:56>(v7559)
  t526 = extract<55:48>(v7559)
  t527 = extract<47:40>(v7559)
  t528 = extract<39:32>(v7559)
  t529 = extract<31:24>(v7559)
  t530 = extract<23:16>(v7559)
  t531 = extract<15:8>(v7559)
  t532 = extract<63:56>(v7641)
  t533 = extract<55:48>(v7641)
  t534 = extract<47:40>(v7641)
  t535 = extract<39:32>(v7641)
  t536 = extract<31:24>(v7641)
  t537 = extract<23:16>(v7641)
  t538 = extract<15:8>(v7641)
  t539 = extract<63:56>(v8373)
  t540 = extract<55:48>(v8373)
  t541 = extract<47:40>(v8373)
  t542 = extract<39:32>(v8373)
  t543 = extract<31:24>(v8373)
  t544 = extract<23:16>(v8373)
  t545 = extract<15:8>(v8373)
  t546 = extract<63:56>(v8441)
  t547 = extract<55:48>(v8441)
  t548 = extract<47:40>(v8441)
  t549 = extract<39:32>(v8441)
  t550 = extract<31:24>(v8441)
  t551 = extract<23:16>(v8441)
  t552 = extract<15:8>(v8441)
  t553 = extract<31:0>(v8460)
  t554 = (v8462 & 0xd633a3d6)
  t555 = extract<63:56>(v8527)
  t556 = extract<55:48>(v8527)
  t557 = extract<47:40>(v8527)
  t558 = extract<39:32>(v8527)
  t559 = (extract<31:0>(v8580) & 0x256bd8d)
  t560 = (v8562 - v8555)
  t561 = (extract<31:0>(v8571) + zext<?>(v8597))
  t562 = (v8562 - v8612)
  t563 = (v8603 - (v8587 + zext<?>(v8621)))
  t564 = (v8627 + 0x112b5ec6)
  t565 = extract<63:56>(v8732)
  t566 = extract<55:48>(v8732)
  t567 = extract<47:40>(v8732)
  t568 = extract<39:32>(v8732)
  t569 = extract<31:24>(v8732)
  t570 = extract<23:16>(v8732)
  t571 = extract<15:8>(v8732)
  t572 = extract<63:56>(v8873)
  t573 = extract<55:48>(v8873)
  t574 = extract<47:40>(v8873)
  t575 = extract<39:32>(v8873)
  t576 = extract<31:24>(v8873)
  t577 = extract<23:16>(v8873)
  t578 = extract<15:8>(v8873)
  t579 = extract<31:0>(v8933)
  t580 = ((((v8950 == 0) ? 0x1 : 0x0) | 0x1) & 0x45)
  t581 = zext<?>(v8968)
  t582 = extract<63:56>(v9025)
  t583 = extract<55:48>(v9025)
  t584 = extract<47:40>(v9025)
  t585 = extract<39:32>(v9025)
  t586 = extract<31:24>(v9025)
  t587 = extract<23:16>(v9025)
  t588 = extract<15:8>(v9025)
  t589 = extract<63:56>(v9240)
  t590 = extract<55:48>(v9240)
  t591 = extract<47:40>(v9240)
  t592 = extract<39:32>(v9240)
  t593 = extract<31:24>(v9240)
  t594 = extract<23:16>(v9240)
  t595 = extract<15:8>(v9240)
  t596 = extract<63:56>(v9374)
  t597 = extract<55:48>(v9374)
  t598 = extract<47:40>(v9374)
  t599 = extract<39:32>(v9374)
  t600 = extract<31:24>(v9374)
  t601 = extract<23:16>(v9374)
  t602 = extract<15:8>(v9374)
  t603 = extract<63:56>(v9490)
  t604 = extract<55:48>(v9490)
  t605 = extract<47:40>(v9490)
  t606 = extract<39:32>(v9490)
  t607 = extract<31:24>(v9490)
  t608 = extract<23:16>(v9490)
  t609 = extract<15:8>(v9490)
  t610 = extract<63:56>(v10044)
  t611 = extract<55:48>(v10044)
  t612 = extract<47:40>(v10044)
  t613 = extract<39:32>(v10044)
  t614 = extract<31:24>(v10044)
  t615 = extract<23:16>(v10044)
  t616 = extract<15:8>(v10044)
  t617 = extract<63:56>(v10057)
  t618 = extract<55:48>(v10057)
  t619 = extract<47:40>(v10057)
  t620 = extract<39:32>(v10057)
  t621 = extract<31:24>(v10057)
  t622 = extract<23:16>(v10057)
  t623 = extract<15:8>(v10057)
  t624 = extract<63:56>(v10070)
  t625 = extract<55:48>(v10070)
  t626 = extract<47:40>(v10070)
  t627 = extract<39:32>(v10070)
  t628 = extract<31:24>(v10070)
  t629 = extract<23:16>(v10070)
  t630 = extract<15:8>(v10070)
  t631 = extract<63:56>(v8847)
  t632 = extract<55:48>(v8847)
  t633 = extract<47:40>(v8847)
  t634 = extract<39:32>(v8847)
  t635 = extract<31:24>(v8847)
  t636 = extract<23:16>(v8847)
  t637 = extract<15:8>(v8847)
  t638 = extract<63:56>(v10094)
  t639 = extract<55:48>(v10094)
  t640 = extract<47:40>(v10094)
  t641 = extract<39:32>(v10094)
  t642 = extract<31:24>(v10094)
  t643 = extract<23:16>(v10094)
  t644 = extract<15:8>(v10094)
  t645 = extract<63:56>(v10107)
  t646 = extract<55:48>(v10107)
  t647 = extract<47:40>(v10107)
  t648 = extract<39:32>(v10107)
  t649 = extract<31:24>(v10107)
  t650 = extract<23:16>(v10107)
  t651 = extract<15:8>(v10107)
  t652 = extract<63:56>(v10131)
  t653 = extract<55:48>(v10131)
  t654 = extract<47:40>(v10131)
  t655 = extract<39:32>(v10131)
  t656 = extract<31:24>(v10131)
  t657 = extract<23:16>(v10131)
  t658 = extract<15:8>(v10131)
  t659 = extract<63:56>(v10144)
  t660 = extract<55:48>(v10144)
  t661 = extract<47:40>(v10144)
  t662 = extract<39:32>(v10144)
  t663 = extract<31:24>(v10144)
  t664 = extract<23:16>(v10144)
  t665 = extract<15:8>(v10144)
  t666 = extract<63:56>(v10157)
  t667 = extract<55:48>(v10157)
  t668 = extract<47:40>(v10157)
  t669 = extract<39:32>(v10157)
  t670 = extract<31:24>(v10157)
  t671 = extract<23:16>(v10157)
  t672 = extract<15:8>(v10157)
  t673 = extract<63:56>(v10401)
  t674 = extract<55:48>(v10401)
  t675 = extract<47:40>(v10401)
  t676 = extract<39:32>(v10401)
  t677 = extract<31:24>(v10401)
  t678 = extract<23:16>(v10401)
  t679 = extract<15:8>(v10401)
  t680 = extract<63:56>(v10504)
  t681 = extract<55:48>(v10504)
  t682 = extract<47:40>(v10504)
  t683 = extract<39:32>(v10504)
  t684 = extract<31:24>(v10504)
  t685 = extract<23:16>(v10504)
  t686 = extract<15:8>(v10504)
  t687 = extract<63:56>(v10657)
  t688 = extract<55:48>(v10657)
  t689 = extract<47:40>(v10657)
  t690 = extract<39:32>(v10657)
  t691 = extract<31:24>(v10657)
  t692 = extract<23:16>(v10657)
  t693 = extract<15:8>(v10657)
  t694 = extract<7:0>(v10960)
  t695 = (0x2 * extract<7:0>(v10960))
  t696 = (0x3 * extract<7:0>(v10960))
  t697 = (0x4 * extract<7:0>(v10960))
  t698 = (0x5 * extract<7:0>(v10960))
  t699 = (0x6 * extract<7:0>(v10960))
  t700 = (0x7 * extract<7:0>(v10960))
  t701 = (0x8 * extract<7:0>(v10960))
  t702 = (0x9 * extract<7:0>(v10960))
  t703 = (0xa * extract<7:0>(v10960))
  t704 = (0xb * extract<7:0>(v10960))
  t705 = (0xc * extract<7:0>(v10960))
  t706 = (0xd * extract<7:0>(v10960))
  t707 = (0xe * extract<7:0>(v10960))
  t708 = (0xf * extract<7:0>(v10960))
  t709 = (0x10 * extract<7:0>(v10960))
  t710 = (0x11 * extract<7:0>(v10960))
  t711 = (0x12 * extract<7:0>(v10960))
  t712 = (0x13 * extract<7:0>(v10960))
  t713 = (0x14 * extract<7:0>(v10960))
  t714 = (0x15 * extract<7:0>(v10960))
  t715 = (0x16 * extract<7:0>(v10960))
  t716 = (0x17 * extract<7:0>(v10960))
  t717 = (0x18 * extract<7:0>(v10960))
  t718 = (0x19 * extract<7:0>(v10960))
  t719 = (0x1a * extract<7:0>(v10960))
  t720 = (0x1b * extract<7:0>(v10960))
  t721 = (0x1c * extract<7:0>(v10960))
  t722 = (0x1d * extract<7:0>(v10960))
  t723 = (0x1e * extract<7:0>(v10960))
  t724 = (0x1f * extract<7:0>(v10960))
  t725 = (0x20 * extract<7:0>(v10960))
  t726 = (0x21 * extract<7:0>(v10960))
  t727 = (0x22 * extract<7:0>(v10960))
  t728 = (0x23 * extract<7:0>(v10960))
  t729 = (0x24 * extract<7:0>(v10960))
  t730 = (0x25 * extract<7:0>(v10960))
  t731 = (0x26 * extract<7:0>(v10960))
  t732 = (0x27 * extract<7:0>(v10960))
  t733 = (0x28 * extract<7:0>(v10960))
  t734 = (0x29 * extract<7:0>(v10960))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801b17a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ea149c: mov rbp, rsp
    rbp = v2770;

    // 0x180ea14a6: mov r15, r12
    r15 = v2673;

    // 0x180ea14a9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180ea14b8: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180ea1520: mov rdx, rsi
    rdx = v2902;

    // 0x180ea1523: xor rdx, rax
    rdx = v2904;

    // 0x180ea152a: mov rcx, rdx
    rcx = v2915;

    // 0x180ea1531: mov rdi, rdx
    rdi = v2915;

    // 0x180ea154c: mov rdx, rsi
    rdx = v2902;

    // 0x180ea154f: xor rdx, rax
    rdx = v2955;

    // 0x180ea1556: mov rcx, rdx
    rcx = v2966;

    // 0x180ea155d: mov r9, rdx
    r9 = v2966;

    // 0x180ea1564: mov r13, qword ptr [r15 + 0xc0]
    r13 = v2398;

    // 0x180ea15c2: mov r8, rsi
    r8 = v2902;

    // 0x180ea15c9: xor r8, rdi
    r8 = v3081;

    // 0x180ea15d0: mov rcx, r8
    rcx = v3103;

    // 0x180ea15d7: mov r10, r8
    r10 = v3103;

    // 0x180ea1602: mov r11, rdi
    r11 = v3178;

    // 0x180ea1616: xor rsi, rdi
    rsi = v3193;

    // 0x180ea161d: mov rcx, rsi
    rcx = v3202;

    // 0x180ea1624: mov r10, rsi
    r10 = v3202;

    // 0x180ea1659: mov r9, qword ptr [rbp - 0x20]
    r9 = v3019;

    // 0x180ea1661: imul rdi, r11
    rdi = v3286;

    // 0x180ea166c: mov rsi, r13
    rsi = v2988;

    // 0x180ea167e: mov r8, qword ptr [rbp - 0x70]
    r8 = v2870;

    // 0x180ea1682: or r8, r14
    r8 = v3336;

    // 0x180ea1685: imul rax, r8
    rax = v3312;

    // 0x180ea16b5: mov rdi, qword ptr [r15 + 0x120]
    rdi = v2058;

    // 0x180ea16bc: xor r10, rdi
    r10 = t1;

    // 0x180ea16bf: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x180ea16c9: mov rax, qword ptr [r15 + 8]
    rax = v2059;

    // 0x180ea16d1: mov rax, qword ptr [r15 + 0x38]
    rax = v2050;

    // 0x180ea16d9: mov rax, qword ptr [r15 + 0x50]
    rax = v2234;

    // 0x180ea16e4: mov rax, qword ptr [r15 + 0x78]
    rax = v2048;

    // 0x180ea16ec: mov rax, qword ptr [r15 + 0x80]
    rax = v2049;

    // 0x180ea16f7: mov rax, qword ptr [r15 + 0xa0]
    rax = v2055;

    // 0x180ea1702: mov rax, qword ptr [r15 + 0xb8]
    rax = v2054;

    // 0x180ea170d: mov rax, qword ptr [r15 + 0xf0]
    rax = v2247;

    // 0x180ea1722: mov rbx, qword ptr [r15 + 0x138]
    rbx = v2053;

    // 0x180ea1749: mov rbx, qword ptr [r15 + 0x178]
    rbx = v2057;

    // 0x180ea177f: mov r13, r9
    r13 = v3284;

    // 0x180ea1786: imul rbx, r11
    rbx = v3603;

    // 0x180ea1796: imul r10, r8
    r10 = v3617;

    // 0x180ea17b7: xor rbx, rdi
    rbx = t2;

    // 0x180ea17e6: imul rbx, r11
    rbx = v3711;

    // 0x180ea17f6: imul r10, r8
    r10 = v3725;

    // 0x180ea1817: xor rbx, rdi
    rbx = t3;

    // 0x180ea1849: imul rbx, r11
    rbx = v3819;

    // 0x180ea1850: imul r10, r8
    r10 = v3833;

    // 0x180ea187e: xor r8, rdi
    r8 = t4;

    // 0x180ea189c: mov rcx, r9
    rcx = v3284;

    // 0x180ea18af: mov r8, rsi
    r8 = v3294;

    // 0x180ea18cc: imul r10, r11
    r10 = v3940;

    // 0x180ea18d3: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2840;

    // 0x180ea18ee: sub rdx, rcx
    rdx = v4005;

    // 0x180ea1932: xor rdx, rdi
    rdx = t5;

    // 0x180ea1935: and rbx, rdx
    rbx = t6;

    // 0x180ea1938: mov r15, qword ptr [rbp - 0x30]
    r15 = v3476;

    // 0x180ea193c: sub r15, rbx
    r15 = t7;

    // 0x180ea1943: add r15, rbx
    r15 = v4076;

    // 0x180ea1946: add rcx, rsi
    rcx = v3950;

    // 0x180ea195e: mov r10, r13
    r10 = v3601;

    // 0x180ea1981: imul rbx, r11
    rbx = v4149;

    // 0x180ea199c: sub rcx, r10
    rcx = v4200;

    // 0x180ea19b5: shr rdx, cl
    rdx = t8;

    // 0x180ea19b8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3489;

    // 0x180ea19bc: sub rcx, rdx
    rcx = t9;

    // 0x180ea19c3: add rcx, rdx
    rcx = v4243;

    // 0x180ea19c6: add r10, rsi
    r10 = v3950;

    // 0x180ea19de: mov rcx, r13
    rcx = v3601;

    // 0x180ea1a01: imul r10, r11
    r10 = v4316;

    // 0x180ea1a0c: mov r15, r9
    r15 = v3990;

    // 0x180ea1a1f: sub rdx, rcx
    rdx = v4369;

    // 0x180ea1a49: xor rbx, rdi
    rbx = t10;

    // 0x180ea1a4c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3517;

    // 0x180ea1a50: sub rdx, rbx
    rdx = t11;

    // 0x180ea1a57: add rdx, rbx
    rdx = v4414;

    // 0x180ea1a5a: add rcx, rsi
    rcx = v3950;

    // 0x180ea1a72: mov rcx, r13
    rcx = v3601;

    // 0x180ea1a95: imul r10, r11
    r10 = v4487;

    // 0x180ea1ab0: sub rdx, rcx
    rdx = v4538;

    // 0x180ea1ada: xor rbx, rdi
    rbx = t12;

    // 0x180ea1add: sub rax, rbx
    rax = t13;

    // 0x180ea1ae4: add rax, rbx
    rax = v4583;

    // 0x180ea1ae7: add rcx, rsi
    rcx = v3950;

    // 0x180ea1aff: mov rax, r13
    rax = v3601;

    // 0x180ea1b22: imul rdx, r11
    rdx = v4654;

    // 0x180ea1b3d: sub rcx, rax
    rcx = v4705;

    // 0x180ea1b67: xor r10, rdi
    r10 = t14;

    // 0x180ea1b6a: mov rcx, rdi
    rcx = v3389;

    // 0x180ea1b6d: sub rcx, r10
    rcx = t15;

    // 0x180ea1b74: add rcx, r10
    rcx = v4750;

    // 0x180ea1b77: add rax, rsi
    rax = v3950;

    // 0x180ea1b8f: mov rax, r13
    rax = v3601;

    // 0x180ea1bb2: imul rdx, r11
    rdx = v4823;

    // 0x180ea1bcd: sub rcx, rax
    rcx = v4874;

    // 0x180ea1bf7: xor r10, rdi
    r10 = t16;

    // 0x180ea1bfa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3411;

    // 0x180ea1bfe: sub rcx, r10
    rcx = t17;

    // 0x180ea1c05: add rcx, r10
    rcx = v4919;

    // 0x180ea1c08: add rax, rsi
    rax = v3950;

    // 0x180ea1c20: mov rax, r13
    rax = v3601;

    // 0x180ea1c43: imul rdx, r11
    rdx = v4992;

    // 0x180ea1c5e: sub rcx, rax
    rcx = v5043;

    // 0x180ea1c88: mov ecx, edi
    rcx = t18;

    // 0x180ea1c91: xor rcx, r10
    rcx = t19;

    // 0x180ea1c94: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3556;

    // 0x180ea1c9b: sub r10, rcx
    r10 = t20;

    // 0x180ea1ca2: add r10, rcx
    r10 = v5102;

    // 0x180ea1ca5: add rax, rsi
    rax = v3950;

    // 0x180ea1cbd: mov rax, r13
    rax = v3601;

    // 0x180ea1ce0: imul rdx, r11
    rdx = v5175;

    // 0x180ea1d15: sub r10, rax
    r10 = v5245;

    // 0x180ea1d21: xor rdx, rdi
    rdx = t21;

    // 0x180ea1d24: shr rdx, cl
    rdx = t22;

    // 0x180ea1d34: mov r10, qword ptr [rbp - 0x88]
    r10 = v3502;

    // 0x180ea1d3b: sub r10, rdx
    r10 = t23;

    // 0x180ea1d42: add r10, rdx
    r10 = v5285;

    // 0x180ea1d45: add rax, rsi
    rax = v3950;

    // 0x180ea1d75: mov r9, rsi
    r9 = v3950;

    // 0x180ea1d85: mov rax, r13
    rax = v3601;

    // 0x180ea1da8: imul rdx, r11
    rdx = v5420;

    // 0x180ea1dac: mov rdi, r11
    rdi = v3277;

    // 0x180ea1dc3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3476;

    // 0x180ea1dc7: sub rcx, rsi
    rcx = t24;

    // 0x180ea1dd4: add rdx, rcx
    rdx = t25;

    // 0x180ea1dec: mov rbx, r10
    rbx = v5506;

    // 0x180ea1def: sub rcx, rax
    rcx = v5513;

    // 0x180ea1df2: add rax, r9
    rax = v5397;

    // 0x180ea1e02: mov r11, r14
    r11 = v2900;

    // 0x180ea1e0d: add rdx, rsi
    rdx = v5480;

    // 0x180ea1e4e: imul rdx, rdi
    rdx = v5591;

    // 0x180ea1e55: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3294;

    // 0x180ea1e6c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3437;

    // 0x180ea1e76: mov r14, rsi
    r14 = v5640;

    // 0x180ea1e83: mov rdi, r15
    rdi = v4358;

    // 0x180ea1e8a: sub rdx, rax
    rdx = v5680;

    // 0x180ea1ea7: mov r15, qword ptr [rbp - 0x28]
    r15 = v3411;

    // 0x180ea1eab: mov rsi, r15
    rsi = v5721;

    // 0x180ea1eae: sub rsi, rdx
    rsi = t26;

    // 0x180ea1ebb: add r10, rsi
    r10 = t27;

    // 0x180ea1ec2: mov rsi, rbx
    rsi = v5515;

    // 0x180ea1ed2: sub rsi, r10
    rsi = v5768;

    // 0x180ea1ee2: add r10, rdx
    r10 = v5714;

    // 0x180ea1ef6: add rdx, rbx
    rdx = v5812;

    // 0x180ea1efd: mov rbx, r11
    rbx = v5543;

    // 0x180ea1f14: add rax, rsi
    rax = v5832;

    // 0x180ea1f1b: lea eax, [r15 + 8]
    rax = t28;

    // 0x180ea1f24: and eax, ecx
    rax = t29;

    // 0x180ea1f26: mov rcx, r15
    rcx = v5721;

    // 0x180ea1f29: mov r11, r15
    r11 = v5721;

    // 0x180ea1f2c: shr rcx, 0x17
    rcx = t30;

    // 0x180ea1f35: setb dl
    rdx = t31;

    // 0x180ea1f38: add ecx, edx
    rcx = t32;

    // 0x180ea1f3a: mov rsi, rcx
    rsi = v5912;

    // 0x180ea1f3d: shl rsi, 0x17
    rsi = t33;

    // 0x180ea1f41: or rax, rsi
    rax = t34;

    // 0x180ea1f44: mov rsi, r15
    rsi = v5721;

    // 0x180ea1f47: shr rsi, 0x2e
    rsi = t35;

    // 0x180ea1f54: sete r10b
    r10 = t36;

    // 0x180ea1f58: and r10d, edx
    r10 = t37;

    // 0x180ea1f5b: add r10d, esi
    r10 = t38;

    // 0x180ea1f5e: shl r10, 0x2e
    r10 = t39;

    // 0x180ea1f6c: and rax, r9
    rax = t40;

    // 0x180ea1f6f: or rax, r10
    rax = t41;

    // 0x180ea1f79: mov rcx, r13
    rcx = v6001;

    // 0x180ea1f7c: sub rcx, rax
    rcx = t42;

    // 0x180ea1f83: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3424;

    // 0x180ea1f87: mov rdx, rsi
    rdx = v6017;

    // 0x180ea1f8a: sub rdx, rax
    rdx = t43;

    // 0x180ea1f8d: add rax, rcx
    rax = v5994;

    // 0x180ea1f90: sub rdx, rcx
    rdx = v6021;

    // 0x180ea1fbc: mov r15, rbx
    r15 = v5828;

    // 0x180ea1fd9: mov rdx, r10
    rdx = v6049;

    // 0x180ea1ff5: or r14, rdx
    r14 = v6108;

    // 0x180ea1ffb: mov rdx, r10
    rdx = v6049;

    // 0x180ea2004: mov rcx, rsi
    rcx = v6017;

    // 0x180ea2015: or r14, rdx
    r14 = v6228;

    // 0x180ea2018: mov rax, r13
    rax = v6001;

    // 0x180ea2026: mov r13, rax
    r13 = v6263;

    // 0x180ea2037: mov rdx, rcx
    rdx = v6200;

    // 0x180ea203a: mov rax, rcx
    rax = v6200;

    // 0x180ea203d: and rax, rsi
    rax = t44;

    // 0x180ea2040: add rcx, 8
    rcx = t45;

    // 0x180ea2044: and rcx, rsi
    rcx = t46;

    // 0x180ea2047: shr rdx, 0x23
    rdx = t47;

    // 0x180ea204e: adc edx, 0
    rdx = t48;

    // 0x180ea2051: shl rdx, 0x23
    rdx = t49;

    // 0x180ea2055: or rdx, rcx
    rdx = t50;

    // 0x180ea2058: mov rsi, rdx
    rsi = v6339;

    // 0x180ea2065: mov r8, r11
    r8 = v5885;

    // 0x180ea2068: xor r8, rax
    r8 = t51;

    // 0x180ea206b: imul r8, rax
    r8 = t52;

    // 0x180ea206f: mov rcx, r8
    rcx = v6359;

    // 0x180ea2072: shr rcx, 0x3c
    rcx = t53;

    // 0x180ea2076: mov r9, r8
    r9 = v6359;

    // 0x180ea2079: shr r9, 0x20
    r9 = t54;

    // 0x180ea207d: shr r9, cl
    r9 = t55;

    // 0x180ea208a: mov rbx, r11
    rbx = v5885;

    // 0x180ea208d: xor rbx, r10
    rbx = t56;

    // 0x180ea2090: imul rbx, r10
    rbx = t57;

    // 0x180ea2094: mov rcx, rbx
    rcx = v6399;

    // 0x180ea2097: shr rcx, 0x3c
    rcx = t58;

    // 0x180ea209b: mov rdx, rbx
    rdx = v6399;

    // 0x180ea209e: shr rdx, 0x20
    rdx = t59;

    // 0x180ea20a2: shr rdx, cl
    rdx = t60;

    // 0x180ea20a5: xor r9, r8
    r9 = t61;

    // 0x180ea20a8: imul r9, rax
    r9 = t62;

    // 0x180ea20ac: xor rdx, rbx
    rdx = t63;

    // 0x180ea20af: imul rdx, r10
    rdx = t64;

    // 0x180ea20bd: mov r10, r11
    r10 = v5885;

    // 0x180ea20c0: xor r10, r8
    r10 = t65;

    // 0x180ea20c3: imul r10, r8
    r10 = t66;

    // 0x180ea20c7: mov rcx, r10
    rcx = v6461;

    // 0x180ea20ca: shr rcx, 0x3c
    rcx = t67;

    // 0x180ea20ce: mov rax, r10
    rax = v6461;

    // 0x180ea20d1: shr rax, 0x20
    rax = t68;

    // 0x180ea20d5: shr rax, cl
    rax = t69;

    // 0x180ea20d8: xor rax, r10
    rax = t70;

    // 0x180ea20db: imul rax, r8
    rax = t71;

    // 0x180ea20df: xor rax, rdx
    rax = t72;

    // 0x180ea20ec: mov r10, r11
    r10 = v5885;

    // 0x180ea20ef: xor r10, r8
    r10 = t73;

    // 0x180ea20f2: imul r10, r8
    r10 = t74;

    // 0x180ea20f6: mov rcx, r10
    rcx = v6519;

    // 0x180ea20f9: shr rcx, 0x3c
    rcx = t75;

    // 0x180ea20fd: mov rbx, r10
    rbx = v6519;

    // 0x180ea2100: shr rbx, 0x20
    rbx = t76;

    // 0x180ea2104: shr rbx, cl
    rbx = t77;

    // 0x180ea2111: xor rcx, rax
    rcx = t78;

    // 0x180ea2114: xor rbx, r10
    rbx = t79;

    // 0x180ea2117: imul rbx, r8
    rbx = t80;

    // 0x180ea211b: xor rbx, rdx
    rbx = t81;

    // 0x180ea2128: xor r8, rbx
    r8 = t82;

    // 0x180ea212b: sub rsi, r14
    rsi = t83;

    // 0x180ea212e: sub rsi, r13
    rsi = v6584;

    // 0x180ea2139: xor r9, rdx
    r9 = t84;

    // 0x180ea214d: add rsi, r9
    rsi = t85;

    // 0x180ea2152: or r8, rcx
    r8 = t86;

    // 0x180ea2155: sete bl
    rbx = t87;

    // 0x180ea2162: mov r10, r11
    r10 = v5885;

    // 0x180ea2165: xor r10, r8
    r10 = t88;

    // 0x180ea2168: imul r10, r8
    r10 = t89;

    // 0x180ea216c: mov rcx, r10
    rcx = v6670;

    // 0x180ea216f: shr rcx, 0x3c
    rcx = t90;

    // 0x180ea2173: mov r15, r10
    r15 = v6670;

    // 0x180ea2176: shr r15, 0x20
    r15 = t91;

    // 0x180ea217a: shr r15, cl
    r15 = t92;

    // 0x180ea217d: xor r15, r10
    r15 = t93;

    // 0x180ea2180: imul r15, r8
    r15 = t94;

    // 0x180ea2184: xor r15, rdx
    r15 = t95;

    // 0x180ea2199: sete cl
    rcx = t96;

    // 0x180ea219c: and ecx, ebx
    rcx = t97;

    // 0x180ea219e: mov rax, rcx
    rax = v6732;

    // 0x180ea21b2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2794;

    // 0x180ea21b9: mov r8, r13
    r8 = v6754;

    // 0x180ea21bc: xor r8, rdx
    r8 = v6752;

    // 0x180ea21c3: mov rcx, r8
    rcx = v6765;

    // 0x180ea21ca: mov r10, r8
    r10 = v6765;

    // 0x180ea21e1: mov r15, r13
    r15 = v6754;

    // 0x180ea21e4: xor r15, rbx
    r15 = v6801;

    // 0x180ea21eb: mov rcx, r15
    rcx = v6812;

    // 0x180ea21f2: mov r8, r15
    r8 = v6812;

    // 0x180ea2207: imul rsi, rax
    rsi = t98;

    // 0x180ea220b: mov r9, r12
    r9 = v2807;

    // 0x180ea2233: sub rdx, rsi
    rdx = t99;

    // 0x180ea2259: mov r15, r13
    r15 = v6754;

    // 0x180ea225c: mov rax, r13
    rax = v6754;

    // 0x180ea225f: xor r15, r10
    r15 = v6946;

    // 0x180ea2266: mov rcx, r15
    rcx = v6959;

    // 0x180ea226d: mov r12, r15
    r12 = v6959;

    // 0x180ea229f: mov r12, r13
    r12 = v6754;

    // 0x180ea22a2: xor r12, r15
    r12 = v7025;

    // 0x180ea22a9: mov rcx, r12
    rcx = v7036;

    // 0x180ea22b0: mov r13, r12
    r13 = v7036;

    // 0x180ea22e2: xor rax, r15
    rax = v7102;

    // 0x180ea22e9: mov rcx, rax
    rcx = v7111;

    // 0x180ea22f0: mov r13, rax
    r13 = v7111;

    // 0x180ea230b: add rdx, rsi
    rdx = v6856;

    // 0x180ea230e: mov rax, r13
    rax = v7151;

    // 0x180ea2311: sub rax, rdx
    rax = t100;

    // 0x180ea231e: add r8, rax
    r8 = t101;

    // 0x180ea2324: mov r10, rdi
    r10 = v5688;

    // 0x180ea233b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2902;

    // 0x180ea233f: xor rdi, rax
    rdi = v7231;

    // 0x180ea2346: mov rcx, rdi
    rcx = v7242;

    // 0x180ea234d: mov rsi, rdi
    rsi = v7242;

    // 0x180ea236d: add r8, rdx
    r8 = v7169;

    // 0x180ea2370: mov rcx, rsi
    rcx = v7282;

    // 0x180ea2373: sub rcx, r8
    rcx = t102;

    // 0x180ea2380: add rax, rcx
    rax = t103;

    // 0x180ea2383: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3277;

    // 0x180ea2392: add rax, r8
    rax = v7304;

    // 0x180ea239f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3450;

    // 0x180ea23a3: mov rbx, rdi
    rbx = v7366;

    // 0x180ea23a6: xor rbx, r10
    rbx = t104;

    // 0x180ea23a9: imul rbx, r10
    rbx = t105;

    // 0x180ea23ad: mov rcx, rbx
    rcx = v7377;

    // 0x180ea23b0: shr rcx, 0x3c
    rcx = t106;

    // 0x180ea23b4: mov rdx, rbx
    rdx = v7377;

    // 0x180ea23b7: shr rdx, 0x20
    rdx = t107;

    // 0x180ea23bb: shr rdx, cl
    rdx = t108;

    // 0x180ea23c8: mov r12, rdi
    r12 = v7366;

    // 0x180ea23cb: xor r12, r15
    r12 = t109;

    // 0x180ea23ce: imul r12, r15
    r12 = t110;

    // 0x180ea23d2: mov rcx, r12
    rcx = v7417;

    // 0x180ea23d5: shr rcx, 0x3c
    rcx = t111;

    // 0x180ea23d9: mov r8, r12
    r8 = v7417;

    // 0x180ea23dc: shr r8, 0x20
    r8 = t112;

    // 0x180ea23e0: shr r8, cl
    r8 = t113;

    // 0x180ea23e3: xor rdx, rbx
    rdx = t114;

    // 0x180ea23e6: imul rdx, r10
    rdx = t115;

    // 0x180ea23ea: xor r8, r12
    r8 = t116;

    // 0x180ea23ed: imul r8, r15
    r8 = t117;

    // 0x180ea23f1: xor rdx, r8
    rdx = t118;

    // 0x180ea23fe: xor rcx, rdx
    rcx = t119;

    // 0x180ea2401: mov rsi, rcx
    rsi = v7477;

    // 0x180ea2415: mov r11, rdi
    r11 = v7366;

    // 0x180ea2418: mov r10, rdi
    r10 = v7366;

    // 0x180ea241b: xor r10, rdx
    r10 = t120;

    // 0x180ea241e: imul r10, rdx
    r10 = t121;

    // 0x180ea2422: mov rcx, r10
    rcx = v7510;

    // 0x180ea2425: shr rcx, 0x3c
    rcx = t122;

    // 0x180ea2429: mov rbx, r10
    rbx = v7510;

    // 0x180ea242c: shr rbx, 0x20
    rbx = t123;

    // 0x180ea2430: shr rbx, cl
    rbx = t124;

    // 0x180ea2433: xor rbx, r10
    rbx = t125;

    // 0x180ea2436: imul rbx, rdx
    rbx = t126;

    // 0x180ea243a: xor rbx, r8
    rbx = t127;

    // 0x180ea2447: xor rcx, rbx
    rcx = t128;

    // 0x180ea244a: mov rdi, rcx
    rdi = v7559;

    // 0x180ea245e: mov r10, r11
    r10 = v7499;

    // 0x180ea2461: mov r15, r11
    r15 = v7499;

    // 0x180ea2464: xor r10, rdx
    r10 = t129;

    // 0x180ea2467: imul r10, rdx
    r10 = t130;

    // 0x180ea246b: mov rcx, r10
    rcx = v7592;

    // 0x180ea246e: shr rcx, 0x3c
    rcx = t131;

    // 0x180ea2472: mov rbx, r10
    rbx = v7592;

    // 0x180ea2475: shr rbx, 0x20
    rbx = t132;

    // 0x180ea2479: shr rbx, cl
    rbx = t133;

    // 0x180ea247c: xor rbx, r10
    rbx = t134;

    // 0x180ea247f: imul rbx, rdx
    rbx = t135;

    // 0x180ea2483: xor rbx, r8
    rbx = t136;

    // 0x180ea2490: xor rcx, rbx
    rcx = t137;

    // 0x180ea2493: mov rdx, rcx
    rdx = v7641;

    // 0x180ea249d: mov r14, qword ptr [rbp - 0x90]
    r14 = v5828;

    // 0x180ea24b4: sub rbx, rax
    rbx = t138;

    // 0x180ea24be: mov r13, rcx
    r13 = v7682;

    // 0x180ea24c5: mov rcx, rdi
    rcx = v7566;

    // 0x180ea24c8: or rcx, rsi
    rcx = t139;

    // 0x180ea24cd: or rcx, rdx
    rcx = t140;

    // 0x180ea24d0: sete dil
    rdi = t141;

    // 0x180ea24de: xor r15, r10
    r15 = t142;

    // 0x180ea24e1: imul r15, r10
    r15 = t143;

    // 0x180ea24e5: mov rcx, r15
    rcx = v7735;

    // 0x180ea24e8: shr rcx, 0x3c
    rcx = t144;

    // 0x180ea24ec: mov r12, r15
    r12 = v7735;

    // 0x180ea24ef: shr r12, 0x20
    r12 = t145;

    // 0x180ea24f3: shr r12, cl
    r12 = t146;

    // 0x180ea24f6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6235;

    // 0x180ea24fa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6263;

    // 0x180ea24fe: add rcx, rdx
    rcx = v7764;

    // 0x180ea2501: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6600;

    // 0x180ea2509: xor r12, r15
    r12 = t147;

    // 0x180ea250c: imul r12, r10
    r12 = t148;

    // 0x180ea2510: xor r12, r8
    r12 = t149;

    // 0x180ea2513: add rbx, rax
    rbx = v7356;

    // 0x180ea2516: sub r12, rbx
    r12 = t150;

    // 0x180ea2523: add rsi, r12
    rsi = t151;

    // 0x180ea252d: mov r12, rdi
    r12 = v7824;

    // 0x180ea2534: mov r10, rcx
    r10 = v7778;

    // 0x180ea254b: mov rax, qword ptr [rbp - 0x18]
    rax = v6049;

    // 0x180ea254f: mov rdi, rax
    rdi = v7878;

    // 0x180ea2552: sub rdi, r10
    rdi = v7880;

    // 0x180ea2559: mov r8, r10
    r8 = v7848;

    // 0x180ea2577: or rax, rdi
    rax = v7906;

    // 0x180ea2584: mov r10, rax
    r10 = v7960;

    // 0x180ea2587: xor r10, r8
    r10 = v7967;

    // 0x180ea258e: mov rcx, r10
    rcx = v7978;

    // 0x180ea2595: mov rdi, r10
    rdi = v7978;

    // 0x180ea25b0: mov r11, rax
    r11 = v7960;

    // 0x180ea25b3: xor r11, r10
    r11 = v8018;

    // 0x180ea25ba: mov rcx, r11
    rcx = v8029;

    // 0x180ea25c1: mov r8, r11
    r8 = v8029;

    // 0x180ea25df: mov r11, rax
    r11 = v7960;

    // 0x180ea25e2: xor r11, r10
    r11 = v8076;

    // 0x180ea25e9: mov rcx, r11
    rcx = v8087;

    // 0x180ea25f0: mov r15, r11
    r15 = v8087;

    // 0x180ea261e: or r8, rcx
    r8 = v8118;

    // 0x180ea262f: mov r11, rax
    r11 = v7960;

    // 0x180ea2632: xor r11, r10
    r11 = v8161;

    // 0x180ea2639: mov rcx, r11
    rcx = v8172;

    // 0x180ea2640: mov r15, r11
    r15 = v8172;

    // 0x180ea2675: mov r11, rax
    r11 = v7960;

    // 0x180ea2678: xor r11, r10
    r11 = v8245;

    // 0x180ea267f: mov rcx, r11
    rcx = v8256;

    // 0x180ea2686: mov r15, r11
    r15 = v8256;

    // 0x180ea26a8: add rsi, rbx
    rsi = v7798;

    // 0x180ea26ab: mov rcx, r15
    rcx = v8305;

    // 0x180ea26ae: sub rcx, rsi
    rcx = t152;

    // 0x180ea26bb: add rdi, rcx
    rdi = t153;

    // 0x180ea26be: add rsi, qword ptr [rbp - 0xe0]
    rsi = t154;

    // 0x180ea26cf: add rcx, rsi
    rcx = t155;

    // 0x180ea26d6: add rcx, rdi
    rcx = v8361;

    // 0x180ea26dd: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3450;

    // 0x180ea26e1: mov rdx, rbx
    rdx = v8392;

    // 0x180ea26e4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3411;

    // 0x180ea26e8: sub rdx, rcx
    rdx = t156;

    // 0x180ea26eb: mov r9, r12
    r9 = v7835;

    // 0x180ea26ee: or r9, r13
    r9 = v7688;

    // 0x180ea26f1: mov rsi, r14
    rsi = v8287;

    // 0x180ea26f4: mov r12, r14
    r12 = v8287;

    // 0x180ea26f7: or rsi, r9
    rsi = v8408;

    // 0x180ea2702: add rdx, rcx
    rdx = v8396;

    // 0x180ea2709: mov r13, qword ptr [rbp - 0x68]
    r13 = v3463;

    // 0x180ea270d: mov esi, r13d
    rsi = t157;

    // 0x180ea2710: and esi, 0xd633a3d6
    rsi = t158;

    // 0x180ea2716: add rsi, rsi
    rsi = t159;

    // 0x180ea2723: add rcx, r13
    rcx = t160;

    // 0x180ea2726: mov r8, rcx
    r8 = v8483;

    // 0x180ea2729: sub rcx, rsi
    rcx = t161;

    // 0x180ea272c: mov r15, qword ptr [rbp - 0x38]
    r15 = v3517;

    // 0x180ea2730: sub rbx, r15
    rbx = t162;

    // 0x180ea2733: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7213;

    // 0x180ea2737: or rdx, qword ptr [rbp - 0xb0]
    rdx = v6732;

    // 0x180ea273e: or rdx, qword ptr [rbp - 0xc0]
    rdx = v8513;

    // 0x180ea2745: or rdx, qword ptr [rbp - 0x40]
    rdx = v8520;

    // 0x180ea2749: mov rdi, rdx
    rdi = v8527;

    // 0x180ea2753: imul rdi, rbx
    rdi = t163;

    // 0x180ea2757: mov r10, r13
    r10 = v8460;

    // 0x180ea2764: and r10, r14
    r10 = t164;

    // 0x180ea2767: and r8, r14
    r8 = t165;

    // 0x180ea276a: mov rsi, r13
    rsi = v8460;

    // 0x180ea276d: shr rsi, 0x23
    rsi = t166;

    // 0x180ea2771: mov r11, r13
    r11 = v8460;

    // 0x180ea2774: shr r11, 0x22
    r11 = t167;

    // 0x180ea2778: and r11d, 0x256bd8d
    r11 = t168;

    // 0x180ea2782: adc esi, 0
    rsi = t169;

    // 0x180ea2785: and rcx, r14
    rcx = t170;

    // 0x180ea278b: sbb esi, r11d
    rsi = t171;

    // 0x180ea278e: add esi, 0x112b5ec6
    rsi = t172;

    // 0x180ea2794: shl rsi, 0x23
    rsi = t173;

    // 0x180ea2798: or rsi, rcx
    rsi = t174;

    // 0x180ea279b: mov rcx, rsi
    rcx = v8652;

    // 0x180ea279e: sub rcx, r15
    rcx = t175;

    // 0x180ea27a1: sub rcx, rdi
    rcx = t176;

    // 0x180ea27a4: mov r8, rbx
    r8 = v8503;

    // 0x180ea27a7: sub r8, rdi
    r8 = t177;

    // 0x180ea27aa: add rdi, r15
    rdi = t178;

    // 0x180ea27b8: add rdi, rcx
    rdi = v8687;

    // 0x180ea27bb: sub r8, rcx
    r8 = v8679;

    // 0x180ea27be: mov r14, r12
    r14 = v8417;

    // 0x180ea27c5: add r8, rdi
    r8 = v8710;

    // 0x180ea27cc: mov rcx, r13
    rcx = v8460;

    // 0x180ea27cf: mov r8, qword ptr [rbp - 0x120]
    r8 = v5640;

    // 0x180ea27d6: sub rcx, r8
    rcx = t179;

    // 0x180ea27e3: add rcx, rdi
    rcx = t180;

    // 0x180ea27e6: mov r13, rdx
    r13 = v8527;

    // 0x180ea27e9: imul r13, rcx
    r13 = t181;

    // 0x180ea27ed: add r8, r13
    r8 = t182;

    // 0x180ea27f0: mov r10, r8
    r10 = v8779;

    // 0x180ea27f3: mov r8, qword ptr [rbp - 0x18]
    r8 = v6049;

    // 0x180ea27f7: sub r8, r10
    r8 = t183;

    // 0x180ea27fa: add r8, rdi
    r8 = t184;

    // 0x180ea27fd: sub rcx, r13
    rcx = t185;

    // 0x180ea2800: add r13, qword ptr [rbp - 0x98]
    r13 = t186;

    // 0x180ea280b: sub rcx, r8
    rcx = v8807;

    // 0x180ea280e: add r13, r8
    r13 = v8815;

    // 0x180ea2815: add r13, rcx
    r13 = v8835;

    // 0x180ea2818: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7778;

    // 0x180ea281c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3476;

    // 0x180ea2820: sub rdx, rcx
    rdx = t187;

    // 0x180ea2823: mov r9, qword ptr [rbp - 0x48]
    r9 = v8419;

    // 0x180ea282b: add rdx, rcx
    rdx = v8857;

    // 0x180ea2832: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7641;

    // 0x180ea2839: or rdx, qword ptr [rbp - 0xf8]
    rdx = t188;

    // 0x180ea2840: mov r11, qword ptr [rbp - 0x80]
    r11 = v3489;

    // 0x180ea2844: sub r11, rsi
    r11 = t189;

    // 0x180ea2859: mov bl, byte ptr [rbp - 2]
    rbx = t190;

    // 0x180ea285c: mov ecx, ebx
    rcx = t191;

    // 0x180ea285e: or cl, dil
    rcx = t192;

    // 0x180ea2861: or rdx, qword ptr [rbp - 0x100]
    rdx = t193;

    // 0x180ea2868: setne dl
    rdx = t194;

    // 0x180ea286b: or dl, bl
    rdx = t195;

    // 0x180ea286d: and dl, cl
    rdx = t196;

    // 0x180ea286f: movzx edx, dl
    rdx = t197;

    // 0x180ea2872: or edx, r14d
    rdx = t197;

    // 0x180ea287f: mov r10, rax
    r10 = v7960;

    // 0x180ea2882: xor r10, r8
    r10 = v8979;

    // 0x180ea2889: mov rcx, r10
    rcx = v8990;

    // 0x180ea2890: mov rdi, r10
    rdi = v8990;

    // 0x180ea289a: mov rcx, r11
    rcx = v8903;

    // 0x180ea289d: imul rcx, rdx
    rcx = t198;

    // 0x180ea28a1: add rcx, rsi
    rcx = t199;

    // 0x180ea28b9: xor rax, rsi
    rax = v9055;

    // 0x180ea28c0: mov rcx, rax
    rcx = v9064;

    // 0x180ea28c7: mov r8, rax
    r8 = v9064;

    // 0x180ea28f5: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3294;

    // 0x180ea28fc: mov rax, r8
    rax = v9130;

    // 0x180ea2913: mov rdi, r8
    rdi = v9130;

    // 0x180ea293f: add r15, r8
    r15 = v9130;

    // 0x180ea2942: mov rax, qword ptr [rbp - 0x88]
    rax = v3502;

    // 0x180ea2949: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6049;

    // 0x180ea294d: sub rax, rcx
    rax = v9224;

    // 0x180ea2950: imul rax, rdx
    rax = t200;

    // 0x180ea2954: add rax, rcx
    rax = v9236;

    // 0x180ea2968: mov r11, qword ptr [rbp - 0x118]
    r11 = v2807;

    // 0x180ea297f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3389;

    // 0x180ea2986: add rsi, rcx
    rsi = t201;

    // 0x180ea2989: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2870;

    // 0x180ea298d: or r12, rdi
    r12 = v9290;

    // 0x180ea2990: mov rbx, r12
    rbx = v9292;

    // 0x180ea2993: mov r8, qword ptr [rbp - 0x20]
    r8 = v7213;

    // 0x180ea2997: or rbx, r8
    rbx = v9299;

    // 0x180ea299e: mov r10, qword ptr [rbp - 0x40]
    r10 = v7334;

    // 0x180ea29a2: mov rdx, r10
    rdx = v9321;

    // 0x180ea29a5: or rdx, rbx
    rdx = v9303;

    // 0x180ea29a8: imul rdx, rsi
    rdx = v9282;

    // 0x180ea29ac: add rcx, qword ptr [rbp - 0x68]
    rcx = t202;

    // 0x180ea29b0: sub rcx, rdx
    rcx = t203;

    // 0x180ea29b3: add rdx, rax
    rdx = t204;

    // 0x180ea29c0: add rax, rdx
    rax = t205;

    // 0x180ea29c7: add rax, rcx
    rax = v9362;

    // 0x180ea29db: mov rdx, r11
    rdx = v9261;

    // 0x180ea29de: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3517;

    // 0x180ea29e2: sub rsi, rax
    rsi = t206;

    // 0x180ea29ef: add rcx, rsi
    rcx = t207;

    // 0x180ea29f2: mov r11, qword ptr [rbp - 0x58]
    r11 = v7682;

    // 0x180ea29f6: or r12, r11
    r12 = v9292;

    // 0x180ea29f9: or r12, r8
    r12 = v9426;

    // 0x180ea29fc: mov rsi, r8
    rsi = v9301;

    // 0x180ea29ff: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7824;

    // 0x180ea2a03: or r12, rbx
    r12 = v9433;

    // 0x180ea2a06: or r12, r10
    r12 = v9444;

    // 0x180ea2a10: or r12, r14
    r12 = v9451;

    // 0x180ea2a13: imul r12, rcx
    r12 = v9416;

    // 0x180ea2a24: add rcx, r12
    rcx = t208;

    // 0x180ea2a38: mov rax, qword ptr [rbp - 0x158]
    rax = v3530;

    // 0x180ea2a4c: mov r9, qword ptr [rbp - 0x160]
    r9 = v3543;

    // 0x180ea2a72: mov r8, qword ptr [rbp - 0x168]
    r8 = v3178;

    // 0x180ea2a96: or rax, rsi
    rax = v9601;

    // 0x180ea2a99: or rax, rbx
    rax = v9608;

    // 0x180ea2a9c: or rax, r8
    rax = v9615;

    // 0x180ea2a9f: or rax, r14
    rax = v9622;

    // 0x180ea2aa2: imul r9, rax
    r9 = v9550;

    // 0x180ea2aa6: mul rdx
    rax = v9542;

    // 0x180ea2aa9: add rdx, r9
    rdx = v9636;

    // 0x180ea2ad0: mov r11, qword ptr [rbp - 0x60]
    r11 = v7778;

    // 0x180ea2b07: mov rdx, r11
    rdx = v9700;

    // 0x180ea2baa: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2792;

    // 0x180ea2bb1: mov r8, qword ptr [rbp - 0x10]
    r8 = v8373;

    // 0x180ea2bb8: mov r8, qword ptr [rbp - 0x28]
    r8 = v8441;

    // 0x180ea2bc0: mov r8, qword ptr [rbp - 0x78]
    r8 = v8732;

    // 0x180ea2bcf: mov r8, qword ptr [rbp - 0x30]
    r8 = v8873;

    // 0x180ea2bda: mov r8, qword ptr [rbp - 0x80]
    r8 = v9025;

    // 0x180ea2bec: mov r8, qword ptr [rbp - 0x88]
    r8 = v9240;

    // 0x180ea2bfa: mov r8, qword ptr [rbp - 0x68]
    r8 = v9374;

    // 0x180ea2c05: mov r8, qword ptr [rbp - 0x38]
    r8 = v9490;

    // 0x180ea2c10: mov r8, qword ptr [rbp - 0x70]
    r8 = v9671;

    // 0x180ea2c22: mov r12, rdx
    r12 = v10042;

    // 0x180ea2c85: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2794;

    // 0x180ea2c8f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v8527;

    // 0x180ea2c96: imul rdi, rdx
    rdi = t209;

    // 0x180ea2c9a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5749;

    // 0x180ea2ca4: sub rsi, rdi
    rsi = t210;

    // 0x180ea2cb1: add rsi, rax
    rsi = t211;

    // 0x180ea2cbc: lea rax, [rdi + rcx]
    rax = t212;

    // 0x180ea2cc0: mov rcx, rdx
    rcx = v10321;

    // 0x180ea2cc3: sub rcx, rdi
    rcx = t213;

    // 0x180ea2cc6: add rax, rsi
    rax = v10367;

    // 0x180ea2cc9: sub rcx, rsi
    rcx = v10371;

    // 0x180ea2ccc: mov r11, qword ptr [rbp - 0xe8]
    r11 = v8726;

    // 0x180ea2cd7: add rcx, rax
    rcx = v10379;

    // 0x180ea2cec: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3556;

    // 0x180ea2cf3: imul rax, rdx
    rax = t214;

    // 0x180ea2d01: add rdx, rcx
    rdx = t215;

    // 0x180ea2d04: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9303;

    // 0x180ea2d08: imul rsi, rdx
    rsi = v10430;

    // 0x180ea2d0c: sub rax, rsi
    rax = t216;

    // 0x180ea2d0f: add rax, rcx
    rax = t217;

    // 0x180ea2d12: mov r9, qword ptr [rbp - 0x40]
    r9 = v7334;

    // 0x180ea2d1a: sub rdx, rsi
    rdx = t218;

    // 0x180ea2d1d: sub rdx, rax
    rdx = v10466;

    // 0x180ea2d25: add rax, rsi
    rax = v10440;

    // 0x180ea2d32: add rcx, rax
    rcx = t219;

    // 0x180ea2d35: add rcx, rdx
    rcx = v10496;

    // 0x180ea2d4a: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6615;

    // 0x180ea2d51: sub rax, rcx
    rax = t220;

    // 0x180ea2d54: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6888;

    // 0x180ea2d5f: add rax, rcx
    rax = v10525;

    // 0x180ea2d62: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7151;

    // 0x180ea2d69: sub rdx, rax
    rdx = t221;

    // 0x180ea2d76: add rcx, rdx
    rcx = t222;

    // 0x180ea2d79: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7213;

    // 0x180ea2d81: add rcx, rax
    rcx = v10541;

    // 0x180ea2d84: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7282;

    // 0x180ea2d8b: sub rdx, rcx
    rdx = t223;

    // 0x180ea2d98: add rax, rdx
    rax = t224;

    // 0x180ea2d9f: add rax, rcx
    rax = v10575;

    // 0x180ea2da2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8305;

    // 0x180ea2da9: sub rdx, rax
    rdx = t225;

    // 0x180ea2db6: add rcx, rdx
    rcx = t226;

    // 0x180ea2dbd: add rax, qword ptr [rbp - 0xe0]
    rax = t227;

    // 0x180ea2dce: add rdx, rax
    rdx = t228;

    // 0x180ea2dd1: add rdx, rcx
    rdx = v10649;

    // 0x180ea2de6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6732;

    // 0x180ea2ded: imul rax, rdx
    rax = t229;

    // 0x180ea2dfb: imul rcx, rdx
    rcx = t230;

    // 0x180ea2e09: add rdx, rcx
    rdx = t231;

    // 0x180ea2e10: sub rcx, rdx
    rcx = v10686;

    // 0x180ea2e1d: add rsi, rcx
    rsi = t232;

    // 0x180ea2e24: sub rcx, rsi
    rcx = v10704;

    // 0x180ea2e31: lea rdi, [rcx + r8]
    rdi = t233;

    // 0x180ea2e39: sub rcx, rdi
    rcx = v10726;

    // 0x180ea2e46: add r9, rcx
    r9 = t234;

    // 0x180ea2e4e: sub rcx, r9
    rcx = v10742;

    // 0x180ea2e5b: add r10, rcx
    r10 = t235;

    // 0x180ea2e63: sub rcx, r10
    rcx = v10764;

    // 0x180ea2e66: add rcx, r8
    rcx = t236;

    // 0x180ea2e6d: add rax, qword ptr [rbp - 0xd8]
    rax = t237;

    // 0x180ea2e74: add rax, rdx
    rax = v10806;

    // 0x180ea2e77: add rax, rsi
    rax = v10814;

    // 0x180ea2e7a: add rax, rdi
    rax = v10822;

    // 0x180ea2e7d: add rax, r9
    rax = v10830;

    // 0x180ea2e80: add rax, r10
    rax = v10838;

    // 0x180ea2e83: add rax, rcx
    rax = v10846;

    // 0x180ea2e86: add rax, qword ptr [rbp - 0x10]
    rax = t238;

    // 0x180ea2e94: add rcx, rax
    rcx = t239;

    // 0x180ea2e9e: pop rbp
    rbp = v2057;

    // 0x1803c860a: mov rsp, r12
    rsp = v10194;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10057;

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
    rcx = v10070;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8847;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10094;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10107;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10131;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10144;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10157;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10401;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10504;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c861a: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee7f = t247;
    *(uint8_t*)0x7fff001fee7e = t248;
    *(uint8_t*)0x7fff001fee7d = t249;
    *(uint8_t*)0x7fff001fee7c = t250;
    *(uint8_t*)0x7fff001fee7b = t251;
    *(uint8_t*)0x7fff001fee7a = t252;
    *(uint8_t*)0x7fff001fee79 = t253;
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
    *(uint8_t*)0x7fff001fee27 = t254;
    *(uint8_t*)0x7fff001fee26 = t255;
    *(uint8_t*)0x7fff001fee25 = t256;
    *(uint8_t*)0x7fff001fee24 = t257;
    *(uint8_t*)0x7fff001fee23 = t258;
    *(uint8_t*)0x7fff001fee22 = t259;
    *(uint8_t*)0x7fff001fee21 = t260;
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
    *(uint8_t*)0x7fff001feebf = t261;
    *(uint8_t*)0x7fff001feebe = t262;
    *(uint8_t*)0x7fff001feebd = t263;
    *(uint8_t*)0x7fff001feebc = t264;
    *(uint8_t*)0x7fff001feebb = t265;
    *(uint8_t*)0x7fff001feeba = t266;
    *(uint8_t*)0x7fff001feeb9 = t267;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t268;
    *(uint8_t*)0x7fff001feec6 = t269;
    *(uint8_t*)0x7fff001feec5 = t270;
    *(uint8_t*)0x7fff001feec4 = t271;
    *(uint8_t*)0x7fff001feec3 = t272;
    *(uint8_t*)0x7fff001feec2 = t273;
    *(uint8_t*)0x7fff001feec1 = t274;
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
    *(uint8_t*)0x7fff001feee7 = t275;
    *(uint8_t*)0x7fff001feee6 = t276;
    *(uint8_t*)0x7fff001feee5 = t277;
    *(uint8_t*)0x7fff001feee4 = t278;
    *(uint8_t*)0x7fff001feee3 = t279;
    *(uint8_t*)0x7fff001feee2 = t280;
    *(uint8_t*)0x7fff001feee1 = t281;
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
    *(uint8_t*)0x7fff001feeff = t282;
    *(uint8_t*)0x7fff001feefe = t283;
    *(uint8_t*)0x7fff001feefd = t284;
    *(uint8_t*)0x7fff001feefc = t285;
    *(uint8_t*)0x7fff001feefb = t286;
    *(uint8_t*)0x7fff001feefa = t287;
    *(uint8_t*)0x7fff001feef9 = t288;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t289;
    *(uint8_t*)0x7fff001fef0e = t290;
    *(uint8_t*)0x7fff001fef0d = t291;
    *(uint8_t*)0x7fff001fef0c = t292;
    *(uint8_t*)0x7fff001fef0b = t293;
    *(uint8_t*)0x7fff001fef0a = t294;
    *(uint8_t*)0x7fff001fef09 = t295;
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
    *(uint8_t*)0x7fff001fef37 = t296;
    *(uint8_t*)0x7fff001fef36 = t297;
    *(uint8_t*)0x7fff001fef35 = t298;
    *(uint8_t*)0x7fff001fef34 = t299;
    *(uint8_t*)0x7fff001fef33 = t300;
    *(uint8_t*)0x7fff001fef32 = t301;
    *(uint8_t*)0x7fff001fef31 = t302;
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
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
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
    *(uint8_t*)0x7fff001fef7f = t310;
    *(uint8_t*)0x7fff001fef7e = t311;
    *(uint8_t*)0x7fff001fef7d = t312;
    *(uint8_t*)0x7fff001fef7c = t313;
    *(uint8_t*)0x7fff001fef7b = t314;
    *(uint8_t*)0x7fff001fef7a = t315;
    *(uint8_t*)0x7fff001fef79 = t316;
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
    *(uint8_t*)0x7fff001fefbf = t317;
    *(uint8_t*)0x7fff001fefbe = t318;
    *(uint8_t*)0x7fff001fefbd = t319;
    *(uint8_t*)0x7fff001fefbc = t320;
    *(uint8_t*)0x7fff001fefbb = t321;
    *(uint8_t*)0x7fff001fefba = t322;
    *(uint8_t*)0x7fff001fefb9 = t323;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b41cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801b17b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801b17c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ea149b: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ea14b1: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x180ea14ca: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5a36df5fee3bd1f3;

    // 0x180ea14cd: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180ea14dd: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcec8934502cce200;

    // 0x180ea14e3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2840;

    // 0x180ea14f6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcec8934502cce1ff;

    // 0x180ea14fc: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2870;

    // 0x180ea150d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5a36df5fee3bd1f4;

    // 0x180ea158c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3019;

    // 0x180ea15ac: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea15b2: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x180ea15c5: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2902;

    // 0x180ea15eb: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3013;

    // 0x180ea15fb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea1605: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3178;

    // 0x180ea1645: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea1650: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x180ea16a6: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x180ea16c2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xb4;
    *(uint8_t*)0x7fff001fed56 = 0xbc;
    *(uint8_t*)0x7fff001fed55 = 0x7b;
    *(uint8_t*)0x7fff001fed54 = 0x42;
    *(uint8_t*)0x7fff001fed53 = 0x2d;
    *(uint8_t*)0x7fff001fed52 = 0x6c;
    *(uint8_t*)0x7fff001fed51 = 0xe9;
    *(uint64_t*)0x7fff001fed50 = v3398;

    // 0x180ea16cd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t324;
    *(uint8_t*)0x7fff001fee0e = t325;
    *(uint8_t*)0x7fff001fee0d = t326;
    *(uint8_t*)0x7fff001fee0c = t327;
    *(uint8_t*)0x7fff001fee0b = t328;
    *(uint8_t*)0x7fff001fee0a = t329;
    *(uint8_t*)0x7fff001fee09 = t330;
    *(uint64_t*)0x7fff001fee08 = v3411;

    // 0x180ea16d5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
    *(uint64_t*)0x7fff001fee20 = v3424;

    // 0x180ea16dd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v3437;

    // 0x180ea16e8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t338;
    *(uint8_t*)0x7fff001fedbe = t339;
    *(uint8_t*)0x7fff001fedbd = t340;
    *(uint8_t*)0x7fff001fedbc = t341;
    *(uint8_t*)0x7fff001fedbb = t342;
    *(uint8_t*)0x7fff001fedba = t343;
    *(uint8_t*)0x7fff001fedb9 = t344;
    *(uint64_t*)0x7fff001fedb8 = v3450;

    // 0x180ea16f3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t345;
    *(uint8_t*)0x7fff001fedce = t346;
    *(uint8_t*)0x7fff001fedcd = t347;
    *(uint8_t*)0x7fff001fedcc = t348;
    *(uint8_t*)0x7fff001fedcb = t349;
    *(uint8_t*)0x7fff001fedca = t350;
    *(uint8_t*)0x7fff001fedc9 = t351;
    *(uint64_t*)0x7fff001fedc8 = v3463;

    // 0x180ea16fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t352;
    *(uint8_t*)0x7fff001fee06 = t353;
    *(uint8_t*)0x7fff001fee05 = t354;
    *(uint8_t*)0x7fff001fee04 = t355;
    *(uint8_t*)0x7fff001fee03 = t356;
    *(uint8_t*)0x7fff001fee02 = t357;
    *(uint8_t*)0x7fff001fee01 = t358;
    *(uint64_t*)0x7fff001fee00 = v3476;

    // 0x180ea1709: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t359;
    *(uint8_t*)0x7fff001fedb6 = t360;
    *(uint8_t*)0x7fff001fedb5 = t361;
    *(uint8_t*)0x7fff001fedb4 = t362;
    *(uint8_t*)0x7fff001fedb3 = t363;
    *(uint8_t*)0x7fff001fedb2 = t364;
    *(uint8_t*)0x7fff001fedb1 = t365;
    *(uint64_t*)0x7fff001fedb0 = v3489;

    // 0x180ea1714: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t366;
    *(uint8_t*)0x7fff001fedae = t367;
    *(uint8_t*)0x7fff001fedad = t368;
    *(uint8_t*)0x7fff001fedac = t369;
    *(uint8_t*)0x7fff001fedab = t370;
    *(uint8_t*)0x7fff001fedaa = t371;
    *(uint8_t*)0x7fff001feda9 = t372;
    *(uint64_t*)0x7fff001feda8 = v3502;

    // 0x180ea1729: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t373;
    *(uint8_t*)0x7fff001fedfe = t374;
    *(uint8_t*)0x7fff001fedfd = t375;
    *(uint8_t*)0x7fff001fedfc = t376;
    *(uint8_t*)0x7fff001fedfb = t377;
    *(uint8_t*)0x7fff001fedfa = t378;
    *(uint8_t*)0x7fff001fedf9 = t379;
    *(uint64_t*)0x7fff001fedf8 = v3517;

    // 0x180ea1734: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3530;

    // 0x180ea1742: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3543;

    // 0x180ea1750: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t380;
    *(uint8_t*)0x7fff001fed66 = t381;
    *(uint8_t*)0x7fff001fed65 = t382;
    *(uint8_t*)0x7fff001fed64 = t383;
    *(uint8_t*)0x7fff001fed63 = t384;
    *(uint8_t*)0x7fff001fed62 = t385;
    *(uint8_t*)0x7fff001fed61 = t386;
    *(uint64_t*)0x7fff001fed60 = v3556;

    // 0x180ea1761: mov qword ptr [rbx + rdx], r10
    *(uint8_t*)0x7fff001fecb7 = t387;
    *(uint8_t*)0x7fff001fecb6 = t388;
    *(uint8_t*)0x7fff001fecb5 = t389;
    *(uint8_t*)0x7fff001fecb4 = t390;
    *(uint8_t*)0x7fff001fecb3 = t391;
    *(uint8_t*)0x7fff001fecb2 = t392;
    *(uint8_t*)0x7fff001fecb1 = t393;
    *(uint64_t*)0x7fff001fecb0 = v3391;

    // 0x180ea17c4: mov qword ptr [r10 + rdx], rbx
    *(uint8_t*)0x7fff001fecb7 = t394;
    *(uint8_t*)0x7fff001fecb6 = t395;
    *(uint8_t*)0x7fff001fecb5 = t396;
    *(uint8_t*)0x7fff001fecb4 = t397;
    *(uint8_t*)0x7fff001fecb3 = t398;
    *(uint8_t*)0x7fff001fecb2 = t399;
    *(uint8_t*)0x7fff001fecb1 = t400;
    *(uint64_t*)0x7fff001fecb0 = v3672;

    // 0x180ea1824: mov qword ptr [r10 + rdx], rbx
    *(uint8_t*)0x7fff001fecb7 = t401;
    *(uint8_t*)0x7fff001fecb6 = t402;
    *(uint8_t*)0x7fff001fecb5 = t403;
    *(uint8_t*)0x7fff001fecb4 = t404;
    *(uint8_t*)0x7fff001fecb3 = t405;
    *(uint8_t*)0x7fff001fecb2 = t406;
    *(uint8_t*)0x7fff001fecb1 = t407;
    *(uint64_t*)0x7fff001fecb0 = v3780;

    // 0x180ea1857: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3294;

    // 0x180ea188b: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fecb7 = t408;
    *(uint8_t*)0x7fff001fecb6 = t409;
    *(uint8_t*)0x7fff001fecb5 = t410;
    *(uint8_t*)0x7fff001fecb4 = t411;
    *(uint8_t*)0x7fff001fecb3 = t412;
    *(uint8_t*)0x7fff001fecb2 = t413;
    *(uint8_t*)0x7fff001fecb1 = t414;
    *(uint64_t*)0x7fff001fecb0 = v3899;

    // 0x180ea194d: mov qword ptr [r10 + rcx], r15
    *(uint8_t*)0x7fff001fecb7 = t415;
    *(uint8_t*)0x7fff001fecb6 = t416;
    *(uint8_t*)0x7fff001fecb5 = t417;
    *(uint8_t*)0x7fff001fecb4 = t418;
    *(uint8_t*)0x7fff001fecb3 = t419;
    *(uint8_t*)0x7fff001fecb2 = t420;
    *(uint8_t*)0x7fff001fecb1 = t421;
    *(uint64_t*)0x7fff001fecb0 = v4097;

    // 0x180ea19cd: mov qword ptr [rbx + r10], rcx
    *(uint8_t*)0x7fff001fecb7 = t422;
    *(uint8_t*)0x7fff001fecb6 = t423;
    *(uint8_t*)0x7fff001fecb5 = t424;
    *(uint8_t*)0x7fff001fecb4 = t425;
    *(uint8_t*)0x7fff001fecb3 = t426;
    *(uint8_t*)0x7fff001fecb2 = t427;
    *(uint8_t*)0x7fff001fecb1 = t428;
    *(uint64_t*)0x7fff001fecb0 = v4264;

    // 0x180ea1a61: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001fecb7 = t429;
    *(uint8_t*)0x7fff001fecb6 = t430;
    *(uint8_t*)0x7fff001fecb5 = t431;
    *(uint8_t*)0x7fff001fecb4 = t432;
    *(uint8_t*)0x7fff001fecb3 = t433;
    *(uint8_t*)0x7fff001fecb2 = t434;
    *(uint8_t*)0x7fff001fecb1 = t435;
    *(uint64_t*)0x7fff001fecb0 = v4435;

    // 0x180ea1aee: mov qword ptr [r10 + rcx], rax
    *(uint8_t*)0x7fff001fecb7 = t436;
    *(uint8_t*)0x7fff001fecb6 = t437;
    *(uint8_t*)0x7fff001fecb5 = t438;
    *(uint8_t*)0x7fff001fecb4 = t439;
    *(uint8_t*)0x7fff001fecb3 = t440;
    *(uint8_t*)0x7fff001fecb2 = t441;
    *(uint8_t*)0x7fff001fecb1 = t442;
    *(uint64_t*)0x7fff001fecb0 = v4602;

    // 0x180ea1b7e: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecb7 = t443;
    *(uint8_t*)0x7fff001fecb6 = t444;
    *(uint8_t*)0x7fff001fecb5 = t445;
    *(uint8_t*)0x7fff001fecb4 = t446;
    *(uint8_t*)0x7fff001fecb3 = t447;
    *(uint8_t*)0x7fff001fecb2 = t448;
    *(uint8_t*)0x7fff001fecb1 = t449;
    *(uint64_t*)0x7fff001fecb0 = v4771;

    // 0x180ea1c0f: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecb7 = t450;
    *(uint8_t*)0x7fff001fecb6 = t451;
    *(uint8_t*)0x7fff001fecb5 = t452;
    *(uint8_t*)0x7fff001fecb4 = t453;
    *(uint8_t*)0x7fff001fecb3 = t454;
    *(uint8_t*)0x7fff001fecb2 = t455;
    *(uint8_t*)0x7fff001fecb1 = t456;
    *(uint64_t*)0x7fff001fecb0 = v4940;

    // 0x180ea1c88: mov ecx, edi
    *(bytes<0>*)<sym> = t457;

    // 0x180ea1c8a: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t458;
    *(uint8_t*)0x7fff001fecee = t459;
    *(uint8_t*)0x7fff001feced = t460;
    *(uint8_t*)0x7fff001fecec = t461;
    *(uint8_t*)0x7fff001feceb = t462;
    *(uint8_t*)0x7fff001fecea = t463;
    *(uint8_t*)0x7fff001fece9 = t464;
    *(uint64_t*)0x7fff001fece8 = v3389;

    // 0x180ea1cac: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001fecb7 = t465;
    *(uint8_t*)0x7fff001fecb6 = t466;
    *(uint8_t*)0x7fff001fecb5 = t467;
    *(uint8_t*)0x7fff001fecb4 = t468;
    *(uint8_t*)0x7fff001fecb3 = t469;
    *(uint8_t*)0x7fff001fecb2 = t470;
    *(uint8_t*)0x7fff001fecb1 = t471;
    *(uint64_t*)0x7fff001fecb0 = v5123;

    // 0x180ea1d4c: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fecb7 = t472;
    *(uint8_t*)0x7fff001fecb6 = t473;
    *(uint8_t*)0x7fff001fecb5 = t474;
    *(uint8_t*)0x7fff001fecb4 = t475;
    *(uint8_t*)0x7fff001fecb3 = t476;
    *(uint8_t*)0x7fff001fecb2 = t477;
    *(uint8_t*)0x7fff001fecb1 = t478;
    *(uint64_t*)0x7fff001fecb0 = v5316;

    // 0x180ea1d71: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x180ea1daf: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3277;

    // 0x180ea1e10: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecb7 = t479;
    *(uint8_t*)0x7fff001fecb6 = t480;
    *(uint8_t*)0x7fff001fecb5 = t481;
    *(uint8_t*)0x7fff001fecb4 = t482;
    *(uint8_t*)0x7fff001fecb3 = t483;
    *(uint8_t*)0x7fff001fecb2 = t484;
    *(uint8_t*)0x7fff001fecb1 = t485;
    *(uint64_t*)0x7fff001fecb0 = v5553;

    // 0x180ea1e79: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xe8;
    *(uint8_t*)0x7fff001fed16 = 0xad;
    *(uint8_t*)0x7fff001fed15 = 0x6c;
    *(uint8_t*)0x7fff001fed14 = 0x42;
    *(uint8_t*)0x7fff001fed13 = 0x1c;
    *(uint8_t*)0x7fff001fed12 = 0xfa;
    *(uint8_t*)0x7fff001fed11 = 0xea;
    *(uint64_t*)0x7fff001fed10 = v5640;

    // 0x180ea1ec8: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xea;
    *(uint8_t*)0x7fff001fece6 = 0xfb;
    *(uint8_t*)0x7fff001fece5 = 0x99;
    *(uint8_t*)0x7fff001fece4 = 0x20;
    *(uint8_t*)0x7fff001fece3 = 0xc2;
    *(uint8_t*)0x7fff001fece2 = 0x70;
    *(uint8_t*)0x7fff001fece1 = 0x1a;
    *(uint64_t*)0x7fff001fece0 = v5749;

    // 0x180ea1f0d: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5832;

    // 0x180ea1f17: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v5816;

    // 0x180ea1f1b: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t486;

    // 0x180ea1f24: and eax, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x180ea1f32: cmp eax, 8
    *(bytes<0>*)<sym> = t488;

    // 0x180ea1f38: add ecx, edx
    *(bytes<0>*)<sym> = t489;

    // 0x180ea1f4e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t490;

    // 0x180ea1f58: and r10d, edx
    *(bytes<0>*)<sym> = t491;

    // 0x180ea1f5b: add r10d, esi
    *(bytes<0>*)<sym> = t492;

    // 0x180ea1fbf: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v5828;

    // 0x180ea1fdc: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6049;

    // 0x180ea1fe9: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x20;

    // 0x180ea2002: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea2007: mov qword ptr [rax + r13], rsi
    *(uint8_t*)0x7fff001fecb7 = t493;
    *(uint8_t*)0x7fff001fecb6 = t494;
    *(uint8_t*)0x7fff001fecb5 = t495;
    *(uint8_t*)0x7fff001fecb4 = t496;
    *(uint8_t*)0x7fff001fecb3 = t497;
    *(uint8_t*)0x7fff001fecb2 = t498;
    *(uint8_t*)0x7fff001fecb1 = t499;
    *(uint64_t*)0x7fff001fecb0 = v6017;

    // 0x180ea201e: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v6235;

    // 0x180ea2029: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6263;

    // 0x180ea204b: cmp rcx, rax
    *(bytes<0>*)<sym> = t500;

    // 0x180ea204e: adc edx, 0
    *(bytes<0>*)<sym> = t501;

    // 0x180ea2135: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6600;

    // 0x180ea213c: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t502;
    *(uint8_t*)0x7fff001fecf6 = t503;
    *(uint8_t*)0x7fff001fecf5 = t504;
    *(uint8_t*)0x7fff001fecf4 = t505;
    *(uint8_t*)0x7fff001fecf3 = t506;
    *(uint8_t*)0x7fff001fecf2 = t507;
    *(uint8_t*)0x7fff001fecf1 = t508;
    *(uint64_t*)0x7fff001fecf0 = v6615;

    // 0x180ea2191: cmp r15, rcx
    *(bytes<0>*)<sym> = t509;

    // 0x180ea219c: and ecx, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x180ea21a1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t511;
    *(uint8_t*)0x7fff001fed86 = t512;
    *(uint8_t*)0x7fff001fed85 = t513;
    *(uint8_t*)0x7fff001fed84 = t514;
    *(uint8_t*)0x7fff001fed83 = t515;
    *(uint8_t*)0x7fff001fed82 = t516;
    *(uint8_t*)0x7fff001fed81 = t517;
    *(uint64_t*)0x7fff001fed80 = v6732;

    // 0x180ea2213: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x44;

    // 0x180ea2219: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x17;
    *(uint8_t*)0x7fff001fed1e = 0x66;
    *(uint8_t*)0x7fff001fed1d = 0x25;
    *(uint8_t*)0x7fff001fed1c = 0xe1;
    *(uint8_t*)0x7fff001fed1b = 0x73;
    *(uint8_t*)0x7fff001fed1a = 0x12;
    *(uint8_t*)0x7fff001fed19 = 0x46;
    *(uint64_t*)0x7fff001fed18 = v2807;

    // 0x180ea2222: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6888;

    // 0x180ea2249: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe9abd6217a74cd1f;

    // 0x180ea228e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf7e371820ee0e7e7;

    // 0x180ea22d1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe7634f42a05cb1eb;

    // 0x180ea2304: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0xcd;
    *(uint8_t*)0x7fff001fed06 = 0xfc;
    *(uint8_t*)0x7fff001fed05 = 0xa8;
    *(uint8_t*)0x7fff001fed04 = 0x7a;
    *(uint8_t*)0x7fff001fed03 = 0xa4;
    *(uint8_t*)0x7fff001fed02 = 0xe0;
    *(uint8_t*)0x7fff001fed01 = 0x64;
    *(uint64_t*)0x7fff001fed00 = v7151;

    // 0x180ea232d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7213;

    // 0x180ea2362: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x7a;
    *(uint8_t*)0x7fff001fed0e = 0xb5;
    *(uint8_t*)0x7fff001fed0d = 0x2b;
    *(uint8_t*)0x7fff001fed0c = 0xb6;
    *(uint8_t*)0x7fff001fed0b = 0x49;
    *(uint8_t*)0x7fff001fed0a = 0x87;
    *(uint8_t*)0x7fff001fed09 = 0x49;
    *(uint64_t*)0x7fff001fed08 = v7282;

    // 0x180ea238a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7334;

    // 0x180ea2404: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t518;
    *(uint8_t*)0x7fff001fed36 = t519;
    *(uint8_t*)0x7fff001fed35 = t520;
    *(uint8_t*)0x7fff001fed34 = t521;
    *(uint8_t*)0x7fff001fed33 = t522;
    *(uint8_t*)0x7fff001fed32 = t523;
    *(uint8_t*)0x7fff001fed31 = t524;
    *(uint64_t*)0x7fff001fed30 = v7477;

    // 0x180ea244d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t525;
    *(uint8_t*)0x7fff001fed3e = t526;
    *(uint8_t*)0x7fff001fed3d = t527;
    *(uint8_t*)0x7fff001fed3c = t528;
    *(uint8_t*)0x7fff001fed3b = t529;
    *(uint8_t*)0x7fff001fed3a = t530;
    *(uint8_t*)0x7fff001fed39 = t531;
    *(uint64_t*)0x7fff001fed38 = v7559;

    // 0x180ea2496: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t532;
    *(uint8_t*)0x7fff001fed46 = t533;
    *(uint8_t*)0x7fff001fed45 = t534;
    *(uint8_t*)0x7fff001fed44 = t535;
    *(uint8_t*)0x7fff001fed43 = t536;
    *(uint8_t*)0x7fff001fed42 = t537;
    *(uint8_t*)0x7fff001fed41 = t538;
    *(uint64_t*)0x7fff001fed40 = v7641;

    // 0x180ea24c1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7682;

    // 0x180ea2530: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7824;

    // 0x180ea2537: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7778;

    // 0x180ea2563: cmp rdi, rcx
    *(bytes<0>*)<sym> = v7906;

    // 0x180ea2569: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180ea2664: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea26a1: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xae;
    *(uint8_t*)0x7fff001feda6 = 0x73;
    *(uint8_t*)0x7fff001feda5 = 0xc5;
    *(uint8_t*)0x7fff001feda4 = 0xa5;
    *(uint8_t*)0x7fff001feda3 = 0xee;
    *(uint8_t*)0x7fff001feda2 = 0xd4;
    *(uint8_t*)0x7fff001feda1 = 0x80;
    *(uint64_t*)0x7fff001feda0 = v8305;

    // 0x180ea26d9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t539;
    *(uint8_t*)0x7fff001fee26 = t540;
    *(uint8_t*)0x7fff001fee25 = t541;
    *(uint8_t*)0x7fff001fee24 = t542;
    *(uint8_t*)0x7fff001fee23 = t543;
    *(uint8_t*)0x7fff001fee22 = t544;
    *(uint8_t*)0x7fff001fee21 = t545;
    *(uint64_t*)0x7fff001fee20 = v8373;

    // 0x180ea26fa: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8419;

    // 0x180ea2705: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t546;
    *(uint8_t*)0x7fff001fee0e = t547;
    *(uint8_t*)0x7fff001fee0d = t548;
    *(uint8_t*)0x7fff001fee0c = t549;
    *(uint8_t*)0x7fff001fee0b = t550;
    *(uint8_t*)0x7fff001fee0a = t551;
    *(uint8_t*)0x7fff001fee09 = t552;
    *(uint64_t*)0x7fff001fee08 = v8441;

    // 0x180ea270d: mov esi, r13d
    *(bytes<0>*)<sym> = t553;

    // 0x180ea2710: and esi, 0xd633a3d6
    *(bytes<0>*)<sym> = t554;

    // 0x180ea274c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t555;
    *(uint8_t*)0x7fff001fed26 = t556;
    *(uint8_t*)0x7fff001fed25 = t557;
    *(uint8_t*)0x7fff001fed24 = t558;
    *(uint8_t*)0x7fff001fed23 = t515;
    *(uint8_t*)0x7fff001fed22 = t516;
    *(uint8_t*)0x7fff001fed21 = t517;
    *(uint64_t*)0x7fff001fed20 = v8527;

    // 0x180ea2778: and r11d, 0x256bd8d
    *(bytes<0>*)<sym> = t559;

    // 0x180ea277f: cmp r8, r10
    *(bytes<0>*)<sym> = t560;

    // 0x180ea2782: adc esi, 0
    *(bytes<0>*)<sym> = t561;

    // 0x180ea2788: cmp r8, rcx
    *(bytes<0>*)<sym> = t562;

    // 0x180ea278b: sbb esi, r11d
    *(bytes<0>*)<sym> = t563;

    // 0x180ea278e: add esi, 0x112b5ec6
    *(bytes<0>*)<sym> = t564;

    // 0x180ea27ad: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8408;

    // 0x180ea27c8: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t565;
    *(uint8_t*)0x7fff001fedbe = t566;
    *(uint8_t*)0x7fff001fedbd = t567;
    *(uint8_t*)0x7fff001fedbc = t568;
    *(uint8_t*)0x7fff001fedbb = t569;
    *(uint8_t*)0x7fff001fedba = t570;
    *(uint8_t*)0x7fff001fedb9 = t571;
    *(uint64_t*)0x7fff001fedb8 = v8732;

    // 0x180ea282e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t572;
    *(uint8_t*)0x7fff001fee06 = t573;
    *(uint8_t*)0x7fff001fee05 = t574;
    *(uint8_t*)0x7fff001fee04 = t575;
    *(uint8_t*)0x7fff001fee03 = t576;
    *(uint8_t*)0x7fff001fee02 = t577;
    *(uint8_t*)0x7fff001fee01 = t578;
    *(uint64_t*)0x7fff001fee00 = v8873;

    // 0x180ea284b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8911;

    // 0x180ea285c: mov ecx, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x180ea286f: movzx edx, dl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x180ea28a4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t582;
    *(uint8_t*)0x7fff001fedb6 = t583;
    *(uint8_t*)0x7fff001fedb5 = t584;
    *(uint8_t*)0x7fff001fedb4 = t585;
    *(uint8_t*)0x7fff001fedb3 = t586;
    *(uint8_t*)0x7fff001fedb2 = t587;
    *(uint8_t*)0x7fff001fedb1 = t588;
    *(uint64_t*)0x7fff001fedb0 = v9025;

    // 0x180ea291e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffa78;

    // 0x180ea2957: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t589;
    *(uint8_t*)0x7fff001fedae = t590;
    *(uint8_t*)0x7fff001fedad = t591;
    *(uint8_t*)0x7fff001fedac = t592;
    *(uint8_t*)0x7fff001fedab = t593;
    *(uint8_t*)0x7fff001fedaa = t594;
    *(uint8_t*)0x7fff001feda9 = t595;
    *(uint64_t*)0x7fff001feda8 = v9240;

    // 0x180ea299a: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9303;

    // 0x180ea29ca: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t596;
    *(uint8_t*)0x7fff001fedce = t597;
    *(uint8_t*)0x7fff001fedcd = t598;
    *(uint8_t*)0x7fff001fedcc = t599;
    *(uint8_t*)0x7fff001fedcb = t600;
    *(uint8_t*)0x7fff001fedca = t601;
    *(uint8_t*)0x7fff001fedc9 = t602;
    *(uint64_t*)0x7fff001fedc8 = v9374;

    // 0x180ea2a09: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8726;

    // 0x180ea2a27: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t603;
    *(uint8_t*)0x7fff001fedfe = t604;
    *(uint8_t*)0x7fff001fedfd = t605;
    *(uint8_t*)0x7fff001fedfc = t606;
    *(uint8_t*)0x7fff001fedfb = t607;
    *(uint8_t*)0x7fff001fedfa = t608;
    *(uint8_t*)0x7fff001fedf9 = t609;
    *(uint64_t*)0x7fff001fedf8 = v9490;

    // 0x180ea2abf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9671;

    // 0x180ea2b1a: cmp esi, edi
    *(bytes<0>*)<sym> = 0x640f9b;

    // 0x180ea2b21: cmp eax, 0x42ad2b
    *(bytes<0>*)<sym> = 0xffe40f9b;

    // 0x180ea2b4f: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xffffe5ea;

    // 0x180ea2b75: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x436f1e;

    // 0x180ea2b7e: cmp edx, 0xedf43
    *(bytes<0>*)<sym> = 0x436f1f;

    // 0x180ea2b89: cmp r10d, 0x3c90e2
    *(bytes<0>*)<sym> = 0xffc36f1f;

    // 0x180ea2ba7: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfffb61fb;

    // 0x180ea2bb5: mov qword ptr [rdx], r8
    *(uint8_t*)0x7fff001fee47 = t610;
    *(uint8_t*)0x7fff001fee46 = t611;
    *(uint8_t*)0x7fff001fee45 = t612;
    *(uint8_t*)0x7fff001fee44 = t613;
    *(uint8_t*)0x7fff001fee43 = t614;
    *(uint8_t*)0x7fff001fee42 = t615;
    *(uint8_t*)0x7fff001fee41 = t616;
    *(uint64_t*)0x7fff001fee40 = v10044;

    // 0x180ea2bbc: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t617;
    *(uint8_t*)0x7fff001fee4e = t618;
    *(uint8_t*)0x7fff001fee4d = t619;
    *(uint8_t*)0x7fff001fee4c = t620;
    *(uint8_t*)0x7fff001fee4b = t621;
    *(uint8_t*)0x7fff001fee4a = t622;
    *(uint8_t*)0x7fff001fee49 = t623;
    *(uint64_t*)0x7fff001fee48 = v10057;

    // 0x180ea2bc4: mov qword ptr [rdx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t624;
    *(uint8_t*)0x7fff001feebe = t625;
    *(uint8_t*)0x7fff001feebd = t626;
    *(uint8_t*)0x7fff001feebc = t627;
    *(uint8_t*)0x7fff001feebb = t628;
    *(uint8_t*)0x7fff001feeba = t629;
    *(uint8_t*)0x7fff001feeb9 = t630;
    *(uint64_t*)0x7fff001feeb8 = v10070;

    // 0x180ea2bc8: mov qword ptr [rdx + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t631;
    *(uint8_t*)0x7fff001feec6 = t632;
    *(uint8_t*)0x7fff001feec5 = t633;
    *(uint8_t*)0x7fff001feec4 = t634;
    *(uint8_t*)0x7fff001feec3 = t635;
    *(uint8_t*)0x7fff001feec2 = t636;
    *(uint8_t*)0x7fff001feec1 = t637;
    *(uint64_t*)0x7fff001feec0 = v8847;

    // 0x180ea2bd3: mov qword ptr [rdx + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t638;
    *(uint8_t*)0x7fff001feee6 = t639;
    *(uint8_t*)0x7fff001feee5 = t640;
    *(uint8_t*)0x7fff001feee4 = t641;
    *(uint8_t*)0x7fff001feee3 = t642;
    *(uint8_t*)0x7fff001feee2 = t643;
    *(uint8_t*)0x7fff001feee1 = t644;
    *(uint64_t*)0x7fff001feee0 = v10094;

    // 0x180ea2bde: mov qword ptr [rdx + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t645;
    *(uint8_t*)0x7fff001feefe = t646;
    *(uint8_t*)0x7fff001feefd = t647;
    *(uint8_t*)0x7fff001feefc = t648;
    *(uint8_t*)0x7fff001feefb = t649;
    *(uint8_t*)0x7fff001feefa = t650;
    *(uint8_t*)0x7fff001feef9 = t651;
    *(uint64_t*)0x7fff001feef8 = v10107;

    // 0x180ea2be5: mov qword ptr [rdx + 0xc0], r15
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9216;

    // 0x180ea2bf3: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t652;
    *(uint8_t*)0x7fff001fef36 = t653;
    *(uint8_t*)0x7fff001fef35 = t654;
    *(uint8_t*)0x7fff001fef34 = t655;
    *(uint8_t*)0x7fff001fef33 = t656;
    *(uint8_t*)0x7fff001fef32 = t657;
    *(uint8_t*)0x7fff001fef31 = t658;
    *(uint64_t*)0x7fff001fef30 = v10131;

    // 0x180ea2bfe: mov qword ptr [rdx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t659;
    *(uint8_t*)0x7fff001fef66 = t660;
    *(uint8_t*)0x7fff001fef65 = t661;
    *(uint8_t*)0x7fff001fef64 = t662;
    *(uint8_t*)0x7fff001fef63 = t663;
    *(uint8_t*)0x7fff001fef62 = t664;
    *(uint8_t*)0x7fff001fef61 = t665;
    *(uint64_t*)0x7fff001fef60 = v10144;

    // 0x180ea2c09: mov qword ptr [rdx + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t666;
    *(uint8_t*)0x7fff001fef7e = t667;
    *(uint8_t*)0x7fff001fef7d = t668;
    *(uint8_t*)0x7fff001fef7c = t669;
    *(uint8_t*)0x7fff001fef7b = t670;
    *(uint8_t*)0x7fff001fef7a = t671;
    *(uint8_t*)0x7fff001fef79 = t672;
    *(uint64_t*)0x7fff001fef78 = v10157;

    // 0x180ea2c14: mov qword ptr [rdx + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10170;

    // 0x180ea2c1b: mov qword ptr [rdx + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9692;

    // 0x180ea2cda: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v10401;

    // 0x180ea2d38: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t680;
    *(uint8_t*)0x7fff001fefbe = t681;
    *(uint8_t*)0x7fff001fefbd = t682;
    *(uint8_t*)0x7fff001fefbc = t683;
    *(uint8_t*)0x7fff001fefbb = t684;
    *(uint8_t*)0x7fff001fefba = t685;
    *(uint8_t*)0x7fff001fefb9 = t686;
    *(uint64_t*)0x7fff001fefb8 = v10504;

    // 0x180ea2dd4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t687;
    *(uint8_t*)0x7fff001fefde = t688;
    *(uint8_t*)0x7fff001fefdd = t689;
    *(uint8_t*)0x7fff001fefdc = t690;
    *(uint8_t*)0x7fff001fefdb = t691;
    *(uint8_t*)0x7fff001fefda = t692;
    *(uint8_t*)0x7fff001fefd9 = t693;
    *(uint64_t*)0x7fff001fefd8 = v10657;

    // 0x1803c860d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x1803c8612;

    // 0x1803c861a: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x1803c861c;

    // 0x5a0f0ed4c11460f0: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t694;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t694;

    // 0x5a0f0ed4c11460f2: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t695;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t695;

    // 0x5a0f0ed4c11460f4: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t696;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t696;

    // 0x5a0f0ed4c11460f6: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t697;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t697;

    // 0x5a0f0ed4c11460f8: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t698;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t698;

    // 0x5a0f0ed4c11460fa: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t699;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t699;

    // 0x5a0f0ed4c11460fc: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t700;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t700;

    // 0x5a0f0ed4c11460fe: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t701;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t701;

    // 0x5a0f0ed4c1146100: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t702;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t702;

    // 0x5a0f0ed4c1146102: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t703;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t703;

    // 0x5a0f0ed4c1146104: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t704;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t704;

    // 0x5a0f0ed4c1146106: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t705;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t705;

    // 0x5a0f0ed4c1146108: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t706;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t706;

    // 0x5a0f0ed4c114610a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t707;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t707;

    // 0x5a0f0ed4c114610c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t708;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t708;

    // 0x5a0f0ed4c114610e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t709;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t709;

    // 0x5a0f0ed4c1146110: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t710;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t710;

    // 0x5a0f0ed4c1146112: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t711;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t711;

    // 0x5a0f0ed4c1146114: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t712;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t712;

    // 0x5a0f0ed4c1146116: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t713;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t713;

    // 0x5a0f0ed4c1146118: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t714;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t714;

    // 0x5a0f0ed4c114611a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t715;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t715;

    // 0x5a0f0ed4c114611c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t716;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t716;

    // 0x5a0f0ed4c114611e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t717;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t717;

    // 0x5a0f0ed4c1146120: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t718;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t718;

    // 0x5a0f0ed4c1146122: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t719;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t719;

    // 0x5a0f0ed4c1146124: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t720;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t720;

    // 0x5a0f0ed4c1146126: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t721;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t721;

    // 0x5a0f0ed4c1146128: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t722;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t722;

    // 0x5a0f0ed4c114612a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t723;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t723;

    // 0x5a0f0ed4c114612c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t724;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t724;

    // 0x5a0f0ed4c114612e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t725;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t725;

    // 0x5a0f0ed4c1146130: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t726;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t726;

    // 0x5a0f0ed4c1146132: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t727;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t727;

    // 0x5a0f0ed4c1146134: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t728;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t728;

    // 0x5a0f0ed4c1146136: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t729;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t729;

    // 0x5a0f0ed4c1146138: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t730;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t730;

    // 0x5a0f0ed4c114613a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t731;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t731;

    // 0x5a0f0ed4c114613c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t732;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t732;

    // 0x5a0f0ed4c114613e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t733;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t733;

    // 0x5a0f0ed4c1146140: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t734;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t734;
```
