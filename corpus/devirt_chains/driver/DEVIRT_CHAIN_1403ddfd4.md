# Devirtualized pseudocode — chain driver_1403ddfd4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ddfd4` |
| seed | `0x8861daa7575b06ac` |
| insns_emulated | `4000` |
| expected_insns | `1075` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1811 |
| raw mem_writes | 5791 |
| stmts after lifting | 7602 |
| constant-only writes before fold | 5880 |
| constant-only writes after fold  | 5880 |
| byte-stores coalesced | 4168 |
| stmts killed by DCE | 5247 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255a4
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2864)
    t2 = zext<?>(v2876)
    t3 = (v2926 * v2877)
    t4 = (v2969 + v2934)
    t5 = (v3599 * v3482)
    t6 = (v3534 + v3627)
    t7 = (v3779 * v2877)
    t8 = (v3791 + v3787)
    t9 = (v3799 - v3807)
   t10 = (v3819 + v3811)
   t11 = (v4536 * v4544)
   t12 = (v4562 + v4546)
   t13 = (v4570 - v4580)
   t14 = (v4592 + v4584)
   t15 = (v4776 * v4544)
   t16 = (v4784 + v4792)
   t17 = (v4796 - v4804)
   t18 = (v4816 + v4808)
   t19 = (v4939 * v4544)
   t20 = (v4947 + v4955)
   t21 = (v4959 - v4967)
   t22 = (v4998 + v4990)
   t23 = (v5277 ^ v5273)
   t24 = (v5279 * v5273)
   t25 = (v5290 >> 0x3c)
   t26 = (v5299 >> 0x20)
   t27 = (v5301 >> (zext<64>(extract<7:0>(v5292)) & 0x3f))
   t28 = (v5308 ^ v5286)
   t29 = (v5315 * v5273)
   t30 = (v5328 ^ v5326)
   t31 = (v5330 * v5326)
   t32 = (v5341 >> 0x3c)
   t33 = (v5350 >> 0x20)
   t34 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
   t35 = (v5359 ^ v5337)
   t36 = (v5366 * v5326)
   t37 = (v5373 ^ v5322)
   t38 = (v5384 ^ v5377)
   t39 = (v5395 ^ v5393)
   t40 = (v5397 * v5393)
   t41 = (v5408 >> 0x3c)
   t42 = (v5417 >> 0x20)
   t43 = (v5419 >> (zext<64>(extract<7:0>(v5410)) & 0x3f))
   t44 = (v5426 ^ v5404)
   t45 = (v5433 * v5393)
   t46 = (v5440 ^ v5322)
   t47 = (v5451 ^ v5444)
   t48 = (v5453 | v5386)
   t49 = concat(extract<63:8>(v5444), ((v5499 == 1) ? 0x1 : 0x0))
   t50 = (v5505 ^ v5503)
   t51 = (v5507 * v5503)
   t52 = (v5518 >> 0x3c)
   t53 = (v5527 >> 0x20)
   t54 = (v5529 >> (zext<64>(extract<7:0>(v5520)) & 0x3f))
   t55 = (v5536 ^ v5514)
   t56 = (v5543 * v5503)
   t57 = concat(0x0, (0x1 & ((v5499 == 1) ? 0x1 : 0x0)))
   t58 = (v5550 ^ v5322)
   t59 = concat(0x0, ((v5576 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v5583)
   t61 = zext<?>(v5586)
   t62 = (v5609 ^ v5607)
   t63 = (v5611 * v5607)
   t64 = (v5622 >> 0x3c)
   t65 = (v5631 >> 0x20)
   t66 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
   t67 = (v5640 ^ v5618)
   t68 = (v5647 * v5607)
   t69 = (v5654 ^ v5322)
   t70 = (v5658 - v5665)
   t71 = (v5681 + v5673)
   t72 = (v5693 ^ v5691)
   t73 = (v5695 * v5691)
   t74 = (v5706 >> 0x3c)
   t75 = (v5715 >> 0x20)
   t76 = (v5717 >> (zext<64>(extract<7:0>(v5708)) & 0x3f))
   t77 = (v5724 ^ v5702)
   t78 = (v5740 ^ v5738)
   t79 = (v5742 * v5738)
   t80 = (v5753 >> 0x3c)
   t81 = (v5762 >> 0x20)
   t82 = (v5764 >> (zext<64>(extract<7:0>(v5755)) & 0x3f))
   t83 = (v5731 * v5691)
   t84 = (v5771 ^ v5749)
   t85 = (v5782 * v5738)
   t86 = (v5789 ^ v5778)
   t87 = (v5802 ^ v5800)
   t88 = (v5804 * v5800)
   t89 = (v5815 >> 0x3c)
   t90 = (v5824 >> 0x20)
   t91 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
   t92 = (v5840 ^ v5793)
   t93 = (v5833 ^ v5811)
   t94 = (v5849 * v5800)
   t95 = (v5856 ^ v5778)
   t96 = (v5867 ^ v5860)
   t97 = (v5869 | v5842)
   t98 = (v5275 ^ v5896)
   t99 = (v5898 * v5896)
  t100 = (v5909 >> 0x3c)
  t101 = (v5918 >> 0x20)
  t102 = (v5920 >> (zext<64>(extract<7:0>(v5911)) & 0x3f))
  t103 = (v5927 ^ v5905)
  t104 = (v5934 * v5896)
  t105 = (v5941 ^ v5778)
  t106 = (v5683 * v5594)
  t107 = (v5956 ^ v5945)
  t108 = concat(0x0, ((v5970 == 1) ? 0x1 : 0x0))
  t109 = (v5965 | v5883)
  t110 = concat(0x0, ((v5990 == 0) ? 0x1 : 0x0))
  t111 = (v5952 + v5665)
  t112 = zext<?>(v6006)
  t113 = (v6114 - v5996)
  t114 = (v6116 * v6014)
  t115 = (v5996 + v6124)
  t116 = (v6130 - v6128)
  t117 = (v6140 + v6132)
  t118 = -(v6128)
  t119 = (v6335 - v6343)
  t120 = (v6368 + v6360)
  t121 = (v5996 + v3376)
  t122 = (v6504 + v6124)
  t123 = (v6512 + v6343)
  t124 = (v6544 + v6536)
  t125 = (v6554 + v6528)
  t126 = (v6556 + 0x6f51d)
  t127 = (v6613 | v5462)
  t128 = (v6624 * v6626)
  t129 = (v6606 | v6615)
  t130 = (v6632 * v6626)
  t131 = (v6658 * v6656)
  t132 = (v6660 + v6628)
  t133 = (v6652 * v6622)
  t134 = (v6676 * v6626)
  t135 = (v6626 * v6656)
  t136 = (v6672 + v6678)
  t137 = (v6688 * v6696)
  t138 = (v6664 + v6698)
  t139 = (v6738 - v6698)
  t140 = (v6756 + v6740)
  t141 = (v6702 + v6768)
  t142 = (v6748 + v6740)
  t143 = (v6780 - v6768)
  t144 = (v6740 - v6768)
  t145 = (v6860 - v6862)
  t146 = (v6914 + v6862)
  t147 = (v6979 | v6972)
  t148 = (v6986 | v6766)
  t149 = (v7011 * v6993)
  t150 = (v7017 + v7013)
  t151 = (v7019 * v3428)
  t152 = zext<?>(v7035)
  t153 = zext<?>(v7043)
  t154 = zext<?>(v7065)
  t155 = (v7096 >> 0x1a)
  t156 = zext<?>(v7105)
  t157 = zext<?>(v7108)
  t158 = concat(0x0, (((~(v7125) & ~(v7129)) == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, (((~(v7142) & ~(v7146)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v7167)
  t161 = zext<?>(v7178)
  t162 = zext<?>(v7186)
  t163 = zext<?>(v7195)
  t164 = zext<?>(v7204)
  t165 = (v7196 << 0x1a)
  t166 = (v7235 >> 0x34)
  t167 = zext<?>(v7248)
  t168 = concat(0x0, (((~(v7265) & ~(v7269)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v7273)
  t170 = concat(0x0, ((v7294 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v7298)
  t172 = zext<?>(v7306)
  t173 = concat(0x0, (((~(v7323) & ~(v7327)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7396)
  t175 = zext<?>(v7405)
  t176 = concat(0x0, ((v7426 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7430)
  t178 = zext<?>(v7438)
  t179 = zext<?>(v7446)
  t180 = zext<?>(v7457)
  t181 = zext<?>(v7466)
  t182 = zext<?>(v7475)
  t183 = (v7486 & v7219)
  t184 = (v7484 << 0x34)
  t185 = (v7488 | v7495)
  t186 = (v7509 - v7502)
  t187 = (v7521 + v7502)
  t188 = -(v7544)
  t189 = (v7556 + v7544)
  t190 = (v7579 * v7581)
  t191 = (v7587 + v7583)
  t192 = (v7589 * v3469)
  t193 = (v7614 * v7621)
  t194 = (v7643 * v7645)
  t195 = (v7629 * v7621)
  t196 = -(v7647)
  t197 = (v7657 + v7651)
  t198 = (v7681 | v7688)
  t199 = (v7690 * v7667)
  t200 = (v7703 + v3627)
  t201 = (v7635 + v7665)
  t202 = (v7710 - v7665)
  t203 = (v7718 + v7697)
  t204 = (v7726 - v7697)
  t205 = (v7750 + v7742)
  t206 = (v7785 * v7581)
  t207 = (v7791 + v7787)
  t208 = (v7793 * v3497)
  t209 = (v7816 - v7621)
  t210 = concat(0x0, ((v7839 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7845)
  t212 = (v7853 | v7688)
  t213 = (v7860 * v7818)
  t214 = -(v7871)
  t215 = (v7871 + v7867)
  t216 = (v7875 - v7867)
  t217 = (v7818 - v7867)
  t218 = (v8063 * v7645)
  t219 = -(v8071)
  t220 = (v8083 + v8075)
  t221 = (v8085 * v7675)
  t222 = (v8075 - v8093)
  t223 = (v8097 - v8105)
  t224 = (v8117 + v8109)
  t225 = (v8137 + v8131)
  t226 = (v8157 + v8071)
  t227 = (v8165 + v8093)
  t228 = (v8173 + v8105)
  t229 = (v8197 + v7331)
  t230 = (v8213 + v8205)
  t231 = (v10000 ^ v9996)
  t232 = (v10002 * v9996)
  t233 = (v10013 >> 0x3c)
  t234 = (v10022 >> 0x20)
  t235 = (v10024 >> (zext<64>(extract<7:0>(v10015)) & 0x3f))
  t236 = (v10031 ^ v10009)
  t237 = (v10045 ^ v10049)
  t238 = (v10051 * v10049)
  t239 = (v10062 >> 0x3c)
  t240 = (v10071 >> 0x20)
  t241 = (v10073 >> (zext<64>(extract<7:0>(v10064)) & 0x3f))
  t242 = (v10038 * v9996)
  t243 = (v10080 ^ v10058)
  t244 = (v10091 * v10049)
  t245 = (v10098 ^ v10087)
  t246 = (v10109 ^ v10111)
  t247 = (v10113 * v10111)
  t248 = (v10124 >> 0x3c)
  t249 = (v10133 >> 0x20)
  t250 = (v10135 >> (zext<64>(extract<7:0>(v10126)) & 0x3f))
  t251 = (v10149 ^ v10102)
  t252 = (v10142 ^ v10120)
  t253 = (v10158 * v10111)
  t254 = (v10165 ^ v10087)
  t255 = (v10176 ^ v10169)
  t256 = (v10178 | v10151)
  t257 = concat(extract<63:8>(v10225), ((v10230 == 1) ? 0x1 : 0x0))
  t258 = concat(extract<63:8>(v10225), 0x0)
  t259 = (v10241 ^ v10243)
  t260 = (v10245 * v10243)
  t261 = (v10256 >> 0x3c)
  t262 = (v10265 >> 0x20)
  t263 = (v10267 >> (zext<64>(extract<7:0>(v10258)) & 0x3f))
  t264 = (v10274 ^ v10252)
  t265 = (v10281 * v10243)
  t266 = (v10288 ^ v10087)
  t267 = concat(0x0, ((v10314 == 1) ? 0x1 : 0x0))
  t268 = (v10320 ^ v10322)
  t269 = (v10324 * v10322)
  t270 = (v10335 >> 0x3c)
  t271 = (v10344 >> 0x20)
  t272 = (v10346 >> (zext<64>(extract<7:0>(v10337)) & 0x3f))
  t273 = (v10353 ^ v10331)
  t274 = (v10382 * v10322)
  t275 = (v10389 ^ v10087)
  t276 = (v10429 ^ v10431)
  t277 = (v10433 * v10431)
  t278 = (v10444 >> 0x3c)
  t279 = (v10453 >> 0x20)
  t280 = (v10455 >> (zext<64>(extract<7:0>(v10446)) & 0x3f))
  t281 = (v10469 + v10421)
  t282 = (v10462 ^ v10440)
  t283 = (v10479 * v10431)
  t284 = (v10490 ^ v10492)
  t285 = (v10494 * v10492)
  t286 = (v10505 >> 0x3c)
  t287 = (v10514 >> 0x20)
  t288 = (v10516 >> (zext<64>(extract<7:0>(v10507)) & 0x3f))
  t289 = (v10523 ^ v10501)
  t290 = (v10530 * v10492)
  t291 = (v10486 ^ v10537)
  t292 = (v10548 ^ v10541)
  t293 = (v10557 ^ v10559)
  t294 = (v10561 * v10559)
  t295 = (v10572 >> 0x3c)
  t296 = (v10581 >> 0x20)
  t297 = (v10583 >> (zext<64>(extract<7:0>(v10574)) & 0x3f))
  t298 = (v10590 ^ v10568)
  t299 = (v10597 * v10559)
  t300 = (v10604 ^ v10537)
  t301 = (v10615 ^ v10608)
  t302 = (v10617 | v10550)
  t303 = concat(extract<63:8>(v10550), ((v10681 == 1) ? 0x1 : 0x0))
  t304 = (v10685 ^ v10689)
  t305 = (v10691 * v10689)
  t306 = (v10702 >> 0x3c)
  t307 = (v10711 >> 0x20)
  t308 = (v10713 >> (zext<64>(extract<7:0>(v10704)) & 0x3f))
  t309 = concat(extract<63:8>(v10550), 0x0)
  t310 = (v10720 ^ v10698)
  t311 = (v10734 * v10689)
  t312 = (v10741 ^ v10537)
  t313 = concat(0x0, ((v10767 == 1) ? 0x1 : 0x0))
  t314 = (v10687 ^ v10771)
  t315 = (v10773 * v10771)
  t316 = (v10784 >> 0x3c)
  t317 = (v10793 >> 0x20)
  t318 = (v10795 >> (zext<64>(extract<7:0>(v10786)) & 0x3f))
  t319 = (v10802 ^ v10780)
  t320 = (v10818 * v10771)
  t321 = (v10825 ^ v10537)
  t322 = (v10868 + v10860)
  t323 = (v10894 + v10886)
  t324 = (v11089 ^ v8467)
  t325 = (v11226 - v11228)
  t326 = (v11230 + v11219)
  t327 = (v11246 - v11228)
  t328 = (v11293 + v11285)
  t329 = (v11326 * v11328)
  t330 = (v11691 - v11682)
  t331 = (v11701 + v11693)
  t332 = (v11819 * v11821)
  t333 = (v11870 * v11852)
  t334 = zext<?>(v11921)
  t335 = (v11928 - v11922)
  t336 = concat(extract<63:8>(v11852), 0x1)
  t337 = (v12082 + v11922)
  t338 = (v12105 * v12107)
  t339 = (v12149 ^ v8467)
  t340 = (v12386 - v12384)
  t341 = (v12396 + v12388)
  t342 = (v12384 + v8260)
  t343 = (v12416 + v12414)
  t344 = (v12623 + v11954)
  t345 = (v12807 * v12805)
  t346 = (v12813 >> 0x20)
  t347 = (v12822 >> 0x3c)
  t348 = (v12815 >> (zext<64>(extract<7:0>(v12824)) & 0x3f))
  t349 = (v12831 ^ v12809)
  t350 = (v12840 * v12805)
  t351 = (v12847 ^ v12801)
  t352 = (v12872 * v12851)
  t353 = -(v12874)
  t354 = (v12890 * v12851)
  t355 = (v12896 ^ v12801)
  t356 = (v12898 ^ v12892)
  t357 = (v12912 * v12851)
  t358 = (v12918 - v12914)
  t359 = extract<63:56>(v2048)
  t360 = extract<55:48>(v2048)
  t361 = extract<47:40>(v2048)
  t362 = extract<39:32>(v2048)
  t363 = extract<31:24>(v2048)
  t364 = extract<23:16>(v2048)
  t365 = extract<15:8>(v2048)
  t366 = extract<63:56>(v2050)
  t367 = extract<55:48>(v2050)
  t368 = extract<47:40>(v2050)
  t369 = extract<39:32>(v2050)
  t370 = extract<31:24>(v2050)
  t371 = extract<23:16>(v2050)
  t372 = extract<15:8>(v2050)
  t373 = extract<63:56>(v2054)
  t374 = extract<55:48>(v2054)
  t375 = extract<47:40>(v2054)
  t376 = extract<39:32>(v2054)
  t377 = extract<31:24>(v2054)
  t378 = extract<23:16>(v2054)
  t379 = extract<15:8>(v2054)
  t380 = extract<63:56>(v2058)
  t381 = extract<55:48>(v2058)
  t382 = extract<47:40>(v2058)
  t383 = extract<39:32>(v2058)
  t384 = extract<31:24>(v2058)
  t385 = extract<23:16>(v2058)
  t386 = extract<15:8>(v2058)
  t387 = extract<63:56>(v2056)
  t388 = extract<55:48>(v2056)
  t389 = extract<47:40>(v2056)
  t390 = extract<39:32>(v2056)
  t391 = extract<31:24>(v2056)
  t392 = extract<23:16>(v2056)
  t393 = extract<15:8>(v2056)
  t394 = extract<63:56>(v2051)
  t395 = extract<55:48>(v2051)
  t396 = extract<47:40>(v2051)
  t397 = extract<39:32>(v2051)
  t398 = extract<31:24>(v2051)
  t399 = extract<23:16>(v2051)
  t400 = extract<15:8>(v2051)
  t401 = extract<63:56>(v2053)
  t402 = extract<55:48>(v2053)
  t403 = extract<47:40>(v2053)
  t404 = extract<39:32>(v2053)
  t405 = extract<31:24>(v2053)
  t406 = extract<23:16>(v2053)
  t407 = extract<15:8>(v2053)
  t408 = extract<63:56>(v2055)
  t409 = extract<55:48>(v2055)
  t410 = extract<47:40>(v2055)
  t411 = extract<39:32>(v2055)
  t412 = extract<31:24>(v2055)
  t413 = extract<23:16>(v2055)
  t414 = extract<15:8>(v2055)
  t415 = extract<63:56>(v2057)
  t416 = extract<55:48>(v2057)
  t417 = extract<47:40>(v2057)
  t418 = extract<39:32>(v2057)
  t419 = extract<31:24>(v2057)
  t420 = extract<23:16>(v2057)
  t421 = extract<15:8>(v2057)
  t422 = extract<63:56>(v2403)
  t423 = extract<55:48>(v2403)
  t424 = extract<47:40>(v2403)
  t425 = extract<39:32>(v2403)
  t426 = extract<31:24>(v2403)
  t427 = extract<23:16>(v2403)
  t428 = extract<15:8>(v2403)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2049)
  t437 = extract<55:48>(v2049)
  t438 = extract<47:40>(v2049)
  t439 = extract<39:32>(v2049)
  t440 = extract<31:24>(v2049)
  t441 = extract<23:16>(v2049)
  t442 = extract<15:8>(v2049)
  t443 = extract<31:0>(v2057)
  t444 = (v2864 >> 0x1f)
  t445 = extract<63:56>(v2877)
  t446 = extract<55:48>(v2877)
  t447 = extract<47:40>(v2877)
  t448 = extract<39:32>(v2877)
  t449 = extract<31:24>(v2876)
  t450 = extract<23:16>(v2876)
  t451 = extract<15:8>(v2876)
  t452 = extract<63:56>(v3389)
  t453 = extract<55:48>(v3389)
  t454 = extract<47:40>(v3389)
  t455 = extract<39:32>(v3389)
  t456 = extract<31:24>(v3389)
  t457 = extract<23:16>(v3389)
  t458 = extract<15:8>(v3389)
  t459 = extract<63:56>(v3402)
  t460 = extract<55:48>(v3402)
  t461 = extract<47:40>(v3402)
  t462 = extract<39:32>(v3402)
  t463 = extract<31:24>(v3402)
  t464 = extract<23:16>(v3402)
  t465 = extract<15:8>(v3402)
  t466 = extract<63:56>(v3415)
  t467 = extract<55:48>(v3415)
  t468 = extract<47:40>(v3415)
  t469 = extract<39:32>(v3415)
  t470 = extract<31:24>(v3415)
  t471 = extract<23:16>(v3415)
  t472 = extract<15:8>(v3415)
  t473 = extract<63:56>(v3428)
  t474 = extract<55:48>(v3428)
  t475 = extract<47:40>(v3428)
  t476 = extract<39:32>(v3428)
  t477 = extract<31:24>(v3428)
  t478 = extract<23:16>(v3428)
  t479 = extract<15:8>(v3428)
  t480 = extract<63:56>(v3454)
  t481 = extract<55:48>(v3454)
  t482 = extract<47:40>(v3454)
  t483 = extract<39:32>(v3454)
  t484 = extract<31:24>(v3454)
  t485 = extract<23:16>(v3454)
  t486 = extract<15:8>(v3454)
  t487 = extract<63:56>(v3469)
  t488 = extract<55:48>(v3469)
  t489 = extract<47:40>(v3469)
  t490 = extract<39:32>(v3469)
  t491 = extract<31:24>(v3469)
  t492 = extract<23:16>(v3469)
  t493 = extract<15:8>(v3469)
  t494 = extract<63:56>(v3484)
  t495 = extract<55:48>(v3484)
  t496 = extract<47:40>(v3484)
  t497 = extract<39:32>(v3484)
  t498 = extract<31:24>(v3484)
  t499 = extract<23:16>(v3484)
  t500 = extract<15:8>(v3484)
  t501 = extract<63:56>(v3497)
  t502 = extract<55:48>(v3497)
  t503 = extract<47:40>(v3497)
  t504 = extract<39:32>(v3497)
  t505 = extract<31:24>(v3497)
  t506 = extract<23:16>(v3497)
  t507 = extract<15:8>(v3497)
  t508 = extract<63:56>(v3510)
  t509 = extract<55:48>(v3510)
  t510 = extract<47:40>(v3510)
  t511 = extract<39:32>(v3510)
  t512 = extract<31:24>(v3510)
  t513 = extract<23:16>(v3510)
  t514 = extract<15:8>(v3510)
  t515 = extract<63:56>(v3482)
  t516 = extract<55:48>(v3482)
  t517 = extract<47:40>(v3482)
  t518 = extract<39:32>(v3482)
  t519 = extract<31:24>(v3482)
  t520 = extract<23:16>(v3482)
  t521 = extract<15:8>(v3482)
  t522 = extract<63:56>(v3627)
  t523 = extract<55:48>(v3627)
  t524 = extract<47:40>(v3627)
  t525 = extract<39:32>(v3627)
  t526 = extract<31:24>(v3627)
  t527 = extract<23:16>(v3627)
  t528 = extract<15:8>(v3627)
  t529 = extract<63:56>(v3646)
  t530 = extract<55:48>(v3646)
  t531 = extract<47:40>(v3646)
  t532 = extract<39:32>(v3646)
  t533 = extract<31:24>(v3646)
  t534 = extract<23:16>(v3646)
  t535 = extract<15:8>(v3646)
  t536 = extract<63:56>(v4674)
  t537 = extract<55:48>(v4674)
  t538 = extract<47:40>(v4674)
  t539 = extract<39:32>(v4674)
  t540 = extract<31:24>(v4674)
  t541 = extract<23:16>(v4674)
  t542 = extract<15:8>(v4674)
  t543 = (v5561 - v5568)
  t544 = (0x1 & ((v5499 == 1) ? 0x1 : 0x0))
  t545 = zext<?>(v5582)
  t546 = (extract<31:0>(v5580) & v5583)
  t547 = extract<63:56>(v5587)
  t548 = extract<55:48>(v5587)
  t549 = extract<47:40>(v5587)
  t550 = extract<39:32>(v5587)
  t551 = extract<31:24>(v5586)
  t552 = extract<23:16>(v5586)
  t553 = extract<15:8>(v5586)
  t554 = extract<63:56>(v5876)
  t555 = extract<55:48>(v5876)
  t556 = extract<47:40>(v5876)
  t557 = extract<39:32>(v5876)
  t558 = extract<31:24>(v5876)
  t559 = extract<23:16>(v5876)
  t560 = extract<15:8>(v5876)
  t561 = (extract<31:0>(v5994) & 0x1)
  t562 = extract<63:56>(v6007)
  t563 = extract<55:48>(v6007)
  t564 = extract<47:40>(v6007)
  t565 = extract<39:32>(v6007)
  t566 = extract<31:24>(v6006)
  t567 = extract<23:16>(v6006)
  t568 = extract<15:8>(v6006)
  t569 = extract<63:56>(v6576)
  t570 = extract<55:48>(v6576)
  t571 = extract<47:40>(v6576)
  t572 = extract<39:32>(v6576)
  t573 = extract<31:24>(v6576)
  t574 = extract<23:16>(v6576)
  t575 = extract<15:8>(v6576)
  t576 = extract<63:56>(v6615)
  t577 = extract<55:48>(v6615)
  t578 = extract<47:40>(v6615)
  t579 = extract<39:32>(v6615)
  t580 = extract<31:24>(v6615)
  t581 = extract<23:16>(v6615)
  t582 = extract<15:8>(v6615)
  t583 = extract<63:56>(v6830)
  t584 = extract<55:48>(v6830)
  t585 = extract<47:40>(v6830)
  t586 = extract<39:32>(v6830)
  t587 = extract<31:24>(v6830)
  t588 = extract<23:16>(v6830)
  t589 = extract<15:8>(v6830)
  t590 = extract<63:56>(v6918)
  t591 = extract<55:48>(v6918)
  t592 = extract<47:40>(v6918)
  t593 = extract<39:32>(v6918)
  t594 = extract<31:24>(v6918)
  t595 = extract<23:16>(v6918)
  t596 = extract<15:8>(v6918)
  t597 = extract<63:56>(v6993)
  t598 = extract<55:48>(v6993)
  t599 = extract<47:40>(v6993)
  t600 = extract<39:32>(v6993)
  t601 = extract<31:24>(v6993)
  t602 = extract<23:16>(v6993)
  t603 = extract<15:8>(v6993)
  t604 = extract<31:0>(v6937)
  t605 = (v7043 & 0x3ffffff)
  t606 = extract<31:0>(v7098)
  t607 = -(v7065)
  t608 = (v7105 + extract<31:0>(v7131))
  t609 = (v7167 & 0x3ffffff)
  t610 = (v7167 - v7108)
  t611 = (v7186 - extract<31:0>(v7148))
  t612 = (0x3ffffff & v7195)
  t613 = extract<31:0>(v7237)
  t614 = -(v7178)
  t615 = (extract<31:0>(v7098) + extract<31:0>(v7131))
  t616 = (v7273 & 0x3ffffff)
  t617 = (extract<31:0>(v7296) & extract<31:0>(v7131))
  t618 = (v7298 | extract<31:0>(v7271))
  t619 = (v7204 - v7178)
  t620 = extract<63:56>(v7331)
  t621 = extract<55:48>(v7331)
  t622 = extract<47:40>(v7331)
  t623 = extract<39:32>(v7331)
  t624 = extract<31:24>(v7331)
  t625 = extract<23:16>(v7331)
  t626 = extract<15:8>(v7331)
  t627 = extract<63:56>(v7344)
  t628 = extract<55:48>(v7344)
  t629 = extract<47:40>(v7344)
  t630 = extract<39:32>(v7344)
  t631 = extract<31:24>(v7344)
  t632 = extract<23:16>(v7344)
  t633 = extract<15:8>(v7344)
  t634 = extract<63:56>(v7357)
  t635 = extract<55:48>(v7357)
  t636 = extract<47:40>(v7357)
  t637 = extract<39:32>(v7357)
  t638 = extract<31:24>(v7357)
  t639 = extract<23:16>(v7357)
  t640 = extract<15:8>(v7357)
  t641 = extract<63:56>(v6955)
  t642 = extract<55:48>(v6955)
  t643 = extract<47:40>(v6955)
  t644 = extract<39:32>(v6955)
  t645 = extract<31:24>(v6955)
  t646 = extract<23:16>(v6955)
  t647 = extract<15:8>(v6955)
  t648 = extract<63:56>(v7027)
  t649 = extract<55:48>(v7027)
  t650 = extract<47:40>(v7027)
  t651 = extract<39:32>(v7027)
  t652 = extract<31:24>(v7027)
  t653 = extract<23:16>(v7027)
  t654 = extract<15:8>(v7027)
  t655 = (v7108 + extract<31:0>(v7148))
  t656 = -(v7396)
  t657 = (v7405 & 0x3ffffff)
  t658 = (extract<31:0>(v7428) & extract<31:0>(v7148))
  t659 = (v7430 | extract<31:0>(v7381))
  t660 = (v7438 + v7248)
  t661 = (v7457 + v7306)
  t662 = (v7466 - v7446)
  t663 = extract<63:56>(v7525)
  t664 = extract<55:48>(v7525)
  t665 = extract<47:40>(v7525)
  t666 = extract<39:32>(v7525)
  t667 = extract<31:24>(v7525)
  t668 = extract<23:16>(v7525)
  t669 = extract<15:8>(v7525)
  t670 = extract<63:56>(v7560)
  t671 = extract<55:48>(v7560)
  t672 = extract<47:40>(v7560)
  t673 = extract<39:32>(v7560)
  t674 = extract<31:24>(v7560)
  t675 = extract<23:16>(v7560)
  t676 = extract<15:8>(v7560)
  t677 = extract<63:56>(v7597)
  t678 = extract<55:48>(v7597)
  t679 = extract<47:40>(v7597)
  t680 = extract<39:32>(v7597)
  t681 = extract<31:24>(v7597)
  t682 = extract<23:16>(v7597)
  t683 = extract<15:8>(v7597)
  t684 = extract<63:56>(v7766)
  t685 = extract<55:48>(v7766)
  t686 = extract<47:40>(v7766)
  t687 = extract<39:32>(v7766)
  t688 = extract<31:24>(v7766)
  t689 = extract<23:16>(v7766)
  t690 = extract<15:8>(v7766)
  t691 = extract<63:56>(v7801)
  t692 = extract<55:48>(v7801)
  t693 = extract<47:40>(v7801)
  t694 = extract<39:32>(v7801)
  t695 = extract<31:24>(v7801)
  t696 = extract<23:16>(v7801)
  t697 = extract<15:8>(v7801)
  t698 = (extract<31:0>(v7843) & extract<31:0>(v7841))
  t699 = extract<63:56>(v7935)
  t700 = extract<55:48>(v7935)
  t701 = extract<47:40>(v7935)
  t702 = extract<39:32>(v7935)
  t703 = extract<31:24>(v7935)
  t704 = extract<23:16>(v7935)
  t705 = extract<15:8>(v7935)
  t706 = extract<63:56>(v8233)
  t707 = extract<55:48>(v8233)
  t708 = extract<47:40>(v8233)
  t709 = extract<39:32>(v8233)
  t710 = extract<31:24>(v8233)
  t711 = extract<23:16>(v8233)
  t712 = extract<15:8>(v8233)
  t713 = extract<63:56>(v8260)
  t714 = extract<55:48>(v8260)
  t715 = extract<47:40>(v8260)
  t716 = extract<39:32>(v8260)
  t717 = extract<31:24>(v8260)
  t718 = extract<23:16>(v8260)
  t719 = extract<15:8>(v8260)
  t720 = extract<63:56>(v8273)
  t721 = extract<55:48>(v8273)
  t722 = extract<47:40>(v8273)
  t723 = extract<39:32>(v8273)
  t724 = extract<31:24>(v8273)
  t725 = extract<23:16>(v8273)
  t726 = extract<15:8>(v8273)
  t727 = extract<63:56>(v8286)
  t728 = extract<55:48>(v8286)
  t729 = extract<47:40>(v8286)
  t730 = extract<39:32>(v8286)
  t731 = extract<31:24>(v8286)
  t732 = extract<23:16>(v8286)
  t733 = extract<15:8>(v8286)
  t734 = extract<63:56>(v8377)
  t735 = extract<55:48>(v8377)
  t736 = extract<47:40>(v8377)
  t737 = extract<39:32>(v8377)
  t738 = extract<31:24>(v8377)
  t739 = extract<23:16>(v8377)
  t740 = extract<15:8>(v8377)
  t741 = extract<63:56>(v8413)
  t742 = extract<55:48>(v8413)
  t743 = extract<47:40>(v8413)
  t744 = extract<39:32>(v8413)
  t745 = extract<31:24>(v8413)
  t746 = extract<23:16>(v8413)
  t747 = extract<15:8>(v8413)
  t748 = extract<63:56>(v8428)
  t749 = extract<55:48>(v8428)
  t750 = extract<47:40>(v8428)
  t751 = extract<39:32>(v8428)
  t752 = extract<31:24>(v8428)
  t753 = extract<23:16>(v8428)
  t754 = extract<15:8>(v8428)
  t755 = extract<63:56>(v8441)
  t756 = extract<55:48>(v8441)
  t757 = extract<47:40>(v8441)
  t758 = extract<39:32>(v8441)
  t759 = extract<31:24>(v8441)
  t760 = extract<23:16>(v8441)
  t761 = extract<15:8>(v8441)
  t762 = extract<63:56>(v8454)
  t763 = extract<55:48>(v8454)
  t764 = extract<47:40>(v8454)
  t765 = extract<39:32>(v8454)
  t766 = extract<31:24>(v8454)
  t767 = extract<23:16>(v8454)
  t768 = extract<15:8>(v8454)
  t769 = extract<63:56>(v8467)
  t770 = extract<55:48>(v8467)
  t771 = extract<47:40>(v8467)
  t772 = extract<39:32>(v8467)
  t773 = extract<31:24>(v8467)
  t774 = extract<23:16>(v8467)
  t775 = extract<15:8>(v8467)
  t776 = extract<63:56>(v8480)
  t777 = extract<55:48>(v8480)
  t778 = extract<47:40>(v8480)
  t779 = extract<39:32>(v8480)
  t780 = extract<31:24>(v8480)
  t781 = extract<23:16>(v8480)
  t782 = extract<15:8>(v8480)
  t783 = extract<63:56>(v8493)
  t784 = extract<55:48>(v8493)
  t785 = extract<47:40>(v8493)
  t786 = extract<39:32>(v8493)
  t787 = extract<31:24>(v8493)
  t788 = extract<23:16>(v8493)
  t789 = extract<15:8>(v8493)
  t790 = extract<63:56>(v8506)
  t791 = extract<55:48>(v8506)
  t792 = extract<47:40>(v8506)
  t793 = extract<39:32>(v8506)
  t794 = extract<31:24>(v8506)
  t795 = extract<23:16>(v8506)
  t796 = extract<15:8>(v8506)
  t797 = extract<63:56>(v8519)
  t798 = extract<55:48>(v8519)
  t799 = extract<47:40>(v8519)
  t800 = extract<39:32>(v8519)
  t801 = extract<31:24>(v8519)
  t802 = extract<23:16>(v8519)
  t803 = extract<15:8>(v8519)
  t804 = extract<63:56>(v9907)
  t805 = extract<55:48>(v9907)
  t806 = extract<47:40>(v9907)
  t807 = extract<39:32>(v9907)
  t808 = extract<31:24>(v9907)
  t809 = extract<23:16>(v9907)
  t810 = extract<15:8>(v9907)
  t811 = (v10292 - v10299)
  t812 = extract<63:56>(v10393)
  t813 = extract<55:48>(v10393)
  t814 = extract<47:40>(v10393)
  t815 = extract<39:32>(v10393)
  t816 = extract<31:24>(v10393)
  t817 = extract<23:16>(v10393)
  t818 = extract<15:8>(v10393)
  t819 = (v10745 - v10752)
  t820 = extract<63:56>(v10921)
  t821 = extract<55:48>(v10921)
  t822 = extract<47:40>(v10921)
  t823 = extract<39:32>(v10921)
  t824 = extract<31:24>(v10921)
  t825 = extract<23:16>(v10921)
  t826 = extract<15:8>(v10921)
  t827 = extract<63:56>(v11307)
  t828 = extract<55:48>(v11307)
  t829 = extract<47:40>(v11307)
  t830 = extract<39:32>(v11307)
  t831 = extract<31:24>(v11307)
  t832 = extract<23:16>(v11307)
  t833 = extract<15:8>(v11307)
  t834 = extract<63:56>(v11340)
  t835 = extract<55:48>(v11340)
  t836 = extract<47:40>(v11340)
  t837 = extract<39:32>(v11340)
  t838 = extract<31:24>(v11340)
  t839 = extract<23:16>(v11340)
  t840 = extract<15:8>(v11340)
  t841 = extract<31:0>(v11689)
  t842 = extract<63:56>(v11954)
  t843 = extract<55:48>(v11954)
  t844 = extract<47:40>(v11954)
  t845 = extract<39:32>(v11954)
  t846 = extract<31:24>(v11954)
  t847 = extract<23:16>(v11954)
  t848 = extract<15:8>(v11954)
  t849 = extract<63:56>(v11980)
  t850 = extract<55:48>(v11980)
  t851 = extract<47:40>(v11980)
  t852 = extract<39:32>(v11980)
  t853 = extract<31:24>(v11980)
  t854 = extract<23:16>(v11980)
  t855 = extract<15:8>(v11980)
  t856 = extract<63:56>(v11993)
  t857 = extract<55:48>(v11993)
  t858 = extract<47:40>(v11993)
  t859 = extract<39:32>(v11993)
  t860 = extract<31:24>(v11993)
  t861 = extract<23:16>(v11993)
  t862 = extract<15:8>(v11993)
  t863 = extract<63:56>(v11844)
  t864 = extract<55:48>(v11844)
  t865 = extract<47:40>(v11844)
  t866 = extract<39:32>(v11844)
  t867 = extract<31:24>(v11844)
  t868 = extract<23:16>(v11844)
  t869 = extract<15:8>(v11844)
  t870 = extract<63:56>(v12086)
  t871 = extract<55:48>(v12086)
  t872 = extract<47:40>(v12086)
  t873 = extract<39:32>(v12086)
  t874 = extract<31:24>(v12086)
  t875 = extract<23:16>(v12086)
  t876 = extract<15:8>(v12086)
  t877 = extract<63:56>(v12119)
  t878 = extract<55:48>(v12119)
  t879 = extract<47:40>(v12119)
  t880 = extract<39:32>(v12119)
  t881 = extract<31:24>(v12119)
  t882 = extract<23:16>(v12119)
  t883 = extract<15:8>(v12119)
  t884 = extract<63:56>(v12430)
  t885 = extract<55:48>(v12430)
  t886 = extract<47:40>(v12430)
  t887 = extract<39:32>(v12430)
  t888 = extract<31:24>(v12430)
  t889 = extract<23:16>(v12430)
  t890 = extract<15:8>(v12430)
  t891 = extract<63:56>(v12679)
  t892 = extract<55:48>(v12679)
  t893 = extract<47:40>(v12679)
  t894 = extract<39:32>(v12679)
  t895 = extract<31:24>(v12679)
  t896 = extract<23:16>(v12679)
  t897 = extract<15:8>(v12679)
  t898 = extract<63:56>(v12687)
  t899 = extract<55:48>(v12687)
  t900 = extract<47:40>(v12687)
  t901 = extract<39:32>(v12687)
  t902 = extract<31:24>(v12687)
  t903 = extract<23:16>(v12687)
  t904 = extract<15:8>(v12687)
  t905 = extract<63:56>(v12719)
  t906 = extract<55:48>(v12719)
  t907 = extract<47:40>(v12719)
  t908 = extract<39:32>(v12719)
  t909 = extract<31:24>(v12719)
  t910 = extract<23:16>(v12719)
  t911 = extract<15:8>(v12719)
  t912 = extract<63:56>(v12717)
  t913 = extract<55:48>(v12717)
  t914 = extract<47:40>(v12717)
  t915 = extract<39:32>(v12717)
  t916 = extract<31:24>(v12717)
  t917 = extract<23:16>(v12717)
  t918 = extract<15:8>(v12717)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b99566: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141972137: mov rbp, rsp
    rbp = v2783;

    // 0x141972141: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14197214d: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x14197217c: mov edi, dword ptr [r12 + 0x120]
    rdi = t1;

    // 0x141972191: shr edi, 0x1f
    rdi = t2;

    // 0x1419721b6: imul rdx, rdi
    rdx = t3;

    // 0x1419721d8: add rax, rdx
    rax = t4;

    // 0x141972204: mov r11, rcx
    r11 = v3004;

    // 0x141972207: mov r8, rcx
    r8 = v3004;

    // 0x141972211: mov rcx, r11
    rcx = v3019;

    // 0x141972218: mov rdi, r11
    rdi = v3019;

    // 0x14197222c: mov r14, r8
    r14 = v3010;

    // 0x14197222f: mov r9, r8
    r9 = v3010;

    // 0x141972239: mov rcx, r14
    rcx = v3061;

    // 0x141972240: mov r8, r14
    r8 = v3061;

    // 0x141972262: mov rbx, r9
    rbx = v3052;

    // 0x141972265: mov r15, r9
    r15 = v3052;

    // 0x141972276: mov rcx, rbx
    rcx = v3136;

    // 0x14197227d: mov r10, rbx
    r10 = v3136;

    // 0x141972298: mov rcx, r15
    rcx = v3174;

    // 0x14197229f: mov r13, r12
    r13 = v2673;

    // 0x1419722a2: mov r12, r15
    r12 = v3174;

    // 0x1419722ba: mov r14, qword ptr [rbp - 0x28]
    r14 = v2851;

    // 0x141972320: mov r8, qword ptr [r13]
    r8 = v2710;

    // 0x14197232b: mov r8, qword ptr [r13 + 8]
    r8 = v2048;

    // 0x141972336: mov r8, qword ptr [r13 + 0x30]
    r8 = v2050;

    // 0x14197233e: mov r8, qword ptr [r13 + 0x50]
    r8 = v2054;

    // 0x141972349: mov r8, qword ptr [r13 + 0x88]
    r8 = v2058;

    // 0x141972357: mov rdi, qword ptr [r13 + 0xc0]
    rdi = v2390;

    // 0x141972362: mov r8, qword ptr [r13 + 0xe8]
    r8 = v2051;

    // 0x141972370: mov r11, qword ptr [r13 + 0xf0]
    r11 = v2406;

    // 0x141972377: mov r8, qword ptr [r13 + 0xf8]
    r8 = v2053;

    // 0x141972385: mov r8, qword ptr [r13 + 0x100]
    r8 = v2055;

    // 0x14197238c: mov r9, qword ptr [r13 + 0x150]
    r9 = v2403;

    // 0x14197239a: mov r9, qword ptr [r13 + 0x158]
    r9 = v2059;

    // 0x1419723a5: mov r10, qword ptr [r13 + 0x170]
    r10 = v2049;

    // 0x1419723ba: mov r9, qword ptr [r13 + 0x198]
    r9 = v2729;

    // 0x1419723d5: mov rcx, rbx
    rcx = v3551;

    // 0x1419723f7: imul rax, r8
    rax = t5;

    // 0x141972410: add rax, rcx
    rax = v3606;

    // 0x14197241a: add r9, rax
    r9 = t6;

    // 0x141972430: mov rdi, rsi
    rdi = v2818;

    // 0x141972452: mov r9, rcx
    r9 = v3714;

    // 0x141972466: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2940;

    // 0x141972487: mov rdx, qword ptr [rbp - 8]
    rdx = v2897;

    // 0x14197249b: imul r8, qword ptr [rbp - 0x30]
    r8 = t7;

    // 0x1419724a3: add rcx, r8
    rcx = t8;

    // 0x1419724a6: imul rax, r9
    rax = v3750;

    // 0x1419724aa: sub rcx, rax
    rcx = t9;

    // 0x1419724b7: add rdx, rcx
    rdx = t10;

    // 0x1419724ba: mov rsi, r10
    rsi = v3536;

    // 0x1419724d5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x1419724fc: mov rsi, r11
    rsi = v3467;

    // 0x141972506: mov rax, r8
    rax = v3843;

    // 0x141972514: mov rcx, r11
    rcx = v3467;

    // 0x141972528: mov r11, r8
    r11 = v3843;

    // 0x141972561: or rcx, rbx
    rcx = v3927;

    // 0x141972567: mov rbx, rsi
    rbx = v3894;

    // 0x1419725bc: or rax, rcx
    rax = v4182;

    // 0x1419725c9: mov rbx, rax
    rbx = v4189;

    // 0x1419725cc: xor rbx, r11
    rbx = v4196;

    // 0x1419725d3: mov rcx, rbx
    rcx = v4207;

    // 0x1419725da: mov r8, rbx
    r8 = v4207;

    // 0x1419725e1: shr r8, cl
    r8 = v4222;

    // 0x1419725ee: mov r15, rax
    r15 = v4189;

    // 0x1419725f1: xor r15, r14
    r15 = v4236;

    // 0x1419725f8: mov rcx, r15
    rcx = v4247;

    // 0x1419725ff: mov r12, r15
    r12 = v4247;

    // 0x141972635: mov r14, rax
    r14 = v4189;

    // 0x141972638: xor r14, rbx
    r14 = v4314;

    // 0x14197263f: mov rcx, r14
    rcx = v4336;

    // 0x141972646: mov r15, r14
    r15 = v4336;

    // 0x14197264d: shr r15, cl
    r15 = v4351;

    // 0x141972669: or rcx, r11
    rcx = v4307;

    // 0x141972679: mov r14, rax
    r14 = v4189;

    // 0x14197267c: xor r14, r11
    r14 = v4408;

    // 0x141972683: mov rcx, r14
    rcx = v4419;

    // 0x14197268a: mov r15, r14
    r15 = v4419;

    // 0x1419726b5: imul r10, rcx
    r10 = v3876;

    // 0x1419726b9: mov r15, rcx
    r15 = v4480;

    // 0x1419726d3: mov rax, r9
    rax = v4510;

    // 0x1419726d6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3441;

    // 0x1419726dd: mov rcx, rax
    rcx = v4516;

    // 0x1419726f0: mov r13, qword ptr [rbp - 0x30]
    r13 = v2877;

    // 0x1419726f4: imul rbx, r13
    rbx = t11;

    // 0x1419726f8: mov rcx, rdx
    rcx = v4514;

    // 0x141972708: add r11, rbx
    r11 = t12;

    // 0x14197270b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3714;

    // 0x14197270f: imul r10, rdx
    r10 = v4493;

    // 0x141972713: sub r11, r10
    r11 = t13;

    // 0x141972720: add rbx, r11
    rbx = t14;

    // 0x141972726: mov r12, qword ptr [rbp - 0x28]
    r12 = v2851;

    // 0x14197273c: imul r10, r15
    r10 = v4629;

    // 0x141972740: mov r11, r14
    r11 = v4552;

    // 0x14197274d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3684;

    // 0x141972754: or r10, r12
    r10 = v4610;

    // 0x14197275b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3482;

    // 0x141972780: mov r9, rdi
    r9 = v3674;

    // 0x141972793: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2940;

    // 0x1419727a7: imul rbx, r15
    rbx = v4717;

    // 0x1419727ce: imul rbx, r13
    rbx = t15;

    // 0x1419727d2: add r11, rbx
    r11 = t16;

    // 0x1419727d5: imul r10, rdx
    r10 = v4749;

    // 0x1419727d9: sub r11, r10
    r11 = t17;

    // 0x1419727e6: add rax, r11
    rax = t18;

    // 0x141972808: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2805;

    // 0x14197282f: imul r10, r15
    r10 = v4880;

    // 0x141972843: mov rsi, qword ptr [rbp - 8]
    rsi = v2897;

    // 0x14197285a: imul r10, r13
    r10 = t19;

    // 0x14197285e: add rax, r10
    rax = t20;

    // 0x141972861: imul rcx, rdx
    rcx = v4910;

    // 0x14197286f: sub rax, rcx
    rax = t21;

    // 0x14197287c: add rcx, rax
    rcx = t22;

    // 0x14197287f: mov rdx, rcx
    rdx = v5000;

    // 0x14197288f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3467;

    // 0x141972896: mov r14, qword ptr [rbp - 0x60]
    r14 = v3441;

    // 0x1419728ad: imul rsi, r15
    rsi = v5041;

    // 0x1419728b1: mov r13, r15
    r13 = v4491;

    // 0x1419728c1: mov r10, r9
    r10 = v4705;

    // 0x1419728ee: add rcx, r9
    rcx = v5118;

    // 0x141972902: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3052;

    // 0x141972909: mov rsi, r15
    rsi = v5143;

    // 0x141972913: mov rcx, rsi
    rcx = v5154;

    // 0x14197291a: mov r9, rsi
    r9 = v5154;

    // 0x14197295f: mov r14, r10
    r14 = v5064;

    // 0x141972974: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3497;

    // 0x141972978: mov r10, rdx
    r10 = v5275;

    // 0x14197297b: xor r10, rsi
    r10 = t23;

    // 0x14197297e: imul r10, rsi
    r10 = t24;

    // 0x141972982: mov rcx, r10
    rcx = v5286;

    // 0x141972985: shr rcx, 0x3c
    rcx = t25;

    // 0x141972989: mov r9, r10
    r9 = v5286;

    // 0x14197298c: shr r9, 0x20
    r9 = t26;

    // 0x141972990: shr r9, cl
    r9 = t27;

    // 0x141972993: xor r9, r10
    r9 = t28;

    // 0x141972996: imul r9, rsi
    r9 = t29;

    // 0x1419729a4: mov r10, rdx
    r10 = v5275;

    // 0x1419729a7: xor r10, rsi
    r10 = t30;

    // 0x1419729aa: imul r10, rsi
    r10 = t31;

    // 0x1419729ae: mov rcx, r10
    rcx = v5337;

    // 0x1419729b1: shr rcx, 0x3c
    rcx = t32;

    // 0x1419729b5: mov r11, r10
    r11 = v5337;

    // 0x1419729b8: shr r11, 0x20
    r11 = t33;

    // 0x1419729bc: shr r11, cl
    r11 = t34;

    // 0x1419729bf: xor r11, r10
    r11 = t35;

    // 0x1419729c2: imul r11, rsi
    r11 = t36;

    // 0x1419729c6: xor r11, r9
    r11 = t37;

    // 0x1419729d3: xor r10, r11
    r10 = t38;

    // 0x1419729e0: mov r11, rdx
    r11 = v5275;

    // 0x1419729e3: xor r11, rsi
    r11 = t39;

    // 0x1419729e6: imul r11, rsi
    r11 = t40;

    // 0x1419729ea: mov rcx, r11
    rcx = v5404;

    // 0x1419729ed: shr rcx, 0x3c
    rcx = t41;

    // 0x1419729f1: mov rbx, r11
    rbx = v5404;

    // 0x1419729f4: shr rbx, 0x20
    rbx = t42;

    // 0x1419729f8: shr rbx, cl
    rbx = t43;

    // 0x1419729fb: xor rbx, r11
    rbx = t44;

    // 0x1419729fe: imul rbx, rsi
    rbx = t45;

    // 0x141972a02: xor rbx, r9
    rbx = t46;

    // 0x141972a0f: xor rcx, rbx
    rcx = t47;

    // 0x141972a29: sub rsi, rax
    rsi = v5480;

    // 0x141972a2c: imul rsi, r11
    rsi = v5482;

    // 0x141972a30: or rcx, r10
    rcx = t48;

    // 0x141972a33: sete bl
    rbx = t49;

    // 0x141972a40: mov r11, rdx
    r11 = v5275;

    // 0x141972a43: xor r11, r10
    r11 = t50;

    // 0x141972a46: imul r11, r10
    r11 = t51;

    // 0x141972a4a: mov rcx, r11
    rcx = v5514;

    // 0x141972a4d: shr rcx, 0x3c
    rcx = t52;

    // 0x141972a51: mov r14, r11
    r14 = v5514;

    // 0x141972a54: shr r14, 0x20
    r14 = t53;

    // 0x141972a58: shr r14, cl
    r14 = t54;

    // 0x141972a5b: xor r14, r11
    r14 = t55;

    // 0x141972a5e: imul r14, r10
    r14 = t56;

    // 0x141972a62: and dil, bl
    rdi = t57;

    // 0x141972a65: xor r14, r9
    r14 = t58;

    // 0x141972a7b: sete r10b
    r10 = t59;

    // 0x141972a7f: movzx ecx, dil
    rcx = t60;

    // 0x141972a83: and r10d, ecx
    r10 = t61;

    // 0x141972a86: mov r14, r10
    r14 = v5587;

    // 0x141972a97: mov r10, rdx
    r10 = v5275;

    // 0x141972a9a: xor r10, rdi
    r10 = t62;

    // 0x141972a9d: imul r10, rdi
    r10 = t63;

    // 0x141972aa1: mov rcx, r10
    rcx = v5618;

    // 0x141972aa4: shr rcx, 0x3c
    rcx = t64;

    // 0x141972aa8: mov r11, r10
    r11 = v5618;

    // 0x141972aab: shr r11, 0x20
    r11 = t65;

    // 0x141972aaf: shr r11, cl
    r11 = t66;

    // 0x141972ab2: xor r11, r10
    r11 = t67;

    // 0x141972ab5: imul r11, rdi
    r11 = t68;

    // 0x141972ab9: xor r11, r9
    r11 = t69;

    // 0x141972abc: add rsi, rax
    rsi = v5490;

    // 0x141972abf: sub r11, rsi
    r11 = t70;

    // 0x141972acc: add rax, r11
    rax = t71;

    // 0x141972ad9: mov r10, rdx
    r10 = v5275;

    // 0x141972adc: xor r10, r9
    r10 = t72;

    // 0x141972adf: imul r10, r9
    r10 = t73;

    // 0x141972ae3: mov rcx, r10
    rcx = v5702;

    // 0x141972ae6: shr rcx, 0x3c
    rcx = t74;

    // 0x141972aea: mov rdi, r10
    rdi = v5702;

    // 0x141972aed: shr rdi, 0x20
    rdi = t75;

    // 0x141972af1: shr rdi, cl
    rdi = t76;

    // 0x141972af4: xor rdi, r10
    rdi = t77;

    // 0x141972b01: mov rbx, rdx
    rbx = v5275;

    // 0x141972b04: xor rbx, r11
    rbx = t78;

    // 0x141972b07: imul rbx, r11
    rbx = t79;

    // 0x141972b0b: mov rcx, rbx
    rcx = v5749;

    // 0x141972b0e: shr rcx, 0x3c
    rcx = t80;

    // 0x141972b12: mov r10, rbx
    r10 = v5749;

    // 0x141972b15: shr r10, 0x20
    r10 = t81;

    // 0x141972b19: shr r10, cl
    r10 = t82;

    // 0x141972b1c: imul rdi, r9
    rdi = t83;

    // 0x141972b20: xor r10, rbx
    r10 = t84;

    // 0x141972b23: imul r10, r11
    r10 = t85;

    // 0x141972b27: xor r10, rdi
    r10 = t86;

    // 0x141972b34: mov r11, rdx
    r11 = v5275;

    // 0x141972b37: xor r11, r9
    r11 = t87;

    // 0x141972b3a: imul r11, r9
    r11 = t88;

    // 0x141972b3e: mov rcx, r11
    rcx = v5811;

    // 0x141972b41: shr rcx, 0x3c
    rcx = t89;

    // 0x141972b45: mov rbx, r11
    rbx = v5811;

    // 0x141972b48: shr rbx, 0x20
    rbx = t90;

    // 0x141972b4c: shr rbx, cl
    rbx = t91;

    // 0x141972b59: xor rcx, r10
    rcx = t92;

    // 0x141972b5c: xor rbx, r11
    rbx = t93;

    // 0x141972b5f: imul rbx, r9
    rbx = t94;

    // 0x141972b63: xor rbx, rdi
    rbx = t95;

    // 0x141972b70: xor r9, rbx
    r9 = t96;

    // 0x141972b73: or r9, rcx
    r9 = t97;

    // 0x141972b76: mov rbx, r9
    rbx = v5876;

    // 0x141972b8a: xor rdx, r9
    rdx = t98;

    // 0x141972b8d: imul rdx, r9
    rdx = t99;

    // 0x141972b91: mov rcx, rdx
    rcx = v5905;

    // 0x141972b94: shr rcx, 0x3c
    rcx = t100;

    // 0x141972b98: mov r11, rdx
    r11 = v5905;

    // 0x141972b9b: shr r11, 0x20
    r11 = t101;

    // 0x141972b9f: shr r11, cl
    r11 = t102;

    // 0x141972ba2: xor r11, rdx
    r11 = t103;

    // 0x141972ba5: imul r11, r9
    r11 = t104;

    // 0x141972ba9: xor r11, rdi
    r11 = t105;

    // 0x141972bac: imul rax, r14
    rax = t106;

    // 0x141972bbc: xor rcx, r11
    rcx = t107;

    // 0x141972bbf: sete dl
    rdx = t108;

    // 0x141972bc9: or rcx, rbx
    rcx = t109;

    // 0x141972bd1: setne cl
    rcx = t110;

    // 0x141972bd4: add rax, rsi
    rax = t111;

    // 0x141972bd7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3714;

    // 0x141972bdb: and ecx, edx
    rcx = t112;

    // 0x141972bdd: mov r9, rcx
    r9 = v6007;

    // 0x141972bee: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4189;

    // 0x141972bf2: xor rdi, rsi
    rdi = v6027;

    // 0x141972bf9: mov rcx, rdi
    rcx = v6038;

    // 0x141972c00: mov r10, rdi
    r10 = v6038;

    // 0x141972c29: sub r12, rax
    r12 = t113;

    // 0x141972c2c: imul r12, r9
    r12 = t114;

    // 0x141972c30: lea rdx, [rax + r12]
    rdx = t115;

    // 0x141972c34: mov rcx, r10
    rcx = v6096;

    // 0x141972c37: sub rcx, rdx
    rcx = t116;

    // 0x141972c44: add rdi, rcx
    rdi = t117;

    // 0x141972c51: mov r10, r15
    r10 = v5143;

    // 0x141972c5b: mov rcx, r10
    rcx = v6161;

    // 0x141972c62: mov r8, r10
    r8 = v6161;

    // 0x141972c69: shr r8, cl
    r8 = v6176;

    // 0x141972c76: mov rbx, r15
    rbx = v5143;

    // 0x141972c80: mov rcx, rbx
    rcx = v6201;

    // 0x141972c87: mov r14, rbx
    r14 = v6201;

    // 0x141972cb9: mov r11, r15
    r11 = v5143;

    // 0x141972cc3: mov rcx, r11
    rcx = v6279;

    // 0x141972cca: mov rbx, r11
    rbx = v6279;

    // 0x141972ceb: neg rdx
    rdx = t118;

    // 0x141972cee: imul rdi, r13
    rdi = v6142;

    // 0x141972cf2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2851;

    // 0x141972cf8: mov r13, qword ptr [rbp - 0x78]
    r13 = v5064;

    // 0x141972cff: sub rdx, rdi
    rdx = t119;

    // 0x141972d0c: add r14, rdx
    r14 = t120;

    // 0x141972d34: mov rcx, r15
    rcx = v6420;

    // 0x141972d3b: mov r10, r15
    r10 = v6420;

    // 0x141972d66: or ecx, dword ptr [rbp - 0x30]
    rcx = t2;

    // 0x141972d6b: mov r11, rcx
    r11 = v6495;

    // 0x141972d6e: add rax, qword ptr [rbp - 0xb8]
    rax = t121;

    // 0x141972d75: add rax, r12
    rax = t122;

    // 0x141972d78: add rax, rdi
    rax = t123;

    // 0x141972d7b: sub rdx, r14
    rdx = v6360;

    // 0x141972d7e: add rax, r14
    rax = v6520;

    // 0x141972d8b: add rcx, rax
    rcx = t124;

    // 0x141972d98: add rax, rdx
    rax = t125;

    // 0x141972d9b: add rax, 0x6f51d
    rax = t126;

    // 0x141972da5: add rcx, rax
    rcx = v6546;

    // 0x141972dac: mov rax, qword ptr [rbp - 0x48]
    rax = v3289;

    // 0x141972db7: mov r8, qword ptr [rbp - 0x68]
    r8 = v3349;

    // 0x141972dbe: mov r12, qword ptr [rbp - 8]
    r12 = v5587;

    // 0x141972dc2: or r12, qword ptr [rbp - 0xd0]
    r12 = t127;

    // 0x141972dd7: mov r9, qword ptr [rbp - 0x118]
    r9 = v3389;

    // 0x141972dde: imul rdx, r9
    rdx = t128;

    // 0x141972de2: or r8, r12
    r8 = t129;

    // 0x141972de5: mov r15, r12
    r15 = v6615;

    // 0x141972dec: imul r8, r9
    r8 = t130;

    // 0x141972dfa: mov rax, r8
    rax = v6652;

    // 0x141972dfd: imul rax, rsi
    rax = t131;

    // 0x141972e01: add rax, rdx
    rax = t132;

    // 0x141972e04: imul r8, rcx
    r8 = t133;

    // 0x141972e0c: imul rdx, r9
    rdx = t134;

    // 0x141972e10: imul r9, rsi
    r9 = t135;

    // 0x141972e14: lea rsi, [r8 + rdx]
    rsi = t136;

    // 0x141972e18: add rsi, qword ptr [rbp - 0x90]
    rsi = v6686;

    // 0x141972e1f: mov r14, qword ptr [rbp - 0x20]
    r14 = v6007;

    // 0x141972e23: imul rsi, r14
    rsi = t137;

    // 0x141972e27: add rax, rsi
    rax = t138;

    // 0x141972e33: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4616;

    // 0x141972e3a: mov rdi, rbx
    rdi = v6727;

    // 0x141972e40: mov rcx, r8
    rcx = v6672;

    // 0x141972e43: sub rcx, rsi
    rcx = t139;

    // 0x141972e46: add rdi, rdx
    rdi = v6678;

    // 0x141972e49: mov rdx, r9
    rdx = v6682;

    // 0x141972e4c: add rdx, rcx
    rdx = t140;

    // 0x141972e4f: mov r8, qword ptr [rbp - 0x10]
    r8 = v6067;

    // 0x141972e53: imul rdx, r8
    rdx = v6758;

    // 0x141972e57: add rax, rdx
    rax = t141;

    // 0x141972e5a: add rdi, rcx
    rdi = t142;

    // 0x141972e5d: sub rdi, rdx
    rdi = t143;

    // 0x141972e60: sub rcx, rdx
    rcx = t144;

    // 0x141972e63: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6378;

    // 0x141972e6b: add rax, rdi
    rax = v6772;

    // 0x141972e6e: sub rcx, rdi
    rcx = v6796;

    // 0x141972e75: add rcx, rax
    rcx = v6810;

    // 0x141972e84: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3402;

    // 0x141972e88: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3484;

    // 0x141972e8f: sub rcx, rdx
    rcx = t145;

    // 0x141972e9a: or r9, r11
    r9 = v6874;

    // 0x141972ea1: mov rdi, r11
    rdi = v6502;

    // 0x141972ea8: mov rax, rcx
    rax = v6864;

    // 0x141972eab: imul rax, r9
    rax = v6912;

    // 0x141972eaf: add rax, rdx
    rax = t146;

    // 0x141972eb6: mov r12, qword ptr [rbp - 0x98]
    r12 = v3415;

    // 0x141972ebd: mov r11, r12
    r11 = v6937;

    // 0x141972ec0: mov rax, qword ptr [rbp - 0x108]
    rax = v3843;

    // 0x141972ec7: sub r11, rax
    r11 = v6939;

    // 0x141972eca: imul r11, r9
    r11 = v6943;

    // 0x141972ece: add r11, rax
    r11 = v6951;

    // 0x141972ed1: mov rax, qword ptr [rbp - 0x58]
    rax = v3551;

    // 0x141972ed5: or rax, rsi
    rax = v6804;

    // 0x141972ed8: or rax, r15
    rax = v6639;

    // 0x141972edb: or rdi, r14
    rdi = v6696;

    // 0x141972ede: or rdi, rax
    rdi = t147;

    // 0x141972ee1: or rdi, r8
    rdi = t148;

    // 0x141972ef2: imul rax, rdi
    rax = t149;

    // 0x141972f00: add r15, rax
    r15 = t150;

    // 0x141972f03: imul r15, qword ptr [rbp - 0x128]
    r15 = t151;

    // 0x141972f0b: mov r14, rbx
    r14 = v6727;

    // 0x141972f11: or eax, r12d
    rax = t152;

    // 0x141972f14: lea r8d, [rbx + r12]
    r8 = t153;

    // 0x141972f18: mov edx, r8d
    rdx = t153;

    // 0x141972f27: and edx, r13d
    rdx = t154;

    // 0x141972f37: mov rax, r12
    rax = v6937;

    // 0x141972f3a: shr rax, 0x1a
    rax = t155;

    // 0x141972f3e: lea esi, [r14 + rax]
    rsi = t156;

    // 0x141972f42: or r14d, eax
    r14 = t157;

    // 0x141972f49: seta dil
    rdi = t158;

    // 0x141972f52: seta bl
    rbx = t159;

    // 0x141972f55: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4971;

    // 0x141972f5c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5122;

    // 0x141972f63: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5212;

    // 0x141972f6e: add esi, edi
    rsi = t160;

    // 0x141972f70: mov edx, esi
    rdx = t160;

    // 0x141972f72: and edx, r13d
    rdx = t161;

    // 0x141972f75: sub esi, r14d
    rsi = t162;

    // 0x141972f78: sub esi, ebx
    rsi = t163;

    // 0x141972f7a: and r13d, esi
    r13 = t164;

    // 0x141972f7d: shl rsi, 0x1a
    rsi = t165;

    // 0x141972f81: or r8, rsi
    r8 = v7212;

    // 0x141972f84: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4616;

    // 0x141972f8f: mov rsi, r12
    rsi = v6937;

    // 0x141972f92: shr rsi, 0x34
    rsi = t166;

    // 0x141972f99: mov r12, rcx
    r12 = v7228;

    // 0x141972f9c: or r9d, esi
    r9 = t167;

    // 0x141972fa4: seta cl
    rcx = t168;

    // 0x141972fa7: add eax, edi
    rax = t169;

    // 0x141972fb1: sete r10b
    r10 = t170;

    // 0x141972fb5: and r10d, edi
    r10 = t171;

    // 0x141972fb8: or r10d, ecx
    r10 = t172;

    // 0x141972fc0: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3187;

    // 0x141972fc7: mov r13, qword ptr [rbp - 0x30]
    r13 = v6576;

    // 0x141972fce: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6830;

    // 0x141972fd6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6918;

    // 0x141972fe2: seta al
    rax = t173;

    // 0x141972fec: mov r11, rcx
    r11 = v7329;

    // 0x141972fef: add r14d, ebx
    r14 = t174;

    // 0x141972ff2: neg r14d
    r14 = t175;

    // 0x141972ffe: sete cl
    rcx = t176;

    // 0x141973001: and ecx, ebx
    rcx = t177;

    // 0x141973003: or ecx, eax
    rcx = t178;

    // 0x141973005: add ecx, r9d
    rcx = t179;

    // 0x141973008: mov rax, r12
    rax = v7246;

    // 0x14197300b: add eax, esi
    rax = t180;

    // 0x14197300d: add eax, r10d
    rax = t181;

    // 0x141973010: sub eax, ecx
    rax = t182;

    // 0x141973012: mov rcx, rax
    rcx = v7476;

    // 0x14197301f: and rax, r8
    rax = t183;

    // 0x141973022: shl rcx, 0x34
    rcx = t184;

    // 0x141973026: or rax, rcx
    rax = t185;

    // 0x141973029: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3454;

    // 0x141973030: sub rcx, rax
    rcx = t186;

    // 0x141973033: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6881;

    // 0x141973037: imul rcx, rdx
    rcx = v7511;

    // 0x14197303b: add rcx, rax
    rcx = t187;

    // 0x141973045: mov rax, qword ptr [rbp - 0x98]
    rax = v3415;

    // 0x14197304c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3467;

    // 0x141973053: sub rcx, rax
    rcx = t188;

    // 0x141973056: imul rcx, rdx
    rcx = v7548;

    // 0x14197305a: add rcx, rax
    rcx = t189;

    // 0x14197306e: mov r15, qword ptr [rbp - 0x50]
    r15 = v6993;

    // 0x141973072: imul rax, r15
    rax = t190;

    // 0x141973080: add rcx, rax
    rcx = t191;

    // 0x141973083: imul rcx, qword ptr [rbp - 0x160]
    rcx = t192;

    // 0x14197309f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3482;

    // 0x1419730a6: imul rax, rdx
    rax = t193;

    // 0x1419730aa: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3582;

    // 0x1419730bf: add rsi, rax
    rsi = v7623;

    // 0x1419730c2: mov rax, qword ptr [rbp - 0x140]
    rax = v3646;

    // 0x1419730c9: mov r14, qword ptr [rbp - 8]
    r14 = v6615;

    // 0x1419730cd: imul rax, r14
    rax = t194;

    // 0x1419730d1: imul rcx, rdx
    rcx = t195;

    // 0x1419730d5: mov r8, qword ptr [rbp - 0x148]
    r8 = v3612;

    // 0x1419730dc: sub r8, rax
    r8 = t196;

    // 0x1419730df: mov rdi, rax
    rdi = v7647;

    // 0x1419730e2: add r8, rcx
    r8 = t197;

    // 0x1419730e5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6007;

    // 0x1419730e9: mov rax, rbx
    rax = v7675;

    // 0x1419730ec: mov r10, qword ptr [rbp - 0x18]
    r10 = v6378;

    // 0x1419730f0: or rax, r10
    rax = v7677;

    // 0x1419730f3: mov r9, qword ptr [rbp - 0x10]
    r9 = v6067;

    // 0x1419730f7: or rax, r9
    rax = t198;

    // 0x1419730fa: imul rax, r8
    rax = t199;

    // 0x14197310c: add rcx, qword ptr [rbp - 0x158]
    rcx = t200;

    // 0x141973113: add rsi, rdi
    rsi = t201;

    // 0x141973116: sub rcx, rdi
    rcx = t202;

    // 0x141973119: add rsi, rax
    rsi = t203;

    // 0x14197311c: sub rcx, rax
    rcx = t204;

    // 0x141973129: add rax, rcx
    rax = t205;

    // 0x14197312c: mov r8, qword ptr [rbp - 0x28]
    r8 = v6502;

    // 0x141973134: add rax, rsi
    rax = v7734;

    // 0x141973148: imul rax, r15
    rax = t206;

    // 0x141973156: add rcx, rax
    rcx = t207;

    // 0x141973159: imul rcx, qword ptr [rbp - 0x80]
    rcx = t208;

    // 0x141973165: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3510;

    // 0x14197316c: sub rcx, rdx
    rcx = t209;

    // 0x141973179: sete al
    rax = t210;

    // 0x14197317c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5972;

    // 0x141973183: and esi, eax
    rsi = t211;

    // 0x141973185: or rsi, qword ptr [rbp - 0xb0]
    rsi = v7846;

    // 0x14197318c: or rsi, r9
    rsi = t212;

    // 0x14197318f: imul rsi, rcx
    rsi = t213;

    // 0x141973193: mov rax, rdx
    rax = v7621;

    // 0x141973196: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4838;

    // 0x14197319d: sub rdx, rax
    rdx = t214;

    // 0x1419731a0: add rax, rsi
    rax = t215;

    // 0x1419731a3: sub rdx, rsi
    rdx = t216;

    // 0x1419731a6: sub rcx, rsi
    rcx = t217;

    // 0x1419731ad: mov rdi, r10
    rdi = v7679;

    // 0x1419731b0: add rax, rdx
    rax = v7883;

    // 0x1419731b3: sub rcx, rdx
    rcx = v7899;

    // 0x1419731b6: mov r10, r8
    r10 = v7760;

    // 0x1419731bd: add rcx, rax
    rcx = v7913;

    // 0x1419731d5: mov r8, qword ptr [rbp - 0x58]
    r8 = v3551;

    // 0x1419731dd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6096;

    // 0x1419731e1: sub rdx, rax
    rdx = v7970;

    // 0x1419731f1: imul rcx, r9
    rcx = v7982;

    // 0x1419731f5: add rcx, rax
    rcx = v7990;

    // 0x14197321d: add rdx, rax
    rdx = v8022;

    // 0x141973227: mov rax, r8
    rax = v7964;

    // 0x141973242: add rcx, r8
    rcx = v8061;

    // 0x141973245: imul rcx, r14
    rcx = t218;

    // 0x141973249: sub r8, rcx
    r8 = t219;

    // 0x141973256: add rdx, r8
    rdx = t220;

    // 0x141973259: imul rdx, rbx
    rdx = t221;

    // 0x14197325d: sub r8, rdx
    r8 = t222;

    // 0x141973260: imul r9, r8
    r9 = v8097;

    // 0x141973264: sub r8, r9
    r8 = t223;

    // 0x141973271: add rsi, r8
    rsi = t224;

    // 0x141973286: sub r8, rsi
    r8 = v8109;

    // 0x141973289: add r8, rdi
    r8 = t225;

    // 0x141973290: add rax, qword ptr [rbp - 0x60]
    rax = v3441;

    // 0x141973294: add rax, rcx
    rax = t226;

    // 0x141973297: add rax, rdx
    rax = t227;

    // 0x14197329a: add rax, r9
    rax = t228;

    // 0x14197329d: add rax, rsi
    rax = v8181;

    // 0x1419732a0: add rax, r8
    rax = v8189;

    // 0x1419732a3: add rax, r13
    rax = t229;

    // 0x1419732b0: add rcx, rax
    rcx = t230;

    // 0x1419732b3: mov r12, r11
    r12 = v7394;

    // 0x1419732bd: pop rbp
    rbp = v2057;

    // 0x140a3598a: mov rbp, rsp
    rbp = v8238;

    // 0x140a35994: mov rax, qword ptr [r12]
    rax = v7331;

    // 0x140a3599f: mov rax, qword ptr [r12 + 8]
    rax = v7344;

    // 0x140a359a8: mov rax, qword ptr [r12 + 0x30]
    rax = v7357;

    // 0x140a359b6: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140a359be: mov r13, qword ptr [r12 + 0x198]
    r13 = v8034;

    // 0x140a35a00: mov rcx, r11
    rcx = v8355;

    // 0x140a35a13: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6955;

    // 0x140a35a23: add rsi, rax
    rsi = v8347;

    // 0x140a35a2d: mov rax, qword ptr [r12 + 0x88]
    rax = v7027;

    // 0x140a35a39: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x140a35a41: mov rax, qword ptr [r12 + 0xe8]
    rax = v7525;

    // 0x140a35a50: mov rax, qword ptr [r12 + 0xf0]
    rax = v7560;

    // 0x140a35a5c: mov rax, qword ptr [r12 + 0xf8]
    rax = v7597;

    // 0x140a35a6b: mov rax, qword ptr [r12 + 0x100]
    rax = v7766;

    // 0x140a35a77: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140a35a86: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140a35a95: mov rax, qword ptr [r12 + 0x158]
    rax = v7801;

    // 0x140a35aa4: mov rax, qword ptr [r12 + 0x170]
    rax = v7935;

    // 0x140a35ad2: mov rcx, r11
    rcx = v8355;

    // 0x140a35ad8: mov rax, rcx
    rax = v8558;

    // 0x140a35af2: add r9, rsi
    r9 = v8590;

    // 0x140a35b20: add rdi, rsi
    rdi = v8637;

    // 0x140a35b35: mov r14, rax
    r14 = v8681;

    // 0x140a35b45: mov rsi, r8
    rsi = v8301;

    // 0x140a35b48: mov r12, r8
    r12 = v8301;

    // 0x140a35b8c: mov rsi, r14
    rsi = v8683;

    // 0x140a35ba9: add rax, rcx
    rax = v8737;

    // 0x140a35be1: sub rcx, r8
    rcx = v8859;

    // 0x140a35bf4: add rax, r8
    rax = v8885;

    // 0x140a35bff: add rax, r14
    rax = v8893;

    // 0x140a35c13: mov r12, r13
    r12 = v8303;

    // 0x140a35c3a: add rcx, r8
    rcx = v8939;

    // 0x140a35c6e: sub r8, r14
    r8 = v9025;

    // 0x140a35c81: add rcx, r14
    rcx = v9051;

    // 0x140a35c95: add rax, r13
    rax = v9069;

    // 0x140a35ca9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8534;

    // 0x140a35cad: mov r14, rsi
    r14 = v9102;

    // 0x140a35cb0: xor r14, r8
    r14 = v9100;

    // 0x140a35cb7: mov rcx, r14
    rcx = v9113;

    // 0x140a35cbe: mov rax, r14
    rax = v9113;

    // 0x140a35cd2: mov r13, rsi
    r13 = v9102;

    // 0x140a35cd5: mov r15, rsi
    r15 = v9102;

    // 0x140a35cd8: xor r13, rdx
    r13 = v9142;

    // 0x140a35cdf: mov rcx, r13
    rcx = v9155;

    // 0x140a35ce6: mov rsi, r13
    rsi = v9155;

    // 0x140a35d08: mov r14, r15
    r14 = v9146;

    // 0x140a35d0b: xor r14, rdx
    r14 = v9206;

    // 0x140a35d12: mov rcx, r14
    rcx = v9217;

    // 0x140a35d19: mov r8, r14
    r8 = v9217;

    // 0x140a35d20: shr r8, cl
    r8 = v9232;

    // 0x140a35d37: mov r14, r15
    r14 = v9146;

    // 0x140a35d3a: xor r14, rdx
    r14 = v9264;

    // 0x140a35d41: mov rcx, r14
    rcx = v9275;

    // 0x140a35d48: mov r13, r14
    r13 = v9275;

    // 0x140a35da1: mov rax, r15
    rax = v9146;

    // 0x140a35da4: xor rax, rdx
    rax = v9384;

    // 0x140a35dab: mov rcx, rax
    rcx = v9395;

    // 0x140a35db2: mov r13, rax
    r13 = v9395;

    // 0x140a35dff: mov rdi, rcx
    rdi = v9489;

    // 0x140a35e0c: mov rsi, r10
    rsi = v8299;

    // 0x140a35e16: mov rcx, rsi
    rcx = v9504;

    // 0x140a35e1d: mov rax, rsi
    rax = v9504;

    // 0x140a35e2a: mov r13, rdi
    r13 = v9533;

    // 0x140a35e42: mov rsi, r10
    rsi = v8299;

    // 0x140a35e4c: mov rcx, rsi
    rcx = v9575;

    // 0x140a35e53: mov rdi, rsi
    rdi = v9575;

    // 0x140a35e74: mov r9, rcx
    r9 = v9624;

    // 0x140a35e88: mov rsi, r10
    rsi = v8299;

    // 0x140a35e92: mov rcx, rsi
    rcx = v9655;

    // 0x140a35e99: mov r8, rsi
    r8 = v9655;

    // 0x140a35eb7: mov rsi, r10
    rsi = v8299;

    // 0x140a35ec1: mov rcx, rsi
    rcx = v9713;

    // 0x140a35ec8: mov rdi, rsi
    rdi = v9713;

    // 0x140a35edf: mov r15, rcx
    r15 = v9744;

    // 0x140a35f00: mov rsi, rcx
    rsi = v9784;

    // 0x140a35f21: sub r8, r14
    r8 = v9828;

    // 0x140a35f28: mov rcx, r15
    rcx = v9751;

    // 0x140a35f36: mov rdi, rdx
    rdi = v9865;

    // 0x140a35f4a: mov rcx, r10
    rcx = v9878;

    // 0x140a35f51: mov rsi, r10
    rsi = v9878;

    // 0x140a35f5b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8377;

    // 0x140a35f7d: add r8, r14
    r8 = v9804;

    // 0x140a35f80: sub rsi, r8
    rsi = v9951;

    // 0x140a35f94: add r15, r8
    r15 = v9958;

    // 0x140a35fa1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8441;

    // 0x140a35fa5: mov rsi, rdi
    rsi = v9998;

    // 0x140a35fa8: xor rsi, rax
    rsi = t231;

    // 0x140a35fab: imul rsi, rax
    rsi = t232;

    // 0x140a35faf: mov rcx, rsi
    rcx = v10009;

    // 0x140a35fb2: shr rcx, 0x3c
    rcx = t233;

    // 0x140a35fb6: mov rdx, rsi
    rdx = v10009;

    // 0x140a35fb9: shr rdx, 0x20
    rdx = t234;

    // 0x140a35fbd: shr rdx, cl
    rdx = t235;

    // 0x140a35fc0: xor rdx, rsi
    rdx = t236;

    // 0x140a35fc3: mov rsi, rdi
    rsi = v9998;

    // 0x140a35fc6: mov r14, rdi
    r14 = v9998;

    // 0x140a35fd3: xor rsi, r8
    rsi = t237;

    // 0x140a35fd6: imul rsi, r8
    rsi = t238;

    // 0x140a35fda: mov rcx, rsi
    rcx = v10058;

    // 0x140a35fdd: shr rcx, 0x3c
    rcx = t239;

    // 0x140a35fe1: mov rdi, rsi
    rdi = v10058;

    // 0x140a35fe4: shr rdi, 0x20
    rdi = t240;

    // 0x140a35fe8: shr rdi, cl
    rdi = t241;

    // 0x140a35feb: imul rdx, rax
    rdx = t242;

    // 0x140a35fef: xor rdi, rsi
    rdi = t243;

    // 0x140a35ff2: imul rdi, r8
    rdi = t244;

    // 0x140a35ff6: xor rdi, rdx
    rdi = t245;

    // 0x140a35ff9: mov rax, r14
    rax = v10047;

    // 0x140a36006: xor rax, rsi
    rax = t246;

    // 0x140a36009: imul rax, rsi
    rax = t247;

    // 0x140a3600d: mov rcx, rax
    rcx = v10120;

    // 0x140a36010: shr rcx, 0x3c
    rcx = t248;

    // 0x140a36014: mov r8, rax
    r8 = v10120;

    // 0x140a36017: shr r8, 0x20
    r8 = t249;

    // 0x140a3601b: shr r8, cl
    r8 = t250;

    // 0x140a36028: xor rcx, rdi
    rcx = t251;

    // 0x140a3602b: xor r8, rax
    r8 = t252;

    // 0x140a3602e: imul r8, rsi
    r8 = t253;

    // 0x140a36032: xor r8, rdx
    r8 = t254;

    // 0x140a3603f: xor rax, r8
    rax = t255;

    // 0x140a36042: mov r13, r12
    r13 = v8937;

    // 0x140a36048: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8798;

    // 0x140a36059: sub r12, r15
    r12 = v10198;

    // 0x140a36067: or rax, rcx
    rax = t256;

    // 0x140a3606a: sete al
    rax = t257;

    // 0x140a3606d: and al, dil
    rax = t258;

    // 0x140a36070: mov rsi, r14
    rsi = v10047;

    // 0x140a3607d: xor rsi, rdi
    rsi = t259;

    // 0x140a36080: imul rsi, rdi
    rsi = t260;

    // 0x140a36084: mov rcx, rsi
    rcx = v10252;

    // 0x140a36087: shr rcx, 0x3c
    rcx = t261;

    // 0x140a3608b: mov r8, rsi
    r8 = v10252;

    // 0x140a3608e: shr r8, 0x20
    r8 = t262;

    // 0x140a36092: shr r8, cl
    r8 = t263;

    // 0x140a36095: xor r8, rsi
    r8 = t264;

    // 0x140a36098: imul r8, rdi
    r8 = t265;

    // 0x140a3609c: xor r8, rdx
    r8 = t266;

    // 0x140a360ae: sete sil
    rsi = t267;

    // 0x140a360b2: mov r10, rsi
    r10 = v10316;

    // 0x140a360b5: mov rsi, r14
    rsi = v10047;

    // 0x140a360c2: xor rsi, rdi
    rsi = t268;

    // 0x140a360c5: imul rsi, rdi
    rsi = t269;

    // 0x140a360c9: mov rcx, rsi
    rcx = v10331;

    // 0x140a360cc: shr rcx, 0x3c
    rcx = t270;

    // 0x140a360d0: mov r8, rsi
    r8 = v10331;

    // 0x140a360d3: shr r8, 0x20
    r8 = t271;

    // 0x140a360d7: shr r8, cl
    r8 = t272;

    // 0x140a360e0: mov rbx, r10
    rbx = v10362;

    // 0x140a360e7: xor r8, rsi
    r8 = t273;

    // 0x140a360ea: imul r8, rdi
    r8 = t274;

    // 0x140a360ee: xor r8, rdx
    r8 = t275;

    // 0x140a360f8: mov rax, r8
    rax = v10393;

    // 0x140a360fb: sub rax, r15
    rax = v10411;

    // 0x140a360fe: sub rax, r12
    rax = v10413;

    // 0x140a36101: mov rdx, r14
    rdx = v10047;

    // 0x140a3610e: xor rdx, rsi
    rdx = t276;

    // 0x140a36111: imul rdx, rsi
    rdx = t277;

    // 0x140a36115: mov rcx, rdx
    rcx = v10440;

    // 0x140a36118: shr rcx, 0x3c
    rcx = t278;

    // 0x140a3611c: mov rdi, rdx
    rdi = v10440;

    // 0x140a3611f: shr rdi, 0x20
    rdi = t279;

    // 0x140a36123: shr rdi, cl
    rdi = t280;

    // 0x140a36130: add r11, rax
    r11 = t281;

    // 0x140a36133: xor rdi, rdx
    rdi = t282;

    // 0x140a36136: imul rdi, rsi
    rdi = t283;

    // 0x140a3613a: mov rax, r14
    rax = v10047;

    // 0x140a36147: xor rax, rdx
    rax = t284;

    // 0x140a3614a: imul rax, rdx
    rax = t285;

    // 0x140a3614e: mov rcx, rax
    rcx = v10501;

    // 0x140a36151: shr rcx, 0x3c
    rcx = t286;

    // 0x140a36155: mov rsi, rax
    rsi = v10501;

    // 0x140a36158: shr rsi, 0x20
    rsi = t287;

    // 0x140a3615c: shr rsi, cl
    rsi = t288;

    // 0x140a3615f: xor rsi, rax
    rsi = t289;

    // 0x140a36162: imul rsi, rdx
    rsi = t290;

    // 0x140a36166: xor rdi, rsi
    rdi = t291;

    // 0x140a36173: xor rdx, rdi
    rdx = t292;

    // 0x140a36176: mov rax, r14
    rax = v10047;

    // 0x140a36183: xor rax, rdi
    rax = t293;

    // 0x140a36186: imul rax, rdi
    rax = t294;

    // 0x140a3618a: mov rcx, rax
    rcx = v10568;

    // 0x140a3618d: shr rcx, 0x3c
    rcx = t295;

    // 0x140a36191: mov r10, rax
    r10 = v10568;

    // 0x140a36194: shr r10, 0x20
    r10 = t296;

    // 0x140a36198: shr r10, cl
    r10 = t297;

    // 0x140a3619b: xor r10, rax
    r10 = t298;

    // 0x140a3619e: imul r10, rdi
    r10 = t299;

    // 0x140a361a2: xor r10, rsi
    r10 = t300;

    // 0x140a361af: xor rcx, r10
    rcx = t301;

    // 0x140a361b6: mov r8, qword ptr [rbp - 0x20]
    r8 = v8771;

    // 0x140a361c4: add rdi, r15
    rdi = v9988;

    // 0x140a361d1: sub rax, rdi
    rax = v10649;

    // 0x140a361e0: or rcx, rdx
    rcx = t302;

    // 0x140a361e3: sete dl
    rdx = t303;

    // 0x140a361e6: mov r10, r14
    r10 = v10047;

    // 0x140a361e9: mov r9, r14
    r9 = v10047;

    // 0x140a361f6: xor r10, rbx
    r10 = t304;

    // 0x140a361f9: imul r10, rbx
    r10 = t305;

    // 0x140a361fd: mov rcx, r10
    rcx = v10698;

    // 0x140a36200: shr rcx, 0x3c
    rcx = t306;

    // 0x140a36204: mov r14, r10
    r14 = v10698;

    // 0x140a36207: shr r14, 0x20
    r14 = t307;

    // 0x140a3620b: shr r14, cl
    r14 = t308;

    // 0x140a3620e: and dl, r8b
    rdx = t309;

    // 0x140a36211: xor r14, r10
    r14 = t310;

    // 0x140a36214: imul r14, rbx
    r14 = t311;

    // 0x140a36218: xor r14, rsi
    r14 = t312;

    // 0x140a3622b: sete r8b
    r8 = t313;

    // 0x140a36239: xor r9, rbx
    r9 = t314;

    // 0x140a3623c: imul r9, rbx
    r9 = t315;

    // 0x140a36240: mov rcx, r9
    rcx = v10780;

    // 0x140a36243: shr rcx, 0x3c
    rcx = t316;

    // 0x140a36247: mov r14, r9
    r14 = v10780;

    // 0x140a3624a: shr r14, 0x20
    r14 = t317;

    // 0x140a3624e: shr r14, cl
    r14 = t318;

    // 0x140a36257: xor r14, r9
    r14 = t319;

    // 0x140a3625a: imul r14, rbx
    r14 = t320;

    // 0x140a3625e: xor r14, rsi
    r14 = t321;

    // 0x140a36261: sub r14, r15
    r14 = v10829;

    // 0x140a36264: sub r14, r12
    r14 = v10836;

    // 0x140a36267: sub r14, r11
    r14 = v10844;

    // 0x140a3626a: sub r14, rax
    r14 = v10852;

    // 0x140a36277: add rcx, r14
    rcx = t322;

    // 0x140a3627a: add rdi, qword ptr [rbp - 0x98]
    rdi = v8260;

    // 0x140a36281: add rdi, rax
    rdi = v10878;

    // 0x140a3628e: add rax, rdi
    rax = t323;

    // 0x140a36295: mov rbx, r8
    rbx = v10811;

    // 0x140a3629c: add rax, rcx
    rax = v10896;

    // 0x140a362a6: mov r8, r13
    r8 = v10185;

    // 0x140a362af: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9461;

    // 0x140a362b6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8273;

    // 0x140a362ba: sub rdi, rsi
    rdi = v10960;

    // 0x140a362bd: mov r13, qword ptr [rbp - 0x38]
    r13 = v9533;

    // 0x140a362c1: mov rax, r13
    rax = v10970;

    // 0x140a362c8: mov r10, qword ptr [rbp - 0x60]
    r10 = v9922;

    // 0x140a362cc: or r10, qword ptr [rbp - 0x80]
    r10 = v9810;

    // 0x140a362d0: add rsi, rax
    rsi = v10974;

    // 0x140a362d3: mov r11, qword ptr [rbp - 0x90]
    r11 = v8506;

    // 0x140a362da: sub r11, rsi
    r11 = v10995;

    // 0x140a362e5: add rax, r11
    rax = v11005;

    // 0x140a362e8: sub rdi, rax
    rdi = v10962;

    // 0x140a362f8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8301;

    // 0x140a362fc: mov rcx, rdx
    rcx = v11045;

    // 0x140a362ff: sub rcx, rsi
    rcx = v11047;

    // 0x140a36312: mov r14, r8
    r14 = v10940;

    // 0x140a36329: xor rax, qword ptr [rbp - 0x40]
    rax = t324;

    // 0x140a3632d: sub rax, rsi
    rax = v11097;

    // 0x140a36330: sub rax, r11
    rax = v11104;

    // 0x140a36333: mov r12, qword ptr [rbp - 0x48]
    r12 = v10208;

    // 0x140a3633b: sub rdi, rax
    rdi = v11028;

    // 0x140a3633e: mov r9, qword ptr [rbp - 0x10]
    r9 = v10362;

    // 0x140a36346: sub rcx, r11
    rcx = v11057;

    // 0x140a36349: sub rcx, rax
    rcx = v11140;

    // 0x140a3634c: sub rcx, rdi
    rcx = v11148;

    // 0x140a3635c: add r11, rsi
    r11 = v10987;

    // 0x140a3635f: add r11, rax
    r11 = v11122;

    // 0x140a36362: add r11, rdi
    r11 = v11136;

    // 0x140a36365: or rbx, qword ptr [rbp - 0x68]
    rbx = v10659;

    // 0x140a3636d: add r11, r8
    r11 = v11205;

    // 0x140a3637d: mov rcx, rdx
    rcx = v11045;

    // 0x140a36380: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8493;

    // 0x140a36387: sub rcx, rsi
    rcx = t325;

    // 0x140a3638a: add rcx, rax
    rcx = t326;

    // 0x140a3638d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8286;

    // 0x140a36391: sub rdx, rsi
    rdx = t327;

    // 0x140a36394: mov r14, r12
    r14 = v11120;

    // 0x140a36397: or r14, r9
    r14 = v11134;

    // 0x140a3639a: or r14, r10
    r14 = v10980;

    // 0x140a3639d: or r14, r13
    r14 = v10970;

    // 0x140a363a4: lea rax, [rdx + rsi]
    rax = v11228;

    // 0x140a363a8: sub rcx, rdx
    rcx = v11238;

    // 0x140a363b5: add rdx, rcx
    rdx = t328;

    // 0x140a363bc: add rdx, rax
    rdx = v11283;

    // 0x140a363cd: mov rax, qword ptr [rbp - 0x28]
    rax = v8413;

    // 0x140a363d1: imul rcx, rax
    rcx = t329;

    // 0x140a363d9: mov r12, rbx
    r12 = v11198;

    // 0x140a363dc: add rcx, rax
    rcx = v11328;

    // 0x140a363e3: mov rax, qword ptr [rbp - 0x58]
    rax = v9461;

    // 0x140a363e7: mov r9, rax
    r9 = v11359;

    // 0x140a36411: or r8, r10
    r8 = v11399;

    // 0x140a3643d: mov r10, qword ptr [rbp - 0xe8]
    r10 = v8916;

    // 0x140a36444: mov r13, qword ptr [rbp - 0xe0]
    r13 = v9081;

    // 0x140a3648a: or rax, rcx
    rax = v11585;

    // 0x140a36497: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10940;

    // 0x140a364a5: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8428;

    // 0x140a364ac: sub rsi, rax
    rsi = v11618;

    // 0x140a364b3: sub rcx, rax
    rcx = v11610;

    // 0x140a364b6: add rax, rsi
    rax = v11628;

    // 0x140a364b9: sub rcx, rsi
    rcx = v11632;

    // 0x140a364c9: mov rsi, r12
    rsi = v11338;

    // 0x140a364d0: add r10, rax
    r10 = v11640;

    // 0x140a364e0: mov r13, qword ptr [rbp - 0x50]
    r13 = v8441;

    // 0x140a364e4: mov rdx, r13
    rdx = v11689;

    // 0x140a364e7: sub rdx, rcx
    rdx = t330;

    // 0x140a364f4: add rax, rdx
    rax = t331;

    // 0x140a364f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v10980;

    // 0x140a364fb: or r9, qword ptr [rbp - 0x38]
    r9 = v9533;

    // 0x140a36506: sub r15, r9
    r15 = v11724;

    // 0x140a36516: sub rax, r9
    rax = v11703;

    // 0x140a36519: add r9, rcx
    r9 = v11682;

    // 0x140a3651c: mov r12, qword ptr [rbp - 0x48]
    r12 = v10208;

    // 0x140a36524: sub rax, rdx
    rax = v11750;

    // 0x140a36527: add r9, rdx
    r9 = v11758;

    // 0x140a36537: mov rdx, rsi
    rdx = v11666;

    // 0x140a3653a: or rdx, qword ptr [rbp - 0x10]
    rdx = v10362;

    // 0x140a36542: add r8, rax
    r8 = v11790;

    // 0x140a3654f: mov rax, qword ptr [rbp - 0x110]
    rax = v8454;

    // 0x140a36556: imul r9, rax
    r9 = t332;

    // 0x140a3655e: mov r15, rsi
    r15 = v11666;

    // 0x140a36568: add r9, rax
    r9 = v11821;

    // 0x140a3656b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8467;

    // 0x140a3656f: mov rcx, rsi
    rcx = v11852;

    // 0x140a36572: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8534;

    // 0x140a36576: sub rcx, rbx
    rcx = v11854;

    // 0x140a36587: imul rax, rsi
    rax = t333;

    // 0x140a3658b: sub rax, rbx
    rax = v11872;

    // 0x140a3658e: sub rax, rcx
    rax = v11876;

    // 0x140a36595: add rax, rcx
    rax = v11866;

    // 0x140a36598: add rax, rbx
    rax = v11856;

    // 0x140a3659b: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9784;

    // 0x140a365a9: mov ecx, r13d
    rcx = t334;

    // 0x140a365b0: mov r14, qword ptr [rbp - 0x118]
    r14 = v8480;

    // 0x140a365b7: sub r14, rcx
    r14 = t335;

    // 0x140a365ba: mov sil, byte ptr [rbp - 1]
    rsi = t336;

    // 0x140a365c8: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10921;

    // 0x140a365cf: mov r13, qword ptr [rbp - 0xd8]
    r13 = v8223;

    // 0x140a365de: mov r11, qword ptr [rbp - 0x30]
    r11 = v11307;

    // 0x140a365e6: mov r11, qword ptr [rbp - 0x28]
    r11 = v11340;

    // 0x140a36618: or rax, r12
    rax = v12066;

    // 0x140a3661b: or rax, rdx
    rax = v12068;

    // 0x140a3661e: imul rax, r14
    rax = v11930;

    // 0x140a36622: add rax, rcx
    rax = t337;

    // 0x140a36636: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8506;

    // 0x140a3663d: imul rax, rcx
    rax = t338;

    // 0x140a36641: mov r14, qword ptr [rbp - 0xa0]
    r14 = v11666;

    // 0x140a3664c: add rax, rcx
    rax = v12107;

    // 0x140a36670: xor rax, qword ptr [rbp - 0x40]
    rax = t339;

    // 0x140a36674: mov r9, qword ptr [rbp - 0x128]
    r9 = v8519;

    // 0x140a3667b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v9476;

    // 0x140a36682: sub r9, r10
    r9 = v12164;

    // 0x140a3668f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9533;

    // 0x140a366a9: add r10, rsi
    r10 = v12190;

    // 0x140a366ac: sub rax, r10
    rax = v12157;

    // 0x140a366b4: add rsi, rax
    rsi = v12210;

    // 0x140a366b7: sub r9, rsi
    r9 = v12168;

    // 0x140a366c7: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8426;

    // 0x140a366ce: add rcx, rdi
    rcx = v12239;

    // 0x140a366d1: sub rdi, r10
    rdi = v12239;

    // 0x140a366d7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8377;

    // 0x140a366de: sub rsi, r10
    rsi = v12265;

    // 0x140a366e1: sub rsi, rax
    rsi = v12267;

    // 0x140a366e8: sub r9, rsi
    r9 = v12222;

    // 0x140a366eb: mov r11, qword ptr [rbp - 0x10]
    r11 = v10362;

    // 0x140a366f3: sub rdi, rax
    rdi = v12257;

    // 0x140a366f6: sub rdi, rsi
    rdi = v12301;

    // 0x140a366f9: mov r8, rsi
    r8 = v12283;

    // 0x140a366fc: sub rdi, r9
    rdi = v12309;

    // 0x140a36710: add rax, r10
    rax = v12194;

    // 0x140a36713: add rax, r8
    rax = v12317;

    // 0x140a36716: add rax, r9
    rax = v12297;

    // 0x140a36719: add rax, rsi
    rax = v12337;

    // 0x140a36723: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9340;

    // 0x140a3672a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v10393;

    // 0x140a36731: sub rdi, rsi
    rdi = t340;

    // 0x140a3673e: add rax, rdi
    rax = t341;

    // 0x140a36741: add rsi, qword ptr [rbp - 0x98]
    rsi = t342;

    // 0x140a36748: mov rdi, rsi
    rdi = v12406;

    // 0x140a36755: add rsi, rdi
    rsi = t343;

    // 0x140a3675c: add rsi, rax
    rsi = v12418;

    // 0x140a36770: add rax, rdx
    rax = v12449;

    // 0x140a36778: sub rdx, rax
    rdx = v12186;

    // 0x140a36785: add rsi, rdx
    rsi = v12471;

    // 0x140a3678d: sub rdx, rsi
    rdx = v12463;

    // 0x140a3679a: add rdi, rdx
    rdi = v12493;

    // 0x140a367a1: sub rdx, rdi
    rdx = v12485;

    // 0x140a367ae: add r8, rdx
    r8 = v12515;

    // 0x140a367b5: sub rdx, r8
    rdx = v12507;

    // 0x140a367c2: add r9, rdx
    r9 = v12537;

    // 0x140a367ca: sub rdx, r9
    rdx = v12529;

    // 0x140a367d7: add r10, rdx
    r10 = v12559;

    // 0x140a367df: add rcx, rax
    rcx = v12241;

    // 0x140a367e2: add rcx, rsi
    rcx = v12573;

    // 0x140a367e5: add rcx, rdi
    rcx = v12581;

    // 0x140a367e8: add rcx, r8
    rcx = v12589;

    // 0x140a367eb: add rcx, r9
    rcx = v12597;

    // 0x140a367ee: add rcx, r10
    rcx = v12605;

    // 0x140a367fe: add rax, r15
    rax = t344;

    // 0x140a36801: mov r12, r13
    r12 = v11956;

    // 0x140a3680b: pop rbp
    rbp = v8233;

    // 0x140453e88: mov rsp, r12
    rsp = v12639;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11209;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11980;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6955;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11993;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11672;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11811;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11844;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11904;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12086;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12119;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12365;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12673;

    // 0x14014ff7b: mov rax, rcx
    rax = v12667;

    // 0x14014ff88: mov r10, rsi
    r10 = v12801;

    // 0x14014ff8b: imul r10, r8
    r10 = t345;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12809;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t346;

    // 0x14014ff96: mov rcx, r10
    rcx = v12809;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t347;

    // 0x14014ff9d: shr rbx, cl
    rbx = t348;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12723;

    // 0x14014ffa3: xor rbx, r10
    rbx = t349;

    // 0x14014ffa6: imul rbx, r8
    rbx = t350;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t351;

    // 0x14014ffb1: or rax, r9
    rax = v12697;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t352;

    // 0x14014ffc9: neg rcx
    rcx = t353;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t354;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t355;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t356;

    // 0x14014fff8: imul rdx, rbx
    rdx = t357;

    // 0x140150003: sub r9, rdx
    r9 = t358;

    // 0x140150006: mov rdx, rax
    rdx = v12865;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t359;
    *(uint8_t*)0x7fff001fee4e = t360;
    *(uint8_t*)0x7fff001fee4d = t361;
    *(uint8_t*)0x7fff001fee4c = t362;
    *(uint8_t*)0x7fff001fee4b = t363;
    *(uint8_t*)0x7fff001fee4a = t364;
    *(uint8_t*)0x7fff001fee49 = t365;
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
    *(uint8_t*)0x7fff001fee77 = t366;
    *(uint8_t*)0x7fff001fee76 = t367;
    *(uint8_t*)0x7fff001fee75 = t368;
    *(uint8_t*)0x7fff001fee74 = t369;
    *(uint8_t*)0x7fff001fee73 = t370;
    *(uint8_t*)0x7fff001fee72 = t371;
    *(uint8_t*)0x7fff001fee71 = t372;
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
    *(uint8_t*)0x7fff001fee97 = t373;
    *(uint8_t*)0x7fff001fee96 = t374;
    *(uint8_t*)0x7fff001fee95 = t375;
    *(uint8_t*)0x7fff001fee94 = t376;
    *(uint8_t*)0x7fff001fee93 = t377;
    *(uint8_t*)0x7fff001fee92 = t378;
    *(uint8_t*)0x7fff001fee91 = t379;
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
    *(uint8_t*)0x7fff001feecf = t380;
    *(uint8_t*)0x7fff001feece = t381;
    *(uint8_t*)0x7fff001feecd = t382;
    *(uint8_t*)0x7fff001feecc = t383;
    *(uint8_t*)0x7fff001feecb = t384;
    *(uint8_t*)0x7fff001feeca = t385;
    *(uint8_t*)0x7fff001feec9 = t386;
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
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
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
    *(uint8_t*)0x7fff001fef2f = t394;
    *(uint8_t*)0x7fff001fef2e = t395;
    *(uint8_t*)0x7fff001fef2d = t396;
    *(uint8_t*)0x7fff001fef2c = t397;
    *(uint8_t*)0x7fff001fef2b = t398;
    *(uint8_t*)0x7fff001fef2a = t399;
    *(uint8_t*)0x7fff001fef29 = t400;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t401;
    *(uint8_t*)0x7fff001fef3e = t402;
    *(uint8_t*)0x7fff001fef3d = t403;
    *(uint8_t*)0x7fff001fef3c = t404;
    *(uint8_t*)0x7fff001fef3b = t405;
    *(uint8_t*)0x7fff001fef3a = t406;
    *(uint8_t*)0x7fff001fef39 = t407;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t408;
    *(uint8_t*)0x7fff001fef46 = t409;
    *(uint8_t*)0x7fff001fef45 = t410;
    *(uint8_t*)0x7fff001fef44 = t411;
    *(uint8_t*)0x7fff001fef43 = t412;
    *(uint8_t*)0x7fff001fef42 = t413;
    *(uint8_t*)0x7fff001fef41 = t414;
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
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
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
    *(uint8_t*)0x7fff001fef97 = t422;
    *(uint8_t*)0x7fff001fef96 = t423;
    *(uint8_t*)0x7fff001fef95 = t424;
    *(uint8_t*)0x7fff001fef94 = t425;
    *(uint8_t*)0x7fff001fef93 = t426;
    *(uint8_t*)0x7fff001fef92 = t427;
    *(uint8_t*)0x7fff001fef91 = t428;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t429;
    *(uint8_t*)0x7fff001fef9e = t430;
    *(uint8_t*)0x7fff001fef9d = t431;
    *(uint8_t*)0x7fff001fef9c = t432;
    *(uint8_t*)0x7fff001fef9b = t433;
    *(uint8_t*)0x7fff001fef9a = t434;
    *(uint8_t*)0x7fff001fef99 = t435;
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
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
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

    // 0x1403ddfeb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b99577: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b99585: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141b9959a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141972136: push rbp
    *(uint8_t*)0x7fff001fee37 = t415;
    *(uint8_t*)0x7fff001fee36 = t416;
    *(uint8_t*)0x7fff001fee35 = t417;
    *(uint8_t*)0x7fff001fee34 = t418;
    *(uint8_t*)0x7fff001fee33 = t419;
    *(uint8_t*)0x7fff001fee32 = t420;
    *(uint8_t*)0x7fff001fee31 = t421;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141972149: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x14197215f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xead968ba1c90dbd3;

    // 0x141972172: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xead968ba1c90dbd4;

    // 0x141972178: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x14197217c: mov edi, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t443;

    // 0x141972191: shr edi, 0x1f
    *(bytes<0>*)<sym> = t444;

    // 0x141972194: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t445;
    *(uint8_t*)0x7fff001fee06 = t446;
    *(uint8_t*)0x7fff001fee05 = t447;
    *(uint8_t*)0x7fff001fee04 = t448;
    *(uint8_t*)0x7fff001fee03 = t449;
    *(uint8_t*)0x7fff001fee02 = t450;
    *(uint8_t*)0x7fff001fee01 = t451;
    *(uint64_t*)0x7fff001fee00 = v2877;

    // 0x1419721a2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2897;

    // 0x1419721c4: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x141972268: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v3052;

    // 0x1419722c2: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3097;

    // 0x1419722de: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7f83866aed09e12f;

    // 0x1419722e5: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3289;

    // 0x1419722fe: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3320;

    // 0x141972317: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3349;

    // 0x141972324: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v3376;

    // 0x14197232f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t452;
    *(uint8_t*)0x7fff001fed1e = t453;
    *(uint8_t*)0x7fff001fed1d = t454;
    *(uint8_t*)0x7fff001fed1c = t455;
    *(uint8_t*)0x7fff001fed1b = t456;
    *(uint8_t*)0x7fff001fed1a = t457;
    *(uint8_t*)0x7fff001fed19 = t458;
    *(uint64_t*)0x7fff001fed18 = v3389;

    // 0x14197233a: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t459;
    *(uint8_t*)0x7fff001fedc6 = t460;
    *(uint8_t*)0x7fff001fedc5 = t461;
    *(uint8_t*)0x7fff001fedc4 = t462;
    *(uint8_t*)0x7fff001fedc3 = t463;
    *(uint8_t*)0x7fff001fedc2 = t464;
    *(uint8_t*)0x7fff001fedc1 = t465;
    *(uint64_t*)0x7fff001fedc0 = v3402;

    // 0x141972342: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t466;
    *(uint8_t*)0x7fff001fed9e = t467;
    *(uint8_t*)0x7fff001fed9d = t468;
    *(uint8_t*)0x7fff001fed9c = t469;
    *(uint8_t*)0x7fff001fed9b = t470;
    *(uint8_t*)0x7fff001fed9a = t471;
    *(uint8_t*)0x7fff001fed99 = t472;
    *(uint64_t*)0x7fff001fed98 = v3415;

    // 0x141972350: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t473;
    *(uint8_t*)0x7fff001fed0e = t474;
    *(uint8_t*)0x7fff001fed0d = t475;
    *(uint8_t*)0x7fff001fed0c = t476;
    *(uint8_t*)0x7fff001fed0b = t477;
    *(uint8_t*)0x7fff001fed0a = t478;
    *(uint8_t*)0x7fff001fed09 = t479;
    *(uint64_t*)0x7fff001fed08 = v3428;

    // 0x14197235e: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3441;

    // 0x141972369: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t480;
    *(uint8_t*)0x7fff001fece6 = t481;
    *(uint8_t*)0x7fff001fece5 = t482;
    *(uint8_t*)0x7fff001fece4 = t483;
    *(uint8_t*)0x7fff001fece3 = t484;
    *(uint8_t*)0x7fff001fece2 = t485;
    *(uint8_t*)0x7fff001fece1 = t486;
    *(uint64_t*)0x7fff001fece0 = v3454;

    // 0x14197237e: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t487;
    *(uint8_t*)0x7fff001fecd6 = t488;
    *(uint8_t*)0x7fff001fecd5 = t489;
    *(uint8_t*)0x7fff001fecd4 = t490;
    *(uint8_t*)0x7fff001fecd3 = t491;
    *(uint8_t*)0x7fff001fecd2 = t492;
    *(uint8_t*)0x7fff001fecd1 = t493;
    *(uint64_t*)0x7fff001fecd0 = v3469;

    // 0x141972393: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t494;
    *(uint8_t*)0x7fff001fed16 = t495;
    *(uint8_t*)0x7fff001fed15 = t496;
    *(uint8_t*)0x7fff001fed14 = t497;
    *(uint8_t*)0x7fff001fed13 = t498;
    *(uint8_t*)0x7fff001fed12 = t499;
    *(uint8_t*)0x7fff001fed11 = t500;
    *(uint64_t*)0x7fff001fed10 = v3484;

    // 0x1419723a1: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t501;
    *(uint8_t*)0x7fff001fedb6 = t502;
    *(uint8_t*)0x7fff001fedb5 = t503;
    *(uint8_t*)0x7fff001fedb4 = t504;
    *(uint8_t*)0x7fff001fedb3 = t505;
    *(uint8_t*)0x7fff001fedb2 = t506;
    *(uint8_t*)0x7fff001fedb1 = t507;
    *(uint64_t*)0x7fff001fedb0 = v3497;

    // 0x1419723ac: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t508;
    *(uint8_t*)0x7fff001fecce = t509;
    *(uint8_t*)0x7fff001feccd = t510;
    *(uint8_t*)0x7fff001feccc = t511;
    *(uint8_t*)0x7fff001feccb = t512;
    *(uint8_t*)0x7fff001fecca = t513;
    *(uint8_t*)0x7fff001fecc9 = t514;
    *(uint64_t*)0x7fff001fecc8 = v3510;

    // 0x1419723b3: mov qword ptr [rbp - 0x130], r13
    *(uint64_t*)0x7fff001fed00 = v3187;

    // 0x1419723c8: mov qword ptr [rax + r10], rdx
    *(uint64_t*)0x7fff001fed68 = v2996;

    // 0x1419723d1: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3551;

    // 0x1419723d8: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t515;
    *(uint8_t*)0x7fff001fed8e = t516;
    *(uint8_t*)0x7fff001fed8d = t517;
    *(uint8_t*)0x7fff001fed8c = t518;
    *(uint8_t*)0x7fff001fed8b = t519;
    *(uint8_t*)0x7fff001fed8a = t520;
    *(uint8_t*)0x7fff001fed89 = t521;
    *(uint64_t*)0x7fff001fed88 = v3482;

    // 0x1419723e3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3582;

    // 0x141972409: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3612;

    // 0x141972413: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t522;
    *(uint8_t*)0x7fff001fecde = t523;
    *(uint8_t*)0x7fff001fecdd = t524;
    *(uint8_t*)0x7fff001fecdc = t525;
    *(uint8_t*)0x7fff001fecdb = t526;
    *(uint8_t*)0x7fff001fecda = t527;
    *(uint8_t*)0x7fff001fecd9 = t528;
    *(uint64_t*)0x7fff001fecd8 = v3627;

    // 0x14197241d: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t529;
    *(uint8_t*)0x7fff001fecf6 = t530;
    *(uint8_t*)0x7fff001fecf5 = t531;
    *(uint8_t*)0x7fff001fecf4 = t532;
    *(uint8_t*)0x7fff001fecf3 = t533;
    *(uint8_t*)0x7fff001fecf2 = t534;
    *(uint8_t*)0x7fff001fecf1 = t535;
    *(uint64_t*)0x7fff001fecf0 = v3646;

    // 0x141972433: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x334d95d1a60dbb9f;

    // 0x141972439: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3684;

    // 0x14197244c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x334d95d1a60dbba0;

    // 0x141972455: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3714;

    // 0x141972517: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3467;

    // 0x14197252b: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3843;

    // 0x141972539: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141972541: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141972572: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141972579: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14197258a: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141972631: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4189;

    // 0x1419726a8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141972732: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4616;

    // 0x141972762: mov qword ptr [r11 + rbx], rsi
    *(uint8_t*)0x7 = t536;
    *(uint8_t*)0x6 = t537;
    *(uint8_t*)0x5 = t538;
    *(uint8_t*)0x4 = t539;
    *(uint8_t*)0x3 = t540;
    *(uint8_t*)0x2 = t541;
    *(uint8_t*)0x1 = t542;
    *(uint64_t*)0x0 = v4674;

    // 0x1419727f4: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4838;

    // 0x141972868: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v4971;

    // 0x1419728f1: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5122;

    // 0x14197292f: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5194;

    // 0x141972937: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v5212;

    // 0x14197295c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4cab2e235f261b8a;

    // 0x141972962: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5064;

    // 0x141972a18: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v5462;

    // 0x141972a72: cmp r14, rcx
    *(bytes<0>*)<sym> = t543;

    // 0x141972a7f: movzx ecx, dil
    *(bytes<0>*)<sym> = t544;
    *(bytes<0>*)<sym> = t545;

    // 0x141972a83: and r10d, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x141972a89: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t547;
    *(uint8_t*)0x7fff001fee2e = t548;
    *(uint8_t*)0x7fff001fee2d = t549;
    *(uint8_t*)0x7fff001fee2c = t550;
    *(uint8_t*)0x7fff001fee2b = t551;
    *(uint8_t*)0x7fff001fee2a = t552;
    *(uint8_t*)0x7fff001fee29 = t553;
    *(uint64_t*)0x7fff001fee28 = v5587;

    // 0x141972b79: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t554;
    *(uint8_t*)0x7fff001fed56 = t555;
    *(uint8_t*)0x7fff001fed55 = t556;
    *(uint8_t*)0x7fff001fed54 = t557;
    *(uint8_t*)0x7fff001fed53 = t558;
    *(uint8_t*)0x7fff001fed52 = t559;
    *(uint8_t*)0x7fff001fed51 = t560;
    *(uint64_t*)0x7fff001fed50 = v5876;

    // 0x141972bc2: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5972;

    // 0x141972bdb: and ecx, edx
    *(bytes<0>*)<sym> = t561;

    // 0x141972be0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t562;
    *(uint8_t*)0x7fff001fee16 = t563;
    *(uint8_t*)0x7fff001fee15 = t564;
    *(uint8_t*)0x7fff001fee14 = t565;
    *(uint8_t*)0x7fff001fee13 = t566;
    *(uint8_t*)0x7fff001fee12 = t567;
    *(uint8_t*)0x7fff001fee11 = t568;
    *(uint64_t*)0x7fff001fee10 = v6007;

    // 0x141972c0d: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6067;

    // 0x141972c1b: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v6096;

    // 0x141972d13: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6378;

    // 0x141972d59: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x14da237b460b6b54;

    // 0x141972da8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t569;
    *(uint8_t*)0x7fff001fee06 = t570;
    *(uint8_t*)0x7fff001fee05 = t571;
    *(uint8_t*)0x7fff001fee04 = t572;
    *(uint8_t*)0x7fff001fee03 = t573;
    *(uint8_t*)0x7fff001fee02 = t574;
    *(uint8_t*)0x7fff001fee01 = t575;
    *(uint64_t*)0x7fff001fee00 = v6576;

    // 0x141972de8: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t576;
    *(uint8_t*)0x7fff001fee2e = t577;
    *(uint8_t*)0x7fff001fee2d = t578;
    *(uint8_t*)0x7fff001fee2c = t579;
    *(uint8_t*)0x7fff001fee2b = t580;
    *(uint8_t*)0x7fff001fee2a = t581;
    *(uint8_t*)0x7fff001fee29 = t582;
    *(uint64_t*)0x7fff001fee28 = v6615;

    // 0x141972e78: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t583;
    *(uint8_t*)0x7fff001fedce = t584;
    *(uint8_t*)0x7fff001fedcd = t585;
    *(uint8_t*)0x7fff001fedcc = t586;
    *(uint8_t*)0x7fff001fedcb = t587;
    *(uint8_t*)0x7fff001fedca = t588;
    *(uint8_t*)0x7fff001fedc9 = t589;
    *(uint64_t*)0x7fff001fedc8 = v6830;

    // 0x141972e9d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v6881;

    // 0x141972ea4: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v6502;

    // 0x141972eb2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t590;
    *(uint8_t*)0x7fff001fedc6 = t591;
    *(uint8_t*)0x7fff001fedc5 = t592;
    *(uint8_t*)0x7fff001fedc4 = t593;
    *(uint8_t*)0x7fff001fedc3 = t594;
    *(uint8_t*)0x7fff001fedc2 = t595;
    *(uint8_t*)0x7fff001fedc1 = t596;
    *(uint64_t*)0x7fff001fedc0 = v6918;

    // 0x141972ee4: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t597;
    *(uint8_t*)0x7fff001fede6 = t598;
    *(uint8_t*)0x7fff001fede5 = t599;
    *(uint8_t*)0x7fff001fede4 = t600;
    *(uint8_t*)0x7fff001fede3 = t601;
    *(uint8_t*)0x7fff001fede2 = t602;
    *(uint8_t*)0x7fff001fede1 = t603;
    *(uint64_t*)0x7fff001fede0 = v6993;

    // 0x141972f11: or eax, r12d
    *(bytes<0>*)<sym> = t604;

    // 0x141972f14: lea r8d, [rbx + r12]
    *(bytes<0>*)<sym> = t604;

    // 0x141972f27: and edx, r13d
    *(bytes<0>*)<sym> = t605;

    // 0x141972f3e: lea esi, [r14 + rax]
    *(bytes<0>*)<sym> = t606;

    // 0x141972f42: or r14d, eax
    *(bytes<0>*)<sym> = t606;

    // 0x141972f47: cmp ebx, edx
    *(bytes<0>*)<sym> = t607;

    // 0x141972f4f: cmp r8d, edx
    *(bytes<0>*)<sym> = t607;

    // 0x141972f6a: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v7152;

    // 0x141972f6e: add esi, edi
    *(bytes<0>*)<sym> = t608;

    // 0x141972f72: and edx, r13d
    *(bytes<0>*)<sym> = t609;

    // 0x141972f75: sub esi, r14d
    *(bytes<0>*)<sym> = t610;

    // 0x141972f78: sub esi, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x141972f7a: and r13d, esi
    *(bytes<0>*)<sym> = t612;

    // 0x141972f9c: or r9d, esi
    *(bytes<0>*)<sym> = t613;

    // 0x141972fa1: cmp r10d, edx
    *(bytes<0>*)<sym> = t614;

    // 0x141972fa7: add eax, edi
    *(bytes<0>*)<sym> = t615;

    // 0x141972fac: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t616;

    // 0x141972fb5: and r10d, edi
    *(bytes<0>*)<sym> = t617;

    // 0x141972fb8: or r10d, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x141972fbd: cmp r13d, edx
    *(bytes<0>*)<sym> = t619;

    // 0x141972fcb: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t620;
    *(uint8_t*)0x7fff001fee46 = t621;
    *(uint8_t*)0x7fff001fee45 = t622;
    *(uint8_t*)0x7fff001fee44 = t623;
    *(uint8_t*)0x7fff001fee43 = t624;
    *(uint8_t*)0x7fff001fee42 = t625;
    *(uint8_t*)0x7fff001fee41 = t626;
    *(uint64_t*)0x7fff001fee40 = v7331;

    // 0x141972fd2: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t627;
    *(uint8_t*)0x7fff001fee4e = t628;
    *(uint8_t*)0x7fff001fee4d = t629;
    *(uint8_t*)0x7fff001fee4c = t630;
    *(uint8_t*)0x7fff001fee4b = t631;
    *(uint8_t*)0x7fff001fee4a = t632;
    *(uint8_t*)0x7fff001fee49 = t633;
    *(uint64_t*)0x7fff001fee48 = v7344;

    // 0x141972fda: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t634;
    *(uint8_t*)0x7fff001fee76 = t635;
    *(uint8_t*)0x7fff001fee75 = t636;
    *(uint8_t*)0x7fff001fee74 = t637;
    *(uint8_t*)0x7fff001fee73 = t638;
    *(uint8_t*)0x7fff001fee72 = t639;
    *(uint8_t*)0x7fff001fee71 = t640;
    *(uint64_t*)0x7fff001fee70 = v7357;

    // 0x141972fde: mov qword ptr [rcx + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t641;
    *(uint8_t*)0x7fff001fee96 = t642;
    *(uint8_t*)0x7fff001fee95 = t643;
    *(uint8_t*)0x7fff001fee94 = t644;
    *(uint8_t*)0x7fff001fee93 = t645;
    *(uint8_t*)0x7fff001fee92 = t646;
    *(uint8_t*)0x7fff001fee91 = t647;
    *(uint64_t*)0x7fff001fee90 = v6955;

    // 0x141972fe5: mov qword ptr [rcx + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t648;
    *(uint8_t*)0x7fff001feece = t649;
    *(uint8_t*)0x7fff001feecd = t650;
    *(uint8_t*)0x7fff001feecc = t651;
    *(uint8_t*)0x7fff001feecb = t652;
    *(uint8_t*)0x7fff001feeca = t653;
    *(uint8_t*)0x7fff001feec9 = t654;
    *(uint64_t*)0x7fff001feec8 = v7027;

    // 0x141972fef: add r14d, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x141972ff2: neg r14d
    *(bytes<0>*)<sym> = t656;

    // 0x141972ff7: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = t657;

    // 0x141973001: and ecx, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x141973003: or ecx, eax
    *(bytes<0>*)<sym> = t659;

    // 0x141973005: add ecx, r9d
    *(bytes<0>*)<sym> = t660;

    // 0x14197300b: add eax, esi
    *(bytes<0>*)<sym> = t613;

    // 0x14197300d: add eax, r10d
    *(bytes<0>*)<sym> = t661;

    // 0x141973010: sub eax, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x14197303e: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t663;
    *(uint8_t*)0x7fff001fef2e = t664;
    *(uint8_t*)0x7fff001fef2d = t665;
    *(uint8_t*)0x7fff001fef2c = t666;
    *(uint8_t*)0x7fff001fef2b = t667;
    *(uint8_t*)0x7fff001fef2a = t668;
    *(uint8_t*)0x7fff001fef29 = t669;
    *(uint64_t*)0x7fff001fef28 = v7525;

    // 0x14197305d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t670;
    *(uint8_t*)0x7fff001fef36 = t671;
    *(uint8_t*)0x7fff001fef35 = t672;
    *(uint8_t*)0x7fff001fef34 = t673;
    *(uint8_t*)0x7fff001fef33 = t674;
    *(uint8_t*)0x7fff001fef32 = t675;
    *(uint8_t*)0x7fff001fef31 = t676;
    *(uint64_t*)0x7fff001fef30 = v7560;

    // 0x14197308b: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t677;
    *(uint8_t*)0x7fff001fef3e = t678;
    *(uint8_t*)0x7fff001fef3d = t679;
    *(uint8_t*)0x7fff001fef3c = t680;
    *(uint8_t*)0x7fff001fef3b = t681;
    *(uint8_t*)0x7fff001fef3a = t682;
    *(uint8_t*)0x7fff001fef39 = t683;
    *(uint64_t*)0x7fff001fef38 = v7597;

    // 0x141973137: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t684;
    *(uint8_t*)0x7fff001fef46 = t685;
    *(uint8_t*)0x7fff001fef45 = t686;
    *(uint8_t*)0x7fff001fef44 = t687;
    *(uint8_t*)0x7fff001fef43 = t688;
    *(uint8_t*)0x7fff001fef42 = t689;
    *(uint8_t*)0x7fff001fef41 = t690;
    *(uint64_t*)0x7fff001fef40 = v7766;

    // 0x14197315e: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t691;
    *(uint8_t*)0x7fff001fef9e = t692;
    *(uint8_t*)0x7fff001fef9d = t693;
    *(uint8_t*)0x7fff001fef9c = t694;
    *(uint8_t*)0x7fff001fef9b = t695;
    *(uint8_t*)0x7fff001fef9a = t696;
    *(uint8_t*)0x7fff001fef99 = t697;
    *(uint64_t*)0x7fff001fef98 = v7801;

    // 0x141973171: cmp qword ptr [rbp - 0xe0], 0
    *(bytes<0>*)<sym> = v5876;

    // 0x141973183: and esi, eax
    *(bytes<0>*)<sym> = t698;

    // 0x1419731c0: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t699;
    *(uint8_t*)0x7fff001fefb6 = t700;
    *(uint8_t*)0x7fff001fefb5 = t701;
    *(uint8_t*)0x7fff001fefb4 = t702;
    *(uint8_t*)0x7fff001fefb3 = t703;
    *(uint8_t*)0x7fff001fefb2 = t704;
    *(uint8_t*)0x7fff001fefb1 = t705;
    *(uint64_t*)0x7fff001fefb0 = v7935;

    // 0x141973220: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8034;

    // 0x140a35989: push rbp
    *(uint8_t*)0x7fff001fee37 = t706;
    *(uint8_t*)0x7fff001fee36 = t707;
    *(uint8_t*)0x7fff001fee35 = t708;
    *(uint8_t*)0x7fff001fee34 = t709;
    *(uint8_t*)0x7fff001fee33 = t710;
    *(uint8_t*)0x7fff001fee32 = t711;
    *(uint8_t*)0x7fff001fee31 = t712;
    *(uint64_t*)0x7fff001fee30 = v8233;

    // 0x140a35998: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t713;
    *(uint8_t*)0x7fff001fed9e = t714;
    *(uint8_t*)0x7fff001fed9d = t715;
    *(uint8_t*)0x7fff001fed9c = t716;
    *(uint8_t*)0x7fff001fed9b = t717;
    *(uint8_t*)0x7fff001fed9a = t718;
    *(uint8_t*)0x7fff001fed99 = t719;
    *(uint64_t*)0x7fff001fed98 = v8260;

    // 0x140a359a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t720;
    *(uint8_t*)0x7fff001fee1e = t721;
    *(uint8_t*)0x7fff001fee1d = t722;
    *(uint8_t*)0x7fff001fee1c = t723;
    *(uint8_t*)0x7fff001fee1b = t724;
    *(uint8_t*)0x7fff001fee1a = t725;
    *(uint8_t*)0x7fff001fee19 = t726;
    *(uint64_t*)0x7fff001fee18 = v8273;

    // 0x140a359ad: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t727;
    *(uint8_t*)0x7fff001fee06 = t728;
    *(uint8_t*)0x7fff001fee05 = t729;
    *(uint8_t*)0x7fff001fee04 = t730;
    *(uint8_t*)0x7fff001fee03 = t731;
    *(uint8_t*)0x7fff001fee02 = t732;
    *(uint8_t*)0x7fff001fee01 = t733;
    *(uint64_t*)0x7fff001fee00 = v8286;

    // 0x140a359dd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfdd3da118a60499d;

    // 0x140a359e0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140a359f0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfdd3da118a60499e;

    // 0x140a35a18: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t734;
    *(uint8_t*)0x7fff001fedae = t735;
    *(uint8_t*)0x7fff001fedad = t736;
    *(uint8_t*)0x7fff001fedac = t737;
    *(uint8_t*)0x7fff001fedab = t738;
    *(uint8_t*)0x7fff001fedaa = t739;
    *(uint8_t*)0x7fff001feda9 = t740;
    *(uint64_t*)0x7fff001feda8 = v8377;

    // 0x140a35a26: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v8223;

    // 0x140a35a35: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t741;
    *(uint8_t*)0x7fff001fee0e = t742;
    *(uint8_t*)0x7fff001fee0d = t743;
    *(uint8_t*)0x7fff001fee0c = t744;
    *(uint8_t*)0x7fff001fee0b = t745;
    *(uint8_t*)0x7fff001fee0a = t746;
    *(uint8_t*)0x7fff001fee09 = t747;
    *(uint64_t*)0x7fff001fee08 = v8413;

    // 0x140a35a49: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t748;
    *(uint8_t*)0x7fff001fed36 = t749;
    *(uint8_t*)0x7fff001fed35 = t750;
    *(uint8_t*)0x7fff001fed34 = t751;
    *(uint8_t*)0x7fff001fed33 = t752;
    *(uint8_t*)0x7fff001fed32 = t753;
    *(uint8_t*)0x7fff001fed31 = t754;
    *(uint64_t*)0x7fff001fed30 = v8428;

    // 0x140a35a58: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t755;
    *(uint8_t*)0x7fff001fede6 = t756;
    *(uint8_t*)0x7fff001fede5 = t757;
    *(uint8_t*)0x7fff001fede4 = t758;
    *(uint8_t*)0x7fff001fede3 = t759;
    *(uint8_t*)0x7fff001fede2 = t760;
    *(uint8_t*)0x7fff001fede1 = t761;
    *(uint64_t*)0x7fff001fede0 = v8441;

    // 0x140a35a64: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t762;
    *(uint8_t*)0x7fff001fed26 = t763;
    *(uint8_t*)0x7fff001fed25 = t764;
    *(uint8_t*)0x7fff001fed24 = t765;
    *(uint8_t*)0x7fff001fed23 = t766;
    *(uint8_t*)0x7fff001fed22 = t767;
    *(uint8_t*)0x7fff001fed21 = t768;
    *(uint64_t*)0x7fff001fed20 = v8454;

    // 0x140a35a73: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t769;
    *(uint8_t*)0x7fff001fedf6 = t770;
    *(uint8_t*)0x7fff001fedf5 = t771;
    *(uint8_t*)0x7fff001fedf4 = t772;
    *(uint8_t*)0x7fff001fedf3 = t773;
    *(uint8_t*)0x7fff001fedf2 = t774;
    *(uint8_t*)0x7fff001fedf1 = t775;
    *(uint64_t*)0x7fff001fedf0 = v8467;

    // 0x140a35a7f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t776;
    *(uint8_t*)0x7fff001fed1e = t777;
    *(uint8_t*)0x7fff001fed1d = t778;
    *(uint8_t*)0x7fff001fed1c = t779;
    *(uint8_t*)0x7fff001fed1b = t780;
    *(uint8_t*)0x7fff001fed1a = t781;
    *(uint8_t*)0x7fff001fed19 = t782;
    *(uint64_t*)0x7fff001fed18 = v8480;

    // 0x140a35a8e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t783;
    *(uint8_t*)0x7fff001fed3e = t784;
    *(uint8_t*)0x7fff001fed3d = t785;
    *(uint8_t*)0x7fff001fed3c = t786;
    *(uint8_t*)0x7fff001fed3b = t787;
    *(uint8_t*)0x7fff001fed3a = t788;
    *(uint8_t*)0x7fff001fed39 = t789;
    *(uint64_t*)0x7fff001fed38 = v8493;

    // 0x140a35a9d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t790;
    *(uint8_t*)0x7fff001feda6 = t791;
    *(uint8_t*)0x7fff001feda5 = t792;
    *(uint8_t*)0x7fff001feda4 = t793;
    *(uint8_t*)0x7fff001feda3 = t794;
    *(uint8_t*)0x7fff001feda2 = t795;
    *(uint8_t*)0x7fff001feda1 = t796;
    *(uint64_t*)0x7fff001feda0 = v8506;

    // 0x140a35aac: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t797;
    *(uint8_t*)0x7fff001fed0e = t798;
    *(uint8_t*)0x7fff001fed0d = t799;
    *(uint8_t*)0x7fff001fed0c = t800;
    *(uint8_t*)0x7fff001fed0b = t801;
    *(uint8_t*)0x7fff001fed0a = t802;
    *(uint8_t*)0x7fff001fed09 = t803;
    *(uint64_t*)0x7fff001fed08 = v8519;

    // 0x140a35ac1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8534;

    // 0x140a35b19: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v8426;

    // 0x140a35b2f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x73e6205f67550758;

    // 0x140a35b4b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v8301;

    // 0x140a35ba3: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa9f755c019924a80;

    // 0x140a35bcd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8798;

    // 0x140a35bfb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8771;

    // 0x140a35c02: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x1f;
    *(uint8_t*)0x7fff001fed4e = 0x2d;
    *(uint8_t*)0x7fff001fed4d = 0x2;
    *(uint8_t*)0x7fff001fed4c = 0x8e;
    *(uint8_t*)0x7fff001fed4b = 0x8;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0x3;
    *(uint64_t*)0x7fff001fed48 = v8916;

    // 0x140a35c98: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v9081;

    // 0x140a35d79: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x35;
    *(uint8_t*)0x7fff001fed2e = 0x7f;
    *(uint8_t*)0x7fff001fed2d = 0x63;
    *(uint8_t*)0x7fff001fed2c = 0x7f;
    *(uint8_t*)0x7fff001fed2b = 0x28;
    *(uint8_t*)0x7fff001fed2a = 0x13;
    *(uint8_t*)0x7fff001fed29 = 0xc7;
    *(uint64_t*)0x7fff001fed28 = v9340;

    // 0x140a35dd2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe4de30b78fc6053;

    // 0x140a35de3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9461;

    // 0x140a35df5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9476;

    // 0x140a35e2d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9533;

    // 0x140a35e77: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x86;
    *(uint8_t*)0x7fff001fed76 = 0x41;
    *(uint8_t*)0x7fff001fed75 = 0x2f;
    *(uint8_t*)0x7fff001fed74 = 0x29;
    *(uint8_t*)0x7fff001fed73 = 0xd;
    *(uint8_t*)0x7fff001fed72 = 0xe4;
    *(uint8_t*)0x7fff001fed71 = 0x6c;
    *(uint64_t*)0x7fff001fed70 = v9624;

    // 0x140a35ee2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x43;
    *(uint8_t*)0x7fff001fed6e = 0xe9;
    *(uint8_t*)0x7fff001fed6d = 0x8c;
    *(uint8_t*)0x7fff001fed6c = 0x2a;
    *(uint8_t*)0x7fff001fed6b = 0xfb;
    *(uint8_t*)0x7fff001fed6a = 0x11;
    *(uint8_t*)0x7fff001fed69 = 0x45;
    *(uint64_t*)0x7fff001fed68 = v9744;

    // 0x140a35f03: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xaf;
    *(uint8_t*)0x7fff001fed7e = 0xf2;
    *(uint8_t*)0x7fff001fed7d = 0x59;
    *(uint8_t*)0x7fff001fed7c = 0x5;
    *(uint8_t*)0x7fff001fed7b = 0x30;
    *(uint8_t*)0x7fff001fed7a = 0x5c;
    *(uint8_t*)0x7fff001fed79 = 0x92;
    *(uint64_t*)0x7fff001fed78 = v9784;

    // 0x140a35f13: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9810;

    // 0x140a35f69: mov qword ptr [r11 + r9], rcx
    *(uint8_t*)0x7fff001fed07 = t804;
    *(uint8_t*)0x7fff001fed06 = t805;
    *(uint8_t*)0x7fff001fed05 = t806;
    *(uint8_t*)0x7fff001fed04 = t807;
    *(uint8_t*)0x7fff001fed03 = t808;
    *(uint8_t*)0x7fff001fed02 = t809;
    *(uint8_t*)0x7fff001fed01 = t810;
    *(uint64_t*)0x7fff001fed00 = v9907;

    // 0x140a35f6f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9922;

    // 0x140a3605f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10208;

    // 0x140a360ab: cmp r8, rcx
    *(bytes<0>*)<sym> = t811;

    // 0x140a360e3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10362;

    // 0x140a360f1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t812;
    *(uint8_t*)0x7fff001fed66 = t813;
    *(uint8_t*)0x7fff001fed65 = t814;
    *(uint8_t*)0x7fff001fed64 = t815;
    *(uint8_t*)0x7fff001fed63 = t816;
    *(uint8_t*)0x7fff001fed62 = t817;
    *(uint8_t*)0x7fff001fed61 = t818;
    *(uint64_t*)0x7fff001fed60 = v10393;

    // 0x140a361d8: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10659;

    // 0x140a36228: cmp r14, rcx
    *(bytes<0>*)<sym> = t819;

    // 0x140a36298: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10811;

    // 0x140a3629f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t820;
    *(uint8_t*)0x7fff001fed86 = t821;
    *(uint8_t*)0x7fff001fed85 = t822;
    *(uint8_t*)0x7fff001fed84 = t823;
    *(uint8_t*)0x7fff001fed83 = t824;
    *(uint8_t*)0x7fff001fed82 = t825;
    *(uint8_t*)0x7fff001fed81 = t826;
    *(uint64_t*)0x7fff001fed80 = v10921;

    // 0x140a362e1: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10980;

    // 0x140a36315: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x2e;
    *(uint8_t*)0x7fff001fed8e = 0x4;
    *(uint8_t*)0x7fff001fed8d = 0x46;
    *(uint8_t*)0x7fff001fed8c = 0x4d;
    *(uint8_t*)0x7fff001fed8b = 0x3;
    *(uint8_t*)0x7fff001fed8a = 0x10;
    *(uint8_t*)0x7fff001fed89 = 0x81;
    *(uint64_t*)0x7fff001fed88 = v10940;

    // 0x140a363bf: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t827;
    *(uint8_t*)0x7fff001fee06 = t828;
    *(uint8_t*)0x7fff001fee05 = t829;
    *(uint8_t*)0x7fff001fee04 = t830;
    *(uint8_t*)0x7fff001fee03 = t831;
    *(uint8_t*)0x7fff001fee02 = t832;
    *(uint8_t*)0x7fff001fee01 = t833;
    *(uint64_t*)0x7fff001fee00 = v11307;

    // 0x140a363df: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t834;
    *(uint8_t*)0x7fff001fee0e = t835;
    *(uint8_t*)0x7fff001fee0d = t836;
    *(uint8_t*)0x7fff001fee0c = t837;
    *(uint8_t*)0x7fff001fee0b = t838;
    *(uint8_t*)0x7fff001fee0a = t839;
    *(uint8_t*)0x7fff001fee09 = t840;
    *(uint64_t*)0x7fff001fee08 = v11340;

    // 0x140a3642d: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x140a3644b: mov qword ptr [rcx + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11479;

    // 0x140a3645d: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140a36468: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x140a3646f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140a36561: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11666;

    // 0x140a365a9: mov ecx, r13d
    *(bytes<0>*)<sym> = t841;

    // 0x140a365d6: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = t842;
    *(uint8_t*)0x7fff001fee46 = t843;
    *(uint8_t*)0x7fff001fee45 = t844;
    *(uint8_t*)0x7fff001fee44 = t845;
    *(uint8_t*)0x7fff001fee43 = t846;
    *(uint8_t*)0x7fff001fee42 = t847;
    *(uint8_t*)0x7fff001fee41 = t848;
    *(uint64_t*)0x7fff001fee40 = v11954;

    // 0x140a365da: mov qword ptr [r13 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11209;

    // 0x140a365e2: mov qword ptr [r13 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t849;
    *(uint8_t*)0x7fff001fee76 = t850;
    *(uint8_t*)0x7fff001fee75 = t851;
    *(uint8_t*)0x7fff001fee74 = t852;
    *(uint8_t*)0x7fff001fee73 = t853;
    *(uint8_t*)0x7fff001fee72 = t854;
    *(uint8_t*)0x7fff001fee71 = t855;
    *(uint64_t*)0x7fff001fee70 = v11980;

    // 0x140a365ea: mov qword ptr [r13 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t856;
    *(uint8_t*)0x7fff001feece = t857;
    *(uint8_t*)0x7fff001feecd = t858;
    *(uint8_t*)0x7fff001feecc = t859;
    *(uint8_t*)0x7fff001feecb = t860;
    *(uint8_t*)0x7fff001feeca = t861;
    *(uint8_t*)0x7fff001feec9 = t862;
    *(uint64_t*)0x7fff001feec8 = v11993;

    // 0x140a365f1: mov qword ptr [r13 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v11672;

    // 0x140a365f8: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v11811;

    // 0x140a365ff: mov qword ptr [r13 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t863;
    *(uint8_t*)0x7fff001fef3e = t864;
    *(uint8_t*)0x7fff001fef3d = t865;
    *(uint8_t*)0x7fff001fef3c = t866;
    *(uint8_t*)0x7fff001fef3b = t867;
    *(uint8_t*)0x7fff001fef3a = t868;
    *(uint8_t*)0x7fff001fef39 = t869;
    *(uint64_t*)0x7fff001fef38 = v11844;

    // 0x140a36606: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v11904;

    // 0x140a36625: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t870;
    *(uint8_t*)0x7fff001fef66 = t871;
    *(uint8_t*)0x7fff001fef65 = t872;
    *(uint8_t*)0x7fff001fef64 = t873;
    *(uint8_t*)0x7fff001fef63 = t874;
    *(uint8_t*)0x7fff001fef62 = t875;
    *(uint8_t*)0x7fff001fef61 = t876;
    *(uint64_t*)0x7fff001fef60 = v12086;

    // 0x140a3664f: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t877;
    *(uint8_t*)0x7fff001fef9e = t878;
    *(uint8_t*)0x7fff001fef9d = t879;
    *(uint8_t*)0x7fff001fef9c = t880;
    *(uint8_t*)0x7fff001fef9b = t881;
    *(uint8_t*)0x7fff001fef9a = t882;
    *(uint8_t*)0x7fff001fef99 = t883;
    *(uint64_t*)0x7fff001fef98 = v12119;

    // 0x140a3671c: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12365;

    // 0x140a3675f: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t884;
    *(uint8_t*)0x7fff001fefde = t885;
    *(uint8_t*)0x7fff001fefdd = t886;
    *(uint8_t*)0x7fff001fefdc = t887;
    *(uint8_t*)0x7fff001fefdb = t888;
    *(uint8_t*)0x7fff001fefda = t889;
    *(uint8_t*)0x7fff001fefd9 = t890;
    *(uint64_t*)0x7fff001fefd8 = v12430;

    // 0x140453e8b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x140453e90;

    // 0x140453e98: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x140453e9c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t891;
    *(uint8_t*)0x7fff001feff6 = t892;
    *(uint8_t*)0x7fff001feff5 = t893;
    *(uint8_t*)0x7fff001feff4 = t894;
    *(uint8_t*)0x7fff001feff3 = t895;
    *(uint8_t*)0x7fff001feff2 = t896;
    *(uint8_t*)0x7fff001feff1 = t897;
    *(uint64_t*)0x7fff001feff0 = v12679;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t898;
    *(uint8_t*)0x7fff001fefee = t899;
    *(uint8_t*)0x7fff001fefed = t900;
    *(uint8_t*)0x7fff001fefec = t901;
    *(uint8_t*)0x7fff001fefeb = t902;
    *(uint8_t*)0x7fff001fefea = t903;
    *(uint8_t*)0x7fff001fefe9 = t904;
    *(uint64_t*)0x7fff001fefe8 = v12687;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t905;
    *(uint8_t*)0x7fff001fefe6 = t906;
    *(uint8_t*)0x7fff001fefe5 = t907;
    *(uint8_t*)0x7fff001fefe4 = t908;
    *(uint8_t*)0x7fff001fefe3 = t909;
    *(uint8_t*)0x7fff001fefe2 = t910;
    *(uint8_t*)0x7fff001fefe1 = t911;
    *(uint64_t*)0x7fff001fefe0 = v12719;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t912;
    *(uint8_t*)0x7fff001fefde = t913;
    *(uint8_t*)0x7fff001fefdd = t914;
    *(uint8_t*)0x7fff001fefdc = t915;
    *(uint8_t*)0x7fff001fefdb = t916;
    *(uint8_t*)0x7fff001fefda = t917;
    *(uint8_t*)0x7fff001fefd9 = t918;
    *(uint64_t*)0x7fff001fefd8 = v12717;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;
```
