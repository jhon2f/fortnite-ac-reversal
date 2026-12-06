# Devirtualized pseudocode — chain driver_1404238d9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404238d9` |
| seed | `0xff2baa978eb70625` |
| insns_emulated | `1844` |
| expected_insns | `1713` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1687 |
| raw mem_writes | 1541 |
| stmts after lifting | 3228 |
| constant-only writes before fold | 2051 |
| constant-only writes after fold  | 2051 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 1420 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v5575 * v5351)
    t2 = (v5351 - v5729)
    t3 = (v5746 + v5739)
    t4 = (v5788 + v5780)
    t5 = (v5828 + v5840)
    t6 = (v5830 - v5840)
    t7 = (v5860 + v5852)
    t8 = (v5762 - v5874)
    t9 = (v5902 - v5894)
   t10 = (v5914 + v5894)
   t11 = (v5926 - v5918)
   t12 = (v6602 & v6600)
   t13 = (0x30 + v6583)
   t14 = (v6611 & v6600)
   t15 = (v6620 >> 0x25)
   t16 = zext<?>(v6637)
   t17 = zext<?>(v6640)
   t18 = (v6641 << 0x25)
   t19 = (v6649 | v6613)
   t20 = concat(extract<63:8>(v6613), 0x0)
   t21 = (v6720 - v6656)
   t22 = (v6762 * v6585)
   t23 = (v6779 >> 0x25)
   t24 = (v6764 + 0x14)
   t25 = (v6788 & v6600)
   t26 = zext<?>(v6811)
   t27 = (v6812 << 0x25)
   t28 = (v6820 | v6796)
   t29 = (v6834 - v6827)
   t30 = (v6583 + 0x38)
   t31 = (v6859 & v6600)
   t32 = zext<?>(v6882)
   t33 = (v6883 << 0x25)
   t34 = (v6891 | v6867)
   t35 = (v7046 - v6898)
   t36 = (v8711 ^ v8707)
   t37 = (v8713 * v8707)
   t38 = (v8724 >> 0x3c)
   t39 = (v8750 >> 0x20)
   t40 = zext<?>(v8761)
   t41 = (v8754 >> (zext<64>(extract<7:0>(v8726)) & 0x3f))
   t42 = (v8783 ^ v8781)
   t43 = (v8785 * v8781)
   t44 = (v8796 >> 0x3c)
   t45 = (v8805 >> 0x20)
   t46 = zext<?>(v8816)
   t47 = (v8809 >> (zext<64>(extract<7:0>(v8798)) & 0x3f))
   t48 = (v8764 ^ v8720)
   t49 = (v8826 * v8707)
   t50 = (v8819 ^ v8792)
   t51 = (v8837 * v8781)
   t52 = (v8833 ^ v8844)
   t53 = (v8857 ^ v8855)
   t54 = (v8859 * v8855)
   t55 = (v8870 >> 0x3c)
   t56 = (v8879 >> 0x20)
   t57 = zext<?>(v8890)
   t58 = (v8883 >> (zext<64>(extract<7:0>(v8872)) & 0x3f))
   t59 = (v8900 ^ v8848)
   t60 = (v8893 ^ v8866)
   t61 = (v8909 * v8855)
   t62 = (v8916 ^ v8844)
   t63 = (v8927 ^ v8920)
   t64 = concat(extract<63:8>(v8920), 0x1)
   t65 = (v8936 | v8902)
   t66 = concat(extract<63:8>(v8792), ((v9011 == 1) ? 0x1 : 0x0))
   t67 = (v9028 ^ v9026)
   t68 = (v9030 * v9026)
   t69 = (v9041 >> 0x3c)
   t70 = (v9050 >> 0x20)
   t71 = zext<?>(v9061)
   t72 = (v9054 >> (zext<64>(extract<7:0>(v9043)) & 0x3f))
   t73 = (v9064 ^ v9037)
   t74 = (v9071 * v9026)
   t75 = concat(extract<63:8>(v8792), (((v9011 == 1) ? 0x1 : 0x0) & 0x1))
   t76 = (v9078 ^ v8844)
   t77 = (v9096 ^ v9089)
   t78 = concat(0x0, ((v9110 == 1) ? 0x1 : 0x0))
   t79 = (v9129 ^ v9127)
   t80 = (v9131 * v9127)
   t81 = (v9142 >> 0x3c)
   t82 = (v9151 >> 0x20)
   t83 = zext<?>(v9162)
   t84 = (v9155 >> (zext<64>(extract<7:0>(v9144)) & 0x3f))
   t85 = zext<?>(v9173)
   t86 = zext<?>(v9176)
   t87 = (v9165 ^ v9138)
   t88 = (v9197 * v9127)
   t89 = (v9204 ^ v8844)
   t90 = (v9226 - v8974)
   t91 = (v9228 - v8993)
   t92 = (v9257 + v9249)
   t93 = (v9259 * v9184)
   t94 = concat(extract<63:8>(v9184), 0x0)
   t95 = zext<?>(v9491)
   t96 = concat(extract<63:8>(v9492), 0x0)
   t97 = (v9501 + v9485)
   t98 = (v9503 + v9236)
   t99 = (v9519 - v9511)
  t100 = (v9737 - v9485)
  t101 = (v9761 + v9753)
  t102 = (v9511 + v7550)
  t103 = (v9787 + v9779)
  t104 = (v9859 * v9918)
  t105 = (v9948 - v9824)
  t106 = (v9958 + v9950)
  t107 = (v9960 * v9918)
  t108 = (v9970 + v9978)
  t109 = (v9997 | v9006)
  t110 = concat(0x7b567b3d614329, ((v10004 == 0) ? 0x1 : 0x0))
  t111 = concat(0x7b567b3d614329, (((v10004 == 0) ? 0x1 : 0x0) & 0x5a))
  t112 = zext<?>(v10023)
  t113 = (v10035 * v10026)
  t114 = (v10039 + v7086)
  t115 = (v10112 * v9918)
  t116 = (v10151 * v10307)
  t117 = (v10373 * v6585)
  t118 = (v10375 * v10026)
  t119 = (v10379 + v6764)
  t120 = (v10393 * v9918)
  t121 = zext<?>(v10415)
  t122 = zext<?>(v10418)
  t123 = zext<?>(v10426)
  t124 = zext<?>(v10429)
  t125 = (v10437 >> 0x1a)
  t126 = zext<?>(v10448)
  t127 = zext<?>(v10451)
  t128 = zext<?>(v10467)
  t129 = zext<?>(v10493)
  t130 = (v10468 << 0x1a)
  t131 = (v10430 | v10501)
  t132 = (v10439 >> 0x34)
  t133 = concat(extract<63:16>(v10515), (extract<15:0>(v10515) + zext<?>(v10524)))
  t134 = (v10634 & v10508)
  t135 = zext<?>(v10644)
  t136 = (v10645 << 0x34)
  t137 = (v10636 | v10647)
  t138 = (v10663 - v10654)
  t139 = (v10689 - v10679)
  t140 = (v10691 + v9208)
  t141 = (v10707 - v10679)
  t142 = (v10679 + v10719)
  t143 = (v10699 - v10719)
  t144 = (v10739 + v10731)
  t145 = (v10741 * v10749)
  t146 = (v10751 + v10723)
  t147 = (v10661 - v10755)
  t148 = (v11069 * v10749)
  t149 = (v11059 - v11077)
  t150 = (v11089 + v11081)
  t151 = (v11109 + v11103)
  t152 = (v11145 + v11077)
  t153 = (v11177 + v11169)
  t154 = (v11179 + v10532)
  t155 = (v11363 * v11361)
  t156 = (v11369 >> 0x20)
  t157 = (v11378 >> 0x3c)
  t158 = (v11371 >> (zext<64>(extract<7:0>(v11380)) & 0x3f))
  t159 = (v11387 ^ v11365)
  t160 = (v11396 * v11361)
  t161 = (v11403 ^ v11357)
  t162 = (v11359 << 0x30)
  t163 = (v11414 | v11253)
  t164 = (v11428 * v11407)
  t165 = -(v11430)
  t166 = (v11446 * v11407)
  t167 = (v11452 ^ v11357)
  t168 = (v11454 ^ v11448)
  t169 = (v11468 * v11407)
  t170 = (v11474 - v11470)
  t171 = (v11540 * v11538)
  t172 = (v11546 >> 0x20)
  t173 = (v11555 >> 0x3c)
  t174 = (v11548 >> (zext<64>(extract<7:0>(v11557)) & 0x3f))
  t175 = (v11564 ^ v11542)
  t176 = (v11571 * v11538)
  t177 = (v11578 ^ v11536)
  t178 = (v11589 * v11582)
  t179 = (v11595 ^ v11591)
  t180 = (v11604 * v11582)
  t181 = (v11610 ^ v11606)
  t182 = (v11619 * v11582)
  t183 = (v11625 ^ v11621)
  t184 = (v11644 * v11534)
  t185 = extract<127:64>((zext<?>(v11644) * zext<?>(v11534)))
  t186 = extract<63:0>(bvudiv(concat(v11647, v11646), 0x0))
  t187 = extract<63:0>(bvurem(concat(v11647, v11646), 0x0))
  t188 = extract<63:56>(v2048)
  t189 = extract<55:48>(v2048)
  t190 = extract<47:40>(v2048)
  t191 = extract<39:32>(v2048)
  t192 = extract<31:24>(v2048)
  t193 = extract<23:16>(v2048)
  t194 = extract<15:8>(v2048)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2057)
  t245 = extract<55:48>(v2057)
  t246 = extract<47:40>(v2057)
  t247 = extract<39:32>(v2057)
  t248 = extract<31:24>(v2057)
  t249 = extract<23:16>(v2057)
  t250 = extract<15:8>(v2057)
  t251 = extract<63:56>(v2403)
  t252 = extract<55:48>(v2403)
  t253 = extract<47:40>(v2403)
  t254 = extract<39:32>(v2403)
  t255 = extract<31:24>(v2403)
  t256 = extract<23:16>(v2403)
  t257 = extract<15:8>(v2403)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v5583)
  t273 = extract<55:48>(v5583)
  t274 = extract<47:40>(v5583)
  t275 = extract<39:32>(v5583)
  t276 = extract<31:24>(v5583)
  t277 = extract<23:16>(v5583)
  t278 = extract<15:8>(v5583)
  t279 = extract<63:56>(v5940)
  t280 = extract<55:48>(v5940)
  t281 = extract<47:40>(v5940)
  t282 = extract<39:32>(v5940)
  t283 = extract<31:24>(v5940)
  t284 = extract<23:16>(v5940)
  t285 = extract<15:8>(v5940)
  t286 = extract<63:56>(v6556)
  t287 = extract<55:48>(v6556)
  t288 = extract<47:40>(v6556)
  t289 = extract<39:32>(v6556)
  t290 = extract<31:24>(v6556)
  t291 = extract<23:16>(v6556)
  t292 = extract<15:8>(v6556)
  t293 = extract<63:56>(v6585)
  t294 = extract<55:48>(v6585)
  t295 = extract<47:40>(v6585)
  t296 = extract<39:32>(v6585)
  t297 = extract<31:24>(v6585)
  t298 = extract<23:16>(v6585)
  t299 = extract<15:8>(v6585)
  t300 = (v6613 - v6604)
  t301 = extract<31:0>(v6622)
  t302 = (v6637 + zext<?>(v6631))
  t303 = extract<63:56>(v6764)
  t304 = extract<55:48>(v6764)
  t305 = extract<47:40>(v6764)
  t306 = extract<39:32>(v6764)
  t307 = extract<31:24>(v6764)
  t308 = extract<23:16>(v6764)
  t309 = extract<15:8>(v6764)
  t310 = (v6796 - 0x14)
  t311 = (extract<31:0>(v6781) + zext<?>(v6805))
  t312 = (v6867 - 0x38)
  t313 = (extract<31:0>(v6622) + zext<?>(v6876))
  t314 = extract<63:56>(v7563)
  t315 = extract<55:48>(v7563)
  t316 = extract<47:40>(v7563)
  t317 = extract<39:32>(v7563)
  t318 = extract<31:24>(v7563)
  t319 = extract<23:16>(v7563)
  t320 = extract<15:8>(v7563)
  t321 = extract<63:56>(v7576)
  t322 = extract<55:48>(v7576)
  t323 = extract<47:40>(v7576)
  t324 = extract<39:32>(v7576)
  t325 = extract<31:24>(v7576)
  t326 = extract<23:16>(v7576)
  t327 = extract<15:8>(v7576)
  t328 = extract<63:56>(v7589)
  t329 = extract<55:48>(v7589)
  t330 = extract<47:40>(v7589)
  t331 = extract<39:32>(v7589)
  t332 = extract<31:24>(v7589)
  t333 = extract<23:16>(v7589)
  t334 = extract<15:8>(v7589)
  t335 = extract<63:56>(v7615)
  t336 = extract<55:48>(v7615)
  t337 = extract<47:40>(v7615)
  t338 = extract<39:32>(v7615)
  t339 = extract<31:24>(v7615)
  t340 = extract<23:16>(v7615)
  t341 = extract<15:8>(v7615)
  t342 = extract<63:56>(v7628)
  t343 = extract<55:48>(v7628)
  t344 = extract<47:40>(v7628)
  t345 = extract<39:32>(v7628)
  t346 = extract<31:24>(v7628)
  t347 = extract<23:16>(v7628)
  t348 = extract<15:8>(v7628)
  t349 = extract<31:0>(v8726)
  t350 = extract<31:0>(v8798)
  t351 = extract<31:0>(v8872)
  t352 = extract<63:56>(v9006)
  t353 = extract<55:48>(v9006)
  t354 = extract<47:40>(v9006)
  t355 = extract<39:32>(v9006)
  t356 = extract<31:24>(v9006)
  t357 = extract<23:16>(v9006)
  t358 = extract<15:8>(v9006)
  t359 = extract<31:0>(v9043)
  t360 = extract<63:56>(v9105)
  t361 = extract<55:48>(v9105)
  t362 = extract<47:40>(v9105)
  t363 = extract<39:32>(v9105)
  t364 = extract<31:24>(v9105)
  t365 = extract<23:16>(v9105)
  t366 = extract<15:8>(v9105)
  t367 = extract<31:0>(v9144)
  t368 = (((v9011 == 1) ? 0x1 : 0x0) & 0x1)
  t369 = zext<?>(v9172)
  t370 = (extract<31:0>(v9125) & v9173)
  t371 = extract<63:56>(v9177)
  t372 = extract<55:48>(v9177)
  t373 = extract<47:40>(v9177)
  t374 = extract<39:32>(v9177)
  t375 = extract<31:24>(v9176)
  t376 = extract<23:16>(v9176)
  t377 = extract<15:8>(v9176)
  t378 = extract<63:56>(v9208)
  t379 = extract<55:48>(v9208)
  t380 = extract<47:40>(v9208)
  t381 = extract<39:32>(v9208)
  t382 = extract<31:24>(v9208)
  t383 = extract<23:16>(v9208)
  t384 = extract<15:8>(v9208)
  t385 = extract<31:0>(v9489)
  t386 = extract<63:56>(v9801)
  t387 = extract<55:48>(v9801)
  t388 = extract<47:40>(v9801)
  t389 = extract<39:32>(v9801)
  t390 = extract<31:24>(v9801)
  t391 = extract<23:16>(v9801)
  t392 = extract<15:8>(v9801)
  t393 = extract<63:56>(v9929)
  t394 = extract<55:48>(v9929)
  t395 = extract<47:40>(v9929)
  t396 = extract<39:32>(v9929)
  t397 = extract<31:24>(v9929)
  t398 = extract<23:16>(v9929)
  t399 = extract<15:8>(v9929)
  t400 = (((v10004 == 0) ? 0x1 : 0x0) & 0x5a)
  t401 = zext<?>(v10022)
  t402 = extract<63:56>(v10124)
  t403 = extract<55:48>(v10124)
  t404 = extract<47:40>(v10124)
  t405 = extract<39:32>(v10124)
  t406 = extract<31:24>(v10124)
  t407 = extract<23:16>(v10124)
  t408 = extract<15:8>(v10124)
  t409 = extract<31:0>(v10307)
  t410 = (v10415 & 0x3ffffff)
  t411 = extract<31:0>((0x10 + v10307))
  t412 = (v10426 & 0x3ffffff)
  t413 = extract<31:0>(v10441)
  t414 = (v10448 & 0x3ffffff)
  t415 = (v10429 - v10418)
  t416 = (extract<31:0>(v10441) + zext<?>(v10461))
  t417 = (0x3ffffff & v10467)
  t418 = (v10493 - v10451)
  t419 = extract<63:56>(v10532)
  t420 = extract<55:48>(v10532)
  t421 = extract<47:40>(v10532)
  t422 = extract<39:32>(v10532)
  t423 = extract<31:24>(v10532)
  t424 = extract<23:16>(v10532)
  t425 = extract<15:8>(v10532)
  t426 = extract<63:56>(v10545)
  t427 = extract<55:48>(v10545)
  t428 = extract<47:40>(v10545)
  t429 = extract<39:32>(v10545)
  t430 = extract<31:24>(v10545)
  t431 = extract<23:16>(v10545)
  t432 = extract<15:8>(v10545)
  t433 = extract<63:56>(v9982)
  t434 = extract<55:48>(v9982)
  t435 = extract<47:40>(v9982)
  t436 = extract<39:32>(v9982)
  t437 = extract<31:24>(v9982)
  t438 = extract<23:16>(v9982)
  t439 = extract<15:8>(v9982)
  t440 = extract<63:56>(v10043)
  t441 = extract<55:48>(v10043)
  t442 = extract<47:40>(v10043)
  t443 = extract<39:32>(v10043)
  t444 = extract<31:24>(v10043)
  t445 = extract<23:16>(v10043)
  t446 = extract<15:8>(v10043)
  t447 = extract<63:56>(v10580)
  t448 = extract<55:48>(v10580)
  t449 = extract<47:40>(v10580)
  t450 = extract<39:32>(v10580)
  t451 = extract<31:24>(v10580)
  t452 = extract<23:16>(v10580)
  t453 = extract<15:8>(v10580)
  t454 = extract<63:56>(v10383)
  t455 = extract<55:48>(v10383)
  t456 = extract<47:40>(v10383)
  t457 = extract<39:32>(v10383)
  t458 = extract<31:24>(v10383)
  t459 = extract<23:16>(v10383)
  t460 = extract<15:8>(v10383)
  t461 = extract<63:56>(v10405)
  t462 = extract<55:48>(v10405)
  t463 = extract<47:40>(v10405)
  t464 = extract<39:32>(v10405)
  t465 = extract<31:24>(v10405)
  t466 = extract<23:16>(v10405)
  t467 = extract<15:8>(v10405)
  t468 = (extract<15:0>(v10515) + zext<?>(v10524))
  t469 = zext<?>(v10643)
  t470 = extract<63:56>(v10777)
  t471 = extract<55:48>(v10777)
  t472 = extract<47:40>(v10777)
  t473 = extract<39:32>(v10777)
  t474 = extract<31:24>(v10777)
  t475 = extract<23:16>(v10777)
  t476 = extract<15:8>(v10777)
  t477 = extract<63:56>(v11235)
  t478 = extract<55:48>(v11235)
  t479 = extract<47:40>(v11235)
  t480 = extract<39:32>(v11235)
  t481 = extract<31:24>(v11235)
  t482 = extract<23:16>(v11235)
  t483 = extract<15:8>(v11235)
  t484 = extract<63:56>(v11243)
  t485 = extract<55:48>(v11243)
  t486 = extract<47:40>(v11243)
  t487 = extract<39:32>(v11243)
  t488 = extract<31:24>(v11243)
  t489 = extract<23:16>(v11243)
  t490 = extract<15:8>(v11243)
  t491 = extract<63:56>(v11275)
  t492 = extract<55:48>(v11275)
  t493 = extract<47:40>(v11275)
  t494 = extract<39:32>(v11275)
  t495 = extract<31:24>(v11275)
  t496 = extract<23:16>(v11275)
  t497 = extract<15:8>(v11275)
  t498 = extract<63:56>(v11273)
  t499 = extract<55:48>(v11273)
  t500 = extract<47:40>(v11273)
  t501 = extract<39:32>(v11273)
  t502 = extract<31:24>(v11273)
  t503 = extract<23:16>(v11273)
  t504 = extract<15:8>(v11273)
  t505 = extract<63:56>(v11357)
  t506 = extract<55:48>(v11357)
  t507 = extract<47:40>(v11357)
  t508 = extract<39:32>(v11357)
  t509 = extract<31:24>(v11357)
  t510 = extract<23:16>(v11357)
  t511 = extract<15:8>(v11357)
  t512 = extract<63:56>(v11394)
  t513 = extract<55:48>(v11394)
  t514 = extract<47:40>(v11394)
  t515 = extract<39:32>(v11394)
  t516 = extract<31:24>(v11394)
  t517 = extract<23:16>(v11394)
  t518 = extract<15:8>(v11394)
  t519 = extract<63:56>(v11407)
  t520 = extract<55:48>(v11407)
  t521 = extract<47:40>(v11407)
  t522 = extract<39:32>(v11407)
  t523 = extract<31:24>(v11407)
  t524 = extract<23:16>(v11407)
  t525 = extract<15:8>(v11407)
  t526 = (v11612 & v11597)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411f6ed5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d48a9b: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140d48aa3: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2755;

    // 0x140d48aab: mov rcx, qword ptr [r12 + 0x1b0]
    rcx = v2770;

    // 0x140d48abd: mov rdi, r13
    rdi = v2829;

    // 0x140d48ac0: xor rdi, rsi
    rdi = v2835;

    // 0x140d48ac7: mov rdx, rdi
    rdx = v2846;

    // 0x140d48ad0: mov r15, rcx
    r15 = v2833;

    // 0x140d48ad7: mov r8, rdi
    r8 = v2846;

    // 0x140d48ae4: xor r8, rdi
    r8 = v2846;

    // 0x140d48ae7: mov r10, r8
    r10 = v2898;

    // 0x140d48af4: mov r9, r13
    r9 = v2829;

    // 0x140d48af7: xor r9, r8
    r9 = v2907;

    // 0x140d48afe: mov rdx, r9
    rdx = v2918;

    // 0x140d48b05: mov rdi, r9
    rdi = v2918;

    // 0x140d48b16: xor rdi, r9
    rdi = v2918;

    // 0x140d48b20: mov rbx, r10
    rbx = v2966;

    // 0x140d48b3f: mov r10, r13
    r10 = v2829;

    // 0x140d48b42: xor r10, r9
    r10 = v2988;

    // 0x140d48b49: mov rdx, r10
    rdx = v2999;

    // 0x140d48b50: mov r8, r10
    r8 = v2999;

    // 0x140d48b60: xor r8, r10
    r8 = v2999;

    // 0x140d48b7e: mov rbx, r13
    rbx = v2829;

    // 0x140d48b81: xor rbx, r10
    rbx = v3060;

    // 0x140d48b88: mov rdx, rbx
    rdx = v3071;

    // 0x140d48b8f: mov r14, rbx
    r14 = v3071;

    // 0x140d48b9f: xor r14, rbx
    r14 = v3071;

    // 0x140d48bc8: mov r9, r13
    r9 = v2829;

    // 0x140d48bcb: xor r9, r8
    r9 = v3154;

    // 0x140d48bd2: mov rdx, r9
    rdx = v3165;

    // 0x140d48bd9: mov r10, r9
    r10 = v3165;

    // 0x140d48be6: xor r10, r9
    r10 = v3165;

    // 0x140d48c1a: mov rdi, r11
    rdi = v2831;

    // 0x140d48c24: mov rdx, rdi
    rdx = v3263;

    // 0x140d48c2b: mov r8, rdi
    r8 = v3263;

    // 0x140d48c38: xor r8, rdi
    r8 = v3263;

    // 0x140d48c45: mov rbx, r11
    rbx = v2831;

    // 0x140d48c4f: mov rdx, rbx
    rdx = v3314;

    // 0x140d48c56: mov rdi, rbx
    rdi = v3314;

    // 0x140d48c67: xor rdi, rbx
    rdi = v3314;

    // 0x140d48c85: mov rbx, r11
    rbx = v2831;

    // 0x140d48c8f: mov rdx, rbx
    rdx = v3382;

    // 0x140d48c96: mov r14, rbx
    r14 = v3382;

    // 0x140d48ca6: xor r14, rbx
    r14 = v3382;

    // 0x140d48cd7: mov r9, r11
    r9 = v2831;

    // 0x140d48ce1: mov rdx, r9
    rdx = v3487;

    // 0x140d48ce8: mov r10, r9
    r10 = v3487;

    // 0x140d48cf5: mov rbp, qword ptr [r12 + 0x198]
    rbp = v2729;

    // 0x140d48cfd: xor r10, r9
    r10 = v3487;

    // 0x140d48d19: mov r10, rdx
    r10 = v3557;

    // 0x140d48d26: mov r9, r11
    r9 = v2831;

    // 0x140d48d30: mov rdx, r9
    rdx = v3572;

    // 0x140d48d37: mov r11, r9
    r11 = v3572;

    // 0x140d48d44: mov rcx, r10
    rcx = v3559;

    // 0x140d48d4e: xor r11, r9
    r11 = v3572;

    // 0x140d48d5d: mov rax, r11
    rax = v3636;

    // 0x140d48d60: sub rax, rsi
    rax = v3654;

    // 0x140d48d91: mov rbx, rbp
    rbx = v3520;

    // 0x140d48d9b: mov rdx, rbx
    rdx = v3708;

    // 0x140d48da5: mov r11, r15
    r11 = v2861;

    // 0x140d48db1: mov r8, rbx
    r8 = v3708;

    // 0x140d48dbe: add r10, rsi
    r10 = v3248;

    // 0x140d48dcb: mov r15, rbp
    r15 = v3520;

    // 0x140d48dd5: mov rdx, r15
    rdx = v3790;

    // 0x140d48ddc: mov rsi, r15
    rsi = v3790;

    // 0x140d48e04: mov rbx, rbp
    rbx = v3520;

    // 0x140d48e0e: mov rdx, rbx
    rdx = v3863;

    // 0x140d48e15: mov r14, rbx
    r14 = v3863;

    // 0x140d48e69: sub rsi, r10
    rsi = v3972;

    // 0x140d48e6c: imul rsi, r9
    rsi = v3974;

    // 0x140d48e70: mov r15, rsi
    r15 = v3982;

    // 0x140d48e88: mov r9, rbp
    r9 = v3520;

    // 0x140d48e92: mov rdx, r9
    rdx = v4019;

    // 0x140d48e99: mov r14, r9
    r14 = v4019;

    // 0x140d48ecd: mov r11, rdx
    r11 = v4093;

    // 0x140d48edf: mov r9, rbp
    r9 = v3520;

    // 0x140d48ee9: mov rdx, r9
    rdx = v4124;

    // 0x140d48ef0: mov rbx, r9
    rbx = v4124;

    // 0x140d48f0c: mov rcx, rbx
    rcx = v4168;

    // 0x140d48f0f: sub rcx, r10
    rcx = v4186;

    // 0x140d48f15: mov rdx, r12
    rdx = v2673;

    // 0x140d48f2a: mov rcx, qword ptr [rdx + 0x1a0]
    rcx = v2742;

    // 0x140d48f3b: mov rsi, rcx
    rsi = v4227;

    // 0x140d48f3e: mov r9, rcx
    r9 = v4227;

    // 0x140d48f48: mov rdx, rsi
    rdx = v4242;

    // 0x140d48f4f: mov r8, rsi
    r8 = v4242;

    // 0x140d48f69: mov r15, r9
    r15 = v4233;

    // 0x140d48f73: mov rdx, r15
    rdx = v4293;

    // 0x140d48f7a: mov rsi, r15
    rsi = v4293;

    // 0x140d48f9f: mov r14, r9
    r14 = v4233;

    // 0x140d48fa9: mov rdx, r14
    rdx = v4359;

    // 0x140d48fb0: mov r15, r14
    r15 = v4359;

    // 0x140d48ff5: mov r14, r9
    r14 = v4233;

    // 0x140d49004: mov rdx, r14
    rdx = v4463;

    // 0x140d4900b: mov r15, r14
    r15 = v4463;

    // 0x140d49037: mov r8, rdx
    r8 = v4538;

    // 0x140d49044: mov r14, r9
    r14 = v4233;

    // 0x140d4904e: mov rdx, r14
    rdx = v4553;

    // 0x140d49055: mov r9, r14
    r9 = v4553;

    // 0x140d4907c: mov rax, r9
    rax = v4617;

    // 0x140d4907f: sub rax, r10
    rax = v4635;

    // 0x140d49082: mov rdx, qword ptr [rsp + 8]
    rdx = v3982;

    // 0x140d4908a: sub rax, r12
    rax = v4647;

    // 0x140d490a8: mov rcx, qword ptr [rsp + 0x20]
    rcx = v2861;

    // 0x140d490c8: lea rax, [rdx + r12]
    rax = v4645;

    // 0x140d490d1: add rax, r10
    rax = v4712;

    // 0x140d490d4: add rax, rbx
    rax = v4725;

    // 0x140d490ee: mov rdx, r13
    rdx = v2829;

    // 0x140d490f1: xor rdx, r15
    rdx = v4751;

    // 0x140d490f8: mov r14, rdx
    r14 = v4762;

    // 0x140d49105: mov rsi, rdx
    rsi = v4762;

    // 0x140d49124: mov rdx, r13
    rdx = v2829;

    // 0x140d49127: xor rdx, r14
    rdx = v4823;

    // 0x140d4912e: mov r8, rdx
    r8 = v4834;

    // 0x140d49135: mov r15, rdx
    r15 = v4834;

    // 0x140d49140: shr r15, cl
    r15 = v4851;

    // 0x140d49164: mov rdx, r13
    rdx = v2829;

    // 0x140d49167: xor rdx, rsi
    rdx = v4894;

    // 0x140d4916e: mov r9, rdx
    r9 = v4905;

    // 0x140d49175: mov r14, rdx
    r14 = v4905;

    // 0x140d4919a: mov rdx, qword ptr [rsp + 0x10]
    rdx = v3934;

    // 0x140d491a6: imul r11, rdx
    r11 = v4743;

    // 0x140d491bb: mov r9, r13
    r9 = v2829;

    // 0x140d491be: xor r9, r8
    r9 = v4998;

    // 0x140d491c5: mov rdx, r9
    rdx = v5009;

    // 0x140d491cc: mov r14, r9
    r14 = v5009;

    // 0x140d491d6: shr r14, cl
    r14 = v5026;

    // 0x140d49207: mov r14, r13
    r14 = v2829;

    // 0x140d4920a: xor r14, r9
    r14 = v5088;

    // 0x140d49211: mov rdx, r14
    rdx = v5099;

    // 0x140d49218: mov rdi, r14
    rdi = v5099;

    // 0x140d49232: mov rax, rdi
    rax = v5150;

    // 0x140d49235: sub rax, r10
    rax = v5157;

    // 0x140d4923d: sub rax, r12
    rax = v5167;

    // 0x140d49240: sub rax, rbx
    rax = v5175;

    // 0x140d49253: mov r9, qword ptr [rsp + 0x58]
    r9 = v2673;

    // 0x140d49258: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x140d49260: add r10, rax
    r10 = v5211;

    // 0x140d49268: add r10, rbx
    r10 = v5232;

    // 0x140d4927f: add rax, rcx
    rax = v5258;

    // 0x140d49282: mov rdx, rax
    rdx = v5270;

    // 0x140d4928a: mov rax, qword ptr [rsp + 0x20]
    rax = v2861;

    // 0x140d4929f: or r10, rsi
    r10 = v5132;

    // 0x140d492ba: add r8, rcx
    r8 = v5326;

    // 0x140d492bd: mov rax, r9
    rax = v5209;

    // 0x140d492c0: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x140d492cc: mov r9, qword ptr [r9 + 0x120]
    r9 = v2057;

    // 0x140d492e8: mov rcx, qword ptr [rsp + 0x70]
    rcx = v3230;

    // 0x140d492ed: mov r8, rcx
    r8 = v5387;

    // 0x140d4930b: sub r15, r8
    r15 = v5403;

    // 0x140d49314: add r15, r8
    r15 = v5391;

    // 0x140d49317: sub r13, r15
    r13 = v5379;

    // 0x140d4931a: mov r12, r13
    r12 = v5431;

    // 0x140d4931d: imul r12, qword ptr [rsp + 0x40]
    r12 = v5439;

    // 0x140d49323: lea r14, [r15 + rbp]
    r14 = v3520;

    // 0x140d49327: add r15, r12
    r15 = v5441;

    // 0x140d4933a: add r12, r15
    r12 = v5441;

    // 0x140d4933d: sub rbx, r15
    rbx = v5459;

    // 0x140d49346: mov rdx, qword ptr [rsp + 0x50]
    rdx = v4588;

    // 0x140d4934f: add r14, rbx
    r14 = v5513;

    // 0x140d49352: sub r13, rbx
    r13 = v5503;

    // 0x140d49355: mov r8, rsi
    r8 = v5132;

    // 0x140d49358: or r8, qword ptr [rsp + 0x10]
    r8 = v4967;

    // 0x140d49361: add r13, r14
    r13 = v5517;

    // 0x140d49364: mov r12, rax
    r12 = v5336;

    // 0x140d49386: add r10, r8
    r10 = v5573;

    // 0x140d49389: imul r10, r9
    r10 = t1;

    // 0x140d493a5: mov r11, rbp
    r11 = v3520;

    // 0x140d493b7: mov r8, r11
    r8 = v5635;

    // 0x140d493c1: mov r8, rbp
    r8 = v3520;

    // 0x140d493f8: add rbp, r8
    rbp = v5710;

    // 0x140d4940a: sub r9, rbp
    r9 = t2;

    // 0x140d4940d: add r9, r8
    r9 = t3;

    // 0x140d4941a: mov r8, r10
    r8 = v5762;

    // 0x140d49420: mov r15, qword ptr [rsp + 0x48]
    r15 = v3607;

    // 0x140d49429: sub r9, r8
    r9 = v5754;

    // 0x140d49436: add r11, r9
    r11 = t4;

    // 0x140d49439: mov rax, qword ptr [rsp + 8]
    rax = v5338;

    // 0x140d4943e: mov r9, qword ptr [rsp + 0x30]
    r9 = v5211;

    // 0x140d49446: mov rbx, r9
    rbx = v5802;

    // 0x140d49451: lea r14, [r8 + rbp]
    r14 = v5729;

    // 0x140d49455: sub rbx, r8
    rbx = v5820;

    // 0x140d49458: mov rax, qword ptr [rsp + 0x40]
    rax = v3954;

    // 0x140d4945d: imul r11, rax
    r11 = v5790;

    // 0x140d49461: add r14, r11
    r14 = t5;

    // 0x140d49464: sub rbx, r11
    rbx = t6;

    // 0x140d49471: add r8, rbx
    r8 = t7;

    // 0x140d4947a: add r8, r14
    r8 = v5844;

    // 0x140d4947d: sub r10, r8
    r10 = t8;

    // 0x140d49484: add r10, r8
    r10 = v5874;

    // 0x140d49491: sub r8, r10
    r8 = t9;

    // 0x140d49494: mov r13, qword ptr [rsp + 0x10]
    r13 = v4967;

    // 0x140d49499: imul r8, r13
    r8 = v5904;

    // 0x140d4949d: add r8, r10
    r8 = t10;

    // 0x140d494aa: sub r10, r8
    r10 = t11;

    // 0x140d494b1: add r10, r8
    r10 = v5918;

    // 0x140d494bc: mov r10, qword ptr [rsp + 0x38]
    r10 = v4233;

    // 0x140d494d5: add r9, r8
    r9 = v5802;

    // 0x140d494e2: mov r11, r10
    r11 = v5991;

    // 0x140d494ec: add r8, r11
    r8 = v6003;

    // 0x140d494f4: sub rbx, r8
    rbx = v6015;

    // 0x140d494f7: add r11, r9
    r11 = v5983;

    // 0x140d494fa: imul rbx, rax
    rbx = v6017;

    // 0x140d49508: mov rbp, rdx
    rbp = v5511;

    // 0x140d4950b: add r10, r11
    r10 = v6037;

    // 0x140d4951b: imul r8, r13
    r8 = v6069;

    // 0x140d49540: add r10, r9
    r10 = v6101;

    // 0x140d49555: mov r8, qword ptr [rsp + 0x88]
    r8 = v2966;

    // 0x140d49560: mov rdx, qword ptr [rsp + 0x30]
    rdx = v5211;

    // 0x140d49568: mov r11, r8
    r11 = v6146;

    // 0x140d4956b: mov r10, qword ptr [rsp + 0x80]
    r10 = v2831;

    // 0x140d4958c: add r10, r8
    r10 = v6156;

    // 0x140d4958f: sub rdx, r8
    rdx = v6158;

    // 0x140d495ab: add r10, r8
    r10 = v6188;

    // 0x140d495ae: sub rdx, r8
    rdx = v6222;

    // 0x140d495be: imul rdi, r13
    rdi = v6252;

    // 0x140d495d9: add rdi, r10
    rdi = v6264;

    // 0x140d495e4: imul r9, r13
    r9 = v6136;

    // 0x140d49626: lea r8, [r9 + rdi]
    r8 = v6358;

    // 0x140d4962e: sub r9, r8
    r9 = v6354;

    // 0x140d4963b: add r10, r9
    r10 = v6374;

    // 0x140d4963e: imul r10, rax
    r10 = v6376;

    // 0x140d49658: sub r9, r11
    r9 = v6388;

    // 0x140d49662: sub r9, rdi
    r9 = v6410;

    // 0x140d49672: imul rbx, r13
    rbx = v6440;

    // 0x140d4968a: add rdx, qword ptr [rsp + 8]
    rdx = v5338;

    // 0x140d4968f: add rdx, r8
    rdx = v6474;

    // 0x140d49695: add rdx, r11
    rdx = v6490;

    // 0x140d49698: add rdx, rdi
    rdx = v6498;

    // 0x140d4969e: add rdx, r14
    rdx = v6514;

    // 0x140d496ba: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v6561;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v5583;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v6327;

    // 0x1418a23a5: mov rax, rcx
    rax = v6583;

    // 0x1418a23a8: and rax, r10
    rax = t12;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t13;

    // 0x1418a23af: and rdx, r10
    rdx = t14;

    // 0x1418a23b2: mov r13, rcx
    r13 = v6583;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t15;

    // 0x1418a23bc: mov esi, r13d
    rsi = t16;

    // 0x1418a23bf: adc esi, 0
    rsi = t17;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t18;

    // 0x1418a23c6: or rsi, rdx
    rsi = t19;

    // 0x1418a23d6: seta dl
    rdx = t20;

    // 0x1418a240c: mov rdx, r9
    rdx = v6718;

    // 0x1418a240f: sub rdx, rsi
    rdx = t21;

    // 0x1418a2433: imul rdx, rdi
    rdx = t22;

    // 0x1418a243e: mov r11, rdx
    r11 = v6764;

    // 0x1418a2441: shr r11, 0x25
    r11 = t23;

    // 0x1418a2445: add rdx, 0x14
    rdx = t24;

    // 0x1418a2449: and rdx, r10
    rdx = t25;

    // 0x1418a2450: adc r11d, 0
    r11 = t26;

    // 0x1418a2454: shl r11, 0x25
    r11 = t27;

    // 0x1418a2458: or r11, rdx
    r11 = t28;

    // 0x1418a245b: mov rdx, r9
    rdx = v6718;

    // 0x1418a245e: sub rdx, r11
    rdx = t29;

    // 0x1418a2469: add rcx, 0x38
    rcx = t30;

    // 0x1418a246d: and rcx, r10
    rcx = t31;

    // 0x1418a2474: adc r13d, 0
    r13 = t32;

    // 0x1418a2478: shl r13, 0x25
    r13 = t33;

    // 0x1418a247c: or r13, rcx
    r13 = t34;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v6718;

    // 0x1418a249a: mov rdx, rcx
    rdx = v6918;

    // 0x1418a24b4: add r14, r8
    r14 = v6950;

    // 0x1418a24e9: add r8, rdx
    r8 = v7008;

    // 0x1418a24f3: mov rcx, r9
    rcx = v6718;

    // 0x1418a24f6: sub rcx, r13
    rcx = t35;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5364;

    // 0x1418a2525: mov rdx, r8
    rdx = v7086;

    // 0x1418a2574: mov rdi, rax
    rdi = v7205;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v6294;

    // 0x1418a258d: mov r12, r14
    r12 = v7215;

    // 0x1418a2597: mov rdx, r12
    rdx = v7239;

    // 0x1418a25a5: mov r15, r12
    r15 = v7239;

    // 0x1418a25c6: mov rdx, r14
    rdx = v7215;

    // 0x1418a25d0: mov r8, rdx
    r8 = v7319;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v7319;

    // 0x1418a25fd: mov r8, r14
    r8 = v7215;

    // 0x1418a2607: mov rdx, r8
    rdx = v7385;

    // 0x1418a260e: mov r9, r8
    r9 = v7385;

    // 0x1418a2663: mov rdx, r14
    rdx = v7215;

    // 0x1418a266d: mov r8, rdx
    r8 = v7515;

    // 0x1418a2674: mov r9, rdx
    r9 = v7515;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5554;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v5278;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v5546;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v5940;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v6113;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6730;

    // 0x1418a2714: mov rdx, r14
    rdx = v7715;

    // 0x1418a271b: mov r8, r14
    r8 = v7715;

    // 0x1418a275d: mov rsi, r10
    rsi = v7641;

    // 0x1418a2760: mov r15, r10
    r15 = v7641;

    // 0x1418a276a: mov rdx, r15
    rdx = v7824;

    // 0x1418a2771: mov r10, r15
    r10 = v7824;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6844;

    // 0x1418a2797: mov r8, rsi
    r8 = v7813;

    // 0x1418a279a: mov r12, rsi
    r12 = v7813;

    // 0x1418a27a4: mov rdx, r8
    rdx = v7885;

    // 0x1418a27ab: mov rsi, r8
    rsi = v7885;

    // 0x1418a27d3: mov r8, r12
    r8 = v7876;

    // 0x1418a27dd: mov rdx, r8
    rdx = v7958;

    // 0x1418a27e4: mov r9, r8
    r9 = v7958;

    // 0x1418a27fe: mov r14, rcx
    r14 = v7993;

    // 0x1418a2835: mov r8, r12
    r8 = v7876;

    // 0x1418a283f: mov rdx, r8
    rdx = v8071;

    // 0x1418a2846: mov r9, r8
    r9 = v8071;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v7449;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v6598;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v7056;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v7602;

    // 0x1418a28b9: mov r8, r10
    r8 = v8225;

    // 0x1418a28bc: xor r8, rsi
    r8 = v8223;

    // 0x1418a28c3: mov rdx, r8
    rdx = v8236;

    // 0x1418a28d1: mov rdi, r8
    rdi = v8236;

    // 0x1418a28ef: mov r9, r10
    r9 = v8225;

    // 0x1418a28f2: xor r9, r8
    r9 = v8297;

    // 0x1418a28f9: mov rdx, r9
    rdx = v8308;

    // 0x1418a2900: mov rsi, r9
    rsi = v8308;

    // 0x1418a292e: mov r8, r10
    r8 = v8225;

    // 0x1418a2931: mov r11, r10
    r11 = v8225;

    // 0x1418a2934: xor r8, rdi
    r8 = v8368;

    // 0x1418a293b: mov rdx, r8
    rdx = v8381;

    // 0x1418a2942: mov r10, r8
    r10 = v8381;

    // 0x1418a297c: mov r13, r14
    r13 = v8185;

    // 0x1418a297f: sub rdi, r14
    rdi = v8463;

    // 0x1418a2982: imul rdi, rdx
    rdi = v8467;

    // 0x1418a2997: mov r10, r11
    r10 = v8372;

    // 0x1418a299a: mov r14, r11
    r14 = v8372;

    // 0x1418a299d: xor r10, r9
    r10 = v8488;

    // 0x1418a29a4: mov rdx, r10
    rdx = v8501;

    // 0x1418a29ab: mov r11, r10
    r11 = v8501;

    // 0x1418a29d7: mov r10, rdx
    r10 = v8576;

    // 0x1418a29e7: mov r9, r14
    r9 = v8492;

    // 0x1418a29ea: xor r9, r8
    r9 = v8582;

    // 0x1418a29f1: mov rdx, r9
    rdx = v8593;

    // 0x1418a29f8: mov r11, r9
    r11 = v8593;

    // 0x1418a2a1d: add rdi, r13
    rdi = v8475;

    // 0x1418a2a20: mov rax, r11
    rax = v8655;

    // 0x1418a2a37: mov r10, rcx
    r10 = v8701;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v7576;

    // 0x1418a2a48: mov r9, r14
    r9 = v8709;

    // 0x1418a2a4b: xor r9, r8
    r9 = t36;

    // 0x1418a2a4e: imul r9, r8
    r9 = t37;

    // 0x1418a2a52: mov rdx, r9
    rdx = v8720;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t38;

    // 0x1418a2a60: mov rsi, r9
    rsi = v8720;

    // 0x1418a2a65: shr rsi, cl
    rsi = t39;

    // 0x1418a2a68: mov ecx, edx
    rcx = t40;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t41;

    // 0x1418a2a6d: add r10, rdi
    r10 = v8673;

    // 0x1418a2a70: mov r11, r10
    r11 = v8771;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v8709;

    // 0x1418a2a80: xor rbx, r10
    rbx = t42;

    // 0x1418a2a83: imul rbx, r10
    rbx = t43;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v8792;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t44;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v8792;

    // 0x1418a2a93: shr rdi, cl
    rdi = t45;

    // 0x1418a2a96: mov ecx, edx
    rcx = t46;

    // 0x1418a2a98: shr rdi, cl
    rdi = t47;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t48;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t49;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t50;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t51;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t52;

    // 0x1418a2ab6: mov r9, r14
    r9 = v8709;

    // 0x1418a2ab9: xor r9, r8
    r9 = t53;

    // 0x1418a2abc: imul r9, r8
    r9 = t54;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v8866;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t55;

    // 0x1418a2ac7: mov r10, r9
    r10 = v8866;

    // 0x1418a2acc: shr r10, cl
    r10 = t56;

    // 0x1418a2acf: mov ecx, edx
    rcx = t57;

    // 0x1418a2ad1: shr r10, cl
    r10 = t58;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t59;

    // 0x1418a2ae1: xor r10, r9
    r10 = t60;

    // 0x1418a2ae4: imul r10, r8
    r10 = t61;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t62;

    // 0x1418a2af5: xor rdx, r10
    rdx = t63;

    // 0x1418a2af8: mov r8, rdx
    r8 = v8929;

    // 0x1418a2afb: mov rsi, r15
    rsi = v8198;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t64;

    // 0x1418a2b1c: mov r15, r11
    r15 = v8779;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v8966;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v8989;

    // 0x1418a2b31: or r8, rcx
    r8 = t65;

    // 0x1418a2b3b: sete bl
    rbx = t66;

    // 0x1418a2b48: mov r8, r14
    r8 = v8709;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t67;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t68;

    // 0x1418a2b52: mov rdx, r8
    rdx = v9037;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t69;

    // 0x1418a2b59: mov r9, r8
    r9 = v9037;

    // 0x1418a2b5e: shr r9, cl
    r9 = t70;

    // 0x1418a2b61: mov ecx, edx
    rcx = t71;

    // 0x1418a2b63: shr r9, cl
    r9 = t72;

    // 0x1418a2b66: xor r9, r8
    r9 = t73;

    // 0x1418a2b69: imul r9, rsi
    r9 = t74;

    // 0x1418a2b6d: and bl, r10b
    rbx = t75;

    // 0x1418a2b70: xor r9, rdi
    r9 = t76;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t77;

    // 0x1418a2b89: sete cl
    rcx = t78;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v9123;

    // 0x1418a2b99: mov r8, r14
    r8 = v8709;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t79;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t80;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v9138;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t81;

    // 0x1418a2baa: mov r11, r8
    r11 = v9138;

    // 0x1418a2baf: shr r11, cl
    r11 = t82;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t83;

    // 0x1418a2bb4: shr r11, cl
    r11 = t84;

    // 0x1418a2bb7: movzx eax, bl
    rax = t85;

    // 0x1418a2bba: and r9d, eax
    r9 = t86;

    // 0x1418a2bbd: mov r10, r9
    r10 = v9177;

    // 0x1418a2bc4: xor r11, r8
    r11 = t87;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t88;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t89;

    // 0x1418a2bd5: mov rax, r11
    rax = v9208;

    // 0x1418a2bd8: sub rax, r15
    rax = t90;

    // 0x1418a2bdb: mov r14, r15
    r14 = v8974;

    // 0x1418a2be2: sub rax, r13
    rax = t91;

    // 0x1418a2bef: add r13, rax
    r13 = t92;

    // 0x1418a2bfc: mov r11, r12
    r11 = v7876;

    // 0x1418a2bff: mov r8, r12
    r8 = v7876;

    // 0x1418a2c09: mov rdx, r8
    rdx = v9280;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v6598;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v9280;

    // 0x1418a2c39: mov r8, r12
    r8 = v7876;

    // 0x1418a2c43: mov rdx, r8
    rdx = v9354;

    // 0x1418a2c4a: mov r9, r8
    r9 = v9354;

    // 0x1418a2c78: mov rdi, r12
    rdi = v7876;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v9425;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v9425;

    // 0x1418a2cad: imul r13, r10
    r13 = t93;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t94;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t95;

    // 0x1418a2cb8: and dl, r15b
    rdx = t96;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8989;

    // 0x1418a2cbf: add rsi, r13
    rsi = t97;

    // 0x1418a2cc2: add rsi, r14
    rsi = t98;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t99;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v9575;

    // 0x1418a2d02: mov r15, r12
    r15 = v9575;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6958;

    // 0x1418a2d56: mov r8, r11
    r8 = v9667;

    // 0x1418a2d5d: mov r12, r11
    r12 = v9667;

    // 0x1418a2d7b: mov rax, r12
    rax = v9720;

    // 0x1418a2d86: sub rax, r13
    rax = t100;

    // 0x1418a2d89: sub rax, rdi
    rax = v9745;

    // 0x1418a2d96: add rcx, rax
    rcx = t101;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t102;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v9771;

    // 0x1418a2daa: add rax, rsi
    rax = t103;

    // 0x1418a2db1: add rax, rcx
    rax = v9789;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v6598;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v9654;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v7563;

    // 0x1418a2ddb: sub rax, rsi
    rax = v9857;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v9529;

    // 0x1418a2e00: or r9, r14
    r9 = v9702;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v9177;

    // 0x1418a2e07: imul rax, r9
    rax = t104;

    // 0x1418a2e0b: add rax, rsi
    rax = v9925;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v7576;

    // 0x1418a2e16: sub rax, rdx
    rax = t105;

    // 0x1418a2e23: add rsi, rax
    rsi = t106;

    // 0x1418a2e33: imul rsi, r9
    rsi = t107;

    // 0x1418a2e37: add r13, rsi
    r13 = t108;

    // 0x1418a2e3a: or r14, r8
    r14 = v9878;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v9105;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t109;

    // 0x1418a2e4b: setne bl
    rbx = t110;

    // 0x1418a2e4e: or bl, dil
    rbx = t110;

    // 0x1418a2e51: and bl, r10b
    rbx = t111;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t112;

    // 0x1418a2e58: or r8, r14
    r8 = v10024;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t113;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t114;

    // 0x1418a2e78: mov rsi, r15
    rsi = v9654;

    // 0x1418a2e9d: or r15, rsi
    r15 = v10096;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v7589;

    // 0x1418a2ea4: sub rax, r15
    rax = v10110;

    // 0x1418a2ea7: imul rax, r9
    rax = t115;

    // 0x1418a2eab: add rax, r15
    rax = v10120;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v7876;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v7602;

    // 0x1418a2ed9: add r15, r14
    r15 = v10147;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v8124;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v7027;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v8047;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7686;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v10202;

    // 0x1418a2f22: or rcx, rax
    rcx = v10209;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v8450;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v10223;

    // 0x1418a2f31: or rcx, rax
    rcx = v10216;

    // 0x1418a2f34: mov rax, r15
    rax = v10159;

    // 0x1418a2f37: imul rcx, r15
    rcx = v10159;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7859;

    // 0x1418a2f45: add rbx, r14
    rbx = v10256;

    // 0x1418a2f50: sub rax, rbx
    rax = v10278;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v9177;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v10294;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7628;

    // 0x1418a2f66: imul rsi, r10
    rsi = t116;

    // 0x1418a2f6a: add rsi, r14
    rsi = v10309;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v10313;

    // 0x1418a2f73: add rcx, rbx
    rcx = v10274;

    // 0x1418a2f76: sub rsi, rax
    rsi = v10329;

    // 0x1418a2f79: add rcx, rax
    rcx = v10303;

    // 0x1418a2f81: add rcx, rsi
    rcx = v10361;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t117;

    // 0x1418a2f96: imul rsi, r8
    rsi = t118;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t119;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v7615;

    // 0x1418a2fa8: sub rax, rdi
    rax = v10391;

    // 0x1418a2fab: imul rax, r9
    rax = t120;

    // 0x1418a2faf: add rax, rdi
    rax = v10401;

    // 0x1418a2fb7: mov r8d, r10d
    r8 = t121;

    // 0x1418a2fba: and r8d, ebx
    r8 = t122;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    rdi = t123;

    // 0x1418a2fc1: and edi, ebx
    rdi = t124;

    // 0x1418a2fc3: mov r9, r10
    r9 = v10307;

    // 0x1418a2fc6: mov r15, r10
    r15 = v10307;

    // 0x1418a2fc9: shr r9, 0x1a
    r9 = t125;

    // 0x1418a2fcd: mov r10d, r9d
    r10 = t126;

    // 0x1418a2fd0: and r10d, ebx
    r10 = t127;

    // 0x1418a2fd6: adc r9d, 0
    r9 = t128;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v7142;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v7168;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v7289;

    // 0x1418a2ff3: and ebx, r9d
    rbx = t129;

    // 0x1418a2ff6: shl r9, 0x1a
    r9 = t130;

    // 0x1418a2ffa: or rdi, r9
    rdi = t131;

    // 0x1418a2ffd: shr r15, 0x34
    r15 = t132;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v5554;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v9801;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v9929;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10124;

    // 0x1418a3042: adc r15w, 0
    r15 = t133;

    // 0x1418a3051: and rsi, rdi
    rsi = t134;

    // 0x1418a3054: movzx ecx, r15w
    rcx = t135;

    // 0x1418a3058: shl rcx, 0x34
    rcx = t136;

    // 0x1418a305c: or rsi, rcx
    rsi = t137;

    // 0x1418a3069: mov rdx, rcx
    rdx = v10661;

    // 0x1418a306c: sub rdx, rsi
    rdx = t138;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8165;

    // 0x1418a307a: add rdx, rsi
    rdx = v10654;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v7550;

    // 0x1418a3081: mov rsi, r8
    rsi = v10687;

    // 0x1418a3084: sub rsi, rdx
    rsi = t139;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t140;

    // 0x1418a3098: sub rdi, rdx
    rdi = t141;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10225;

    // 0x1418a309f: imul rdi, r9
    rdi = v10709;

    // 0x1418a30a3: add rdx, rdi
    rdx = t142;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t143;

    // 0x1418a30b3: add rdi, rsi
    rdi = t144;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v9177;

    // 0x1418a30ba: imul rdi, rax
    rdi = t145;

    // 0x1418a30be: add rdi, rdx
    rdi = t146;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t147;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v9702;

    // 0x1418a30cc: add rcx, rdi
    rcx = v10755;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v6914;

    // 0x1418a30e1: mov rdi, r8
    rdi = v10687;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v10802;

    // 0x1418a30f8: add rsi, rcx
    rsi = v10798;

    // 0x1418a3108: imul rcx, r9
    rcx = v10828;

    // 0x1418a3123: add rsi, rdx
    rsi = v10858;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7429;

    // 0x1418a3155: imul rsi, r9
    rsi = v10913;

    // 0x1418a317d: add rdx, rdi
    rdx = v10953;

    // 0x1418a319d: add rcx, rdx
    rcx = v10891;

    // 0x1418a31bf: add rdx, rcx
    rdx = v11023;

    // 0x1418a31c2: imul rdx, r9
    rdx = v11025;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v11047;

    // 0x1418a31eb: imul rdi, rax
    rdi = t148;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t149;

    // 0x1418a31fc: add r8, rcx
    r8 = t150;

    // 0x1418a3212: sub rcx, r8
    rcx = v11081;

    // 0x1418a3215: add rcx, r9
    rcx = t151;

    // 0x1418a321c: add r10, rbx
    r10 = v10796;

    // 0x1418a3225: add r10, rdi
    r10 = t152;

    // 0x1418a3228: add r10, r8
    r10 = v11153;

    // 0x1418a322b: add r10, rcx
    r10 = v11161;

    // 0x1418a3238: add rcx, r10
    rcx = t153;

    // 0x1418a323b: add rcx, r14
    rcx = t154;

    // 0x1418a323e: mov r12, r11
    r12 = v10530;

    // 0x1418a3248: pop rbp
    rbp = v6556;

    // 0x1403a06c4: mov rsp, r12
    rsp = v11195;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10545;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9982;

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
    r9 = v10580;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10365;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10383;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10405;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11229;

    // 0x14014ff7b: mov rax, rcx
    rax = v11223;

    // 0x14014ff88: mov r10, rsi
    r10 = v11357;

    // 0x14014ff8b: imul r10, r8
    r10 = t155;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11365;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t156;

    // 0x14014ff96: mov rcx, r10
    rcx = v11365;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t157;

    // 0x14014ff9d: shr rbx, cl
    rbx = t158;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11279;

    // 0x14014ffa3: xor rbx, r10
    rbx = t159;

    // 0x14014ffa6: imul rbx, r8
    rbx = t160;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t161;

    // 0x14014ffad: shl rax, 0x30
    rax = t162;

    // 0x14014ffb1: or rax, r9
    rax = t163;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t164;

    // 0x14014ffc9: neg rcx
    rcx = t165;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t166;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t167;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t168;

    // 0x14014fff8: imul rdx, rbx
    rdx = t169;

    // 0x140150003: sub r9, rdx
    r9 = t170;

    // 0x140150006: mov rdx, rax
    rdx = v11421;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v11484;

    // 0x140097d94: mov rax, rcx
    rax = v11461;

    // 0x140097da1: mov r10, rcx
    r10 = v11461;

    // 0x140097da4: imul r10, rdx
    r10 = t171;

    // 0x140097da8: mov rsi, r10
    rsi = v11542;

    // 0x140097dab: shr rsi, 0x20
    rsi = t172;

    // 0x140097daf: mov rcx, r10
    rcx = v11542;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t173;

    // 0x140097db6: shr rsi, cl
    rsi = t174;

    // 0x140097db9: xor rsi, r10
    rsi = t175;

    // 0x140097dbc: imul rsi, rdx
    rsi = t176;

    // 0x140097dc0: xor rsi, rax
    rsi = t177;

    // 0x140097dcd: imul rax, rsi
    rax = t178;

    // 0x140097ddb: xor rcx, rax
    rcx = t179;

    // 0x140097de8: imul rax, rsi
    rax = t180;

    // 0x140097df6: xor r11, rax
    r11 = t181;

    // 0x140097e03: imul rax, rsi
    rax = t182;

    // 0x140097e11: xor rsi, rax
    rsi = t183;

    // 0x140097e14: mov r10, rcx
    r10 = v11597;

    // 0x140097e1c: mov rax, r10
    rax = v11634;

    // 0x140097e1f: mul r9
    rax = t184;
    rdx = t185;

    // 0x140097e22: div r8
    rax = t186;
    rdx = t187;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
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
    *(uint8_t*)0x7fff001fee77 = t195;
    *(uint8_t*)0x7fff001fee76 = t196;
    *(uint8_t*)0x7fff001fee75 = t197;
    *(uint8_t*)0x7fff001fee74 = t198;
    *(uint8_t*)0x7fff001fee73 = t199;
    *(uint8_t*)0x7fff001fee72 = t200;
    *(uint8_t*)0x7fff001fee71 = t201;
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
    *(uint8_t*)0x7fff001fee97 = t202;
    *(uint8_t*)0x7fff001fee96 = t203;
    *(uint8_t*)0x7fff001fee95 = t204;
    *(uint8_t*)0x7fff001fee94 = t205;
    *(uint8_t*)0x7fff001fee93 = t206;
    *(uint8_t*)0x7fff001fee92 = t207;
    *(uint8_t*)0x7fff001fee91 = t208;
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
    *(uint8_t*)0x7fff001feecf = t209;
    *(uint8_t*)0x7fff001feece = t210;
    *(uint8_t*)0x7fff001feecd = t211;
    *(uint8_t*)0x7fff001feecc = t212;
    *(uint8_t*)0x7fff001feecb = t213;
    *(uint8_t*)0x7fff001feeca = t214;
    *(uint8_t*)0x7fff001feec9 = t215;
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
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001fef2f = t223;
    *(uint8_t*)0x7fff001fef2e = t224;
    *(uint8_t*)0x7fff001fef2d = t225;
    *(uint8_t*)0x7fff001fef2c = t226;
    *(uint8_t*)0x7fff001fef2b = t227;
    *(uint8_t*)0x7fff001fef2a = t228;
    *(uint8_t*)0x7fff001fef29 = t229;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t230;
    *(uint8_t*)0x7fff001fef3e = t231;
    *(uint8_t*)0x7fff001fef3d = t232;
    *(uint8_t*)0x7fff001fef3c = t233;
    *(uint8_t*)0x7fff001fef3b = t234;
    *(uint8_t*)0x7fff001fef3a = t235;
    *(uint8_t*)0x7fff001fef39 = t236;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t237;
    *(uint8_t*)0x7fff001fef46 = t238;
    *(uint8_t*)0x7fff001fef45 = t239;
    *(uint8_t*)0x7fff001fef44 = t240;
    *(uint8_t*)0x7fff001fef43 = t241;
    *(uint8_t*)0x7fff001fef42 = t242;
    *(uint8_t*)0x7fff001fef41 = t243;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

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
    *(uint8_t*)0x7fff001fef67 = t244;
    *(uint8_t*)0x7fff001fef66 = t245;
    *(uint8_t*)0x7fff001fef65 = t246;
    *(uint8_t*)0x7fff001fef64 = t247;
    *(uint8_t*)0x7fff001fef63 = t248;
    *(uint8_t*)0x7fff001fef62 = t249;
    *(uint8_t*)0x7fff001fef61 = t250;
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
    *(uint8_t*)0x7fff001fef97 = t251;
    *(uint8_t*)0x7fff001fef96 = t252;
    *(uint8_t*)0x7fff001fef95 = t253;
    *(uint8_t*)0x7fff001fef94 = t254;
    *(uint8_t*)0x7fff001fef93 = t255;
    *(uint8_t*)0x7fff001fef92 = t256;
    *(uint8_t*)0x7fff001fef91 = t257;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t258;
    *(uint8_t*)0x7fff001fef9e = t259;
    *(uint8_t*)0x7fff001fef9d = t260;
    *(uint8_t*)0x7fff001fef9c = t261;
    *(uint8_t*)0x7fff001fef9b = t262;
    *(uint8_t*)0x7fff001fef9a = t263;
    *(uint8_t*)0x7fff001fef99 = t264;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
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

    // 0x1404238f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411f6ee6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411f6ef4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1411f6f06: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1411f6f18: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1411f6f2d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140d48a93: push rbp
    *(uint8_t*)0x7fff001fee37 = t244;
    *(uint8_t*)0x7fff001fee36 = t245;
    *(uint8_t*)0x7fff001fee35 = t246;
    *(uint8_t*)0x7fff001fee34 = t247;
    *(uint8_t*)0x7fff001fee33 = t248;
    *(uint8_t*)0x7fff001fee32 = t249;
    *(uint8_t*)0x7fff001fee31 = t250;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d48b23: mov qword ptr [rsp + 0x88], r10
    *(uint8_t*)0x7fff001fee2d = 0xd3;
    *(uint8_t*)0x7fff001fee2c = 0xb2;
    *(uint8_t*)0x7fff001fee2b = 0x9e;
    *(uint8_t*)0x7fff001fee2a = 0x48;
    *(uint8_t*)0x7fff001fee29 = 0xa1;
    *(uint64_t*)0x7fff001fee28 = v2966;

    // 0x140d48bfa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x48b3d27b95ff6b0b;

    // 0x140d48c07: mov qword ptr [rsp + 0x70], rcx
    *(uint64_t*)0x7fff001fee10 = v3230;

    // 0x140d48ccf: mov qword ptr [rsp + 0x80], r11
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x140d48d13: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfd61a26339e92dbd;

    // 0x140d48d49: mov qword ptr [rsp + 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3607;

    // 0x140d48d58: mov qword ptr [rsp + 0x78], r11
    *(uint64_t*)0x7fff001fee18 = v3636;

    // 0x140d48d80: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8bfbb41767f3813a;

    // 0x140d48da8: mov qword ptr [rsp + 0x20], r15
    *(uint64_t*)0x7fff001fedc0 = v2861;

    // 0x140d48e4f: mov qword ptr [rsp + 0x10], rsi
    *(uint64_t*)0x7fff001fedb0 = v3934;

    // 0x140d48e5a: mov qword ptr [rsp + 0x40], r9
    *(uint64_t*)0x7fff001fede0 = v3954;

    // 0x140d48e73: mov qword ptr [rsp + 8], rsi
    *(uint64_t*)0x7fff001feda8 = v3982;

    // 0x140d48ebd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeae481699149ac2a;

    // 0x140d48ed0: mov qword ptr [rsp + 0x28], rdx
    *(uint64_t*)0x7fff001fedc8 = v4093;

    // 0x140d48f07: mov qword ptr [rsp + 0x60], rbx
    *(uint64_t*)0x7fff001fee00 = v4168;

    // 0x140d48f18: mov qword ptr [rsp + 0x58], r12
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x140d48ff8: mov qword ptr [rsp + 0x38], r9
    *(uint64_t*)0x7fff001fedd8 = v4233;

    // 0x140d49031: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa63e20814b7cb37a;

    // 0x140d49068: mov qword ptr [rsp + 0x50], r8
    *(uint64_t*)0x7fff001fedf0 = v4588;

    // 0x140d49077: mov qword ptr [rsp + 0x68], r9
    *(uint64_t*)0x7fff001fee08 = v4617;

    // 0x140d490ad: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x52d46cded546ff73;

    // 0x140d490c1: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x52d46cded546ff74;

    // 0x140d490cc: mov qword ptr [rsp + 0x18], rax
    *(uint64_t*)0x7fff001fedb8 = v4712;

    // 0x140d491a1: mov qword ptr [rsp + 0x10], rdx
    *(uint64_t*)0x7fff001fedb0 = v4967;

    // 0x140d491f2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x60aa36b4c3fb74e1;

    // 0x140d4925b: mov qword ptr [rsp + 0x30], rax
    *(uint64_t*)0x7fff001fedd0 = v5211;

    // 0x140d49285: mov qword ptr [rsp + 0x18], rax
    *(uint64_t*)0x7fff001fedb8 = v5270;

    // 0x140d492c7: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001feda8 = v5338;

    // 0x140d492d3: mov qword ptr [rax], rdx
    *(uint64_t*)0x7fff001fee40 = v5278;

    // 0x140d492de: mov qword ptr [rax + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v5364;

    // 0x140d49367: mov qword ptr [rax + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v5546;

    // 0x140d4938d: mov qword ptr [rax + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
    *(uint64_t*)0x7fff001fef60 = v5583;

    // 0x140d493ae: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x3bc136bb;

    // 0x140d493c8: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2738a668;

    // 0x140d494b4: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t279;
    *(uint8_t*)0x7fff001fefde = t280;
    *(uint8_t*)0x7fff001fefdd = t281;
    *(uint8_t*)0x7fff001fefdc = t282;
    *(uint8_t*)0x7fff001fefdb = t283;
    *(uint8_t*)0x7fff001fefda = t284;
    *(uint8_t*)0x7fff001fefd9 = t285;
    *(uint64_t*)0x7fff001fefd8 = v5940;

    // 0x140d49543: mov qword ptr [r12 + 0x1a0], r10
    *(uint64_t*)0x7fff001fefe0 = v6113;

    // 0x140d495dc: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v6294;

    // 0x140d495f8: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v6327;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v6556;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t293;
    *(uint8_t*)0x7fff001fece6 = t294;
    *(uint8_t*)0x7fff001fece5 = t295;
    *(uint8_t*)0x7fff001fece4 = t296;
    *(uint8_t*)0x7fff001fece3 = t297;
    *(uint8_t*)0x7fff001fece2 = t298;
    *(uint8_t*)0x7fff001fece1 = t299;
    *(uint64_t*)0x7fff001fece0 = v6585;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t300;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t301;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t302;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6730;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t303;
    *(uint8_t*)0x7fff001fecee = t304;
    *(uint8_t*)0x7fff001feced = t305;
    *(uint8_t*)0x7fff001fecec = t306;
    *(uint8_t*)0x7fff001feceb = t307;
    *(uint8_t*)0x7fff001fecea = t308;
    *(uint8_t*)0x7fff001fece9 = t309;
    *(uint64_t*)0x7fff001fece8 = v6764;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t310;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t311;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6844;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t312;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t313;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v6958;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v6914;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v7027;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7056;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0xe6;
    *(uint8_t*)0x7fff001fed2d = 0x4b;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc2;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x70;
    *(uint64_t*)0x7fff001fed28 = v7071;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v7086;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x1f001ff000;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v7142;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7168;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v6598;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v5554;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v7289;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v7429;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7449;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7491;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x76;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0x55;
    *(uint8_t*)0x7fff001fedbb = 0x94;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v7550;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t314;
    *(uint8_t*)0x7fff001fede6 = t315;
    *(uint8_t*)0x7fff001fede5 = t316;
    *(uint8_t*)0x7fff001fede4 = t317;
    *(uint8_t*)0x7fff001fede3 = t318;
    *(uint8_t*)0x7fff001fede2 = t319;
    *(uint8_t*)0x7fff001fede1 = t320;
    *(uint64_t*)0x7fff001fede0 = v7563;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t321;
    *(uint8_t*)0x7fff001fedd6 = t322;
    *(uint8_t*)0x7fff001fedd5 = t323;
    *(uint8_t*)0x7fff001fedd4 = t324;
    *(uint8_t*)0x7fff001fedd3 = t325;
    *(uint8_t*)0x7fff001fedd2 = t326;
    *(uint8_t*)0x7fff001fedd1 = t327;
    *(uint64_t*)0x7fff001fedd0 = v7576;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t328;
    *(uint8_t*)0x7fff001fedde = t329;
    *(uint8_t*)0x7fff001feddd = t330;
    *(uint8_t*)0x7fff001feddc = t331;
    *(uint8_t*)0x7fff001feddb = t332;
    *(uint8_t*)0x7fff001fedda = t333;
    *(uint8_t*)0x7fff001fedd9 = t334;
    *(uint64_t*)0x7fff001fedd8 = v7589;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7602;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t335;
    *(uint8_t*)0x7fff001fed36 = t336;
    *(uint8_t*)0x7fff001fed35 = t337;
    *(uint8_t*)0x7fff001fed34 = t338;
    *(uint8_t*)0x7fff001fed33 = t339;
    *(uint8_t*)0x7fff001fed32 = t340;
    *(uint8_t*)0x7fff001fed31 = t341;
    *(uint64_t*)0x7fff001fed30 = v7615;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t342;
    *(uint8_t*)0x7fff001fed3e = t343;
    *(uint8_t*)0x7fff001fed3d = t344;
    *(uint8_t*)0x7fff001fed3c = t345;
    *(uint8_t*)0x7fff001fed3b = t346;
    *(uint8_t*)0x7fff001fed3a = t347;
    *(uint8_t*)0x7fff001fed39 = t348;
    *(uint64_t*)0x7fff001fed38 = v7628;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7686;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7782;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7859;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v7993;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8047;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v8124;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8165;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v7859;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8450;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8626;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v8655;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t349;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t350;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t351;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8976;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8989;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t352;
    *(uint8_t*)0x7fff001fed9e = t353;
    *(uint8_t*)0x7fff001fed9d = t354;
    *(uint8_t*)0x7fff001fed9c = t355;
    *(uint8_t*)0x7fff001fed9b = t356;
    *(uint8_t*)0x7fff001fed9a = t357;
    *(uint8_t*)0x7fff001fed99 = t358;
    *(uint64_t*)0x7fff001fed98 = v9006;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t359;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t360;
    *(uint8_t*)0x7fff001feda6 = t361;
    *(uint8_t*)0x7fff001feda5 = t362;
    *(uint8_t*)0x7fff001feda4 = t363;
    *(uint8_t*)0x7fff001feda3 = t364;
    *(uint8_t*)0x7fff001feda2 = t365;
    *(uint8_t*)0x7fff001feda1 = t366;
    *(uint64_t*)0x7fff001feda0 = v9105;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t367;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t370;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t371;
    *(uint8_t*)0x7fff001fee1e = t372;
    *(uint8_t*)0x7fff001fee1d = t373;
    *(uint8_t*)0x7fff001fee1c = t374;
    *(uint8_t*)0x7fff001fee1b = t375;
    *(uint8_t*)0x7fff001fee1a = t376;
    *(uint8_t*)0x7fff001fee19 = t377;
    *(uint64_t*)0x7fff001fee18 = v9177;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t378;
    *(uint8_t*)0x7fff001fed96 = t379;
    *(uint8_t*)0x7fff001fed95 = t380;
    *(uint8_t*)0x7fff001fed94 = t381;
    *(uint8_t*)0x7fff001fed93 = t382;
    *(uint8_t*)0x7fff001fed92 = t383;
    *(uint8_t*)0x7fff001fed91 = t384;
    *(uint64_t*)0x7fff001fed90 = v9208;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v8974;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t385;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9529;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v7876;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t386;
    *(uint8_t*)0x7fff001fee0e = t387;
    *(uint8_t*)0x7fff001fee0d = t388;
    *(uint8_t*)0x7fff001fee0c = t389;
    *(uint8_t*)0x7fff001fee0b = t390;
    *(uint8_t*)0x7fff001fee0a = t391;
    *(uint8_t*)0x7fff001fee09 = t392;
    *(uint64_t*)0x7fff001fee08 = v9801;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9702;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t393;
    *(uint8_t*)0x7fff001fede6 = t394;
    *(uint8_t*)0x7fff001fede5 = t395;
    *(uint8_t*)0x7fff001fede4 = t396;
    *(uint8_t*)0x7fff001fede3 = t397;
    *(uint8_t*)0x7fff001fede2 = t398;
    *(uint8_t*)0x7fff001fede1 = t399;
    *(uint64_t*)0x7fff001fede0 = v9929;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t402;
    *(uint8_t*)0x7fff001fedde = t403;
    *(uint8_t*)0x7fff001feddd = t404;
    *(uint8_t*)0x7fff001feddc = t405;
    *(uint8_t*)0x7fff001feddb = t406;
    *(uint8_t*)0x7fff001fedda = t407;
    *(uint8_t*)0x7fff001fedd9 = t408;
    *(uint64_t*)0x7fff001fedd8 = v10124;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10225;

    // 0x1418a2fb7: mov r8d, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x1418a2fba: and r8d, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    *(bytes<0>*)<sym> = t411;

    // 0x1418a2fc1: and edi, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x1418a2fcd: mov r10d, r9d
    *(bytes<0>*)<sym> = t413;

    // 0x1418a2fd0: and r10d, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = t415;

    // 0x1418a2fd6: adc r9d, 0
    *(bytes<0>*)<sym> = t416;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10480;

    // 0x1418a2ff3: and ebx, r9d
    *(bytes<0>*)<sym> = t417;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = t418;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t419;
    *(uint8_t*)0x7fff001fee46 = t420;
    *(uint8_t*)0x7fff001fee45 = t421;
    *(uint8_t*)0x7fff001fee44 = t422;
    *(uint8_t*)0x7fff001fee43 = t423;
    *(uint8_t*)0x7fff001fee42 = t424;
    *(uint8_t*)0x7fff001fee41 = t425;
    *(uint64_t*)0x7fff001fee40 = v10532;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t426;
    *(uint8_t*)0x7fff001fee4e = t427;
    *(uint8_t*)0x7fff001fee4d = t428;
    *(uint8_t*)0x7fff001fee4c = t429;
    *(uint8_t*)0x7fff001fee4b = t430;
    *(uint8_t*)0x7fff001fee4a = t431;
    *(uint8_t*)0x7fff001fee49 = t432;
    *(uint64_t*)0x7fff001fee48 = v10545;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t433;
    *(uint8_t*)0x7fff001fee76 = t434;
    *(uint8_t*)0x7fff001fee75 = t435;
    *(uint8_t*)0x7fff001fee74 = t436;
    *(uint8_t*)0x7fff001fee73 = t437;
    *(uint8_t*)0x7fff001fee72 = t438;
    *(uint8_t*)0x7fff001fee71 = t439;
    *(uint64_t*)0x7fff001fee70 = v9982;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t440;
    *(uint8_t*)0x7fff001feeee = t441;
    *(uint8_t*)0x7fff001feeed = t442;
    *(uint8_t*)0x7fff001feeec = t443;
    *(uint8_t*)0x7fff001feeeb = t444;
    *(uint8_t*)0x7fff001feeea = t445;
    *(uint8_t*)0x7fff001feee9 = t446;
    *(uint64_t*)0x7fff001feee8 = v10043;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t447;
    *(uint8_t*)0x7fff001fef2e = t448;
    *(uint8_t*)0x7fff001fef2d = t449;
    *(uint8_t*)0x7fff001fef2c = t450;
    *(uint8_t*)0x7fff001fef2b = t451;
    *(uint8_t*)0x7fff001fef2a = t452;
    *(uint8_t*)0x7fff001fef29 = t453;
    *(uint64_t*)0x7fff001fef28 = v10580;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10365;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
    *(uint64_t*)0x7fff001fef60 = v10383;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t461;
    *(uint8_t*)0x7fff001fefb6 = t462;
    *(uint8_t*)0x7fff001fefb5 = t463;
    *(uint8_t*)0x7fff001fefb4 = t464;
    *(uint8_t*)0x7fff001fefb3 = t465;
    *(uint8_t*)0x7fff001fefb2 = t466;
    *(uint8_t*)0x7fff001fefb1 = t467;
    *(uint64_t*)0x7fff001fefb0 = v10405;

    // 0x1418a3054: movzx ecx, r15w
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t470;
    *(uint8_t*)0x7fff001fefde = t471;
    *(uint8_t*)0x7fff001fefdd = t472;
    *(uint8_t*)0x7fff001fefdc = t473;
    *(uint8_t*)0x7fff001fefdb = t474;
    *(uint8_t*)0x7fff001fefda = t475;
    *(uint8_t*)0x7fff001fefd9 = t476;
    *(uint64_t*)0x7fff001fefd8 = v10777;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v10870;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10965;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v10998;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t477;
    *(uint8_t*)0x7fff001feff6 = t478;
    *(uint8_t*)0x7fff001feff5 = t479;
    *(uint8_t*)0x7fff001feff4 = t480;
    *(uint8_t*)0x7fff001feff3 = t481;
    *(uint8_t*)0x7fff001feff2 = t482;
    *(uint8_t*)0x7fff001feff1 = t483;
    *(uint64_t*)0x7fff001feff0 = v11235;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t484;
    *(uint8_t*)0x7fff001fefee = t485;
    *(uint8_t*)0x7fff001fefed = t486;
    *(uint8_t*)0x7fff001fefec = t487;
    *(uint8_t*)0x7fff001fefeb = t488;
    *(uint8_t*)0x7fff001fefea = t489;
    *(uint8_t*)0x7fff001fefe9 = t490;
    *(uint64_t*)0x7fff001fefe8 = v11243;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t491;
    *(uint8_t*)0x7fff001fefe6 = t492;
    *(uint8_t*)0x7fff001fefe5 = t493;
    *(uint8_t*)0x7fff001fefe4 = t494;
    *(uint8_t*)0x7fff001fefe3 = t495;
    *(uint8_t*)0x7fff001fefe2 = t496;
    *(uint8_t*)0x7fff001fefe1 = t497;
    *(uint64_t*)0x7fff001fefe0 = v11275;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t498;
    *(uint8_t*)0x7fff001fefde = t499;
    *(uint8_t*)0x7fff001fefdd = t500;
    *(uint8_t*)0x7fff001fefdc = t501;
    *(uint8_t*)0x7fff001fefdb = t502;
    *(uint8_t*)0x7fff001fefda = t503;
    *(uint8_t*)0x7fff001fefd9 = t504;
    *(uint64_t*)0x7fff001fefd8 = v11273;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t505;
    *(uint8_t*)0x7fff001fefa6 = t506;
    *(uint8_t*)0x7fff001fefa5 = t507;
    *(uint8_t*)0x7fff001fefa4 = t508;
    *(uint8_t*)0x7fff001fefa3 = t509;
    *(uint8_t*)0x7fff001fefa2 = t510;
    *(uint8_t*)0x7fff001fefa1 = t511;
    *(uint64_t*)0x7fff001fefa0 = v11357;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t512;
    *(uint8_t*)0x7fff001fef9e = t513;
    *(uint8_t*)0x7fff001fef9d = t514;
    *(uint8_t*)0x7fff001fef9c = t515;
    *(uint8_t*)0x7fff001fef9b = t516;
    *(uint8_t*)0x7fff001fef9a = t517;
    *(uint8_t*)0x7fff001fef99 = t518;
    *(uint64_t*)0x7fff001fef98 = v11394;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t519;
    *(uint8_t*)0x7fff001fef96 = t520;
    *(uint8_t*)0x7fff001fef95 = t521;
    *(uint8_t*)0x7fff001fef94 = t522;
    *(uint8_t*)0x7fff001fef93 = t523;
    *(uint8_t*)0x7fff001fef92 = t524;
    *(uint8_t*)0x7fff001fef91 = t525;
    *(uint64_t*)0x7fff001fef90 = v11407;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t526;
```
