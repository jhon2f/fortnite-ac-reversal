# Devirtualized pseudocode — chain driver_140422d2a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140422d2a` |
| seed | `0x8d3f82cfb9be6a1d` |
| insns_emulated | `4000` |
| expected_insns | `2175` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2538e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2052 |
| raw mem_writes | 5423 |
| stmts after lifting | 4103 |
| constant-only writes before fold | 2348 |
| constant-only writes after fold  | 2348 |
| byte-stores coalesced | 204 |
| stmts killed by DCE | 1735 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25390
```

## CSE common sub-expressions

```
    t1 = (v2907 - v2861)
    t2 = (v2909 - v2822)
    t3 = (v2936 + v2928)
    t4 = (v2822 + v2861)
    t5 = (v2983 + v2979)
    t6 = (v2861 - v3153)
    t7 = (v3189 + v3155)
    t8 = (v3204 + v3196)
    t9 = (v3996 + v4003)
   t10 = (v4013 + v4005)
   t11 = (v4025 + v4003)
   t12 = (v4040 + v4032)
   t13 = (v4245 - v2861)
   t14 = (v4272 - v4265)
   t15 = (v4280 + v4288)
   t16 = (v4616 + v3155)
   t17 = (v4631 + v4623)
   t18 = (v4290 - v4656)
   t19 = (v4688 - v4656)
   t20 = (v4690 - v4265)
   t21 = (v4706 + v4714)
   t22 = (v4265 + v2861)
   t23 = (v4724 + v4656)
   t24 = (v5596 ^ v5592)
   t25 = (v5598 * v5592)
   t26 = (v5609 >> 0x3c)
   t27 = (v5618 >> 0x6)
   t28 = zext<?>(v5631)
   t29 = (v5624 >> (zext<64>(extract<7:0>(v5611)) & 0x3f))
   t30 = (v5634 ^ v5605)
   t31 = (v5653 * v5592)
   t32 = (v5666 ^ v5664)
   t33 = (v5668 * v5664)
   t34 = (v5679 >> 0x3c)
   t35 = (v5688 >> 0x6)
   t36 = zext<?>(v5699)
   t37 = (v5692 >> (zext<64>(extract<7:0>(v5681)) & 0x3f))
   t38 = (v5702 ^ v5675)
   t39 = (v5709 * v5664)
   t40 = (v5660 ^ v5716)
   t41 = (v5727 ^ v5720)
   t42 = (v5738 ^ v5736)
   t43 = (v5740 * v5736)
   t44 = (v5751 >> 0x3c)
   t45 = (v5760 >> 0x6)
   t46 = zext<?>(v5771)
   t47 = (v5764 >> (zext<64>(extract<7:0>(v5753)) & 0x3f))
   t48 = (v5774 ^ v5747)
   t49 = (v5781 * v5736)
   t50 = (v5788 ^ v5716)
   t51 = (v5799 ^ v5792)
   t52 = (v5801 | v5729)
   t53 = (v5817 ^ v5815)
   t54 = (v5819 * v5815)
   t55 = (v5830 >> 0x3c)
   t56 = (v5839 >> 0x6)
   t57 = zext<?>(v5852)
   t58 = (v5845 >> (zext<64>(extract<7:0>(v5832)) & 0x3f))
   t59 = (v5855 ^ v5841)
   t60 = (v5862 * v5815)
   t61 = (v5869 ^ v5716)
   t62 = (v5880 ^ v5873)
   t63 = (v5882 | v5808)
   t64 = concat(0x0, ((v5943 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v5947)
   t66 = (v7028 - v7016)
   t67 = (v7043 + v7035)
   t68 = (v7062 * v7064)
   t69 = (v7064 - v7016)
   t70 = (v7070 + v7055)
   t71 = (v7198 + v7190)
   t72 = (v7066 - v7016)
   t73 = (v7248 + v7240)
   t74 = (v7298 - v7305)
   t75 = (v7315 + v7307)
   t76 = (v7337 * v7339)
   t77 = (v7339 - v7329)
   t78 = (v7341 - v7329)
   t79 = (v7406 - v7413)
   t80 = (v7423 + v7415)
   t81 = (v7445 - v7437)
   t82 = (v7601 & 0xffffffffffffff00)
   t83 = (v7610 | v7603)
   t84 = (v7599 - v7612)
   t85 = (v7627 + v7612)
   t86 = -(v7631)
   t87 = (v7732 - v7649)
   t88 = (v8354 * v8339)
   t89 = zext<?>(v8362)
   t90 = zext<?>(v8365)
   t91 = zext<?>(v8375)
   t92 = zext<?>(v8378)
   t93 = (v8386 >> 0x1c)
   t94 = zext<?>(v8395)
   t95 = zext<?>(v8398)
   t96 = concat(0x0, ((v8422 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v8430)
   t98 = (v8433 << 0x1c)
   t99 = (v8379 | v8435)
  t100 = (v8449 >> 0x38)
  t101 = concat(extract<63:8>(v8431), ((v8474 == 1) ? 0x1 : 0x0))
  t102 = concat(0x0, (((v8422 == 1) ? 0x1 : 0x0) & ((v8474 == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, ((((v8422 == 1) ? 0x1 : 0x0) & ((v8474 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8462)))
  t104 = zext<?>(v8494)
  t105 = (v8495 << 0x38)
  t106 = (v8442 & v8504)
  t107 = (v8506 | v8497)
  t108 = (v8622 - v8618)
  t109 = (v8632 - v8609)
  t110 = (v8642 + v8634)
  t111 = (v8609 + v8618)
  t112 = (v8667 + v8663)
  t113 = (v8696 - v8513)
  t114 = zext<?>(v8721)
  t115 = zext<?>(v8726)
  t116 = zext<?>(v8742)
  t117 = (v8743 << 0x1c)
  t118 = (v8727 | v8753)
  t119 = zext<?>(v8767)
  t120 = concat(extract<63:8>(v8462), (extract<7:0>(v8462) + zext<?>(v8777)))
  t121 = zext<?>(v8792)
  t122 = (v8793 << 0x38)
  t123 = (v8760 & v8802)
  t124 = (v8804 | v8795)
  t125 = (v8827 - v8820)
  t126 = (v8837 + v8829)
  t127 = (v8820 + v8675)
  t128 = (v8851 + v8847)
  t129 = (v8620 - v8811)
  t130 = (v8624 - v9172)
  t131 = (v9187 + v9179)
  t132 = (v9172 + v8675)
  t133 = (v9201 + v9197)
  t134 = (v10632 ^ v10628)
  t135 = (v10634 * v10628)
  t136 = (v10645 >> 0x3c)
  t137 = (v10671 >> 0x6)
  t138 = zext<?>(v10682)
  t139 = (v10675 >> (zext<64>(extract<7:0>(v10647)) & 0x3f))
  t140 = (v10685 ^ v10641)
  t141 = (v10704 * v10628)
  t142 = (v10717 ^ v10715)
  t143 = (v10719 * v10715)
  t144 = (v10730 >> 0x3c)
  t145 = (v10739 >> 0x6)
  t146 = zext<?>(v10750)
  t147 = (v10743 >> (zext<64>(extract<7:0>(v10732)) & 0x3f))
  t148 = (v10753 ^ v10726)
  t149 = (v10760 * v10715)
  t150 = (v10767 ^ v10711)
  t151 = (v10778 ^ v10771)
  t152 = (v10789 ^ v10787)
  t153 = (v10793 * v10787)
  t154 = (v10804 >> 0x3c)
  t155 = (v10813 >> 0x6)
  t156 = zext<?>(v10824)
  t157 = (v10817 >> (zext<64>(extract<7:0>(v10806)) & 0x3f))
  t158 = (v10827 ^ v10800)
  t159 = (v10834 * v10787)
  t160 = (v10841 ^ v10711)
  t161 = (v10852 ^ v10845)
  t162 = (v10854 | v10780)
  t163 = concat(0x0, ((v10908 == 1) ? 0x1 : 0x0))
  t164 = (v10914 ^ v10912)
  t165 = (v10916 * v10912)
  t166 = (v10927 >> 0x3c)
  t167 = (v10936 >> 0x6)
  t168 = zext<?>(v10947)
  t169 = (v10940 >> (zext<64>(extract<7:0>(v10929)) & 0x3f))
  t170 = concat(0x0, (((v10908 == 1) ? 0x1 : 0x0) & 0x1))
  t171 = (v10950 ^ v10923)
  t172 = (v10975 * v10912)
  t173 = (v10982 ^ v10711)
  t174 = concat(0x0, ((v11008 == 1) ? 0x1 : 0x0))
  t175 = (v11016 ^ v11014)
  t176 = (v11018 * v11014)
  t177 = (v11029 >> 0x3c)
  t178 = (v11038 >> 0x6)
  t179 = zext<?>(v11049)
  t180 = (v11042 >> (zext<64>(extract<7:0>(v11031)) & 0x3f))
  t181 = zext<?>(v11060)
  t182 = zext<?>(v11063)
  t183 = (v11052 ^ v11025)
  t184 = (v11082 * v11014)
  t185 = (v11089 ^ v10711)
  t186 = (v11093 - v10696)
  t187 = (v11100 - v10901)
  t188 = (v11140 + v11119)
  t189 = (v11154 ^ v11150)
  t190 = (v11156 * v11150)
  t191 = (v11167 >> 0x3c)
  t192 = (v11204 >> 0x20)
  t193 = zext<?>(v11215)
  t194 = (v11208 >> (zext<64>(extract<7:0>(v11169)) & 0x3f))
  t195 = (v11218 ^ v11163)
  t196 = (v11225 * v11150)
  t197 = (v11238 ^ v11236)
  t198 = (v11242 * v11236)
  t199 = (v11253 >> 0x3c)
  t200 = (v11262 >> 0x20)
  t201 = zext<?>(v11273)
  t202 = (v11266 >> (zext<64>(extract<7:0>(v11255)) & 0x3f))
  t203 = (v11276 ^ v11249)
  t204 = (v11283 * v11236)
  t205 = (v11290 ^ v11232)
  t206 = (v11301 ^ v11294)
  t207 = (v11312 ^ v11310)
  t208 = (v11316 * v11310)
  t209 = (v11327 >> 0x3c)
  t210 = (v11336 >> 0x20)
  t211 = zext<?>(v11347)
  t212 = (v11340 >> (zext<64>(extract<7:0>(v11329)) & 0x3f))
  t213 = (v11350 ^ v11323)
  t214 = (v11357 * v11310)
  t215 = (v11364 ^ v11232)
  t216 = (v11375 ^ v11368)
  t217 = (v11142 * v11064)
  t218 = (v11127 + v11384)
  t219 = (v11399 + v10696)
  t220 = (v11409 - v11401)
  t221 = (v11377 | v11303)
  t222 = concat(extract<63:8>(v11303), ((v11441 == 1) ? 0x1 : 0x0))
  t223 = (v11470 ^ v11468)
  t224 = (v11472 * v11468)
  t225 = (v11483 >> 0x3c)
  t226 = (v11492 >> 0x20)
  t227 = zext<?>(v11503)
  t228 = (v11496 >> (zext<64>(extract<7:0>(v11485)) & 0x3f))
  t229 = concat(extract<63:8>(v11303), (((v11441 == 1) ? 0x1 : 0x0) & 0x1))
  t230 = (v11506 ^ v11479)
  t231 = (v11537 * v11468)
  t232 = (v11544 ^ v11232)
  t233 = concat(0x0, ((v11570 == 1) ? 0x1 : 0x0))
  t234 = (v11580 ^ v11576)
  t235 = (v11582 * v11576)
  t236 = (v11593 >> 0x3c)
  t237 = (v11602 >> 0x20)
  t238 = zext<?>(v11613)
  t239 = (v11606 >> (zext<64>(extract<7:0>(v11595)) & 0x3f))
  t240 = zext<?>(v11624)
  t241 = zext<?>(v11627)
  t242 = (v11616 ^ v11589)
  t243 = (v11635 * v11576)
  t244 = (v11642 ^ v11232)
  t245 = (v11646 - v10696)
  t246 = (v11653 - v10901)
  t247 = (v11661 - v11384)
  t248 = (v11669 - v11432)
  t249 = (v11685 + v11677)
  t250 = (v11401 + v9869)
  t251 = (v11695 + v11432)
  t252 = (v11711 + v11703)
  t253 = (v11687 * v11628)
  t254 = (v11713 + v11721)
  t255 = -(v11748)
  t256 = (v11816 * v11748)
  t257 = -(v11812)
  t258 = (v11818 + v11822)
  t259 = (v11853 - v11748)
  t260 = (v11846 + v8675)
  t261 = (v11863 + v11855)
  t262 = (v11913 + v11879)
  t263 = (v11931 + v11812)
  t264 = (v11971 | v10884)
  t265 = (v11915 * v11973)
  t266 = (v11947 - v11980)
  t267 = (v11955 - v11980)
  t268 = (v11963 + v11980)
  t269 = (v12005 - v12023)
  t270 = (v12013 + v12023)
  t271 = (v12027 * v11725)
  t272 = (v12035 + v12054)
  t273 = (v12079 - v12077)
  t274 = concat(extract<63:8>(v12054), 0x6e)
  t275 = (v12153 - v12077)
  t276 = (v12163 * v11984)
  t277 = (v12077 + v12175)
  t278 = (v12191 - v12175)
  t279 = -(v12175)
  t280 = (v12183 + v12209)
  t281 = (v12193 - v12209)
  t282 = (v12221 * v11725)
  t283 = (v12229 + v12213)
  t284 = zext<?>(v12256)
  t285 = zext<?>(v12264)
  t286 = zext<?>(v12277)
  t287 = zext<?>(v12282)
  t288 = zext<?>(v12290)
  t289 = (v12305 >> 0x1c)
  t290 = zext<?>(v12314)
  t291 = zext<?>(v12317)
  t292 = zext<?>(v12336)
  t293 = zext<?>(v12339)
  t294 = concat(0x0, (((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v12391)
  t296 = zext<?>(v12407)
  t297 = zext<?>(v12416)
  t298 = (v12408 << 0x1c)
  t299 = (v12438 >> 0x38)
  t300 = concat(0x0, extract<7:0>(v12440))
  t301 = concat(extract<63:8>(v12318), 0x0)
  t302 = concat(extract<63:8>(v12392), (((~(v12525) & ~(v12529)) == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v12550)
  t304 = zext<?>(v12559)
  t305 = concat(extract<63:8>(v12560), ((v12573 == 1) ? 0x1 : 0x0))
  t306 = concat(0x0, ((((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0) & ((v12573 == 1) ? 0x1 : 0x0)))
  t307 = concat(0x0, (((((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0) & ((v12573 == 1) ? 0x1 : 0x0)) | (((~(v12525) & ~(v12529)) == 1) ? 0x1 : 0x0)))
  t308 = concat(0x0, ((((((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0) & ((v12573 == 1) ? 0x1 : 0x0)) | (((~(v12525) & ~(v12529)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12440)))
  t309 = concat(0x0, (zext<16>(((((((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0) & ((v12573 == 1) ? 0x1 : 0x0)) | (((~(v12525) & ~(v12529)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12440))) * 0xf7))
  t310 = (v12431 & v12619)
  t311 = concat(0x0, (extract<7:0>(v12440) + extract<7:0>((zext<16>(((((((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0) & ((v12573 == 1) ? 0x1 : 0x0)) | (((~(v12525) & ~(v12529)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12440))) * 0xf7))))
  t312 = zext<?>(v12637)
  t313 = (v12638 << 0x38)
  t314 = (v12621 | v12640)
  t315 = (v12675 - v12647)
  t316 = (v12693 - v12647)
  t317 = (v12703 * v12711)
  t318 = (v12719 & v12717)
  t319 = (v12665 & v12717)
  t320 = (v12254 >> 0x27)
  t321 = zext<?>(v12751)
  t322 = zext<?>(v12767)
  t323 = zext<?>(v12791)
  t324 = (v12792 << 0x27)
  t325 = -(v12800)
  t326 = (v12809 + v12802)
  t327 = (v12800 + v12713)
  t328 = (v12817 - v12713)
  t329 = (v12849 - v12841)
  t330 = (v12825 + v12861)
  t331 = (v12851 - v12861)
  t332 = (v12873 * v12881)
  t333 = (v12883 + v12865)
  t334 = (v12961 | v12859)
  t335 = (v12965 | v12913)
  t336 = (v13090 * v13092)
  t337 = (v13094 * v13083)
  t338 = (v13098 + v8356)
  t339 = (v13149 * v12913)
  t340 = (v13125 - v13161)
  t341 = -(v13161)
  t342 = (v13169 + v13193)
  t343 = (v13177 - v13193)
  t344 = (v13205 * v12963)
  t345 = (v13213 + v13197)
  t346 = (v13245 + v8675)
  t347 = (v13247 + v13238)
  t348 = zext<?>(v13265)
  t349 = zext<?>(v13280)
  t350 = (v13255 >> 0x10)
  t351 = (v13301 - v13294)
  t352 = (v13315 >> 0x20)
  t353 = (v13622 * v11064)
  t354 = (v13612 - v13630)
  t355 = (v13642 + v13634)
  t356 = (v13634 - v13652)
  t357 = (v13664 + v13656)
  t358 = (v13666 * v12963)
  t359 = (v13702 + v13630)
  t360 = (v13710 + v13652)
  t361 = (v13718 + v13674)
  t362 = (v13734 + v13726)
  t363 = (v13736 + v12995)
  t364 = (v13918 * v13916)
  t365 = (v13924 >> 0x20)
  t366 = (v13933 >> 0x3c)
  t367 = (v13926 >> (zext<64>(extract<7:0>(v13935)) & 0x3f))
  t368 = (v13942 ^ v13920)
  t369 = (v13951 * v13916)
  t370 = (v13958 ^ v13912)
  t371 = (v13914 << 0x30)
  t372 = (v13969 | v13808)
  t373 = (v13983 * v13962)
  t374 = -(v13985)
  t375 = (v14001 * v13962)
  t376 = (v14007 ^ v13912)
  t377 = (v14009 ^ v14003)
  t378 = (v14023 * v13962)
  t379 = (v14029 - v14025)
  t380 = extract<63:56>(v2048)
  t381 = extract<55:48>(v2048)
  t382 = extract<47:40>(v2048)
  t383 = extract<39:32>(v2048)
  t384 = extract<31:24>(v2048)
  t385 = extract<23:16>(v2048)
  t386 = extract<15:8>(v2048)
  t387 = extract<63:56>(v2050)
  t388 = extract<55:48>(v2050)
  t389 = extract<47:40>(v2050)
  t390 = extract<39:32>(v2050)
  t391 = extract<31:24>(v2050)
  t392 = extract<23:16>(v2050)
  t393 = extract<15:8>(v2050)
  t394 = extract<63:56>(v2054)
  t395 = extract<55:48>(v2054)
  t396 = extract<47:40>(v2054)
  t397 = extract<39:32>(v2054)
  t398 = extract<31:24>(v2054)
  t399 = extract<23:16>(v2054)
  t400 = extract<15:8>(v2054)
  t401 = extract<63:56>(v2058)
  t402 = extract<55:48>(v2058)
  t403 = extract<47:40>(v2058)
  t404 = extract<39:32>(v2058)
  t405 = extract<31:24>(v2058)
  t406 = extract<23:16>(v2058)
  t407 = extract<15:8>(v2058)
  t408 = extract<63:56>(v2056)
  t409 = extract<55:48>(v2056)
  t410 = extract<47:40>(v2056)
  t411 = extract<39:32>(v2056)
  t412 = extract<31:24>(v2056)
  t413 = extract<23:16>(v2056)
  t414 = extract<15:8>(v2056)
  t415 = extract<63:56>(v2051)
  t416 = extract<55:48>(v2051)
  t417 = extract<47:40>(v2051)
  t418 = extract<39:32>(v2051)
  t419 = extract<31:24>(v2051)
  t420 = extract<23:16>(v2051)
  t421 = extract<15:8>(v2051)
  t422 = extract<63:56>(v2053)
  t423 = extract<55:48>(v2053)
  t424 = extract<47:40>(v2053)
  t425 = extract<39:32>(v2053)
  t426 = extract<31:24>(v2053)
  t427 = extract<23:16>(v2053)
  t428 = extract<15:8>(v2053)
  t429 = extract<63:56>(v2055)
  t430 = extract<55:48>(v2055)
  t431 = extract<47:40>(v2055)
  t432 = extract<39:32>(v2055)
  t433 = extract<31:24>(v2055)
  t434 = extract<23:16>(v2055)
  t435 = extract<15:8>(v2055)
  t436 = extract<63:56>(v2057)
  t437 = extract<55:48>(v2057)
  t438 = extract<47:40>(v2057)
  t439 = extract<39:32>(v2057)
  t440 = extract<31:24>(v2057)
  t441 = extract<23:16>(v2057)
  t442 = extract<15:8>(v2057)
  t443 = extract<63:56>(v2403)
  t444 = extract<55:48>(v2403)
  t445 = extract<47:40>(v2403)
  t446 = extract<39:32>(v2403)
  t447 = extract<31:24>(v2403)
  t448 = extract<23:16>(v2403)
  t449 = extract<15:8>(v2403)
  t450 = extract<63:56>(v2059)
  t451 = extract<55:48>(v2059)
  t452 = extract<47:40>(v2059)
  t453 = extract<39:32>(v2059)
  t454 = extract<31:24>(v2059)
  t455 = extract<23:16>(v2059)
  t456 = extract<15:8>(v2059)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v2805)
  t465 = extract<55:48>(v2805)
  t466 = extract<47:40>(v2805)
  t467 = extract<39:32>(v2805)
  t468 = extract<31:24>(v2805)
  t469 = extract<23:16>(v2805)
  t470 = extract<15:8>(v2805)
  t471 = extract<63:56>(v2909)
  t472 = extract<55:48>(v2909)
  t473 = extract<47:40>(v2909)
  t474 = extract<39:32>(v2909)
  t475 = extract<31:24>(v2909)
  t476 = extract<23:16>(v2909)
  t477 = extract<15:8>(v2909)
  t478 = extract<63:56>(v2946)
  t479 = extract<55:48>(v2946)
  t480 = extract<47:40>(v2946)
  t481 = extract<39:32>(v2946)
  t482 = extract<31:24>(v2946)
  t483 = extract<23:16>(v2946)
  t484 = extract<15:8>(v2946)
  t485 = extract<63:56>(v2861)
  t486 = extract<55:48>(v2861)
  t487 = extract<47:40>(v2861)
  t488 = extract<39:32>(v2861)
  t489 = extract<31:24>(v2861)
  t490 = extract<23:16>(v2861)
  t491 = extract<15:8>(v2861)
  t492 = extract<63:56>(v3025)
  t493 = extract<55:48>(v3025)
  t494 = extract<47:40>(v3025)
  t495 = extract<39:32>(v3025)
  t496 = extract<31:24>(v3025)
  t497 = extract<23:16>(v3025)
  t498 = extract<15:8>(v3025)
  t499 = extract<63:56>(v3064)
  t500 = extract<55:48>(v3064)
  t501 = extract<47:40>(v3064)
  t502 = extract<39:32>(v3064)
  t503 = extract<31:24>(v3064)
  t504 = extract<23:16>(v3064)
  t505 = extract<15:8>(v3064)
  t506 = extract<63:56>(v3105)
  t507 = extract<55:48>(v3105)
  t508 = extract<47:40>(v3105)
  t509 = extract<39:32>(v3105)
  t510 = extract<31:24>(v3105)
  t511 = extract<23:16>(v3105)
  t512 = extract<15:8>(v3105)
  t513 = extract<63:56>(v3118)
  t514 = extract<55:48>(v3118)
  t515 = extract<47:40>(v3118)
  t516 = extract<39:32>(v3118)
  t517 = extract<31:24>(v3118)
  t518 = extract<23:16>(v3118)
  t519 = extract<15:8>(v3118)
  t520 = extract<63:56>(v3131)
  t521 = extract<55:48>(v3131)
  t522 = extract<47:40>(v3131)
  t523 = extract<39:32>(v3131)
  t524 = extract<31:24>(v3131)
  t525 = extract<23:16>(v3131)
  t526 = extract<15:8>(v3131)
  t527 = extract<63:56>(v3155)
  t528 = extract<55:48>(v3155)
  t529 = extract<47:40>(v3155)
  t530 = extract<39:32>(v3155)
  t531 = extract<31:24>(v3155)
  t532 = extract<23:16>(v3155)
  t533 = extract<15:8>(v3155)
  t534 = extract<31:0>(v5611)
  t535 = extract<31:0>(v5681)
  t536 = extract<31:0>(v5753)
  t537 = extract<31:0>(v5832)
  t538 = extract<31:0>(v5945)
  t539 = extract<63:56>(v7262)
  t540 = extract<55:48>(v7262)
  t541 = extract<47:40>(v7262)
  t542 = extract<39:32>(v7262)
  t543 = extract<31:24>(v7262)
  t544 = extract<23:16>(v7262)
  t545 = extract<15:8>(v7262)
  t546 = extract<63:56>(v7385)
  t547 = extract<55:48>(v7385)
  t548 = extract<47:40>(v7385)
  t549 = extract<39:32>(v7385)
  t550 = extract<31:24>(v7385)
  t551 = extract<23:16>(v7385)
  t552 = extract<15:8>(v7385)
  t553 = extract<63:56>(v7459)
  t554 = extract<55:48>(v7459)
  t555 = extract<47:40>(v7459)
  t556 = extract<39:32>(v7459)
  t557 = extract<31:24>(v7459)
  t558 = extract<23:16>(v7459)
  t559 = extract<15:8>(v7459)
  t560 = extract<63:56>(v7762)
  t561 = extract<55:48>(v7762)
  t562 = extract<47:40>(v7762)
  t563 = extract<39:32>(v7762)
  t564 = extract<31:24>(v7762)
  t565 = extract<23:16>(v7762)
  t566 = extract<15:8>(v7762)
  t567 = extract<63:56>(v8301)
  t568 = extract<55:48>(v8301)
  t569 = extract<47:40>(v8301)
  t570 = extract<39:32>(v8301)
  t571 = extract<31:24>(v8301)
  t572 = extract<23:16>(v8301)
  t573 = extract<15:8>(v8301)
  t574 = extract<63:56>(v8339)
  t575 = extract<55:48>(v8339)
  t576 = extract<47:40>(v8339)
  t577 = extract<39:32>(v8339)
  t578 = extract<31:24>(v8339)
  t579 = extract<23:16>(v8339)
  t580 = extract<15:8>(v8339)
  t581 = extract<31:0>(v8356)
  t582 = (v8362 & 0xfffffff)
  t583 = extract<31:0>((v8356 + v8373))
  t584 = (v8375 & 0xfffffff)
  t585 = extract<31:0>(v8388)
  t586 = (v8395 & 0xfffffff)
  t587 = extract<31:24>(v8398)
  t588 = extract<23:16>(v8398)
  t589 = extract<15:8>(v8398)
  t590 = (v8378 - 0x88)
  t591 = extract<31:0>((v8428 + v8388))
  t592 = extract<63:56>(v8356)
  t593 = extract<55:48>(v8356)
  t594 = extract<47:40>(v8356)
  t595 = extract<39:32>(v8356)
  t596 = extract<31:24>(v8356)
  t597 = extract<23:16>(v8356)
  t598 = extract<15:8>(v8356)
  t599 = (v8430 & 0xfffffff)
  t600 = ((((v8422 == 1) ? 0x1 : 0x0) & ((v8474 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8462))
  t601 = zext<?>(v8493)
  t602 = extract<63:56>(v8513)
  t603 = extract<55:48>(v8513)
  t604 = extract<47:40>(v8513)
  t605 = extract<39:32>(v8513)
  t606 = extract<31:24>(v8513)
  t607 = extract<23:16>(v8513)
  t608 = extract<15:8>(v8513)
  t609 = extract<63:56>(v8677)
  t610 = extract<55:48>(v8677)
  t611 = extract<47:40>(v8677)
  t612 = extract<39:32>(v8677)
  t613 = extract<31:24>(v8677)
  t614 = extract<23:16>(v8677)
  t615 = extract<15:8>(v8677)
  t616 = extract<63:56>(v8706)
  t617 = extract<55:48>(v8706)
  t618 = extract<47:40>(v8706)
  t619 = extract<39:32>(v8706)
  t620 = extract<31:24>(v8706)
  t621 = extract<23:16>(v8706)
  t622 = extract<15:8>(v8706)
  t623 = extract<31:0>((0x4 + v8356))
  t624 = (v8721 & 0xfffffff)
  t625 = (v8726 - v8365)
  t626 = (extract<31:0>(v8388) + zext<?>(v8736))
  t627 = (v8742 & 0xfffffff)
  t628 = (v8767 - v8398)
  t629 = (extract<7:0>(v8462) + zext<?>(v8777))
  t630 = zext<?>(v8791)
  t631 = extract<63:56>(v8675)
  t632 = extract<55:48>(v8675)
  t633 = extract<47:40>(v8675)
  t634 = extract<39:32>(v8675)
  t635 = extract<31:24>(v8675)
  t636 = extract<23:16>(v8675)
  t637 = extract<15:8>(v8675)
  t638 = extract<63:56>(v8870)
  t639 = extract<55:48>(v8870)
  t640 = extract<47:40>(v8870)
  t641 = extract<39:32>(v8870)
  t642 = extract<31:24>(v8870)
  t643 = extract<23:16>(v8870)
  t644 = extract<15:8>(v8870)
  t645 = extract<63:56>(v8940)
  t646 = extract<55:48>(v8940)
  t647 = extract<47:40>(v8940)
  t648 = extract<39:32>(v8940)
  t649 = extract<31:24>(v8940)
  t650 = extract<23:16>(v8940)
  t651 = extract<15:8>(v8940)
  t652 = extract<63:56>(v9209)
  t653 = extract<55:48>(v9209)
  t654 = extract<47:40>(v9209)
  t655 = extract<39:32>(v9209)
  t656 = extract<31:24>(v9209)
  t657 = extract<23:16>(v9209)
  t658 = extract<15:8>(v9209)
  t659 = extract<63:56>(v9882)
  t660 = extract<55:48>(v9882)
  t661 = extract<47:40>(v9882)
  t662 = extract<39:32>(v9882)
  t663 = extract<31:24>(v9882)
  t664 = extract<23:16>(v9882)
  t665 = extract<15:8>(v9882)
  t666 = extract<63:56>(v9895)
  t667 = extract<55:48>(v9895)
  t668 = extract<47:40>(v9895)
  t669 = extract<39:32>(v9895)
  t670 = extract<31:24>(v9895)
  t671 = extract<23:16>(v9895)
  t672 = extract<15:8>(v9895)
  t673 = extract<63:56>(v9908)
  t674 = extract<55:48>(v9908)
  t675 = extract<47:40>(v9908)
  t676 = extract<39:32>(v9908)
  t677 = extract<31:24>(v9908)
  t678 = extract<23:16>(v9908)
  t679 = extract<15:8>(v9908)
  t680 = extract<63:56>(v9921)
  t681 = extract<55:48>(v9921)
  t682 = extract<47:40>(v9921)
  t683 = extract<39:32>(v9921)
  t684 = extract<31:24>(v9921)
  t685 = extract<23:16>(v9921)
  t686 = extract<15:8>(v9921)
  t687 = extract<63:56>(v9947)
  t688 = extract<55:48>(v9947)
  t689 = extract<47:40>(v9947)
  t690 = extract<39:32>(v9947)
  t691 = extract<31:24>(v9947)
  t692 = extract<23:16>(v9947)
  t693 = extract<15:8>(v9947)
  t694 = extract<63:56>(v9960)
  t695 = extract<55:48>(v9960)
  t696 = extract<47:40>(v9960)
  t697 = extract<39:32>(v9960)
  t698 = extract<31:24>(v9960)
  t699 = extract<23:16>(v9960)
  t700 = extract<15:8>(v9960)
  t701 = extract<63:56>(v9973)
  t702 = extract<55:48>(v9973)
  t703 = extract<47:40>(v9973)
  t704 = extract<39:32>(v9973)
  t705 = extract<31:24>(v9973)
  t706 = extract<23:16>(v9973)
  t707 = extract<15:8>(v9973)
  t708 = extract<31:0>(v10647)
  t709 = extract<31:0>(v10732)
  t710 = extract<31:0>(v10806)
  t711 = extract<31:0>(v10929)
  t712 = (v10986 - v10993)
  t713 = extract<31:0>(v11031)
  t714 = (((v10908 == 1) ? 0x1 : 0x0) & 0x1)
  t715 = zext<?>(v11059)
  t716 = (extract<31:0>(v11012) & v11060)
  t717 = extract<63:56>(v11064)
  t718 = extract<55:48>(v11064)
  t719 = extract<47:40>(v11064)
  t720 = extract<39:32>(v11064)
  t721 = extract<31:24>(v11063)
  t722 = extract<23:16>(v11063)
  t723 = extract<15:8>(v11063)
  t724 = extract<31:0>(v11169)
  t725 = extract<31:0>(v11255)
  t726 = extract<31:0>(v11329)
  t727 = extract<31:0>(v11485)
  t728 = extract<63:56>(v11517)
  t729 = extract<55:48>(v11517)
  t730 = extract<47:40>(v11517)
  t731 = extract<39:32>(v11517)
  t732 = extract<31:24>(v11517)
  t733 = extract<23:16>(v11517)
  t734 = extract<15:8>(v11517)
  t735 = (v11548 - v11555)
  t736 = extract<31:0>(v11595)
  t737 = (((v11441 == 1) ? 0x1 : 0x0) & 0x1)
  t738 = zext<?>(v11623)
  t739 = (extract<31:0>(v11574) & v11624)
  t740 = extract<63:56>(v11727)
  t741 = extract<55:48>(v11727)
  t742 = extract<47:40>(v11727)
  t743 = extract<39:32>(v11727)
  t744 = extract<31:24>(v11727)
  t745 = extract<23:16>(v11727)
  t746 = extract<15:8>(v11727)
  t747 = extract<63:56>(v11973)
  t748 = extract<55:48>(v11973)
  t749 = extract<47:40>(v11973)
  t750 = extract<39:32>(v11973)
  t751 = extract<31:24>(v11973)
  t752 = extract<23:16>(v11973)
  t753 = extract<15:8>(v11973)
  t754 = extract<63:56>(v11725)
  t755 = extract<55:48>(v11725)
  t756 = extract<47:40>(v11725)
  t757 = extract<39:32>(v11725)
  t758 = extract<31:24>(v11627)
  t759 = extract<23:16>(v11627)
  t760 = extract<15:8>(v11627)
  t761 = extract<63:56>(v12058)
  t762 = extract<55:48>(v12058)
  t763 = extract<47:40>(v12058)
  t764 = extract<39:32>(v12058)
  t765 = extract<31:24>(v12058)
  t766 = extract<23:16>(v12058)
  t767 = extract<15:8>(v12058)
  t768 = extract<63:56>(v12233)
  t769 = extract<55:48>(v12233)
  t770 = extract<47:40>(v12233)
  t771 = extract<39:32>(v12233)
  t772 = extract<31:24>(v12233)
  t773 = extract<23:16>(v12233)
  t774 = extract<15:8>(v12233)
  t775 = extract<31:0>(v12254)
  t776 = (v12277 & 0xfffffff)
  t777 = (v12264 & 0xfffffff)
  t778 = extract<31:0>(v12307)
  t779 = (v12314 & 0xfffffff)
  t780 = -(v12290)
  t781 = (v12336 & 0xfffffff)
  t782 = -(extract<31:0>(v12379))
  t783 = (0xfffffff & v12407)
  t784 = (v12416 - v12391)
  t785 = (v12339 + extract<31:0>(v12379))
  t786 = -(v12550)
  t787 = (v12559 & 0xfffffff)
  t788 = (extract<7:0>(v12440) + extract<7:0>((zext<16>(((((((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0) & ((v12573 == 1) ? 0x1 : 0x0)) | (((~(v12525) & ~(v12529)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12440))) * 0xf7)))
  t789 = zext<?>(v12636)
  t790 = extract<31:0>(v12742)
  t791 = (v12728 - v12721)
  t792 = (extract<31:0>(v12742) + zext<?>(v12761))
  t793 = (v12767 - (v12751 + zext<?>(v12785)))
  t794 = extract<63:56>(v12995)
  t795 = extract<55:48>(v12995)
  t796 = extract<47:40>(v12995)
  t797 = extract<39:32>(v12995)
  t798 = extract<31:24>(v12995)
  t799 = extract<23:16>(v12995)
  t800 = extract<15:8>(v12995)
  t801 = extract<63:56>(v13008)
  t802 = extract<55:48>(v13008)
  t803 = extract<47:40>(v13008)
  t804 = extract<39:32>(v13008)
  t805 = extract<31:24>(v13008)
  t806 = extract<23:16>(v13008)
  t807 = extract<15:8>(v13008)
  t808 = extract<63:56>(v13021)
  t809 = extract<55:48>(v13021)
  t810 = extract<47:40>(v13021)
  t811 = extract<39:32>(v13021)
  t812 = extract<31:24>(v13021)
  t813 = extract<23:16>(v13021)
  t814 = extract<15:8>(v13021)
  t815 = extract<63:56>(v12887)
  t816 = extract<55:48>(v12887)
  t817 = extract<47:40>(v12887)
  t818 = extract<39:32>(v12887)
  t819 = extract<31:24>(v12887)
  t820 = extract<23:16>(v12887)
  t821 = extract<15:8>(v12887)
  t822 = extract<63:56>(v13102)
  t823 = extract<55:48>(v13102)
  t824 = extract<47:40>(v13102)
  t825 = extract<39:32>(v13102)
  t826 = extract<31:24>(v13102)
  t827 = extract<23:16>(v13102)
  t828 = extract<15:8>(v13102)
  t829 = extract<63:56>(v13217)
  t830 = extract<55:48>(v13217)
  t831 = extract<47:40>(v13217)
  t832 = extract<39:32>(v13217)
  t833 = extract<31:24>(v13217)
  t834 = extract<23:16>(v13217)
  t835 = extract<15:8>(v13217)
  t836 = (0x73fc - extract<31:0>(v13255))
  t837 = extract<31:0>(v13255)
  t838 = extract<15:8>(v13255)
  t839 = extract<15:0>(v13255)
  t840 = extract<31:24>(v13315)
  t841 = extract<23:16>(v13315)
  t842 = extract<15:8>(v13315)
  t843 = extract<7:0>(v13315)
  t844 = extract<31:0>(v13315)
  t845 = extract<15:8>(v13330)
  t846 = extract<7:0>(v13330)
  t847 = extract<15:0>(v13330)
  t848 = extract<63:56>(v13790)
  t849 = extract<55:48>(v13790)
  t850 = extract<47:40>(v13790)
  t851 = extract<39:32>(v13790)
  t852 = extract<31:24>(v13790)
  t853 = extract<23:16>(v13790)
  t854 = extract<15:8>(v13790)
  t855 = extract<63:56>(v13798)
  t856 = extract<55:48>(v13798)
  t857 = extract<47:40>(v13798)
  t858 = extract<39:32>(v13798)
  t859 = extract<31:24>(v13798)
  t860 = extract<23:16>(v13798)
  t861 = extract<15:8>(v13798)
  t862 = extract<63:56>(v13830)
  t863 = extract<55:48>(v13830)
  t864 = extract<47:40>(v13830)
  t865 = extract<39:32>(v13830)
  t866 = extract<31:24>(v13830)
  t867 = extract<23:16>(v13830)
  t868 = extract<15:8>(v13830)
  t869 = extract<63:56>(v13828)
  t870 = extract<55:48>(v13828)
  t871 = extract<47:40>(v13828)
  t872 = extract<39:32>(v13828)
  t873 = extract<31:24>(v13828)
  t874 = extract<23:16>(v13828)
  t875 = extract<15:8>(v13828)
  t876 = extract<7:0>(v13976)
  t877 = (0x2 * extract<7:0>(v13976))
  t878 = (0x3 * extract<7:0>(v13976))
  t879 = (0x4 * extract<7:0>(v13976))
  t880 = (0x5 * extract<7:0>(v13976))
  t881 = (0x6 * extract<7:0>(v13976))
  t882 = (0x7 * extract<7:0>(v13976))
  t883 = (0x8 * extract<7:0>(v13976))
  t884 = (0x9 * extract<7:0>(v13976))
  t885 = (0xa * extract<7:0>(v13976))
  t886 = (0xb * extract<7:0>(v13976))
  t887 = (0xc * extract<7:0>(v13976))
  t888 = (0xd * extract<7:0>(v13976))
  t889 = (0xe * extract<7:0>(v13976))
  t890 = (0xf * extract<7:0>(v13976))
  t891 = (0x10 * extract<7:0>(v13976))
  t892 = (0x11 * extract<7:0>(v13976))
  t893 = (0x12 * extract<7:0>(v13976))
  t894 = (0x13 * extract<7:0>(v13976))
  t895 = (0x14 * extract<7:0>(v13976))
  t896 = (0x15 * extract<7:0>(v13976))
  t897 = (0x16 * extract<7:0>(v13976))
  t898 = (0x17 * extract<7:0>(v13976))
  t899 = (0x18 * extract<7:0>(v13976))
  t900 = (0x19 * extract<7:0>(v13976))
  t901 = (0x1a * extract<7:0>(v13976))
  t902 = (0x1b * extract<7:0>(v13976))
  t903 = (0x1c * extract<7:0>(v13976))
  t904 = (0x1d * extract<7:0>(v13976))
  t905 = (0x1e * extract<7:0>(v13976))
  t906 = (0x1f * extract<7:0>(v13976))
  t907 = (0x20 * extract<7:0>(v13976))
  t908 = (0x21 * extract<7:0>(v13976))
  t909 = (0x22 * extract<7:0>(v13976))
  t910 = (0x23 * extract<7:0>(v13976))
  t911 = (0x24 * extract<7:0>(v13976))
  t912 = (0x25 * extract<7:0>(v13976))
  t913 = (0x26 * extract<7:0>(v13976))
  t914 = (0x27 * extract<7:0>(v13976))
  t915 = (0x28 * extract<7:0>(v13976))
  t916 = (0x29 * extract<7:0>(v13976))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410f7ee4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d8b780: mov rbp, rsp
    rbp = v2770;

    // 0x140d8b78a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140d8b795: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140d8b7a1: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140d8b7c8: mov r9, rdx
    r9 = v2846;

    // 0x140d8b7d2: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x140d8b80a: mov rdx, r14
    rdx = v2905;

    // 0x140d8b80d: sub rdx, r8
    rdx = t1;

    // 0x140d8b814: sub rdx, rax
    rdx = t2;

    // 0x140d8b821: add rdi, rdx
    rdi = t3;

    // 0x140d8b824: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140d8b83a: imul rdi, rcx
    rdi = v2938;

    // 0x140d8b83e: add rax, r8
    rax = t4;

    // 0x140d8b845: add rax, rdi
    rax = t5;

    // 0x140d8b85a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140d8b866: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140d8b875: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140d8b884: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140d8b893: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140d8b8b9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140d8b8c8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140d8b8d7: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140d8b8fa: sub r8, rax
    r8 = t6;

    // 0x140d8b90b: mov rax, rsi
    rax = v2818;

    // 0x140d8b915: add rcx, r8
    rcx = t7;

    // 0x140d8b922: add rdi, rcx
    rdi = t8;

    // 0x140d8b928: mov rsi, rdx
    rsi = v3077;

    // 0x140d8b93c: mov r10, rcx
    r10 = v3214;

    // 0x140d8b93f: mov r11, rcx
    r11 = v3214;

    // 0x140d8b942: xor r10, r9
    r10 = v3229;

    // 0x140d8b949: mov rdx, r10
    rdx = v3242;

    // 0x140d8b95b: mov r8, r10
    r8 = v3242;

    // 0x140d8b97a: mov rax, r11
    rax = v3233;

    // 0x140d8b97d: mov r10, r11
    r10 = v3233;

    // 0x140d8b980: xor r10, r9
    r10 = v3303;

    // 0x140d8b987: mov rdx, r10
    rdx = v3316;

    // 0x140d8b98e: mov r11, r10
    r11 = v3316;

    // 0x140d8b9a6: mov rbx, r11
    rbx = v3356;

    // 0x140d8b9c0: mov r10, rax
    r10 = v3305;

    // 0x140d8b9c3: mov r15, rax
    r15 = v3305;

    // 0x140d8b9ca: xor r10, r8
    r10 = v3378;

    // 0x140d8b9d1: mov rdx, r10
    rdx = v3402;

    // 0x140d8b9d8: mov r11, r10
    r11 = v3402;

    // 0x140d8b9f0: mov rax, rbx
    rax = v3367;

    // 0x140d8ba19: mov r9, r15
    r9 = v3382;

    // 0x140d8ba1c: xor r9, r8
    r9 = v3491;

    // 0x140d8ba23: mov rdx, r9
    rdx = v3502;

    // 0x140d8ba2a: mov r10, r9
    r10 = v3502;

    // 0x140d8ba6c: mov r10, rcx
    r10 = v3585;

    // 0x140d8ba6f: mov rsi, rcx
    rsi = v3585;

    // 0x140d8ba72: xor r10, r9
    r10 = v3587;

    // 0x140d8ba79: mov rdx, r10
    rdx = v3600;

    // 0x140d8ba80: mov r8, r10
    r8 = v3600;

    // 0x140d8ba9f: mov r10, rsi
    r10 = v3591;

    // 0x140d8baa2: xor r10, r9
    r10 = v3644;

    // 0x140d8baa9: mov rdx, r10
    rdx = v3655;

    // 0x140d8bab0: mov r11, r10
    r11 = v3655;

    // 0x140d8bac8: mov rbx, r11
    rbx = v3695;

    // 0x140d8bae6: mov r10, rsi
    r10 = v3591;

    // 0x140d8bae9: xor r10, rax
    r10 = v3717;

    // 0x140d8baf0: mov rdx, r10
    rdx = v3739;

    // 0x140d8baf7: mov r11, r10
    r11 = v3739;

    // 0x140d8bb16: mov r13, rbx
    r13 = v3706;

    // 0x140d8bb3c: mov r9, rsi
    r9 = v3591;

    // 0x140d8bb3f: xor r9, rax
    r9 = v3834;

    // 0x140d8bb46: mov rdx, r9
    rdx = v3845;

    // 0x140d8bb4d: mov r10, r9
    r10 = v3845;

    // 0x140d8bb88: mov r8, rax
    r8 = v3926;

    // 0x140d8bb95: mov rcx, r14
    rcx = v3941;

    // 0x140d8bb98: sub rcx, rdi
    rcx = v3949;

    // 0x140d8bb9b: add rdi, rax
    rdi = v3939;

    // 0x140d8bb9e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2966;

    // 0x140d8bba2: imul rcx, rsi
    rcx = v3951;

    // 0x140d8bbb4: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2818;

    // 0x140d8bbbb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3155;

    // 0x140d8bbbf: add rcx, rdx
    rcx = t9;

    // 0x140d8bbcc: add r10, rcx
    r10 = t10;

    // 0x140d8bbdc: add rcx, rdx
    rcx = t11;

    // 0x140d8bbe9: add r11, rcx
    r11 = t12;

    // 0x140d8bbf4: mov rcx, r14
    rcx = v3941;

    // 0x140d8bbf7: sub r14, r10
    r14 = v3941;

    // 0x140d8bbfa: imul r14, rsi
    r14 = v4067;

    // 0x140d8bc02: sub rcx, r11
    rcx = v4065;

    // 0x140d8bc05: imul rcx, rsi
    rcx = v4083;

    // 0x140d8bc17: mov rax, qword ptr [rbp - 8]
    rax = v3305;

    // 0x140d8bc1b: mov r15, rax
    r15 = v4108;

    // 0x140d8bc1e: xor r15, r8
    r15 = v4106;

    // 0x140d8bc25: mov rsi, r15
    rsi = v4119;

    // 0x140d8bc2e: mov r9, rdi
    r9 = v3994;

    // 0x140d8bc37: mov rdx, r15
    rdx = v4119;

    // 0x140d8bc4e: mov rbx, rdx
    rbx = v4182;

    // 0x140d8bc5b: mov r15, rax
    r15 = v4108;

    // 0x140d8bc5e: mov rdx, rax
    rdx = v4108;

    // 0x140d8bc61: xor r15, r8
    r15 = v4188;

    // 0x140d8bc68: mov rsi, r15
    rsi = v4201;

    // 0x140d8bc6f: mov r13, r15
    r13 = v4201;

    // 0x140d8bc8a: add r10, r8
    r10 = v4245;

    // 0x140d8bc8d: add r11, r8
    r11 = v4245;

    // 0x140d8bc9d: sub r8, qword ptr [rbp - 0x28]
    r8 = t13;

    // 0x140d8bca1: sub r8, r15
    r8 = t14;

    // 0x140d8bcae: add r8, rax
    r8 = t15;

    // 0x140d8bcb4: mov rdi, rbx
    rdi = v4186;

    // 0x140d8bce1: mov rax, rdx
    rax = v4192;

    // 0x140d8bce4: mov r9, rdx
    r9 = v4192;

    // 0x140d8bce7: xor rax, r13
    rax = v4347;

    // 0x140d8bcee: mov rdx, rax
    rdx = v4360;

    // 0x140d8bcf5: mov rsi, rax
    rsi = v4360;

    // 0x140d8bd2f: or rax, r12
    rax = v4327;

    // 0x140d8bd40: xor r9, rax
    r9 = v4469;

    // 0x140d8bd47: mov rsi, r9
    rsi = v4478;

    // 0x140d8bd4e: mov r12, r9
    r12 = v4478;

    // 0x140d8bd60: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4091;

    // 0x140d8bd97: mov rdx, rax
    rdx = v4603;

    // 0x140d8bda4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2818;

    // 0x140d8bdab: add rax, qword ptr [rbp - 0x20]
    rax = t16;

    // 0x140d8bdb9: add rcx, rax
    rcx = t17;

    // 0x140d8bdbc: mov rax, rdx
    rax = v4610;

    // 0x140d8bdbf: mov rsi, rdx
    rsi = v4610;

    // 0x140d8bdc6: imul rax, r8
    rax = v4290;

    // 0x140d8bdca: mov r9, qword ptr [rbp - 0x40]
    r9 = v3937;

    // 0x140d8bdd2: sub r8, rax
    r8 = t18;

    // 0x140d8bdd5: add r8, rcx
    r8 = v4666;

    // 0x140d8bdd8: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2880;

    // 0x140d8bde3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2909;

    // 0x140d8bde7: sub rcx, rax
    rcx = t19;

    // 0x140d8bdea: sub rcx, r15
    rcx = t20;

    // 0x140d8bded: sub rcx, r8
    rcx = v4698;

    // 0x140d8bdfa: add rcx, rdx
    rcx = t21;

    // 0x140d8bdfd: add r15, qword ptr [rbp - 0x28]
    r15 = t22;

    // 0x140d8be01: add r15, rax
    r15 = t23;

    // 0x140d8be04: add r15, r8
    r15 = v4732;

    // 0x140d8be07: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2846;

    // 0x140d8be12: add r15, rcx
    r15 = v4740;

    // 0x140d8be22: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3038;

    // 0x140d8be29: mov rax, rcx
    rax = v4771;

    // 0x140d8be39: mov rdi, rcx
    rdi = v4771;

    // 0x140d8be6d: mov rdx, rsi
    rdx = v4643;

    // 0x140d8be70: imul rdx, rcx
    rdx = v4805;

    // 0x140d8be77: add rcx, rax
    rcx = v4840;

    // 0x140d8be91: sub rax, rcx
    rax = v4887;

    // 0x140d8bea7: add r10, rcx
    r10 = v4921;

    // 0x140d8beae: mov rdi, r8
    rdi = v4748;

    // 0x140d8beb1: add r10, rsi
    r10 = v4929;

    // 0x140d8bef2: sub rsi, rdx
    rsi = v5000;

    // 0x140d8bf09: add rcx, rdx
    rcx = v5026;

    // 0x140d8bf23: mov r11, qword ptr [rbp - 8]
    r11 = v3305;

    // 0x140d8bf27: xor r11, r8
    r11 = v5052;

    // 0x140d8bf2e: mov rsi, r11
    rsi = v5063;

    // 0x140d8bf35: mov rbx, r11
    rbx = v5063;

    // 0x140d8bf4b: add rdx, rax
    rdx = v5044;

    // 0x140d8bf59: mov r12, rbx
    r12 = v5121;

    // 0x140d8bf6d: mov r13, qword ptr [rbp - 0x58]
    r13 = v3010;

    // 0x140d8bf71: mov rax, r13
    rax = v5143;

    // 0x140d8bf7b: mov rsi, rax
    rsi = v5154;

    // 0x140d8bf82: mov rdi, rax
    rdi = v5154;

    // 0x140d8bf9d: mov rbx, r13
    rbx = v5143;

    // 0x140d8bfa7: mov rsi, rbx
    rsi = v5205;

    // 0x140d8bfae: mov rax, rbx
    rax = v5205;

    // 0x140d8bfd4: mov r14, r13
    r14 = v5143;

    // 0x140d8bfde: mov rsi, r14
    rsi = v5271;

    // 0x140d8bfe5: mov r11, r14
    r11 = v5271;

    // 0x140d8c014: mov rbx, r13
    rbx = v5143;

    // 0x140d8c01e: mov rsi, rbx
    rsi = v5342;

    // 0x140d8c025: mov r14, rbx
    r14 = v5342;

    // 0x140d8c054: imul rdi, qword ptr [rbp - 0x10]
    rdi = v5397;

    // 0x140d8c070: mov r12, r11
    r12 = v5433;

    // 0x140d8c097: mov r14, r13
    r14 = v5143;

    // 0x140d8c0a1: mov rsi, r14
    rsi = v5479;

    // 0x140d8c0a8: mov r8, r14
    r8 = v5479;

    // 0x140d8c0d9: mov rax, r8
    rax = v5554;

    // 0x140d8c0f6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3025;

    // 0x140d8c0fa: mov r10, rsi
    r10 = v5594;

    // 0x140d8c0fd: xor r10, rax
    r10 = t24;

    // 0x140d8c100: imul r10, rax
    r10 = t25;

    // 0x140d8c104: mov rdx, r10
    rdx = v5605;

    // 0x140d8c107: shr rdx, 0x3c
    rdx = t26;

    // 0x140d8c10b: mov r9, r10
    r9 = v5605;

    // 0x140d8c113: shr r9, cl
    r9 = t27;

    // 0x140d8c116: mov ecx, edx
    rcx = t28;

    // 0x140d8c118: shr r9, cl
    r9 = t29;

    // 0x140d8c11f: add r14, rdi
    r14 = v5405;

    // 0x140d8c122: xor r9, r10
    r9 = t30;

    // 0x140d8c125: imul r9, rax
    r9 = t31;

    // 0x140d8c133: mov r10, rsi
    r10 = v5594;

    // 0x140d8c136: xor r10, rdi
    r10 = t32;

    // 0x140d8c139: imul r10, rdi
    r10 = t33;

    // 0x140d8c13d: mov rdx, r10
    rdx = v5675;

    // 0x140d8c140: shr rdx, 0x3c
    rdx = t34;

    // 0x140d8c144: mov rax, r10
    rax = v5675;

    // 0x140d8c149: shr rax, cl
    rax = t35;

    // 0x140d8c14c: mov ecx, edx
    rcx = t36;

    // 0x140d8c14e: shr rax, cl
    rax = t37;

    // 0x140d8c151: xor rax, r10
    rax = t38;

    // 0x140d8c154: imul rax, rdi
    rax = t39;

    // 0x140d8c158: xor r9, rax
    r9 = t40;

    // 0x140d8c165: xor r10, r9
    r10 = t41;

    // 0x140d8c172: mov r9, rsi
    r9 = v5594;

    // 0x140d8c175: xor r9, rdi
    r9 = t42;

    // 0x140d8c178: imul r9, rdi
    r9 = t43;

    // 0x140d8c17c: mov rdx, r9
    rdx = v5747;

    // 0x140d8c17f: shr rdx, 0x3c
    rdx = t44;

    // 0x140d8c183: mov r11, r9
    r11 = v5747;

    // 0x140d8c188: shr r11, cl
    r11 = t45;

    // 0x140d8c18b: mov ecx, edx
    rcx = t46;

    // 0x140d8c18d: shr r11, cl
    r11 = t47;

    // 0x140d8c190: xor r11, r9
    r11 = t48;

    // 0x140d8c193: imul r11, rdi
    r11 = t49;

    // 0x140d8c197: xor r11, rax
    r11 = t50;

    // 0x140d8c1a4: xor rdi, r11
    rdi = t51;

    // 0x140d8c1a7: or rdi, r10
    rdi = t52;

    // 0x140d8c1b4: mov rcx, rsi
    rcx = v5594;

    // 0x140d8c1b7: xor rcx, r9
    rcx = t53;

    // 0x140d8c1ba: imul rcx, r9
    rcx = t54;

    // 0x140d8c1be: mov rdx, rcx
    rdx = v5826;

    // 0x140d8c1c1: shr rdx, 0x3c
    rdx = t55;

    // 0x140d8c1c5: mov r10, rcx
    r10 = v5826;

    // 0x140d8c1c8: mov rsi, rcx
    rsi = v5826;

    // 0x140d8c1cd: shr r10, cl
    r10 = t56;

    // 0x140d8c1d0: mov ecx, edx
    rcx = t57;

    // 0x140d8c1d2: shr r10, cl
    r10 = t58;

    // 0x140d8c1d5: xor r10, rsi
    r10 = t59;

    // 0x140d8c1d8: imul r10, r9
    r10 = t60;

    // 0x140d8c1dc: xor r10, rax
    r10 = t61;

    // 0x140d8c1e9: xor rax, r10
    rax = t62;

    // 0x140d8c1ec: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2880;

    // 0x140d8c1f6: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x140d8c215: mov r8, rdx
    r8 = v5925;

    // 0x140d8c21b: or rax, rdi
    rax = t63;

    // 0x140d8c21e: sete r9b
    r9 = t64;

    // 0x140d8c222: or r9d, dword ptr [rbp - 0x60]
    r9 = t65;

    // 0x140d8c230: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3591;

    // 0x140d8c234: xor rcx, rdi
    rcx = v5955;

    // 0x140d8c23b: mov rdx, rcx
    rdx = v5966;

    // 0x140d8c242: mov rax, rcx
    rax = v5966;

    // 0x140d8c245: mov rsi, rcx
    rsi = v5966;

    // 0x140d8c260: sub rax, r8
    rax = v6019;

    // 0x140d8c26d: mov rcx, qword ptr [rbp - 8]
    rcx = v3305;

    // 0x140d8c271: xor rcx, rdi
    rcx = v6035;

    // 0x140d8c278: mov rdx, rcx
    rdx = v6046;

    // 0x140d8c27f: mov r11, rcx
    r11 = v6046;

    // 0x140d8c282: mov rsi, rcx
    rsi = v6046;

    // 0x140d8c2aa: mov rax, r10
    rax = v5889;

    // 0x140d8c2bf: sub r11, r8
    r11 = v6133;

    // 0x140d8c2c2: sub r11, rcx
    r11 = v6152;

    // 0x140d8c2c5: mov rdx, rcx
    rdx = v6129;

    // 0x140d8c2d9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3567;

    // 0x140d8c2ef: add rax, r14
    rax = v5645;

    // 0x140d8c2f2: add rax, r9
    rax = v6228;

    // 0x140d8c30c: mov rbx, r13
    rbx = v5143;

    // 0x140d8c316: mov rdx, rbx
    rdx = v6265;

    // 0x140d8c31d: mov r8, r15
    r8 = v5893;

    // 0x140d8c327: mov r11, rbx
    r11 = v6265;

    // 0x140d8c341: mov r15, r13
    r15 = v5143;

    // 0x140d8c34b: mov rdx, r15
    rdx = v6335;

    // 0x140d8c352: mov r12, r15
    r12 = v6335;

    // 0x140d8c36a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2846;

    // 0x140d8c37d: mov r8, rcx
    r8 = v6394;

    // 0x140d8c3ac: mov rbx, r13
    rbx = v5143;

    // 0x140d8c3b6: mov rdx, rbx
    rdx = v6459;

    // 0x140d8c3bd: mov r12, rbx
    r12 = v6459;

    // 0x140d8c3f8: mov rbx, r13
    rbx = v5143;

    // 0x140d8c402: mov rdx, rbx
    rdx = v6556;

    // 0x140d8c409: mov r12, rbx
    r12 = v6556;

    // 0x140d8c43f: mov rdi, rdx
    rdi = v6637;

    // 0x140d8c45a: mov rdx, r13
    rdx = v6666;

    // 0x140d8c461: mov r15, r13
    r15 = v6666;

    // 0x140d8c482: mov rax, qword ptr [rbp - 0xb8]
    rax = v2792;

    // 0x140d8c496: sub r15, qword ptr [rbp - 0x48]
    r15 = v6748;

    // 0x140d8c49a: sub r15, qword ptr [rbp - 0x50]
    r15 = v6756;

    // 0x140d8c49e: sub r15, r9
    r15 = v6764;

    // 0x140d8c4a1: sub r15, r10
    r15 = v6772;

    // 0x140d8c4b4: mov rcx, rax
    rcx = v6719;

    // 0x140d8c4b7: add r14, qword ptr [rbp - 8]
    r14 = v6798;

    // 0x140d8c4bb: add r14, r9
    r14 = v6808;

    // 0x140d8c4be: add r14, r10
    r14 = v6816;

    // 0x140d8c4d2: add rax, rdx
    rax = v6834;

    // 0x140d8c4d9: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4440;

    // 0x140d8c4e0: or r10, r8
    r10 = v6400;

    // 0x140d8c4e3: or r10, qword ptr [rbp - 0x98]
    r10 = v4334;

    // 0x140d8c4fb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2805;

    // 0x140d8c502: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5453;

    // 0x140d8c506: sub rdx, rcx
    rdx = v6899;

    // 0x140d8c510: mov r15, qword ptr [rbp - 0x68]
    r15 = v5525;

    // 0x140d8c534: mov rax, qword ptr [rbp - 0x10]
    rax = v4610;

    // 0x140d8c538: imul r11, rax
    r11 = v6945;

    // 0x140d8c554: mov r8, qword ptr [rbp - 0x80]
    r8 = v5912;

    // 0x140d8c558: or r15, r8
    r15 = v6978;

    // 0x140d8c55b: or r10, r15
    r10 = v6980;

    // 0x140d8c55e: or r15, rax
    r15 = v6947;

    // 0x140d8c568: imul rdx, r15
    rdx = v6903;

    // 0x140d8c56c: add rdx, rcx
    rdx = v7012;

    // 0x140d8c579: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x140d8c580: sub r9, rdx
    r9 = t66;

    // 0x140d8c58d: add r13, r9
    r13 = t67;

    // 0x140d8c5a7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2861;

    // 0x140d8c5ab: imul r12, rcx
    r12 = t68;

    // 0x140d8c5af: sub rcx, rdx
    rcx = t69;

    // 0x140d8c5b2: add rcx, r9
    rcx = t70;

    // 0x140d8c5b5: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4586;

    // 0x140d8c5bc: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v6637;

    // 0x140d8c5c3: or rdi, rbx
    rdi = v7088;

    // 0x140d8c5c6: or rdi, r10
    rdi = v6987;

    // 0x140d8c5c9: sub r11, rsi
    r11 = v6949;

    // 0x140d8c5e1: mov rax, qword ptr [rbp - 0x38]
    rax = v6193;

    // 0x140d8c5e5: or rdi, rax
    rdi = v7137;

    // 0x140d8c5e8: mov r10, qword ptr [rbp - 0x60]
    r10 = v6111;

    // 0x140d8c5ec: or rdi, r10
    rdi = v7146;

    // 0x140d8c5ef: sub r11, rsi
    r11 = v7104;

    // 0x140d8c603: mov r8, rsi
    r8 = v7173;

    // 0x140d8c606: or r10, rax
    r10 = v7137;

    // 0x140d8c60d: sub rcx, r13
    rcx = v7078;

    // 0x140d8c61a: add rax, rcx
    rax = t71;

    // 0x140d8c61d: sub r12, rdx
    r12 = t72;

    // 0x140d8c620: lea rcx, [rdx + r13]
    rcx = v7016;

    // 0x140d8c624: sub r12, r13
    r12 = v7208;

    // 0x140d8c627: mov r9, qword ptr [rbp - 0x40]
    r9 = v6394;

    // 0x140d8c62f: add rcx, rax
    rcx = v7216;

    // 0x140d8c632: sub r12, rax
    r12 = v7218;

    // 0x140d8c63f: add rax, r12
    rax = t73;

    // 0x140d8c646: add rax, rcx
    rax = v7232;

    // 0x140d8c649: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2673;

    // 0x140d8c650: mov rcx, qword ptr [rbp - 8]
    rcx = v6846;

    // 0x140d8c669: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2946;

    // 0x140d8c670: sub rax, rdx
    rax = t74;

    // 0x140d8c67d: add rcx, rax
    rcx = t75;

    // 0x140d8c684: add rcx, rdx
    rcx = v7305;

    // 0x140d8c691: mov r12, qword ptr [rbp - 0x100]
    r12 = v3105;

    // 0x140d8c698: imul rax, r12
    rax = t76;

    // 0x140d8c69c: sub r12, rcx
    r12 = t77;

    // 0x140d8c6a3: sub rax, rcx
    rax = t78;

    // 0x140d8c6a6: sub rax, r12
    rax = v7357;

    // 0x140d8c6a9: add r12, rcx
    r12 = v7329;

    // 0x140d8c6b0: add r12, rax
    r12 = v7373;

    // 0x140d8c6c4: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3064;

    // 0x140d8c6cb: sub rax, rdx
    rax = t79;

    // 0x140d8c6d8: add rcx, rax
    rcx = t80;

    // 0x140d8c6df: add rcx, rdx
    rcx = v7413;

    // 0x140d8c6ec: sub rax, rcx
    rax = t81;

    // 0x140d8c6f3: add rax, rcx
    rax = v7437;

    // 0x140d8c715: add rcx, rax
    rcx = v7484;

    // 0x140d8c731: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3079;

    // 0x140d8c740: add rax, rcx
    rax = v7511;

    // 0x140d8c754: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3092;

    // 0x140d8c763: mov rdi, rbx
    rdi = v7088;

    // 0x140d8c766: add rax, rcx
    rax = v7542;

    // 0x140d8c770: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2880;

    // 0x140d8c781: mov r12, qword ptr [rbp - 0x128]
    r12 = v3131;

    // 0x140d8c788: mov rcx, r12
    rcx = v7599;

    // 0x140d8c78b: and rcx, 0xffffffffffffff00
    rcx = t82;

    // 0x140d8c795: or rax, rcx
    rax = t83;

    // 0x140d8c798: sub r12, rax
    r12 = t84;

    // 0x140d8c79b: imul r12, qword ptr [rbp - 0x98]
    r12 = v7619;

    // 0x140d8c7a3: add r12, rax
    r12 = t85;

    // 0x140d8c7a6: mov rax, qword ptr [rbp - 0x20]
    rax = v5453;

    // 0x140d8c7aa: sub rax, r12
    rax = t86;

    // 0x140d8c7ad: mov rcx, r12
    rcx = v7631;

    // 0x140d8c7b4: mov rdx, rax
    rdx = v7651;

    // 0x140d8c7b7: sub r11, r8
    r11 = v7155;

    // 0x140d8c7ba: mov rbx, r8
    rbx = v7177;

    // 0x140d8c7cf: sub r11, r10
    r11 = v7657;

    // 0x140d8c7e3: sub r11, r15
    r11 = v7681;

    // 0x140d8c7f7: or rdi, r9
    rdi = v7226;

    // 0x140d8c7fa: mov rax, qword ptr [rbp - 0x130]
    rax = v3118;

    // 0x140d8c801: sub rax, rcx
    rax = t87;

    // 0x140d8c804: add rcx, rdx
    rcx = v7649;

    // 0x140d8c807: sub rax, rdx
    rax = v7734;

    // 0x140d8c80e: add rax, rcx
    rax = v7742;

    // 0x140d8c836: mov rdi, rsi
    rdi = v7575;

    // 0x140d8c8c6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6729;

    // 0x140d8c8f2: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2792;

    // 0x140d8c959: imul rax, qword ptr [rbp - 0x10]
    rax = v8211;

    // 0x140d8c965: add rax, qword ptr [rbp - 0xa0]
    rax = v8217;

    // 0x140d8c96c: add rax, qword ptr [rbp - 0x28]
    rax = v8225;

    // 0x140d8c970: add rax, rbx
    rax = v8233;

    // 0x140d8c973: add rax, r10
    rax = v8241;

    // 0x140d8c976: add rax, r15
    rax = v8249;

    // 0x140d8c979: add rax, r12
    rax = v8257;

    // 0x140d8c98d: mov r12, r13
    r12 = v7270;

    // 0x140d8c997: pop rbp
    rbp = v2057;

    // 0x142bd308f: mov rbp, rsp
    rbp = v8306;

    // 0x142bd30a0: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142bd30c1: imul r12, rax
    r12 = t88;

    // 0x142bd30ca: mov r15d, r12d
    r15 = t89;

    // 0x142bd30cd: and r15d, esi
    r15 = t90;

    // 0x142bd30d5: lea edi, [r12 + rax]
    rdi = t91;

    // 0x142bd30d9: and edi, esi
    rdi = t92;

    // 0x142bd30db: mov rdx, r12
    rdx = v8356;

    // 0x142bd30de: shr rdx, 0x1c
    rdx = t93;

    // 0x142bd30e2: mov ecx, edx
    rcx = t94;

    // 0x142bd30e4: and ecx, esi
    rcx = t95;

    // 0x142bd30ed: setb cl
    rcx = t96;

    // 0x142bd30f0: lea eax, [rcx + rdx]
    rax = t97;

    // 0x142bd30f3: mov r8, rax
    r8 = v8431;

    // 0x142bd30f6: shl r8, 0x1c
    r8 = t98;

    // 0x142bd30fa: or rdi, r8
    rdi = t99;

    // 0x142bd30fd: mov r9, r12
    r9 = v8356;

    // 0x142bd3107: shr r9, 0x38
    r9 = t100;

    // 0x142bd3110: sete al
    rax = t101;

    // 0x142bd3113: and cl, al
    rcx = t102;

    // 0x142bd3115: add cl, r9b
    rcx = t103;

    // 0x142bd3118: movzx eax, cl
    rax = t104;

    // 0x142bd311b: shl rax, 0x38
    rax = t105;

    // 0x142bd3129: and rdi, rcx
    rdi = t106;

    // 0x142bd312c: or rdi, rax
    rdi = t107;

    // 0x142bd3182: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8291;

    // 0x142bd3189: mov r10, qword ptr [rcx + 0x120]
    r10 = v2057;

    // 0x142bd3197: mov r11, rbx
    r11 = v8620;

    // 0x142bd319a: sub r11, r10
    r11 = t108;

    // 0x142bd319d: mov rcx, r11
    rcx = v8624;

    // 0x142bd31a0: sub rcx, rax
    rcx = t109;

    // 0x142bd31ad: add r8, rcx
    r8 = t110;

    // 0x142bd31b9: imul r8, rcx
    r8 = v8644;

    // 0x142bd31bd: add rax, r10
    rax = t111;

    // 0x142bd31c0: mov r13, r10
    r13 = v8618;

    // 0x142bd31c3: add rax, r8
    rax = t112;

    // 0x142bd31ca: mov rax, rbx
    rax = v8620;

    // 0x142bd31cd: sub rax, rdi
    rax = t113;

    // 0x142bd31d0: imul rax, rcx
    rax = v8698;

    // 0x142bd31d8: lea r10d, [r12 + 4]
    r10 = t114;

    // 0x142bd31e2: and r10d, eax
    r10 = t115;

    // 0x142bd31e8: adc edx, 0
    rdx = t116;

    // 0x142bd31eb: mov edi, edx
    rdi = t116;

    // 0x142bd31ed: shl rdx, 0x1c
    rdx = t117;

    // 0x142bd31f1: or r10, rdx
    r10 = t118;

    // 0x142bd31f4: and edi, eax
    rdi = t119;

    // 0x142bd31f9: adc r9b, 0
    r9 = t120;

    // 0x142bd31fd: movzx edx, r9b
    rdx = t121;

    // 0x142bd3201: shl rdx, 0x38
    rdx = t122;

    // 0x142bd320f: and r10, rsi
    r10 = t123;

    // 0x142bd3212: or r10, rdx
    r10 = t124;

    // 0x142bd3222: mov rdx, r11
    rdx = v8624;

    // 0x142bd3225: sub rdx, rdi
    rdx = t125;

    // 0x142bd3232: add rsi, rdx
    rsi = t126;

    // 0x142bd3235: imul rsi, rcx
    rsi = v8839;

    // 0x142bd3239: add rdi, r13
    rdi = t127;

    // 0x142bd3243: add rdi, rsi
    rdi = t128;

    // 0x142bd3257: mov r12, qword ptr [rbp - 0x90]
    r12 = v8291;

    // 0x142bd325e: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x142bd3266: mov rdx, rbx
    rdx = v8620;

    // 0x142bd326c: mov rdi, rdx
    rdi = v8904;

    // 0x142bd327f: sub rbx, r10
    rbx = t129;

    // 0x142bd3282: imul rbx, rcx
    rbx = v8932;

    // 0x142bd328a: imul rsi, rcx
    rsi = v8924;

    // 0x142bd32a2: mov rbx, r8
    rbx = v8976;

    // 0x142bd32cb: imul r8, rbx
    r8 = v9007;

    // 0x142bd32f3: imul rsi, rcx
    rsi = v9073;

    // 0x142bd3324: imul rdi, rbx
    rdi = v9112;

    // 0x142bd333c: sub r11, rsi
    r11 = t130;

    // 0x142bd3349: add rdx, r11
    rdx = t131;

    // 0x142bd334c: imul rdx, rcx
    rdx = v9189;

    // 0x142bd3350: add rsi, r13
    rsi = t132;

    // 0x142bd3353: add rsi, rdx
    rsi = t133;

    // 0x142bd335a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142bd33aa: imul rdx, qword ptr [rbp - 0x10]
    rdx = v9259;

    // 0x142bd33cc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8548;

    // 0x142bd33d0: imul rcx, rdi
    rcx = v9311;

    // 0x142bd341f: imul rdx, rdi
    rdx = v9426;

    // 0x142bd3456: mov r15, rcx
    r15 = v9491;

    // 0x142bd3459: imul rsi, rbx
    rsi = v9465;

    // 0x142bd345d: mov r13, rbx
    r13 = v8978;

    // 0x142bd346c: mov r11, r12
    r11 = v8898;

    // 0x142bd3479: mov r8, r9
    r8 = v9518;

    // 0x142bd3483: mov rdx, r8
    rdx = v9533;

    // 0x142bd3491: mov rbx, r8
    rbx = v9533;

    // 0x142bd34b2: mov r12, r9
    r12 = v9518;

    // 0x142bd34bc: mov rdx, r12
    rdx = v9613;

    // 0x142bd34c3: mov rsi, r12
    rsi = v9613;

    // 0x142bd34e8: mov r8, r9
    r8 = v9518;

    // 0x142bd34f2: mov rdx, r8
    rdx = v9679;

    // 0x142bd34f9: mov r12, r8
    r12 = v9679;

    // 0x142bd3527: mov r8, r9
    r8 = v9518;

    // 0x142bd3531: mov rdx, r8
    rdx = v9750;

    // 0x142bd3538: mov r12, r8
    r12 = v9750;

    // 0x142bd355c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9379;

    // 0x142bd3563: imul rdx, r13
    rdx = v9810;

    // 0x142bd358b: mov rcx, qword ptr [r11]
    rcx = v7272;

    // 0x142bd3595: mov rcx, qword ptr [r11 + 8]
    rcx = v7262;

    // 0x142bd359d: mov rcx, qword ptr [r11 + 0x30]
    rcx = v7385;

    // 0x142bd35a5: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x142bd35b0: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v7459;

    // 0x142bd35be: mov rcx, qword ptr [r11 + 0xf0]
    rcx = v7494;

    // 0x142bd35cc: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x142bd35da: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x142bd35e8: mov rcx, qword ptr [r11 + 0x170]
    rcx = v7762;

    // 0x142bd3603: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8513;

    // 0x142bd3607: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8706;

    // 0x142bd3624: mov rdx, r9
    rdx = v10012;

    // 0x142bd362b: mov r13, r9
    r13 = v10012;

    // 0x142bd3642: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8677;

    // 0x142bd3663: mov rax, qword ptr [rbp - 0x28]
    rax = v8940;

    // 0x142bd366e: mov r11, rcx
    r11 = v10099;

    // 0x142bd367b: mov r10, r12
    r10 = v10097;

    // 0x142bd367e: xor r10, rsi
    r10 = v10103;

    // 0x142bd3685: mov rdx, r10
    rdx = v10114;

    // 0x142bd3693: mov r9, r10
    r9 = v10114;

    // 0x142bd36a3: mov r15, r11
    r15 = v10164;

    // 0x142bd36b4: mov rbx, r12
    rbx = v10097;

    // 0x142bd36b7: xor rbx, r11
    rbx = v10184;

    // 0x142bd36be: mov rdx, rbx
    rdx = v10195;

    // 0x142bd36c5: mov r8, rbx
    r8 = v10195;

    // 0x142bd36ed: mov r10, r12
    r10 = v10097;

    // 0x142bd36f0: xor r10, rsi
    r10 = v10257;

    // 0x142bd36f7: mov rdx, r10
    rdx = v10268;

    // 0x142bd36fe: mov r11, r10
    r11 = v10268;

    // 0x142bd373f: mov r15, r14
    r15 = v8352;

    // 0x142bd3742: mov r14, qword ptr [rbp - 0x10]
    r14 = v8578;

    // 0x142bd3757: sub rsi, rdi
    rsi = v10378;

    // 0x142bd375a: imul rsi, rdx
    rsi = v10380;

    // 0x142bd3775: mov r10, r12
    r10 = v10097;

    // 0x142bd3778: xor r10, r8
    r10 = v10412;

    // 0x142bd377f: mov rdx, r10
    rdx = v10423;

    // 0x142bd3786: mov r11, r10
    r11 = v10423;

    // 0x142bd379a: mov r8, r14
    r8 = v10358;

    // 0x142bd37c5: mov rbx, rdx
    rbx = v10509;

    // 0x142bd37d6: mov r10, r12
    r10 = v10097;

    // 0x142bd37e0: xor r10, r8
    r10 = v10529;

    // 0x142bd37e7: mov rdx, r10
    rdx = v10551;

    // 0x142bd37ee: mov r11, r10
    r11 = v10551;

    // 0x142bd37f8: shr r11, cl
    r11 = v10568;

    // 0x142bd3805: add rsi, rdi
    rsi = v10388;

    // 0x142bd3822: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8339;

    // 0x142bd3829: mov r8, r10
    r8 = v10630;

    // 0x142bd382c: xor r8, rdi
    r8 = t134;

    // 0x142bd382f: imul r8, rdi
    r8 = t135;

    // 0x142bd3833: mov rdx, r8
    rdx = v10641;

    // 0x142bd3836: shr rdx, 0x3c
    rdx = t136;

    // 0x142bd3841: mov r9, r8
    r9 = v10641;

    // 0x142bd3846: shr r9, cl
    r9 = t137;

    // 0x142bd3849: mov ecx, edx
    rcx = t138;

    // 0x142bd384b: shr r9, cl
    r9 = t139;

    // 0x142bd3852: add r14, rsi
    r14 = v10602;

    // 0x142bd3855: xor r9, r8
    r9 = t140;

    // 0x142bd3858: imul r9, rdi
    r9 = t141;

    // 0x142bd3866: mov rdi, r10
    rdi = v10630;

    // 0x142bd3869: xor rdi, rsi
    rdi = t142;

    // 0x142bd386c: imul rdi, rsi
    rdi = t143;

    // 0x142bd3870: mov rdx, rdi
    rdx = v10726;

    // 0x142bd3873: shr rdx, 0x3c
    rdx = t144;

    // 0x142bd3877: mov r8, rdi
    r8 = v10726;

    // 0x142bd387c: shr r8, cl
    r8 = t145;

    // 0x142bd387f: mov ecx, edx
    rcx = t146;

    // 0x142bd3881: shr r8, cl
    r8 = t147;

    // 0x142bd3884: xor r8, rdi
    r8 = t148;

    // 0x142bd3887: imul r8, rsi
    r8 = t149;

    // 0x142bd388b: xor r8, r9
    r8 = t150;

    // 0x142bd3898: xor rsi, r8
    rsi = t151;

    // 0x142bd38a5: mov r8, r10
    r8 = v10630;

    // 0x142bd38a8: mov r11, r10
    r11 = v10630;

    // 0x142bd38ab: xor r8, rdi
    r8 = t152;

    // 0x142bd38ae: imul r8, rdi
    r8 = t153;

    // 0x142bd38b2: mov rdx, r8
    rdx = v10800;

    // 0x142bd38b5: shr rdx, 0x3c
    rdx = t154;

    // 0x142bd38b9: mov r10, r8
    r10 = v10800;

    // 0x142bd38be: shr r10, cl
    r10 = t155;

    // 0x142bd38c1: mov ecx, edx
    rcx = t156;

    // 0x142bd38c3: shr r10, cl
    r10 = t157;

    // 0x142bd38c6: xor r10, r8
    r10 = t158;

    // 0x142bd38c9: imul r10, rdi
    r10 = t159;

    // 0x142bd38cd: xor r10, r9
    r10 = t160;

    // 0x142bd38da: xor rcx, r10
    rcx = t161;

    // 0x142bd38e0: mov r13, r15
    r13 = v10356;

    // 0x142bd38e3: mov r10, qword ptr [rbp - 0x20]
    r10 = v8548;

    // 0x142bd38fe: imul rdi, rdx
    rdi = v10876;

    // 0x142bd3902: mov r15, rdi
    r15 = v10897;

    // 0x142bd3905: or rcx, rsi
    rcx = t162;

    // 0x142bd3908: sete bl
    rbx = t163;

    // 0x142bd3915: mov rdi, r11
    rdi = v10791;

    // 0x142bd3918: xor rdi, rsi
    rdi = t164;

    // 0x142bd391b: imul rdi, rsi
    rdi = t165;

    // 0x142bd391f: mov rdx, rdi
    rdx = v10923;

    // 0x142bd3922: shr rdx, 0x3c
    rdx = t166;

    // 0x142bd3926: mov r8, rdi
    r8 = v10923;

    // 0x142bd392b: shr r8, cl
    r8 = t167;

    // 0x142bd392e: mov ecx, edx
    rcx = t168;

    // 0x142bd3930: shr r8, cl
    r8 = t169;

    // 0x142bd393d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8870;

    // 0x142bd3945: and bl, r10b
    rbx = t170;

    // 0x142bd3948: xor r8, rdi
    r8 = t171;

    // 0x142bd394b: imul r8, rsi
    r8 = t172;

    // 0x142bd394f: xor r8, r9
    r8 = t173;

    // 0x142bd3961: sete dl
    rdx = t174;

    // 0x142bd3964: mov r10, rdx
    r10 = v11010;

    // 0x142bd3971: mov rdi, r11
    rdi = v10791;

    // 0x142bd3974: xor rdi, rsi
    rdi = t175;

    // 0x142bd3977: imul rdi, rsi
    rdi = t176;

    // 0x142bd397b: mov rdx, rdi
    rdx = v11025;

    // 0x142bd397e: shr rdx, 0x3c
    rdx = t177;

    // 0x142bd3982: mov r8, rdi
    r8 = v11025;

    // 0x142bd3987: shr r8, cl
    r8 = t178;

    // 0x142bd398a: mov ecx, edx
    rcx = t179;

    // 0x142bd398c: shr r8, cl
    r8 = t180;

    // 0x142bd398f: movzx eax, bl
    rax = t181;

    // 0x142bd3992: and r10d, eax
    r10 = t182;

    // 0x142bd3999: xor r8, rdi
    r8 = t183;

    // 0x142bd399c: imul r8, rsi
    r8 = t184;

    // 0x142bd39a0: xor r8, r9
    r8 = t185;

    // 0x142bd39a3: sub r8, r14
    r8 = t186;

    // 0x142bd39ad: sub r8, r15
    r8 = t187;

    // 0x142bd39b0: mov rbx, r15
    rbx = v10901;

    // 0x142bd39c1: add r15, r8
    r15 = t188;

    // 0x142bd39ce: mov r8, qword ptr [rbp - 0x18]
    r8 = v9895;

    // 0x142bd39d2: mov rdi, r8
    rdi = v11152;

    // 0x142bd39d5: xor rdi, rsi
    rdi = t189;

    // 0x142bd39d8: imul rdi, rsi
    rdi = t190;

    // 0x142bd39dc: mov rdx, rdi
    rdx = v11163;

    // 0x142bd39df: shr rdx, 0x3c
    rdx = t191;

    // 0x142bd39f1: mov r10, rdi
    r10 = v11163;

    // 0x142bd39f6: shr r10, cl
    r10 = t192;

    // 0x142bd39f9: mov ecx, edx
    rcx = t193;

    // 0x142bd39fb: shr r10, cl
    r10 = t194;

    // 0x142bd39fe: xor r10, rdi
    r10 = t195;

    // 0x142bd3a01: imul r10, rsi
    r10 = t196;

    // 0x142bd3a0f: mov rdi, r8
    rdi = v11152;

    // 0x142bd3a12: mov r9, r8
    r9 = v11152;

    // 0x142bd3a15: xor rdi, rsi
    rdi = t197;

    // 0x142bd3a18: imul rdi, rsi
    rdi = t198;

    // 0x142bd3a1c: mov rdx, rdi
    rdx = v11249;

    // 0x142bd3a1f: shr rdx, 0x3c
    rdx = t199;

    // 0x142bd3a23: mov r11, rdi
    r11 = v11249;

    // 0x142bd3a28: shr r11, cl
    r11 = t200;

    // 0x142bd3a2b: mov ecx, edx
    rcx = t201;

    // 0x142bd3a2d: shr r11, cl
    r11 = t202;

    // 0x142bd3a30: xor r11, rdi
    r11 = t203;

    // 0x142bd3a33: imul r11, rsi
    r11 = t204;

    // 0x142bd3a37: xor r11, r10
    r11 = t205;

    // 0x142bd3a44: xor r8, r11
    r8 = t206;

    // 0x142bd3a51: mov rdi, r9
    rdi = v11240;

    // 0x142bd3a54: mov r12, r9
    r12 = v11240;

    // 0x142bd3a57: xor rdi, rsi
    rdi = t207;

    // 0x142bd3a5a: imul rdi, rsi
    rdi = t208;

    // 0x142bd3a5e: mov rdx, rdi
    rdx = v11323;

    // 0x142bd3a61: shr rdx, 0x3c
    rdx = t209;

    // 0x142bd3a65: mov r11, rdi
    r11 = v11323;

    // 0x142bd3a6a: shr r11, cl
    r11 = t210;

    // 0x142bd3a6d: mov ecx, edx
    rcx = t211;

    // 0x142bd3a6f: shr r11, cl
    r11 = t212;

    // 0x142bd3a72: xor r11, rdi
    r11 = t213;

    // 0x142bd3a75: imul r11, rsi
    r11 = t214;

    // 0x142bd3a79: xor r11, r10
    r11 = t215;

    // 0x142bd3a86: xor rcx, r11
    rcx = t216;

    // 0x142bd3a89: imul r15, qword ptr [rbp - 0x10]
    r15 = t217;

    // 0x142bd3a91: mov r11, qword ptr [rbp - 0x50]
    r11 = v8978;

    // 0x142bd3a98: lea rdi, [rbx + r15]
    rdi = t218;

    // 0x142bd3a9c: add rdi, r14
    rdi = t219;

    // 0x142bd3aa9: sub rsi, rdi
    rsi = t220;

    // 0x142bd3ab3: imul rsi, rdx
    rsi = v11411;

    // 0x142bd3ab7: or rcx, r8
    rcx = t221;

    // 0x142bd3ac4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9035;

    // 0x142bd3ad6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9151;

    // 0x142bd3ae2: sete r8b
    r8 = t222;

    // 0x142bd3af0: mov rdx, r12
    rdx = v11314;

    // 0x142bd3af3: xor rdx, r9
    rdx = t223;

    // 0x142bd3af6: imul rdx, r9
    rdx = t224;

    // 0x142bd3afa: mov rbx, rdx
    rbx = v11479;

    // 0x142bd3afd: shr rbx, 0x3c
    rbx = t225;

    // 0x142bd3b01: mov r13, rdx
    r13 = v11479;

    // 0x142bd3b06: shr r13, cl
    r13 = t226;

    // 0x142bd3b09: mov ecx, ebx
    rcx = t227;

    // 0x142bd3b0b: shr r13, cl
    r13 = t228;

    // 0x142bd3b18: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9209;

    // 0x142bd3b1c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v9908;

    // 0x142bd3b27: and r8b, r11b
    r8 = t229;

    // 0x142bd3b2a: xor r13, rdx
    r13 = t230;

    // 0x142bd3b2d: imul r13, r9
    r13 = t231;

    // 0x142bd3b31: xor r13, r10
    r13 = t232;

    // 0x142bd3b43: sete dl
    rdx = t233;

    // 0x142bd3b46: mov r11, rdx
    r11 = v11572;

    // 0x142bd3b53: mov r12, qword ptr [rbp - 0x18]
    r12 = v9895;

    // 0x142bd3b57: mov rbx, r12
    rbx = v11578;

    // 0x142bd3b5a: xor rbx, r9
    rbx = t234;

    // 0x142bd3b5d: imul rbx, r9
    rbx = t235;

    // 0x142bd3b61: mov rdx, rbx
    rdx = v11589;

    // 0x142bd3b64: shr rdx, 0x3c
    rdx = t236;

    // 0x142bd3b68: mov r13, rbx
    r13 = v11589;

    // 0x142bd3b6d: shr r13, cl
    r13 = t237;

    // 0x142bd3b70: mov ecx, edx
    rcx = t238;

    // 0x142bd3b72: shr r13, cl
    r13 = t239;

    // 0x142bd3b75: movzx eax, r8b
    rax = t240;

    // 0x142bd3b79: and r11d, eax
    r11 = t241;

    // 0x142bd3b7c: xor r13, rbx
    r13 = t242;

    // 0x142bd3b7f: imul r13, r9
    r13 = t243;

    // 0x142bd3b83: xor r13, r10
    r13 = t244;

    // 0x142bd3b86: sub r13, qword ptr [rbp - 0xc8]
    r13 = t245;

    // 0x142bd3b8d: sub r13, qword ptr [rbp - 0x48]
    r13 = t246;

    // 0x142bd3b91: sub r13, r15
    r13 = t247;

    // 0x142bd3b94: sub r13, rsi
    r13 = t248;

    // 0x142bd3ba1: add rax, r13
    rax = t249;

    // 0x142bd3ba4: add rdi, qword ptr [rbp - 0xb8]
    rdi = t250;

    // 0x142bd3bab: add rdi, rsi
    rdi = t251;

    // 0x142bd3bb8: add rcx, rdi
    rcx = t252;

    // 0x142bd3bbb: imul rax, r11
    rax = t253;

    // 0x142bd3bbf: mov r15, r11
    r15 = v11628;

    // 0x142bd3bc2: add rcx, rax
    rcx = t254;

    // 0x142bd3bc9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10164;

    // 0x142bd3bcd: mov r11, qword ptr [rbp - 0x60]
    r11 = v9882;

    // 0x142bd3bf1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10863;

    // 0x142bd3c00: mov rsi, r14
    rsi = v11447;

    // 0x142bd3c06: mov rdx, rax
    rdx = v11762;

    // 0x142bd3c09: sub rdx, r11
    rdx = t255;

    // 0x142bd3c0c: add rdx, rsi
    rdx = v11796;

    // 0x142bd3c0f: imul rdx, qword ptr [rbp - 0x40]
    rdx = v11804;

    // 0x142bd3c1e: imul rsi, r11
    rsi = t256;

    // 0x142bd3c22: sub rax, rdx
    rax = t257;

    // 0x142bd3c25: add rsi, rax
    rsi = t258;

    // 0x142bd3c28: mov r10, qword ptr [rbp - 0x28]
    r10 = v10509;

    // 0x142bd3c3d: mov r9, rax
    r9 = v11822;

    // 0x142bd3c40: sub r9, r11
    r9 = t259;

    // 0x142bd3c43: add r8, qword ptr [rbp - 0xc0]
    r8 = t260;

    // 0x142bd3c4a: add r8, r9
    r8 = t261;

    // 0x142bd3c4d: sub r8, rsi
    r8 = v11871;

    // 0x142bd3c58: mov rdi, r14
    rdi = v11447;

    // 0x142bd3c68: add rcx, r8
    rcx = t262;

    // 0x142bd3c6b: add rdi, r9
    rdi = v11855;

    // 0x142bd3c6e: add rbx, r11
    rbx = v11748;

    // 0x142bd3c71: add rbx, rdx
    rbx = t263;

    // 0x142bd3c74: sub rdi, rsi
    rdi = v11923;

    // 0x142bd3c77: sub rax, rsi
    rax = v11822;

    // 0x142bd3c7a: add rbx, rsi
    rbx = v11939;

    // 0x142bd3c7d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11064;

    // 0x142bd3c81: or rdx, qword ptr [rbp - 0x30]
    rdx = t264;

    // 0x142bd3c85: imul rcx, rdx
    rcx = t265;

    // 0x142bd3c89: mov r9, rdx
    r9 = v11973;

    // 0x142bd3c90: sub rdi, rcx
    rdi = t266;

    // 0x142bd3c93: sub rax, rcx
    rax = t267;

    // 0x142bd3c96: add rbx, rcx
    rbx = t268;

    // 0x142bd3c99: mov r8, qword ptr [rbp - 0x20]
    r8 = v11419;

    // 0x142bd3c9d: imul rdi, r8
    rdi = v11997;

    // 0x142bd3ca1: sub rax, rdi
    rax = t269;

    // 0x142bd3ca4: add rbx, rdi
    rbx = t270;

    // 0x142bd3cab: imul rax, r15
    rax = t271;

    // 0x142bd3caf: add rbx, rax
    rbx = t272;

    // 0x142bd3cb6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9908;

    // 0x142bd3cbd: mov rsi, r12
    rsi = v11578;

    // 0x142bd3cc0: sub rsi, rcx
    rsi = t273;

    // 0x142bd3cc3: mov al, byte ptr [rbp - 0x58]
    rax = t274;

    // 0x142bd3cc6: or al, byte ptr [rbp - 1]
    rax = t274;

    // 0x142bd3cd7: or r10, rax
    r10 = v12111;

    // 0x142bd3cde: mov rax, r10
    rax = v12129;

    // 0x142bd3ce5: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9960;

    // 0x142bd3cec: sub rdx, rcx
    rdx = t275;

    // 0x142bd3cef: sub rdx, rax
    rdx = v12155;

    // 0x142bd3cf2: imul rdx, r9
    rdx = t276;

    // 0x142bd3cf6: add rdx, rax
    rdx = v12171;

    // 0x142bd3cf9: add rcx, rdx
    rcx = t277;

    // 0x142bd3cfc: mov rax, rsi
    rax = v12081;

    // 0x142bd3cff: sub rax, rdx
    rax = t278;

    // 0x142bd3d02: neg rdx
    rdx = t279;

    // 0x142bd3d05: imul rdx, r8
    rdx = v12201;

    // 0x142bd3d09: add rcx, rdx
    rcx = t280;

    // 0x142bd3d0c: sub rax, rdx
    rax = t281;

    // 0x142bd3d0f: imul rax, r15
    rax = t282;

    // 0x142bd3d13: add rax, rcx
    rax = t283;

    // 0x142bd3d1d: mov r11, qword ptr [rbp - 0xe0]
    r11 = v9947;

    // 0x142bd3d24: or eax, r11d
    rax = t284;

    // 0x142bd3d27: lea r15d, [r14 + r11]
    r15 = t285;

    // 0x142bd3d2b: mov ecx, r15d
    rcx = t285;

    // 0x142bd3d31: mov eax, r11d
    rax = t286;

    // 0x142bd3d39: and eax, edx
    rax = t287;

    // 0x142bd3d3b: and ecx, edx
    rcx = t288;

    // 0x142bd3d40: mov rdi, r11
    rdi = v12254;

    // 0x142bd3d43: shr rdi, 0x1c
    rdi = t289;

    // 0x142bd3d47: mov r13d, edi
    r13 = t290;

    // 0x142bd3d4a: and r13d, edx
    r13 = t291;

    // 0x142bd3d53: mov r12, r14
    r12 = v11447;

    // 0x142bd3d5a: lea r8d, [r12 + rdi]
    r8 = t292;

    // 0x142bd3d5e: or edi, r12d
    rdi = t293;

    // 0x142bd3d6e: seta al
    rax = t294;

    // 0x142bd3d71: add r8d, esi
    r8 = t292;

    // 0x142bd3d74: mov edx, r8d
    rdx = t292;

    // 0x142bd3d77: and edx, r10d
    rdx = t295;

    // 0x142bd3d7d: sub r8d, eax
    r8 = t296;

    // 0x142bd3d80: and r10d, r8d
    r10 = t297;

    // 0x142bd3d83: shl r8, 0x1c
    r8 = t298;

    // 0x142bd3d87: or r15, r8
    r15 = v12424;

    // 0x142bd3d8a: mov r9, r11
    r9 = v12254;

    // 0x142bd3d8d: shr r9, 0x38
    r9 = t299;

    // 0x142bd3d91: mov r8, r14
    r8 = v11447;

    // 0x142bd3d9b: or bl, r9b
    rbx = t300;

    // 0x142bd3d9e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10863;

    // 0x142bd3dae: seta r13b
    r13 = t301;

    // 0x142bd3dc9: seta dl
    rdx = t302;

    // 0x142bd3dcc: mov r10, qword ptr [rbp - 0x110]
    r10 = v9350;

    // 0x142bd3dd3: mov r12, qword ptr [rbp - 0x98]
    r12 = v9812;

    // 0x142bd3dda: mov r13, qword ptr [rbp - 0x100]
    r13 = v9583;

    // 0x142bd3de5: add edi, eax
    rdi = t303;

    // 0x142bd3de7: neg edi
    rdi = t304;

    // 0x142bd3def: sete dil
    rdi = t305;

    // 0x142bd3df3: and al, dil
    rax = t306;

    // 0x142bd3df6: or al, dl
    rax = t307;

    // 0x142bd3df8: add al, bl
    rax = t308;

    // 0x142bd3dfa: mul cl
    rax = t309;

    // 0x142bd3dfc: add r8b, r9b
    r8 = t300;

    // 0x142bd3dff: add r8b, sil
    r8 = t300;

    // 0x142bd3e0c: and r15, rcx
    r15 = t310;

    // 0x142bd3e0f: add r8b, al
    r8 = t311;

    // 0x142bd3e12: movzx eax, r8b
    rax = t312;

    // 0x142bd3e16: shl rax, 0x38
    rax = t313;

    // 0x142bd3e1a: or r15, rax
    r15 = t314;

    // 0x142bd3e1d: mov rcx, r14
    rcx = v11447;

    // 0x142bd3e20: or rcx, r11
    rcx = v12254;

    // 0x142bd3e23: lea rax, [r14 + r11]
    rax = v12254;

    // 0x142bd3e27: mov rdx, rax
    rdx = v12663;

    // 0x142bd3e2d: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9921;

    // 0x142bd3e34: sub r9, r15
    r9 = t315;

    // 0x142bd3e37: mov rcx, r9
    rcx = v12677;

    // 0x142bd3e3a: mov r13, qword ptr [rbp - 0x58]
    r13 = v12129;

    // 0x142bd3e42: mov r8, qword ptr [rbp - 0x120]
    r8 = v9278;

    // 0x142bd3e49: sub r8, r15
    r8 = t316;

    // 0x142bd3e4c: sub r8, rcx
    r8 = v12695;

    // 0x142bd3e4f: mov r12, qword ptr [rbp - 0x48]
    r12 = v11973;

    // 0x142bd3e53: imul r8, r12
    r8 = t317;

    // 0x142bd3e61: mov rdi, r11
    rdi = v12254;

    // 0x142bd3e64: and rdi, rsi
    rdi = t318;

    // 0x142bd3e67: and rdx, rsi
    rdx = t319;

    // 0x142bd3e6e: shr r11, 0x27
    r11 = t320;

    // 0x142bd3e75: or ebx, r11d
    rbx = t321;

    // 0x142bd3e7b: adc r14d, r11d
    r14 = t322;

    // 0x142bd3e84: sbb r14d, ebx
    r14 = t323;

    // 0x142bd3e87: lea rdx, [rcx + r15]
    rdx = v12647;

    // 0x142bd3e8b: shl r14, 0x27
    r14 = t324;

    // 0x142bd3e8f: sub rax, rdx
    rax = t325;

    // 0x142bd3e92: add rax, r14
    rax = t326;

    // 0x142bd3e95: add rdx, r8
    rdx = t327;

    // 0x142bd3e98: sub rax, r8
    rax = t328;

    // 0x142bd3e9b: add r8, rcx
    r8 = v12713;

    // 0x142bd3e9e: mov rsi, r9
    rsi = v12677;

    // 0x142bd3ea1: sub rsi, r8
    rsi = t329;

    // 0x142bd3ea4: mov r10, qword ptr [rbp - 0x20]
    r10 = v11419;

    // 0x142bd3ea8: imul rax, r10
    rax = v12833;

    // 0x142bd3eac: add rdx, rax
    rdx = t330;

    // 0x142bd3eaf: sub rsi, rax
    rsi = t331;

    // 0x142bd3eb2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11725;

    // 0x142bd3eb6: imul rsi, rdi
    rsi = t332;

    // 0x142bd3eba: add rsi, rdx
    rsi = t333;

    // 0x142bd3ec7: mov rax, qword ptr [rbp - 0x108]
    rax = v9934;

    // 0x142bd3ed2: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10097;

    // 0x142bd3ed9: sub rax, rdx
    rax = v12897;

    // 0x142bd3edc: mov r9, r12
    r9 = v12711;

    // 0x142bd3edf: mov r11, qword ptr [rbp - 0x60]
    r11 = v12111;

    // 0x142bd3ee3: or r11, r12
    r11 = v12711;

    // 0x142bd3ee6: mov r8, qword ptr [rbp - 0x28]
    r8 = v10509;

    // 0x142bd3eea: or r11, r8
    r11 = v12917;

    // 0x142bd3ef1: sub rcx, rdx
    rcx = v12899;

    // 0x142bd3ef4: add rdx, r11
    rdx = v12933;

    // 0x142bd3ef7: sub rcx, r11
    rcx = v12937;

    // 0x142bd3efa: mov rax, rdi
    rax = v12881;

    // 0x142bd3efd: mov rbx, rdi
    rbx = v12881;

    // 0x142bd3f00: or rax, r10
    rax = t334;

    // 0x142bd3f07: add rcx, rdx
    rcx = v12945;

    // 0x142bd3f0a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10485;

    // 0x142bd3f18: mov r12, qword ptr [rbp - 0x90]
    r12 = v8291;

    // 0x142bd3f1f: mov r14, qword ptr [rbp - 0x78]
    r14 = v11727;

    // 0x142bd3f27: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12058;

    // 0x142bd3f30: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12233;

    // 0x142bd3f4f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v12098;

    // 0x142bd3f58: or rax, r9
    rax = t335;

    // 0x142bd3f5b: or rax, rcx
    rax = v13076;

    // 0x142bd3f68: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8339;

    // 0x142bd3f6f: imul rcx, rdx
    rcx = t336;

    // 0x142bd3f73: imul rcx, rax
    rcx = t337;

    // 0x142bd3f77: add rcx, qword ptr [rbp - 0x138]
    rcx = t338;

    // 0x142bd3f86: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9973;

    // 0x142bd3f8d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11453;

    // 0x142bd3f91: sub rcx, rsi
    rcx = v13121;

    // 0x142bd3f94: mov rdi, r13
    rdi = v12687;

    // 0x142bd3f9b: mov rax, rdx
    rax = v13092;

    // 0x142bd3f9e: sub rax, rsi
    rax = v13139;

    // 0x142bd3fa1: sub rax, rdi
    rax = v13141;

    // 0x142bd3fa4: imul rax, r9
    rax = t339;

    // 0x142bd3fa8: add rax, rdi
    rax = v13157;

    // 0x142bd3fab: add rsi, rax
    rsi = v13161;

    // 0x142bd3fae: sub rcx, rax
    rcx = t340;

    // 0x142bd3fb1: neg rax
    rax = t341;

    // 0x142bd3fb4: imul rax, r10
    rax = v13185;

    // 0x142bd3fb8: add rsi, rax
    rsi = t342;

    // 0x142bd3fbb: sub rcx, rax
    rcx = t343;

    // 0x142bd3fbe: imul rcx, rbx
    rcx = t344;

    // 0x142bd3fc2: add rcx, rsi
    rcx = t345;

    // 0x142bd3fe8: add rcx, qword ptr [rbp - 0xc0]
    rcx = t346;

    // 0x142bd3fef: add rcx, rax
    rcx = t347;

    // 0x142bd3ff7: sub eax, ecx
    rax = t348;

    // 0x142bd3ff9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10164;

    // 0x142bd4000: add eax, ecx
    rax = t349;

    // 0x142bd400b: shr rcx, 0x10
    rcx = t350;

    // 0x142bd4019: sub rax, rcx
    rax = t351;

    // 0x142bd4020: add rax, rcx
    rax = v13294;

    // 0x142bd402b: shr rax, 0x20
    rax = t352;

    // 0x142bd406b: mov r11, qword ptr [rbp - 0x130]
    r11 = v8900;

    // 0x142bd4072: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v9869;

    // 0x142bd409b: add rdx, rax
    rdx = v13413;

    // 0x142bd40dd: mov rax, rcx
    rax = v13479;

    // 0x142bd411f: add rcx, rdx
    rcx = v13554;

    // 0x142bd4122: imul rcx, qword ptr [rbp - 0x40]
    rcx = v13556;

    // 0x142bd413b: sub rdx, rsi
    rdx = v13568;

    // 0x142bd414b: imul rdi, qword ptr [rbp - 0x30]
    rdi = v13600;

    // 0x142bd4160: imul r8, qword ptr [rbp - 0x10]
    r8 = t353;

    // 0x142bd4165: sub rdx, r8
    rdx = t354;

    // 0x142bd4172: add r9, rdx
    r9 = t355;

    // 0x142bd4175: imul r9, r10
    r9 = v13644;

    // 0x142bd4179: sub rdx, r9
    rdx = t356;

    // 0x142bd4186: add r10, rdx
    r10 = t357;

    // 0x142bd4189: imul r10, rbx
    r10 = t358;

    // 0x142bd418d: add rax, r11
    rax = v13405;

    // 0x142bd4193: add rax, rsi
    rax = v13686;

    // 0x142bd4199: add rax, r8
    rax = t359;

    // 0x142bd419c: add rax, r9
    rax = t360;

    // 0x142bd419f: add rax, r10
    rax = t361;

    // 0x142bd41ac: add rcx, rax
    rcx = t362;

    // 0x142bd41af: add rcx, r14
    rcx = t363;

    // 0x142bd41b9: pop rbp
    rbp = v8301;

    // 0x1403b5bc8: mov rsp, r12
    rsp = v12993;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13008;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13021;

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
    r9 = v12887;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12976;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7521;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7554;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13102;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13217;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13784;

    // 0x14014ff7b: mov rax, rcx
    rax = v13778;

    // 0x14014ff88: mov r10, rsi
    r10 = v13912;

    // 0x14014ff8b: imul r10, r8
    r10 = t364;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13920;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t365;

    // 0x14014ff96: mov rcx, r10
    rcx = v13920;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t366;

    // 0x14014ff9d: shr rbx, cl
    rbx = t367;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13834;

    // 0x14014ffa3: xor rbx, r10
    rbx = t368;

    // 0x14014ffa6: imul rbx, r8
    rbx = t369;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t370;

    // 0x14014ffad: shl rax, 0x30
    rax = t371;

    // 0x14014ffb1: or rax, r9
    rax = t372;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t373;

    // 0x14014ffc9: neg rcx
    rcx = t374;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t375;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t376;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t377;

    // 0x14014fff8: imul rdx, rbx
    rdx = t378;

    // 0x140150003: sub r9, rdx
    r9 = t379;

    // 0x140150006: mov rdx, rax
    rdx = v13976;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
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
    *(uint8_t*)0x7fff001fee77 = t387;
    *(uint8_t*)0x7fff001fee76 = t388;
    *(uint8_t*)0x7fff001fee75 = t389;
    *(uint8_t*)0x7fff001fee74 = t390;
    *(uint8_t*)0x7fff001fee73 = t391;
    *(uint8_t*)0x7fff001fee72 = t392;
    *(uint8_t*)0x7fff001fee71 = t393;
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
    *(uint8_t*)0x7fff001fee97 = t394;
    *(uint8_t*)0x7fff001fee96 = t395;
    *(uint8_t*)0x7fff001fee95 = t396;
    *(uint8_t*)0x7fff001fee94 = t397;
    *(uint8_t*)0x7fff001fee93 = t398;
    *(uint8_t*)0x7fff001fee92 = t399;
    *(uint8_t*)0x7fff001fee91 = t400;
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
    *(uint8_t*)0x7fff001feecf = t401;
    *(uint8_t*)0x7fff001feece = t402;
    *(uint8_t*)0x7fff001feecd = t403;
    *(uint8_t*)0x7fff001feecc = t404;
    *(uint8_t*)0x7fff001feecb = t405;
    *(uint8_t*)0x7fff001feeca = t406;
    *(uint8_t*)0x7fff001feec9 = t407;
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
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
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
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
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
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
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
    *(uint8_t*)0x7fff001fef97 = t443;
    *(uint8_t*)0x7fff001fef96 = t444;
    *(uint8_t*)0x7fff001fef95 = t445;
    *(uint8_t*)0x7fff001fef94 = t446;
    *(uint8_t*)0x7fff001fef93 = t447;
    *(uint8_t*)0x7fff001fef92 = t448;
    *(uint8_t*)0x7fff001fef91 = t449;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t450;
    *(uint8_t*)0x7fff001fef9e = t451;
    *(uint8_t*)0x7fff001fef9d = t452;
    *(uint8_t*)0x7fff001fef9c = t453;
    *(uint8_t*)0x7fff001fef9b = t454;
    *(uint8_t*)0x7fff001fef9a = t455;
    *(uint8_t*)0x7fff001fef99 = t456;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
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

    // 0x140422d41: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410f7ef5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410f7f06: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d8b77f: push rbp
    *(uint8_t*)0x7fff001fee37 = t436;
    *(uint8_t*)0x7fff001fee36 = t437;
    *(uint8_t*)0x7fff001fee35 = t438;
    *(uint8_t*)0x7fff001fee34 = t439;
    *(uint8_t*)0x7fff001fee33 = t440;
    *(uint8_t*)0x7fff001fee32 = t441;
    *(uint8_t*)0x7fff001fee31 = t442;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d8b78e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x140d8b79a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t464;
    *(uint8_t*)0x7fff001fed96 = t465;
    *(uint8_t*)0x7fff001fed95 = t466;
    *(uint8_t*)0x7fff001fed94 = t467;
    *(uint8_t*)0x7fff001fed93 = t468;
    *(uint8_t*)0x7fff001fed92 = t469;
    *(uint8_t*)0x7fff001fed91 = t470;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x140d8b7c2: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x72bd66f2c11cc578;

    // 0x140d8b7cb: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v2846;

    // 0x140d8b7e6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe9f9ebaa3271fbd0;

    // 0x140d8b7ec: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2880;

    // 0x140d8b7fd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe9f9ebaa3271fbcf;

    // 0x140d8b810: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t471;
    *(uint8_t*)0x7fff001fedce = t472;
    *(uint8_t*)0x7fff001fedcd = t473;
    *(uint8_t*)0x7fff001fedcc = t474;
    *(uint8_t*)0x7fff001fedcb = t475;
    *(uint8_t*)0x7fff001fedca = t476;
    *(uint8_t*)0x7fff001fedc9 = t477;
    *(uint64_t*)0x7fff001fedc8 = v2909;

    // 0x140d8b829: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t478;
    *(uint8_t*)0x7fff001fed2e = t479;
    *(uint8_t*)0x7fff001fed2d = t480;
    *(uint8_t*)0x7fff001fed2c = t481;
    *(uint8_t*)0x7fff001fed2b = t482;
    *(uint8_t*)0x7fff001fed2a = t483;
    *(uint8_t*)0x7fff001fed29 = t484;
    *(uint64_t*)0x7fff001fed28 = v2946;

    // 0x140d8b836: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2966;

    // 0x140d8b841: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t485;
    *(uint8_t*)0x7fff001fee0e = t486;
    *(uint8_t*)0x7fff001fee0d = t487;
    *(uint8_t*)0x7fff001fee0c = t488;
    *(uint8_t*)0x7fff001fee0b = t489;
    *(uint8_t*)0x7fff001fee0a = t490;
    *(uint8_t*)0x7fff001fee09 = t491;
    *(uint64_t*)0x7fff001fee08 = v2861;

    // 0x140d8b84d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3010;

    // 0x140d8b862: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t492;
    *(uint8_t*)0x7fff001fedb6 = t493;
    *(uint8_t*)0x7fff001fedb5 = t494;
    *(uint8_t*)0x7fff001fedb4 = t495;
    *(uint8_t*)0x7fff001fedb3 = t496;
    *(uint8_t*)0x7fff001fedb2 = t497;
    *(uint8_t*)0x7fff001fedb1 = t498;
    *(uint64_t*)0x7fff001fedb0 = v3025;

    // 0x140d8b86e: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3038;

    // 0x140d8b87d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3051;

    // 0x140d8b88c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t499;
    *(uint8_t*)0x7fff001fed26 = t500;
    *(uint8_t*)0x7fff001fed25 = t501;
    *(uint8_t*)0x7fff001fed24 = t502;
    *(uint8_t*)0x7fff001fed23 = t503;
    *(uint8_t*)0x7fff001fed22 = t504;
    *(uint8_t*)0x7fff001fed21 = t505;
    *(uint64_t*)0x7fff001fed20 = v3064;

    // 0x140d8b8a3: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3079;

    // 0x140d8b8b2: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3092;

    // 0x140d8b8c1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t506;
    *(uint8_t*)0x7fff001fed36 = t507;
    *(uint8_t*)0x7fff001fed35 = t508;
    *(uint8_t*)0x7fff001fed34 = t509;
    *(uint8_t*)0x7fff001fed33 = t510;
    *(uint8_t*)0x7fff001fed32 = t511;
    *(uint8_t*)0x7fff001fed31 = t512;
    *(uint64_t*)0x7fff001fed30 = v3105;

    // 0x140d8b8d0: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t513;
    *(uint8_t*)0x7fff001fed06 = t514;
    *(uint8_t*)0x7fff001fed05 = t515;
    *(uint8_t*)0x7fff001fed04 = t516;
    *(uint8_t*)0x7fff001fed03 = t517;
    *(uint8_t*)0x7fff001fed02 = t518;
    *(uint8_t*)0x7fff001fed01 = t519;
    *(uint64_t*)0x7fff001fed00 = v3118;

    // 0x140d8b8df: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t520;
    *(uint8_t*)0x7fff001fed0e = t521;
    *(uint8_t*)0x7fff001fed0d = t522;
    *(uint8_t*)0x7fff001fed0c = t523;
    *(uint8_t*)0x7fff001fed0b = t524;
    *(uint8_t*)0x7fff001fed0a = t525;
    *(uint8_t*)0x7fff001fed09 = t526;
    *(uint64_t*)0x7fff001fed08 = v3131;

    // 0x140d8b8fd: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t527;
    *(uint8_t*)0x7fff001fee16 = t528;
    *(uint8_t*)0x7fff001fee15 = t529;
    *(uint8_t*)0x7fff001fee14 = t530;
    *(uint8_t*)0x7fff001fee13 = t531;
    *(uint8_t*)0x7fff001fee12 = t532;
    *(uint8_t*)0x7fff001fee11 = t533;
    *(uint64_t*)0x7fff001fee10 = v3155;

    // 0x140d8b90e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x140d8b92b: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3077;

    // 0x140d8b9c6: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3305;

    // 0x140d8b9f3: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3367;

    // 0x140d8ba4c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3086da3d584b5c05;

    // 0x140d8ba5c: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3567;

    // 0x140d8bae2: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3591;

    // 0x140d8bb19: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3706;

    // 0x140d8bb6f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbf1cd2f1dc1b58df;

    // 0x140d8bb7c: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140d8bbec: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3937;

    // 0x140d8bc09: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4091;

    // 0x140d8bcb7: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140d8bcd0: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4334;

    // 0x140d8bd0f: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4305;

    // 0x140d8bd25: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4440;

    // 0x140d8bd64: movups xmmword ptr [rcx + r11], xmm0
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x140d8bd7f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d8bd85: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4586;

    // 0x140d8bdc2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4610;

    // 0x140d8bf5c: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v5121;

    // 0x140d8c069: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x812579e20bfcdeeb;

    // 0x140d8c086: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5453;

    // 0x140d8c0c0: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fed60 = v5102;

    // 0x140d8c0c7: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v5525;

    // 0x140d8c0d5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5554;

    // 0x140d8c116: mov ecx, edx
    *(bytes<0>*)<sym> = t534;

    // 0x140d8c14c: mov ecx, edx
    *(bytes<0>*)<sym> = t535;

    // 0x140d8c18b: mov ecx, edx
    *(bytes<0>*)<sym> = t536;

    // 0x140d8c1d0: mov ecx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x140d8c20d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5912;

    // 0x140d8c222: or r9d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t538;

    // 0x140d8c2b0: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6111;

    // 0x140d8c2bb: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5929;

    // 0x140d8c2c8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6129;

    // 0x140d8c2df: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6193;

    // 0x140d8c2eb: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6215;

    // 0x140d8c380: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6394;

    // 0x140d8c393: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9c314d1405629e71;

    // 0x140d8c39c: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140d8c3e3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4531afe32802e005;

    // 0x140d8c3eb: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140d8c42a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6e66dbce446b92;

    // 0x140d8c435: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140d8c442: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v6637;

    // 0x140d8c48f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6729;

    // 0x140d8c4d5: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x3f;
    *(uint8_t*)0x7fff001fee2d = 0x50;
    *(uint8_t*)0x7fff001fee2c = 0x72;
    *(uint8_t*)0x7fff001fee2b = 0xfb;
    *(uint8_t*)0x7fff001fee2a = 0xf8;
    *(uint8_t*)0x7fff001fee29 = 0x3e;
    *(uint64_t*)0x7fff001fee28 = v6846;

    // 0x140d8c54d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6963;

    // 0x140d8c561: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v6994;

    // 0x140d8c5dd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7122;

    // 0x140d8c654: mov qword ptr [r13], rcx
    *(uint64_t*)0x7fff001fee40 = v7272;

    // 0x140d8c658: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t539;
    *(uint8_t*)0x7fff001fee4e = t540;
    *(uint8_t*)0x7fff001fee4d = t541;
    *(uint8_t*)0x7fff001fee4c = t542;
    *(uint8_t*)0x7fff001fee4b = t543;
    *(uint8_t*)0x7fff001fee4a = t544;
    *(uint8_t*)0x7fff001fee49 = t545;
    *(uint64_t*)0x7fff001fee48 = v7262;

    // 0x140d8c6b3: mov qword ptr [r13 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t546;
    *(uint8_t*)0x7fff001fee76 = t547;
    *(uint8_t*)0x7fff001fee75 = t548;
    *(uint8_t*)0x7fff001fee74 = t549;
    *(uint8_t*)0x7fff001fee73 = t550;
    *(uint8_t*)0x7fff001fee72 = t551;
    *(uint8_t*)0x7fff001fee71 = t552;
    *(uint64_t*)0x7fff001fee70 = v7385;

    // 0x140d8c6f6: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t553;
    *(uint8_t*)0x7fff001fef2e = t554;
    *(uint8_t*)0x7fff001fef2d = t555;
    *(uint8_t*)0x7fff001fef2c = t556;
    *(uint8_t*)0x7fff001fef2b = t557;
    *(uint8_t*)0x7fff001fef2a = t558;
    *(uint8_t*)0x7fff001fef29 = t559;
    *(uint64_t*)0x7fff001fef28 = v7459;

    // 0x140d8c720: mov qword ptr [r13 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7494;

    // 0x140d8c743: mov qword ptr [r13 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7521;

    // 0x140d8c769: mov qword ptr [r13 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7554;

    // 0x140d8c811: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t560;
    *(uint8_t*)0x7fff001fefb6 = t561;
    *(uint8_t*)0x7fff001fefb5 = t562;
    *(uint8_t*)0x7fff001fefb4 = t563;
    *(uint8_t*)0x7fff001fefb3 = t564;
    *(uint8_t*)0x7fff001fefb2 = t565;
    *(uint8_t*)0x7fff001fefb1 = t566;
    *(uint64_t*)0x7fff001fefb0 = v7762;

    // 0x140d8c84f: mov dword ptr [r13 + 0x198], eax
    *(uint32_t*)0x7fff001fefd8 = 0x72b55087;

    // 0x140d8c875: mov dword ptr [r13 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x921c9937;

    // 0x140d8c897: mov dword ptr [r13 + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0x4ed57412;

    // 0x140d8c8e1: mov dword ptr [r13 + 0x1a8], eax
    *(uint32_t*)0x7fff001fefe8 = 0x279ba346;

    // 0x140d8c93d: mov dword ptr [r13 + 0x1b0], edx
    *(uint32_t*)0x7fff001feff0 = 0xbdb1ad3f;

    // 0x140d8c948: mov dword ptr [r13 + 0x1b4], ecx
    *(uint32_t*)0x7fff001feff4 = 0xc3156036;

    // 0x142bd308e: push rbp
    *(uint8_t*)0x7fff001fee37 = t567;
    *(uint8_t*)0x7fff001fee36 = t568;
    *(uint8_t*)0x7fff001fee35 = t569;
    *(uint8_t*)0x7fff001fee34 = t570;
    *(uint8_t*)0x7fff001fee33 = t571;
    *(uint8_t*)0x7fff001fee32 = t572;
    *(uint8_t*)0x7fff001fee31 = t573;
    *(uint64_t*)0x7fff001fee30 = v8301;

    // 0x142bd3099: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v8291;

    // 0x142bd30a8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t574;
    *(uint8_t*)0x7fff001fed86 = t575;
    *(uint8_t*)0x7fff001fed85 = t576;
    *(uint8_t*)0x7fff001fed84 = t577;
    *(uint8_t*)0x7fff001fed83 = t578;
    *(uint8_t*)0x7fff001fed82 = t579;
    *(uint8_t*)0x7fff001fed81 = t580;
    *(uint64_t*)0x7fff001fed80 = v8339;

    // 0x142bd30ca: mov r15d, r12d
    *(bytes<0>*)<sym> = t581;

    // 0x142bd30cd: and r15d, esi
    *(bytes<0>*)<sym> = t582;

    // 0x142bd30d5: lea edi, [r12 + rax]
    *(bytes<0>*)<sym> = t583;

    // 0x142bd30d9: and edi, esi
    *(bytes<0>*)<sym> = t584;

    // 0x142bd30e2: mov ecx, edx
    *(bytes<0>*)<sym> = t585;

    // 0x142bd30e4: and ecx, esi
    *(bytes<0>*)<sym> = t586;

    // 0x142bd30e6: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t587;
    *(uint8_t*)0x7fff001fee1a = t588;
    *(uint8_t*)0x7fff001fee19 = t589;
    *(uint32_t*)0x7fff001fee18 = v8398;

    // 0x142bd30eb: cmp edi, eax
    *(bytes<0>*)<sym> = t590;

    // 0x142bd30f0: lea eax, [rcx + rdx]
    *(bytes<0>*)<sym> = t591;

    // 0x142bd3100: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = t592;
    *(uint8_t*)0x7fff001fecfe = t593;
    *(uint8_t*)0x7fff001fecfd = t594;
    *(uint8_t*)0x7fff001fecfc = t595;
    *(uint8_t*)0x7fff001fecfb = t596;
    *(uint8_t*)0x7fff001fecfa = t597;
    *(uint8_t*)0x7fff001fecf9 = t598;
    *(uint64_t*)0x7fff001fecf8 = v8356;

    // 0x142bd310b: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t599;

    // 0x142bd3118: movzx eax, cl
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x142bd312f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t602;
    *(uint8_t*)0x7fff001fedfe = t603;
    *(uint8_t*)0x7fff001fedfd = t604;
    *(uint8_t*)0x7fff001fedfc = t605;
    *(uint8_t*)0x7fff001fedfb = t606;
    *(uint8_t*)0x7fff001fedfa = t607;
    *(uint8_t*)0x7fff001fedf9 = t608;
    *(uint64_t*)0x7fff001fedf8 = v8513;

    // 0x142bd313f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x491cd35c6fd9592a;

    // 0x142bd3146: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8548;

    // 0x142bd3156: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa0dd0a1f69068fbe;

    // 0x142bd315c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8578;

    // 0x142bd316a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa0dd0a1f69068fbd;

    // 0x142bd3171: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142bd31c6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t609;
    *(uint8_t*)0x7fff001fedf6 = t610;
    *(uint8_t*)0x7fff001fedf5 = t611;
    *(uint8_t*)0x7fff001fedf4 = t612;
    *(uint8_t*)0x7fff001fedf3 = t613;
    *(uint8_t*)0x7fff001fedf2 = t614;
    *(uint8_t*)0x7fff001fedf1 = t615;
    *(uint64_t*)0x7fff001fedf0 = v8677;

    // 0x142bd31d4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t616;
    *(uint8_t*)0x7fff001fee06 = t617;
    *(uint8_t*)0x7fff001fee05 = t618;
    *(uint8_t*)0x7fff001fee04 = t619;
    *(uint8_t*)0x7fff001fee03 = t620;
    *(uint8_t*)0x7fff001fee02 = t621;
    *(uint8_t*)0x7fff001fee01 = t622;
    *(uint64_t*)0x7fff001fee00 = v8706;

    // 0x142bd31d8: lea r10d, [r12 + 4]
    *(bytes<0>*)<sym> = t623;

    // 0x142bd31e2: and r10d, eax
    *(bytes<0>*)<sym> = t624;

    // 0x142bd31e5: cmp r10d, r15d
    *(bytes<0>*)<sym> = t625;

    // 0x142bd31e8: adc edx, 0
    *(bytes<0>*)<sym> = t626;

    // 0x142bd31f4: and edi, eax
    *(bytes<0>*)<sym> = t627;

    // 0x142bd31f6: cmp edi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t628;

    // 0x142bd31fd: movzx edx, r9b
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x142bd323c: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t631;
    *(uint8_t*)0x7fff001fed76 = t632;
    *(uint8_t*)0x7fff001fed75 = t633;
    *(uint8_t*)0x7fff001fed74 = t634;
    *(uint8_t*)0x7fff001fed73 = t635;
    *(uint8_t*)0x7fff001fed72 = t636;
    *(uint8_t*)0x7fff001fed71 = t637;
    *(uint64_t*)0x7fff001fed70 = v8675;

    // 0x142bd3246: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t638;
    *(uint8_t*)0x7fff001fedce = t639;
    *(uint8_t*)0x7fff001fedcd = t640;
    *(uint8_t*)0x7fff001fedcc = t641;
    *(uint8_t*)0x7fff001fedcb = t642;
    *(uint8_t*)0x7fff001fedca = t643;
    *(uint8_t*)0x7fff001fedc9 = t644;
    *(uint64_t*)0x7fff001fedc8 = v8870;

    // 0x142bd3286: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t645;
    *(uint8_t*)0x7fff001fee0e = t646;
    *(uint8_t*)0x7fff001fee0d = t647;
    *(uint8_t*)0x7fff001fee0c = t648;
    *(uint8_t*)0x7fff001fee0b = t649;
    *(uint8_t*)0x7fff001fee0a = t650;
    *(uint8_t*)0x7fff001fee09 = t651;
    *(uint64_t*)0x7fff001fee08 = v8940;

    // 0x142bd329b: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x9c0f0ee6f9dc5f8;

    // 0x142bd32d2: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v9035;

    // 0x142bd331a: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v8900;

    // 0x142bd332b: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v9151;

    // 0x142bd3356: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t652;
    *(uint8_t*)0x7fff001fedbe = t653;
    *(uint8_t*)0x7fff001fedbd = t654;
    *(uint8_t*)0x7fff001fedbc = t655;
    *(uint8_t*)0x7fff001fedbb = t656;
    *(uint8_t*)0x7fff001fedba = t657;
    *(uint8_t*)0x7fff001fedb9 = t658;
    *(uint64_t*)0x7fff001fedb8 = v9209;

    // 0x142bd33a3: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xe9;
    *(uint8_t*)0x7fff001fed16 = 0x3f;
    *(uint8_t*)0x7fff001fed15 = 0x5a;
    *(uint8_t*)0x7fff001fed14 = 0xde;
    *(uint8_t*)0x7fff001fed13 = 0xc8;
    *(uint8_t*)0x7fff001fed12 = 0x6e;
    *(uint8_t*)0x7fff001fed11 = 0xc7;
    *(uint64_t*)0x7fff001fed10 = v9278;

    // 0x142bd33d7: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xe9;
    *(uint8_t*)0x7fff001fed26 = 0x3f;
    *(uint8_t*)0x7fff001fed25 = 0xda;
    *(uint8_t*)0x7fff001fed24 = 0xdd;
    *(uint8_t*)0x7fff001fed23 = 0xc8;
    *(uint8_t*)0x7fff001fed22 = 0x8e;
    *(uint8_t*)0x7fff001fed21 = 0xb7;
    *(uint64_t*)0x7fff001fed20 = v9350;

    // 0x142bd33ee: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9379;

    // 0x142bd3460: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v8978;

    // 0x142bd34a1: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v9583;

    // 0x142bd3567: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x16;
    *(uint8_t*)0x7fff001fed9e = 0xc0;
    *(uint8_t*)0x7fff001fed9d = 0xa5;
    *(uint8_t*)0x7fff001fed9c = 0x21;
    *(uint8_t*)0x7fff001fed9b = 0x37;
    *(uint8_t*)0x7fff001fed9a = 0x91;
    *(uint8_t*)0x7fff001fed99 = 0x38;
    *(uint64_t*)0x7fff001fed98 = v9812;

    // 0x142bd3571: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x6;
    *(uint8_t*)0x7fff001fed0e = 0x23;
    *(uint8_t*)0x7fff001fed0d = 0x37;
    *(uint8_t*)0x7fff001fed0c = 0xfa;
    *(uint8_t*)0x7fff001fed0b = 0x97;
    *(uint8_t*)0x7fff001fed0a = 0xcf;
    *(uint8_t*)0x7fff001fed09 = 0x6a;
    *(uint64_t*)0x7fff001fed08 = v9827;

    // 0x142bd358e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xbb;
    *(uint8_t*)0x7fff001fed7e = 0x3f;
    *(uint8_t*)0x7fff001fed7d = 0x50;
    *(uint8_t*)0x7fff001fed7c = 0x72;
    *(uint8_t*)0x7fff001fed7b = 0xfb;
    *(uint8_t*)0x7fff001fed7a = 0xf8;
    *(uint8_t*)0x7fff001fed79 = 0x3e;
    *(uint64_t*)0x7fff001fed78 = v9869;

    // 0x142bd3599: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t659;
    *(uint8_t*)0x7fff001fedd6 = t660;
    *(uint8_t*)0x7fff001fedd5 = t661;
    *(uint8_t*)0x7fff001fedd4 = t662;
    *(uint8_t*)0x7fff001fedd3 = t663;
    *(uint8_t*)0x7fff001fedd2 = t664;
    *(uint8_t*)0x7fff001fedd1 = t665;
    *(uint64_t*)0x7fff001fedd0 = v9882;

    // 0x142bd35a1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t666;
    *(uint8_t*)0x7fff001fee1e = t667;
    *(uint8_t*)0x7fff001fee1d = t668;
    *(uint8_t*)0x7fff001fee1c = t669;
    *(uint8_t*)0x7fff001fee1b = t670;
    *(uint8_t*)0x7fff001fee1a = t671;
    *(uint8_t*)0x7fff001fee19 = t672;
    *(uint64_t*)0x7fff001fee18 = v9895;

    // 0x142bd35a9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t673;
    *(uint8_t*)0x7fff001fed8e = t674;
    *(uint8_t*)0x7fff001fed8d = t675;
    *(uint8_t*)0x7fff001fed8c = t676;
    *(uint8_t*)0x7fff001fed8b = t677;
    *(uint8_t*)0x7fff001fed8a = t678;
    *(uint8_t*)0x7fff001fed89 = t679;
    *(uint64_t*)0x7fff001fed88 = v9908;

    // 0x142bd35b7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t680;
    *(uint8_t*)0x7fff001fed3e = t681;
    *(uint8_t*)0x7fff001fed3d = t682;
    *(uint8_t*)0x7fff001fed3c = t683;
    *(uint8_t*)0x7fff001fed3b = t684;
    *(uint8_t*)0x7fff001fed3a = t685;
    *(uint8_t*)0x7fff001fed39 = t686;
    *(uint64_t*)0x7fff001fed38 = v9921;

    // 0x142bd35c5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9934;

    // 0x142bd35d3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t687;
    *(uint8_t*)0x7fff001fed56 = t688;
    *(uint8_t*)0x7fff001fed55 = t689;
    *(uint8_t*)0x7fff001fed54 = t690;
    *(uint8_t*)0x7fff001fed53 = t691;
    *(uint8_t*)0x7fff001fed52 = t692;
    *(uint8_t*)0x7fff001fed51 = t693;
    *(uint64_t*)0x7fff001fed50 = v9947;

    // 0x142bd35e1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t694;
    *(uint8_t*)0x7fff001fed5e = t695;
    *(uint8_t*)0x7fff001fed5d = t696;
    *(uint8_t*)0x7fff001fed5c = t697;
    *(uint8_t*)0x7fff001fed5b = t698;
    *(uint8_t*)0x7fff001fed5a = t699;
    *(uint8_t*)0x7fff001fed59 = t700;
    *(uint64_t*)0x7fff001fed58 = v9960;

    // 0x142bd35ef: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t701;
    *(uint8_t*)0x7fff001fed1e = t702;
    *(uint8_t*)0x7fff001fed1d = t703;
    *(uint8_t*)0x7fff001fed1c = t704;
    *(uint8_t*)0x7fff001fed1b = t705;
    *(uint8_t*)0x7fff001fed1a = t706;
    *(uint8_t*)0x7fff001fed19 = t707;
    *(uint64_t*)0x7fff001fed18 = v9973;

    // 0x142bd35fd: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x72;
    *(uint8_t*)0x7fff001fed96 = 0xb5;
    *(uint8_t*)0x7fff001fed95 = 0x50;
    *(uint8_t*)0x7fff001fed94 = 0x87;
    *(uint32_t*)0x7fff001fed94 = 0x72b55087;

    // 0x142bd3646: mov qword ptr [rax + rcx], r11
    *(uint64_t*)0x7fff001fecf0 = v9999;

    // 0x142bd3660: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1614e1d72f60e813;

    // 0x142bd36a6: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10164;

    // 0x142bd3749: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10360;

    // 0x142bd3761: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xdb;
    *(uint8_t*)0x7fff001fed46 = 0xd3;
    *(uint8_t*)0x7fff001fed45 = 0xdf;
    *(uint8_t*)0x7fff001fed44 = 0xb5;
    *(uint8_t*)0x7fff001fed43 = 0x9d;
    *(uint8_t*)0x7fff001fed42 = 0x3f;
    *(uint8_t*)0x7fff001fed41 = 0xdf;
    *(uint64_t*)0x7fff001fed40 = v10392;

    // 0x142bd37b0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x7c;
    *(uint8_t*)0x7fff001fed4e = 0xc9;
    *(uint8_t*)0x7fff001fed4d = 0x73;
    *(uint8_t*)0x7fff001fed4c = 0x26;
    *(uint8_t*)0x7fff001fed4b = 0xf9;
    *(uint8_t*)0x7fff001fed4a = 0x22;
    *(uint8_t*)0x7fff001fed49 = 0xfa;
    *(uint64_t*)0x7fff001fed48 = v10485;

    // 0x142bd37c8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10509;

    // 0x142bd37d9: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10097;

    // 0x142bd3849: mov ecx, edx
    *(bytes<0>*)<sym> = t708;

    // 0x142bd387f: mov ecx, edx
    *(bytes<0>*)<sym> = t709;

    // 0x142bd38c1: mov ecx, edx
    *(bytes<0>*)<sym> = t710;

    // 0x142bd38fa: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10884;

    // 0x142bd392e: mov ecx, edx
    *(bytes<0>*)<sym> = t711;

    // 0x142bd3941: mov dword ptr [rcx + rdx], r12d
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x142bd395e: cmp r8, rcx
    *(bytes<0>*)<sym> = t712;

    // 0x142bd398a: mov ecx, edx
    *(bytes<0>*)<sym> = t713;

    // 0x142bd398f: movzx eax, bl
    *(bytes<0>*)<sym> = t714;
    *(bytes<0>*)<sym> = t715;

    // 0x142bd3992: and r10d, eax
    *(bytes<0>*)<sym> = t716;

    // 0x142bd3995: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t717;
    *(uint8_t*)0x7fff001fee26 = t718;
    *(uint8_t*)0x7fff001fee25 = t719;
    *(uint8_t*)0x7fff001fee24 = t720;
    *(uint8_t*)0x7fff001fee23 = t721;
    *(uint8_t*)0x7fff001fee22 = t722;
    *(uint8_t*)0x7fff001fee21 = t723;
    *(uint64_t*)0x7fff001fee20 = v11064;

    // 0x142bd39a6: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xdf;
    *(uint8_t*)0x7fff001fed6e = 0x16;
    *(uint8_t*)0x7fff001fed6d = 0x8b;
    *(uint8_t*)0x7fff001fed6c = 0x5b;
    *(uint8_t*)0x7fff001fed6b = 0x3c;
    *(uint8_t*)0x7fff001fed6a = 0xdd;
    *(uint8_t*)0x7fff001fed69 = 0xd0;
    *(uint64_t*)0x7fff001fed68 = v10696;

    // 0x142bd39b3: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v10901;

    // 0x142bd39e3: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0xbd;
    *(uint8_t*)0x7fff001fedae = 0xb1;
    *(uint8_t*)0x7fff001fedad = 0xad;
    *(uint8_t*)0x7fff001fedac = 0x3f;
    *(uint8_t*)0x7fff001fedab = 0x17;
    *(uint8_t*)0x7fff001fedaa = 0x32;
    *(uint8_t*)0x7fff001feda9 = 0xf6;
    *(uint64_t*)0x7fff001feda8 = v10863;

    // 0x142bd39f9: mov ecx, edx
    *(bytes<0>*)<sym> = t724;

    // 0x142bd3a2b: mov ecx, edx
    *(bytes<0>*)<sym> = t725;

    // 0x142bd3a6d: mov ecx, edx
    *(bytes<0>*)<sym> = t726;

    // 0x142bd3aaf: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11419;

    // 0x142bd3ade: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11453;

    // 0x142bd3b09: mov ecx, ebx
    *(bytes<0>*)<sym> = t727;

    // 0x142bd3b23: mov qword ptr [rcx + rbx], r12
    *(uint8_t*)0x7fff001fecf7 = t728;
    *(uint8_t*)0x7fff001fecf6 = t729;
    *(uint8_t*)0x7fff001fecf5 = t730;
    *(uint8_t*)0x7fff001fecf4 = t731;
    *(uint8_t*)0x7fff001fecf3 = t732;
    *(uint8_t*)0x7fff001fecf2 = t733;
    *(uint8_t*)0x7fff001fecf1 = t734;
    *(uint64_t*)0x7fff001fecf0 = v11517;

    // 0x142bd3b40: cmp r13, rcx
    *(bytes<0>*)<sym> = t735;

    // 0x142bd3b70: mov ecx, edx
    *(bytes<0>*)<sym> = t736;

    // 0x142bd3b75: movzx eax, r8b
    *(bytes<0>*)<sym> = t737;
    *(bytes<0>*)<sym> = t738;

    // 0x142bd3b79: and r11d, eax
    *(bytes<0>*)<sym> = t739;

    // 0x142bd3bc5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t740;
    *(uint8_t*)0x7fff001fedbe = t741;
    *(uint8_t*)0x7fff001fedbd = t742;
    *(uint8_t*)0x7fff001fedbc = t743;
    *(uint8_t*)0x7fff001fedbb = t744;
    *(uint8_t*)0x7fff001fedba = t745;
    *(uint8_t*)0x7fff001fedb9 = t746;
    *(uint64_t*)0x7fff001fedb8 = v11727;

    // 0x142bd3c8c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t747;
    *(uint8_t*)0x7fff001fedee = t748;
    *(uint8_t*)0x7fff001feded = t749;
    *(uint8_t*)0x7fff001fedec = t750;
    *(uint8_t*)0x7fff001fedeb = t751;
    *(uint8_t*)0x7fff001fedea = t752;
    *(uint8_t*)0x7fff001fede9 = t753;
    *(uint64_t*)0x7fff001fede8 = v11973;

    // 0x142bd3ca7: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t754;
    *(uint8_t*)0x7fff001fede6 = t755;
    *(uint8_t*)0x7fff001fede5 = t756;
    *(uint8_t*)0x7fff001fede4 = t757;
    *(uint8_t*)0x7fff001fede3 = t758;
    *(uint8_t*)0x7fff001fede2 = t759;
    *(uint8_t*)0x7fff001fede1 = t760;
    *(uint64_t*)0x7fff001fede0 = v11725;

    // 0x142bd3cb2: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t761;
    *(uint8_t*)0x7fff001fedc6 = t762;
    *(uint8_t*)0x7fff001fedc5 = t763;
    *(uint8_t*)0x7fff001fedc4 = t764;
    *(uint8_t*)0x7fff001fedc3 = t765;
    *(uint8_t*)0x7fff001fedc2 = t766;
    *(uint8_t*)0x7fff001fedc1 = t767;
    *(uint64_t*)0x7fff001fedc0 = v12058;

    // 0x142bd3ccc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12098;

    // 0x142bd3cd3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12111;

    // 0x142bd3cda: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12129;

    // 0x142bd3d16: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t768;
    *(uint8_t*)0x7fff001fee1e = t769;
    *(uint8_t*)0x7fff001fee1d = t770;
    *(uint8_t*)0x7fff001fee1c = t771;
    *(uint8_t*)0x7fff001fee1b = t772;
    *(uint8_t*)0x7fff001fee1a = t773;
    *(uint8_t*)0x7fff001fee19 = t774;
    *(uint64_t*)0x7fff001fee18 = v12233;

    // 0x142bd3d24: or eax, r11d
    *(bytes<0>*)<sym> = t775;

    // 0x142bd3d27: lea r15d, [r14 + r11]
    *(bytes<0>*)<sym> = t775;

    // 0x142bd3d31: mov eax, r11d
    *(bytes<0>*)<sym> = t775;

    // 0x142bd3d39: and eax, edx
    *(bytes<0>*)<sym> = t776;

    // 0x142bd3d3b: and ecx, edx
    *(bytes<0>*)<sym> = t777;

    // 0x142bd3d47: mov r13d, edi
    *(bytes<0>*)<sym> = t778;

    // 0x142bd3d4a: and r13d, edx
    *(bytes<0>*)<sym> = t779;

    // 0x142bd3d5a: lea r8d, [r12 + rdi]
    *(bytes<0>*)<sym> = t778;

    // 0x142bd3d5e: or edi, r12d
    *(bytes<0>*)<sym> = t778;

    // 0x142bd3d63: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bd3d6b: cmp r15d, ecx
    *(bytes<0>*)<sym> = t780;

    // 0x142bd3d77: and edx, r10d
    *(bytes<0>*)<sym> = t781;

    // 0x142bd3d7d: sub r8d, eax
    *(bytes<0>*)<sym> = t782;

    // 0x142bd3d80: and r10d, r8d
    *(bytes<0>*)<sym> = t783;

    // 0x142bd3dab: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bd3db5: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bd3dc6: cmp r10d, edx
    *(bytes<0>*)<sym> = t784;

    // 0x142bd3de1: mov qword ptr [r12 + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12537;

    // 0x142bd3de5: add edi, eax
    *(bytes<0>*)<sym> = t785;

    // 0x142bd3de7: neg edi
    *(bytes<0>*)<sym> = t786;

    // 0x142bd3de9: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t787;

    // 0x142bd3e12: movzx eax, r8b
    *(bytes<0>*)<sym> = t788;
    *(bytes<0>*)<sym> = t789;

    // 0x142bd3e75: or ebx, r11d
    *(bytes<0>*)<sym> = t790;

    // 0x142bd3e78: cmp rdx, rdi
    *(bytes<0>*)<sym> = t791;

    // 0x142bd3e7b: adc r14d, r11d
    *(bytes<0>*)<sym> = t792;

    // 0x142bd3e81: cmp rdx, rax
    *(bytes<0>*)<sym> = v12728;

    // 0x142bd3e84: sbb r14d, ebx
    *(bytes<0>*)<sym> = t793;

    // 0x142bd3f23: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t794;
    *(uint8_t*)0x7fff001fee46 = t795;
    *(uint8_t*)0x7fff001fee45 = t796;
    *(uint8_t*)0x7fff001fee44 = t797;
    *(uint8_t*)0x7fff001fee43 = t798;
    *(uint8_t*)0x7fff001fee42 = t799;
    *(uint8_t*)0x7fff001fee41 = t800;
    *(uint64_t*)0x7fff001fee40 = v12995;

    // 0x142bd3f2b: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t801;
    *(uint8_t*)0x7fff001fee4e = t802;
    *(uint8_t*)0x7fff001fee4d = t803;
    *(uint8_t*)0x7fff001fee4c = t804;
    *(uint8_t*)0x7fff001fee4b = t805;
    *(uint8_t*)0x7fff001fee4a = t806;
    *(uint8_t*)0x7fff001fee49 = t807;
    *(uint64_t*)0x7fff001fee48 = v13008;

    // 0x142bd3f34: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t808;
    *(uint8_t*)0x7fff001fee76 = t809;
    *(uint8_t*)0x7fff001fee75 = t810;
    *(uint8_t*)0x7fff001fee74 = t811;
    *(uint8_t*)0x7fff001fee73 = t812;
    *(uint8_t*)0x7fff001fee72 = t813;
    *(uint8_t*)0x7fff001fee71 = t814;
    *(uint64_t*)0x7fff001fee70 = v13021;

    // 0x142bd3f39: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t815;
    *(uint8_t*)0x7fff001fef2e = t816;
    *(uint8_t*)0x7fff001fef2d = t817;
    *(uint8_t*)0x7fff001fef2c = t818;
    *(uint8_t*)0x7fff001fef2b = t819;
    *(uint8_t*)0x7fff001fef2a = t820;
    *(uint8_t*)0x7fff001fef29 = t821;
    *(uint64_t*)0x7fff001fef28 = v12887;

    // 0x142bd3f41: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12976;

    // 0x142bd3f7e: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t822;
    *(uint8_t*)0x7fff001fef9e = t823;
    *(uint8_t*)0x7fff001fef9d = t824;
    *(uint8_t*)0x7fff001fef9c = t825;
    *(uint8_t*)0x7fff001fef9b = t826;
    *(uint8_t*)0x7fff001fef9a = t827;
    *(uint8_t*)0x7fff001fef99 = t828;
    *(uint64_t*)0x7fff001fef98 = v13102;

    // 0x142bd3fc5: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t829;
    *(uint8_t*)0x7fff001fefb6 = t830;
    *(uint8_t*)0x7fff001fefb5 = t831;
    *(uint8_t*)0x7fff001fefb4 = t832;
    *(uint8_t*)0x7fff001fefb3 = t833;
    *(uint8_t*)0x7fff001fefb2 = t834;
    *(uint8_t*)0x7fff001fefb1 = t835;
    *(uint64_t*)0x7fff001fefb0 = v13217;

    // 0x142bd3ff7: sub eax, ecx
    *(bytes<0>*)<sym> = t836;

    // 0x142bd4000: add eax, ecx
    *(bytes<0>*)<sym> = t837;

    // 0x142bd4002: mov word ptr [r12 + 0x198], ax
    *(uint8_t*)0x7fff001fefd9 = t838;
    *(uint16_t*)0x7fff001fefd8 = t839;

    // 0x142bd4023: mov dword ptr [r12 + 0x19a], eax
    *(uint8_t*)0x7fff001fefdd = t840;
    *(uint8_t*)0x7fff001fefdc = t841;
    *(uint8_t*)0x7fff001fefdb = t842;
    *(uint8_t*)0x7fff001fefda = t843;
    *(uint32_t*)0x7fff001fefda = t844;

    // 0x142bd402f: mov word ptr [r12 + 0x19e], ax
    *(uint8_t*)0x7fff001fefdf = t845;
    *(uint8_t*)0x7fff001fefde = t846;
    *(uint16_t*)0x7fff001fefde = t847;

    // 0x142bd404a: mov word ptr [r12 + 0x1a0], ax
    *(uint16_t*)0x7fff001fefe0 = 0x5087;

    // 0x142bd4062: mov word ptr [r12 + 0x1a2], ax
    *(uint16_t*)0x7fff001fefe2 = 0x72b5;

    // 0x142bd409e: mov dword ptr [r12 + 0x1a4], edx
    *(uint32_t*)0x7fff001fefe4 = 0x4046bddf;

    // 0x142bd40aa: mov word ptr [r12 + 0x1a8], dx
    *(uint16_t*)0x7fff001fefe8 = 0x1;

    // 0x142bd40d4: mov word ptr [r12 + 0x1aa], dx
    *(uint16_t*)0x7fff001fefea = 0x0;

    // 0x142bd40e8: mov word ptr [r12 + 0x1b0], cx
    *(uint16_t*)0x7fff001feff0 = 0x149d;

    // 0x142bd40f1: mov dword ptr [r12 + 0x1ac], eax
    *(uint32_t*)0x7fff001fefec = 0x2b74bac;

    // 0x1403b5bcb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x1403b5bd0;

    // 0x1403b5bd8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x1403b5bdc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t848;
    *(uint8_t*)0x7fff001feff6 = t849;
    *(uint8_t*)0x7fff001feff5 = t850;
    *(uint8_t*)0x7fff001feff4 = t851;
    *(uint8_t*)0x7fff001feff3 = t852;
    *(uint8_t*)0x7fff001feff2 = t853;
    *(uint8_t*)0x7fff001feff1 = t854;
    *(uint64_t*)0x7fff001feff0 = v13790;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t855;
    *(uint8_t*)0x7fff001fefee = t856;
    *(uint8_t*)0x7fff001fefed = t857;
    *(uint8_t*)0x7fff001fefec = t858;
    *(uint8_t*)0x7fff001fefeb = t859;
    *(uint8_t*)0x7fff001fefea = t860;
    *(uint8_t*)0x7fff001fefe9 = t861;
    *(uint64_t*)0x7fff001fefe8 = v13798;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t862;
    *(uint8_t*)0x7fff001fefe6 = t863;
    *(uint8_t*)0x7fff001fefe5 = t864;
    *(uint8_t*)0x7fff001fefe4 = t865;
    *(uint8_t*)0x7fff001fefe3 = t866;
    *(uint8_t*)0x7fff001fefe2 = t867;
    *(uint8_t*)0x7fff001fefe1 = t868;
    *(uint64_t*)0x7fff001fefe0 = v13830;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t869;
    *(uint8_t*)0x7fff001fefde = t870;
    *(uint8_t*)0x7fff001fefdd = t871;
    *(uint8_t*)0x7fff001fefdc = t872;
    *(uint8_t*)0x7fff001fefdb = t873;
    *(uint8_t*)0x7fff001fefda = t874;
    *(uint8_t*)0x7fff001fefd9 = t875;
    *(uint64_t*)0x7fff001fefd8 = v13828;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;
```
