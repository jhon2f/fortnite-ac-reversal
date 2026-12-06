# Devirtualized pseudocode — chain bdll_18039c214

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039c214` |
| seed | `0x82c37e42ca32b2a3` |
| insns_emulated | `4903` |
| expected_insns | `4219` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x58da44c34a10aadc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2605 |
| raw mem_writes | 6405 |
| stmts after lifting | 5264 |
| constant-only writes before fold | 3570 |
| constant-only writes after fold  | 3570 |
| byte-stores coalesced | 277 |
| stmts killed by DCE | 2413 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.41 |

## Final register state (meta.final_regs)

```
   rax = 0xfacaab2f834a723c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x58da44c34a10aade
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2848)
    t2 = zext<?>(v2853)
    t3 = (v2861 >> 0x16)
    t4 = concat(0x0, ((v2892 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2900)
    t6 = (v2909 << 0x16)
    t7 = (v2854 | v2911)
    t8 = (v2925 >> 0x2c)
    t9 = concat(0x0, ((v2946 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2950)
   t11 = zext<?>(v2958)
   t12 = (v2959 << 0x2c)
   t13 = (v2918 & v2974)
   t14 = (v2976 | v2967)
   t15 = (v3009 - v2983)
   t16 = (v3990 - v3556)
   t17 = (v9449 ^ v9445)
   t18 = (v9451 * v9445)
   t19 = (v9462 >> 0x3c)
   t20 = (v9471 >> 0x20)
   t21 = (v9473 >> (zext<64>(extract<7:0>(v9464)) & 0x3f))
   t22 = (v9480 ^ v9458)
   t23 = (v9509 * v9445)
   t24 = (v9522 ^ v9520)
   t25 = (v9524 * v9520)
   t26 = (v9535 >> 0x3c)
   t27 = (v9544 >> 0x20)
   t28 = (v9546 >> (zext<64>(extract<7:0>(v9537)) & 0x3f))
   t29 = (v9553 ^ v9531)
   t30 = (v9560 * v9520)
   t31 = (v9567 ^ v9516)
   t32 = (v9580 ^ v9578)
   t33 = (v9584 * v9578)
   t34 = (v9595 >> 0x3c)
   t35 = (v9604 >> 0x20)
   t36 = (v9606 >> (zext<64>(extract<7:0>(v9597)) & 0x3f))
   t37 = (v9620 ^ v9571)
   t38 = (v9613 ^ v9591)
   t39 = (v9629 * v9578)
   t40 = (v9636 ^ v9516)
   t41 = (v9647 ^ v9640)
   t42 = (v9649 | v9622)
   t43 = (v9665 ^ v9663)
   t44 = (v9667 * v9663)
   t45 = (v9678 >> 0x3c)
   t46 = (v9687 >> 0x20)
   t47 = (v9689 >> (zext<64>(extract<7:0>(v9680)) & 0x3f))
   t48 = (v9696 ^ v9674)
   t49 = (v9703 * v9663)
   t50 = (v9710 ^ v9516)
   t51 = (v9721 ^ v9714)
   t52 = (v9723 | v9656)
   t53 = concat(0x0, ((v9837 == 1) ? 0x1 : 0x0))
   t54 = (v9845 ^ v9843)
   t55 = (v9847 * v9843)
   t56 = (v9858 >> 0x3c)
   t57 = (v9867 >> 0x20)
   t58 = (v9869 >> (zext<64>(extract<7:0>(v9860)) & 0x3f))
   t59 = zext<?>(v9883)
   t60 = (v9876 ^ v9854)
   t61 = (v9904 * v9843)
   t62 = (v9911 ^ v9516)
   t63 = (v9935 - v9933)
   t64 = (v10002 + v9937)
   t65 = (v10157 * v9891)
   t66 = (v10185 + v10159)
   t67 = -(v10195)
   t68 = (v10419 - v10187)
   t69 = (v10421 - v10231)
   t70 = (v10479 + v10429)
   t71 = (v10208 - v10675)
   t72 = (v10876 - v10987)
   t73 = (v10989 - v10231)
   t74 = (v11005 - v10709)
   t75 = (v11021 + v11013)
   t76 = (v10962 - v10987)
   t77 = (v11095 - v10231)
   t78 = (v11124 - v10709)
   t79 = (v11132 - v11051)
   t80 = (v11140 + v11148)
   t81 = (v11172 - v10159)
   t82 = (v11180 - v11111)
   t83 = (v11196 - v10709)
   t84 = (v11204 - v11051)
   t85 = (v11212 - v11158)
   t86 = (v11228 + v11220)
   t87 = (v11242 ^ v11238)
   t88 = (v11244 * v11238)
   t89 = (v11255 >> 0x3c)
   t90 = (v11264 >> 0x20)
   t91 = (v11266 >> (zext<64>(extract<7:0>(v11257)) & 0x3f))
   t92 = (v11282 ^ v11280)
   t93 = (v11284 * v11280)
   t94 = (v11295 >> 0x3c)
   t95 = (v11304 >> 0x20)
   t96 = (v11306 >> (zext<64>(extract<7:0>(v11297)) & 0x3f))
   t97 = (v11273 ^ v11251)
   t98 = (v11320 * v11238)
   t99 = (v11313 ^ v11291)
  t100 = (v11331 * v11280)
  t101 = (v11327 ^ v11338)
  t102 = (v11349 ^ v11342)
  t103 = (v11360 ^ v11358)
  t104 = (v11364 * v11358)
  t105 = (v11375 >> 0x3c)
  t106 = (v11384 >> 0x20)
  t107 = (v11386 >> (zext<64>(extract<7:0>(v11377)) & 0x3f))
  t108 = (v11393 ^ v11371)
  t109 = (v11400 * v11358)
  t110 = (v11407 ^ v11338)
  t111 = (v11418 ^ v11411)
  t112 = (v11429 ^ v11427)
  t113 = (v11431 * v11427)
  t114 = (v11442 >> 0x3c)
  t115 = (v11451 >> 0x20)
  t116 = (v11453 >> (zext<64>(extract<7:0>(v11444)) & 0x3f))
  t117 = (v11420 | v11351)
  t118 = (v11460 ^ v11438)
  t119 = (v11474 * v11427)
  t120 = (v11481 ^ v11338)
  t121 = (v11492 ^ v11485)
  t122 = (v11494 | v11467)
  t123 = concat(0x0, ((v11510 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v11516)
  t125 = (v11539 ^ v11537)
  t126 = (v11541 * v11537)
  t127 = (v11552 >> 0x3c)
  t128 = (v11561 >> 0x20)
  t129 = (v11563 >> (zext<64>(extract<7:0>(v11554)) & 0x3f))
  t130 = (v11570 ^ v11548)
  t131 = (v11577 * v11537)
  t132 = (v11584 ^ v11338)
  t133 = (v11606 - v9757)
  t134 = (v11608 - v11170)
  t135 = (v11616 - v10159)
  t136 = (v11624 - v10231)
  t137 = (v11640 - v10709)
  t138 = (v11648 - v11051)
  t139 = (v11656 - v11158)
  t140 = (v11664 - v11501)
  t141 = (v11680 + v11672)
  t142 = (v11690 + v2792)
  t143 = (v11692 + v10675)
  t144 = (v11700 + v10709)
  t145 = (v11708 + v11051)
  t146 = (v11716 + v11158)
  t147 = (v11724 + v11501)
  t148 = (v11682 * v11524)
  t149 = (v11732 + v11740)
  t150 = (v11960 & v11962)
  t151 = (v11964 + v11964)
  t152 = (v11952 + v11962)
  t153 = (v11979 - v11971)
  t154 = (v11991 >> 0x28)
  t155 = zext<?>(v12011)
  t156 = (v12028 - v12021)
  t157 = (v12030 + v12038)
  t158 = (v12048 | v12050)
  t159 = (v12072 | v12074)
  t160 = (v12076 | v12052)
  t161 = (v12083 | v11797)
  t162 = (v12090 | v11033)
  t163 = (v12097 | v12104)
  t164 = (v12040 * v12113)
  t165 = (v12120 + v12126)
  t166 = (v11981 & v12153)
  t167 = (v11962 >> 0x29)
  t168 = zext<?>(v12191)
  t169 = (v11983 & v12200)
  t170 = zext<?>(v12217)
  t171 = (v12218 << 0x29)
  t172 = (v12226 | v12202)
  t173 = (v12249 - v12233)
  t174 = (v12337 * v12251)
  t175 = (v12361 | v12070)
  t176 = (v12363 | v11790)
  t177 = (v12377 - v12021)
  t178 = (v12379 + v12396)
  t179 = (v12389 * v12398)
  t180 = (v12404 - v12021)
  t181 = (v12406 - v12400)
  t182 = (v12414 + v12396)
  t183 = (v12379 - v12400)
  t184 = (v12438 - v12434)
  t185 = (v12446 + v12396)
  t186 = (v12464 + v12126)
  t187 = (v12422 - v12434)
  t188 = (v12466 + v12434)
  t189 = (v12474 - v12494)
  t190 = (v12462 - v12494)
  t191 = (v12482 + v12494)
  t192 = (v12506 - v12522)
  t193 = (v12514 + v12522)
  t194 = (v12526 * v12344)
  t195 = (v12534 + v12542)
  t196 = -(v12565)
  t197 = (v12579 | v12586)
  t198 = (v12588 | v12430)
  t199 = (v12597 | v12104)
  t200 = (v12611 * v12569)
  t201 = (v12618 + v12565)
  t202 = (v12681 * v12113)
  t203 = (v12689 + v12671)
  t204 = (v12233 - v12738)
  t205 = (v12757 * v12740)
  t206 = (v12764 + v12738)
  t207 = (0x3278d + (v16585 + v16587))
  t208 = (v12346 + v12233)
  t209 = (v16756 | v9884)
  t210 = (v16791 * v16758)
  t211 = (v16799 + v16752)
  t212 = -(v16803)
  t213 = (v16874 - v16870)
  t214 = (v16844 + v16896)
  t215 = (v16860 - v16896)
  t216 = (v16852 + v11932)
  t217 = (v16914 - v16870)
  t218 = (v16934 - v16922)
  t219 = (v16942 + v16950)
  t220 = (v16966 - v16870)
  t221 = (v16990 + v16922)
  t222 = (v16982 - v16922)
  t223 = (v16992 + v17012)
  t224 = (v17000 - v17012)
  t225 = (v16952 - v17012)
  t226 = (v17016 + v17040)
  t227 = (v17052 - v17040)
  t228 = (v17054 * v12052)
  t229 = (v17062 + v17044)
  t230 = (v17122 & 0xffffffffffffff00)
  t231 = (v17131 | v17124)
  t232 = (v17140 * v17133)
  t233 = (v17146 * v17133)
  t234 = (v17276 | v17124)
  t235 = (v17285 * v17278)
  t236 = (v17287 + v17148)
  t237 = (v17148 - v17311)
  t238 = (v17323 + v17315)
  t239 = (v17333 * v17335)
  t240 = (v17315 - v17337)
  t241 = (v17325 - v17337)
  t242 = (v17365 - v17361)
  t243 = (v17383 + v17341)
  t244 = (v17390 - v17361)
  t245 = (v17349 - v17410)
  t246 = (v17412 - v17430)
  t247 = (v17442 + v17434)
  t248 = (v17420 - v17430)
  t249 = (v17458 - v17454)
  t250 = (v17444 - v17454)
  t251 = (v17480 - v17476)
  t252 = (v17488 * v12052)
  t253 = (v17311 + v17142)
  t254 = (v17500 + v17337)
  t255 = (v17508 + v17410)
  t256 = (v17516 + v17430)
  t257 = (v17524 + v17454)
  t258 = (v17532 + v17476)
  t259 = (v17540 + v17496)
  t260 = (v17603 * v17335)
  t261 = (v17611 + v17579)
  t262 = -(v17623)
  t263 = (v17639 - v17615)
  t264 = (v17641 - v17633)
  t265 = (v17657 + v17649)
  t266 = (v17671 + v17615)
  t267 = -(v17673)
  t268 = (v17689 - v17615)
  t269 = (v17691 - v17633)
  t270 = (v17707 - v17685)
  t271 = (v17715 + v17723)
  t272 = (v17733 - v17615)
  t273 = (v17735 - v17633)
  t274 = (v17751 - v17685)
  t275 = (v17765 - v17761)
  t276 = (v17781 + v17773)
  t277 = (v17615 + v17583)
  t278 = (v17791 + v17671)
  t279 = (v17799 + v17685)
  t280 = (v17807 + v17761)
  t281 = (v17823 + v17815)
  t282 = (v17783 * v17833)
  t283 = (v17825 + v17835)
  t284 = (v17858 + v9915)
  t285 = (v17860 * v9884)
  t286 = (v17886 + v17868)
  t287 = (v17925 * v17335)
  t288 = (v17919 - v17933)
  t289 = (v17937 - v17945)
  t290 = (v17957 + v17949)
  t291 = (v17971 - v17979)
  t292 = (v17983 + v17991)
  t293 = (v17983 - v17995)
  t294 = (v17999 - v18009)
  t295 = (v17991 + v18013)
  t296 = (v18013 - v18029)
  t297 = (v18039 + v18033)
  t298 = (v18047 * v17833)
  t299 = (v18059 + v17933)
  t300 = (v18067 + v17945)
  t301 = (v18083 + v17979)
  t302 = (v18091 + v17995)
  t303 = (v18099 + v18009)
  t304 = (v18107 + v18029)
  t305 = (v18115 + v18055)
  t306 = (v18131 + v18123)
  t307 = (v18133 + v16589)
  t308 = (v18325 * v18323)
  t309 = (v18331 >> 0x20)
  t310 = (v18340 >> 0x3c)
  t311 = (v18333 >> (zext<64>(extract<7:0>(v18342)) & 0x3f))
  t312 = (v18349 ^ v18327)
  t313 = (v18358 * v18323)
  t314 = (v18365 ^ v18321)
  t315 = (v18376 * v18369)
  t316 = -(v18378)
  t317 = (v18394 * v18369)
  t318 = -(v18396)
  t319 = (v18412 * v18369)
  t320 = -(v18414)
  t321 = (v18430 * v18369)
  t322 = (v18436 ^ v18321)
  t323 = (v18438 ^ v18432)
  t324 = (v18452 * v18369)
  t325 = (v18458 - v18454)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2050)
  t334 = extract<55:48>(v2050)
  t335 = extract<47:40>(v2050)
  t336 = extract<39:32>(v2050)
  t337 = extract<31:24>(v2050)
  t338 = extract<23:16>(v2050)
  t339 = extract<15:8>(v2050)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2048)
  t348 = extract<55:48>(v2048)
  t349 = extract<47:40>(v2048)
  t350 = extract<39:32>(v2048)
  t351 = extract<31:24>(v2048)
  t352 = extract<23:16>(v2048)
  t353 = extract<15:8>(v2048)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2054)
  t369 = extract<55:48>(v2054)
  t370 = extract<47:40>(v2054)
  t371 = extract<39:32>(v2054)
  t372 = extract<31:24>(v2054)
  t373 = extract<23:16>(v2054)
  t374 = extract<15:8>(v2054)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2247)
  t383 = extract<55:48>(v2247)
  t384 = extract<47:40>(v2247)
  t385 = extract<39:32>(v2247)
  t386 = extract<31:24>(v2247)
  t387 = extract<23:16>(v2247)
  t388 = extract<15:8>(v2247)
  t389 = extract<63:56>(v2058)
  t390 = extract<55:48>(v2058)
  t391 = extract<47:40>(v2058)
  t392 = extract<39:32>(v2058)
  t393 = extract<31:24>(v2058)
  t394 = extract<23:16>(v2058)
  t395 = extract<15:8>(v2058)
  t396 = extract<63:56>(v2053)
  t397 = extract<55:48>(v2053)
  t398 = extract<47:40>(v2053)
  t399 = extract<39:32>(v2053)
  t400 = extract<31:24>(v2053)
  t401 = extract<23:16>(v2053)
  t402 = extract<15:8>(v2053)
  t403 = extract<63:56>(v2057)
  t404 = extract<55:48>(v2057)
  t405 = extract<47:40>(v2057)
  t406 = extract<39:32>(v2057)
  t407 = extract<31:24>(v2057)
  t408 = extract<23:16>(v2057)
  t409 = extract<15:8>(v2057)
  t410 = extract<63:56>(v2805)
  t411 = extract<55:48>(v2805)
  t412 = extract<47:40>(v2805)
  t413 = extract<39:32>(v2805)
  t414 = extract<31:24>(v2805)
  t415 = extract<23:16>(v2805)
  t416 = extract<15:8>(v2805)
  t417 = extract<63:56>(v2818)
  t418 = extract<55:48>(v2818)
  t419 = extract<47:40>(v2818)
  t420 = extract<39:32>(v2818)
  t421 = extract<31:24>(v2818)
  t422 = extract<23:16>(v2818)
  t423 = extract<15:8>(v2818)
  t424 = extract<31:0>((0x8 + v2844))
  t425 = (v2848 & 0x3fffff)
  t426 = extract<63:56>(v2844)
  t427 = extract<55:48>(v2844)
  t428 = extract<47:40>(v2844)
  t429 = extract<39:32>(v2844)
  t430 = extract<31:24>(v2844)
  t431 = extract<23:16>(v2844)
  t432 = extract<15:8>(v2844)
  t433 = (v2853 - 0x8)
  t434 = (extract<31:0>(v2876) + extract<31:0>(v2898))
  t435 = (v2900 & 0x3fffff)
  t436 = (extract<31:0>(v2948) & extract<31:0>(v2898))
  t437 = (v2950 + extract<31:0>(v2927))
  t438 = extract<63:56>(v3023)
  t439 = extract<55:48>(v3023)
  t440 = extract<47:40>(v3023)
  t441 = extract<39:32>(v3023)
  t442 = extract<31:24>(v3023)
  t443 = extract<23:16>(v3023)
  t444 = extract<15:8>(v3023)
  t445 = extract<63:56>(v3036)
  t446 = extract<55:48>(v3036)
  t447 = extract<47:40>(v3036)
  t448 = extract<39:32>(v3036)
  t449 = extract<31:24>(v3036)
  t450 = extract<23:16>(v3036)
  t451 = extract<15:8>(v3036)
  t452 = extract<63:56>(v3049)
  t453 = extract<55:48>(v3049)
  t454 = extract<47:40>(v3049)
  t455 = extract<39:32>(v3049)
  t456 = extract<31:24>(v3049)
  t457 = extract<23:16>(v3049)
  t458 = extract<15:8>(v3049)
  t459 = extract<63:56>(v3088)
  t460 = extract<55:48>(v3088)
  t461 = extract<47:40>(v3088)
  t462 = extract<39:32>(v3088)
  t463 = extract<31:24>(v3088)
  t464 = extract<23:16>(v3088)
  t465 = extract<15:8>(v3088)
  t466 = extract<63:56>(v3114)
  t467 = extract<55:48>(v3114)
  t468 = extract<47:40>(v3114)
  t469 = extract<39:32>(v3114)
  t470 = extract<31:24>(v3114)
  t471 = extract<23:16>(v3114)
  t472 = extract<15:8>(v3114)
  t473 = (extract<31:0>(v9841) & 0x1)
  t474 = extract<63:56>(v9884)
  t475 = extract<55:48>(v9884)
  t476 = extract<47:40>(v9884)
  t477 = extract<39:32>(v9884)
  t478 = extract<31:24>(v9883)
  t479 = extract<23:16>(v9883)
  t480 = extract<15:8>(v9883)
  t481 = extract<63:56>(v9915)
  t482 = extract<55:48>(v9915)
  t483 = extract<47:40>(v9915)
  t484 = extract<39:32>(v9915)
  t485 = extract<31:24>(v9915)
  t486 = extract<23:16>(v9915)
  t487 = extract<15:8>(v9915)
  t488 = extract<63:56>(v10159)
  t489 = extract<55:48>(v10159)
  t490 = extract<47:40>(v10159)
  t491 = extract<39:32>(v10159)
  t492 = extract<31:24>(v10159)
  t493 = extract<23:16>(v10159)
  t494 = extract<15:8>(v10159)
  t495 = extract<63:56>(v10187)
  t496 = extract<55:48>(v10187)
  t497 = extract<47:40>(v10187)
  t498 = extract<39:32>(v10187)
  t499 = extract<31:24>(v10187)
  t500 = extract<23:16>(v10187)
  t501 = extract<15:8>(v10187)
  t502 = extract<63:56>(v10675)
  t503 = extract<55:48>(v10675)
  t504 = extract<47:40>(v10675)
  t505 = extract<39:32>(v10675)
  t506 = extract<31:24>(v10675)
  t507 = extract<23:16>(v10675)
  t508 = extract<15:8>(v10675)
  t509 = extract<63:56>(v10231)
  t510 = extract<55:48>(v10231)
  t511 = extract<47:40>(v10231)
  t512 = extract<39:32>(v10231)
  t513 = extract<31:24>(v10231)
  t514 = extract<23:16>(v10231)
  t515 = extract<15:8>(v10231)
  t516 = (extract<31:0>(v11514) & 0x1)
  t517 = extract<63:56>(v11517)
  t518 = extract<55:48>(v11517)
  t519 = extract<47:40>(v11517)
  t520 = extract<39:32>(v11517)
  t521 = extract<31:24>(v11516)
  t522 = extract<23:16>(v11516)
  t523 = extract<15:8>(v11516)
  t524 = extract<63:56>(v11588)
  t525 = extract<55:48>(v11588)
  t526 = extract<47:40>(v11588)
  t527 = extract<39:32>(v11588)
  t528 = extract<31:24>(v11588)
  t529 = extract<23:16>(v11588)
  t530 = extract<15:8>(v11588)
  t531 = extract<63:56>(v11744)
  t532 = extract<55:48>(v11744)
  t533 = extract<47:40>(v11744)
  t534 = extract<39:32>(v11744)
  t535 = extract<31:24>(v11744)
  t536 = extract<23:16>(v11744)
  t537 = extract<15:8>(v11744)
  t538 = (extract<31:0>(v11993) & 0xb93788)
  t539 = extract<63:56>(v12052)
  t540 = extract<55:48>(v12052)
  t541 = extract<47:40>(v12052)
  t542 = extract<39:32>(v12052)
  t543 = extract<31:24>(v12052)
  t544 = extract<23:16>(v12052)
  t545 = extract<15:8>(v12052)
  t546 = extract<63:56>(v12134)
  t547 = extract<55:48>(v12134)
  t548 = extract<47:40>(v12134)
  t549 = extract<39:32>(v12134)
  t550 = extract<31:24>(v12134)
  t551 = extract<23:16>(v12134)
  t552 = extract<15:8>(v12134)
  t553 = (v12162 - v12155)
  t554 = ((0x5c9bc4 + extract<31:0>(v12169)) + zext<?>(v12185))
  t555 = (v12162 - v12202)
  t556 = (v12191 - (v12011 + zext<?>(v12211)))
  t557 = extract<63:56>(v12346)
  t558 = extract<55:48>(v12346)
  t559 = extract<47:40>(v12346)
  t560 = extract<39:32>(v12346)
  t561 = extract<31:24>(v12346)
  t562 = extract<23:16>(v12346)
  t563 = extract<15:8>(v12346)
  t564 = extract<63:56>(v12546)
  t565 = extract<55:48>(v12546)
  t566 = extract<47:40>(v12546)
  t567 = extract<39:32>(v12546)
  t568 = extract<31:24>(v12546)
  t569 = extract<23:16>(v12546)
  t570 = extract<15:8>(v12546)
  t571 = extract<63:56>(v12622)
  t572 = extract<55:48>(v12622)
  t573 = extract<47:40>(v12622)
  t574 = extract<39:32>(v12622)
  t575 = extract<31:24>(v12622)
  t576 = extract<23:16>(v12622)
  t577 = extract<15:8>(v12622)
  t578 = extract<63:56>(v12693)
  t579 = extract<55:48>(v12693)
  t580 = extract<47:40>(v12693)
  t581 = extract<39:32>(v12693)
  t582 = extract<31:24>(v12693)
  t583 = extract<23:16>(v12693)
  t584 = extract<15:8>(v12693)
  t585 = extract<63:56>((v12346 + v12233))
  t586 = extract<55:48>((v12346 + v12233))
  t587 = extract<47:40>((v12346 + v12233))
  t588 = extract<39:32>((v12346 + v12233))
  t589 = extract<31:24>((v12346 + v12233))
  t590 = extract<23:16>((v12346 + v12233))
  t591 = extract<15:8>((v12346 + v12233))
  t592 = extract<63:56>(v12768)
  t593 = extract<55:48>(v12768)
  t594 = extract<47:40>(v12768)
  t595 = extract<39:32>(v12768)
  t596 = extract<31:24>(v12768)
  t597 = extract<23:16>(v12768)
  t598 = extract<15:8>(v12768)
  t599 = extract<63:56>(v16589)
  t600 = extract<55:48>(v16589)
  t601 = extract<47:40>(v16589)
  t602 = extract<39:32>(v16589)
  t603 = extract<31:24>(v16589)
  t604 = extract<23:16>(v16589)
  t605 = extract<15:8>(v16589)
  t606 = extract<63:56>(v16615)
  t607 = extract<55:48>(v16615)
  t608 = extract<47:40>(v16615)
  t609 = extract<39:32>(v16615)
  t610 = extract<31:24>(v16615)
  t611 = extract<23:16>(v16615)
  t612 = extract<15:8>(v16615)
  t613 = extract<63:56>(v16628)
  t614 = extract<55:48>(v16628)
  t615 = extract<47:40>(v16628)
  t616 = extract<39:32>(v16628)
  t617 = extract<31:24>(v16628)
  t618 = extract<23:16>(v16628)
  t619 = extract<15:8>(v16628)
  t620 = extract<63:56>(v16641)
  t621 = extract<55:48>(v16641)
  t622 = extract<47:40>(v16641)
  t623 = extract<39:32>(v16641)
  t624 = extract<31:24>(v16641)
  t625 = extract<23:16>(v16641)
  t626 = extract<15:8>(v16641)
  t627 = extract<63:56>(v16654)
  t628 = extract<55:48>(v16654)
  t629 = extract<47:40>(v16654)
  t630 = extract<39:32>(v16654)
  t631 = extract<31:24>(v16654)
  t632 = extract<23:16>(v16654)
  t633 = extract<15:8>(v16654)
  t634 = extract<63:56>(v16667)
  t635 = extract<55:48>(v16667)
  t636 = extract<47:40>(v16667)
  t637 = extract<39:32>(v16667)
  t638 = extract<31:24>(v16667)
  t639 = extract<23:16>(v16667)
  t640 = extract<15:8>(v16667)
  t641 = extract<63:56>(v16688)
  t642 = extract<55:48>(v16688)
  t643 = extract<47:40>(v16688)
  t644 = extract<39:32>(v16688)
  t645 = extract<31:24>(v16688)
  t646 = extract<23:16>(v16688)
  t647 = extract<15:8>(v16688)
  t648 = extract<63:56>(v16758)
  t649 = extract<55:48>(v16758)
  t650 = extract<47:40>(v16758)
  t651 = extract<39:32>(v16758)
  t652 = extract<31:24>(v16758)
  t653 = extract<23:16>(v16758)
  t654 = extract<15:8>(v16758)
  t655 = extract<63:56>(v17066)
  t656 = extract<55:48>(v17066)
  t657 = extract<47:40>(v17066)
  t658 = extract<39:32>(v17066)
  t659 = extract<31:24>(v17066)
  t660 = extract<23:16>(v17066)
  t661 = extract<15:8>(v17066)
  t662 = extract<63:56>(v17548)
  t663 = extract<55:48>(v17548)
  t664 = extract<47:40>(v17548)
  t665 = extract<39:32>(v17548)
  t666 = extract<31:24>(v17548)
  t667 = extract<23:16>(v17548)
  t668 = extract<15:8>(v17548)
  t669 = extract<63:56>(v17839)
  t670 = extract<55:48>(v17839)
  t671 = extract<47:40>(v17839)
  t672 = extract<39:32>(v17839)
  t673 = extract<31:24>(v17839)
  t674 = extract<23:16>(v17839)
  t675 = extract<15:8>(v17839)
  t676 = extract<63:56>(v17894)
  t677 = extract<55:48>(v17894)
  t678 = extract<47:40>(v17894)
  t679 = extract<39:32>(v17894)
  t680 = extract<31:24>(v17894)
  t681 = extract<23:16>(v17894)
  t682 = extract<15:8>(v17894)
  t683 = extract<63:56>(v18197)
  t684 = extract<55:48>(v18197)
  t685 = extract<47:40>(v18197)
  t686 = extract<39:32>(v18197)
  t687 = extract<31:24>(v18197)
  t688 = extract<23:16>(v18197)
  t689 = extract<15:8>(v18197)
  t690 = extract<63:56>(v18201)
  t691 = extract<55:48>(v18201)
  t692 = extract<47:40>(v18201)
  t693 = extract<39:32>(v18201)
  t694 = extract<31:24>(v18201)
  t695 = extract<23:16>(v18201)
  t696 = extract<15:8>(v18201)
  t697 = extract<63:56>(v18217)
  t698 = extract<55:48>(v18217)
  t699 = extract<47:40>(v18217)
  t700 = extract<39:32>(v18217)
  t701 = extract<31:24>(v18217)
  t702 = extract<23:16>(v18217)
  t703 = extract<15:8>(v18217)
  t704 = extract<63:56>(v18175)
  t705 = extract<55:48>(v18175)
  t706 = extract<47:40>(v18175)
  t707 = extract<39:32>(v18175)
  t708 = extract<31:24>(v18175)
  t709 = extract<23:16>(v18175)
  t710 = extract<15:8>(v18175)
  t711 = extract<63:56>(v18209)
  t712 = extract<55:48>(v18209)
  t713 = extract<47:40>(v18209)
  t714 = extract<39:32>(v18209)
  t715 = extract<31:24>(v18209)
  t716 = extract<23:16>(v18209)
  t717 = extract<15:8>(v18209)
  t718 = extract<7:0>(v18454)
  t719 = (0x2 * extract<7:0>(v18454))
  t720 = (0x3 * extract<7:0>(v18454))
  t721 = (0x4 * extract<7:0>(v18454))
  t722 = (0x5 * extract<7:0>(v18454))
  t723 = (0x6 * extract<7:0>(v18454))
  t724 = (0x7 * extract<7:0>(v18454))
  t725 = (0x8 * extract<7:0>(v18454))
  t726 = (0x9 * extract<7:0>(v18454))
  t727 = (0xa * extract<7:0>(v18454))
  t728 = (0xb * extract<7:0>(v18454))
  t729 = (0xc * extract<7:0>(v18454))
  t730 = (0xd * extract<7:0>(v18454))
  t731 = (0xe * extract<7:0>(v18454))
  t732 = (0xf * extract<7:0>(v18454))
  t733 = (0x10 * extract<7:0>(v18454))
  t734 = (0x11 * extract<7:0>(v18454))
  t735 = (0x12 * extract<7:0>(v18454))
  t736 = (0x13 * extract<7:0>(v18454))
  t737 = (0x14 * extract<7:0>(v18454))
  t738 = (0x15 * extract<7:0>(v18454))
  t739 = (0x16 * extract<7:0>(v18454))
  t740 = (0x17 * extract<7:0>(v18454))
  t741 = (0x18 * extract<7:0>(v18454))
  t742 = (0x19 * extract<7:0>(v18454))
  t743 = (0x1a * extract<7:0>(v18454))
  t744 = (0x1b * extract<7:0>(v18454))
  t745 = (0x1c * extract<7:0>(v18454))
  t746 = (0x1d * extract<7:0>(v18454))
  t747 = (0x1e * extract<7:0>(v18454))
  t748 = (0x1f * extract<7:0>(v18454))
  t749 = (0x20 * extract<7:0>(v18454))
  t750 = (0x21 * extract<7:0>(v18454))
  t751 = (0x22 * extract<7:0>(v18454))
  t752 = (0x23 * extract<7:0>(v18454))
  t753 = (0x24 * extract<7:0>(v18454))
  t754 = (0x25 * extract<7:0>(v18454))
  t755 = (0x26 * extract<7:0>(v18454))
  t756 = (0x27 * extract<7:0>(v18454))
  t757 = (0x28 * extract<7:0>(v18454))
  t758 = (0x29 * extract<7:0>(v18454))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181038362: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180bd4f98: mov rbp, rsp
    rbp = v2770;

    // 0x180bd4fa2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180bd4fad: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180bd4fb9: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180bd4fc5: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180bd4fd1: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180bd4fd9: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180bd4fe1: lea ecx, [rdx + 8]
    rcx = t1;

    // 0x180bd4fe9: and ecx, eax
    rcx = t2;

    // 0x180bd4feb: mov rax, rdx
    rax = v2844;

    // 0x180bd4fee: mov rdi, rdx
    rdi = v2844;

    // 0x180bd4ff8: shr rax, 0x16
    rax = t3;

    // 0x180bd5001: setb dl
    rdx = t4;

    // 0x180bd5004: add eax, edx
    rax = t5;

    // 0x180bd5006: mov rsi, rax
    rsi = v2901;

    // 0x180bd5009: shl rsi, 0x16
    rsi = t6;

    // 0x180bd500d: or rcx, rsi
    rcx = t7;

    // 0x180bd5010: mov rsi, rdi
    rsi = v2863;

    // 0x180bd5013: shr rsi, 0x2c
    rsi = t8;

    // 0x180bd501e: sete dil
    rdi = t9;

    // 0x180bd5022: and edi, edx
    rdi = t10;

    // 0x180bd5024: add edi, esi
    rdi = t11;

    // 0x180bd5026: shl rdi, 0x2c
    rdi = t12;

    // 0x180bd5034: and rcx, rax
    rcx = t13;

    // 0x180bd5037: or rcx, rdi
    rcx = t14;

    // 0x180bd5055: sub rsi, rcx
    rsi = t15;

    // 0x180bd5058: imul rsi, r15
    rsi = v3011;

    // 0x180bd505c: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180bd5068: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180bd5077: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180bd5083: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180bd509b: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180bd50aa: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180bd50b9: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180bd50f8: mov rdi, r8
    rdi = v3127;

    // 0x180bd50fb: mov rbx, r8
    rbx = v3127;

    // 0x180bd50fe: xor rdi, rsi
    rdi = v3159;

    // 0x180bd5105: mov rcx, rdi
    rcx = v3172;

    // 0x180bd510c: mov r14, rdi
    r14 = v3172;

    // 0x180bd5120: mov r9, rbx
    r9 = v3163;

    // 0x180bd5123: xor r9, r8
    r9 = v3201;

    // 0x180bd512a: mov rcx, r9
    rcx = v3212;

    // 0x180bd5131: mov r10, r9
    r10 = v3212;

    // 0x180bd5142: mov rcx, r14
    rcx = v3248;

    // 0x180bd5159: mov r13, rcx
    r13 = v3252;

    // 0x180bd5183: mov r8, rbx
    r8 = v3163;

    // 0x180bd5186: xor r8, rsi
    r8 = v3313;

    // 0x180bd518d: mov rcx, r8
    rcx = v3335;

    // 0x180bd5194: mov r9, r8
    r9 = v3335;

    // 0x180bd51cb: or rcx, rdi
    rcx = v3293;

    // 0x180bd51dc: mov r8, rbx
    r8 = v3163;

    // 0x180bd51df: xor r8, rdi
    r8 = v3438;

    // 0x180bd51e6: mov rcx, r8
    rcx = v3449;

    // 0x180bd51ed: mov r9, r8
    r9 = v3449;

    // 0x180bd51f4: shr r9, cl
    r9 = v3464;

    // 0x180bd522e: imul rcx, rdi
    rcx = v3548;

    // 0x180bd5232: mov rax, rdi
    rax = v3530;

    // 0x180bd523c: mov rdi, r9
    rdi = v3556;

    // 0x180bd5242: mov rsi, rdi
    rsi = v3560;

    // 0x180bd5245: mov r8, rdi
    r8 = v3560;

    // 0x180bd524e: imul rsi, r15
    rsi = v3572;

    // 0x180bd5282: imul rsi, rax
    rsi = v3633;

    // 0x180bd5286: mov rcx, r8
    rcx = v3570;

    // 0x180bd528f: imul rcx, r15
    rcx = v3647;

    // 0x180bd52c2: imul rsi, rax
    rsi = v3710;

    // 0x180bd52c6: mov rcx, r8
    rcx = v3570;

    // 0x180bd52cf: imul rcx, r15
    rcx = v3724;

    // 0x180bd52fa: imul rsi, rax
    rsi = v3776;

    // 0x180bd52fe: mov rcx, r8
    rcx = v3570;

    // 0x180bd5307: imul rcx, r15
    rcx = v3790;

    // 0x180bd5332: mov rdx, rax
    rdx = v3554;

    // 0x180bd533c: imul rsi, rax
    rsi = v3842;

    // 0x180bd5344: mov rcx, r8
    rcx = v3570;

    // 0x180bd534d: imul rcx, r15
    rcx = v3880;

    // 0x180bd537c: imul rsi, rdx
    rsi = v3943;

    // 0x180bd5380: mov rcx, r8
    rcx = v3570;

    // 0x180bd5389: imul rcx, r15
    rcx = v3957;

    // 0x180bd5397: mov rax, qword ptr [rbp - 8]
    rax = v3049;

    // 0x180bd539b: sub rax, r9
    rax = t16;

    // 0x180bd53c9: mov r13, rsi
    r13 = v4042;

    // 0x180bd53d9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3062;

    // 0x180bd5400: mov r11, rcx
    r11 = v4077;

    // 0x180bd5403: mov rbx, rcx
    rbx = v4077;

    // 0x180bd5406: xor r11, r10
    r11 = v4079;

    // 0x180bd540d: mov rcx, r11
    rcx = v4092;

    // 0x180bd5414: mov r8, r11
    r8 = v4092;

    // 0x180bd543c: mov r10, rbx
    r10 = v4083;

    // 0x180bd543f: xor r10, r9
    r10 = v4142;

    // 0x180bd5446: mov rcx, r10
    rcx = v4153;

    // 0x180bd544d: mov r11, r10
    r11 = v4153;

    // 0x180bd5454: shr r11, cl
    r11 = v4168;

    // 0x180bd5461: mov r14, r11
    r14 = v4189;

    // 0x180bd546e: mov r10, rbx
    r10 = v4083;

    // 0x180bd5471: mov r15, rbx
    r15 = v4083;

    // 0x180bd547b: xor r10, r9
    r10 = v4202;

    // 0x180bd5482: mov rcx, r10
    rcx = v4226;

    // 0x180bd5489: mov r11, r10
    r11 = v4226;

    // 0x180bd54a0: mov r8, rcx
    r8 = v4257;

    // 0x180bd54d3: mov r11, rax
    r11 = v3992;

    // 0x180bd54d6: imul r11, r13
    r11 = v4337;

    // 0x180bd54dc: or rcx, r8
    rcx = v4264;

    // 0x180bd54ec: mov r9, r15
    r9 = v4206;

    // 0x180bd54ef: xor r9, r8
    r9 = v4359;

    // 0x180bd54f6: mov rcx, r9
    rcx = v4370;

    // 0x180bd54fd: mov r10, r9
    r10 = v4370;

    // 0x180bd5550: imul rdi, rcx
    rdi = v4123;

    // 0x180bd555b: imul rsi, r13
    rsi = v4491;

    // 0x180bd5588: imul rcx, qword ptr [rbp - 0x88]
    rcx = v4528;

    // 0x180bd5590: mov rax, qword ptr [rbp - 0x58]
    rax = v3570;

    // 0x180bd5597: mov rsi, r8
    rsi = v4499;

    // 0x180bd55a3: imul rax, qword ptr [rbp - 0x30]
    rax = v4542;

    // 0x180bd55b2: sub rdi, r8
    rdi = v4516;

    // 0x180bd55b5: mov rdx, r8
    rdx = v4499;

    // 0x180bd55bc: mov r14, rbx
    r14 = v4505;

    // 0x180bd55c3: mov r9, rbx
    r9 = v4505;

    // 0x180bd55d6: mov rcx, r8
    rcx = v4499;

    // 0x180bd55e0: mov r10, r8
    r10 = v4499;

    // 0x180bd55e3: mov r15, r8
    r15 = v4499;

    // 0x180bd55e6: sub r10, rbx
    r10 = v4672;

    // 0x180bd55e9: mov rax, r10
    rax = v4676;

    // 0x180bd5621: mov r9, r15
    r9 = v4674;

    // 0x180bd562a: sub rbx, r15
    rbx = v4505;

    // 0x180bd564a: or r8, rax
    r8 = v4686;

    // 0x180bd5650: mov rax, rdx
    rax = v4617;

    // 0x180bd566d: mov r15, r8
    r15 = v4875;

    // 0x180bd5670: xor r15, r14
    r15 = v4919;

    // 0x180bd5677: mov rcx, r15
    rcx = v4930;

    // 0x180bd567e: mov r10, r15
    r10 = v4930;

    // 0x180bd56a2: mov r15, r8
    r15 = v4875;

    // 0x180bd56a5: xor r15, r11
    r15 = v4986;

    // 0x180bd56ac: mov rcx, r15
    rcx = v4997;

    // 0x180bd56b3: mov r14, r15
    r14 = v4997;

    // 0x180bd56d8: mov r12, r8
    r12 = v4875;

    // 0x180bd56db: xor r12, r15
    r12 = v5044;

    // 0x180bd56e2: mov rcx, r12
    rcx = v5066;

    // 0x180bd56e9: mov r11, r12
    r11 = v5066;

    // 0x180bd5714: xor r8, r14
    r8 = v5122;

    // 0x180bd571b: mov rcx, r8
    rcx = v5131;

    // 0x180bd5722: mov r15, r8
    r15 = v5131;

    // 0x180bd576b: or r14, qword ptr [rbp - 0x100]
    r14 = v5235;

    // 0x180bd5772: imul rdi, r14
    rdi = v4607;

    // 0x180bd5779: mov r12, qword ptr [rbp - 0x10]
    r12 = v4044;

    // 0x180bd577d: imul rdi, r12
    rdi = v5259;

    // 0x180bd5781: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4580;

    // 0x180bd5793: mov r13, qword ptr [rbp - 0x80]
    r13 = v2846;

    // 0x180bd57b1: imul rbx, qword ptr [rbp - 0x88]
    rbx = v5300;

    // 0x180bd57b9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3570;

    // 0x180bd57ca: imul rcx, qword ptr [rbp - 0x30]
    rcx = v5314;

    // 0x180bd57cf: mov r15, rcx
    r15 = v5341;

    // 0x180bd57d9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4674;

    // 0x180bd57f2: mov r11, rax
    r11 = v4890;

    // 0x180bd5807: mov rsi, r8
    rsi = v5275;

    // 0x180bd580a: xor rsi, rax
    rsi = v5396;

    // 0x180bd5811: mov rcx, rsi
    rcx = v5407;

    // 0x180bd5818: mov rdi, rsi
    rdi = v5407;

    // 0x180bd5822: or r11, rdx
    r11 = v5364;

    // 0x180bd5836: mov rdx, r8
    rdx = v5275;

    // 0x180bd5839: xor rdx, rax
    rdx = v5454;

    // 0x180bd5840: mov rcx, rdx
    rcx = v5465;

    // 0x180bd5847: mov rsi, rdx
    rsi = v5465;

    // 0x180bd5858: mov rdx, r10
    rdx = v5288;

    // 0x180bd587d: mov r10, r8
    r10 = v5275;

    // 0x180bd5884: xor r8, rdi
    r8 = v5541;

    // 0x180bd588b: mov rcx, r8
    rcx = v5563;

    // 0x180bd5892: mov r9, r8
    r9 = v5563;

    // 0x180bd58c3: mov r9, r10
    r9 = v5543;

    // 0x180bd58c6: xor r9, r8
    r9 = v5629;

    // 0x180bd58cd: mov rcx, r9
    rcx = v5640;

    // 0x180bd58d4: mov r10, r9
    r10 = v5640;

    // 0x180bd58fb: or rsi, rdi
    rsi = v5704;

    // 0x180bd5904: imul rax, rdx
    rax = v5507;

    // 0x180bd5911: mov r9, r11
    r9 = v5747;

    // 0x180bd5921: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3267;

    // 0x180bd5980: mov r15, r13
    r15 = v5279;

    // 0x180bd5993: mov rdi, rcx
    rdi = v5864;

    // 0x180bd5996: mov rax, qword ptr [rbp - 0xa8]
    rax = v3810;

    // 0x180bd599f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3744;

    // 0x180bd59b0: mov r11, rcx
    r11 = v5878;

    // 0x180bd59b3: mov r13, rax
    r13 = v5874;

    // 0x180bd59bf: imul r9, r12
    r9 = v5755;

    // 0x180bd59ca: mov rax, qword ptr [rbp - 0x88]
    rax = v3554;

    // 0x180bd59d1: mov r9, rdx
    r9 = v5778;

    // 0x180bd59d4: imul r9, rax
    r9 = v5939;

    // 0x180bd59d8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3570;

    // 0x180bd59dc: mov rbx, rcx
    rbx = v5945;

    // 0x180bd59fa: mov r14, qword ptr [rbp - 0x30]
    r14 = v3007;

    // 0x180bd59fe: imul rbx, r14
    rbx = v5949;

    // 0x180bd5a09: imul r8, rax
    r8 = v5835;

    // 0x180bd5a0d: mov r9, rcx
    r9 = v5945;

    // 0x180bd5a1d: imul r9, r14
    r9 = v6012;

    // 0x180bd5a3d: imul rdi, rax
    rdi = v5872;

    // 0x180bd5a41: mov rax, rcx
    rax = v5945;

    // 0x180bd5a51: imul rax, r14
    rax = v6084;

    // 0x180bd5aaa: mov r8, qword ptr [rbp - 8]
    r8 = v5880;

    // 0x180bd5b35: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3744;

    // 0x180bd5b41: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3810;

    // 0x180bd5b4c: mov rdi, qword ptr [rbp - 8]
    rdi = v5880;

    // 0x180bd5b9a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2846;

    // 0x180bd5c1b: mov rcx, rdi
    rcx = v6622;

    // 0x180bd5c32: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3075;

    // 0x180bd5c4f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3911;

    // 0x180bd5c5d: mov r8, rdi
    r8 = v6867;

    // 0x180bd5c60: mov r14, rcx
    r14 = v6871;

    // 0x180bd5c69: imul rsi, qword ptr [rbp - 0x88]
    rsi = v6826;

    // 0x180bd5c71: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3570;

    // 0x180bd5c89: imul rdi, qword ptr [rbp - 0x30]
    rdi = v6912;

    // 0x180bd5d82: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3911;

    // 0x180bd5d8d: mov r10, qword ptr [rbp - 0x90]
    r10 = v6884;

    // 0x180bd5d9b: mov r9, qword ptr [rbp - 0x80]
    r9 = v2846;

    // 0x180bd5ddb: mov rdi, r9
    rdi = v7335;

    // 0x180bd5e2c: mov rdx, rdi
    rdx = v7437;

    // 0x180bd5e82: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5275;

    // 0x180bd5e89: mov rax, qword ptr [rbp - 0xd8]
    rax = v3977;

    // 0x180bd5e9c: mov r8, rcx
    r8 = v7694;

    // 0x180bd5e9f: mov r14, rax
    r14 = v7698;

    // 0x180bd5eaa: imul rsi, qword ptr [rbp - 0x88]
    rsi = v7686;

    // 0x180bd5eb2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3570;

    // 0x180bd5eca: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7744;

    // 0x180bd5ed9: mov rax, r8
    rax = v7716;

    // 0x180bd5f9d: mov rax, qword ptr [rbp - 0xd8]
    rax = v3977;

    // 0x180bd5fa7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5275;

    // 0x180bd5fc2: mov r10, qword ptr [rbp - 0x80]
    r10 = v2846;

    // 0x180bd6023: mov r15, qword ptr [rbp - 0x130]
    r15 = v8182;

    // 0x180bd6049: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5322;

    // 0x180bd6050: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5341;

    // 0x180bd605b: mov r9, qword ptr [rbp - 0x180]
    r9 = v5922;

    // 0x180bd60ba: mov rax, qword ptr [rbp - 0xa0]
    rax = v3140;

    // 0x180bd60d0: mov rsi, r9
    rsi = v8383;

    // 0x180bd60db: mov r11, r9
    r11 = v8383;

    // 0x180bd60e2: mov r9, rax
    r9 = v8540;

    // 0x180bd60e7: mov r10, rcx
    r10 = v8548;

    // 0x180bd60f2: imul rdi, qword ptr [rbp - 0x88]
    rdi = v8515;

    // 0x180bd60fa: mov r8, qword ptr [rbp - 0x58]
    r8 = v3570;

    // 0x180bd6112: imul r8, qword ptr [rbp - 0x30]
    r8 = v8609;

    // 0x180bd6121: mov r15, r9
    r15 = v8570;

    // 0x180bd61e5: mov rbx, qword ptr [rbp - 8]
    rbx = v8383;

    // 0x180bd61f2: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v8570;

    // 0x180bd61fc: mov r13, qword ptr [rbp - 0x40]
    r13 = v8548;

    // 0x180bd62a5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2846;

    // 0x180bd62cb: mov rdx, rcx
    rdx = v9257;

    // 0x180bd62df: mov r9, qword ptr [rbp - 0x88]
    r9 = v3554;

    // 0x180bd62e6: imul rcx, r9
    rcx = v9323;

    // 0x180bd62f1: mov r10, qword ptr [rbp - 0x58]
    r10 = v3570;

    // 0x180bd6305: mov rbx, rdx
    rbx = v9311;

    // 0x180bd6326: mov rax, qword ptr [rbp - 0x218]
    rax = v3163;

    // 0x180bd632d: xor rax, rdx
    rax = v9396;

    // 0x180bd6334: mov rcx, rax
    rcx = v9407;

    // 0x180bd633b: mov rsi, rax
    rsi = v9407;

    // 0x180bd6348: mov r11, rsi
    r11 = v9436;

    // 0x180bd6355: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v2818;

    // 0x180bd635c: mov rdi, r8
    rdi = v9447;

    // 0x180bd635f: xor rdi, rsi
    rdi = t17;

    // 0x180bd6362: imul rdi, rsi
    rdi = t18;

    // 0x180bd6366: mov rcx, rdi
    rcx = v9458;

    // 0x180bd6369: shr rcx, 0x3c
    rcx = t19;

    // 0x180bd636d: mov rax, rdi
    rax = v9458;

    // 0x180bd6370: shr rax, 0x20
    rax = t20;

    // 0x180bd6374: shr rax, cl
    rax = t21;

    // 0x180bd6389: xor rax, rdi
    rax = t22;

    // 0x180bd638c: imul rax, rsi
    rax = t23;

    // 0x180bd639a: mov rdi, r8
    rdi = v9447;

    // 0x180bd639d: xor rdi, rsi
    rdi = t24;

    // 0x180bd63a0: imul rdi, rsi
    rdi = t25;

    // 0x180bd63a4: mov rcx, rdi
    rcx = v9531;

    // 0x180bd63a7: shr rcx, 0x3c
    rcx = t26;

    // 0x180bd63ab: mov rdx, rdi
    rdx = v9531;

    // 0x180bd63ae: shr rdx, 0x20
    rdx = t27;

    // 0x180bd63b2: shr rdx, cl
    rdx = t28;

    // 0x180bd63b5: xor rdx, rdi
    rdx = t29;

    // 0x180bd63b8: imul rdx, rsi
    rdx = t30;

    // 0x180bd63bc: xor rdx, rax
    rdx = t31;

    // 0x180bd63c9: mov rdi, r8
    rdi = v9447;

    // 0x180bd63cc: mov r14, r8
    r14 = v9447;

    // 0x180bd63cf: xor rdi, rsi
    rdi = t32;

    // 0x180bd63d2: imul rdi, rsi
    rdi = t33;

    // 0x180bd63d6: mov rcx, rdi
    rcx = v9591;

    // 0x180bd63d9: shr rcx, 0x3c
    rcx = t34;

    // 0x180bd63dd: mov r8, rdi
    r8 = v9591;

    // 0x180bd63e0: shr r8, 0x20
    r8 = t35;

    // 0x180bd63e4: shr r8, cl
    r8 = t36;

    // 0x180bd63f1: xor rcx, rdx
    rcx = t37;

    // 0x180bd63f4: xor r8, rdi
    r8 = t38;

    // 0x180bd63f7: imul r8, rsi
    r8 = t39;

    // 0x180bd63fb: xor r8, rax
    r8 = t40;

    // 0x180bd6408: xor rdx, r8
    rdx = t41;

    // 0x180bd640b: or rdx, rcx
    rdx = t42;

    // 0x180bd6418: mov rdi, r14
    rdi = v9582;

    // 0x180bd641b: xor rdi, rsi
    rdi = t43;

    // 0x180bd641e: imul rdi, rsi
    rdi = t44;

    // 0x180bd6422: mov rcx, rdi
    rcx = v9674;

    // 0x180bd6425: shr rcx, 0x3c
    rcx = t45;

    // 0x180bd6429: mov r8, rdi
    r8 = v9674;

    // 0x180bd642c: shr r8, 0x20
    r8 = t46;

    // 0x180bd6430: shr r8, cl
    r8 = t47;

    // 0x180bd6433: xor r8, rdi
    r8 = t48;

    // 0x180bd6436: imul r8, rsi
    r8 = t49;

    // 0x180bd643a: xor r8, rax
    r8 = t50;

    // 0x180bd6447: xor rcx, r8
    rcx = t51;

    // 0x180bd644a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3007;

    // 0x180bd644e: imul r10, rdi
    r10 = v9356;

    // 0x180bd6463: imul r8, r9
    r8 = v9749;

    // 0x180bd6467: mov r11, rbx
    r11 = v9373;

    // 0x180bd6473: mov r9, rdi
    r9 = v9730;

    // 0x180bd6483: mov r15, r8
    r15 = v9757;

    // 0x180bd648a: imul rdi, rsi
    rdi = v9787;

    // 0x180bd648e: mov rbx, rdi
    rbx = v9808;

    // 0x180bd649a: or rcx, rdx
    rcx = t52;

    // 0x180bd649d: sete sil
    rsi = t53;

    // 0x180bd64a1: mov rdi, rsi
    rdi = v9839;

    // 0x180bd64ae: mov rsi, r14
    rsi = v9582;

    // 0x180bd64b1: xor rsi, rdx
    rsi = t54;

    // 0x180bd64b4: imul rsi, rdx
    rsi = t55;

    // 0x180bd64b8: mov rcx, rsi
    rcx = v9854;

    // 0x180bd64bb: shr rcx, 0x3c
    rcx = t56;

    // 0x180bd64bf: mov r8, rsi
    r8 = v9854;

    // 0x180bd64c2: shr r8, 0x20
    r8 = t57;

    // 0x180bd64c6: shr r8, cl
    r8 = t58;

    // 0x180bd64c9: and edi, r9d
    rdi = t59;

    // 0x180bd64cc: mov r10, rdi
    r10 = v9884;

    // 0x180bd64d6: xor r8, rsi
    r8 = t60;

    // 0x180bd64d9: imul r8, rdx
    r8 = t61;

    // 0x180bd64dd: xor r8, rax
    r8 = t62;

    // 0x180bd64eb: mov rdx, r8
    rdx = v9915;

    // 0x180bd64ee: sub rdx, r14
    rdx = t63;

    // 0x180bd64f1: mov rax, qword ptr [rbp - 8]
    rax = v8383;

    // 0x180bd64f9: add rax, qword ptr [rbp - 0x50]
    rax = v5275;

    // 0x180bd6507: mov r8, rax
    r8 = v9954;

    // 0x180bd650a: xor r8, rdi
    r8 = v9962;

    // 0x180bd6511: mov rcx, r8
    rcx = v9973;

    // 0x180bd6518: mov rsi, r8
    rsi = v9973;

    // 0x180bd652c: add rbx, rdx
    rbx = t64;

    // 0x180bd6540: mov rdi, rax
    rdi = v9954;

    // 0x180bd6543: xor rdi, rdx
    rdi = v10023;

    // 0x180bd654a: mov rcx, rdi
    rcx = v10034;

    // 0x180bd6551: mov r8, rdi
    r8 = v10034;

    // 0x180bd657c: mov rdi, rax
    rdi = v9954;

    // 0x180bd657f: xor rdi, rsi
    rdi = v10090;

    // 0x180bd6586: mov rcx, rdi
    rcx = v10101;

    // 0x180bd658d: mov r9, rdi
    r9 = v10101;

    // 0x180bd65ae: mov rdi, rbx
    rdi = v10004;

    // 0x180bd65b1: imul rdi, r10
    rdi = t65;

    // 0x180bd65b9: mov r13, qword ptr [rbp - 0x10]
    r13 = v4044;

    // 0x180bd65c3: mov r11, r14
    r11 = v9933;

    // 0x180bd65c6: add r11, rdi
    r11 = t66;

    // 0x180bd65c9: mov r15, r11
    r15 = v10187;

    // 0x180bd65d3: neg r15
    r15 = t67;

    // 0x180bd65dd: mov r12, r15
    r12 = v10208;

    // 0x180bd65e0: imul r12, rsi
    r12 = v10229;

    // 0x180bd65f4: mov rdi, rax
    rdi = v9954;

    // 0x180bd65f7: xor rdi, rsi
    rdi = v10244;

    // 0x180bd65fe: mov rcx, rdi
    rcx = v10255;

    // 0x180bd6605: mov rbx, rdi
    rbx = v10255;

    // 0x180bd662f: mov rdi, rsi
    rdi = v10326;

    // 0x180bd663c: xor rax, rsi
    rax = v10330;

    // 0x180bd6643: mov rcx, rax
    rcx = v10339;

    // 0x180bd664a: mov r9, rax
    r9 = v10339;

    // 0x180bd6659: mov r14, rdi
    r14 = v10370;

    // 0x180bd6674: mov rax, r9
    rax = v10401;

    // 0x180bd6677: sub rax, r11
    rax = t68;

    // 0x180bd667a: sub rax, r12
    rax = t69;

    // 0x180bd6687: mov r9, qword ptr [rbp - 0x48]
    r9 = v4674;

    // 0x180bd668b: mov rdi, r9
    rdi = v10439;

    // 0x180bd668e: xor rdi, rsi
    rdi = v10437;

    // 0x180bd6695: mov rcx, rdi
    rcx = v10450;

    // 0x180bd669c: mov rdx, rdi
    rdx = v10450;

    // 0x180bd66b0: add rbx, rax
    rbx = t70;

    // 0x180bd66c4: mov rdi, r9
    rdi = v10439;

    // 0x180bd66c7: xor rdi, rsi
    rdi = v10500;

    // 0x180bd66ce: mov rcx, rdi
    rcx = v10511;

    // 0x180bd66d5: mov rax, rdi
    rax = v10511;

    // 0x180bd66f3: mov rdi, r9
    rdi = v10439;

    // 0x180bd66f6: xor rdi, rsi
    rdi = v10558;

    // 0x180bd66fd: mov rcx, rdi
    rcx = v10569;

    // 0x180bd6704: mov r8, rdi
    r8 = v10569;

    // 0x180bd671b: mov rdx, rcx
    rdx = v10600;

    // 0x180bd673c: mov rsi, rcx
    rsi = v10640;

    // 0x180bd674a: mov r10, qword ptr [rbp - 0x68]
    r10 = v5235;

    // 0x180bd6754: lea rdi, [r12 + rbx]
    rdi = v10231;

    // 0x180bd675f: sub r15, rdi
    r15 = t71;

    // 0x180bd676c: imul r15, rcx
    r15 = v10688;

    // 0x180bd6770: mov rcx, rdx
    rcx = v10607;

    // 0x180bd6773: or rcx, rsi
    rcx = v10647;

    // 0x180bd6784: mov rsi, r9
    rsi = v10439;

    // 0x180bd6787: xor rsi, rdx
    rsi = v10724;

    // 0x180bd678e: mov rcx, rsi
    rcx = v10735;

    // 0x180bd6795: mov rdi, rsi
    rdi = v10735;

    // 0x180bd67d1: xor r9, rsi
    r9 = v10818;

    // 0x180bd67d8: mov rcx, r9
    rcx = v10827;

    // 0x180bd67df: mov rdx, r9
    rdx = v10827;

    // 0x180bd6804: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4083;

    // 0x180bd680b: xor rsi, rax
    rsi = v10883;

    // 0x180bd6812: mov rcx, rsi
    rcx = v10894;

    // 0x180bd6819: mov rdi, rsi
    rdi = v10894;

    // 0x180bd6831: mov rax, qword ptr [rbp - 0x80]
    rax = v2846;

    // 0x180bd6840: mov rax, rdi
    rax = v10934;

    // 0x180bd6843: mov r13, rdi
    r13 = v10934;

    // 0x180bd6853: mov rsi, qword ptr [rbp - 0x158]
    rsi = v10187;

    // 0x180bd685a: sub rdx, rsi
    rdx = t72;

    // 0x180bd685d: sub rdx, r12
    rdx = t73;

    // 0x180bd6860: sub rdx, rbx
    rdx = v10997;

    // 0x180bd6863: sub rdx, r15
    rdx = t74;

    // 0x180bd6870: add r14, rdx
    r14 = t75;

    // 0x180bd6880: imul r14, rcx
    r14 = v11023;

    // 0x180bd6884: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4441;

    // 0x180bd6895: mov rdx, rcx
    rdx = v11075;

    // 0x180bd689f: sub r13, rsi
    r13 = t76;

    // 0x180bd68a2: sub r13, r12
    r13 = t77;

    // 0x180bd68a5: mov r11, r12
    r11 = v10231;

    // 0x180bd68af: sub r13, rbx
    r13 = v11103;

    // 0x180bd68b2: sub r13, r15
    r13 = t78;

    // 0x180bd68b5: sub r13, r14
    r13 = t79;

    // 0x180bd68c2: add r13, rcx
    r13 = t80;

    // 0x180bd68c5: imul r13, rdx
    r13 = v11150;

    // 0x180bd68cd: mov r12, qword ptr [rbp - 0x120]
    r12 = v9808;

    // 0x180bd68d7: sub rax, qword ptr [rbp - 0x28]
    rax = t81;

    // 0x180bd68db: sub rax, r11
    rax = t82;

    // 0x180bd68de: sub rax, rbx
    rax = v11188;

    // 0x180bd68e1: sub rax, r15
    rax = t83;

    // 0x180bd68e4: sub rax, r14
    rax = t84;

    // 0x180bd68e7: sub rax, r13
    rax = t85;

    // 0x180bd68f4: add r11, rax
    r11 = t86;

    // 0x180bd6901: mov r8, qword ptr [rbp - 0x138]
    r8 = v2805;

    // 0x180bd6908: mov rdx, r8
    rdx = v11240;

    // 0x180bd690b: xor rdx, r10
    rdx = t87;

    // 0x180bd690e: imul rdx, r10
    rdx = t88;

    // 0x180bd6912: mov rcx, rdx
    rcx = v11251;

    // 0x180bd6915: shr rcx, 0x3c
    rcx = t89;

    // 0x180bd6919: mov rax, rdx
    rax = v11251;

    // 0x180bd691c: shr rax, 0x20
    rax = t90;

    // 0x180bd6920: shr rax, cl
    rax = t91;

    // 0x180bd692d: mov rsi, r8
    rsi = v11240;

    // 0x180bd6930: xor rsi, r9
    rsi = t92;

    // 0x180bd6933: imul rsi, r9
    rsi = t93;

    // 0x180bd6937: mov rcx, rsi
    rcx = v11291;

    // 0x180bd693a: shr rcx, 0x3c
    rcx = t94;

    // 0x180bd693e: mov rdi, rsi
    rdi = v11291;

    // 0x180bd6941: shr rdi, 0x20
    rdi = t95;

    // 0x180bd6945: shr rdi, cl
    rdi = t96;

    // 0x180bd6948: xor rax, rdx
    rax = t97;

    // 0x180bd694b: imul rax, r10
    rax = t98;

    // 0x180bd694f: xor rdi, rsi
    rdi = t99;

    // 0x180bd6952: imul rdi, r9
    rdi = t100;

    // 0x180bd6956: xor rax, rdi
    rax = t101;

    // 0x180bd6963: xor rdx, rax
    rdx = t102;

    // 0x180bd6970: mov rsi, r8
    rsi = v11240;

    // 0x180bd6973: mov r9, r8
    r9 = v11240;

    // 0x180bd6976: xor rsi, rax
    rsi = t103;

    // 0x180bd6979: imul rsi, rax
    rsi = t104;

    // 0x180bd697d: mov rcx, rsi
    rcx = v11371;

    // 0x180bd6980: shr rcx, 0x3c
    rcx = t105;

    // 0x180bd6984: mov r8, rsi
    r8 = v11371;

    // 0x180bd6987: shr r8, 0x20
    r8 = t106;

    // 0x180bd698b: shr r8, cl
    r8 = t107;

    // 0x180bd698e: xor r8, rsi
    r8 = t108;

    // 0x180bd6991: imul r8, rax
    r8 = t109;

    // 0x180bd6995: xor r8, rdi
    r8 = t110;

    // 0x180bd69a2: xor rax, r8
    rax = t111;

    // 0x180bd69af: mov r8, r9
    r8 = v11362;

    // 0x180bd69b2: xor r8, rsi
    r8 = t112;

    // 0x180bd69b5: imul r8, rsi
    r8 = t113;

    // 0x180bd69b9: mov rcx, r8
    rcx = v11438;

    // 0x180bd69bc: shr rcx, 0x3c
    rcx = t114;

    // 0x180bd69c0: mov r10, r8
    r10 = v11438;

    // 0x180bd69c3: shr r10, 0x20
    r10 = t115;

    // 0x180bd69c7: shr r10, cl
    r10 = t116;

    // 0x180bd69ca: or rax, rdx
    rax = t117;

    // 0x180bd69cd: xor r10, r8
    r10 = t118;

    // 0x180bd69d0: imul r10, rsi
    r10 = t119;

    // 0x180bd69d4: xor r10, rdi
    r10 = t120;

    // 0x180bd69e1: xor rcx, r10
    rcx = t121;

    // 0x180bd69e4: imul r11, qword ptr [rbp - 0x40]
    r11 = v11230;

    // 0x180bd69e9: or rcx, rax
    rcx = t122;

    // 0x180bd69f1: sete al
    rax = t123;

    // 0x180bd69f4: and eax, dword ptr [rbp - 0x10]
    rax = t124;

    // 0x180bd69f7: mov rsi, rax
    rsi = v11517;

    // 0x180bd6a0b: mov rdx, r9
    rdx = v11362;

    // 0x180bd6a0e: xor rdx, rax
    rdx = t125;

    // 0x180bd6a11: imul rdx, rax
    rdx = t126;

    // 0x180bd6a15: mov rcx, rdx
    rcx = v11548;

    // 0x180bd6a18: shr rcx, 0x3c
    rcx = t127;

    // 0x180bd6a1c: mov r8, rdx
    r8 = v11548;

    // 0x180bd6a1f: shr r8, 0x20
    r8 = t128;

    // 0x180bd6a23: shr r8, cl
    r8 = t129;

    // 0x180bd6a26: xor r8, rdx
    r8 = t130;

    // 0x180bd6a29: imul r8, rax
    r8 = t131;

    // 0x180bd6a2d: xor r8, rdi
    r8 = t132;

    // 0x180bd6a37: mov rax, r8
    rax = v11588;

    // 0x180bd6a3a: sub rax, qword ptr [rbp - 0x70]
    rax = t133;

    // 0x180bd6a3e: sub rax, r12
    rax = t134;

    // 0x180bd6a41: sub rax, qword ptr [rbp - 0x28]
    rax = t135;

    // 0x180bd6a45: sub rax, qword ptr [rbp - 0xe0]
    rax = t136;

    // 0x180bd6a4c: sub rax, rbx
    rax = v11632;

    // 0x180bd6a4f: sub rax, r15
    rax = t137;

    // 0x180bd6a52: sub rax, r14
    rax = t138;

    // 0x180bd6a55: sub rax, r13
    rax = t139;

    // 0x180bd6a58: sub rax, r11
    rax = t140;

    // 0x180bd6a65: add rcx, rax
    rcx = t141;

    // 0x180bd6a68: mov r12, qword ptr [rbp - 0x158]
    r12 = v10187;

    // 0x180bd6a6f: add r12, qword ptr [rbp - 0x220]
    r12 = t142;

    // 0x180bd6a76: add r12, qword ptr [rbp - 0x118]
    r12 = t143;

    // 0x180bd6a7d: add r12, r15
    r12 = t144;

    // 0x180bd6a80: add r12, r14
    r12 = t145;

    // 0x180bd6a83: add r12, r13
    r12 = t146;

    // 0x180bd6a86: add r12, r11
    r12 = t147;

    // 0x180bd6a89: imul rcx, rsi
    rcx = t148;

    // 0x180bd6a8d: add r12, rcx
    r12 = t149;

    // 0x180bd6a97: mov rax, qword ptr [rbp - 0x78]
    rax = v9765;

    // 0x180bd6a9f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3513;

    // 0x180bd6aa6: or rcx, rax
    rcx = v11765;

    // 0x180bd6aa9: mov r15, qword ptr [rbp - 0x20]
    r15 = v3300;

    // 0x180bd6aad: or r15, qword ptr [rbp - 0x170]
    r15 = v3409;

    // 0x180bd6ab4: or r15, rcx
    r15 = v11774;

    // 0x180bd6ab7: mov r13, r15
    r13 = v11790;

    // 0x180bd6ac8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4674;

    // 0x180bd6acc: mov rsi, rdi
    rsi = v11812;

    // 0x180bd6acf: xor rsi, rax
    rsi = v11810;

    // 0x180bd6ad6: mov rcx, rsi
    rcx = v11823;

    // 0x180bd6add: mov rdx, rsi
    rdx = v11823;

    // 0x180bd6af4: xor rdi, rsi
    rdi = v11859;

    // 0x180bd6afb: mov rcx, rdi
    rcx = v11868;

    // 0x180bd6b02: mov r8, rdi
    r8 = v11868;

    // 0x180bd6b42: mov rax, rcx
    rax = v11952;

    // 0x180bd6b45: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3088;

    // 0x180bd6b4c: and rax, rsi
    rax = t150;

    // 0x180bd6b4f: add rax, rax
    rax = t151;

    // 0x180bd6b52: lea r9, [rcx + rsi]
    r9 = t152;

    // 0x180bd6b56: mov r10, r9
    r10 = v11979;

    // 0x180bd6b59: sub r9, rax
    r9 = t153;

    // 0x180bd6b5c: mov r11, rsi
    r11 = v11962;

    // 0x180bd6b5f: shr r11, 0x28
    r11 = t154;

    // 0x180bd6b63: mov rbx, rcx
    rbx = v11952;

    // 0x180bd6b66: mov rax, rcx
    rax = v11952;

    // 0x180bd6b6d: and r11d, ecx
    r11 = t155;

    // 0x180bd6b7e: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v2818;

    // 0x180bd6b85: sub r8, rdi
    r8 = t156;

    // 0x180bd6b92: add r8, rcx
    r8 = t157;

    // 0x180bd6b95: mov r14, qword ptr [rbp - 0x40]
    r14 = v11057;

    // 0x180bd6b99: mov r15, qword ptr [rbp - 0x1b8]
    r15 = v11517;

    // 0x180bd6ba0: or r14, r15
    r14 = t158;

    // 0x180bd6ba7: mov r12, qword ptr [rbp - 0x178]
    r12 = v9884;

    // 0x180bd6bae: mov rdx, r12
    rdx = v12070;

    // 0x180bd6bb1: mov rcx, qword ptr [rbp - 0x100]
    rcx = v11075;

    // 0x180bd6bb8: or rdx, rcx
    rdx = t159;

    // 0x180bd6bbb: or rdx, r14
    rdx = t160;

    // 0x180bd6bbe: or rdx, r13
    rdx = t161;

    // 0x180bd6bc1: or rdx, qword ptr [rbp - 0x150]
    rdx = t162;

    // 0x180bd6bc8: mov r13, qword ptr [rbp - 0xd0]
    r13 = v10696;

    // 0x180bd6bcf: or rdx, r13
    rdx = t163;

    // 0x180bd6bd2: or rdx, qword ptr [rbp - 0xc8]
    rdx = v12106;

    // 0x180bd6bd9: imul r8, rdx
    r8 = t164;

    // 0x180bd6bea: add r8, r14
    r8 = t165;

    // 0x180bd6c01: and r10, r8
    r10 = t166;

    // 0x180bd6c04: shr rsi, 0x29
    rsi = t167;

    // 0x180bd6c0f: adc eax, esi
    rax = t168;

    // 0x180bd6c1b: and r9, rsi
    r9 = t169;

    // 0x180bd6c21: sbb eax, r11d
    rax = t170;

    // 0x180bd6c24: shl rax, 0x29
    rax = t171;

    // 0x180bd6c28: or rax, r9
    rax = t172;

    // 0x180bd6c2b: mov r8, qword ptr [rbp - 0x128]
    r8 = v10798;

    // 0x180bd6c32: or r8, qword ptr [rbp - 0x198]
    r8 = v10640;

    // 0x180bd6c39: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3023;

    // 0x180bd6c40: sub r11, rax
    r11 = t173;

    // 0x180bd6c43: or r8, qword ptr [rbp - 0x130]
    r8 = v10600;

    // 0x180bd6c4e: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v4419;

    // 0x180bd6c55: or r9, qword ptr [rbp - 0x1b0]
    r9 = v4257;

    // 0x180bd6c63: or r9, qword ptr [rbp - 0x168]
    r9 = v4308;

    // 0x180bd6c77: mov r10, qword ptr [rbp - 0x68]
    r10 = v5235;

    // 0x180bd6c92: or r8d, r15d
    r8 = t124;

    // 0x180bd6c95: mov rbx, r15
    rbx = v12050;

    // 0x180bd6c98: imul r8, r11
    r8 = t174;

    // 0x180bd6ca3: mov rcx, r13
    rcx = v12104;

    // 0x180bd6ca6: or rcx, r12
    rcx = t175;

    // 0x180bd6ca9: or rcx, qword ptr [rbp - 0x20]
    rcx = t176;

    // 0x180bd6cad: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3036;

    // 0x180bd6cb4: sub r9, rdi
    r9 = t177;

    // 0x180bd6cb7: mov r11, qword ptr [rbp - 0xc8]
    r11 = v10370;

    // 0x180bd6cbe: or rcx, r11
    rcx = v12370;

    // 0x180bd6ccb: lea r8, [r9 + rsi]
    r8 = t178;

    // 0x180bd6ccf: imul rcx, r8
    rcx = t179;

    // 0x180bd6cd3: mov r8, qword ptr [rbp - 0x138]
    r8 = v2805;

    // 0x180bd6cda: sub r8, rdi
    r8 = t180;

    // 0x180bd6cdd: sub r8, rcx
    r8 = t181;

    // 0x180bd6ce0: add r8, rsi
    r8 = t182;

    // 0x180bd6ce3: mov r15, qword ptr [rbp - 0x150]
    r15 = v11033;

    // 0x180bd6cea: mov rdi, r15
    rdi = v12430;

    // 0x180bd6ced: imul rdi, r8
    rdi = v12422;

    // 0x180bd6cf1: sub r9, rcx
    r9 = t183;

    // 0x180bd6cf4: sub r9, rdi
    r9 = t184;

    // 0x180bd6cf7: add r9, rsi
    r9 = t185;

    // 0x180bd6cfa: mov rsi, r9
    rsi = v12454;

    // 0x180bd6cfd: mov r9, rcx
    r9 = v12400;

    // 0x180bd6d00: add r9, r14
    r9 = t186;

    // 0x180bd6d03: sub r8, rdi
    r8 = t187;

    // 0x180bd6d06: add r9, rdi
    r9 = t188;

    // 0x180bd6d09: mov rcx, rsi
    rcx = v12462;

    // 0x180bd6d0c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v11075;

    // 0x180bd6d13: imul rcx, rdi
    rcx = v12490;

    // 0x180bd6d17: sub r8, rcx
    r8 = t189;

    // 0x180bd6d1a: sub rsi, rcx
    rsi = t190;

    // 0x180bd6d1d: add r9, rcx
    r9 = t191;

    // 0x180bd6d20: imul r8, qword ptr [rbp - 0x40]
    r8 = v12498;

    // 0x180bd6d25: sub rsi, r8
    rsi = t192;

    // 0x180bd6d28: add r9, r8
    r9 = t193;

    // 0x180bd6d2b: imul rsi, rbx
    rsi = t194;

    // 0x180bd6d2f: add r9, rsi
    r9 = t195;

    // 0x180bd6d39: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2844;

    // 0x180bd6d40: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4674;

    // 0x180bd6d44: sub rbx, rcx
    rbx = t196;

    // 0x180bd6d47: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10216;

    // 0x180bd6d4b: or rsi, rdi
    rsi = v12577;

    // 0x180bd6d4e: mov r9, qword ptr [rbp - 0x70]
    r9 = v12052;

    // 0x180bd6d52: or rsi, r9
    rsi = t197;

    // 0x180bd6d55: mov r8, r15
    r8 = v12430;

    // 0x180bd6d58: or rsi, r15
    rsi = t198;

    // 0x180bd6d5b: or rsi, r13
    rsi = t199;

    // 0x180bd6d5e: or rsi, r11
    rsi = v12604;

    // 0x180bd6d61: imul rsi, rbx
    rsi = t200;

    // 0x180bd6d65: add rsi, rcx
    rsi = t201;

    // 0x180bd6d6f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2846;

    // 0x180bd6d79: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3075;

    // 0x180bd6d7d: mov rsi, rdi
    rsi = v12658;

    // 0x180bd6da2: imul r10, rdx
    r10 = t202;

    // 0x180bd6da6: add r10, rcx
    r10 = t203;

    // 0x180bd6dc0: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3088;

    // 0x180bd6dc7: sub rax, rdx
    rax = t204;

    // 0x180bd6dd0: or rcx, r9
    rcx = v12586;

    // 0x180bd6dd3: imul rcx, rax
    rcx = t205;

    // 0x180bd6dd7: add rcx, rdx
    rcx = t206;

    // 0x180bd6de1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3810;

    // 0x180bd6de8: mov rsi, qword ptr [rbp - 8]
    rsi = v8383;

    // 0x180bd6def: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3911;

    // 0x180bd6dfa: mov r9, qword ptr [rbp - 0x98]
    r9 = v3744;

    // 0x180bd6e1c: mov r10, r8
    r10 = v12813;

    // 0x180bd6e50: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3977;

    // 0x180bd6e76: mov r13, qword ptr [rbp - 0x90]
    r13 = v6884;

    // 0x180bd6ea3: mov r8, qword ptr [rbp - 0x50]
    r8 = v5275;

    // 0x180bd6ec2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8570;

    // 0x180bd6ef2: mov rdi, rdx
    rdi = v13233;

    // 0x180bd6eff: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3101;

    // 0x180bd6f29: mov rcx, r8
    rcx = v13094;

    // 0x180bd6f41: mov r8, qword ptr [rbp - 8]
    r8 = v8383;

    // 0x180bd6f5a: mov r13, qword ptr [rbp - 0x20]
    r13 = v12850;

    // 0x180bd6f6b: mov r13, qword ptr [rbp - 0x68]
    r13 = v12895;

    // 0x180bd6f7c: mov r13, qword ptr [rbp - 0xb8]
    r13 = v13022;

    // 0x180bd6f93: mov r13, qword ptr [rbp - 0x10]
    r13 = v13081;

    // 0x180bd6ff5: mov r15, r12
    r15 = v12793;

    // 0x180bd7002: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3977;

    // 0x180bd700c: mov r14, rdx
    r14 = v13629;

    // 0x180bd7016: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3810;

    // 0x180bd7024: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3744;

    // 0x180bd7037: mov r13, qword ptr [rbp - 0x48]
    r13 = v12813;

    // 0x180bd7064: mov rdx, rax
    rdx = v13743;

    // 0x180bd7080: mov r10, qword ptr [rbp - 0x90]
    r10 = v6884;

    // 0x180bd70ab: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8570;

    // 0x180bd70bf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13351;

    // 0x180bd70cf: mov rbx, qword ptr [rbp - 0x68]
    rbx = v13383;

    // 0x180bd70e7: mov r10, qword ptr [rbp - 0x190]
    r10 = v5797;

    // 0x180bd70ee: mov r14, qword ptr [rbp - 0x1d0]
    r14 = v5970;

    // 0x180bd70f5: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v5991;

    // 0x180bd7129: mov r10, rsi
    r10 = v14027;

    // 0x180bd713a: mov r15, qword ptr [rbp - 0xb8]
    r15 = v13415;

    // 0x180bd7163: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3744;

    // 0x180bd7170: mov r12, rbx
    r12 = v14129;

    // 0x180bd7173: mov rdx, qword ptr [rbp - 0x140]
    rdx = v13609;

    // 0x180bd7181: mov r11, qword ptr [rbp - 0x28]
    r11 = v13851;

    // 0x180bd718b: mov r8, r10
    r8 = v14034;

    // 0x180bd7195: mov rdx, qword ptr [rbp - 0x20]
    rdx = v14051;

    // 0x180bd71a6: mov rdi, r9
    rdi = v14160;

    // 0x180bd7204: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3977;

    // 0x180bd722c: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v14107;

    // 0x180bd727b: mov r14, qword ptr [rbp - 0xf0]
    r14 = v13477;

    // 0x180bd728f: mov rax, qword ptr [rbp - 0x130]
    rax = v13669;

    // 0x180bd7296: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v13651;

    // 0x180bd72a1: mov rax, qword ptr [rbp - 0x1a0]
    rax = v13629;

    // 0x180bd72a8: mov rsi, qword ptr [rbp - 0x140]
    rsi = v13609;

    // 0x180bd72b4: mov r13, qword ptr [rbp - 0x50]
    r13 = v5275;

    // 0x180bd72bc: mov r11, qword ptr [rbp - 0x10]
    r11 = v13447;

    // 0x180bd72d0: mov r10, qword ptr [rbp - 0x28]
    r10 = v13851;

    // 0x180bd72f3: mov r12, qword ptr [rbp - 0xc0]
    r12 = v14107;

    // 0x180bd72fd: mov r15, qword ptr [rbp - 0x190]
    r15 = v14217;

    // 0x180bd7309: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v14308;

    // 0x180bd733e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v13523;

    // 0x180bd7366: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6884;

    // 0x180bd737b: mov rdx, qword ptr [rbp - 0x138]
    rdx = v13795;

    // 0x180bd738b: mov r9, qword ptr [rbp - 0x20]
    r9 = v14051;

    // 0x180bd7392: mov r11, qword ptr [rbp - 0xe8]
    r11 = v14034;

    // 0x180bd73a1: mov r13, r12
    r13 = v14640;

    // 0x180bd73a4: mov r8, r15
    r8 = v14650;

    // 0x180bd73b1: mov r10, qword ptr [rbp - 0xf8]
    r10 = v14308;

    // 0x180bd73bb: mov r14, qword ptr [rbp - 0x160]
    r14 = v14412;

    // 0x180bd73c8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v14503;

    // 0x180bd73cf: mov rbx, qword ptr [rbp - 0x10]
    rbx = v14689;

    // 0x180bd73e4: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v14798;

    // 0x180bd7433: mov r11, r13
    r11 = v14878;

    // 0x180bd743f: mov r8, r10
    r8 = v14900;

    // 0x180bd7451: mov r13, qword ptr [rbp - 0x10]
    r13 = v14689;

    // 0x180bd7499: mov r9, qword ptr [rbp - 0x2f8]
    r9 = v6020;

    // 0x180bd74a0: mov r10, qword ptr [rbp - 0x2f0]
    r10 = v6039;

    // 0x180bd74be: mov rdx, qword ptr [rbp - 0x20]
    rdx = v14051;

    // 0x180bd74f0: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8570;

    // 0x180bd74fa: mov rdi, qword ptr [rbp - 0x118]
    rdi = v13523;

    // 0x180bd755d: mov r8, qword ptr [rbp - 0x148]
    r8 = v13569;

    // 0x180bd7573: mov rsi, qword ptr [rbp - 0x308]
    rsi = v6092;

    // 0x180bd757a: mov rdi, qword ptr [rbp - 0x300]
    rdi = v6111;

    // 0x180bd75c0: mov r9, qword ptr [rbp - 0x238]
    r9 = v13983;

    // 0x180bd75d3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v13651;

    // 0x180bd75f1: mov rsi, qword ptr [rbp - 0x140]
    rsi = v13609;

    // 0x180bd7604: mov r11, qword ptr [rbp - 0x240]
    r11 = v14006;

    // 0x180bd760e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13851;

    // 0x180bd7626: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13689;

    // 0x180bd7641: mov rdi, qword ptr [rbp - 0x130]
    rdi = v13669;

    // 0x180bd7685: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v6922;

    // 0x180bd768c: mov rdi, qword ptr [rbp - 0x2e0]
    rdi = v6941;

    // 0x180bd76a2: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v13629;

    // 0x180bd76ff: mov rsi, qword ptr [rbp - 0x2d8]
    rsi = v7754;

    // 0x180bd7706: mov rdi, qword ptr [rbp - 0x2d0]
    rdi = v7773;

    // 0x180bd775d: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v8619;

    // 0x180bd7764: mov rsi, qword ptr [rbp - 0x2b0]
    rsi = v8638;

    // 0x180bd777c: mov rdx, qword ptr [rbp - 0x138]
    rdx = v14941;

    // 0x180bd77eb: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v9377;

    // 0x180bd77f2: mov r13, qword ptr [rbp - 0x58]
    r13 = v9732;

    // 0x180bd7896: mov rax, qword ptr [rbp - 0x158]
    rax = v11744;

    // 0x180bd789d: lea rcx, [rcx + rax + 0x3278d]
    rcx = t207;

    // 0x180bd78a9: mov rax, qword ptr [rbp - 0x210]
    rax = v2673;

    // 0x180bd78b3: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v12134;

    // 0x180bd78be: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = t208;

    // 0x180bd78c9: mov rcx, qword ptr [rbp - 0x278]
    rcx = v12546;

    // 0x180bd78d7: mov rcx, qword ptr [rbp - 0x270]
    rcx = v12622;

    // 0x180bd78e5: mov rcx, qword ptr [rbp - 0x268]
    rcx = v12693;

    // 0x180bd78f6: mov rcx, qword ptr [rbp - 0x260]
    rcx = v12768;

    // 0x180bd7904: mov r14, rax
    r14 = v16602;

    // 0x180bd7914: mov rax, qword ptr [rbp - 0x148]
    rax = v15579;

    // 0x180bd7922: or rax, r8
    rax = v16715;

    // 0x180bd7933: mov r9, qword ptr [rbp - 0x250]
    r9 = v13264;

    // 0x180bd793a: add rcx, r9
    rcx = v16738;

    // 0x180bd793d: imul rcx, qword ptr [rbp - 0x88]
    rcx = v16744;

    // 0x180bd7945: mov rax, qword ptr [rbp - 0x78]
    rax = v9765;

    // 0x180bd7949: or rax, qword ptr [rbp - 0x178]
    rax = t209;

    // 0x180bd7961: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v3101;

    // 0x180bd796f: imul r11, rax
    r11 = t210;

    // 0x180bd7973: add r11, rcx
    r11 = t211;

    // 0x180bd7976: mov rdx, qword ptr [rbp - 0x310]
    rdx = v4882;

    // 0x180bd7981: add rdx, qword ptr [rbp - 0x318]
    rdx = v4818;

    // 0x180bd7996: mov rsi, rdx
    rsi = v16820;

    // 0x180bd79a7: mov r10, qword ptr [rbp - 0x258]
    r10 = v13247;

    // 0x180bd79ae: add r10, r11
    r10 = v16803;

    // 0x180bd79b1: sub r9, r11
    r9 = t212;

    // 0x180bd79b4: add rcx, r9
    rcx = v16852;

    // 0x180bd79b7: mov rsi, rcx
    rsi = v16860;

    // 0x180bd79ba: imul rsi, qword ptr [rbp - 0x30]
    rsi = v16868;

    // 0x180bd79bf: add rdx, r9
    rdx = v16852;

    // 0x180bd79c2: sub rdx, rsi
    rdx = t213;

    // 0x180bd79c5: mov r13, qword ptr [rbp - 0xc8]
    r13 = v10370;

    // 0x180bd79d0: lea r8, [rsi + rdx]
    r8 = v16870;

    // 0x180bd79d4: add r10, r8
    r10 = t214;

    // 0x180bd79d7: sub rcx, r8
    rcx = t215;

    // 0x180bd79da: add r9, qword ptr [rbp - 0x280]
    r9 = t216;

    // 0x180bd79e1: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v16906;

    // 0x180bd79e9: sub r9, rsi
    r9 = t217;

    // 0x180bd79ec: sub r9, rdx
    r9 = v16926;

    // 0x180bd79ef: sub r9, rcx
    r9 = t218;

    // 0x180bd79fc: add r9, rdi
    r9 = t219;

    // 0x180bd7a0d: sub r8, r11
    r8 = t212;

    // 0x180bd7a10: sub r8, rsi
    r8 = t220;

    // 0x180bd7a13: sub r8, rdx
    r8 = v16974;

    // 0x180bd7a16: mov rdx, r10
    rdx = v16898;

    // 0x180bd7a19: add rdx, rcx
    rdx = t221;

    // 0x180bd7a1c: sub r8, rcx
    r8 = t222;

    // 0x180bd7a1f: mov rcx, r9
    rcx = v16952;

    // 0x180bd7a22: mov rax, qword ptr [rbp - 0x150]
    rax = v11033;

    // 0x180bd7a29: imul rcx, rax
    rcx = v17008;

    // 0x180bd7a2d: add rdx, rcx
    rdx = t223;

    // 0x180bd7a30: sub r8, rcx
    r8 = t224;

    // 0x180bd7a33: sub r9, rcx
    r9 = t225;

    // 0x180bd7a36: imul r8, qword ptr [rbp - 0x100]
    r8 = v17024;

    // 0x180bd7a3e: add rdx, r8
    rdx = t226;

    // 0x180bd7a41: mov rcx, r9
    rcx = v17032;

    // 0x180bd7a44: sub rcx, r8
    rcx = t227;

    // 0x180bd7a47: imul rcx, qword ptr [rbp - 0x70]
    rcx = t228;

    // 0x180bd7a4c: add rcx, rdx
    rcx = t229;

    // 0x180bd7a60: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2846;

    // 0x180bd7a7a: mov r15, qword ptr [rbp - 0x320]
    r15 = v3114;

    // 0x180bd7a81: mov r10, r15
    r10 = v17120;

    // 0x180bd7a84: and r10, 0xffffffffffffff00
    r10 = t230;

    // 0x180bd7a8e: or rcx, r10
    rcx = t231;

    // 0x180bd7a9b: imul r8, rcx
    r8 = t232;

    // 0x180bd7aa9: imul r9, rcx
    r9 = t233;

    // 0x180bd7ab7: mov r12, qword ptr [rbp - 0x218]
    r12 = v3163;

    // 0x180bd7abe: mov rbx, r12
    rbx = v17154;

    // 0x180bd7ac1: xor rbx, r11
    rbx = v17152;

    // 0x180bd7ac8: mov rcx, rbx
    rcx = v17165;

    // 0x180bd7acf: mov r14, rbx
    r14 = v17165;

    // 0x180bd7aea: xor r12, rbx
    r12 = v17205;

    // 0x180bd7af1: mov rcx, r12
    rcx = v17214;

    // 0x180bd7af8: mov r14, r12
    r14 = v17214;

    // 0x180bd7b16: or r11, r10
    r11 = t234;

    // 0x180bd7b23: imul rcx, r11
    rcx = t235;

    // 0x180bd7b34: add rcx, r9
    rcx = t236;

    // 0x180bd7b37: mov r12, qword ptr [rbp - 0x88]
    r12 = v3554;

    // 0x180bd7b3e: imul rcx, r12
    rcx = v17301;

    // 0x180bd7b42: sub r9, rcx
    r9 = t237;

    // 0x180bd7b45: mov r14, r15
    r14 = v17120;

    // 0x180bd7b48: add r14, r9
    r14 = t238;

    // 0x180bd7b4b: mov rdx, r14
    rdx = v17325;

    // 0x180bd7b4e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v16758;

    // 0x180bd7b52: imul rdx, rdi
    rdx = t239;

    // 0x180bd7b56: sub r9, rdx
    r9 = t240;

    // 0x180bd7b59: add r10, r9
    r10 = v17341;

    // 0x180bd7b5c: mov r11, r10
    r11 = v17349;

    // 0x180bd7b5f: mov r15, qword ptr [rbp - 0x30]
    r15 = v10216;

    // 0x180bd7b63: imul r11, r15
    r11 = v17357;

    // 0x180bd7b67: sub r14, rdx
    r14 = t241;

    // 0x180bd7b6a: sub r14, r11
    r14 = t242;

    // 0x180bd7b7e: add rbx, r9
    rbx = t243;

    // 0x180bd7b85: sub rbx, r11
    rbx = t244;

    // 0x180bd7b88: lea r9, [r11 + r14]
    r9 = v17361;

    // 0x180bd7b8c: sub rbx, r14
    rbx = v17402;

    // 0x180bd7b8f: sub r10, r9
    r10 = t245;

    // 0x180bd7b92: mov r11, qword ptr [rbp - 0xd0]
    r11 = v10696;

    // 0x180bd7b99: imul r11, r10
    r11 = v17420;

    // 0x180bd7b9d: sub rbx, r11
    rbx = t246;

    // 0x180bd7baa: add r14, rbx
    r14 = t247;

    // 0x180bd7bad: mov rbx, r14
    rbx = v17444;

    // 0x180bd7bb0: imul rbx, rax
    rbx = v17452;

    // 0x180bd7bb4: sub r10, r11
    r10 = t248;

    // 0x180bd7bb7: sub r10, rbx
    r10 = t249;

    // 0x180bd7bba: mov rax, qword ptr [rbp - 0x100]
    rax = v11075;

    // 0x180bd7bc1: imul r10, rax
    r10 = v17466;

    // 0x180bd7bc5: sub r14, rbx
    r14 = t250;

    // 0x180bd7bc8: sub r14, r10
    r14 = t251;

    // 0x180bd7bcb: imul r14, qword ptr [rbp - 0x70]
    r14 = t252;

    // 0x180bd7bd0: add rcx, r8
    rcx = t253;

    // 0x180bd7bd3: add rcx, rdx
    rcx = t254;

    // 0x180bd7bd6: add rcx, r9
    rcx = t255;

    // 0x180bd7bd9: add rcx, r11
    rcx = t256;

    // 0x180bd7bdc: add rcx, rbx
    rcx = t257;

    // 0x180bd7bdf: add rcx, r10
    rcx = t258;

    // 0x180bd7be2: add rcx, r14
    rcx = t259;

    // 0x180bd7be5: mov r11, qword ptr [rbp - 0x210]
    r11 = v2673;

    // 0x180bd7c04: imul rdx, r12
    rdx = v17571;

    // 0x180bd7c08: mov r10, qword ptr [rbp - 0x220]
    r10 = v2792;

    // 0x180bd7c22: imul rcx, rdi
    rcx = t260;

    // 0x180bd7c26: add rcx, rdx
    rcx = t261;

    // 0x180bd7c29: mov r8, rcx
    r8 = v17615;

    // 0x180bd7c2c: neg r8
    r8 = t262;

    // 0x180bd7c2f: imul r8, r15
    r8 = v17625;

    // 0x180bd7c33: mov r14, r15
    r14 = v17359;

    // 0x180bd7c36: mov rdx, qword ptr [rbp - 0x2a8]
    rdx = v10401;

    // 0x180bd7c3d: sub rdx, rcx
    rdx = t263;

    // 0x180bd7c40: sub rdx, r8
    rdx = t264;

    // 0x180bd7c4d: add r9, rdx
    r9 = t265;

    // 0x180bd7c54: lea rsi, [r8 + r9]
    rsi = v17633;

    // 0x180bd7c58: lea rdx, [rsi + rcx]
    rdx = t266;

    // 0x180bd7c5c: neg rdx
    rdx = t267;

    // 0x180bd7c5f: mov r15, qword ptr [rbp - 0xd0]
    r15 = v10696;

    // 0x180bd7c66: imul rdx, r15
    rdx = v17675;

    // 0x180bd7c6a: mov rbx, qword ptr [rbp - 0x298]
    rbx = v10934;

    // 0x180bd7c71: sub rbx, rcx
    rbx = t268;

    // 0x180bd7c74: sub rbx, r8
    rbx = t269;

    // 0x180bd7c77: sub rbx, r9
    rbx = v17699;

    // 0x180bd7c7a: sub rbx, rdx
    rbx = t270;

    // 0x180bd7c87: add rbx, r12
    rbx = t271;

    // 0x180bd7c8a: mov r12, qword ptr [rbp - 0x290]
    r12 = v11588;

    // 0x180bd7c91: sub r12, rcx
    r12 = t272;

    // 0x180bd7c94: sub r12, r8
    r12 = t273;

    // 0x180bd7c97: sub r12, r9
    r12 = v17743;

    // 0x180bd7c9a: mov r13, rax
    r13 = v17474;

    // 0x180bd7c9d: imul rbx, rax
    rbx = v17725;

    // 0x180bd7ca1: sub r12, rdx
    r12 = t274;

    // 0x180bd7ca4: sub r12, rbx
    r12 = t275;

    // 0x180bd7cb1: add r8, r12
    r8 = t276;

    // 0x180bd7cb4: add rcx, r10
    rcx = t277;

    // 0x180bd7cb7: add rcx, rsi
    rcx = t278;

    // 0x180bd7cba: add rcx, rdx
    rcx = t279;

    // 0x180bd7cbd: add rcx, rbx
    rcx = t280;

    // 0x180bd7cca: add rdx, rcx
    rdx = t281;

    // 0x180bd7ccd: mov rax, qword ptr [rbp - 0x1b8]
    rax = v11517;

    // 0x180bd7cd4: imul r8, rax
    r8 = t282;

    // 0x180bd7cd8: add rdx, r8
    rdx = t283;

    // 0x180bd7cec: add rcx, qword ptr [rbp - 0x2c8]
    rcx = t284;

    // 0x180bd7cf3: imul rcx, qword ptr [rbp - 0x178]
    rcx = t285;

    // 0x180bd7cfb: mov rbx, qword ptr [rbp - 0x328]
    rbx = v2831;

    // 0x180bd7d02: mov rsi, r10
    rsi = v17583;

    // 0x180bd7d15: add rdx, rcx
    rdx = t286;

    // 0x180bd7d1f: mov r12, r11
    r12 = v17556;

    // 0x180bd7d2c: mov r10, qword ptr [rbp - 0x88]
    r10 = v3554;

    // 0x180bd7d33: imul rcx, r10
    rcx = v17915;

    // 0x180bd7d44: imul rdx, rdi
    rdx = t287;

    // 0x180bd7d48: sub rcx, rdx
    rcx = t288;

    // 0x180bd7d4b: imul r14, rcx
    r14 = v17937;

    // 0x180bd7d4f: sub rcx, r14
    rcx = t289;

    // 0x180bd7d5c: add rdi, rcx
    rdi = t290;

    // 0x180bd7d67: sub rcx, rdi
    rcx = v17949;

    // 0x180bd7d6a: imul r15, rcx
    r15 = v17971;

    // 0x180bd7d6e: sub rcx, r15
    rcx = t291;

    // 0x180bd7d7b: lea r8, [rcx + rsi]
    r8 = t292;

    // 0x180bd7d7f: imul r8, qword ptr [rbp - 0x150]
    r8 = v17993;

    // 0x180bd7d87: sub rcx, r8
    rcx = t293;

    // 0x180bd7d8a: mov r9, rcx
    r9 = v17999;

    // 0x180bd7d8d: imul r9, r13
    r9 = v18007;

    // 0x180bd7d91: sub rcx, r9
    rcx = t294;

    // 0x180bd7d94: add rsi, rcx
    rsi = t295;

    // 0x180bd7d97: imul rsi, qword ptr [rbp - 0x40]
    rsi = v18021;

    // 0x180bd7da6: imul r10, r11
    r10 = v18033;

    // 0x180bd7daa: sub rcx, rsi
    rcx = t296;

    // 0x180bd7dad: add rcx, r11
    rcx = t297;

    // 0x180bd7db0: imul rcx, rax
    rcx = t298;

    // 0x180bd7db7: add r10, rdx
    r10 = t299;

    // 0x180bd7dba: add r10, r14
    r10 = t300;

    // 0x180bd7dbd: add r10, rdi
    r10 = v18075;

    // 0x180bd7dc0: add r10, r15
    r10 = t301;

    // 0x180bd7dc3: add r10, r8
    r10 = t302;

    // 0x180bd7dc6: add r10, r9
    r10 = t303;

    // 0x180bd7dc9: add r10, rsi
    r10 = t304;

    // 0x180bd7dcc: add r10, rcx
    r10 = t305;

    // 0x180bd7dd9: add rcx, r10
    rcx = t306;

    // 0x180bd7ddc: add rcx, qword ptr [rbp - 0x58]
    rcx = t307;

    // 0x180bd7de7: pop rbp
    rbp = v2057;

    // 0x1803b894d: mov rsp, r12
    rsp = v17913;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16615;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16628;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16641;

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
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v16654;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v16667;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v16688;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v17066;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v17548;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v18189;

    // 0x180198970: mov r8, rcx
    r8 = v18189;

    // 0x180198973: imul r8, rax
    r8 = t308;

    // 0x180198977: mov r14, r8
    r14 = v18327;

    // 0x18019897a: shr r14, 0x20
    r14 = t309;

    // 0x18019897e: mov rcx, r8
    rcx = v18327;

    // 0x180198981: shr rcx, 0x3c
    rcx = t310;

    // 0x180198985: shr r14, cl
    r14 = t311;

    // 0x180198988: mov rsi, rdx
    rsi = v18191;

    // 0x18019898b: xor r14, r8
    r14 = t312;

    // 0x18019898e: imul r14, rax
    r14 = t313;

    // 0x180198992: xor r14, rdi
    r14 = t314;

    // 0x18019899f: imul rax, r14
    rax = t315;

    // 0x1801989aa: neg rax
    rax = t316;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t317;

    // 0x1801989c6: neg rax
    rax = t318;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t319;

    // 0x1801989e2: neg rax
    rax = t320;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t321;

    // 0x180198a01: xor r8, rdi
    r8 = t322;

    // 0x180198a04: xor r8, rax
    r8 = t323;

    // 0x180198a11: imul rax, r14
    rax = t324;

    // 0x180198a1c: sub r9, rax
    r9 = t325;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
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
    *(uint8_t*)0x7fff001fee7f = t333;
    *(uint8_t*)0x7fff001fee7e = t334;
    *(uint8_t*)0x7fff001fee7d = t335;
    *(uint8_t*)0x7fff001fee7c = t336;
    *(uint8_t*)0x7fff001fee7b = t337;
    *(uint8_t*)0x7fff001fee7a = t338;
    *(uint8_t*)0x7fff001fee79 = t339;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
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
    *(uint8_t*)0x7fff001feebf = t347;
    *(uint8_t*)0x7fff001feebe = t348;
    *(uint8_t*)0x7fff001feebd = t349;
    *(uint8_t*)0x7fff001feebc = t350;
    *(uint8_t*)0x7fff001feebb = t351;
    *(uint8_t*)0x7fff001feeba = t352;
    *(uint8_t*)0x7fff001feeb9 = t353;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t354;
    *(uint8_t*)0x7fff001feec6 = t355;
    *(uint8_t*)0x7fff001feec5 = t356;
    *(uint8_t*)0x7fff001feec4 = t357;
    *(uint8_t*)0x7fff001feec3 = t358;
    *(uint8_t*)0x7fff001feec2 = t359;
    *(uint8_t*)0x7fff001feec1 = t360;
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
    *(uint8_t*)0x7fff001feee7 = t361;
    *(uint8_t*)0x7fff001feee6 = t362;
    *(uint8_t*)0x7fff001feee5 = t363;
    *(uint8_t*)0x7fff001feee4 = t364;
    *(uint8_t*)0x7fff001feee3 = t365;
    *(uint8_t*)0x7fff001feee2 = t366;
    *(uint8_t*)0x7fff001feee1 = t367;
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
    *(uint8_t*)0x7fff001feeff = t368;
    *(uint8_t*)0x7fff001feefe = t369;
    *(uint8_t*)0x7fff001feefd = t370;
    *(uint8_t*)0x7fff001feefc = t371;
    *(uint8_t*)0x7fff001feefb = t372;
    *(uint8_t*)0x7fff001feefa = t373;
    *(uint8_t*)0x7fff001feef9 = t374;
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
    *(uint8_t*)0x7fff001fef0f = t375;
    *(uint8_t*)0x7fff001fef0e = t376;
    *(uint8_t*)0x7fff001fef0d = t377;
    *(uint8_t*)0x7fff001fef0c = t378;
    *(uint8_t*)0x7fff001fef0b = t379;
    *(uint8_t*)0x7fff001fef0a = t380;
    *(uint8_t*)0x7fff001fef09 = t381;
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
    *(uint8_t*)0x7fff001fef37 = t382;
    *(uint8_t*)0x7fff001fef36 = t383;
    *(uint8_t*)0x7fff001fef35 = t384;
    *(uint8_t*)0x7fff001fef34 = t385;
    *(uint8_t*)0x7fff001fef33 = t386;
    *(uint8_t*)0x7fff001fef32 = t387;
    *(uint8_t*)0x7fff001fef31 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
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
    *(uint8_t*)0x7fff001fef7f = t396;
    *(uint8_t*)0x7fff001fef7e = t397;
    *(uint8_t*)0x7fff001fef7d = t398;
    *(uint8_t*)0x7fff001fef7c = t399;
    *(uint8_t*)0x7fff001fef7b = t400;
    *(uint8_t*)0x7fff001fef7a = t401;
    *(uint8_t*)0x7fff001fef79 = t402;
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
    *(uint8_t*)0x7fff001fefbf = t403;
    *(uint8_t*)0x7fff001fefbe = t404;
    *(uint8_t*)0x7fff001fefbd = t405;
    *(uint8_t*)0x7fff001fefbc = t406;
    *(uint8_t*)0x7fff001fefbb = t407;
    *(uint8_t*)0x7fff001fefba = t408;
    *(uint8_t*)0x7fff001fefb9 = t409;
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

    // 0x18039c22b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181038373: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181038384: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180bd4f97: push rbp
    *(uint8_t*)0x7fff001fee37 = t403;
    *(uint8_t*)0x7fff001fee36 = t404;
    *(uint8_t*)0x7fff001fee35 = t405;
    *(uint8_t*)0x7fff001fee34 = t406;
    *(uint8_t*)0x7fff001fee33 = t407;
    *(uint8_t*)0x7fff001fee32 = t408;
    *(uint8_t*)0x7fff001fee31 = t409;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180bd4fa6: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x24;
    *(uint8_t*)0x7fff001fec16 = 0x14;
    *(uint8_t*)0x7fff001fec15 = 0xf1;
    *(uint8_t*)0x7fff001fec14 = 0x8f;
    *(uint8_t*)0x7fff001fec13 = 0xff;
    *(uint8_t*)0x7fff001fec12 = 0xa8;
    *(uint8_t*)0x7fff001fec11 = 0x8c;
    *(uint64_t*)0x7fff001fec10 = v2792;

    // 0x180bd4fb2: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t410;
    *(uint8_t*)0x7fff001fecfe = t411;
    *(uint8_t*)0x7fff001fecfd = t412;
    *(uint8_t*)0x7fff001fecfc = t413;
    *(uint8_t*)0x7fff001fecfb = t414;
    *(uint8_t*)0x7fff001fecfa = t415;
    *(uint8_t*)0x7fff001fecf9 = t416;
    *(uint64_t*)0x7fff001fecf8 = v2805;

    // 0x180bd4fbe: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t417;
    *(uint8_t*)0x7fff001fec76 = t418;
    *(uint8_t*)0x7fff001fec75 = t419;
    *(uint8_t*)0x7fff001fec74 = t420;
    *(uint8_t*)0x7fff001fec73 = t421;
    *(uint8_t*)0x7fff001fec72 = t422;
    *(uint8_t*)0x7fff001fec71 = t423;
    *(uint64_t*)0x7fff001fec70 = v2818;

    // 0x180bd4fca: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x1;
    *(uint8_t*)0x7fff001feb0b = 0x7f;
    *(uint8_t*)0x7fff001feb0a = 0xff;
    *(uint8_t*)0x7fff001feb09 = 0xb6;
    *(uint64_t*)0x7fff001feb08 = v2831;

    // 0x180bd4fe1: lea ecx, [rdx + 8]
    *(bytes<0>*)<sym> = t424;

    // 0x180bd4fe9: and ecx, eax
    *(bytes<0>*)<sym> = t425;

    // 0x180bd4ff1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t426;
    *(uint8_t*)0x7fff001fed46 = t427;
    *(uint8_t*)0x7fff001fed45 = t428;
    *(uint8_t*)0x7fff001fed44 = t429;
    *(uint8_t*)0x7fff001fed43 = t430;
    *(uint8_t*)0x7fff001fed42 = t431;
    *(uint8_t*)0x7fff001fed41 = t432;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x180bd4ffe: cmp ecx, 8
    *(bytes<0>*)<sym> = t433;

    // 0x180bd5004: add eax, edx
    *(bytes<0>*)<sym> = t434;

    // 0x180bd5019: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t435;

    // 0x180bd5022: and edi, edx
    *(bytes<0>*)<sym> = t436;

    // 0x180bd5024: add edi, esi
    *(bytes<0>*)<sym> = t437;

    // 0x180bd5047: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2cbd7ef8178b9b28;

    // 0x180bd5061: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t438;
    *(uint8_t*)0x7fff001fed7e = t439;
    *(uint8_t*)0x7fff001fed7d = t440;
    *(uint8_t*)0x7fff001fed7c = t441;
    *(uint8_t*)0x7fff001fed7b = t442;
    *(uint8_t*)0x7fff001fed7a = t443;
    *(uint8_t*)0x7fff001fed79 = t444;
    *(uint64_t*)0x7fff001fed78 = v3023;

    // 0x180bd5070: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t445;
    *(uint8_t*)0x7fff001fed76 = t446;
    *(uint8_t*)0x7fff001fed75 = t447;
    *(uint8_t*)0x7fff001fed74 = t448;
    *(uint8_t*)0x7fff001fed73 = t449;
    *(uint8_t*)0x7fff001fed72 = t450;
    *(uint8_t*)0x7fff001fed71 = t451;
    *(uint64_t*)0x7fff001fed70 = v3036;

    // 0x180bd507f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t452;
    *(uint8_t*)0x7fff001fee2e = t453;
    *(uint8_t*)0x7fff001fee2d = t454;
    *(uint8_t*)0x7fff001fee2c = t455;
    *(uint8_t*)0x7fff001fee2b = t456;
    *(uint8_t*)0x7fff001fee2a = t457;
    *(uint8_t*)0x7fff001fee29 = t458;
    *(uint64_t*)0x7fff001fee28 = v3049;

    // 0x180bd508b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3062;

    // 0x180bd5097: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3075;

    // 0x180bd50a3: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t459;
    *(uint8_t*)0x7fff001fecee = t460;
    *(uint8_t*)0x7fff001feced = t461;
    *(uint8_t*)0x7fff001fecec = t462;
    *(uint8_t*)0x7fff001feceb = t463;
    *(uint8_t*)0x7fff001fecea = t464;
    *(uint8_t*)0x7fff001fece9 = t465;
    *(uint64_t*)0x7fff001fece8 = v3088;

    // 0x180bd50b2: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3101;

    // 0x180bd50c1: mov qword ptr [rbp - 0x320], rdi
    *(uint8_t*)0x7fff001feb17 = t466;
    *(uint8_t*)0x7fff001feb16 = t467;
    *(uint8_t*)0x7fff001feb15 = t468;
    *(uint8_t*)0x7fff001feb14 = t469;
    *(uint8_t*)0x7fff001feb13 = t470;
    *(uint8_t*)0x7fff001feb12 = t471;
    *(uint8_t*)0x7fff001feb11 = t472;
    *(uint64_t*)0x7fff001feb10 = v3114;

    // 0x180bd50e7: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3140;

    // 0x180bd516e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3300;

    // 0x180bd517c: mov qword ptr [rbp - 0x218], rbx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3163;

    // 0x180bd51a5: mov qword ptr [rbp - 0x158], r13
    *(uint64_t*)0x7fff001fecd8 = v3282;

    // 0x180bd51c2: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3409;

    // 0x180bd520d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd5214: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3513;

    // 0x180bd5226: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3267;

    // 0x180bd5261: mov word ptr [rsi + rcx], di
    *(uint16_t*)0x7fff001fec08 = 0xabf8;

    // 0x180bd52d6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3744;

    // 0x180bd530e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3810;

    // 0x180bd5335: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3554;

    // 0x180bd5340: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3570;

    // 0x180bd5351: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3007;

    // 0x180bd5358: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3911;

    // 0x180bd5390: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3977;

    // 0x180bd53a8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1294a0250a2d5bf3;

    // 0x180bd53be: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1294a0250a2d5bf4;

    // 0x180bd53c1: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xe1;
    *(uint8_t*)0x7fff001fedb6 = 0xef;
    *(uint8_t*)0x7fff001fedb5 = 0x3d;
    *(uint8_t*)0x7fff001fedb4 = 0x47;
    *(uint8_t*)0x7fff001fedb3 = 0x5c;
    *(uint8_t*)0x7fff001fedb2 = 0x11;
    *(uint8_t*)0x7fff001fedb1 = 0xba;
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x180bd5474: mov qword ptr [rbp - 0x150], rbx
    *(uint64_t*)0x7fff001fece0 = v4083;

    // 0x180bd54a3: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v4257;

    // 0x180bd54b4: mov qword ptr [rbp - 0x1b8], r14
    *(uint64_t*)0x7fff001fec78 = v4200;

    // 0x180bd54c8: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4308;

    // 0x180bd54cf: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4044;

    // 0x180bd551e: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4419;

    // 0x180bd552f: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4441;

    // 0x180bd55ab: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4580;

    // 0x180bd55dc: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4654;

    // 0x180bd55ef: cmp rax, rcx
    *(bytes<0>*)<sym> = v4686;

    // 0x180bd55f9: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180bd560b: cmp r10, rax
    *(bytes<0>*)<sym> = v4743;

    // 0x180bd561d: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4674;

    // 0x180bd5630: mov qword ptr [rbp - 0x318], rbx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v4818;

    // 0x180bd5637: cmp rbx, r9
    *(bytes<0>*)<sym> = v4818;

    // 0x180bd563e: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180bd5653: mov qword ptr [rbp - 0x310], r14
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v4882;

    // 0x180bd56d1: mov qword ptr [rbp - 0x210], r12
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xee;
    *(uint64_t*)0x7fff001fec20 = v2673;

    // 0x180bd5767: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v5235;

    // 0x180bd57c3: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v5322;

    // 0x180bd57d2: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5341;

    // 0x180bd57ee: cmp rdx, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v5364;

    // 0x180bd586d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x319b1d3339ff4bd1;

    // 0x180bd5880: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5275;

    // 0x180bd58b2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdf4459f45177212a;

    // 0x180bd58f4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x22a9bff113830d5b;

    // 0x180bd594f: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v5797;

    // 0x180bd59a8: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v5880;

    // 0x180bd59c3: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5922;

    // 0x180bd59e9: mov qword ptr [rbp - 0x208], rdx
    *(uint64_t*)0x7fff001fec28 = v5957;

    // 0x180bd59f3: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x51;
    *(uint8_t*)0x7fff001fec66 = 0x9c;
    *(uint8_t*)0x7fff001fec65 = 0x68;
    *(uint8_t*)0x7fff001fec64 = 0xaa;
    *(uint64_t*)0x7fff001fec60 = v5970;

    // 0x180bd5a02: mov qword ptr [rbp - 0x1c8], rbx
    *(uint8_t*)0x7fff001fec6f = 0xae;
    *(uint8_t*)0x7fff001fec6e = 0x64;
    *(uint8_t*)0x7fff001fec6d = 0x17;
    *(uint8_t*)0x7fff001fec6c = 0x54;
    *(uint64_t*)0x7fff001fec68 = v5991;

    // 0x180bd5a16: mov qword ptr [rbp - 0x2f8], r8
    *(uint8_t*)0x7fff001feb3f = 0xae;
    *(uint8_t*)0x7fff001feb3e = 0x64;
    *(uint8_t*)0x7fff001feb3d = 0xe6;
    *(uint8_t*)0x7fff001feb3c = 0xe2;
    *(uint8_t*)0x7fff001feb3b = 0x48;
    *(uint8_t*)0x7fff001feb3a = 0xb8;
    *(uint8_t*)0x7fff001feb39 = 0xaa;
    *(uint64_t*)0x7fff001feb38 = v6020;

    // 0x180bd5a21: mov qword ptr [rbp - 0x2f0], r9
    *(uint8_t*)0x7fff001feb47 = 0x51;
    *(uint8_t*)0x7fff001feb46 = 0x9b;
    *(uint8_t*)0x7fff001feb45 = 0x99;
    *(uint8_t*)0x7fff001feb44 = 0x1c;
    *(uint8_t*)0x7fff001feb43 = 0xb7;
    *(uint8_t*)0x7fff001feb42 = 0x67;
    *(uint8_t*)0x7fff001feb41 = 0x41;
    *(uint64_t*)0x7fff001feb40 = v6039;

    // 0x180bd5a37: mov dword ptr [rbp - 0x1fc], ebx
    *(uint8_t*)0x7fff001fec37 = 0xd3;
    *(uint8_t*)0x7fff001fec36 = 0x42;
    *(uint8_t*)0x7fff001fec35 = 0x9e;
    *(uint8_t*)0x7fff001fec34 = 0xdb;
    *(uint32_t*)0x7fff001fec34 = 0xd3429edb;

    // 0x180bd5a4a: mov qword ptr [rbp - 0x308], rdi
    *(uint8_t*)0x7fff001feb2f = 0xa2;
    *(uint8_t*)0x7fff001feb2e = 0x64;
    *(uint8_t*)0x7fff001feb2d = 0x25;
    *(uint8_t*)0x7fff001feb2c = 0x29;
    *(uint8_t*)0x7fff001feb2b = 0x3a;
    *(uint8_t*)0x7fff001feb2a = 0xb4;
    *(uint8_t*)0x7fff001feb29 = 0x26;
    *(uint64_t*)0x7fff001feb28 = v6092;

    // 0x180bd5a55: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x5d;
    *(uint8_t*)0x7fff001feb36 = 0x9c;
    *(uint8_t*)0x7fff001feb35 = 0x5a;
    *(uint8_t*)0x7fff001feb34 = 0xd5;
    *(uint8_t*)0x7fff001feb33 = 0xc5;
    *(uint8_t*)0x7fff001feb32 = 0x6b;
    *(uint8_t*)0x7fff001feb31 = 0xc5;
    *(uint64_t*)0x7fff001feb30 = v6111;

    // 0x180bd5ab8: cmp ax, si
    *(bytes<0>*)<sym> = 0xca06;

    // 0x180bd5ac1: cmp di, si
    *(bytes<0>*)<sym> = 0x940c;

    // 0x180bd5adf: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd5aef: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6351;

    // 0x180bd5b03: cmp r12w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd5b56: cmp r11w, cx
    *(bytes<0>*)<sym> = 0xd104;

    // 0x180bd5b61: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x2efc;

    // 0x180bd5b72: cmp r9w, cx
    *(bytes<0>*)<sym> = 0xa208;

    // 0x180bd5b80: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x2208;

    // 0x180bd5ba9: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd5baf: test dword ptr [rbp - 0x188], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd5bd2: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd5bde: cmp word ptr [rbp - 0x90], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd5c46: mov dword ptr [rbp - 0x178], eax
    *(uint32_t*)0x7fff001fecb8 = 0xcb64058d;

    // 0x180bd5c82: mov qword ptr [rbp - 0x2e8], rsi
    *(uint8_t*)0x7fff001feb4f = 0xad;
    *(uint8_t*)0x7fff001feb4e = 0xec;
    *(uint8_t*)0x7fff001feb4d = 0xd5;
    *(uint8_t*)0x7fff001feb4c = 0xa4;
    *(uint8_t*)0x7fff001feb4b = 0x27;
    *(uint8_t*)0x7fff001feb4a = 0x82;
    *(uint8_t*)0x7fff001feb49 = 0x1a;
    *(uint64_t*)0x7fff001feb48 = v6922;

    // 0x180bd5c8e: mov qword ptr [rbp - 0x2e0], rdi
    *(uint8_t*)0x7fff001feb57 = 0x52;
    *(uint8_t*)0x7fff001feb56 = 0x13;
    *(uint8_t*)0x7fff001feb55 = 0xaa;
    *(uint8_t*)0x7fff001feb54 = 0x5a;
    *(uint8_t*)0x7fff001feb53 = 0xd8;
    *(uint8_t*)0x7fff001feb52 = 0x9d;
    *(uint8_t*)0x7fff001feb51 = 0xd1;
    *(uint64_t*)0x7fff001feb50 = v6941;

    // 0x180bd5c98: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6884;

    // 0x180bd5cfc: cmp cx, bx
    *(bytes<0>*)<sym> = 0xca06;

    // 0x180bd5d05: cmp r9w, bx
    *(bytes<0>*)<sym> = 0xf600;

    // 0x180bd5d2d: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x38fa;

    // 0x180bd5d38: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v7191;

    // 0x180bd5d48: cmp r10w, r13w
    *(bytes<0>*)<sym> = 0xdf4c;

    // 0x180bd5da5: cmp dx, r12w
    *(bytes<0>*)<sym> = 0xd104;

    // 0x180bd5dae: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x2efc;

    // 0x180bd5dbd: cmp word ptr [rbp - 0x14], r12w
    *(bytes<0>*)<sym> = 0xeff0;

    // 0x180bd5dcb: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x6ff0;

    // 0x180bd5de6: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xffffe6f7;

    // 0x180bd5dec: test dword ptr [rbp - 0x70], 0x7fff
    *(bytes<0>*)<sym> = 0x66f7;

    // 0x180bd5e14: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x7bd4;

    // 0x180bd5e20: cmp word ptr [rbp - 8], r13w
    *(bytes<0>*)<sym> = 0x7bd4;

    // 0x180bd5e5e: mov dword ptr [rbp - 0x188], ecx
    *(uint8_t*)0x7fff001fecab = 0xfe;
    *(uint8_t*)0x7fff001fecaa = 0xf0;
    *(uint8_t*)0x7fff001feca9 = 0xaf;
    *(uint32_t*)0x7fff001feca8 = 0xfef0afa0;

    // 0x180bd5e96: mov dword ptr [rbp - 0x1a0], ebx
    *(uint32_t*)0x7fff001fec90 = 0x577e35fa;

    // 0x180bd5ec3: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x91;
    *(uint8_t*)0x7fff001feb5e = 0xec;
    *(uint8_t*)0x7fff001feb5d = 0x65;
    *(uint8_t*)0x7fff001feb5c = 0xa4;
    *(uint8_t*)0x7fff001feb5b = 0xa8;
    *(uint8_t*)0x7fff001feb5a = 0x9e;
    *(uint8_t*)0x7fff001feb59 = 0xaa;
    *(uint64_t*)0x7fff001feb58 = v7754;

    // 0x180bd5ecf: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x6e;
    *(uint8_t*)0x7fff001feb66 = 0x14;
    *(uint8_t*)0x7fff001feb65 = 0x1a;
    *(uint8_t*)0x7fff001feb64 = 0x5a;
    *(uint8_t*)0x7fff001feb63 = 0x57;
    *(uint8_t*)0x7fff001feb62 = 0x81;
    *(uint8_t*)0x7fff001feb61 = 0x41;
    *(uint64_t*)0x7fff001feb60 = v7773;

    // 0x180bd5f38: cmp di, r8w
    *(bytes<0>*)<sym> = 0xca06;

    // 0x180bd5f42: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd5f5c: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x2efc;

    // 0x180bd5f62: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x35fa;

    // 0x180bd5f6d: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v8033;

    // 0x180bd5f7b: cmp cx, r10w
    *(bytes<0>*)<sym> = 0xb4c0;

    // 0x180bd5fc9: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v8182;

    // 0x180bd5fd0: cmp word ptr [rbp - 8], r9w
    *(bytes<0>*)<sym> = 0xd104;

    // 0x180bd5fdb: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x2efc;

    // 0x180bd5ff1: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x2efc;

    // 0x180bd5ff7: test dword ptr [rbp - 0x28], 0x7fff
    *(bytes<0>*)<sym> = 0x2efc;

    // 0x180bd6008: cmp word ptr [rbp - 0x70], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd6014: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd603a: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0xe740;

    // 0x180bd6099: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = 0x11;
    *(uint8_t*)0x7fff001fee1e = 0x4e;
    *(uint8_t*)0x7fff001fee1d = 0x1a;
    *(uint8_t*)0x7fff001fee1c = 0x5e;
    *(uint32_t*)0x7fff001fee1c = 0x114e1a5e;

    // 0x180bd60de: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v8383;

    // 0x180bd60ea: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8548;

    // 0x180bd610b: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = 0xa2;
    *(uint8_t*)0x7fff001feb7e = 0x6c;
    *(uint8_t*)0x7fff001feb7d = 0xe5;
    *(uint8_t*)0x7fff001feb7c = 0xd9;
    *(uint8_t*)0x7fff001feb7b = 0xb7;
    *(uint8_t*)0x7fff001feb7a = 0x86;
    *(uint8_t*)0x7fff001feb79 = 0x16;
    *(uint64_t*)0x7fff001feb78 = v8619;

    // 0x180bd6117: mov qword ptr [rbp - 0x2b0], r8
    *(uint8_t*)0x7fff001feb87 = 0x5d;
    *(uint8_t*)0x7fff001feb86 = 0x93;
    *(uint8_t*)0x7fff001feb85 = 0x9a;
    *(uint8_t*)0x7fff001feb84 = 0x25;
    *(uint8_t*)0x7fff001feb83 = 0x48;
    *(uint8_t*)0x7fff001feb82 = 0x99;
    *(uint8_t*)0x7fff001feb81 = 0xd5;
    *(uint64_t*)0x7fff001feb80 = v8638;

    // 0x180bd6124: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8570;

    // 0x180bd616f: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd6184: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x4e75;

    // 0x180bd618d: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd619f: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v8869;

    // 0x180bd61b1: cmp bx, r12w
    *(bytes<0>*)<sym> = 0xe3a0;

    // 0x180bd61ec: mov dword ptr [rbp - 0xd0], ebx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180bd6204: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v9000;

    // 0x180bd6208: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd6213: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd6224: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd6232: test r10d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd6243: test dword ptr [rbp - 0xc8], 0x7fff
    *(bytes<0>*)<sym> = 0x37e8;

    // 0x180bd625a: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0xffffb7e8;

    // 0x180bd626c: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x1180;

    // 0x180bd6279: cmp cx, r12w
    *(bytes<0>*)<sym> = 0x1180;

    // 0x180bd62b8: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fecb3 = 0x64;
    *(uint8_t*)0x7fff001fecb2 = 0x57;
    *(uint8_t*)0x7fff001fecb1 = 0xc0;
    *(uint32_t*)0x7fff001fecb0 = 0x6457c045;

    // 0x180bd62ea: add qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x66;
    *(uint8_t*)0x7fff001fec2e = 0x5c;
    *(uint8_t*)0x7fff001fec2d = 0x2b;
    *(uint8_t*)0x7fff001fec2c = 0x2b;
    *(uint8_t*)0x7fff001fec2b = 0x46;
    *(uint8_t*)0x7fff001fec2a = 0xaf;
    *(uint8_t*)0x7fff001fec29 = 0x2a;
    *(uint64_t*)0x7fff001fec28 = 0x665c2b2b46af2a96;

    // 0x180bd6315: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0xdb;
    *(uint8_t*)0x7fff001feb96 = 0xc8;
    *(uint8_t*)0x7fff001feb95 = 0x8e;
    *(uint8_t*)0x7fff001feb94 = 0x8f;
    *(uint8_t*)0x7fff001feb93 = 0x63;
    *(uint8_t*)0x7fff001feb92 = 0x95;
    *(uint8_t*)0x7fff001feb91 = 0x7a;
    *(uint64_t*)0x7fff001feb90 = v9377;

    // 0x180bd6382: mov qword ptr [rbp - 0x2c0], r11
    *(uint8_t*)0x7fff001feb77 = 0xc5;
    *(uint8_t*)0x7fff001feb76 = 0x8d;
    *(uint8_t*)0x7fff001feb75 = 0x84;
    *(uint8_t*)0x7fff001feb74 = 0x30;
    *(uint8_t*)0x7fff001feb73 = 0xf7;
    *(uint8_t*)0x7fff001feb72 = 0xb7;
    *(uint8_t*)0x7fff001feb71 = 0xc3;
    *(uint64_t*)0x7fff001feb70 = v9491;

    // 0x180bd6452: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v9732;

    // 0x180bd646f: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v9765;

    // 0x180bd6486: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v9757;

    // 0x180bd6491: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xd9;
    *(uint8_t*)0x7fff001fed16 = 0xb;
    *(uint8_t*)0x7fff001fed15 = 0xc3;
    *(uint8_t*)0x7fff001fed14 = 0xe6;
    *(uint64_t*)0x7fff001fed10 = v9808;

    // 0x180bd64c9: and edi, r9d
    *(bytes<0>*)<sym> = t473;

    // 0x180bd64cf: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t474;
    *(uint8_t*)0x7fff001fecbe = t475;
    *(uint8_t*)0x7fff001fecbd = t476;
    *(uint8_t*)0x7fff001fecbc = t477;
    *(uint8_t*)0x7fff001fecbb = t478;
    *(uint8_t*)0x7fff001fecba = t479;
    *(uint8_t*)0x7fff001fecb9 = t480;
    *(uint64_t*)0x7fff001fecb8 = v9884;

    // 0x180bd64e0: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = t481;
    *(uint8_t*)0x7fff001feb6e = t482;
    *(uint8_t*)0x7fff001feb6d = t483;
    *(uint8_t*)0x7fff001feb6c = t484;
    *(uint8_t*)0x7fff001feb6b = t485;
    *(uint8_t*)0x7fff001feb6a = t486;
    *(uint8_t*)0x7fff001feb69 = t487;
    *(uint64_t*)0x7fff001feb68 = v9915;

    // 0x180bd65b5: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t488;
    *(uint8_t*)0x7fff001fee0e = t489;
    *(uint8_t*)0x7fff001fee0d = t490;
    *(uint8_t*)0x7fff001fee0c = t491;
    *(uint8_t*)0x7fff001fee0b = t492;
    *(uint8_t*)0x7fff001fee0a = t493;
    *(uint8_t*)0x7fff001fee09 = t494;
    *(uint64_t*)0x7fff001fee08 = v10159;

    // 0x180bd65cc: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t495;
    *(uint8_t*)0x7fff001fecde = t496;
    *(uint8_t*)0x7fff001fecdd = t497;
    *(uint8_t*)0x7fff001fecdc = t498;
    *(uint8_t*)0x7fff001fecdb = t499;
    *(uint8_t*)0x7fff001fecda = t500;
    *(uint8_t*)0x7fff001fecd9 = t501;
    *(uint64_t*)0x7fff001fecd8 = v10187;

    // 0x180bd65d9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10216;

    // 0x180bd6628: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5f618e521e1a7fe7;

    // 0x180bd665c: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10370;

    // 0x180bd666d: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001feb8f = 0xf1;
    *(uint8_t*)0x7fff001feb8e = 0x8b;
    *(uint8_t*)0x7fff001feb8d = 0x8d;
    *(uint8_t*)0x7fff001feb8c = 0x97;
    *(uint8_t*)0x7fff001feb8b = 0x6d;
    *(uint8_t*)0x7fff001feb8a = 0xfb;
    *(uint8_t*)0x7fff001feb89 = 0xca;
    *(uint64_t*)0x7fff001feb88 = v10401;

    // 0x180bd671e: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v10600;

    // 0x180bd673f: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10640;

    // 0x180bd6758: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t502;
    *(uint8_t*)0x7fff001fed1e = t503;
    *(uint8_t*)0x7fff001fed1d = t504;
    *(uint8_t*)0x7fff001fed1c = t505;
    *(uint8_t*)0x7fff001fed1b = t506;
    *(uint8_t*)0x7fff001fed1a = t507;
    *(uint8_t*)0x7fff001fed19 = t508;
    *(uint64_t*)0x7fff001fed18 = v10675;

    // 0x180bd6765: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10696;

    // 0x180bd67bc: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10798;

    // 0x180bd6846: mov qword ptr [rbp - 0x298], rdi
    *(uint8_t*)0x7fff001feb9f = 0x9b;
    *(uint8_t*)0x7fff001feb9e = 0x8e;
    *(uint8_t*)0x7fff001feb9d = 0x94;
    *(uint8_t*)0x7fff001feb9c = 0x30;
    *(uint8_t*)0x7fff001feb9b = 0x51;
    *(uint8_t*)0x7fff001feb9a = 0x66;
    *(uint8_t*)0x7fff001feb99 = 0xaf;
    *(uint64_t*)0x7fff001feb98 = v10934;

    // 0x180bd6879: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11033;

    // 0x180bd688e: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11057;

    // 0x180bd6898: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11075;

    // 0x180bd68a8: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t509;
    *(uint8_t*)0x7fff001fed56 = t510;
    *(uint8_t*)0x7fff001fed55 = t511;
    *(uint8_t*)0x7fff001fed54 = t512;
    *(uint8_t*)0x7fff001fed53 = t513;
    *(uint8_t*)0x7fff001fed52 = t514;
    *(uint8_t*)0x7fff001fed51 = t515;
    *(uint64_t*)0x7fff001fed50 = v10231;

    // 0x180bd69f4: and eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t516;

    // 0x180bd69fa: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t517;
    *(uint8_t*)0x7fff001fec7e = t518;
    *(uint8_t*)0x7fff001fec7d = t519;
    *(uint8_t*)0x7fff001fec7c = t520;
    *(uint8_t*)0x7fff001fec7b = t521;
    *(uint8_t*)0x7fff001fec7a = t522;
    *(uint8_t*)0x7fff001fec79 = t523;
    *(uint64_t*)0x7fff001fec78 = v11517;

    // 0x180bd6a30: mov qword ptr [rbp - 0x290], r8
    *(uint8_t*)0x7fff001feba7 = t524;
    *(uint8_t*)0x7fff001feba6 = t525;
    *(uint8_t*)0x7fff001feba5 = t526;
    *(uint8_t*)0x7fff001feba4 = t527;
    *(uint8_t*)0x7fff001feba3 = t528;
    *(uint8_t*)0x7fff001feba2 = t529;
    *(uint8_t*)0x7fff001feba1 = t530;
    *(uint64_t*)0x7fff001feba0 = v11588;

    // 0x180bd6a90: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = t531;
    *(uint8_t*)0x7fff001fecde = t532;
    *(uint8_t*)0x7fff001fecdd = t533;
    *(uint8_t*)0x7fff001fecdc = t534;
    *(uint8_t*)0x7fff001fecdb = t535;
    *(uint8_t*)0x7fff001fecda = t536;
    *(uint8_t*)0x7fff001fecd9 = t537;
    *(uint64_t*)0x7fff001fecd8 = v11744;

    // 0x180bd6aba: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v11790;

    // 0x180bd6b1a: mov qword ptr [rbp - 0x288], r8
    *(uint8_t*)0x7fff001febaf = 0x1f;
    *(uint8_t*)0x7fff001febae = 0x75;
    *(uint8_t*)0x7fff001febad = 0xaa;
    *(uint8_t*)0x7fff001febac = 0xf4;
    *(uint8_t*)0x7fff001febab = 0x2a;
    *(uint8_t*)0x7fff001febaa = 0xa;
    *(uint8_t*)0x7fff001feba9 = 0xea;
    *(uint64_t*)0x7fff001feba8 = v11912;

    // 0x180bd6b2e: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x3d;
    *(uint8_t*)0x7fff001febb6 = 0xe8;
    *(uint8_t*)0x7fff001febb5 = 0x4f;
    *(uint8_t*)0x7fff001febb4 = 0xbb;
    *(uint8_t*)0x7fff001febb3 = 0x43;
    *(uint8_t*)0x7fff001febb2 = 0x51;
    *(uint8_t*)0x7fff001febb1 = 0xde;
    *(uint64_t*)0x7fff001febb0 = v11932;

    // 0x180bd6b6d: and r11d, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x180bd6ba3: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t539;
    *(uint8_t*)0x7fff001fedc6 = t540;
    *(uint8_t*)0x7fff001fedc5 = t541;
    *(uint8_t*)0x7fff001fedc4 = t542;
    *(uint8_t*)0x7fff001fedc3 = t543;
    *(uint8_t*)0x7fff001fedc2 = t544;
    *(uint8_t*)0x7fff001fedc1 = t545;
    *(uint64_t*)0x7fff001fedc0 = v12052;

    // 0x180bd6bed: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t546;
    *(uint8_t*)0x7fff001fec76 = t547;
    *(uint8_t*)0x7fff001fec75 = t548;
    *(uint8_t*)0x7fff001fec74 = t549;
    *(uint8_t*)0x7fff001fec73 = t550;
    *(uint8_t*)0x7fff001fec72 = t551;
    *(uint8_t*)0x7fff001fec71 = t552;
    *(uint64_t*)0x7fff001fec70 = v12134;

    // 0x180bd6c0c: cmp r10, rbx
    *(bytes<0>*)<sym> = t553;

    // 0x180bd6c0f: adc eax, esi
    *(bytes<0>*)<sym> = t554;

    // 0x180bd6c1e: cmp r10, r9
    *(bytes<0>*)<sym> = t555;

    // 0x180bd6c21: sbb eax, r11d
    *(bytes<0>*)<sym> = t556;

    // 0x180bd6c9c: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t557;
    *(uint8_t*)0x7fff001fec86 = t558;
    *(uint8_t*)0x7fff001fec85 = t559;
    *(uint8_t*)0x7fff001fec84 = t560;
    *(uint8_t*)0x7fff001fec83 = t561;
    *(uint8_t*)0x7fff001fec82 = t562;
    *(uint8_t*)0x7fff001fec81 = t563;
    *(uint64_t*)0x7fff001fec80 = v12346;

    // 0x180bd6d32: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = t564;
    *(uint8_t*)0x7fff001febbe = t565;
    *(uint8_t*)0x7fff001febbd = t566;
    *(uint8_t*)0x7fff001febbc = t567;
    *(uint8_t*)0x7fff001febbb = t568;
    *(uint8_t*)0x7fff001febba = t569;
    *(uint8_t*)0x7fff001febb9 = t570;
    *(uint64_t*)0x7fff001febb8 = v12546;

    // 0x180bd6d68: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = t571;
    *(uint8_t*)0x7fff001febc6 = t572;
    *(uint8_t*)0x7fff001febc5 = t573;
    *(uint8_t*)0x7fff001febc4 = t574;
    *(uint8_t*)0x7fff001febc3 = t575;
    *(uint8_t*)0x7fff001febc2 = t576;
    *(uint8_t*)0x7fff001febc1 = t577;
    *(uint64_t*)0x7fff001febc0 = v12622;

    // 0x180bd6da9: mov qword ptr [rbp - 0x268], r10
    *(uint8_t*)0x7fff001febcf = t578;
    *(uint8_t*)0x7fff001febce = t579;
    *(uint8_t*)0x7fff001febcd = t580;
    *(uint8_t*)0x7fff001febcc = t581;
    *(uint8_t*)0x7fff001febcb = t582;
    *(uint8_t*)0x7fff001febca = t583;
    *(uint8_t*)0x7fff001febc9 = t584;
    *(uint64_t*)0x7fff001febc8 = v12693;

    // 0x180bd6db9: add qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t585;
    *(uint8_t*)0x7fff001fec86 = t586;
    *(uint8_t*)0x7fff001fec85 = t587;
    *(uint8_t*)0x7fff001fec84 = t588;
    *(uint8_t*)0x7fff001fec83 = t589;
    *(uint8_t*)0x7fff001fec82 = t590;
    *(uint8_t*)0x7fff001fec81 = t591;
    *(uint64_t*)0x7fff001fec80 = t208;

    // 0x180bd6dda: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t592;
    *(uint8_t*)0x7fff001febd6 = t593;
    *(uint8_t*)0x7fff001febd5 = t594;
    *(uint8_t*)0x7fff001febd4 = t595;
    *(uint8_t*)0x7fff001febd3 = t596;
    *(uint8_t*)0x7fff001febd2 = t597;
    *(uint8_t*)0x7fff001febd1 = t598;
    *(uint64_t*)0x7fff001febd0 = v12768;

    // 0x180bd6e1f: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v12813;

    // 0x180bd6e27: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v12850;

    // 0x180bd6e3f: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v12895;

    // 0x180bd6e85: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v13022;

    // 0x180bd6e9f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13081;

    // 0x180bd6f0a: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v13247;

    // 0x180bd6f1f: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v13264;

    // 0x180bd6f3e: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x3e35fa;

    // 0x180bd6f61: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v13351;

    // 0x180bd6f65: and dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0x3c6bf4;

    // 0x180bd6f72: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13383;

    // 0x180bd6f86: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v13415;

    // 0x180bd6f8d: and dword ptr [rbp - 0x160], edx
    *(uint32_t*)0x7fff001fecd0 = 0x3c6bf4;

    // 0x180bd6f9a: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v13447;

    // 0x180bd6fa7: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v13477;

    // 0x180bd6fc5: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13523;

    // 0x180bd6fd6: mov dword ptr [rbp - 0x1f4], ebx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x36;
    *(uint8_t*)0x7fff001fec3d = 0x16;
    *(uint8_t*)0x7fff001fec3c = 0x38;
    *(uint32_t*)0x7fff001fec3c = 0x361638;

    // 0x180bd6fde: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v13569;

    // 0x180bd6fec: mov dword ptr [rbp - 0x1f8], edx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x180bd6ffb: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x1;
    *(uint64_t*)0x7fff001fecf0 = v13609;

    // 0x180bd700f: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x1;
    *(uint64_t*)0x7fff001fec90 = v13629;

    // 0x180bd7030: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x1;
    *(uint64_t*)0x7fff001fed00 = v13669;

    // 0x180bd703f: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13689;

    // 0x180bd7045: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xffc1ca06;

    // 0x180bd704e: mov dword ptr [rbp - 0x198], edx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x180bd705d: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13651;

    // 0x180bd706c: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13658;

    // 0x180bd7079: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v13795;

    // 0x180bd708b: mov qword ptr [rbp - 0x248], r10
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x1;
    *(uint64_t*)0x7fff001febe8 = v13816;

    // 0x180bd709b: cmp dword ptr [rbp - 0x28], r13d
    *(bytes<0>*)<sym> = 0x1ca06;

    // 0x180bd70a2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13851;

    // 0x180bd70c3: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd70da: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0xffc1ca06;

    // 0x180bd70e1: mov dword ptr [rbp - 0x168], esi
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x180bd70fc: mov qword ptr [r12 + r14], r10
    *(uint64_t*)0x7fff001fec08 = v13952;

    // 0x180bd710e: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x1;
    *(uint64_t*)0x7fff001febf8 = v13983;

    // 0x180bd711c: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x1;
    *(uint64_t*)0x7fff001febf0 = v14006;

    // 0x180bd712e: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0xffc3940c;

    // 0x180bd7134: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14051;

    // 0x180bd7148: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x1ca06;

    // 0x180bd714e: mov dword ptr [rbp - 0x170], edx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x1;

    // 0x180bd7156: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd715c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14107;

    // 0x180bd718e: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14034;

    // 0x180bd719d: mov dword ptr [rbp - 0x1d0], ebx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x2;
    *(uint32_t*)0x7fff001fec60 = 0x2bb;

    // 0x180bd71a9: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x2;
    *(uint64_t*)0x7fff001fec00 = v14160;

    // 0x180bd71ba: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v14217;

    // 0x180bd71c8: mov dword ptr [rbp - 0x1c8], edi
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x2;
    *(uint32_t*)0x7fff001fec68 = 0x2bb;

    // 0x180bd71d3: mov dword ptr [rbp - 0x1f0], edi
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x180bd71e2: cmp dword ptr [rbp - 0x110], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd71ed: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180bd71f2: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = 0xffc3940c;

    // 0x180bd71fa: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v14308;

    // 0x180bd7237: mov dword ptr [rbp - 0x110], esi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180bd7246: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x2;
    *(uint64_t*)0x7fff001fecd0 = v14412;

    // 0x180bd7254: mov dword ptr [rbp - 0x1e8], edi
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x1;
    *(uint8_t*)0x7fff001fec48 = 0x5d;
    *(uint32_t*)0x7fff001fec48 = 0x15d;

    // 0x180bd725c: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x1;
    *(uint8_t*)0x7fff001fec44 = 0x5d;
    *(uint32_t*)0x7fff001fec44 = 0x15d;

    // 0x180bd726a: cmp dword ptr [rbp - 0x10c], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd7273: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180bd7282: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd7288: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14503;

    // 0x180bd7312: mov dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x2;
    *(uint8_t*)0x7fff001fed80 = 0xbb;
    *(uint32_t*)0x7fff001fed80 = 0x2bb;

    // 0x180bd7321: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14689;

    // 0x180bd732c: mov dword ptr [rbp - 0x1e4], esi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x2;
    *(uint8_t*)0x7fff001fec4c = 0xbb;
    *(uint32_t*)0x7fff001fec4c = 0x2bb;

    // 0x180bd7336: mov dword ptr [rbp - 0x10c], ebx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180bd7345: cmp edx, dword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = 0xffcbb18b;

    // 0x180bd734e: mov dword ptr [rbp - 0xd8], ebx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180bd7356: cmp edx, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd7360: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180bd7374: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14798;

    // 0x180bd73d5: mov dword ptr [rbp - 0xac], ebx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180bd73dd: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v14941;

    // 0x180bd73fb: mov dword ptr [rbp - 0x1dc], r15d
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x180bd7406: mov dword ptr [rbp - 0xf0], esi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180bd7479: mov dword ptr [rbp - 0x1e0], esi
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x2;
    *(uint8_t*)0x7fff001fec50 = 0xff;
    *(uint32_t*)0x7fff001fec50 = 0x2ff;

    // 0x180bd7488: cmp r9d, dword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = 0xfff7e800;

    // 0x180bd7493: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180bd750b: mov dword ptr [rbp - 0x50], r14d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180bd752d: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x1;
    *(uint32_t*)0x7fff001fee20 = 0x190;

    // 0x180bd7532: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x1;
    *(uint32_t*)0x7fff001fed18 = 0x190;

    // 0x180bd7540: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0xff;

    // 0x180bd754c: cmp esi, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x452c3;

    // 0x180bd7564: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xffff7b7e;

    // 0x180bd756d: mov dword ptr [rbp - 0x120], edi
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180bd759c: mov dword ptr [rbp - 0x5c], esi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x2;
    *(uint8_t*)0x7fff001fedd4 = 0xf0;
    *(uint32_t*)0x7fff001fedd4 = 0x2f0;

    // 0x180bd75a6: mov dword ptr [rbp - 0x128], edi
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x1;
    *(uint32_t*)0x7fff001fed08 = 0x10e;

    // 0x180bd75b3: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x43;
    *(uint8_t*)0x7fff001fecea = 0xb5;
    *(uint8_t*)0x7fff001fece9 = 0x91;
    *(uint64_t*)0x7fff001fece8 = v15579;

    // 0x180bd75cc: cmp dword ptr [rbp - 8], r9d
    *(bytes<0>*)<sym> = 0xfffffea3;

    // 0x180bd75e9: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180bd75f8: cmp esi, dword ptr [rbp - 0x230]
    *(bytes<0>*)<sym> = 0xfffffea2;

    // 0x180bd7620: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd763c: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180bd7660: cmp esi, r11d
    *(bytes<0>*)<sym> = 0xfffffea3;

    // 0x180bd7669: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180bd766e: cmp dword ptr [rbp - 0x1d0], 0
    *(bytes<0>*)<sym> = 0x2bb;

    // 0x180bd767c: cmp esi, dword ptr [rbp - 0x1c8]
    *(bytes<0>*)<sym> = 0xfffffd45;

    // 0x180bd76c1: cmp esi, r13d
    *(bytes<0>*)<sym> = 0xfffffea2;

    // 0x180bd76c9: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180bd76ce: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd76d7: cmp dword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd76f5: cmp dword ptr [rbp - 0x1f8], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd771c: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd7728: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180bd772d: cmp dword ptr [rbp - 0x10c], r13d
    *(bytes<0>*)<sym> = 0xfffffd45;

    // 0x180bd773a: cmp dword ptr [rbp - 0xb0], 0
    *(bytes<0>*)<sym> = 0x2bb;

    // 0x180bd7754: cmp dword ptr [rbp - 0x248], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd7772: mov dword ptr [rsi + rcx], r9d
    *(uint32_t*)0x7fff001fec08 = 0x6457c045;

    // 0x180bd7788: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd779a: cmp dword ptr [rbp - 0xf0], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd77a7: cmp dword ptr [rbp - 0xac], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd77c4: add dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x1;
    *(uint32_t*)0x7fff001fec88 = 0x16f;

    // 0x180bd77de: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffffe91;

    // 0x180bd77f6: mov qword ptr [r13 + rcx], rdx
    *(uint8_t*)0x7fff001fec0f = 0xdb;
    *(uint8_t*)0x7fff001fec0e = 0xc8;
    *(uint8_t*)0x7fff001fec0d = 0x8e;
    *(uint8_t*)0x7fff001fec0c = 0x8f;
    *(uint8_t*)0x7fff001fec0b = 0x63;
    *(uint8_t*)0x7fff001fec0a = 0x95;
    *(uint8_t*)0x7fff001fec09 = 0x7a;
    *(uint64_t*)0x7fff001fec08 = v16305;

    // 0x180bd7800: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd7808: cmp dword ptr [rbp - 0x50], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd7819: cmp dword ptr [rbp - 0xa0], edi
    *(bytes<0>*)<sym> = 0xfffffe00;

    // 0x180bd782b: add dword ptr [rbp - 0xe8], r13d
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x2;
    *(uint32_t*)0x7fff001fed48 = 0x200;

    // 0x180bd7850: cmp dword ptr [rbp - 0x128], edi
    *(bytes<0>*)<sym> = 0xfffffe1e;

    // 0x180bd7886: cmp edi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x1f1;

    // 0x180bd78a5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t599;
    *(uint8_t*)0x7fff001fedde = t600;
    *(uint8_t*)0x7fff001feddd = t601;
    *(uint8_t*)0x7fff001feddc = t602;
    *(uint8_t*)0x7fff001feddb = t603;
    *(uint8_t*)0x7fff001fedda = t604;
    *(uint8_t*)0x7fff001fedd9 = t605;
    *(uint64_t*)0x7fff001fedd8 = v16589;

    // 0x180bd78b0: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t599;
    *(uint8_t*)0x7fff001fee46 = t600;
    *(uint8_t*)0x7fff001fee45 = t601;
    *(uint8_t*)0x7fff001fee44 = t602;
    *(uint8_t*)0x7fff001fee43 = t603;
    *(uint8_t*)0x7fff001fee42 = t604;
    *(uint8_t*)0x7fff001fee41 = t605;
    *(uint64_t*)0x7fff001fee40 = v16589;

    // 0x180bd78ba: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t606;
    *(uint8_t*)0x7fff001fee7e = t607;
    *(uint8_t*)0x7fff001fee7d = t608;
    *(uint8_t*)0x7fff001fee7c = t609;
    *(uint8_t*)0x7fff001fee7b = t610;
    *(uint8_t*)0x7fff001fee7a = t611;
    *(uint8_t*)0x7fff001fee79 = t612;
    *(uint64_t*)0x7fff001fee78 = v16615;

    // 0x180bd78c5: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t613;
    *(uint8_t*)0x7fff001feebe = t614;
    *(uint8_t*)0x7fff001feebd = t615;
    *(uint8_t*)0x7fff001feebc = t616;
    *(uint8_t*)0x7fff001feebb = t617;
    *(uint8_t*)0x7fff001feeba = t618;
    *(uint8_t*)0x7fff001feeb9 = t619;
    *(uint64_t*)0x7fff001feeb8 = v16628;

    // 0x180bd78d0: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t620;
    *(uint8_t*)0x7fff001feec6 = t621;
    *(uint8_t*)0x7fff001feec5 = t622;
    *(uint8_t*)0x7fff001feec4 = t623;
    *(uint8_t*)0x7fff001feec3 = t624;
    *(uint8_t*)0x7fff001feec2 = t625;
    *(uint8_t*)0x7fff001feec1 = t626;
    *(uint64_t*)0x7fff001feec0 = v16641;

    // 0x180bd78de: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t627;
    *(uint8_t*)0x7fff001fef36 = t628;
    *(uint8_t*)0x7fff001fef35 = t629;
    *(uint8_t*)0x7fff001fef34 = t630;
    *(uint8_t*)0x7fff001fef33 = t631;
    *(uint8_t*)0x7fff001fef32 = t632;
    *(uint8_t*)0x7fff001fef31 = t633;
    *(uint64_t*)0x7fff001fef30 = v16654;

    // 0x180bd78ec: mov qword ptr [rax + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t634;
    *(uint8_t*)0x7fff001fef3e = t635;
    *(uint8_t*)0x7fff001fef3d = t636;
    *(uint8_t*)0x7fff001fef3c = t637;
    *(uint8_t*)0x7fff001fef3b = t638;
    *(uint8_t*)0x7fff001fef3a = t639;
    *(uint8_t*)0x7fff001fef39 = t640;
    *(uint64_t*)0x7fff001fef38 = v16667;

    // 0x180bd78fd: mov qword ptr [rax + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t641;
    *(uint8_t*)0x7fff001fef66 = t642;
    *(uint8_t*)0x7fff001fef65 = t643;
    *(uint8_t*)0x7fff001fef64 = t644;
    *(uint8_t*)0x7fff001fef63 = t645;
    *(uint8_t*)0x7fff001fef62 = t646;
    *(uint8_t*)0x7fff001fef61 = t647;
    *(uint64_t*)0x7fff001fef60 = v16688;

    // 0x180bd7950: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t648;
    *(uint8_t*)0x7fff001fedbe = t649;
    *(uint8_t*)0x7fff001fedbd = t650;
    *(uint8_t*)0x7fff001fedbc = t651;
    *(uint8_t*)0x7fff001fedbb = t652;
    *(uint8_t*)0x7fff001fedba = t653;
    *(uint8_t*)0x7fff001fedb9 = t654;
    *(uint64_t*)0x7fff001fedb8 = v16758;

    // 0x180bd7a4f: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t655;
    *(uint8_t*)0x7fff001fefb6 = t656;
    *(uint8_t*)0x7fff001fefb5 = t657;
    *(uint8_t*)0x7fff001fefb4 = t658;
    *(uint8_t*)0x7fff001fefb3 = t659;
    *(uint8_t*)0x7fff001fefb2 = t660;
    *(uint8_t*)0x7fff001fefb1 = t661;
    *(uint64_t*)0x7fff001fefb0 = v17066;

    // 0x180bd7bec: mov qword ptr [r11 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t662;
    *(uint8_t*)0x7fff001fefbe = t663;
    *(uint8_t*)0x7fff001fefbd = t664;
    *(uint8_t*)0x7fff001fefbc = t665;
    *(uint8_t*)0x7fff001fefbb = t666;
    *(uint8_t*)0x7fff001fefba = t667;
    *(uint8_t*)0x7fff001fefb9 = t668;
    *(uint64_t*)0x7fff001fefb8 = v17548;

    // 0x180bd7cdb: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t669;
    *(uint8_t*)0x7fff001fefde = t670;
    *(uint8_t*)0x7fff001fefdd = t671;
    *(uint8_t*)0x7fff001fefdc = t672;
    *(uint8_t*)0x7fff001fefdb = t673;
    *(uint8_t*)0x7fff001fefda = t674;
    *(uint8_t*)0x7fff001fefd9 = t675;
    *(uint64_t*)0x7fff001fefd8 = v17839;

    // 0x180bd7d18: mov qword ptr [r11 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t676;
    *(uint8_t*)0x7fff001fefe6 = t677;
    *(uint8_t*)0x7fff001fefe5 = t678;
    *(uint8_t*)0x7fff001fefe4 = t679;
    *(uint8_t*)0x7fff001fefe3 = t680;
    *(uint8_t*)0x7fff001fefe2 = t681;
    *(uint8_t*)0x7fff001fefe1 = t682;
    *(uint64_t*)0x7fff001fefe0 = v17894;

    // 0x1803b8950: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x1803b8955;

    // 0x1803b895d: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x1803b8962;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t683;
    *(uint8_t*)0x7fff001feff6 = t684;
    *(uint8_t*)0x7fff001feff5 = t685;
    *(uint8_t*)0x7fff001feff4 = t686;
    *(uint8_t*)0x7fff001feff3 = t687;
    *(uint8_t*)0x7fff001feff2 = t688;
    *(uint8_t*)0x7fff001feff1 = t689;
    *(uint64_t*)0x7fff001feff0 = v18197;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t690;
    *(uint8_t*)0x7fff001fefee = t691;
    *(uint8_t*)0x7fff001fefed = t692;
    *(uint8_t*)0x7fff001fefec = t693;
    *(uint8_t*)0x7fff001fefeb = t694;
    *(uint8_t*)0x7fff001fefea = t695;
    *(uint8_t*)0x7fff001fefe9 = t696;
    *(uint64_t*)0x7fff001fefe8 = v18201;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t697;
    *(uint8_t*)0x7fff001fefe6 = t698;
    *(uint8_t*)0x7fff001fefe5 = t699;
    *(uint8_t*)0x7fff001fefe4 = t700;
    *(uint8_t*)0x7fff001fefe3 = t701;
    *(uint8_t*)0x7fff001fefe2 = t702;
    *(uint8_t*)0x7fff001fefe1 = t703;
    *(uint64_t*)0x7fff001fefe0 = v18217;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t704;
    *(uint8_t*)0x7fff001fefde = t705;
    *(uint8_t*)0x7fff001fefdd = t706;
    *(uint8_t*)0x7fff001fefdc = t707;
    *(uint8_t*)0x7fff001fefdb = t708;
    *(uint8_t*)0x7fff001fefda = t709;
    *(uint8_t*)0x7fff001fefd9 = t710;
    *(uint64_t*)0x7fff001fefd8 = v18175;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t711;
    *(uint8_t*)0x7fff001fefd6 = t712;
    *(uint8_t*)0x7fff001fefd5 = t713;
    *(uint8_t*)0x7fff001fefd4 = t714;
    *(uint8_t*)0x7fff001fefd3 = t715;
    *(uint8_t*)0x7fff001fefd2 = t716;
    *(uint8_t*)0x7fff001fefd1 = t717;
    *(uint64_t*)0x7fff001fefd0 = v18209;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x58da44c34a109bea: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t718;
    *(uint8_t*)0xfacaab2f834a723c = t718;

    // 0x58da44c34a109bec: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t719;
    *(uint8_t*)0xfacaab2f834a723c = t719;

    // 0x58da44c34a109bee: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t720;
    *(uint8_t*)0xfacaab2f834a723c = t720;

    // 0x58da44c34a109bf0: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t721;
    *(uint8_t*)0xfacaab2f834a723c = t721;

    // 0x58da44c34a109bf2: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t722;
    *(uint8_t*)0xfacaab2f834a723c = t722;

    // 0x58da44c34a109bf4: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t723;
    *(uint8_t*)0xfacaab2f834a723c = t723;

    // 0x58da44c34a109bf6: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t724;
    *(uint8_t*)0xfacaab2f834a723c = t724;

    // 0x58da44c34a109bf8: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t725;
    *(uint8_t*)0xfacaab2f834a723c = t725;

    // 0x58da44c34a109bfa: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t726;
    *(uint8_t*)0xfacaab2f834a723c = t726;

    // 0x58da44c34a109bfc: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t727;
    *(uint8_t*)0xfacaab2f834a723c = t727;

    // 0x58da44c34a109bfe: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t728;
    *(uint8_t*)0xfacaab2f834a723c = t728;

    // 0x58da44c34a109c00: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t729;
    *(uint8_t*)0xfacaab2f834a723c = t729;

    // 0x58da44c34a109c02: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t730;
    *(uint8_t*)0xfacaab2f834a723c = t730;

    // 0x58da44c34a109c04: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t731;
    *(uint8_t*)0xfacaab2f834a723c = t731;

    // 0x58da44c34a109c06: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t732;
    *(uint8_t*)0xfacaab2f834a723c = t732;

    // 0x58da44c34a109c08: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t733;
    *(uint8_t*)0xfacaab2f834a723c = t733;

    // 0x58da44c34a109c0a: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t734;
    *(uint8_t*)0xfacaab2f834a723c = t734;

    // 0x58da44c34a109c0c: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t735;
    *(uint8_t*)0xfacaab2f834a723c = t735;

    // 0x58da44c34a109c0e: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t736;
    *(uint8_t*)0xfacaab2f834a723c = t736;

    // 0x58da44c34a109c10: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t737;
    *(uint8_t*)0xfacaab2f834a723c = t737;

    // 0x58da44c34a109c12: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t738;
    *(uint8_t*)0xfacaab2f834a723c = t738;

    // 0x58da44c34a109c14: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t739;
    *(uint8_t*)0xfacaab2f834a723c = t739;

    // 0x58da44c34a109c16: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t740;
    *(uint8_t*)0xfacaab2f834a723c = t740;

    // 0x58da44c34a109c18: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t741;
    *(uint8_t*)0xfacaab2f834a723c = t741;

    // 0x58da44c34a109c1a: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t742;
    *(uint8_t*)0xfacaab2f834a723c = t742;

    // 0x58da44c34a109c1c: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t743;
    *(uint8_t*)0xfacaab2f834a723c = t743;

    // 0x58da44c34a109c1e: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t744;
    *(uint8_t*)0xfacaab2f834a723c = t744;

    // 0x58da44c34a109c20: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t745;
    *(uint8_t*)0xfacaab2f834a723c = t745;

    // 0x58da44c34a109c22: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t746;
    *(uint8_t*)0xfacaab2f834a723c = t746;

    // 0x58da44c34a109c24: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t747;
    *(uint8_t*)0xfacaab2f834a723c = t747;

    // 0x58da44c34a109c26: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t748;
    *(uint8_t*)0xfacaab2f834a723c = t748;

    // 0x58da44c34a109c28: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t749;
    *(uint8_t*)0xfacaab2f834a723c = t749;

    // 0x58da44c34a109c2a: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t750;
    *(uint8_t*)0xfacaab2f834a723c = t750;

    // 0x58da44c34a109c2c: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t751;
    *(uint8_t*)0xfacaab2f834a723c = t751;

    // 0x58da44c34a109c2e: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t752;
    *(uint8_t*)0xfacaab2f834a723c = t752;

    // 0x58da44c34a109c30: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t753;
    *(uint8_t*)0xfacaab2f834a723c = t753;

    // 0x58da44c34a109c32: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t754;
    *(uint8_t*)0xfacaab2f834a723c = t754;

    // 0x58da44c34a109c34: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t755;
    *(uint8_t*)0xfacaab2f834a723c = t755;

    // 0x58da44c34a109c36: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t756;
    *(uint8_t*)0xfacaab2f834a723c = t756;

    // 0x58da44c34a109c38: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t757;
    *(uint8_t*)0xfacaab2f834a723c = t757;

    // 0x58da44c34a109c3a: add byte ptr [rax], al
    *(uint8_t*)0xfacaab2f834a723c = t758;
    *(uint8_t*)0xfacaab2f834a723c = t758;
```
