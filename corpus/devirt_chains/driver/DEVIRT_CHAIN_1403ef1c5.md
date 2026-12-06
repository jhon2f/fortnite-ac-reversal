# Devirtualized pseudocode — chain driver_1403ef1c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ef1c5` |
| seed | `0x5f873042d488f0f8` |
| insns_emulated | `3711` |
| expected_insns | `1075` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1045 |
| raw mem_writes | 6364 |
| stmts after lifting | 2419 |
| constant-only writes before fold | 1216 |
| constant-only writes after fold  | 1216 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 650 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259e6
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
  t121 = zext<?>(v6495)
  t122 = (v5996 + v3376)
  t123 = (v6505 + v6124)
  t124 = (v6513 + v6343)
  t125 = (v6360 - v6391)
  t126 = (v6521 + v6391)
  t127 = (v6545 + v6537)
  t128 = (v6555 + v6529)
  t129 = (v6557 + 0x6f51d)
  t130 = (v6565 * v6503)
  t131 = (v6547 + v6573)
  t132 = (v6614 | v5462)
  t133 = (v6625 * v6627)
  t134 = (v6607 | v6616)
  t135 = (v6633 * v6627)
  t136 = (v6659 * v6657)
  t137 = (v6661 + v6629)
  t138 = (v6653 * v6623)
  t139 = (v6677 * v6627)
  t140 = (v6627 * v6657)
  t141 = (v6673 + v6679)
  t142 = (v6689 * v6697)
  t143 = (v6665 + v6699)
  t144 = (v6739 - v6699)
  t145 = (v6757 + v6741)
  t146 = (v6703 + v6769)
  t147 = (v6749 + v6741)
  t148 = (v6781 - v6769)
  t149 = (v6741 - v6769)
  t150 = (v6773 + v6807)
  t151 = (v6797 - v6807)
  t152 = (v6819 * v6503)
  t153 = (v6827 + v6811)
  t154 = (v6861 - v6863)
  t155 = (v6913 * v6882)
  t156 = (v6915 + v6863)
  t157 = (v6944 * v6882)
  t158 = (v6966 | v6640)
  t159 = (v6900 | v6697)
  t160 = (v6980 | v6973)
  t161 = (v6987 | v6767)
  t162 = (v7012 * v6994)
  t163 = (v7018 + v7014)
  t164 = (v7020 * v3428)
  t165 = zext<?>(v7036)
  t166 = zext<?>(v7044)
  t167 = zext<?>(v7066)
  t168 = (v7097 >> 0x1a)
  t169 = zext<?>(v7106)
  t170 = zext<?>(v7109)
  t171 = concat(0x0, (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, (((~(v7143) & ~(v7147)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v7168)
  t174 = zext<?>(v7179)
  t175 = zext<?>(v7187)
  t176 = zext<?>(v7196)
  t177 = zext<?>(v7205)
  t178 = (v7197 << 0x1a)
  t179 = (v7236 >> 0x34)
  t180 = zext<?>(v7249)
  t181 = concat(0x0, (((~(v7266) & ~(v7270)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v7274)
  t183 = concat(0x0, ((v7295 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v7299)
  t185 = zext<?>(v7307)
  t186 = concat(0x0, (((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7397)
  t188 = zext<?>(v7406)
  t189 = concat(0x0, ((v7427 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v7431)
  t191 = zext<?>(v7439)
  t192 = zext<?>(v7447)
  t193 = zext<?>(v7458)
  t194 = zext<?>(v7467)
  t195 = zext<?>(v7476)
  t196 = (v7487 & v7220)
  t197 = (v7485 << 0x34)
  t198 = (v7489 | v7496)
  t199 = (v7510 - v7503)
  t200 = (v7512 * v7520)
  t201 = (v7522 + v7503)
  t202 = -(v7545)
  t203 = (v7549 * v7520)
  t204 = (v7557 + v7545)
  t205 = (v7580 * v7582)
  t206 = (v7588 + v7584)
  t207 = (v7590 * v3469)
  t208 = (v7615 * v7622)
  t209 = (v7644 * v7646)
  t210 = (v7630 * v7622)
  t211 = -(v7648)
  t212 = (v7658 + v7652)
  t213 = (v7678 | v7680)
  t214 = (v7682 | v7689)
  t215 = (v7691 * v7668)
  t216 = (v7704 + v3627)
  t217 = (v7636 + v7666)
  t218 = (v7711 - v7666)
  t219 = (v7719 + v7698)
  t220 = (v7727 - v7698)
  t221 = (v7751 + v7743)
  t222 = (v7753 * v7761)
  t223 = (v7763 + v7735)
  t224 = (v7786 * v7582)
  t225 = (v7792 + v7788)
  t226 = (v7794 * v3497)
  t227 = (v7817 - v7622)
  t228 = concat(0x0, ((v7840 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7846)
  t230 = (v7854 | v7689)
  t231 = (v7861 * v7819)
  t232 = -(v7872)
  t233 = (v7872 + v7868)
  t234 = (v7876 - v7868)
  t235 = (v7819 - v7868)
  t236 = (v7884 + v7908)
  t237 = (v7900 - v7908)
  t238 = (v7922 * v7761)
  t239 = (v7932 + v7914)
  t240 = (v8005 * v7930)
  t241 = (v8023 + v8031)
  t242 = (v8064 * v7646)
  t243 = -(v8072)
  t244 = (v8084 + v8076)
  t245 = (v8086 * v7676)
  t246 = (v8076 - v8094)
  t247 = (v8098 - v8106)
  t248 = (v8118 + v8110)
  t249 = (v8110 - v8128)
  t250 = (v8138 + v8132)
  t251 = (v8146 * v7930)
  t252 = (v8158 + v8072)
  t253 = (v8166 + v8094)
  t254 = (v8174 + v8106)
  t255 = (v8182 + v8128)
  t256 = (v8190 + v8154)
  t257 = (v8198 + v7332)
  t258 = (v8214 + v8206)
  t259 = (v8392 * v8390)
  t260 = (v8398 >> 0x20)
  t261 = (v8407 >> 0x3c)
  t262 = (v8400 >> (zext<64>(extract<7:0>(v8409)) & 0x3f))
  t263 = (v8416 ^ v8394)
  t264 = (v8425 * v8390)
  t265 = (v8432 ^ v8386)
  t266 = (v8388 << 0x30)
  t267 = (v8443 | v8282)
  t268 = (v8457 * v8436)
  t269 = -(v8459)
  t270 = (v8475 * v8436)
  t271 = (v8481 ^ v8386)
  t272 = (v8483 ^ v8477)
  t273 = (v8497 * v8436)
  t274 = (v8503 - v8499)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2056)
  t304 = extract<55:48>(v2056)
  t305 = extract<47:40>(v2056)
  t306 = extract<39:32>(v2056)
  t307 = extract<31:24>(v2056)
  t308 = extract<23:16>(v2056)
  t309 = extract<15:8>(v2056)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2055)
  t325 = extract<55:48>(v2055)
  t326 = extract<47:40>(v2055)
  t327 = extract<39:32>(v2055)
  t328 = extract<31:24>(v2055)
  t329 = extract<23:16>(v2055)
  t330 = extract<15:8>(v2055)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v2403)
  t339 = extract<55:48>(v2403)
  t340 = extract<47:40>(v2403)
  t341 = extract<39:32>(v2403)
  t342 = extract<31:24>(v2403)
  t343 = extract<23:16>(v2403)
  t344 = extract<15:8>(v2403)
  t345 = extract<63:56>(v2059)
  t346 = extract<55:48>(v2059)
  t347 = extract<47:40>(v2059)
  t348 = extract<39:32>(v2059)
  t349 = extract<31:24>(v2059)
  t350 = extract<23:16>(v2059)
  t351 = extract<15:8>(v2059)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<31:0>(v2057)
  t360 = (v2864 >> 0x1f)
  t361 = extract<63:56>(v2877)
  t362 = extract<55:48>(v2877)
  t363 = extract<47:40>(v2877)
  t364 = extract<39:32>(v2877)
  t365 = extract<31:24>(v2876)
  t366 = extract<23:16>(v2876)
  t367 = extract<15:8>(v2876)
  t368 = extract<63:56>(v3389)
  t369 = extract<55:48>(v3389)
  t370 = extract<47:40>(v3389)
  t371 = extract<39:32>(v3389)
  t372 = extract<31:24>(v3389)
  t373 = extract<23:16>(v3389)
  t374 = extract<15:8>(v3389)
  t375 = extract<63:56>(v3402)
  t376 = extract<55:48>(v3402)
  t377 = extract<47:40>(v3402)
  t378 = extract<39:32>(v3402)
  t379 = extract<31:24>(v3402)
  t380 = extract<23:16>(v3402)
  t381 = extract<15:8>(v3402)
  t382 = extract<63:56>(v3415)
  t383 = extract<55:48>(v3415)
  t384 = extract<47:40>(v3415)
  t385 = extract<39:32>(v3415)
  t386 = extract<31:24>(v3415)
  t387 = extract<23:16>(v3415)
  t388 = extract<15:8>(v3415)
  t389 = extract<63:56>(v3428)
  t390 = extract<55:48>(v3428)
  t391 = extract<47:40>(v3428)
  t392 = extract<39:32>(v3428)
  t393 = extract<31:24>(v3428)
  t394 = extract<23:16>(v3428)
  t395 = extract<15:8>(v3428)
  t396 = extract<63:56>(v3454)
  t397 = extract<55:48>(v3454)
  t398 = extract<47:40>(v3454)
  t399 = extract<39:32>(v3454)
  t400 = extract<31:24>(v3454)
  t401 = extract<23:16>(v3454)
  t402 = extract<15:8>(v3454)
  t403 = extract<63:56>(v3469)
  t404 = extract<55:48>(v3469)
  t405 = extract<47:40>(v3469)
  t406 = extract<39:32>(v3469)
  t407 = extract<31:24>(v3469)
  t408 = extract<23:16>(v3469)
  t409 = extract<15:8>(v3469)
  t410 = extract<63:56>(v3484)
  t411 = extract<55:48>(v3484)
  t412 = extract<47:40>(v3484)
  t413 = extract<39:32>(v3484)
  t414 = extract<31:24>(v3484)
  t415 = extract<23:16>(v3484)
  t416 = extract<15:8>(v3484)
  t417 = extract<63:56>(v3497)
  t418 = extract<55:48>(v3497)
  t419 = extract<47:40>(v3497)
  t420 = extract<39:32>(v3497)
  t421 = extract<31:24>(v3497)
  t422 = extract<23:16>(v3497)
  t423 = extract<15:8>(v3497)
  t424 = extract<63:56>(v3510)
  t425 = extract<55:48>(v3510)
  t426 = extract<47:40>(v3510)
  t427 = extract<39:32>(v3510)
  t428 = extract<31:24>(v3510)
  t429 = extract<23:16>(v3510)
  t430 = extract<15:8>(v3510)
  t431 = extract<63:56>(v3482)
  t432 = extract<55:48>(v3482)
  t433 = extract<47:40>(v3482)
  t434 = extract<39:32>(v3482)
  t435 = extract<31:24>(v3482)
  t436 = extract<23:16>(v3482)
  t437 = extract<15:8>(v3482)
  t438 = extract<63:56>(v3627)
  t439 = extract<55:48>(v3627)
  t440 = extract<47:40>(v3627)
  t441 = extract<39:32>(v3627)
  t442 = extract<31:24>(v3627)
  t443 = extract<23:16>(v3627)
  t444 = extract<15:8>(v3627)
  t445 = extract<63:56>(v3646)
  t446 = extract<55:48>(v3646)
  t447 = extract<47:40>(v3646)
  t448 = extract<39:32>(v3646)
  t449 = extract<31:24>(v3646)
  t450 = extract<23:16>(v3646)
  t451 = extract<15:8>(v3646)
  t452 = extract<63:56>(v4674)
  t453 = extract<55:48>(v4674)
  t454 = extract<47:40>(v4674)
  t455 = extract<39:32>(v4674)
  t456 = extract<31:24>(v4674)
  t457 = extract<23:16>(v4674)
  t458 = extract<15:8>(v4674)
  t459 = extract<63:56>(v5212)
  t460 = extract<55:48>(v5212)
  t461 = extract<47:40>(v5212)
  t462 = extract<39:32>(v5212)
  t463 = extract<31:24>(v5212)
  t464 = extract<23:16>(v5212)
  t465 = extract<15:8>(v5212)
  t466 = (v5561 - v5568)
  t467 = (0x1 & ((v5499 == 1) ? 0x1 : 0x0))
  t468 = zext<?>(v5582)
  t469 = (extract<31:0>(v5580) & v5583)
  t470 = extract<63:56>(v5587)
  t471 = extract<55:48>(v5587)
  t472 = extract<47:40>(v5587)
  t473 = extract<39:32>(v5587)
  t474 = extract<31:24>(v5586)
  t475 = extract<23:16>(v5586)
  t476 = extract<15:8>(v5586)
  t477 = extract<63:56>(v5876)
  t478 = extract<55:48>(v5876)
  t479 = extract<47:40>(v5876)
  t480 = extract<39:32>(v5876)
  t481 = extract<31:24>(v5876)
  t482 = extract<23:16>(v5876)
  t483 = extract<15:8>(v5876)
  t484 = (extract<31:0>(v5994) & 0x1)
  t485 = extract<63:56>(v6007)
  t486 = extract<55:48>(v6007)
  t487 = extract<47:40>(v6007)
  t488 = extract<39:32>(v6007)
  t489 = extract<31:24>(v6006)
  t490 = extract<23:16>(v6006)
  t491 = extract<15:8>(v6006)
  t492 = (v2876 & 0x1)
  t493 = extract<63:56>(v6577)
  t494 = extract<55:48>(v6577)
  t495 = extract<47:40>(v6577)
  t496 = extract<39:32>(v6577)
  t497 = extract<31:24>(v6577)
  t498 = extract<23:16>(v6577)
  t499 = extract<15:8>(v6577)
  t500 = extract<63:56>(v6616)
  t501 = extract<55:48>(v6616)
  t502 = extract<47:40>(v6616)
  t503 = extract<39:32>(v6616)
  t504 = extract<31:24>(v6616)
  t505 = extract<23:16>(v6616)
  t506 = extract<15:8>(v6616)
  t507 = extract<63:56>(v6831)
  t508 = extract<55:48>(v6831)
  t509 = extract<47:40>(v6831)
  t510 = extract<39:32>(v6831)
  t511 = extract<31:24>(v6831)
  t512 = extract<23:16>(v6831)
  t513 = extract<15:8>(v6831)
  t514 = extract<63:56>(v6882)
  t515 = extract<55:48>(v6882)
  t516 = extract<47:40>(v6882)
  t517 = extract<39:32>(v6882)
  t518 = extract<31:24>(v6495)
  t519 = extract<23:16>(v6495)
  t520 = extract<15:8>(v6495)
  t521 = extract<63:56>(v6503)
  t522 = extract<55:48>(v6503)
  t523 = extract<47:40>(v6503)
  t524 = extract<39:32>(v6503)
  t525 = extract<63:56>(v6919)
  t526 = extract<55:48>(v6919)
  t527 = extract<47:40>(v6919)
  t528 = extract<39:32>(v6919)
  t529 = extract<31:24>(v6919)
  t530 = extract<23:16>(v6919)
  t531 = extract<15:8>(v6919)
  t532 = extract<63:56>(v6994)
  t533 = extract<55:48>(v6994)
  t534 = extract<47:40>(v6994)
  t535 = extract<39:32>(v6994)
  t536 = extract<31:24>(v6994)
  t537 = extract<23:16>(v6994)
  t538 = extract<15:8>(v6994)
  t539 = extract<31:0>(v6938)
  t540 = (v7044 & 0x3ffffff)
  t541 = extract<31:0>(v7099)
  t542 = -(v7066)
  t543 = (v7106 + extract<31:0>(v7132))
  t544 = (v7168 & 0x3ffffff)
  t545 = (v7168 - v7109)
  t546 = (v7187 - extract<31:0>(v7149))
  t547 = (0x3ffffff & v7196)
  t548 = extract<31:0>(v7238)
  t549 = -(v7179)
  t550 = (extract<31:0>(v7099) + extract<31:0>(v7132))
  t551 = (v7274 & 0x3ffffff)
  t552 = (extract<31:0>(v7297) & extract<31:0>(v7132))
  t553 = (v7299 | extract<31:0>(v7272))
  t554 = (v7205 - v7179)
  t555 = extract<63:56>(v7332)
  t556 = extract<55:48>(v7332)
  t557 = extract<47:40>(v7332)
  t558 = extract<39:32>(v7332)
  t559 = extract<31:24>(v7332)
  t560 = extract<23:16>(v7332)
  t561 = extract<15:8>(v7332)
  t562 = extract<63:56>(v7345)
  t563 = extract<55:48>(v7345)
  t564 = extract<47:40>(v7345)
  t565 = extract<39:32>(v7345)
  t566 = extract<31:24>(v7345)
  t567 = extract<23:16>(v7345)
  t568 = extract<15:8>(v7345)
  t569 = extract<63:56>(v7358)
  t570 = extract<55:48>(v7358)
  t571 = extract<47:40>(v7358)
  t572 = extract<39:32>(v7358)
  t573 = extract<31:24>(v7358)
  t574 = extract<23:16>(v7358)
  t575 = extract<15:8>(v7358)
  t576 = extract<63:56>(v6956)
  t577 = extract<55:48>(v6956)
  t578 = extract<47:40>(v6956)
  t579 = extract<39:32>(v6956)
  t580 = extract<31:24>(v6956)
  t581 = extract<23:16>(v6956)
  t582 = extract<15:8>(v6956)
  t583 = extract<63:56>(v7028)
  t584 = extract<55:48>(v7028)
  t585 = extract<47:40>(v7028)
  t586 = extract<39:32>(v7028)
  t587 = extract<31:24>(v7028)
  t588 = extract<23:16>(v7028)
  t589 = extract<15:8>(v7028)
  t590 = (v7109 + extract<31:0>(v7149))
  t591 = -(v7397)
  t592 = (v7406 & 0x3ffffff)
  t593 = (extract<31:0>(v7429) & extract<31:0>(v7149))
  t594 = (v7431 | extract<31:0>(v7382))
  t595 = (v7439 + v7249)
  t596 = (v7458 + v7307)
  t597 = (v7467 - v7447)
  t598 = extract<63:56>(v7526)
  t599 = extract<55:48>(v7526)
  t600 = extract<47:40>(v7526)
  t601 = extract<39:32>(v7526)
  t602 = extract<31:24>(v7526)
  t603 = extract<23:16>(v7526)
  t604 = extract<15:8>(v7526)
  t605 = extract<63:56>(v7561)
  t606 = extract<55:48>(v7561)
  t607 = extract<47:40>(v7561)
  t608 = extract<39:32>(v7561)
  t609 = extract<31:24>(v7561)
  t610 = extract<23:16>(v7561)
  t611 = extract<15:8>(v7561)
  t612 = extract<63:56>(v7598)
  t613 = extract<55:48>(v7598)
  t614 = extract<47:40>(v7598)
  t615 = extract<39:32>(v7598)
  t616 = extract<31:24>(v7598)
  t617 = extract<23:16>(v7598)
  t618 = extract<15:8>(v7598)
  t619 = extract<63:56>(v7767)
  t620 = extract<55:48>(v7767)
  t621 = extract<47:40>(v7767)
  t622 = extract<39:32>(v7767)
  t623 = extract<31:24>(v7767)
  t624 = extract<23:16>(v7767)
  t625 = extract<15:8>(v7767)
  t626 = extract<63:56>(v7802)
  t627 = extract<55:48>(v7802)
  t628 = extract<47:40>(v7802)
  t629 = extract<39:32>(v7802)
  t630 = extract<31:24>(v7802)
  t631 = extract<23:16>(v7802)
  t632 = extract<15:8>(v7802)
  t633 = (extract<31:0>(v7844) & extract<31:0>(v7842))
  t634 = extract<63:56>(v7936)
  t635 = extract<55:48>(v7936)
  t636 = extract<47:40>(v7936)
  t637 = extract<39:32>(v7936)
  t638 = extract<31:24>(v7936)
  t639 = extract<23:16>(v7936)
  t640 = extract<15:8>(v7936)
  t641 = extract<63:56>(v8035)
  t642 = extract<55:48>(v8035)
  t643 = extract<47:40>(v8035)
  t644 = extract<39:32>(v8035)
  t645 = extract<31:24>(v8035)
  t646 = extract<23:16>(v8035)
  t647 = extract<15:8>(v8035)
  t648 = extract<63:56>(v8264)
  t649 = extract<55:48>(v8264)
  t650 = extract<47:40>(v8264)
  t651 = extract<39:32>(v8264)
  t652 = extract<31:24>(v8264)
  t653 = extract<23:16>(v8264)
  t654 = extract<15:8>(v8264)
  t655 = extract<63:56>(v8272)
  t656 = extract<55:48>(v8272)
  t657 = extract<47:40>(v8272)
  t658 = extract<39:32>(v8272)
  t659 = extract<31:24>(v8272)
  t660 = extract<23:16>(v8272)
  t661 = extract<15:8>(v8272)
  t662 = extract<63:56>(v8304)
  t663 = extract<55:48>(v8304)
  t664 = extract<47:40>(v8304)
  t665 = extract<39:32>(v8304)
  t666 = extract<31:24>(v8304)
  t667 = extract<23:16>(v8304)
  t668 = extract<15:8>(v8304)
  t669 = extract<63:56>(v8302)
  t670 = extract<55:48>(v8302)
  t671 = extract<47:40>(v8302)
  t672 = extract<39:32>(v8302)
  t673 = extract<31:24>(v8302)
  t674 = extract<23:16>(v8302)
  t675 = extract<15:8>(v8302)
  t676 = extract<7:0>(v8450)
  t677 = (0x2 * extract<7:0>(v8450))
  t678 = (0x3 * extract<7:0>(v8450))
  t679 = (0x4 * extract<7:0>(v8450))
  t680 = (0x5 * extract<7:0>(v8450))
  t681 = (0x6 * extract<7:0>(v8450))
  t682 = (0x7 * extract<7:0>(v8450))
  t683 = (0x8 * extract<7:0>(v8450))
  t684 = (0x9 * extract<7:0>(v8450))
  t685 = (0xa * extract<7:0>(v8450))
  t686 = (0xb * extract<7:0>(v8450))
  t687 = (0xc * extract<7:0>(v8450))
  t688 = (0xd * extract<7:0>(v8450))
  t689 = (0xe * extract<7:0>(v8450))
  t690 = (0xf * extract<7:0>(v8450))
  t691 = (0x10 * extract<7:0>(v8450))
  t692 = (0x11 * extract<7:0>(v8450))
  t693 = (0x12 * extract<7:0>(v8450))
  t694 = (0x13 * extract<7:0>(v8450))
  t695 = (0x14 * extract<7:0>(v8450))
  t696 = (0x15 * extract<7:0>(v8450))
  t697 = (0x16 * extract<7:0>(v8450))
  t698 = (0x17 * extract<7:0>(v8450))
  t699 = (0x18 * extract<7:0>(v8450))
  t700 = (0x19 * extract<7:0>(v8450))
  t701 = (0x1a * extract<7:0>(v8450))
  t702 = (0x1b * extract<7:0>(v8450))
  t703 = (0x1c * extract<7:0>(v8450))
  t704 = (0x1d * extract<7:0>(v8450))
  t705 = (0x1e * extract<7:0>(v8450))
  t706 = (0x1f * extract<7:0>(v8450))
  t707 = (0x20 * extract<7:0>(v8450))
  t708 = (0x21 * extract<7:0>(v8450))
  t709 = (0x22 * extract<7:0>(v8450))
  t710 = (0x23 * extract<7:0>(v8450))
  t711 = (0x24 * extract<7:0>(v8450))
  t712 = (0x25 * extract<7:0>(v8450))
  t713 = (0x26 * extract<7:0>(v8450))
  t714 = (0x27 * extract<7:0>(v8450))
  t715 = (0x28 * extract<7:0>(v8450))
  t716 = (0x29 * extract<7:0>(v8450))
  t717 = (0x2a * extract<7:0>(v8450))
  t718 = (0x2b * extract<7:0>(v8450))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ba20d8: mov rax, qword ptr [r12]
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

    // 0x1419722be: imul rax, r14
    rax = v2977;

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

    // 0x1419724c0: imul rdx, r14
    rdx = v3821;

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

    // 0x14197272a: imul rbx, r12
    rbx = v4594;

    // 0x14197273c: imul r10, r15
    r10 = v4629;

    // 0x141972740: mov r11, r14
    r11 = v4552;

    // 0x14197274d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3684;

    // 0x141972754: or r10, r12
    r10 = v4610;

    // 0x141972757: imul r11, r10
    r11 = v4653;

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

    // 0x1419727ec: imul rax, r12
    rax = v4818;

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

    // 0x1419728ea: imul r9, r12
    r9 = v5084;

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

    // 0x141972933: imul rdx, r12
    rdx = v5008;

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

    // 0x141972d17: imul r14, r10
    r14 = v6370;

    // 0x141972d34: mov rcx, r15
    rcx = v6420;

    // 0x141972d3b: mov r10, r15
    r10 = v6420;

    // 0x141972d66: or ecx, dword ptr [rbp - 0x30]
    rcx = t2;

    // 0x141972d69: and ecx, esi
    rcx = t121;

    // 0x141972d6b: mov r11, rcx
    r11 = v6496;

    // 0x141972d6e: add rax, qword ptr [rbp - 0xb8]
    rax = t122;

    // 0x141972d75: add rax, r12
    rax = t123;

    // 0x141972d78: add rax, rdi
    rax = t124;

    // 0x141972d7b: sub rdx, r14
    rdx = t125;

    // 0x141972d7e: add rax, r14
    rax = t126;

    // 0x141972d8b: add rcx, rax
    rcx = t127;

    // 0x141972d98: add rax, rdx
    rax = t128;

    // 0x141972d9b: add rax, 0x6f51d
    rax = t129;

    // 0x141972da1: imul rax, r11
    rax = t130;

    // 0x141972da5: add rcx, rax
    rcx = t131;

    // 0x141972dac: mov rax, qword ptr [rbp - 0x48]
    rax = v3289;

    // 0x141972db7: mov r8, qword ptr [rbp - 0x68]
    r8 = v3349;

    // 0x141972dbe: mov r12, qword ptr [rbp - 8]
    r12 = v5587;

    // 0x141972dc2: or r12, qword ptr [rbp - 0xd0]
    r12 = t132;

    // 0x141972dd7: mov r9, qword ptr [rbp - 0x118]
    r9 = v3389;

    // 0x141972dde: imul rdx, r9
    rdx = t133;

    // 0x141972de2: or r8, r12
    r8 = t134;

    // 0x141972de5: mov r15, r12
    r15 = v6616;

    // 0x141972dec: imul r8, r9
    r8 = t135;

    // 0x141972dfa: mov rax, r8
    rax = v6653;

    // 0x141972dfd: imul rax, rsi
    rax = t136;

    // 0x141972e01: add rax, rdx
    rax = t137;

    // 0x141972e04: imul r8, rcx
    r8 = t138;

    // 0x141972e0c: imul rdx, r9
    rdx = t139;

    // 0x141972e10: imul r9, rsi
    r9 = t140;

    // 0x141972e14: lea rsi, [r8 + rdx]
    rsi = t141;

    // 0x141972e18: add rsi, qword ptr [rbp - 0x90]
    rsi = v6687;

    // 0x141972e1f: mov r14, qword ptr [rbp - 0x20]
    r14 = v6007;

    // 0x141972e23: imul rsi, r14
    rsi = t142;

    // 0x141972e27: add rax, rsi
    rax = t143;

    // 0x141972e33: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4616;

    // 0x141972e3a: mov rdi, rbx
    rdi = v6728;

    // 0x141972e40: mov rcx, r8
    rcx = v6673;

    // 0x141972e43: sub rcx, rsi
    rcx = t144;

    // 0x141972e46: add rdi, rdx
    rdi = v6679;

    // 0x141972e49: mov rdx, r9
    rdx = v6683;

    // 0x141972e4c: add rdx, rcx
    rdx = t145;

    // 0x141972e4f: mov r8, qword ptr [rbp - 0x10]
    r8 = v6067;

    // 0x141972e53: imul rdx, r8
    rdx = v6759;

    // 0x141972e57: add rax, rdx
    rax = t146;

    // 0x141972e5a: add rdi, rcx
    rdi = t147;

    // 0x141972e5d: sub rdi, rdx
    rdi = t148;

    // 0x141972e60: sub rcx, rdx
    rcx = t149;

    // 0x141972e63: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6378;

    // 0x141972e67: imul rdi, rsi
    rdi = v6789;

    // 0x141972e6b: add rax, rdi
    rax = t150;

    // 0x141972e6e: sub rcx, rdi
    rcx = t151;

    // 0x141972e71: imul rcx, r11
    rcx = t152;

    // 0x141972e75: add rcx, rax
    rcx = t153;

    // 0x141972e84: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3402;

    // 0x141972e88: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3484;

    // 0x141972e8f: sub rcx, rdx
    rcx = t154;

    // 0x141972e9a: or r9, r11
    r9 = v6503;

    // 0x141972ea1: mov rdi, r11
    rdi = v6503;

    // 0x141972ea8: mov rax, rcx
    rax = v6865;

    // 0x141972eab: imul rax, r9
    rax = t155;

    // 0x141972eaf: add rax, rdx
    rax = t156;

    // 0x141972eb6: mov r12, qword ptr [rbp - 0x98]
    r12 = v3415;

    // 0x141972ebd: mov r11, r12
    r11 = v6938;

    // 0x141972ec0: mov rax, qword ptr [rbp - 0x108]
    rax = v3843;

    // 0x141972ec7: sub r11, rax
    r11 = v6940;

    // 0x141972eca: imul r11, r9
    r11 = t157;

    // 0x141972ece: add r11, rax
    r11 = v6952;

    // 0x141972ed1: mov rax, qword ptr [rbp - 0x58]
    rax = v3551;

    // 0x141972ed5: or rax, rsi
    rax = v6805;

    // 0x141972ed8: or rax, r15
    rax = t158;

    // 0x141972edb: or rdi, r14
    rdi = t159;

    // 0x141972ede: or rdi, rax
    rdi = t160;

    // 0x141972ee1: or rdi, r8
    rdi = t161;

    // 0x141972ef2: imul rax, rdi
    rax = t162;

    // 0x141972f00: add r15, rax
    r15 = t163;

    // 0x141972f03: imul r15, qword ptr [rbp - 0x128]
    r15 = t164;

    // 0x141972f0b: mov r14, rbx
    r14 = v6728;

    // 0x141972f11: or eax, r12d
    rax = t165;

    // 0x141972f14: lea r8d, [rbx + r12]
    r8 = t166;

    // 0x141972f18: mov edx, r8d
    rdx = t166;

    // 0x141972f27: and edx, r13d
    rdx = t167;

    // 0x141972f37: mov rax, r12
    rax = v6938;

    // 0x141972f3a: shr rax, 0x1a
    rax = t168;

    // 0x141972f3e: lea esi, [r14 + rax]
    rsi = t169;

    // 0x141972f42: or r14d, eax
    r14 = t170;

    // 0x141972f49: seta dil
    rdi = t171;

    // 0x141972f52: seta bl
    rbx = t172;

    // 0x141972f55: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4971;

    // 0x141972f5c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5122;

    // 0x141972f63: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5212;

    // 0x141972f6e: add esi, edi
    rsi = t173;

    // 0x141972f70: mov edx, esi
    rdx = t173;

    // 0x141972f72: and edx, r13d
    rdx = t174;

    // 0x141972f75: sub esi, r14d
    rsi = t175;

    // 0x141972f78: sub esi, ebx
    rsi = t176;

    // 0x141972f7a: and r13d, esi
    r13 = t177;

    // 0x141972f7d: shl rsi, 0x1a
    rsi = t178;

    // 0x141972f81: or r8, rsi
    r8 = v7213;

    // 0x141972f84: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4616;

    // 0x141972f8f: mov rsi, r12
    rsi = v6938;

    // 0x141972f92: shr rsi, 0x34
    rsi = t179;

    // 0x141972f99: mov r12, rcx
    r12 = v7229;

    // 0x141972f9c: or r9d, esi
    r9 = t180;

    // 0x141972fa4: seta cl
    rcx = t181;

    // 0x141972fa7: add eax, edi
    rax = t182;

    // 0x141972fb1: sete r10b
    r10 = t183;

    // 0x141972fb5: and r10d, edi
    r10 = t184;

    // 0x141972fb8: or r10d, ecx
    r10 = t185;

    // 0x141972fc0: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3187;

    // 0x141972fc7: mov r13, qword ptr [rbp - 0x30]
    r13 = v6577;

    // 0x141972fce: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6831;

    // 0x141972fd6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6919;

    // 0x141972fe2: seta al
    rax = t186;

    // 0x141972fec: mov r11, rcx
    r11 = v7330;

    // 0x141972fef: add r14d, ebx
    r14 = t187;

    // 0x141972ff2: neg r14d
    r14 = t188;

    // 0x141972ffe: sete cl
    rcx = t189;

    // 0x141973001: and ecx, ebx
    rcx = t190;

    // 0x141973003: or ecx, eax
    rcx = t191;

    // 0x141973005: add ecx, r9d
    rcx = t192;

    // 0x141973008: mov rax, r12
    rax = v7247;

    // 0x14197300b: add eax, esi
    rax = t193;

    // 0x14197300d: add eax, r10d
    rax = t194;

    // 0x141973010: sub eax, ecx
    rax = t195;

    // 0x141973012: mov rcx, rax
    rcx = v7477;

    // 0x14197301f: and rax, r8
    rax = t196;

    // 0x141973022: shl rcx, 0x34
    rcx = t197;

    // 0x141973026: or rax, rcx
    rax = t198;

    // 0x141973029: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3454;

    // 0x141973030: sub rcx, rax
    rcx = t199;

    // 0x141973033: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6882;

    // 0x141973037: imul rcx, rdx
    rcx = t200;

    // 0x14197303b: add rcx, rax
    rcx = t201;

    // 0x141973045: mov rax, qword ptr [rbp - 0x98]
    rax = v3415;

    // 0x14197304c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3467;

    // 0x141973053: sub rcx, rax
    rcx = t202;

    // 0x141973056: imul rcx, rdx
    rcx = t203;

    // 0x14197305a: add rcx, rax
    rcx = t204;

    // 0x14197306e: mov r15, qword ptr [rbp - 0x50]
    r15 = v6994;

    // 0x141973072: imul rax, r15
    rax = t205;

    // 0x141973080: add rcx, rax
    rcx = t206;

    // 0x141973083: imul rcx, qword ptr [rbp - 0x160]
    rcx = t207;

    // 0x14197309f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3482;

    // 0x1419730a6: imul rax, rdx
    rax = t208;

    // 0x1419730aa: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3582;

    // 0x1419730bf: add rsi, rax
    rsi = v7624;

    // 0x1419730c2: mov rax, qword ptr [rbp - 0x140]
    rax = v3646;

    // 0x1419730c9: mov r14, qword ptr [rbp - 8]
    r14 = v6616;

    // 0x1419730cd: imul rax, r14
    rax = t209;

    // 0x1419730d1: imul rcx, rdx
    rcx = t210;

    // 0x1419730d5: mov r8, qword ptr [rbp - 0x148]
    r8 = v3612;

    // 0x1419730dc: sub r8, rax
    r8 = t211;

    // 0x1419730df: mov rdi, rax
    rdi = v7648;

    // 0x1419730e2: add r8, rcx
    r8 = t212;

    // 0x1419730e5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6007;

    // 0x1419730e9: mov rax, rbx
    rax = v7676;

    // 0x1419730ec: mov r10, qword ptr [rbp - 0x18]
    r10 = v6378;

    // 0x1419730f0: or rax, r10
    rax = t213;

    // 0x1419730f3: mov r9, qword ptr [rbp - 0x10]
    r9 = v6067;

    // 0x1419730f7: or rax, r9
    rax = t214;

    // 0x1419730fa: imul rax, r8
    rax = t215;

    // 0x14197310c: add rcx, qword ptr [rbp - 0x158]
    rcx = t216;

    // 0x141973113: add rsi, rdi
    rsi = t217;

    // 0x141973116: sub rcx, rdi
    rcx = t218;

    // 0x141973119: add rsi, rax
    rsi = t219;

    // 0x14197311c: sub rcx, rax
    rcx = t220;

    // 0x141973129: add rax, rcx
    rax = t221;

    // 0x14197312c: mov r8, qword ptr [rbp - 0x28]
    r8 = v6503;

    // 0x141973130: imul rax, r8
    rax = t222;

    // 0x141973134: add rax, rsi
    rax = t223;

    // 0x141973148: imul rax, r15
    rax = t224;

    // 0x141973156: add rcx, rax
    rcx = t225;

    // 0x141973159: imul rcx, qword ptr [rbp - 0x80]
    rcx = t226;

    // 0x141973165: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3510;

    // 0x14197316c: sub rcx, rdx
    rcx = t227;

    // 0x141973179: sete al
    rax = t228;

    // 0x14197317c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5972;

    // 0x141973183: and esi, eax
    rsi = t229;

    // 0x141973185: or rsi, qword ptr [rbp - 0xb0]
    rsi = v7847;

    // 0x14197318c: or rsi, r9
    rsi = t230;

    // 0x14197318f: imul rsi, rcx
    rsi = t231;

    // 0x141973193: mov rax, rdx
    rax = v7622;

    // 0x141973196: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4838;

    // 0x14197319d: sub rdx, rax
    rdx = t232;

    // 0x1419731a0: add rax, rsi
    rax = t233;

    // 0x1419731a3: sub rdx, rsi
    rdx = t234;

    // 0x1419731a6: sub rcx, rsi
    rcx = t235;

    // 0x1419731a9: imul rdx, r10
    rdx = v7892;

    // 0x1419731ad: mov rdi, r10
    rdi = v7680;

    // 0x1419731b0: add rax, rdx
    rax = t236;

    // 0x1419731b3: sub rcx, rdx
    rcx = t237;

    // 0x1419731b6: mov r10, r8
    r10 = v7761;

    // 0x1419731b9: imul rcx, r8
    rcx = t238;

    // 0x1419731bd: add rcx, rax
    rcx = t239;

    // 0x1419731d5: mov r8, qword ptr [rbp - 0x58]
    r8 = v3551;

    // 0x1419731dd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6096;

    // 0x1419731e1: sub rdx, rax
    rdx = v7971;

    // 0x1419731f1: imul rcx, r9
    rcx = v7983;

    // 0x1419731f5: add rcx, rax
    rcx = v7991;

    // 0x141973219: imul rax, r10
    rax = t240;

    // 0x14197321d: add rdx, rax
    rdx = t241;

    // 0x141973227: mov rax, r8
    rax = v7965;

    // 0x141973242: add rcx, r8
    rcx = v8062;

    // 0x141973245: imul rcx, r14
    rcx = t242;

    // 0x141973249: sub r8, rcx
    r8 = t243;

    // 0x141973256: add rdx, r8
    rdx = t244;

    // 0x141973259: imul rdx, rbx
    rdx = t245;

    // 0x14197325d: sub r8, rdx
    r8 = t246;

    // 0x141973260: imul r9, r8
    r9 = v8098;

    // 0x141973264: sub r8, r9
    r8 = t247;

    // 0x141973271: add rsi, r8
    rsi = t248;

    // 0x141973274: imul rsi, rdi
    rsi = v8120;

    // 0x141973286: sub r8, rsi
    r8 = t249;

    // 0x141973289: add r8, rdi
    r8 = t250;

    // 0x14197328c: imul r8, r10
    r8 = t251;

    // 0x141973290: add rax, qword ptr [rbp - 0x60]
    rax = v3441;

    // 0x141973294: add rax, rcx
    rax = t252;

    // 0x141973297: add rax, rdx
    rax = t253;

    // 0x14197329a: add rax, r9
    rax = t254;

    // 0x14197329d: add rax, rsi
    rax = t255;

    // 0x1419732a0: add rax, r8
    rax = t256;

    // 0x1419732a3: add rax, r13
    rax = t257;

    // 0x1419732b0: add rcx, rax
    rcx = t258;

    // 0x1419732b3: mov r12, r11
    r12 = v7395;

    // 0x1419732bd: pop rbp
    rbp = v2057;

    // 0x140442206: mov rsp, r12
    rsp = v8224;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7345;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7358;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6956;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7028;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7526;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7561;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7598;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7767;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7802;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7936;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8258;

    // 0x14014ff7b: mov rax, rcx
    rax = v8252;

    // 0x14014ff88: mov r10, rsi
    r10 = v8386;

    // 0x14014ff8b: imul r10, r8
    r10 = t259;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8394;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t260;

    // 0x14014ff96: mov rcx, r10
    rcx = v8394;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t261;

    // 0x14014ff9d: shr rbx, cl
    rbx = t262;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8308;

    // 0x14014ffa3: xor rbx, r10
    rbx = t263;

    // 0x14014ffa6: imul rbx, r8
    rbx = t264;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t265;

    // 0x14014ffad: shl rax, 0x30
    rax = t266;

    // 0x14014ffb1: or rax, r9
    rax = t267;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t268;

    // 0x14014ffc9: neg rcx
    rcx = t269;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t270;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t271;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t272;

    // 0x14014fff8: imul rdx, rbx
    rdx = t273;

    // 0x140150003: sub r9, rdx
    r9 = t274;

    // 0x140150006: mov rdx, rax
    rdx = v8450;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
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
    *(uint8_t*)0x7fff001fee77 = t282;
    *(uint8_t*)0x7fff001fee76 = t283;
    *(uint8_t*)0x7fff001fee75 = t284;
    *(uint8_t*)0x7fff001fee74 = t285;
    *(uint8_t*)0x7fff001fee73 = t286;
    *(uint8_t*)0x7fff001fee72 = t287;
    *(uint8_t*)0x7fff001fee71 = t288;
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
    *(uint8_t*)0x7fff001fee97 = t289;
    *(uint8_t*)0x7fff001fee96 = t290;
    *(uint8_t*)0x7fff001fee95 = t291;
    *(uint8_t*)0x7fff001fee94 = t292;
    *(uint8_t*)0x7fff001fee93 = t293;
    *(uint8_t*)0x7fff001fee92 = t294;
    *(uint8_t*)0x7fff001fee91 = t295;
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
    *(uint8_t*)0x7fff001feecf = t296;
    *(uint8_t*)0x7fff001feece = t297;
    *(uint8_t*)0x7fff001feecd = t298;
    *(uint8_t*)0x7fff001feecc = t299;
    *(uint8_t*)0x7fff001feecb = t300;
    *(uint8_t*)0x7fff001feeca = t301;
    *(uint8_t*)0x7fff001feec9 = t302;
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
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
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
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t317;
    *(uint8_t*)0x7fff001fef3e = t318;
    *(uint8_t*)0x7fff001fef3d = t319;
    *(uint8_t*)0x7fff001fef3c = t320;
    *(uint8_t*)0x7fff001fef3b = t321;
    *(uint8_t*)0x7fff001fef3a = t322;
    *(uint8_t*)0x7fff001fef39 = t323;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t324;
    *(uint8_t*)0x7fff001fef46 = t325;
    *(uint8_t*)0x7fff001fef45 = t326;
    *(uint8_t*)0x7fff001fef44 = t327;
    *(uint8_t*)0x7fff001fef43 = t328;
    *(uint8_t*)0x7fff001fef42 = t329;
    *(uint8_t*)0x7fff001fef41 = t330;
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
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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
    *(uint8_t*)0x7fff001fef97 = t338;
    *(uint8_t*)0x7fff001fef96 = t339;
    *(uint8_t*)0x7fff001fef95 = t340;
    *(uint8_t*)0x7fff001fef94 = t341;
    *(uint8_t*)0x7fff001fef93 = t342;
    *(uint8_t*)0x7fff001fef92 = t343;
    *(uint8_t*)0x7fff001fef91 = t344;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t345;
    *(uint8_t*)0x7fff001fef9e = t346;
    *(uint8_t*)0x7fff001fef9d = t347;
    *(uint8_t*)0x7fff001fef9c = t348;
    *(uint8_t*)0x7fff001fef9b = t349;
    *(uint8_t*)0x7fff001fef9a = t350;
    *(uint8_t*)0x7fff001fef99 = t351;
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
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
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

    // 0x1403ef1dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ba20e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ba20f7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141ba210c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141972136: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141972149: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x14197215f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x170901a1e50de58d;

    // 0x141972172: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x170901a1e50de58e;

    // 0x141972178: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x14197217c: mov edi, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t359;

    // 0x141972191: shr edi, 0x1f
    *(bytes<0>*)<sym> = t360;

    // 0x141972194: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t361;
    *(uint8_t*)0x7fff001fee06 = t362;
    *(uint8_t*)0x7fff001fee05 = t363;
    *(uint8_t*)0x7fff001fee04 = t364;
    *(uint8_t*)0x7fff001fee03 = t365;
    *(uint8_t*)0x7fff001fee02 = t366;
    *(uint8_t*)0x7fff001fee01 = t367;
    *(uint64_t*)0x7fff001fee00 = v2877;

    // 0x1419721a2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2897;

    // 0x1419721c4: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x141972268: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3052;

    // 0x1419722c2: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3097;

    // 0x1419722de: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7f83866aed09e12f;

    // 0x1419722e5: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3289;

    // 0x1419722fe: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3320;

    // 0x141972317: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3349;

    // 0x141972324: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x28;
    *(uint8_t*)0x7fff001fed7e = 0xad;
    *(uint8_t*)0x7fff001fed7d = 0xe0;
    *(uint8_t*)0x7fff001fed7c = 0x6b;
    *(uint8_t*)0x7fff001fed7b = 0xa3;
    *(uint8_t*)0x7fff001fed7a = 0x6e;
    *(uint8_t*)0x7fff001fed79 = 0x96;
    *(uint64_t*)0x7fff001fed78 = v3376;

    // 0x14197232f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t368;
    *(uint8_t*)0x7fff001fed1e = t369;
    *(uint8_t*)0x7fff001fed1d = t370;
    *(uint8_t*)0x7fff001fed1c = t371;
    *(uint8_t*)0x7fff001fed1b = t372;
    *(uint8_t*)0x7fff001fed1a = t373;
    *(uint8_t*)0x7fff001fed19 = t374;
    *(uint64_t*)0x7fff001fed18 = v3389;

    // 0x14197233a: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t375;
    *(uint8_t*)0x7fff001fedc6 = t376;
    *(uint8_t*)0x7fff001fedc5 = t377;
    *(uint8_t*)0x7fff001fedc4 = t378;
    *(uint8_t*)0x7fff001fedc3 = t379;
    *(uint8_t*)0x7fff001fedc2 = t380;
    *(uint8_t*)0x7fff001fedc1 = t381;
    *(uint64_t*)0x7fff001fedc0 = v3402;

    // 0x141972342: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t382;
    *(uint8_t*)0x7fff001fed9e = t383;
    *(uint8_t*)0x7fff001fed9d = t384;
    *(uint8_t*)0x7fff001fed9c = t385;
    *(uint8_t*)0x7fff001fed9b = t386;
    *(uint8_t*)0x7fff001fed9a = t387;
    *(uint8_t*)0x7fff001fed99 = t388;
    *(uint64_t*)0x7fff001fed98 = v3415;

    // 0x141972350: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t389;
    *(uint8_t*)0x7fff001fed0e = t390;
    *(uint8_t*)0x7fff001fed0d = t391;
    *(uint8_t*)0x7fff001fed0c = t392;
    *(uint8_t*)0x7fff001fed0b = t393;
    *(uint8_t*)0x7fff001fed0a = t394;
    *(uint8_t*)0x7fff001fed09 = t395;
    *(uint64_t*)0x7fff001fed08 = v3428;

    // 0x14197235e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3441;

    // 0x141972369: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t396;
    *(uint8_t*)0x7fff001fece6 = t397;
    *(uint8_t*)0x7fff001fece5 = t398;
    *(uint8_t*)0x7fff001fece4 = t399;
    *(uint8_t*)0x7fff001fece3 = t400;
    *(uint8_t*)0x7fff001fece2 = t401;
    *(uint8_t*)0x7fff001fece1 = t402;
    *(uint64_t*)0x7fff001fece0 = v3454;

    // 0x14197237e: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t403;
    *(uint8_t*)0x7fff001fecd6 = t404;
    *(uint8_t*)0x7fff001fecd5 = t405;
    *(uint8_t*)0x7fff001fecd4 = t406;
    *(uint8_t*)0x7fff001fecd3 = t407;
    *(uint8_t*)0x7fff001fecd2 = t408;
    *(uint8_t*)0x7fff001fecd1 = t409;
    *(uint64_t*)0x7fff001fecd0 = v3469;

    // 0x141972393: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t410;
    *(uint8_t*)0x7fff001fed16 = t411;
    *(uint8_t*)0x7fff001fed15 = t412;
    *(uint8_t*)0x7fff001fed14 = t413;
    *(uint8_t*)0x7fff001fed13 = t414;
    *(uint8_t*)0x7fff001fed12 = t415;
    *(uint8_t*)0x7fff001fed11 = t416;
    *(uint64_t*)0x7fff001fed10 = v3484;

    // 0x1419723a1: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t417;
    *(uint8_t*)0x7fff001fedb6 = t418;
    *(uint8_t*)0x7fff001fedb5 = t419;
    *(uint8_t*)0x7fff001fedb4 = t420;
    *(uint8_t*)0x7fff001fedb3 = t421;
    *(uint8_t*)0x7fff001fedb2 = t422;
    *(uint8_t*)0x7fff001fedb1 = t423;
    *(uint64_t*)0x7fff001fedb0 = v3497;

    // 0x1419723ac: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t424;
    *(uint8_t*)0x7fff001fecce = t425;
    *(uint8_t*)0x7fff001feccd = t426;
    *(uint8_t*)0x7fff001feccc = t427;
    *(uint8_t*)0x7fff001feccb = t428;
    *(uint8_t*)0x7fff001fecca = t429;
    *(uint8_t*)0x7fff001fecc9 = t430;
    *(uint64_t*)0x7fff001fecc8 = v3510;

    // 0x1419723b3: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v3187;

    // 0x1419723c8: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001ff077 = 0x1e;
    *(uint8_t*)0x7fff001ff076 = 0xb5;
    *(uint8_t*)0x7fff001ff075 = 0xd;
    *(uint8_t*)0x7fff001ff074 = 0x19;
    *(uint8_t*)0x7fff001ff073 = 0xe9;
    *(uint8_t*)0x7fff001ff072 = 0x1c;
    *(uint8_t*)0x7fff001ff071 = 0x83;
    *(uint64_t*)0x7fff001ff070 = v2996;

    // 0x1419723d1: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3551;

    // 0x1419723d8: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t431;
    *(uint8_t*)0x7fff001fed8e = t432;
    *(uint8_t*)0x7fff001fed8d = t433;
    *(uint8_t*)0x7fff001fed8c = t434;
    *(uint8_t*)0x7fff001fed8b = t435;
    *(uint8_t*)0x7fff001fed8a = t436;
    *(uint8_t*)0x7fff001fed89 = t437;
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
    *(uint8_t*)0x7fff001fecdf = t438;
    *(uint8_t*)0x7fff001fecde = t439;
    *(uint8_t*)0x7fff001fecdd = t440;
    *(uint8_t*)0x7fff001fecdc = t441;
    *(uint8_t*)0x7fff001fecdb = t442;
    *(uint8_t*)0x7fff001fecda = t443;
    *(uint8_t*)0x7fff001fecd9 = t444;
    *(uint64_t*)0x7fff001fecd8 = v3627;

    // 0x14197241d: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t445;
    *(uint8_t*)0x7fff001fecf6 = t446;
    *(uint8_t*)0x7fff001fecf5 = t447;
    *(uint8_t*)0x7fff001fecf4 = t448;
    *(uint8_t*)0x7fff001fecf3 = t449;
    *(uint8_t*)0x7fff001fecf2 = t450;
    *(uint8_t*)0x7fff001fecf1 = t451;
    *(uint64_t*)0x7fff001fecf0 = v3646;

    // 0x141972433: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5f7d2eb96e8ac559;

    // 0x141972439: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3684;

    // 0x14197244c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5f7d2eb96e8ac55a;

    // 0x141972455: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3714;

    // 0x141972517: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3467;

    // 0x14197252b: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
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
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4616;

    // 0x141972762: mov qword ptr [r11 + rbx], rsi
    *(uint8_t*)0x7fff001fed6f = t452;
    *(uint8_t*)0x7fff001fed6e = t453;
    *(uint8_t*)0x7fff001fed6d = t454;
    *(uint8_t*)0x7fff001fed6c = t455;
    *(uint8_t*)0x7fff001fed6b = t456;
    *(uint8_t*)0x7fff001fed6a = t457;
    *(uint8_t*)0x7fff001fed69 = t458;
    *(uint64_t*)0x7fff001fed68 = v4674;

    // 0x1419727f4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4838;

    // 0x141972868: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4971;

    // 0x1419728f1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v5122;

    // 0x14197292f: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x44;
    *(uint8_t*)0x7fff001fedf6 = 0xf5;
    *(uint8_t*)0x7fff001fedf5 = 0x90;
    *(uint8_t*)0x7fff001fedf4 = 0x56;
    *(uint8_t*)0x7fff001fedf3 = 0x83;
    *(uint8_t*)0x7fff001fedf2 = 0xe;
    *(uint8_t*)0x7fff001fedf1 = 0x7a;
    *(uint64_t*)0x7fff001fedf0 = v5194;

    // 0x141972937: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t459;
    *(uint8_t*)0x7fff001fed46 = t460;
    *(uint8_t*)0x7fff001fed45 = t461;
    *(uint8_t*)0x7fff001fed44 = t462;
    *(uint8_t*)0x7fff001fed43 = t463;
    *(uint8_t*)0x7fff001fed42 = t464;
    *(uint8_t*)0x7fff001fed41 = t465;
    *(uint64_t*)0x7fff001fed40 = v5212;

    // 0x14197295c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x78dac70b27a32544;

    // 0x141972962: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0xf2;
    *(uint8_t*)0x7fff001fedbe = 0x7c;
    *(uint8_t*)0x7fff001fedbd = 0xd6;
    *(uint8_t*)0x7fff001fedbc = 0xfb;
    *(uint8_t*)0x7fff001fedbb = 0x1;
    *(uint8_t*)0x7fff001fedba = 0x6f;
    *(uint8_t*)0x7fff001fedb9 = 0xf9;
    *(uint64_t*)0x7fff001fedb8 = v5064;

    // 0x141972a18: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5462;

    // 0x141972a72: cmp r14, rcx
    *(bytes<0>*)<sym> = t466;

    // 0x141972a7f: movzx ecx, dil
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x141972a83: and r10d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x141972a89: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t470;
    *(uint8_t*)0x7fff001fee2e = t471;
    *(uint8_t*)0x7fff001fee2d = t472;
    *(uint8_t*)0x7fff001fee2c = t473;
    *(uint8_t*)0x7fff001fee2b = t474;
    *(uint8_t*)0x7fff001fee2a = t475;
    *(uint8_t*)0x7fff001fee29 = t476;
    *(uint64_t*)0x7fff001fee28 = v5587;

    // 0x141972b79: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t477;
    *(uint8_t*)0x7fff001fed56 = t478;
    *(uint8_t*)0x7fff001fed55 = t479;
    *(uint8_t*)0x7fff001fed54 = t480;
    *(uint8_t*)0x7fff001fed53 = t481;
    *(uint8_t*)0x7fff001fed52 = t482;
    *(uint8_t*)0x7fff001fed51 = t483;
    *(uint64_t*)0x7fff001fed50 = v5876;

    // 0x141972bc2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5972;

    // 0x141972bdb: and ecx, edx
    *(bytes<0>*)<sym> = t484;

    // 0x141972be0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t485;
    *(uint8_t*)0x7fff001fee16 = t486;
    *(uint8_t*)0x7fff001fee15 = t487;
    *(uint8_t*)0x7fff001fee14 = t488;
    *(uint8_t*)0x7fff001fee13 = t489;
    *(uint8_t*)0x7fff001fee12 = t490;
    *(uint8_t*)0x7fff001fee11 = t491;
    *(uint64_t*)0x7fff001fee10 = v6007;

    // 0x141972c0d: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6067;

    // 0x141972c1b: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0xe8;
    *(uint8_t*)0x7fff001fedfe = 0xf5;
    *(uint8_t*)0x7fff001fedfd = 0xd7;
    *(uint8_t*)0x7fff001fedfc = 0xbf;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xb;
    *(uint8_t*)0x7fff001fedf9 = 0x39;
    *(uint64_t*)0x7fff001fedf8 = v6096;

    // 0x141972d13: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6378;

    // 0x141972d59: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x14da237b460b6b54;

    // 0x141972d69: and ecx, esi
    *(bytes<0>*)<sym> = t492;

    // 0x141972da8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t493;
    *(uint8_t*)0x7fff001fee06 = t494;
    *(uint8_t*)0x7fff001fee05 = t495;
    *(uint8_t*)0x7fff001fee04 = t496;
    *(uint8_t*)0x7fff001fee03 = t497;
    *(uint8_t*)0x7fff001fee02 = t498;
    *(uint8_t*)0x7fff001fee01 = t499;
    *(uint64_t*)0x7fff001fee00 = v6577;

    // 0x141972de8: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t500;
    *(uint8_t*)0x7fff001fee2e = t501;
    *(uint8_t*)0x7fff001fee2d = t502;
    *(uint8_t*)0x7fff001fee2c = t503;
    *(uint8_t*)0x7fff001fee2b = t504;
    *(uint8_t*)0x7fff001fee2a = t505;
    *(uint8_t*)0x7fff001fee29 = t506;
    *(uint64_t*)0x7fff001fee28 = v6616;

    // 0x141972e78: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t507;
    *(uint8_t*)0x7fff001fedce = t508;
    *(uint8_t*)0x7fff001fedcd = t509;
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint8_t*)0x7fff001fedcb = t511;
    *(uint8_t*)0x7fff001fedca = t512;
    *(uint8_t*)0x7fff001fedc9 = t513;
    *(uint64_t*)0x7fff001fedc8 = v6831;

    // 0x141972e9d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t514;
    *(uint8_t*)0x7fff001fedee = t515;
    *(uint8_t*)0x7fff001feded = t516;
    *(uint8_t*)0x7fff001fedec = t517;
    *(uint8_t*)0x7fff001fedeb = t518;
    *(uint8_t*)0x7fff001fedea = t519;
    *(uint8_t*)0x7fff001fede9 = t520;
    *(uint64_t*)0x7fff001fede8 = v6882;

    // 0x141972ea4: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t521;
    *(uint8_t*)0x7fff001fee0e = t522;
    *(uint8_t*)0x7fff001fee0d = t523;
    *(uint8_t*)0x7fff001fee0c = t524;
    *(uint8_t*)0x7fff001fee0b = t518;
    *(uint8_t*)0x7fff001fee0a = t519;
    *(uint8_t*)0x7fff001fee09 = t520;
    *(uint64_t*)0x7fff001fee08 = v6503;

    // 0x141972eb2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t525;
    *(uint8_t*)0x7fff001fedc6 = t526;
    *(uint8_t*)0x7fff001fedc5 = t527;
    *(uint8_t*)0x7fff001fedc4 = t528;
    *(uint8_t*)0x7fff001fedc3 = t529;
    *(uint8_t*)0x7fff001fedc2 = t530;
    *(uint8_t*)0x7fff001fedc1 = t531;
    *(uint64_t*)0x7fff001fedc0 = v6919;

    // 0x141972ee4: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t532;
    *(uint8_t*)0x7fff001fede6 = t533;
    *(uint8_t*)0x7fff001fede5 = t534;
    *(uint8_t*)0x7fff001fede4 = t535;
    *(uint8_t*)0x7fff001fede3 = t536;
    *(uint8_t*)0x7fff001fede2 = t537;
    *(uint8_t*)0x7fff001fede1 = t538;
    *(uint64_t*)0x7fff001fede0 = v6994;

    // 0x141972f11: or eax, r12d
    *(bytes<0>*)<sym> = t539;

    // 0x141972f14: lea r8d, [rbx + r12]
    *(bytes<0>*)<sym> = t539;

    // 0x141972f27: and edx, r13d
    *(bytes<0>*)<sym> = t540;

    // 0x141972f3e: lea esi, [r14 + rax]
    *(bytes<0>*)<sym> = t541;

    // 0x141972f42: or r14d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x141972f47: cmp ebx, edx
    *(bytes<0>*)<sym> = t542;

    // 0x141972f4f: cmp r8d, edx
    *(bytes<0>*)<sym> = t542;

    // 0x141972f6a: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7153;

    // 0x141972f6e: add esi, edi
    *(bytes<0>*)<sym> = t543;

    // 0x141972f72: and edx, r13d
    *(bytes<0>*)<sym> = t544;

    // 0x141972f75: sub esi, r14d
    *(bytes<0>*)<sym> = t545;

    // 0x141972f78: sub esi, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x141972f7a: and r13d, esi
    *(bytes<0>*)<sym> = t547;

    // 0x141972f9c: or r9d, esi
    *(bytes<0>*)<sym> = t548;

    // 0x141972fa1: cmp r10d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x141972fa7: add eax, edi
    *(bytes<0>*)<sym> = t550;

    // 0x141972fac: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t551;

    // 0x141972fb5: and r10d, edi
    *(bytes<0>*)<sym> = t552;

    // 0x141972fb8: or r10d, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x141972fbd: cmp r13d, edx
    *(bytes<0>*)<sym> = t554;

    // 0x141972fcb: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t555;
    *(uint8_t*)0x7fff001fee46 = t556;
    *(uint8_t*)0x7fff001fee45 = t557;
    *(uint8_t*)0x7fff001fee44 = t558;
    *(uint8_t*)0x7fff001fee43 = t559;
    *(uint8_t*)0x7fff001fee42 = t560;
    *(uint8_t*)0x7fff001fee41 = t561;
    *(uint64_t*)0x7fff001fee40 = v7332;

    // 0x141972fd2: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t562;
    *(uint8_t*)0x7fff001fee4e = t563;
    *(uint8_t*)0x7fff001fee4d = t564;
    *(uint8_t*)0x7fff001fee4c = t565;
    *(uint8_t*)0x7fff001fee4b = t566;
    *(uint8_t*)0x7fff001fee4a = t567;
    *(uint8_t*)0x7fff001fee49 = t568;
    *(uint64_t*)0x7fff001fee48 = v7345;

    // 0x141972fda: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t569;
    *(uint8_t*)0x7fff001fee76 = t570;
    *(uint8_t*)0x7fff001fee75 = t571;
    *(uint8_t*)0x7fff001fee74 = t572;
    *(uint8_t*)0x7fff001fee73 = t573;
    *(uint8_t*)0x7fff001fee72 = t574;
    *(uint8_t*)0x7fff001fee71 = t575;
    *(uint64_t*)0x7fff001fee70 = v7358;

    // 0x141972fde: mov qword ptr [rcx + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t576;
    *(uint8_t*)0x7fff001fee96 = t577;
    *(uint8_t*)0x7fff001fee95 = t578;
    *(uint8_t*)0x7fff001fee94 = t579;
    *(uint8_t*)0x7fff001fee93 = t580;
    *(uint8_t*)0x7fff001fee92 = t581;
    *(uint8_t*)0x7fff001fee91 = t582;
    *(uint64_t*)0x7fff001fee90 = v6956;

    // 0x141972fe5: mov qword ptr [rcx + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t583;
    *(uint8_t*)0x7fff001feece = t584;
    *(uint8_t*)0x7fff001feecd = t585;
    *(uint8_t*)0x7fff001feecc = t586;
    *(uint8_t*)0x7fff001feecb = t587;
    *(uint8_t*)0x7fff001feeca = t588;
    *(uint8_t*)0x7fff001feec9 = t589;
    *(uint64_t*)0x7fff001feec8 = v7028;

    // 0x141972fef: add r14d, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x141972ff2: neg r14d
    *(bytes<0>*)<sym> = t591;

    // 0x141972ff7: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = t592;

    // 0x141973001: and ecx, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x141973003: or ecx, eax
    *(bytes<0>*)<sym> = t594;

    // 0x141973005: add ecx, r9d
    *(bytes<0>*)<sym> = t595;

    // 0x14197300b: add eax, esi
    *(bytes<0>*)<sym> = t548;

    // 0x14197300d: add eax, r10d
    *(bytes<0>*)<sym> = t596;

    // 0x141973010: sub eax, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x14197303e: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t598;
    *(uint8_t*)0x7fff001fef2e = t599;
    *(uint8_t*)0x7fff001fef2d = t600;
    *(uint8_t*)0x7fff001fef2c = t601;
    *(uint8_t*)0x7fff001fef2b = t602;
    *(uint8_t*)0x7fff001fef2a = t603;
    *(uint8_t*)0x7fff001fef29 = t604;
    *(uint64_t*)0x7fff001fef28 = v7526;

    // 0x14197305d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t605;
    *(uint8_t*)0x7fff001fef36 = t606;
    *(uint8_t*)0x7fff001fef35 = t607;
    *(uint8_t*)0x7fff001fef34 = t608;
    *(uint8_t*)0x7fff001fef33 = t609;
    *(uint8_t*)0x7fff001fef32 = t610;
    *(uint8_t*)0x7fff001fef31 = t611;
    *(uint64_t*)0x7fff001fef30 = v7561;

    // 0x14197308b: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t612;
    *(uint8_t*)0x7fff001fef3e = t613;
    *(uint8_t*)0x7fff001fef3d = t614;
    *(uint8_t*)0x7fff001fef3c = t615;
    *(uint8_t*)0x7fff001fef3b = t616;
    *(uint8_t*)0x7fff001fef3a = t617;
    *(uint8_t*)0x7fff001fef39 = t618;
    *(uint64_t*)0x7fff001fef38 = v7598;

    // 0x141973137: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t619;
    *(uint8_t*)0x7fff001fef46 = t620;
    *(uint8_t*)0x7fff001fef45 = t621;
    *(uint8_t*)0x7fff001fef44 = t622;
    *(uint8_t*)0x7fff001fef43 = t623;
    *(uint8_t*)0x7fff001fef42 = t624;
    *(uint8_t*)0x7fff001fef41 = t625;
    *(uint64_t*)0x7fff001fef40 = v7767;

    // 0x14197315e: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t626;
    *(uint8_t*)0x7fff001fef9e = t627;
    *(uint8_t*)0x7fff001fef9d = t628;
    *(uint8_t*)0x7fff001fef9c = t629;
    *(uint8_t*)0x7fff001fef9b = t630;
    *(uint8_t*)0x7fff001fef9a = t631;
    *(uint8_t*)0x7fff001fef99 = t632;
    *(uint64_t*)0x7fff001fef98 = v7802;

    // 0x141973171: cmp qword ptr [rbp - 0xe0], 0
    *(bytes<0>*)<sym> = v5876;

    // 0x141973183: and esi, eax
    *(bytes<0>*)<sym> = t633;

    // 0x1419731c0: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t634;
    *(uint8_t*)0x7fff001fefb6 = t635;
    *(uint8_t*)0x7fff001fefb5 = t636;
    *(uint8_t*)0x7fff001fefb4 = t637;
    *(uint8_t*)0x7fff001fefb3 = t638;
    *(uint8_t*)0x7fff001fefb2 = t639;
    *(uint8_t*)0x7fff001fefb1 = t640;
    *(uint64_t*)0x7fff001fefb0 = v7936;

    // 0x141973220: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t641;
    *(uint8_t*)0x7fff001fefde = t642;
    *(uint8_t*)0x7fff001fefdd = t643;
    *(uint8_t*)0x7fff001fefdc = t644;
    *(uint8_t*)0x7fff001fefdb = t645;
    *(uint8_t*)0x7fff001fefda = t646;
    *(uint8_t*)0x7fff001fefd9 = t647;
    *(uint64_t*)0x7fff001fefd8 = v8035;

    // 0x140442209: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x14044220e;

    // 0x140442216: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x14044221a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t648;
    *(uint8_t*)0x7fff001feff6 = t649;
    *(uint8_t*)0x7fff001feff5 = t650;
    *(uint8_t*)0x7fff001feff4 = t651;
    *(uint8_t*)0x7fff001feff3 = t652;
    *(uint8_t*)0x7fff001feff2 = t653;
    *(uint8_t*)0x7fff001feff1 = t654;
    *(uint64_t*)0x7fff001feff0 = v8264;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t655;
    *(uint8_t*)0x7fff001fefee = t656;
    *(uint8_t*)0x7fff001fefed = t657;
    *(uint8_t*)0x7fff001fefec = t658;
    *(uint8_t*)0x7fff001fefeb = t659;
    *(uint8_t*)0x7fff001fefea = t660;
    *(uint8_t*)0x7fff001fefe9 = t661;
    *(uint64_t*)0x7fff001fefe8 = v8272;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t662;
    *(uint8_t*)0x7fff001fefe6 = t663;
    *(uint8_t*)0x7fff001fefe5 = t664;
    *(uint8_t*)0x7fff001fefe4 = t665;
    *(uint8_t*)0x7fff001fefe3 = t666;
    *(uint8_t*)0x7fff001fefe2 = t667;
    *(uint8_t*)0x7fff001fefe1 = t668;
    *(uint64_t*)0x7fff001fefe0 = v8304;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t669;
    *(uint8_t*)0x7fff001fefde = t670;
    *(uint8_t*)0x7fff001fefdd = t671;
    *(uint8_t*)0x7fff001fefdc = t672;
    *(uint8_t*)0x7fff001fefdb = t673;
    *(uint8_t*)0x7fff001fefda = t674;
    *(uint8_t*)0x7fff001fefd9 = t675;
    *(uint64_t*)0x7fff001fefd8 = v8302;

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
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;
```
