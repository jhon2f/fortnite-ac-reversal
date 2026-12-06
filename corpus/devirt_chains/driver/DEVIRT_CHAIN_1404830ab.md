# Devirtualized pseudocode — chain driver_1404830ab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404830ab` |
| seed | `0x4d7e584b2243ad2d` |
| insns_emulated | `4000` |
| expected_insns | `1505` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc098` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1428 |
| raw mem_writes | 6512 |
| stmts after lifting | 3228 |
| constant-only writes before fold | 1771 |
| constant-only writes after fold  | 1771 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1023 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc09a
```

## CSE common sub-expressions

```
    t1 = (v2842 - v2840)
    t2 = (v2947 + v2049)
    t3 = (v3190 + v2844)
    t4 = (v3205 + v3197)
    t5 = (v3240 + v2844)
    t6 = (v3255 + v3247)
    t7 = (v3167 + v3306)
    t8 = (v4566 ^ v4562)
    t9 = (v4568 * v4562)
   t10 = (v4579 >> 0x3c)
   t11 = (v4599 >> 0x20)
   t12 = (v4601 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
   t13 = (v4608 ^ v4575)
   t14 = (v4631 * v4562)
   t15 = (v4644 ^ v4642)
   t16 = (v4646 * v4642)
   t17 = (v4657 >> 0x3c)
   t18 = (v4666 >> 0x20)
   t19 = (v4668 >> (zext<64>(extract<7:0>(v4659)) & 0x3f))
   t20 = (v4684 ^ v4682)
   t21 = (v4686 * v4682)
   t22 = (v4697 >> 0x3c)
   t23 = (v4706 >> 0x20)
   t24 = (v4708 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
   t25 = (v4675 ^ v4653)
   t26 = (v4722 * v4642)
   t27 = (v4715 ^ v4693)
   t28 = (v4733 * v4682)
   t29 = (v4564 ^ v4744)
   t30 = (v4746 * v4744)
   t31 = (v4757 >> 0x3c)
   t32 = (v4766 >> 0x20)
   t33 = (v4768 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
   t34 = (v4775 ^ v4753)
   t35 = (v4782 * v4744)
   t36 = (v4729 ^ v4638)
   t37 = (v4740 ^ v4638)
   t38 = (v4789 ^ v4638)
   t39 = concat(0x0, ((v4869 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v4869 == 1) ? 0x1 : 0x0))
   t41 = (v4888 ^ v4833)
   t42 = concat(0x0, ((v4902 == 0) ? 0x1 : 0x0))
   t43 = (v4917 ^ v4826)
   t44 = concat(0x0, ((v4931 == 0) ? 0x1 : 0x0))
   t45 = (v4926 | v4897)
   t46 = concat(0x0, ((v4958 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4990)
   t48 = (v5009 + v5011)
   t49 = (v5882 * v5013)
   t50 = (v5899 - v5884)
   t51 = (v5920 - v5797)
   t52 = (v6415 ^ v6413)
   t53 = (v6417 * v6413)
   t54 = (v6428 >> 0x3c)
   t55 = (v6437 >> 0x20)
   t56 = (v6439 >> (zext<64>(extract<7:0>(v6430)) & 0x3f))
   t57 = (v6446 ^ v6424)
   t58 = (v6466 ^ v6462)
   t59 = (v6468 * v6462)
   t60 = (v6479 >> 0x3c)
   t61 = (v6488 >> 0x20)
   t62 = (v6490 >> (zext<64>(extract<7:0>(v6481)) & 0x3f))
   t63 = (v6460 * v6413)
   t64 = (v6504 ^ v4638)
   t65 = (v6497 ^ v6475)
   t66 = (v6528 * v6462)
   t67 = (v6541 ^ v6539)
   t68 = (v6543 * v6539)
   t69 = (v6554 >> 0x3c)
   t70 = (v6563 >> 0x20)
   t71 = (v6565 >> (zext<64>(extract<7:0>(v6556)) & 0x3f))
   t72 = (v6572 ^ v6550)
   t73 = (v6579 * v6539)
   t74 = (v6586 ^ v6535)
   t75 = (v6599 ^ v6597)
   t76 = (v6601 * v6597)
   t77 = (v6612 >> 0x3c)
   t78 = (v6621 >> 0x20)
   t79 = (v6623 >> (zext<64>(extract<7:0>(v6614)) & 0x3f))
   t80 = (v6637 ^ v6590)
   t81 = (v6630 ^ v6608)
   t82 = (v6646 * v6597)
   t83 = (v6653 ^ v6535)
   t84 = (v6664 ^ v6657)
   t85 = (v6666 | v6639)
   t86 = (v6682 ^ v6680)
   t87 = (v6684 * v6680)
   t88 = (v6695 >> 0x3c)
   t89 = (v6704 >> 0x20)
   t90 = (v6706 >> (zext<64>(extract<7:0>(v6697)) & 0x3f))
   t91 = (v6713 ^ v6691)
   t92 = (v6720 * v6680)
   t93 = (v6727 ^ v6535)
   t94 = (v6738 ^ v6731)
   t95 = (v6747 + v6515)
   t96 = (v6749 * v5880)
   t97 = (v6798 - v6757)
   t98 = (v6740 | v6673)
   t99 = concat(0x0, ((v6824 == 1) ? 0x1 : 0x0))
  t100 = (v6830 ^ v6828)
  t101 = (v6832 * v6828)
  t102 = (v6843 >> 0x3c)
  t103 = (v6852 >> 0x20)
  t104 = (v6854 >> (zext<64>(extract<7:0>(v6845)) & 0x3f))
  t105 = (v6861 ^ v6839)
  t106 = (v6868 * v6828)
  t107 = (v6875 ^ v6535)
  t108 = (v6808 + v6757)
  t109 = (v6905 - v6897)
  t110 = (v6915 + v6907)
  t111 = zext<?>(v6925)
  t112 = (v6917 * v6926)
  t113 = (v6944 + v6897)
  t114 = (v7082 - v6948)
  t115 = (v7109 - v7107)
  t116 = (v7489 - v6948)
  t117 = (v7520 + v7512)
  t118 = (v7570 - v7562)
  t119 = (v6948 + v2985)
  t120 = (v7612 + v7604)
  t121 = (v7678 * v7680)
  t122 = (v7682 + v7688)
  t123 = (v7698 + v7696)
  t124 = (v7706 * v7714)
  t125 = (v7696 - v7716)
  t126 = (v7688 + v7746)
  t127 = (v7762 * v7680)
  t128 = (v7764 + v7746)
  t129 = (v7746 + v7680)
  t130 = (v7795 + v7754)
  t131 = (v7768 - v7843)
  t132 = (v7845 - v7671)
  t133 = (v7802 - v7843)
  t134 = (v7861 - v7671)
  t135 = (v7877 + v7716)
  t136 = (v7853 - v7895)
  t137 = (v7869 - v7895)
  t138 = (v7818 - v7895)
  t139 = (v7835 - v7895)
  t140 = (v7885 + v7895)
  t141 = (v7899 * v7939)
  t142 = (v7907 - v7941)
  t143 = (v7915 - v7941)
  t144 = (v7923 - v7941)
  t145 = (v7931 + v7941)
  t146 = (v8045 + v8037)
  t147 = (v8089 + v8097)
  t148 = (v8107 * v8097)
  t149 = (v8099 + v8113)
  t150 = (v8115 * v7714)
  t151 = (v8113 - v8117)
  t152 = (v8121 + v8129)
  t153 = (v8131 - v7843)
  t154 = (v8133 - v8080)
  t155 = (v8109 + v8121)
  t156 = (v8149 - v7843)
  t157 = (v8157 - v8080)
  t158 = (v8099 + v8121)
  t159 = (v8121 - v8080)
  t160 = (v8189 + v8117)
  t161 = (v8165 - v8207)
  t162 = (v8173 - v8207)
  t163 = (v8181 - v8207)
  t164 = (v8197 + v8207)
  t165 = (v8211 * v7939)
  t166 = (v8219 - v8243)
  t167 = (v8257 - v7843)
  t168 = (v8259 + v8267)
  t169 = (v8269 - v8243)
  t170 = (v8227 - v8243)
  t171 = (v8235 + v8243)
  t172 = (v8285 + v8319)
  t173 = (v8382 + v8374)
  t174 = concat(extract<63:8>(v8398), 0x1)
  t175 = (v8524 - v7843)
  t176 = (v8554 | v8247)
  t177 = (v8561 | v7714)
  t178 = (v8593 * v8526)
  t179 = zext<?>(v8641)
  t180 = zext<?>(v8649)
  t181 = (v8600 + v8622)
  t182 = (v8692 - v8674)
  t183 = (v8694 + v8713)
  t184 = (v8715 * v7714)
  t185 = zext<?>(v8740)
  t186 = zext<?>(v8743)
  t187 = zext<?>(v8751)
  t188 = (v8766 >> 0x17)
  t189 = zext<?>(v8775)
  t190 = zext<?>(v8778)
  t191 = zext<?>(v8797)
  t192 = zext<?>(v8800)
  t193 = concat(0x0, (((~(v8817) & ~(v8821)) == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, (((~(v8834) & ~(v8838)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v8859)
  t196 = zext<?>(v8870)
  t197 = zext<?>(v8878)
  t198 = zext<?>(v8887)
  t199 = zext<?>(v8896)
  t200 = (v8888 << 0x17)
  t201 = (v8918 >> 0x2e)
  t202 = zext<?>(v8938)
  t203 = concat(0x0, (((~(v8955) & ~(v8959)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v8963)
  t205 = concat(0x0, ((v8984 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v8988)
  t207 = zext<?>(v8996)
  t208 = concat(0x0, (((~(v9013) & ~(v9017)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v9086)
  t210 = zext<?>(v9095)
  t211 = concat(0x0, ((v9116 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v9120)
  t213 = zext<?>(v9128)
  t214 = zext<?>(v9136)
  t215 = zext<?>(v9145)
  t216 = zext<?>(v9154)
  t217 = zext<?>(v9163)
  t218 = (v9172 & v8911)
  t219 = (v9164 << 0x2e)
  t220 = (v8713 - v9188)
  t221 = (v9198 - v9200)
  t222 = (v9174 + v9202)
  t223 = (v9210 + v9181)
  t224 = (v9190 + v8694)
  t225 = (v9226 - v9236)
  t226 = (v9262 * v9244)
  t227 = (v9336 + v9202)
  t228 = (v9374 + v9367)
  t229 = (v9188 + v9200)
  t230 = (v9468 - v9236)
  t231 = (v9452 - v9236)
  t232 = (v9460 + v9236)
  t233 = (v9470 - v9270)
  t234 = (v9478 - v9270)
  t235 = (v9486 + v9270)
  t236 = (v9540 + v9532)
  t237 = (v9587 * v4991)
  t238 = (v9595 + v9585)
  t239 = -(v9599)
  t240 = (v9633 - v9629)
  t241 = (v9641 * v9649)
  t242 = (v9655 - v9629)
  t243 = (v9629 + v9651)
  t244 = (v9663 - v9651)
  t245 = (v9599 + v9671)
  t246 = (v9619 - v9671)
  t247 = (v9759 | v4904)
  t248 = (v9768 | v9761)
  t249 = (v9770 | v8561)
  t250 = (v9804 * v9802)
  t251 = (v9810 + v9806)
  t252 = (v9837 - v9839)
  t253 = (v9849 | v9649)
  t254 = (v9851 * v9841)
  t255 = (v9864 - v9839)
  t256 = (v9866 + v4172)
  t257 = (v9874 - v9860)
  t258 = (v9839 + v9894)
  t259 = -(v9894)
  t260 = (v9979 * v9972)
  t261 = (v9962 - v9983)
  t262 = (v9981 - v9983)
  t263 = (v9972 * v10054)
  t264 = (v10077 - v10062)
  t265 = (v10093 + v10085)
  t266 = (v10054 - v10062)
  t267 = (v10304 + v5901)
  t268 = (v10320 - v10322)
  t269 = (v10324 - v10316)
  t270 = (v10332 * v9970)
  t271 = (v5164 + v5922)
  t272 = (v10344 - v10316)
  t273 = (v10346 - v10340)
  t274 = (v10378 + v10322)
  t275 = (v10370 - v10354)
  t276 = (v10380 + v10354)
  t277 = (v10388 - v10340)
  t278 = (v10396 + v10340)
  t279 = (v10461 - v10459)
  t280 = (v10471 + v10463)
  t281 = (v10473 * v9858)
  t282 = (v10481 + v10459)
  t283 = (v10493 - v10485)
  t284 = (v10485 + v2985)
  t285 = (v10511 + v10503)
  t286 = (v10546 * v10548)
  t287 = (v10554 * v10548)
  t288 = (v10560 + v10556)
  t289 = (v10556 - v10570)
  t290 = (v10582 + v10574)
  t291 = (v10584 * v9858)
  t292 = (v10574 - v10592)
  t293 = (v10604 + v10596)
  t294 = (v10626 + v10618)
  t295 = (v10648 + v10640)
  t296 = (v10670 + v10662)
  t297 = (v10550 + v3050)
  t298 = (v10684 + v10570)
  t299 = (v10692 + v10592)
  t300 = (v10740 + v10732)
  t301 = (v10742 + v7648)
  t302 = (v10926 * v10924)
  t303 = (v10932 >> 0x20)
  t304 = (v10941 >> 0x3c)
  t305 = (v10934 >> (zext<64>(extract<7:0>(v10943)) & 0x3f))
  t306 = (v10950 ^ v10928)
  t307 = (v10959 * v10924)
  t308 = (v10966 ^ v10920)
  t309 = (v10922 << 0x30)
  t310 = (v10977 | v10816)
  t311 = (v10991 * v10970)
  t312 = -(v10993)
  t313 = (v11009 * v10970)
  t314 = (v11015 ^ v10920)
  t315 = (v11017 ^ v11011)
  t316 = (v11031 * v10970)
  t317 = (v11037 - v11033)
  t318 = extract<63:56>(v2048)
  t319 = extract<55:48>(v2048)
  t320 = extract<47:40>(v2048)
  t321 = extract<39:32>(v2048)
  t322 = extract<31:24>(v2048)
  t323 = extract<23:16>(v2048)
  t324 = extract<15:8>(v2048)
  t325 = extract<63:56>(v2050)
  t326 = extract<55:48>(v2050)
  t327 = extract<47:40>(v2050)
  t328 = extract<39:32>(v2050)
  t329 = extract<31:24>(v2050)
  t330 = extract<23:16>(v2050)
  t331 = extract<15:8>(v2050)
  t332 = extract<63:56>(v2054)
  t333 = extract<55:48>(v2054)
  t334 = extract<47:40>(v2054)
  t335 = extract<39:32>(v2054)
  t336 = extract<31:24>(v2054)
  t337 = extract<23:16>(v2054)
  t338 = extract<15:8>(v2054)
  t339 = extract<63:56>(v2058)
  t340 = extract<55:48>(v2058)
  t341 = extract<47:40>(v2058)
  t342 = extract<39:32>(v2058)
  t343 = extract<31:24>(v2058)
  t344 = extract<23:16>(v2058)
  t345 = extract<15:8>(v2058)
  t346 = extract<63:56>(v2056)
  t347 = extract<55:48>(v2056)
  t348 = extract<47:40>(v2056)
  t349 = extract<39:32>(v2056)
  t350 = extract<31:24>(v2056)
  t351 = extract<23:16>(v2056)
  t352 = extract<15:8>(v2056)
  t353 = extract<63:56>(v2051)
  t354 = extract<55:48>(v2051)
  t355 = extract<47:40>(v2051)
  t356 = extract<39:32>(v2051)
  t357 = extract<31:24>(v2051)
  t358 = extract<23:16>(v2051)
  t359 = extract<15:8>(v2051)
  t360 = extract<63:56>(v2053)
  t361 = extract<55:48>(v2053)
  t362 = extract<47:40>(v2053)
  t363 = extract<39:32>(v2053)
  t364 = extract<31:24>(v2053)
  t365 = extract<23:16>(v2053)
  t366 = extract<15:8>(v2053)
  t367 = extract<63:56>(v2055)
  t368 = extract<55:48>(v2055)
  t369 = extract<47:40>(v2055)
  t370 = extract<39:32>(v2055)
  t371 = extract<31:24>(v2055)
  t372 = extract<23:16>(v2055)
  t373 = extract<15:8>(v2055)
  t374 = extract<63:56>(v2057)
  t375 = extract<55:48>(v2057)
  t376 = extract<47:40>(v2057)
  t377 = extract<39:32>(v2057)
  t378 = extract<31:24>(v2057)
  t379 = extract<23:16>(v2057)
  t380 = extract<15:8>(v2057)
  t381 = extract<63:56>(v2403)
  t382 = extract<55:48>(v2403)
  t383 = extract<47:40>(v2403)
  t384 = extract<39:32>(v2403)
  t385 = extract<31:24>(v2403)
  t386 = extract<23:16>(v2403)
  t387 = extract<15:8>(v2403)
  t388 = extract<63:56>(v2059)
  t389 = extract<55:48>(v2059)
  t390 = extract<47:40>(v2059)
  t391 = extract<39:32>(v2059)
  t392 = extract<31:24>(v2059)
  t393 = extract<23:16>(v2059)
  t394 = extract<15:8>(v2059)
  t395 = extract<63:56>(v2049)
  t396 = extract<55:48>(v2049)
  t397 = extract<47:40>(v2049)
  t398 = extract<39:32>(v2049)
  t399 = extract<31:24>(v2049)
  t400 = extract<23:16>(v2049)
  t401 = extract<15:8>(v2049)
  t402 = extract<63:56>(v2792)
  t403 = extract<55:48>(v2792)
  t404 = extract<47:40>(v2792)
  t405 = extract<39:32>(v2792)
  t406 = extract<31:24>(v2792)
  t407 = extract<23:16>(v2792)
  t408 = extract<15:8>(v2792)
  t409 = extract<63:56>(v2966)
  t410 = extract<55:48>(v2966)
  t411 = extract<47:40>(v2966)
  t412 = extract<39:32>(v2966)
  t413 = extract<31:24>(v2966)
  t414 = extract<23:16>(v2966)
  t415 = extract<15:8>(v2966)
  t416 = extract<63:56>(v2998)
  t417 = extract<55:48>(v2998)
  t418 = extract<47:40>(v2998)
  t419 = extract<39:32>(v2998)
  t420 = extract<31:24>(v2998)
  t421 = extract<23:16>(v2998)
  t422 = extract<15:8>(v2998)
  t423 = extract<63:56>(v3011)
  t424 = extract<55:48>(v3011)
  t425 = extract<47:40>(v3011)
  t426 = extract<39:32>(v3011)
  t427 = extract<31:24>(v3011)
  t428 = extract<23:16>(v3011)
  t429 = extract<15:8>(v3011)
  t430 = extract<63:56>(v3037)
  t431 = extract<55:48>(v3037)
  t432 = extract<47:40>(v3037)
  t433 = extract<39:32>(v3037)
  t434 = extract<31:24>(v3037)
  t435 = extract<23:16>(v3037)
  t436 = extract<15:8>(v3037)
  t437 = extract<63:56>(v3063)
  t438 = extract<55:48>(v3063)
  t439 = extract<47:40>(v3063)
  t440 = extract<39:32>(v3063)
  t441 = extract<31:24>(v3063)
  t442 = extract<23:16>(v3063)
  t443 = extract<15:8>(v3063)
  t444 = extract<63:56>(v3089)
  t445 = extract<55:48>(v3089)
  t446 = extract<47:40>(v3089)
  t447 = extract<39:32>(v3089)
  t448 = extract<31:24>(v3089)
  t449 = extract<23:16>(v3089)
  t450 = extract<15:8>(v3089)
  t451 = extract<63:56>(v3115)
  t452 = extract<55:48>(v3115)
  t453 = extract<47:40>(v3115)
  t454 = extract<39:32>(v3115)
  t455 = extract<31:24>(v3115)
  t456 = extract<23:16>(v3115)
  t457 = extract<15:8>(v3115)
  t458 = extract<63:56>(v3128)
  t459 = extract<55:48>(v3128)
  t460 = extract<47:40>(v3128)
  t461 = extract<39:32>(v3128)
  t462 = extract<31:24>(v3128)
  t463 = extract<23:16>(v3128)
  t464 = extract<15:8>(v3128)
  t465 = extract<63:56>(v3325)
  t466 = extract<55:48>(v3325)
  t467 = extract<47:40>(v3325)
  t468 = extract<39:32>(v3325)
  t469 = extract<31:24>(v3325)
  t470 = extract<23:16>(v3325)
  t471 = extract<15:8>(v3325)
  t472 = extract<63:56>(v4638)
  t473 = extract<55:48>(v4638)
  t474 = extract<47:40>(v4638)
  t475 = extract<39:32>(v4638)
  t476 = extract<31:24>(v4638)
  t477 = extract<23:16>(v4638)
  t478 = extract<15:8>(v4638)
  t479 = (v4840 - v4847)
  t480 = extract<63:56>(v4960)
  t481 = extract<55:48>(v4960)
  t482 = extract<47:40>(v4960)
  t483 = extract<39:32>(v4960)
  t484 = extract<31:24>(v4960)
  t485 = extract<23:16>(v4960)
  t486 = extract<15:8>(v4960)
  t487 = (extract<31:0>(v4886) & extract<31:0>(v4988))
  t488 = extract<63:56>(v4991)
  t489 = extract<55:48>(v4991)
  t490 = extract<47:40>(v4991)
  t491 = extract<39:32>(v4991)
  t492 = extract<31:24>(v4990)
  t493 = extract<23:16>(v4990)
  t494 = extract<15:8>(v4990)
  t495 = extract<63:56>(v5013)
  t496 = extract<55:48>(v5013)
  t497 = extract<47:40>(v5013)
  t498 = extract<39:32>(v5013)
  t499 = extract<31:24>(v5013)
  t500 = extract<23:16>(v5013)
  t501 = extract<15:8>(v5013)
  t502 = extract<63:56>(v5884)
  t503 = extract<55:48>(v5884)
  t504 = extract<47:40>(v5884)
  t505 = extract<39:32>(v5884)
  t506 = extract<31:24>(v5884)
  t507 = extract<23:16>(v5884)
  t508 = extract<15:8>(v5884)
  t509 = extract<63:56>(v5901)
  t510 = extract<55:48>(v5901)
  t511 = extract<47:40>(v5901)
  t512 = extract<39:32>(v5901)
  t513 = extract<31:24>(v5901)
  t514 = extract<23:16>(v5901)
  t515 = extract<15:8>(v5901)
  t516 = extract<63:56>(v5922)
  t517 = extract<55:48>(v5922)
  t518 = extract<47:40>(v5922)
  t519 = extract<39:32>(v5922)
  t520 = extract<31:24>(v5922)
  t521 = extract<23:16>(v5922)
  t522 = extract<15:8>(v5922)
  t523 = extract<63:56>((v5164 + v5922))
  t524 = extract<55:48>((v5164 + v5922))
  t525 = extract<47:40>((v5164 + v5922))
  t526 = extract<39:32>((v5164 + v5922))
  t527 = extract<31:24>((v5164 + v5922))
  t528 = extract<23:16>((v5164 + v5922))
  t529 = extract<15:8>((v5164 + v5922))
  t530 = extract<63:56>(v6508)
  t531 = extract<55:48>(v6508)
  t532 = extract<47:40>(v6508)
  t533 = extract<39:32>(v6508)
  t534 = extract<31:24>(v6508)
  t535 = extract<23:16>(v6508)
  t536 = extract<15:8>(v6508)
  t537 = extract<63:56>(v6879)
  t538 = extract<55:48>(v6879)
  t539 = extract<47:40>(v6879)
  t540 = extract<39:32>(v6879)
  t541 = extract<31:24>(v6879)
  t542 = extract<23:16>(v6879)
  t543 = extract<15:8>(v6879)
  t544 = (extract<31:0>(v6826) & 0x1)
  t545 = extract<63:56>(v6926)
  t546 = extract<55:48>(v6926)
  t547 = extract<47:40>(v6926)
  t548 = extract<39:32>(v6926)
  t549 = extract<31:24>(v6925)
  t550 = extract<23:16>(v6925)
  t551 = extract<15:8>(v6925)
  t552 = extract<63:56>(v7648)
  t553 = extract<55:48>(v7648)
  t554 = extract<47:40>(v7648)
  t555 = extract<39:32>(v7648)
  t556 = extract<31:24>(v7648)
  t557 = extract<23:16>(v7648)
  t558 = extract<15:8>(v7648)
  t559 = extract<63:56>(v8059)
  t560 = extract<55:48>(v8059)
  t561 = extract<47:40>(v8059)
  t562 = extract<39:32>(v8059)
  t563 = extract<31:24>(v8059)
  t564 = extract<23:16>(v8059)
  t565 = extract<15:8>(v8059)
  t566 = extract<63:56>(v8398)
  t567 = extract<55:48>(v8398)
  t568 = extract<47:40>(v8398)
  t569 = extract<39:32>(v8398)
  t570 = extract<31:24>(v8398)
  t571 = extract<23:16>(v8398)
  t572 = extract<15:8>(v8398)
  t573 = extract<63:56>(v8561)
  t574 = extract<55:48>(v8561)
  t575 = extract<47:40>(v8561)
  t576 = extract<39:32>(v8561)
  t577 = extract<31:24>(v8561)
  t578 = extract<23:16>(v8561)
  t579 = extract<15:8>(v8561)
  t580 = extract<31:0>(v8639)
  t581 = extract<63:56>(v8694)
  t582 = extract<55:48>(v8694)
  t583 = extract<47:40>(v8694)
  t584 = extract<39:32>(v8694)
  t585 = extract<31:24>(v8694)
  t586 = extract<23:16>(v8694)
  t587 = extract<15:8>(v8694)
  t588 = extract<63:56>(v8723)
  t589 = extract<55:48>(v8723)
  t590 = extract<47:40>(v8723)
  t591 = extract<39:32>(v8723)
  t592 = extract<31:24>(v8723)
  t593 = extract<23:16>(v8723)
  t594 = extract<15:8>(v8723)
  t595 = extract<31:0>(v8652)
  t596 = (v8740 & 0x7fffff)
  t597 = (v8649 & 0x7fffff)
  t598 = extract<31:0>(v8768)
  t599 = (v8775 & 0x7fffff)
  t600 = (v8743 - v8751)
  t601 = -(v8751)
  t602 = (v8797 + extract<31:0>(v8823))
  t603 = (v8859 & 0x7fffff)
  t604 = (v8859 - v8800)
  t605 = (v8878 - extract<31:0>(v8840))
  t606 = (0x7fffff & v8887)
  t607 = extract<31:0>(v8920)
  t608 = (v8778 - v8870)
  t609 = extract<31:0>(v8823)
  t610 = (v8963 & 0x7fffff)
  t611 = (extract<31:0>(v8986) & extract<31:0>(v8823))
  t612 = (v8988 | extract<31:0>(v8961))
  t613 = (v8896 - v8870)
  t614 = extract<63:56>(v9021)
  t615 = extract<55:48>(v9021)
  t616 = extract<47:40>(v9021)
  t617 = extract<39:32>(v9021)
  t618 = extract<31:24>(v9021)
  t619 = extract<23:16>(v9021)
  t620 = extract<15:8>(v9021)
  t621 = extract<63:56>(v9034)
  t622 = extract<55:48>(v9034)
  t623 = extract<47:40>(v9034)
  t624 = extract<39:32>(v9034)
  t625 = extract<31:24>(v9034)
  t626 = extract<23:16>(v9034)
  t627 = extract<15:8>(v9034)
  t628 = extract<63:56>(v9047)
  t629 = extract<55:48>(v9047)
  t630 = extract<47:40>(v9047)
  t631 = extract<39:32>(v9047)
  t632 = extract<31:24>(v9047)
  t633 = extract<23:16>(v9047)
  t634 = extract<15:8>(v9047)
  t635 = extract<63:56>(v8664)
  t636 = extract<55:48>(v8664)
  t637 = extract<47:40>(v8664)
  t638 = extract<39:32>(v8664)
  t639 = extract<31:24>(v8664)
  t640 = extract<23:16>(v8664)
  t641 = extract<15:8>(v8664)
  t642 = (v8800 + extract<31:0>(v8840))
  t643 = -(v9086)
  t644 = (v9095 & 0x7fffff)
  t645 = (extract<31:0>(v9118) & extract<31:0>(v8840))
  t646 = (v9120 | extract<31:0>(v9084))
  t647 = (v9128 + v8938)
  t648 = (v9145 + v8996)
  t649 = (v9154 - v9136)
  t650 = extract<63:56>(v9244)
  t651 = extract<55:48>(v9244)
  t652 = extract<47:40>(v9244)
  t653 = extract<39:32>(v9244)
  t654 = extract<63:56>(v9556)
  t655 = extract<55:48>(v9556)
  t656 = extract<47:40>(v9556)
  t657 = extract<39:32>(v9556)
  t658 = extract<31:24>(v9556)
  t659 = extract<23:16>(v9556)
  t660 = extract<15:8>(v9556)
  t661 = extract<63:56>(v9738)
  t662 = extract<55:48>(v9738)
  t663 = extract<47:40>(v9738)
  t664 = extract<39:32>(v9738)
  t665 = extract<31:24>(v9738)
  t666 = extract<23:16>(v9738)
  t667 = extract<15:8>(v9738)
  t668 = extract<63:56>(v9922)
  t669 = extract<55:48>(v9922)
  t670 = extract<47:40>(v9922)
  t671 = extract<39:32>(v9922)
  t672 = extract<31:24>(v9922)
  t673 = extract<23:16>(v9922)
  t674 = extract<15:8>(v9922)
  t675 = extract<63:56>(v10031)
  t676 = extract<55:48>(v10031)
  t677 = extract<47:40>(v10031)
  t678 = extract<39:32>(v10031)
  t679 = extract<31:24>(v10031)
  t680 = extract<23:16>(v10031)
  t681 = extract<15:8>(v10031)
  t682 = extract<63:56>(v10145)
  t683 = extract<55:48>(v10145)
  t684 = extract<47:40>(v10145)
  t685 = extract<39:32>(v10145)
  t686 = extract<31:24>(v10145)
  t687 = extract<23:16>(v10145)
  t688 = extract<15:8>(v10145)
  t689 = extract<63:56>(v10440)
  t690 = extract<55:48>(v10440)
  t691 = extract<47:40>(v10440)
  t692 = extract<39:32>(v10440)
  t693 = extract<31:24>(v10440)
  t694 = extract<23:16>(v10440)
  t695 = extract<15:8>(v10440)
  t696 = extract<63:56>(v10527)
  t697 = extract<55:48>(v10527)
  t698 = extract<47:40>(v10527)
  t699 = extract<39:32>(v10527)
  t700 = extract<31:24>(v10527)
  t701 = extract<23:16>(v10527)
  t702 = extract<15:8>(v10527)
  t703 = extract<63:56>(v10798)
  t704 = extract<55:48>(v10798)
  t705 = extract<47:40>(v10798)
  t706 = extract<39:32>(v10798)
  t707 = extract<31:24>(v10798)
  t708 = extract<23:16>(v10798)
  t709 = extract<15:8>(v10798)
  t710 = extract<63:56>(v10806)
  t711 = extract<55:48>(v10806)
  t712 = extract<47:40>(v10806)
  t713 = extract<39:32>(v10806)
  t714 = extract<31:24>(v10806)
  t715 = extract<23:16>(v10806)
  t716 = extract<15:8>(v10806)
  t717 = extract<63:56>(v10838)
  t718 = extract<55:48>(v10838)
  t719 = extract<47:40>(v10838)
  t720 = extract<39:32>(v10838)
  t721 = extract<31:24>(v10838)
  t722 = extract<23:16>(v10838)
  t723 = extract<15:8>(v10838)
  t724 = extract<63:56>(v10836)
  t725 = extract<55:48>(v10836)
  t726 = extract<47:40>(v10836)
  t727 = extract<39:32>(v10836)
  t728 = extract<31:24>(v10836)
  t729 = extract<23:16>(v10836)
  t730 = extract<15:8>(v10836)
  t731 = extract<7:0>(v10984)
  t732 = (0x2 * extract<7:0>(v10984))
  t733 = (0x3 * extract<7:0>(v10984))
  t734 = (0x4 * extract<7:0>(v10984))
  t735 = (0x5 * extract<7:0>(v10984))
  t736 = (0x6 * extract<7:0>(v10984))
  t737 = (0x7 * extract<7:0>(v10984))
  t738 = (0x8 * extract<7:0>(v10984))
  t739 = (0x9 * extract<7:0>(v10984))
  t740 = (0xa * extract<7:0>(v10984))
  t741 = (0xb * extract<7:0>(v10984))
  t742 = (0xc * extract<7:0>(v10984))
  t743 = (0xd * extract<7:0>(v10984))
  t744 = (0xe * extract<7:0>(v10984))
  t745 = (0xf * extract<7:0>(v10984))
  t746 = (0x10 * extract<7:0>(v10984))
  t747 = (0x11 * extract<7:0>(v10984))
  t748 = (0x12 * extract<7:0>(v10984))
  t749 = (0x13 * extract<7:0>(v10984))
  t750 = (0x14 * extract<7:0>(v10984))
  t751 = (0x15 * extract<7:0>(v10984))
  t752 = (0x16 * extract<7:0>(v10984))
  t753 = (0x17 * extract<7:0>(v10984))
  t754 = (0x18 * extract<7:0>(v10984))
  t755 = (0x19 * extract<7:0>(v10984))
  t756 = (0x1a * extract<7:0>(v10984))
  t757 = (0x1b * extract<7:0>(v10984))
  t758 = (0x1c * extract<7:0>(v10984))
  t759 = (0x1d * extract<7:0>(v10984))
  t760 = (0x1e * extract<7:0>(v10984))
  t761 = (0x1f * extract<7:0>(v10984))
  t762 = (0x20 * extract<7:0>(v10984))
  t763 = (0x21 * extract<7:0>(v10984))
  t764 = (0x22 * extract<7:0>(v10984))
  t765 = (0x23 * extract<7:0>(v10984))
  t766 = (0x24 * extract<7:0>(v10984))
  t767 = (0x25 * extract<7:0>(v10984))
  t768 = (0x26 * extract<7:0>(v10984))
  t769 = (0x27 * extract<7:0>(v10984))
  t770 = (0x28 * extract<7:0>(v10984))
  t771 = (0x29 * extract<7:0>(v10984))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140174be1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c49d77: mov rbp, rsp
    rbp = v2770;

    // 0x141c49d81: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141c49d90: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141c49dc7: mov rax, rcx
    rax = v2792;

    // 0x141c49dca: sub rax, r14
    rax = t1;

    // 0x141c49dcd: mov rcx, r11
    rcx = v2838;

    // 0x141c49e05: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141c49e1b: mov rdx, r8
    rdx = v2909;

    // 0x141c49e3c: add rdx, qword ptr [r12 + 0x170]
    rdx = t2;

    // 0x141c49e4b: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141c49e56: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141c49e62: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141c49e7a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141c49e86: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141c49e95: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141c49ea1: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141c49eb0: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141c49ecb: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141c49eda: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141c49f07: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141c49f1f: add rcx, rax
    rcx = t3;

    // 0x141c49f2c: add rdx, rcx
    rdx = t4;

    // 0x141c49f46: add rcx, rax
    rcx = t5;

    // 0x141c49f53: add rax, rcx
    rax = t6;

    // 0x141c49f6f: mov r10, r14
    r10 = v2840;

    // 0x141c49f8b: add rdi, rax
    rdi = t7;

    // 0x141c49fc0: mov rdi, rcx
    rdi = v3391;

    // 0x141c49fd4: mov r14, rbx
    r14 = v2805;

    // 0x141c49fe5: mov rax, rdx
    rax = v3430;

    // 0x141c49fe8: mov rsi, rdx
    rsi = v3430;

    // 0x141c49ffb: mov rax, r8
    rax = v2909;

    // 0x141c4a001: mov rbx, r10
    rbx = v3297;

    // 0x141c4a007: mov r10, rax
    r10 = v3462;

    // 0x141c4a021: mov r9, rcx
    r9 = v3494;

    // 0x141c4a024: add rax, rdx
    rax = v3484;

    // 0x141c4a034: mov r8, rsi
    r8 = v3440;

    // 0x141c4a037: mov rdx, rsi
    rdx = v3440;

    // 0x141c4a04e: mov r13, r9
    r13 = v3505;

    // 0x141c4a05b: mov r15, r10
    r15 = v3480;

    // 0x141c4a062: add rcx, rsi
    rcx = v3563;

    // 0x141c4a065: imul rax, rdi
    rax = v3507;

    // 0x141c4a090: mov rdi, r8
    rdi = v3524;

    // 0x141c4a093: mov r11, r8
    r11 = v3524;

    // 0x141c4a0a3: mov r9, rbx
    r9 = v3626;

    // 0x141c4a0a6: xor r9, r8
    r9 = v3649;

    // 0x141c4a0ad: mov rcx, r9
    rcx = v3660;

    // 0x141c4a0b4: mov rsi, r9
    rsi = v3660;

    // 0x141c4a0bb: shr rsi, cl
    rsi = v3675;

    // 0x141c4a0dc: mov r9, rbx
    r9 = v3626;

    // 0x141c4a0df: xor r9, r8
    r9 = v3710;

    // 0x141c4a0e6: mov rcx, r9
    rcx = v3721;

    // 0x141c4a0ed: mov rdi, r9
    rdi = v3721;

    // 0x141c4a10b: mov r9, rbx
    r9 = v3626;

    // 0x141c4a10e: xor r9, r8
    r9 = v3768;

    // 0x141c4a115: mov rcx, r9
    rcx = v3779;

    // 0x141c4a11c: mov r10, r9
    r10 = v3779;

    // 0x141c4a157: mov r9, rbx
    r9 = v3626;

    // 0x141c4a15a: xor r9, r8
    r9 = v3851;

    // 0x141c4a161: mov rcx, r9
    rcx = v3862;

    // 0x141c4a168: mov r10, r9
    r10 = v3862;

    // 0x141c4a18f: mov r9, rbx
    r9 = v3626;

    // 0x141c4a21e: mov r8, rax
    r8 = v4154;

    // 0x141c4a221: add r15, rdx
    r15 = v4126;

    // 0x141c4a231: mov r9, r11
    r9 = v3639;

    // 0x141c4a238: mov rax, r11
    rax = v3639;

    // 0x141c4a23e: mov rdx, rcx
    rdx = v4172;

    // 0x141c4a263: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2909;

    // 0x141c4a27e: add r13, rcx
    r13 = v4262;

    // 0x141c4a2af: mov rbx, r14
    rbx = v3415;

    // 0x141c4a2b9: mov r11, qword ptr [rbp - 0x88]
    r11 = v3050;

    // 0x141c4a2c3: mov rcx, rdx
    rcx = v4323;

    // 0x141c4a2c6: mov r10, rdx
    r10 = v4323;

    // 0x141c4a2dd: mov rcx, r11
    rcx = v4321;

    // 0x141c4a2e3: mov r11, rdi
    r11 = v4252;

    // 0x141c4a2e9: mov rdi, rcx
    rdi = v4366;

    // 0x141c4a304: add r14, rdx
    r14 = v4399;

    // 0x141c4a318: mov rcx, r10
    rcx = v4333;

    // 0x141c4a343: add r10, rdx
    r10 = v4469;

    // 0x141c4a353: mov rdx, r9
    rdx = v4179;

    // 0x141c4a388: mov r8, qword ptr [rbp - 0x28]
    r8 = v3089;

    // 0x141c4a38c: mov rdi, r8
    rdi = v4564;

    // 0x141c4a38f: xor rdi, rdx
    rdi = t8;

    // 0x141c4a392: imul rdi, rdx
    rdi = t9;

    // 0x141c4a396: mov rcx, rdi
    rcx = v4575;

    // 0x141c4a399: shr rcx, 0x3c
    rcx = t10;

    // 0x141c4a3a4: mov r12, rdi
    r12 = v4575;

    // 0x141c4a3a7: shr r12, 0x20
    r12 = t11;

    // 0x141c4a3ab: shr r12, cl
    r12 = t12;

    // 0x141c4a3b1: add rbx, rax
    rbx = v4615;

    // 0x141c4a3b4: xor r12, rdi
    r12 = t13;

    // 0x141c4a3b7: imul r12, rdx
    r12 = t14;

    // 0x141c4a3c5: mov r11, r8
    r11 = v4564;

    // 0x141c4a3c8: xor r11, r9
    r11 = t15;

    // 0x141c4a3cb: imul r11, r9
    r11 = t16;

    // 0x141c4a3cf: mov rcx, r11
    rcx = v4653;

    // 0x141c4a3d2: shr rcx, 0x3c
    rcx = t17;

    // 0x141c4a3d6: mov rsi, r11
    rsi = v4653;

    // 0x141c4a3d9: shr rsi, 0x20
    rsi = t18;

    // 0x141c4a3dd: shr rsi, cl
    rsi = t19;

    // 0x141c4a3ea: mov rax, r8
    rax = v4564;

    // 0x141c4a3ed: xor rax, rdi
    rax = t20;

    // 0x141c4a3f0: imul rax, rdi
    rax = t21;

    // 0x141c4a3f4: mov rcx, rax
    rcx = v4693;

    // 0x141c4a3f7: shr rcx, 0x3c
    rcx = t22;

    // 0x141c4a3fb: mov rdx, rax
    rdx = v4693;

    // 0x141c4a3fe: shr rdx, 0x20
    rdx = t23;

    // 0x141c4a402: shr rdx, cl
    rdx = t24;

    // 0x141c4a405: xor rsi, r11
    rsi = t25;

    // 0x141c4a408: imul rsi, r9
    rsi = t26;

    // 0x141c4a40c: xor rdx, rax
    rdx = t27;

    // 0x141c4a40f: imul rdx, rdi
    rdx = t28;

    // 0x141c4a41d: xor r8, rax
    r8 = t29;

    // 0x141c4a420: imul r8, rax
    r8 = t30;

    // 0x141c4a424: mov rcx, r8
    rcx = v4753;

    // 0x141c4a427: shr rcx, 0x3c
    rcx = t31;

    // 0x141c4a42b: mov r9, r8
    r9 = v4753;

    // 0x141c4a42e: shr r9, 0x20
    r9 = t32;

    // 0x141c4a432: shr r9, cl
    r9 = t33;

    // 0x141c4a435: xor r9, r8
    r9 = t34;

    // 0x141c4a438: imul r9, rax
    r9 = t35;

    // 0x141c4a43c: mov r11, qword ptr [rbp - 0x100]
    r11 = v2838;

    // 0x141c4a45b: xor rsi, r12
    rsi = t36;

    // 0x141c4a45e: xor rdx, r12
    rdx = t37;

    // 0x141c4a461: xor r9, r12
    r9 = t38;

    // 0x141c4a475: setne dil
    rdi = t39;

    // 0x141c4a480: sete cl
    rcx = t40;

    // 0x141c4a483: mov rdi, rcx
    rdi = v4884;

    // 0x141c4a492: xor rax, rdx
    rax = t41;

    // 0x141c4a495: setne cl
    rcx = t42;

    // 0x141c4a4ab: xor rcx, rsi
    rcx = t43;

    // 0x141c4a4ae: setne dl
    rdx = t44;

    // 0x141c4a4ba: or rcx, rax
    rcx = t45;

    // 0x141c4a4bd: mov rax, qword ptr [rbp - 0x98]
    rax = v3128;

    // 0x141c4a4cf: mov rax, qword ptr [rbp - 0x148]
    rax = v4289;

    // 0x141c4a4db: sete dl
    rdx = t46;

    // 0x141c4a4de: and edi, edx
    rdi = t47;

    // 0x141c4a4e4: mov rax, qword ptr [rbp - 0x90]
    rax = v2966;

    // 0x141c4a4f5: add rax, rcx
    rax = t48;

    // 0x141c4a509: mov r15, qword ptr [rbp - 0x78]
    r15 = v4317;

    // 0x141c4a510: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3639;

    // 0x141c4a514: mov rcx, rdi
    rcx = v5043;

    // 0x141c4a538: mov r13, qword ptr [rbp - 0x38]
    r13 = v4160;

    // 0x141c4a540: mov rax, rcx
    rax = v5075;

    // 0x141c4a543: mov r9, rcx
    r9 = v5075;

    // 0x141c4a549: add rax, rdx
    rax = v5093;

    // 0x141c4a563: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3050;

    // 0x141c4a577: mov rdx, rsi
    rdx = v4962;

    // 0x141c4a57a: mov rsi, qword ptr [r14 + rsi]
    rsi = v4975;

    // 0x141c4a585: mov rsi, qword ptr [r10 + rdx]
    rsi = v4975;

    // 0x141c4a590: mov rsi, qword ptr [rbx + rdx]
    rsi = v4975;

    // 0x141c4a5a3: mov r11, rdx
    r11 = v5149;

    // 0x141c4a5d4: mov r10, qword ptr [rbp - 0x110]
    r10 = v3505;

    // 0x141c4a5df: add rdx, rsi
    rdx = v5244;

    // 0x141c4a5e2: mov rsi, rdx
    rsi = v5258;

    // 0x141c4a5f2: mov rax, rcx
    rax = v5120;

    // 0x141c4a60f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3391;

    // 0x141c4a613: imul rsi, rbx
    rsi = v5266;

    // 0x141c4a617: mov r8, rsi
    r8 = v5309;

    // 0x141c4a61a: mov rdx, rdi
    rdx = v5279;

    // 0x141c4a62e: mov rsi, rdx
    rsi = v5353;

    // 0x141c4a631: mov r9, r8
    r9 = v5313;

    // 0x141c4a63b: add rcx, rsi
    rcx = v5365;

    // 0x141c4a64f: mov r12, qword ptr [rbp - 0x30]
    r12 = v4323;

    // 0x141c4a653: mov rdi, r12
    rdi = v5405;

    // 0x141c4a666: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4366;

    // 0x141c4a681: add rcx, r8
    rcx = v5439;

    // 0x141c4a6a1: imul rcx, rbx
    rcx = v5451;

    // 0x141c4a6a5: mov rax, rdx
    rax = v5353;

    // 0x141c4a6af: add r8, rax
    r8 = v5492;

    // 0x141c4a6e3: mov r8, r10
    r8 = v5252;

    // 0x141c4a6ea: add rdi, rsi
    rdi = v5560;

    // 0x141c4a705: imul rdi, rbx
    rdi = v5574;

    // 0x141c4a71a: mov r10, r13
    r10 = v5083;

    // 0x141c4a721: add rax, rdx
    rax = v5645;

    // 0x141c4a724: mov r9, rax
    r9 = v5661;

    // 0x141c4a734: mov r14, qword ptr [rbp - 0x40]
    r14 = v3639;

    // 0x141c4a738: mov rdx, r14
    rdx = v5680;

    // 0x141c4a758: mov r12, r15
    r12 = v5034;

    // 0x141c4a75e: mov rdi, rdx
    rdi = v5704;

    // 0x141c4a772: add rdx, rsi
    rdx = v5725;

    // 0x141c4a775: imul rdx, rbx
    rdx = v5737;

    // 0x141c4a779: mov r13, rbx
    r13 = v5307;

    // 0x141c4a77c: mov rsi, rdi
    rsi = v5721;

    // 0x141c4a77f: mov rax, r14
    rax = v5680;

    // 0x141c4a788: mov rdi, rax
    rdi = v5763;

    // 0x141c4a798: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5334;

    // 0x141c4a7a3: add rax, rcx
    rax = v5775;

    // 0x141c4a7a6: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2909;

    // 0x141c4a7b0: mov r14, qword ptr [rbp - 0x100]
    r14 = v2838;

    // 0x141c4a7bb: add rsi, rax
    rsi = v5807;

    // 0x141c4a7c5: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3076;

    // 0x141c4a7cc: mov rax, rsi
    rax = v5840;

    // 0x141c4a7fc: add rax, rcx
    rax = v5853;

    // 0x141c4a7ff: mov r10, qword ptr [rbp - 0x80]
    r10 = v4991;

    // 0x141c4a803: mov rdx, r10
    rdx = v5880;

    // 0x141c4a806: imul rdx, qword ptr [rbp - 0x90]
    rdx = t49;

    // 0x141c4a815: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3306;

    // 0x141c4a81c: sub rcx, rdx
    rcx = t50;

    // 0x141c4a826: mov rdx, rcx
    rdx = v5901;

    // 0x141c4a829: sub rdx, rdi
    rdx = t51;

    // 0x141c4a83a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5377;

    // 0x141c4a846: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5504;

    // 0x141c4a886: mov rsi, rax
    rsi = v5872;

    // 0x141c4a891: mov rdx, rax
    rdx = v5872;

    // 0x141c4a8c8: mov rcx, rax
    rcx = v5872;

    // 0x141c4a937: mov r11, r13
    r11 = v5749;

    // 0x141c4a93a: imul rcx, r13
    rcx = v6350;

    // 0x141c4a93e: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5130;

    // 0x141c4a952: add r13, rcx
    r13 = v6382;

    // 0x141c4a966: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3089;

    // 0x141c4a96a: xor rsi, rdx
    rsi = t52;

    // 0x141c4a96d: imul rsi, rdx
    rsi = t53;

    // 0x141c4a971: mov rcx, rsi
    rcx = v6424;

    // 0x141c4a974: shr rcx, 0x3c
    rcx = t54;

    // 0x141c4a978: mov rax, rsi
    rax = v6424;

    // 0x141c4a97b: shr rax, 0x20
    rax = t55;

    // 0x141c4a97f: shr rax, cl
    rax = t56;

    // 0x141c4a982: xor rax, rsi
    rax = t57;

    // 0x141c4a985: mov r8, rax
    r8 = v6453;

    // 0x141c4a992: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3037;

    // 0x141c4a996: mov rdi, rbx
    rdi = v6464;

    // 0x141c4a999: xor rdi, rsi
    rdi = t58;

    // 0x141c4a99c: imul rdi, rsi
    rdi = t59;

    // 0x141c4a9a0: mov rcx, rdi
    rcx = v6475;

    // 0x141c4a9a3: shr rcx, 0x3c
    rcx = t60;

    // 0x141c4a9a7: mov rax, rdi
    rax = v6475;

    // 0x141c4a9aa: shr rax, 0x20
    rax = t61;

    // 0x141c4a9ae: shr rax, cl
    rax = t62;

    // 0x141c4a9b1: imul r8, rdx
    r8 = t63;

    // 0x141c4a9b5: xor r8, qword ptr [rbp - 0x58]
    r8 = t64;

    // 0x141c4a9b9: mov r9, r8
    r9 = v6508;

    // 0x141c4a9c3: xor rax, rdi
    rax = t65;

    // 0x141c4a9c6: imul rax, rsi
    rax = t66;

    // 0x141c4a9d4: mov rdi, rbx
    rdi = v6464;

    // 0x141c4a9d7: xor rdi, rsi
    rdi = t67;

    // 0x141c4a9da: imul rdi, rsi
    rdi = t68;

    // 0x141c4a9de: mov rcx, rdi
    rcx = v6550;

    // 0x141c4a9e1: shr rcx, 0x3c
    rcx = t69;

    // 0x141c4a9e5: mov rdx, rdi
    rdx = v6550;

    // 0x141c4a9e8: shr rdx, 0x20
    rdx = t70;

    // 0x141c4a9ec: shr rdx, cl
    rdx = t71;

    // 0x141c4a9ef: xor rdx, rdi
    rdx = t72;

    // 0x141c4a9f2: imul rdx, rsi
    rdx = t73;

    // 0x141c4a9f6: xor rdx, rax
    rdx = t74;

    // 0x141c4aa03: mov rdi, rbx
    rdi = v6464;

    // 0x141c4aa06: xor rdi, rsi
    rdi = t75;

    // 0x141c4aa09: imul rdi, rsi
    rdi = t76;

    // 0x141c4aa0d: mov rcx, rdi
    rcx = v6608;

    // 0x141c4aa10: shr rcx, 0x3c
    rcx = t77;

    // 0x141c4aa14: mov r8, rdi
    r8 = v6608;

    // 0x141c4aa17: shr r8, 0x20
    r8 = t78;

    // 0x141c4aa1b: shr r8, cl
    r8 = t79;

    // 0x141c4aa28: xor rcx, rdx
    rcx = t80;

    // 0x141c4aa2b: xor r8, rdi
    r8 = t81;

    // 0x141c4aa2e: imul r8, rsi
    r8 = t82;

    // 0x141c4aa32: xor r8, rax
    r8 = t83;

    // 0x141c4aa3f: xor rdi, r8
    rdi = t84;

    // 0x141c4aa42: or rdi, rcx
    rdi = t85;

    // 0x141c4aa4f: mov rsi, rbx
    rsi = v6464;

    // 0x141c4aa52: xor rsi, rdx
    rsi = t86;

    // 0x141c4aa55: imul rsi, rdx
    rsi = t87;

    // 0x141c4aa59: mov rcx, rsi
    rcx = v6691;

    // 0x141c4aa5c: shr rcx, 0x3c
    rcx = t88;

    // 0x141c4aa60: mov r8, rsi
    r8 = v6691;

    // 0x141c4aa63: shr r8, 0x20
    r8 = t89;

    // 0x141c4aa67: shr r8, cl
    r8 = t90;

    // 0x141c4aa6a: xor r8, rsi
    r8 = t91;

    // 0x141c4aa6d: imul r8, rdx
    r8 = t92;

    // 0x141c4aa71: xor r8, rax
    r8 = t93;

    // 0x141c4aa7e: xor rcx, r8
    rcx = t94;

    // 0x141c4aa8b: add rsi, r9
    rsi = t95;

    // 0x141c4aa8e: imul rsi, r10
    rsi = t96;

    // 0x141c4aa92: mov rdx, r12
    rdx = v5711;

    // 0x141c4aaa3: mov r10, r12
    r10 = v5711;

    // 0x141c4aab7: sub rdx, rsi
    rdx = t97;

    // 0x141c4aaba: imul rdx, r8
    rdx = v6800;

    // 0x141c4aac1: or rcx, rdi
    rcx = t98;

    // 0x141c4aac4: sete r8b
    r8 = t99;

    // 0x141c4aad2: mov r9, rbx
    r9 = v6464;

    // 0x141c4aad5: xor r9, rdi
    r9 = t100;

    // 0x141c4aad8: imul r9, rdi
    r9 = t101;

    // 0x141c4aadc: mov rcx, r9
    rcx = v6839;

    // 0x141c4aadf: shr rcx, 0x3c
    rcx = t102;

    // 0x141c4aae3: mov rbx, r9
    rbx = v6839;

    // 0x141c4aae6: shr rbx, 0x20
    rbx = t103;

    // 0x141c4aaea: shr rbx, cl
    rbx = t104;

    // 0x141c4aaed: xor rbx, r9
    rbx = t105;

    // 0x141c4aaf0: imul rbx, rdi
    rbx = t106;

    // 0x141c4aaf4: xor rbx, rax
    rbx = t107;

    // 0x141c4aafe: add rdx, rsi
    rdx = t108;

    // 0x141c4ab01: mov rcx, rbx
    rcx = v6879;

    // 0x141c4ab04: sub rcx, rdx
    rcx = t109;

    // 0x141c4ab11: add rax, rcx
    rax = t110;

    // 0x141c4ab14: and r8d, r11d
    r8 = t111;

    // 0x141c4ab1b: imul rax, r8
    rax = t112;

    // 0x141c4ab1f: add rax, rdx
    rax = t113;

    // 0x141c4ab2c: mov r9, qword ptr [rbp - 0x120]
    r9 = v3927;

    // 0x141c4ab33: mov rdi, r9
    rdi = v6958;

    // 0x141c4ab36: xor rdi, rdx
    rdi = v6956;

    // 0x141c4ab3d: mov rcx, rdi
    rcx = v6969;

    // 0x141c4ab44: mov rsi, rdi
    rsi = v6969;

    // 0x141c4ab5b: mov r8, r9
    r8 = v6958;

    // 0x141c4ab5e: xor r8, rdi
    r8 = v7005;

    // 0x141c4ab65: mov rcx, r8
    rcx = v7016;

    // 0x141c4ab6c: mov r13, r8
    r13 = v7016;

    // 0x141c4ab81: mov rcx, r11
    rcx = v6358;

    // 0x141c4ab9b: sub rbx, rax
    rbx = t114;

    // 0x141c4aba5: mov r11, r14
    r11 = v5815;

    // 0x141c4abab: lea r15, [rax + rbx]
    r15 = v6948;

    // 0x141c4abb9: sub rdx, r15
    rdx = t115;

    // 0x141c4abf6: mov rdi, r9
    rdi = v6958;

    // 0x141c4abf9: xor rdi, rsi
    rdi = v7179;

    // 0x141c4ac00: mov rcx, rdi
    rcx = v7190;

    // 0x141c4ac07: mov r8, rdi
    r8 = v7190;

    // 0x141c4ac11: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5960;

    // 0x141c4ac15: mov r10, qword ptr [rbp - 0x30]
    r10 = v5584;

    // 0x141c4ac56: mov r8, r9
    r8 = v6958;

    // 0x141c4ac59: mov r10, r9
    r10 = v6958;

    // 0x141c4ac5c: xor r8, rdi
    r8 = v7292;

    // 0x141c4ac63: mov rcx, r8
    rcx = v7305;

    // 0x141c4ac6a: mov r9, r8
    r9 = v7305;

    // 0x141c4ac74: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5603;

    // 0x141c4ac7b: mov r12, qword ptr [rbp - 0x20]
    r12 = v5977;

    // 0x141c4ac87: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5626;

    // 0x141c4ac8e: mov r12, qword ptr [rbp - 0x18]
    r12 = v5992;

    // 0x141c4acaa: mov r14, r11
    r14 = v7098;

    // 0x141c4acdc: xor r10, rsi
    r10 = v7440;

    // 0x141c4ace3: mov rcx, r10
    rcx = v7449;

    // 0x141c4acea: mov r11, r10
    r11 = v7449;

    // 0x141c4acfe: sub r11, rax
    r11 = t116;

    // 0x141c4ad01: sub r11, rbx
    r11 = v7496;

    // 0x141c4ad04: sub r11, rdx
    r11 = v7504;

    // 0x141c4ad11: add rcx, r11
    rcx = t117;

    // 0x141c4ad23: add r15, rdx
    r15 = v7107;

    // 0x141c4ad26: add r15, rcx
    r15 = v7554;

    // 0x141c4ad33: sub rdi, r15
    rdi = t118;

    // 0x141c4ad36: add rax, qword ptr [rbp - 0x150]
    rax = t119;

    // 0x141c4ad3d: add rax, rbx
    rax = v7580;

    // 0x141c4ad40: add rax, rdx
    rax = v7588;

    // 0x141c4ad43: add rax, rcx
    rax = v7596;

    // 0x141c4ad50: add rcx, rax
    rcx = t120;

    // 0x141c4ad53: mov rax, qword ptr [rbp - 0x38]
    rax = v4160;

    // 0x141c4ad65: add rcx, rdi
    rcx = v7614;

    // 0x141c4ad76: mov r12, qword ptr [rbp - 0x78]
    r12 = v4317;

    // 0x141c4ad87: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2998;

    // 0x141c4ad8e: imul rdi, r14
    rdi = t121;

    // 0x141c4ad92: mov r11, qword ptr [rbp - 0x70]
    r11 = v2919;

    // 0x141c4ada3: add rdi, r11
    rdi = t122;

    // 0x141c4ada6: add rdi, rdx
    rdi = t123;

    // 0x141c4ada9: mov r13, qword ptr [rbp - 0x80]
    r13 = v4991;

    // 0x141c4adad: imul rdi, r13
    rdi = t124;

    // 0x141c4adba: mov r8, qword ptr [rbp - 0x20]
    r8 = v7338;

    // 0x141c4adc1: sub rdx, rdi
    rdx = t125;

    // 0x141c4adc4: add r11, rdx
    r11 = t126;

    // 0x141c4add1: imul r9, r14
    r9 = t127;

    // 0x141c4add5: add r9, rdx
    r9 = t128;

    // 0x141c4ade1: mov rbx, qword ptr [rbp - 0x130]
    rbx = v5151;

    // 0x141c4adeb: add rdx, r14
    rdx = t129;

    // 0x141c4adee: add r8, r11
    r8 = v7754;

    // 0x141c4adf1: add rbx, r11
    rbx = t130;

    // 0x141c4adf4: mov r14, qword ptr [rbp - 0x30]
    r14 = v7223;

    // 0x141c4adfb: add r14, r11
    r14 = v7754;

    // 0x141c4adfe: mov r11, qword ptr [rbp - 0x48]
    r11 = v2909;

    // 0x141c4ae02: sub r9, r11
    r9 = t131;

    // 0x141c4ae05: sub r9, rax
    r9 = t132;

    // 0x141c4ae08: sub rdx, r11
    rdx = t133;

    // 0x141c4ae0b: sub rdx, rax
    rdx = t134;

    // 0x141c4ae11: add rax, rdi
    rax = t135;

    // 0x141c4ae14: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6780;

    // 0x141c4ae18: imul r8, rsi
    r8 = v7810;

    // 0x141c4ae1c: sub r9, r8
    r9 = t136;

    // 0x141c4ae1f: sub rdx, r8
    rdx = t137;

    // 0x141c4ae22: sub rbx, r8
    rbx = t138;

    // 0x141c4ae25: sub r14, r8
    r14 = t139;

    // 0x141c4ae28: add rax, r8
    rax = t140;

    // 0x141c4ae2b: mov r10, qword ptr [rbp - 0x50]
    r10 = v6926;

    // 0x141c4ae2f: imul r9, r10
    r9 = t141;

    // 0x141c4ae33: sub rdx, r9
    rdx = t142;

    // 0x141c4ae36: sub rbx, r9
    rbx = t143;

    // 0x141c4ae39: sub r14, r9
    r14 = t144;

    // 0x141c4ae3c: add rax, r9
    rax = t145;

    // 0x141c4ae44: sub rbx, rdx
    rbx = v7953;

    // 0x141c4ae47: sub r14, rdx
    r14 = v7961;

    // 0x141c4ae4a: add rax, rdx
    rax = v7969;

    // 0x141c4ae4d: mov r15, qword ptr [rbp - 0x10]
    r15 = v7532;

    // 0x141c4ae51: or r15, qword ptr [rbp - 0x40]
    r15 = v7119;

    // 0x141c4ae60: sub r14, rbx
    r14 = v7989;

    // 0x141c4ae63: add rax, rbx
    rax = v7997;

    // 0x141c4ae70: add rcx, rax
    rcx = t146;

    // 0x141c4ae78: add rcx, r14
    rcx = v8047;

    // 0x141c4ae8f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2919;

    // 0x141c4ae96: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3011;

    // 0x141c4ae9d: add rbx, rcx
    rbx = t147;

    // 0x141c4aeaa: imul rdx, rcx
    rdx = t148;

    // 0x141c4aeb8: lea r8, [rbx + rcx]
    r8 = t149;

    // 0x141c4aebc: imul r8, r13
    r8 = t150;

    // 0x141c4aec0: sub rcx, r8
    rcx = t151;

    // 0x141c4aec3: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3024;

    // 0x141c4aeca: lea rdi, [rcx + r14]
    rdi = t152;

    // 0x141c4aece: sub rdi, r11
    rdi = t153;

    // 0x141c4aed1: sub rdi, rax
    rdi = t154;

    // 0x141c4aed4: add rdx, rcx
    rdx = t155;

    // 0x141c4aed7: sub rdx, r11
    rdx = t156;

    // 0x141c4aeda: sub rdx, rax
    rdx = t157;

    // 0x141c4aedd: add rbx, rcx
    rbx = t158;

    // 0x141c4aee0: sub rcx, rax
    rcx = t159;

    // 0x141c4aee6: add rax, r8
    rax = t160;

    // 0x141c4aee9: mov r12, rsi
    r12 = v7893;

    // 0x141c4aeec: imul rdi, rsi
    rdi = v8141;

    // 0x141c4aef0: sub rdx, rdi
    rdx = t161;

    // 0x141c4aef3: sub rbx, rdi
    rbx = t162;

    // 0x141c4aef6: sub rcx, rdi
    rcx = t163;

    // 0x141c4aef9: add rax, rdi
    rax = t164;

    // 0x141c4aefc: imul rdx, r10
    rdx = t165;

    // 0x141c4af00: mov r9, r10
    r9 = v7939;

    // 0x141c4af03: sub rbx, rdx
    rbx = t166;

    // 0x141c4af06: mov rdi, rcx
    rdi = v8227;

    // 0x141c4af09: sub rdi, r11
    rdi = t167;

    // 0x141c4af0c: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5177;

    // 0x141c4af13: add rdi, r8
    rdi = t168;

    // 0x141c4af16: sub rdi, rdx
    rdi = t169;

    // 0x141c4af19: sub rcx, rdx
    rcx = t170;

    // 0x141c4af1c: add rax, rdx
    rax = t171;

    // 0x141c4af1f: mov rdx, rbx
    rdx = v8249;

    // 0x141c4af22: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7069;

    // 0x141c4af2a: sub rdi, rdx
    rdi = v8277;

    // 0x141c4af2d: mov r10, qword ptr [rbp - 0x18]
    r10 = v7355;

    // 0x141c4af38: add rcx, r10
    rcx = t172;

    // 0x141c4af3b: sub rcx, rdx
    rcx = v8338;

    // 0x141c4af3e: add rax, rdx
    rax = v8293;

    // 0x141c4af45: sub rcx, rdi
    rcx = v8346;

    // 0x141c4af48: add rax, rdi
    rax = v8354;

    // 0x141c4af55: add rdx, rax
    rdx = t173;

    // 0x141c4af58: mov r10, qword ptr [rbp - 0x38]
    r10 = v7631;

    // 0x141c4af60: add rdx, rcx
    rdx = v8384;

    // 0x141c4af6a: mov rsi, qword ptr [rbp - 0x180]
    rsi = v7263;

    // 0x141c4af88: mov dl, byte ptr [rbp - 0xf0]
    rdx = t174;

    // 0x141c4afa1: mov rsi, r10
    rsi = v8392;

    // 0x141c4afa9: imul rax, r14
    rax = v8426;

    // 0x141c4afb7: mov rax, qword ptr [rbp - 0xe0]
    rax = v3325;

    // 0x141c4afbe: sub rax, r11
    rax = t175;

    // 0x141c4afc1: mov r10, r12
    r10 = v8205;

    // 0x141c4afc4: or r10, rbx
    r10 = v8534;

    // 0x141c4afce: or r10, qword ptr [rbp - 0x40]
    r10 = v8536;

    // 0x141c4afd2: or r10, r9
    r10 = t176;

    // 0x141c4afdc: or r10, r13
    r10 = t177;

    // 0x141c4afdf: or r10, qword ptr [rbp - 0x10]
    r10 = v8579;

    // 0x141c4afe3: or r10, rsi
    r10 = v8586;

    // 0x141c4afe6: imul r10, rax
    r10 = t178;

    // 0x141c4affe: mov rdi, rax
    rdi = v8614;

    // 0x141c4b005: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7338;

    // 0x141c4b00b: mov rax, qword ptr [rbp - 0x98]
    rax = v3128;

    // 0x141c4b012: or ecx, eax
    rcx = t179;

    // 0x141c4b014: lea r11d, [rsi + rax]
    r11 = t180;

    // 0x141c4b018: mov r8, rax
    r8 = v8639;

    // 0x141c4b01b: mov eax, r11d
    rax = t180;

    // 0x141c4b021: add r10, rdi
    r10 = t181;

    // 0x141c4b039: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3063;

    // 0x141c4b03d: sub rcx, rdi
    rcx = t182;

    // 0x141c4b04e: add rcx, r15
    rcx = t183;

    // 0x141c4b051: imul rcx, r13
    rcx = t184;

    // 0x141c4b061: mov ebx, r8d
    rbx = t185;

    // 0x141c4b064: and ebx, edi
    rbx = t186;

    // 0x141c4b066: and eax, edi
    rax = t187;

    // 0x141c4b06b: mov rcx, r8
    rcx = v8652;

    // 0x141c4b06e: shr rcx, 0x17
    rcx = t188;

    // 0x141c4b072: mov r12d, ecx
    r12 = t189;

    // 0x141c4b075: and r12d, edi
    r12 = t190;

    // 0x141c4b078: mov rdx, rsi
    rdx = v8635;

    // 0x141c4b07b: mov r13, rsi
    r13 = v8635;

    // 0x141c4b082: lea r9d, [rdx + rcx]
    r9 = t191;

    // 0x141c4b086: or ecx, edx
    rcx = t192;

    // 0x141c4b08d: seta r8b
    r8 = t193;

    // 0x141c4b097: seta r14b
    r14 = t194;

    // 0x141c4b0a5: mov rsi, qword ptr [rbp - 0x190]
    rsi = v5821;

    // 0x141c4b0ac: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v6394;

    // 0x141c4b0b7: add r9d, r8d
    r9 = t195;

    // 0x141c4b0ba: mov ebx, r9d
    rbx = t195;

    // 0x141c4b0bd: and ebx, edi
    rbx = t196;

    // 0x141c4b0bf: sub r9d, ecx
    r9 = t197;

    // 0x141c4b0c2: sub r9d, r14d
    r9 = t198;

    // 0x141c4b0c5: and edi, r9d
    rdi = t199;

    // 0x141c4b0c8: shl r9, 0x17
    r9 = t200;

    // 0x141c4b0cc: or r11, r9
    r11 = v8904;

    // 0x141c4b0cf: mov r9, qword ptr [rbp - 0x98]
    r9 = v3128;

    // 0x141c4b0d6: shr r9, 0x2e
    r9 = t201;

    // 0x141c4b0da: mov rax, r13
    rax = v8788;

    // 0x141c4b0e4: or r13d, r9d
    r13 = t202;

    // 0x141c4b0ec: seta sil
    rsi = t203;

    // 0x141c4b0f0: add edx, r8d
    rdx = t204;

    // 0x141c4b0fc: sete r12b
    r12 = t205;

    // 0x141c4b100: and r12d, r8d
    r12 = t206;

    // 0x141c4b103: or r12d, esi
    r12 = t207;

    // 0x141c4b10a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2673;

    // 0x141c4b111: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7648;

    // 0x141c4b118: mov rdi, qword ptr [rbp - 0x178]
    rdi = v8059;

    // 0x141c4b123: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8398;

    // 0x141c4b12e: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8505;

    // 0x141c4b13d: seta dl
    rdx = t208;

    // 0x141c4b140: add ecx, r14d
    rcx = t209;

    // 0x141c4b143: neg ecx
    rcx = t210;

    // 0x141c4b14d: sete sil
    rsi = t211;

    // 0x141c4b151: and esi, r14d
    rsi = t212;

    // 0x141c4b154: or esi, edx
    rsi = t213;

    // 0x141c4b156: add esi, r13d
    rsi = t214;

    // 0x141c4b159: add eax, r9d
    rax = t215;

    // 0x141c4b15c: add eax, r12d
    rax = t216;

    // 0x141c4b15f: sub eax, esi
    rax = t217;

    // 0x141c4b16b: and rdx, r11
    rdx = t218;

    // 0x141c4b16e: shl rax, 0x2e
    rax = t219;

    // 0x141c4b172: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8723;

    // 0x141c4b179: sub r15, rsi
    r15 = t220;

    // 0x141c4b17c: mov rcx, r15
    rcx = v9190;

    // 0x141c4b17f: mov r12, qword ptr [rbp - 0xe8]
    r12 = v8674;

    // 0x141c4b186: sub rcx, r12
    rcx = t221;

    // 0x141c4b189: add rdx, rcx
    rdx = t222;

    // 0x141c4b18c: add rdx, rax
    rdx = t223;

    // 0x141c4b18f: add r15, qword ptr [rbp - 0x60]
    r15 = t224;

    // 0x141c4b193: mov r14, qword ptr [rbp - 0x58]
    r14 = v6780;

    // 0x141c4b197: imul rdx, r14
    rdx = v9218;

    // 0x141c4b19b: mov rax, qword ptr [rbp - 0x50]
    rax = v6926;

    // 0x141c4b19f: mov r13, qword ptr [rbp - 0x28]
    r13 = v7069;

    // 0x141c4b1a3: or rax, r13
    rax = v9240;

    // 0x141c4b1aa: sub r15, rdx
    r15 = t225;

    // 0x141c4b1ad: imul r15, rax
    r15 = t226;

    // 0x141c4b1b1: mov rax, qword ptr [rbp - 0x130]
    rax = v5151;

    // 0x141c4b1b8: mov r8, rax
    r8 = v9274;

    // 0x141c4b1cd: mov r11, rax
    r11 = v9274;

    // 0x141c4b1ea: mov r8, r11
    r8 = v9298;

    // 0x141c4b1fd: add r8, rcx
    r8 = t227;

    // 0x141c4b200: add r8, r10
    r8 = t228;

    // 0x141c4b203: mov r9, r8
    r9 = v9382;

    // 0x141c4b206: mov r10, qword ptr [rbp - 0x30]
    r10 = v7223;

    // 0x141c4b20a: mov r8, r10
    r8 = v9392;

    // 0x141c4b21f: mov rbx, r10
    rbx = v9392;

    // 0x141c4b222: add rax, rcx
    rax = v9202;

    // 0x141c4b229: add rax, r8
    rax = v9437;

    // 0x141c4b22c: add rsi, r12
    rsi = t229;

    // 0x141c4b22f: mov rcx, r9
    rcx = v9390;

    // 0x141c4b232: sub rcx, rdx
    rcx = t230;

    // 0x141c4b235: sub rax, rdx
    rax = t231;

    // 0x141c4b238: add rsi, rdx
    rsi = t232;

    // 0x141c4b23b: sub rcx, r15
    rcx = t233;

    // 0x141c4b23e: sub rax, r15
    rax = t234;

    // 0x141c4b241: add rsi, r15
    rsi = t235;

    // 0x141c4b244: mov r12, qword ptr [rbp - 0xc8]
    r12 = v8007;

    // 0x141c4b24f: sub rax, rcx
    rax = v9502;

    // 0x141c4b252: add rsi, rcx
    rsi = v9510;

    // 0x141c4b25f: add rcx, rsi
    rcx = t236;

    // 0x141c4b262: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7631;

    // 0x141c4b26a: add rcx, rax
    rcx = v9542;

    // 0x141c4b26d: mov r9, qword ptr [rbp - 0x140]
    r9 = v2673;

    // 0x141c4b285: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3076;

    // 0x141c4b290: mov rdx, qword ptr [rbp - 0x198]
    rdx = v6305;

    // 0x141c4b29a: imul rax, qword ptr [rbp - 0x80]
    rax = t237;

    // 0x141c4b29f: add rax, rdx
    rax = t238;

    // 0x141c4b2be: sub rcx, rax
    rcx = t239;

    // 0x141c4b2c1: mov r8, rcx
    r8 = v9619;

    // 0x141c4b2c4: imul r8, r14
    r8 = v9627;

    // 0x141c4b2c8: sub rdi, rax
    rdi = t239;

    // 0x141c4b2cb: sub rdi, r8
    rdi = t240;

    // 0x141c4b2ce: mov r10, qword ptr [rbp - 0x50]
    r10 = v6926;

    // 0x141c4b2d2: imul rdi, r10
    rdi = t241;

    // 0x141c4b2d6: sub rdx, rax
    rdx = t239;

    // 0x141c4b2d9: sub rdx, r8
    rdx = t242;

    // 0x141c4b2dc: add r8, rdi
    r8 = t243;

    // 0x141c4b2df: sub rdx, rdi
    rdx = t244;

    // 0x141c4b2e2: add rax, r8
    rax = t245;

    // 0x141c4b2e5: sub rcx, r8
    rcx = t246;

    // 0x141c4b2ec: add rax, rdx
    rax = v9687;

    // 0x141c4b2ef: sub rcx, rdx
    rcx = v9695;

    // 0x141c4b2f2: mov rdi, rsi
    rdi = v9550;

    // 0x141c4b2f5: mov rdx, rsi
    rdx = v9550;

    // 0x141c4b2f8: or rdx, r12
    rdx = v9518;

    // 0x141c4b2ff: add rcx, rax
    rcx = v9707;

    // 0x141c4b302: mov rsi, r9
    rsi = v9564;

    // 0x141c4b30c: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4933;

    // 0x141c4b313: or rcx, qword ptr [rbp - 0x1b8]
    rcx = t247;

    // 0x141c4b31a: mov rax, qword ptr [rbp - 0x1c0]
    rax = v4871;

    // 0x141c4b321: or rax, rcx
    rax = t248;

    // 0x141c4b324: or rax, qword ptr [rbp - 0xe0]
    rax = t249;

    // 0x141c4b32b: mov r14, qword ptr [rbp - 0x10]
    r14 = v7532;

    // 0x141c4b32f: or rax, r14
    rax = v9777;

    // 0x141c4b332: or rax, rdi
    rax = v9786;

    // 0x141c4b335: mov r11, rdi
    r11 = v9723;

    // 0x141c4b338: mov rcx, rax
    rcx = v9793;

    // 0x141c4b345: imul rax, rcx
    rax = t250;

    // 0x141c4b353: add rcx, rax
    rcx = t251;

    // 0x141c4b365: mov r15, qword ptr [rbp - 0x98]
    r15 = v3128;

    // 0x141c4b36c: mov rax, r15
    rax = v9835;

    // 0x141c4b36f: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v3115;

    // 0x141c4b376: sub rax, rcx
    rax = t252;

    // 0x141c4b379: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8536;

    // 0x141c4b380: or rdx, r10
    rdx = t253;

    // 0x141c4b383: mov r13, r10
    r13 = v9649;

    // 0x141c4b386: imul rdx, rax
    rdx = t254;

    // 0x141c4b38a: mov rax, qword ptr [rbp - 0x1d0]
    rax = v4233;

    // 0x141c4b391: sub rax, rcx
    rax = t255;

    // 0x141c4b394: add rax, qword ptr [rbp - 0x1c8]
    rax = t256;

    // 0x141c4b39b: sub rax, rdx
    rax = t257;

    // 0x141c4b3a2: add rax, rdx
    rax = v9860;

    // 0x141c4b3a5: add rcx, rax
    rcx = t258;

    // 0x141c4b3a8: neg rax
    rax = t259;

    // 0x141c4b3af: add rax, rcx
    rax = v9902;

    // 0x141c4b3b9: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3361;

    // 0x141c4b3c0: or rdi, qword ptr [rbp - 0x70]
    rdi = v8438;

    // 0x141c4b3c4: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v2792;

    // 0x141c4b3cb: sub rcx, rbx
    rcx = v9950;

    // 0x141c4b3ce: mov r8, qword ptr [rbp - 0x148]
    r8 = v4289;

    // 0x141c4b3d5: sub r8, rbx
    r8 = v9960;

    // 0x141c4b3d8: mov r10, qword ptr [rbp - 0x60]
    r10 = v9244;

    // 0x141c4b3dc: or rdi, r10
    rdi = v9970;

    // 0x141c4b3df: mov rax, rcx
    rax = v9952;

    // 0x141c4b3e2: mov rdx, rcx
    rdx = v9952;

    // 0x141c4b3e5: imul rax, rdi
    rax = t260;

    // 0x141c4b3e9: lea rcx, [rax + rbx]
    rcx = v9983;

    // 0x141c4b3ed: sub r8, rax
    r8 = t261;

    // 0x141c4b3f0: sub rdx, rax
    rdx = t262;

    // 0x141c4b3f7: add rcx, r8
    rcx = v9987;

    // 0x141c4b3fa: mov rax, rdx
    rax = v9997;

    // 0x141c4b3fd: sub rax, r8
    rax = v10017;

    // 0x141c4b404: add rax, rcx
    rax = v10009;

    // 0x141c4b40e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3927;

    // 0x141c4b415: mov r8, r15
    r8 = v9835;

    // 0x141c4b418: sub r8, rdx
    r8 = v10052;

    // 0x141c4b41b: imul rdi, r8
    rdi = t263;

    // 0x141c4b429: mov r15, qword ptr [rbp - 0x78]
    r15 = v4317;

    // 0x141c4b430: sub rax, rdx
    rax = v10070;

    // 0x141c4b433: sub rax, rdi
    rax = t264;

    // 0x141c4b440: add rcx, rax
    rcx = t265;

    // 0x141c4b443: lea rax, [rdi + rdx]
    rax = v10062;

    // 0x141c4b447: sub r8, rdi
    r8 = t266;

    // 0x141c4b44e: add rax, rcx
    rax = v10103;

    // 0x141c4b451: sub r8, rcx
    r8 = v10105;

    // 0x141c4b458: add r8, rax
    r8 = v10117;

    // 0x141c4b45b: mov rax, r8
    rax = v10137;

    // 0x141c4b45e: mov rdx, qword ptr [rbp - 0x208]
    rdx = v2869;

    // 0x141c4b465: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v3154;

    // 0x141c4b46c: sub rdx, r8
    rdx = v10147;

    // 0x141c4b46f: mov rcx, qword ptr [rbp - 0x210]
    rcx = v2890;

    // 0x141c4b476: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3141;

    // 0x141c4b47d: sbb rcx, rdi
    rcx = v10159;

    // 0x141c4b493: mov rax, qword ptr [rbp - 0x100]
    rax = v2838;

    // 0x141c4b4aa: mov r9, rax
    r9 = v10191;

    // 0x141c4b4c6: or rdx, rcx
    rdx = v10248;

    // 0x141c4b4c9: add rax, r8
    rax = v10149;

    // 0x141c4b4dd: mov rbx, rsi
    rbx = v9746;

    // 0x141c4b4e0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8319;

    // 0x141c4b4e4: add rdx, qword ptr [rbp - 0x108]
    rdx = t267;

    // 0x141c4b4eb: mov r9, qword ptr [rbp - 0x58]
    r9 = v6780;

    // 0x141c4b4ef: imul rdx, r9
    rdx = v10306;

    // 0x141c4b4f3: mov rax, qword ptr [rbp - 0x90]
    rax = v5013;

    // 0x141c4b4fa: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5884;

    // 0x141c4b501: sub rax, rdi
    rax = t268;

    // 0x141c4b504: sub rax, rdx
    rax = t269;

    // 0x141c4b507: imul rax, r10
    rax = t270;

    // 0x141c4b50b: mov rcx, qword ptr [rbp - 0x138]
    rcx = t271;

    // 0x141c4b512: sub rcx, rdx
    rcx = t272;

    // 0x141c4b515: mov rsi, rdx
    rsi = v10316;

    // 0x141c4b518: sub rcx, rax
    rcx = t273;

    // 0x141c4b51f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5922;

    // 0x141c4b526: add rdx, qword ptr [rbp - 0x20]
    rdx = v10368;

    // 0x141c4b52a: mov r8, qword ptr [rbp - 0x48]
    r8 = v8614;

    // 0x141c4b52e: add r8, rdi
    r8 = t274;

    // 0x141c4b531: sub rdx, rsi
    rdx = t275;

    // 0x141c4b534: add r8, rsi
    r8 = t276;

    // 0x141c4b537: sub rdx, rax
    rdx = t277;

    // 0x141c4b53a: add r8, rax
    r8 = t278;

    // 0x141c4b53d: sub rdx, rcx
    rdx = v10404;

    // 0x141c4b540: add r8, rcx
    r8 = v10412;

    // 0x141c4b547: add r8, rdx
    r8 = v10428;

    // 0x141c4b551: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v6508;

    // 0x141c4b558: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v6879;

    // 0x141c4b55f: sub rdx, rcx
    rdx = t279;

    // 0x141c4b56c: add rax, rdx
    rax = t280;

    // 0x141c4b56f: imul rax, r13
    rax = t281;

    // 0x141c4b573: add rax, rcx
    rax = t282;

    // 0x141c4b580: sub rcx, rax
    rcx = t283;

    // 0x141c4b583: add rax, qword ptr [rbp - 0x150]
    rax = t284;

    // 0x141c4b594: add rdx, rax
    rdx = t285;

    // 0x141c4b597: mov r8, qword ptr [rbp - 0x28]
    r8 = v7069;

    // 0x141c4b59f: add rdx, rcx
    rdx = v10513;

    // 0x141c4b5b3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4991;

    // 0x141c4b5b7: imul rax, rcx
    rax = t286;

    // 0x141c4b5c5: imul rdx, rcx
    rdx = t287;

    // 0x141c4b5d3: add rcx, rdx
    rcx = t288;

    // 0x141c4b5d6: imul rcx, r9
    rcx = v10562;

    // 0x141c4b5da: sub rdx, rcx
    rdx = t289;

    // 0x141c4b5e7: add rsi, rdx
    rsi = t290;

    // 0x141c4b5ea: imul rsi, r13
    rsi = t291;

    // 0x141c4b5ee: sub rdx, rsi
    rdx = t292;

    // 0x141c4b5fb: add rdi, rdx
    rdi = t293;

    // 0x141c4b602: sub rdx, rdi
    rdx = v10596;

    // 0x141c4b60f: add r8, rdx
    r8 = t294;

    // 0x141c4b617: sub rdx, r8
    rdx = v10618;

    // 0x141c4b624: add r9, rdx
    r9 = t295;

    // 0x141c4b62b: sub rdx, r9
    rdx = v10640;

    // 0x141c4b638: add r10, rdx
    r10 = t296;

    // 0x141c4b63f: add rax, qword ptr [rbp - 0x88]
    rax = t297;

    // 0x141c4b646: add rax, rcx
    rax = t298;

    // 0x141c4b649: add rax, rsi
    rax = t299;

    // 0x141c4b64c: add rax, rdi
    rax = v10700;

    // 0x141c4b64f: add rax, r8
    rax = v10708;

    // 0x141c4b652: add rax, r9
    rax = v10716;

    // 0x141c4b655: add rax, r10
    rax = v10724;

    // 0x141c4b662: add rcx, rax
    rcx = t300;

    // 0x141c4b665: add rcx, qword ptr [rbp - 0x68]
    rcx = t301;

    // 0x141c4b669: mov r12, rbx
    r12 = v10302;

    // 0x141c4b673: pop rbp
    rbp = v2057;

    // 0x140402f81: mov rsp, r12
    rsp = v10758;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9034;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9047;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9060;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8664;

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
    r9 = v9556;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9738;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9820;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9922;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10031;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10145;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10440;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10792;

    // 0x14014ff7b: mov rax, rcx
    rax = v10786;

    // 0x14014ff88: mov r10, rsi
    r10 = v10920;

    // 0x14014ff8b: imul r10, r8
    r10 = t302;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10928;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t303;

    // 0x14014ff96: mov rcx, r10
    rcx = v10928;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t304;

    // 0x14014ff9d: shr rbx, cl
    rbx = t305;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10842;

    // 0x14014ffa3: xor rbx, r10
    rbx = t306;

    // 0x14014ffa6: imul rbx, r8
    rbx = t307;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t308;

    // 0x14014ffad: shl rax, 0x30
    rax = t309;

    // 0x14014ffb1: or rax, r9
    rax = t310;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t311;

    // 0x14014ffc9: neg rcx
    rcx = t312;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t313;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t314;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t315;

    // 0x14014fff8: imul rdx, rbx
    rdx = t316;

    // 0x140150003: sub r9, rdx
    r9 = t317;

    // 0x140150006: mov rdx, rax
    rdx = v10984;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t318;
    *(uint8_t*)0x7fff001fee4e = t319;
    *(uint8_t*)0x7fff001fee4d = t320;
    *(uint8_t*)0x7fff001fee4c = t321;
    *(uint8_t*)0x7fff001fee4b = t322;
    *(uint8_t*)0x7fff001fee4a = t323;
    *(uint8_t*)0x7fff001fee49 = t324;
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
    *(uint8_t*)0x7fff001fee77 = t325;
    *(uint8_t*)0x7fff001fee76 = t326;
    *(uint8_t*)0x7fff001fee75 = t327;
    *(uint8_t*)0x7fff001fee74 = t328;
    *(uint8_t*)0x7fff001fee73 = t329;
    *(uint8_t*)0x7fff001fee72 = t330;
    *(uint8_t*)0x7fff001fee71 = t331;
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
    *(uint8_t*)0x7fff001fee97 = t332;
    *(uint8_t*)0x7fff001fee96 = t333;
    *(uint8_t*)0x7fff001fee95 = t334;
    *(uint8_t*)0x7fff001fee94 = t335;
    *(uint8_t*)0x7fff001fee93 = t336;
    *(uint8_t*)0x7fff001fee92 = t337;
    *(uint8_t*)0x7fff001fee91 = t338;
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
    *(uint8_t*)0x7fff001feecf = t339;
    *(uint8_t*)0x7fff001feece = t340;
    *(uint8_t*)0x7fff001feecd = t341;
    *(uint8_t*)0x7fff001feecc = t342;
    *(uint8_t*)0x7fff001feecb = t343;
    *(uint8_t*)0x7fff001feeca = t344;
    *(uint8_t*)0x7fff001feec9 = t345;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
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
    *(uint8_t*)0x7fff001fef2f = t353;
    *(uint8_t*)0x7fff001fef2e = t354;
    *(uint8_t*)0x7fff001fef2d = t355;
    *(uint8_t*)0x7fff001fef2c = t356;
    *(uint8_t*)0x7fff001fef2b = t357;
    *(uint8_t*)0x7fff001fef2a = t358;
    *(uint8_t*)0x7fff001fef29 = t359;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t360;
    *(uint8_t*)0x7fff001fef3e = t361;
    *(uint8_t*)0x7fff001fef3d = t362;
    *(uint8_t*)0x7fff001fef3c = t363;
    *(uint8_t*)0x7fff001fef3b = t364;
    *(uint8_t*)0x7fff001fef3a = t365;
    *(uint8_t*)0x7fff001fef39 = t366;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t367;
    *(uint8_t*)0x7fff001fef46 = t368;
    *(uint8_t*)0x7fff001fef45 = t369;
    *(uint8_t*)0x7fff001fef44 = t370;
    *(uint8_t*)0x7fff001fef43 = t371;
    *(uint8_t*)0x7fff001fef42 = t372;
    *(uint8_t*)0x7fff001fef41 = t373;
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
    *(uint8_t*)0x7fff001fef67 = t374;
    *(uint8_t*)0x7fff001fef66 = t375;
    *(uint8_t*)0x7fff001fef65 = t376;
    *(uint8_t*)0x7fff001fef64 = t377;
    *(uint8_t*)0x7fff001fef63 = t378;
    *(uint8_t*)0x7fff001fef62 = t379;
    *(uint8_t*)0x7fff001fef61 = t380;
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
    *(uint8_t*)0x7fff001fef97 = t381;
    *(uint8_t*)0x7fff001fef96 = t382;
    *(uint8_t*)0x7fff001fef95 = t383;
    *(uint8_t*)0x7fff001fef94 = t384;
    *(uint8_t*)0x7fff001fef93 = t385;
    *(uint8_t*)0x7fff001fef92 = t386;
    *(uint8_t*)0x7fff001fef91 = t387;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t388;
    *(uint8_t*)0x7fff001fef9e = t389;
    *(uint8_t*)0x7fff001fef9d = t390;
    *(uint8_t*)0x7fff001fef9c = t391;
    *(uint8_t*)0x7fff001fef9b = t392;
    *(uint8_t*)0x7fff001fef9a = t393;
    *(uint8_t*)0x7fff001fef99 = t394;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t395;
    *(uint8_t*)0x7fff001fefb6 = t396;
    *(uint8_t*)0x7fff001fefb5 = t397;
    *(uint8_t*)0x7fff001fefb4 = t398;
    *(uint8_t*)0x7fff001fefb3 = t399;
    *(uint8_t*)0x7fff001fefb2 = t400;
    *(uint8_t*)0x7fff001fefb1 = t401;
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

    // 0x1404830c2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140174bf2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140174c03: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c49d76: push rbp
    *(uint8_t*)0x7fff001fee37 = t374;
    *(uint8_t*)0x7fff001fee36 = t375;
    *(uint8_t*)0x7fff001fee35 = t376;
    *(uint8_t*)0x7fff001fee34 = t377;
    *(uint8_t*)0x7fff001fee33 = t378;
    *(uint8_t*)0x7fff001fee32 = t379;
    *(uint8_t*)0x7fff001fee31 = t380;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c49d89: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t402;
    *(uint8_t*)0x7fff001fec46 = t403;
    *(uint8_t*)0x7fff001fec45 = t404;
    *(uint8_t*)0x7fff001fec44 = t405;
    *(uint8_t*)0x7fff001fec43 = t406;
    *(uint8_t*)0x7fff001fec42 = t407;
    *(uint8_t*)0x7fff001fec41 = t408;
    *(uint64_t*)0x7fff001fec40 = v2792;

    // 0x141c49da2: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xde6c387e145ddc43;

    // 0x141c49db9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xde6c387e145ddc44;

    // 0x141c49dee: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x8d;
    *(uint8_t*)0x7fff001fec2e = 0xe8;
    *(uint8_t*)0x7fff001fec2d = 0xda;
    *(uint8_t*)0x7fff001fec2c = 0xbc;
    *(uint8_t*)0x7fff001fec2b = 0x70;
    *(uint8_t*)0x7fff001fec2a = 0x75;
    *(uint8_t*)0x7fff001fec29 = 0xc7;
    *(uint64_t*)0x7fff001fec28 = v2869;

    // 0x141c49dfe: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v2890;

    // 0x141c49e21: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2919;

    // 0x141c49e35: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v2940;

    // 0x141c49e44: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t409;
    *(uint8_t*)0x7fff001feda6 = t410;
    *(uint8_t*)0x7fff001feda5 = t411;
    *(uint8_t*)0x7fff001feda4 = t412;
    *(uint8_t*)0x7fff001feda3 = t413;
    *(uint8_t*)0x7fff001feda2 = t414;
    *(uint8_t*)0x7fff001feda1 = t415;
    *(uint64_t*)0x7fff001feda0 = v2966;

    // 0x141c49e4f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x48;
    *(uint8_t*)0x7fff001fece6 = 0x76;
    *(uint8_t*)0x7fff001fece5 = 0x50;
    *(uint8_t*)0x7fff001fece4 = 0x2f;
    *(uint8_t*)0x7fff001fece3 = 0xa9;
    *(uint8_t*)0x7fff001fece2 = 0x5e;
    *(uint8_t*)0x7fff001fece1 = 0x90;
    *(uint64_t*)0x7fff001fece0 = v2985;

    // 0x141c49e5b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t416;
    *(uint8_t*)0x7fff001fed6e = t417;
    *(uint8_t*)0x7fff001fed6d = t418;
    *(uint8_t*)0x7fff001fed6c = t419;
    *(uint8_t*)0x7fff001fed6b = t420;
    *(uint8_t*)0x7fff001fed6a = t421;
    *(uint8_t*)0x7fff001fed69 = t422;
    *(uint64_t*)0x7fff001fed68 = v2998;

    // 0x141c49e67: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t423;
    *(uint8_t*)0x7fff001fed66 = t424;
    *(uint8_t*)0x7fff001fed65 = t425;
    *(uint8_t*)0x7fff001fed64 = t426;
    *(uint8_t*)0x7fff001fed63 = t427;
    *(uint8_t*)0x7fff001fed62 = t428;
    *(uint8_t*)0x7fff001fed61 = t429;
    *(uint64_t*)0x7fff001fed60 = v3011;

    // 0x141c49e73: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3024;

    // 0x141c49e82: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t430;
    *(uint8_t*)0x7fff001fede6 = t431;
    *(uint8_t*)0x7fff001fede5 = t432;
    *(uint8_t*)0x7fff001fede4 = t433;
    *(uint8_t*)0x7fff001fede3 = t434;
    *(uint8_t*)0x7fff001fede2 = t435;
    *(uint8_t*)0x7fff001fede1 = t436;
    *(uint64_t*)0x7fff001fede0 = v3037;

    // 0x141c49e8e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3050;

    // 0x141c49e9d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t437;
    *(uint8_t*)0x7fff001fedd6 = t438;
    *(uint8_t*)0x7fff001fedd5 = t439;
    *(uint8_t*)0x7fff001fedd4 = t440;
    *(uint8_t*)0x7fff001fedd3 = t441;
    *(uint8_t*)0x7fff001fedd2 = t442;
    *(uint8_t*)0x7fff001fedd1 = t443;
    *(uint64_t*)0x7fff001fedd0 = v3063;

    // 0x141c49ea9: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3076;

    // 0x141c49eb8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t444;
    *(uint8_t*)0x7fff001fee0e = t445;
    *(uint8_t*)0x7fff001fee0d = t446;
    *(uint8_t*)0x7fff001fee0c = t447;
    *(uint8_t*)0x7fff001fee0b = t448;
    *(uint8_t*)0x7fff001fee0a = t449;
    *(uint8_t*)0x7fff001fee09 = t450;
    *(uint64_t*)0x7fff001fee08 = v3089;

    // 0x141c49ec4: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3102;

    // 0x141c49ed3: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t451;
    *(uint8_t*)0x7fff001fec4e = t452;
    *(uint8_t*)0x7fff001fec4d = t453;
    *(uint8_t*)0x7fff001fec4c = t454;
    *(uint8_t*)0x7fff001fec4b = t455;
    *(uint8_t*)0x7fff001fec4a = t456;
    *(uint8_t*)0x7fff001fec49 = t457;
    *(uint64_t*)0x7fff001fec48 = v3115;

    // 0x141c49ee2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t458;
    *(uint8_t*)0x7fff001fed9e = t459;
    *(uint8_t*)0x7fff001fed9d = t460;
    *(uint8_t*)0x7fff001fed9c = t461;
    *(uint8_t*)0x7fff001fed9b = t462;
    *(uint8_t*)0x7fff001fed9a = t463;
    *(uint8_t*)0x7fff001fed99 = t464;
    *(uint64_t*)0x7fff001fed98 = v3128;

    // 0x141c49ef1: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3141;

    // 0x141c49f00: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3154;

    // 0x141c49f33: movdqu xmmword ptr [rdx + r14], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x8de8dabc7075c7b0;

    // 0x141c49f5a: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2838;

    // 0x141c49f72: mov word ptr [rax + r14], cx
    *(uint16_t*)0x7fff001fecc0 = 0x4850;

    // 0x141c49f84: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3306;

    // 0x141c49f8e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t465;
    *(uint8_t*)0x7fff001fed56 = t466;
    *(uint8_t*)0x7fff001fed55 = t467;
    *(uint8_t*)0x7fff001fed54 = t468;
    *(uint8_t*)0x7fff001fed53 = t469;
    *(uint8_t*)0x7fff001fed52 = t470;
    *(uint8_t*)0x7fff001fed51 = t471;
    *(uint64_t*)0x7fff001fed50 = v3325;

    // 0x141c49fa1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x92006e3abdae48b;

    // 0x141c49fa7: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3361;

    // 0x141c49fba: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x92006e3abdae48c;

    // 0x141c49fc3: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3391;

    // 0x141c49fde: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2909;

    // 0x141c4a051: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3505;

    // 0x141c4a05e: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3480;

    // 0x141c4a1a9: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c4a1b3: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3927;

    // 0x141c4a1bf: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c4a211: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141c4a234: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3639;

    // 0x141c4a241: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0xd8;
    *(uint8_t*)0x7fff001fec6e = 0x76;
    *(uint8_t*)0x7fff001fec6d = 0x45;
    *(uint8_t*)0x7fff001fec6c = 0x6b;
    *(uint8_t*)0x7fff001fec6b = 0x3b;
    *(uint8_t*)0x7fff001fec6a = 0xd8;
    *(uint8_t*)0x7fff001fec69 = 0x2f;
    *(uint64_t*)0x7fff001fec68 = v4172;

    // 0x141c4a26a: mov qword ptr [rbp - 0x1d0], r13
    *(uint8_t*)0x7fff001fec67 = 0x90;
    *(uint8_t*)0x7fff001fec66 = 0x67;
    *(uint8_t*)0x7fff001fec65 = 0x5f;
    *(uint8_t*)0x7fff001fec64 = 0x2a;
    *(uint8_t*)0x7fff001fec63 = 0x75;
    *(uint8_t*)0x7fff001fec62 = 0xdd;
    *(uint8_t*)0x7fff001fec61 = 0x78;
    *(uint64_t*)0x7fff001fec60 = v4233;

    // 0x141c4a29b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xaf;
    *(uint8_t*)0x7fff001fecee = 0x51;
    *(uint8_t*)0x7fff001feced = 0x5b;
    *(uint8_t*)0x7fff001fecec = 0xa2;
    *(uint8_t*)0x7fff001feceb = 0xb0;
    *(uint8_t*)0x7fff001fecea = 0x95;
    *(uint8_t*)0x7fff001fece9 = 0xc7;
    *(uint64_t*)0x7fff001fece8 = v4289;

    // 0x141c4a2c9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4323;

    // 0x141c4a2ec: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4366;

    // 0x141c4a311: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x69;
    *(uint8_t*)0x7fff001fedbe = 0x77;
    *(uint8_t*)0x7fff001fedbd = 0xf9;
    *(uint8_t*)0x7fff001fedbc = 0x6f;
    *(uint8_t*)0x7fff001fedbb = 0x26;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v4317;

    // 0x141c4a33f: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4160;

    // 0x141c4a376: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4539;

    // 0x141c4a39d: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x141c4a457: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t472;
    *(uint8_t*)0x7fff001fedde = t473;
    *(uint8_t*)0x7fff001feddd = t474;
    *(uint8_t*)0x7fff001feddc = t475;
    *(uint8_t*)0x7fff001feddb = t476;
    *(uint8_t*)0x7fff001fedda = t477;
    *(uint8_t*)0x7fff001fedd9 = t478;
    *(uint64_t*)0x7fff001fedd8 = v4638;

    // 0x141c4a472: cmp r9, rax
    *(bytes<0>*)<sym> = t479;

    // 0x141c4a479: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4871;

    // 0x141c4a498: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4904;

    // 0x141c4a4b1: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4933;

    // 0x141c4a4cb: mov qword ptr [r15 + rsi], rax
    *(uint8_t*)0x7fff001fecc7 = t480;
    *(uint8_t*)0x7fff001fecc6 = t481;
    *(uint8_t*)0x7fff001fecc5 = t482;
    *(uint8_t*)0x7fff001fecc4 = t483;
    *(uint8_t*)0x7fff001fecc3 = t484;
    *(uint8_t*)0x7fff001fecc2 = t485;
    *(uint8_t*)0x7fff001fecc1 = t486;
    *(uint64_t*)0x7fff001fecc0 = v4960;

    // 0x141c4a4d6: mov qword ptr [r13 + rsi], rax
    *(uint64_t*)0x7fff001fecc0 = v4975;

    // 0x141c4a4de: and edi, edx
    *(bytes<0>*)<sym> = t487;

    // 0x141c4a4e0: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t488;
    *(uint8_t*)0x7fff001fedb6 = t489;
    *(uint8_t*)0x7fff001fedb5 = t490;
    *(uint8_t*)0x7fff001fedb4 = t491;
    *(uint8_t*)0x7fff001fedb3 = t492;
    *(uint8_t*)0x7fff001fedb2 = t493;
    *(uint8_t*)0x7fff001fedb1 = t494;
    *(uint64_t*)0x7fff001fedb0 = v4991;

    // 0x141c4a4f8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t495;
    *(uint8_t*)0x7fff001feda6 = t496;
    *(uint8_t*)0x7fff001feda5 = t497;
    *(uint8_t*)0x7fff001feda4 = t498;
    *(uint8_t*)0x7fff001feda3 = t499;
    *(uint8_t*)0x7fff001feda2 = t500;
    *(uint8_t*)0x7fff001feda1 = t501;
    *(uint64_t*)0x7fff001feda0 = v5013;

    // 0x141c4a570: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v5130;

    // 0x141c4a57e: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xaf;
    *(uint8_t*)0x7fff001fed06 = 0x51;
    *(uint8_t*)0x7fff001fed05 = 0x5b;
    *(uint8_t*)0x7fff001fed04 = 0xa2;
    *(uint8_t*)0x7fff001fed03 = 0xb0;
    *(uint8_t*)0x7fff001fed02 = 0x95;
    *(uint8_t*)0x7fff001fed01 = 0xc7;
    *(uint64_t*)0x7fff001fed00 = v5151;

    // 0x141c4a589: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v5164;

    // 0x141c4a594: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5177;

    // 0x141c4a59f: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x7fff001fecc7 = 0x93;
    *(uint8_t*)0x7fff001fecc6 = 0x2a;
    *(uint8_t*)0x7fff001fecc5 = 0x9a;
    *(uint8_t*)0x7fff001fecc4 = 0x8a;
    *(uint8_t*)0x7fff001fecc3 = 0xce;
    *(uint8_t*)0x7fff001fecc2 = 0xae;
    *(uint8_t*)0x7fff001fecc1 = 0xb7;
    *(uint64_t*)0x7fff001fecc0 = v5130;

    // 0x141c4a624: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5334;

    // 0x141c4a63e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5377;

    // 0x141c4a6b2: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5504;

    // 0x141c4a6f7: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5584;

    // 0x141c4a6fe: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint64_t*)0x7fff001fed88 = v5603;

    // 0x141c4a70c: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5626;

    // 0x141c4a7be: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0xe3;
    *(uint8_t*)0x7fff001feca6 = 0xb4;
    *(uint8_t*)0x7fff001feca5 = 0x1c;
    *(uint8_t*)0x7fff001feca4 = 0xdb;
    *(uint8_t*)0x7fff001feca3 = 0xc1;
    *(uint8_t*)0x7fff001feca2 = 0xdc;
    *(uint8_t*)0x7fff001feca1 = 0xca;
    *(uint64_t*)0x7fff001feca0 = v5821;

    // 0x141c4a80e: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t502;
    *(uint8_t*)0x7fff001fed7e = t503;
    *(uint8_t*)0x7fff001fed7d = t504;
    *(uint8_t*)0x7fff001fed7c = t505;
    *(uint8_t*)0x7fff001fed7b = t506;
    *(uint8_t*)0x7fff001fed7a = t507;
    *(uint8_t*)0x7fff001fed79 = t508;
    *(uint64_t*)0x7fff001fed78 = v5884;

    // 0x141c4a81f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t509;
    *(uint8_t*)0x7fff001fed2e = t510;
    *(uint8_t*)0x7fff001fed2d = t511;
    *(uint8_t*)0x7fff001fed2c = t512;
    *(uint8_t*)0x7fff001fed2b = t513;
    *(uint8_t*)0x7fff001fed2a = t514;
    *(uint8_t*)0x7fff001fed29 = t515;
    *(uint64_t*)0x7fff001fed28 = v5901;

    // 0x141c4a82c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t516;
    *(uint8_t*)0x7fff001fed76 = t517;
    *(uint8_t*)0x7fff001fed75 = t518;
    *(uint8_t*)0x7fff001fed74 = t519;
    *(uint8_t*)0x7fff001fed73 = t520;
    *(uint8_t*)0x7fff001fed72 = t521;
    *(uint8_t*)0x7fff001fed71 = t522;
    *(uint64_t*)0x7fff001fed70 = v5922;

    // 0x141c4a833: add qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t523;
    *(uint8_t*)0x7fff001fecfe = t524;
    *(uint8_t*)0x7fff001fecfd = t525;
    *(uint8_t*)0x7fff001fecfc = t526;
    *(uint8_t*)0x7fff001fecfb = t527;
    *(uint8_t*)0x7fff001fecfa = t528;
    *(uint8_t*)0x7fff001fecf9 = t529;
    *(uint64_t*)0x7fff001fecf8 = t271;

    // 0x141c4a842: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5960;

    // 0x141c4a84e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5977;

    // 0x141c4a856: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5992;

    // 0x141c4a8a1: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c4a8a8: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x7cf9ceb;

    // 0x141c4a8d5: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c4a8ea: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x18dc851;

    // 0x141c4a90c: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x1c;
    *(uint8_t*)0x7fff001fec9e = 0x18;
    *(uint8_t*)0x7fff001fec9d = 0xdc;
    *(uint8_t*)0x7fff001fec9c = 0x85;
    *(uint8_t*)0x7fff001fec9b = 0x17;
    *(uint8_t*)0x7fff001fec9a = 0xcf;
    *(uint8_t*)0x7fff001fec99 = 0x9c;
    *(uint64_t*)0x7fff001fec98 = v6305;

    // 0x141c4a955: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v6394;

    // 0x141c4a9bc: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = t530;
    *(uint8_t*)0x7fff001fec8e = t531;
    *(uint8_t*)0x7fff001fec8d = t532;
    *(uint8_t*)0x7fff001fec8c = t533;
    *(uint8_t*)0x7fff001fec8b = t534;
    *(uint8_t*)0x7fff001fec8a = t535;
    *(uint8_t*)0x7fff001fec89 = t536;
    *(uint64_t*)0x7fff001fec88 = v6508;

    // 0x141c4aa9c: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x70;

    // 0x141c4aaa9: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6780;

    // 0x141c4aaf7: mov qword ptr [rbp - 0x1a0], rbx
    *(uint8_t*)0x7fff001fec97 = t537;
    *(uint8_t*)0x7fff001fec96 = t538;
    *(uint8_t*)0x7fff001fec95 = t539;
    *(uint8_t*)0x7fff001fec94 = t540;
    *(uint8_t*)0x7fff001fec93 = t541;
    *(uint8_t*)0x7fff001fec92 = t542;
    *(uint8_t*)0x7fff001fec91 = t543;
    *(uint64_t*)0x7fff001fec90 = v6879;

    // 0x141c4ab14: and r8d, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x141c4ab17: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t545;
    *(uint8_t*)0x7fff001fede6 = t546;
    *(uint8_t*)0x7fff001fede5 = t547;
    *(uint8_t*)0x7fff001fede4 = t548;
    *(uint8_t*)0x7fff001fede3 = t549;
    *(uint8_t*)0x7fff001fede2 = t550;
    *(uint8_t*)0x7fff001fede1 = t551;
    *(uint64_t*)0x7fff001fede0 = v6926;

    // 0x141c4ab8d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7069;

    // 0x141c4abbf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7119;

    // 0x141c4abda: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xd3;
    *(uint8_t*)0x7fff001fecae = 0x7b;
    *(uint8_t*)0x7fff001fecad = 0x4a;
    *(uint8_t*)0x7fff001fecac = 0xed;
    *(uint8_t*)0x7fff001fecab = 0xee;
    *(uint8_t*)0x7fff001fecaa = 0x79;
    *(uint8_t*)0x7fff001feca9 = 0x96;
    *(uint64_t*)0x7fff001feca8 = v7152;

    // 0x141c4abe5: mov dword ptr [rbp - 0x118], r14d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141c4ac1d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7223;

    // 0x141c4ac3a: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x2c;
    *(uint8_t*)0x7fff001fecb6 = 0x62;
    *(uint8_t*)0x7fff001fecb5 = 0x17;
    *(uint8_t*)0x7fff001fecb4 = 0x97;
    *(uint8_t*)0x7fff001fecb3 = 0x35;
    *(uint8_t*)0x7fff001fecb2 = 0x87;
    *(uint8_t*)0x7fff001fecb1 = 0xbb;
    *(uint64_t*)0x7fff001fecb0 = v7263;

    // 0x141c4ac46: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x141c4ac83: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7338;

    // 0x141c4ac96: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7355;

    // 0x141c4acc0: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xa;
    *(uint8_t*)0x7fff001fed96 = 0x71;
    *(uint8_t*)0x7fff001fed95 = 0x29;
    *(uint8_t*)0x7fff001fed94 = 0x23;
    *(uint8_t*)0x7fff001fed93 = 0xaf;
    *(uint8_t*)0x7fff001fed92 = 0x45;
    *(uint8_t*)0x7fff001fed91 = 0xa2;
    *(uint64_t*)0x7fff001fed90 = v7413;

    // 0x141c4accb: mov dword ptr [rbp - 0xa8], r8d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141c4ad1b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7532;

    // 0x141c4ad5d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7631;

    // 0x141c4ad68: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t552;
    *(uint8_t*)0x7fff001fedce = t553;
    *(uint8_t*)0x7fff001fedcd = t554;
    *(uint8_t*)0x7fff001fedcc = t555;
    *(uint8_t*)0x7fff001fedcb = t556;
    *(uint8_t*)0x7fff001fedca = t557;
    *(uint8_t*)0x7fff001fedc9 = t558;
    *(uint64_t*)0x7fff001fedc8 = v7648;

    // 0x141c4ae59: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8007;

    // 0x141c4ae7b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t559;
    *(uint8_t*)0x7fff001fecbe = t560;
    *(uint8_t*)0x7fff001fecbd = t561;
    *(uint8_t*)0x7fff001fecbc = t562;
    *(uint8_t*)0x7fff001fecbb = t563;
    *(uint8_t*)0x7fff001fecba = t564;
    *(uint8_t*)0x7fff001fecb9 = t565;
    *(uint64_t*)0x7fff001fecb8 = v8059;

    // 0x141c4af34: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0x80;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xe0;
    *(uint8_t*)0x7fff001fee19 = 0x10;
    *(uint64_t*)0x7fff001fee18 = v8319;

    // 0x141c4af63: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t566;
    *(uint8_t*)0x7fff001fed66 = t567;
    *(uint8_t*)0x7fff001fed65 = t568;
    *(uint8_t*)0x7fff001fed64 = t569;
    *(uint8_t*)0x7fff001fed63 = t570;
    *(uint8_t*)0x7fff001fed62 = t571;
    *(uint8_t*)0x7fff001fed61 = t572;
    *(uint64_t*)0x7fff001fed60 = v8398;

    // 0x141c4af84: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8438;

    // 0x141c4afb0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v8505;

    // 0x141c4afc7: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8536;

    // 0x141c4afd5: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t573;
    *(uint8_t*)0x7fff001fed56 = t574;
    *(uint8_t*)0x7fff001fed55 = t575;
    *(uint8_t*)0x7fff001fed54 = t576;
    *(uint8_t*)0x7fff001fed53 = t577;
    *(uint8_t*)0x7fff001fed52 = t578;
    *(uint8_t*)0x7fff001fed51 = t579;
    *(uint64_t*)0x7fff001fed50 = v8561;

    // 0x141c4b001: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x1b;
    *(uint8_t*)0x7fff001fedee = 0x4b;
    *(uint8_t*)0x7fff001feded = 0x78;
    *(uint8_t*)0x7fff001fedec = 0x3c;
    *(uint8_t*)0x7fff001fedeb = 0x3c;
    *(uint8_t*)0x7fff001fedea = 0x7;
    *(uint8_t*)0x7fff001fede9 = 0xa;
    *(uint64_t*)0x7fff001fede8 = v8614;

    // 0x141c4b012: or ecx, eax
    *(bytes<0>*)<sym> = t580;

    // 0x141c4b014: lea r11d, [rsi + rax]
    *(bytes<0>*)<sym> = t580;

    // 0x141c4b032: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x67;
    *(uint8_t*)0x7fff001fed4e = 0xb6;
    *(uint8_t*)0x7fff001fed4d = 0x7c;
    *(uint8_t*)0x7fff001fed4c = 0x76;
    *(uint8_t*)0x7fff001fed4b = 0x7a;
    *(uint8_t*)0x7fff001fed4a = 0x79;
    *(uint8_t*)0x7fff001fed49 = 0xcb;
    *(uint64_t*)0x7fff001fed48 = v8674;

    // 0x141c4b040: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t581;
    *(uint8_t*)0x7fff001fedd6 = t582;
    *(uint8_t*)0x7fff001fedd5 = t583;
    *(uint8_t*)0x7fff001fedd4 = t584;
    *(uint8_t*)0x7fff001fedd3 = t585;
    *(uint8_t*)0x7fff001fedd2 = t586;
    *(uint8_t*)0x7fff001fedd1 = t587;
    *(uint64_t*)0x7fff001fedd0 = v8694;

    // 0x141c4b055: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t588;
    *(uint8_t*)0x7fff001fed86 = t589;
    *(uint8_t*)0x7fff001fed85 = t590;
    *(uint8_t*)0x7fff001fed84 = t591;
    *(uint8_t*)0x7fff001fed83 = t592;
    *(uint8_t*)0x7fff001fed82 = t593;
    *(uint8_t*)0x7fff001fed81 = t594;
    *(uint64_t*)0x7fff001fed80 = v8723;

    // 0x141c4b061: mov ebx, r8d
    *(bytes<0>*)<sym> = t595;

    // 0x141c4b064: and ebx, edi
    *(bytes<0>*)<sym> = t596;

    // 0x141c4b066: and eax, edi
    *(bytes<0>*)<sym> = t597;

    // 0x141c4b072: mov r12d, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x141c4b075: and r12d, edi
    *(bytes<0>*)<sym> = t599;

    // 0x141c4b082: lea r9d, [rdx + rcx]
    *(bytes<0>*)<sym> = t598;

    // 0x141c4b086: or ecx, edx
    *(bytes<0>*)<sym> = t598;

    // 0x141c4b08b: cmp ebx, eax
    *(bytes<0>*)<sym> = t600;

    // 0x141c4b094: cmp r11d, eax
    *(bytes<0>*)<sym> = t601;

    // 0x141c4b0b3: mov qword ptr [rax + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8846;

    // 0x141c4b0b7: add r9d, r8d
    *(bytes<0>*)<sym> = t602;

    // 0x141c4b0bd: and ebx, edi
    *(bytes<0>*)<sym> = t603;

    // 0x141c4b0bf: sub r9d, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x141c4b0c2: sub r9d, r14d
    *(bytes<0>*)<sym> = t605;

    // 0x141c4b0c5: and edi, r9d
    *(bytes<0>*)<sym> = t606;

    // 0x141c4b0e4: or r13d, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x141c4b0e9: cmp r12d, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x141c4b0f0: add edx, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x141c4b0f6: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t610;

    // 0x141c4b100: and r12d, r8d
    *(bytes<0>*)<sym> = t611;

    // 0x141c4b103: or r12d, esi
    *(bytes<0>*)<sym> = t612;

    // 0x141c4b108: cmp edi, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x141c4b115: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t614;
    *(uint8_t*)0x7fff001fee46 = t615;
    *(uint8_t*)0x7fff001fee45 = t616;
    *(uint8_t*)0x7fff001fee44 = t617;
    *(uint8_t*)0x7fff001fee43 = t618;
    *(uint8_t*)0x7fff001fee42 = t619;
    *(uint8_t*)0x7fff001fee41 = t620;
    *(uint64_t*)0x7fff001fee40 = v9021;

    // 0x141c4b11f: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t621;
    *(uint8_t*)0x7fff001fee4e = t622;
    *(uint8_t*)0x7fff001fee4d = t623;
    *(uint8_t*)0x7fff001fee4c = t624;
    *(uint8_t*)0x7fff001fee4b = t625;
    *(uint8_t*)0x7fff001fee4a = t626;
    *(uint8_t*)0x7fff001fee49 = t627;
    *(uint64_t*)0x7fff001fee48 = v9034;

    // 0x141c4b12a: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t628;
    *(uint8_t*)0x7fff001fee76 = t629;
    *(uint8_t*)0x7fff001fee75 = t630;
    *(uint8_t*)0x7fff001fee74 = t631;
    *(uint8_t*)0x7fff001fee73 = t632;
    *(uint8_t*)0x7fff001fee72 = t633;
    *(uint8_t*)0x7fff001fee71 = t634;
    *(uint64_t*)0x7fff001fee70 = v9047;

    // 0x141c4b135: mov qword ptr [rsi + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9060;

    // 0x141c4b139: mov qword ptr [rsi + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t635;
    *(uint8_t*)0x7fff001fee96 = t636;
    *(uint8_t*)0x7fff001fee95 = t637;
    *(uint8_t*)0x7fff001fee94 = t638;
    *(uint8_t*)0x7fff001fee93 = t639;
    *(uint8_t*)0x7fff001fee92 = t640;
    *(uint8_t*)0x7fff001fee91 = t641;
    *(uint64_t*)0x7fff001fee90 = v8664;

    // 0x141c4b140: add ecx, r14d
    *(bytes<0>*)<sym> = t642;

    // 0x141c4b143: neg ecx
    *(bytes<0>*)<sym> = t643;

    // 0x141c4b147: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t644;

    // 0x141c4b151: and esi, r14d
    *(bytes<0>*)<sym> = t645;

    // 0x141c4b154: or esi, edx
    *(bytes<0>*)<sym> = t646;

    // 0x141c4b156: add esi, r13d
    *(bytes<0>*)<sym> = t647;

    // 0x141c4b159: add eax, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x141c4b15c: add eax, r12d
    *(bytes<0>*)<sym> = t648;

    // 0x141c4b15f: sub eax, esi
    *(bytes<0>*)<sym> = t649;

    // 0x141c4b1a6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t650;
    *(uint8_t*)0x7fff001fedd6 = t651;
    *(uint8_t*)0x7fff001fedd5 = t652;
    *(uint8_t*)0x7fff001fedd4 = t653;
    *(uint8_t*)0x7fff001fedd3 = t549;
    *(uint8_t*)0x7fff001fedd2 = t550;
    *(uint8_t*)0x7fff001fedd1 = t551;
    *(uint64_t*)0x7fff001fedd0 = v9244;

    // 0x141c4b1e0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xffffffe2b095c7b0;

    // 0x141c4b1f0: cmp r9, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141c4b274: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t654;
    *(uint8_t*)0x7fff001fef2e = t655;
    *(uint8_t*)0x7fff001fef2d = t656;
    *(uint8_t*)0x7fff001fef2c = t657;
    *(uint8_t*)0x7fff001fef2b = t658;
    *(uint8_t*)0x7fff001fef2a = t659;
    *(uint8_t*)0x7fff001fef29 = t660;
    *(uint64_t*)0x7fff001fef28 = v9556;

    // 0x141c4b305: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t661;
    *(uint8_t*)0x7fff001fef36 = t662;
    *(uint8_t*)0x7fff001fef35 = t663;
    *(uint8_t*)0x7fff001fef34 = t664;
    *(uint8_t*)0x7fff001fef33 = t665;
    *(uint8_t*)0x7fff001fef32 = t666;
    *(uint8_t*)0x7fff001fef31 = t667;
    *(uint64_t*)0x7fff001fef30 = v9738;

    // 0x141c4b35e: mov qword ptr [r9 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9820;

    // 0x141c4b3b2: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t668;
    *(uint8_t*)0x7fff001fef66 = t669;
    *(uint8_t*)0x7fff001fef65 = t670;
    *(uint8_t*)0x7fff001fef64 = t671;
    *(uint8_t*)0x7fff001fef63 = t672;
    *(uint8_t*)0x7fff001fef62 = t673;
    *(uint8_t*)0x7fff001fef61 = t674;
    *(uint64_t*)0x7fff001fef60 = v9922;

    // 0x141c4b407: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t675;
    *(uint8_t*)0x7fff001fef96 = t676;
    *(uint8_t*)0x7fff001fef95 = t677;
    *(uint8_t*)0x7fff001fef94 = t678;
    *(uint8_t*)0x7fff001fef93 = t679;
    *(uint8_t*)0x7fff001fef92 = t680;
    *(uint8_t*)0x7fff001fef91 = t681;
    *(uint64_t*)0x7fff001fef90 = v10031;

    // 0x141c4b480: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t682;
    *(uint8_t*)0x7fff001fef9e = t683;
    *(uint8_t*)0x7fff001fef9d = t684;
    *(uint8_t*)0x7fff001fef9c = t685;
    *(uint8_t*)0x7fff001fef9b = t686;
    *(uint8_t*)0x7fff001fef9a = t687;
    *(uint8_t*)0x7fff001fef99 = t688;
    *(uint64_t*)0x7fff001fef98 = v10145;

    // 0x141c4b4cf: mov qword ptr [rsi + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v10272;

    // 0x141c4b4d6: mov qword ptr [rsi + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10264;

    // 0x141c4b54a: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t689;
    *(uint8_t*)0x7fff001fefb6 = t690;
    *(uint8_t*)0x7fff001fefb5 = t691;
    *(uint8_t*)0x7fff001fefb4 = t692;
    *(uint8_t*)0x7fff001fefb3 = t693;
    *(uint8_t*)0x7fff001fefb2 = t694;
    *(uint8_t*)0x7fff001fefb1 = t695;
    *(uint64_t*)0x7fff001fefb0 = v10440;

    // 0x141c4b5a2: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t696;
    *(uint8_t*)0x7fff001fefde = t697;
    *(uint8_t*)0x7fff001fefdd = t698;
    *(uint8_t*)0x7fff001fefdc = t699;
    *(uint8_t*)0x7fff001fefdb = t700;
    *(uint8_t*)0x7fff001fefda = t701;
    *(uint8_t*)0x7fff001fefd9 = t702;
    *(uint64_t*)0x7fff001fefd8 = v10527;

    // 0x140402f84: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x2f;
    *(uint64_t*)0x7fff001fee38 = 0x140402f89;

    // 0x140402f91: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x2f;
    *(uint64_t*)0x7fff001feff8 = 0x140402f95;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t703;
    *(uint8_t*)0x7fff001feff6 = t704;
    *(uint8_t*)0x7fff001feff5 = t705;
    *(uint8_t*)0x7fff001feff4 = t706;
    *(uint8_t*)0x7fff001feff3 = t707;
    *(uint8_t*)0x7fff001feff2 = t708;
    *(uint8_t*)0x7fff001feff1 = t709;
    *(uint64_t*)0x7fff001feff0 = v10798;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t710;
    *(uint8_t*)0x7fff001fefee = t711;
    *(uint8_t*)0x7fff001fefed = t712;
    *(uint8_t*)0x7fff001fefec = t713;
    *(uint8_t*)0x7fff001fefeb = t714;
    *(uint8_t*)0x7fff001fefea = t715;
    *(uint8_t*)0x7fff001fefe9 = t716;
    *(uint64_t*)0x7fff001fefe8 = v10806;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t717;
    *(uint8_t*)0x7fff001fefe6 = t718;
    *(uint8_t*)0x7fff001fefe5 = t719;
    *(uint8_t*)0x7fff001fefe4 = t720;
    *(uint8_t*)0x7fff001fefe3 = t721;
    *(uint8_t*)0x7fff001fefe2 = t722;
    *(uint8_t*)0x7fff001fefe1 = t723;
    *(uint64_t*)0x7fff001fefe0 = v10838;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t724;
    *(uint8_t*)0x7fff001fefde = t725;
    *(uint8_t*)0x7fff001fefdd = t726;
    *(uint8_t*)0x7fff001fefdc = t727;
    *(uint8_t*)0x7fff001fefdb = t728;
    *(uint8_t*)0x7fff001fefda = t729;
    *(uint8_t*)0x7fff001fefd9 = t730;
    *(uint64_t*)0x7fff001fefd8 = v10836;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;
```
