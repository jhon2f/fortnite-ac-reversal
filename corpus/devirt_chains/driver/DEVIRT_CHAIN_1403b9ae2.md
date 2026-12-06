# Devirtualized pseudocode — chain driver_1403b9ae2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b9ae2` |
| seed | `0x792d3516898e4327` |
| insns_emulated | `3420` |
| expected_insns | `1376` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25544` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1323 |
| raw mem_writes | 5375 |
| stmts after lifting | 2888 |
| constant-only writes before fold | 1480 |
| constant-only writes after fold  | 1480 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 932 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.02 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25546
```

## CSE common sub-expressions

```
    t1 = (v3034 + v3622)
    t2 = (v4458 - v4421)
    t3 = (v5322 + v5079)
    t4 = (v5332 + v5124)
    t5 = (v6127 ^ v6123)
    t6 = (v6129 * v6123)
    t7 = (v6140 >> 0x3c)
    t8 = (v6149 >> 0x20)
    t9 = (v6151 >> (zext<64>(extract<7:0>(v6142)) & 0x3f))
   t10 = (v6158 ^ v6136)
   t11 = (v6184 * v6123)
   t12 = (v6197 ^ v6195)
   t13 = (v6199 * v6195)
   t14 = (v6210 >> 0x3c)
   t15 = (v6219 >> 0x20)
   t16 = (v6221 >> (zext<64>(extract<7:0>(v6212)) & 0x3f))
   t17 = (v6228 ^ v6206)
   t18 = (v6235 * v6195)
   t19 = (v6242 ^ v6191)
   t20 = (v6253 ^ v6246)
   t21 = (v6264 ^ v6262)
   t22 = (v6266 * v6262)
   t23 = (v6277 >> 0x3c)
   t24 = (v6286 >> 0x20)
   t25 = (v6288 >> (zext<64>(extract<7:0>(v6279)) & 0x3f))
   t26 = (v6295 ^ v6273)
   t27 = (v6302 * v6262)
   t28 = (v6309 ^ v6191)
   t29 = (v6320 ^ v6313)
   t30 = (v6322 | v6255)
   t31 = concat(0x0, ((v6341 == 1) ? 0x1 : 0x0))
   t32 = (v6347 ^ v6345)
   t33 = (v6349 * v6345)
   t34 = (v6360 >> 0x3c)
   t35 = (v6369 >> 0x20)
   t36 = (v6371 >> (zext<64>(extract<7:0>(v6362)) & 0x3f))
   t37 = (v6378 ^ v6356)
   t38 = (v6385 * v6345)
   t39 = (v6392 ^ v6191)
   t40 = concat(0x0, ((v6418 == 1) ? 0x1 : 0x0))
   t41 = (v6428 ^ v6424)
   t42 = (v6430 * v6424)
   t43 = (v6441 >> 0x3c)
   t44 = (v6450 >> 0x20)
   t45 = (v6452 >> (zext<64>(extract<7:0>(v6443)) & 0x3f))
   t46 = zext<?>(v6479)
   t47 = (v6459 ^ v6437)
   t48 = (v6489 * v6424)
   t49 = (v6502 ^ v6500)
   t50 = (v6504 * v6500)
   t51 = (v6515 >> 0x3c)
   t52 = (v6524 >> 0x20)
   t53 = (v6526 >> (zext<64>(extract<7:0>(v6517)) & 0x3f))
   t54 = (v6533 ^ v6511)
   t55 = (v6540 * v6500)
   t56 = (v6496 ^ v6547)
   t57 = (v6560 ^ v6558)
   t58 = (v6562 * v6558)
   t59 = (v6573 >> 0x3c)
   t60 = (v6582 >> 0x20)
   t61 = (v6584 >> (zext<64>(extract<7:0>(v6575)) & 0x3f))
   t62 = (v6598 ^ v6551)
   t63 = (v6591 ^ v6569)
   t64 = (v6607 * v6558)
   t65 = (v6614 ^ v6547)
   t66 = (v6625 ^ v6618)
   t67 = (v6627 | v6600)
   t68 = (v6643 ^ v6641)
   t69 = (v6645 * v6641)
   t70 = (v6656 >> 0x3c)
   t71 = (v6665 >> 0x20)
   t72 = (v6667 >> (zext<64>(extract<7:0>(v6658)) & 0x3f))
   t73 = (v6674 ^ v6652)
   t74 = (v6681 * v6641)
   t75 = (v6688 ^ v6547)
   t76 = (v6699 ^ v6692)
   t77 = (v6701 | v6634)
   t78 = concat(0x0, ((v6724 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v6730)
   t80 = (v6738 * v6125)
   t81 = (v6742 + v6746)
   t82 = (v6748 * v6487)
   t83 = (v6771 + v6767)
   t84 = (v6803 - v6773)
   t85 = (v6805 + v6813)
   t86 = (v6853 | v6851)
   t87 = (v6866 * v6815)
   t88 = (v6746 - v6895)
   t89 = (v6910 - v6767)
   t90 = (v6740 ^ v6947)
   t91 = (v6949 * v6947)
   t92 = (v6960 >> 0x3c)
   t93 = (v6969 >> 0x20)
   t94 = (v6971 >> (zext<64>(extract<7:0>(v6962)) & 0x3f))
   t95 = (v6978 ^ v6956)
   t96 = (v6996 ^ v6994)
   t97 = (v6998 * v6994)
   t98 = (v7009 >> 0x3c)
   t99 = (v7018 >> 0x20)
  t100 = (v7020 >> (zext<64>(extract<7:0>(v7011)) & 0x3f))
  t101 = (v6992 * v6947)
  t102 = (v7034 ^ v6191)
  t103 = (v7027 ^ v7005)
  t104 = (v7056 * v6994)
  t105 = (v7063 ^ v6547)
  t106 = (v7087 + v7038)
  t107 = (v7089 * v6487)
  t108 = (v7101 - v7097)
  t109 = (v7111 + v7097)
  t110 = (v7074 - v7115)
  t111 = (v7131 + v7123)
  t112 = (v7133 * v6731)
  t113 = (v7183 + v7115)
  t114 = (v7355 - v7187)
  t115 = (v7548 - v7187)
  t116 = (v7550 - v7378)
  t117 = (v7566 + v7558)
  t118 = (v7580 ^ v7576)
  t119 = (v7582 * v7576)
  t120 = (v7593 >> 0x3c)
  t121 = (v7602 >> 0x20)
  t122 = (v7604 >> (zext<64>(extract<7:0>(v7595)) & 0x3f))
  t123 = (v7620 ^ v7618)
  t124 = (v7622 * v7618)
  t125 = (v7633 >> 0x3c)
  t126 = (v7642 >> 0x20)
  t127 = (v7644 >> (zext<64>(extract<7:0>(v7635)) & 0x3f))
  t128 = (v7611 ^ v7589)
  t129 = (v7658 * v7576)
  t130 = (v7651 ^ v7629)
  t131 = (v7669 * v7618)
  t132 = (v7676 ^ v7665)
  t133 = (v7687 ^ v7680)
  t134 = (v7698 ^ v7696)
  t135 = (v7700 * v7696)
  t136 = (v7711 >> 0x3c)
  t137 = (v7720 >> 0x20)
  t138 = (v7722 >> (zext<64>(extract<7:0>(v7713)) & 0x3f))
  t139 = (v7729 ^ v7707)
  t140 = (v7736 * v7696)
  t141 = (v7743 ^ v7665)
  t142 = (v7754 ^ v7747)
  t143 = (v7778 + v7187)
  t144 = (v7788 - v7780)
  t145 = (v7756 | v7689)
  t146 = concat(0x6d8e7c, ((v7820 == 1) ? 0x1 : 0x0))
  t147 = concat(0x6d8e7c, (((v7820 == 1) ? 0x1 : 0x0) & 0x1))
  t148 = (v7833 ^ v7831)
  t149 = (v7835 * v7831)
  t150 = (v7846 >> 0x3c)
  t151 = (v7855 >> 0x20)
  t152 = (v7857 >> (zext<64>(extract<7:0>(v7848)) & 0x3f))
  t153 = (v7864 ^ v7842)
  t154 = (v7871 * v7831)
  t155 = (v7878 ^ v7665)
  t156 = concat(0x0, ((v7904 == 1) ? 0x1 : 0x0))
  t157 = (v7912 ^ v7910)
  t158 = (v7914 * v7910)
  t159 = (v7925 >> 0x3c)
  t160 = (v7934 >> 0x20)
  t161 = (v7936 >> (zext<64>(extract<7:0>(v7927)) & 0x3f))
  t162 = zext<?>(v7951)
  t163 = zext<?>(v7954)
  t164 = (v7943 ^ v7921)
  t165 = (v7962 * v7910)
  t166 = (v7969 ^ v7665)
  t167 = (v7991 - v7187)
  t168 = (v7993 - v7378)
  t169 = (v8009 - v7811)
  t170 = (v8025 + v8017)
  t171 = (v8035 + v2792)
  t172 = (v8037 + v7811)
  t173 = (v8027 * v7955)
  t174 = (v8045 + v8053)
  t175 = (v8097 | v6731)
  t176 = (v8130 | v8099)
  t177 = (v8099 | v8106)
  t178 = (v8093 + v8162)
  t179 = (v8164 + v8166)
  t180 = (v8168 * v8144)
  t181 = (v8166 - v8170)
  t182 = (v8093 + v8174)
  t183 = (v8174 + v8164)
  t184 = (v7578 + v8182)
  t185 = (v8182 - v8234)
  t186 = (v8170 + v8256)
  t187 = (v8190 - v8234)
  t188 = (v8260 + v8234)
  t189 = (v8304 + v8296)
  t190 = (v8057 | v7798)
  t191 = (v8288 * v8314)
  t192 = (v8306 + v8321)
  t193 = (v8379 + v8365)
  t194 = (v8381 * v8137)
  t195 = (v8365 + v8393)
  t196 = (v8395 - v8389)
  t197 = (v8389 + v8375)
  t198 = (v8419 + v8411)
  t199 = (v8403 * v8314)
  t200 = (v8421 + v8429)
  t201 = (v8452 - v8162)
  t202 = (v8462 | v8314)
  t203 = (v8454 * v8464)
  t204 = (v8471 + v8162)
  t205 = (v8502 * v8464)
  t206 = (v8522 + v8510)
  t207 = (v8137 * v3624)
  t208 = zext<?>(v8559)
  t209 = zext<?>(v8567)
  t210 = zext<?>(v8580)
  t211 = zext<?>(v8585)
  t212 = zext<?>(v8593)
  t213 = (v8621 >> 0x17)
  t214 = zext<?>(v8630)
  t215 = zext<?>(v8633)
  t216 = zext<?>(v8641)
  t217 = zext<?>(v8644)
  t218 = concat(0x0, (((~(v8678) & ~(v8682)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v8696)
  t220 = zext<?>(v8712)
  t221 = zext<?>(v8721)
  t222 = (v8713 << 0x17)
  t223 = (v8761 >> 0x2e)
  t224 = zext<?>(v8772)
  t225 = (0x4b58c + (v8867 + v8869))
  t226 = concat(0x0, (((~(v8861) & ~(v8865)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v8942)
  t228 = zext<?>(v8951)
  t229 = concat(0x0, ((v8972 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v8976)
  t231 = zext<?>(v8984)
  t232 = zext<?>(v8992)
  t233 = zext<?>(v9003)
  t234 = zext<?>(v9020)
  t235 = (v8736 & v9029)
  t236 = (v9021 << 0x2e)
  t237 = (v9031 | v9038)
  t238 = (v9052 - v8549)
  t239 = (v9054 + v9062)
  t240 = (v9072 + v8549)
  t241 = (v9064 * v9082)
  t242 = (v9074 + v9084)
  t243 = (v9141 * v9133)
  t244 = (v9117 - v9143)
  t245 = (v9147 + v9121)
  t246 = (v9163 + v9155)
  t247 = (v9155 - v9175)
  t248 = (v9179 + v4421)
  t249 = (v9133 - v9143)
  t250 = (v9195 - v9175)
  t251 = (v9143 + v9111)
  t252 = (v9233 + v9175)
  t253 = (v9257 + v9249)
  t254 = (v9225 * v9082)
  t255 = (v9259 + v9267)
  t256 = (v9045 - v9290)
  t257 = (v9292 * v9082)
  t258 = (v9300 + v9290)
  t259 = (v9325 - v6773)
  t260 = (v9327 + v9339)
  t261 = (v9346 - v9354)
  t262 = (v9364 + v9356)
  t263 = (v9378 - v9354)
  t264 = (v9380 - v9374)
  t265 = (v9400 - v9374)
  t266 = (v9410 * v9082)
  t267 = (v9424 + v5108)
  t268 = (v9426 + v9354)
  t269 = (v9434 + v9374)
  t270 = (v9450 + v9420)
  t271 = (v9490 * v9498)
  t272 = (v9504 - v9500)
  t273 = (v9520 + v9512)
  t274 = (v9522 * v9530)
  t275 = (v9532 + v9500)
  t276 = (v9544 - v9536)
  t277 = (v9554 + v9546)
  t278 = (v9568 - v9536)
  t279 = (v9588 + v9586)
  t280 = (v9536 + v9488)
  t281 = (v9614 + v9606)
  t282 = (v9590 * v9624)
  t283 = (v9616 + v9626)
  t284 = (v9649 * v9498)
  t285 = (v9651 + v9323)
  t286 = (v9657 - v9667)
  t287 = (v9677 + v9669)
  t288 = (v9669 + v7067)
  t289 = (v9691 - v9687)
  t290 = (v9707 + v9699)
  t291 = (v9709 * v6731)
  t292 = (v9721 + v9488)
  t293 = (v9723 + v9687)
  t294 = (v9741 + v9739)
  t295 = (v9743 + v9717)
  t296 = (v9770 * v9655)
  t297 = (v9776 + v9772)
  t298 = (v9778 * v9530)
  t299 = (v9772 - v9786)
  t300 = (v9798 + v9790)
  t301 = (v9790 - v9808)
  t302 = (v9836 + v9826)
  t303 = (v9826 - v9846)
  t304 = (v9850 + v8867)
  t305 = (v9858 * v9624)
  t306 = (v9659 + v9786)
  t307 = (v9870 + v9808)
  t308 = (v9886 + v9846)
  t309 = (v9894 + v9866)
  t310 = (v9910 + v9902)
  t311 = (v9912 + v8871)
  t312 = (v10096 * v10094)
  t313 = (v10102 >> 0x20)
  t314 = (v10111 >> 0x3c)
  t315 = (v10104 >> (zext<64>(extract<7:0>(v10113)) & 0x3f))
  t316 = (v10120 ^ v10098)
  t317 = (v10129 * v10094)
  t318 = (v10136 ^ v10090)
  t319 = (v10092 << 0x30)
  t320 = (v10147 | v9986)
  t321 = (v10161 * v10140)
  t322 = -(v10163)
  t323 = (v10179 * v10140)
  t324 = (v10185 ^ v10090)
  t325 = (v10187 ^ v10181)
  t326 = (v10201 * v10140)
  t327 = (v10207 - v10203)
  t328 = extract<63:56>(v2048)
  t329 = extract<55:48>(v2048)
  t330 = extract<47:40>(v2048)
  t331 = extract<39:32>(v2048)
  t332 = extract<31:24>(v2048)
  t333 = extract<23:16>(v2048)
  t334 = extract<15:8>(v2048)
  t335 = extract<63:56>(v2050)
  t336 = extract<55:48>(v2050)
  t337 = extract<47:40>(v2050)
  t338 = extract<39:32>(v2050)
  t339 = extract<31:24>(v2050)
  t340 = extract<23:16>(v2050)
  t341 = extract<15:8>(v2050)
  t342 = extract<63:56>(v2054)
  t343 = extract<55:48>(v2054)
  t344 = extract<47:40>(v2054)
  t345 = extract<39:32>(v2054)
  t346 = extract<31:24>(v2054)
  t347 = extract<23:16>(v2054)
  t348 = extract<15:8>(v2054)
  t349 = extract<63:56>(v2058)
  t350 = extract<55:48>(v2058)
  t351 = extract<47:40>(v2058)
  t352 = extract<39:32>(v2058)
  t353 = extract<31:24>(v2058)
  t354 = extract<23:16>(v2058)
  t355 = extract<15:8>(v2058)
  t356 = extract<63:56>(v2056)
  t357 = extract<55:48>(v2056)
  t358 = extract<47:40>(v2056)
  t359 = extract<39:32>(v2056)
  t360 = extract<31:24>(v2056)
  t361 = extract<23:16>(v2056)
  t362 = extract<15:8>(v2056)
  t363 = extract<63:56>(v2051)
  t364 = extract<55:48>(v2051)
  t365 = extract<47:40>(v2051)
  t366 = extract<39:32>(v2051)
  t367 = extract<31:24>(v2051)
  t368 = extract<23:16>(v2051)
  t369 = extract<15:8>(v2051)
  t370 = extract<63:56>(v2053)
  t371 = extract<55:48>(v2053)
  t372 = extract<47:40>(v2053)
  t373 = extract<39:32>(v2053)
  t374 = extract<31:24>(v2053)
  t375 = extract<23:16>(v2053)
  t376 = extract<15:8>(v2053)
  t377 = extract<63:56>(v2055)
  t378 = extract<55:48>(v2055)
  t379 = extract<47:40>(v2055)
  t380 = extract<39:32>(v2055)
  t381 = extract<31:24>(v2055)
  t382 = extract<23:16>(v2055)
  t383 = extract<15:8>(v2055)
  t384 = extract<63:56>(v2057)
  t385 = extract<55:48>(v2057)
  t386 = extract<47:40>(v2057)
  t387 = extract<39:32>(v2057)
  t388 = extract<31:24>(v2057)
  t389 = extract<23:16>(v2057)
  t390 = extract<15:8>(v2057)
  t391 = extract<63:56>(v2403)
  t392 = extract<55:48>(v2403)
  t393 = extract<47:40>(v2403)
  t394 = extract<39:32>(v2403)
  t395 = extract<31:24>(v2403)
  t396 = extract<23:16>(v2403)
  t397 = extract<15:8>(v2403)
  t398 = extract<63:56>(v2059)
  t399 = extract<55:48>(v2059)
  t400 = extract<47:40>(v2059)
  t401 = extract<39:32>(v2059)
  t402 = extract<31:24>(v2059)
  t403 = extract<23:16>(v2059)
  t404 = extract<15:8>(v2059)
  t405 = extract<63:56>(v2049)
  t406 = extract<55:48>(v2049)
  t407 = extract<47:40>(v2049)
  t408 = extract<39:32>(v2049)
  t409 = extract<31:24>(v2049)
  t410 = extract<23:16>(v2049)
  t411 = extract<15:8>(v2049)
  t412 = extract<63:56>(v2805)
  t413 = extract<55:48>(v2805)
  t414 = extract<47:40>(v2805)
  t415 = extract<39:32>(v2805)
  t416 = extract<31:24>(v2805)
  t417 = extract<23:16>(v2805)
  t418 = extract<15:8>(v2805)
  t419 = extract<63:56>(v2818)
  t420 = extract<55:48>(v2818)
  t421 = extract<47:40>(v2818)
  t422 = extract<39:32>(v2818)
  t423 = extract<31:24>(v2818)
  t424 = extract<23:16>(v2818)
  t425 = extract<15:8>(v2818)
  t426 = extract<63:56>(v2908)
  t427 = extract<55:48>(v2908)
  t428 = extract<47:40>(v2908)
  t429 = extract<39:32>(v2908)
  t430 = extract<31:24>(v2908)
  t431 = extract<23:16>(v2908)
  t432 = extract<15:8>(v2908)
  t433 = extract<63:56>(v2941)
  t434 = extract<55:48>(v2941)
  t435 = extract<47:40>(v2941)
  t436 = extract<39:32>(v2941)
  t437 = extract<31:24>(v2941)
  t438 = extract<23:16>(v2941)
  t439 = extract<15:8>(v2941)
  t440 = extract<63:56>(v2969)
  t441 = extract<55:48>(v2969)
  t442 = extract<47:40>(v2969)
  t443 = extract<39:32>(v2969)
  t444 = extract<31:24>(v2969)
  t445 = extract<23:16>(v2969)
  t446 = extract<15:8>(v2969)
  t447 = extract<63:56>(v2982)
  t448 = extract<55:48>(v2982)
  t449 = extract<47:40>(v2982)
  t450 = extract<39:32>(v2982)
  t451 = extract<31:24>(v2982)
  t452 = extract<23:16>(v2982)
  t453 = extract<15:8>(v2982)
  t454 = extract<63:56>(v2995)
  t455 = extract<55:48>(v2995)
  t456 = extract<47:40>(v2995)
  t457 = extract<39:32>(v2995)
  t458 = extract<31:24>(v2995)
  t459 = extract<23:16>(v2995)
  t460 = extract<15:8>(v2995)
  t461 = extract<63:56>(v3008)
  t462 = extract<55:48>(v3008)
  t463 = extract<47:40>(v3008)
  t464 = extract<39:32>(v3008)
  t465 = extract<31:24>(v3008)
  t466 = extract<23:16>(v3008)
  t467 = extract<15:8>(v3008)
  t468 = extract<63:56>(v3021)
  t469 = extract<55:48>(v3021)
  t470 = extract<47:40>(v3021)
  t471 = extract<39:32>(v3021)
  t472 = extract<31:24>(v3021)
  t473 = extract<23:16>(v3021)
  t474 = extract<15:8>(v3021)
  t475 = extract<63:56>(v3624)
  t476 = extract<55:48>(v3624)
  t477 = extract<47:40>(v3624)
  t478 = extract<39:32>(v3624)
  t479 = extract<31:24>(v3624)
  t480 = extract<23:16>(v3624)
  t481 = extract<15:8>(v3624)
  t482 = extract<63:56>(v4055)
  t483 = extract<55:48>(v4055)
  t484 = extract<47:40>(v4055)
  t485 = extract<39:32>(v4055)
  t486 = extract<31:24>(v4055)
  t487 = extract<23:16>(v4055)
  t488 = extract<15:8>(v4055)
  t489 = extract<63:56>(v4099)
  t490 = extract<55:48>(v4099)
  t491 = extract<47:40>(v4099)
  t492 = extract<39:32>(v4099)
  t493 = extract<31:24>(v4099)
  t494 = extract<23:16>(v4099)
  t495 = extract<15:8>(v4099)
  t496 = extract<63:56>(v4655)
  t497 = extract<55:48>(v4655)
  t498 = extract<47:40>(v4655)
  t499 = extract<39:32>(v4655)
  t500 = extract<31:24>(v4655)
  t501 = extract<23:16>(v4655)
  t502 = extract<15:8>(v4655)
  t503 = extract<31:24>(v5199)
  t504 = extract<23:16>(v5199)
  t505 = extract<15:8>(v5199)
  t506 = extract<7:0>(v5199)
  t507 = extract<31:0>(v5199)
  t508 = extract<63:56>(v5336)
  t509 = extract<55:48>(v5336)
  t510 = extract<47:40>(v5336)
  t511 = extract<39:32>(v5336)
  t512 = extract<31:24>(v5336)
  t513 = extract<23:16>(v5336)
  t514 = extract<15:8>(v5336)
  t515 = (v6396 - v6403)
  t516 = (extract<31:0>(v6422) & extract<31:0>(v6343))
  t517 = (extract<31:0>(v6728) & 0x1)
  t518 = extract<63:56>(v6487)
  t519 = extract<55:48>(v6487)
  t520 = extract<47:40>(v6487)
  t521 = extract<39:32>(v6487)
  t522 = extract<31:24>(v6479)
  t523 = extract<23:16>(v6479)
  t524 = extract<15:8>(v6479)
  t525 = extract<63:56>(v6773)
  t526 = extract<55:48>(v6773)
  t527 = extract<47:40>(v6773)
  t528 = extract<39:32>(v6773)
  t529 = extract<31:24>(v6773)
  t530 = extract<23:16>(v6773)
  t531 = extract<15:8>(v6773)
  t532 = extract<63:56>(v6767)
  t533 = extract<55:48>(v6767)
  t534 = extract<47:40>(v6767)
  t535 = extract<39:32>(v6767)
  t536 = extract<31:24>(v6767)
  t537 = extract<23:16>(v6767)
  t538 = extract<15:8>(v6767)
  t539 = extract<63:56>(v6815)
  t540 = extract<55:48>(v6815)
  t541 = extract<47:40>(v6815)
  t542 = extract<39:32>(v6815)
  t543 = extract<31:24>(v6815)
  t544 = extract<23:16>(v6815)
  t545 = extract<15:8>(v6815)
  t546 = extract<63:56>(v6731)
  t547 = extract<55:48>(v6731)
  t548 = extract<47:40>(v6731)
  t549 = extract<39:32>(v6731)
  t550 = extract<31:24>(v6730)
  t551 = extract<23:16>(v6730)
  t552 = extract<15:8>(v6730)
  t553 = extract<63:56>(v6866)
  t554 = extract<55:48>(v6866)
  t555 = extract<47:40>(v6866)
  t556 = extract<39:32>(v6866)
  t557 = extract<31:24>(v6866)
  t558 = extract<23:16>(v6866)
  t559 = extract<15:8>(v6866)
  t560 = extract<63:56>(v6895)
  t561 = extract<55:48>(v6895)
  t562 = extract<47:40>(v6895)
  t563 = extract<39:32>(v6895)
  t564 = extract<31:24>(v6895)
  t565 = extract<23:16>(v6895)
  t566 = extract<15:8>(v6895)
  t567 = extract<63:56>(v6928)
  t568 = extract<55:48>(v6928)
  t569 = extract<47:40>(v6928)
  t570 = extract<39:32>(v6928)
  t571 = extract<31:24>(v6928)
  t572 = extract<23:16>(v6928)
  t573 = extract<15:8>(v6928)
  t574 = extract<63:56>(v7038)
  t575 = extract<55:48>(v7038)
  t576 = extract<47:40>(v7038)
  t577 = extract<39:32>(v7038)
  t578 = extract<31:24>(v7038)
  t579 = extract<23:16>(v7038)
  t580 = extract<15:8>(v7038)
  t581 = extract<63:56>(v7067)
  t582 = extract<55:48>(v7067)
  t583 = extract<47:40>(v7067)
  t584 = extract<39:32>(v7067)
  t585 = extract<31:24>(v7067)
  t586 = extract<23:16>(v7067)
  t587 = extract<15:8>(v7067)
  t588 = (v7882 - v7889)
  t589 = (((v7820 == 1) ? 0x1 : 0x0) & 0x1)
  t590 = zext<?>(v7950)
  t591 = (extract<31:0>(v7908) & v7951)
  t592 = extract<63:56>(v7973)
  t593 = extract<55:48>(v7973)
  t594 = extract<47:40>(v7973)
  t595 = extract<39:32>(v7973)
  t596 = extract<31:24>(v7973)
  t597 = extract<23:16>(v7973)
  t598 = extract<15:8>(v7973)
  t599 = extract<63:56>(v7955)
  t600 = extract<55:48>(v7955)
  t601 = extract<47:40>(v7955)
  t602 = extract<39:32>(v7955)
  t603 = extract<31:24>(v7954)
  t604 = extract<23:16>(v7954)
  t605 = extract<15:8>(v7954)
  t606 = extract<63:56>(v8070)
  t607 = extract<55:48>(v8070)
  t608 = extract<47:40>(v8070)
  t609 = extract<39:32>(v8070)
  t610 = extract<31:24>(v8070)
  t611 = extract<23:16>(v8070)
  t612 = extract<15:8>(v8070)
  t613 = extract<63:56>(v8144)
  t614 = extract<55:48>(v8144)
  t615 = extract<47:40>(v8144)
  t616 = extract<39:32>(v8144)
  t617 = extract<31:24>(v8144)
  t618 = extract<23:16>(v8144)
  t619 = extract<15:8>(v8144)
  t620 = extract<63:56>(v8314)
  t621 = extract<55:48>(v8314)
  t622 = extract<47:40>(v8314)
  t623 = extract<39:32>(v8314)
  t624 = extract<31:24>(v8314)
  t625 = extract<23:16>(v8314)
  t626 = extract<15:8>(v8314)
  t627 = extract<63:56>(v8336)
  t628 = extract<55:48>(v8336)
  t629 = extract<47:40>(v8336)
  t630 = extract<39:32>(v8336)
  t631 = extract<31:24>(v8336)
  t632 = extract<23:16>(v8336)
  t633 = extract<15:8>(v8336)
  t634 = extract<63:56>(v8433)
  t635 = extract<55:48>(v8433)
  t636 = extract<47:40>(v8433)
  t637 = extract<39:32>(v8433)
  t638 = extract<31:24>(v8433)
  t639 = extract<23:16>(v8433)
  t640 = extract<15:8>(v8433)
  t641 = extract<63:56>(v8475)
  t642 = extract<55:48>(v8475)
  t643 = extract<47:40>(v8475)
  t644 = extract<39:32>(v8475)
  t645 = extract<31:24>(v8475)
  t646 = extract<23:16>(v8475)
  t647 = extract<15:8>(v8475)
  t648 = extract<63:56>(v8530)
  t649 = extract<55:48>(v8530)
  t650 = extract<47:40>(v8530)
  t651 = extract<39:32>(v8530)
  t652 = extract<31:24>(v8530)
  t653 = extract<23:16>(v8530)
  t654 = extract<15:8>(v8530)
  t655 = extract<31:0>(v8557)
  t656 = (v8580 & 0x7fffff)
  t657 = (v8567 & 0x7fffff)
  t658 = extract<31:0>(v8623)
  t659 = (v8630 & 0x7fffff)
  t660 = -(v8593)
  t661 = (v8641 & 0x7fffff)
  t662 = -(extract<31:0>(v8684))
  t663 = (0x7fffff & v8712)
  t664 = extract<31:0>(v8763)
  t665 = (v8721 - v8696)
  t666 = extract<63:56>(v8871)
  t667 = extract<55:48>(v8871)
  t668 = extract<47:40>(v8871)
  t669 = extract<39:32>(v8871)
  t670 = extract<31:24>(v8871)
  t671 = extract<23:16>(v8871)
  t672 = extract<15:8>(v8871)
  t673 = extract<63:56>(v8886)
  t674 = extract<55:48>(v8886)
  t675 = extract<47:40>(v8886)
  t676 = extract<39:32>(v8886)
  t677 = extract<31:24>(v8886)
  t678 = extract<23:16>(v8886)
  t679 = extract<15:8>(v8886)
  t680 = extract<63:56>(v8899)
  t681 = extract<55:48>(v8899)
  t682 = extract<47:40>(v8899)
  t683 = extract<39:32>(v8899)
  t684 = extract<31:24>(v8899)
  t685 = extract<23:16>(v8899)
  t686 = extract<15:8>(v8899)
  t687 = extract<63:56>(v8912)
  t688 = extract<55:48>(v8912)
  t689 = extract<47:40>(v8912)
  t690 = extract<39:32>(v8912)
  t691 = extract<31:24>(v8912)
  t692 = extract<23:16>(v8912)
  t693 = extract<15:8>(v8912)
  t694 = extract<63:56>(v8925)
  t695 = extract<55:48>(v8925)
  t696 = extract<47:40>(v8925)
  t697 = extract<39:32>(v8925)
  t698 = extract<31:24>(v8925)
  t699 = extract<23:16>(v8925)
  t700 = extract<15:8>(v8925)
  t701 = (v8644 + extract<31:0>(v8684))
  t702 = -(v8942)
  t703 = (v8951 & 0x7fffff)
  t704 = (extract<31:0>(v8974) & extract<31:0>(v8684))
  t705 = (v8976 | extract<31:0>(v8940))
  t706 = (v8984 + v8772)
  t707 = (v9003 - v8992)
  t708 = extract<63:56>(v9088)
  t709 = extract<55:48>(v9088)
  t710 = extract<47:40>(v9088)
  t711 = extract<39:32>(v9088)
  t712 = extract<31:24>(v9088)
  t713 = extract<23:16>(v9088)
  t714 = extract<15:8>(v9088)
  t715 = extract<63:56>(v9271)
  t716 = extract<55:48>(v9271)
  t717 = extract<47:40>(v9271)
  t718 = extract<39:32>(v9271)
  t719 = extract<31:24>(v9271)
  t720 = extract<23:16>(v9271)
  t721 = extract<15:8>(v9271)
  t722 = extract<63:56>(v9304)
  t723 = extract<55:48>(v9304)
  t724 = extract<47:40>(v9304)
  t725 = extract<39:32>(v9304)
  t726 = extract<31:24>(v9304)
  t727 = extract<23:16>(v9304)
  t728 = extract<15:8>(v9304)
  t729 = extract<63:56>(v9458)
  t730 = extract<55:48>(v9458)
  t731 = extract<47:40>(v9458)
  t732 = extract<39:32>(v9458)
  t733 = extract<31:24>(v9458)
  t734 = extract<23:16>(v9458)
  t735 = extract<15:8>(v9458)
  t736 = extract<63:56>(v9630)
  t737 = extract<55:48>(v9630)
  t738 = extract<47:40>(v9630)
  t739 = extract<39:32>(v9630)
  t740 = extract<31:24>(v9630)
  t741 = extract<23:16>(v9630)
  t742 = extract<15:8>(v9630)
  t743 = extract<63:56>(v9751)
  t744 = extract<55:48>(v9751)
  t745 = extract<47:40>(v9751)
  t746 = extract<39:32>(v9751)
  t747 = extract<31:24>(v9751)
  t748 = extract<23:16>(v9751)
  t749 = extract<15:8>(v9751)
  t750 = extract<63:56>(v9968)
  t751 = extract<55:48>(v9968)
  t752 = extract<47:40>(v9968)
  t753 = extract<39:32>(v9968)
  t754 = extract<31:24>(v9968)
  t755 = extract<23:16>(v9968)
  t756 = extract<15:8>(v9968)
  t757 = extract<63:56>(v9976)
  t758 = extract<55:48>(v9976)
  t759 = extract<47:40>(v9976)
  t760 = extract<39:32>(v9976)
  t761 = extract<31:24>(v9976)
  t762 = extract<23:16>(v9976)
  t763 = extract<15:8>(v9976)
  t764 = extract<63:56>(v10008)
  t765 = extract<55:48>(v10008)
  t766 = extract<47:40>(v10008)
  t767 = extract<39:32>(v10008)
  t768 = extract<31:24>(v10008)
  t769 = extract<23:16>(v10008)
  t770 = extract<15:8>(v10008)
  t771 = extract<63:56>(v10006)
  t772 = extract<55:48>(v10006)
  t773 = extract<47:40>(v10006)
  t774 = extract<39:32>(v10006)
  t775 = extract<31:24>(v10006)
  t776 = extract<23:16>(v10006)
  t777 = extract<15:8>(v10006)
  t778 = extract<7:0>(v10154)
  t779 = (0x2 * extract<7:0>(v10154))
  t780 = (0x3 * extract<7:0>(v10154))
  t781 = (0x4 * extract<7:0>(v10154))
  t782 = (0x5 * extract<7:0>(v10154))
  t783 = (0x6 * extract<7:0>(v10154))
  t784 = (0x7 * extract<7:0>(v10154))
  t785 = (0x8 * extract<7:0>(v10154))
  t786 = (0x9 * extract<7:0>(v10154))
  t787 = (0xa * extract<7:0>(v10154))
  t788 = (0xb * extract<7:0>(v10154))
  t789 = (0xc * extract<7:0>(v10154))
  t790 = (0xd * extract<7:0>(v10154))
  t791 = (0xe * extract<7:0>(v10154))
  t792 = (0xf * extract<7:0>(v10154))
  t793 = (0x10 * extract<7:0>(v10154))
  t794 = (0x11 * extract<7:0>(v10154))
  t795 = (0x12 * extract<7:0>(v10154))
  t796 = (0x13 * extract<7:0>(v10154))
  t797 = (0x14 * extract<7:0>(v10154))
  t798 = (0x15 * extract<7:0>(v10154))
  t799 = (0x16 * extract<7:0>(v10154))
  t800 = (0x17 * extract<7:0>(v10154))
  t801 = (0x18 * extract<7:0>(v10154))
  t802 = (0x19 * extract<7:0>(v10154))
  t803 = (0x1a * extract<7:0>(v10154))
  t804 = (0x1b * extract<7:0>(v10154))
  t805 = (0x1c * extract<7:0>(v10154))
  t806 = (0x1d * extract<7:0>(v10154))
  t807 = (0x1e * extract<7:0>(v10154))
  t808 = (0x1f * extract<7:0>(v10154))
  t809 = (0x20 * extract<7:0>(v10154))
  t810 = (0x21 * extract<7:0>(v10154))
  t811 = (0x22 * extract<7:0>(v10154))
  t812 = (0x23 * extract<7:0>(v10154))
  t813 = (0x24 * extract<7:0>(v10154))
  t814 = (0x25 * extract<7:0>(v10154))
  t815 = (0x26 * extract<7:0>(v10154))
  t816 = (0x27 * extract<7:0>(v10154))
  t817 = (0x28 * extract<7:0>(v10154))
  t818 = (0x29 * extract<7:0>(v10154))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14102f361: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aa4ed1: mov rbp, rsp
    rbp = v2770;

    // 0x140aa4edb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140aa4ee6: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140aa4ef2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140aa4f04: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140aa4f0c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140aa4f3f: mov rcx, rdx
    rcx = v2878;

    // 0x140aa4f42: mov rbx, rdx
    rbx = v2878;

    // 0x140aa4f55: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x140aa4f61: imul rdx, r10
    rdx = v2900;

    // 0x140aa4f6b: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x140aa4f7a: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x140aa4f82: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140aa4f8e: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140aa4f9a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140aa4fa6: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140aa4fb5: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140aa4fc1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140aa4fcd: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x140aa4ff0: mov rcx, rbx
    rcx = v2888;

    // 0x140aa5003: imul rdx, r10
    rdx = v3070;

    // 0x140aa5028: mov rcx, rbx
    rcx = v2888;

    // 0x140aa503b: imul rdx, r10
    rdx = v3132;

    // 0x140aa5060: mov rcx, rbx
    rcx = v2888;

    // 0x140aa5073: imul rdx, r10
    rdx = v3194;

    // 0x140aa5098: mov rax, rbx
    rax = v2888;

    // 0x140aa50ab: imul rcx, r10
    rcx = v3256;

    // 0x140aa50c9: mov rax, rbx
    rax = v2888;

    // 0x140aa50dc: imul rcx, r10
    rcx = v3316;

    // 0x140aa50f3: mov rax, rbx
    rax = v2888;

    // 0x140aa5106: imul rcx, r10
    rcx = v3365;

    // 0x140aa5121: mov rcx, rbx
    rcx = v2888;

    // 0x140aa51a2: imul rcx, r10
    rcx = v3554;

    // 0x140aa51bd: mov rcx, rbx
    rcx = v2888;

    // 0x140aa51da: add r11, rcx
    r11 = t1;

    // 0x140aa51e8: imul r8, r10
    r8 = v3436;

    // 0x140aa51f0: imul rax, r10
    rax = v3614;

    // 0x140aa5206: mov r10, rdx
    r10 = v3690;

    // 0x140aa521a: mov r8, rsi
    r8 = v2846;

    // 0x140aa523a: imul rdx, r10
    rdx = v3745;

    // 0x140aa524d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2956;

    // 0x140aa5251: mov r11, rsi
    r11 = v3794;

    // 0x140aa5292: add rbx, rax
    rbx = v3861;

    // 0x140aa529c: mov rdx, r8
    rdx = v3884;

    // 0x140aa52a3: add rdx, rbx
    rdx = v3876;

    // 0x140aa52ec: mov rdi, r10
    rdi = v3914;

    // 0x140aa531b: mov rax, qword ptr [rbp - 0x80]
    rax = v3008;

    // 0x140aa531f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3276;

    // 0x140aa5344: mov rax, qword ptr [rbp - 8]
    rax = v2982;

    // 0x140aa5373: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3839;

    // 0x140aa537e: mov rax, qword ptr [rbp - 0x40]
    rax = v2956;

    // 0x140aa53a3: mov rax, r10
    rax = v3914;

    // 0x140aa5433: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2908;

    // 0x140aa543a: sub r13, r14
    r13 = t2;

    // 0x140aa5453: mov r11, rcx
    r11 = v4468;

    // 0x140aa54ad: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2995;

    // 0x140aa54b4: mov r9, qword ptr [rbp - 0x20]
    r9 = v3385;

    // 0x140aa54e8: mov rsi, r12
    rsi = v4725;

    // 0x140aa54f2: mov rcx, rsi
    rcx = v4743;

    // 0x140aa54f9: mov rdx, rsi
    rdx = v4743;

    // 0x140aa5503: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3465;

    // 0x140aa550a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3495;

    // 0x140aa5511: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3654;

    // 0x140aa552a: mov rdi, r12
    rdi = v4725;

    // 0x140aa5534: mov rcx, rdi
    rcx = v4811;

    // 0x140aa553b: mov rax, rdi
    rax = v4811;

    // 0x140aa5566: mov rdi, r12
    rdi = v4725;

    // 0x140aa5570: mov rcx, rdi
    rcx = v4878;

    // 0x140aa5577: mov r8, rdi
    r8 = v4878;

    // 0x140aa55b1: mov rcx, r12
    rcx = v4959;

    // 0x140aa55b8: mov rdi, r12
    rdi = v4959;

    // 0x140aa55cc: mov r8, qword ptr [rbp - 0x30]
    r8 = v3574;

    // 0x140aa560a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3821;

    // 0x140aa5614: mov rax, qword ptr [rbp - 0x78]
    rax = v4421;

    // 0x140aa561b: mov r11, rsi
    r11 = v5061;

    // 0x140aa5622: add rax, rcx
    rax = v5071;

    // 0x140aa5625: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3690;

    // 0x140aa5629: imul rax, rbx
    rax = v5092;

    // 0x140aa563d: mov r8, rcx
    r8 = v5108;

    // 0x140aa5651: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3773;

    // 0x140aa5666: mov r15, qword ptr [rbp - 0x38]
    r15 = v2846;

    // 0x140aa566d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2844;

    // 0x140aa5674: mov rcx, rdi
    rcx = v5163;

    // 0x140aa5691: imul rax, rbx
    rax = v5187;

    // 0x140aa5695: mov rcx, qword ptr [rbp - 8]
    rcx = v2982;

    // 0x140aa56b6: mov r14, qword ptr [rbp - 0x10]
    r14 = v2888;

    // 0x140aa56be: mov r10, qword ptr [rbp - 0x28]
    r10 = v2874;

    // 0x140aa56c2: imul rcx, r10
    rcx = v5229;

    // 0x140aa56ee: mov r9, rdi
    r9 = v5163;

    // 0x140aa56f1: mov rdi, rbx
    rdi = v5100;

    // 0x140aa56f4: imul rsi, rbx
    rsi = v5264;

    // 0x140aa570c: mov rax, qword ptr [rbp - 0x50]
    rax = v2969;

    // 0x140aa5710: add rax, r11
    rax = t3;

    // 0x140aa5713: imul rax, rbx
    rax = v5324;

    // 0x140aa5717: add rax, r8
    rax = t4;

    // 0x140aa572b: mov rax, r14
    rax = v5227;

    // 0x140aa572e: mov rbx, r14
    rbx = v5227;

    // 0x140aa5741: imul rcx, r10
    rcx = v5378;

    // 0x140aa5745: mov r8, r10
    r8 = v5231;

    // 0x140aa5755: mov rsi, r15
    rsi = v5154;

    // 0x140aa576e: mov r14, r9
    r14 = v5285;

    // 0x140aa5774: imul rdx, rdi
    rdx = v5421;

    // 0x140aa5788: mov r13, qword ptr [rbp - 0x48]
    r13 = v2954;

    // 0x140aa578c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2831;

    // 0x140aa5796: mov rdx, rcx
    rdx = v5480;

    // 0x140aa57b6: imul rcx, rdi
    rcx = v5492;

    // 0x140aa57ca: mov rcx, r13
    rcx = v5468;

    // 0x140aa5804: mov r9, rcx
    r9 = v5588;

    // 0x140aa5824: imul rdx, rdi
    rdx = v5561;

    // 0x140aa582c: imul r9, rdi
    r9 = v5596;

    // 0x140aa5834: imul r10, r8
    r10 = v5617;

    // 0x140aa586c: imul rcx, r9
    rcx = v5705;

    // 0x140aa5884: mov r13, rsi
    r13 = v5401;

    // 0x140aa589d: mov r8, r14
    r8 = v5437;

    // 0x140aa58a3: imul rdx, rdi
    rdx = v5757;

    // 0x140aa58b1: mov r10, qword ptr [rbp - 0x40]
    r10 = v2956;

    // 0x140aa58b5: mov rsi, r10
    rsi = v5806;

    // 0x140aa58c6: mov rax, rsi
    rax = v5810;

    // 0x140aa58cc: mov rcx, rax
    rcx = v5821;

    // 0x140aa58e1: mov rdx, r10
    rdx = v5806;

    // 0x140aa58fe: add rax, rcx
    rax = v5826;

    // 0x140aa5910: add rsi, rsi
    rsi = v5899;

    // 0x140aa591d: lea rcx, [rax + r10]
    rcx = v5914;

    // 0x140aa5921: mov r14, rcx
    r14 = v5916;

    // 0x140aa5924: sub rcx, rsi
    rcx = v5916;

    // 0x140aa592a: mov rsi, rax
    rsi = v5881;

    // 0x140aa596b: mov rax, qword ptr [rbp - 0x48]
    rax = v2954;

    // 0x140aa5989: imul r12, r9
    r12 = v6081;

    // 0x140aa59a1: imul rdx, rdi
    rdx = v6103;

    // 0x140aa59af: mov r14, qword ptr [rbp - 0x58]
    r14 = v3021;

    // 0x140aa59b3: mov rdi, r14
    rdi = v6125;

    // 0x140aa59b6: xor rdi, rsi
    rdi = t5;

    // 0x140aa59b9: imul rdi, rsi
    rdi = t6;

    // 0x140aa59bd: mov rcx, rdi
    rcx = v6136;

    // 0x140aa59c0: shr rcx, 0x3c
    rcx = t7;

    // 0x140aa59c4: mov rax, rdi
    rax = v6136;

    // 0x140aa59c7: shr rax, 0x20
    rax = t8;

    // 0x140aa59cb: shr rax, cl
    rax = t9;

    // 0x140aa59d8: xor rax, rdi
    rax = t10;

    // 0x140aa59db: imul rax, rsi
    rax = t11;

    // 0x140aa59e9: mov rsi, r14
    rsi = v6125;

    // 0x140aa59ec: xor rsi, rdx
    rsi = t12;

    // 0x140aa59ef: imul rsi, rdx
    rsi = t13;

    // 0x140aa59f3: mov rcx, rsi
    rcx = v6206;

    // 0x140aa59f6: shr rcx, 0x3c
    rcx = t14;

    // 0x140aa59fa: mov rdi, rsi
    rdi = v6206;

    // 0x140aa59fd: shr rdi, 0x20
    rdi = t15;

    // 0x140aa5a01: shr rdi, cl
    rdi = t16;

    // 0x140aa5a04: xor rdi, rsi
    rdi = t17;

    // 0x140aa5a07: imul rdi, rdx
    rdi = t18;

    // 0x140aa5a0b: xor rdi, rax
    rdi = t19;

    // 0x140aa5a18: xor rsi, rdi
    rsi = t20;

    // 0x140aa5a25: mov rdi, r14
    rdi = v6125;

    // 0x140aa5a28: xor rdi, rdx
    rdi = t21;

    // 0x140aa5a2b: imul rdi, rdx
    rdi = t22;

    // 0x140aa5a2f: mov rcx, rdi
    rcx = v6273;

    // 0x140aa5a32: shr rcx, 0x3c
    rcx = t23;

    // 0x140aa5a36: mov r10, rdi
    r10 = v6273;

    // 0x140aa5a39: shr r10, 0x20
    r10 = t24;

    // 0x140aa5a3d: shr r10, cl
    r10 = t25;

    // 0x140aa5a40: xor r10, rdi
    r10 = t26;

    // 0x140aa5a43: imul r10, rdx
    r10 = t27;

    // 0x140aa5a47: xor r10, rax
    r10 = t28;

    // 0x140aa5a54: xor rcx, r10
    rcx = t29;

    // 0x140aa5a59: or rcx, rsi
    rcx = t30;

    // 0x140aa5a5c: sete dl
    rdx = t31;

    // 0x140aa5a69: mov rdi, r14
    rdi = v6125;

    // 0x140aa5a6c: xor rdi, rsi
    rdi = t32;

    // 0x140aa5a6f: imul rdi, rsi
    rdi = t33;

    // 0x140aa5a73: mov rcx, rdi
    rcx = v6356;

    // 0x140aa5a76: shr rcx, 0x3c
    rcx = t34;

    // 0x140aa5a7a: mov r10, rdi
    r10 = v6356;

    // 0x140aa5a7d: shr r10, 0x20
    r10 = t35;

    // 0x140aa5a81: shr r10, cl
    r10 = t36;

    // 0x140aa5a84: xor r10, rdi
    r10 = t37;

    // 0x140aa5a87: imul r10, rsi
    r10 = t38;

    // 0x140aa5a8b: xor r10, rax
    r10 = t39;

    // 0x140aa5a9d: sete sil
    rsi = t40;

    // 0x140aa5aa1: mov rbx, rsi
    rbx = v6420;

    // 0x140aa5aae: mov r12, qword ptr [rbp - 0x70]
    r12 = v2818;

    // 0x140aa5ab2: mov r10, r12
    r10 = v6426;

    // 0x140aa5ab5: xor r10, rdi
    r10 = t41;

    // 0x140aa5ab8: imul r10, rdi
    r10 = t42;

    // 0x140aa5abc: mov rcx, r10
    rcx = v6437;

    // 0x140aa5abf: shr rcx, 0x3c
    rcx = t43;

    // 0x140aa5ac3: mov rsi, r10
    rsi = v6437;

    // 0x140aa5ac6: shr rsi, 0x20
    rsi = t44;

    // 0x140aa5aca: shr rsi, cl
    rsi = t45;

    // 0x140aa5adb: and ebx, edx
    rbx = t46;

    // 0x140aa5add: mov r8, rbx
    r8 = v6480;

    // 0x140aa5ae0: xor rsi, r10
    rsi = t47;

    // 0x140aa5ae3: imul rsi, rdi
    rsi = t48;

    // 0x140aa5af1: mov r9, r12
    r9 = v6426;

    // 0x140aa5af4: xor r9, rdi
    r9 = t49;

    // 0x140aa5af7: imul r9, rdi
    r9 = t50;

    // 0x140aa5afb: mov rcx, r9
    rcx = v6511;

    // 0x140aa5afe: shr rcx, 0x3c
    rcx = t51;

    // 0x140aa5b02: mov rdx, r9
    rdx = v6511;

    // 0x140aa5b05: shr rdx, 0x20
    rdx = t52;

    // 0x140aa5b09: shr rdx, cl
    rdx = t53;

    // 0x140aa5b0c: xor rdx, r9
    rdx = t54;

    // 0x140aa5b0f: imul rdx, rdi
    rdx = t55;

    // 0x140aa5b13: xor rsi, rdx
    rsi = t56;

    // 0x140aa5b20: mov r9, r12
    r9 = v6426;

    // 0x140aa5b23: xor r9, rdi
    r9 = t57;

    // 0x140aa5b26: imul r9, rdi
    r9 = t58;

    // 0x140aa5b2a: mov rcx, r9
    rcx = v6569;

    // 0x140aa5b2d: shr rcx, 0x3c
    rcx = t59;

    // 0x140aa5b31: mov r10, r9
    r10 = v6569;

    // 0x140aa5b34: shr r10, 0x20
    r10 = t60;

    // 0x140aa5b38: shr r10, cl
    r10 = t61;

    // 0x140aa5b45: xor rcx, rsi
    rcx = t62;

    // 0x140aa5b48: xor r10, r9
    r10 = t63;

    // 0x140aa5b4b: imul r10, rdi
    r10 = t64;

    // 0x140aa5b4f: xor r10, rdx
    r10 = t65;

    // 0x140aa5b5c: xor rsi, r10
    rsi = t66;

    // 0x140aa5b5f: or rsi, rcx
    rsi = t67;

    // 0x140aa5b6c: mov r9, r12
    r9 = v6426;

    // 0x140aa5b6f: xor r9, rdi
    r9 = t68;

    // 0x140aa5b72: imul r9, rdi
    r9 = t69;

    // 0x140aa5b76: mov rcx, r9
    rcx = v6652;

    // 0x140aa5b79: shr rcx, 0x3c
    rcx = t70;

    // 0x140aa5b7d: mov r10, r9
    r10 = v6652;

    // 0x140aa5b80: shr r10, 0x20
    r10 = t71;

    // 0x140aa5b84: shr r10, cl
    r10 = t72;

    // 0x140aa5b87: xor r10, r9
    r10 = t73;

    // 0x140aa5b8a: imul r10, rdi
    r10 = t74;

    // 0x140aa5b8e: xor r10, rdx
    r10 = t75;

    // 0x140aa5b9b: xor rcx, r10
    rcx = t76;

    // 0x140aa5b9e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2874;

    // 0x140aa5ba7: or rcx, rsi
    rcx = t77;

    // 0x140aa5bb0: sete r13b
    r13 = t78;

    // 0x140aa5bb4: and r13d, edi
    r13 = t79;

    // 0x140aa5bc1: mov rdi, r14
    rdi = v6125;

    // 0x140aa5bc4: imul r9, r14
    r9 = t80;

    // 0x140aa5bc8: mov r15, qword ptr [rbp - 0x30]
    r15 = v5061;

    // 0x140aa5bcc: add r9, r15
    r9 = t81;

    // 0x140aa5bd3: imul r9, r8
    r9 = t82;

    // 0x140aa5bd7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3821;

    // 0x140aa5bde: add rcx, r9
    rcx = t83;

    // 0x140aa5bef: mov r10, r14
    r10 = v6125;

    // 0x140aa5bf2: sub r10, rcx
    r10 = t84;

    // 0x140aa5bff: add r10, rcx
    r10 = t85;

    // 0x140aa5c10: mov rcx, qword ptr [rbp - 8]
    rcx = v5625;

    // 0x140aa5c20: mov rcx, r13
    rcx = v6731;

    // 0x140aa5c27: or rcx, r11
    rcx = t86;

    // 0x140aa5c35: imul rcx, r10
    rcx = t87;

    // 0x140aa5c40: sub r15, rcx
    r15 = t88;

    // 0x140aa5c43: sub r15, r9
    r15 = t89;

    // 0x140aa5c46: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5640;

    // 0x140aa5c4a: add r15, qword ptr [rcx + r14]
    r15 = v6918;

    // 0x140aa5c5c: xor rdi, rsi
    rdi = t90;

    // 0x140aa5c5f: imul rdi, rsi
    rdi = t91;

    // 0x140aa5c63: mov rcx, rdi
    rcx = v6956;

    // 0x140aa5c66: shr rcx, 0x3c
    rcx = t92;

    // 0x140aa5c6a: mov r9, rdi
    r9 = v6956;

    // 0x140aa5c6d: shr r9, 0x20
    r9 = t93;

    // 0x140aa5c71: shr r9, cl
    r9 = t94;

    // 0x140aa5c74: xor r9, rdi
    r9 = t95;

    // 0x140aa5c77: mov r10, r9
    r10 = v6985;

    // 0x140aa5c84: mov r9, r12
    r9 = v6426;

    // 0x140aa5c87: xor r9, rdi
    r9 = t96;

    // 0x140aa5c8a: imul r9, rdi
    r9 = t97;

    // 0x140aa5c8e: mov rcx, r9
    rcx = v7005;

    // 0x140aa5c91: shr rcx, 0x3c
    rcx = t98;

    // 0x140aa5c95: mov rbx, r9
    rbx = v7005;

    // 0x140aa5c98: shr rbx, 0x20
    rbx = t99;

    // 0x140aa5c9c: shr rbx, cl
    rbx = t100;

    // 0x140aa5c9f: imul r10, rsi
    r10 = t101;

    // 0x140aa5ca3: xor r10, rax
    r10 = t102;

    // 0x140aa5caa: xor rbx, r9
    rbx = t103;

    // 0x140aa5cad: imul rbx, rdi
    rbx = t104;

    // 0x140aa5cb1: xor rbx, rdx
    rbx = t105;

    // 0x140aa5cb4: mov rcx, rbx
    rcx = v7067;

    // 0x140aa5cc5: add rax, r10
    rax = t106;

    // 0x140aa5cc8: imul rax, r8
    rax = t107;

    // 0x140aa5cd6: sub rsi, rax
    rsi = t108;

    // 0x140aa5cd9: imul rsi, r11
    rsi = v7103;

    // 0x140aa5cdd: add rsi, rax
    rsi = t109;

    // 0x140aa5ce0: sub rcx, rsi
    rcx = t110;

    // 0x140aa5ced: add rax, rcx
    rax = t111;

    // 0x140aa5cfa: mov r10, qword ptr [rbp - 0x40]
    r10 = v2956;

    // 0x140aa5cfe: mov r9, r10
    r9 = v7143;

    // 0x140aa5d01: xor r9, rdi
    r9 = v7141;

    // 0x140aa5d08: mov rcx, r9
    rcx = v7154;

    // 0x140aa5d0f: mov rdx, r9
    rdx = v7154;

    // 0x140aa5d19: imul rax, r13
    rax = t112;

    // 0x140aa5d1d: add rax, rsi
    rax = t113;

    // 0x140aa5d31: mov r9, r10
    r9 = v7143;

    // 0x140aa5d34: mov r11, r10
    r11 = v7143;

    // 0x140aa5d37: xor r9, rdi
    r9 = v7206;

    // 0x140aa5d3e: mov rcx, r9
    rcx = v7219;

    // 0x140aa5d45: mov rsi, r9
    rsi = v7219;

    // 0x140aa5d63: mov r9, r10
    r9 = v7143;

    // 0x140aa5d66: xor r9, rdi
    r9 = v7266;

    // 0x140aa5d6d: mov rcx, r9
    rcx = v7277;

    // 0x140aa5d74: mov r10, r9
    r10 = v7277;

    // 0x140aa5da2: mov r9, qword ptr [rbp - 0x98]
    r9 = v5676;

    // 0x140aa5dac: mov r14, qword ptr [rbp - 0x38]
    r14 = v2846;

    // 0x140aa5dbd: sub rdx, rax
    rdx = t114;

    // 0x140aa5dc8: imul rdx, r8
    rdx = v7357;

    // 0x140aa5ddf: mov r8, r11
    r8 = v7210;

    // 0x140aa5de2: xor r8, rdi
    r8 = v7398;

    // 0x140aa5de9: mov rcx, r8
    rcx = v7409;

    // 0x140aa5df0: mov r9, r8
    r9 = v7409;

    // 0x140aa5e2b: mov r8, r11
    r8 = v7210;

    // 0x140aa5e2e: xor r8, rdi
    r8 = v7479;

    // 0x140aa5e35: mov rcx, r8
    rcx = v7490;

    // 0x140aa5e3c: mov r9, r8
    r9 = v7490;

    // 0x140aa5e57: mov rcx, r9
    rcx = v7530;

    // 0x140aa5e5a: sub rcx, rax
    rcx = t115;

    // 0x140aa5e5d: sub rcx, rdx
    rcx = t116;

    // 0x140aa5e6a: add rsi, rcx
    rsi = t117;

    // 0x140aa5e77: mov r13, qword ptr [rbp - 0x80]
    r13 = v3008;

    // 0x140aa5e7b: mov r9, r13
    r9 = v7578;

    // 0x140aa5e7e: xor r9, rdi
    r9 = t118;

    // 0x140aa5e81: imul r9, rdi
    r9 = t119;

    // 0x140aa5e85: mov rcx, r9
    rcx = v7589;

    // 0x140aa5e88: shr rcx, 0x3c
    rcx = t120;

    // 0x140aa5e8c: mov r8, r9
    r8 = v7589;

    // 0x140aa5e8f: shr r8, 0x20
    r8 = t121;

    // 0x140aa5e93: shr r8, cl
    r8 = t122;

    // 0x140aa5ea0: mov r11, r13
    r11 = v7578;

    // 0x140aa5ea3: xor r11, r10
    r11 = t123;

    // 0x140aa5ea6: imul r11, r10
    r11 = t124;

    // 0x140aa5eaa: mov rcx, r11
    rcx = v7629;

    // 0x140aa5ead: shr rcx, 0x3c
    rcx = t125;

    // 0x140aa5eb1: mov rbx, r11
    rbx = v7629;

    // 0x140aa5eb4: shr rbx, 0x20
    rbx = t126;

    // 0x140aa5eb8: shr rbx, cl
    rbx = t127;

    // 0x140aa5ebb: xor r8, r9
    r8 = t128;

    // 0x140aa5ebe: imul r8, rdi
    r8 = t129;

    // 0x140aa5ec2: xor rbx, r11
    rbx = t130;

    // 0x140aa5ec5: imul rbx, r10
    rbx = t131;

    // 0x140aa5ec9: xor rbx, r8
    rbx = t132;

    // 0x140aa5ed6: xor r9, rbx
    r9 = t133;

    // 0x140aa5ee3: mov r10, r13
    r10 = v7578;

    // 0x140aa5ee6: xor r10, rdi
    r10 = t134;

    // 0x140aa5ee9: imul r10, rdi
    r10 = t135;

    // 0x140aa5eed: mov rcx, r10
    rcx = v7707;

    // 0x140aa5ef0: shr rcx, 0x3c
    rcx = t136;

    // 0x140aa5ef4: mov r11, r10
    r11 = v7707;

    // 0x140aa5ef7: shr r11, 0x20
    r11 = t137;

    // 0x140aa5efb: shr r11, cl
    r11 = t138;

    // 0x140aa5efe: xor r11, r10
    r11 = t139;

    // 0x140aa5f01: imul r11, rdi
    r11 = t140;

    // 0x140aa5f05: xor r11, r8
    r11 = t141;

    // 0x140aa5f12: xor rcx, r11
    rcx = t142;

    // 0x140aa5f1c: mov r10, qword ptr [rbp - 0x60]
    r10 = v3690;

    // 0x140aa5f23: lea r15, [rdx + rsi]
    r15 = v7378;

    // 0x140aa5f27: add r15, rax
    r15 = t143;

    // 0x140aa5f34: sub rdi, r15
    rdi = t144;

    // 0x140aa5f3f: imul rdi, r11
    rdi = v7790;

    // 0x140aa5f43: or rcx, r9
    rcx = t145;

    // 0x140aa5f46: sete bl
    rbx = t146;

    // 0x140aa5f49: and bl, r10b
    rbx = t147;

    // 0x140aa5f56: mov r10, r13
    r10 = v7578;

    // 0x140aa5f59: xor r10, r9
    r10 = t148;

    // 0x140aa5f5c: imul r10, r9
    r10 = t149;

    // 0x140aa5f60: mov rcx, r10
    rcx = v7842;

    // 0x140aa5f63: shr rcx, 0x3c
    rcx = t150;

    // 0x140aa5f67: mov r11, r10
    r11 = v7842;

    // 0x140aa5f6a: shr r11, 0x20
    r11 = t151;

    // 0x140aa5f6e: shr r11, cl
    r11 = t152;

    // 0x140aa5f71: xor r11, r10
    r11 = t153;

    // 0x140aa5f74: imul r11, r9
    r11 = t154;

    // 0x140aa5f78: xor r11, r8
    r11 = t155;

    // 0x140aa5f8b: sete r9b
    r9 = t156;

    // 0x140aa5f8f: mov r11, r9
    r11 = v7906;

    // 0x140aa5f9c: mov r10, r13
    r10 = v7578;

    // 0x140aa5f9f: xor r10, r9
    r10 = t157;

    // 0x140aa5fa2: imul r10, r9
    r10 = t158;

    // 0x140aa5fa6: mov rcx, r10
    rcx = v7921;

    // 0x140aa5fa9: shr rcx, 0x3c
    rcx = t159;

    // 0x140aa5fad: mov r14, r10
    r14 = v7921;

    // 0x140aa5fb0: shr r14, 0x20
    r14 = t160;

    // 0x140aa5fb4: shr r14, cl
    r14 = t161;

    // 0x140aa5fb7: movzx ecx, bl
    rcx = t162;

    // 0x140aa5fba: and r11d, ecx
    r11 = t163;

    // 0x140aa5fbd: xor r14, r10
    r14 = t164;

    // 0x140aa5fc0: imul r14, r9
    r14 = t165;

    // 0x140aa5fc4: xor r14, r8
    r14 = t166;

    // 0x140aa5fcb: mov rcx, r14
    rcx = v7973;

    // 0x140aa5fce: sub rcx, rax
    rcx = t167;

    // 0x140aa5fd1: sub rcx, rdx
    rcx = t168;

    // 0x140aa5fd4: sub rcx, rsi
    rcx = v8001;

    // 0x140aa5fd7: sub rcx, rdi
    rcx = t169;

    // 0x140aa5fe4: add rax, rcx
    rax = t170;

    // 0x140aa5fe7: mov rcx, r15
    rcx = v7780;

    // 0x140aa5fea: add rcx, qword ptr [rbp - 0xf8]
    rcx = t171;

    // 0x140aa5ff1: add rcx, rdi
    rcx = t172;

    // 0x140aa5ff4: imul rax, r11
    rax = t173;

    // 0x140aa5ff8: mov r15, r11
    r15 = v7955;

    // 0x140aa6002: add rcx, rax
    rcx = t174;

    // 0x140aa6016: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2844;

    // 0x140aa6021: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6487;

    // 0x140aa6025: or rdi, qword ptr [rbp - 0x28]
    rdi = t175;

    // 0x140aa6029: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6851;

    // 0x140aa602d: mov r14, rcx
    r14 = v8106;

    // 0x140aa6030: mov r11, qword ptr [rbp - 0x10]
    r11 = v7365;

    // 0x140aa603e: or r14, r12
    r14 = v8112;

    // 0x140aa6041: or r14, rdi
    r14 = t176;

    // 0x140aa6044: or rdi, rcx
    rdi = t177;

    // 0x140aa604e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2805;

    // 0x140aa6055: lea rcx, [rax + r8]
    rcx = t178;

    // 0x140aa6063: lea rsi, [rcx + rdx]
    rsi = t179;

    // 0x140aa6067: imul rsi, rdi
    rsi = t180;

    // 0x140aa606b: sub rdx, rsi
    rdx = t181;

    // 0x140aa606e: add rax, rdx
    rax = t182;

    // 0x140aa6071: add rdx, rcx
    rdx = t183;

    // 0x140aa6074: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2846;

    // 0x140aa607e: mov rbx, qword ptr [rbp - 8]
    rbx = v6838;

    // 0x140aa6082: mov rdi, rbx
    rdi = v8215;

    // 0x140aa6088: add r13, rax
    r13 = t184;

    // 0x140aa608b: imul r13, r11
    r13 = v8226;

    // 0x140aa608f: sub rax, r13
    rax = t185;

    // 0x140aa6092: add rax, rdi
    rax = v8238;

    // 0x140aa60a3: add rsi, rcx
    rsi = t186;

    // 0x140aa60a6: sub rdx, r13
    rdx = t187;

    // 0x140aa60a9: add rsi, r13
    rsi = t188;

    // 0x140aa60b0: sub rax, rdx
    rax = v8246;

    // 0x140aa60b3: add rsi, rdx
    rsi = v8276;

    // 0x140aa60c0: add rcx, rsi
    rcx = t189;

    // 0x140aa60c3: or r15, qword ptr [rbp - 0x58]
    r15 = t190;

    // 0x140aa60c7: imul rax, r15
    rax = t191;

    // 0x140aa60cf: add rcx, rax
    rcx = t192;

    // 0x140aa60e3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2954;

    // 0x140aa6106: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x140aa610a: add rdx, rcx
    rdx = t193;

    // 0x140aa610d: imul rdx, r14
    rdx = t194;

    // 0x140aa6111: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2941;

    // 0x140aa6118: add rcx, rsi
    rcx = t195;

    // 0x140aa611b: sub rcx, rdx
    rcx = t196;

    // 0x140aa611e: add rdx, rax
    rdx = t197;

    // 0x140aa612b: add rax, rdx
    rax = t198;

    // 0x140aa612e: imul rcx, r15
    rcx = t199;

    // 0x140aa6132: add rax, rcx
    rax = t200;

    // 0x140aa6139: mov rcx, rsi
    rcx = v8393;

    // 0x140aa613c: sub rcx, r8
    rcx = t201;

    // 0x140aa613f: mov rax, r14
    rax = v8137;

    // 0x140aa6142: or rax, r15
    rax = t202;

    // 0x140aa6145: imul rcx, rax
    rcx = t203;

    // 0x140aa6149: add rcx, r8
    rcx = t204;

    // 0x140aa616e: imul rdx, rax
    rdx = t205;

    // 0x140aa618d: add rcx, rdx
    rcx = t206;

    // 0x140aa6197: imul r14, qword ptr [rbp - 0x138]
    r14 = t207;

    // 0x140aa619f: mov rsi, rbx
    rsi = v8215;

    // 0x140aa61a4: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2995;

    // 0x140aa61ab: or eax, edx
    rax = t208;

    // 0x140aa61ad: lea ecx, [rbx + rdx]
    rcx = t209;

    // 0x140aa61b0: mov esi, ecx
    rsi = t209;

    // 0x140aa61b4: mov edi, edx
    rdi = t210;

    // 0x140aa61bb: and edi, eax
    rdi = t211;

    // 0x140aa61bd: and esi, eax
    rsi = t212;

    // 0x140aa61c7: mov r15, rbx
    r15 = v8215;

    // 0x140aa61ca: mov r12, rbx
    r12 = v8215;

    // 0x140aa61d1: mov rax, rdx
    rax = v8557;

    // 0x140aa61d4: shr rax, 0x17
    rax = t213;

    // 0x140aa61d8: mov r8d, eax
    r8 = t214;

    // 0x140aa61db: and r8d, r10d
    r8 = t215;

    // 0x140aa61de: lea r9d, [r15 + rax]
    r9 = t216;

    // 0x140aa61e2: or eax, r15d
    rax = t217;

    // 0x140aa61f1: seta r11b
    r11 = t218;

    // 0x140aa61f5: add r9d, ebx
    r9 = t216;

    // 0x140aa61f8: mov esi, r9d
    rsi = t216;

    // 0x140aa61fb: and esi, r10d
    rsi = t219;

    // 0x140aa6201: sub r9d, r11d
    r9 = t220;

    // 0x140aa6204: and r10d, r9d
    r10 = t221;

    // 0x140aa6207: shl r9, 0x17
    r9 = t222;

    // 0x140aa620b: or rcx, r9
    rcx = v8729;

    // 0x140aa6216: mov rdi, rdx
    rdi = v8557;

    // 0x140aa6219: shr rdi, 0x2e
    rdi = t223;

    // 0x140aa6220: or r9d, edi
    r9 = t224;

    // 0x140aa6235: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5787;

    // 0x140aa623c: mov r12, qword ptr [rbp - 0xb0]
    r12 = v6165;

    // 0x140aa626d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8070;

    // 0x140aa6274: lea r15, [r13 + rsi + 0x4b58c]
    r15 = t225;

    // 0x140aa627c: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2673;

    // 0x140aa6286: mov r10, qword ptr [rbp - 0x100]
    r10 = v8336;

    // 0x140aa6291: mov r10, qword ptr [rbp - 0x70]
    r10 = v8433;

    // 0x140aa6299: mov r10, qword ptr [rbp - 0xe8]
    r10 = v8475;

    // 0x140aa62a7: mov r10, qword ptr [rbp - 0xd8]
    r10 = v8530;

    // 0x140aa62b5: mov r10, rsi
    r10 = v8873;

    // 0x140aa62b8: seta dl
    rdx = t226;

    // 0x140aa62bb: add eax, r11d
    rax = t227;

    // 0x140aa62be: neg eax
    rax = t228;

    // 0x140aa62c7: sete sil
    rsi = t229;

    // 0x140aa62cb: and esi, r11d
    rsi = t230;

    // 0x140aa62ce: or esi, edx
    rsi = t231;

    // 0x140aa62d0: add esi, r9d
    rsi = t232;

    // 0x140aa62d3: mov rdx, qword ptr [rbp - 8]
    rdx = v8743;

    // 0x140aa62d7: add edx, edi
    rdx = t233;

    // 0x140aa62d9: add edx, r8d
    rdx = t233;

    // 0x140aa62dc: sub edx, esi
    rdx = t234;

    // 0x140aa62e8: and rcx, rax
    rcx = t235;

    // 0x140aa62eb: shl rdx, 0x2e
    rdx = t236;

    // 0x140aa62ef: or rcx, rdx
    rcx = t237;

    // 0x140aa62f2: mov rax, rcx
    rax = v9045;

    // 0x140aa62f5: sub rax, r14
    rax = t238;

    // 0x140aa6302: add rax, rdx
    rax = t239;

    // 0x140aa630f: add rdx, r14
    rdx = t240;

    // 0x140aa6312: mov r9, qword ptr [rbp - 0x80]
    r9 = v8314;

    // 0x140aa6316: imul rax, r9
    rax = t241;

    // 0x140aa631a: add rdx, rax
    rdx = t242;

    // 0x140aa632e: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2844;

    // 0x140aa6351: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2956;

    // 0x140aa6355: add rdi, rsi
    rdi = v9121;

    // 0x140aa635b: mov r8, qword ptr [rbp - 0x108]
    r8 = v8144;

    // 0x140aa6362: imul r8, rdi
    r8 = t243;

    // 0x140aa6366: sub rax, r8
    rax = t244;

    // 0x140aa6369: add rax, rsi
    rax = t245;

    // 0x140aa636c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6028;

    // 0x140aa6373: add rsi, rax
    rsi = t246;

    // 0x140aa6376: mov r14, qword ptr [rbp - 0x10]
    r14 = v7365;

    // 0x140aa637a: imul rsi, r14
    rsi = v9165;

    // 0x140aa637e: sub rax, rsi
    rax = t247;

    // 0x140aa6381: add rax, qword ptr [rbp - 0x78]
    rax = t248;

    // 0x140aa6385: sub rdi, r8
    rdi = t249;

    // 0x140aa6388: sub rdi, rsi
    rdi = t250;

    // 0x140aa638b: mov r12, qword ptr [rbp - 0x110]
    r12 = v7472;

    // 0x140aa6396: sub rax, rdi
    rax = v9187;

    // 0x140aa6399: add rax, qword ptr [rbp - 0xd0]
    rax = v9217;

    // 0x140aa63a0: add r8, rdx
    r8 = t251;

    // 0x140aa63a3: add r8, rsi
    r8 = t252;

    // 0x140aa63a6: add r8, rdi
    r8 = v9241;

    // 0x140aa63b3: add rdx, r8
    rdx = t253;

    // 0x140aa63b6: imul rax, r9
    rax = t254;

    // 0x140aa63ba: add rdx, rax
    rdx = t255;

    // 0x140aa63c4: mov rax, qword ptr [rbp - 0xf0]
    rax = v2995;

    // 0x140aa63cb: sub rcx, rax
    rcx = t256;

    // 0x140aa63ce: imul rcx, r9
    rcx = t257;

    // 0x140aa63d2: add rcx, rax
    rcx = t258;

    // 0x140aa63dc: mov r11, qword ptr [rbp - 0x48]
    r11 = v2954;

    // 0x140aa63e0: mov rax, r11
    rax = v9323;

    // 0x140aa63e3: sub rax, qword ptr [rbp - 0x88]
    rax = t259;

    // 0x140aa63f4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2846;

    // 0x140aa63fb: add rax, rcx
    rax = t260;

    // 0x140aa63fe: mov r8, qword ptr [rbp - 0x128]
    r8 = v6895;

    // 0x140aa6405: sub rax, r8
    rax = t261;

    // 0x140aa6412: add rcx, rax
    rcx = t262;

    // 0x140aa6415: imul rcx, r14
    rcx = v9366;

    // 0x140aa6419: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6815;

    // 0x140aa6420: sub rsi, r8
    rsi = t263;

    // 0x140aa6423: sub rsi, rcx
    rsi = t264;

    // 0x140aa642a: mov rax, qword ptr [rbp - 0x30]
    rax = v6928;

    // 0x140aa642e: sub rax, rcx
    rax = t265;

    // 0x140aa6431: sub rax, rsi
    rax = v9402;

    // 0x140aa6434: mov rdi, rsi
    rdi = v9396;

    // 0x140aa6437: imul rax, r9
    rax = t266;

    // 0x140aa643b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6767;

    // 0x140aa6442: add rsi, qword ptr [rbp - 0xc8]
    rsi = t267;

    // 0x140aa6449: add rsi, r8
    rsi = t268;

    // 0x140aa644c: add rsi, rcx
    rsi = t269;

    // 0x140aa644f: add rsi, rdi
    rsi = v9442;

    // 0x140aa6452: add rsi, rax
    rsi = t270;

    // 0x140aa6473: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2792;

    // 0x140aa647d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6487;

    // 0x140aa6481: imul rdx, rsi
    rdx = t271;

    // 0x140aa6488: sub rcx, rdx
    rcx = t272;

    // 0x140aa6495: add rax, rcx
    rax = t273;

    // 0x140aa6498: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6866;

    // 0x140aa649f: imul rax, r9
    rax = t274;

    // 0x140aa64a3: add rax, rdx
    rax = t275;

    // 0x140aa64a6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7530;

    // 0x140aa64ad: sub rdx, rax
    rdx = t276;

    // 0x140aa64ba: add rcx, rdx
    rcx = t277;

    // 0x140aa64c1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7973;

    // 0x140aa64c5: sub rdx, rax
    rdx = t278;

    // 0x140aa64c8: sub rdx, rcx
    rdx = v9570;

    // 0x140aa64cb: mov r8, rdx
    r8 = v9578;

    // 0x140aa64d8: add rdx, r8
    rdx = t279;

    // 0x140aa64db: add rax, rdi
    rax = t280;

    // 0x140aa64de: add rax, rcx
    rax = v9598;

    // 0x140aa64eb: add rcx, rax
    rcx = t281;

    // 0x140aa64ee: mov rbx, qword ptr [rbp - 0x120]
    rbx = v7955;

    // 0x140aa64f5: imul rdx, rbx
    rdx = t282;

    // 0x140aa64f9: add rcx, rdx
    rcx = t283;

    // 0x140aa650d: imul rax, rsi
    rax = t284;

    // 0x140aa6511: mov r8, rsi
    r8 = v9498;

    // 0x140aa6514: mov rcx, r11
    rcx = v9323;

    // 0x140aa6517: add rax, r11
    rax = t285;

    // 0x140aa651a: mov r11, qword ptr [rbp - 0x20]
    r11 = v7038;

    // 0x140aa651e: sub rcx, r11
    rcx = t286;

    // 0x140aa652b: add rdx, rcx
    rdx = t287;

    // 0x140aa652e: imul rdx, qword ptr [rbp - 0x50]
    rdx = v9679;

    // 0x140aa6533: add rcx, qword ptr [rbp - 0x18]
    rcx = t288;

    // 0x140aa6537: sub rcx, rdx
    rcx = t289;

    // 0x140aa6544: add rsi, rcx
    rsi = t290;

    // 0x140aa6547: imul rsi, qword ptr [rbp - 0x28]
    rsi = t291;

    // 0x140aa654c: mov rcx, r11
    rcx = v9667;

    // 0x140aa654f: add rcx, rdi
    rcx = t292;

    // 0x140aa6552: add rcx, rdx
    rcx = t293;

    // 0x140aa6555: mov rdx, rcx
    rdx = v9731;

    // 0x140aa6562: add rcx, rdx
    rcx = t294;

    // 0x140aa6565: add rcx, rsi
    rcx = t295;

    // 0x140aa6579: imul rcx, r8
    rcx = t296;

    // 0x140aa6587: add rdx, rcx
    rdx = t297;

    // 0x140aa658a: imul rdx, r9
    rdx = t298;

    // 0x140aa658e: sub rcx, rdx
    rcx = t299;

    // 0x140aa659b: add rsi, rcx
    rsi = t300;

    // 0x140aa659e: imul rsi, r14
    rsi = v9800;

    // 0x140aa65a2: sub rcx, rsi
    rcx = t301;

    // 0x140aa65a5: mov rdi, r12
    rdi = v9211;

    // 0x140aa65ac: sub rcx, rdi
    rcx = v9812;

    // 0x140aa65af: mov r8, rdi
    r8 = v9822;

    // 0x140aa65bc: add rdi, rcx
    rdi = t302;

    // 0x140aa65bf: imul rdi, qword ptr [rbp - 0x58]
    rdi = v9838;

    // 0x140aa65c4: sub rcx, rdi
    rcx = t303;

    // 0x140aa65c7: add rcx, r13
    rcx = t304;

    // 0x140aa65ca: imul rcx, rbx
    rcx = t305;

    // 0x140aa65ce: add rax, rdx
    rax = t306;

    // 0x140aa65d1: add rax, rsi
    rax = t307;

    // 0x140aa65d4: add rax, r8
    rax = v9878;

    // 0x140aa65d7: add rax, rdi
    rax = t308;

    // 0x140aa65da: add rax, rcx
    rax = t309;

    // 0x140aa65e7: add rcx, rax
    rcx = t310;

    // 0x140aa65ea: add rcx, r15
    rcx = t311;

    // 0x140aa65ed: mov r12, r10
    r12 = v8938;

    // 0x140aa65f7: pop rbp
    rbp = v2057;

    // 0x140443c2d: mov rsp, r12
    rsp = v9928;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8886;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8899;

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
    rsi = v8912;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9088;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9271;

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
    rbx = v9304;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9458;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9962;

    // 0x14014ff7b: mov rax, rcx
    rax = v9956;

    // 0x14014ff88: mov r10, rsi
    r10 = v10090;

    // 0x14014ff8b: imul r10, r8
    r10 = t312;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10098;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t313;

    // 0x14014ff96: mov rcx, r10
    rcx = v10098;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t314;

    // 0x14014ff9d: shr rbx, cl
    rbx = t315;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10012;

    // 0x14014ffa3: xor rbx, r10
    rbx = t316;

    // 0x14014ffa6: imul rbx, r8
    rbx = t317;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t318;

    // 0x14014ffad: shl rax, 0x30
    rax = t319;

    // 0x14014ffb1: or rax, r9
    rax = t320;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t321;

    // 0x14014ffc9: neg rcx
    rcx = t322;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t323;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t324;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t325;

    // 0x14014fff8: imul rdx, rbx
    rdx = t326;

    // 0x140150003: sub r9, rdx
    r9 = t327;

    // 0x140150006: mov rdx, rax
    rdx = v10154;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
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
    *(uint8_t*)0x7fff001fee77 = t335;
    *(uint8_t*)0x7fff001fee76 = t336;
    *(uint8_t*)0x7fff001fee75 = t337;
    *(uint8_t*)0x7fff001fee74 = t338;
    *(uint8_t*)0x7fff001fee73 = t339;
    *(uint8_t*)0x7fff001fee72 = t340;
    *(uint8_t*)0x7fff001fee71 = t341;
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
    *(uint8_t*)0x7fff001fee97 = t342;
    *(uint8_t*)0x7fff001fee96 = t343;
    *(uint8_t*)0x7fff001fee95 = t344;
    *(uint8_t*)0x7fff001fee94 = t345;
    *(uint8_t*)0x7fff001fee93 = t346;
    *(uint8_t*)0x7fff001fee92 = t347;
    *(uint8_t*)0x7fff001fee91 = t348;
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
    *(uint8_t*)0x7fff001feecf = t349;
    *(uint8_t*)0x7fff001feece = t350;
    *(uint8_t*)0x7fff001feecd = t351;
    *(uint8_t*)0x7fff001feecc = t352;
    *(uint8_t*)0x7fff001feecb = t353;
    *(uint8_t*)0x7fff001feeca = t354;
    *(uint8_t*)0x7fff001feec9 = t355;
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
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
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
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t370;
    *(uint8_t*)0x7fff001fef3e = t371;
    *(uint8_t*)0x7fff001fef3d = t372;
    *(uint8_t*)0x7fff001fef3c = t373;
    *(uint8_t*)0x7fff001fef3b = t374;
    *(uint8_t*)0x7fff001fef3a = t375;
    *(uint8_t*)0x7fff001fef39 = t376;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t377;
    *(uint8_t*)0x7fff001fef46 = t378;
    *(uint8_t*)0x7fff001fef45 = t379;
    *(uint8_t*)0x7fff001fef44 = t380;
    *(uint8_t*)0x7fff001fef43 = t381;
    *(uint8_t*)0x7fff001fef42 = t382;
    *(uint8_t*)0x7fff001fef41 = t383;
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
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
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
    *(uint8_t*)0x7fff001fef97 = t391;
    *(uint8_t*)0x7fff001fef96 = t392;
    *(uint8_t*)0x7fff001fef95 = t393;
    *(uint8_t*)0x7fff001fef94 = t394;
    *(uint8_t*)0x7fff001fef93 = t395;
    *(uint8_t*)0x7fff001fef92 = t396;
    *(uint8_t*)0x7fff001fef91 = t397;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t398;
    *(uint8_t*)0x7fff001fef9e = t399;
    *(uint8_t*)0x7fff001fef9d = t400;
    *(uint8_t*)0x7fff001fef9c = t401;
    *(uint8_t*)0x7fff001fef9b = t402;
    *(uint8_t*)0x7fff001fef9a = t403;
    *(uint8_t*)0x7fff001fef99 = t404;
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
    *(uint8_t*)0x7fff001fefb7 = t405;
    *(uint8_t*)0x7fff001fefb6 = t406;
    *(uint8_t*)0x7fff001fefb5 = t407;
    *(uint8_t*)0x7fff001fefb4 = t408;
    *(uint8_t*)0x7fff001fefb3 = t409;
    *(uint8_t*)0x7fff001fefb2 = t410;
    *(uint8_t*)0x7fff001fefb1 = t411;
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

    // 0x1403b9af9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14102f372: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14102f383: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aa4ed0: push rbp
    *(uint8_t*)0x7fff001fee37 = t384;
    *(uint8_t*)0x7fff001fee36 = t385;
    *(uint8_t*)0x7fff001fee35 = t386;
    *(uint8_t*)0x7fff001fee34 = t387;
    *(uint8_t*)0x7fff001fee33 = t388;
    *(uint8_t*)0x7fff001fee32 = t389;
    *(uint8_t*)0x7fff001fee31 = t390;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aa4edf: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xb9;
    *(uint8_t*)0x7fff001fed3e = 0x55;
    *(uint8_t*)0x7fff001fed3d = 0xd1;
    *(uint8_t*)0x7fff001fed3c = 0xdc;
    *(uint8_t*)0x7fff001fed3b = 0xe5;
    *(uint8_t*)0x7fff001fed3a = 0x9b;
    *(uint8_t*)0x7fff001fed39 = 0x14;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x140aa4eeb: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t412;
    *(uint8_t*)0x7fff001fed5e = t413;
    *(uint8_t*)0x7fff001fed5d = t414;
    *(uint8_t*)0x7fff001fed5c = t415;
    *(uint8_t*)0x7fff001fed5b = t416;
    *(uint8_t*)0x7fff001fed5a = t417;
    *(uint8_t*)0x7fff001fed59 = t418;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x140aa4ef7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t419;
    *(uint8_t*)0x7fff001fedc6 = t420;
    *(uint8_t*)0x7fff001fedc5 = t421;
    *(uint8_t*)0x7fff001fedc4 = t422;
    *(uint8_t*)0x7fff001fedc3 = t423;
    *(uint8_t*)0x7fff001fedc2 = t424;
    *(uint8_t*)0x7fff001fedc1 = t425;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x140aa4f00: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x140aa4f2e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x71c9eb4d79b67b6e;

    // 0x140aa4f5a: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t426;
    *(uint8_t*)0x7fff001fed66 = t427;
    *(uint8_t*)0x7fff001fed65 = t428;
    *(uint8_t*)0x7fff001fed64 = t429;
    *(uint8_t*)0x7fff001fed63 = t430;
    *(uint8_t*)0x7fff001fed62 = t431;
    *(uint8_t*)0x7fff001fed61 = t432;
    *(uint64_t*)0x7fff001fed60 = v2908;

    // 0x140aa4f73: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t433;
    *(uint8_t*)0x7fff001fed4e = t434;
    *(uint8_t*)0x7fff001fed4d = t435;
    *(uint8_t*)0x7fff001fed4c = t436;
    *(uint8_t*)0x7fff001fed4b = t437;
    *(uint8_t*)0x7fff001fed4a = t438;
    *(uint8_t*)0x7fff001fed49 = t439;
    *(uint64_t*)0x7fff001fed48 = v2941;

    // 0x140aa4f8a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2956;

    // 0x140aa4f96: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t440;
    *(uint8_t*)0x7fff001fede6 = t441;
    *(uint8_t*)0x7fff001fede5 = t442;
    *(uint8_t*)0x7fff001fede4 = t443;
    *(uint8_t*)0x7fff001fede3 = t444;
    *(uint8_t*)0x7fff001fede2 = t445;
    *(uint8_t*)0x7fff001fede1 = t446;
    *(uint64_t*)0x7fff001fede0 = v2969;

    // 0x140aa4fa2: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t447;
    *(uint8_t*)0x7fff001fee2e = t448;
    *(uint8_t*)0x7fff001fee2d = t449;
    *(uint8_t*)0x7fff001fee2c = t450;
    *(uint8_t*)0x7fff001fee2b = t451;
    *(uint8_t*)0x7fff001fee2a = t452;
    *(uint8_t*)0x7fff001fee29 = t453;
    *(uint64_t*)0x7fff001fee28 = v2982;

    // 0x140aa4fae: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t454;
    *(uint8_t*)0x7fff001fed46 = t455;
    *(uint8_t*)0x7fff001fed45 = t456;
    *(uint8_t*)0x7fff001fed44 = t457;
    *(uint8_t*)0x7fff001fed43 = t458;
    *(uint8_t*)0x7fff001fed42 = t459;
    *(uint8_t*)0x7fff001fed41 = t460;
    *(uint64_t*)0x7fff001fed40 = v2995;

    // 0x140aa4fbd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t461;
    *(uint8_t*)0x7fff001fedb6 = t462;
    *(uint8_t*)0x7fff001fedb5 = t463;
    *(uint8_t*)0x7fff001fedb4 = t464;
    *(uint8_t*)0x7fff001fedb3 = t465;
    *(uint8_t*)0x7fff001fedb2 = t466;
    *(uint8_t*)0x7fff001fedb1 = t467;
    *(uint64_t*)0x7fff001fedb0 = v3008;

    // 0x140aa4fc9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t468;
    *(uint8_t*)0x7fff001fedde = t469;
    *(uint8_t*)0x7fff001feddd = t470;
    *(uint8_t*)0x7fff001feddc = t471;
    *(uint8_t*)0x7fff001feddb = t472;
    *(uint8_t*)0x7fff001fedda = t473;
    *(uint8_t*)0x7fff001fedd9 = t474;
    *(uint64_t*)0x7fff001fedd8 = v3021;

    // 0x140aa4fdf: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001feda7 = t440;
    *(uint8_t*)0x7fff001feda6 = t441;
    *(uint8_t*)0x7fff001feda5 = t442;
    *(uint8_t*)0x7fff001feda4 = t443;
    *(uint8_t*)0x7fff001feda3 = t444;
    *(uint8_t*)0x7fff001feda2 = t445;
    *(uint8_t*)0x7fff001feda1 = t446;
    *(uint64_t*)0x7fff001feda0 = v2969;

    // 0x140aa5017: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001feda7 = t426;
    *(uint8_t*)0x7fff001feda6 = t427;
    *(uint8_t*)0x7fff001feda5 = t428;
    *(uint8_t*)0x7fff001feda4 = t429;
    *(uint8_t*)0x7fff001feda3 = t430;
    *(uint8_t*)0x7fff001feda2 = t431;
    *(uint8_t*)0x7fff001feda1 = t432;
    *(uint64_t*)0x7fff001feda0 = v2908;

    // 0x140aa504f: mov qword ptr [rcx + rax], r14
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x140aa5087: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001feda7 = t433;
    *(uint8_t*)0x7fff001feda6 = t434;
    *(uint8_t*)0x7fff001feda5 = t435;
    *(uint8_t*)0x7fff001feda4 = t436;
    *(uint8_t*)0x7fff001feda3 = t437;
    *(uint8_t*)0x7fff001feda2 = t438;
    *(uint8_t*)0x7fff001feda1 = t439;
    *(uint64_t*)0x7fff001feda0 = v2941;

    // 0x140aa50b5: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3276;

    // 0x140aa5110: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3385;

    // 0x140aa5124: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x140aa5145: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2844;

    // 0x140aa514f: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3465;

    // 0x140aa5170: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3495;

    // 0x140aa518b: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2954;

    // 0x140aa51ac: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3574;

    // 0x140aa51dd: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t475;
    *(uint8_t*)0x7fff001fecfe = t476;
    *(uint8_t*)0x7fff001fecfd = t477;
    *(uint8_t*)0x7fff001fecfc = t478;
    *(uint8_t*)0x7fff001fecfb = t479;
    *(uint8_t*)0x7fff001fecfa = t480;
    *(uint8_t*)0x7fff001fecf9 = t481;
    *(uint64_t*)0x7fff001fecf8 = v3624;

    // 0x140aa51e4: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2874;

    // 0x140aa51ec: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3654;

    // 0x140aa5200: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x190d4de544ba4160;

    // 0x140aa5209: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3690;

    // 0x140aa521d: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xbb;
    *(uint8_t*)0x7fff001fedfe = 0x53;
    *(uint8_t*)0x7fff001fedfd = 0x9;
    *(uint8_t*)0x7fff001fedfc = 0xe0;
    *(uint8_t*)0x7fff001fedfb = 0x6d;
    *(uint8_t*)0x7fff001fedfa = 0x8e;
    *(uint8_t*)0x7fff001fedf9 = 0x7c;
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x140aa5241: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v3773;

    // 0x140aa526b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3821;

    // 0x140aa5279: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v3839;

    // 0x140aa528b: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3861;

    // 0x140aa52d4: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x140aa52fe: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140aa530b: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x4de792;

    // 0x140aa5326: mov qword ptr [r15 + r9], rax
    *(uint8_t*)0x7fff001feda7 = t482;
    *(uint8_t*)0x7fff001feda6 = t483;
    *(uint8_t*)0x7fff001feda5 = t484;
    *(uint8_t*)0x7fff001feda4 = t485;
    *(uint8_t*)0x7fff001feda3 = t486;
    *(uint8_t*)0x7fff001feda2 = t487;
    *(uint8_t*)0x7fff001feda1 = t488;
    *(uint64_t*)0x7fff001feda0 = v4055;

    // 0x140aa5333: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa5348: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001feda7 = t489;
    *(uint8_t*)0x7fff001feda6 = t490;
    *(uint8_t*)0x7fff001feda5 = t491;
    *(uint8_t*)0x7fff001feda4 = t492;
    *(uint8_t*)0x7fff001feda3 = t493;
    *(uint8_t*)0x7fff001feda2 = t494;
    *(uint8_t*)0x7fff001feda1 = t495;
    *(uint64_t*)0x7fff001feda0 = v4099;

    // 0x140aa53ac: cmp qword ptr [rbp - 0xb0], rbx
    *(bytes<0>*)<sym> = v3861;

    // 0x140aa53b6: cmp r10, rbx
    *(bytes<0>*)<sym> = v3914;

    // 0x140aa53d6: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa53ee: cmp esi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x8ef64;

    // 0x140aa5414: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0xe4;
    *(uint8_t*)0x7fff001fedbe = 0x74;
    *(uint8_t*)0x7fff001fedbd = 0x44;
    *(uint8_t*)0x7fff001fedbc = 0x77;
    *(uint8_t*)0x7fff001fedbb = 0xb2;
    *(uint8_t*)0x7fff001fedba = 0x4d;
    *(uint8_t*)0x7fff001fedb9 = 0xe7;
    *(uint64_t*)0x7fff001fedb8 = v4421;

    // 0x140aa5467: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x32186e;

    // 0x140aa548f: cmp r9d, 0x77109c
    *(bytes<0>*)<sym> = 0xff88ef65;

    // 0x140aa549e: cmp esi, edx
    *(bytes<0>*)<sym> = 0x77109b;

    // 0x140aa54b8: mov qword ptr [rdx + r9], rsi
    *(uint8_t*)0x7fff001feda7 = t496;
    *(uint8_t*)0x7fff001feda6 = t497;
    *(uint8_t*)0x7fff001feda5 = t498;
    *(uint8_t*)0x7fff001feda4 = t499;
    *(uint8_t*)0x7fff001feda3 = t500;
    *(uint8_t*)0x7fff001feda2 = t501;
    *(uint8_t*)0x7fff001feda1 = t502;
    *(uint64_t*)0x7fff001feda0 = v4655;

    // 0x140aa5515: mov qword ptr [rdi + r9], rcx
    *(uint64_t*)0x7fff001feda0 = v4774;

    // 0x140aa55d0: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001feda7 = 0xbd;
    *(uint8_t*)0x7fff001feda6 = 0x27;
    *(uint8_t*)0x7fff001feda5 = 0x5f;
    *(uint8_t*)0x7fff001feda4 = 0xc;
    *(uint8_t*)0x7fff001feda3 = 0x3c;
    *(uint8_t*)0x7fff001feda2 = 0xf;
    *(uint8_t*)0x7fff001feda1 = 0x7c;
    *(uint64_t*)0x7fff001feda0 = v4772;

    // 0x140aa55e8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3c53bd7a3ccd6e73;

    // 0x140aa55f9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5042;

    // 0x140aa561e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5061;

    // 0x140aa5640: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x65;
    *(uint8_t*)0x7fff001fed6e = 0x1e;
    *(uint8_t*)0x7fff001fed6d = 0x1e;
    *(uint8_t*)0x7fff001fed6c = 0xf2;
    *(uint8_t*)0x7fff001fed6b = 0x3b;
    *(uint8_t*)0x7fff001fed6a = 0xee;
    *(uint8_t*)0x7fff001fed69 = 0x7d;
    *(uint64_t*)0x7fff001fed68 = v5108;

    // 0x140aa5658: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff067 = 0xe4;
    *(uint8_t*)0x7fff001ff066 = 0x74;
    *(uint8_t*)0x7fff001ff065 = 0x44;
    *(uint8_t*)0x7fff001ff064 = 0x77;
    *(uint8_t*)0x7fff001ff063 = 0xb2;
    *(uint8_t*)0x7fff001ff062 = 0x4d;
    *(uint8_t*)0x7fff001ff061 = 0xe7;
    *(uint64_t*)0x7fff001ff060 = v5116;

    // 0x140aa5699: mov dword ptr [rax + rdx], ecx
    *(uint8_t*)0x7fff001ff06b = t503;
    *(uint8_t*)0x7fff001ff06a = t504;
    *(uint8_t*)0x7fff001ff069 = t505;
    *(uint8_t*)0x7fff001ff068 = t506;
    *(uint32_t*)0x7fff001ff068 = t507;

    // 0x140aa56ea: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5272;

    // 0x140aa5705: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5295;

    // 0x140aa571a: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001ff077 = t508;
    *(uint8_t*)0x7fff001ff076 = t509;
    *(uint8_t*)0x7fff001ff075 = t510;
    *(uint8_t*)0x7fff001ff074 = t511;
    *(uint8_t*)0x7fff001ff073 = t512;
    *(uint8_t*)0x7fff001ff072 = t513;
    *(uint8_t*)0x7fff001ff071 = t514;
    *(uint64_t*)0x7fff001ff070 = v5336;

    // 0x140aa5828: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5625;

    // 0x140aa5830: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5640;

    // 0x140aa5845: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2ec60b178ae2d42c;

    // 0x140aa5870: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v5676;

    // 0x140aa58aa: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x25;
    *(uint8_t*)0x7fff001fed76 = 0x5c;
    *(uint8_t*)0x7fff001fed75 = 0x87;
    *(uint8_t*)0x7fff001fed74 = 0xab;
    *(uint8_t*)0x7fff001fed73 = 0x37;
    *(uint8_t*)0x7fff001fed72 = 0xfd;
    *(uint8_t*)0x7fff001fed71 = 0x24;
    *(uint64_t*)0x7fff001fed70 = v5787;

    // 0x140aa5949: cmp r14, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa5952: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa5964: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xe;
    *(uint8_t*)0x7fff001fed7e = 0x3b;
    *(uint8_t*)0x7fff001fed7d = 0x2b;
    *(uint8_t*)0x7fff001fed7c = 0xaf;
    *(uint8_t*)0x7fff001fed7b = 0x16;
    *(uint8_t*)0x7fff001fed7a = 0x74;
    *(uint8_t*)0x7fff001fed79 = 0xc;
    *(uint64_t*)0x7fff001fed78 = v6028;

    // 0x140aa59d1: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x14;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v6165;

    // 0x140aa5a9a: cmp r10, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x140aa5ad7: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x60;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x4;
    *(uint64_t*)0x7fff001ff078 = v5522;

    // 0x140aa5adb: and ebx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x140aa5bb4: and r13d, edi
    *(bytes<0>*)<sym> = t517;

    // 0x140aa5bcf: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t518;
    *(uint8_t*)0x7fff001fedce = t519;
    *(uint8_t*)0x7fff001fedcd = t520;
    *(uint8_t*)0x7fff001fedcc = t521;
    *(uint8_t*)0x7fff001fedcb = t522;
    *(uint8_t*)0x7fff001fedca = t523;
    *(uint8_t*)0x7fff001fedc9 = t524;
    *(uint64_t*)0x7fff001fedc8 = v6487;

    // 0x140aa5be1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t525;
    *(uint8_t*)0x7fff001fedae = t526;
    *(uint8_t*)0x7fff001fedad = t527;
    *(uint8_t*)0x7fff001fedac = t528;
    *(uint8_t*)0x7fff001fedab = t529;
    *(uint8_t*)0x7fff001fedaa = t530;
    *(uint8_t*)0x7fff001feda9 = t531;
    *(uint64_t*)0x7fff001feda8 = v6773;

    // 0x140aa5be8: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t532;
    *(uint8_t*)0x7fff001fed96 = t533;
    *(uint8_t*)0x7fff001fed95 = t534;
    *(uint8_t*)0x7fff001fed94 = t535;
    *(uint8_t*)0x7fff001fed93 = t536;
    *(uint8_t*)0x7fff001fed92 = t537;
    *(uint8_t*)0x7fff001fed91 = t538;
    *(uint64_t*)0x7fff001fed90 = v6767;

    // 0x140aa5c02: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t539;
    *(uint8_t*)0x7fff001fed06 = t540;
    *(uint8_t*)0x7fff001fed05 = t541;
    *(uint8_t*)0x7fff001fed04 = t542;
    *(uint8_t*)0x7fff001fed03 = t543;
    *(uint8_t*)0x7fff001fed02 = t544;
    *(uint8_t*)0x7fff001fed01 = t545;
    *(uint64_t*)0x7fff001fed00 = v6815;

    // 0x140aa5c18: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6838;

    // 0x140aa5c23: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t546;
    *(uint8_t*)0x7fff001fee0e = t547;
    *(uint8_t*)0x7fff001fee0d = t548;
    *(uint8_t*)0x7fff001fee0c = t549;
    *(uint8_t*)0x7fff001fee0b = t550;
    *(uint8_t*)0x7fff001fee0a = t551;
    *(uint8_t*)0x7fff001fee09 = t552;
    *(uint64_t*)0x7fff001fee08 = v6731;

    // 0x140aa5c2a: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6851;

    // 0x140aa5c2e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t553;
    *(uint8_t*)0x7fff001fed8e = t554;
    *(uint8_t*)0x7fff001fed8d = t555;
    *(uint8_t*)0x7fff001fed8c = t556;
    *(uint8_t*)0x7fff001fed8b = t557;
    *(uint8_t*)0x7fff001fed8a = t558;
    *(uint8_t*)0x7fff001fed89 = t559;
    *(uint64_t*)0x7fff001fed88 = v6866;

    // 0x140aa5c39: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t560;
    *(uint8_t*)0x7fff001fed0e = t561;
    *(uint8_t*)0x7fff001fed0d = t562;
    *(uint8_t*)0x7fff001fed0c = t563;
    *(uint8_t*)0x7fff001fed0b = t564;
    *(uint8_t*)0x7fff001fed0a = t565;
    *(uint8_t*)0x7fff001fed09 = t566;
    *(uint64_t*)0x7fff001fed08 = v6895;

    // 0x140aa5c4e: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t567;
    *(uint8_t*)0x7fff001fee06 = t568;
    *(uint8_t*)0x7fff001fee05 = t569;
    *(uint8_t*)0x7fff001fee04 = t570;
    *(uint8_t*)0x7fff001fee03 = t571;
    *(uint8_t*)0x7fff001fee02 = t572;
    *(uint8_t*)0x7fff001fee01 = t573;
    *(uint64_t*)0x7fff001fee00 = v6928;

    // 0x140aa5ca6: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t574;
    *(uint8_t*)0x7fff001fee16 = t575;
    *(uint8_t*)0x7fff001fee15 = t576;
    *(uint8_t*)0x7fff001fee14 = t577;
    *(uint8_t*)0x7fff001fee13 = t578;
    *(uint8_t*)0x7fff001fee12 = t579;
    *(uint8_t*)0x7fff001fee11 = t580;
    *(uint64_t*)0x7fff001fee10 = v7038;

    // 0x140aa5cb7: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t581;
    *(uint8_t*)0x7fff001fee1e = t582;
    *(uint8_t*)0x7fff001fee1d = t583;
    *(uint8_t*)0x7fff001fee1c = t584;
    *(uint8_t*)0x7fff001fee1b = t585;
    *(uint8_t*)0x7fff001fee1a = t586;
    *(uint8_t*)0x7fff001fee19 = t587;
    *(uint64_t*)0x7fff001fee18 = v7067;

    // 0x140aa5dc4: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7365;

    // 0x140aa5e0e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf4050ff270988cd8;

    // 0x140aa5e50: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x1b;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0x81;
    *(uint8_t*)0x7fff001fed9c = 0x23;
    *(uint8_t*)0x7fff001fed9b = 0x30;
    *(uint8_t*)0x7fff001fed9a = 0x62;
    *(uint8_t*)0x7fff001fed99 = 0x2c;
    *(uint64_t*)0x7fff001fed98 = v7530;

    // 0x140aa5f3b: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7798;

    // 0x140aa5f88: cmp r11, rcx
    *(bytes<0>*)<sym> = t588;

    // 0x140aa5fb7: movzx ecx, bl
    *(bytes<0>*)<sym> = t589;
    *(bytes<0>*)<sym> = t590;

    // 0x140aa5fba: and r11d, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x140aa5fc7: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t592;
    *(uint8_t*)0x7fff001fedd6 = t593;
    *(uint8_t*)0x7fff001fedd5 = t594;
    *(uint8_t*)0x7fff001fedd4 = t595;
    *(uint8_t*)0x7fff001fedd3 = t596;
    *(uint8_t*)0x7fff001fedd2 = t597;
    *(uint8_t*)0x7fff001fedd1 = t598;
    *(uint64_t*)0x7fff001fedd0 = v7973;

    // 0x140aa5ffb: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t599;
    *(uint8_t*)0x7fff001fed16 = t600;
    *(uint8_t*)0x7fff001fed15 = t601;
    *(uint8_t*)0x7fff001fed14 = t602;
    *(uint8_t*)0x7fff001fed13 = t603;
    *(uint8_t*)0x7fff001fed12 = t604;
    *(uint8_t*)0x7fff001fed11 = t605;
    *(uint64_t*)0x7fff001fed10 = v7955;

    // 0x140aa6005: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t606;
    *(uint8_t*)0x7fff001fed1e = t607;
    *(uint8_t*)0x7fff001fed1d = t608;
    *(uint8_t*)0x7fff001fed1c = t609;
    *(uint8_t*)0x7fff001fed1b = t610;
    *(uint8_t*)0x7fff001fed1a = t611;
    *(uint8_t*)0x7fff001fed19 = t612;
    *(uint64_t*)0x7fff001fed18 = v8070;

    // 0x140aa6037: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7472;

    // 0x140aa6047: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t613;
    *(uint8_t*)0x7fff001fed2e = t614;
    *(uint8_t*)0x7fff001fed2d = t615;
    *(uint8_t*)0x7fff001fed2c = t616;
    *(uint8_t*)0x7fff001fed2b = t617;
    *(uint8_t*)0x7fff001fed2a = t618;
    *(uint8_t*)0x7fff001fed29 = t619;
    *(uint64_t*)0x7fff001fed28 = v8144;

    // 0x140aa60cb: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t620;
    *(uint8_t*)0x7fff001fedb6 = t621;
    *(uint8_t*)0x7fff001fedb5 = t622;
    *(uint8_t*)0x7fff001fedb4 = t623;
    *(uint8_t*)0x7fff001fedb3 = t624;
    *(uint8_t*)0x7fff001fedb2 = t625;
    *(uint8_t*)0x7fff001fedb1 = t626;
    *(uint64_t*)0x7fff001fedb0 = v8314;

    // 0x140aa60d2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t627;
    *(uint8_t*)0x7fff001fed36 = t628;
    *(uint8_t*)0x7fff001fed35 = t629;
    *(uint8_t*)0x7fff001fed34 = t630;
    *(uint8_t*)0x7fff001fed33 = t631;
    *(uint8_t*)0x7fff001fed32 = t632;
    *(uint8_t*)0x7fff001fed31 = t633;
    *(uint64_t*)0x7fff001fed30 = v8336;

    // 0x140aa6135: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t634;
    *(uint8_t*)0x7fff001fedc6 = t635;
    *(uint8_t*)0x7fff001fedc5 = t636;
    *(uint8_t*)0x7fff001fedc4 = t637;
    *(uint8_t*)0x7fff001fedc3 = t638;
    *(uint8_t*)0x7fff001fedc2 = t639;
    *(uint8_t*)0x7fff001fedc1 = t640;
    *(uint64_t*)0x7fff001fedc0 = v8433;

    // 0x140aa614c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t641;
    *(uint8_t*)0x7fff001fed4e = t642;
    *(uint8_t*)0x7fff001fed4d = t643;
    *(uint8_t*)0x7fff001fed4c = t644;
    *(uint8_t*)0x7fff001fed4b = t645;
    *(uint8_t*)0x7fff001fed4a = t646;
    *(uint8_t*)0x7fff001fed49 = t647;
    *(uint64_t*)0x7fff001fed48 = v8475;

    // 0x140aa6190: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t648;
    *(uint8_t*)0x7fff001fed5e = t649;
    *(uint8_t*)0x7fff001fed5d = t650;
    *(uint8_t*)0x7fff001fed5c = t651;
    *(uint8_t*)0x7fff001fed5b = t652;
    *(uint8_t*)0x7fff001fed5a = t653;
    *(uint8_t*)0x7fff001fed59 = t654;
    *(uint64_t*)0x7fff001fed58 = v8530;

    // 0x140aa61ab: or eax, edx
    *(bytes<0>*)<sym> = t655;

    // 0x140aa61ad: lea ecx, [rbx + rdx]
    *(bytes<0>*)<sym> = t655;

    // 0x140aa61b4: mov edi, edx
    *(bytes<0>*)<sym> = t655;

    // 0x140aa61bb: and edi, eax
    *(bytes<0>*)<sym> = t656;

    // 0x140aa61bd: and esi, eax
    *(bytes<0>*)<sym> = t657;

    // 0x140aa61d8: mov r8d, eax
    *(bytes<0>*)<sym> = t658;

    // 0x140aa61db: and r8d, r10d
    *(bytes<0>*)<sym> = t659;

    // 0x140aa61de: lea r9d, [r15 + rax]
    *(bytes<0>*)<sym> = t658;

    // 0x140aa61e2: or eax, r15d
    *(bytes<0>*)<sym> = t658;

    // 0x140aa61e7: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa61ef: cmp ecx, esi
    *(bytes<0>*)<sym> = t660;

    // 0x140aa61fb: and esi, r10d
    *(bytes<0>*)<sym> = t661;

    // 0x140aa6201: sub r9d, r11d
    *(bytes<0>*)<sym> = t662;

    // 0x140aa6204: and r10d, r9d
    *(bytes<0>*)<sym> = t663;

    // 0x140aa6212: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8743;

    // 0x140aa6220: or r9d, edi
    *(bytes<0>*)<sym> = t664;

    // 0x140aa6225: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6243: mov qword ptr [r8 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8801;

    // 0x140aa624d: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6260: cmp r10d, esi
    *(bytes<0>*)<sym> = t665;

    // 0x140aa6283: mov qword ptr [rsi], r15
    *(uint8_t*)0x7fff001fee47 = t666;
    *(uint8_t*)0x7fff001fee46 = t667;
    *(uint8_t*)0x7fff001fee45 = t668;
    *(uint8_t*)0x7fff001fee44 = t669;
    *(uint8_t*)0x7fff001fee43 = t670;
    *(uint8_t*)0x7fff001fee42 = t671;
    *(uint8_t*)0x7fff001fee41 = t672;
    *(uint64_t*)0x7fff001fee40 = v8871;

    // 0x140aa628d: mov qword ptr [rsi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t673;
    *(uint8_t*)0x7fff001fee4e = t674;
    *(uint8_t*)0x7fff001fee4d = t675;
    *(uint8_t*)0x7fff001fee4c = t676;
    *(uint8_t*)0x7fff001fee4b = t677;
    *(uint8_t*)0x7fff001fee4a = t678;
    *(uint8_t*)0x7fff001fee49 = t679;
    *(uint64_t*)0x7fff001fee48 = v8886;

    // 0x140aa6295: mov qword ptr [rsi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t680;
    *(uint8_t*)0x7fff001fee76 = t681;
    *(uint8_t*)0x7fff001fee75 = t682;
    *(uint8_t*)0x7fff001fee74 = t683;
    *(uint8_t*)0x7fff001fee73 = t684;
    *(uint8_t*)0x7fff001fee72 = t685;
    *(uint8_t*)0x7fff001fee71 = t686;
    *(uint64_t*)0x7fff001fee70 = v8899;

    // 0x140aa62a0: mov qword ptr [rsi + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t687;
    *(uint8_t*)0x7fff001feece = t688;
    *(uint8_t*)0x7fff001feecd = t689;
    *(uint8_t*)0x7fff001feecc = t690;
    *(uint8_t*)0x7fff001feecb = t691;
    *(uint8_t*)0x7fff001feeca = t692;
    *(uint8_t*)0x7fff001feec9 = t693;
    *(uint64_t*)0x7fff001feec8 = v8912;

    // 0x140aa62ae: mov qword ptr [rsi + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = t694;
    *(uint8_t*)0x7fff001feeee = t695;
    *(uint8_t*)0x7fff001feeed = t696;
    *(uint8_t*)0x7fff001feeec = t697;
    *(uint8_t*)0x7fff001feeeb = t698;
    *(uint8_t*)0x7fff001feeea = t699;
    *(uint8_t*)0x7fff001feee9 = t700;
    *(uint64_t*)0x7fff001feee8 = v8925;

    // 0x140aa62bb: add eax, r11d
    *(bytes<0>*)<sym> = t701;

    // 0x140aa62be: neg eax
    *(bytes<0>*)<sym> = t702;

    // 0x140aa62c2: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t703;

    // 0x140aa62cb: and esi, r11d
    *(bytes<0>*)<sym> = t704;

    // 0x140aa62ce: or esi, edx
    *(bytes<0>*)<sym> = t705;

    // 0x140aa62d0: add esi, r9d
    *(bytes<0>*)<sym> = t706;

    // 0x140aa62d7: add edx, edi
    *(bytes<0>*)<sym> = t664;

    // 0x140aa62dc: sub edx, esi
    *(bytes<0>*)<sym> = t707;

    // 0x140aa631d: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t708;
    *(uint8_t*)0x7fff001fef2e = t709;
    *(uint8_t*)0x7fff001fef2d = t710;
    *(uint8_t*)0x7fff001fef2c = t711;
    *(uint8_t*)0x7fff001fef2b = t712;
    *(uint8_t*)0x7fff001fef2a = t713;
    *(uint8_t*)0x7fff001fef29 = t714;
    *(uint64_t*)0x7fff001fef28 = v9088;

    // 0x140aa63bd: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t715;
    *(uint8_t*)0x7fff001fef36 = t716;
    *(uint8_t*)0x7fff001fef35 = t717;
    *(uint8_t*)0x7fff001fef34 = t718;
    *(uint8_t*)0x7fff001fef33 = t719;
    *(uint8_t*)0x7fff001fef32 = t720;
    *(uint8_t*)0x7fff001fef31 = t721;
    *(uint64_t*)0x7fff001fef30 = v9271;

    // 0x140aa63d5: mov qword ptr [r10 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t722;
    *(uint8_t*)0x7fff001fef96 = t723;
    *(uint8_t*)0x7fff001fef95 = t724;
    *(uint8_t*)0x7fff001fef94 = t725;
    *(uint8_t*)0x7fff001fef93 = t726;
    *(uint8_t*)0x7fff001fef92 = t727;
    *(uint8_t*)0x7fff001fef91 = t728;
    *(uint64_t*)0x7fff001fef90 = v9304;

    // 0x140aa6455: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t729;
    *(uint8_t*)0x7fff001fefb6 = t730;
    *(uint8_t*)0x7fff001fefb5 = t731;
    *(uint8_t*)0x7fff001fefb4 = t732;
    *(uint8_t*)0x7fff001fefb3 = t733;
    *(uint8_t*)0x7fff001fefb2 = t734;
    *(uint8_t*)0x7fff001fefb1 = t735;
    *(uint64_t*)0x7fff001fefb0 = v9458;

    // 0x140aa64fc: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t736;
    *(uint8_t*)0x7fff001fefde = t737;
    *(uint8_t*)0x7fff001fefdd = t738;
    *(uint8_t*)0x7fff001fefdc = t739;
    *(uint8_t*)0x7fff001fefdb = t740;
    *(uint8_t*)0x7fff001fefda = t741;
    *(uint8_t*)0x7fff001fefd9 = t742;
    *(uint64_t*)0x7fff001fefd8 = v9630;

    // 0x140aa6568: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t743;
    *(uint8_t*)0x7fff001fefe6 = t744;
    *(uint8_t*)0x7fff001fefe5 = t745;
    *(uint8_t*)0x7fff001fefe4 = t746;
    *(uint8_t*)0x7fff001fefe3 = t747;
    *(uint8_t*)0x7fff001fefe2 = t748;
    *(uint8_t*)0x7fff001fefe1 = t749;
    *(uint64_t*)0x7fff001fefe0 = v9751;

    // 0x140443c30: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x140443c35;

    // 0x140443c3d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x140443c41;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t750;
    *(uint8_t*)0x7fff001feff6 = t751;
    *(uint8_t*)0x7fff001feff5 = t752;
    *(uint8_t*)0x7fff001feff4 = t753;
    *(uint8_t*)0x7fff001feff3 = t754;
    *(uint8_t*)0x7fff001feff2 = t755;
    *(uint8_t*)0x7fff001feff1 = t756;
    *(uint64_t*)0x7fff001feff0 = v9968;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t757;
    *(uint8_t*)0x7fff001fefee = t758;
    *(uint8_t*)0x7fff001fefed = t759;
    *(uint8_t*)0x7fff001fefec = t760;
    *(uint8_t*)0x7fff001fefeb = t761;
    *(uint8_t*)0x7fff001fefea = t762;
    *(uint8_t*)0x7fff001fefe9 = t763;
    *(uint64_t*)0x7fff001fefe8 = v9976;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t764;
    *(uint8_t*)0x7fff001fefe6 = t765;
    *(uint8_t*)0x7fff001fefe5 = t766;
    *(uint8_t*)0x7fff001fefe4 = t767;
    *(uint8_t*)0x7fff001fefe3 = t768;
    *(uint8_t*)0x7fff001fefe2 = t769;
    *(uint8_t*)0x7fff001fefe1 = t770;
    *(uint64_t*)0x7fff001fefe0 = v10008;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t771;
    *(uint8_t*)0x7fff001fefde = t772;
    *(uint8_t*)0x7fff001fefdd = t773;
    *(uint8_t*)0x7fff001fefdc = t774;
    *(uint8_t*)0x7fff001fefdb = t775;
    *(uint8_t*)0x7fff001fefda = t776;
    *(uint8_t*)0x7fff001fefd9 = t777;
    *(uint64_t*)0x7fff001fefd8 = v10006;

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
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;
```
