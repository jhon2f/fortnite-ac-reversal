# Devirtualized pseudocode — chain driver_1404004b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404004b3` |
| seed | `0xcf63100e37052bf3` |
| insns_emulated | `1933` |
| expected_insns | `1414` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1791 |
| raw mem_writes | 1942 |
| stmts after lifting | 3733 |
| constant-only writes before fold | 2054 |
| constant-only writes after fold  | 2054 |
| byte-stores coalesced | 196 |
| stmts killed by DCE | 1505 |
| CSE duplicate RHS avoided | 41 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x71a1e7685b3cb316
   r13 = 0x0
   rsp = 0x7fff001fed50
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2794)
    t2 = (v2851 + v3003)
    t3 = (v3012 - v2800)
    t4 = (v2851 + v3219)
    t5 = (v3221 - v2800)
    t6 = (v3240 - v3169)
    t7 = (v3258 + v2794)
    t8 = (v3169 + v3277)
    t9 = (v5036 - v5038)
   t10 = (v5040 + v5029)
   t11 = (v5056 + v5048)
   t12 = (v5074 - v5066)
   t13 = (v5066 + v5038)
   t14 = (v5038 - v5102)
   t15 = (v5070 - v5102)
   t16 = (v7279 ^ v7275)
   t17 = (v7281 * v7275)
   t18 = (v7292 >> 0x3c)
   t19 = (v7301 >> 0x20)
   t20 = (v7303 >> (zext<64>(extract<7:0>(v7294)) & 0x3f))
   t21 = (v7310 ^ v7288)
   t22 = (v7327 * v7275)
   t23 = (v7340 ^ v7338)
   t24 = (v7342 * v7338)
   t25 = (v7353 >> 0x3c)
   t26 = (v7362 >> 0x20)
   t27 = (v7364 >> (zext<64>(extract<7:0>(v7355)) & 0x3f))
   t28 = (v7371 ^ v7349)
   t29 = (v7378 * v7338)
   t30 = (v7385 ^ v7334)
   t31 = (v7396 ^ v7389)
   t32 = (v7407 ^ v7405)
   t33 = (v7409 * v7405)
   t34 = (v7420 >> 0x3c)
   t35 = (v7429 >> 0x20)
   t36 = (v7431 >> (zext<64>(extract<7:0>(v7422)) & 0x3f))
   t37 = (v7438 ^ v7416)
   t38 = (v7445 * v7405)
   t39 = (v7452 ^ v7334)
   t40 = (v7465 ^ v7463)
   t41 = (v7467 * v7463)
   t42 = (v7478 >> 0x3c)
   t43 = (v7487 >> 0x20)
   t44 = (v7489 >> (zext<64>(extract<7:0>(v7480)) & 0x3f))
   t45 = (v7503 ^ v7456)
   t46 = (v7505 | v7398)
   t47 = (v7496 ^ v7474)
   t48 = (v7519 * v7463)
   t49 = (v7526 ^ v7334)
   t50 = (v7537 ^ v7530)
   t51 = (v7539 | v7512)
   t52 = concat(0x0, ((v7584 == 1) ? 0x1 : 0x0))
   t53 = (v7592 ^ v7590)
   t54 = (v7594 * v7590)
   t55 = (v7605 >> 0x3c)
   t56 = (v7614 >> 0x20)
   t57 = (v7616 >> (zext<64>(extract<7:0>(v7607)) & 0x3f))
   t58 = zext<?>(v7647)
   t59 = (v7623 ^ v7601)
   t60 = (v7655 * v7590)
   t61 = (v7662 ^ v7334)
   t62 = (v7666 - v7105)
   t63 = (v7681 - v7247)
   t64 = (v7689 - v7568)
   t65 = (v7705 + v7697)
   t66 = (v7707 * v7648)
   t67 = (v7741 + v7749)
   t68 = (v7785 * v7787)
   t69 = (v7793 * v7787)
   t70 = (v7819 - v7826)
   t71 = (v7836 + v7828)
   t72 = (v7811 + v7846)
   t73 = (v7801 - v7850)
   t74 = (v7789 - v7826)
   t75 = (v7866 - v7846)
   t76 = (v7795 - v7826)
   t77 = (v7890 - v7846)
   t78 = (v7920 - v7826)
   t79 = (v7922 - v7846)
   t80 = (v7846 + v7826)
   t81 = (v7962 - v8004)
   t82 = (v7970 - v8004)
   t83 = (v7994 + v8004)
   t84 = (v8016 - v8034)
   t85 = (v8024 + v8034)
   t86 = (v8038 * v7753)
   t87 = (v8046 + v8054)
   t88 = (v8082 + v8080)
   t89 = (v8084 + v8072)
   t90 = (v8100 * v8080)
   t91 = (v8102 + v3604)
   t92 = (v8106 - v8070)
   t93 = (v8120 - v8116)
   t94 = (v8092 - v8116)
   t95 = (v8066 - v8116)
   t96 = (v8165 + v8158)
   t97 = (v8173 - v8183)
   t98 = (v8205 + v8203)
   t99 = (v8116 + v8215)
  t100 = (v8233 - v8183)
  t101 = (v8225 + v8183)
  t102 = (v8235 - v8253)
  t103 = (v8243 + v8253)
  t104 = (v8257 * v8273)
  t105 = (v8265 + v8275)
  t106 = (v8251 | v8273)
  t107 = (v8313 | v8299)
  t108 = (v8340 | v3916)
  t109 = (v8342 * v8289)
  t110 = (v8349 + v8215)
  t111 = concat(extract<63:8>(v8058), 0x1)
  t112 = (v8489 * v8482)
  t113 = (v8495 + v8491)
  t114 = (v8497 * v3349)
  t115 = (v8520 * v8482)
  t116 = (v8526 + v8522)
  t117 = (v8528 * v3362)
  t118 = (v8560 * v8562)
  t119 = (v8568 * v8562)
  t120 = (v8562 - v8553)
  t121 = (v8574 + v8582)
  t122 = (v8553 + v8586)
  t123 = (v8564 - v8590)
  t124 = (v8592 + v8582)
  t125 = (v8570 + v8606)
  t126 = (v8614 - v8553)
  t127 = (v8592 + v8606)
  t128 = (v8606 + v8574)
  t129 = (v8622 - v8586)
  t130 = (v8638 - v8586)
  t131 = (v8682 - v8700)
  t132 = (v8690 + v8700)
  t133 = (v8720 + v8712)
  t134 = (v8704 * v8306)
  t135 = (v8722 + v8730)
  t136 = (v8306 | v8698)
  t137 = (v8769 | v8762)
  t138 = (v8771 | v8755)
  t139 = (v8785 * v8778)
  t140 = (v8791 + v8787)
  t141 = (v8933 & v8929)
  t142 = (v8921 + v8931)
  t143 = (v8942 & v8929)
  t144 = (v8957 >> 0x2a)
  t145 = zext<?>(v8981)
  t146 = (v8982 << 0x2a)
  t147 = (v9001 | v8944)
  t148 = (v9015 * v9008)
  t149 = (v9021 + v8931)
  t150 = (v9031 - v9023)
  t151 = (v9017 + v9033)
  t152 = (v9033 + v3390)
  t153 = (v9049 - v9059)
  t154 = (v9063 * v8331)
  t155 = (v9059 + v9023)
  t156 = (v9083 + v9075)
  t157 = (v9085 + v9071)
  t158 = (v9112 * v8778)
  t159 = (v9118 + v9114)
  t160 = (v9193 * v8762)
  t161 = (v8299 | v7648)
  t162 = (v9284 | v7550)
  t163 = (v9256 * v9298)
  t164 = (v9298 * v9248)
  t165 = extract<127:64>((zext<?>(v9298) * 0x4a6860e5a85b9154))
  t166 = (v9310 + v9305)
  t167 = (v9309 + v4237)
  t168 = (v9314 + zext<?>(v9324))
  t169 = (v9371 * v9373)
  t170 = (v9379 * v9373)
  t171 = (v9373 - v9364)
  t172 = (v9385 + v9393)
  t173 = (v9364 + v9417)
  t174 = (v9429 - v9421)
  t175 = (v9439 + v9431)
  t176 = (v9375 - v9421)
  t177 = (v9455 - v9451)
  t178 = (v9463 + v9393)
  t179 = (v9381 + v9431)
  t180 = (v9479 - v9451)
  t181 = (v9489 - v9421)
  t182 = (v9607 - v9451)
  t183 = (v9631 - v9603)
  t184 = (v9647 + v9639)
  t185 = (v9417 + v9451)
  t186 = (v9395 - v9659)
  t187 = (v9657 + v9421)
  t188 = (v9699 - v9603)
  t189 = (v9707 + v9603)
  t190 = (v9715 - v9733)
  t191 = (v9723 + v9733)
  t192 = (v9753 + v9745)
  t193 = (v9737 * v9763)
  t194 = (v9755 + v9765)
  t195 = (v9977 * v9763)
  t196 = (v10029 + v9985)
  t197 = (v10045 + v10037)
  t198 = (v10047 + v7766)
  t199 = zext<?>(v10143)
  t200 = (v10287 * v10274)
  t201 = (v10293 >> 0x20)
  t202 = (v10289 >> 0x3c)
  t203 = (v10295 >> (zext<64>(extract<7:0>(v10304)) & 0x3f))
  t204 = (v10302 ^ v10311)
  t205 = (v10340 * v10274)
  t206 = (v10347 ^ v10351)
  t207 = concat(extract<63:8>(v10304), ((v10386 == 0) ? 0x1 : 0x0))
  t208 = concat(0x0, ((v10400 == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, (((v10400 == 1) ? 0x1 : 0x0) & ((v10386 == 0) ? 0x1 : 0x0)))
  t210 = (v10376 * v10353)
  t211 = (v10424 ^ v10380)
  t212 = zext<?>(v10437)
  t213 = (v10447 * v10353)
  t214 = (v10453 ^ v10449)
  t215 = (v10378 * v10353)
  t216 = (v10374 ^ v10351)
  t217 = (v10475 ^ v10471)
  t218 = (v10372 * v10353)
  t219 = (v10495 - v10491)
  t220 = (v10505 * v10631)
  t221 = (v10637 >> 0x20)
  t222 = (v10646 >> 0x3c)
  t223 = (v10639 >> (zext<64>(extract<7:0>(v10648)) & 0x3f))
  t224 = (v10655 ^ v10633)
  t225 = (v10662 * v10631)
  t226 = (v10669 ^ v10627)
  t227 = (v10697 * v10673)
  t228 = (v10703 ^ v10699)
  t229 = (v10705 * v10629)
  t230 = (v10716 * v10673)
  t231 = (v10722 ^ v10627)
  t232 = (v10724 ^ v10718)
  t233 = (v10738 * v10673)
  t234 = (v10744 - v10740)
  t235 = (v10816 * v10814)
  t236 = (v10822 >> 0x20)
  t237 = (v10831 >> 0x3c)
  t238 = (v10824 >> (zext<64>(extract<7:0>(v10833)) & 0x3f))
  t239 = (v10840 ^ v10818)
  t240 = (v10847 * v10814)
  t241 = (v10854 ^ v10812)
  t242 = (v10865 * v10858)
  t243 = (v10871 ^ v10812)
  t244 = (v10873 ^ v10867)
  t245 = (v10887 * v10858)
  t246 = (v10893 ^ v10889)
  t247 = (v10902 * v10858)
  t248 = (v10908 - v10904)
  t249 = (v11013 * v11011)
  t250 = (v11019 >> 0x20)
  t251 = (v11028 >> 0x3c)
  t252 = (v11037 >> (zext<64>(extract<7:0>(v11030)) & 0x3f))
  t253 = (v11039 ^ v11015)
  t254 = (v11055 * v11011)
  t255 = (v11062 ^ v11009)
  t256 = (v11021 >> (zext<64>(extract<7:0>(v11030)) & 0x3f))
  t257 = (v11080 * v11066)
  t258 = (v11073 ^ v11015)
  t259 = (v11086 * v11011)
  t260 = (v11093 ^ v11009)
  t261 = (v11104 * v11097)
  t262 = (v11110 ^ v11009)
  t263 = (v11112 ^ v11106)
  t264 = (v11126 - v11082)
  t265 = (v11252 * v11250)
  t266 = (v11258 >> 0x20)
  t267 = (v11267 >> 0x3c)
  t268 = (v11260 >> (zext<64>(extract<7:0>(v11269)) & 0x3f))
  t269 = (v11276 ^ v11254)
  t270 = (v11283 * v11250)
  t271 = (v11290 ^ v11234)
  t272 = (v11240 * v11294)
  t273 = -(v11301)
  t274 = (v11242 * v11294)
  t275 = (v11366 ^ v11238)
  t276 = (v11236 * v11294)
  t277 = (v11383 ^ v11248)
  t278 = zext<?>(v11396)
  t279 = (v11244 * v11294)
  t280 = (v11406 ^ v11246)
  t281 = zext<?>(v11419)
  t282 = (v11463 * v11370)
  t283 = zext<?>(v11471)
  t284 = (v11469 >> (zext<64>(extract<7:0>(v11387)) & 0x3f))
  t285 = zext<?>(v11483)
  t286 = (v11481 >> (zext<64>(extract<7:0>(v11410)) & 0x3f))
  t287 = zext<?>(v11493)
  t288 = (v11474 >> (zext<64>(extract<7:0>(v11486)) & 0x3f))
  t289 = (v11496 ^ v11465)
  t290 = (v11503 * v11370)
  t291 = (v11510 ^ v11456)
  t292 = (v11294 * v11564)
  t293 = (v11570 ^ v11566)
  t294 = (v11583 + v11572)
  t295 = (v11609 ^ v11601)
  t296 = (v11618 * v11370)
  t297 = zext<?>(v11626)
  t298 = (v11624 >> (zext<64>(extract<7:0>(v11387)) & 0x3f))
  t299 = zext<?>(v11638)
  t300 = (v11636 >> (zext<64>(extract<7:0>(v11410)) & 0x3f))
  t301 = zext<?>(v11648)
  t302 = (v11629 >> (zext<64>(extract<7:0>(v11641)) & 0x3f))
  t303 = (v11651 ^ v11620)
  t304 = (v11658 * v11370)
  t305 = (v11665 ^ v11611)
  t306 = (v11706 * v11687)
  t307 = (v11721 * v11687)
  t308 = extract<127:64>((zext<?>(v11721) * zext<?>(v11687)))
  t309 = zext<?>(v11763)
  t310 = (v11766 * v11746)
  t311 = (v11772 - v11768)
  t312 = (v11784 * v11746)
  t313 = (v11790 ^ v11749)
  t314 = (v11792 ^ v11786)
  t315 = zext<?>(v11806)
  t316 = zext<?>(v11811)
  t317 = (v11819 * v11746)
  t318 = (v11825 - v11821)
  t319 = (v11941 * v11939)
  t320 = (v11947 >> 0x20)
  t321 = (v11956 >> 0x3c)
  t322 = (v11949 >> (zext<64>(extract<7:0>(v11958)) & 0x3f))
  t323 = (v11943 ^ v11965)
  t324 = (v11980 * v11939)
  t325 = (v11987 ^ v11799)
  t326 = (v11998 * v11991)
  t327 = (v12004 ^ v12000)
  t328 = concat(extract<63:8>(v12000), ((v12015 == 0) ? 0x1 : 0x0))
  t329 = concat(extract<63:8>(v12006), 0x0)
  t330 = concat(extract<63:8>(v12006), ((v12015 == 0) ? 0x1 : 0x0))
  t331 = (v12042 * v11991)
  t332 = (v12048 ^ v12044)
  t333 = (v11935 + v12050)
  t334 = (v12059 * v11991)
  t335 = -(v12061)
  t336 = (v12077 * v11991)
  t337 = -(v12079)
  t338 = (v12095 * v11991)
  t339 = (v11799 ^ v12101)
  t340 = (v12103 ^ v12097)
  t341 = (v12133 * v11991)
  t342 = (v12139 - v12135)
  t343 = (v12227 * v12225)
  t344 = (v12233 >> 0x20)
  t345 = (v12242 >> 0x3c)
  t346 = (v12235 >> (zext<64>(extract<7:0>(v12244)) & 0x3f))
  t347 = (v12251 ^ v12229)
  t348 = (v12260 * v12225)
  t349 = (v12267 ^ v12221)
  t350 = (v12292 * v12271)
  t351 = -(v12294)
  t352 = (v12310 * v12271)
  t353 = (v12316 ^ v12221)
  t354 = (v12318 ^ v12312)
  t355 = (v12332 * v12271)
  t356 = (v12338 - v12334)
  t357 = (v12404 * v12402)
  t358 = (v12410 >> 0x20)
  t359 = (v12419 >> 0x3c)
  t360 = (v12412 >> (zext<64>(extract<7:0>(v12421)) & 0x3f))
  t361 = (v12428 ^ v12406)
  t362 = (v12435 * v12402)
  t363 = (v12442 ^ v12400)
  t364 = (v12453 * v12446)
  t365 = (v12459 ^ v12455)
  t366 = (v12468 * v12446)
  t367 = (v12474 ^ v12470)
  t368 = (v12483 * v12446)
  t369 = (v12489 ^ v12485)
  t370 = extract<63:56>(v2048)
  t371 = extract<55:48>(v2048)
  t372 = extract<47:40>(v2048)
  t373 = extract<39:32>(v2048)
  t374 = extract<31:24>(v2048)
  t375 = extract<23:16>(v2048)
  t376 = extract<15:8>(v2048)
  t377 = extract<63:56>(v2050)
  t378 = extract<55:48>(v2050)
  t379 = extract<47:40>(v2050)
  t380 = extract<39:32>(v2050)
  t381 = extract<31:24>(v2050)
  t382 = extract<23:16>(v2050)
  t383 = extract<15:8>(v2050)
  t384 = extract<63:56>(v2054)
  t385 = extract<55:48>(v2054)
  t386 = extract<47:40>(v2054)
  t387 = extract<39:32>(v2054)
  t388 = extract<31:24>(v2054)
  t389 = extract<23:16>(v2054)
  t390 = extract<15:8>(v2054)
  t391 = extract<63:56>(v2058)
  t392 = extract<55:48>(v2058)
  t393 = extract<47:40>(v2058)
  t394 = extract<39:32>(v2058)
  t395 = extract<31:24>(v2058)
  t396 = extract<23:16>(v2058)
  t397 = extract<15:8>(v2058)
  t398 = extract<63:56>(v2056)
  t399 = extract<55:48>(v2056)
  t400 = extract<47:40>(v2056)
  t401 = extract<39:32>(v2056)
  t402 = extract<31:24>(v2056)
  t403 = extract<23:16>(v2056)
  t404 = extract<15:8>(v2056)
  t405 = extract<63:56>(v2051)
  t406 = extract<55:48>(v2051)
  t407 = extract<47:40>(v2051)
  t408 = extract<39:32>(v2051)
  t409 = extract<31:24>(v2051)
  t410 = extract<23:16>(v2051)
  t411 = extract<15:8>(v2051)
  t412 = extract<63:56>(v2053)
  t413 = extract<55:48>(v2053)
  t414 = extract<47:40>(v2053)
  t415 = extract<39:32>(v2053)
  t416 = extract<31:24>(v2053)
  t417 = extract<23:16>(v2053)
  t418 = extract<15:8>(v2053)
  t419 = extract<63:56>(v2055)
  t420 = extract<55:48>(v2055)
  t421 = extract<47:40>(v2055)
  t422 = extract<39:32>(v2055)
  t423 = extract<31:24>(v2055)
  t424 = extract<23:16>(v2055)
  t425 = extract<15:8>(v2055)
  t426 = extract<63:56>(v2057)
  t427 = extract<55:48>(v2057)
  t428 = extract<47:40>(v2057)
  t429 = extract<39:32>(v2057)
  t430 = extract<31:24>(v2057)
  t431 = extract<23:16>(v2057)
  t432 = extract<15:8>(v2057)
  t433 = extract<63:56>(v2403)
  t434 = extract<55:48>(v2403)
  t435 = extract<47:40>(v2403)
  t436 = extract<39:32>(v2403)
  t437 = extract<31:24>(v2403)
  t438 = extract<23:16>(v2403)
  t439 = extract<15:8>(v2403)
  t440 = extract<63:56>(v2059)
  t441 = extract<55:48>(v2059)
  t442 = extract<47:40>(v2059)
  t443 = extract<39:32>(v2059)
  t444 = extract<31:24>(v2059)
  t445 = extract<23:16>(v2059)
  t446 = extract<15:8>(v2059)
  t447 = extract<63:56>(v2049)
  t448 = extract<55:48>(v2049)
  t449 = extract<47:40>(v2049)
  t450 = extract<39:32>(v2049)
  t451 = extract<31:24>(v2049)
  t452 = extract<23:16>(v2049)
  t453 = extract<15:8>(v2049)
  t454 = extract<63:56>(v2794)
  t455 = extract<55:48>(v2794)
  t456 = extract<47:40>(v2794)
  t457 = extract<39:32>(v2794)
  t458 = extract<31:24>(v2794)
  t459 = extract<23:16>(v2794)
  t460 = extract<15:8>(v2794)
  t461 = extract<63:56>(v3310)
  t462 = extract<55:48>(v3310)
  t463 = extract<47:40>(v3310)
  t464 = extract<39:32>(v3310)
  t465 = extract<31:24>(v3310)
  t466 = extract<23:16>(v3310)
  t467 = extract<15:8>(v3310)
  t468 = extract<63:56>(v3323)
  t469 = extract<55:48>(v3323)
  t470 = extract<47:40>(v3323)
  t471 = extract<39:32>(v3323)
  t472 = extract<31:24>(v3323)
  t473 = extract<23:16>(v3323)
  t474 = extract<15:8>(v3323)
  t475 = extract<63:56>(v3336)
  t476 = extract<55:48>(v3336)
  t477 = extract<47:40>(v3336)
  t478 = extract<39:32>(v3336)
  t479 = extract<31:24>(v3336)
  t480 = extract<23:16>(v3336)
  t481 = extract<15:8>(v3336)
  t482 = extract<63:56>(v3349)
  t483 = extract<55:48>(v3349)
  t484 = extract<47:40>(v3349)
  t485 = extract<39:32>(v3349)
  t486 = extract<31:24>(v3349)
  t487 = extract<23:16>(v3349)
  t488 = extract<15:8>(v3349)
  t489 = extract<63:56>(v3377)
  t490 = extract<55:48>(v3377)
  t491 = extract<47:40>(v3377)
  t492 = extract<39:32>(v3377)
  t493 = extract<31:24>(v3377)
  t494 = extract<23:16>(v3377)
  t495 = extract<15:8>(v3377)
  t496 = extract<63:56>(v3390)
  t497 = extract<55:48>(v3390)
  t498 = extract<47:40>(v3390)
  t499 = extract<39:32>(v3390)
  t500 = extract<31:24>(v3390)
  t501 = extract<23:16>(v3390)
  t502 = extract<15:8>(v3390)
  t503 = extract<63:56>(v3416)
  t504 = extract<55:48>(v3416)
  t505 = extract<47:40>(v3416)
  t506 = extract<39:32>(v3416)
  t507 = extract<31:24>(v3416)
  t508 = extract<23:16>(v3416)
  t509 = extract<15:8>(v3416)
  t510 = extract<63:56>(v3455)
  t511 = extract<55:48>(v3455)
  t512 = extract<47:40>(v3455)
  t513 = extract<39:32>(v3455)
  t514 = extract<31:24>(v3455)
  t515 = extract<23:16>(v3455)
  t516 = extract<15:8>(v3455)
  t517 = (extract<31:0>(v7588) & 0x1)
  t518 = extract<63:56>(v7648)
  t519 = extract<55:48>(v7648)
  t520 = extract<47:40>(v7648)
  t521 = extract<39:32>(v7648)
  t522 = extract<31:24>(v7647)
  t523 = extract<23:16>(v7647)
  t524 = extract<15:8>(v7647)
  t525 = extract<63:56>(v7766)
  t526 = extract<55:48>(v7766)
  t527 = extract<47:40>(v7766)
  t528 = extract<39:32>(v7766)
  t529 = extract<31:24>(v7766)
  t530 = extract<23:16>(v7766)
  t531 = extract<15:8>(v7766)
  t532 = extract<63:56>(v8405)
  t533 = extract<55:48>(v8405)
  t534 = extract<47:40>(v8405)
  t535 = extract<39:32>(v8405)
  t536 = extract<31:24>(v8405)
  t537 = extract<23:16>(v8405)
  t538 = extract<15:8>(v8405)
  t539 = extract<63:56>(v8058)
  t540 = extract<55:48>(v8058)
  t541 = extract<47:40>(v8058)
  t542 = extract<39:32>(v8058)
  t543 = extract<31:24>(v8058)
  t544 = extract<23:16>(v8058)
  t545 = extract<15:8>(v8058)
  t546 = extract<63:56>(v8279)
  t547 = extract<55:48>(v8279)
  t548 = extract<47:40>(v8279)
  t549 = extract<39:32>(v8279)
  t550 = extract<31:24>(v8279)
  t551 = extract<23:16>(v8279)
  t552 = extract<15:8>(v8279)
  t553 = extract<63:56>(v8353)
  t554 = extract<55:48>(v8353)
  t555 = extract<47:40>(v8353)
  t556 = extract<39:32>(v8353)
  t557 = extract<31:24>(v8353)
  t558 = extract<23:16>(v8353)
  t559 = extract<15:8>(v8353)
  t560 = extract<63:56>(v8505)
  t561 = extract<55:48>(v8505)
  t562 = extract<47:40>(v8505)
  t563 = extract<39:32>(v8505)
  t564 = extract<31:24>(v8505)
  t565 = extract<23:16>(v8505)
  t566 = extract<15:8>(v8505)
  t567 = extract<63:56>(v8536)
  t568 = extract<55:48>(v8536)
  t569 = extract<47:40>(v8536)
  t570 = extract<39:32>(v8536)
  t571 = extract<31:24>(v8536)
  t572 = extract<23:16>(v8536)
  t573 = extract<15:8>(v8536)
  t574 = extract<63:56>(v8734)
  t575 = extract<55:48>(v8734)
  t576 = extract<47:40>(v8734)
  t577 = extract<39:32>(v8734)
  t578 = extract<31:24>(v8734)
  t579 = extract<23:16>(v8734)
  t580 = extract<15:8>(v8734)
  t581 = (v8944 - v8935)
  t582 = (extract<31:0>(v8959) + zext<?>(v8975))
  t583 = extract<63:56>(v9093)
  t584 = extract<55:48>(v9093)
  t585 = extract<47:40>(v9093)
  t586 = extract<39:32>(v9093)
  t587 = extract<31:24>(v9093)
  t588 = extract<23:16>(v9093)
  t589 = extract<15:8>(v9093)
  t590 = extract<63:56>(v9205)
  t591 = extract<55:48>(v9205)
  t592 = extract<47:40>(v9205)
  t593 = extract<39:32>(v9205)
  t594 = extract<31:24>(v9205)
  t595 = extract<23:16>(v9205)
  t596 = extract<15:8>(v9205)
  t597 = extract<63:56>(v9330)
  t598 = extract<55:48>(v9330)
  t599 = extract<47:40>(v9330)
  t600 = extract<39:32>(v9330)
  t601 = extract<31:24>(v9330)
  t602 = extract<23:16>(v9330)
  t603 = extract<15:8>(v9330)
  t604 = extract<63:56>(v9322)
  t605 = extract<55:48>(v9322)
  t606 = extract<47:40>(v9322)
  t607 = extract<39:32>(v9322)
  t608 = extract<31:24>(v9322)
  t609 = extract<23:16>(v9322)
  t610 = extract<15:8>(v9322)
  t611 = extract<63:56>(v9769)
  t612 = extract<55:48>(v9769)
  t613 = extract<47:40>(v9769)
  t614 = extract<39:32>(v9769)
  t615 = extract<31:24>(v9769)
  t616 = extract<23:16>(v9769)
  t617 = extract<15:8>(v9769)
  t618 = concat(v9339, v9340, v9341, v9342, v9343, v9344, v9345, v9346, v9350, v9351, v9352, v9353, v9354, v9355, v9356, v9357)
  t619 = extract<63:56>(v10125)
  t620 = extract<55:48>(v10125)
  t621 = extract<47:40>(v10125)
  t622 = extract<39:32>(v10125)
  t623 = extract<31:24>(v10125)
  t624 = extract<23:16>(v10125)
  t625 = extract<15:8>(v10125)
  t626 = extract<63:56>(v10101)
  t627 = extract<55:48>(v10101)
  t628 = extract<47:40>(v10101)
  t629 = extract<39:32>(v10101)
  t630 = extract<31:24>(v10101)
  t631 = extract<23:16>(v10101)
  t632 = extract<15:8>(v10101)
  t633 = extract<63:56>(v10123)
  t634 = extract<55:48>(v10123)
  t635 = extract<47:40>(v10123)
  t636 = extract<39:32>(v10123)
  t637 = extract<31:24>(v10123)
  t638 = extract<23:16>(v10123)
  t639 = extract<15:8>(v10123)
  t640 = extract<63:56>(v10099)
  t641 = extract<55:48>(v10099)
  t642 = extract<47:40>(v10099)
  t643 = extract<39:32>(v10099)
  t644 = extract<31:24>(v10099)
  t645 = extract<23:16>(v10099)
  t646 = extract<15:8>(v10099)
  t647 = extract<63:56>(v10109)
  t648 = extract<55:48>(v10109)
  t649 = extract<47:40>(v10109)
  t650 = extract<39:32>(v10109)
  t651 = extract<31:24>(v10109)
  t652 = extract<23:16>(v10109)
  t653 = extract<15:8>(v10109)
  t654 = extract<63:56>(v10141)
  t655 = extract<55:48>(v10141)
  t656 = extract<47:40>(v10141)
  t657 = extract<39:32>(v10141)
  t658 = extract<31:24>(v10141)
  t659 = extract<23:16>(v10141)
  t660 = extract<15:8>(v10141)
  t661 = extract<63:56>(v10131)
  t662 = extract<55:48>(v10131)
  t663 = extract<47:40>(v10131)
  t664 = extract<39:32>(v10131)
  t665 = extract<31:24>(v10131)
  t666 = extract<23:16>(v10131)
  t667 = extract<15:8>(v10131)
  t668 = extract<63:56>(v10139)
  t669 = extract<55:48>(v10139)
  t670 = extract<47:40>(v10139)
  t671 = extract<39:32>(v10139)
  t672 = extract<31:24>(v10139)
  t673 = extract<23:16>(v10139)
  t674 = extract<15:8>(v10139)
  t675 = extract<63:56>(v10146)
  t676 = extract<55:48>(v10146)
  t677 = extract<47:40>(v10146)
  t678 = extract<39:32>(v10146)
  t679 = extract<31:24>(v10146)
  t680 = extract<23:16>(v10146)
  t681 = extract<15:8>(v10146)
  t682 = extract<63:56>(v10272)
  t683 = extract<55:48>(v10272)
  t684 = extract<47:40>(v10272)
  t685 = extract<39:32>(v10272)
  t686 = extract<31:24>(v10272)
  t687 = extract<23:16>(v10272)
  t688 = extract<15:8>(v10272)
  t689 = ((((v10400 == 1) ? 0x1 : 0x0) & ((v10386 == 0) ? 0x1 : 0x0)) - 0x1)
  t690 = extract<31:0>(v10428)
  t691 = extract<63:56>(v10489)
  t692 = extract<55:48>(v10489)
  t693 = extract<47:40>(v10489)
  t694 = extract<39:32>(v10489)
  t695 = extract<31:24>(v10489)
  t696 = extract<23:16>(v10489)
  t697 = extract<15:8>(v10489)
  t698 = extract<63:56>(v10338)
  t699 = extract<55:48>(v10338)
  t700 = extract<47:40>(v10338)
  t701 = extract<39:32>(v10338)
  t702 = extract<31:24>(v10338)
  t703 = extract<23:16>(v10338)
  t704 = extract<15:8>(v10338)
  t705 = extract<63:56>(v10482)
  t706 = extract<55:48>(v10482)
  t707 = extract<47:40>(v10482)
  t708 = extract<39:32>(v10482)
  t709 = extract<31:24>(v10482)
  t710 = extract<23:16>(v10482)
  t711 = extract<15:8>(v10482)
  t712 = extract<63:56>(v10491)
  t713 = extract<55:48>(v10491)
  t714 = extract<47:40>(v10491)
  t715 = extract<39:32>(v10491)
  t716 = extract<31:24>(v10491)
  t717 = extract<23:16>(v10491)
  t718 = extract<15:8>(v10491)
  t719 = extract<63:56>(v10353)
  t720 = extract<55:48>(v10353)
  t721 = extract<47:40>(v10353)
  t722 = extract<39:32>(v10353)
  t723 = extract<31:24>(v10353)
  t724 = extract<23:16>(v10353)
  t725 = extract<15:8>(v10353)
  t726 = extract<63:56>(v10471)
  t727 = extract<55:48>(v10471)
  t728 = extract<47:40>(v10471)
  t729 = extract<39:32>(v10471)
  t730 = extract<31:24>(v10471)
  t731 = extract<23:16>(v10471)
  t732 = extract<15:8>(v10471)
  t733 = extract<63:56>(v10428)
  t734 = extract<55:48>(v10428)
  t735 = extract<47:40>(v10428)
  t736 = extract<39:32>(v10428)
  t737 = extract<31:24>(v10428)
  t738 = extract<23:16>(v10428)
  t739 = extract<15:8>(v10428)
  t740 = extract<63:56>(v10625)
  t741 = extract<55:48>(v10625)
  t742 = extract<47:40>(v10625)
  t743 = extract<39:32>(v10625)
  t744 = extract<31:24>(v10625)
  t745 = extract<23:16>(v10625)
  t746 = extract<15:8>(v10625)
  t747 = extract<63:56>(v10673)
  t748 = extract<55:48>(v10673)
  t749 = extract<47:40>(v10673)
  t750 = extract<39:32>(v10673)
  t751 = extract<31:24>(v10673)
  t752 = extract<23:16>(v10673)
  t753 = extract<15:8>(v10673)
  t754 = extract<63:56>(v10629)
  t755 = extract<55:48>(v10629)
  t756 = extract<47:40>(v10629)
  t757 = extract<39:32>(v10629)
  t758 = extract<31:24>(v10629)
  t759 = extract<23:16>(v10629)
  t760 = extract<15:8>(v10629)
  t761 = extract<63:56>(v10810)
  t762 = extract<55:48>(v10810)
  t763 = extract<47:40>(v10810)
  t764 = extract<39:32>(v10810)
  t765 = extract<31:24>(v10810)
  t766 = extract<23:16>(v10810)
  t767 = extract<15:8>(v10810)
  t768 = extract<63:56>(v10812)
  t769 = extract<55:48>(v10812)
  t770 = extract<47:40>(v10812)
  t771 = extract<39:32>(v10812)
  t772 = extract<31:24>(v10812)
  t773 = extract<23:16>(v10812)
  t774 = extract<15:8>(v10812)
  t775 = extract<63:56>(v10858)
  t776 = extract<55:48>(v10858)
  t777 = extract<47:40>(v10858)
  t778 = extract<39:32>(v10858)
  t779 = extract<31:24>(v10858)
  t780 = extract<23:16>(v10858)
  t781 = extract<15:8>(v10858)
  t782 = extract<63:56>(v11082)
  t783 = extract<55:48>(v11082)
  t784 = extract<47:40>(v11082)
  t785 = extract<39:32>(v11082)
  t786 = extract<31:24>(v11082)
  t787 = extract<23:16>(v11082)
  t788 = extract<15:8>(v11082)
  t789 = extract<63:56>(v10627)
  t790 = extract<55:48>(v10627)
  t791 = extract<47:40>(v10627)
  t792 = extract<39:32>(v10627)
  t793 = extract<31:24>(v10627)
  t794 = extract<23:16>(v10627)
  t795 = extract<15:8>(v10627)
  t796 = extract<63:56>(v11046)
  t797 = extract<55:48>(v11046)
  t798 = extract<47:40>(v11046)
  t799 = extract<39:32>(v11046)
  t800 = extract<31:24>(v11046)
  t801 = extract<23:16>(v11046)
  t802 = extract<15:8>(v11046)
  t803 = extract<63:56>(v11119)
  t804 = extract<55:48>(v11119)
  t805 = extract<47:40>(v11119)
  t806 = extract<39:32>(v11119)
  t807 = extract<31:24>(v11119)
  t808 = extract<23:16>(v11119)
  t809 = extract<15:8>(v11119)
  t810 = extract<63:56>(v11128)
  t811 = extract<55:48>(v11128)
  t812 = extract<47:40>(v11128)
  t813 = extract<39:32>(v11128)
  t814 = extract<31:24>(v11128)
  t815 = extract<23:16>(v11128)
  t816 = extract<15:8>(v11128)
  t817 = extract<31:0>(v11387)
  t818 = extract<31:0>(v11410)
  t819 = extract<31:0>(v11486)
  t820 = extract<63:56>(v11514)
  t821 = extract<55:48>(v11514)
  t822 = extract<47:40>(v11514)
  t823 = extract<39:32>(v11514)
  t824 = extract<31:24>(v11514)
  t825 = extract<23:16>(v11514)
  t826 = extract<15:8>(v11514)
  t827 = extract<63:56>((v11514 + v11581))
  t828 = extract<55:48>((v11514 + v11581))
  t829 = extract<47:40>((v11514 + v11581))
  t830 = extract<39:32>((v11514 + v11581))
  t831 = extract<31:24>((v11514 + v11581))
  t832 = extract<23:16>((v11514 + v11581))
  t833 = extract<15:8>((v11514 + v11581))
  t834 = (v11514 + v11581)
  t835 = extract<31:0>(v11641)
  t836 = (v11708 - v11687)
  t837 = extract<95:64>((zext<?>(v11721) * zext<?>(v11687)))
  t838 = (extract<31:0>(v11746) * 0xfed9bbf4)
  t839 = (v11806 ^ 0x15c88100)
  t840 = extract<63:56>(v11758)
  t841 = extract<55:48>(v11758)
  t842 = extract<47:40>(v11758)
  t843 = extract<39:32>(v11758)
  t844 = extract<31:24>(v11758)
  t845 = extract<23:16>(v11758)
  t846 = extract<15:8>(v11758)
  t847 = extract<63:56>(v11755)
  t848 = extract<55:48>(v11755)
  t849 = extract<47:40>(v11755)
  t850 = extract<39:32>(v11755)
  t851 = extract<31:24>(v11755)
  t852 = extract<23:16>(v11755)
  t853 = extract<15:8>(v11755)
  t854 = extract<63:56>(v11851)
  t855 = extract<55:48>(v11851)
  t856 = extract<47:40>(v11851)
  t857 = extract<39:32>(v11851)
  t858 = extract<31:24>(v11851)
  t859 = extract<23:16>(v11851)
  t860 = extract<15:8>(v11851)
  t861 = extract<63:56>(v11848)
  t862 = extract<55:48>(v11848)
  t863 = extract<47:40>(v11848)
  t864 = extract<39:32>(v11848)
  t865 = extract<31:24>(v11848)
  t866 = extract<23:16>(v11848)
  t867 = extract<15:8>(v11848)
  t868 = (v11935 - v12006)
  t869 = extract<63:56>(v12057)
  t870 = extract<55:48>(v12057)
  t871 = extract<47:40>(v12057)
  t872 = extract<39:32>(v12057)
  t873 = extract<31:24>(v12057)
  t874 = extract<23:16>(v12057)
  t875 = extract<15:8>(v12057)
  t876 = extract<63:56>(v11935)
  t877 = extract<55:48>(v11935)
  t878 = extract<47:40>(v11935)
  t879 = extract<39:32>(v11935)
  t880 = extract<31:24>(v11935)
  t881 = extract<23:16>(v11935)
  t882 = extract<15:8>(v11935)
  t883 = extract<63:56>(v12050)
  t884 = extract<55:48>(v12050)
  t885 = extract<47:40>(v12050)
  t886 = extract<39:32>(v12050)
  t887 = extract<31:24>(v12050)
  t888 = extract<23:16>(v12050)
  t889 = extract<15:8>(v12050)
  t890 = extract<63:56>(v12221)
  t891 = extract<55:48>(v12221)
  t892 = extract<47:40>(v12221)
  t893 = extract<39:32>(v12221)
  t894 = extract<31:24>(v12221)
  t895 = extract<23:16>(v12221)
  t896 = extract<15:8>(v12221)
  t897 = extract<63:56>(v12271)
  t898 = extract<55:48>(v12271)
  t899 = extract<47:40>(v12271)
  t900 = extract<39:32>(v12271)
  t901 = extract<31:24>(v12271)
  t902 = extract<23:16>(v12271)
  t903 = extract<15:8>(v12271)
  t904 = (v12476 & v12461)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140218984: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421e5595: mov rbp, rsp
    rbp = v2770;

    // 0x1421e559f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1421e55a7: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x1421e55af: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1421e55d8: mov rdx, rcx
    rdx = v2792;

    // 0x1421e55db: mov r8, rcx
    r8 = v2792;

    // 0x1421e55de: xor rdx, rax
    rdx = v2809;

    // 0x1421e55e5: mov rcx, rdx
    rcx = v2822;

    // 0x1421e55ec: mov r9, rdx
    r9 = v2822;

    // 0x1421e55f6: sub rsi, rbx
    rsi = t1;

    // 0x1421e5607: mov r14, r9
    r14 = v2877;

    // 0x1421e5614: mov rdi, r8
    rdi = v2813;

    // 0x1421e5617: xor rdi, rdx
    rdi = v2883;

    // 0x1421e561e: mov rcx, rdi
    rcx = v2894;

    // 0x1421e5625: mov rax, rdi
    rax = v2894;

    // 0x1421e5643: mov rdi, r8
    rdi = v2813;

    // 0x1421e5646: mov r11, r8
    r11 = v2813;

    // 0x1421e5650: xor rdi, rdx
    rdi = v2941;

    // 0x1421e5657: mov rcx, rdi
    rcx = v2965;

    // 0x1421e565e: mov r8, rdi
    r8 = v2965;

    // 0x1421e566f: shr r8, cl
    r8 = v2980;

    // 0x1421e567f: lea r9, [rsi + rax]
    r9 = t2;

    // 0x1421e5683: sub r9, r15
    r9 = t3;

    // 0x1421e56a0: or rcx, r10
    rcx = v2996;

    // 0x1421e56b4: mov r8, r11
    r8 = v2945;

    // 0x1421e56b7: xor r8, rdx
    r8 = v3080;

    // 0x1421e56be: mov rcx, r8
    rcx = v3091;

    // 0x1421e56c5: mov r10, r8
    r10 = v3091;

    // 0x1421e56f4: imul r9, rcx
    r9 = v3014;

    // 0x1421e56f8: mov r11, rcx
    r11 = v3162;

    // 0x1421e5729: add rsi, rax
    rsi = t4;

    // 0x1421e5730: sub rsi, r15
    rsi = t5;

    // 0x1421e5733: sub rsi, r9
    rsi = t6;

    // 0x1421e5747: add rax, rbx
    rax = t7;

    // 0x1421e574a: add r9, rax
    r9 = t8;

    // 0x1421e574d: imul rsi, rcx
    rsi = v3248;

    // 0x1421e5751: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1421e575c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1421e5768: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1421e5774: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1421e577d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1421e578c: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1421e5798: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1421e57a0: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1421e57af: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1421e57cd: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1421e57fa: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1421e581c: mov rdx, rcx
    rdx = v3470;

    // 0x1421e581f: mov rsi, rcx
    rsi = v3470;

    // 0x1421e5822: xor rdx, rax
    rdx = v3472;

    // 0x1421e5829: mov rcx, rdx
    rcx = v3485;

    // 0x1421e5830: mov r9, rdx
    r9 = v3485;

    // 0x1421e583d: mov r15, r9
    r15 = v3514;

    // 0x1421e584a: mov r9, rsi
    r9 = v3476;

    // 0x1421e584d: mov r14, rsi
    r14 = v3476;

    // 0x1421e5850: xor r9, rdx
    r9 = v3523;

    // 0x1421e5857: mov rcx, r9
    rcx = v3536;

    // 0x1421e585e: mov rbx, r9
    rbx = v3536;

    // 0x1421e5868: mov rsi, r15
    rsi = v3521;

    // 0x1421e58f4: mov rdi, r14
    rdi = v3527;

    // 0x1421e58fb: mov rbx, r14
    rbx = v3527;

    // 0x1421e58fe: xor rbx, rcx
    rbx = v3716;

    // 0x1421e5905: mov r14, rcx
    r14 = v3716;

    // 0x1421e5908: mov rcx, rbx
    rcx = v3740;

    // 0x1421e5916: mov r12, rbx
    r12 = v3740;

    // 0x1421e594c: mov r12, rdi
    r12 = v3718;

    // 0x1421e594f: xor r12, rbx
    r12 = v3830;

    // 0x1421e5956: mov rcx, r12
    rcx = v3841;

    // 0x1421e595d: mov r13, r12
    r13 = v3841;

    // 0x1421e598c: mov rcx, r12
    rcx = v3916;

    // 0x1421e5997: or rcx, r11
    rcx = v3923;

    // 0x1421e59a1: imul rdx, rcx
    rdx = v3682;

    // 0x1421e59bb: mov r13, qword ptr [rbp - 0x70]
    r13 = v3206;

    // 0x1421e59bf: imul rax, r13
    rax = v3987;

    // 0x1421e59e0: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2796;

    // 0x1421e59fe: imul rdx, r12
    rdx = v4061;

    // 0x1421e5a09: mov r9, qword ptr [rbp - 0x60]
    r9 = v3362;

    // 0x1421e5a14: mov rax, qword ptr [rbp - 0xa0]
    rax = v3604;

    // 0x1421e5a22: imul r12, r11
    r12 = v4100;

    // 0x1421e5a26: mov r11, rsi
    r11 = v3969;

    // 0x1421e5a5d: imul rsi, r13
    rsi = v4132;

    // 0x1421e5a99: mov r12, rax
    r12 = v4237;

    // 0x1421e5a9c: mov r8, rax
    r8 = v4237;

    // 0x1421e5aa6: sub r12, r15
    r12 = v4268;

    // 0x1421e5aae: sbb rcx, r13
    rcx = v4245;

    // 0x1421e5abf: imul r12, r10
    r12 = v4283;

    // 0x1421e5ac3: add r12, r15
    r12 = v4321;

    // 0x1421e5af6: mov rsi, rdi
    rsi = v4031;

    // 0x1421e5b09: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3916;

    // 0x1421e5b0d: imul rdx, rdi
    rdx = v4396;

    // 0x1421e5b1e: mov r14, qword ptr [rbp - 0x48]
    r14 = v4077;

    // 0x1421e5b35: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3173;

    // 0x1421e5b39: imul r10, rbx
    r10 = v4424;

    // 0x1421e5b43: mov r15, qword ptr [rbp - 0x70]
    r15 = v3206;

    // 0x1421e5b47: imul rcx, r15
    rcx = v4470;

    // 0x1421e5b4e: mov r10, rsi
    r10 = v4384;

    // 0x1421e5b5d: mov r13, rsi
    r13 = v4384;

    // 0x1421e5ba4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3947;

    // 0x1421e5bab: imul rdx, rdi
    rdx = v4586;

    // 0x1421e5bbb: imul rcx, r15
    rcx = v4602;

    // 0x1421e5c00: imul rdx, rdi
    rdx = v4684;

    // 0x1421e5c10: imul rcx, r15
    rcx = v4698;

    // 0x1421e5c44: imul rdx, rdi
    rdx = v4774;

    // 0x1421e5c54: imul rcx, r15
    rcx = v4788;

    // 0x1421e5c88: imul rdx, rdi
    rdx = v4864;

    // 0x1421e5c98: imul rcx, r15
    rcx = v4878;

    // 0x1421e5ccf: imul rdx, rdi
    rdx = v4954;

    // 0x1421e5cdc: mov r9, r15
    r9 = v4486;

    // 0x1421e5cdf: imul rcx, r15
    rcx = v4968;

    // 0x1421e5d02: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2794;

    // 0x1421e5d10: sub rcx, r10
    rcx = t9;

    // 0x1421e5d13: add rcx, rax
    rcx = t10;

    // 0x1421e5d20: add rax, rcx
    rax = t11;

    // 0x1421e5d23: imul rax, rbx
    rax = v5058;

    // 0x1421e5d2e: mov rcx, r12
    rcx = v5070;

    // 0x1421e5d34: sub rcx, rax
    rcx = t12;

    // 0x1421e5d37: add rax, r10
    rax = t13;

    // 0x1421e5d3a: imul rcx, r15
    rcx = v5082;

    // 0x1421e5d3e: mov r8, qword ptr [rbp - 0x78]
    r8 = v3336;

    // 0x1421e5d42: sub r10, r8
    r10 = t14;

    // 0x1421e5d47: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3140;

    // 0x1421e5d4b: or rsi, qword ptr [rbp - 0x10]
    rsi = v3060;

    // 0x1421e5d56: mov rsi, rdx
    rsi = v5130;

    // 0x1421e5d6a: mov rdi, rcx
    rdi = v5128;

    // 0x1421e5d6d: mov rbx, rcx
    rbx = v5128;

    // 0x1421e5d77: mov rcx, rdi
    rcx = v5158;

    // 0x1421e5d7e: mov rdx, rdi
    rdx = v5158;

    // 0x1421e5d99: mov r11, rbx
    r11 = v5149;

    // 0x1421e5da3: mov rcx, r11
    rcx = v5209;

    // 0x1421e5daa: mov rax, r11
    rax = v5209;

    // 0x1421e5dd5: mov r11, rbx
    r11 = v5149;

    // 0x1421e5dd8: mov r15, rbx
    r15 = v5149;

    // 0x1421e5de6: mov rcx, r11
    rcx = v5289;

    // 0x1421e5ded: mov rbx, r11
    rbx = v5289;

    // 0x1421e5e27: mov r11, r15
    r11 = v5269;

    // 0x1421e5e31: mov rcx, r11
    rcx = v5383;

    // 0x1421e5e38: mov rbx, r11
    rbx = v5383;

    // 0x1421e5e68: mov rax, rdi
    rax = v5459;

    // 0x1421e5e6b: or rax, rsi
    rax = v5132;

    // 0x1421e5e72: sub r12, r8
    r12 = t15;

    // 0x1421e5e75: sub r12, rax
    r12 = v5479;

    // 0x1421e5e78: add rax, r8
    rax = v5102;

    // 0x1421e5e7b: imul r12, r9
    r12 = v5487;

    // 0x1421e5e9f: mov rax, r8
    rax = v5507;

    // 0x1421e5ea9: mov rcx, rax
    rcx = v5538;

    // 0x1421e5eb0: mov rdx, rax
    rdx = v5538;

    // 0x1421e5ec7: mov rbx, r8
    rbx = v5507;

    // 0x1421e5ed1: mov rcx, rbx
    rcx = v5585;

    // 0x1421e5ed8: mov rax, rbx
    rax = v5585;

    // 0x1421e5efa: mov r11, r8
    r11 = v5507;

    // 0x1421e5f04: mov rcx, r11
    rcx = v5647;

    // 0x1421e5f0b: mov rbx, r11
    rbx = v5647;

    // 0x1421e5f12: shr rbx, cl
    rbx = v5662;

    // 0x1421e5f39: mov r10, qword ptr [rbp - 0x18]
    r10 = v3916;

    // 0x1421e5f3d: imul r10, r14
    r10 = v5519;

    // 0x1421e5f41: mov r9, r14
    r9 = v5519;

    // 0x1421e5f64: mov rcx, r8
    rcx = v5756;

    // 0x1421e5f6b: mov rbx, r8
    rbx = v5756;

    // 0x1421e5fa0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3362;

    // 0x1421e5fa4: mov rax, rbx
    rax = v5846;

    // 0x1421e5fdf: mov rdx, rcx
    rdx = v5887;

    // 0x1421e5fe2: mov rsi, rcx
    rsi = v5887;

    // 0x1421e5fe5: xor rdx, rax
    rdx = v5889;

    // 0x1421e5fec: mov rcx, rdx
    rcx = v5902;

    // 0x1421e5ff3: mov r11, rdx
    r11 = v5902;

    // 0x1421e6007: mov r14, rsi
    r14 = v5893;

    // 0x1421e600a: xor r14, rdi
    r14 = v5931;

    // 0x1421e6011: mov rcx, r14
    rcx = v5942;

    // 0x1421e6018: mov r12, r14
    r12 = v5942;

    // 0x1421e604a: mov r12, rsi
    r12 = v5893;

    // 0x1421e6054: mov rdx, rsi
    rdx = v5893;

    // 0x1421e6057: xor rdx, rax
    rdx = v6009;

    // 0x1421e605e: mov rcx, rdx
    rcx = v6033;

    // 0x1421e6065: mov r14, rdx
    r14 = v6033;

    // 0x1421e6086: mov rax, r15
    rax = v5839;

    // 0x1421e6089: mov rsi, r9
    rsi = v5718;

    // 0x1421e6093: mov r9, qword ptr [rbp - 0x40]
    r9 = v3173;

    // 0x1421e6097: imul rax, r9
    rax = v6097;

    // 0x1421e609d: or rcx, rdi
    rcx = v6002;

    // 0x1421e60ad: mov r14, r12
    r14 = v6011;

    // 0x1421e60b0: xor r14, rdi
    r14 = v6127;

    // 0x1421e60b7: mov rcx, r14
    rcx = v6138;

    // 0x1421e60be: mov r12, r14
    r12 = v6138;

    // 0x1421e60ed: imul r8, rcx
    r8 = v5879;

    // 0x1421e60f7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3258;

    // 0x1421e6139: imul rdi, r9
    rdi = v6321;

    // 0x1421e613d: mov r10, r9
    r10 = v6105;

    // 0x1421e6177: mov r8, rcx
    r8 = v6388;

    // 0x1421e6184: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3527;

    // 0x1421e6188: xor rdi, rax
    rdi = v6398;

    // 0x1421e618f: mov rcx, rdi
    rcx = v6409;

    // 0x1421e6196: mov rsi, rdi
    rsi = v6409;

    // 0x1421e61a0: mov r12, qword ptr [rbp - 0x70]
    r12 = v3206;

    // 0x1421e61a4: imul rdx, r12
    rdx = v6362;

    // 0x1421e61c3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2813;

    // 0x1421e61ca: xor rdx, rax
    rdx = v6474;

    // 0x1421e61d1: mov rcx, rdx
    rcx = v6485;

    // 0x1421e61d8: mov r9, rdx
    r9 = v6485;

    // 0x1421e6209: imul rdi, qword ptr [rbp - 0x18]
    rdi = v6563;

    // 0x1421e620e: mov rax, r9
    rax = v6543;

    // 0x1421e6221: mov rbx, r10
    rbx = v6333;

    // 0x1421e6224: imul r14, r10
    r14 = v6587;

    // 0x1421e6242: mov r8, qword ptr [rbp - 0x68]
    r8 = v5149;

    // 0x1421e6246: mov r10, r8
    r10 = v6621;

    // 0x1421e6250: mov rcx, r10
    rcx = v6632;

    // 0x1421e6257: mov rax, r10
    rax = v6632;

    // 0x1421e6268: mov r10, r8
    r10 = v6621;

    // 0x1421e627c: mov rcx, r10
    rcx = v6683;

    // 0x1421e6283: mov rsi, r10
    rsi = v6683;

    // 0x1421e6294: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6255;

    // 0x1421e6298: imul rcx, r12
    rcx = v6723;

    // 0x1421e62d9: mov r10, r8
    r10 = v6621;

    // 0x1421e62e3: mov rcx, r10
    rcx = v6816;

    // 0x1421e62ea: mov r13, r10
    r13 = v6816;

    // 0x1421e631e: mov r9, rcx
    r9 = v6900;

    // 0x1421e6332: mov r10, r8
    r10 = v6621;

    // 0x1421e633c: mov rcx, r10
    rcx = v6926;

    // 0x1421e6343: mov r13, r10
    r13 = v6926;

    // 0x1421e6396: mov rcx, r8
    rcx = v7039;

    // 0x1421e639d: mov rbx, r8
    rbx = v7039;

    // 0x1421e63b8: add r14, rdx
    r14 = v7097;

    // 0x1421e63bb: mov rcx, rbx
    rcx = v7079;

    // 0x1421e63d8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5893;

    // 0x1421e63df: xor rsi, rdx
    rsi = v7133;

    // 0x1421e63e6: mov rcx, rsi
    rcx = v7144;

    // 0x1421e63ed: mov r15, rsi
    r15 = v7144;

    // 0x1421e640f: mov rax, qword ptr [rbp - 0x58]
    rax = v2796;

    // 0x1421e641a: lea rdi, [r14 + rbx]
    rdi = v7105;

    // 0x1421e642b: imul r9, rax
    r9 = v7239;

    // 0x1421e6432: sub r15, rbx
    r15 = v7251;

    // 0x1421e6442: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3336;

    // 0x1421e6446: mov r11, rsi
    r11 = v7277;

    // 0x1421e6449: xor r11, r10
    r11 = t16;

    // 0x1421e644c: imul r11, r10
    r11 = t17;

    // 0x1421e6450: mov rcx, r11
    rcx = v7288;

    // 0x1421e6453: shr rcx, 0x3c
    rcx = t18;

    // 0x1421e6457: mov rdx, r11
    rdx = v7288;

    // 0x1421e645a: shr rdx, 0x20
    rdx = t19;

    // 0x1421e645e: shr rdx, cl
    rdx = t20;

    // 0x1421e646e: xor rdx, r11
    rdx = t21;

    // 0x1421e6471: imul rdx, r10
    rdx = t22;

    // 0x1421e647f: mov r11, rsi
    r11 = v7277;

    // 0x1421e6482: xor r11, r10
    r11 = t23;

    // 0x1421e6485: imul r11, r10
    r11 = t24;

    // 0x1421e6489: mov rcx, r11
    rcx = v7349;

    // 0x1421e648c: shr rcx, 0x3c
    rcx = t25;

    // 0x1421e6490: mov r15, r11
    r15 = v7349;

    // 0x1421e6493: shr r15, 0x20
    r15 = t26;

    // 0x1421e6497: shr r15, cl
    r15 = t27;

    // 0x1421e649a: xor r15, r11
    r15 = t28;

    // 0x1421e649d: imul r15, r10
    r15 = t29;

    // 0x1421e64a1: xor r15, rdx
    r15 = t30;

    // 0x1421e64ae: xor r10, r15
    r10 = t31;

    // 0x1421e64bb: mov r13, rsi
    r13 = v7277;

    // 0x1421e64be: xor r13, r15
    r13 = t32;

    // 0x1421e64c1: imul r13, r15
    r13 = t33;

    // 0x1421e64c5: mov rcx, r13
    rcx = v7416;

    // 0x1421e64c8: shr rcx, 0x3c
    rcx = t34;

    // 0x1421e64cc: mov r11, r13
    r11 = v7416;

    // 0x1421e64cf: shr r11, 0x20
    r11 = t35;

    // 0x1421e64d3: shr r11, cl
    r11 = t36;

    // 0x1421e64d6: xor r11, r13
    r11 = t37;

    // 0x1421e64d9: imul r11, r15
    r11 = t38;

    // 0x1421e64dd: xor r11, rdx
    r11 = t39;

    // 0x1421e64ea: mov rax, rsi
    rax = v7277;

    // 0x1421e64ed: xor rax, r15
    rax = t40;

    // 0x1421e64f0: imul rax, r15
    rax = t41;

    // 0x1421e64f4: mov rcx, rax
    rcx = v7474;

    // 0x1421e64f7: shr rcx, 0x3c
    rcx = t42;

    // 0x1421e64fb: mov r13, rax
    r13 = v7474;

    // 0x1421e64fe: shr r13, 0x20
    r13 = t43;

    // 0x1421e6502: shr r13, cl
    r13 = t44;

    // 0x1421e650f: xor rcx, r11
    rcx = t45;

    // 0x1421e6512: or rcx, r10
    rcx = t46;

    // 0x1421e6515: xor r13, rax
    r13 = t47;

    // 0x1421e6518: imul r13, r15
    r13 = t48;

    // 0x1421e651c: xor r13, rdx
    r13 = t49;

    // 0x1421e6529: xor rax, r13
    rax = t50;

    // 0x1421e652c: mov r10, qword ptr [rbp - 0x28]
    r10 = v6199;

    // 0x1421e6530: mov r13, r12
    r13 = v6438;

    // 0x1421e653a: imul r8, r10
    r8 = v7319;

    // 0x1421e6541: or rax, rcx
    rax = t51;

    // 0x1421e6544: sete r10b
    r10 = t52;

    // 0x1421e6548: mov r15, r10
    r15 = v7586;

    // 0x1421e6555: mov r10, rsi
    r10 = v7277;

    // 0x1421e6558: xor r10, rax
    r10 = t53;

    // 0x1421e655b: imul r10, rax
    r10 = t54;

    // 0x1421e655f: mov rcx, r10
    rcx = v7601;

    // 0x1421e6562: shr rcx, 0x3c
    rcx = t55;

    // 0x1421e6566: mov r11, r10
    r11 = v7601;

    // 0x1421e6569: shr r11, 0x20
    r11 = t56;

    // 0x1421e656d: shr r11, cl
    r11 = t57;

    // 0x1421e6570: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6725;

    // 0x1421e6574: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6274;

    // 0x1421e6578: mov r12, qword ptr [rbp - 0xe8]
    r12 = v6444;

    // 0x1421e6583: and r15d, r13d
    r15 = t58;

    // 0x1421e6586: xor r11, r10
    r11 = t59;

    // 0x1421e6589: imul r11, rax
    r11 = t60;

    // 0x1421e658d: xor r11, rdx
    r11 = t61;

    // 0x1421e6590: sub r11, r14
    r11 = t62;

    // 0x1421e6593: sub r11, rbx
    r11 = v7673;

    // 0x1421e6596: sub r11, r9
    r11 = t63;

    // 0x1421e6599: sub r11, r8
    r11 = t64;

    // 0x1421e65a6: add rax, r11
    rax = t65;

    // 0x1421e65c3: imul rax, r15
    rax = t66;

    // 0x1421e65c7: mov rbx, r15
    rbx = v7648;

    // 0x1421e65ce: add rcx, rax
    rcx = t67;

    // 0x1421e65df: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3310;

    // 0x1421e65e6: imul rax, rdx
    rax = t68;

    // 0x1421e65f4: imul rsi, rdx
    rsi = t69;

    // 0x1421e65f8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3527;

    // 0x1421e65fc: sub rdx, rcx
    rdx = v7787;

    // 0x1421e65ff: mov r8, qword ptr [rbp - 0x18]
    r8 = v3916;

    // 0x1421e6603: imul r8, rdx
    r8 = v7801;

    // 0x1421e6611: mov r14, qword ptr [rbp - 0x58]
    r14 = v2796;

    // 0x1421e6618: lea rdi, [rcx + r8]
    rdi = v7811;

    // 0x1421e661c: sub r9, rdi
    r9 = t70;

    // 0x1421e6629: add rcx, r9
    rcx = t71;

    // 0x1421e662c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7838;

    // 0x1421e6631: add r8, rcx
    r8 = t72;

    // 0x1421e6634: sub rdx, r8
    rdx = t73;

    // 0x1421e6637: sub rax, rdi
    rax = t74;

    // 0x1421e663a: sub rax, rcx
    rax = t75;

    // 0x1421e663d: mov r12, qword ptr [rbp - 0x48]
    r12 = v6740;

    // 0x1421e6641: mov r9, r12
    r9 = v7882;

    // 0x1421e6648: sub rsi, rdi
    rsi = t76;

    // 0x1421e664b: sub rsi, rcx
    rsi = t77;

    // 0x1421e664e: sub rsi, r9
    rsi = v7898;

    // 0x1421e6651: mov r13, qword ptr [rbp - 0x38]
    r13 = v7193;

    // 0x1421e6659: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3390;

    // 0x1421e6660: sub r8, rdi
    r8 = t78;

    // 0x1421e6663: sub r8, rcx
    r8 = t79;

    // 0x1421e6666: sub r8, r9
    r8 = v7930;

    // 0x1421e6669: sub rdx, r9
    rdx = v7858;

    // 0x1421e666c: add r9, rsi
    r9 = v7916;

    // 0x1421e666f: sub r8, rsi
    r8 = v7938;

    // 0x1421e6672: sub rdx, rsi
    rdx = v7946;

    // 0x1421e6675: add rcx, rdi
    rcx = t80;

    // 0x1421e6678: sub rax, r9
    rax = v7874;

    // 0x1421e667b: add rcx, r9
    rcx = v7978;

    // 0x1421e667e: mov r11, qword ptr [rbp - 0x30]
    r11 = v7217;

    // 0x1421e6682: imul rax, r11
    rax = v7986;

    // 0x1421e6686: sub r8, rax
    r8 = t81;

    // 0x1421e6689: sub rdx, rax
    rdx = t82;

    // 0x1421e668c: add rcx, rax
    rcx = t83;

    // 0x1421e668f: mov r15, qword ptr [rbp - 0x28]
    r15 = v7550;

    // 0x1421e6693: imul r8, r15
    r8 = v8008;

    // 0x1421e6697: sub rdx, r8
    rdx = t84;

    // 0x1421e669a: add rcx, r8
    rcx = t85;

    // 0x1421e669d: imul rdx, rbx
    rdx = t86;

    // 0x1421e66a1: add rcx, rdx
    rcx = t87;

    // 0x1421e66a4: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4185;

    // 0x1421e66ab: mov rax, rdi
    rax = v8066;

    // 0x1421e66ae: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3362;

    // 0x1421e66b5: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3323;

    // 0x1421e66c6: add r8, rdx
    r8 = t88;

    // 0x1421e66c9: add r8, rax
    r8 = t89;

    // 0x1421e66d6: imul rax, rdx
    rax = t90;

    // 0x1421e66da: add rax, qword ptr [rbp - 0xa0]
    rax = t91;

    // 0x1421e66e1: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3947;

    // 0x1421e66e8: imul rsi, r8
    rsi = v8092;

    // 0x1421e66ec: sub rax, rbx
    rax = t92;

    // 0x1421e66ef: sub rax, rsi
    rax = t93;

    // 0x1421e66f6: sub r8, rsi
    r8 = t94;

    // 0x1421e66f9: sub r8, rax
    r8 = v8140;

    // 0x1421e6709: sub rdi, rsi
    rdi = t95;

    // 0x1421e670c: add rdi, rdx
    rdi = t96;

    // 0x1421e670f: mov rdx, r8
    rdx = v8148;

    // 0x1421e6712: imul rdx, r11
    rdx = v8181;

    // 0x1421e6716: sub rdi, rdx
    rdi = t97;

    // 0x1421e6719: sub rdi, rax
    rdi = v8187;

    // 0x1421e671c: mov r9, rdi
    r9 = v8195;

    // 0x1421e6729: add rdi, r9
    rdi = t98;

    // 0x1421e672c: mov r10, qword ptr [rbp - 0x150]
    r10 = v4150;

    // 0x1421e6733: add rsi, r10
    rsi = t99;

    // 0x1421e6736: add rsi, rax
    rsi = v8217;

    // 0x1421e6739: mov rax, r8
    rax = v8148;

    // 0x1421e673c: sub rax, rdx
    rax = t100;

    // 0x1421e673f: add rsi, rdx
    rsi = t101;

    // 0x1421e6742: mov rdx, r15
    rdx = v8032;

    // 0x1421e6745: imul rdi, r15
    rdi = v8207;

    // 0x1421e6749: sub rax, rdi
    rax = t102;

    // 0x1421e674c: add rsi, rdi
    rsi = t103;

    // 0x1421e674f: mov r15, qword ptr [rbp - 0x20]
    r15 = v7648;

    // 0x1421e6753: imul rax, r15
    rax = t104;

    // 0x1421e6757: add rsi, rax
    rsi = t105;

    // 0x1421e675a: mov r9, qword ptr [rbp - 0x160]
    r9 = v3623;

    // 0x1421e6764: mov rax, qword ptr [rbp - 0x40]
    rax = v3173;

    // 0x1421e676b: or rdx, r15
    rdx = t106;

    // 0x1421e676e: mov r8, rdx
    r8 = v8306;

    // 0x1421e6771: or r8, rax
    r8 = t107;

    // 0x1421e6774: mov r15, r13
    r15 = v7914;

    // 0x1421e6777: or r8, r13
    r8 = v8315;

    // 0x1421e677a: or r8, r12
    r8 = v8324;

    // 0x1421e677d: mov r13, r12
    r13 = v7882;

    // 0x1421e6780: mov rdi, r8
    rdi = v8331;

    // 0x1421e6783: or rdi, qword ptr [rbp - 0x18]
    rdi = t108;

    // 0x1421e6787: imul rdi, r9
    rdi = t109;

    // 0x1421e678b: add rdi, r10
    rdi = t110;

    // 0x1421e6791: mov r12, r15
    r12 = v8322;

    // 0x1421e67a4: mov r10, qword ptr [rbp - 0x118]
    r10 = v5812;

    // 0x1421e67b6: mov r11, qword ptr [rbp - 0x130]
    r11 = v5439;

    // 0x1421e67c4: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x1421e67cb: mov r15, qword ptr [rbp - 0x10]
    r15 = v7766;

    // 0x1421e67de: mov r15, r11
    r15 = v8403;

    // 0x1421e67e1: setne cl
    rcx = t111;

    // 0x1421e67e4: and cl, r10b
    rcx = t111;

    // 0x1421e67f6: or rcx, rdx
    rcx = v8306;

    // 0x1421e6803: imul rsi, rcx
    rsi = t112;

    // 0x1421e6811: add rdi, rsi
    rdi = t113;

    // 0x1421e6814: imul rdi, qword ptr [rbp - 0x178]
    rdi = t114;

    // 0x1421e682d: imul rsi, rcx
    rsi = t115;

    // 0x1421e683b: add rcx, rsi
    rcx = t116;

    // 0x1421e683e: imul rcx, qword ptr [rbp - 0x60]
    rcx = t117;

    // 0x1421e6861: mov rbx, qword ptr [rbp - 0x188]
    rbx = v3377;

    // 0x1421e6868: imul rcx, rbx
    rcx = t118;

    // 0x1421e6876: imul rdi, rbx
    rdi = t119;

    // 0x1421e687a: sub rbx, r10
    rbx = t120;

    // 0x1421e6887: lea r14, [rbx + rsi]
    r14 = t121;

    // 0x1421e688b: imul r14, qword ptr [rbp - 0x90]
    r14 = v8584;

    // 0x1421e6893: lea r11, [r10 + r14]
    r11 = t122;

    // 0x1421e6897: sub rcx, r11
    rcx = t123;

    // 0x1421e689a: lea r9, [rcx + rsi]
    r9 = t124;

    // 0x1421e68a2: sub rsi, r9
    rsi = v8582;

    // 0x1421e68a5: add rdi, rsi
    rdi = t125;

    // 0x1421e68a8: sub rdi, r10
    rdi = t126;

    // 0x1421e68ab: add rcx, rsi
    rcx = t127;

    // 0x1421e68ae: add rsi, rbx
    rsi = t128;

    // 0x1421e68b1: sub rdi, r14
    rdi = t129;

    // 0x1421e68b4: sub rsi, r14
    rsi = t130;

    // 0x1421e68b7: add r9, r11
    r9 = v8590;

    // 0x1421e68be: sub rcx, rdi
    rcx = v8630;

    // 0x1421e68c1: sub rsi, rdi
    rsi = v8654;

    // 0x1421e68c4: add r9, rdi
    r9 = v8662;

    // 0x1421e68c7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7217;

    // 0x1421e68cb: imul rcx, rdi
    rcx = v8674;

    // 0x1421e68cf: sub rsi, rcx
    rsi = t131;

    // 0x1421e68d2: add r9, rcx
    r9 = t132;

    // 0x1421e68df: add rcx, r9
    rcx = t133;

    // 0x1421e68e2: imul rsi, rdx
    rsi = t134;

    // 0x1421e68e6: add rcx, rsi
    rcx = t135;

    // 0x1421e68f0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6786;

    // 0x1421e68fe: or rdx, rdi
    rdx = t136;

    // 0x1421e6901: mov r14, qword ptr [rbp - 0x100]
    r14 = v6887;

    // 0x1421e6908: or r14, rdx
    r14 = t137;

    // 0x1421e690b: or r14, rcx
    r14 = t138;

    // 0x1421e6918: imul rcx, r14
    rcx = t139;

    // 0x1421e6926: add rsi, rcx
    rsi = t140;

    // 0x1421e6933: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3527;

    // 0x1421e6937: mov r10, rbx
    r10 = v8803;

    // 0x1421e693a: xor r10, rdi
    r10 = v8801;

    // 0x1421e6941: mov rcx, r10
    rcx = v8814;

    // 0x1421e6948: mov r9, r10
    r9 = v8814;

    // 0x1421e695f: xor rbx, r10
    rbx = v8850;

    // 0x1421e6966: mov rcx, rbx
    rcx = v8859;

    // 0x1421e696d: mov r11, rbx
    r11 = v8859;

    // 0x1421e6974: shr r11, cl
    r11 = v8874;

    // 0x1421e69a9: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2794;

    // 0x1421e69b0: mov r9, r11
    r9 = v8931;

    // 0x1421e69b3: and r9, rcx
    r9 = t141;

    // 0x1421e69b6: lea r10, [rdi + r11]
    r10 = t142;

    // 0x1421e69ba: and r10, rcx
    r10 = t143;

    // 0x1421e69bd: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2813;

    // 0x1421e69c8: mov rcx, r11
    rcx = v8931;

    // 0x1421e69cb: shr rcx, 0x2a
    rcx = t144;

    // 0x1421e69d6: adc edi, ecx
    rdi = t145;

    // 0x1421e69df: shl rdi, 0x2a
    rdi = t146;

    // 0x1421e69e3: or rdi, r10
    rdi = t147;

    // 0x1421e69f0: imul rcx, rdi
    rcx = t148;

    // 0x1421e69f4: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4033;

    // 0x1421e69fb: add rdi, r11
    rdi = t149;

    // 0x1421e6a08: sub rsi, rdi
    rsi = t150;

    // 0x1421e6a0b: add rcx, rsi
    rcx = t151;

    // 0x1421e6a0e: add rsi, qword ptr [rbp - 0xa8]
    rsi = t152;

    // 0x1421e6a15: mov r9, qword ptr [rbp - 0x18]
    r9 = v3916;

    // 0x1421e6a19: imul rcx, r9
    rcx = v9041;

    // 0x1421e6a1d: sub rsi, rcx
    rsi = t153;

    // 0x1421e6a20: imul rsi, r8
    rsi = t154;

    // 0x1421e6a24: add rcx, rdi
    rcx = t155;

    // 0x1421e6a31: add rdi, rcx
    rdi = t156;

    // 0x1421e6a34: add rdi, rsi
    rdi = t157;

    // 0x1421e6a48: imul rcx, r14
    rcx = t158;

    // 0x1421e6a56: add rsi, rcx
    rsi = t159;

    // 0x1421e6a68: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3416;

    // 0x1421e6a6f: sub r8, rbx
    r8 = v9143;

    // 0x1421e6a88: sub rsi, r13
    rsi = v9159;

    // 0x1421e6a8b: sub r8, r13
    r8 = v9145;

    // 0x1421e6a92: add rdi, rsi
    rdi = v9181;

    // 0x1421e6a95: sub r8, rsi
    r8 = v9173;

    // 0x1421e6a98: imul r8, rdx
    r8 = t160;

    // 0x1421e6a9c: add r8, rdi
    r8 = v9201;

    // 0x1421e6aa6: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3442;

    // 0x1421e6abe: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3429;

    // 0x1421e6ae4: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6900;

    // 0x1421e6aed: or rax, qword ptr [rbp - 0x20]
    rax = t161;

    // 0x1421e6af1: or rax, qword ptr [rbp - 0x28]
    rax = t162;

    // 0x1421e6af5: or rax, rdi
    rax = v9291;

    // 0x1421e6af8: imul rsi, rax
    rsi = t163;

    // 0x1421e6afc: mul rdx
    rax = t164;
    rdx = t165;

    // 0x1421e6aff: add rdx, rsi
    rdx = t166;

    // 0x1421e6b02: add rax, qword ptr [rbp - 0x170]
    rax = t167;

    // 0x1421e6b09: adc rdx, qword ptr [rbp - 0xb8]
    rdx = t168;

    // 0x1421e6b28: mov r14, qword ptr [rbp - 0x58]
    r14 = v2796;

    // 0x1421e6b39: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3455;

    // 0x1421e6b40: imul r8, rsi
    r8 = t169;

    // 0x1421e6b4e: imul r10, rsi
    r10 = t170;

    // 0x1421e6b52: sub rsi, r12
    rsi = t171;

    // 0x1421e6b5f: add rsi, rax
    rsi = t172;

    // 0x1421e6b6c: mov rdx, r9
    rdx = v9057;

    // 0x1421e6b6f: imul rdi, r9
    rdi = v9403;

    // 0x1421e6b7d: imul r9, rdx
    r9 = v9411;

    // 0x1421e6b81: imul rdx, rsi
    rdx = v9395;

    // 0x1421e6b85: add r12, rdx
    r12 = t173;

    // 0x1421e6b88: mov r11, rax
    r11 = v9393;

    // 0x1421e6b8b: sub r11, r12
    r11 = t174;

    // 0x1421e6b8e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3336;

    // 0x1421e6b92: add rbx, r11
    rbx = t175;

    // 0x1421e6b95: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3173;

    // 0x1421e6b99: imul rbx, rcx
    rbx = v9441;

    // 0x1421e6b9d: sub r8, r12
    r8 = t176;

    // 0x1421e6ba0: sub r8, rbx
    r8 = t177;

    // 0x1421e6ba3: add r8, rax
    r8 = t178;

    // 0x1421e6ba6: add r10, r11
    r10 = t179;

    // 0x1421e6bb6: mov rax, qword ptr [rbp - 0x140]
    rax = v6543;

    // 0x1421e6bdb: imul r15, rcx
    r15 = v9518;

    // 0x1421e6bdf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6740;

    // 0x1421e6c04: sub r10, rbx
    r10 = t180;

    // 0x1421e6c07: sub r10, rcx
    r10 = v9567;

    // 0x1421e6c0f: sub r8, rcx
    r8 = v9471;

    // 0x1421e6c12: sub r8, r10
    r8 = v9587;

    // 0x1421e6c15: imul r8, qword ptr [rbp - 0x30]
    r8 = v9595;

    // 0x1421e6c1a: sub r13, r12
    r13 = t181;

    // 0x1421e6c1d: sub r13, rbx
    r13 = t182;

    // 0x1421e6c20: sub r13, rcx
    r13 = v9615;

    // 0x1421e6c23: sub r13, r10
    r13 = v9623;

    // 0x1421e6c26: sub r13, r8
    r13 = t183;

    // 0x1421e6c33: add rax, r13
    rax = t184;

    // 0x1421e6c36: mov r13, rbx
    r13 = v9451;

    // 0x1421e6c39: add rdx, rbx
    rdx = t185;

    // 0x1421e6c3c: sub rsi, rdx
    rsi = t186;

    // 0x1421e6c3f: add r13, r12
    r13 = t187;

    // 0x1421e6c42: sub rsi, rcx
    rsi = v9667;

    // 0x1421e6c45: add r13, rcx
    r13 = v9675;

    // 0x1421e6c48: sub rsi, r10
    rsi = v9683;

    // 0x1421e6c4b: add r13, r10
    r13 = v9691;

    // 0x1421e6c4e: sub rsi, r8
    rsi = t188;

    // 0x1421e6c51: add r13, r8
    r13 = t189;

    // 0x1421e6c54: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7550;

    // 0x1421e6c58: imul rax, rbx
    rax = v9649;

    // 0x1421e6c5c: sub rsi, rax
    rsi = t190;

    // 0x1421e6c5f: add r13, rax
    r13 = t191;

    // 0x1421e6c6c: add rax, r13
    rax = t192;

    // 0x1421e6c6f: mov r10, qword ptr [rbp - 0x20]
    r10 = v7648;

    // 0x1421e6c73: imul rsi, r10
    rsi = t193;

    // 0x1421e6c77: add rax, rsi
    rax = t194;

    // 0x1421e6c7a: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1421e6c89: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6514;

    // 0x1421e6c8d: lea rax, [rsi + r14]
    rax = v9790;

    // 0x1421e6c91: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7079;

    // 0x1421e6ca5: mov r8, qword ptr [rbp - 0x38]
    r8 = v7193;

    // 0x1421e6cad: add rax, rcx
    rax = v9792;

    // 0x1421e6cbd: mov rax, rsi
    rax = v9790;

    // 0x1421e6cc7: add rax, r14
    rax = v9840;

    // 0x1421e6cca: add rax, rcx
    rax = v9848;

    // 0x1421e6ccd: mov rcx, rax
    rcx = v9856;

    // 0x1421e6cdd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7217;

    // 0x1421e6ce1: imul rdx, rcx
    rdx = v9830;

    // 0x1421e6cf0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9548;

    // 0x1421e6cf4: sub r9, rsi
    r9 = v9536;

    // 0x1421e6d08: sub r9, rax
    r9 = v9903;

    // 0x1421e6d0e: imul r11, rcx
    r11 = v9933;

    // 0x1421e6d22: imul rcx, rbx
    rcx = v9955;

    // 0x1421e6d36: imul rdx, r10
    rdx = t195;

    // 0x1421e6d44: add rdi, rsi
    rdi = v9997;

    // 0x1421e6d47: add rdi, rax
    rdi = v10005;

    // 0x1421e6d50: add rdi, rdx
    rdi = t196;

    // 0x1421e6d5d: add rax, rdi
    rax = t197;

    // 0x1421e6d60: add rax, qword ptr [rbp - 0x10]
    rax = t198;

    // 0x1421e6d6b: pop rbp
    rbp = v2057;

    // 0x1403fe0b5: mov rsp, r12
    rsp = v9777;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8058;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8279;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8353;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8505;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8734;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8953;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9093;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9128;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9205;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t199;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9769;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14013f9fb: mov r9, rcx
    r9 = v10089;

    // 0x14013fa0d: mov rcx, rdx
    rcx = v10146;

    // 0x14013fa10: imul rcx, rax
    rcx = t200;

    // 0x14013fa14: mov rdx, rcx
    rdx = v10289;

    // 0x14013fa17: shr rdx, 0x20
    rdx = t201;

    // 0x14013fa1b: mov rdi, rcx
    rdi = v10289;

    // 0x14013fa1e: shr rcx, 0x3c
    rcx = t202;

    // 0x14013fa22: shr rdx, cl
    rdx = t203;

    // 0x14013fa35: mov r14, r8
    r14 = v10095;

    // 0x14013fa38: xor rdi, rdx
    rdi = t204;

    // 0x14013fa3b: imul rdi, rax
    rdi = t205;

    // 0x14013fa3f: mov r8, qword ptr [rsp + 0x40]
    r8 = v10146;

    // 0x14013fa44: xor rdi, r8
    rdi = t206;

    // 0x14013fa47: mov r9, qword ptr [rsp + 0x38]
    r9 = v10272;

    // 0x14013fac9: setae cl
    rcx = t207;

    // 0x14013fad7: setb al
    rax = t208;

    // 0x14013fada: and al, cl
    rax = t209;

    // 0x14013fb97: imul rbx, rdi
    rbx = t210;

    // 0x14013fb9b: xor rbx, r13
    rbx = t211;

    // 0x14013fb9e: mov rax, r15
    rax = v10362;

    // 0x14013fba1: mov ecx, ebx
    rcx = t212;

    // 0x14013fbb0: imul rdx, rdi
    rdx = t213;

    // 0x14013fbbe: xor rcx, rdx
    rcx = t214;

    // 0x14013fbc4: cmovne rcx, rax
    rcx = v10455;

    // 0x14013fbc8: imul rbp, rdi
    rbp = t215;

    // 0x14013fbcc: xor r12, r8
    r12 = t216;

    // 0x14013fbcf: xor r12, rbp
    r12 = t217;

    // 0x14013fbd2: mov r15, rdi
    r15 = v10353;

    // 0x14013fbd5: imul rsi, rdi
    rsi = t218;

    // 0x14013fbe0: sub rax, rsi
    rax = t219;

    // 0x14013fbe3: mov rdx, r12
    rdx = v10482;

    // 0x14013fbe6: mov r8, r9
    r8 = v10360;

    // 0x14013df97: mov rsi, r8
    rsi = v10507;

    // 0x14013df9a: mov r12, rdx
    r12 = v10505;

    // 0x14013df9d: mov r14, rcx
    r14 = v10469;

    // 0x14013dfaa: imul rdx, rax
    rdx = t220;

    // 0x14013dfae: mov rdi, rdx
    rdi = v10633;

    // 0x14013dfb1: shr rdi, 0x20
    rdi = t221;

    // 0x14013dfb5: mov rcx, rdx
    rcx = v10633;

    // 0x14013dfb8: shr rcx, 0x3c
    rcx = t222;

    // 0x14013dfbc: shr rdi, cl
    rdi = t223;

    // 0x14013dfbf: xor rdi, rdx
    rdi = t224;

    // 0x14013dfc2: imul rdi, rax
    rdi = t225;

    // 0x14013dfc6: xor rdi, r12
    rdi = t226;

    // 0x14013dfcc: mov r13, qword ptr [r8 + 8]
    r13 = 0x0;

    // 0x14013dfe3: imul rax, rdi
    rax = t227;

    // 0x14013dff1: xor rdx, rax
    rdx = t228;

    // 0x14013dff4: imul rdx, r14
    rdx = t229;

    // 0x14013e002: imul rax, rdi
    rax = t230;

    // 0x14013e010: xor rcx, r12
    rcx = t231;

    // 0x14013e013: xor rcx, rax
    rcx = t232;

    // 0x14013e020: imul rax, rdi
    rax = t233;

    // 0x14013e02b: sub r8, rax
    r8 = t234;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10712;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10731;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10731;

    // 0x1401b0898: imul rdx, rax
    rdx = t235;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10818;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t236;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10818;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t237;

    // 0x1401b08aa: shr rbx, cl
    rbx = t238;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t239;

    // 0x1401b08b0: imul rbx, rax
    rbx = t240;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t241;

    // 0x1401b08c1: imul rax, rbx
    rax = t242;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t243;

    // 0x1401b08d2: xor rcx, rax
    rcx = t244;

    // 0x1401b08df: imul rax, rbx
    rax = t245;

    // 0x1401b08ed: xor r8, rax
    r8 = t246;

    // 0x1401b08fa: imul rax, rbx
    rax = t247;

    // 0x1401b0905: sub r9, rax
    r9 = t248;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v10895;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v10918;

    // 0x1400ccdc3: mov rax, rcx
    rax = v10880;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v10880;

    // 0x1400ccdd3: imul r9, r8
    r9 = t249;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v11015;

    // 0x1400ccdda: shr rdx, 0x20
    rdx = t250;

    // 0x1400ccdde: mov rcx, r9
    rcx = v11015;

    // 0x1400ccde1: shr rcx, 0x3c
    rcx = t251;

    // 0x1400ccde5: mov r10, rdx
    r10 = v11021;

    // 0x1400ccde8: shr r10, cl
    r10 = t252;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = v11005;

    // 0x1400ccdf4: xor r10, r9
    r10 = t253;

    // 0x1400ccdf7: imul r10, r8
    r10 = t254;

    // 0x1400ccdfb: xor r10, rax
    r10 = t255;

    // 0x1400ccdfe: shr rdx, cl
    rdx = t256;

    // 0x1400cce0b: imul r15, r10
    r15 = t257;

    // 0x1400cce0f: xor rdx, r9
    rdx = t258;

    // 0x1400cce12: imul rdx, r8
    rdx = t259;

    // 0x1400cce16: xor rdx, rax
    rdx = t260;

    // 0x1400cce23: imul rcx, rdx
    rcx = t261;

    // 0x1400cce31: xor rbx, rax
    rbx = t262;

    // 0x1400cce34: xor rbx, rcx
    rbx = t263;

    // 0x1400cce3e: sub rax, r15
    rax = t264;

    // 0x1400cce41: mov rcx, rbx
    rcx = v11119;

    // 0x1400ccc09: mov rax, rcx
    rax = v11136;

    // 0x1400ccc5c: mov rbx, rcx
    rbx = v11136;

    // 0x1400ccc5f: imul rbx, rdx
    rbx = t265;

    // 0x1400ccc63: mov rsi, rbx
    rsi = v11254;

    // 0x1400ccc66: shr rsi, 0x20
    rsi = t266;

    // 0x1400ccc6a: mov rcx, rbx
    rcx = v11254;

    // 0x1400ccc6d: shr rcx, 0x3c
    rcx = t267;

    // 0x1400ccc71: shr rsi, cl
    rsi = t268;

    // 0x1400ccc74: xor rsi, rbx
    rsi = t269;

    // 0x1400ccc77: imul rsi, rdx
    rsi = t270;

    // 0x1400ccc7b: xor rsi, rax
    rsi = t271;

    // 0x1400ccc7e: imul r11, rsi
    r11 = t272;

    // 0x1400ccc89: neg r11
    r11 = t273;

    // 0x1400cccb5: or rdx, rax
    rdx = v11326;

    // 0x1400cccb8: mov rbx, rsp
    rbx = v11222;

    // 0x1400ccccb: xor r15, rdx
    r15 = v11357;

    // 0x1400cccce: imul r10, rsi
    r10 = t274;

    // 0x1400cccd2: xor r10, r12
    r10 = t275;

    // 0x1400cccd5: mov rdx, r15
    rdx = v11359;

    // 0x1400cccdc: imul r9, rsi
    r9 = t276;

    // 0x1400ccce0: xor r9, r14
    r9 = t277;

    // 0x1400ccce3: mov r14, rdx
    r14 = v11379;

    // 0x1400ccce6: mov ecx, r9d
    rcx = t278;

    // 0x1400cccec: imul r8, rsi
    r8 = t279;

    // 0x1400cccf0: xor r8, rdi
    r8 = t280;

    // 0x1400cccf3: mov rax, rdx
    rax = v11379;

    // 0x1400cccf6: mov ecx, r8d
    rcx = t281;

    // 0x1400ccd01: xor r14, rdx
    r14 = v11431;

    // 0x1400ccd08: xor r15, rbx
    r15 = v11342;

    // 0x1400ccd0b: xor r15, r14
    r15 = v11449;

    // 0x1400ccd0e: mov rdx, r15
    rdx = v11456;

    // 0x1400ccd11: imul rdx, r10
    rdx = t282;

    // 0x1400ccd15: mov rdi, rdx
    rdi = v11465;

    // 0x1400ccd18: mov ecx, r9d
    rcx = t283;

    // 0x1400ccd1b: shr rdi, cl
    rdi = t284;

    // 0x1400ccd1e: mov rax, rdx
    rax = v11465;

    // 0x1400ccd21: mov ecx, r8d
    rcx = t285;

    // 0x1400ccd24: shr rax, cl
    rax = t286;

    // 0x1400ccd27: mov ecx, eax
    rcx = t287;

    // 0x1400ccd29: shr rdi, cl
    rdi = t288;

    // 0x1400ccd2c: xor rdi, rdx
    rdi = t289;

    // 0x1400ccd2f: imul rdi, r10
    rdi = t290;

    // 0x1400ccd33: xor rdi, r15
    rdi = t291;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    rax = v11534;

    // 0x1400ccd52: imul rsi, rax
    rsi = t292;

    // 0x1400ccd60: xor rax, rsi
    rax = t293;

    // 0x1400ccd6a: mov rdx, rax
    rdx = v11572;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    rdx = v11514;

    // 0x1400ccd73: add rdx, rax
    rdx = t294;

    // 0x1400ccd76: mov r11, rsp
    r11 = v11222;

    // 0x1400ccd79: xor r11, rdx
    r11 = t295;

    // 0x1400ccd7c: mov rsi, r11
    rsi = v11611;

    // 0x1400ccd7f: imul rsi, r10
    rsi = t296;

    // 0x1400ccd83: mov rax, rsi
    rax = v11620;

    // 0x1400ccd86: mov ecx, r9d
    rcx = t297;

    // 0x1400ccd89: shr rax, cl
    rax = t298;

    // 0x1400ccd8c: mov rdx, rsi
    rdx = v11620;

    // 0x1400ccd8f: mov ecx, r8d
    rcx = t299;

    // 0x1400ccd92: shr rdx, cl
    rdx = t300;

    // 0x1400ccd95: mov ecx, edx
    rcx = t301;

    // 0x1400ccd97: shr rax, cl
    rax = t302;

    // 0x1400ccd9a: xor rax, rsi
    rax = t303;

    // 0x1400ccd9d: imul rax, r10
    rax = t304;

    // 0x1400ccda1: xor rax, r11
    rax = t305;

    // 0x1400ccda8: pop rbx
    rbx = v11119;

    // 0x1400ccda9: pop rdi
    rdi = v11046;

    // 0x1400ccdaa: pop rsi
    rsi = v11007;

    // 0x1400ccdab: pop r12
    r12 = v10627;

    // 0x1400ccdad: pop r14
    r14 = v10629;

    // 0x1400ccdaf: pop r15
    r15 = v11082;

    // 0x1400cce46: mov rcx, rax
    rcx = v11669;

    // 0x1400cce49: mov r8, rax
    r8 = v11669;

    // 0x1400cce4c: imul r8, rdi
    r8 = t306;

    // 0x1400cce83: mov rax, rcx
    rax = v11704;

    // 0x1400cce86: mul rdi
    rax = t307;
    rdx = t308;

    // 0x1400cce89: add rsi, rdx
    rsi = v11724;

    // 0x1400cce8c: mov rax, rsi
    rax = v11728;

    // 0x1400cce93: pop rbx
    rbx = v10858;

    // 0x1400cce94: pop rdi
    rdi = v10812;

    // 0x1400cce95: pop rsi
    rsi = v10810;

    // 0x1400cce96: pop r14
    r14 = v10629;

    // 0x1400cce98: pop r15
    r15 = v10489;

    // 0x1401b090d: mov eax, eax
    rax = t309;

    // 0x1401b0919: imul rcx, rbx
    rcx = t310;

    // 0x1401b0924: sub rdx, rcx
    rdx = t311;

    // 0x1401b0934: imul rax, rbx
    rax = t312;

    // 0x1401b0942: xor r9, rdi
    r9 = t313;

    // 0x1401b0945: xor r9, rax
    r9 = t314;

    // 0x1401b0948: imul r8d, ebx, 0xfed9bbf4
    r8 = t315;

    // 0x1401b094f: xor r8d, 0x15c88100
    r8 = t316;

    // 0x1401b0960: imul rax, rbx
    rax = t317;

    // 0x1401b096b: sub r10, rax
    r10 = t318;

    // 0x1401b096e: mov rdx, rsi
    rdx = v11752;

    // 0x1401b0975: pop rbx
    rbx = v10680;

    // 0x1401b0976: pop rdi
    rdi = v10673;

    // 0x1401b0977: pop rsi
    rsi = v10625;

    // 0x1401b0987: mov rsi, rdx
    rsi = v11835;

    // 0x1401b0996: mov r15, r9
    r15 = v11799;

    // 0x1401b0999: imul r15, rax
    r15 = t319;

    // 0x1401b099d: mov rdx, r15
    rdx = v11943;

    // 0x1401b09a0: shr rdx, 0x20
    rdx = t320;

    // 0x1401b09a4: mov rcx, r15
    rcx = v11943;

    // 0x1401b09a7: shr rcx, 0x3c
    rcx = t321;

    // 0x1401b09ab: shr rdx, cl
    rdx = t322;

    // 0x1401b09b7: xor r15, rdx
    r15 = t323;

    // 0x1401b09ba: imul r15, rax
    r15 = t324;

    // 0x1401b09be: xor r15, r9
    r15 = t325;

    // 0x1401b09cb: imul rax, r15
    rax = t326;

    // 0x1401b09d9: xor rcx, rax
    rcx = t327;

    // 0x1401b09df: setae al
    rax = t328;

    // 0x1401b09e4: sete cl
    rcx = t329;

    // 0x1401b09e7: or cl, al
    rcx = t330;

    // 0x1401b09ef: mov ebp, r8d
    rbp = t316;

    // 0x1401b09fc: imul rax, r15
    rax = t331;

    // 0x1401b0a0a: xor rdi, rax
    rdi = t332;

    // 0x1401b0a0d: lea r14, [rsi + rdi]
    r14 = t333;

    // 0x1401b0a1b: imul rax, r15
    rax = t334;

    // 0x1401b0a26: neg rax
    rax = t335;

    // 0x1401b0a37: imul rax, r15
    rax = t336;

    // 0x1401b0a42: neg rax
    rax = t337;

    // 0x1401b0a53: imul rax, r15
    rax = t338;

    // 0x1401b0a61: xor r9, r8
    r9 = t339;

    // 0x1401b0a64: xor r9, rax
    r9 = t340;

    // 0x1401b0a82: imul r8, r15
    r8 = t341;

    // 0x1401b0a8d: sub r10, r8
    r10 = t342;

    // 0x1401b0a90: mov r8, r9
    r8 = v12110;

    // 0x1401b0a93: mov r9, rax
    r9 = v12119;

    // 0x14014ff78: mov rsi, r8
    rsi = v12149;

    // 0x14014ff7b: mov rax, rcx
    rax = v12126;

    // 0x14014ff88: mov r10, rsi
    r10 = v12221;

    // 0x14014ff8b: imul r10, r8
    r10 = t343;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12229;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t344;

    // 0x14014ff96: mov rcx, r10
    rcx = v12229;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t345;

    // 0x14014ff9d: shr rbx, cl
    rbx = t346;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12093;

    // 0x14014ffa3: xor rbx, r10
    rbx = t347;

    // 0x14014ffa6: imul rbx, r8
    rbx = t348;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t349;

    // 0x14014ffb1: or rax, r9
    rax = v12151;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t350;

    // 0x14014ffc9: neg rcx
    rcx = t351;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t352;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t353;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t354;

    // 0x14014fff8: imul rdx, rbx
    rdx = t355;

    // 0x140150003: sub r9, rdx
    r9 = t356;

    // 0x140150006: mov rdx, rax
    rdx = v12285;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fed50;

    // 0x140097d91: mov r9, rdx
    r9 = v12348;

    // 0x140097d94: mov rax, rcx
    rax = v12325;

    // 0x140097da1: mov r10, rcx
    r10 = v12325;

    // 0x140097da4: imul r10, rdx
    r10 = t357;

    // 0x140097da8: mov rsi, r10
    rsi = v12406;

    // 0x140097dab: shr rsi, 0x20
    rsi = t358;

    // 0x140097daf: mov rcx, r10
    rcx = v12406;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t359;

    // 0x140097db6: shr rsi, cl
    rsi = t360;

    // 0x140097db9: xor rsi, r10
    rsi = t361;

    // 0x140097dbc: imul rsi, rdx
    rsi = t362;

    // 0x140097dc0: xor rsi, rax
    rsi = t363;

    // 0x140097dcd: imul rax, rsi
    rax = t364;

    // 0x140097ddb: xor rcx, rax
    rcx = t365;

    // 0x140097de8: imul rax, rsi
    rax = t366;

    // 0x140097df6: xor r11, rax
    r11 = t367;

    // 0x140097e03: imul rax, rsi
    rax = t368;

    // 0x140097e11: xor rsi, rax
    rsi = t369;

    // 0x140097e14: mov r10, rcx
    r10 = v12461;

    // 0x140097e1c: mov rax, r10
    rax = v12498;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t370;
    *(uint8_t*)0x7fff001fee4e = t371;
    *(uint8_t*)0x7fff001fee4d = t372;
    *(uint8_t*)0x7fff001fee4c = t373;
    *(uint8_t*)0x7fff001fee4b = t374;
    *(uint8_t*)0x7fff001fee4a = t375;
    *(uint8_t*)0x7fff001fee49 = t376;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t377;
    *(uint8_t*)0x7fff001fee76 = t378;
    *(uint8_t*)0x7fff001fee75 = t379;
    *(uint8_t*)0x7fff001fee74 = t380;
    *(uint8_t*)0x7fff001fee73 = t381;
    *(uint8_t*)0x7fff001fee72 = t382;
    *(uint8_t*)0x7fff001fee71 = t383;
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
    *(uint8_t*)0x7fff001fee97 = t384;
    *(uint8_t*)0x7fff001fee96 = t385;
    *(uint8_t*)0x7fff001fee95 = t386;
    *(uint8_t*)0x7fff001fee94 = t387;
    *(uint8_t*)0x7fff001fee93 = t388;
    *(uint8_t*)0x7fff001fee92 = t389;
    *(uint8_t*)0x7fff001fee91 = t390;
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
    *(uint8_t*)0x7fff001feecf = t391;
    *(uint8_t*)0x7fff001feece = t392;
    *(uint8_t*)0x7fff001feecd = t393;
    *(uint8_t*)0x7fff001feecc = t394;
    *(uint8_t*)0x7fff001feecb = t395;
    *(uint8_t*)0x7fff001feeca = t396;
    *(uint8_t*)0x7fff001feec9 = t397;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t405;
    *(uint8_t*)0x7fff001fef2e = t406;
    *(uint8_t*)0x7fff001fef2d = t407;
    *(uint8_t*)0x7fff001fef2c = t408;
    *(uint8_t*)0x7fff001fef2b = t409;
    *(uint8_t*)0x7fff001fef2a = t410;
    *(uint8_t*)0x7fff001fef29 = t411;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t412;
    *(uint8_t*)0x7fff001fef3e = t413;
    *(uint8_t*)0x7fff001fef3d = t414;
    *(uint8_t*)0x7fff001fef3c = t415;
    *(uint8_t*)0x7fff001fef3b = t416;
    *(uint8_t*)0x7fff001fef3a = t417;
    *(uint8_t*)0x7fff001fef39 = t418;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t419;
    *(uint8_t*)0x7fff001fef46 = t420;
    *(uint8_t*)0x7fff001fef45 = t421;
    *(uint8_t*)0x7fff001fef44 = t422;
    *(uint8_t*)0x7fff001fef43 = t423;
    *(uint8_t*)0x7fff001fef42 = t424;
    *(uint8_t*)0x7fff001fef41 = t425;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t426;
    *(uint8_t*)0x7fff001fef66 = t427;
    *(uint8_t*)0x7fff001fef65 = t428;
    *(uint8_t*)0x7fff001fef64 = t429;
    *(uint8_t*)0x7fff001fef63 = t430;
    *(uint8_t*)0x7fff001fef62 = t431;
    *(uint8_t*)0x7fff001fef61 = t432;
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
    *(uint8_t*)0x7fff001fef97 = t433;
    *(uint8_t*)0x7fff001fef96 = t434;
    *(uint8_t*)0x7fff001fef95 = t435;
    *(uint8_t*)0x7fff001fef94 = t436;
    *(uint8_t*)0x7fff001fef93 = t437;
    *(uint8_t*)0x7fff001fef92 = t438;
    *(uint8_t*)0x7fff001fef91 = t439;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t440;
    *(uint8_t*)0x7fff001fef9e = t441;
    *(uint8_t*)0x7fff001fef9d = t442;
    *(uint8_t*)0x7fff001fef9c = t443;
    *(uint8_t*)0x7fff001fef9b = t444;
    *(uint8_t*)0x7fff001fef9a = t445;
    *(uint8_t*)0x7fff001fef99 = t446;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t447;
    *(uint8_t*)0x7fff001fefb6 = t448;
    *(uint8_t*)0x7fff001fefb5 = t449;
    *(uint8_t*)0x7fff001fefb4 = t450;
    *(uint8_t*)0x7fff001fefb3 = t451;
    *(uint8_t*)0x7fff001fefb2 = t452;
    *(uint8_t*)0x7fff001fefb1 = t453;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404004ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140218995: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402189a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421e5594: push rbp
    *(uint8_t*)0x7fff001fee37 = t426;
    *(uint8_t*)0x7fff001fee36 = t427;
    *(uint8_t*)0x7fff001fee35 = t428;
    *(uint8_t*)0x7fff001fee34 = t429;
    *(uint8_t*)0x7fff001fee33 = t430;
    *(uint8_t*)0x7fff001fee32 = t431;
    *(uint8_t*)0x7fff001fee31 = t432;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421e55f9: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t454;
    *(uint8_t*)0x7fff001fed76 = t455;
    *(uint8_t*)0x7fff001fed75 = t456;
    *(uint8_t*)0x7fff001fed74 = t457;
    *(uint8_t*)0x7fff001fed73 = t458;
    *(uint8_t*)0x7fff001fed72 = t459;
    *(uint8_t*)0x7fff001fed71 = t460;
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x1421e5649: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2813;

    // 0x1421e568a: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2881;

    // 0x1421e56a3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3060;

    // 0x1421e56e6: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3140;

    // 0x1421e5705: cmp r13, rax
    *(bytes<0>*)<sym> = 0x700c76421d022675;

    // 0x1421e5708: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1421e5718: cmp r13, rax
    *(bytes<0>*)<sym> = 0x700c76421d022676;

    // 0x1421e571e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3206;

    // 0x1421e572c: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2800;

    // 0x1421e5743: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3258;

    // 0x1421e5755: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3297;

    // 0x1421e5761: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t461;
    *(uint8_t*)0x7fff001fecde = t462;
    *(uint8_t*)0x7fff001fecdd = t463;
    *(uint8_t*)0x7fff001fecdc = t464;
    *(uint8_t*)0x7fff001fecdb = t465;
    *(uint8_t*)0x7fff001fecda = t466;
    *(uint8_t*)0x7fff001fecd9 = t467;
    *(uint64_t*)0x7fff001fecd8 = v3310;

    // 0x1421e576d: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t468;
    *(uint8_t*)0x7fff001fecce = t469;
    *(uint8_t*)0x7fff001feccd = t470;
    *(uint8_t*)0x7fff001feccc = t471;
    *(uint8_t*)0x7fff001feccb = t472;
    *(uint8_t*)0x7fff001fecca = t473;
    *(uint8_t*)0x7fff001fecc9 = t474;
    *(uint64_t*)0x7fff001fecc8 = v3323;

    // 0x1421e5779: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t475;
    *(uint8_t*)0x7fff001fedbe = t476;
    *(uint8_t*)0x7fff001fedbd = t477;
    *(uint8_t*)0x7fff001fedbc = t478;
    *(uint8_t*)0x7fff001fedbb = t479;
    *(uint8_t*)0x7fff001fedba = t480;
    *(uint8_t*)0x7fff001fedb9 = t481;
    *(uint64_t*)0x7fff001fedb8 = v3336;

    // 0x1421e5785: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t482;
    *(uint8_t*)0x7fff001fecbe = t483;
    *(uint8_t*)0x7fff001fecbd = t484;
    *(uint8_t*)0x7fff001fecbc = t485;
    *(uint8_t*)0x7fff001fecbb = t486;
    *(uint8_t*)0x7fff001fecba = t487;
    *(uint8_t*)0x7fff001fecb9 = t488;
    *(uint64_t*)0x7fff001fecb8 = v3349;

    // 0x1421e5794: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3362;

    // 0x1421e57a8: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t489;
    *(uint8_t*)0x7fff001fecae = t490;
    *(uint8_t*)0x7fff001fecad = t491;
    *(uint8_t*)0x7fff001fecac = t492;
    *(uint8_t*)0x7fff001fecab = t493;
    *(uint8_t*)0x7fff001fecaa = t494;
    *(uint8_t*)0x7fff001feca9 = t495;
    *(uint64_t*)0x7fff001feca8 = v3377;

    // 0x1421e57b7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t496;
    *(uint8_t*)0x7fff001fed8e = t497;
    *(uint8_t*)0x7fff001fed8d = t498;
    *(uint8_t*)0x7fff001fed8c = t499;
    *(uint8_t*)0x7fff001fed8b = t500;
    *(uint8_t*)0x7fff001fed8a = t501;
    *(uint8_t*)0x7fff001fed89 = t502;
    *(uint64_t*)0x7fff001fed88 = v3390;

    // 0x1421e57c6: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3403;

    // 0x1421e57d5: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t503;
    *(uint8_t*)0x7fff001fec96 = t504;
    *(uint8_t*)0x7fff001fec95 = t505;
    *(uint8_t*)0x7fff001fec94 = t506;
    *(uint8_t*)0x7fff001fec93 = t507;
    *(uint8_t*)0x7fff001fec92 = t508;
    *(uint8_t*)0x7fff001fec91 = t509;
    *(uint64_t*)0x7fff001fec90 = v3416;

    // 0x1421e57e4: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3429;

    // 0x1421e57f3: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3442;

    // 0x1421e5802: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t510;
    *(uint8_t*)0x7fff001fec7e = t511;
    *(uint8_t*)0x7fff001fec7d = t512;
    *(uint8_t*)0x7fff001fec7c = t513;
    *(uint8_t*)0x7fff001fec7b = t514;
    *(uint8_t*)0x7fff001fec7a = t515;
    *(uint8_t*)0x7fff001fec79 = t516;
    *(uint64_t*)0x7fff001fec78 = v3455;

    // 0x1421e5880: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x1421e5894: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x9d;
    *(uint8_t*)0x7fff001fed96 = 0x67;
    *(uint8_t*)0x7fff001fed95 = 0x21;
    *(uint8_t*)0x7fff001fed94 = 0x1a;
    *(uint8_t*)0x7fff001fed93 = 0x67;
    *(uint8_t*)0x7fff001fed92 = 0x6b;
    *(uint8_t*)0x7fff001fed91 = 0x8d;
    *(uint64_t*)0x7fff001fed90 = v3604;

    // 0x1421e589e: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x9d;
    *(uint8_t*)0x7fff001fecd6 = 0x67;
    *(uint8_t*)0x7fff001fecd5 = 0x81;
    *(uint8_t*)0x7fff001fecd4 = 0x1a;
    *(uint8_t*)0x7fff001fecd3 = 0x67;
    *(uint8_t*)0x7fff001fecd2 = 0x6b;
    *(uint8_t*)0x7fff001fecd1 = 0x91;
    *(uint64_t*)0x7fff001fecd0 = v3623;

    // 0x1421e58bf: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3375;

    // 0x1421e58e3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e58f7: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v3527;

    // 0x1421e590f: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1421e592a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3567;

    // 0x1421e593b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e5983: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e598f: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3916;

    // 0x1421e5993: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3173;

    // 0x1421e599a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3947;

    // 0x1421e59e7: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x47;
    *(uint8_t*)0x7fff001fecb6 = 0x17;
    *(uint8_t*)0x7fff001fecb5 = 0xfd;
    *(uint8_t*)0x7fff001fecb4 = 0x31;
    *(uint8_t*)0x7fff001fecb3 = 0x55;
    *(uint8_t*)0x7fff001fecb2 = 0x27;
    *(uint8_t*)0x7fff001fecb1 = 0xb;
    *(uint64_t*)0x7fff001fecb0 = v4033;

    // 0x1421e5a10: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4077;

    // 0x1421e5a46: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x62;
    *(uint8_t*)0x7fff001fece6 = 0x99;
    *(uint8_t*)0x7fff001fece5 = 0x5e;
    *(uint8_t*)0x7fff001fece4 = 0xe4;
    *(uint8_t*)0x7fff001fece3 = 0x98;
    *(uint8_t*)0x7fff001fece2 = 0xb4;
    *(uint8_t*)0x7fff001fece1 = 0x62;
    *(uint64_t*)0x7fff001fece0 = v4150;

    // 0x1421e5a56: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x2f;
    *(uint8_t*)0x7fff001fecee = 0x24;
    *(uint8_t*)0x7fff001feced = 0x84;
    *(uint8_t*)0x7fff001fecec = 0xe1;
    *(uint8_t*)0x7fff001feceb = 0x35;
    *(uint8_t*)0x7fff001fecea = 0x8c;
    *(uint8_t*)0x7fff001fece9 = 0x60;
    *(uint64_t*)0x7fff001fece8 = v4185;

    // 0x1421e5a6e: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0xba;
    *(uint8_t*)0x7fff001feca6 = 0x58;
    *(uint8_t*)0x7fff001feca5 = 0xd3;
    *(uint8_t*)0x7fff001feca4 = 0x39;
    *(uint8_t*)0x7fff001feca3 = 0x2d;
    *(uint8_t*)0x7fff001feca2 = 0xfb;
    *(uint8_t*)0x7fff001feca1 = 0xd8;
    *(uint64_t*)0x7fff001feca0 = v4210;

    // 0x1421e5a88: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4245;

    // 0x1421e5a9f: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xb5;
    *(uint8_t*)0x7fff001fecc6 = 0x97;
    *(uint8_t*)0x7fff001fecc5 = 0x9f;
    *(uint8_t*)0x7fff001fecc4 = 0x1a;
    *(uint8_t*)0x7fff001fecc3 = 0x57;
    *(uint8_t*)0x7fff001fecc2 = 0xa4;
    *(uint8_t*)0x7fff001fecc1 = 0x6e;
    *(uint64_t*)0x7fff001fecc0 = v4237;

    // 0x1421e5b83: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fec60 = 0x89a3512c;

    // 0x1421e5cf0: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint8_t*)0x7fff001fec67 = 0xb5;
    *(uint8_t*)0x7fff001fec66 = 0x97;
    *(uint8_t*)0x7fff001fec65 = 0x9f;
    *(uint8_t*)0x7fff001fec64 = 0x1a;
    *(uint8_t*)0x7fff001fec63 = 0x57;
    *(uint8_t*)0x7fff001fec62 = 0xa4;
    *(uint8_t*)0x7fff001fec61 = 0x6e;
    *(uint128_t*)0x7fff001fec60 = 0xb5979f1a57a46eac;

    // 0x1421e5d59: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5130;

    // 0x1421e5ddb: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v5149;

    // 0x1421e5e13: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x43;
    *(uint8_t*)0x7fff001fecfe = 0xb8;
    *(uint8_t*)0x7fff001fecfd = 0xf3;
    *(uint8_t*)0x7fff001fecfc = 0xfe;
    *(uint8_t*)0x7fff001fecfb = 0xbd;
    *(uint8_t*)0x7fff001fecfa = 0xbe;
    *(uint8_t*)0x7fff001fecf9 = 0xf8;
    *(uint64_t*)0x7fff001fecf8 = v5352;

    // 0x1421e5e5b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xa2;
    *(uint8_t*)0x7fff001fed06 = 0xcd;
    *(uint8_t*)0x7fff001fed05 = 0x33;
    *(uint8_t*)0x7fff001fed04 = 0xed;
    *(uint8_t*)0x7fff001fed03 = 0xa7;
    *(uint8_t*)0x7fff001fed02 = 0xf0;
    *(uint8_t*)0x7fff001fed01 = 0x32;
    *(uint64_t*)0x7fff001fed00 = v5439;

    // 0x1421e5f49: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x9a;
    *(uint8_t*)0x7fff001fed16 = 0xf6;
    *(uint8_t*)0x7fff001fed15 = 0xfb;
    *(uint8_t*)0x7fff001fed14 = 0xfe;
    *(uint8_t*)0x7fff001fed13 = 0xde;
    *(uint8_t*)0x7fff001fed12 = 0xbf;
    *(uint8_t*)0x7fff001fed11 = 0xf7;
    *(uint64_t*)0x7fff001fed10 = v5727;

    // 0x1421e5f8f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x1b;
    *(uint8_t*)0x7fff001fed1e = 0xdb;
    *(uint8_t*)0x7fff001fed1d = 0xf7;
    *(uint8_t*)0x7fff001fed1c = 0xe9;
    *(uint8_t*)0x7fff001fed1b = 0x32;
    *(uint8_t*)0x7fff001fed1a = 0x92;
    *(uint8_t*)0x7fff001fed19 = 0xe1;
    *(uint64_t*)0x7fff001fed18 = v5812;

    // 0x1421e604d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5893;

    // 0x1421e60dc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e60e9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6199;

    // 0x1421e6104: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6255;

    // 0x1421e610b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6274;

    // 0x1421e61ab: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x13;
    *(uint8_t*)0x7fff001fed49 = 0xf9;
    *(uint64_t*)0x7fff001fed48 = v6444;

    // 0x1421e61e6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xc9;
    *(uint8_t*)0x7fff001fede6 = 0x52;
    *(uint8_t*)0x7fff001fede5 = 0xb1;
    *(uint8_t*)0x7fff001fede4 = 0x1f;
    *(uint8_t*)0x7fff001fede3 = 0x7b;
    *(uint8_t*)0x7fff001fede2 = 0x41;
    *(uint8_t*)0x7fff001fede1 = 0x57;
    *(uint64_t*)0x7fff001fede0 = v6514;

    // 0x1421e61f5: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x58;
    *(uint8_t*)0x7fff001fecf6 = 0x69;
    *(uint8_t*)0x7fff001fecf5 = 0x9c;
    *(uint8_t*)0x7fff001fecf4 = 0x29;
    *(uint8_t*)0x7fff001fecf3 = 0x34;
    *(uint8_t*)0x7fff001fecf2 = 0xd1;
    *(uint8_t*)0x7fff001fecf1 = 0xcc;
    *(uint64_t*)0x7fff001fecf0 = v6543;

    // 0x1421e629c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6725;

    // 0x1421e62a3: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v6740;

    // 0x1421e62bb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6bcb0ea94a7ad6b1;

    // 0x1421e62c2: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6786;

    // 0x1421e62cc: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1421e630d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x558bf6fbfbd8afa1;

    // 0x1421e6314: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6887;

    // 0x1421e6321: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6900;

    // 0x1421e636b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x30bfa318feda91f2;

    // 0x1421e6372: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7006;

    // 0x1421e637f: mov dword ptr [rbp - 0x94], ebx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1421e63b1: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v7079;

    // 0x1421e6407: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7193;

    // 0x1421e6416: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7217;

    // 0x1421e6536: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v7550;

    // 0x1421e657f: mov qword ptr [rcx + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x13;
    *(uint8_t*)0x7fff001ff009 = 0xf9;
    *(uint64_t*)0x7fff001ff008 = v7634;

    // 0x1421e6583: and r15d, r13d
    *(bytes<0>*)<sym> = t517;

    // 0x1421e65ca: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t518;
    *(uint8_t*)0x7fff001fee16 = t519;
    *(uint8_t*)0x7fff001fee15 = t520;
    *(uint8_t*)0x7fff001fee14 = t521;
    *(uint8_t*)0x7fff001fee13 = t522;
    *(uint8_t*)0x7fff001fee12 = t523;
    *(uint8_t*)0x7fff001fee11 = t524;
    *(uint64_t*)0x7fff001fee10 = v7648;

    // 0x1421e65d1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t525;
    *(uint8_t*)0x7fff001fee26 = t526;
    *(uint8_t*)0x7fff001fee25 = t527;
    *(uint8_t*)0x7fff001fee24 = t528;
    *(uint8_t*)0x7fff001fee23 = t529;
    *(uint8_t*)0x7fff001fee22 = t530;
    *(uint8_t*)0x7fff001fee21 = t531;
    *(uint64_t*)0x7fff001fee20 = v7766;

    // 0x1421e67cf: mov qword ptr [r11], r15
    *(uint8_t*)0x7fff001fee47 = t532;
    *(uint8_t*)0x7fff001fee46 = t533;
    *(uint8_t*)0x7fff001fee45 = t534;
    *(uint8_t*)0x7fff001fee44 = t535;
    *(uint8_t*)0x7fff001fee43 = t536;
    *(uint8_t*)0x7fff001fee42 = t537;
    *(uint8_t*)0x7fff001fee41 = t538;
    *(uint64_t*)0x7fff001fee40 = v8405;

    // 0x1421e67d2: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t539;
    *(uint8_t*)0x7fff001fee4e = t540;
    *(uint8_t*)0x7fff001fee4d = t541;
    *(uint8_t*)0x7fff001fee4c = t542;
    *(uint8_t*)0x7fff001fee4b = t543;
    *(uint8_t*)0x7fff001fee4a = t544;
    *(uint8_t*)0x7fff001fee49 = t545;
    *(uint64_t*)0x7fff001fee48 = v8058;

    // 0x1421e67d6: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t546;
    *(uint8_t*)0x7fff001fee76 = t547;
    *(uint8_t*)0x7fff001fee75 = t548;
    *(uint8_t*)0x7fff001fee74 = t549;
    *(uint8_t*)0x7fff001fee73 = t550;
    *(uint8_t*)0x7fff001fee72 = t551;
    *(uint8_t*)0x7fff001fee71 = t552;
    *(uint64_t*)0x7fff001fee70 = v8279;

    // 0x1421e67da: mov qword ptr [r11 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t553;
    *(uint8_t*)0x7fff001fee8e = t554;
    *(uint8_t*)0x7fff001fee8d = t555;
    *(uint8_t*)0x7fff001fee8c = t556;
    *(uint8_t*)0x7fff001fee8b = t557;
    *(uint8_t*)0x7fff001fee8a = t558;
    *(uint8_t*)0x7fff001fee89 = t559;
    *(uint64_t*)0x7fff001fee88 = v8353;

    // 0x1421e681c: mov qword ptr [r11 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t560;
    *(uint8_t*)0x7fff001feece = t561;
    *(uint8_t*)0x7fff001feecd = t562;
    *(uint8_t*)0x7fff001feecc = t563;
    *(uint8_t*)0x7fff001feecb = t564;
    *(uint8_t*)0x7fff001feeca = t565;
    *(uint8_t*)0x7fff001feec9 = t566;
    *(uint64_t*)0x7fff001feec8 = v8505;

    // 0x1421e6843: mov qword ptr [r11 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t567;
    *(uint8_t*)0x7fff001feeee = t568;
    *(uint8_t*)0x7fff001feeed = t569;
    *(uint8_t*)0x7fff001feeec = t570;
    *(uint8_t*)0x7fff001feeeb = t571;
    *(uint8_t*)0x7fff001feeea = t572;
    *(uint8_t*)0x7fff001feee9 = t573;
    *(uint64_t*)0x7fff001feee8 = v8536;

    // 0x1421e68e9: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t574;
    *(uint8_t*)0x7fff001fef2e = t575;
    *(uint8_t*)0x7fff001fef2d = t576;
    *(uint8_t*)0x7fff001fef2c = t577;
    *(uint8_t*)0x7fff001fef2b = t578;
    *(uint8_t*)0x7fff001fef2a = t579;
    *(uint8_t*)0x7fff001fef29 = t580;
    *(uint64_t*)0x7fff001fef28 = v8734;

    // 0x1421e69d3: cmp r10, r9
    *(bytes<0>*)<sym> = t581;

    // 0x1421e69d6: adc edi, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x1421e69d8: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8953;

    // 0x1421e6a37: mov qword ptr [r15 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t583;
    *(uint8_t*)0x7fff001fef46 = t584;
    *(uint8_t*)0x7fff001fef45 = t585;
    *(uint8_t*)0x7fff001fef44 = t586;
    *(uint8_t*)0x7fff001fef43 = t587;
    *(uint8_t*)0x7fff001fef42 = t588;
    *(uint8_t*)0x7fff001fef41 = t589;
    *(uint64_t*)0x7fff001fef40 = v9093;

    // 0x1421e6a61: mov qword ptr [r15 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9128;

    // 0x1421e6a9f: mov qword ptr [r15 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t590;
    *(uint8_t*)0x7fff001fef96 = t591;
    *(uint8_t*)0x7fff001fef95 = t592;
    *(uint8_t*)0x7fff001fef94 = t593;
    *(uint8_t*)0x7fff001fef93 = t594;
    *(uint8_t*)0x7fff001fef92 = t595;
    *(uint8_t*)0x7fff001fef91 = t596;
    *(uint64_t*)0x7fff001fef90 = v9205;

    // 0x1421e6b10: mov qword ptr [r15 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t597;
    *(uint8_t*)0x7fff001fefae = t598;
    *(uint8_t*)0x7fff001fefad = t599;
    *(uint8_t*)0x7fff001fefac = t600;
    *(uint8_t*)0x7fff001fefab = t601;
    *(uint8_t*)0x7fff001fefaa = t602;
    *(uint8_t*)0x7fff001fefa9 = t603;
    *(uint64_t*)0x7fff001fefa8 = v9330;

    // 0x1421e6b17: mov qword ptr [r15 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t604;
    *(uint8_t*)0x7fff001fefa6 = t605;
    *(uint8_t*)0x7fff001fefa5 = t606;
    *(uint8_t*)0x7fff001fefa4 = t607;
    *(uint8_t*)0x7fff001fefa3 = t608;
    *(uint8_t*)0x7fff001fefa2 = t609;
    *(uint8_t*)0x7fff001fefa1 = t610;
    *(uint64_t*)0x7fff001fefa0 = v9322;

    // 0x1421e6bfc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9548;

    // 0x1421e6c81: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t611;
    *(uint8_t*)0x7fff001fefb6 = t612;
    *(uint8_t*)0x7fff001fefb5 = t613;
    *(uint8_t*)0x7fff001fefb4 = t614;
    *(uint8_t*)0x7fff001fefb3 = t615;
    *(uint8_t*)0x7fff001fefb2 = t616;
    *(uint8_t*)0x7fff001fefb1 = t617;
    *(uint64_t*)0x7fff001fefb0 = v9769;

    // 0x1421e6ce8: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9882;

    // 0x1403fe0b8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x1403fe0bd;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t618;

    // 0x1403fe0c5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x1403fe0c9;

    // 0x14013f9e8: push r15
    *(uint8_t*)0x7fff001feff7 = t619;
    *(uint8_t*)0x7fff001feff6 = t620;
    *(uint8_t*)0x7fff001feff5 = t621;
    *(uint8_t*)0x7fff001feff4 = t622;
    *(uint8_t*)0x7fff001feff3 = t623;
    *(uint8_t*)0x7fff001feff2 = t624;
    *(uint8_t*)0x7fff001feff1 = t625;
    *(uint64_t*)0x7fff001feff0 = v10125;

    // 0x14013f9ea: push r14
    *(uint8_t*)0x7fff001fefef = t626;
    *(uint8_t*)0x7fff001fefee = t627;
    *(uint8_t*)0x7fff001fefed = t628;
    *(uint8_t*)0x7fff001fefec = t629;
    *(uint8_t*)0x7fff001fefeb = t630;
    *(uint8_t*)0x7fff001fefea = t631;
    *(uint8_t*)0x7fff001fefe9 = t632;
    *(uint64_t*)0x7fff001fefe8 = v10101;

    // 0x14013f9ec: push r13
    *(uint8_t*)0x7fff001fefe7 = t633;
    *(uint8_t*)0x7fff001fefe6 = t634;
    *(uint8_t*)0x7fff001fefe5 = t635;
    *(uint8_t*)0x7fff001fefe4 = t636;
    *(uint8_t*)0x7fff001fefe3 = t637;
    *(uint8_t*)0x7fff001fefe2 = t638;
    *(uint8_t*)0x7fff001fefe1 = t639;
    *(uint64_t*)0x7fff001fefe0 = v10123;

    // 0x14013f9ee: push r12
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v10099;

    // 0x14013f9f0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t647;
    *(uint8_t*)0x7fff001fefd6 = t648;
    *(uint8_t*)0x7fff001fefd5 = t649;
    *(uint8_t*)0x7fff001fefd4 = t650;
    *(uint8_t*)0x7fff001fefd3 = t651;
    *(uint8_t*)0x7fff001fefd2 = t652;
    *(uint8_t*)0x7fff001fefd1 = t653;
    *(uint64_t*)0x7fff001fefd0 = v10109;

    // 0x14013f9f1: push rdi
    *(uint8_t*)0x7fff001fefcf = t654;
    *(uint8_t*)0x7fff001fefce = t655;
    *(uint8_t*)0x7fff001fefcd = t656;
    *(uint8_t*)0x7fff001fefcc = t657;
    *(uint8_t*)0x7fff001fefcb = t658;
    *(uint8_t*)0x7fff001fefca = t659;
    *(uint8_t*)0x7fff001fefc9 = t660;
    *(uint64_t*)0x7fff001fefc8 = v10141;

    // 0x14013f9f2: push rbp
    *(uint8_t*)0x7fff001fefc7 = t661;
    *(uint8_t*)0x7fff001fefc6 = t662;
    *(uint8_t*)0x7fff001fefc5 = t663;
    *(uint8_t*)0x7fff001fefc4 = t664;
    *(uint8_t*)0x7fff001fefc3 = t665;
    *(uint8_t*)0x7fff001fefc2 = t666;
    *(uint8_t*)0x7fff001fefc1 = t667;
    *(uint64_t*)0x7fff001fefc0 = v10131;

    // 0x14013f9f3: push rbx
    *(uint8_t*)0x7fff001fefbf = t668;
    *(uint8_t*)0x7fff001fefbe = t669;
    *(uint8_t*)0x7fff001fefbd = t670;
    *(uint8_t*)0x7fff001fefbc = t671;
    *(uint8_t*)0x7fff001fefbb = t672;
    *(uint8_t*)0x7fff001fefba = t673;
    *(uint8_t*)0x7fff001fefb9 = t674;
    *(uint64_t*)0x7fff001fefb8 = v10139;

    // 0x14013fa08: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fef57 = t675;
    *(uint8_t*)0x7fff001fef56 = t676;
    *(uint8_t*)0x7fff001fef55 = t677;
    *(uint8_t*)0x7fff001fef54 = t678;
    *(uint8_t*)0x7fff001fef53 = t679;
    *(uint8_t*)0x7fff001fef52 = t680;
    *(uint8_t*)0x7fff001fef51 = t681;
    *(uint64_t*)0x7fff001fef50 = v10146;

    // 0x14013fa25: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef4f = t682;
    *(uint8_t*)0x7fff001fef4e = t683;
    *(uint8_t*)0x7fff001fef4d = t684;
    *(uint8_t*)0x7fff001fef4c = t685;
    *(uint8_t*)0x7fff001fef4b = t686;
    *(uint8_t*)0x7fff001fef4a = t687;
    *(uint8_t*)0x7fff001fef49 = t688;
    *(uint64_t*)0x7fff001fef48 = v10272;

    // 0x14013fa2a: cmp byte ptr [r9 + 0x20], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013fa50: test r15, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013fac6: cmp r14, rax
    *(bytes<0>*)<sym> = v10338;

    // 0x14013fad4: cmp r14, rax
    *(bytes<0>*)<sym> = v10338;

    // 0x14013fadc: cmp al, 1
    *(bytes<0>*)<sym> = t689;

    // 0x14013fba1: mov ecx, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x14013fbc1: test r15, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013fbe9: call rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x13;
    *(uint8_t*)0x7fff001fef09 = 0xfb;
    *(uint64_t*)0x7fff001fef08 = 0x14013fbeb;

    // 0x14013df84: push r15
    *(uint8_t*)0x7fff001fef07 = t691;
    *(uint8_t*)0x7fff001fef06 = t692;
    *(uint8_t*)0x7fff001fef05 = t693;
    *(uint8_t*)0x7fff001fef04 = t694;
    *(uint8_t*)0x7fff001fef03 = t695;
    *(uint8_t*)0x7fff001fef02 = t696;
    *(uint8_t*)0x7fff001fef01 = t697;
    *(uint64_t*)0x7fff001fef00 = v10489;

    // 0x14013df86: push r14
    *(uint8_t*)0x7fff001feeff = t698;
    *(uint8_t*)0x7fff001feefe = t699;
    *(uint8_t*)0x7fff001feefd = t700;
    *(uint8_t*)0x7fff001feefc = t701;
    *(uint8_t*)0x7fff001feefb = t702;
    *(uint8_t*)0x7fff001feefa = t703;
    *(uint8_t*)0x7fff001feef9 = t704;
    *(uint64_t*)0x7fff001feef8 = v10338;

    // 0x14013df88: push r13
    *(uint8_t*)0x7fff001feef7 = 0x9;
    *(uint8_t*)0x7fff001feef6 = 0x64;
    *(uint8_t*)0x7fff001feef5 = 0x4f;
    *(uint8_t*)0x7fff001feef4 = 0x2a;
    *(uint8_t*)0x7fff001feef3 = 0xed;
    *(uint8_t*)0x7fff001feef2 = 0x1c;
    *(uint8_t*)0x7fff001feef1 = 0xac;
    *(uint64_t*)0x7fff001feef0 = v10380;

    // 0x14013df8a: push r12
    *(uint8_t*)0x7fff001feeef = t705;
    *(uint8_t*)0x7fff001feeee = t706;
    *(uint8_t*)0x7fff001feeed = t707;
    *(uint8_t*)0x7fff001feeec = t708;
    *(uint8_t*)0x7fff001feeeb = t709;
    *(uint8_t*)0x7fff001feeea = t710;
    *(uint8_t*)0x7fff001feee9 = t711;
    *(uint64_t*)0x7fff001feee8 = v10482;

    // 0x14013df8c: push rsi
    *(uint8_t*)0x7fff001feee7 = t712;
    *(uint8_t*)0x7fff001feee6 = t713;
    *(uint8_t*)0x7fff001feee5 = t714;
    *(uint8_t*)0x7fff001feee4 = t715;
    *(uint8_t*)0x7fff001feee3 = t716;
    *(uint8_t*)0x7fff001feee2 = t717;
    *(uint8_t*)0x7fff001feee1 = t718;
    *(uint64_t*)0x7fff001feee0 = v10491;

    // 0x14013df8d: push rdi
    *(uint8_t*)0x7fff001feedf = t719;
    *(uint8_t*)0x7fff001feede = t720;
    *(uint8_t*)0x7fff001feedd = t721;
    *(uint8_t*)0x7fff001feedc = t722;
    *(uint8_t*)0x7fff001feedb = t723;
    *(uint8_t*)0x7fff001feeda = t724;
    *(uint8_t*)0x7fff001feed9 = t725;
    *(uint64_t*)0x7fff001feed8 = v10353;

    // 0x14013df8e: push rbp
    *(uint8_t*)0x7fff001feed7 = t726;
    *(uint8_t*)0x7fff001feed6 = t727;
    *(uint8_t*)0x7fff001feed5 = t728;
    *(uint8_t*)0x7fff001feed4 = t729;
    *(uint8_t*)0x7fff001feed3 = t730;
    *(uint8_t*)0x7fff001feed2 = t731;
    *(uint8_t*)0x7fff001feed1 = t732;
    *(uint64_t*)0x7fff001feed0 = v10471;

    // 0x14013df8f: push rbx
    *(uint8_t*)0x7fff001feecf = t733;
    *(uint8_t*)0x7fff001feece = t734;
    *(uint8_t*)0x7fff001feecd = t735;
    *(uint8_t*)0x7fff001feecc = t736;
    *(uint8_t*)0x7fff001feecb = t737;
    *(uint8_t*)0x7fff001feeca = t738;
    *(uint8_t*)0x7fff001feec9 = t739;
    *(uint64_t*)0x7fff001feec8 = v10428;

    // 0x14013dfd4: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v10684;

    // 0x14013e02e: call r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x13;
    *(uint8_t*)0x7fff001fee19 = 0xe0;
    *(uint64_t*)0x7fff001fee18 = 0x14013e031;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee17 = t740;
    *(uint8_t*)0x7fff001fee16 = t741;
    *(uint8_t*)0x7fff001fee15 = t742;
    *(uint8_t*)0x7fff001fee14 = t743;
    *(uint8_t*)0x7fff001fee13 = t744;
    *(uint8_t*)0x7fff001fee12 = t745;
    *(uint8_t*)0x7fff001fee11 = t746;
    *(uint64_t*)0x7fff001fee10 = v10625;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee0f = t747;
    *(uint8_t*)0x7fff001fee0e = t748;
    *(uint8_t*)0x7fff001fee0d = t749;
    *(uint8_t*)0x7fff001fee0c = t750;
    *(uint8_t*)0x7fff001fee0b = t751;
    *(uint8_t*)0x7fff001fee0a = t752;
    *(uint8_t*)0x7fff001fee09 = t753;
    *(uint64_t*)0x7fff001fee08 = v10673;

    // 0x1401b0880: push rbx
    *(uint64_t*)0x7fff001fee00 = v10680;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x1b;
    *(uint8_t*)0x7fff001fedd9 = 0x9;
    *(uint64_t*)0x7fff001fedd8 = 0x1401b090d;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001fedd7 = t691;
    *(uint8_t*)0x7fff001fedd6 = t692;
    *(uint8_t*)0x7fff001fedd5 = t693;
    *(uint8_t*)0x7fff001fedd4 = t694;
    *(uint8_t*)0x7fff001fedd3 = t695;
    *(uint8_t*)0x7fff001fedd2 = t696;
    *(uint8_t*)0x7fff001fedd1 = t697;
    *(uint64_t*)0x7fff001fedd0 = v10489;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001fedcf = t754;
    *(uint8_t*)0x7fff001fedce = t755;
    *(uint8_t*)0x7fff001fedcd = t756;
    *(uint8_t*)0x7fff001fedcc = t757;
    *(uint8_t*)0x7fff001fedcb = t758;
    *(uint8_t*)0x7fff001fedca = t759;
    *(uint8_t*)0x7fff001fedc9 = t760;
    *(uint64_t*)0x7fff001fedc8 = v10629;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001fedc7 = t761;
    *(uint8_t*)0x7fff001fedc6 = t762;
    *(uint8_t*)0x7fff001fedc5 = t763;
    *(uint8_t*)0x7fff001fedc4 = t764;
    *(uint8_t*)0x7fff001fedc3 = t765;
    *(uint8_t*)0x7fff001fedc2 = t766;
    *(uint8_t*)0x7fff001fedc1 = t767;
    *(uint64_t*)0x7fff001fedc0 = v10810;

    // 0x1400ccdb7: push rdi
    *(uint8_t*)0x7fff001fedbf = t768;
    *(uint8_t*)0x7fff001fedbe = t769;
    *(uint8_t*)0x7fff001fedbd = t770;
    *(uint8_t*)0x7fff001fedbc = t771;
    *(uint8_t*)0x7fff001fedbb = t772;
    *(uint8_t*)0x7fff001fedba = t773;
    *(uint8_t*)0x7fff001fedb9 = t774;
    *(uint64_t*)0x7fff001fedb8 = v10812;

    // 0x1400ccdb8: push rbx
    *(uint8_t*)0x7fff001fedb7 = t775;
    *(uint8_t*)0x7fff001fedb6 = t776;
    *(uint8_t*)0x7fff001fedb5 = t777;
    *(uint8_t*)0x7fff001fedb4 = t778;
    *(uint8_t*)0x7fff001fedb3 = t779;
    *(uint8_t*)0x7fff001fedb2 = t780;
    *(uint8_t*)0x7fff001fedb1 = t781;
    *(uint64_t*)0x7fff001fedb0 = v10858;

    // 0x1400cce44: call rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0xc;
    *(uint8_t*)0x7fff001fed89 = 0xce;
    *(uint64_t*)0x7fff001fed88 = 0x1400cce46;

    // 0x1400ccbff: push r15
    *(uint8_t*)0x7fff001fed87 = t782;
    *(uint8_t*)0x7fff001fed86 = t783;
    *(uint8_t*)0x7fff001fed85 = t784;
    *(uint8_t*)0x7fff001fed84 = t785;
    *(uint8_t*)0x7fff001fed83 = t786;
    *(uint8_t*)0x7fff001fed82 = t787;
    *(uint8_t*)0x7fff001fed81 = t788;
    *(uint64_t*)0x7fff001fed80 = v11082;

    // 0x1400ccc01: push r14
    *(uint8_t*)0x7fff001fed7f = t754;
    *(uint8_t*)0x7fff001fed7e = t755;
    *(uint8_t*)0x7fff001fed7d = t756;
    *(uint8_t*)0x7fff001fed7c = t757;
    *(uint8_t*)0x7fff001fed7b = t758;
    *(uint8_t*)0x7fff001fed7a = t759;
    *(uint8_t*)0x7fff001fed79 = t760;
    *(uint64_t*)0x7fff001fed78 = v10629;

    // 0x1400ccc03: push r12
    *(uint8_t*)0x7fff001fed77 = t789;
    *(uint8_t*)0x7fff001fed76 = t790;
    *(uint8_t*)0x7fff001fed75 = t791;
    *(uint8_t*)0x7fff001fed74 = t792;
    *(uint8_t*)0x7fff001fed73 = t793;
    *(uint8_t*)0x7fff001fed72 = t794;
    *(uint8_t*)0x7fff001fed71 = t795;
    *(uint64_t*)0x7fff001fed70 = v10627;

    // 0x1400ccc05: push rsi
    *(uint64_t*)0x7fff001fed68 = v11007;

    // 0x1400ccc06: push rdi
    *(uint8_t*)0x7fff001fed67 = t796;
    *(uint8_t*)0x7fff001fed66 = t797;
    *(uint8_t*)0x7fff001fed65 = t798;
    *(uint8_t*)0x7fff001fed64 = t799;
    *(uint8_t*)0x7fff001fed63 = t800;
    *(uint8_t*)0x7fff001fed62 = t801;
    *(uint8_t*)0x7fff001fed61 = t802;
    *(uint64_t*)0x7fff001fed60 = v11046;

    // 0x1400ccc07: push rbx
    *(uint8_t*)0x7fff001fed5f = t803;
    *(uint8_t*)0x7fff001fed5e = t804;
    *(uint8_t*)0x7fff001fed5d = t805;
    *(uint8_t*)0x7fff001fed5c = t806;
    *(uint8_t*)0x7fff001fed5b = t807;
    *(uint8_t*)0x7fff001fed5a = t808;
    *(uint8_t*)0x7fff001fed59 = t809;
    *(uint64_t*)0x7fff001fed58 = v11119;

    // 0x1400ccc08: push rax
    *(uint8_t*)0x7fff001fed57 = t810;
    *(uint8_t*)0x7fff001fed56 = t811;
    *(uint8_t*)0x7fff001fed55 = t812;
    *(uint8_t*)0x7fff001fed54 = t813;
    *(uint8_t*)0x7fff001fed53 = t814;
    *(uint8_t*)0x7fff001fed52 = t815;
    *(uint8_t*)0x7fff001fed51 = t816;
    *(uint64_t*)0x7fff001fed50 = v11128;

    // 0x1400ccc90: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cccbb: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001fed50 = v11335;

    // 0x1400ccce6: mov ecx, r9d
    *(bytes<0>*)<sym> = t817;

    // 0x1400cccf6: mov ecx, r8d
    *(bytes<0>*)<sym> = t818;

    // 0x1400ccd18: mov ecx, r9d
    *(bytes<0>*)<sym> = t817;

    // 0x1400ccd21: mov ecx, r8d
    *(bytes<0>*)<sym> = t818;

    // 0x1400ccd27: mov ecx, eax
    *(bytes<0>*)<sym> = t819;

    // 0x1400ccd36: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fed57 = t820;
    *(uint8_t*)0x7fff001fed56 = t821;
    *(uint8_t*)0x7fff001fed55 = t822;
    *(uint8_t*)0x7fff001fed54 = t823;
    *(uint8_t*)0x7fff001fed53 = t824;
    *(uint8_t*)0x7fff001fed52 = t825;
    *(uint8_t*)0x7fff001fed51 = t826;
    *(uint64_t*)0x7fff001fed50 = v11514;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    *(bytes<0>*)<sym> = v11534;
    *(bytes<0>*)<sym> = v11514;
    *(bytes<0>*)<sym> = v11534;
    *(bytes<0>*)<sym> = v11534;
    *(bytes<0>*)<sym> = v11534;
    *(uint8_t*)0x14032bd9f = t820;
    *(uint8_t*)0x14032bd9e = t821;
    *(uint8_t*)0x14032bd9d = t822;
    *(uint8_t*)0x14032bd9c = t823;
    *(uint8_t*)0x14032bd9b = t824;
    *(uint8_t*)0x14032bd9a = t825;
    *(uint8_t*)0x14032bd99 = t826;
    *(uint64_t*)0x14032bd98 = v11514;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    *(uint8_t*)0x14032bd9f = t827;
    *(uint8_t*)0x14032bd9e = t828;
    *(uint8_t*)0x14032bd9d = t829;
    *(uint8_t*)0x14032bd9c = t830;
    *(uint8_t*)0x14032bd9b = t831;
    *(uint8_t*)0x14032bd9a = t832;
    *(uint8_t*)0x14032bd99 = t833;
    *(uint64_t*)0x14032bd98 = t834;

    // 0x1400ccd86: mov ecx, r9d
    *(bytes<0>*)<sym> = t817;

    // 0x1400ccd8f: mov ecx, r8d
    *(bytes<0>*)<sym> = t818;

    // 0x1400ccd95: mov ecx, edx
    *(bytes<0>*)<sym> = t835;

    // 0x1400cce50: cmp r8, rdi
    *(bytes<0>*)<sym> = t836;

    // 0x1401b090d: mov eax, eax
    *(bytes<0>*)<sym> = t837;

    // 0x1401b0948: imul r8d, ebx, 0xfed9bbf4
    *(bytes<0>*)<sym> = t838;

    // 0x1401b094f: xor r8d, 0x15c88100
    *(bytes<0>*)<sym> = t839;

    // 0x1401b097b: push r15
    *(uint8_t*)0x7fff001fee17 = t840;
    *(uint8_t*)0x7fff001fee16 = t841;
    *(uint8_t*)0x7fff001fee15 = t842;
    *(uint8_t*)0x7fff001fee14 = t843;
    *(uint8_t*)0x7fff001fee13 = t844;
    *(uint8_t*)0x7fff001fee12 = t845;
    *(uint8_t*)0x7fff001fee11 = t846;
    *(uint64_t*)0x7fff001fee10 = v11758;

    // 0x1401b097d: push r14
    *(uint8_t*)0x7fff001fee0f = t847;
    *(uint8_t*)0x7fff001fee0e = t848;
    *(uint8_t*)0x7fff001fee0d = t849;
    *(uint8_t*)0x7fff001fee0c = t850;
    *(uint8_t*)0x7fff001fee0b = t851;
    *(uint8_t*)0x7fff001fee0a = t852;
    *(uint8_t*)0x7fff001fee09 = t853;
    *(uint64_t*)0x7fff001fee08 = v11755;

    // 0x1401b097f: push rsi
    *(uint8_t*)0x7fff001fee07 = t854;
    *(uint8_t*)0x7fff001fee06 = t855;
    *(uint8_t*)0x7fff001fee05 = t856;
    *(uint8_t*)0x7fff001fee04 = t857;
    *(uint8_t*)0x7fff001fee03 = t858;
    *(uint8_t*)0x7fff001fee02 = t859;
    *(uint8_t*)0x7fff001fee01 = t860;
    *(uint64_t*)0x7fff001fee00 = v11851;

    // 0x1401b0980: push rdi
    *(uint8_t*)0x7fff001fedff = t861;
    *(uint8_t*)0x7fff001fedfe = t862;
    *(uint8_t*)0x7fff001fedfd = t863;
    *(uint8_t*)0x7fff001fedfc = t864;
    *(uint8_t*)0x7fff001fedfb = t865;
    *(uint8_t*)0x7fff001fedfa = t866;
    *(uint8_t*)0x7fff001fedf9 = t867;
    *(uint64_t*)0x7fff001fedf8 = v11848;

    // 0x1401b0981: push rbp
    *(uint8_t*)0x7fff001fedf7 = t726;
    *(uint8_t*)0x7fff001fedf6 = t727;
    *(uint8_t*)0x7fff001fedf5 = t728;
    *(uint8_t*)0x7fff001fedf4 = t729;
    *(uint8_t*)0x7fff001fedf3 = t730;
    *(uint8_t*)0x7fff001fedf2 = t731;
    *(uint8_t*)0x7fff001fedf1 = t732;
    *(uint64_t*)0x7fff001fedf0 = v10471;

    // 0x1401b0982: push rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11845;

    // 0x1401b09ae: test rsi, rsi
    *(bytes<0>*)<sym> = v11935;

    // 0x1401b09dc: cmp rsi, rcx
    *(bytes<0>*)<sym> = t868;

    // 0x1401b09e2: test ebx, ebx
    *(bytes<0>*)<sym> = 0x6646744e;

    // 0x1401b0a96: call r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x1b;
    *(uint8_t*)0x7fff001fedb9 = 0xa;
    *(uint64_t*)0x7fff001fedb8 = 0x1401b0a99;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fedb7 = t869;
    *(uint8_t*)0x7fff001fedb6 = t870;
    *(uint8_t*)0x7fff001fedb5 = t871;
    *(uint8_t*)0x7fff001fedb4 = t872;
    *(uint8_t*)0x7fff001fedb3 = t873;
    *(uint8_t*)0x7fff001fedb2 = t874;
    *(uint8_t*)0x7fff001fedb1 = t875;
    *(uint64_t*)0x7fff001fedb0 = v12057;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fedaf = t876;
    *(uint8_t*)0x7fff001fedae = t877;
    *(uint8_t*)0x7fff001fedad = t878;
    *(uint8_t*)0x7fff001fedac = t879;
    *(uint8_t*)0x7fff001fedab = t880;
    *(uint8_t*)0x7fff001fedaa = t881;
    *(uint8_t*)0x7fff001feda9 = t882;
    *(uint64_t*)0x7fff001feda8 = v11935;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feda7 = t883;
    *(uint8_t*)0x7fff001feda6 = t884;
    *(uint8_t*)0x7fff001feda5 = t885;
    *(uint8_t*)0x7fff001feda4 = t886;
    *(uint8_t*)0x7fff001feda3 = t887;
    *(uint8_t*)0x7fff001feda2 = t888;
    *(uint8_t*)0x7fff001feda1 = t889;
    *(uint64_t*)0x7fff001feda0 = v12050;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x66;
    *(uint8_t*)0x7fff001fed9a = 0x46;
    *(uint8_t*)0x7fff001fed99 = 0x74;
    *(uint64_t*)0x7fff001fed98 = v11937;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x15;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fed67 = t890;
    *(uint8_t*)0x7fff001fed66 = t891;
    *(uint8_t*)0x7fff001fed65 = t892;
    *(uint8_t*)0x7fff001fed64 = t893;
    *(uint8_t*)0x7fff001fed63 = t894;
    *(uint8_t*)0x7fff001fed62 = t895;
    *(uint8_t*)0x7fff001fed61 = t896;
    *(uint64_t*)0x7fff001fed60 = v12221;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12258;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fed57 = t897;
    *(uint8_t*)0x7fff001fed56 = t898;
    *(uint8_t*)0x7fff001fed55 = t899;
    *(uint8_t*)0x7fff001fed54 = t900;
    *(uint8_t*)0x7fff001fed53 = t901;
    *(uint8_t*)0x7fff001fed52 = t902;
    *(uint8_t*)0x7fff001fed51 = t903;
    *(uint64_t*)0x7fff001fed50 = v12271;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t904;
```
