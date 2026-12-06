# Devirtualized pseudocode — chain driver_1404703df

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404703df` |
| seed | `0x8a829fb802e837cf` |
| insns_emulated | `4000` |
| expected_insns | `2205` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25352` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2091 |
| raw mem_writes | 5139 |
| stmts after lifting | 3918 |
| constant-only writes before fold | 2167 |
| constant-only writes after fold  | 2167 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 1575 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.34 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25354
```

## CSE common sub-expressions

```
    t1 = (v3964 >> 0x29)
    t2 = (v3962 + 0x20)
    t3 = (v3973 & v3981)
    t4 = zext<?>(v3998)
    t5 = (v3999 << 0x29)
    t6 = (v4020 | v3983)
    t7 = (v4034 - v3955)
    t8 = (v4044 + v3955)
    t9 = (v4050 - v4044)
   t10 = (v4287 - v4027)
   t11 = (v4452 - v4027)
   t12 = (v5303 ^ v5299)
   t13 = (v5305 * v5299)
   t14 = (v5316 >> 0x3c)
   t15 = (v5325 >> 0x20)
   t16 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
   t17 = (v5334 ^ v5312)
   t18 = (v5349 * v5299)
   t19 = (v5362 ^ v5360)
   t20 = (v5364 * v5360)
   t21 = (v5375 >> 0x3c)
   t22 = (v5384 >> 0x20)
   t23 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
   t24 = (v5393 ^ v5371)
   t25 = (v5400 * v5360)
   t26 = (v5356 ^ v5407)
   t27 = (v5418 + v5411)
   t28 = (v5430 ^ v5428)
   t29 = (v5432 * v5428)
   t30 = (v5443 >> 0x3c)
   t31 = (v5452 >> 0x20)
   t32 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t33 = (v5461 ^ v5439)
   t34 = (v5468 * v5428)
   t35 = (v5475 ^ v5407)
   t36 = (v5488 ^ v5486)
   t37 = (v5490 * v5486)
   t38 = (v5501 >> 0x3c)
   t39 = (v5510 >> 0x20)
   t40 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
   t41 = (v5526 ^ v5479)
   t42 = (v5519 ^ v5497)
   t43 = (v5535 * v5486)
   t44 = (v5542 ^ v5407)
   t45 = (v5553 ^ v5546)
   t46 = (v5555 | v5528)
   t47 = concat(0x0, ((v5574 == 1) ? 0x1 : 0x0))
   t48 = (v5580 ^ v5578)
   t49 = (v5582 * v5578)
   t50 = (v5593 >> 0x3c)
   t51 = (v5602 >> 0x20)
   t52 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
   t53 = (v5611 ^ v5589)
   t54 = (v5633 * v5578)
   t55 = (v5640 ^ v5407)
   t56 = concat(0x0, ((v5666 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v5710)
   t58 = (v5711 * v5420)
   t59 = (v5782 - v5718)
   t60 = (v5784 + 0xdeaf1)
   t61 = (v5817 + v5718)
   t62 = (v5718 + v5813)
   t63 = (v5846 - v5838)
   t64 = (v5856 + v5848)
   t65 = (v6076 - v6068)
   t66 = (v6282 - v6068)
   t67 = (v6284 - v6099)
   t68 = (v6300 + v6292)
   t69 = (v6314 ^ v6310)
   t70 = (v6316 * v6310)
   t71 = (v6327 >> 0x3c)
   t72 = (v6336 >> 0x20)
   t73 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
   t74 = (v6356 + v6068)
   t75 = (v6377 - v6369)
   t76 = (v6345 ^ v6323)
   t77 = (v6387 * v6310)
   t78 = (v6400 ^ v6398)
   t79 = (v6404 * v6398)
   t80 = (v6415 >> 0x3c)
   t81 = (v6424 >> 0x20)
   t82 = (v6426 >> (zext<64>(extract<7:0>(v6417)) & 0x3f))
   t83 = (v6433 ^ v6411)
   t84 = (v6440 * v6398)
   t85 = (v6447 ^ v6394)
   t86 = (v6458 ^ v6451)
   t87 = (v6469 ^ v6467)
   t88 = (v6471 * v6467)
   t89 = (v6482 >> 0x3c)
   t90 = (v6491 >> 0x20)
   t91 = (v6493 >> (zext<64>(extract<7:0>(v6484)) & 0x3f))
   t92 = (v6500 ^ v6478)
   t93 = (v6507 * v6467)
   t94 = (v6514 ^ v6394)
   t95 = (v6525 ^ v6518)
   t96 = (v6527 | v6460)
   t97 = concat(0x0, ((v6567 == 1) ? 0x1 : 0x0))
   t98 = (v6580 ^ v6578)
   t99 = (v6582 * v6578)
  t100 = (v6593 >> 0x3c)
  t101 = (v6602 >> 0x20)
  t102 = (v6604 >> (zext<64>(extract<7:0>(v6595)) & 0x3f))
  t103 = (v6611 ^ v6589)
  t104 = (v6618 * v6578)
  t105 = (v6625 ^ v6394)
  t106 = concat(0x0, ((v6651 == 1) ? 0x1 : 0x0))
  t107 = (v6402 ^ v6657)
  t108 = (v6659 * v6657)
  t109 = (v6670 >> 0x3c)
  t110 = (v6679 >> 0x20)
  t111 = (v6681 >> (zext<64>(extract<7:0>(v6672)) & 0x3f))
  t112 = (v6688 ^ v6666)
  t113 = (v6715 * v6657)
  t114 = (v6722 ^ v6394)
  t115 = (v6744 - v6068)
  t116 = (v6746 - v6099)
  t117 = (v6778 + v6770)
  t118 = (v5813 + v5819)
  t119 = (v6796 + v6356)
  t120 = (v6812 + v6824)
  t121 = (v6886 * v6888)
  t122 = (v6896 * v6894)
  t123 = (v7254 + v6900)
  t124 = (v7261 + v7247)
  t125 = (v7283 * v6898)
  t126 = (v7285 - v7279)
  t127 = (v7311 * v6898)
  t128 = (v6890 + v7303)
  t129 = (v7318 - v7303)
  t130 = (v6900 - v7303)
  t131 = (v7357 + v7338)
  t132 = (v7322 + v7397)
  t133 = (v7365 - v7397)
  t134 = (v7417 + v7409)
  t135 = (v7601 - v7524)
  t136 = (v7611 + v7524)
  t137 = (v7634 * v7636)
  t138 = (v7636 - v7642)
  t139 = (v7638 - v7642)
  t140 = (v7680 + v7688)
  t141 = (v7672 - v7688)
  t142 = (v8331 - v8305)
  t143 = (v8333 - v8327)
  t144 = (v8356 + v8327)
  t145 = (v8360 + v8305)
  t146 = (v8420 - v8396)
  t147 = (v8422 - v8416)
  t148 = (v8438 + v8416)
  t149 = (v8442 + v8396)
  t150 = (v8469 & v8471)
  t151 = (v8473 + v8473)
  t152 = (v8488 + v8471)
  t153 = (v8490 - v8480)
  t154 = (v8508 & v8510)
  t155 = (v8498 & v8510)
  t156 = (v8526 >> 0x29)
  t157 = (v8535 >> 0x28)
  t158 = zext<?>(v8544)
  t159 = zext<?>(v8560)
  t160 = (v8500 & v8510)
  t161 = zext<?>(v8584)
  t162 = zext<?>(v8593)
  t163 = (v8594 << 0x29)
  t164 = (v8569 - v8471)
  t165 = (v8609 + v8602)
  t166 = (v8471 + v8625)
  t167 = (v8639 - v8629)
  t168 = -(v8653)
  t169 = (v8675 - v8629)
  t170 = (v8690 + v8669)
  t171 = (v8692 - v8669)
  t172 = (v8716 + v8708)
  t173 = (v8793 + v6726)
  t174 = (v8811 - v8821)
  t175 = (v8873 + v8865)
  t176 = (v8980 + v5819)
  t177 = (v9183 + v6834)
  t178 = (v10615 ^ v10613)
  t179 = (v10619 * v10613)
  t180 = (v10630 >> 0x3c)
  t181 = (v10639 >> 0x20)
  t182 = (v10641 >> (zext<64>(extract<7:0>(v10632)) & 0x3f))
  t183 = (v10657 ^ v10655)
  t184 = (v10659 * v10655)
  t185 = (v10670 >> 0x3c)
  t186 = (v10679 >> 0x20)
  t187 = (v10681 >> (zext<64>(extract<7:0>(v10672)) & 0x3f))
  t188 = (v10648 ^ v10626)
  t189 = (v10695 * v10613)
  t190 = (v10688 ^ v10666)
  t191 = (v10706 * v10655)
  t192 = (v10719 ^ v10717)
  t193 = (v10721 * v10717)
  t194 = (v10732 >> 0x3c)
  t195 = (v10741 >> 0x20)
  t196 = (v10743 >> (zext<64>(extract<7:0>(v10734)) & 0x3f))
  t197 = (v10750 ^ v10728)
  t198 = (v10757 * v10717)
  t199 = (v10764 ^ v10702)
  t200 = (v10777 ^ v10775)
  t201 = (v10790 * v10775)
  t202 = (v10801 >> 0x3c)
  t203 = (v10810 >> 0x20)
  t204 = (v10812 >> (zext<64>(extract<7:0>(v10803)) & 0x3f))
  t205 = (v10826 ^ v10768)
  t206 = (v10819 ^ v10797)
  t207 = (v10835 * v10775)
  t208 = (v10842 ^ v10702)
  t209 = (v10853 ^ v10846)
  t210 = (v10713 ^ v10702)
  t211 = (v10880 + v10862)
  t212 = (v10855 | v10828)
  t213 = concat(0x0, ((v10902 == 1) ? 0x1 : 0x0))
  t214 = (v10908 ^ v10906)
  t215 = (v10910 * v10906)
  t216 = (v10921 >> 0x3c)
  t217 = (v10930 >> 0x20)
  t218 = (v10932 >> (zext<64>(extract<7:0>(v10923)) & 0x3f))
  t219 = (v10939 ^ v10917)
  t220 = (v10946 * v10906)
  t221 = (v10953 ^ v10702)
  t222 = concat(0x0, ((v10972 == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v10978)
  t224 = (v10882 * v10986)
  t225 = (v11229 - v11214)
  t226 = concat(extract<63:8>(v10986), 0x0)
  t227 = (v11252 + v11214)
  t228 = (v11453 - v11445)
  t229 = (v11463 + v11455)
  t230 = (v11477 ^ v11475)
  t231 = (v11479 * v11475)
  t232 = (v11490 >> 0x3c)
  t233 = (v11499 >> 0x20)
  t234 = (v11501 >> (zext<64>(extract<7:0>(v11492)) & 0x3f))
  t235 = (v11508 ^ v11486)
  t236 = (v11529 * v11475)
  t237 = (v11542 ^ v11540)
  t238 = (v11544 * v11540)
  t239 = (v11555 >> 0x3c)
  t240 = (v11564 >> 0x20)
  t241 = (v11566 >> (zext<64>(extract<7:0>(v11557)) & 0x3f))
  t242 = (v11573 ^ v11551)
  t243 = (v11580 * v11540)
  t244 = (v11587 ^ v11536)
  t245 = (v11600 ^ v11598)
  t246 = (v11602 * v11598)
  t247 = (v11613 >> 0x3c)
  t248 = (v11622 >> 0x20)
  t249 = (v11624 >> (zext<64>(extract<7:0>(v11615)) & 0x3f))
  t250 = (v11638 ^ v11591)
  t251 = (v11631 ^ v11609)
  t252 = (v11647 * v11598)
  t253 = (v11654 ^ v11536)
  t254 = (v11665 ^ v11658)
  t255 = (v11698 - v11527)
  t256 = (v11667 | v11640)
  t257 = concat(extract<63:8>(v11727), ((v11732 == 1) ? 0x1 : 0x0))
  t258 = (v11749 ^ v11736)
  t259 = (v11751 * v11736)
  t260 = (v11762 >> 0x3c)
  t261 = (v11771 >> 0x20)
  t262 = (v11773 >> (zext<64>(extract<7:0>(v11764)) & 0x3f))
  t263 = concat(extract<63:8>(v11727), 0x0)
  t264 = (v11780 ^ v11758)
  t265 = (v11794 * v11736)
  t266 = (v11801 ^ v11536)
  t267 = concat(0x0, ((v11827 == 1) ? 0x1 : 0x0))
  t268 = (v11833 ^ v11831)
  t269 = (v11835 * v11831)
  t270 = (v11846 >> 0x3c)
  t271 = (v11855 >> 0x20)
  t272 = (v11857 >> (zext<64>(extract<7:0>(v11848)) & 0x3f))
  t273 = (v11864 ^ v11842)
  t274 = (v11891 * v11831)
  t275 = (v11898 ^ v11536)
  t276 = (v11920 - v11527)
  t277 = (v12006 + v11943)
  t278 = (v12199 - v12191)
  t279 = (v12508 - v11527)
  t280 = (v12542 + v12534)
  t281 = (v12191 + v12235)
  t282 = (v12568 + v12560)
  t283 = (v12637 * v10979)
  t284 = -(v12643)
  t285 = (v12639 + v12687)
  t286 = (v12629 - v12691)
  t287 = (v12715 - v12643)
  t288 = (v12717 - v12687)
  t289 = (v12643 + v12687)
  t290 = (v12793 - v12687)
  t291 = (v12914 * v12912)
  t292 = (v12916 + v12906)
  t293 = (v12928 - v12906)
  t294 = (v12908 * v12938)
  t295 = (v12930 + v12940)
  t296 = concat(extract<63:8>(v13064), 0x1)
  t297 = concat(extract<63:8>(v13064), 0x0)
  t298 = (v13146 * v12906)
  t299 = (v13170 - v13161)
  t300 = (v13191 & v13180)
  t301 = (v13200 >> 0x26)
  t302 = zext<?>(v13220)
  t303 = zext<?>(v13236)
  t304 = (v13180 & v13172)
  t305 = zext<?>(v13260)
  t306 = (v13261 << 0x26)
  t307 = (v13269 | v13245)
  t308 = (v13294 & v13283)
  t309 = (v13312 >> 0x23)
  t310 = zext<?>(v13323)
  t311 = zext<?>(v13339)
  t312 = (v13283 & v13172)
  t313 = zext<?>(v13363)
  t314 = (v13364 << 0x23)
  t315 = (v13383 | v13348)
  t316 = (v13390 - v13276)
  t317 = (v13407 + v13276)
  t318 = (v13419 - v13411)
  t319 = (v13437 & v13433)
  t320 = (v13168 & v13433)
  t321 = (v13435 >> 0x25)
  t322 = zext<?>(v13469)
  t323 = zext<?>(v13485)
  t324 = (v13172 & v13433)
  t325 = zext<?>(v13509)
  t326 = (v13510 << 0x25)
  t327 = (v13529 | v13494)
  t328 = (v13543 - v13411)
  t329 = (v13592 + v12235)
  t330 = (v13594 + v11427)
  t331 = (v13634 * v13636)
  t332 = (v13642 + v13638)
  t333 = (v13638 - v13652)
  t334 = (v13658 + v13666)
  t335 = (v13536 - v13780)
  t336 = zext<?>(v13891)
  t337 = concat(extract<63:8>(v13892), 0xa4)
  t338 = concat(extract<63:8>(v13892), 0xa5)
  t339 = zext<?>(v13921)
  t340 = zext<?>(v13941)
  t341 = (v13951 * v13933)
  t342 = (v13981 + v13983)
  t343 = (v14003 + v14001)
  t344 = (v14068 - v14066)
  t345 = (v14078 + v14070)
  t346 = (v14066 + v13983)
  t347 = (v14098 + v14096)
  t348 = (v14139 + v14131)
  t349 = (v13666 + v14153)
  t350 = (v14181 + v14173)
  t351 = (v13899 * v14195)
  t352 = (v14201 + v14195)
  t353 = (v14197 + v9344)
  t354 = (v14221 + v13652)
  t355 = (v14277 + v14269)
  t356 = (v14279 + v12582)
  t357 = (v14463 * v14461)
  t358 = (v14469 >> 0x20)
  t359 = (v14478 >> 0x3c)
  t360 = (v14471 >> (zext<64>(extract<7:0>(v14480)) & 0x3f))
  t361 = (v14487 ^ v14465)
  t362 = (v14496 * v14461)
  t363 = (v14503 ^ v14457)
  t364 = (v14459 << 0x30)
  t365 = (v14514 | v14353)
  t366 = (v14528 * v14507)
  t367 = -(v14530)
  t368 = (v14546 * v14507)
  t369 = (v14552 ^ v14457)
  t370 = (v14554 ^ v14548)
  t371 = (v14568 * v14507)
  t372 = (v14574 - v14570)
  t373 = extract<63:56>(v2048)
  t374 = extract<55:48>(v2048)
  t375 = extract<47:40>(v2048)
  t376 = extract<39:32>(v2048)
  t377 = extract<31:24>(v2048)
  t378 = extract<23:16>(v2048)
  t379 = extract<15:8>(v2048)
  t380 = extract<63:56>(v2050)
  t381 = extract<55:48>(v2050)
  t382 = extract<47:40>(v2050)
  t383 = extract<39:32>(v2050)
  t384 = extract<31:24>(v2050)
  t385 = extract<23:16>(v2050)
  t386 = extract<15:8>(v2050)
  t387 = extract<63:56>(v2054)
  t388 = extract<55:48>(v2054)
  t389 = extract<47:40>(v2054)
  t390 = extract<39:32>(v2054)
  t391 = extract<31:24>(v2054)
  t392 = extract<23:16>(v2054)
  t393 = extract<15:8>(v2054)
  t394 = extract<63:56>(v2058)
  t395 = extract<55:48>(v2058)
  t396 = extract<47:40>(v2058)
  t397 = extract<39:32>(v2058)
  t398 = extract<31:24>(v2058)
  t399 = extract<23:16>(v2058)
  t400 = extract<15:8>(v2058)
  t401 = extract<63:56>(v2056)
  t402 = extract<55:48>(v2056)
  t403 = extract<47:40>(v2056)
  t404 = extract<39:32>(v2056)
  t405 = extract<31:24>(v2056)
  t406 = extract<23:16>(v2056)
  t407 = extract<15:8>(v2056)
  t408 = extract<63:56>(v2051)
  t409 = extract<55:48>(v2051)
  t410 = extract<47:40>(v2051)
  t411 = extract<39:32>(v2051)
  t412 = extract<31:24>(v2051)
  t413 = extract<23:16>(v2051)
  t414 = extract<15:8>(v2051)
  t415 = extract<63:56>(v2053)
  t416 = extract<55:48>(v2053)
  t417 = extract<47:40>(v2053)
  t418 = extract<39:32>(v2053)
  t419 = extract<31:24>(v2053)
  t420 = extract<23:16>(v2053)
  t421 = extract<15:8>(v2053)
  t422 = extract<63:56>(v2055)
  t423 = extract<55:48>(v2055)
  t424 = extract<47:40>(v2055)
  t425 = extract<39:32>(v2055)
  t426 = extract<31:24>(v2055)
  t427 = extract<23:16>(v2055)
  t428 = extract<15:8>(v2055)
  t429 = extract<63:56>(v2057)
  t430 = extract<55:48>(v2057)
  t431 = extract<47:40>(v2057)
  t432 = extract<39:32>(v2057)
  t433 = extract<31:24>(v2057)
  t434 = extract<23:16>(v2057)
  t435 = extract<15:8>(v2057)
  t436 = extract<63:56>(v2403)
  t437 = extract<55:48>(v2403)
  t438 = extract<47:40>(v2403)
  t439 = extract<39:32>(v2403)
  t440 = extract<31:24>(v2403)
  t441 = extract<23:16>(v2403)
  t442 = extract<15:8>(v2403)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2049)
  t451 = extract<55:48>(v2049)
  t452 = extract<47:40>(v2049)
  t453 = extract<39:32>(v2049)
  t454 = extract<31:24>(v2049)
  t455 = extract<23:16>(v2049)
  t456 = extract<15:8>(v2049)
  t457 = extract<63:56>(v2878)
  t458 = extract<55:48>(v2878)
  t459 = extract<47:40>(v2878)
  t460 = extract<39:32>(v2878)
  t461 = extract<31:24>(v2878)
  t462 = extract<23:16>(v2878)
  t463 = extract<15:8>(v2878)
  t464 = extract<63:56>(v2968)
  t465 = extract<55:48>(v2968)
  t466 = extract<47:40>(v2968)
  t467 = extract<39:32>(v2968)
  t468 = extract<31:24>(v2968)
  t469 = extract<23:16>(v2968)
  t470 = extract<15:8>(v2968)
  t471 = extract<63:56>(v2981)
  t472 = extract<55:48>(v2981)
  t473 = extract<47:40>(v2981)
  t474 = extract<39:32>(v2981)
  t475 = extract<31:24>(v2981)
  t476 = extract<23:16>(v2981)
  t477 = extract<15:8>(v2981)
  t478 = extract<63:56>(v3007)
  t479 = extract<55:48>(v3007)
  t480 = extract<47:40>(v3007)
  t481 = extract<39:32>(v3007)
  t482 = extract<31:24>(v3007)
  t483 = extract<23:16>(v3007)
  t484 = extract<15:8>(v3007)
  t485 = extract<63:56>(v3033)
  t486 = extract<55:48>(v3033)
  t487 = extract<47:40>(v3033)
  t488 = extract<39:32>(v3033)
  t489 = extract<31:24>(v3033)
  t490 = extract<23:16>(v3033)
  t491 = extract<15:8>(v3033)
  t492 = extract<63:56>(v3046)
  t493 = extract<55:48>(v3046)
  t494 = extract<47:40>(v3046)
  t495 = extract<39:32>(v3046)
  t496 = extract<31:24>(v3046)
  t497 = extract<23:16>(v3046)
  t498 = extract<15:8>(v3046)
  t499 = extract<63:56>(v3059)
  t500 = extract<55:48>(v3059)
  t501 = extract<47:40>(v3059)
  t502 = extract<39:32>(v3059)
  t503 = extract<31:24>(v3059)
  t504 = extract<23:16>(v3059)
  t505 = extract<15:8>(v3059)
  t506 = (v3983 - 0x20)
  t507 = (extract<31:0>(v3966) + zext<?>(v3992))
  t508 = extract<63:56>(v4472)
  t509 = extract<55:48>(v4472)
  t510 = extract<47:40>(v4472)
  t511 = extract<39:32>(v4472)
  t512 = extract<31:24>(v4472)
  t513 = extract<23:16>(v4472)
  t514 = extract<15:8>(v4472)
  t515 = (v5644 - v5651)
  t516 = (extract<31:0>(v5668) & extract<31:0>(v5576))
  t517 = extract<63:56>(v5819)
  t518 = extract<55:48>(v5819)
  t519 = extract<47:40>(v5819)
  t520 = extract<39:32>(v5819)
  t521 = extract<31:24>(v5819)
  t522 = extract<23:16>(v5819)
  t523 = extract<15:8>(v5819)
  t524 = extract<63:56>(v6356)
  t525 = extract<55:48>(v6356)
  t526 = extract<47:40>(v6356)
  t527 = extract<39:32>(v6356)
  t528 = extract<31:24>(v6356)
  t529 = extract<23:16>(v6356)
  t530 = extract<15:8>(v6356)
  t531 = (v6629 - v6636)
  t532 = extract<63:56>(v6726)
  t533 = extract<55:48>(v6726)
  t534 = extract<47:40>(v6726)
  t535 = extract<39:32>(v6726)
  t536 = extract<31:24>(v6726)
  t537 = extract<23:16>(v6726)
  t538 = extract<15:8>(v6726)
  t539 = extract<63:56>(v6834)
  t540 = extract<55:48>(v6834)
  t541 = extract<47:40>(v6834)
  t542 = extract<39:32>(v6834)
  t543 = extract<31:24>(v6834)
  t544 = extract<23:16>(v6834)
  t545 = extract<15:8>(v6834)
  t546 = extract<63:56>(v7467)
  t547 = extract<55:48>(v7467)
  t548 = extract<47:40>(v7467)
  t549 = extract<39:32>(v7467)
  t550 = extract<31:24>(v7467)
  t551 = extract<23:16>(v7467)
  t552 = extract<15:8>(v7467)
  t553 = extract<63:56>(v7457)
  t554 = extract<55:48>(v7457)
  t555 = extract<47:40>(v7457)
  t556 = extract<39:32>(v7457)
  t557 = extract<31:24>(v7457)
  t558 = extract<23:16>(v7457)
  t559 = extract<15:8>(v7457)
  t560 = extract<63:56>(v7615)
  t561 = extract<55:48>(v7615)
  t562 = extract<47:40>(v7615)
  t563 = extract<39:32>(v7615)
  t564 = extract<31:24>(v7615)
  t565 = extract<23:16>(v7615)
  t566 = extract<15:8>(v7615)
  t567 = extract<63:56>(v7721)
  t568 = extract<55:48>(v7721)
  t569 = extract<47:40>(v7721)
  t570 = extract<39:32>(v7721)
  t571 = extract<31:24>(v7721)
  t572 = extract<23:16>(v7721)
  t573 = extract<15:8>(v7721)
  t574 = extract<63:56>(v8368)
  t575 = extract<55:48>(v8368)
  t576 = extract<47:40>(v8368)
  t577 = extract<39:32>(v8368)
  t578 = extract<31:24>(v8368)
  t579 = extract<23:16>(v8368)
  t580 = extract<15:8>(v8368)
  t581 = extract<63:56>(v8450)
  t582 = extract<55:48>(v8450)
  t583 = extract<47:40>(v8450)
  t584 = extract<39:32>(v8450)
  t585 = extract<31:24>(v8450)
  t586 = extract<23:16>(v8450)
  t587 = extract<15:8>(v8450)
  t588 = (extract<31:0>(v8537) & 0x162c43)
  t589 = (v8519 - v8512)
  t590 = (extract<31:0>(v8528) + zext<?>(v8554))
  t591 = (v8519 - v8569)
  t592 = (v8560 - (v8544 + zext<?>(v8578)))
  t593 = (v8584 + 0x4b1621)
  t594 = extract<63:56>(v8730)
  t595 = extract<55:48>(v8730)
  t596 = extract<47:40>(v8730)
  t597 = extract<39:32>(v8730)
  t598 = extract<31:24>(v8730)
  t599 = extract<23:16>(v8730)
  t600 = extract<15:8>(v8730)
  t601 = extract<63:56>(v8988)
  t602 = extract<55:48>(v8988)
  t603 = extract<47:40>(v8988)
  t604 = extract<39:32>(v8988)
  t605 = extract<31:24>(v8988)
  t606 = extract<23:16>(v8988)
  t607 = extract<15:8>(v8988)
  t608 = extract<63:56>(v9209)
  t609 = extract<55:48>(v9209)
  t610 = extract<47:40>(v9209)
  t611 = extract<39:32>(v9209)
  t612 = extract<31:24>(v9209)
  t613 = extract<23:16>(v9209)
  t614 = extract<15:8>(v9209)
  t615 = extract<63:56>(v10617)
  t616 = extract<55:48>(v10617)
  t617 = extract<47:40>(v10617)
  t618 = extract<39:32>(v10617)
  t619 = extract<31:24>(v10617)
  t620 = extract<23:16>(v10617)
  t621 = extract<15:8>(v10617)
  t622 = extract<63:56>(v10862)
  t623 = extract<55:48>(v10862)
  t624 = extract<47:40>(v10862)
  t625 = extract<39:32>(v10862)
  t626 = extract<31:24>(v10862)
  t627 = extract<23:16>(v10862)
  t628 = extract<15:8>(v10862)
  t629 = (v10957 - v10964)
  t630 = (extract<31:0>(v10976) & extract<31:0>(v10904))
  t631 = extract<63:56>(v10979)
  t632 = extract<55:48>(v10979)
  t633 = extract<47:40>(v10979)
  t634 = extract<39:32>(v10979)
  t635 = extract<31:24>(v10978)
  t636 = extract<23:16>(v10978)
  t637 = extract<15:8>(v10978)
  t638 = extract<63:56>(v11473)
  t639 = extract<55:48>(v11473)
  t640 = extract<47:40>(v11473)
  t641 = extract<39:32>(v11473)
  t642 = extract<31:24>(v11473)
  t643 = extract<23:16>(v11473)
  t644 = extract<15:8>(v11473)
  t645 = (v11805 - v11812)
  t646 = extract<63:56>(v11902)
  t647 = extract<55:48>(v11902)
  t648 = extract<47:40>(v11902)
  t649 = extract<39:32>(v11902)
  t650 = extract<31:24>(v11902)
  t651 = extract<23:16>(v11902)
  t652 = extract<15:8>(v11902)
  t653 = extract<63:56>(v11527)
  t654 = extract<55:48>(v11527)
  t655 = extract<47:40>(v11527)
  t656 = extract<39:32>(v11527)
  t657 = extract<31:24>(v11527)
  t658 = extract<23:16>(v11527)
  t659 = extract<15:8>(v11527)
  t660 = extract<63:56>(v12235)
  t661 = extract<55:48>(v12235)
  t662 = extract<47:40>(v12235)
  t663 = extract<39:32>(v12235)
  t664 = extract<31:24>(v12235)
  t665 = extract<23:16>(v12235)
  t666 = extract<15:8>(v12235)
  t667 = extract<63:56>(v12250)
  t668 = extract<55:48>(v12250)
  t669 = extract<47:40>(v12250)
  t670 = extract<39:32>(v12250)
  t671 = extract<31:24>(v12250)
  t672 = extract<23:16>(v12250)
  t673 = extract<15:8>(v12250)
  t674 = extract<63:56>(v12263)
  t675 = extract<55:48>(v12263)
  t676 = extract<47:40>(v12263)
  t677 = extract<39:32>(v12263)
  t678 = extract<31:24>(v12263)
  t679 = extract<23:16>(v12263)
  t680 = extract<15:8>(v12263)
  t681 = extract<63:56>(v12276)
  t682 = extract<55:48>(v12276)
  t683 = extract<47:40>(v12276)
  t684 = extract<39:32>(v12276)
  t685 = extract<31:24>(v12276)
  t686 = extract<23:16>(v12276)
  t687 = extract<15:8>(v12276)
  t688 = extract<63:56>(v12289)
  t689 = extract<55:48>(v12289)
  t690 = extract<47:40>(v12289)
  t691 = extract<39:32>(v12289)
  t692 = extract<31:24>(v12289)
  t693 = extract<23:16>(v12289)
  t694 = extract<15:8>(v12289)
  t695 = extract<63:56>(v12582)
  t696 = extract<55:48>(v12582)
  t697 = extract<47:40>(v12582)
  t698 = extract<39:32>(v12582)
  t699 = extract<31:24>(v12582)
  t700 = extract<23:16>(v12582)
  t701 = extract<15:8>(v12582)
  t702 = extract<63:56>(v13064)
  t703 = extract<55:48>(v13064)
  t704 = extract<47:40>(v13064)
  t705 = extract<39:32>(v13064)
  t706 = extract<31:24>(v13064)
  t707 = extract<23:16>(v13064)
  t708 = extract<15:8>(v13064)
  t709 = extract<63:56>(v12896)
  t710 = extract<55:48>(v12896)
  t711 = extract<47:40>(v12896)
  t712 = extract<39:32>(v12896)
  t713 = extract<31:24>(v12896)
  t714 = extract<23:16>(v12896)
  t715 = extract<15:8>(v12896)
  t716 = extract<31:0>(v13202)
  t717 = (extract<31:0>(v13202) + zext<?>(v13230))
  t718 = (v13193 - v13245)
  t719 = (v13236 - (v13220 + zext<?>(v13254)))
  t720 = extract<31:0>(v13314)
  t721 = (extract<31:0>(v13314) + zext<?>(v13333))
  t722 = (v13296 - v13348)
  t723 = (v13339 - (v13323 + zext<?>(v13357)))
  t724 = extract<63:56>(v13023)
  t725 = extract<55:48>(v13023)
  t726 = extract<47:40>(v13023)
  t727 = extract<39:32>(v13023)
  t728 = extract<31:24>(v13023)
  t729 = extract<23:16>(v13023)
  t730 = extract<15:8>(v13023)
  t731 = extract<31:0>(v13460)
  t732 = (v13446 - v13494)
  t733 = (v13485 - (v13469 + zext<?>(v13503)))
  t734 = extract<63:56>(v13153)
  t735 = extract<55:48>(v13153)
  t736 = extract<47:40>(v13153)
  t737 = extract<39:32>(v13153)
  t738 = extract<31:24>(v13153)
  t739 = extract<23:16>(v13153)
  t740 = extract<15:8>(v13153)
  t741 = extract<63:56>(v13573)
  t742 = extract<55:48>(v13573)
  t743 = extract<47:40>(v13573)
  t744 = extract<39:32>(v13573)
  t745 = extract<31:24>(v13573)
  t746 = extract<23:16>(v13573)
  t747 = extract<15:8>(v13573)
  t748 = extract<63:56>(v13853)
  t749 = extract<55:48>(v13853)
  t750 = extract<47:40>(v13853)
  t751 = extract<39:32>(v13853)
  t752 = extract<31:24>(v13853)
  t753 = extract<23:16>(v13853)
  t754 = extract<15:8>(v13853)
  t755 = extract<63:56>(v13868)
  t756 = extract<55:48>(v13868)
  t757 = extract<47:40>(v13868)
  t758 = extract<39:32>(v13868)
  t759 = extract<31:24>(v13868)
  t760 = extract<23:16>(v13868)
  t761 = extract<15:8>(v13868)
  t762 = (0xa4 & v10978)
  t763 = (0xa5 & v13891)
  t764 = (v13921 & 0x1)
  t765 = extract<63:56>(v13962)
  t766 = extract<55:48>(v13962)
  t767 = extract<47:40>(v13962)
  t768 = extract<39:32>(v13962)
  t769 = extract<31:24>(v13962)
  t770 = extract<23:16>(v13962)
  t771 = extract<15:8>(v13962)
  t772 = extract<63:56>(v14112)
  t773 = extract<55:48>(v14112)
  t774 = extract<47:40>(v14112)
  t775 = extract<39:32>(v14112)
  t776 = extract<31:24>(v14112)
  t777 = extract<23:16>(v14112)
  t778 = extract<15:8>(v14112)
  t779 = extract<63:56>(v14335)
  t780 = extract<55:48>(v14335)
  t781 = extract<47:40>(v14335)
  t782 = extract<39:32>(v14335)
  t783 = extract<31:24>(v14335)
  t784 = extract<23:16>(v14335)
  t785 = extract<15:8>(v14335)
  t786 = extract<63:56>(v14343)
  t787 = extract<55:48>(v14343)
  t788 = extract<47:40>(v14343)
  t789 = extract<39:32>(v14343)
  t790 = extract<31:24>(v14343)
  t791 = extract<23:16>(v14343)
  t792 = extract<15:8>(v14343)
  t793 = extract<63:56>(v14375)
  t794 = extract<55:48>(v14375)
  t795 = extract<47:40>(v14375)
  t796 = extract<39:32>(v14375)
  t797 = extract<31:24>(v14375)
  t798 = extract<23:16>(v14375)
  t799 = extract<15:8>(v14375)
  t800 = extract<63:56>(v14373)
  t801 = extract<55:48>(v14373)
  t802 = extract<47:40>(v14373)
  t803 = extract<39:32>(v14373)
  t804 = extract<31:24>(v14373)
  t805 = extract<23:16>(v14373)
  t806 = extract<15:8>(v14373)
  t807 = extract<7:0>(v14521)
  t808 = (0x2 * extract<7:0>(v14521))
  t809 = (0x3 * extract<7:0>(v14521))
  t810 = (0x4 * extract<7:0>(v14521))
  t811 = (0x5 * extract<7:0>(v14521))
  t812 = (0x6 * extract<7:0>(v14521))
  t813 = (0x7 * extract<7:0>(v14521))
  t814 = (0x8 * extract<7:0>(v14521))
  t815 = (0x9 * extract<7:0>(v14521))
  t816 = (0xa * extract<7:0>(v14521))
  t817 = (0xb * extract<7:0>(v14521))
  t818 = (0xc * extract<7:0>(v14521))
  t819 = (0xd * extract<7:0>(v14521))
  t820 = (0xe * extract<7:0>(v14521))
  t821 = (0xf * extract<7:0>(v14521))
  t822 = (0x10 * extract<7:0>(v14521))
  t823 = (0x11 * extract<7:0>(v14521))
  t824 = (0x12 * extract<7:0>(v14521))
  t825 = (0x13 * extract<7:0>(v14521))
  t826 = (0x14 * extract<7:0>(v14521))
  t827 = (0x15 * extract<7:0>(v14521))
  t828 = (0x16 * extract<7:0>(v14521))
  t829 = (0x17 * extract<7:0>(v14521))
  t830 = (0x18 * extract<7:0>(v14521))
  t831 = (0x19 * extract<7:0>(v14521))
  t832 = (0x1a * extract<7:0>(v14521))
  t833 = (0x1b * extract<7:0>(v14521))
  t834 = (0x1c * extract<7:0>(v14521))
  t835 = (0x1d * extract<7:0>(v14521))
  t836 = (0x1e * extract<7:0>(v14521))
  t837 = (0x1f * extract<7:0>(v14521))
  t838 = (0x20 * extract<7:0>(v14521))
  t839 = (0x21 * extract<7:0>(v14521))
  t840 = (0x22 * extract<7:0>(v14521))
  t841 = (0x23 * extract<7:0>(v14521))
  t842 = (0x24 * extract<7:0>(v14521))
  t843 = (0x25 * extract<7:0>(v14521))
  t844 = (0x26 * extract<7:0>(v14521))
  t845 = (0x27 * extract<7:0>(v14521))
  t846 = (0x28 * extract<7:0>(v14521))
  t847 = (0x29 * extract<7:0>(v14521))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005ea5b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d6f2f1: mov rbp, rsp
    rbp = v2770;

    // 0x140d6f2fb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140d6f306: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140d6f30e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140d6f32d: mov rcx, r8
    rcx = v2820;

    // 0x140d6f357: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140d6f391: imul rdx, rcx
    rdx = v2840;

    // 0x140d6f395: mov r10, rcx
    r10 = v2944;

    // 0x140d6f39e: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140d6f3aa: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140d6f3b9: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140d6f3c5: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140d6f3d1: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140d6f3dd: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140d6f3ec: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140d6f3fb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140d6f425: mov rcx, r8
    rcx = v2820;

    // 0x140d6f438: imul rdx, r10
    rdx = v3106;

    // 0x140d6f45d: mov rcx, r8
    rcx = v2820;

    // 0x140d6f470: imul rdx, r10
    rdx = v3168;

    // 0x140d6f474: mov rsi, r10
    rsi = v2950;

    // 0x140d6f49c: mov rax, r8
    rax = v2820;

    // 0x140d6f4d3: imul rcx, rsi
    rcx = v3243;

    // 0x140d6f508: mov rsi, rcx
    rsi = v3318;

    // 0x140d6f521: mov r9, r14
    r9 = v3377;

    // 0x140d6f52b: mov r9, rcx
    r9 = v3318;

    // 0x140d6f57f: mov rax, qword ptr [rbp - 0x18]
    rax = v2908;

    // 0x140d6f583: imul r15, rax
    r15 = v3496;

    // 0x140d6f58e: mov r14, r11
    r14 = v3510;

    // 0x140d6f5cb: imul r12, rax
    r12 = v3568;

    // 0x140d6f5cf: mov r13, rax
    r13 = v3504;

    // 0x140d6f5d5: mov r15, qword ptr [rbp - 0x20]
    r15 = v2865;

    // 0x140d6f5d9: imul r14, r15
    r14 = v3530;

    // 0x140d6f61c: mov r14, r11
    r14 = v3510;

    // 0x140d6f61f: mov rdx, r11
    rdx = v3510;

    // 0x140d6f625: imul rdx, r13
    rdx = v3714;

    // 0x140d6f629: mov rdx, qword ptr [rdx + r10]
    rdx = v3592;

    // 0x140d6f64d: mov rbx, r10
    rbx = v3776;

    // 0x140d6f677: mov rcx, r11
    rcx = v3510;

    // 0x140d6f67d: imul rcx, r13
    rcx = v3857;

    // 0x140d6f68b: mov r10, rsi
    r10 = v3886;

    // 0x140d6f6b2: mov rax, qword ptr [rbp - 0x50]
    rax = v2878;

    // 0x140d6f6b6: mov r11, rax
    r11 = v3962;

    // 0x140d6f6b9: shr r11, 0x29
    r11 = t1;

    // 0x140d6f6bd: add rax, 0x20
    rax = t2;

    // 0x140d6f6cb: and rax, rsi
    rax = t3;

    // 0x140d6f6d2: adc r11d, 0
    r11 = t4;

    // 0x140d6f6d6: mov rcx, qword ptr [rcx + rdx]
    rcx = v3592;

    // 0x140d6f6e1: shl r11, 0x29
    r11 = t5;

    // 0x140d6f6e5: or r11, rax
    r11 = t6;

    // 0x140d6f6e8: mov rax, r11
    rax = v4027;

    // 0x140d6f6eb: sub rax, rdi
    rax = t7;

    // 0x140d6f6ee: imul rax, r13
    rax = v4036;

    // 0x140d6f6f2: mov rcx, r14
    rcx = v3710;

    // 0x140d6f6f8: lea rdx, [rax + rdi]
    rdx = t8;

    // 0x140d6f6fc: sub rcx, rax
    rcx = t9;

    // 0x140d6f6ff: imul rcx, r15
    rcx = v4060;

    // 0x140d6f703: mov rax, qword ptr [rcx + rdx]
    rax = v3592;

    // 0x140d6f711: mov rdi, rax
    rdi = v4072;

    // 0x140d6f714: mov rsi, rax
    rsi = v4072;

    // 0x140d6f71e: mov rcx, rdi
    rcx = v4087;

    // 0x140d6f725: mov rax, rdi
    rax = v4087;

    // 0x140d6f740: mov rdi, rsi
    rdi = v4078;

    // 0x140d6f74a: mov rcx, rdi
    rcx = v4138;

    // 0x140d6f751: mov r9, rdi
    r9 = v4138;

    // 0x140d6f765: mov r10, r9
    r10 = v4174;

    // 0x140d6f772: mov rdi, rsi
    rdi = v4078;

    // 0x140d6f780: mov rcx, rdi
    rcx = v4209;

    // 0x140d6f787: mov r9, rdi
    r9 = v4209;

    // 0x140d6f7c0: mov r15, rbx
    r15 = v4285;

    // 0x140d6f7c3: sub r15, r11
    r15 = t10;

    // 0x140d6f7d8: mov rdi, rsi
    rdi = v4078;

    // 0x140d6f7e2: mov rcx, rdi
    rcx = v4324;

    // 0x140d6f7e9: mov r9, rdi
    r9 = v4324;

    // 0x140d6f814: mov rsi, rcx
    rsi = v4385;

    // 0x140d6f821: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x140d6f84b: mov rax, r14
    rax = v3710;

    // 0x140d6f84e: sub rax, r11
    rax = t11;

    // 0x140d6f851: sub rax, r15
    rax = v4454;

    // 0x140d6f854: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2950;

    // 0x140d6f858: imul rax, rdi
    rax = v4462;

    // 0x140d6f863: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2805;

    // 0x140d6f875: sub r8, rbx
    r8 = v2820;

    // 0x140d6f87c: imul r8, rdi
    r8 = v4517;

    // 0x140d6f893: mov r9, rsi
    r9 = v4546;

    // 0x140d6f8a7: mov rsi, rdx
    rsi = v4396;

    // 0x140d6f8aa: sub rax, rbx
    rax = v4563;

    // 0x140d6f8bd: mov r10, rdx
    r10 = v4590;

    // 0x140d6f8c0: add rbx, rcx
    rbx = v4487;

    // 0x140d6f8cf: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3020;

    // 0x140d6f8d3: mov rdx, rdi
    rdx = v4629;

    // 0x140d6f903: mov r15, r12
    r15 = v4689;

    // 0x140d6f915: add r15, rax
    r15 = v4702;

    // 0x140d6f91f: mov r10, r9
    r10 = v4725;

    // 0x140d6f926: add r10, r15
    r10 = v4717;

    // 0x140d6f96c: mov r13, rsi
    r13 = v4755;

    // 0x140d6f991: mov rax, qword ptr [rbp - 0x88]
    rax = v4437;

    // 0x140d6f998: lea rcx, [rax + r11]
    rcx = v4027;

    // 0x140d6f9ce: mov rax, qword ptr [rbp - 0x68]
    rax = v3020;

    // 0x140d6f9e2: mov rax, rsi
    rax = v4755;

    // 0x140d6f9f3: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4407;

    // 0x140d6f9fa: mov r14, qword ptr [rbp - 0x98]
    r14 = v4472;

    // 0x140d6fa6b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4671;

    // 0x140d6fa76: mov rax, rcx
    rax = v5237;

    // 0x140d6faa5: mov r11, qword ptr [rbp - 0x58]
    r11 = v3007;

    // 0x140d6faa9: mov r8, r11
    r8 = v5301;

    // 0x140d6faac: xor r8, rax
    r8 = t12;

    // 0x140d6faaf: imul r8, rax
    r8 = t13;

    // 0x140d6fab3: mov rcx, r8
    rcx = v5312;

    // 0x140d6fab6: shr rcx, 0x3c
    rcx = t14;

    // 0x140d6faba: mov rdx, r8
    rdx = v5312;

    // 0x140d6fabd: shr rdx, 0x20
    rdx = t15;

    // 0x140d6fac1: shr rdx, cl
    rdx = t16;

    // 0x140d6fac4: add rdi, rsi
    rdi = v5287;

    // 0x140d6fac7: xor rdx, r8
    rdx = t17;

    // 0x140d6faca: imul rdx, rax
    rdx = t18;

    // 0x140d6fad8: mov r8, r11
    r8 = v5301;

    // 0x140d6fadb: xor r8, rsi
    r8 = t19;

    // 0x140d6fade: imul r8, rsi
    r8 = t20;

    // 0x140d6fae2: mov rcx, r8
    rcx = v5371;

    // 0x140d6fae5: shr rcx, 0x3c
    rcx = t21;

    // 0x140d6fae9: mov rax, r8
    rax = v5371;

    // 0x140d6faec: shr rax, 0x20
    rax = t22;

    // 0x140d6faf0: shr rax, cl
    rax = t23;

    // 0x140d6faf3: xor rax, r8
    rax = t24;

    // 0x140d6faf6: imul rax, rsi
    rax = t25;

    // 0x140d6fafa: xor rdx, rax
    rdx = t26;

    // 0x140d6fb07: add rsi, rdx
    rsi = t27;

    // 0x140d6fb14: mov r9, r11
    r9 = v5301;

    // 0x140d6fb17: xor r9, r8
    r9 = t28;

    // 0x140d6fb1a: imul r9, r8
    r9 = t29;

    // 0x140d6fb1e: mov rcx, r9
    rcx = v5439;

    // 0x140d6fb21: shr rcx, 0x3c
    rcx = t30;

    // 0x140d6fb25: mov rdx, r9
    rdx = v5439;

    // 0x140d6fb28: shr rdx, 0x20
    rdx = t31;

    // 0x140d6fb2c: shr rdx, cl
    rdx = t32;

    // 0x140d6fb2f: xor rdx, r9
    rdx = t33;

    // 0x140d6fb32: imul rdx, r8
    rdx = t34;

    // 0x140d6fb36: xor rdx, rax
    rdx = t35;

    // 0x140d6fb43: mov r9, r11
    r9 = v5301;

    // 0x140d6fb46: xor r9, r8
    r9 = t36;

    // 0x140d6fb49: imul r9, r8
    r9 = t37;

    // 0x140d6fb4d: mov rcx, r9
    rcx = v5497;

    // 0x140d6fb50: shr rcx, 0x3c
    rcx = t38;

    // 0x140d6fb54: mov r10, r9
    r10 = v5497;

    // 0x140d6fb57: shr r10, 0x20
    r10 = t39;

    // 0x140d6fb5b: shr r10, cl
    r10 = t40;

    // 0x140d6fb68: xor rcx, rdx
    rcx = t41;

    // 0x140d6fb6b: xor r10, r9
    r10 = t42;

    // 0x140d6fb6e: imul r10, r8
    r10 = t43;

    // 0x140d6fb72: xor r10, rax
    r10 = t44;

    // 0x140d6fb7f: xor rdx, r10
    rdx = t45;

    // 0x140d6fb84: or rdx, rcx
    rdx = t46;

    // 0x140d6fb87: sete bl
    rbx = t47;

    // 0x140d6fb94: mov r9, r11
    r9 = v5301;

    // 0x140d6fb97: xor r9, rdx
    r9 = t48;

    // 0x140d6fb9a: imul r9, rdx
    r9 = t49;

    // 0x140d6fb9e: mov rcx, r9
    rcx = v5589;

    // 0x140d6fba1: shr rcx, 0x3c
    rcx = t50;

    // 0x140d6fba5: mov r8, r9
    r8 = v5589;

    // 0x140d6fba8: shr r8, 0x20
    r8 = t51;

    // 0x140d6fbac: shr r8, cl
    r8 = t52;

    // 0x140d6fbaf: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4608;

    // 0x140d6fbb3: mov r10, qword ptr [rbp - 0x38]
    r10 = v4654;

    // 0x140d6fbbc: xor r8, r9
    r8 = t53;

    // 0x140d6fbbf: imul r8, rdx
    r8 = t54;

    // 0x140d6fbc3: xor r8, rax
    r8 = t55;

    // 0x140d6fbd6: sete r14b
    r14 = t56;

    // 0x140d6fbe4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4078;

    // 0x140d6fbef: mov rcx, rdi
    rcx = v5681;

    // 0x140d6fbf6: mov r8, rdi
    r8 = v5681;

    // 0x140d6fc00: and r14d, ebx
    r14 = t57;

    // 0x140d6fc03: imul r14, rsi
    r14 = t58;

    // 0x140d6fc19: mov r15, qword ptr [rbp - 0x60]
    r15 = v4392;

    // 0x140d6fc1d: mov rax, qword ptr [rbp - 0x18]
    rax = v2908;

    // 0x140d6fc28: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x140d6fc38: sub r9, r14
    r9 = t59;

    // 0x140d6fc3b: add r9, 0xdeaf1
    r9 = t60;

    // 0x140d6fc49: imul r9, rax
    r9 = v5792;

    // 0x140d6fc4d: mov rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x140d6fc54: add rax, r14
    rax = t61;

    // 0x140d6fc5b: add r14, r9
    r14 = t62;

    // 0x140d6fc5e: mov rax, r8
    rax = v5733;

    // 0x140d6fc61: sub rax, r14
    rax = t63;

    // 0x140d6fc6e: add r13, rax
    r13 = t64;

    // 0x140d6fc7b: mov r11, qword ptr [rbp - 0x68]
    r11 = v3020;

    // 0x140d6fc7f: mov rdi, r11
    rdi = v5868;

    // 0x140d6fc82: xor rdi, rsi
    rdi = v5866;

    // 0x140d6fc89: mov rcx, rdi
    rcx = v5879;

    // 0x140d6fc90: mov rax, rdi
    rax = v5879;

    // 0x140d6fca4: mov r10, r11
    r10 = v5868;

    // 0x140d6fca7: xor r10, r8
    r10 = v5908;

    // 0x140d6fcae: mov rcx, r10
    rcx = v5919;

    // 0x140d6fcb5: mov rbx, r10
    rbx = v5919;

    // 0x140d6fce7: mov r8, r11
    r8 = v5868;

    // 0x140d6fcea: xor r8, rdi
    r8 = v5986;

    // 0x140d6fcf1: mov rcx, r8
    rcx = v5997;

    // 0x140d6fcf8: mov r10, r8
    r10 = v5997;

    // 0x140d6fd1f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2865;

    // 0x140d6fd26: add r14, r13
    r14 = v5838;

    // 0x140d6fd33: sub r8, r14
    r8 = t65;

    // 0x140d6fd3d: imul r8, rdx
    r8 = v6078;

    // 0x140d6fd54: mov rdi, r11
    rdi = v5868;

    // 0x140d6fd57: xor rdi, rsi
    rdi = v6119;

    // 0x140d6fd5e: mov rcx, rdi
    rcx = v6130;

    // 0x140d6fd65: mov r10, rdi
    r10 = v6130;

    // 0x140d6fd94: mov rdx, rsi
    rdx = v6193;

    // 0x140d6fda5: mov rdi, r11
    rdi = v5868;

    // 0x140d6fda8: xor rdi, rsi
    rdi = v6213;

    // 0x140d6fdaf: mov rcx, rdi
    rcx = v6224;

    // 0x140d6fdb6: mov r10, rdi
    r10 = v6224;

    // 0x140d6fdd1: mov rax, r10
    rax = v6264;

    // 0x140d6fdd4: sub rax, r14
    rax = t66;

    // 0x140d6fdd7: sub rax, r8
    rax = t67;

    // 0x140d6fde4: add rdi, rax
    rdi = t68;

    // 0x140d6fdf1: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3046;

    // 0x140d6fdf8: mov rbx, r11
    rbx = v6312;

    // 0x140d6fdfb: xor rbx, r10
    rbx = t69;

    // 0x140d6fdfe: imul rbx, r10
    rbx = t70;

    // 0x140d6fe02: mov rcx, rbx
    rcx = v6323;

    // 0x140d6fe05: shr rcx, 0x3c
    rcx = t71;

    // 0x140d6fe09: mov rax, rbx
    rax = v6323;

    // 0x140d6fe0c: shr rax, 0x20
    rax = t72;

    // 0x140d6fe10: shr rax, cl
    rax = t73;

    // 0x140d6fe17: lea rcx, [r8 + rdi]
    rcx = v6099;

    // 0x140d6fe1f: add rcx, r14
    rcx = t74;

    // 0x140d6fe2c: sub rsi, rcx
    rsi = t75;

    // 0x140d6fe2f: xor rax, rbx
    rax = t76;

    // 0x140d6fe32: imul rax, r10
    rax = t77;

    // 0x140d6fe40: mov rbx, r11
    rbx = v6312;

    // 0x140d6fe43: mov rdx, r11
    rdx = v6312;

    // 0x140d6fe46: xor rbx, r10
    rbx = t78;

    // 0x140d6fe49: imul rbx, r10
    rbx = t79;

    // 0x140d6fe4d: mov rcx, rbx
    rcx = v6411;

    // 0x140d6fe50: shr rcx, 0x3c
    rcx = t80;

    // 0x140d6fe54: mov r15, rbx
    r15 = v6411;

    // 0x140d6fe57: shr r15, 0x20
    r15 = t81;

    // 0x140d6fe5b: shr r15, cl
    r15 = t82;

    // 0x140d6fe5e: xor r15, rbx
    r15 = t83;

    // 0x140d6fe61: imul r15, r10
    r15 = t84;

    // 0x140d6fe65: xor r15, rax
    r15 = t85;

    // 0x140d6fe72: xor r10, r15
    r10 = t86;

    // 0x140d6fe7f: mov r15, r11
    r15 = v6312;

    // 0x140d6fe82: xor r15, rbx
    r15 = t87;

    // 0x140d6fe85: imul r15, rbx
    r15 = t88;

    // 0x140d6fe89: mov rcx, r15
    rcx = v6478;

    // 0x140d6fe8c: shr rcx, 0x3c
    rcx = t89;

    // 0x140d6fe90: mov r12, r15
    r12 = v6478;

    // 0x140d6fe93: shr r12, 0x20
    r12 = t90;

    // 0x140d6fe97: shr r12, cl
    r12 = t91;

    // 0x140d6fe9a: xor r12, r15
    r12 = t92;

    // 0x140d6fe9d: imul r12, rbx
    r12 = t93;

    // 0x140d6fea1: xor r12, rax
    r12 = t94;

    // 0x140d6feae: xor rcx, r12
    rcx = t95;

    // 0x140d6feb1: mov r15, qword ptr [rbp - 0x10]
    r15 = v4546;

    // 0x140d6fec7: or rcx, r10
    rcx = t96;

    // 0x140d6feca: sete bl
    rbx = t97;

    // 0x140d6feda: mov r15, rdx
    r15 = v6402;

    // 0x140d6fedd: xor r15, r10
    r15 = t98;

    // 0x140d6fee0: imul r15, r10
    r15 = t99;

    // 0x140d6fee4: mov rcx, r15
    rcx = v6589;

    // 0x140d6fee7: shr rcx, 0x3c
    rcx = t100;

    // 0x140d6feeb: mov r12, r15
    r12 = v6589;

    // 0x140d6feee: shr r12, 0x20
    r12 = t101;

    // 0x140d6fef2: shr r12, cl
    r12 = t102;

    // 0x140d6fef5: xor r12, r15
    r12 = t103;

    // 0x140d6fef8: imul r12, r10
    r12 = t104;

    // 0x140d6fefc: xor r12, rax
    r12 = t105;

    // 0x140d6ff0f: sete r10b
    r10 = t106;

    // 0x140d6ff13: mov r11, r10
    r11 = v6653;

    // 0x140d6ff20: xor rdx, r10
    rdx = t107;

    // 0x140d6ff23: imul rdx, r10
    rdx = t108;

    // 0x140d6ff27: mov rcx, rdx
    rcx = v6666;

    // 0x140d6ff2a: shr rcx, 0x3c
    rcx = t109;

    // 0x140d6ff2e: mov r15, rdx
    r15 = v6666;

    // 0x140d6ff31: shr r15, 0x20
    r15 = t110;

    // 0x140d6ff35: shr r15, cl
    r15 = t111;

    // 0x140d6ff42: xor r15, rdx
    r15 = t112;

    // 0x140d6ff45: imul r15, r10
    r15 = t113;

    // 0x140d6ff49: xor r15, rax
    r15 = t114;

    // 0x140d6ff50: mov rax, r15
    rax = v6726;

    // 0x140d6ff53: sub rax, r14
    rax = t115;

    // 0x140d6ff56: sub rax, r8
    rax = t116;

    // 0x140d6ff59: sub rax, rdi
    rax = v6754;

    // 0x140d6ff5c: sub rax, rsi
    rax = v6762;

    // 0x140d6ff69: add rcx, rax
    rcx = t117;

    // 0x140d6ff6c: add r9, qword ptr [rbp - 0x58]
    r9 = t118;

    // 0x140d6ff70: add r9, r13
    r9 = v6788;

    // 0x140d6ff73: add r9, qword ptr [rbp - 0x28]
    r9 = t119;

    // 0x140d6ff77: add r9, rsi
    r9 = v6804;

    // 0x140d6ff88: add r9, rax
    r9 = t120;

    // 0x140d6ff8b: add r9, rcx
    r9 = v6826;

    // 0x140d6ff9c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4078;

    // 0x140d6ffb4: mov r9, r8
    r9 = v6874;

    // 0x140d6ffc4: mov rax, qword ptr [rbp - 0x50]
    rax = v2878;

    // 0x140d6ffc8: imul r10, rax
    r10 = t121;

    // 0x140d6ffd6: mov r11, rax
    r11 = v6888;

    // 0x140d6ffd9: mov r15, rax
    r15 = v6888;

    // 0x140d6ffdc: imul r11, rdx
    r11 = t122;

    // 0x140d6ffed: mov rsi, rcx
    rsi = v6855;

    // 0x140d6fff4: mov rax, rcx
    rax = v6855;

    // 0x140d70023: mov rax, rsi
    rax = v6994;

    // 0x140d70037: mov r9, rcx
    r9 = v7026;

    // 0x140d70045: mov r8, r13
    r8 = v7039;

    // 0x140d70056: mov rbx, r8
    rbx = v7056;

    // 0x140d7009e: mov r13, rdi
    r13 = v7155;

    // 0x140d700d3: add r8, r11
    r8 = t123;

    // 0x140d700d6: add r8, r13
    r8 = t124;

    // 0x140d700d9: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5800;

    // 0x140d700dd: imul r8, rbx
    r8 = v7269;

    // 0x140d700eb: imul rax, r15
    rax = t125;

    // 0x140d700ef: sub rax, r8
    rax = t126;

    // 0x140d700f2: mov r14, qword ptr [rbp - 0x60]
    r14 = v5755;

    // 0x140d700fa: add rax, r8
    rax = v7279;

    // 0x140d70100: imul rdx, r15
    rdx = t127;

    // 0x140d70104: add r10, rax
    r10 = t128;

    // 0x140d70107: sub rdx, rax
    rdx = t129;

    // 0x140d7010a: sub r11, rax
    r11 = t130;

    // 0x140d70117: mov r8, qword ptr [rbp - 0x30]
    r8 = v2807;

    // 0x140d70122: add rax, r11
    rax = t131;

    // 0x140d70125: mov r9, qword ptr [rbp - 0x18]
    r9 = v6193;

    // 0x140d70129: mov rcx, r9
    rcx = v7373;

    // 0x140d7012c: mov r12, qword ptr [rbp - 0x38]
    r12 = v6086;

    // 0x140d70130: or rcx, r12
    rcx = v7377;

    // 0x140d70137: imul rdx, rcx
    rdx = v7330;

    // 0x140d7013b: add r10, rdx
    r10 = t132;

    // 0x140d7013e: sub rax, rdx
    rax = t133;

    // 0x140d7014b: add rcx, rax
    rcx = t134;

    // 0x140d7014e: mov r11, qword ptr [rbp - 0x40]
    r11 = v6697;

    // 0x140d70152: mov rdx, r11
    rdx = v7427;

    // 0x140d70155: mov rax, qword ptr [rbp - 0x20]
    rax = v6545;

    // 0x140d70159: or rdx, rax
    rdx = v7431;

    // 0x140d70160: mov r13, rdx
    r13 = v7433;

    // 0x140d70167: add rcx, r10
    rcx = v7401;

    // 0x140d7016a: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2673;

    // 0x140d70171: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6834;

    // 0x140d70183: mov rdx, r8
    rdx = v7348;

    // 0x140d7019e: mov rdx, r11
    rdx = v7427;

    // 0x140d701a1: or rdx, r9
    rdx = v7373;

    // 0x140d701a4: mov r8, r14
    r8 = v7297;

    // 0x140d701a7: mov rcx, r14
    rcx = v7297;

    // 0x140d701aa: or rcx, rdi
    rcx = v7544;

    // 0x140d701ad: or rdi, rax
    rdi = v7431;

    // 0x140d701b0: mov r14, r12
    r14 = v7377;

    // 0x140d701b3: or rdi, r12
    rdi = v7377;

    // 0x140d701b6: or rdi, rdx
    rdi = v7580;

    // 0x140d701b9: or rdi, r8
    rdi = v7587;

    // 0x140d701bc: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2968;

    // 0x140d701c3: sub r8, rsi
    r8 = t135;

    // 0x140d701c6: imul r8, rdi
    r8 = v7603;

    // 0x140d701ca: add r8, rsi
    r8 = t136;

    // 0x140d701db: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2981;

    // 0x140d701e2: imul rsi, rdi
    rsi = t137;

    // 0x140d701e6: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3059;

    // 0x140d701ed: sub rdi, r8
    rdi = t138;

    // 0x140d701f4: sub rsi, r8
    rsi = t139;

    // 0x140d701f7: sub rsi, rcx
    rsi = v7656;

    // 0x140d701fa: sub rdi, rcx
    rdi = v7644;

    // 0x140d701fd: add rcx, r8
    rcx = v7642;

    // 0x140d70200: imul rsi, r12
    rsi = v7664;

    // 0x140d70204: add rcx, rsi
    rcx = t140;

    // 0x140d70207: sub rdi, rsi
    rdi = t141;

    // 0x140d7020a: mov rsi, r13
    rsi = v7444;

    // 0x140d7020d: or rsi, r9
    rsi = v7373;

    // 0x140d70214: add rdi, rcx
    rdi = v7692;

    // 0x140d7021e: mov rdi, rbx
    rdi = v7277;

    // 0x140d70221: mov rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x140d70228: imul rdi, rax
    rdi = v7742;

    // 0x140d70236: mov rsi, rdi
    rsi = v7744;

    // 0x140d7025c: mov r13, qword ptr [rbp - 0x70]
    r13 = v4078;

    // 0x140d70260: mov r12, r13
    r12 = v7772;

    // 0x140d7026a: mov rcx, r12
    rcx = v7783;

    // 0x140d70271: mov rbx, r12
    rbx = v7783;

    // 0x140d7028c: mov rcx, r13
    rcx = v7821;

    // 0x140d70293: mov r9, r13
    r9 = v7821;

    // 0x140d702cc: mov r13, rax
    r13 = v7742;

    // 0x140d702d6: mov r11, rax
    r11 = v7742;

    // 0x140d702ed: mov r12, r13
    r12 = v7900;

    // 0x140d70316: mov rcx, r14
    rcx = v7578;

    // 0x140d70319: or rcx, qword ptr [rbp - 0x20]
    rcx = v7994;

    // 0x140d7031d: or rcx, rdx
    rcx = v7996;

    // 0x140d70320: mov rdx, r13
    rdx = v7900;

    // 0x140d7032a: mov r12, qword ptr [rbp - 0x60]
    r12 = v5755;

    // 0x140d70332: add rsi, r11
    rsi = v7756;

    // 0x140d70335: sub rdx, r11
    rdx = v8016;

    // 0x140d7033c: add rdx, rsi
    rdx = v8030;

    // 0x140d7036b: mov r11, qword ptr [rbp - 0x68]
    r11 = v3020;

    // 0x140d7036f: mov rdx, r11
    rdx = v8086;

    // 0x140d70376: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4407;

    // 0x140d7037d: add rdi, rdx
    rdi = v8094;

    // 0x140d70380: mov rax, qword ptr [rbp - 0x48]
    rax = v5800;

    // 0x140d70384: imul rdi, rax
    rdi = v8096;

    // 0x140d7038b: mov r10, rdi
    r10 = v8106;

    // 0x140d703c1: add r8, r10
    r8 = v8118;

    // 0x140d703c8: add r10, rdi
    r10 = v8118;

    // 0x140d703d1: imul r9, r14
    r9 = v8181;

    // 0x140d703d5: sub rdx, rdi
    rdx = v8110;

    // 0x140d703db: add rdx, qword ptr [rbp - 0x98]
    rdx = v5237;

    // 0x140d703e2: add rdi, r8
    rdi = v8161;

    // 0x140d703f0: sub rdx, rsi
    rdx = v8217;

    // 0x140d703f3: add rdi, rsi
    rdi = v8249;

    // 0x140d703f6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7433;

    // 0x140d703fe: add rdi, rdx
    rdi = v8271;

    // 0x140d70412: mov r13, qword ptr [rbp - 0x30]
    r13 = v2807;

    // 0x140d70419: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3726;

    // 0x140d70430: mov r11, rax
    r11 = v8104;

    // 0x140d70433: imul rsi, rax
    rsi = v8317;

    // 0x140d70437: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3033;

    // 0x140d7043e: sub rdi, r8
    rdi = t142;

    // 0x140d70441: sub rdi, rsi
    rdi = t143;

    // 0x140d70444: or rcx, r12
    rcx = v8003;

    // 0x140d70447: imul rdi, rcx
    rdi = v8341;

    // 0x140d7044b: add rdi, rsi
    rdi = t144;

    // 0x140d7044e: add rdi, r8
    rdi = t145;

    // 0x140d70465: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4007;

    // 0x140d7047c: imul rsi, rax
    rsi = v8408;

    // 0x140d70480: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3046;

    // 0x140d70487: sub rdi, r8
    rdi = t146;

    // 0x140d7048a: sub rdi, rsi
    rdi = t147;

    // 0x140d7048d: imul rdi, rcx
    rdi = v8430;

    // 0x140d70491: add rdi, rsi
    rdi = t148;

    // 0x140d70494: add rdi, r8
    rdi = t149;

    // 0x140d704a8: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3059;

    // 0x140d704af: and rdx, r9
    rdx = t150;

    // 0x140d704b2: add rdx, rdx
    rdx = t151;

    // 0x140d704bf: add rcx, r9
    rcx = t152;

    // 0x140d704c2: mov rsi, rcx
    rsi = v8490;

    // 0x140d704c5: sub rcx, rdx
    rcx = t153;

    // 0x140d704c8: mov rdx, r9
    rdx = v8471;

    // 0x140d704d5: and rdx, r10
    rdx = t154;

    // 0x140d704d8: and rsi, r10
    rsi = t155;

    // 0x140d704db: mov rdi, r9
    rdi = v8471;

    // 0x140d704de: shr rdi, 0x29
    rdi = t156;

    // 0x140d704e2: mov r8, r9
    r8 = v8471;

    // 0x140d704e5: shr r8, 0x28
    r8 = t157;

    // 0x140d704e9: and r8d, 0x162c43
    r8 = t158;

    // 0x140d704f3: adc edi, 0
    rdi = t159;

    // 0x140d704f6: and rcx, r10
    rcx = t160;

    // 0x140d704fc: sbb edi, r8d
    rdi = t161;

    // 0x140d704ff: add edi, 0x4b1621
    rdi = t162;

    // 0x140d70505: shl rdi, 0x29
    rdi = t163;

    // 0x140d70509: sub rcx, r9
    rcx = t164;

    // 0x140d7050c: add rcx, rdi
    rcx = t165;

    // 0x140d7050f: imul rcx, rax
    rcx = v8617;

    // 0x140d70513: add r9, rcx
    r9 = t166;

    // 0x140d70516: mov r8, qword ptr [rbp - 0x70]
    r8 = v4078;

    // 0x140d7051a: mov rdx, r8
    rdx = v8637;

    // 0x140d7051d: sub rdx, r9
    rdx = t167;

    // 0x140d70524: add rcx, rdx
    rcx = v8625;

    // 0x140d70527: neg rcx
    rcx = t168;

    // 0x140d7052a: imul rcx, qword ptr [rbp - 0x50]
    rcx = v8661;

    // 0x140d7053c: sub rsi, r9
    rsi = t169;

    // 0x140d7053f: lea rdi, [r9 + rdx]
    rdi = v8629;

    // 0x140d70543: sub rsi, rdx
    rsi = v8682;

    // 0x140d70546: add rdi, rcx
    rdi = t170;

    // 0x140d70549: sub rsi, rcx
    rsi = t171;

    // 0x140d70556: add rcx, rsi
    rcx = t172;

    // 0x140d7055d: add rcx, rdi
    rcx = v8700;

    // 0x140d70567: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2792;

    // 0x140d7056e: mov rax, rdx
    rax = v8749;

    // 0x140d70571: mov rsi, r8
    rsi = v8637;

    // 0x140d7058f: add rsi, rcx
    rsi = v8753;

    // 0x140d70592: sub rax, rcx
    rax = v8755;

    // 0x140d705a2: add rax, qword ptr [rbp - 0x80]
    rax = t173;

    // 0x140d705a6: mov r10, qword ptr [rbp - 0x38]
    r10 = v6086;

    // 0x140d705aa: imul rcx, r10
    rcx = v8803;

    // 0x140d705b1: sub rax, rcx
    rax = t174;

    // 0x140d705c1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6193;

    // 0x140d705c9: add rsi, rcx
    rsi = v8825;

    // 0x140d705cc: sub rax, rcx
    rax = v8833;

    // 0x140d705d9: add rcx, rax
    rcx = t175;

    // 0x140d705dc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6697;

    // 0x140d705e4: add rcx, rsi
    rcx = v8857;

    // 0x140d70623: add rdx, rcx
    rdx = v8945;

    // 0x140d70637: mov r9, qword ptr [rbp - 0x78]
    r9 = v2994;

    // 0x140d7063e: add rax, qword ptr [rbp - 0x58]
    rax = t176;

    // 0x140d70653: mov rsi, r11
    rsi = v8325;

    // 0x140d70656: imul rax, r11
    rax = v9007;

    // 0x140d70664: imul rsi, rcx
    rsi = v9015;

    // 0x140d70680: sub rsi, rcx
    rsi = v9017;

    // 0x140d70690: imul rdx, r10
    rdx = v9053;

    // 0x140d70697: mov r10, rsi
    r10 = v9065;

    // 0x140d706ab: sub r10, rsi
    r10 = v9073;

    // 0x140d706c0: sub r10, rdi
    r10 = v9089;

    // 0x140d706d7: add rax, rcx
    rax = v9133;

    // 0x140d706dd: add rax, rsi
    rax = v9149;

    // 0x140d706e0: add rax, rdi
    rax = v9157;

    // 0x140d706e3: add rax, r8
    rax = v9165;

    // 0x140d706f3: add rcx, qword ptr [rbp - 0x10]
    rcx = t177;

    // 0x140d706f7: mov r12, r15
    r12 = v7465;

    // 0x140d70701: pop rbp
    rbp = v2057;

    // 0x1410fbf07: mov rbp, rsp
    rbp = v9214;

    // 0x1410fbf11: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1410fbf19: mov r11, qword ptr [r12 + 0x198]
    r11 = v8889;

    // 0x1410fbf6f: imul r8, rdi
    r8 = v9301;

    // 0x1410fbf73: mov rbx, rdi
    rbx = v9280;

    // 0x1410fbf93: mov rdi, rdx
    rdi = v9236;

    // 0x1410fbf99: mov rdx, rax
    rdx = v9336;

    // 0x1410fbfb0: mov r10, rsi
    r10 = v9332;

    // 0x1410fbfd7: mov r9, rsi
    r9 = v9411;

    // 0x1410fbfea: sub rdx, rcx
    rdx = v9424;

    // 0x1410fc008: add r8, rcx
    r8 = v9454;

    // 0x1410fc00b: add r8, rsi
    r8 = v9473;

    // 0x1410fc03c: imul rcx, rbx
    rcx = v9528;

    // 0x1410fc06d: imul r8, rbx
    r8 = v9576;

    // 0x1410fc0a0: sub rax, rdx
    rax = v9649;

    // 0x1410fc0b0: mov rax, qword ptr [r12 + 0xa8]
    rax = v8050;

    // 0x1410fc0c6: add r8, rdx
    r8 = v9700;

    // 0x1410fc0c9: add r8, rsi
    r8 = v9708;

    // 0x1410fc101: sub rdx, rsi
    rdx = v9775;

    // 0x1410fc115: add rsi, rax
    rsi = v9677;

    // 0x1410fc118: add rsi, rcx
    rsi = v9805;

    // 0x1410fc11f: mov rcx, r12
    rcx = v9199;

    // 0x1410fc154: mov r14, qword ptr [rcx + 0xf0]
    r14 = v8275;

    // 0x1410fc160: mov r15, r14
    r15 = v9892;

    // 0x1410fc166: mov rax, r14
    rax = v9892;

    // 0x1410fc170: imul r10, rbx
    r10 = v9884;

    // 0x1410fc17b: mov rsi, r9
    rsi = v9925;

    // 0x1410fc189: add rsi, r13
    rsi = v9938;

    // 0x1410fc193: mov rdx, rcx
    rdx = v9950;

    // 0x1410fc19a: add rdx, rsi
    rdx = v9942;

    // 0x1410fc1ff: mov rax, r14
    rax = v9892;

    // 0x1410fc218: mov r15, r11
    r15 = v9980;

    // 0x1410fc2e0: mov rax, qword ptr [rbp - 0xa8]
    rax = v9344;

    // 0x1410fc304: mov r15, qword ptr [rbp - 0x10]
    r15 = v9238;

    // 0x1410fc30e: mov r13, qword ptr [rbp - 0x30]
    r13 = v9378;

    // 0x1410fc316: sub rcx, rdx
    rcx = v10536;

    // 0x1410fc326: add rdx, rax
    rdx = v10499;

    // 0x1410fc33b: add rax, rsi
    rax = v10578;

    // 0x1410fc342: mov r12, qword ptr [rbp - 0x38]
    r12 = v9199;

    // 0x1410fc346: mov rax, qword ptr [r12 + 0x88]
    rax = v7721;

    // 0x1410fc358: mov rsi, rax
    rsi = v10611;

    // 0x1410fc35b: mov r10, rax
    r10 = v10611;

    // 0x1410fc35e: xor rsi, rdx
    rsi = t178;

    // 0x1410fc361: imul rsi, rdx
    rsi = t179;

    // 0x1410fc365: mov rcx, rsi
    rcx = v10626;

    // 0x1410fc368: shr rcx, 0x3c
    rcx = t180;

    // 0x1410fc36c: mov rax, rsi
    rax = v10626;

    // 0x1410fc36f: shr rax, 0x20
    rax = t181;

    // 0x1410fc373: shr rax, cl
    rax = t182;

    // 0x1410fc380: mov r8, r10
    r8 = v10617;

    // 0x1410fc383: xor r8, rdi
    r8 = t183;

    // 0x1410fc386: imul r8, rdi
    r8 = t184;

    // 0x1410fc38a: mov rcx, r8
    rcx = v10666;

    // 0x1410fc38d: shr rcx, 0x3c
    rcx = t185;

    // 0x1410fc391: mov r9, r8
    r9 = v10666;

    // 0x1410fc394: shr r9, 0x20
    r9 = t186;

    // 0x1410fc398: shr r9, cl
    r9 = t187;

    // 0x1410fc39b: xor rax, rsi
    rax = t188;

    // 0x1410fc39e: imul rax, rdx
    rax = t189;

    // 0x1410fc3a2: xor r9, r8
    r9 = t190;

    // 0x1410fc3a5: imul r9, rdi
    r9 = t191;

    // 0x1410fc3b3: mov rdi, r10
    rdi = v10617;

    // 0x1410fc3b6: xor rdi, rsi
    rdi = t192;

    // 0x1410fc3b9: imul rdi, rsi
    rdi = t193;

    // 0x1410fc3bd: mov rcx, rdi
    rcx = v10728;

    // 0x1410fc3c0: shr rcx, 0x3c
    rcx = t194;

    // 0x1410fc3c4: mov rdx, rdi
    rdx = v10728;

    // 0x1410fc3c7: shr rdx, 0x20
    rdx = t195;

    // 0x1410fc3cb: shr rdx, cl
    rdx = t196;

    // 0x1410fc3ce: xor rdx, rdi
    rdx = t197;

    // 0x1410fc3d1: imul rdx, rsi
    rdx = t198;

    // 0x1410fc3d5: xor rdx, rax
    rdx = t199;

    // 0x1410fc3e2: mov rdi, r10
    rdi = v10617;

    // 0x1410fc3ec: xor rdi, rsi
    rdi = t200;

    // 0x1410fc3ef: imul rdi, rsi
    rdi = t201;

    // 0x1410fc3f3: mov rcx, rdi
    rcx = v10797;

    // 0x1410fc3f6: shr rcx, 0x3c
    rcx = t202;

    // 0x1410fc3fa: mov r8, rdi
    r8 = v10797;

    // 0x1410fc3fd: shr r8, 0x20
    r8 = t203;

    // 0x1410fc401: shr r8, cl
    r8 = t204;

    // 0x1410fc40e: xor rcx, rdx
    rcx = t205;

    // 0x1410fc411: xor r8, rdi
    r8 = t206;

    // 0x1410fc414: imul r8, rsi
    r8 = t207;

    // 0x1410fc418: xor r8, rax
    r8 = t208;

    // 0x1410fc425: xor rdi, r8
    rdi = t209;

    // 0x1410fc428: xor r9, rax
    r9 = t210;

    // 0x1410fc43c: add rdx, r9
    rdx = t211;

    // 0x1410fc441: or rdi, rcx
    rdi = t212;

    // 0x1410fc444: sete sil
    rsi = t213;

    // 0x1410fc452: mov r8, r10
    r8 = v10617;

    // 0x1410fc455: xor r8, rdi
    r8 = t214;

    // 0x1410fc458: imul r8, rdi
    r8 = t215;

    // 0x1410fc45c: mov rcx, r8
    rcx = v10917;

    // 0x1410fc45f: shr rcx, 0x3c
    rcx = t216;

    // 0x1410fc463: mov r9, r8
    r9 = v10917;

    // 0x1410fc466: shr r9, 0x20
    r9 = t217;

    // 0x1410fc46a: shr r9, cl
    r9 = t218;

    // 0x1410fc46d: xor r9, r8
    r9 = t219;

    // 0x1410fc470: imul r9, rdi
    r9 = t220;

    // 0x1410fc474: xor r9, rax
    r9 = t221;

    // 0x1410fc489: sete al
    rax = t222;

    // 0x1410fc48c: and eax, esi
    rax = t223;

    // 0x1410fc48e: mov rbx, rax
    rbx = v10979;

    // 0x1410fc4b0: mov rsi, r10
    rsi = v11001;

    // 0x1410fc4b3: xor rsi, rax
    rsi = v11005;

    // 0x1410fc4ba: mov rcx, rsi
    rcx = v11016;

    // 0x1410fc4c1: mov r11, rsi
    r11 = v11016;

    // 0x1410fc4d5: mov r8, r10
    r8 = v11001;

    // 0x1410fc4d8: xor r8, rdi
    r8 = v11045;

    // 0x1410fc4df: mov rcx, r8
    rcx = v11056;

    // 0x1410fc4e6: mov r9, r8
    r9 = v11056;

    // 0x1410fc50e: mov r8, rax
    r8 = v11116;

    // 0x1410fc522: mov rsi, r10
    rsi = v11001;

    // 0x1410fc525: xor rsi, rax
    rsi = v11136;

    // 0x1410fc52c: mov rcx, rsi
    rcx = v11147;

    // 0x1410fc533: mov rdi, rsi
    rdi = v11147;

    // 0x1410fc558: imul rdx, rbx
    rdx = t224;

    // 0x1410fc55c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9313;

    // 0x1410fc56f: sub rax, rdx
    rax = t225;

    // 0x1410fc57c: imul rax, rcx
    rax = v11231;

    // 0x1410fc580: mov rcx, r8
    rcx = v11123;

    // 0x1410fc586: sete bl
    rbx = t226;

    // 0x1410fc589: and bl, sil
    rbx = t226;

    // 0x1410fc596: mov rdi, r10
    rdi = v11001;

    // 0x1410fc599: xor rdi, rsi
    rdi = v11274;

    // 0x1410fc5a0: mov rcx, rdi
    rcx = v11285;

    // 0x1410fc5a7: mov r8, rdi
    r8 = v11285;

    // 0x1410fc5dd: mov r8, rsi
    r8 = v11358;

    // 0x1410fc5ee: xor r10, rsi
    r10 = v11378;

    // 0x1410fc5f5: mov rcx, r10
    rcx = v11387;

    // 0x1410fc5fc: mov rdi, r10
    rdi = v11387;

    // 0x1410fc617: add rax, rdx
    rax = t227;

    // 0x1410fc61a: mov rcx, rdi
    rcx = v11427;

    // 0x1410fc61d: sub rcx, rax
    rcx = t228;

    // 0x1410fc62a: add r9, rcx
    r9 = t229;

    // 0x1410fc62d: mov r10, qword ptr [r12 + 0x158]
    r10 = v8450;

    // 0x1410fc63f: mov rdi, r10
    rdi = v11473;

    // 0x1410fc642: xor rdi, rsi
    rdi = t230;

    // 0x1410fc645: imul rdi, rsi
    rdi = t231;

    // 0x1410fc649: mov rcx, rdi
    rcx = v11486;

    // 0x1410fc64c: shr rcx, 0x3c
    rcx = t232;

    // 0x1410fc650: mov rdx, rdi
    rdx = v11486;

    // 0x1410fc653: shr rdx, 0x20
    rdx = t233;

    // 0x1410fc657: shr rdx, cl
    rdx = t234;

    // 0x1410fc65e: add r9, rax
    r9 = v11445;

    // 0x1410fc661: mov r11, r9
    r11 = v11519;

    // 0x1410fc664: xor rdx, rdi
    rdx = t235;

    // 0x1410fc667: imul rdx, rsi
    rdx = t236;

    // 0x1410fc675: mov rdi, r10
    rdi = v11473;

    // 0x1410fc678: xor rdi, rsi
    rdi = t237;

    // 0x1410fc67b: imul rdi, rsi
    rdi = t238;

    // 0x1410fc67f: mov rcx, rdi
    rcx = v11551;

    // 0x1410fc682: shr rcx, 0x3c
    rcx = t239;

    // 0x1410fc686: mov rax, rdi
    rax = v11551;

    // 0x1410fc689: shr rax, 0x20
    rax = t240;

    // 0x1410fc68d: shr rax, cl
    rax = t241;

    // 0x1410fc690: xor rax, rdi
    rax = t242;

    // 0x1410fc693: imul rax, rsi
    rax = t243;

    // 0x1410fc697: xor rax, rdx
    rax = t244;

    // 0x1410fc6a4: mov rdi, r10
    rdi = v11473;

    // 0x1410fc6a7: xor rdi, rsi
    rdi = t245;

    // 0x1410fc6aa: imul rdi, rsi
    rdi = t246;

    // 0x1410fc6ae: mov rcx, rdi
    rcx = v11609;

    // 0x1410fc6b1: shr rcx, 0x3c
    rcx = t247;

    // 0x1410fc6b5: mov r8, rdi
    r8 = v11609;

    // 0x1410fc6b8: shr r8, 0x20
    r8 = t248;

    // 0x1410fc6bc: shr r8, cl
    r8 = t249;

    // 0x1410fc6c9: xor rcx, rax
    rcx = t250;

    // 0x1410fc6cc: xor r8, rdi
    r8 = t251;

    // 0x1410fc6cf: imul r8, rsi
    r8 = t252;

    // 0x1410fc6d3: xor r8, rdx
    r8 = t253;

    // 0x1410fc6e0: xor rax, r8
    rax = t254;

    // 0x1410fc6ef: mov r9, r13
    r9 = v10544;

    // 0x1410fc6ff: sub rdi, r11
    rdi = t255;

    // 0x1410fc70d: mov rbx, rdi
    rbx = v11721;

    // 0x1410fc710: or rax, rcx
    rax = t256;

    // 0x1410fc713: sete al
    rax = t257;

    // 0x1410fc724: mov rdi, r10
    rdi = v11473;

    // 0x1410fc727: xor rdi, rsi
    rdi = t258;

    // 0x1410fc72a: imul rdi, rsi
    rdi = t259;

    // 0x1410fc72e: mov rcx, rdi
    rcx = v11758;

    // 0x1410fc731: shr rcx, 0x3c
    rcx = t260;

    // 0x1410fc735: mov r8, rdi
    r8 = v11758;

    // 0x1410fc738: shr r8, 0x20
    r8 = t261;

    // 0x1410fc73c: shr r8, cl
    r8 = t262;

    // 0x1410fc73f: and al, r9b
    rax = t263;

    // 0x1410fc742: xor r8, rdi
    r8 = t264;

    // 0x1410fc745: imul r8, rsi
    r8 = t265;

    // 0x1410fc749: xor r8, rdx
    r8 = t266;

    // 0x1410fc75c: sete r14b
    r14 = t267;

    // 0x1410fc76a: mov rdi, r10
    rdi = v11473;

    // 0x1410fc76d: xor rdi, rsi
    rdi = t268;

    // 0x1410fc770: imul rdi, rsi
    rdi = t269;

    // 0x1410fc774: mov rcx, rdi
    rcx = v11842;

    // 0x1410fc777: shr rcx, 0x3c
    rcx = t270;

    // 0x1410fc77b: mov r8, rdi
    r8 = v11842;

    // 0x1410fc77e: shr r8, 0x20
    r8 = t271;

    // 0x1410fc782: shr r8, cl
    r8 = t272;

    // 0x1410fc78f: xor r8, rdi
    r8 = t273;

    // 0x1410fc792: imul r8, rsi
    r8 = t274;

    // 0x1410fc796: xor r8, rdx
    r8 = t275;

    // 0x1410fc7a0: mov rax, r8
    rax = v11902;

    // 0x1410fc7a3: sub rax, r11
    rax = t276;

    // 0x1410fc7a6: mov r13, r11
    r13 = v11527;

    // 0x1410fc7b0: sub rax, rbx
    rax = v11922;

    // 0x1410fc7b3: mov r10, rbx
    r10 = v11725;

    // 0x1410fc7c7: mov r12, qword ptr [rbp - 0x98]
    r12 = v9892;

    // 0x1410fc7ce: mov r8, r12
    r8 = v11966;

    // 0x1410fc7d1: xor r8, rsi
    r8 = v11964;

    // 0x1410fc7d8: mov rcx, r8
    rcx = v11977;

    // 0x1410fc7df: mov rdx, r8
    rdx = v11977;

    // 0x1410fc7f3: add r11, rax
    r11 = t277;

    // 0x1410fc807: mov r8, r12
    r8 = v11966;

    // 0x1410fc80a: xor r8, rax
    r8 = v12027;

    // 0x1410fc811: mov rcx, r8
    rcx = v12038;

    // 0x1410fc818: mov rsi, r8
    rsi = v12038;

    // 0x1410fc836: mov r8, r12
    r8 = v11966;

    // 0x1410fc839: xor r8, rax
    r8 = v12085;

    // 0x1410fc840: mov rcx, r8
    rcx = v12096;

    // 0x1410fc847: mov r9, r8
    r9 = v12096;

    // 0x1410fc875: mov rax, r11
    rax = v12008;

    // 0x1410fc886: mov r11, qword ptr [rbp - 0x18]
    r11 = v9413;

    // 0x1410fc891: add rdi, r13
    rdi = v11930;

    // 0x1410fc89e: sub r10, rdi
    r10 = t278;

    // 0x1410fc8b2: mov rax, qword ptr [rbp - 0x38]
    rax = v9199;

    // 0x1410fc8b6: mov rcx, qword ptr [rax]
    rcx = v7467;

    // 0x1410fc8bd: mov r15, qword ptr [rax + 8]
    r15 = v7457;

    // 0x1410fc8c1: mov rcx, qword ptr [rax + 0x30]
    rcx = v7615;

    // 0x1410fc8cc: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1410fc8da: mov rcx, qword ptr [rax + 0x150]
    rcx = v8368;

    // 0x1410fc8e5: mov rcx, qword ptr [rax + 0x170]
    rcx = v8730;

    // 0x1410fc8fd: mov rax, qword ptr [rbp - 0x28]
    rax = v9481;

    // 0x1410fc90f: mov rax, qword ptr [rbp - 0x58]
    rax = v9716;

    // 0x1410fc929: mov rdx, r12
    rdx = v11966;

    // 0x1410fc92c: mov r8, r12
    r8 = v11966;

    // 0x1410fc92f: xor rdx, r14
    rdx = v12327;

    // 0x1410fc936: mov rcx, rdx
    rcx = v12340;

    // 0x1410fc93d: mov rax, rdx
    rax = v12340;

    // 0x1410fc951: mov r12, qword ptr [rbp - 0x50]
    r12 = v9813;

    // 0x1410fc955: mov rbx, qword ptr [rbp - 0x48]
    rbx = v10590;

    // 0x1410fc98c: mov rdx, r8
    rdx = v12331;

    // 0x1410fc98f: xor rdx, rax
    rdx = v12439;

    // 0x1410fc996: mov rcx, rdx
    rcx = v12450;

    // 0x1410fc99d: mov r8, rdx
    r8 = v12450;

    // 0x1410fc9b5: mov rax, r8
    rax = v12490;

    // 0x1410fc9b8: sub rax, qword ptr [rbp - 0xb0]
    rax = t279;

    // 0x1410fc9bf: sub rax, qword ptr [rbp - 0xb8]
    rax = v12510;

    // 0x1410fc9c6: sub rax, qword ptr [rbp - 0xc0]
    rax = v12518;

    // 0x1410fc9cd: sub rax, r10
    rax = v12526;

    // 0x1410fc9da: add rcx, rax
    rcx = t280;

    // 0x1410fc9dd: add rdi, qword ptr [rbp - 0x20]
    rdi = t281;

    // 0x1410fc9e1: add rdi, r10
    rdi = v12552;

    // 0x1410fc9ee: add rax, rdi
    rax = t282;

    // 0x1410fc9f5: add rax, rcx
    rax = v12570;

    // 0x1410fc9fc: mov r14, qword ptr [rbp - 0x10]
    r14 = v9238;

    // 0x1410fca09: mov rax, r13
    rax = v12306;

    // 0x1410fca0f: sub r15, rax
    r15 = v12248;

    // 0x1410fca12: mov rdx, r15
    rdx = v12629;

    // 0x1410fca15: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t283;

    // 0x1410fca1d: add rax, rdx
    rax = v12639;

    // 0x1410fca29: mov rsi, r13
    rsi = v12306;

    // 0x1410fca2f: sub rsi, rax
    rsi = t284;

    // 0x1410fca32: mov r8, qword ptr [rbp - 0x90]
    r8 = v11239;

    // 0x1410fca39: imul rsi, r8
    rsi = v12677;

    // 0x1410fca3d: add rdx, rsi
    rdx = t285;

    // 0x1410fca40: sub r15, rdx
    r15 = t286;

    // 0x1410fca43: mov rdi, r15
    rdi = v12699;

    // 0x1410fca46: mov r12, qword ptr [rbp - 0x78]
    r12 = v11358;

    // 0x1410fca4e: mov r9, qword ptr [rbp - 0x30]
    r9 = v12276;

    // 0x1410fca52: sub r9, rax
    r9 = t287;

    // 0x1410fca55: sub r9, rsi
    r9 = t288;

    // 0x1410fca58: sub r9, rdi
    r9 = v12725;

    // 0x1410fca5b: mov r11, qword ptr [rbp - 0x68]
    r11 = v11708;

    // 0x1410fca63: lea rdx, [rax + rsi]
    rdx = t289;

    // 0x1410fca6b: add rdx, r10
    rdx = v12747;

    // 0x1410fca6e: mov rcx, r14
    rcx = v12601;

    // 0x1410fca77: mov r14, r13
    r14 = v12306;

    // 0x1410fca7d: sub r15, r10
    r15 = v12699;

    // 0x1410fca80: sub r14, rax
    r14 = t284;

    // 0x1410fca83: sub r14, rsi
    r14 = t290;

    // 0x1410fca86: sub r14, rdi
    r14 = v12801;

    // 0x1410fca89: sub r14, r9
    r14 = v12809;

    // 0x1410fca8c: mov rax, r15
    rax = v12785;

    // 0x1410fca8f: mov r10, qword ptr [rbp - 0x70]
    r10 = v11873;

    // 0x1410fca97: add rdx, rax
    rdx = v12751;

    // 0x1410fca9a: sub r14, rax
    r14 = v12817;

    // 0x1410fca9d: sub r15, rax
    r15 = v12785;

    // 0x1410fcaa0: mov rax, qword ptr [rbp - 0x88]
    rax = v12209;

    // 0x1410fcaab: add rdx, r14
    rdx = v12833;

    // 0x1410fcaae: sub r15, r14
    r15 = v12849;

    // 0x1410fcab1: mov r14, rbx
    r14 = v12432;

    // 0x1410fcabc: add r15, rdx
    r15 = v12863;

    // 0x1410fcabf: mov rdi, r8
    rdi = v12685;

    // 0x1410fcac2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10617;

    // 0x1410fcac9: imul rdi, rcx
    rdi = v12906;

    // 0x1410fcad7: mov rdx, rdi
    rdx = v12908;

    // 0x1410fcada: imul rdx, rsi
    rdx = t291;

    // 0x1410fcade: add rdx, rcx
    rdx = t292;

    // 0x1410fcae1: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v12250;

    // 0x1410fcae8: sub rbx, rcx
    rbx = t293;

    // 0x1410fcaf5: imul rdi, r9
    rdi = t294;

    // 0x1410fcaf9: add rbx, rdi
    rbx = t295;

    // 0x1410fcafc: mov r8, r10
    r8 = v12827;

    // 0x1410fcaff: or r8, r11
    r8 = v12741;

    // 0x1410fcb02: or r8, r12
    r8 = v12709;

    // 0x1410fcb0d: add rdx, rbx
    rdx = v12920;

    // 0x1410fcb10: sub rdi, rbx
    rdi = v12940;

    // 0x1410fcb13: or r14, rax
    r14 = v12857;

    // 0x1410fcb1a: mov r12, r14
    r12 = v12999;

    // 0x1410fcb21: add rdi, rdx
    rdi = v12983;

    // 0x1410fcb24: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11334;

    // 0x1410fcb44: mov rbx, qword ptr [rbp - 0x38]
    rbx = v9199;

    // 0x1410fcb48: mov r8, qword ptr [rbp - 0x18]
    r8 = v12582;

    // 0x1410fcb53: setne r8b
    r8 = t296;

    // 0x1410fcb57: or r8b, al
    r8 = t296;

    // 0x1410fcb5a: and r8b, r14b
    r8 = t297;

    // 0x1410fcb5d: mov r14, r12
    r14 = v13010;

    // 0x1410fcb60: or r14, r11
    r14 = v12741;

    // 0x1410fcb67: or r14, r10
    r14 = v12827;

    // 0x1410fcb6e: or r14, r8
    r14 = v13131;

    // 0x1410fcb75: lea r8, [r14 + rsi]
    r8 = v12912;

    // 0x1410fcb7c: imul r8, rcx
    r8 = t298;

    // 0x1410fcb80: mov r9, r13
    r9 = v12306;

    // 0x1410fcb83: mov r10, qword ptr [rbp - 0x80]
    r10 = v11473;

    // 0x1410fcb87: or r9, r10
    r9 = v13159;

    // 0x1410fcb8a: lea rdx, [r10 + r13]
    rdx = v13159;

    // 0x1410fcb8e: mov r14, rdx
    r14 = v13168;

    // 0x1410fcb91: sub r14, r9
    r14 = t299;

    // 0x1410fcb9e: mov r11, r13
    r11 = v12306;

    // 0x1410fcba4: mov rsi, rdx
    rsi = v13168;

    // 0x1410fcba7: and rsi, r15
    rsi = t300;

    // 0x1410fcbaa: mov rax, r10
    rax = v13159;

    // 0x1410fcbad: shr rax, 0x26
    rax = t301;

    // 0x1410fcbb1: mov r9, r13
    r9 = v12306;

    // 0x1410fcbbb: or ecx, eax
    rcx = t302;

    // 0x1410fcbc0: adc r9d, eax
    r9 = t303;

    // 0x1410fcbc3: and r15, r14
    r15 = t304;

    // 0x1410fcbc9: sbb r9d, ecx
    r9 = t305;

    // 0x1410fcbcc: shl r9, 0x26
    r9 = t306;

    // 0x1410fcbd0: or r9, r15
    r9 = t307;

    // 0x1410fcbdd: mov r12, r13
    r12 = v12306;

    // 0x1410fcbe3: mov rsi, rdx
    rsi = v13168;

    // 0x1410fcbe6: and rsi, rax
    rsi = t308;

    // 0x1410fcbe9: mov r15, r13
    r15 = v12306;

    // 0x1410fcbf0: mov r11, r10
    r11 = v13159;

    // 0x1410fcbf3: shr r11, 0x23
    r11 = t309;

    // 0x1410fcbfa: or ecx, r11d
    rcx = t310;

    // 0x1410fcc00: adc r15d, r11d
    r15 = t311;

    // 0x1410fcc03: and rax, r14
    rax = t312;

    // 0x1410fcc09: sbb r15d, ecx
    r15 = t313;

    // 0x1410fcc10: shl r15, 0x23
    r15 = t314;

    // 0x1410fcc14: or r15, rax
    r15 = t315;

    // 0x1410fcc17: sub r15, r9
    r15 = t316;

    // 0x1410fcc1a: mov r11, qword ptr [rbp - 0x90]
    r11 = v11239;

    // 0x1410fcc21: imul r15, r11
    r15 = v13397;

    // 0x1410fcc25: add r15, r9
    r15 = t317;

    // 0x1410fcc28: mov r9, qword ptr [rbp - 0xd0]
    r9 = v12263;

    // 0x1410fcc2f: sub r9, r15
    r9 = t318;

    // 0x1410fcc41: mov rsi, r10
    rsi = v13159;

    // 0x1410fcc44: mov rcx, r10
    rcx = v13159;

    // 0x1410fcc47: and rcx, rax
    rcx = t319;

    // 0x1410fcc4a: and rdx, rax
    rdx = t320;

    // 0x1410fcc51: shr rsi, 0x25
    rsi = t321;

    // 0x1410fcc58: or edi, esi
    rdi = t322;

    // 0x1410fcc5d: adc r13d, esi
    r13 = t323;

    // 0x1410fcc60: and r14, rax
    r14 = t324;

    // 0x1410fcc66: sbb r13d, edi
    r13 = t325;

    // 0x1410fcc70: shl r13, 0x25
    r13 = t326;

    // 0x1410fcc74: or r13, r14
    r13 = t327;

    // 0x1410fcc77: mov rax, r13
    rax = v13536;

    // 0x1410fcc7a: sub rax, r15
    rax = t328;

    // 0x1410fcc7d: sub rax, r9
    rax = v13545;

    // 0x1410fcc85: add rax, r15
    rax = v13411;

    // 0x1410fcc88: add rax, r9
    rax = v13565;

    // 0x1410fcc9c: add rbx, qword ptr [rbp - 0x20]
    rbx = t329;

    // 0x1410fcca0: add rbx, qword ptr [rbp - 0x100]
    rbx = t330;

    // 0x1410fcca7: mov rax, r11
    rax = v13405;

    // 0x1410fccaa: mov r10, qword ptr [rbp - 0x60]
    r10 = v13106;

    // 0x1410fccae: or r10, r11
    r10 = v13405;

    // 0x1410fccb1: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11358;

    // 0x1410fccb5: or r10, rdx
    r10 = v13614;

    // 0x1410fccc6: mov r11, qword ptr [rbp - 0xa0]
    r11 = v10979;

    // 0x1410fcccd: imul rdi, r11
    rdi = t331;

    // 0x1410fccdb: add r14, rdi
    r14 = t332;

    // 0x1410fccde: imul r14, rax
    r14 = v13644;

    // 0x1410fcce2: mov rcx, rax
    rcx = v13610;

    // 0x1410fcce5: sub rdi, r14
    rdi = t333;

    // 0x1410fccf2: lea r15, [rdi + r8]
    r15 = t334;

    // 0x1410fccfa: mov rax, rdx
    rax = v13621;

    // 0x1410fccfd: or rax, rcx
    rax = v13656;

    // 0x1410fcd0a: mov r9, qword ptr [rbp - 0x98]
    r9 = v9892;

    // 0x1410fcd27: add rdx, rcx
    rdx = v13687;

    // 0x1410fcd42: mov rsi, r9
    rsi = v13685;

    // 0x1410fcd49: add rsi, rcx
    rsi = v13711;

    // 0x1410fcd4c: add rsi, qword ptr [rbp - 0x110]
    rsi = v10471;

    // 0x1410fcd5a: add rax, rcx
    rax = v13711;

    // 0x1410fcd5d: mov r12, qword ptr [rbp - 0x68]
    r12 = v11708;

    // 0x1410fcd65: add rdx, rsi
    rdx = v13760;

    // 0x1410fcd68: sub rax, rsi
    rax = v13750;

    // 0x1410fcd6b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11473;

    // 0x1410fcd6f: sub r13, rsi
    r13 = t335;

    // 0x1410fcd72: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12999;

    // 0x1410fcd7a: mov r9, qword ptr [rbp - 0x70]
    r9 = v11873;

    // 0x1410fcd7e: or rcx, r9
    rcx = v13796;

    // 0x1410fcd85: add rax, rdx
    rax = v13764;

    // 0x1410fcd88: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9199;

    // 0x1410fcd93: or r10, r9
    r10 = v13623;

    // 0x1410fcda0: imul rax, r10
    rax = v13837;

    // 0x1410fcdb1: imul rcx, qword ptr [rbp - 0x30]
    rcx = v12276;

    // 0x1410fcdbd: add r13, rsi
    r13 = v13780;

    // 0x1410fcdc7: mov r13, rdx
    r13 = v13817;

    // 0x1410fcdce: and eax, r11d
    rax = t336;

    // 0x1410fcdd1: mov rsi, r11
    rsi = v13636;

    // 0x1410fcdd4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12961;

    // 0x1410fcdd8: or ecx, eax
    rcx = t336;

    // 0x1410fcdda: mov al, byte ptr [rbp - 1]
    rax = t337;

    // 0x1410fcddd: or al, byte ptr [rbp - 2]
    rax = t338;

    // 0x1410fcde3: and eax, ecx
    rax = t339;

    // 0x1410fcde5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v12289;

    // 0x1410fcdec: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12312;

    // 0x1410fcdf0: sub rcx, rdx
    rcx = v13929;

    // 0x1410fcdf3: and eax, 1
    rax = t340;

    // 0x1410fcdf6: mov r10, qword ptr [rbp - 0x48]
    r10 = v12432;

    // 0x1410fcdfa: or eax, r10d
    rax = t340;

    // 0x1410fcdfd: imul rax, rcx
    rax = t341;

    // 0x1410fce01: add rax, rdx
    rax = v13958;

    // 0x1410fce0b: mov rax, qword ptr [rbp - 0xf8]
    rax = v11902;

    // 0x1410fce12: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12235;

    // 0x1410fce16: add rax, rdx
    rax = t342;

    // 0x1410fce19: sub rax, rbx
    rax = v13985;

    // 0x1410fce1c: mov rcx, rax
    rcx = v13993;

    // 0x1410fce29: add rax, rcx
    rax = t343;

    // 0x1410fce30: add rax, rbx
    rax = v13630;

    // 0x1410fce3d: add rcx, rax
    rcx = v14025;

    // 0x1410fce47: add rcx, rax
    rcx = v14027;

    // 0x1410fce51: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10862;

    // 0x1410fce58: mov r11, qword ptr [rbp - 0x50]
    r11 = v12490;

    // 0x1410fce5c: sub r11, rcx
    r11 = t344;

    // 0x1410fce69: add rax, r11
    rax = t345;

    // 0x1410fce6c: add rcx, rdx
    rcx = t346;

    // 0x1410fce6f: mov rdx, rcx
    rdx = v14088;

    // 0x1410fce7c: add rcx, rdx
    rcx = t347;

    // 0x1410fce83: add rcx, rax
    rcx = v14100;

    // 0x1410fce8d: sub rdi, r15
    rdi = v13658;

    // 0x1410fce9a: add rax, rdi
    rax = t348;

    // 0x1410fcea1: sub rdi, rax
    rdi = v14131;

    // 0x1410fcea4: add r8, rdi
    r8 = t349;

    // 0x1410fceab: sub rdi, r8
    rdi = v14153;

    // 0x1410fceb8: add rcx, rdi
    rcx = t350;

    // 0x1410fcecd: imul rsi, rdx
    rsi = t351;

    // 0x1410fced1: sub rdi, rcx
    rdi = v14173;

    // 0x1410fced4: add rdi, rdx
    rdi = t352;

    // 0x1410fcedb: add rsi, qword ptr [rbp - 0xa8]
    rsi = t353;

    // 0x1410fcee2: add rsi, r14
    rsi = t354;

    // 0x1410fcee5: add rsi, r15
    rsi = v14229;

    // 0x1410fcee8: add rsi, rax
    rsi = v14237;

    // 0x1410fceeb: add rsi, r8
    rsi = v14245;

    // 0x1410fceee: add rsi, rcx
    rsi = v14253;

    // 0x1410fcef1: add rsi, rdi
    rsi = v14261;

    // 0x1410fcefe: add rax, rsi
    rax = t355;

    // 0x1410fcf01: add rax, qword ptr [rbp - 0x18]
    rax = t356;

    // 0x1410fcf05: mov r12, r13
    r12 = v13887;

    // 0x1410fcf0f: pop rbp
    rbp = v9209;

    // 0x140451a3a: mov rsp, r12
    rsp = v14295;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12896;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13023;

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
    rsi = v13153;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13573;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13809;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13853;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13868;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13962;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14329;

    // 0x14014ff7b: mov rax, rcx
    rax = v14323;

    // 0x14014ff88: mov r10, rsi
    r10 = v14457;

    // 0x14014ff8b: imul r10, r8
    r10 = t357;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14465;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t358;

    // 0x14014ff96: mov rcx, r10
    rcx = v14465;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t359;

    // 0x14014ff9d: shr rbx, cl
    rbx = t360;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14379;

    // 0x14014ffa3: xor rbx, r10
    rbx = t361;

    // 0x14014ffa6: imul rbx, r8
    rbx = t362;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t363;

    // 0x14014ffad: shl rax, 0x30
    rax = t364;

    // 0x14014ffb1: or rax, r9
    rax = t365;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t366;

    // 0x14014ffc9: neg rcx
    rcx = t367;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t368;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t369;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t370;

    // 0x14014fff8: imul rdx, rbx
    rdx = t371;

    // 0x140150003: sub r9, rdx
    r9 = t372;

    // 0x140150006: mov rdx, rax
    rdx = v14521;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t373;
    *(uint8_t*)0x7fff001fee4e = t374;
    *(uint8_t*)0x7fff001fee4d = t375;
    *(uint8_t*)0x7fff001fee4c = t376;
    *(uint8_t*)0x7fff001fee4b = t377;
    *(uint8_t*)0x7fff001fee4a = t378;
    *(uint8_t*)0x7fff001fee49 = t379;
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
    *(uint8_t*)0x7fff001fee77 = t380;
    *(uint8_t*)0x7fff001fee76 = t381;
    *(uint8_t*)0x7fff001fee75 = t382;
    *(uint8_t*)0x7fff001fee74 = t383;
    *(uint8_t*)0x7fff001fee73 = t384;
    *(uint8_t*)0x7fff001fee72 = t385;
    *(uint8_t*)0x7fff001fee71 = t386;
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
    *(uint8_t*)0x7fff001fee97 = t387;
    *(uint8_t*)0x7fff001fee96 = t388;
    *(uint8_t*)0x7fff001fee95 = t389;
    *(uint8_t*)0x7fff001fee94 = t390;
    *(uint8_t*)0x7fff001fee93 = t391;
    *(uint8_t*)0x7fff001fee92 = t392;
    *(uint8_t*)0x7fff001fee91 = t393;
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
    *(uint8_t*)0x7fff001feecf = t394;
    *(uint8_t*)0x7fff001feece = t395;
    *(uint8_t*)0x7fff001feecd = t396;
    *(uint8_t*)0x7fff001feecc = t397;
    *(uint8_t*)0x7fff001feecb = t398;
    *(uint8_t*)0x7fff001feeca = t399;
    *(uint8_t*)0x7fff001feec9 = t400;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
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
    *(uint8_t*)0x7fff001fef2f = t408;
    *(uint8_t*)0x7fff001fef2e = t409;
    *(uint8_t*)0x7fff001fef2d = t410;
    *(uint8_t*)0x7fff001fef2c = t411;
    *(uint8_t*)0x7fff001fef2b = t412;
    *(uint8_t*)0x7fff001fef2a = t413;
    *(uint8_t*)0x7fff001fef29 = t414;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t415;
    *(uint8_t*)0x7fff001fef3e = t416;
    *(uint8_t*)0x7fff001fef3d = t417;
    *(uint8_t*)0x7fff001fef3c = t418;
    *(uint8_t*)0x7fff001fef3b = t419;
    *(uint8_t*)0x7fff001fef3a = t420;
    *(uint8_t*)0x7fff001fef39 = t421;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t422;
    *(uint8_t*)0x7fff001fef46 = t423;
    *(uint8_t*)0x7fff001fef45 = t424;
    *(uint8_t*)0x7fff001fef44 = t425;
    *(uint8_t*)0x7fff001fef43 = t426;
    *(uint8_t*)0x7fff001fef42 = t427;
    *(uint8_t*)0x7fff001fef41 = t428;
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
    *(uint8_t*)0x7fff001fef67 = t429;
    *(uint8_t*)0x7fff001fef66 = t430;
    *(uint8_t*)0x7fff001fef65 = t431;
    *(uint8_t*)0x7fff001fef64 = t432;
    *(uint8_t*)0x7fff001fef63 = t433;
    *(uint8_t*)0x7fff001fef62 = t434;
    *(uint8_t*)0x7fff001fef61 = t435;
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
    *(uint8_t*)0x7fff001fef97 = t436;
    *(uint8_t*)0x7fff001fef96 = t437;
    *(uint8_t*)0x7fff001fef95 = t438;
    *(uint8_t*)0x7fff001fef94 = t439;
    *(uint8_t*)0x7fff001fef93 = t440;
    *(uint8_t*)0x7fff001fef92 = t441;
    *(uint8_t*)0x7fff001fef91 = t442;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t443;
    *(uint8_t*)0x7fff001fef9e = t444;
    *(uint8_t*)0x7fff001fef9d = t445;
    *(uint8_t*)0x7fff001fef9c = t446;
    *(uint8_t*)0x7fff001fef9b = t447;
    *(uint8_t*)0x7fff001fef9a = t448;
    *(uint8_t*)0x7fff001fef99 = t449;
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
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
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

    // 0x1404703f6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005ea6c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005ea7d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d6f2f0: push rbp
    *(uint8_t*)0x7fff001fee37 = t429;
    *(uint8_t*)0x7fff001fee36 = t430;
    *(uint8_t*)0x7fff001fee35 = t431;
    *(uint8_t*)0x7fff001fee34 = t432;
    *(uint8_t*)0x7fff001fee33 = t433;
    *(uint8_t*)0x7fff001fee32 = t434;
    *(uint8_t*)0x7fff001fee31 = t435;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d6f2ff: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x140d6f34c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x60ac2c4db7fff1fe;

    // 0x140d6f353: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2865;

    // 0x140d6f35c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t457;
    *(uint8_t*)0x7fff001fede6 = t458;
    *(uint8_t*)0x7fff001fede5 = t459;
    *(uint8_t*)0x7fff001fede4 = t460;
    *(uint8_t*)0x7fff001fede3 = t461;
    *(uint8_t*)0x7fff001fede2 = t462;
    *(uint8_t*)0x7fff001fede1 = t463;
    *(uint64_t*)0x7fff001fede0 = v2878;

    // 0x140d6f36d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x77ada95e3179a07a;

    // 0x140d6f374: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2908;

    // 0x140d6f382: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x77ada95e3179a079;

    // 0x140d6f3a3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t464;
    *(uint8_t*)0x7fff001fed56 = t465;
    *(uint8_t*)0x7fff001fed55 = t466;
    *(uint8_t*)0x7fff001fed54 = t467;
    *(uint8_t*)0x7fff001fed53 = t468;
    *(uint8_t*)0x7fff001fed52 = t469;
    *(uint8_t*)0x7fff001fed51 = t470;
    *(uint64_t*)0x7fff001fed50 = v2968;

    // 0x140d6f3b2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t471;
    *(uint8_t*)0x7fff001fed4e = t472;
    *(uint8_t*)0x7fff001fed4d = t473;
    *(uint8_t*)0x7fff001fed4c = t474;
    *(uint8_t*)0x7fff001fed4b = t475;
    *(uint8_t*)0x7fff001fed4a = t476;
    *(uint8_t*)0x7fff001fed49 = t477;
    *(uint64_t*)0x7fff001fed48 = v2981;

    // 0x140d6f3c1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2994;

    // 0x140d6f3cd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t478;
    *(uint8_t*)0x7fff001fedde = t479;
    *(uint8_t*)0x7fff001feddd = t480;
    *(uint8_t*)0x7fff001feddc = t481;
    *(uint8_t*)0x7fff001feddb = t482;
    *(uint8_t*)0x7fff001fedda = t483;
    *(uint8_t*)0x7fff001fedd9 = t484;
    *(uint64_t*)0x7fff001fedd8 = v3007;

    // 0x140d6f3d9: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3020;

    // 0x140d6f3e5: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t485;
    *(uint8_t*)0x7fff001fed3e = t486;
    *(uint8_t*)0x7fff001fed3d = t487;
    *(uint8_t*)0x7fff001fed3c = t488;
    *(uint8_t*)0x7fff001fed3b = t489;
    *(uint8_t*)0x7fff001fed3a = t490;
    *(uint8_t*)0x7fff001fed39 = t491;
    *(uint64_t*)0x7fff001fed38 = v3033;

    // 0x140d6f3f4: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t492;
    *(uint8_t*)0x7fff001fed8e = t493;
    *(uint8_t*)0x7fff001fed8d = t494;
    *(uint8_t*)0x7fff001fed8c = t495;
    *(uint8_t*)0x7fff001fed8b = t496;
    *(uint8_t*)0x7fff001fed8a = t497;
    *(uint8_t*)0x7fff001fed89 = t498;
    *(uint64_t*)0x7fff001fed88 = v3046;

    // 0x140d6f403: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t499;
    *(uint8_t*)0x7fff001fed7e = t500;
    *(uint8_t*)0x7fff001fed7d = t501;
    *(uint8_t*)0x7fff001fed7c = t502;
    *(uint8_t*)0x7fff001fed7b = t503;
    *(uint8_t*)0x7fff001fed7a = t504;
    *(uint8_t*)0x7fff001fed79 = t505;
    *(uint64_t*)0x7fff001fed78 = v3059;

    // 0x140d6f414: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed37 = t471;
    *(uint8_t*)0x7fff001fed36 = t472;
    *(uint8_t*)0x7fff001fed35 = t473;
    *(uint8_t*)0x7fff001fed34 = t474;
    *(uint8_t*)0x7fff001fed33 = t475;
    *(uint8_t*)0x7fff001fed32 = t476;
    *(uint8_t*)0x7fff001fed31 = t477;
    *(uint64_t*)0x7fff001fed30 = v2981;

    // 0x140d6f44c: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed37 = t492;
    *(uint8_t*)0x7fff001fed36 = t493;
    *(uint8_t*)0x7fff001fed35 = t494;
    *(uint8_t*)0x7fff001fed34 = t495;
    *(uint8_t*)0x7fff001fed33 = t496;
    *(uint8_t*)0x7fff001fed32 = t497;
    *(uint8_t*)0x7fff001fed31 = t498;
    *(uint64_t*)0x7fff001fed30 = v3046;

    // 0x140d6f477: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x140d6f48b: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fed37 = t485;
    *(uint8_t*)0x7fff001fed36 = t486;
    *(uint8_t*)0x7fff001fed35 = t487;
    *(uint8_t*)0x7fff001fed34 = t488;
    *(uint8_t*)0x7fff001fed33 = t489;
    *(uint8_t*)0x7fff001fed32 = t490;
    *(uint8_t*)0x7fff001fed31 = t491;
    *(uint64_t*)0x7fff001fed30 = v3033;

    // 0x140d6f4c9: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x140d6f4e4: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed30 = v3262;

    // 0x140d6f516: cmp ebx, 0x48
    *(bytes<0>*)<sym> = 0x39000;

    // 0x140d6f535: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x1de39e;

    // 0x140d6f564: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x140d6f5aa: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140d6f5dd: mov qword ptr [r14 + rbx], r10
    *(uint64_t*)0x7fff001fed30 = v3592;

    // 0x140d6f5ed: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x50;

    // 0x140d6f600: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d6f62d: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v3726;

    // 0x140d6f637: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3318;

    // 0x140d6f642: cmp edx, 0x58
    *(bytes<0>*)<sym> = 0x39000;

    // 0x140d6f659: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x1de39e;

    // 0x140d6f683: cmp edi, 0x60
    *(bytes<0>*)<sym> = 0x39000;

    // 0x140d6f698: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x1de39e;

    // 0x140d6f6ce: cmp rax, 0x20
    *(bytes<0>*)<sym> = t506;

    // 0x140d6f6d2: adc r11d, 0
    *(bytes<0>*)<sym> = t507;

    // 0x140d6f6da: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4007;

    // 0x140d6f775: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4078;

    // 0x140d6f7a8: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4185;

    // 0x140d6f807: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa041dba81ede9d6e;

    // 0x140d6f835: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4407;

    // 0x140d6f83c: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4392;

    // 0x140d6f844: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v4437;

    // 0x140d6f85c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t508;
    *(uint8_t*)0x7fff001fed9e = t509;
    *(uint8_t*)0x7fff001fed9d = t510;
    *(uint8_t*)0x7fff001fed9c = t511;
    *(uint8_t*)0x7fff001fed9b = t512;
    *(uint8_t*)0x7fff001fed9a = t513;
    *(uint8_t*)0x7fff001fed99 = t514;
    *(uint64_t*)0x7fff001fed98 = v4472;

    // 0x140d6f88c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf7a0c83f6b222840;

    // 0x140d6f896: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4546;

    // 0x140d6f8c6: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v4608;

    // 0x140d6f8e4: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4654;

    // 0x140d6f8f5: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4671;

    // 0x140d6f911: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4702;

    // 0x140d6f979: mov dword ptr [rbp - 0x80], ebx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140d6f989: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d6f98f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x15a6aa0;

    // 0x140d6f9eb: cmp qword ptr [rbp - 0x28], r15
    *(bytes<0>*)<sym> = v4702;

    // 0x140d6fa01: mov qword ptr [r14 + rcx], r9
    *(uint64_t*)0x7fff001fed30 = v5043;

    // 0x140d6fa05: cmp rsi, r15
    *(bytes<0>*)<sym> = v4755;

    // 0x140d6fa20: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d6fa2e: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d6fa41: cmp r13d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x1629eaa;

    // 0x140d6fa64: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5237;

    // 0x140d6fbb7: mov qword ptr [r10 + rcx - 0x60], rdi
    *(uint64_t*)0x7fff001fed30 = v5341;

    // 0x140d6fbd3: cmp r8, rax
    *(bytes<0>*)<sym> = t515;

    // 0x140d6fc00: and r14d, ebx
    *(bytes<0>*)<sym> = t516;

    // 0x140d6fc12: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v5733;

    // 0x140d6fc24: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5755;

    // 0x140d6fc45: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5800;

    // 0x140d6fc57: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t517;
    *(uint8_t*)0x7fff001fedde = t518;
    *(uint8_t*)0x7fff001feddd = t519;
    *(uint8_t*)0x7fff001feddc = t520;
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint64_t*)0x7fff001fedd8 = v5819;

    // 0x140d6fd39: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6086;

    // 0x140d6fd83: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd302bace33c7044e;

    // 0x140d6fd97: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6193;

    // 0x140d6fdca: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v6264;

    // 0x140d6fe1b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t524;
    *(uint8_t*)0x7fff001fee0e = t525;
    *(uint8_t*)0x7fff001fee0d = t526;
    *(uint8_t*)0x7fff001fee0c = t527;
    *(uint8_t*)0x7fff001fee0b = t528;
    *(uint8_t*)0x7fff001fee0a = t529;
    *(uint8_t*)0x7fff001fee09 = t530;
    *(uint64_t*)0x7fff001fee08 = v6356;

    // 0x140d6febf: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v6545;

    // 0x140d6ff0c: cmp r12, rcx
    *(bytes<0>*)<sym> = t531;

    // 0x140d6ff3e: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v6697;

    // 0x140d6ff4c: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t532;
    *(uint8_t*)0x7fff001fedb6 = t533;
    *(uint8_t*)0x7fff001fedb5 = t534;
    *(uint8_t*)0x7fff001fedb4 = t535;
    *(uint8_t*)0x7fff001fedb3 = t536;
    *(uint8_t*)0x7fff001fedb2 = t537;
    *(uint8_t*)0x7fff001fedb1 = t538;
    *(uint64_t*)0x7fff001fedb0 = v6726;

    // 0x140d6ff8e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t539;
    *(uint8_t*)0x7fff001fee26 = t540;
    *(uint8_t*)0x7fff001fee25 = t541;
    *(uint8_t*)0x7fff001fee24 = t542;
    *(uint8_t*)0x7fff001fee23 = t543;
    *(uint8_t*)0x7fff001fee22 = t544;
    *(uint8_t*)0x7fff001fee21 = t545;
    *(uint64_t*)0x7fff001fee20 = v6834;

    // 0x140d70000: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xffffffa0a2f477c2;

    // 0x140d70009: cmp r9, r8
    *(bytes<0>*)<sym> = 0x104606780;

    // 0x140d700a7: cmp r12, rbx
    *(bytes<0>*)<sym> = 0x1e3bfc800000;

    // 0x140d700ae: cmp rdi, rbx
    *(bytes<0>*)<sym> = 0x1a2054800000;

    // 0x140d70133: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7379;

    // 0x140d70163: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7433;

    // 0x140d70175: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = t546;
    *(uint8_t*)0x7fff001fee46 = t547;
    *(uint8_t*)0x7fff001fee45 = t548;
    *(uint8_t*)0x7fff001fee44 = t549;
    *(uint8_t*)0x7fff001fee43 = t550;
    *(uint8_t*)0x7fff001fee42 = t551;
    *(uint8_t*)0x7fff001fee41 = t552;
    *(uint64_t*)0x7fff001fee40 = v7467;

    // 0x140d70178: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t553;
    *(uint8_t*)0x7fff001fee4e = t554;
    *(uint8_t*)0x7fff001fee4d = t555;
    *(uint8_t*)0x7fff001fee4c = t556;
    *(uint8_t*)0x7fff001fee4b = t557;
    *(uint8_t*)0x7fff001fee4a = t558;
    *(uint8_t*)0x7fff001fee49 = t559;
    *(uint64_t*)0x7fff001fee48 = v7457;

    // 0x140d701cd: mov qword ptr [r15 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t560;
    *(uint8_t*)0x7fff001fee76 = t561;
    *(uint8_t*)0x7fff001fee75 = t562;
    *(uint8_t*)0x7fff001fee74 = t563;
    *(uint8_t*)0x7fff001fee73 = t564;
    *(uint8_t*)0x7fff001fee72 = t565;
    *(uint8_t*)0x7fff001fee71 = t566;
    *(uint64_t*)0x7fff001fee70 = v7615;

    // 0x140d70217: mov qword ptr [r15 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t567;
    *(uint8_t*)0x7fff001feece = t568;
    *(uint8_t*)0x7fff001feecd = t569;
    *(uint8_t*)0x7fff001feecc = t570;
    *(uint8_t*)0x7fff001feecb = t571;
    *(uint8_t*)0x7fff001feeca = t572;
    *(uint8_t*)0x7fff001feec9 = t573;
    *(uint64_t*)0x7fff001feec8 = v7721;

    // 0x140d702f8: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xfffffe7c90ef6375;

    // 0x140d7033f: mov qword ptr [r15 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8050;

    // 0x140d70401: mov qword ptr [r15 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v8275;

    // 0x140d70451: mov qword ptr [r15 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t574;
    *(uint8_t*)0x7fff001fef96 = t575;
    *(uint8_t*)0x7fff001fef95 = t576;
    *(uint8_t*)0x7fff001fef94 = t577;
    *(uint8_t*)0x7fff001fef93 = t578;
    *(uint8_t*)0x7fff001fef92 = t579;
    *(uint8_t*)0x7fff001fef91 = t580;
    *(uint64_t*)0x7fff001fef90 = v8368;

    // 0x140d70497: mov qword ptr [r15 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t581;
    *(uint8_t*)0x7fff001fef9e = t582;
    *(uint8_t*)0x7fff001fef9d = t583;
    *(uint8_t*)0x7fff001fef9c = t584;
    *(uint8_t*)0x7fff001fef9b = t585;
    *(uint8_t*)0x7fff001fef9a = t586;
    *(uint8_t*)0x7fff001fef99 = t587;
    *(uint64_t*)0x7fff001fef98 = v8450;

    // 0x140d704e9: and r8d, 0x162c43
    *(bytes<0>*)<sym> = t588;

    // 0x140d704f0: cmp rsi, rdx
    *(bytes<0>*)<sym> = t589;

    // 0x140d704f3: adc edi, 0
    *(bytes<0>*)<sym> = t590;

    // 0x140d704f9: cmp rsi, rcx
    *(bytes<0>*)<sym> = t591;

    // 0x140d704fc: sbb edi, r8d
    *(bytes<0>*)<sym> = t592;

    // 0x140d704ff: add edi, 0x4b1621
    *(bytes<0>*)<sym> = t593;

    // 0x140d70560: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t594;
    *(uint8_t*)0x7fff001fefb6 = t595;
    *(uint8_t*)0x7fff001fefb5 = t596;
    *(uint8_t*)0x7fff001fefb4 = t597;
    *(uint8_t*)0x7fff001fefb3 = t598;
    *(uint8_t*)0x7fff001fefb2 = t599;
    *(uint8_t*)0x7fff001fefb1 = t600;
    *(uint64_t*)0x7fff001fefb0 = v8730;

    // 0x140d705e7: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8889;

    // 0x140d70626: mov qword ptr [r15 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8957;

    // 0x140d70642: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t601;
    *(uint8_t*)0x7fff001fefee = t602;
    *(uint8_t*)0x7fff001fefed = t603;
    *(uint8_t*)0x7fff001fefec = t604;
    *(uint8_t*)0x7fff001fefeb = t605;
    *(uint8_t*)0x7fff001fefea = t606;
    *(uint8_t*)0x7fff001fefe9 = t607;
    *(uint64_t*)0x7fff001fefe8 = v8988;

    // 0x1410fbf06: push rbp
    *(uint8_t*)0x7fff001fee37 = t608;
    *(uint8_t*)0x7fff001fee36 = t609;
    *(uint8_t*)0x7fff001fee35 = t610;
    *(uint8_t*)0x7fff001fee34 = t611;
    *(uint8_t*)0x7fff001fee33 = t612;
    *(uint8_t*)0x7fff001fee32 = t613;
    *(uint8_t*)0x7fff001fee31 = t614;
    *(uint64_t*)0x7fff001fee30 = v9209;

    // 0x1410fbf38: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1b363265696037f9;

    // 0x1410fbf4b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1b363265696037fa;

    // 0x1410fbf82: cmp r11, rax
    *(bytes<0>*)<sym> = 0xeaf8f1e6b5457de4;

    // 0x1410fbfbd: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xb1aa71f385bc4fe1;

    // 0x1410fbfc0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1410fbfd0: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xb1aa71f385bc4fe2;

    // 0x1410fc001: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v9344;

    // 0x1410fc00e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9481;

    // 0x1410fc071: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v9313;

    // 0x1410fc088: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v9378;

    // 0x1410fc0bb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v9413;

    // 0x1410fc0cc: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v9716;

    // 0x1410fc11b: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v9813;

    // 0x1410fc122: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v9199;

    // 0x1410fc130: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v9238;

    // 0x1410fc1d7: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc1de: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc202: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9892;

    // 0x1410fc222: cmp r13, rsi
    *(bytes<0>*)<sym> = v9938;

    // 0x1410fc229: cmp r11, rsi
    *(bytes<0>*)<sym> = v9980;

    // 0x1410fc280: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc292: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc29c: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc2a9: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc2d6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x6f;
    *(uint8_t*)0x7fff001fed26 = 0x9b;
    *(uint8_t*)0x7fff001fed25 = 0x96;
    *(uint8_t*)0x7fff001fed24 = 0x7c;
    *(uint8_t*)0x7fff001fed23 = 0xcf;
    *(uint8_t*)0x7fff001fed22 = 0x4f;
    *(uint8_t*)0x7fff001fed21 = 0x29;
    *(uint64_t*)0x7fff001fed20 = v10471;

    // 0x1410fc33e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10590;

    // 0x1410fc3e5: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t615;
    *(uint8_t*)0x7fff001fed46 = t616;
    *(uint8_t*)0x7fff001fed45 = t617;
    *(uint8_t*)0x7fff001fed44 = t618;
    *(uint8_t*)0x7fff001fed43 = t619;
    *(uint8_t*)0x7fff001fed42 = t620;
    *(uint8_t*)0x7fff001fed41 = t621;
    *(uint64_t*)0x7fff001fed40 = v10617;

    // 0x1410fc42b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t622;
    *(uint8_t*)0x7fff001fed2e = t623;
    *(uint8_t*)0x7fff001fed2d = t624;
    *(uint8_t*)0x7fff001fed2c = t625;
    *(uint8_t*)0x7fff001fed2b = t626;
    *(uint8_t*)0x7fff001fed2a = t627;
    *(uint8_t*)0x7fff001fed29 = t628;
    *(uint64_t*)0x7fff001fed28 = v10862;

    // 0x1410fc481: cmp r9, rax
    *(bytes<0>*)<sym> = t629;

    // 0x1410fc48c: and eax, esi
    *(bytes<0>*)<sym> = t630;

    // 0x1410fc491: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t631;
    *(uint8_t*)0x7fff001fed96 = t632;
    *(uint8_t*)0x7fff001fed95 = t633;
    *(uint8_t*)0x7fff001fed94 = t634;
    *(uint8_t*)0x7fff001fed93 = t635;
    *(uint8_t*)0x7fff001fed92 = t636;
    *(uint8_t*)0x7fff001fed91 = t637;
    *(uint64_t*)0x7fff001fed90 = v10979;

    // 0x1410fc511: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xea;
    *(uint8_t*)0x7fff001fed56 = 0x1;
    *(uint8_t*)0x7fff001fed55 = 0xab;
    *(uint8_t*)0x7fff001fed54 = 0xfd;
    *(uint8_t*)0x7fff001fed53 = 0x28;
    *(uint8_t*)0x7fff001fed52 = 0x10;
    *(uint8_t*)0x7fff001fed51 = 0xe8;
    *(uint64_t*)0x7fff001fed50 = v11116;

    // 0x1410fc554: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x83;
    *(uint8_t*)0x7fff001fedf6 = 0x88;
    *(uint8_t*)0x7fff001fedf5 = 0x67;
    *(uint8_t*)0x7fff001fedf4 = 0xfa;
    *(uint8_t*)0x7fff001fedf3 = 0x57;
    *(uint8_t*)0x7fff001fedf2 = 0x46;
    *(uint8_t*)0x7fff001fedf1 = 0xde;
    *(uint64_t*)0x7fff001fedf0 = v11196;

    // 0x1410fc575: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11239;

    // 0x1410fc5c8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x78;
    *(uint8_t*)0x7fff001fed5e = 0x85;
    *(uint8_t*)0x7fff001fed5d = 0x8a;
    *(uint8_t*)0x7fff001fed5c = 0xa9;
    *(uint8_t*)0x7fff001fed5b = 0xcd;
    *(uint8_t*)0x7fff001fed5a = 0xf1;
    *(uint8_t*)0x7fff001fed59 = 0x37;
    *(uint64_t*)0x7fff001fed58 = v11334;

    // 0x1410fc5e0: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11358;

    // 0x1410fc610: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x40;
    *(uint8_t*)0x7fff001fed36 = 0x2;
    *(uint8_t*)0x7fff001fed35 = 0x92;
    *(uint8_t*)0x7fff001fed34 = 0xb4;
    *(uint8_t*)0x7fff001fed33 = 0xc;
    *(uint8_t*)0x7fff001fed32 = 0xc2;
    *(uint8_t*)0x7fff001fed31 = 0xfa;
    *(uint64_t*)0x7fff001fed30 = v11427;

    // 0x1410fc6e9: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xa4;

    // 0x1410fc705: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11708;

    // 0x1410fc720: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t638;
    *(uint8_t*)0x7fff001fedb6 = t639;
    *(uint8_t*)0x7fff001fedb5 = t640;
    *(uint8_t*)0x7fff001fedb4 = t641;
    *(uint8_t*)0x7fff001fedb3 = t642;
    *(uint8_t*)0x7fff001fedb2 = t643;
    *(uint8_t*)0x7fff001fedb1 = t644;
    *(uint64_t*)0x7fff001fedb0 = v11473;

    // 0x1410fc759: cmp r8, rcx
    *(bytes<0>*)<sym> = t645;

    // 0x1410fc78b: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11873;

    // 0x1410fc799: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t646;
    *(uint8_t*)0x7fff001fed3e = t647;
    *(uint8_t*)0x7fff001fed3d = t648;
    *(uint8_t*)0x7fff001fed3c = t649;
    *(uint8_t*)0x7fff001fed3b = t650;
    *(uint8_t*)0x7fff001fed3a = t651;
    *(uint8_t*)0x7fff001fed39 = t652;
    *(uint64_t*)0x7fff001fed38 = v11902;

    // 0x1410fc7a9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t653;
    *(uint8_t*)0x7fff001fed86 = t654;
    *(uint8_t*)0x7fff001fed85 = t655;
    *(uint8_t*)0x7fff001fed84 = t656;
    *(uint8_t*)0x7fff001fed83 = t657;
    *(uint8_t*)0x7fff001fed82 = t658;
    *(uint8_t*)0x7fff001fed81 = t659;
    *(uint64_t*)0x7fff001fed80 = v11527;

    // 0x1410fc7b6: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11725;

    // 0x1410fc87c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12163;

    // 0x1410fc8a4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12209;

    // 0x1410fc8b9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t660;
    *(uint8_t*)0x7fff001fee16 = t661;
    *(uint8_t*)0x7fff001fee15 = t662;
    *(uint8_t*)0x7fff001fee14 = t663;
    *(uint8_t*)0x7fff001fee13 = t664;
    *(uint8_t*)0x7fff001fee12 = t665;
    *(uint8_t*)0x7fff001fee11 = t666;
    *(uint64_t*)0x7fff001fee10 = v12235;

    // 0x1410fc8c5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t667;
    *(uint8_t*)0x7fff001fed6e = t668;
    *(uint8_t*)0x7fff001fed6d = t669;
    *(uint8_t*)0x7fff001fed6c = t670;
    *(uint8_t*)0x7fff001fed6b = t671;
    *(uint8_t*)0x7fff001fed6a = t672;
    *(uint8_t*)0x7fff001fed69 = t673;
    *(uint64_t*)0x7fff001fed68 = v12250;

    // 0x1410fc8d3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t674;
    *(uint8_t*)0x7fff001fed66 = t675;
    *(uint8_t*)0x7fff001fed65 = t676;
    *(uint8_t*)0x7fff001fed64 = t677;
    *(uint8_t*)0x7fff001fed63 = t678;
    *(uint8_t*)0x7fff001fed62 = t679;
    *(uint8_t*)0x7fff001fed61 = t680;
    *(uint64_t*)0x7fff001fed60 = v12263;

    // 0x1410fc8e1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t681;
    *(uint8_t*)0x7fff001fee06 = t682;
    *(uint8_t*)0x7fff001fee05 = t683;
    *(uint8_t*)0x7fff001fee04 = t684;
    *(uint8_t*)0x7fff001fee03 = t685;
    *(uint8_t*)0x7fff001fee02 = t686;
    *(uint8_t*)0x7fff001fee01 = t687;
    *(uint64_t*)0x7fff001fee00 = v12276;

    // 0x1410fc8ec: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t688;
    *(uint8_t*)0x7fff001fed4e = t689;
    *(uint8_t*)0x7fff001fed4d = t690;
    *(uint8_t*)0x7fff001fed4c = t691;
    *(uint8_t*)0x7fff001fed4b = t692;
    *(uint8_t*)0x7fff001fed4a = t693;
    *(uint8_t*)0x7fff001fed49 = t694;
    *(uint64_t*)0x7fff001fed48 = v12289;

    // 0x1410fc917: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12312;

    // 0x1410fc959: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12373;

    // 0x1410fc976: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3fc7a77c7822ade6;

    // 0x1410fc9b1: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0xb5;
    *(uint8_t*)0x7fff001fede6 = 0xe8;
    *(uint8_t*)0x7fff001fede5 = 0x3;
    *(uint8_t*)0x7fff001fede4 = 0x14;
    *(uint8_t*)0x7fff001fede3 = 0xf6;
    *(uint8_t*)0x7fff001fede2 = 0x19;
    *(uint8_t*)0x7fff001fede1 = 0x8e;
    *(uint64_t*)0x7fff001fede0 = v12490;

    // 0x1410fc9f8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t695;
    *(uint8_t*)0x7fff001fee1e = t696;
    *(uint8_t*)0x7fff001fee1d = t697;
    *(uint8_t*)0x7fff001fee1c = t698;
    *(uint8_t*)0x7fff001fee1b = t699;
    *(uint8_t*)0x7fff001fee1a = t700;
    *(uint8_t*)0x7fff001fee19 = t701;
    *(uint64_t*)0x7fff001fee18 = v12582;

    // 0x1410fcab4: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12432;

    // 0x1410fcb05: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12961;

    // 0x1410fcb1d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12999;

    // 0x1410fcb4c: mov qword ptr [rbx], r8
    *(uint8_t*)0x7fff001fee47 = t702;
    *(uint8_t*)0x7fff001fee46 = t703;
    *(uint8_t*)0x7fff001fee45 = t704;
    *(uint8_t*)0x7fff001fee44 = t705;
    *(uint8_t*)0x7fff001fee43 = t706;
    *(uint8_t*)0x7fff001fee42 = t707;
    *(uint8_t*)0x7fff001fee41 = t708;
    *(uint64_t*)0x7fff001fee40 = v13064;

    // 0x1410fcb4f: mov qword ptr [rbx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t709;
    *(uint8_t*)0x7fff001fee4e = t710;
    *(uint8_t*)0x7fff001fee4d = t711;
    *(uint8_t*)0x7fff001fee4c = t712;
    *(uint8_t*)0x7fff001fee4b = t713;
    *(uint8_t*)0x7fff001fee4a = t714;
    *(uint8_t*)0x7fff001fee49 = t715;
    *(uint64_t*)0x7fff001fee48 = v12896;

    // 0x1410fcb63: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13106;

    // 0x1410fcbbb: or ecx, eax
    *(bytes<0>*)<sym> = t716;

    // 0x1410fcbbd: cmp rsi, r11
    *(bytes<0>*)<sym> = v13193;

    // 0x1410fcbc0: adc r9d, eax
    *(bytes<0>*)<sym> = t717;

    // 0x1410fcbc6: cmp rsi, r15
    *(bytes<0>*)<sym> = t718;

    // 0x1410fcbc9: sbb r9d, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x1410fcbfa: or ecx, r11d
    *(bytes<0>*)<sym> = t720;

    // 0x1410fcbfd: cmp rsi, r12
    *(bytes<0>*)<sym> = v13296;

    // 0x1410fcc00: adc r15d, r11d
    *(bytes<0>*)<sym> = t721;

    // 0x1410fcc06: cmp rsi, rax
    *(bytes<0>*)<sym> = t722;

    // 0x1410fcc09: sbb r15d, ecx
    *(bytes<0>*)<sym> = t723;

    // 0x1410fcc0c: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t724;
    *(uint8_t*)0x7fff001fee76 = t725;
    *(uint8_t*)0x7fff001fee75 = t726;
    *(uint8_t*)0x7fff001fee74 = t727;
    *(uint8_t*)0x7fff001fee73 = t728;
    *(uint8_t*)0x7fff001fee72 = t729;
    *(uint8_t*)0x7fff001fee71 = t730;
    *(uint64_t*)0x7fff001fee70 = v13023;

    // 0x1410fcc58: or edi, esi
    *(bytes<0>*)<sym> = t731;

    // 0x1410fcc5a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fcc5d: adc r13d, esi
    *(bytes<0>*)<sym> = t731;

    // 0x1410fcc63: cmp rdx, r14
    *(bytes<0>*)<sym> = t732;

    // 0x1410fcc66: sbb r13d, edi
    *(bytes<0>*)<sym> = t733;

    // 0x1410fcc69: mov qword ptr [rbx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t734;
    *(uint8_t*)0x7fff001feece = t735;
    *(uint8_t*)0x7fff001feecd = t736;
    *(uint8_t*)0x7fff001feecc = t737;
    *(uint8_t*)0x7fff001feecb = t738;
    *(uint8_t*)0x7fff001feeca = t739;
    *(uint8_t*)0x7fff001feec9 = t740;
    *(uint64_t*)0x7fff001feec8 = v13153;

    // 0x1410fcc8b: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t741;
    *(uint8_t*)0x7fff001fef2e = t742;
    *(uint8_t*)0x7fff001fef2d = t743;
    *(uint8_t*)0x7fff001fef2c = t744;
    *(uint8_t*)0x7fff001fef2b = t745;
    *(uint8_t*)0x7fff001fef2a = t746;
    *(uint8_t*)0x7fff001fef29 = t747;
    *(uint64_t*)0x7fff001fef28 = v13573;

    // 0x1410fcd8c: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13809;

    // 0x1410fcdb6: mov qword ptr [rdx + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t748;
    *(uint8_t*)0x7fff001fef96 = t749;
    *(uint8_t*)0x7fff001fef95 = t750;
    *(uint8_t*)0x7fff001fef94 = t751;
    *(uint8_t*)0x7fff001fef93 = t752;
    *(uint8_t*)0x7fff001fef92 = t753;
    *(uint8_t*)0x7fff001fef91 = t754;
    *(uint64_t*)0x7fff001fef90 = v13853;

    // 0x1410fcdc0: mov qword ptr [rdx + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t755;
    *(uint8_t*)0x7fff001fef9e = t756;
    *(uint8_t*)0x7fff001fef9d = t757;
    *(uint8_t*)0x7fff001fef9c = t758;
    *(uint8_t*)0x7fff001fef9b = t759;
    *(uint8_t*)0x7fff001fef9a = t760;
    *(uint8_t*)0x7fff001fef99 = t761;
    *(uint64_t*)0x7fff001fef98 = v13868;

    // 0x1410fcdce: and eax, r11d
    *(bytes<0>*)<sym> = t762;

    // 0x1410fcde3: and eax, ecx
    *(bytes<0>*)<sym> = t763;

    // 0x1410fcdf3: and eax, 1
    *(bytes<0>*)<sym> = t764;

    // 0x1410fce04: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t765;
    *(uint8_t*)0x7fff001fefb6 = t766;
    *(uint8_t*)0x7fff001fefb5 = t767;
    *(uint8_t*)0x7fff001fefb4 = t768;
    *(uint8_t*)0x7fff001fefb3 = t769;
    *(uint8_t*)0x7fff001fefb2 = t770;
    *(uint8_t*)0x7fff001fefb1 = t771;
    *(uint64_t*)0x7fff001fefb0 = v13962;

    // 0x1410fce4a: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14047;

    // 0x1410fce86: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t772;
    *(uint8_t*)0x7fff001fefe6 = t773;
    *(uint8_t*)0x7fff001fefe5 = t774;
    *(uint8_t*)0x7fff001fefe4 = t775;
    *(uint8_t*)0x7fff001fefe3 = t776;
    *(uint8_t*)0x7fff001fefe2 = t777;
    *(uint8_t*)0x7fff001fefe1 = t778;
    *(uint64_t*)0x7fff001fefe0 = v14112;

    // 0x140451a3d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x140451a42;

    // 0x140451a4a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x140451a4e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t779;
    *(uint8_t*)0x7fff001feff6 = t780;
    *(uint8_t*)0x7fff001feff5 = t781;
    *(uint8_t*)0x7fff001feff4 = t782;
    *(uint8_t*)0x7fff001feff3 = t783;
    *(uint8_t*)0x7fff001feff2 = t784;
    *(uint8_t*)0x7fff001feff1 = t785;
    *(uint64_t*)0x7fff001feff0 = v14335;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t786;
    *(uint8_t*)0x7fff001fefee = t787;
    *(uint8_t*)0x7fff001fefed = t788;
    *(uint8_t*)0x7fff001fefec = t789;
    *(uint8_t*)0x7fff001fefeb = t790;
    *(uint8_t*)0x7fff001fefea = t791;
    *(uint8_t*)0x7fff001fefe9 = t792;
    *(uint64_t*)0x7fff001fefe8 = v14343;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t793;
    *(uint8_t*)0x7fff001fefe6 = t794;
    *(uint8_t*)0x7fff001fefe5 = t795;
    *(uint8_t*)0x7fff001fefe4 = t796;
    *(uint8_t*)0x7fff001fefe3 = t797;
    *(uint8_t*)0x7fff001fefe2 = t798;
    *(uint8_t*)0x7fff001fefe1 = t799;
    *(uint64_t*)0x7fff001fefe0 = v14375;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t800;
    *(uint8_t*)0x7fff001fefde = t801;
    *(uint8_t*)0x7fff001fefdd = t802;
    *(uint8_t*)0x7fff001fefdc = t803;
    *(uint8_t*)0x7fff001fefdb = t804;
    *(uint8_t*)0x7fff001fefda = t805;
    *(uint8_t*)0x7fff001fefd9 = t806;
    *(uint64_t*)0x7fff001fefd8 = v14373;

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
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;
```
