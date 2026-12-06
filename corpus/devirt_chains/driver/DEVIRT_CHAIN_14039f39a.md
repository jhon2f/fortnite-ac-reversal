# Devirtualized pseudocode — chain driver_14039f39a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039f39a` |
| seed | `0xa5a744081933d2f0` |
| insns_emulated | `4388` |
| expected_insns | `1966` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa5eeb1d428b71017` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1841 |
| raw mem_writes | 6240 |
| stmts after lifting | 3441 |
| constant-only writes before fold | 1904 |
| constant-only writes after fold  | 1904 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 1248 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xa5eeb1d428b6fda7
   rcx = 0x7fff001ff028
   rdx = 0x7fff001ff030
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa5eeb1d428b71019
```

## CSE common sub-expressions

```
    t1 = (v2877 - v2857)
    t2 = (v2915 ^ v2055)
    t3 = (v2875 - v3023)
    t4 = (v3075 - v3049)
    t5 = (v3077 + v3098)
    t6 = (v3023 + v3125)
    t7 = (v3127 + v3085)
    t8 = (v3252 - v3025)
    t9 = (v3582 - v3025)
   t10 = (v3648 - v3650)
   t11 = (v3638 + v3067)
   t12 = (v3627 + v3650)
   t13 = (v3690 + v3698)
   t14 = (v3727 & v3723)
   t15 = (0x4 + v3725)
   t16 = (v3747 & v3723)
   t17 = (v3756 >> 0x23)
   t18 = zext<?>(v3784)
   t19 = (v3785 << 0x23)
   t20 = (v3793 | v3749)
   t21 = (v3807 - v3800)
   t22 = (v4469 + v3672)
   t23 = (v4513 - v4490)
   t24 = (v4460 + v3023)
   t25 = (v4529 + v4490)
   t26 = (v4537 + v4545)
   t27 = (v4576 + v4574)
   t28 = (v4580 & v4582)
   t29 = zext<?>(v4601)
   t30 = (v4602 << 0x23)
   t31 = (v4584 - v3646)
   t32 = (v4617 + v4610)
   t33 = (v4576 >> 0x25)
   t34 = (v4578 & v4657)
   t35 = zext<?>(v4674)
   t36 = zext<?>(v4677)
   t37 = (v4678 << 0x25)
   t38 = (v4659 - v4701)
   t39 = (v4709 + v4686)
   t40 = (v4731 - v4725)
   t41 = (v4725 + v4701)
   t42 = (v5344 - v5346)
   t43 = (v5337 + v5348)
   t44 = (v5356 - v5364)
   t45 = (v5374 + v5366)
   t46 = (v5386 + v5348)
   t47 = (v5393 - v5364)
   t48 = (v5421 + v5413)
   t49 = (v5433 - v5449)
   t50 = (v5441 + v5449)
   t51 = (v5479 & v5483)
   t52 = (v5561 >> 0x23)
   t53 = zext<?>(v5579)
   t54 = (v5527 + v5481)
   t55 = (v5603 & v5483)
   t56 = (0x10 + v5595)
   t57 = concat(0x0, (((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0))
   t58 = (v5620 & v5483)
   t59 = zext<?>(v5643)
   t60 = (v5644 << 0x23)
   t61 = (v5652 | v5628)
   t62 = (v5666 - v5659)
   t63 = (v5706 - v5659)
   t64 = (0x15c + v5741)
   t65 = (v5743 & v5626)
   t66 = zext<?>(v5764)
   t67 = zext<?>(v5767)
   t68 = (v5768 << 0x23)
   t69 = (v5776 | v5745)
   t70 = (v5741 + v5790)
   t71 = (v5794 & v5752)
   t72 = zext<?>(v5811)
   t73 = zext<?>(v5814)
   t74 = (v5815 << 0x23)
   t75 = (v5823 | v5796)
   t76 = (v5830 - v5783)
   t77 = (v5792 & v5849)
   t78 = zext<?>(v5868)
   t79 = (v5869 << 0x25)
   t80 = (v5851 - v5877)
   t81 = (v5892 + v5885)
   t82 = (v5912 - v5877)
   t83 = (v5914 - v5908)
   t84 = (v5908 + v5877)
   t85 = (v8591 ^ v8587)
   t86 = (v8593 * v8587)
   t87 = (v8604 >> 0x3c)
   t88 = (v8613 >> 0x20)
   t89 = (v8615 >> (zext<64>(extract<7:0>(v8606)) & 0x3f))
   t90 = (v8622 ^ v8600)
   t91 = (v8637 * v8587)
   t92 = (v8650 ^ v8648)
   t93 = (v8652 * v8648)
   t94 = (v8663 >> 0x3c)
   t95 = (v8672 >> 0x20)
   t96 = (v8674 >> (zext<64>(extract<7:0>(v8665)) & 0x3f))
   t97 = (v8681 ^ v8659)
   t98 = (v8688 * v8648)
   t99 = (v8644 ^ v8695)
  t100 = (v8706 ^ v8699)
  t101 = (v8717 ^ v8715)
  t102 = (v8719 * v8715)
  t103 = (v8730 >> 0x3c)
  t104 = (v8739 >> 0x20)
  t105 = (v8741 >> (zext<64>(extract<7:0>(v8732)) & 0x3f))
  t106 = (v8748 ^ v8726)
  t107 = (v8755 * v8715)
  t108 = (v8762 ^ v8695)
  t109 = (v8775 ^ v8773)
  t110 = (v8777 * v8773)
  t111 = (v8788 >> 0x3c)
  t112 = (v8797 >> 0x20)
  t113 = (v8799 >> (zext<64>(extract<7:0>(v8790)) & 0x3f))
  t114 = (v8813 ^ v8766)
  t115 = (v8815 | v8708)
  t116 = (v8806 ^ v8784)
  t117 = (v8829 * v8773)
  t118 = (v8836 ^ v8695)
  t119 = (v8847 ^ v8840)
  t120 = (v8849 | v8822)
  t121 = concat(0x0, ((v8904 == 1) ? 0x1 : 0x0))
  t122 = (v8910 ^ v8908)
  t123 = (v8912 * v8908)
  t124 = (v8923 >> 0x3c)
  t125 = (v8932 >> 0x20)
  t126 = (v8934 >> (zext<64>(extract<7:0>(v8925)) & 0x3f))
  t127 = (v8941 ^ v8919)
  t128 = (v8948 * v8908)
  t129 = (v8955 ^ v8695)
  t130 = (v8979 - v8888)
  t131 = (v8995 + v8987)
  t132 = zext<?>(v9111)
  t133 = (v8997 * v9112)
  t134 = (v9463 - v9134)
  t135 = (v9481 + v9473)
  t136 = (v9495 ^ v9491)
  t137 = (v9497 * v9491)
  t138 = (v9508 >> 0x3c)
  t139 = (v9517 >> 0x20)
  t140 = (v9519 >> (zext<64>(extract<7:0>(v9510)) & 0x3f))
  t141 = (v9526 ^ v9504)
  t142 = (v9542 ^ v9540)
  t143 = (v9544 * v9540)
  t144 = (v9555 >> 0x3c)
  t145 = (v9564 >> 0x20)
  t146 = (v9566 >> (zext<64>(extract<7:0>(v9557)) & 0x3f))
  t147 = (v9533 * v9491)
  t148 = (v9573 ^ v9551)
  t149 = (v9584 * v9540)
  t150 = (v9591 ^ v9580)
  t151 = (v9604 ^ v9602)
  t152 = (v9606 * v9602)
  t153 = (v9617 >> 0x3c)
  t154 = (v9626 >> 0x20)
  t155 = (v9628 >> (zext<64>(extract<7:0>(v9619)) & 0x3f))
  t156 = (v9642 ^ v9595)
  t157 = (v9635 ^ v9613)
  t158 = (v9651 * v9602)
  t159 = (v9658 ^ v9580)
  t160 = (v9669 ^ v9662)
  t161 = (v8888 + v9471)
  t162 = (v9715 - v9707)
  t163 = (v9671 | v9644)
  t164 = concat(0x0, ((v9747 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, (((v9747 == 1) ? 0x1 : 0x0) & 0x1))
  t166 = (v9760 ^ v9758)
  t167 = (v9762 * v9758)
  t168 = (v9773 >> 0x3c)
  t169 = (v9782 >> 0x20)
  t170 = (v9784 >> (zext<64>(extract<7:0>(v9775)) & 0x3f))
  t171 = (v9791 ^ v9769)
  t172 = (v9798 * v9758)
  t173 = (v9805 ^ v9580)
  t174 = concat(0x0, ((v9824 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v9831)
  t176 = zext<?>(v9834)
  t177 = (v9846 ^ v9844)
  t178 = (v9848 * v9844)
  t179 = (v9859 >> 0x3c)
  t180 = (v9868 >> 0x20)
  t181 = (v9870 >> (zext<64>(extract<7:0>(v9861)) & 0x3f))
  t182 = (v9877 ^ v9855)
  t183 = (v9884 * v9844)
  t184 = (v9891 ^ v9580)
  t185 = (v9915 - v8888)
  t186 = (v9923 - v9697)
  t187 = (v9939 - v9738)
  t188 = (v9955 + v9947)
  t189 = (v9707 + v2792)
  t190 = (v9965 + v9738)
  t191 = (v9981 + v9973)
  t192 = (v9957 * v9842)
  t193 = (v9983 + v9991)
  t194 = (v10018 - v10025)
  t195 = (v10035 + v10027)
  t196 = (v10057 * v10059)
  t197 = (v10059 - v10049)
  t198 = (v10083 - v10049)
  t199 = (v10109 - v10049)
  t200 = (v10140 + v10132)
  t201 = (v10159 - v10049)
  t202 = (v10161 + v10152)
  t203 = (v10061 - v10049)
  t204 = (v10187 - v10049)
  t205 = (v10231 + v10265)
  t206 = (v10239 - v10265)
  t207 = (v10247 - v10265)
  t208 = (v10255 - v10265)
  t209 = (v10301 * v10303)
  t210 = (v10285 - v10305)
  t211 = (v10293 - v10305)
  t212 = (v10347 + v10339)
  t213 = (v10269 + v10331)
  t214 = (v10277 - v10331)
  t215 = (v10357 + v10375)
  t216 = (v10365 - v10375)
  t217 = (v10387 * v9842)
  t218 = (v10395 + v10379)
  t219 = (v10418 + 0x8)
  t220 = (v10420 & v10428)
  t221 = zext<?>(v10447)
  t222 = (v10448 << 0x23)
  t223 = (v10473 | v10430)
  t224 = (v10487 - v10480)
  t225 = (v10303 | v10263)
  t226 = (v10504 | v9842)
  t227 = (v10508 | v10497)
  t228 = (v10489 * v10571)
  t229 = (v10578 + v10480)
  t230 = (v10605 * v10571)
  t231 = (v10613 + v10603)
  t232 = (v10675 - v10677)
  t233 = (v10714 * v10679)
  t234 = (v10727 - v10721)
  t235 = (v10743 + v10735)
  t236 = (v10753 - v10721)
  t237 = (v10721 + v10677)
  t238 = (v10763 + v10771)
  t239 = (v10755 - v10771)
  t240 = (v10783 * v9842)
  t241 = (v10791 + v10775)
  t242 = (v10814 - v10677)
  t243 = (v10816 * v10571)
  t244 = (v10824 + v10677)
  t245 = (v11736 * v9112)
  t246 = (v11742 - v11738)
  t247 = (v11770 - v11738)
  t248 = (v11826 - v11794)
  t249 = (v11818 + v11794)
  t250 = (v11828 - v11844)
  t251 = (v11836 + v11844)
  t252 = (v11848 * v9842)
  t253 = (v11856 + v11864)
  t254 = (v11887 - v11889)
  t255 = (v11891 * v10571)
  t256 = (v11899 + v11889)
  t257 = (v11947 * v11949)
  t258 = (v11966 * v11949)
  t259 = (v11972 * v11949)
  t260 = (v11968 + v11978)
  t261 = (v11974 - v12006)
  t262 = (v12029 + v12021)
  t263 = (v12021 - v12039)
  t264 = (v12054 + v11978)
  t265 = (v12101 * v12103)
  t266 = (v12109 * v12103)
  t267 = (v12103 - v12072)
  t268 = (v12115 + v12123)
  t269 = (v12105 + v12215)
  t270 = (v12111 + v12215)
  t271 = (v12317 * v12319)
  t272 = (v12336 - v12321)
  t273 = (v12352 + v12344)
  t274 = (v12389 * v12319)
  t275 = (v12405 * v12319)
  t276 = (v12430 * v9112)
  t277 = (v12436 - v12391)
  t278 = -(v12417)
  t279 = (v12370 + v12479)
  t280 = (v12517 - v12519)
  t281 = (v12521 - v12529)
  t282 = (v12531 - v12432)
  t283 = (v12519 + v11951)
  t284 = (v12551 + v12529)
  t285 = (v12062 - v12432)
  t286 = (v12559 + v12432)
  t287 = (v12567 - v12547)
  t288 = (v12575 + v12547)
  t289 = (v12599 + v12591)
  t290 = (v12583 * v12609)
  t291 = (v12601 + v12611)
  t292 = (v12648 - v12391)
  t293 = (v12676 + v12674)
  t294 = (v12243 - v12391)
  t295 = (v12686 + v12391)
  t296 = (v12710 - v12728)
  t297 = (v12718 + v12728)
  t298 = (v12748 + v12740)
  t299 = (v12732 * v12609)
  t300 = (v12750 + v12758)
  t301 = (v12299 - v12809)
  t302 = (v12801 + v12809)
  t303 = (v12845 + v12843)
  t304 = (v12827 * v12609)
  t305 = (v12847 + v12855)
  t306 = (v12878 + v8959)
  t307 = (v12880 * v9112)
  t308 = (v12892 - v12888)
  t309 = (v12902 + v12894)
  t310 = (v12888 + v12781)
  t311 = (v12920 + v12912)
  t312 = (v12904 * v12609)
  t313 = (v12922 + v12930)
  t314 = (v12963 + v12955)
  t315 = (v12955 - v12973)
  t316 = (v12977 + v12985)
  t317 = (v12987 * v12609)
  t318 = (v13015 + v12413)
  t319 = (v13031 + v12973)
  t320 = (v13039 + v12995)
  t321 = (v13055 + v13047)
  t322 = (v13057 + v9995)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2403)
  t387 = extract<55:48>(v2403)
  t388 = extract<47:40>(v2403)
  t389 = extract<39:32>(v2403)
  t390 = extract<31:24>(v2403)
  t391 = extract<23:16>(v2403)
  t392 = extract<15:8>(v2403)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v2805)
  t408 = extract<55:48>(v2805)
  t409 = extract<47:40>(v2805)
  t410 = extract<39:32>(v2805)
  t411 = extract<31:24>(v2805)
  t412 = extract<23:16>(v2805)
  t413 = extract<15:8>(v2805)
  t414 = extract<63:56>(v2818)
  t415 = extract<55:48>(v2818)
  t416 = extract<47:40>(v2818)
  t417 = extract<39:32>(v2818)
  t418 = extract<31:24>(v2818)
  t419 = extract<23:16>(v2818)
  t420 = extract<15:8>(v2818)
  t421 = extract<63:56>(v2844)
  t422 = extract<55:48>(v2844)
  t423 = extract<47:40>(v2844)
  t424 = extract<39:32>(v2844)
  t425 = extract<31:24>(v2844)
  t426 = extract<23:16>(v2844)
  t427 = extract<15:8>(v2844)
  t428 = extract<63:56>(v2857)
  t429 = extract<55:48>(v2857)
  t430 = extract<47:40>(v2857)
  t431 = extract<39:32>(v2857)
  t432 = extract<31:24>(v2857)
  t433 = extract<23:16>(v2857)
  t434 = extract<15:8>(v2857)
  t435 = extract<63:56>(v2932)
  t436 = extract<55:48>(v2932)
  t437 = extract<47:40>(v2932)
  t438 = extract<39:32>(v2932)
  t439 = extract<31:24>(v2932)
  t440 = extract<23:16>(v2932)
  t441 = extract<15:8>(v2932)
  t442 = extract<63:56>(v2984)
  t443 = extract<55:48>(v2984)
  t444 = extract<47:40>(v2984)
  t445 = extract<39:32>(v2984)
  t446 = extract<31:24>(v2984)
  t447 = extract<23:16>(v2984)
  t448 = extract<15:8>(v2984)
  t449 = extract<63:56>(v3010)
  t450 = extract<55:48>(v3010)
  t451 = extract<47:40>(v3010)
  t452 = extract<39:32>(v3010)
  t453 = extract<31:24>(v3010)
  t454 = extract<23:16>(v3010)
  t455 = extract<15:8>(v3010)
  t456 = extract<63:56>(v3027)
  t457 = extract<55:48>(v3027)
  t458 = extract<47:40>(v3027)
  t459 = extract<39:32>(v3027)
  t460 = extract<31:24>(v3027)
  t461 = extract<23:16>(v3027)
  t462 = extract<15:8>(v3027)
  t463 = extract<63:56>(v3023)
  t464 = extract<55:48>(v3023)
  t465 = extract<47:40>(v3023)
  t466 = extract<39:32>(v3023)
  t467 = extract<31:24>(v3023)
  t468 = extract<23:16>(v3023)
  t469 = extract<15:8>(v3023)
  t470 = extract<63:56>(v3100)
  t471 = extract<55:48>(v3100)
  t472 = extract<47:40>(v3100)
  t473 = extract<39:32>(v3100)
  t474 = extract<31:24>(v3100)
  t475 = extract<23:16>(v3100)
  t476 = extract<15:8>(v3100)
  t477 = extract<63:56>(v3129)
  t478 = extract<55:48>(v3129)
  t479 = extract<47:40>(v3129)
  t480 = extract<39:32>(v3129)
  t481 = extract<31:24>(v3129)
  t482 = extract<23:16>(v3129)
  t483 = extract<15:8>(v3129)
  t484 = extract<63:56>(v3025)
  t485 = extract<55:48>(v3025)
  t486 = extract<47:40>(v3025)
  t487 = extract<39:32>(v3025)
  t488 = extract<31:24>(v3025)
  t489 = extract<23:16>(v3025)
  t490 = extract<15:8>(v3025)
  t491 = extract<63:56>(v3729)
  t492 = extract<55:48>(v3729)
  t493 = extract<47:40>(v3729)
  t494 = extract<39:32>(v3729)
  t495 = extract<31:24>(v3729)
  t496 = extract<23:16>(v3729)
  t497 = extract<15:8>(v3729)
  t498 = extract<63:56>(v3758)
  t499 = extract<55:48>(v3758)
  t500 = extract<47:40>(v3758)
  t501 = extract<39:32>(v3758)
  t502 = extract<31:24>(v3758)
  t503 = extract<23:16>(v3758)
  t504 = extract<15:8>(v3758)
  t505 = (v3749 - v3729)
  t506 = (extract<31:0>(v3758) + zext<?>(v3778))
  t507 = (v4584 - v4574)
  t508 = (extract<31:0>(v4599) + zext<?>(v4593))
  t509 = extract<63:56>(v4639)
  t510 = extract<55:48>(v4639)
  t511 = extract<47:40>(v4639)
  t512 = extract<39:32>(v4639)
  t513 = extract<31:24>(v4639)
  t514 = extract<23:16>(v4639)
  t515 = extract<15:8>(v4639)
  t516 = (v4659 - v4574)
  t517 = extract<31:0>(v4639)
  t518 = (v4674 + zext<?>(v4668))
  t519 = extract<31:0>(v5563)
  t520 = (v5485 - v5605)
  t521 = (v5628 - 0x10)
  t522 = ((extract<31:0>(v5624) + v5579) + zext<?>(v5637))
  t523 = extract<63:56>(v5659)
  t524 = extract<55:48>(v5659)
  t525 = extract<47:40>(v5659)
  t526 = extract<39:32>(v5659)
  t527 = extract<31:24>(v5659)
  t528 = extract<23:16>(v5659)
  t529 = extract<15:8>(v5659)
  t530 = extract<63:56>(v5726)
  t531 = extract<55:48>(v5726)
  t532 = extract<47:40>(v5726)
  t533 = extract<39:32>(v5726)
  t534 = extract<31:24>(v5726)
  t535 = extract<23:16>(v5726)
  t536 = extract<15:8>(v5726)
  t537 = (v5745 - v3729)
  t538 = extract<31:0>(v5762)
  t539 = (v5764 + zext<?>(v5756))
  t540 = (v5796 - v5790)
  t541 = (v5811 + zext<?>(v5805))
  t542 = (v5851 - v5790)
  t543 = (extract<31:0>(v5866) + zext<?>(v5860))
  t544 = extract<63:56>(v5930)
  t545 = extract<55:48>(v5930)
  t546 = extract<47:40>(v5930)
  t547 = extract<39:32>(v5930)
  t548 = extract<31:24>(v5930)
  t549 = extract<23:16>(v5930)
  t550 = extract<15:8>(v5930)
  t551 = extract<63:56>(v5949)
  t552 = extract<55:48>(v5949)
  t553 = extract<47:40>(v5949)
  t554 = extract<39:32>(v5949)
  t555 = extract<31:24>(v5949)
  t556 = extract<23:16>(v5949)
  t557 = extract<15:8>(v5949)
  t558 = extract<63:56>(v8959)
  t559 = extract<55:48>(v8959)
  t560 = extract<47:40>(v8959)
  t561 = extract<39:32>(v8959)
  t562 = extract<31:24>(v8959)
  t563 = extract<23:16>(v8959)
  t564 = extract<15:8>(v8959)
  t565 = (extract<31:0>(v8906) & 0x1)
  t566 = extract<63:56>(v9112)
  t567 = extract<55:48>(v9112)
  t568 = extract<47:40>(v9112)
  t569 = extract<39:32>(v9112)
  t570 = extract<31:24>(v9111)
  t571 = extract<23:16>(v9111)
  t572 = extract<15:8>(v9111)
  t573 = (v9809 - v9816)
  t574 = (((v9747 == 1) ? 0x1 : 0x0) & 0x1)
  t575 = zext<?>(v9830)
  t576 = (extract<31:0>(v9828) & v9831)
  t577 = extract<63:56>(v9895)
  t578 = extract<55:48>(v9895)
  t579 = extract<47:40>(v9895)
  t580 = extract<39:32>(v9895)
  t581 = extract<31:24>(v9895)
  t582 = extract<23:16>(v9895)
  t583 = extract<15:8>(v9895)
  t584 = extract<63:56>(v9995)
  t585 = extract<55:48>(v9995)
  t586 = extract<47:40>(v9995)
  t587 = extract<39:32>(v9995)
  t588 = extract<31:24>(v9995)
  t589 = extract<23:16>(v9995)
  t590 = extract<15:8>(v9995)
  t591 = extract<63:56>(v10399)
  t592 = extract<55:48>(v10399)
  t593 = extract<47:40>(v10399)
  t594 = extract<39:32>(v10399)
  t595 = extract<31:24>(v10399)
  t596 = extract<23:16>(v10399)
  t597 = extract<15:8>(v10399)
  t598 = (v10430 - 0x8)
  t599 = (extract<31:0>(v10445) + zext<?>(v10439))
  t600 = extract<63:56>(v9842)
  t601 = extract<55:48>(v9842)
  t602 = extract<47:40>(v9842)
  t603 = extract<39:32>(v9842)
  t604 = extract<31:24>(v9834)
  t605 = extract<23:16>(v9834)
  t606 = extract<15:8>(v9834)
  t607 = extract<63:56>(v10497)
  t608 = extract<55:48>(v10497)
  t609 = extract<47:40>(v10497)
  t610 = extract<39:32>(v10497)
  t611 = extract<31:24>(v10497)
  t612 = extract<23:16>(v10497)
  t613 = extract<15:8>(v10497)
  t614 = extract<63:56>(v10582)
  t615 = extract<55:48>(v10582)
  t616 = extract<47:40>(v10582)
  t617 = extract<39:32>(v10582)
  t618 = extract<31:24>(v10582)
  t619 = extract<23:16>(v10582)
  t620 = extract<15:8>(v10582)
  t621 = extract<63:56>(v10571)
  t622 = extract<55:48>(v10571)
  t623 = extract<47:40>(v10571)
  t624 = extract<39:32>(v10571)
  t625 = extract<31:24>(v10571)
  t626 = extract<23:16>(v10571)
  t627 = extract<15:8>(v10571)
  t628 = extract<63:56>(v10628)
  t629 = extract<55:48>(v10628)
  t630 = extract<47:40>(v10628)
  t631 = extract<39:32>(v10628)
  t632 = extract<31:24>(v10628)
  t633 = extract<23:16>(v10628)
  t634 = extract<15:8>(v10628)
  t635 = extract<63:56>(v10795)
  t636 = extract<55:48>(v10795)
  t637 = extract<47:40>(v10795)
  t638 = extract<39:32>(v10795)
  t639 = extract<31:24>(v10795)
  t640 = extract<23:16>(v10795)
  t641 = extract<15:8>(v10795)
  t642 = extract<63:56>(v10828)
  t643 = extract<55:48>(v10828)
  t644 = extract<47:40>(v10828)
  t645 = extract<39:32>(v10828)
  t646 = extract<31:24>(v10828)
  t647 = extract<23:16>(v10828)
  t648 = extract<15:8>(v10828)
  t649 = extract<63:56>(v11494)
  t650 = extract<55:48>(v11494)
  t651 = extract<47:40>(v11494)
  t652 = extract<39:32>(v11494)
  t653 = extract<31:24>(v11494)
  t654 = extract<23:16>(v11494)
  t655 = extract<15:8>(v11494)
  t656 = extract<63:56>(v11507)
  t657 = extract<55:48>(v11507)
  t658 = extract<47:40>(v11507)
  t659 = extract<39:32>(v11507)
  t660 = extract<31:24>(v11507)
  t661 = extract<23:16>(v11507)
  t662 = extract<15:8>(v11507)
  t663 = extract<63:56>(v11520)
  t664 = extract<55:48>(v11520)
  t665 = extract<47:40>(v11520)
  t666 = extract<39:32>(v11520)
  t667 = extract<31:24>(v11520)
  t668 = extract<23:16>(v11520)
  t669 = extract<15:8>(v11520)
  t670 = extract<63:56>(v11533)
  t671 = extract<55:48>(v11533)
  t672 = extract<47:40>(v11533)
  t673 = extract<39:32>(v11533)
  t674 = extract<31:24>(v11533)
  t675 = extract<23:16>(v11533)
  t676 = extract<15:8>(v11533)
  t677 = extract<63:56>(v11546)
  t678 = extract<55:48>(v11546)
  t679 = extract<47:40>(v11546)
  t680 = extract<39:32>(v11546)
  t681 = extract<31:24>(v11546)
  t682 = extract<23:16>(v11546)
  t683 = extract<15:8>(v11546)
  t684 = extract<63:56>(v11559)
  t685 = extract<55:48>(v11559)
  t686 = extract<47:40>(v11559)
  t687 = extract<39:32>(v11559)
  t688 = extract<31:24>(v11559)
  t689 = extract<23:16>(v11559)
  t690 = extract<15:8>(v11559)
  t691 = extract<63:56>(v11868)
  t692 = extract<55:48>(v11868)
  t693 = extract<47:40>(v11868)
  t694 = extract<39:32>(v11868)
  t695 = extract<31:24>(v11868)
  t696 = extract<23:16>(v11868)
  t697 = extract<15:8>(v11868)
  t698 = extract<63:56>(v11903)
  t699 = extract<55:48>(v11903)
  t700 = extract<47:40>(v11903)
  t701 = extract<39:32>(v11903)
  t702 = extract<31:24>(v11903)
  t703 = extract<23:16>(v11903)
  t704 = extract<15:8>(v11903)
  t705 = extract<63:56>(v11951)
  t706 = extract<55:48>(v11951)
  t707 = extract<47:40>(v11951)
  t708 = extract<39:32>(v11951)
  t709 = extract<31:24>(v11951)
  t710 = extract<23:16>(v11951)
  t711 = extract<15:8>(v11951)
  t712 = extract<63:56>(v11980)
  t713 = extract<55:48>(v11980)
  t714 = extract<47:40>(v11980)
  t715 = extract<39:32>(v11980)
  t716 = extract<31:24>(v11980)
  t717 = extract<23:16>(v11980)
  t718 = extract<15:8>(v11980)
  t719 = extract<63:56>(v12006)
  t720 = extract<55:48>(v12006)
  t721 = extract<47:40>(v12006)
  t722 = extract<39:32>(v12006)
  t723 = extract<31:24>(v12006)
  t724 = extract<23:16>(v12006)
  t725 = extract<15:8>(v12006)
  t726 = extract<63:56>(v12039)
  t727 = extract<55:48>(v12039)
  t728 = extract<47:40>(v12039)
  t729 = extract<39:32>(v12039)
  t730 = extract<31:24>(v12039)
  t731 = extract<23:16>(v12039)
  t732 = extract<15:8>(v12039)
  t733 = extract<63:56>(v12321)
  t734 = extract<55:48>(v12321)
  t735 = extract<47:40>(v12321)
  t736 = extract<39:32>(v12321)
  t737 = extract<31:24>(v12321)
  t738 = extract<23:16>(v12321)
  t739 = extract<15:8>(v12321)
  t740 = extract<63:56>(v12413)
  t741 = extract<55:48>(v12413)
  t742 = extract<47:40>(v12413)
  t743 = extract<39:32>(v12413)
  t744 = extract<31:24>(v12413)
  t745 = extract<23:16>(v12413)
  t746 = extract<15:8>(v12413)
  t747 = extract<63:56>(v12615)
  t748 = extract<55:48>(v12615)
  t749 = extract<47:40>(v12615)
  t750 = extract<39:32>(v12615)
  t751 = extract<31:24>(v12615)
  t752 = extract<23:16>(v12615)
  t753 = extract<15:8>(v12615)
  t754 = extract<63:56>(v12762)
  t755 = extract<55:48>(v12762)
  t756 = extract<47:40>(v12762)
  t757 = extract<39:32>(v12762)
  t758 = extract<31:24>(v12762)
  t759 = extract<23:16>(v12762)
  t760 = extract<15:8>(v12762)
  t761 = extract<63:56>(v12859)
  t762 = extract<55:48>(v12859)
  t763 = extract<47:40>(v12859)
  t764 = extract<39:32>(v12859)
  t765 = extract<31:24>(v12859)
  t766 = extract<23:16>(v12859)
  t767 = extract<15:8>(v12859)
  t768 = extract<63:56>(v12934)
  t769 = extract<55:48>(v12934)
  t770 = extract<47:40>(v12934)
  t771 = extract<39:32>(v12934)
  t772 = extract<31:24>(v12934)
  t773 = extract<23:16>(v12934)
  t774 = extract<15:8>(v12934)
  t775 = extract<7:0>(v13133)
  t776 = (0x2 * extract<7:0>(v13133))
  t777 = (0x3 * extract<7:0>(v13133))
  t778 = (0x4 * extract<7:0>(v13133))
  t779 = (0x5 * extract<7:0>(v13133))
  t780 = (0x6 * extract<7:0>(v13133))
  t781 = (0x7 * extract<7:0>(v13133))
  t782 = (0x8 * extract<7:0>(v13133))
  t783 = (0x9 * extract<7:0>(v13133))
  t784 = (0xa * extract<7:0>(v13133))
  t785 = (0xb * extract<7:0>(v13133))
  t786 = (0xc * extract<7:0>(v13133))
  t787 = (0xd * extract<7:0>(v13133))
  t788 = (0xe * extract<7:0>(v13133))
  t789 = (0xf * extract<7:0>(v13133))
  t790 = (0x10 * extract<7:0>(v13133))
  t791 = (0x11 * extract<7:0>(v13133))
  t792 = (0x12 * extract<7:0>(v13133))
  t793 = (0x13 * extract<7:0>(v13133))
  t794 = (0x14 * extract<7:0>(v13133))
  t795 = (0x15 * extract<7:0>(v13133))
  t796 = (0x16 * extract<7:0>(v13133))
  t797 = (0x17 * extract<7:0>(v13133))
  t798 = (0x18 * extract<7:0>(v13133))
  t799 = (0x19 * extract<7:0>(v13133))
  t800 = (0x1a * extract<7:0>(v13133))
  t801 = (0x1b * extract<7:0>(v13133))
  t802 = (0x1c * extract<7:0>(v13133))
  t803 = (0x1d * extract<7:0>(v13133))
  t804 = (0x1e * extract<7:0>(v13133))
  t805 = (0x1f * extract<7:0>(v13133))
  t806 = (0x20 * extract<7:0>(v13133))
  t807 = (0x21 * extract<7:0>(v13133))
  t808 = (0x22 * extract<7:0>(v13133))
  t809 = (0x23 * extract<7:0>(v13133))
  t810 = (0x24 * extract<7:0>(v13133))
  t811 = (0x25 * extract<7:0>(v13133))
  t812 = (0x26 * extract<7:0>(v13133))
  t813 = (0x27 * extract<7:0>(v13133))
  t814 = (0x28 * extract<7:0>(v13133))
  t815 = (0x29 * extract<7:0>(v13133))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14009b749: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a01480: mov rbp, rsp
    rbp = v2770;

    // 0x142a0148a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142a01495: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142a014a1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142a014b6: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142a014c2: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x142a014ca: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142a014ee: mov rax, r15
    rax = v2875;

    // 0x142a014f1: sub rax, r9
    rax = t1;

    // 0x142a014f8: imul rax, rcx
    rax = v2879;

    // 0x142a014fc: mov r13, rcx
    r13 = v2873;

    // 0x142a01522: xor rdx, qword ptr [r12 + 0x100]
    rdx = t2;

    // 0x142a01537: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142a01543: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142a01552: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142a01561: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142a0156d: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x142a0157c: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142a01584: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x142a0158c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142a015b0: sub r15, rsi
    r15 = t3;

    // 0x142a015b3: mov rdx, r15
    rdx = v3067;

    // 0x142a015b6: sub rdx, rax
    rdx = t4;

    // 0x142a015b9: mov rdi, rax
    rdi = v3049;

    // 0x142a015ca: add rdx, rax
    rdx = t5;

    // 0x142a015d4: mov rax, rdx
    rax = v3100;

    // 0x142a015d7: imul rax, r13
    rax = v3119;

    // 0x142a015e5: lea rdx, [rsi + rcx]
    rdx = t6;

    // 0x142a015e9: add rdx, rdi
    rdx = t7;

    // 0x142a015fe: mov rdx, r9
    rdx = v3148;

    // 0x142a01608: mov rcx, rdx
    rcx = v3161;

    // 0x142a0160f: mov rbx, rdx
    rbx = v3161;

    // 0x142a0162a: mov rdx, r9
    rdx = v3148;

    // 0x142a01634: mov rcx, rdx
    rcx = v3212;

    // 0x142a0163b: mov rsi, rdx
    rsi = v3212;

    // 0x142a01653: sub rax, r11
    rax = t8;

    // 0x142a01687: mov rsi, r9
    rsi = v3148;

    // 0x142a01695: mov rcx, rsi
    rcx = v3337;

    // 0x142a0169c: mov r8, rsi
    r8 = v3337;

    // 0x142a016e7: mov rcx, r9
    rcx = v3450;

    // 0x142a016ee: mov r8, r9
    r8 = v3450;

    // 0x142a01736: mov rdi, rdx
    rdi = v3556;

    // 0x142a01744: mov rcx, r8
    rcx = v3580;

    // 0x142a0174e: sub rcx, r11
    rcx = t9;

    // 0x142a01751: sub rcx, rax
    rcx = v3595;

    // 0x142a01754: add rax, r11
    rax = v3025;

    // 0x142a01757: imul rcx, r13
    rcx = v3603;

    // 0x142a0176b: mov rbx, r14
    rbx = v2859;

    // 0x142a01786: mov r9, qword ptr [rbp - 0x48]
    r9 = v3023;

    // 0x142a0178a: sub rsi, r9
    rsi = t10;

    // 0x142a01791: add rdx, r15
    rdx = t11;

    // 0x142a01794: mov r14, r15
    r14 = v3067;

    // 0x142a01797: sub rdx, rsi
    rdx = v3664;

    // 0x142a0179a: add rcx, r9
    rcx = t12;

    // 0x142a0179d: add rcx, rsi
    rcx = v3682;

    // 0x142a017a0: imul rdx, r13
    rdx = v3674;

    // 0x142a017a4: mov r9, r13
    r9 = v2902;

    // 0x142a017ab: add rcx, rdx
    rcx = t13;

    // 0x142a017b8: mov r11, qword ptr [rbp - 0x58]
    r11 = v2857;

    // 0x142a017bc: mov rdi, r11
    rdi = v3725;

    // 0x142a017bf: and rdi, rsi
    rdi = t14;

    // 0x142a017c6: lea rdx, [r11 + 4]
    rdx = t15;

    // 0x142a017ca: and rdx, rsi
    rdx = t16;

    // 0x142a017cd: mov r13, r11
    r13 = v3725;

    // 0x142a017d0: shr r13, 0x23
    r13 = t17;

    // 0x142a017db: adc r13d, 0
    r13 = t18;

    // 0x142a017df: shl r13, 0x23
    r13 = t19;

    // 0x142a017e3: or r13, rdx
    r13 = t20;

    // 0x142a017e6: mov r15, r8
    r15 = v3580;

    // 0x142a017e9: sub r15, r13
    r15 = t21;

    // 0x142a017ec: imul r15, r9
    r15 = v3809;

    // 0x142a0187c: mov r11, r9
    r11 = v3966;

    // 0x142a01886: mov rcx, r11
    rcx = v4063;

    // 0x142a0188d: mov rax, r11
    rax = v4063;

    // 0x142a018ab: mov r8, r9
    r8 = v3966;

    // 0x142a018b5: mov rcx, r8
    rcx = v4121;

    // 0x142a018bc: mov r11, r8
    r11 = v4121;

    // 0x142a018c3: shr r11, cl
    r11 = v4136;

    // 0x142a018e7: mov rdi, r9
    rdi = v3966;

    // 0x142a018f1: mov rcx, rdi
    rcx = v4188;

    // 0x142a018f8: mov r11, rdi
    r11 = v4188;

    // 0x142a018ff: shr r11, cl
    r11 = v4203;

    // 0x142a01934: mov rcx, r9
    rcx = v4269;

    // 0x142a0193b: mov rdi, r9
    rdi = v4269;

    // 0x142a0197f: mov r8, rbx
    r8 = v3634;

    // 0x142a019bc: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3556;

    // 0x142a019c0: mov rdx, rbx
    rdx = v4477;

    // 0x142a019c3: mov r9, qword ptr [rbp - 0x10]
    r9 = v2902;

    // 0x142a019c7: or rdx, r9
    rdx = v4481;

    // 0x142a019ca: imul rdx, rcx
    rdx = v4469;

    // 0x142a019e1: add rcx, r14
    rcx = t22;

    // 0x142a019e4: sub rcx, rdx
    rcx = t23;

    // 0x142a019e7: add rax, qword ptr [rbp - 0x48]
    rax = t24;

    // 0x142a019eb: add rax, rdx
    rax = t25;

    // 0x142a019ee: imul rcx, rdi
    rcx = v4521;

    // 0x142a019f2: mov r14, rdi
    r14 = v4511;

    // 0x142a019f9: add rax, rcx
    rax = t26;

    // 0x142a01a0f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2857;

    // 0x142a01a13: lea r8, [rdi + rax]
    r8 = t27;

    // 0x142a01a17: mov rcx, r8
    rcx = v4578;

    // 0x142a01a24: and rcx, rdx
    rcx = t28;

    // 0x142a01a2a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3758;

    // 0x142a01a2e: adc edx, 0
    rdx = t29;

    // 0x142a01a31: shl rdx, 0x23
    rdx = t30;

    // 0x142a01a35: sub rcx, r10
    rcx = t31;

    // 0x142a01a38: add rcx, rdx
    rcx = t32;

    // 0x142a01a3f: mov r10, rbx
    r10 = v4477;

    // 0x142a01a42: shr rdi, 0x25
    rdi = t33;

    // 0x142a01a54: and r8, rdx
    r8 = t34;

    // 0x142a01a5a: mov eax, edi
    rax = t35;

    // 0x142a01a5c: adc eax, 0
    rax = t36;

    // 0x142a01a5f: shl rax, 0x25
    rax = t37;

    // 0x142a01a63: add rcx, rbp
    rcx = v2782;

    // 0x142a01a6d: sub r8, rcx
    r8 = t38;

    // 0x142a01a70: add r8, rax
    r8 = t39;

    // 0x142a01a73: imul r8, r9
    r8 = v4717;

    // 0x142a01a81: sub r9, r8
    r9 = t40;

    // 0x142a01a84: add r8, rcx
    r8 = t41;

    // 0x142a01a87: mov rbx, r13
    rbx = v4572;

    // 0x142a01ab0: imul r9, r14
    r9 = v4739;

    // 0x142a01ac6: mov rbx, r13
    rbx = v4572;

    // 0x142a01b06: mov r12, r13
    r12 = v4572;

    // 0x142a01b09: mov rax, r13
    rax = v4572;

    // 0x142a01bb4: mov r11, qword ptr [rbp - 0x10]
    r11 = v2902;

    // 0x142a01bcd: mov r12, qword ptr [rbp - 0x50]
    r12 = v3634;

    // 0x142a01bd4: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3025;

    // 0x142a01bdb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3023;

    // 0x142a01bdf: sub rdx, rdi
    rdx = t42;

    // 0x142a01be2: add rcx, rdx
    rcx = t43;

    // 0x142a01be5: mov r8, qword ptr [rbp - 0x40]
    r8 = v3049;

    // 0x142a01be9: sub rcx, r8
    rcx = t44;

    // 0x142a01bf6: add rax, rcx
    rax = t45;

    // 0x142a01c06: add rcx, rdx
    rcx = t46;

    // 0x142a01c0d: sub rcx, r8
    rcx = t47;

    // 0x142a01c10: sub rcx, rax
    rcx = v5405;

    // 0x142a01c1d: add rdx, rcx
    rdx = t48;

    // 0x142a01c20: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3100;

    // 0x142a01c27: sub rcx, rax
    rcx = v5431;

    // 0x142a01c2a: add rax, qword ptr [rbp - 8]
    rax = v3129;

    // 0x142a01c2e: imul rdx, r11
    rdx = v5423;

    // 0x142a01c32: mov rbx, r11
    rbx = v5312;

    // 0x142a01c35: sub rcx, rdx
    rcx = t49;

    // 0x142a01c38: add rax, rdx
    rax = t50;

    // 0x142a01c3b: mov r11, qword ptr [rbp - 0x20]
    r11 = v4511;

    // 0x142a01c3f: imul rcx, r11
    rcx = v5455;

    // 0x142a01c47: mov rdx, rdi
    rdx = v5346;

    // 0x142a01c4a: mov r9, rdi
    r9 = v5346;

    // 0x142a01c57: and rdx, r8
    rdx = t51;

    // 0x142a01c79: lea rax, [rdi + rax*8]
    rax = v5511;

    // 0x142a01c8b: mov rcx, r9
    rcx = v5481;

    // 0x142a01c8e: shr rcx, 0x23
    rcx = t52;

    // 0x142a01c92: mov rdi, rsi
    rdi = v5553;

    // 0x142a01c97: add esi, ecx
    rsi = t53;

    // 0x142a01c9d: add rax, r9
    rax = t54;

    // 0x142a01ca0: lea rcx, [rax + rdi]
    rcx = v5595;

    // 0x142a01ca4: and rcx, r8
    rcx = t55;

    // 0x142a01caa: lea rax, [rdi + rax + 0x10]
    rax = t56;

    // 0x142a01cb4: seta dl
    rdx = t57;

    // 0x142a01cb7: mov rcx, r8
    rcx = v5483;

    // 0x142a01cba: and rax, r8
    rax = t58;

    // 0x142a01cc1: adc edx, esi
    rdx = t59;

    // 0x142a01cc3: shl rdx, 0x23
    rdx = t60;

    // 0x142a01cc7: or rdx, rax
    rdx = t61;

    // 0x142a01cd1: sub rax, rdx
    rax = t62;

    // 0x142a01cdb: mov rdi, r10
    rdi = v4637;

    // 0x142a01cf0: mov rsi, r8
    rsi = v5704;

    // 0x142a01cf3: sub rsi, rdx
    rsi = t63;

    // 0x142a01cf6: sub rsi, rax
    rsi = v5708;

    // 0x142a01cf9: mov r9, rbx
    r9 = v5453;

    // 0x142a01cfc: imul rsi, rbx
    rsi = v5716;

    // 0x142a01d07: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2857;

    // 0x142a01d0b: lea rax, [rsi + 0x15c]
    rax = t64;

    // 0x142a01d12: and rax, rcx
    rax = t65;

    // 0x142a01d15: mov rbx, rcx
    rbx = v5626;

    // 0x142a01d1c: mov r10, qword ptr [rbp - 0x38]
    r10 = v3758;

    // 0x142a01d20: mov ecx, r10d
    rcx = t66;

    // 0x142a01d23: adc ecx, 0
    rcx = t67;

    // 0x142a01d26: shl rcx, 0x23
    rcx = t68;

    // 0x142a01d2a: or rcx, rax
    rcx = t69;

    // 0x142a01d32: lea r15, [rsi + rdx]
    r15 = t70;

    // 0x142a01d36: mov rsi, r15
    rsi = v5792;

    // 0x142a01d39: and rsi, rbx
    rsi = t71;

    // 0x142a01d3f: mov eax, r10d
    rax = t72;

    // 0x142a01d42: adc eax, 0
    rax = t73;

    // 0x142a01d45: shl rax, 0x23
    rax = t74;

    // 0x142a01d49: or rax, rsi
    rax = t75;

    // 0x142a01d4c: sub rax, rcx
    rax = t76;

    // 0x142a01d5d: and r15, rsi
    r15 = t77;

    // 0x142a01d63: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4639;

    // 0x142a01d67: adc edx, 0
    rdx = t78;

    // 0x142a01d6a: add rax, rcx
    rax = v5783;

    // 0x142a01d6d: shl rdx, 0x25
    rdx = t79;

    // 0x142a01d71: sub r15, rax
    r15 = t80;

    // 0x142a01d74: add r15, rdx
    r15 = t81;

    // 0x142a01d77: imul r15, r9
    r15 = v5900;

    // 0x142a01d7b: mov rcx, r8
    rcx = v5704;

    // 0x142a01d7e: sub rcx, rax
    rcx = t82;

    // 0x142a01d81: sub rcx, r15
    rcx = t83;

    // 0x142a01d84: add r15, rax
    r15 = t84;

    // 0x142a01d8e: imul rcx, r11
    rcx = v5922;

    // 0x142a01dbc: mov rax, qword ptr [rbp - 0xa8]
    rax = v3419;

    // 0x142a01e2b: mov rsi, r13
    rsi = v5477;

    // 0x142a01e35: mov rcx, rsi
    rcx = v6179;

    // 0x142a01e3c: mov r8, rsi
    r8 = v6179;

    // 0x142a01e53: mov r10, r13
    r10 = v5477;

    // 0x142a01e5d: mov rcx, r10
    rcx = v6226;

    // 0x142a01e64: mov rsi, r10
    rsi = v6226;

    // 0x142a01e86: mov rdi, r13
    rdi = v5477;

    // 0x142a01e90: mov rcx, rdi
    rcx = v6288;

    // 0x142a01e97: mov r10, rdi
    r10 = v6288;

    // 0x142a01ed2: mov r8, r13
    r8 = v5477;

    // 0x142a01edc: mov rcx, r8
    rcx = v6371;

    // 0x142a01ee3: mov r10, r8
    r10 = v6371;

    // 0x142a01f19: mov rdi, r13
    rdi = v5477;

    // 0x142a01f23: mov rcx, rdi
    rcx = v6454;

    // 0x142a01f2a: mov r8, rdi
    r8 = v6454;

    // 0x142a01f45: mov r10, r13
    r10 = v5477;

    // 0x142a01f4f: mov rcx, r10
    rcx = v6505;

    // 0x142a01f56: mov rax, r10
    rax = v6505;

    // 0x142a01f74: mov r10, r13
    r10 = v5477;

    // 0x142a01f7e: mov rcx, r10
    rcx = v6563;

    // 0x142a01f85: mov r12, r10
    r12 = v6563;

    // 0x142a01fc0: mov r10, r13
    r10 = v5477;

    // 0x142a01fca: mov rcx, r10
    rcx = v6646;

    // 0x142a01fd1: mov r12, r10
    r12 = v6646;

    // 0x142a02011: mov r11, qword ptr [rbp - 0x50]
    r11 = v3634;

    // 0x142a02029: mov r10, r8
    r10 = v6751;

    // 0x142a020c5: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5966;

    // 0x142a020d5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2902;

    // 0x142a020ec: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2958;

    // 0x142a02111: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3049;

    // 0x142a02120: sub rax, rsi
    rax = v7166;

    // 0x142a02123: mov r8, rax
    r8 = v7174;

    // 0x142a02126: add rsi, rcx
    rsi = v7152;

    // 0x142a02129: imul r8, rdi
    r8 = v7182;

    // 0x142a02153: mov r9, qword ptr [rbp - 0x20]
    r9 = v4511;

    // 0x142a02157: imul rcx, r9
    rcx = v7223;

    // 0x142a0216a: mov r8, qword ptr [rbp - 0x78]
    r8 = v2997;

    // 0x142a0216e: mov rbx, r8
    rbx = v7274;

    // 0x142a02174: mov r13, r8
    r13 = v7274;

    // 0x142a02185: mov r15, rdx
    r15 = v7301;

    // 0x142a02193: add r15, r10
    r15 = v7314;

    // 0x142a0219d: mov rax, rsi
    rax = v7326;

    // 0x142a021a4: add rax, r15
    rax = v7318;

    // 0x142a021c4: add r12, r12
    r12 = v7365;

    // 0x142a021d1: add rax, r14
    rax = v7380;

    // 0x142a021d4: mov rdi, rax
    rdi = v7382;

    // 0x142a021d7: sub rax, r12
    rax = v7382;

    // 0x142a0221e: mov r8, rcx
    r8 = v7356;

    // 0x142a02272: mov rax, r8
    rax = v7616;

    // 0x142a02292: imul rcx, r9
    rcx = v7654;

    // 0x142a022aa: mov r11, qword ptr [rbp - 0x68]
    r11 = v3148;

    // 0x142a022ae: mov rdx, r11
    rdx = v7697;

    // 0x142a022b8: mov rcx, rdx
    rcx = v7708;

    // 0x142a022bf: mov rsi, rdx
    rsi = v7708;

    // 0x142a022cc: mov r8, rsi
    r8 = v7737;

    // 0x142a022d9: mov r13, qword ptr [rbp - 0x110]
    r13 = v5004;

    // 0x142a022e0: mov rdi, r13
    rdi = v7748;

    // 0x142a022ea: mov rcx, rdi
    rcx = v7759;

    // 0x142a022f1: mov rdx, rdi
    rdx = v7759;

    // 0x142a02303: mov r10, r8
    r10 = v7792;

    // 0x142a0231b: mov rdi, r13
    rdi = v7748;

    // 0x142a02325: mov rcx, rdi
    rcx = v7834;

    // 0x142a0232c: mov rax, rdi
    rax = v7834;

    // 0x142a0234a: mov rdi, r13
    rdi = v7748;

    // 0x142a02354: mov rcx, rdi
    rcx = v7892;

    // 0x142a0235b: mov r8, rdi
    r8 = v7892;

    // 0x142a023ae: mov r8, r13
    r8 = v7748;

    // 0x142a023b8: mov rcx, r8
    rcx = v7998;

    // 0x142a023bf: mov r10, r8
    r10 = v7998;

    // 0x142a023c6: shr r10, cl
    r10 = v8013;

    // 0x142a023e6: mov r10, rdi
    r10 = v8062;

    // 0x142a023f3: mov r8, r13
    r8 = v7748;

    // 0x142a023fd: mov rcx, r8
    rcx = v8077;

    // 0x142a02404: mov r9, r8
    r9 = v8077;

    // 0x142a02411: mov r14, r10
    r14 = v8106;

    // 0x142a0242c: mov rcx, r9
    rcx = v8137;

    // 0x142a0242f: sub rcx, rax
    rcx = v8155;

    // 0x142a0243f: mov rsi, qword ptr [rbp - 8]
    rsi = v5477;

    // 0x142a02454: mov rbx, rsi
    rbx = v8184;

    // 0x142a0245e: mov rcx, rbx
    rcx = v8202;

    // 0x142a02465: mov rdi, rbx
    rdi = v8202;

    // 0x142a02479: mov r12, rsi
    r12 = v8184;

    // 0x142a02483: mov rcx, r12
    rcx = v8242;

    // 0x142a0248a: mov r8, r12
    r8 = v8242;

    // 0x142a024bc: mov rbx, rsi
    rbx = v8184;

    // 0x142a024c6: mov rcx, rbx
    rcx = v8320;

    // 0x142a024cd: mov r15, rbx
    r15 = v8320;

    // 0x142a024d4: shr r15, cl
    r15 = v8335;

    // 0x142a02505: mov rbx, rsi
    rbx = v8184;

    // 0x142a0250f: mov rcx, rbx
    rcx = v8407;

    // 0x142a02516: mov r15, rbx
    r15 = v8407;

    // 0x142a02541: mov r10, rcx
    r10 = v8468;

    // 0x142a02559: mov rcx, rsi
    rcx = v8497;

    // 0x142a02560: mov r9, rsi
    r9 = v8497;

    // 0x142a0257b: add rdx, rax
    rdx = v7967;

    // 0x142a0257e: mov rcx, r9
    rcx = v8537;

    // 0x142a02581: sub rcx, rdx
    rcx = v8563;

    // 0x142a0259f: mov r13, qword ptr [rbp - 0x58]
    r13 = v2857;

    // 0x142a025a3: mov r8, r13
    r8 = v8589;

    // 0x142a025a6: xor r8, rsi
    r8 = t85;

    // 0x142a025a9: imul r8, rsi
    r8 = t86;

    // 0x142a025ad: mov rcx, r8
    rcx = v8600;

    // 0x142a025b0: shr rcx, 0x3c
    rcx = t87;

    // 0x142a025b4: mov rdi, r8
    rdi = v8600;

    // 0x142a025b7: shr rdi, 0x20
    rdi = t88;

    // 0x142a025bb: shr rdi, cl
    rdi = t89;

    // 0x142a025be: add rax, rdx
    rax = v8555;

    // 0x142a025c1: xor rdi, r8
    rdi = t90;

    // 0x142a025c4: imul rdi, rsi
    rdi = t91;

    // 0x142a025d2: mov r8, r13
    r8 = v8589;

    // 0x142a025d5: xor r8, rdx
    r8 = t92;

    // 0x142a025d8: imul r8, rdx
    r8 = t93;

    // 0x142a025dc: mov rcx, r8
    rcx = v8659;

    // 0x142a025df: shr rcx, 0x3c
    rcx = t94;

    // 0x142a025e3: mov rsi, r8
    rsi = v8659;

    // 0x142a025e6: shr rsi, 0x20
    rsi = t95;

    // 0x142a025ea: shr rsi, cl
    rsi = t96;

    // 0x142a025ed: xor rsi, r8
    rsi = t97;

    // 0x142a025f0: imul rsi, rdx
    rsi = t98;

    // 0x142a025f4: xor rdi, rsi
    rdi = t99;

    // 0x142a02601: xor rdx, rdi
    rdx = t100;

    // 0x142a0260e: mov r10, r13
    r10 = v8589;

    // 0x142a02611: xor r10, r8
    r10 = t101;

    // 0x142a02614: imul r10, r8
    r10 = t102;

    // 0x142a02618: mov rcx, r10
    rcx = v8726;

    // 0x142a0261b: shr rcx, 0x3c
    rcx = t103;

    // 0x142a0261f: mov rdi, r10
    rdi = v8726;

    // 0x142a02622: shr rdi, 0x20
    rdi = t104;

    // 0x142a02626: shr rdi, cl
    rdi = t105;

    // 0x142a02629: xor rdi, r10
    rdi = t106;

    // 0x142a0262c: imul rdi, r8
    rdi = t107;

    // 0x142a02630: xor rdi, rsi
    rdi = t108;

    // 0x142a0263d: mov r10, r13
    r10 = v8589;

    // 0x142a02640: xor r10, r8
    r10 = t109;

    // 0x142a02643: imul r10, r8
    r10 = t110;

    // 0x142a02647: mov rcx, r10
    rcx = v8784;

    // 0x142a0264a: shr rcx, 0x3c
    rcx = t111;

    // 0x142a0264e: mov rbx, r10
    rbx = v8784;

    // 0x142a02651: shr rbx, 0x20
    rbx = t112;

    // 0x142a02655: shr rbx, cl
    rbx = t113;

    // 0x142a02662: xor rcx, rdi
    rcx = t114;

    // 0x142a02665: or rcx, rdx
    rcx = t115;

    // 0x142a02668: xor rbx, r10
    rbx = t116;

    // 0x142a0266b: imul rbx, r8
    rbx = t117;

    // 0x142a0266f: xor rbx, rsi
    rbx = t118;

    // 0x142a0267c: xor rdi, rbx
    rdi = t119;

    // 0x142a0267f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3634;

    // 0x142a02683: mov r11, qword ptr [rbp - 0x10]
    r11 = v2902;

    // 0x142a0269b: sub rdx, rax
    rdx = v8878;

    // 0x142a0269e: imul rdx, r8
    rdx = v8880;

    // 0x142a026a5: or rdi, rcx
    rdi = t120;

    // 0x142a026a8: sete r9b
    r9 = t121;

    // 0x142a026b6: mov r8, r13
    r8 = v8589;

    // 0x142a026b9: xor r8, rdi
    r8 = t122;

    // 0x142a026bc: imul r8, rdi
    r8 = t123;

    // 0x142a026c0: mov rcx, r8
    rcx = v8919;

    // 0x142a026c3: shr rcx, 0x3c
    rcx = t124;

    // 0x142a026c7: mov r10, r8
    r10 = v8919;

    // 0x142a026ca: shr r10, 0x20
    r10 = t125;

    // 0x142a026ce: shr r10, cl
    r10 = t126;

    // 0x142a026d1: xor r10, r8
    r10 = t127;

    // 0x142a026d4: imul r10, rdi
    r10 = t128;

    // 0x142a026d8: xor r10, rsi
    r10 = t129;

    // 0x142a026e2: mov rcx, r10
    rcx = v8959;

    // 0x142a026e5: sub rcx, rax
    rcx = v8977;

    // 0x142a026e8: sub rcx, rdx
    rcx = t130;

    // 0x142a026f5: add rsi, rcx
    rsi = t131;

    // 0x142a02702: mov r13, qword ptr [rbp - 8]
    r13 = v5477;

    // 0x142a02706: mov r8, r13
    r8 = v9007;

    // 0x142a02710: mov rcx, r8
    rcx = v9018;

    // 0x142a02717: mov r10, r8
    r10 = v9018;

    // 0x142a0272e: mov rbx, r13
    rbx = v9007;

    // 0x142a02738: mov rcx, rbx
    rcx = v9065;

    // 0x142a0273f: mov r15, rbx
    r15 = v9065;

    // 0x142a02754: mov rdi, r11
    rdi = v8858;

    // 0x142a02757: and r9d, edi
    r9 = t132;

    // 0x142a0275e: imul rsi, r9
    rsi = t133;

    // 0x142a02762: mov r12, rsi
    r12 = v9130;

    // 0x142a02786: mov r8, r13
    r8 = v9007;

    // 0x142a02790: mov rcx, r8
    rcx = v9180;

    // 0x142a02797: mov r15, r8
    r15 = v9180;

    // 0x142a027bb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5659;

    // 0x142a027c2: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5689;

    // 0x142a027c9: lea rcx, [rdi + rcx]
    rcx = v9244;

    // 0x142a027cd: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5726;

    // 0x142a027ed: mov r11, r13
    r11 = v9007;

    // 0x142a027f7: mov rcx, r11
    rcx = v9278;

    // 0x142a027fe: mov r15, r11
    r15 = v9278;

    // 0x142a02808: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5930;

    // 0x142a0280f: mov r9, qword ptr [rbp - 0x158]
    r9 = v5949;

    // 0x142a02848: mov r9, r13
    r9 = v9007;

    // 0x142a02852: mov rcx, r9
    rcx = v9368;

    // 0x142a02859: mov r14, r9
    r14 = v9368;

    // 0x142a02869: mov rsi, r11
    rsi = v9404;

    // 0x142a02881: mov rcx, r14
    rcx = v9435;

    // 0x142a02884: sub rcx, rax
    rcx = v9453;

    // 0x142a0288a: mov r15, r12
    r15 = v9134;

    // 0x142a0288d: sub rcx, r12
    rcx = t134;

    // 0x142a0289a: add rdi, rcx
    rdi = t135;

    // 0x142a028a7: mov r12, qword ptr [rbp - 0x48]
    r12 = v3023;

    // 0x142a028ab: mov r10, r12
    r10 = v9493;

    // 0x142a028ae: xor r10, r9
    r10 = t136;

    // 0x142a028b1: imul r10, r9
    r10 = t137;

    // 0x142a028b5: mov rcx, r10
    rcx = v9504;

    // 0x142a028b8: shr rcx, 0x3c
    rcx = t138;

    // 0x142a028bc: mov r8, r10
    r8 = v9504;

    // 0x142a028bf: shr r8, 0x20
    r8 = t139;

    // 0x142a028c3: shr r8, cl
    r8 = t140;

    // 0x142a028c6: xor r8, r10
    r8 = t141;

    // 0x142a028d3: mov rbx, r12
    rbx = v9493;

    // 0x142a028d6: xor rbx, r11
    rbx = t142;

    // 0x142a028d9: imul rbx, r11
    rbx = t143;

    // 0x142a028dd: mov rcx, rbx
    rcx = v9551;

    // 0x142a028e0: shr rcx, 0x3c
    rcx = t144;

    // 0x142a028e4: mov r10, rbx
    r10 = v9551;

    // 0x142a028e7: shr r10, 0x20
    r10 = t145;

    // 0x142a028eb: shr r10, cl
    r10 = t146;

    // 0x142a028ee: imul r8, r9
    r8 = t147;

    // 0x142a028f2: xor r10, rbx
    r10 = t148;

    // 0x142a028f5: imul r10, r11
    r10 = t149;

    // 0x142a028f9: xor r10, r8
    r10 = t150;

    // 0x142a02906: mov r11, r12
    r11 = v9493;

    // 0x142a02909: xor r11, r9
    r11 = t151;

    // 0x142a0290c: imul r11, r9
    r11 = t152;

    // 0x142a02910: mov rcx, r11
    rcx = v9613;

    // 0x142a02913: shr rcx, 0x3c
    rcx = t153;

    // 0x142a02917: mov rbx, r11
    rbx = v9613;

    // 0x142a0291a: shr rbx, 0x20
    rbx = t154;

    // 0x142a0291e: shr rbx, cl
    rbx = t155;

    // 0x142a0292b: xor rcx, r10
    rcx = t156;

    // 0x142a0292e: xor rbx, r11
    rbx = t157;

    // 0x142a02931: imul rbx, r9
    rbx = t158;

    // 0x142a02935: xor rbx, r8
    rbx = t159;

    // 0x142a02942: xor r11, rbx
    r11 = t160;

    // 0x142a02949: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3634;

    // 0x142a0294f: mov r14, qword ptr [rbp - 0x20]
    r14 = v4511;

    // 0x142a02956: lea r9, [rdx + r15]
    r9 = t161;

    // 0x142a0295a: mov r13, r15
    r13 = v9471;

    // 0x142a0295d: add r9, rax
    r9 = v9695;

    // 0x142a02960: add r9, rdi
    r9 = v9699;

    // 0x142a0296d: sub r10, r9
    r10 = t162;

    // 0x142a02977: imul r10, rbx
    r10 = v9717;

    // 0x142a0297b: or r11, rcx
    r11 = t163;

    // 0x142a0297e: sete bl
    rbx = t164;

    // 0x142a02981: and bl, r14b
    rbx = t165;

    // 0x142a0298e: mov r14, r12
    r14 = v9493;

    // 0x142a02991: xor r14, r11
    r14 = t166;

    // 0x142a02994: imul r14, r11
    r14 = t167;

    // 0x142a02998: mov rcx, r14
    rcx = v9769;

    // 0x142a0299b: shr rcx, 0x3c
    rcx = t168;

    // 0x142a0299f: mov r15, r14
    r15 = v9769;

    // 0x142a029a2: shr r15, 0x20
    r15 = t169;

    // 0x142a029a6: shr r15, cl
    r15 = t170;

    // 0x142a029a9: xor r15, r14
    r15 = t171;

    // 0x142a029ac: imul r15, r11
    r15 = t172;

    // 0x142a029b0: xor r15, r8
    r15 = t173;

    // 0x142a029c6: sete r11b
    r11 = t174;

    // 0x142a029ca: movzx ecx, bl
    rcx = t175;

    // 0x142a029cd: and r11d, ecx
    r11 = t176;

    // 0x142a029d0: mov r15, r11
    r15 = v9835;

    // 0x142a029dd: mov rbx, r12
    rbx = v9493;

    // 0x142a029e0: xor rbx, r11
    rbx = t177;

    // 0x142a029e3: imul rbx, r11
    rbx = t178;

    // 0x142a029e7: mov rcx, rbx
    rcx = v9855;

    // 0x142a029ea: shr rcx, 0x3c
    rcx = t179;

    // 0x142a029ee: mov r14, rbx
    r14 = v9855;

    // 0x142a029f1: shr r14, 0x20
    r14 = t180;

    // 0x142a029f5: shr r14, cl
    r14 = t181;

    // 0x142a029f8: xor r14, rbx
    r14 = t182;

    // 0x142a029fb: imul r14, r11
    r14 = t183;

    // 0x142a029ff: xor r14, r8
    r14 = t184;

    // 0x142a02a09: mov rcx, r14
    rcx = v9895;

    // 0x142a02a0c: sub rcx, rax
    rcx = v9913;

    // 0x142a02a0f: sub rcx, rdx
    rcx = t185;

    // 0x142a02a12: sub rcx, r13
    rcx = t186;

    // 0x142a02a15: sub rcx, rdi
    rcx = v9931;

    // 0x142a02a18: sub rcx, r10
    rcx = t187;

    // 0x142a02a25: add rax, rcx
    rax = t188;

    // 0x142a02a28: add r9, qword ptr [rbp - 0xe8]
    r9 = t189;

    // 0x142a02a2f: add r9, r10
    r9 = t190;

    // 0x142a02a3c: add rcx, r9
    rcx = t191;

    // 0x142a02a3f: imul rax, r15
    rax = t192;

    // 0x142a02a43: add rcx, rax
    rcx = t193;

    // 0x142a02a54: mov r12, rsi
    r12 = v9682;

    // 0x142a02a5a: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2932;

    // 0x142a02a61: sub rcx, rdx
    rcx = t194;

    // 0x142a02a6e: add rax, rcx
    rax = t195;

    // 0x142a02a76: add rax, rdx
    rax = v10025;

    // 0x142a02a83: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2805;

    // 0x142a02a8a: imul r14, rdx
    r14 = t196;

    // 0x142a02a8e: sub rdx, rax
    rdx = t197;

    // 0x142a02a91: mov r13, qword ptr [rbp - 0x108]
    r13 = v8106;

    // 0x142a02aa6: mov r9, qword ptr [rbp - 8]
    r9 = v5477;

    // 0x142a02aae: sub rcx, rax
    rcx = t198;

    // 0x142a02ab1: sub rcx, rdx
    rcx = v10087;

    // 0x142a02ac6: sub rdi, rax
    rdi = t199;

    // 0x142a02ac9: sub rdi, rdx
    rdi = v10116;

    // 0x142a02acc: sub rdi, rcx
    rdi = v10124;

    // 0x142a02ad9: add rsi, rdi
    rsi = t200;

    // 0x142a02ae9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2958;

    // 0x142a02aed: sub rdi, rax
    rdi = t201;

    // 0x142a02af0: add rdi, r8
    rdi = t202;

    // 0x142a02af3: sub r14, rax
    r14 = t203;

    // 0x142a02b04: sub r8, rax
    r8 = t204;

    // 0x142a02b07: add rax, rdx
    rax = v10049;

    // 0x142a02b0a: sub r14, rdx
    r14 = v10177;

    // 0x142a02b0d: sub r8, rdx
    r8 = v10191;

    // 0x142a02b10: sub rdi, rdx
    rdi = v10169;

    // 0x142a02b13: add rax, rcx
    rax = v10199;

    // 0x142a02b16: sub r14, rcx
    r14 = v10207;

    // 0x142a02b19: sub r8, rcx
    r8 = v10215;

    // 0x142a02b1c: sub rdi, rcx
    rdi = v10223;

    // 0x142a02b1f: mov r10, qword ptr [rbp - 0x100]
    r10 = v8860;

    // 0x142a02b26: imul rsi, r10
    rsi = v10142;

    // 0x142a02b2a: add rax, rsi
    rax = t205;

    // 0x142a02b2d: sub r14, rsi
    r14 = t206;

    // 0x142a02b30: sub r8, rsi
    r8 = t207;

    // 0x142a02b33: sub rdi, rsi
    rdi = t208;

    // 0x142a02b36: mov rcx, r14
    rcx = v10277;

    // 0x142a02b39: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9112;

    // 0x142a02b3d: imul rcx, rsi
    rcx = t209;

    // 0x142a02b41: sub r8, rcx
    r8 = t210;

    // 0x142a02b44: mov r11, qword ptr [rbp - 0x70]
    r11 = v9404;

    // 0x142a02b4c: sub rdi, rcx
    rdi = t211;

    // 0x142a02b4f: add rcx, r8
    rcx = v10305;

    // 0x142a02b52: sub rdi, r8
    rdi = v10323;

    // 0x142a02b5f: add rdx, rdi
    rdx = t212;

    // 0x142a02b62: add rax, rcx
    rax = t213;

    // 0x142a02b65: sub r14, rcx
    r14 = t214;

    // 0x142a02b68: mov r9, qword ptr [rbp - 0x10]
    r9 = v9725;

    // 0x142a02b6c: imul rdx, r9
    rdx = v10349;

    // 0x142a02b70: add rax, rdx
    rax = t215;

    // 0x142a02b73: sub r14, rdx
    r14 = t216;

    // 0x142a02b76: imul r14, r15
    r14 = t217;

    // 0x142a02b7a: add r14, rax
    r14 = t218;

    // 0x142a02b84: mov rax, qword ptr [rbp - 0x58]
    rax = v2857;

    // 0x142a02b88: add rax, 8
    rax = t219;

    // 0x142a02b96: and rax, rcx
    rax = t220;

    // 0x142a02b9d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3758;

    // 0x142a02ba1: adc edx, 0
    rdx = t221;

    // 0x142a02bae: mov r8, qword ptr [rbp - 0x150]
    r8 = v7253;

    // 0x142a02bb5: mov r14, qword ptr [rbp - 0x148]
    r14 = v7676;

    // 0x142a02bc0: shl rdx, 0x23
    rdx = t222;

    // 0x142a02bc4: or rdx, rax
    rdx = t223;

    // 0x142a02bc7: mov rax, qword ptr [rbp - 0x80]
    rax = v2818;

    // 0x142a02bcb: sub rax, rdx
    rax = t224;

    // 0x142a02bce: or rsi, r10
    rsi = t225;

    // 0x142a02bd1: mov r10, r9
    r10 = v10373;

    // 0x142a02bd4: mov rbx, r9
    rbx = v10373;

    // 0x142a02bd7: or r10, r15
    r10 = t226;

    // 0x142a02bde: or r10, rsi
    r10 = t227;

    // 0x142a02be1: mov r14, rsi
    r14 = v10497;

    // 0x142a02be8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3556;

    // 0x142a02bec: or r10, rcx
    r10 = v10526;

    // 0x142a02bef: or r10, r13
    r10 = v10548;

    // 0x142a02bf2: or r10, r11
    r10 = v10555;

    // 0x142a02bf5: mov r8, qword ptr [rbp - 0x68]
    r8 = v8468;

    // 0x142a02bf9: or r10, r8
    r10 = v10562;

    // 0x142a02bfc: imul rax, r10
    rax = t228;

    // 0x142a02c00: add rax, rdx
    rax = t229;

    // 0x142a02c07: mov rax, qword ptr [rbp - 0x88]
    rax = v2831;

    // 0x142a02c0e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9252;

    // 0x142a02c18: imul rax, r10
    rax = t230;

    // 0x142a02c23: add rax, rdx
    rax = t231;

    // 0x142a02c42: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2844;

    // 0x142a02c49: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5004;

    // 0x142a02c50: sub rsi, rdi
    rsi = t232;

    // 0x142a02c53: mov rax, r14
    rax = v10533;

    // 0x142a02c56: or rax, rcx
    rax = v10687;

    // 0x142a02c59: mov r14, rcx
    r14 = v10546;

    // 0x142a02c5c: or rax, r13
    rax = v10689;

    // 0x142a02c5f: mov r12, r13
    r12 = v10073;

    // 0x142a02c62: or rax, r11
    rax = v10698;

    // 0x142a02c65: or rax, r8
    rax = v10707;

    // 0x142a02c68: imul rax, rsi
    rax = t233;

    // 0x142a02c6c: mov rcx, r9
    rcx = v10656;

    // 0x142a02c72: sub rcx, rax
    rcx = t234;

    // 0x142a02c7f: add rdx, rcx
    rdx = t235;

    // 0x142a02c82: mov rcx, rsi
    rcx = v10679;

    // 0x142a02c85: sub rcx, rax
    rcx = t236;

    // 0x142a02c88: add rax, rdi
    rax = t237;

    // 0x142a02c8b: imul rdx, rbx
    rdx = v10745;

    // 0x142a02c8f: add rax, rdx
    rax = t238;

    // 0x142a02c92: sub rcx, rdx
    rcx = t239;

    // 0x142a02c95: imul rcx, r15
    rcx = t240;

    // 0x142a02c99: add rcx, rax
    rcx = t241;

    // 0x142a02ca3: mov rax, qword ptr [rbp - 0x90]
    rax = v2984;

    // 0x142a02caa: sub rax, rdi
    rax = t242;

    // 0x142a02cad: imul rax, r10
    rax = t243;

    // 0x142a02cb1: add rax, rdi
    rax = t244;

    // 0x142a02cbb: mov rax, qword ptr [rbp - 0x160]
    rax = v5994;

    // 0x142a02cc9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5966;

    // 0x142a02cef: mov r9, qword ptr [rbp - 8]
    r9 = v5477;

    // 0x142a02cf3: mov rdx, r9
    rdx = v10879;

    // 0x142a02cfd: mov rcx, rdx
    rcx = v10890;

    // 0x142a02d04: mov rsi, rdx
    rsi = v10890;

    // 0x142a02d1a: mov rsi, r9
    rsi = v10879;

    // 0x142a02d24: mov rcx, rsi
    rcx = v10937;

    // 0x142a02d2b: mov rdi, rsi
    rdi = v10937;

    // 0x142a02d68: mov rdx, r9
    rdx = v10879;

    // 0x142a02d76: add r10, r9
    r10 = v10879;

    // 0x142a02d7d: mov r13, r10
    r13 = v11056;

    // 0x142a02d83: mov r14, qword ptr [rbp - 0x78]
    r14 = v2997;

    // 0x142a02d8a: mov r11, r12
    r11 = v10705;

    // 0x142a02d91: mov r12, r13
    r12 = v11077;

    // 0x142a02d94: sub r12, r11
    r12 = v11101;

    // 0x142a02dd6: mov rdx, r8
    rdx = v11159;

    // 0x142a02de0: mov rcx, rdx
    rcx = v11223;

    // 0x142a02de7: mov r9, rdx
    r9 = v11223;

    // 0x142a02dee: shr r9, cl
    r9 = v11238;

    // 0x142a02e08: mov rsi, r8
    rsi = v11159;

    // 0x142a02e12: mov rcx, rsi
    rcx = v11288;

    // 0x142a02e19: mov rax, rsi
    rax = v11288;

    // 0x142a02e37: mov rdi, r8
    rdi = v11159;

    // 0x142a02e41: mov rcx, rdi
    rcx = v11346;

    // 0x142a02e48: mov rsi, rdi
    rsi = v11346;

    // 0x142a02e84: mov rcx, r8
    rcx = v11413;

    // 0x142a02e8b: mov rdi, r8
    rdi = v11413;

    // 0x142a02ebf: mov r8, qword ptr [rbp - 0x120]
    r8 = v2673;

    // 0x142a02ec6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9995;

    // 0x142a02ecd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10399;

    // 0x142a02ed8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10582;

    // 0x142a02ee0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10628;

    // 0x142a02eeb: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10795;

    // 0x142a02ef6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10828;

    // 0x142a02f33: mov rcx, qword ptr [rbp - 0x190]
    rcx = v7034;

    // 0x142a02f3a: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6751;

    // 0x142a02f4c: mov r9, qword ptr [rbp - 0x68]
    r9 = v8468;

    // 0x142a02f66: sub r13, rsi
    r13 = v11077;

    // 0x142a02f6c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2997;

    // 0x142a02f74: sub r14, rsi
    r14 = v11087;

    // 0x142a02f77: add rdi, r12
    rdi = v11103;

    // 0x142a02f81: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8860;

    // 0x142a02f88: imul r13, rdx
    r13 = v11676;

    // 0x142a02f8f: sub rdi, rax
    rdi = v11720;

    // 0x142a02f92: mov rcx, rdi
    rcx = v11728;

    // 0x142a02f95: imul rcx, qword ptr [rbp - 0x40]
    rcx = t245;

    // 0x142a02f9d: sub r14, rcx
    r14 = t246;

    // 0x142a02fa8: sub r12, rax
    r12 = v11762;

    // 0x142a02fab: sub r12, rcx
    r12 = t247;

    // 0x142a02fae: sub r12, r14
    r12 = v11778;

    // 0x142a02fb1: add r14, rcx
    r14 = v11738;

    // 0x142a02fb4: add r11, qword ptr [rbp - 0x28]
    r11 = v11056;

    // 0x142a02fb8: add r11, rax
    r11 = v11802;

    // 0x142a02fbe: mov rax, rdi
    rax = v11728;

    // 0x142a02fc1: sub rax, r14
    rax = t248;

    // 0x142a02fc4: add r11, r14
    r11 = t249;

    // 0x142a02fc7: imul r12, qword ptr [rbp - 0x10]
    r12 = v11786;

    // 0x142a02fcc: sub rax, r12
    rax = t250;

    // 0x142a02fcf: add r11, r12
    r11 = t251;

    // 0x142a02fd2: imul rax, qword ptr [rbp - 0x20]
    rax = t252;

    // 0x142a02fd7: add r11, rax
    r11 = t253;

    // 0x142a02fe1: mov rax, qword ptr [rbp - 0x198]
    rax = v3010;

    // 0x142a02fe8: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2932;

    // 0x142a02fef: sub rax, rcx
    rax = t254;

    // 0x142a02ff2: imul rax, qword ptr [rbp - 0xe0]
    rax = t255;

    // 0x142a02ffa: add rax, rcx
    rax = t256;

    // 0x142a03004: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3419;

    // 0x142a0300b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8106;

    // 0x142a03012: or rcx, rsi
    rcx = v11922;

    // 0x142a0301c: or rcx, qword ptr [rbp - 0x138]
    rcx = v11933;

    // 0x142a0302d: mov rax, qword ptr [rbp - 0x128]
    rax = v3025;

    // 0x142a03034: imul rdi, rax
    rdi = t257;

    // 0x142a03046: imul rdi, rax
    rdi = t258;

    // 0x142a03054: imul r13, rax
    r13 = t259;

    // 0x142a03062: add rdi, rax
    rdi = t260;

    // 0x142a0306c: or rcx, r9
    rcx = v11940;

    // 0x142a0306f: imul rcx, rdi
    rcx = v11980;

    // 0x142a0307a: sub r13, rcx
    r13 = t261;

    // 0x142a03087: add rcx, r13
    rcx = t262;

    // 0x142a0308a: imul rcx, rdx
    rcx = v12031;

    // 0x142a03095: sub r13, rcx
    r13 = t263;

    // 0x142a03098: add r13, rax
    r13 = t264;

    // 0x142a030a9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7792;

    // 0x142a030ad: mov rax, qword ptr [rbp - 0x180]
    rax = v8137;

    // 0x142a030ce: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3027;

    // 0x142a030d5: imul r8, r10
    r8 = t265;

    // 0x142a030e3: imul r15, r10
    r15 = t266;

    // 0x142a030e7: sub r10, rbx
    r10 = t267;

    // 0x142a030f4: add r10, rax
    r10 = t268;

    // 0x142a030f7: mov rcx, rsi
    rcx = v11924;

    // 0x142a030fe: mov rdx, r11
    rdx = v12135;

    // 0x142a0310f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3556;

    // 0x142a03121: add r14, r11
    r14 = v12160;

    // 0x142a0312c: or rcx, rsi
    rcx = v12154;

    // 0x142a03133: add rbx, rcx
    rbx = v12072;

    // 0x142a0313d: add r8, rax
    r8 = t269;

    // 0x142a03144: add rcx, r8
    rcx = v12231;

    // 0x142a03147: sub r10, rcx
    r10 = v12125;

    // 0x142a0314a: add r15, rax
    r15 = t270;

    // 0x142a0314d: lea rax, [rdi + rdx]
    rax = v12079;

    // 0x142a03151: mov rcx, qword ptr [rbp - 0x178]
    rcx = v8537;

    // 0x142a0316c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2792;

    // 0x142a03177: add rdi, r12
    rdi = v12287;

    // 0x142a03187: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9435;

    // 0x142a03191: mov rdx, rbx
    rdx = v12299;

    // 0x142a03194: mov rax, qword ptr [rbp - 0x38]
    rax = v10497;

    // 0x142a03198: imul rdx, rax
    rdx = t271;

    // 0x142a031a0: sub rcx, r12
    rcx = v12309;

    // 0x142a031a3: sub rcx, rdx
    rcx = t272;

    // 0x142a031b0: add rdi, rcx
    rdi = t273;

    // 0x142a031b3: sub r11, r14
    r11 = v12156;

    // 0x142a031c0: lea rcx, [r11 + rdx]
    rcx = v12370;

    // 0x142a031cf: mov r9, r10
    r9 = v12243;

    // 0x142a031d2: imul r9, rax
    r9 = t274;

    // 0x142a031d6: sub r11, rcx
    r11 = v12362;

    // 0x142a031e3: add rcx, r11
    rcx = v12403;

    // 0x142a031e6: imul rcx, rax
    rcx = t275;

    // 0x142a031ea: mov rsi, rcx
    rsi = v12413;

    // 0x142a031f1: mov r14, r13
    r14 = v12062;

    // 0x142a031f4: imul r14, qword ptr [rbp - 0x40]
    r14 = t276;

    // 0x142a031f9: sub r15, r8
    r15 = v12251;

    // 0x142a031fc: sub r15, r9
    r15 = t277;

    // 0x142a031ff: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9404;

    // 0x142a0320f: mov rax, qword ptr [rbp - 0x18]
    rax = v3556;

    // 0x142a03217: sub r11, rsi
    r11 = t278;

    // 0x142a0321a: add rdx, r11
    rdx = t279;

    // 0x142a03225: or rcx, qword ptr [rbp - 0x10]
    rcx = v9725;

    // 0x142a03229: mov r15, qword ptr [rbp - 0x90]
    r15 = v11980;

    // 0x142a03230: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12006;

    // 0x142a03237: sub r15, rdx
    r15 = t280;

    // 0x142a0323a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v12039;

    // 0x142a03241: sub r15, rsi
    r15 = t281;

    // 0x142a03244: sub r15, r14
    r15 = t282;

    // 0x142a03247: imul r15, rcx
    r15 = v12539;

    // 0x142a0324b: add rdx, qword ptr [rbp - 8]
    rdx = t283;

    // 0x142a0324f: add rdx, rsi
    rdx = t284;

    // 0x142a03252: sub r13, r14
    r13 = t285;

    // 0x142a03255: add rdx, r14
    rdx = t286;

    // 0x142a03258: sub r13, r15
    r13 = t287;

    // 0x142a0325b: add rdx, r15
    rdx = t288;

    // 0x142a03268: add rcx, rdx
    rcx = t289;

    // 0x142a0326b: mov r14, qword ptr [rbp - 0x20]
    r14 = v9842;

    // 0x142a0326f: imul r13, r14
    r13 = t290;

    // 0x142a03273: add rcx, r13
    rcx = t291;

    // 0x142a03276: mov r15, qword ptr [rbp - 0x120]
    r15 = v2673;

    // 0x142a03284: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10656;

    // 0x142a03288: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12196;

    // 0x142a0328f: sub rcx, r8
    rcx = v12640;

    // 0x142a03292: sub rcx, r9
    rcx = t292;

    // 0x142a03295: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12454;

    // 0x142a03299: sub rcx, rsi
    rcx = v12656;

    // 0x142a0329c: mov r13, rcx
    r13 = v12666;

    // 0x142a032a9: add rcx, r13
    rcx = t293;

    // 0x142a032ac: add r8, rdx
    r8 = v12638;

    // 0x142a032af: sub r10, r9
    r10 = t294;

    // 0x142a032b2: add r8, r9
    r8 = t295;

    // 0x142a032b5: sub r10, rsi
    r10 = v12694;

    // 0x142a032b8: add r8, rsi
    r8 = v12702;

    // 0x142a032bb: mov r13, qword ptr [rbp - 0x10]
    r13 = v9725;

    // 0x142a032bf: imul rcx, r13
    rcx = v12678;

    // 0x142a032c3: sub r10, rcx
    r10 = t296;

    // 0x142a032c6: add r8, rcx
    r8 = t297;

    // 0x142a032d3: add rcx, r8
    rcx = t298;

    // 0x142a032d6: imul r10, r14
    r10 = t299;

    // 0x142a032da: add rcx, r10
    rcx = t300;

    // 0x142a032e4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2792;

    // 0x142a032eb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7792;

    // 0x142a032f2: add rcx, qword ptr [rbp - 0x78]
    rcx = v12785;

    // 0x142a032f6: add rcx, r12
    rcx = v12793;

    // 0x142a032f9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12321;

    // 0x142a032fd: sub rbx, rdx
    rbx = t301;

    // 0x142a03300: add rcx, rdx
    rcx = t302;

    // 0x142a03303: sub rbx, rdi
    rbx = v12811;

    // 0x142a03306: add rcx, rdi
    rcx = v12819;

    // 0x142a03309: mov rdx, rcx
    rdx = v12835;

    // 0x142a03316: add rcx, rdx
    rcx = t303;

    // 0x142a03319: imul rbx, r14
    rbx = t304;

    // 0x142a0331d: add rcx, rbx
    rcx = t305;

    // 0x142a03331: add rcx, qword ptr [rbp - 0x168]
    rcx = t306;

    // 0x142a03338: imul rcx, qword ptr [rbp - 0x40]
    rcx = t307;

    // 0x142a0333d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9895;

    // 0x142a03344: sub rsi, rcx
    rsi = t308;

    // 0x142a03351: add rdx, rsi
    rdx = t309;

    // 0x142a03354: add rcx, r8
    rcx = t310;

    // 0x142a03361: add rsi, rcx
    rsi = t311;

    // 0x142a03364: imul rdx, r14
    rdx = t312;

    // 0x142a03368: add rsi, rdx
    rsi = t313;

    // 0x142a03372: mov rdi, qword ptr [rbp - 0x18]
    rdi = v12495;

    // 0x142a03376: sub r11, rdi
    r11 = v12479;

    // 0x142a03383: add rcx, r11
    rcx = t314;

    // 0x142a03386: imul rcx, r13
    rcx = v12965;

    // 0x142a0338a: sub r11, rcx
    r11 = t315;

    // 0x142a03397: add r11, rsi
    r11 = t316;

    // 0x142a0339a: imul r11, r14
    r11 = t317;

    // 0x142a0339e: add rax, qword ptr [rbp - 0x140]
    rax = v2971;

    // 0x142a033a5: add rax, qword ptr [rbp - 0x50]
    rax = v12999;

    // 0x142a033a9: add rax, qword ptr [rbp - 0x88]
    rax = v13007;

    // 0x142a033b0: add rax, qword ptr [rbp - 0x80]
    rax = t318;

    // 0x142a033b4: add rax, rdi
    rax = v13023;

    // 0x142a033b7: add rax, rcx
    rax = t319;

    // 0x142a033ba: add rax, r11
    rax = t320;

    // 0x142a033c7: add rcx, rax
    rcx = t321;

    // 0x142a033ca: add rcx, qword ptr [rbp - 0x48]
    rcx = t322;

    // 0x142a033ce: mov r12, r15
    r12 = v12623;

    // 0x142a033d8: pop rbp
    rbp = v2057;

    // 0x1403c19e0: mov rsp, r12
    rsp = v13073;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11507;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11520;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11533;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11546;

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
    r9 = v11559;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11868;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11903;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12615;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12762;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c19f0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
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
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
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
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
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
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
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
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t372;
    *(uint8_t*)0x7fff001fef46 = t373;
    *(uint8_t*)0x7fff001fef45 = t374;
    *(uint8_t*)0x7fff001fef44 = t375;
    *(uint8_t*)0x7fff001fef43 = t376;
    *(uint8_t*)0x7fff001fef42 = t377;
    *(uint8_t*)0x7fff001fef41 = t378;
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
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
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
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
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

    // 0x14039f3b1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14009b75a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14009b76b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a0147f: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a0148e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xdd;
    *(uint8_t*)0x7fff001fed4e = 0x2b;
    *(uint8_t*)0x7fff001fed4d = 0x3c;
    *(uint8_t*)0x7fff001fed4c = 0x94;
    *(uint8_t*)0x7fff001fed4b = 0x30;
    *(uint8_t*)0x7fff001fed4a = 0xdc;
    *(uint8_t*)0x7fff001fed49 = 0x7f;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x142a0149a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t407;
    *(uint8_t*)0x7fff001fed56 = t408;
    *(uint8_t*)0x7fff001fed55 = t409;
    *(uint8_t*)0x7fff001fed54 = t410;
    *(uint8_t*)0x7fff001fed53 = t411;
    *(uint8_t*)0x7fff001fed52 = t412;
    *(uint8_t*)0x7fff001fed51 = t413;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x142a014a6: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t414;
    *(uint8_t*)0x7fff001fedb6 = t415;
    *(uint8_t*)0x7fff001fedb5 = t416;
    *(uint8_t*)0x7fff001fedb4 = t417;
    *(uint8_t*)0x7fff001fedb3 = t418;
    *(uint8_t*)0x7fff001fedb2 = t419;
    *(uint8_t*)0x7fff001fedb1 = t420;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x142a014af: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x142a014bb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t421;
    *(uint8_t*)0x7fff001fed9e = t422;
    *(uint8_t*)0x7fff001fed9d = t423;
    *(uint8_t*)0x7fff001fed9c = t424;
    *(uint8_t*)0x7fff001fed9b = t425;
    *(uint8_t*)0x7fff001fed9a = t426;
    *(uint8_t*)0x7fff001fed99 = t427;
    *(uint64_t*)0x7fff001fed98 = v2844;

    // 0x142a014dc: cmp r14, rax
    *(bytes<0>*)<sym> = 0x956ebc836ca2f164;

    // 0x142a014f4: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t428;
    *(uint8_t*)0x7fff001fedde = t429;
    *(uint8_t*)0x7fff001feddd = t430;
    *(uint8_t*)0x7fff001feddc = t431;
    *(uint8_t*)0x7fff001feddb = t432;
    *(uint8_t*)0x7fff001fedda = t433;
    *(uint8_t*)0x7fff001fedd9 = t434;
    *(uint64_t*)0x7fff001fedd8 = v2857;

    // 0x142a0152a: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t435;
    *(uint8_t*)0x7fff001fed1e = t436;
    *(uint8_t*)0x7fff001fed1d = t437;
    *(uint8_t*)0x7fff001fed1c = t438;
    *(uint8_t*)0x7fff001fed1b = t439;
    *(uint8_t*)0x7fff001fed1a = t440;
    *(uint8_t*)0x7fff001fed19 = t441;
    *(uint64_t*)0x7fff001fed18 = v2932;

    // 0x142a0153f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2958;

    // 0x142a0154b: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v2971;

    // 0x142a0155a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t442;
    *(uint8_t*)0x7fff001feda6 = t443;
    *(uint8_t*)0x7fff001feda5 = t444;
    *(uint8_t*)0x7fff001feda4 = t445;
    *(uint8_t*)0x7fff001feda3 = t446;
    *(uint8_t*)0x7fff001feda2 = t447;
    *(uint8_t*)0x7fff001feda1 = t448;
    *(uint64_t*)0x7fff001feda0 = v2984;

    // 0x142a01569: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2997;

    // 0x142a01575: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t449;
    *(uint8_t*)0x7fff001fec9e = t450;
    *(uint8_t*)0x7fff001fec9d = t451;
    *(uint8_t*)0x7fff001fec9c = t452;
    *(uint8_t*)0x7fff001fec9b = t453;
    *(uint8_t*)0x7fff001fec9a = t454;
    *(uint8_t*)0x7fff001fec99 = t455;
    *(uint64_t*)0x7fff001fec98 = v3010;

    // 0x142a01594: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t456;
    *(uint8_t*)0x7fff001fec96 = t457;
    *(uint8_t*)0x7fff001fec95 = t458;
    *(uint8_t*)0x7fff001fec94 = t459;
    *(uint8_t*)0x7fff001fec93 = t460;
    *(uint8_t*)0x7fff001fec92 = t461;
    *(uint8_t*)0x7fff001fec91 = t462;
    *(uint64_t*)0x7fff001fec90 = v3027;

    // 0x142a015ac: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t463;
    *(uint8_t*)0x7fff001fedee = t464;
    *(uint8_t*)0x7fff001feded = t465;
    *(uint8_t*)0x7fff001fedec = t466;
    *(uint8_t*)0x7fff001fedeb = t467;
    *(uint8_t*)0x7fff001fedea = t468;
    *(uint8_t*)0x7fff001fede9 = t469;
    *(uint64_t*)0x7fff001fede8 = v3023;

    // 0x142a015bc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3049;

    // 0x142a015cd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t470;
    *(uint8_t*)0x7fff001fed96 = t471;
    *(uint8_t*)0x7fff001fed95 = t472;
    *(uint8_t*)0x7fff001fed94 = t473;
    *(uint8_t*)0x7fff001fed93 = t474;
    *(uint8_t*)0x7fff001fed92 = t475;
    *(uint8_t*)0x7fff001fed91 = t476;
    *(uint64_t*)0x7fff001fed90 = v3100;

    // 0x142a015ec: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t477;
    *(uint8_t*)0x7fff001fee2e = t478;
    *(uint8_t*)0x7fff001fee2d = t479;
    *(uint8_t*)0x7fff001fee2c = t480;
    *(uint8_t*)0x7fff001fee2b = t481;
    *(uint8_t*)0x7fff001fee2a = t482;
    *(uint8_t*)0x7fff001fee29 = t483;
    *(uint64_t*)0x7fff001fee28 = v3129;

    // 0x142a01668: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xaf42af86fd21dc59;

    // 0x142a0166e: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3293;

    // 0x142a01679: mov dword ptr [rbp - 0x60], r10d
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142a0168a: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3148;

    // 0x142a016b0: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3197;

    // 0x142a016c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd5a5b4c7b37c3ac7;

    // 0x142a016c8: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3419;

    // 0x142a016d3: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142a01713: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x142a0171d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2a836e73014148a3;

    // 0x142a01724: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3541;

    // 0x142a01739: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3556;

    // 0x142a01747: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t484;
    *(uint8_t*)0x7fff001fed0e = t485;
    *(uint8_t*)0x7fff001fed0d = t486;
    *(uint8_t*)0x7fff001fed0c = t487;
    *(uint8_t*)0x7fff001fed0b = t488;
    *(uint8_t*)0x7fff001fed0a = t489;
    *(uint8_t*)0x7fff001fed09 = t490;
    *(uint64_t*)0x7fff001fed08 = v3025;

    // 0x142a017a7: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2902;

    // 0x142a017c2: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t491;
    *(uint8_t*)0x7fff001fee06 = t492;
    *(uint8_t*)0x7fff001fee05 = t493;
    *(uint8_t*)0x7fff001fee04 = t494;
    *(uint8_t*)0x7fff001fee03 = t495;
    *(uint8_t*)0x7fff001fee02 = t496;
    *(uint8_t*)0x7fff001fee01 = t497;
    *(uint64_t*)0x7fff001fee00 = v3729;

    // 0x142a017d4: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t498;
    *(uint8_t*)0x7fff001fedfe = t499;
    *(uint8_t*)0x7fff001fedfd = t500;
    *(uint8_t*)0x7fff001fedfc = t501;
    *(uint8_t*)0x7fff001fedfb = t502;
    *(uint8_t*)0x7fff001fedfa = t503;
    *(uint8_t*)0x7fff001fedf9 = t504;
    *(uint64_t*)0x7fff001fedf8 = v3758;

    // 0x142a017d8: cmp rdx, rdi
    *(bytes<0>*)<sym> = t505;

    // 0x142a017db: adc r13d, 0
    *(bytes<0>*)<sym> = t506;

    // 0x142a0181e: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfff46269;

    // 0x142a01826: test edx, edx
    *(bytes<0>*)<sym> = 0xffffe;

    // 0x142a0182c: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x2;

    // 0x142a01833: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x142a01866: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x2;

    // 0x142a0195b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2dd8a13391e115bf;

    // 0x142a01982: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3634;

    // 0x142a019da: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x4e94c3c716ed6340;

    // 0x142a019f5: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4511;

    // 0x142a01a27: cmp rcx, rax
    *(bytes<0>*)<sym> = t507;

    // 0x142a01a2e: adc edx, 0
    *(bytes<0>*)<sym> = t508;

    // 0x142a01a46: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t509;
    *(uint8_t*)0x7fff001fedd6 = t510;
    *(uint8_t*)0x7fff001fedd5 = t511;
    *(uint8_t*)0x7fff001fedd4 = t512;
    *(uint8_t*)0x7fff001fedd3 = t513;
    *(uint8_t*)0x7fff001fedd2 = t514;
    *(uint8_t*)0x7fff001fedd1 = t515;
    *(uint64_t*)0x7fff001fedd0 = v4639;

    // 0x142a01a57: cmp r8, rax
    *(bytes<0>*)<sym> = t516;

    // 0x142a01a5a: mov eax, edi
    *(bytes<0>*)<sym> = t517;

    // 0x142a01a5c: adc eax, 0
    *(bytes<0>*)<sym> = t518;

    // 0x142a01ad7: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0xfff10000;

    // 0x142a01ade: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a01af0: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a01af6: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x2;

    // 0x142a01b6b: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5004;

    // 0x142a01b7a: cmp cx, si
    *(bytes<0>*)<sym> = 0x8002;

    // 0x142a01b80: cmp si, dx
    *(bytes<0>*)<sym> = 0x7ffe;

    // 0x142a01b8f: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a01b99: cmp r13w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a01c82: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a01c97: add esi, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x142a01ca7: cmp rdx, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x142a01cbd: cmp rax, 0x10
    *(bytes<0>*)<sym> = t521;

    // 0x142a01cc1: adc edx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x142a01cd4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t523;
    *(uint8_t*)0x7fff001fed5e = t524;
    *(uint8_t*)0x7fff001fed5d = t525;
    *(uint8_t*)0x7fff001fed5c = t526;
    *(uint8_t*)0x7fff001fed5b = t527;
    *(uint8_t*)0x7fff001fed5a = t528;
    *(uint8_t*)0x7fff001fed59 = t529;
    *(uint64_t*)0x7fff001fed58 = v5659;

    // 0x142a01ce2: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5689;

    // 0x142a01d00: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t530;
    *(uint8_t*)0x7fff001fed6e = t531;
    *(uint8_t*)0x7fff001fed6d = t532;
    *(uint8_t*)0x7fff001fed6c = t533;
    *(uint8_t*)0x7fff001fed6b = t534;
    *(uint8_t*)0x7fff001fed6a = t535;
    *(uint8_t*)0x7fff001fed69 = t536;
    *(uint64_t*)0x7fff001fed68 = v5726;

    // 0x142a01d18: cmp rax, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t537;

    // 0x142a01d20: mov ecx, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x142a01d23: adc ecx, 0
    *(bytes<0>*)<sym> = t539;

    // 0x142a01d3c: cmp rsi, rdx
    *(bytes<0>*)<sym> = t540;

    // 0x142a01d3f: mov eax, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x142a01d42: adc eax, 0
    *(bytes<0>*)<sym> = t541;

    // 0x142a01d60: cmp r15, rdx
    *(bytes<0>*)<sym> = t542;

    // 0x142a01d67: adc edx, 0
    *(bytes<0>*)<sym> = t543;

    // 0x142a01d87: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t544;
    *(uint8_t*)0x7fff001fed76 = t545;
    *(uint8_t*)0x7fff001fed75 = t546;
    *(uint8_t*)0x7fff001fed74 = t547;
    *(uint8_t*)0x7fff001fed73 = t548;
    *(uint8_t*)0x7fff001fed72 = t549;
    *(uint8_t*)0x7fff001fed71 = t550;
    *(uint64_t*)0x7fff001fed70 = v5930;

    // 0x142a01d92: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t551;
    *(uint8_t*)0x7fff001fecde = t552;
    *(uint8_t*)0x7fff001fecdd = t553;
    *(uint8_t*)0x7fff001fecdc = t554;
    *(uint8_t*)0x7fff001fecdb = t555;
    *(uint8_t*)0x7fff001fecda = t556;
    *(uint8_t*)0x7fff001fecd9 = t557;
    *(uint64_t*)0x7fff001fecd8 = v5949;

    // 0x142a01da1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0xe6;
    *(uint8_t*)0x7fff001fed92 = 0x62;
    *(uint8_t*)0x7fff001fed91 = 0x49;
    *(uint64_t*)0x7fff001fed90 = v5966;

    // 0x142a01db5: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x21;
    *(uint8_t*)0x7fff001fecd2 = 0x7d;
    *(uint8_t*)0x7fff001fecd1 = 0x9e;
    *(uint64_t*)0x7fff001fecd0 = v5994;

    // 0x142a01de8: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffd;

    // 0x142a01def: mov dword ptr [rbp - 0xf4], edi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x142a01e01: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfff00008;

    // 0x142a02001: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x1;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x142a0201f: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v5477;

    // 0x142a0202c: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0xf4;
    *(uint8_t*)0x7fff001fecaa = 0xe9;
    *(uint8_t*)0x7fff001feca9 = 0x44;
    *(uint64_t*)0x7fff001feca8 = v6751;

    // 0x142a0206b: cmp bx, dx
    *(bytes<0>*)<sym> = 0x8008;

    // 0x142a02079: test eax, eax
    *(bytes<0>*)<sym> = 0x7fff;

    // 0x142a0208a: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x8001;

    // 0x142a020bb: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x4b;
    *(uint8_t*)0x7fff001feca2 = 0x1e;
    *(uint8_t*)0x7fff001feca1 = 0xfa;
    *(uint64_t*)0x7fff001feca0 = v7034;

    // 0x142a020e6: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x2;
    *(uint32_t*)0x7fff001fed44 = 0x2;

    // 0x142a0215e: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x70;
    *(uint8_t*)0x7fff001fece6 = 0x6c;
    *(uint8_t*)0x7fff001fece5 = 0x9e;
    *(uint8_t*)0x7fff001fece4 = 0xd5;
    *(uint8_t*)0x7fff001fece3 = 0xc4;
    *(uint8_t*)0x7fff001fece2 = 0xc1;
    *(uint8_t*)0x7fff001fece1 = 0x40;
    *(uint64_t*)0x7fff001fece0 = v7253;

    // 0x142a02227: cmp r10, r15
    *(bytes<0>*)<sym> = v7314;

    // 0x142a0222e: cmp rcx, r15
    *(bytes<0>*)<sym> = v7356;

    // 0x142a02247: cmp rdi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a02250: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a02264: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0xa5;
    *(uint8_t*)0x7fff001fecc6 = 0xee;
    *(uint8_t*)0x7fff001fecc5 = 0xb1;
    *(uint8_t*)0x7fff001fecc4 = 0xd4;
    *(uint8_t*)0x7fff001fecc3 = 0x28;
    *(uint8_t*)0x7fff001fecc2 = 0xb6;
    *(uint8_t*)0x7fff001fecc1 = 0xfd;
    *(uint64_t*)0x7fff001fecc0 = v7616;

    // 0x142a02299: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xa5;
    *(uint8_t*)0x7fff001fecee = 0xee;
    *(uint8_t*)0x7fff001feced = 0xb1;
    *(uint8_t*)0x7fff001fecec = 0xd4;
    *(uint8_t*)0x7fff001feceb = 0x28;
    *(uint8_t*)0x7fff001fecea = 0xb6;
    *(uint8_t*)0x7fff001fece9 = 0xfd;
    *(uint64_t*)0x7fff001fece8 = v7676;

    // 0x142a02306: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xa5;
    *(uint8_t*)0x7fff001fedd6 = 0xed;
    *(uint8_t*)0x7fff001fedd5 = 0x84;
    *(uint8_t*)0x7fff001fedd4 = 0x55;
    *(uint8_t*)0x7fff001fedd3 = 0x3f;
    *(uint8_t*)0x7fff001fedd2 = 0xa9;
    *(uint8_t*)0x7fff001fedd1 = 0xfa;
    *(uint64_t*)0x7fff001fedd0 = v7792;

    // 0x142a023df: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xab7d5f07f9209373;

    // 0x142a02414: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8106;

    // 0x142a02425: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0xdf;
    *(uint8_t*)0x7fff001fecb6 = 0xb8;
    *(uint8_t*)0x7fff001fecb5 = 0x36;
    *(uint8_t*)0x7fff001fecb4 = 0x46;
    *(uint8_t*)0x7fff001fecb3 = 0x7d;
    *(uint8_t*)0x7fff001fecb2 = 0x90;
    *(uint8_t*)0x7fff001fecb1 = 0xa6;
    *(uint64_t*)0x7fff001fecb0 = v8137;

    // 0x142a02534: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3d2cde6b5b56734;

    // 0x142a02544: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8468;

    // 0x142a02574: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x55;
    *(uint8_t*)0x7fff001fecbe = 0xf9;
    *(uint8_t*)0x7fff001fecbd = 0xe1;
    *(uint8_t*)0x7fff001fecbc = 0x48;
    *(uint8_t*)0x7fff001fecbb = 0x5c;
    *(uint8_t*)0x7fff001fecba = 0xa8;
    *(uint8_t*)0x7fff001fecb9 = 0x87;
    *(uint64_t*)0x7fff001fecb8 = v8537;

    // 0x142a0268a: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8860;

    // 0x142a026db: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t558;
    *(uint8_t*)0x7fff001fecce = t559;
    *(uint8_t*)0x7fff001feccd = t560;
    *(uint8_t*)0x7fff001feccc = t561;
    *(uint8_t*)0x7fff001feccb = t562;
    *(uint8_t*)0x7fff001fecca = t563;
    *(uint8_t*)0x7fff001fecc9 = t564;
    *(uint64_t*)0x7fff001fecc8 = v8959;

    // 0x142a02757: and r9d, edi
    *(bytes<0>*)<sym> = t565;

    // 0x142a0275a: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t566;
    *(uint8_t*)0x7fff001fedf6 = t567;
    *(uint8_t*)0x7fff001fedf5 = t568;
    *(uint8_t*)0x7fff001fedf4 = t569;
    *(uint8_t*)0x7fff001fedf3 = t570;
    *(uint8_t*)0x7fff001fedf2 = t571;
    *(uint8_t*)0x7fff001fedf1 = t572;
    *(uint64_t*)0x7fff001fedf0 = v9112;

    // 0x142a02774: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3cf510d827692bea;

    // 0x142a027b8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc482a4d9b4bb5693;

    // 0x142a027d8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9252;

    // 0x142a0281c: mov dword ptr [r9 + rcx], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x2;
    *(uint32_t*)0x7fff001fed78 = 0x2;

    // 0x142a02837: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x11cf93f7dbe8327;

    // 0x142a0286c: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9404;

    // 0x142a0287a: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x2a;
    *(uint8_t*)0x7fff001fed5e = 0xe;
    *(uint8_t*)0x7fff001fed5d = 0xef;
    *(uint8_t*)0x7fff001fed5c = 0x4c;
    *(uint8_t*)0x7fff001fed5b = 0x15;
    *(uint8_t*)0x7fff001fed5a = 0x2c;
    *(uint8_t*)0x7fff001fed59 = 0x52;
    *(uint64_t*)0x7fff001fed58 = v9435;

    // 0x142a02973: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9725;

    // 0x142a029bd: cmp r15, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x142a029ca: movzx ecx, bl
    *(bytes<0>*)<sym> = t574;
    *(bytes<0>*)<sym> = t575;

    // 0x142a029cd: and r11d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x142a02a02: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t577;
    *(uint8_t*)0x7fff001fed66 = t578;
    *(uint8_t*)0x7fff001fed65 = t579;
    *(uint8_t*)0x7fff001fed64 = t580;
    *(uint8_t*)0x7fff001fed63 = t581;
    *(uint8_t*)0x7fff001fed62 = t582;
    *(uint8_t*)0x7fff001fed61 = t583;
    *(uint64_t*)0x7fff001fed60 = v9895;

    // 0x142a02a46: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t584;
    *(uint8_t*)0x7fff001fedee = t585;
    *(uint8_t*)0x7fff001feded = t586;
    *(uint8_t*)0x7fff001fedec = t587;
    *(uint8_t*)0x7fff001fedeb = t588;
    *(uint8_t*)0x7fff001fedea = t589;
    *(uint8_t*)0x7fff001fede9 = t590;
    *(uint64_t*)0x7fff001fede8 = v9995;

    // 0x142a02b7d: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t591;
    *(uint8_t*)0x7fff001fed76 = t592;
    *(uint8_t*)0x7fff001fed75 = t593;
    *(uint8_t*)0x7fff001fed74 = t594;
    *(uint8_t*)0x7fff001fed73 = t595;
    *(uint8_t*)0x7fff001fed72 = t596;
    *(uint8_t*)0x7fff001fed71 = t597;
    *(uint64_t*)0x7fff001fed70 = v10399;

    // 0x142a02b99: cmp rax, 8
    *(bytes<0>*)<sym> = t598;

    // 0x142a02ba1: adc edx, 0
    *(bytes<0>*)<sym> = t599;

    // 0x142a02bbc: mov qword ptr [rcx + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0xa5;
    *(uint8_t*)0x7fff001ff00e = 0xee;
    *(uint8_t*)0x7fff001ff00d = 0xb1;
    *(uint8_t*)0x7fff001ff00c = 0xd4;
    *(uint8_t*)0x7fff001ff00b = 0x28;
    *(uint8_t*)0x7fff001ff00a = 0xb6;
    *(uint8_t*)0x7fff001ff009 = 0xfd;
    *(uint64_t*)0x7fff001ff008 = v10460;

    // 0x142a02bda: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t600;
    *(uint8_t*)0x7fff001fee16 = t601;
    *(uint8_t*)0x7fff001fee15 = t602;
    *(uint8_t*)0x7fff001fee14 = t603;
    *(uint8_t*)0x7fff001fee13 = t604;
    *(uint8_t*)0x7fff001fee12 = t605;
    *(uint8_t*)0x7fff001fee11 = t606;
    *(uint64_t*)0x7fff001fee10 = v9842;

    // 0x142a02be4: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t607;
    *(uint8_t*)0x7fff001fedfe = t608;
    *(uint8_t*)0x7fff001fedfd = t609;
    *(uint8_t*)0x7fff001fedfc = t610;
    *(uint8_t*)0x7fff001fedfb = t611;
    *(uint8_t*)0x7fff001fedfa = t612;
    *(uint8_t*)0x7fff001fedf9 = t613;
    *(uint64_t*)0x7fff001fedf8 = v10497;

    // 0x142a02c03: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t614;
    *(uint8_t*)0x7fff001fedb6 = t615;
    *(uint8_t*)0x7fff001fedb5 = t616;
    *(uint8_t*)0x7fff001fedb4 = t617;
    *(uint8_t*)0x7fff001fedb3 = t618;
    *(uint8_t*)0x7fff001fedb2 = t619;
    *(uint8_t*)0x7fff001fedb1 = t620;
    *(uint64_t*)0x7fff001fedb0 = v10582;

    // 0x142a02c1c: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t621;
    *(uint8_t*)0x7fff001fed56 = t622;
    *(uint8_t*)0x7fff001fed55 = t623;
    *(uint8_t*)0x7fff001fed54 = t624;
    *(uint8_t*)0x7fff001fed53 = t625;
    *(uint8_t*)0x7fff001fed52 = t626;
    *(uint8_t*)0x7fff001fed51 = t627;
    *(uint64_t*)0x7fff001fed50 = v10571;

    // 0x142a02c26: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t628;
    *(uint8_t*)0x7fff001fedae = t629;
    *(uint8_t*)0x7fff001fedad = t630;
    *(uint8_t*)0x7fff001fedac = t631;
    *(uint8_t*)0x7fff001fedab = t632;
    *(uint8_t*)0x7fff001fedaa = t633;
    *(uint8_t*)0x7fff001feda9 = t634;
    *(uint64_t*)0x7fff001feda8 = v10628;

    // 0x142a02c3e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x96;
    *(uint8_t*)0x7fff001fedde = 0x93;
    *(uint8_t*)0x7fff001feddd = 0x57;
    *(uint8_t*)0x7fff001feddc = 0xed;
    *(uint8_t*)0x7fff001feddb = 0x6;
    *(uint8_t*)0x7fff001fedda = 0xc7;
    *(uint8_t*)0x7fff001fedd9 = 0x67;
    *(uint64_t*)0x7fff001fedd8 = v10656;

    // 0x142a02c9c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t635;
    *(uint8_t*)0x7fff001fed9e = t636;
    *(uint8_t*)0x7fff001fed9d = t637;
    *(uint8_t*)0x7fff001fed9c = t638;
    *(uint8_t*)0x7fff001fed9b = t639;
    *(uint8_t*)0x7fff001fed9a = t640;
    *(uint8_t*)0x7fff001fed99 = t641;
    *(uint64_t*)0x7fff001fed98 = v10795;

    // 0x142a02cb4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t642;
    *(uint8_t*)0x7fff001feda6 = t643;
    *(uint8_t*)0x7fff001feda5 = t644;
    *(uint8_t*)0x7fff001feda4 = t645;
    *(uint8_t*)0x7fff001feda3 = t646;
    *(uint8_t*)0x7fff001feda2 = t647;
    *(uint8_t*)0x7fff001feda1 = t648;
    *(uint64_t*)0x7fff001feda0 = v10828;

    // 0x142a02d79: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v11056;

    // 0x142a02da0: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0xf34d01d3;

    // 0x142a02da3: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x142a02dc3: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x142a02eca: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t649;
    *(uint8_t*)0x7fff001fee46 = t650;
    *(uint8_t*)0x7fff001fee45 = t651;
    *(uint8_t*)0x7fff001fee44 = t652;
    *(uint8_t*)0x7fff001fee43 = t653;
    *(uint8_t*)0x7fff001fee42 = t654;
    *(uint8_t*)0x7fff001fee41 = t655;
    *(uint64_t*)0x7fff001fee40 = v11494;

    // 0x142a02ed4: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t656;
    *(uint8_t*)0x7fff001fee4e = t657;
    *(uint8_t*)0x7fff001fee4d = t658;
    *(uint8_t*)0x7fff001fee4c = t659;
    *(uint8_t*)0x7fff001fee4b = t660;
    *(uint8_t*)0x7fff001fee4a = t661;
    *(uint8_t*)0x7fff001fee49 = t662;
    *(uint64_t*)0x7fff001fee48 = v11507;

    // 0x142a02edc: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t663;
    *(uint8_t*)0x7fff001fee76 = t664;
    *(uint8_t*)0x7fff001fee75 = t665;
    *(uint8_t*)0x7fff001fee74 = t666;
    *(uint8_t*)0x7fff001fee73 = t667;
    *(uint8_t*)0x7fff001fee72 = t668;
    *(uint8_t*)0x7fff001fee71 = t669;
    *(uint64_t*)0x7fff001fee70 = v11520;

    // 0x142a02ee7: mov qword ptr [r8 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t670;
    *(uint8_t*)0x7fff001fee8e = t671;
    *(uint8_t*)0x7fff001fee8d = t672;
    *(uint8_t*)0x7fff001fee8c = t673;
    *(uint8_t*)0x7fff001fee8b = t674;
    *(uint8_t*)0x7fff001fee8a = t675;
    *(uint8_t*)0x7fff001fee89 = t676;
    *(uint64_t*)0x7fff001fee88 = v11533;

    // 0x142a02ef2: mov qword ptr [r8 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t677;
    *(uint8_t*)0x7fff001fee96 = t678;
    *(uint8_t*)0x7fff001fee95 = t679;
    *(uint8_t*)0x7fff001fee94 = t680;
    *(uint8_t*)0x7fff001fee93 = t681;
    *(uint8_t*)0x7fff001fee92 = t682;
    *(uint8_t*)0x7fff001fee91 = t683;
    *(uint64_t*)0x7fff001fee90 = v11546;

    // 0x142a02efd: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t684;
    *(uint8_t*)0x7fff001fef2e = t685;
    *(uint8_t*)0x7fff001fef2d = t686;
    *(uint8_t*)0x7fff001fef2c = t687;
    *(uint8_t*)0x7fff001fef2b = t688;
    *(uint8_t*)0x7fff001fef2a = t689;
    *(uint8_t*)0x7fff001fef29 = t690;
    *(uint64_t*)0x7fff001fef28 = v11559;

    // 0x142a02fda: mov qword ptr [r8 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t691;
    *(uint8_t*)0x7fff001fef36 = t692;
    *(uint8_t*)0x7fff001fef35 = t693;
    *(uint8_t*)0x7fff001fef34 = t694;
    *(uint8_t*)0x7fff001fef33 = t695;
    *(uint8_t*)0x7fff001fef32 = t696;
    *(uint8_t*)0x7fff001fef31 = t697;
    *(uint64_t*)0x7fff001fef30 = v11868;

    // 0x142a02ffd: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t698;
    *(uint8_t*)0x7fff001fef3e = t699;
    *(uint8_t*)0x7fff001fef3d = t700;
    *(uint8_t*)0x7fff001fef3c = t701;
    *(uint8_t*)0x7fff001fef3b = t702;
    *(uint8_t*)0x7fff001fef3a = t703;
    *(uint8_t*)0x7fff001fef39 = t704;
    *(uint64_t*)0x7fff001fef38 = v11903;

    // 0x142a03038: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t705;
    *(uint8_t*)0x7fff001fee2e = t706;
    *(uint8_t*)0x7fff001fee2d = t707;
    *(uint8_t*)0x7fff001fee2c = t708;
    *(uint8_t*)0x7fff001fee2b = t709;
    *(uint8_t*)0x7fff001fee2a = t710;
    *(uint8_t*)0x7fff001fee29 = t711;
    *(uint64_t*)0x7fff001fee28 = v11951;

    // 0x142a03065: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t712;
    *(uint8_t*)0x7fff001feda6 = t713;
    *(uint8_t*)0x7fff001feda5 = t714;
    *(uint8_t*)0x7fff001feda4 = t715;
    *(uint8_t*)0x7fff001feda3 = t716;
    *(uint8_t*)0x7fff001feda2 = t717;
    *(uint8_t*)0x7fff001feda1 = t718;
    *(uint64_t*)0x7fff001feda0 = v11980;

    // 0x142a03073: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t719;
    *(uint8_t*)0x7fff001fed8e = t720;
    *(uint8_t*)0x7fff001fed8d = t721;
    *(uint8_t*)0x7fff001fed8c = t722;
    *(uint8_t*)0x7fff001fed8b = t723;
    *(uint8_t*)0x7fff001fed8a = t724;
    *(uint8_t*)0x7fff001fed89 = t725;
    *(uint64_t*)0x7fff001fed88 = v12006;

    // 0x142a0308e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t726;
    *(uint8_t*)0x7fff001fed9e = t727;
    *(uint8_t*)0x7fff001fed9d = t728;
    *(uint8_t*)0x7fff001fed9c = t729;
    *(uint8_t*)0x7fff001fed9b = t730;
    *(uint8_t*)0x7fff001fed9a = t731;
    *(uint8_t*)0x7fff001fed99 = t732;
    *(uint64_t*)0x7fff001fed98 = v12039;

    // 0x142a03101: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12135;

    // 0x142a03128: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12170;

    // 0x142a03136: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x6d;
    *(uint8_t*)0x7fff001fee0e = 0x60;
    *(uint8_t*)0x7fff001fee0d = 0xa1;
    *(uint8_t*)0x7fff001fee0c = 0xb;
    *(uint8_t*)0x7fff001fee0b = 0xbc;
    *(uint8_t*)0x7fff001fee0a = 0x73;
    *(uint8_t*)0x7fff001fee09 = 0x5d;
    *(uint64_t*)0x7fff001fee08 = v12196;

    // 0x142a0319c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t733;
    *(uint8_t*)0x7fff001fee06 = t734;
    *(uint8_t*)0x7fff001fee05 = t735;
    *(uint8_t*)0x7fff001fee04 = t736;
    *(uint8_t*)0x7fff001fee03 = t737;
    *(uint8_t*)0x7fff001fee02 = t738;
    *(uint8_t*)0x7fff001fee01 = t739;
    *(uint64_t*)0x7fff001fee00 = v12321;

    // 0x142a031c8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12374;

    // 0x142a031ed: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t740;
    *(uint8_t*)0x7fff001fedb6 = t741;
    *(uint8_t*)0x7fff001fedb5 = t742;
    *(uint8_t*)0x7fff001fedb4 = t743;
    *(uint8_t*)0x7fff001fedb3 = t744;
    *(uint8_t*)0x7fff001fedb2 = t745;
    *(uint8_t*)0x7fff001fedb1 = t746;
    *(uint64_t*)0x7fff001fedb0 = v12413;

    // 0x142a03207: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12454;

    // 0x142a03221: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12495;

    // 0x142a0327d: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t747;
    *(uint8_t*)0x7fff001fef9e = t748;
    *(uint8_t*)0x7fff001fef9d = t749;
    *(uint8_t*)0x7fff001fef9c = t750;
    *(uint8_t*)0x7fff001fef9b = t751;
    *(uint8_t*)0x7fff001fef9a = t752;
    *(uint8_t*)0x7fff001fef99 = t753;
    *(uint64_t*)0x7fff001fef98 = v12615;

    // 0x142a032dd: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t754;
    *(uint8_t*)0x7fff001fefb6 = t755;
    *(uint8_t*)0x7fff001fefb5 = t756;
    *(uint8_t*)0x7fff001fefb4 = t757;
    *(uint8_t*)0x7fff001fefb3 = t758;
    *(uint8_t*)0x7fff001fefb2 = t759;
    *(uint8_t*)0x7fff001fefb1 = t760;
    *(uint64_t*)0x7fff001fefb0 = v12762;

    // 0x142a03320: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t761;
    *(uint8_t*)0x7fff001fefde = t762;
    *(uint8_t*)0x7fff001fefdd = t763;
    *(uint8_t*)0x7fff001fefdc = t764;
    *(uint8_t*)0x7fff001fefdb = t765;
    *(uint8_t*)0x7fff001fefda = t766;
    *(uint8_t*)0x7fff001fefd9 = t767;
    *(uint64_t*)0x7fff001fefd8 = v12859;

    // 0x142a0336b: mov qword ptr [r15 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t768;
    *(uint8_t*)0x7fff001fefe6 = t769;
    *(uint8_t*)0x7fff001fefe5 = t770;
    *(uint8_t*)0x7fff001fefe4 = t771;
    *(uint8_t*)0x7fff001fefe3 = t772;
    *(uint8_t*)0x7fff001fefe2 = t773;
    *(uint8_t*)0x7fff001fefe1 = t774;
    *(uint64_t*)0x7fff001fefe0 = v12934;

    // 0x1403c19e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x1403c19e8;

    // 0x1403c19f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x1403c19f4;

    // 0xa5eeb1d428b6fda7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t775;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t775;

    // 0xa5eeb1d428b6fda9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t776;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t776;

    // 0xa5eeb1d428b6fdab: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t777;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t777;

    // 0xa5eeb1d428b6fdad: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t778;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t778;

    // 0xa5eeb1d428b6fdaf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t779;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t779;

    // 0xa5eeb1d428b6fdb1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t780;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t780;

    // 0xa5eeb1d428b6fdb3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t781;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t781;

    // 0xa5eeb1d428b6fdb5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t782;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t782;

    // 0xa5eeb1d428b6fdb7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t783;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t783;

    // 0xa5eeb1d428b6fdb9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t784;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t784;

    // 0xa5eeb1d428b6fdbb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t785;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t785;

    // 0xa5eeb1d428b6fdbd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t786;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t786;

    // 0xa5eeb1d428b6fdbf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t787;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t787;

    // 0xa5eeb1d428b6fdc1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t788;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t788;

    // 0xa5eeb1d428b6fdc3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t789;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t789;

    // 0xa5eeb1d428b6fdc5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t790;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t790;

    // 0xa5eeb1d428b6fdc7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t791;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t791;

    // 0xa5eeb1d428b6fdc9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t792;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t792;

    // 0xa5eeb1d428b6fdcb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t793;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t793;

    // 0xa5eeb1d428b6fdcd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t794;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t794;

    // 0xa5eeb1d428b6fdcf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t795;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t795;

    // 0xa5eeb1d428b6fdd1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t796;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t796;

    // 0xa5eeb1d428b6fdd3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t797;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t797;

    // 0xa5eeb1d428b6fdd5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t798;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t798;

    // 0xa5eeb1d428b6fdd7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t799;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t799;

    // 0xa5eeb1d428b6fdd9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t800;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t800;

    // 0xa5eeb1d428b6fddb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t801;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t801;

    // 0xa5eeb1d428b6fddd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t802;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t802;

    // 0xa5eeb1d428b6fddf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t803;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t803;

    // 0xa5eeb1d428b6fde1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t804;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t804;

    // 0xa5eeb1d428b6fde3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t805;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t805;

    // 0xa5eeb1d428b6fde5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t806;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t806;

    // 0xa5eeb1d428b6fde7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t807;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t807;

    // 0xa5eeb1d428b6fde9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t808;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t808;

    // 0xa5eeb1d428b6fdeb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t809;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t809;

    // 0xa5eeb1d428b6fded: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t810;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t810;

    // 0xa5eeb1d428b6fdef: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t811;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t811;

    // 0xa5eeb1d428b6fdf1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t812;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t812;

    // 0xa5eeb1d428b6fdf3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t813;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t813;

    // 0xa5eeb1d428b6fdf5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t814;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t814;

    // 0xa5eeb1d428b6fdf7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t815;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t815;
```
