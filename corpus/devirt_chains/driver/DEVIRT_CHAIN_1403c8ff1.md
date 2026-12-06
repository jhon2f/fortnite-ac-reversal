# Devirtualized pseudocode — chain driver_1403c8ff1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c8ff1` |
| seed | `0x88205216b47e9833` |
| insns_emulated | `3811` |
| expected_insns | `1307` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4e79c6cb56e79e7a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1246 |
| raw mem_writes | 6250 |
| stmts after lifting | 2770 |
| constant-only writes before fold | 1636 |
| constant-only writes after fold  | 1636 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 980 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.90 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5f313327d2055aca
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x4e79c6cb56e79e7c
```

## CSE common sub-expressions

```
    t1 = (v4785 + v4795)
    t2 = (v5752 * v5750)
    t3 = (v6493 ^ v6489)
    t4 = (v6495 * v6489)
    t5 = (v6506 >> 0x3c)
    t6 = (v6515 >> 0x20)
    t7 = (v6517 >> (zext<64>(extract<7:0>(v6508)) & 0x3f))
    t8 = (v6524 ^ v6502)
    t9 = (v6540 ^ v6538)
   t10 = (v6542 * v6538)
   t11 = (v6553 >> 0x3c)
   t12 = (v6562 >> 0x20)
   t13 = (v6564 >> (zext<64>(extract<7:0>(v6555)) & 0x3f))
   t14 = (v6531 * v6489)
   t15 = (v6571 ^ v6549)
   t16 = (v6582 * v6538)
   t17 = (v6589 ^ v6578)
   t18 = (v6602 ^ v6600)
   t19 = (v6606 * v6600)
   t20 = (v6617 >> 0x3c)
   t21 = (v6626 >> 0x20)
   t22 = (v6628 >> (zext<64>(extract<7:0>(v6619)) & 0x3f))
   t23 = (v6642 ^ v6593)
   t24 = (v6635 ^ v6613)
   t25 = (v6664 * v6600)
   t26 = (v6671 ^ v6578)
   t27 = (v6682 ^ v6675)
   t28 = (v6763 | v6691)
   t29 = concat(extract<63:8>(v6691), ((v6770 == 1) ? 0x1 : 0x0))
   t30 = (v6491 ^ v6774)
   t31 = (v6776 * v6774)
   t32 = (v6787 >> 0x3c)
   t33 = (v6796 >> 0x20)
   t34 = (v6798 >> (zext<64>(extract<7:0>(v6789)) & 0x3f))
   t35 = concat(extract<63:8>(v6691), (((v6770 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v6805 ^ v6783)
   t37 = (v6836 * v6774)
   t38 = (v6843 ^ v6578)
   t39 = (v6854 ^ v6847)
   t40 = concat(0x0, ((v6861 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v6879)
   t42 = zext<?>(v6882)
   t43 = (v6905 ^ v6903)
   t44 = (v6907 * v6903)
   t45 = (v6918 >> 0x3c)
   t46 = (v6927 >> 0x20)
   t47 = (v6929 >> (zext<64>(extract<7:0>(v6920)) & 0x3f))
   t48 = (v6936 ^ v6914)
   t49 = (v6943 * v6903)
   t50 = (v6950 ^ v6578)
   t51 = (v6982 - v6759)
   t52 = (v6998 + v6990)
   t53 = (v7000 * v6890)
   t54 = (v7008 + v6759)
   t55 = -(v7012)
   t56 = (v7064 + v7014)
   t57 = (v7433 - v7008)
   t58 = (v7441 - v7234)
   t59 = (v7457 + v7449)
   t60 = (v7488 + v7012)
   t61 = (v7496 + v7234)
   t62 = (v7504 + v7518)
   t63 = (v7600 | v6883)
   t64 = (v7611 | v7593)
   t65 = (v7674 * v7689)
   t66 = (v7549 + v7691)
   t67 = (v7666 - v7691)
   t68 = (v7689 - v7691)
   t69 = (v7695 + v7719)
   t70 = (v7711 - v7719)
   t71 = concat(extract<63:8>(v7723), 0x0)
   t72 = (v7780 & v7778)
   t73 = (v7798 * v7791)
   t74 = (v7804 * v7791)
   t75 = (v7778 + v7806)
   t76 = (v7837 * v7829)
   t77 = (v7800 + v7839)
   t78 = (v7821 ^ v7851)
   t79 = (v7806 + v7853)
   t80 = (v7860 - v7839)
   t81 = (v7829 - v7839)
   t82 = (v7843 + v7884)
   t83 = (v7896 - v7884)
   t84 = (v7929 | v6644)
   t85 = concat(extract<63:8>(v7910), 0x0)
   t86 = zext<?>(v7940)
   t87 = concat(extract<63:8>(v7941), 0x6c)
   t88 = (v7931 | v6684)
   t89 = concat(extract<63:8>(v7952), ((v7957 == 0) ? 0x1 : 0x0))
   t90 = concat(extract<63:8>(v7952), (((v7957 == 0) ? 0x1 : 0x0) & 0x6c))
   t91 = concat(0x0, (0x1 | (((v7957 == 0) ? 0x1 : 0x0) & 0x6c)))
   t92 = zext<?>(v7996)
   t93 = (v7997 * v7999)
   t94 = (v8007 * v8001)
   t95 = (v8014 + v4893)
   t96 = (v8001 * v8034)
   t97 = (v8036 + v8030)
   t98 = (v8089 & v8087)
   t99 = (v8077 & v8087)
  t100 = (v8064 >> 0x27)
  t101 = zext<?>(v8123)
  t102 = zext<?>(v8139)
  t103 = zext<?>(v8163)
  t104 = (v8164 << 0x27)
  t105 = (v8195 - v8179)
  t106 = (v8287 * v7602)
  t107 = (v8305 - v8295)
  t108 = (v8321 - v8295)
  t109 = (v8295 + v8271)
  t110 = (v8329 - v8345)
  t111 = (v8337 + v8345)
  t112 = (v8499 * v8497)
  t113 = (v8659 + v5754)
  t114 = (v8677 * v7851)
  t115 = (v8501 + v8671)
  t116 = (v8684 - v8671)
  t117 = -(v8743)
  t118 = (v8747 * v8755)
  t119 = (v8761 - v8743)
  t120 = (v8763 - v8757)
  t121 = (v8781 + v8757)
  t122 = (v8809 + v8805)
  t123 = (v8863 * v8755)
  t124 = (v8855 - v8871)
  t125 = (v8883 + v8875)
  t126 = (v8930 * v8755)
  t127 = (v8942 + v8938)
  t128 = (v8938 - v8954)
  t129 = (v8958 + v8966)
  t130 = (v8968 + 0x259ad)
  t131 = (v8743 + v8785)
  t132 = -(v8785)
  t133 = (v9017 * v8811)
  t134 = (v8821 - v9021)
  t135 = (v9019 - v9021)
  t136 = (v9050 - v9044)
  t137 = ((v5288 + v5754) - v8671)
  t138 = (v9122 * v9140)
  t139 = (v9112 + v9142)
  t140 = (v9138 - v9142)
  t141 = (v9162 + v9146)
  t142 = (v9208 + v9021)
  t143 = (v9212 + v9044)
  t144 = (v9247 + v8871)
  t145 = (v9263 + v9255)
  t146 = (v9323 + v6954)
  t147 = (v9325 * v6883)
  t148 = (v9351 + v9333)
  t149 = (v9378 * v9140)
  t150 = (v9380 + v9337)
  t151 = (v9384 + v8954)
  t152 = (v9408 + v9400)
  t153 = (v9410 + v7528)
  t154 = (v9592 * v9590)
  t155 = (v9598 >> 0x20)
  t156 = (v9607 >> 0x3c)
  t157 = (v9600 >> (zext<64>(extract<7:0>(v9609)) & 0x3f))
  t158 = (v9616 ^ v9594)
  t159 = (v9625 * v9590)
  t160 = (v9632 ^ v9586)
  t161 = (v9588 << 0x30)
  t162 = (v9643 | v9482)
  t163 = (v9657 * v9636)
  t164 = -(v9659)
  t165 = (v9675 * v9636)
  t166 = (v9681 ^ v9586)
  t167 = (v9683 ^ v9677)
  t168 = (v9697 * v9636)
  t169 = (v9703 - v9699)
  t170 = extract<63:56>(v2048)
  t171 = extract<55:48>(v2048)
  t172 = extract<47:40>(v2048)
  t173 = extract<39:32>(v2048)
  t174 = extract<31:24>(v2048)
  t175 = extract<23:16>(v2048)
  t176 = extract<15:8>(v2048)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2058)
  t192 = extract<55:48>(v2058)
  t193 = extract<47:40>(v2058)
  t194 = extract<39:32>(v2058)
  t195 = extract<31:24>(v2058)
  t196 = extract<23:16>(v2058)
  t197 = extract<15:8>(v2058)
  t198 = extract<63:56>(v2056)
  t199 = extract<55:48>(v2056)
  t200 = extract<47:40>(v2056)
  t201 = extract<39:32>(v2056)
  t202 = extract<31:24>(v2056)
  t203 = extract<23:16>(v2056)
  t204 = extract<15:8>(v2056)
  t205 = extract<63:56>(v2051)
  t206 = extract<55:48>(v2051)
  t207 = extract<47:40>(v2051)
  t208 = extract<39:32>(v2051)
  t209 = extract<31:24>(v2051)
  t210 = extract<23:16>(v2051)
  t211 = extract<15:8>(v2051)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2055)
  t220 = extract<55:48>(v2055)
  t221 = extract<47:40>(v2055)
  t222 = extract<39:32>(v2055)
  t223 = extract<31:24>(v2055)
  t224 = extract<23:16>(v2055)
  t225 = extract<15:8>(v2055)
  t226 = extract<63:56>(v2057)
  t227 = extract<55:48>(v2057)
  t228 = extract<47:40>(v2057)
  t229 = extract<39:32>(v2057)
  t230 = extract<31:24>(v2057)
  t231 = extract<23:16>(v2057)
  t232 = extract<15:8>(v2057)
  t233 = extract<63:56>(v2403)
  t234 = extract<55:48>(v2403)
  t235 = extract<47:40>(v2403)
  t236 = extract<39:32>(v2403)
  t237 = extract<31:24>(v2403)
  t238 = extract<23:16>(v2403)
  t239 = extract<15:8>(v2403)
  t240 = extract<63:56>(v2059)
  t241 = extract<55:48>(v2059)
  t242 = extract<47:40>(v2059)
  t243 = extract<39:32>(v2059)
  t244 = extract<31:24>(v2059)
  t245 = extract<23:16>(v2059)
  t246 = extract<15:8>(v2059)
  t247 = extract<63:56>(v2049)
  t248 = extract<55:48>(v2049)
  t249 = extract<47:40>(v2049)
  t250 = extract<39:32>(v2049)
  t251 = extract<31:24>(v2049)
  t252 = extract<23:16>(v2049)
  t253 = extract<15:8>(v2049)
  t254 = extract<63:56>(v4692)
  t255 = extract<55:48>(v4692)
  t256 = extract<47:40>(v4692)
  t257 = extract<39:32>(v4692)
  t258 = extract<31:24>(v4692)
  t259 = extract<23:16>(v4692)
  t260 = extract<15:8>(v4692)
  t261 = extract<63:56>(v4705)
  t262 = extract<55:48>(v4705)
  t263 = extract<47:40>(v4705)
  t264 = extract<39:32>(v4705)
  t265 = extract<31:24>(v4705)
  t266 = extract<23:16>(v4705)
  t267 = extract<15:8>(v4705)
  t268 = extract<63:56>(v4720)
  t269 = extract<55:48>(v4720)
  t270 = extract<47:40>(v4720)
  t271 = extract<39:32>(v4720)
  t272 = extract<31:24>(v4720)
  t273 = extract<23:16>(v4720)
  t274 = extract<15:8>(v4720)
  t275 = extract<63:56>(v4746)
  t276 = extract<55:48>(v4746)
  t277 = extract<47:40>(v4746)
  t278 = extract<39:32>(v4746)
  t279 = extract<31:24>(v4746)
  t280 = extract<23:16>(v4746)
  t281 = extract<15:8>(v4746)
  t282 = extract<63:56>(v4759)
  t283 = extract<55:48>(v4759)
  t284 = extract<47:40>(v4759)
  t285 = extract<39:32>(v4759)
  t286 = extract<31:24>(v4759)
  t287 = extract<23:16>(v4759)
  t288 = extract<15:8>(v4759)
  t289 = extract<63:56>(v4772)
  t290 = extract<55:48>(v4772)
  t291 = extract<47:40>(v4772)
  t292 = extract<39:32>(v4772)
  t293 = extract<31:24>(v4772)
  t294 = extract<23:16>(v4772)
  t295 = extract<15:8>(v4772)
  t296 = extract<63:56>(v4810)
  t297 = extract<55:48>(v4810)
  t298 = extract<47:40>(v4810)
  t299 = extract<39:32>(v4810)
  t300 = extract<31:24>(v4810)
  t301 = extract<23:16>(v4810)
  t302 = extract<15:8>(v4810)
  t303 = extract<63:56>(v5754)
  t304 = extract<55:48>(v5754)
  t305 = extract<47:40>(v5754)
  t306 = extract<39:32>(v5754)
  t307 = extract<31:24>(v5754)
  t308 = extract<23:16>(v5754)
  t309 = extract<15:8>(v5754)
  t310 = extract<63:56>((v5288 + v5754))
  t311 = extract<55:48>((v5288 + v5754))
  t312 = extract<47:40>((v5288 + v5754))
  t313 = extract<39:32>((v5288 + v5754))
  t314 = extract<31:24>((v5288 + v5754))
  t315 = extract<23:16>((v5288 + v5754))
  t316 = extract<15:8>((v5288 + v5754))
  t317 = (v5288 + v5754)
  t318 = extract<63:56>(v6644)
  t319 = extract<55:48>(v6644)
  t320 = extract<47:40>(v6644)
  t321 = extract<39:32>(v6644)
  t322 = extract<31:24>(v6644)
  t323 = extract<23:16>(v6644)
  t324 = extract<15:8>(v6644)
  t325 = extract<63:56>(v6684)
  t326 = extract<55:48>(v6684)
  t327 = extract<47:40>(v6684)
  t328 = extract<39:32>(v6684)
  t329 = extract<31:24>(v6684)
  t330 = extract<23:16>(v6684)
  t331 = extract<15:8>(v6684)
  t332 = extract<63:56>(v6856)
  t333 = extract<55:48>(v6856)
  t334 = extract<47:40>(v6856)
  t335 = extract<39:32>(v6856)
  t336 = extract<31:24>(v6856)
  t337 = extract<23:16>(v6856)
  t338 = extract<15:8>(v6856)
  t339 = (((v6770 == 1) ? 0x1 : 0x0) & 0x1)
  t340 = zext<?>(v6878)
  t341 = (extract<31:0>(v6876) & v6879)
  t342 = extract<63:56>(v6883)
  t343 = extract<55:48>(v6883)
  t344 = extract<47:40>(v6883)
  t345 = extract<39:32>(v6883)
  t346 = extract<31:24>(v6882)
  t347 = extract<23:16>(v6882)
  t348 = extract<15:8>(v6882)
  t349 = extract<63:56>(v6954)
  t350 = extract<55:48>(v6954)
  t351 = extract<47:40>(v6954)
  t352 = extract<39:32>(v6954)
  t353 = extract<31:24>(v6954)
  t354 = extract<23:16>(v6954)
  t355 = extract<15:8>(v6954)
  t356 = extract<63:56>(v7528)
  t357 = extract<55:48>(v7528)
  t358 = extract<47:40>(v7528)
  t359 = extract<39:32>(v7528)
  t360 = extract<31:24>(v7528)
  t361 = extract<23:16>(v7528)
  t362 = extract<15:8>(v7528)
  t363 = extract<63:56>(v7602)
  t364 = extract<55:48>(v7602)
  t365 = extract<47:40>(v7602)
  t366 = extract<39:32>(v7602)
  t367 = extract<31:24>(v7602)
  t368 = extract<23:16>(v7602)
  t369 = extract<15:8>(v7602)
  t370 = extract<63:56>(v7659)
  t371 = extract<55:48>(v7659)
  t372 = extract<47:40>(v7659)
  t373 = extract<39:32>(v7659)
  t374 = extract<31:24>(v7659)
  t375 = extract<23:16>(v7659)
  t376 = extract<15:8>(v7659)
  t377 = extract<63:56>(v7743)
  t378 = extract<55:48>(v7743)
  t379 = extract<47:40>(v7743)
  t380 = extract<39:32>(v7743)
  t381 = extract<31:24>(v7743)
  t382 = extract<23:16>(v7743)
  t383 = extract<15:8>(v7743)
  t384 = extract<63:56>(v7910)
  t385 = extract<55:48>(v7910)
  t386 = extract<47:40>(v7910)
  t387 = extract<39:32>(v7910)
  t388 = extract<31:24>(v7910)
  t389 = extract<23:16>(v7910)
  t390 = extract<15:8>(v7910)
  t391 = extract<31:0>(v7938)
  t392 = (0x1 | (((v7957 == 0) ? 0x1 : 0x0) & 0x6c))
  t393 = zext<?>(v7995)
  t394 = extract<31:0>(v8114)
  t395 = (v8098 - v8091)
  t396 = (extract<31:0>(v8114) + zext<?>(v8133))
  t397 = (v8139 - (v8123 + zext<?>(v8157)))
  t398 = extract<63:56>(v8554)
  t399 = extract<55:48>(v8554)
  t400 = extract<47:40>(v8554)
  t401 = extract<39:32>(v8554)
  t402 = extract<31:24>(v8554)
  t403 = extract<23:16>(v8554)
  t404 = extract<15:8>(v8554)
  t405 = extract<63:56>(v8567)
  t406 = extract<55:48>(v8567)
  t407 = extract<47:40>(v8567)
  t408 = extract<39:32>(v8567)
  t409 = extract<31:24>(v8567)
  t410 = extract<23:16>(v8567)
  t411 = extract<15:8>(v8567)
  t412 = extract<63:56>(v8580)
  t413 = extract<55:48>(v8580)
  t414 = extract<47:40>(v8580)
  t415 = extract<39:32>(v8580)
  t416 = extract<31:24>(v8580)
  t417 = extract<23:16>(v8580)
  t418 = extract<15:8>(v8580)
  t419 = extract<63:56>(v8054)
  t420 = extract<55:48>(v8054)
  t421 = extract<47:40>(v8054)
  t422 = extract<39:32>(v8054)
  t423 = extract<31:24>(v8054)
  t424 = extract<23:16>(v8054)
  t425 = extract<15:8>(v8054)
  t426 = extract<63:56>(v8238)
  t427 = extract<55:48>(v8238)
  t428 = extract<47:40>(v8238)
  t429 = extract<39:32>(v8238)
  t430 = extract<31:24>(v8238)
  t431 = extract<23:16>(v8238)
  t432 = extract<15:8>(v8238)
  t433 = extract<63:56>(v8369)
  t434 = extract<55:48>(v8369)
  t435 = extract<47:40>(v8369)
  t436 = extract<39:32>(v8369)
  t437 = extract<31:24>(v8369)
  t438 = extract<23:16>(v8369)
  t439 = extract<15:8>(v8369)
  t440 = extract<63:56>(v8688)
  t441 = extract<55:48>(v8688)
  t442 = extract<47:40>(v8688)
  t443 = extract<39:32>(v8688)
  t444 = extract<31:24>(v8688)
  t445 = extract<23:16>(v8688)
  t446 = extract<15:8>(v8688)
  t447 = extract<63:56>(v8707)
  t448 = extract<55:48>(v8707)
  t449 = extract<47:40>(v8707)
  t450 = extract<39:32>(v8707)
  t451 = extract<31:24>(v8707)
  t452 = extract<23:16>(v8707)
  t453 = extract<15:8>(v8707)
  t454 = extract<63:56>(((v5288 + v5754) - v8671))
  t455 = extract<55:48>(((v5288 + v5754) - v8671))
  t456 = extract<47:40>(((v5288 + v5754) - v8671))
  t457 = extract<39:32>(((v5288 + v5754) - v8671))
  t458 = extract<31:24>(((v5288 + v5754) - v8671))
  t459 = extract<23:16>(((v5288 + v5754) - v8671))
  t460 = extract<15:8>(((v5288 + v5754) - v8671))
  t461 = extract<63:56>(v8984)
  t462 = extract<55:48>(v8984)
  t463 = extract<47:40>(v8984)
  t464 = extract<39:32>(v8984)
  t465 = extract<31:24>(v8984)
  t466 = extract<23:16>(v8984)
  t467 = extract<15:8>(v8984)
  t468 = extract<63:56>(v9021)
  t469 = extract<55:48>(v9021)
  t470 = extract<47:40>(v9021)
  t471 = extract<39:32>(v9021)
  t472 = extract<31:24>(v9021)
  t473 = extract<23:16>(v9021)
  t474 = extract<15:8>(v9021)
  t475 = extract<63:56>(v9166)
  t476 = extract<55:48>(v9166)
  t477 = extract<47:40>(v9166)
  t478 = extract<39:32>(v9166)
  t479 = extract<31:24>(v9166)
  t480 = extract<23:16>(v9166)
  t481 = extract<15:8>(v9166)
  t482 = extract<63:56>(v9187)
  t483 = extract<55:48>(v9187)
  t484 = extract<47:40>(v9187)
  t485 = extract<39:32>(v9187)
  t486 = extract<31:24>(v9187)
  t487 = extract<23:16>(v9187)
  t488 = extract<15:8>(v9187)
  t489 = extract<63:56>(v9228)
  t490 = extract<55:48>(v9228)
  t491 = extract<47:40>(v9228)
  t492 = extract<39:32>(v9228)
  t493 = extract<31:24>(v9228)
  t494 = extract<23:16>(v9228)
  t495 = extract<15:8>(v9228)
  t496 = extract<63:56>(v9273)
  t497 = extract<55:48>(v9273)
  t498 = extract<47:40>(v9273)
  t499 = extract<39:32>(v9273)
  t500 = extract<31:24>(v9273)
  t501 = extract<23:16>(v9273)
  t502 = extract<15:8>(v9273)
  t503 = extract<63:56>(v9359)
  t504 = extract<55:48>(v9359)
  t505 = extract<47:40>(v9359)
  t506 = extract<39:32>(v9359)
  t507 = extract<31:24>(v9359)
  t508 = extract<23:16>(v9359)
  t509 = extract<15:8>(v9359)
  t510 = extract<63:56>(v9464)
  t511 = extract<55:48>(v9464)
  t512 = extract<47:40>(v9464)
  t513 = extract<39:32>(v9464)
  t514 = extract<31:24>(v9464)
  t515 = extract<23:16>(v9464)
  t516 = extract<15:8>(v9464)
  t517 = extract<63:56>(v9472)
  t518 = extract<55:48>(v9472)
  t519 = extract<47:40>(v9472)
  t520 = extract<39:32>(v9472)
  t521 = extract<31:24>(v9472)
  t522 = extract<23:16>(v9472)
  t523 = extract<15:8>(v9472)
  t524 = extract<63:56>(v9504)
  t525 = extract<55:48>(v9504)
  t526 = extract<47:40>(v9504)
  t527 = extract<39:32>(v9504)
  t528 = extract<31:24>(v9504)
  t529 = extract<23:16>(v9504)
  t530 = extract<15:8>(v9504)
  t531 = extract<63:56>(v9502)
  t532 = extract<55:48>(v9502)
  t533 = extract<47:40>(v9502)
  t534 = extract<39:32>(v9502)
  t535 = extract<31:24>(v9502)
  t536 = extract<23:16>(v9502)
  t537 = extract<15:8>(v9502)
  t538 = extract<7:0>(v9650)
  t539 = (0x2 * extract<7:0>(v9650))
  t540 = (0x3 * extract<7:0>(v9650))
  t541 = (0x4 * extract<7:0>(v9650))
  t542 = (0x5 * extract<7:0>(v9650))
  t543 = (0x6 * extract<7:0>(v9650))
  t544 = (0x7 * extract<7:0>(v9650))
  t545 = (0x8 * extract<7:0>(v9650))
  t546 = (0x9 * extract<7:0>(v9650))
  t547 = (0xa * extract<7:0>(v9650))
  t548 = (0xb * extract<7:0>(v9650))
  t549 = (0xc * extract<7:0>(v9650))
  t550 = (0xd * extract<7:0>(v9650))
  t551 = (0xe * extract<7:0>(v9650))
  t552 = (0xf * extract<7:0>(v9650))
  t553 = (0x10 * extract<7:0>(v9650))
  t554 = (0x11 * extract<7:0>(v9650))
  t555 = (0x12 * extract<7:0>(v9650))
  t556 = (0x13 * extract<7:0>(v9650))
  t557 = (0x14 * extract<7:0>(v9650))
  t558 = (0x15 * extract<7:0>(v9650))
  t559 = (0x16 * extract<7:0>(v9650))
  t560 = (0x17 * extract<7:0>(v9650))
  t561 = (0x18 * extract<7:0>(v9650))
  t562 = (0x19 * extract<7:0>(v9650))
  t563 = (0x1a * extract<7:0>(v9650))
  t564 = (0x1b * extract<7:0>(v9650))
  t565 = (0x1c * extract<7:0>(v9650))
  t566 = (0x1d * extract<7:0>(v9650))
  t567 = (0x1e * extract<7:0>(v9650))
  t568 = (0x1f * extract<7:0>(v9650))
  t569 = (0x20 * extract<7:0>(v9650))
  t570 = (0x21 * extract<7:0>(v9650))
  t571 = (0x22 * extract<7:0>(v9650))
  t572 = (0x23 * extract<7:0>(v9650))
  t573 = (0x24 * extract<7:0>(v9650))
  t574 = (0x25 * extract<7:0>(v9650))
  t575 = (0x26 * extract<7:0>(v9650))
  t576 = (0x27 * extract<7:0>(v9650))
  t577 = (0x28 * extract<7:0>(v9650))
  t578 = (0x29 * extract<7:0>(v9650))
  t579 = (0x2a * extract<7:0>(v9650))
  t580 = (0x2b * extract<7:0>(v9650))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411cea6c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b0d4c9: mov rbp, rsp
    rbp = v2783;

    // 0x140b0d4d3: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140b0d4e2: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x140b0d547: imul rax, rsi
    rax = v2931;

    // 0x140b0d54b: mov r10, rax
    r10 = v2939;

    // 0x140b0d572: mov rdx, rax
    rdx = v2964;

    // 0x140b0d583: mov r9, rdx
    r9 = v2985;

    // 0x140b0d58d: mov rcx, r9
    rcx = v3003;

    // 0x140b0d594: mov rsi, r9
    rsi = v3003;

    // 0x140b0d5b6: mov r8, rdx
    r8 = v2985;

    // 0x140b0d5c0: mov rcx, r8
    rcx = v3073;

    // 0x140b0d5c7: mov r9, r8
    r9 = v3073;

    // 0x140b0d5f2: mov r9, rdx
    r9 = v2985;

    // 0x140b0d5fc: mov rcx, r9
    rcx = v3140;

    // 0x140b0d603: mov r10, r9
    r10 = v3140;

    // 0x140b0d635: mov rcx, rdx
    rcx = v3205;

    // 0x140b0d63c: mov r10, rdx
    r10 = v3205;

    // 0x140b0d64c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2729;

    // 0x140b0d683: mov rdx, r15
    rdx = v3248;

    // 0x140b0d786: mov rdx, rax
    rdx = v3733;

    // 0x140b0d7a1: mov rcx, rdx
    rcx = v3741;

    // 0x140b0d7a8: or rax, rcx
    rax = v3758;

    // 0x140b0d7b5: mov rdx, rax
    rdx = v3774;

    // 0x140b0d7bf: mov rcx, rdx
    rcx = v3792;

    // 0x140b0d7c6: mov rdi, rdx
    rdi = v3792;

    // 0x140b0d7dd: mov r10, rax
    r10 = v3774;

    // 0x140b0d7e7: mov rcx, r10
    rcx = v3839;

    // 0x140b0d7ee: mov rdx, r10
    rdx = v3839;

    // 0x140b0d810: mov r9, rax
    r9 = v3774;

    // 0x140b0d821: mov rcx, r9
    rcx = v3912;

    // 0x140b0d828: mov r10, r9
    r10 = v3912;

    // 0x140b0d863: mov r9, rax
    r9 = v3774;

    // 0x140b0d86d: mov rcx, r9
    rcx = v3995;

    // 0x140b0d874: mov r10, r9
    r10 = v3995;

    // 0x140b0d89b: mov rax, qword ptr [rbp - 0x10]
    rax = v3277;

    // 0x140b0d8eb: mov r15, rax
    r15 = v4156;

    // 0x140b0d8f5: mov rcx, r15
    rcx = v4174;

    // 0x140b0d8fc: mov r11, r15
    r11 = v4174;

    // 0x140b0d910: mov rdi, rax
    rdi = v4156;

    // 0x140b0d91a: mov rcx, rdi
    rcx = v4214;

    // 0x140b0d921: mov r13, rdi
    r13 = v4214;

    // 0x140b0d962: mov r14, rax
    r14 = v4156;

    // 0x140b0d96c: mov rcx, r14
    rcx = v4309;

    // 0x140b0d973: mov r15, r14
    r15 = v4309;

    // 0x140b0d9b4: mov rcx, rax
    rcx = v4391;

    // 0x140b0d9bb: mov r14, rax
    r14 = v4391;

    // 0x140b0da3d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2964;

    // 0x140b0da44: mov rax, rdx
    rax = v4644;

    // 0x140b0da4d: or rcx, rax
    rcx = v4648;

    // 0x140b0da50: mov rsi, rcx
    rsi = v4657;

    // 0x140b0da5a: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x140b0da61: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x140b0da6b: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x140b0da73: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x140b0da81: mov r9, qword ptr [r8 + 0xc0]
    r9 = v2390;

    // 0x140b0da88: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x140b0da96: mov rax, qword ptr [r8 + 0xf0]
    rax = v2406;

    // 0x140b0daa4: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x140b0dab2: mov rax, qword ptr [r8 + 0x158]
    rax = v2059;

    // 0x140b0dac0: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x140b0dace: mov rcx, qword ptr [r8 + 8]
    rcx = v2048;

    // 0x140b0dadc: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3032;

    // 0x140b0daf9: add rcx, rax
    rcx = t1;

    // 0x140b0db0a: imul rdx, qword ptr [rbp - 0x40]
    rdx = v4831;

    // 0x140b0db19: mov r8, qword ptr [rbp - 0x20]
    r8 = v2818;

    // 0x140b0db3b: mov r10, rdi
    r10 = v4878;

    // 0x140b0db4b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2805;

    // 0x140b0db56: mov rcx, rax
    rcx = v4893;

    // 0x140b0db59: mov r11, rax
    r11 = v4893;

    // 0x140b0db86: imul rax, r10
    rax = v4947;

    // 0x140b0db8a: mov r12, r10
    r12 = v4880;

    // 0x140b0dbb0: mov r10, r8
    r10 = v4845;

    // 0x140b0dbb7: mov r13, rsi
    r13 = v5002;

    // 0x140b0dbc7: mov r8, qword ptr [rbp - 0x50]
    r8 = v3248;

    // 0x140b0dbe6: imul rax, r13
    rax = v5045;

    // 0x140b0dbee: imul rsi, r12
    rsi = v5027;

    // 0x140b0dc10: mov rdx, rdi
    rdx = v4891;

    // 0x140b0dc37: imul rsi, rdx
    rsi = v5134;

    // 0x140b0dc5e: imul r13, r12
    r13 = v5192;

    // 0x140b0dc69: mov r8, r9
    r8 = v4718;

    // 0x140b0dc73: mov rdx, r9
    rdx = v4718;

    // 0x140b0dcab: mov rax, qword ptr [rsi + rax]
    rax = v5072;

    // 0x140b0dce0: imul r15, r12
    r15 = v5320;

    // 0x140b0dd02: mov rdx, r10
    rdx = v5000;

    // 0x140b0dd08: mov rcx, rdi
    rcx = v4891;

    // 0x140b0dd2b: mov r11, rdx
    r11 = v5380;

    // 0x140b0dd38: mov r9, r14
    r9 = v4791;

    // 0x140b0dd3b: xor r14, rdx
    r14 = v5428;

    // 0x140b0dd42: mov rcx, r14
    rcx = v5439;

    // 0x140b0dd49: mov rdi, r14
    rdi = v5439;

    // 0x140b0dd78: mov r14, r9
    r14 = v5430;

    // 0x140b0dd7b: xor r14, rax
    r14 = v5508;

    // 0x140b0dd82: mov rcx, r14
    rcx = v5519;

    // 0x140b0dd89: mov rdx, r14
    rdx = v5519;

    // 0x140b0dda7: mov rsi, r9
    rsi = v5430;

    // 0x140b0ddaa: xor rsi, r14
    rsi = v5566;

    // 0x140b0ddb1: mov rcx, rsi
    rcx = v5577;

    // 0x140b0ddb8: mov rax, rsi
    rax = v5577;

    // 0x140b0dde3: mov rsi, r9
    rsi = v5430;

    // 0x140b0dded: xor rsi, rdx
    rsi = v5634;

    // 0x140b0ddf4: mov rcx, rsi
    rcx = v5656;

    // 0x140b0ddfb: mov r14, rsi
    r14 = v5656;

    // 0x140b0de30: mov r14, qword ptr [rbp - 0x30]
    r14 = v5004;

    // 0x140b0de34: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5267;

    // 0x140b0de38: imul rsi, r14
    rsi = v5733;

    // 0x140b0de4a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4746;

    // 0x140b0de51: imul r8, rsi
    r8 = t2;

    // 0x140b0de63: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5359;

    // 0x140b0de67: imul rdx, r14
    rdx = v5794;

    // 0x140b0de6f: imul r10, r14
    r10 = v5409;

    // 0x140b0de89: xor r9, rax
    r9 = v5842;

    // 0x140b0de90: mov rcx, r9
    rcx = v5851;

    // 0x140b0de97: mov r14, r9
    r14 = v5851;

    // 0x140b0de9e: shr r14, cl
    r14 = v5866;

    // 0x140b0dedb: mov r8, rsi
    r8 = v5956;

    // 0x140b0dede: xor r8, rdi
    r8 = v5958;

    // 0x140b0dee5: mov rcx, r8
    rcx = v5969;

    // 0x140b0deec: mov rbx, r8
    rbx = v5969;

    // 0x140b0df0d: mov rdi, rsi
    rdi = v5956;

    // 0x140b0df10: xor rdi, rdx
    rdi = v6020;

    // 0x140b0df17: mov rcx, rdi
    rcx = v6031;

    // 0x140b0df1e: mov r8, rdi
    r8 = v6031;

    // 0x140b0df32: sub rbx, rax
    rbx = v6071;

    // 0x140b0df42: mov r10, r11
    r10 = v5426;

    // 0x140b0df48: mov r14, qword ptr [rbp - 0x40]
    r14 = v2898;

    // 0x140b0df4f: mov r9, rcx
    r9 = v6102;

    // 0x140b0df60: mov rdi, rsi
    rdi = v5956;

    // 0x140b0df63: xor rdi, rdx
    rdi = v6122;

    // 0x140b0df6a: mov rcx, rdi
    rcx = v6133;

    // 0x140b0df71: mov rbx, rdi
    rbx = v6133;

    // 0x140b0df7f: add r12, rax
    r12 = v6005;

    // 0x140b0df91: mov r11, r12
    r11 = v6166;

    // 0x140b0dfbf: mov rdi, rsi
    rdi = v5956;

    // 0x140b0dfc2: xor rdi, rdx
    rdi = v6248;

    // 0x140b0dfc9: mov rcx, rdi
    rcx = v6259;

    // 0x140b0dfd0: mov rbx, rdi
    rbx = v6259;

    // 0x140b0e008: xor rsi, rdi
    rsi = v6335;

    // 0x140b0e00f: mov rcx, rsi
    rcx = v6344;

    // 0x140b0e016: mov rbx, rsi
    rbx = v6344;

    // 0x140b0e039: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5735;

    // 0x140b0e048: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5796;

    // 0x140b0e06c: mov r10, rax
    r10 = v6469;

    // 0x140b0e07d: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4772;

    // 0x140b0e084: mov rsi, r9
    rsi = v6491;

    // 0x140b0e087: xor rsi, rdx
    rsi = t3;

    // 0x140b0e08a: imul rsi, rdx
    rsi = t4;

    // 0x140b0e08e: mov rcx, rsi
    rcx = v6502;

    // 0x140b0e091: shr rcx, 0x3c
    rcx = t5;

    // 0x140b0e095: mov rax, rsi
    rax = v6502;

    // 0x140b0e098: shr rax, 0x20
    rax = t6;

    // 0x140b0e09c: shr rax, cl
    rax = t7;

    // 0x140b0e09f: xor rax, rsi
    rax = t8;

    // 0x140b0e0ac: mov r8, r9
    r8 = v6491;

    // 0x140b0e0af: xor r8, rdi
    r8 = t9;

    // 0x140b0e0b2: imul r8, rdi
    r8 = t10;

    // 0x140b0e0b6: mov rcx, r8
    rcx = v6549;

    // 0x140b0e0b9: shr rcx, 0x3c
    rcx = t11;

    // 0x140b0e0bd: mov rsi, r8
    rsi = v6549;

    // 0x140b0e0c0: shr rsi, 0x20
    rsi = t12;

    // 0x140b0e0c4: shr rsi, cl
    rsi = t13;

    // 0x140b0e0c7: imul rax, rdx
    rax = t14;

    // 0x140b0e0cb: xor rsi, r8
    rsi = t15;

    // 0x140b0e0ce: imul rsi, rdi
    rsi = t16;

    // 0x140b0e0d2: xor rsi, rax
    rsi = t17;

    // 0x140b0e0df: mov rdi, r9
    rdi = v6491;

    // 0x140b0e0e2: mov rbx, r9
    rbx = v6491;

    // 0x140b0e0e5: xor rdi, rdx
    rdi = t18;

    // 0x140b0e0e8: imul rdi, rdx
    rdi = t19;

    // 0x140b0e0ec: mov rcx, rdi
    rcx = v6613;

    // 0x140b0e0ef: shr rcx, 0x3c
    rcx = t20;

    // 0x140b0e0f3: mov r8, rdi
    r8 = v6613;

    // 0x140b0e0f6: shr r8, 0x20
    r8 = t21;

    // 0x140b0e0fa: shr r8, cl
    r8 = t22;

    // 0x140b0e107: xor rcx, rsi
    rcx = t23;

    // 0x140b0e10a: mov rsi, rcx
    rsi = v6644;

    // 0x140b0e114: xor r8, rdi
    r8 = t24;

    // 0x140b0e117: imul r8, rdx
    r8 = t25;

    // 0x140b0e11b: xor r8, rax
    r8 = t26;

    // 0x140b0e128: xor rcx, r8
    rcx = t27;

    // 0x140b0e12b: mov rdx, rcx
    rdx = v6684;

    // 0x140b0e135: mov r15, r10
    r15 = v6476;

    // 0x140b0e138: mov rdi, r11
    rdi = v6211;

    // 0x140b0e146: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2818;

    // 0x140b0e14a: mov r10, qword ptr [rbp - 0x88]
    r10 = v4959;

    // 0x140b0e154: sub rdi, r15
    rdi = v6706;

    // 0x140b0e169: lea r13, [rdi + rcx]
    r13 = v6755;

    // 0x140b0e16d: imul r13, r8
    r13 = v6757;

    // 0x140b0e171: mov rcx, rsi
    rcx = v6651;

    // 0x140b0e174: or rcx, rdx
    rcx = t28;

    // 0x140b0e177: sete dl
    rdx = t29;

    // 0x140b0e184: xor r9, rsi
    r9 = t30;

    // 0x140b0e187: imul r9, rsi
    r9 = t31;

    // 0x140b0e18b: mov rcx, r9
    rcx = v6783;

    // 0x140b0e18e: shr rcx, 0x3c
    rcx = t32;

    // 0x140b0e192: mov r11, r9
    r11 = v6783;

    // 0x140b0e195: shr r11, 0x20
    r11 = t33;

    // 0x140b0e199: shr r11, cl
    r11 = t34;

    // 0x140b0e19c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5478;

    // 0x140b0e1a4: mov r14, qword ptr [rbp - 0x78]
    r14 = v5811;

    // 0x140b0e1ac: and dl, r10b
    rdx = t35;

    // 0x140b0e1af: xor r11, r9
    r11 = t36;

    // 0x140b0e1b2: imul r11, rsi
    r11 = t37;

    // 0x140b0e1b6: xor r11, rax
    r11 = t38;

    // 0x140b0e1c3: xor rcx, r11
    rcx = t39;

    // 0x140b0e1d2: sete sil
    rsi = t40;

    // 0x140b0e1d6: movzx ecx, dl
    rcx = t41;

    // 0x140b0e1d9: and esi, ecx
    rsi = t42;

    // 0x140b0e1db: mov r9, rsi
    r9 = v6883;

    // 0x140b0e1ec: mov rsi, rbx
    rsi = v6604;

    // 0x140b0e1ef: xor rsi, rdx
    rsi = t43;

    // 0x140b0e1f2: imul rsi, rdx
    rsi = t44;

    // 0x140b0e1f6: mov rcx, rsi
    rcx = v6914;

    // 0x140b0e1f9: shr rcx, 0x3c
    rcx = t45;

    // 0x140b0e1fd: mov r11, rsi
    r11 = v6914;

    // 0x140b0e200: shr r11, 0x20
    r11 = t46;

    // 0x140b0e204: shr r11, cl
    r11 = t47;

    // 0x140b0e207: xor r11, rsi
    r11 = t48;

    // 0x140b0e20a: imul r11, rdx
    r11 = t49;

    // 0x140b0e20e: xor r11, rax
    r11 = t50;

    // 0x140b0e218: mov rax, r11
    rax = v6954;

    // 0x140b0e21b: sub rax, r12
    rax = v6972;

    // 0x140b0e21e: sub rax, r15
    rax = v6974;

    // 0x140b0e221: sub rax, r13
    rax = t51;

    // 0x140b0e22e: add r8, rax
    r8 = t52;

    // 0x140b0e231: imul r8, r9
    r8 = t53;

    // 0x140b0e235: lea r11, [r8 + r13]
    r11 = t54;

    // 0x140b0e239: sub rdi, r11
    rdi = t55;

    // 0x140b0e246: mov r14, qword ptr [rbp - 0x70]
    r14 = v6425;

    // 0x140b0e24a: mov rbx, r14
    rbx = v7024;

    // 0x140b0e24d: xor rbx, rax
    rbx = v7022;

    // 0x140b0e254: mov rcx, rbx
    rcx = v7035;

    // 0x140b0e25b: mov r9, rbx
    r9 = v7035;

    // 0x140b0e26f: add rsi, rdi
    rsi = t56;

    // 0x140b0e283: mov rbx, r14
    rbx = v7024;

    // 0x140b0e286: xor rbx, rdi
    rbx = v7085;

    // 0x140b0e28d: mov rcx, rbx
    rcx = v7096;

    // 0x140b0e294: mov rax, rbx
    rax = v7096;

    // 0x140b0e2bf: mov rbx, r14
    rbx = v7024;

    // 0x140b0e2c2: xor rbx, r9
    rbx = v7152;

    // 0x140b0e2c9: mov rcx, rbx
    rcx = v7163;

    // 0x140b0e2d0: mov r12, rbx
    r12 = v7163;

    // 0x140b0e2f1: mov r10, qword ptr [rbp - 0x20]
    r10 = v2818;

    // 0x140b0e2f8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5004;

    // 0x140b0e302: imul rsi, r9
    rsi = v7066;

    // 0x140b0e306: mov r12, r9
    r12 = v7232;

    // 0x140b0e31d: mov rdx, r14
    rdx = v7024;

    // 0x140b0e320: xor r14, rdi
    r14 = v7256;

    // 0x140b0e327: mov rcx, r14
    rcx = v7267;

    // 0x140b0e32e: mov rbx, r14
    rbx = v7267;

    // 0x140b0e355: mov r14, rdi
    r14 = v7331;

    // 0x140b0e362: mov rdi, rdx
    rdi = v7258;

    // 0x140b0e365: xor rdi, rbx
    rdi = v7335;

    // 0x140b0e36c: mov rcx, rdi
    rcx = v7346;

    // 0x140b0e373: mov rdx, rdi
    rdx = v7346;

    // 0x140b0e392: mov rax, rdx
    rax = v7395;

    // 0x140b0e395: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6166;

    // 0x140b0e399: sub rax, rdx
    rax = v7413;

    // 0x140b0e39c: sub rax, r15
    rax = v7417;

    // 0x140b0e3a2: sub rax, r8
    rax = t57;

    // 0x140b0e3a5: sub rax, rsi
    rax = t58;

    // 0x140b0e3b2: add rcx, rax
    rcx = t59;

    // 0x140b0e3b5: mov rax, qword ptr [rbp - 0xa8]
    rax = v4679;

    // 0x140b0e3bc: add rax, rdx
    rax = v7467;

    // 0x140b0e3c3: add r15, rax
    r15 = v7469;

    // 0x140b0e3c6: add r15, r11
    r15 = t60;

    // 0x140b0e3c9: add r15, rsi
    r15 = t61;

    // 0x140b0e3d0: mov r8, r14
    r8 = v7377;

    // 0x140b0e3dd: add r15, rax
    r15 = t62;

    // 0x140b0e3e0: add r15, rcx
    r15 = v7520;

    // 0x140b0e3f9: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4447;

    // 0x140b0e411: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6315;

    // 0x140b0e418: or rdx, qword ptr [rbp - 0x120]
    rdx = v6228;

    // 0x140b0e427: mov r11, qword ptr [rbp - 0x100]
    r11 = v6438;

    // 0x140b0e431: mov r13, qword ptr [rbp - 0x10]
    r13 = v6742;

    // 0x140b0e435: or r13, qword ptr [rbp - 0x40]
    r13 = t63;

    // 0x140b0e439: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2857;

    // 0x140b0e43d: or rsi, r13
    rsi = v7602;

    // 0x140b0e444: mov rdi, r10
    rdi = v7219;

    // 0x140b0e44f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6410;

    // 0x140b0e456: mov rdx, r9
    rdx = v7648;

    // 0x140b0e45c: or rsi, r11
    rsi = t64;

    // 0x140b0e45f: add rdx, qword ptr [rbp - 0x140]
    rdx = v4795;

    // 0x140b0e466: mov rcx, rsi
    rcx = v7659;

    // 0x140b0e469: mov r10, rsi
    r10 = v7659;

    // 0x140b0e470: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4810;

    // 0x140b0e477: imul rcx, rsi
    rcx = t65;

    // 0x140b0e47b: add rax, rcx
    rax = t66;

    // 0x140b0e47e: sub rdx, rcx
    rdx = t67;

    // 0x140b0e481: sub rsi, rcx
    rsi = t68;

    // 0x140b0e484: imul rdx, r12
    rdx = v7703;

    // 0x140b0e488: add rax, rdx
    rax = t69;

    // 0x140b0e48b: sub rsi, rdx
    rsi = t70;

    // 0x140b0e492: add rsi, rax
    rsi = v7723;

    // 0x140b0e49c: mov al, byte ptr [rbp - 3]
    rax = t71;

    // 0x140b0e49f: and al, byte ptr [rbp - 4]
    rax = t71;

    // 0x140b0e4a2: and al, byte ptr [rbp - 5]
    rax = t71;

    // 0x140b0e4a5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4692;

    // 0x140b0e4b0: and rcx, rsi
    rcx = t72;

    // 0x140b0e4b6: or rdx, rcx
    rdx = v7782;

    // 0x140b0e4c3: imul rax, rdx
    rax = t73;

    // 0x140b0e4d1: imul rcx, rdx
    rcx = t74;

    // 0x140b0e4ef: add rsi, rcx
    rsi = t75;

    // 0x140b0e4f2: mov rdx, r10
    rdx = v7676;

    // 0x140b0e4f5: imul rdx, rsi
    rdx = t76;

    // 0x140b0e4f9: add rax, rdx
    rax = t77;

    // 0x140b0e4fc: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4746;

    // 0x140b0e503: xor r15, r14
    r15 = t78;

    // 0x140b0e506: add rcx, r15
    rcx = t79;

    // 0x140b0e509: sub rcx, rdx
    rcx = t80;

    // 0x140b0e50c: sub rsi, rdx
    rsi = t81;

    // 0x140b0e50f: imul rcx, r12
    rcx = v7868;

    // 0x140b0e513: add rax, rcx
    rax = t82;

    // 0x140b0e516: mov rdx, rsi
    rdx = v7876;

    // 0x140b0e519: sub rdx, rcx
    rdx = t83;

    // 0x140b0e520: add rdx, rax
    rdx = v7888;

    // 0x140b0e527: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6856;

    // 0x140b0e52e: or rcx, qword ptr [rbp - 0x108]
    rcx = t84;

    // 0x140b0e535: mov dl, byte ptr [rbp - 2]
    rdx = t85;

    // 0x140b0e538: mov eax, edx
    rax = t86;

    // 0x140b0e53e: or al, r11b
    rax = t87;

    // 0x140b0e541: or rcx, qword ptr [rbp - 0x110]
    rcx = t88;

    // 0x140b0e548: setne cl
    rcx = t89;

    // 0x140b0e54b: or cl, dl
    rcx = t89;

    // 0x140b0e54d: and cl, al
    rcx = t90;

    // 0x140b0e559: or al, cl
    rax = t91;

    // 0x140b0e55b: movzx eax, al
    rax = t92;

    // 0x140b0e55e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2805;

    // 0x140b0e565: imul rax, rdx
    rax = t93;

    // 0x140b0e576: imul rcx, rax
    rcx = t94;

    // 0x140b0e57a: add rcx, qword ptr [rbp - 0x148]
    rcx = t95;

    // 0x140b0e581: mov rsi, rcx
    rsi = v8018;

    // 0x140b0e59c: imul rax, rdx
    rax = t96;

    // 0x140b0e5a0: add rax, rcx
    rax = t97;

    // 0x140b0e5a7: mov r10, r8
    r10 = v7516;

    // 0x140b0e5aa: add rax, rsi
    rax = v8026;

    // 0x140b0e5ad: mov rcx, r9
    rcx = v7648;

    // 0x140b0e5b0: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4705;

    // 0x140b0e5b7: or rcx, rsi
    rcx = v8064;

    // 0x140b0e5ba: lea rdx, [r9 + rsi]
    rdx = v8064;

    // 0x140b0e5be: mov rbx, r9
    rbx = v7648;

    // 0x140b0e5c1: mov rdi, rdx
    rdi = v8073;

    // 0x140b0e5d1: mov r9, rsi
    r9 = v8064;

    // 0x140b0e5d4: and r9, r8
    r9 = t98;

    // 0x140b0e5d7: and rdi, r8
    rdi = t99;

    // 0x140b0e5da: mov rcx, rbx
    rcx = v8075;

    // 0x140b0e5e1: shr rsi, 0x27
    rsi = t100;

    // 0x140b0e5e7: or ebx, esi
    rbx = t101;

    // 0x140b0e5ec: adc ecx, esi
    rcx = t102;

    // 0x140b0e5f4: sbb ecx, ebx
    rcx = t103;

    // 0x140b0e5f6: shl rcx, 0x27
    rcx = t104;

    // 0x140b0e5fa: or rcx, rdx
    rcx = v8172;

    // 0x140b0e603: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4720;

    // 0x140b0e60a: sub rsi, rcx
    rsi = t105;

    // 0x140b0e613: mov r9, r10
    r9 = v8052;

    // 0x140b0e61d: or rdx, r10
    rdx = v8052;

    // 0x140b0e624: add rdx, rcx
    rdx = v8179;

    // 0x140b0e627: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5430;

    // 0x140b0e62e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3248;

    // 0x140b0e632: sub rdi, rsi
    rdi = v8248;

    // 0x140b0e635: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6469;

    // 0x140b0e639: or rcx, qword ptr [rbp - 0x38]
    rcx = v6102;

    // 0x140b0e63d: imul rcx, rdi
    rcx = v8250;

    // 0x140b0e641: add rcx, rsi
    rcx = v8267;

    // 0x140b0e64e: mov r8, qword ptr [rbp - 0x180]
    r8 = v4733;

    // 0x140b0e65c: imul r10, r13
    r10 = t106;

    // 0x140b0e671: sub r8, r10
    r8 = t107;

    // 0x140b0e677: sub rdi, r10
    rdi = t108;

    // 0x140b0e67a: add r10, rcx
    r10 = t109;

    // 0x140b0e67d: imul r8, r12
    r8 = v8313;

    // 0x140b0e681: sub rdi, r8
    rdi = t110;

    // 0x140b0e684: add r10, r8
    r10 = t111;

    // 0x140b0e68b: add r10, rdi
    r10 = v8357;

    // 0x140b0e68e: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3478;

    // 0x140b0e6a6: mov r9, qword ptr [rbp - 0x198]
    r9 = v3733;

    // 0x140b0e6b5: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2964;

    // 0x140b0e6bc: mov r8, r11
    r8 = v8421;

    // 0x140b0e6f8: mov rcx, r14
    rcx = v7851;

    // 0x140b0e6fb: imul rcx, r13
    rcx = t112;

    // 0x140b0e716: mov r11, qword ptr [rbp - 0x98]
    r11 = v2673;

    // 0x140b0e71d: mov r8, qword ptr [rbp - 0x30]
    r8 = v7528;

    // 0x140b0e724: mov r8, qword ptr [rbp - 0x90]
    r8 = v7743;

    // 0x140b0e72f: mov r8, qword ptr [rbp - 0x48]
    r8 = v7910;

    // 0x140b0e764: or rax, rdx
    rax = v8636;

    // 0x140b0e76b: add rax, qword ptr [rbp - 0x150]
    rax = t113;

    // 0x140b0e772: imul rax, qword ptr [rbp - 0x38]
    rax = v8663;

    // 0x140b0e784: imul rdx, r14
    rdx = t114;

    // 0x140b0e788: add rcx, rax
    rcx = t115;

    // 0x140b0e78f: sub rdx, rax
    rdx = t116;

    // 0x140b0e79a: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4759;

    // 0x140b0e7a1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6410;

    // 0x140b0e7a8: sub rcx, rbx
    rcx = t117;

    // 0x140b0e7ab: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7602;

    // 0x140b0e7af: imul rcx, rdi
    rcx = t118;

    // 0x140b0e7b3: mov r11, r15
    r11 = v7853;

    // 0x140b0e7b6: sub r11, rbx
    r11 = t119;

    // 0x140b0e7b9: sub r11, rcx
    r11 = t120;

    // 0x140b0e7bc: mov r14, qword ptr [rbp - 0xe8]
    r14 = v7238;

    // 0x140b0e7c3: imul r11, r14
    r11 = v8771;

    // 0x140b0e7c7: add r11, rcx
    r11 = t121;

    // 0x140b0e7d4: sub r8, qword ptr [rbp - 0x68]
    r8 = v8793;

    // 0x140b0e7ea: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4772;

    // 0x140b0e7f1: add r9, rdx
    r9 = t122;

    // 0x140b0e7f4: mov rax, qword ptr [rbp - 0x70]
    rax = v6425;

    // 0x140b0e7f8: add rdx, rax
    rdx = v8805;

    // 0x140b0e805: add r10, rax
    r10 = v8829;

    // 0x140b0e80d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4679;

    // 0x140b0e814: mov rax, qword ptr [rbp - 0x128]
    rax = v6211;

    // 0x140b0e81e: sub rax, r8
    rax = v8847;

    // 0x140b0e824: imul r10, rdi
    r10 = t123;

    // 0x140b0e828: sub rax, r10
    rax = t124;

    // 0x140b0e835: add r15, rax
    r15 = t125;

    // 0x140b0e86a: imul rax, rdi
    rax = t126;

    // 0x140b0e878: add rdi, rax
    rdi = t127;

    // 0x140b0e87b: mov rcx, r14
    rcx = v8779;

    // 0x140b0e87e: imul rdi, r14
    rdi = v8944;

    // 0x140b0e882: sub rax, rdi
    rax = t128;

    // 0x140b0e88f: add rax, rsi
    rax = t129;

    // 0x140b0e892: add rax, 0x259ad
    rax = t130;

    // 0x140b0e898: add rbx, r11
    rbx = t131;

    // 0x140b0e8a2: neg r11
    r11 = t132;

    // 0x140b0e8a5: mov r14, qword ptr [rbp - 0xf0]
    r14 = v8052;

    // 0x140b0e8b0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7659;

    // 0x140b0e8b4: mov rsi, r9
    rsi = v8811;

    // 0x140b0e8b7: imul rbx, r9
    rbx = t133;

    // 0x140b0e8bf: sub rdx, rbx
    rdx = t134;

    // 0x140b0e8c2: imul rdx, rcx
    rdx = v9036;

    // 0x140b0e8c6: mov r9, rcx
    r9 = v8952;

    // 0x140b0e8c9: sub rsi, rbx
    rsi = t135;

    // 0x140b0e8cc: sub rsi, rdx
    rsi = t136;

    // 0x140b0e8d3: mov rcx, rsi
    rcx = v9066;

    // 0x140b0e8e6: or r14, r9
    r14 = v9048;

    // 0x140b0e8e9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6469;

    // 0x140b0e8ed: mov r9, qword ptr [rbp - 0x48]
    r9 = v8707;

    // 0x140b0e8f5: mov rax, qword ptr [rbp - 0x50]
    rax = v8688;

    // 0x140b0e8f9: add rax, rbx
    rax = v9110;

    // 0x140b0e8fc: mov rsi, qword ptr [rbp - 0x58]
    rsi = t137;

    // 0x140b0e900: sub rsi, rbx
    rsi = v9120;

    // 0x140b0e903: sub r9, rbx
    r9 = v9104;

    // 0x140b0e906: mov rbx, r9
    rbx = v9130;

    // 0x140b0e909: mov r9, qword ptr [rbp - 0x10]
    r9 = v7602;

    // 0x140b0e90d: imul rsi, r9
    rsi = t138;

    // 0x140b0e911: add rax, rsi
    rax = t139;

    // 0x140b0e914: sub rbx, rsi
    rbx = t140;

    // 0x140b0e917: imul rbx, r14
    rbx = v9154;

    // 0x140b0e91b: add rbx, rax
    rbx = t141;

    // 0x140b0e91e: mov r14, qword ptr [rbp - 0x98]
    r14 = v2673;

    // 0x140b0e92c: add r11, qword ptr [rbp - 0xa0]
    r11 = v8984;

    // 0x140b0e94c: add rsi, qword ptr [rbp - 0x60]
    rsi = t142;

    // 0x140b0e950: add rsi, rdx
    rsi = t143;

    // 0x140b0e953: add rcx, rsi
    rcx = v9220;

    // 0x140b0e95d: add r8, qword ptr [rbp - 0x80]
    r8 = v7469;

    // 0x140b0e961: add r8, r10
    r8 = t144;

    // 0x140b0e96e: add rdx, r8
    rdx = t145;

    // 0x140b0e971: add rdx, r15
    rdx = v9265;

    // 0x140b0e988: add rax, r13
    rax = v9294;

    // 0x140b0e992: mov r12, r14
    r12 = v9174;

    // 0x140b0e99f: add rax, qword ptr [rbp - 0x88]
    rax = t146;

    // 0x140b0e9a6: imul rax, qword ptr [rbp - 0x40]
    rax = t147;

    // 0x140b0e9ab: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4718;

    // 0x140b0e9b2: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4679;

    // 0x140b0e9c9: add rdx, rax
    rdx = t148;

    // 0x140b0e9dd: imul rax, r9
    rax = t149;

    // 0x140b0e9e1: add rax, rsi
    rax = t150;

    // 0x140b0e9e4: add rax, rdi
    rax = t151;

    // 0x140b0e9e7: add rax, qword ptr [rbp - 0x20]
    rax = v9392;

    // 0x140b0e9f5: add rcx, rax
    rcx = t152;

    // 0x140b0e9f8: add rcx, qword ptr [rbp - 0x30]
    rcx = t153;

    // 0x140b0ea03: pop rbp
    rbp = v2057;

    // 0x14045df84: mov rsp, r12
    rsp = v9321;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8567;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8580;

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
    r9 = v8238;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8369;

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
    rbx = v9166;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9187;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9228;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9458;

    // 0x14014ff7b: mov rax, rcx
    rax = v9452;

    // 0x14014ff88: mov r10, rsi
    r10 = v9586;

    // 0x14014ff8b: imul r10, r8
    r10 = t154;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9594;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t155;

    // 0x14014ff96: mov rcx, r10
    rcx = v9594;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t156;

    // 0x14014ff9d: shr rbx, cl
    rbx = t157;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9508;

    // 0x14014ffa3: xor rbx, r10
    rbx = t158;

    // 0x14014ffa6: imul rbx, r8
    rbx = t159;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t160;

    // 0x14014ffad: shl rax, 0x30
    rax = t161;

    // 0x14014ffb1: or rax, r9
    rax = t162;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t163;

    // 0x14014ffc9: neg rcx
    rcx = t164;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t165;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t166;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t167;

    // 0x14014fff8: imul rdx, rbx
    rdx = t168;

    // 0x140150003: sub r9, rdx
    r9 = t169;

    // 0x140150006: mov rdx, rax
    rdx = v9650;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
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
    *(uint8_t*)0x7fff001fee77 = t177;
    *(uint8_t*)0x7fff001fee76 = t178;
    *(uint8_t*)0x7fff001fee75 = t179;
    *(uint8_t*)0x7fff001fee74 = t180;
    *(uint8_t*)0x7fff001fee73 = t181;
    *(uint8_t*)0x7fff001fee72 = t182;
    *(uint8_t*)0x7fff001fee71 = t183;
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
    *(uint8_t*)0x7fff001fee97 = t184;
    *(uint8_t*)0x7fff001fee96 = t185;
    *(uint8_t*)0x7fff001fee95 = t186;
    *(uint8_t*)0x7fff001fee94 = t187;
    *(uint8_t*)0x7fff001fee93 = t188;
    *(uint8_t*)0x7fff001fee92 = t189;
    *(uint8_t*)0x7fff001fee91 = t190;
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
    *(uint8_t*)0x7fff001feecf = t191;
    *(uint8_t*)0x7fff001feece = t192;
    *(uint8_t*)0x7fff001feecd = t193;
    *(uint8_t*)0x7fff001feecc = t194;
    *(uint8_t*)0x7fff001feecb = t195;
    *(uint8_t*)0x7fff001feeca = t196;
    *(uint8_t*)0x7fff001feec9 = t197;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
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
    *(uint8_t*)0x7fff001fef2f = t205;
    *(uint8_t*)0x7fff001fef2e = t206;
    *(uint8_t*)0x7fff001fef2d = t207;
    *(uint8_t*)0x7fff001fef2c = t208;
    *(uint8_t*)0x7fff001fef2b = t209;
    *(uint8_t*)0x7fff001fef2a = t210;
    *(uint8_t*)0x7fff001fef29 = t211;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t212;
    *(uint8_t*)0x7fff001fef3e = t213;
    *(uint8_t*)0x7fff001fef3d = t214;
    *(uint8_t*)0x7fff001fef3c = t215;
    *(uint8_t*)0x7fff001fef3b = t216;
    *(uint8_t*)0x7fff001fef3a = t217;
    *(uint8_t*)0x7fff001fef39 = t218;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t219;
    *(uint8_t*)0x7fff001fef46 = t220;
    *(uint8_t*)0x7fff001fef45 = t221;
    *(uint8_t*)0x7fff001fef44 = t222;
    *(uint8_t*)0x7fff001fef43 = t223;
    *(uint8_t*)0x7fff001fef42 = t224;
    *(uint8_t*)0x7fff001fef41 = t225;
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
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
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
    *(uint8_t*)0x7fff001fef97 = t233;
    *(uint8_t*)0x7fff001fef96 = t234;
    *(uint8_t*)0x7fff001fef95 = t235;
    *(uint8_t*)0x7fff001fef94 = t236;
    *(uint8_t*)0x7fff001fef93 = t237;
    *(uint8_t*)0x7fff001fef92 = t238;
    *(uint8_t*)0x7fff001fef91 = t239;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t240;
    *(uint8_t*)0x7fff001fef9e = t241;
    *(uint8_t*)0x7fff001fef9d = t242;
    *(uint8_t*)0x7fff001fef9c = t243;
    *(uint8_t*)0x7fff001fef9b = t244;
    *(uint8_t*)0x7fff001fef9a = t245;
    *(uint8_t*)0x7fff001fef99 = t246;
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
    *(uint8_t*)0x7fff001fefb7 = t247;
    *(uint8_t*)0x7fff001fefb6 = t248;
    *(uint8_t*)0x7fff001fefb5 = t249;
    *(uint8_t*)0x7fff001fefb4 = t250;
    *(uint8_t*)0x7fff001fefb3 = t251;
    *(uint8_t*)0x7fff001fefb2 = t252;
    *(uint8_t*)0x7fff001fefb1 = t253;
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

    // 0x1403c9008: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411cea7d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411cea8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1411ceaa0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140b0d4c8: push rbp
    *(uint8_t*)0x7fff001fee37 = t226;
    *(uint8_t*)0x7fff001fee36 = t227;
    *(uint8_t*)0x7fff001fee35 = t228;
    *(uint8_t*)0x7fff001fee34 = t229;
    *(uint8_t*)0x7fff001fee33 = t230;
    *(uint8_t*)0x7fff001fee32 = t231;
    *(uint8_t*)0x7fff001fee31 = t232;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b0d4db: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x140b0d4ea: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140b0d50a: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6d8449df15b54261;

    // 0x140b0d511: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2857;

    // 0x140b0d521: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6d8449df15b54262;

    // 0x140b0d524: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x140b0d52c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2898;

    // 0x140b0d56b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x2b;
    *(uint8_t*)0x7fff001fed5e = 0x43;
    *(uint8_t*)0x7fff001fed5d = 0x30;
    *(uint8_t*)0x7fff001fed5c = 0x3e;
    *(uint8_t*)0x7fff001fed5b = 0xa1;
    *(uint8_t*)0x7fff001fed5a = 0x87;
    *(uint8_t*)0x7fff001fed59 = 0x4d;
    *(uint64_t*)0x7fff001fed58 = v2964;

    // 0x140b0d5a1: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3032;

    // 0x140b0d66e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3277;

    // 0x140b0d6e7: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x30000000;

    // 0x140b0d6ea: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x34;
    *(uint8_t*)0x7fff001feca2 = 0xfd;
    *(uint8_t*)0x7fff001feca1 = 0xc0;
    *(uint64_t*)0x7fff001feca0 = v3404;

    // 0x140b0d6f4: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3b;
    *(uint64_t*)0x7fff001fec90 = v3478;

    // 0x140b0d703: mov dword ptr [rbp - 0xac], edi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x3b;
    *(uint8_t*)0x7fff001fed84 = 0xa9;
    *(uint32_t*)0x7fff001fed84 = 0x3ba9;

    // 0x140b0d71b: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0d722: cmp edi, r14d
    *(bytes<0>*)<sym> = 0xba9;

    // 0x140b0d72f: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3248;

    // 0x140b0d743: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x1;

    // 0x140b0d753: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xc4769e00;

    // 0x140b0d75d: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3b896200;

    // 0x140b0d76c: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x20;

    // 0x140b0d789: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3733;

    // 0x140b0d813: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0xe;
    *(uint8_t*)0x7fff001fed54 = 0xea;
    *(uint8_t*)0x7fff001fed53 = 0x74;
    *(uint8_t*)0x7fff001fed52 = 0xfd;
    *(uint8_t*)0x7fff001fed51 = 0xc0;
    *(uint64_t*)0x7fff001fed50 = v3774;

    // 0x140b0d8a4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4064;

    // 0x140b0d8b5: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0d8ba: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0d8cd: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0d949: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x10;
    *(uint8_t*)0x7fff001fecce = 0xcd;
    *(uint8_t*)0x7fff001feccd = 0x94;
    *(uint8_t*)0x7fff001feccc = 0x39;
    *(uint8_t*)0x7fff001feccb = 0x7b;
    *(uint8_t*)0x7fff001fecca = 0x10;
    *(uint8_t*)0x7fff001fecc9 = 0x6;
    *(uint64_t*)0x7fff001fecc8 = v4274;

    // 0x140b0d954: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140b0d994: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x20;
    *(uint8_t*)0x7fff001fecd6 = 0x92;
    *(uint8_t*)0x7fff001fecd5 = 0x85;
    *(uint8_t*)0x7fff001fecd4 = 0xdf;
    *(uint8_t*)0x7fff001fecd3 = 0x79;
    *(uint8_t*)0x7fff001fecd2 = 0x74;
    *(uint8_t*)0x7fff001fecd1 = 0x2;
    *(uint64_t*)0x7fff001fecd0 = v4358;

    // 0x140b0d99f: mov byte ptr [rbp - 5], r15b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140b0d9df: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x43;
    *(uint8_t*)0x7fff001fecde = 0x2b;
    *(uint8_t*)0x7fff001fecdd = 0x58;
    *(uint8_t*)0x7fff001fecdc = 0x86;
    *(uint8_t*)0x7fff001fecdb = 0x6d;
    *(uint8_t*)0x7fff001fecda = 0xdb;
    *(uint8_t*)0x7fff001fecd9 = 0xd6;
    *(uint64_t*)0x7fff001fecd8 = v4447;

    // 0x140b0d9e9: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140b0da03: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0da14: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0da22: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0da28: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0da53: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x2b;
    *(uint8_t*)0x7fff001fecfe = 0x43;
    *(uint8_t*)0x7fff001fecfd = 0x30;
    *(uint8_t*)0x7fff001fecfc = 0x3e;
    *(uint8_t*)0x7fff001fecfb = 0xa1;
    *(uint8_t*)0x7fff001fecfa = 0x87;
    *(uint8_t*)0x7fff001fecf9 = 0x4d;
    *(uint64_t*)0x7fff001fecf8 = v4657;

    // 0x140b0da64: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb9;
    *(uint8_t*)0x7fff001fed8e = 0x25;
    *(uint8_t*)0x7fff001fed8d = 0xfb;
    *(uint8_t*)0x7fff001fed8c = 0x7b;
    *(uint8_t*)0x7fff001fed8b = 0x38;
    *(uint8_t*)0x7fff001fed8a = 0xa8;
    *(uint8_t*)0x7fff001fed89 = 0xc6;
    *(uint64_t*)0x7fff001fed88 = v4679;

    // 0x140b0da6f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t254;
    *(uint8_t*)0x7fff001fedee = t255;
    *(uint8_t*)0x7fff001feded = t256;
    *(uint8_t*)0x7fff001fedec = t257;
    *(uint8_t*)0x7fff001fedeb = t258;
    *(uint8_t*)0x7fff001fedea = t259;
    *(uint8_t*)0x7fff001fede9 = t260;
    *(uint64_t*)0x7fff001fede8 = v4692;

    // 0x140b0da7a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t261;
    *(uint8_t*)0x7fff001fecc6 = t262;
    *(uint8_t*)0x7fff001fecc5 = t263;
    *(uint8_t*)0x7fff001fecc4 = t264;
    *(uint8_t*)0x7fff001fecc3 = t265;
    *(uint8_t*)0x7fff001fecc2 = t266;
    *(uint8_t*)0x7fff001fecc1 = t267;
    *(uint64_t*)0x7fff001fecc0 = v4705;

    // 0x140b0da8f: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t268;
    *(uint8_t*)0x7fff001fecbe = t269;
    *(uint8_t*)0x7fff001fecbd = t270;
    *(uint8_t*)0x7fff001fecbc = t271;
    *(uint8_t*)0x7fff001fecbb = t272;
    *(uint8_t*)0x7fff001fecba = t273;
    *(uint8_t*)0x7fff001fecb9 = t274;
    *(uint64_t*)0x7fff001fecb8 = v4720;

    // 0x140b0da9d: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4733;

    // 0x140b0daab: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t275;
    *(uint8_t*)0x7fff001fed66 = t276;
    *(uint8_t*)0x7fff001fed65 = t277;
    *(uint8_t*)0x7fff001fed64 = t278;
    *(uint8_t*)0x7fff001fed63 = t279;
    *(uint8_t*)0x7fff001fed62 = t280;
    *(uint8_t*)0x7fff001fed61 = t281;
    *(uint64_t*)0x7fff001fed60 = v4746;

    // 0x140b0dab9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t282;
    *(uint8_t*)0x7fff001fed96 = t283;
    *(uint8_t*)0x7fff001fed95 = t284;
    *(uint8_t*)0x7fff001fed94 = t285;
    *(uint8_t*)0x7fff001fed93 = t286;
    *(uint8_t*)0x7fff001fed92 = t287;
    *(uint8_t*)0x7fff001fed91 = t288;
    *(uint64_t*)0x7fff001fed90 = v4759;

    // 0x140b0dac7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t289;
    *(uint8_t*)0x7fff001fed76 = t290;
    *(uint8_t*)0x7fff001fed75 = t291;
    *(uint8_t*)0x7fff001fed74 = t292;
    *(uint8_t*)0x7fff001fed73 = t293;
    *(uint8_t*)0x7fff001fed72 = t294;
    *(uint8_t*)0x7fff001fed71 = t295;
    *(uint64_t*)0x7fff001fed70 = v4772;

    // 0x140b0daf2: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x8f;
    *(uint8_t*)0x7fff001fecf6 = 0x4a;
    *(uint8_t*)0x7fff001fecf5 = 0x15;
    *(uint8_t*)0x7fff001fecf4 = 0x27;
    *(uint8_t*)0x7fff001fecf3 = 0xfd;
    *(uint8_t*)0x7fff001fecf2 = 0xe3;
    *(uint8_t*)0x7fff001fecf1 = 0x9;
    *(uint64_t*)0x7fff001fecf0 = v4795;

    // 0x140b0dafc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t296;
    *(uint8_t*)0x7fff001feda6 = t297;
    *(uint8_t*)0x7fff001feda5 = t298;
    *(uint8_t*)0x7fff001feda4 = t299;
    *(uint8_t*)0x7fff001feda3 = t300;
    *(uint8_t*)0x7fff001feda2 = t301;
    *(uint8_t*)0x7fff001feda1 = t302;
    *(uint64_t*)0x7fff001feda0 = v4810;

    // 0x140b0db1d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4b85fdb634c13571;

    // 0x140b0db24: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140b0db34: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4b85fdb634c13572;

    // 0x140b0db5c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x8;
    *(uint8_t*)0x7fff001fecee = 0x3;
    *(uint8_t*)0x7fff001feced = 0x5f;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x1c;
    *(uint8_t*)0x7fff001fecea = 0x18;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v4893;

    // 0x140b0db9a: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xb285a2b02bf0e45;

    // 0x140b0db9d: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140b0dbad: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xb285a2b02bf0e46;

    // 0x140b0dbea: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v5004;

    // 0x140b0dbf5: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001fee0f = 0x38;
    *(uint8_t*)0x7fff001fee0e = 0xae;
    *(uint8_t*)0x7fff001fee0d = 0xa2;
    *(uint8_t*)0x7fff001fee0c = 0xa6;
    *(uint8_t*)0x7fff001fee0b = 0xac;
    *(uint8_t*)0x7fff001fee0a = 0x4;
    *(uint8_t*)0x7fff001fee09 = 0xdc;
    *(uint64_t*)0x7fff001fee08 = v5072;

    // 0x140b0dc62: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v4959;

    // 0x140b0dc6c: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v4718;

    // 0x140b0dc9d: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5267;

    // 0x140b0dcaf: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5288;

    // 0x140b0dcf4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5359;

    // 0x140b0dd63: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5478;

    // 0x140b0dde6: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5430;

    // 0x140b0de3c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5735;

    // 0x140b0de55: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t303;
    *(uint8_t*)0x7fff001fece6 = t304;
    *(uint8_t*)0x7fff001fece5 = t305;
    *(uint8_t*)0x7fff001fece4 = t306;
    *(uint8_t*)0x7fff001fece3 = t307;
    *(uint8_t*)0x7fff001fece2 = t308;
    *(uint8_t*)0x7fff001fece1 = t309;
    *(uint64_t*)0x7fff001fece0 = v5754;

    // 0x140b0de5c: add qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t310;
    *(uint8_t*)0x7fff001fedde = t311;
    *(uint8_t*)0x7fff001feddd = t312;
    *(uint8_t*)0x7fff001feddc = t313;
    *(uint8_t*)0x7fff001feddb = t314;
    *(uint8_t*)0x7fff001fedda = t315;
    *(uint8_t*)0x7fff001fedd9 = t316;
    *(uint64_t*)0x7fff001fedd8 = t317;

    // 0x140b0de6b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5796;

    // 0x140b0de73: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5811;

    // 0x140b0deb7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd93b20de185b80d6;

    // 0x140b0df52: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6102;

    // 0x140b0df8e: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x6c;

    // 0x140b0df94: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6166;

    // 0x140b0dfab: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6228;

    // 0x140b0dff4: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6315;

    // 0x140b0e036: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0e041: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6410;

    // 0x140b0e050: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6425;

    // 0x140b0e058: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6438;

    // 0x140b0e06f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6469;

    // 0x140b0e10d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t318;
    *(uint8_t*)0x7fff001fed2e = t319;
    *(uint8_t*)0x7fff001fed2d = t320;
    *(uint8_t*)0x7fff001fed2c = t321;
    *(uint8_t*)0x7fff001fed2b = t322;
    *(uint8_t*)0x7fff001fed2a = t323;
    *(uint8_t*)0x7fff001fed29 = t324;
    *(uint64_t*)0x7fff001fed28 = v6644;

    // 0x140b0e12e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t325;
    *(uint8_t*)0x7fff001fed26 = t326;
    *(uint8_t*)0x7fff001fed25 = t327;
    *(uint8_t*)0x7fff001fed24 = t328;
    *(uint8_t*)0x7fff001fed23 = t329;
    *(uint8_t*)0x7fff001fed22 = t330;
    *(uint8_t*)0x7fff001fed21 = t331;
    *(uint64_t*)0x7fff001fed20 = v6684;

    // 0x140b0e13b: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6211;

    // 0x140b0e15b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6742;

    // 0x140b0e1a8: mov qword ptr [r14 + r8], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6812;

    // 0x140b0e1c6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t332;
    *(uint8_t*)0x7fff001fed3e = t333;
    *(uint8_t*)0x7fff001fed3d = t334;
    *(uint8_t*)0x7fff001fed3c = t335;
    *(uint8_t*)0x7fff001fed3b = t336;
    *(uint8_t*)0x7fff001fed3a = t337;
    *(uint8_t*)0x7fff001fed39 = t338;
    *(uint64_t*)0x7fff001fed38 = v6856;

    // 0x140b0e1d6: movzx ecx, dl
    *(bytes<0>*)<sym> = t339;
    *(bytes<0>*)<sym> = t340;

    // 0x140b0e1d9: and esi, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x140b0e1de: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t342;
    *(uint8_t*)0x7fff001fedf6 = t343;
    *(uint8_t*)0x7fff001fedf5 = t344;
    *(uint8_t*)0x7fff001fedf4 = t345;
    *(uint8_t*)0x7fff001fedf3 = t346;
    *(uint8_t*)0x7fff001fedf2 = t347;
    *(uint8_t*)0x7fff001fedf1 = t348;
    *(uint64_t*)0x7fff001fedf0 = v6883;

    // 0x140b0e211: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t349;
    *(uint8_t*)0x7fff001fedae = t350;
    *(uint8_t*)0x7fff001fedad = t351;
    *(uint8_t*)0x7fff001fedac = t352;
    *(uint8_t*)0x7fff001fedab = t353;
    *(uint8_t*)0x7fff001fedaa = t354;
    *(uint8_t*)0x7fff001feda9 = t355;
    *(uint64_t*)0x7fff001feda8 = v6954;

    // 0x140b0e34e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x38c87d0e4e3eac0d;

    // 0x140b0e38e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xd7;
    *(uint8_t*)0x7fff001fedbe = 0x5;
    *(uint8_t*)0x7fff001fedbd = 0x62;
    *(uint8_t*)0x7fff001fedbc = 0xb4;
    *(uint8_t*)0x7fff001fedbb = 0x86;
    *(uint8_t*)0x7fff001fedba = 0xfc;
    *(uint8_t*)0x7fff001fedb9 = 0xab;
    *(uint64_t*)0x7fff001fedb8 = v7395;

    // 0x140b0e3bf: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xb9;
    *(uint8_t*)0x7fff001fedb6 = 0x25;
    *(uint8_t*)0x7fff001fedb5 = 0xfb;
    *(uint8_t*)0x7fff001fedb4 = 0x7b;
    *(uint8_t*)0x7fff001fedb3 = 0x38;
    *(uint8_t*)0x7fff001fedb2 = 0xa8;
    *(uint8_t*)0x7fff001fedb1 = 0xc6;
    *(uint64_t*)0x7fff001fedb0 = v7469;

    // 0x140b0e3e3: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t356;
    *(uint8_t*)0x7fff001fee06 = t357;
    *(uint8_t*)0x7fff001fee05 = t358;
    *(uint8_t*)0x7fff001fee04 = t359;
    *(uint8_t*)0x7fff001fee03 = t360;
    *(uint8_t*)0x7fff001fee02 = t361;
    *(uint8_t*)0x7fff001fee01 = t362;
    *(uint64_t*)0x7fff001fee00 = v7528;

    // 0x140b0e440: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v7602;

    // 0x140b0e46c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t370;
    *(uint8_t*)0x7fff001fedd6 = t371;
    *(uint8_t*)0x7fff001fedd5 = t372;
    *(uint8_t*)0x7fff001fedd4 = t373;
    *(uint8_t*)0x7fff001fedd3 = t374;
    *(uint8_t*)0x7fff001fedd2 = t375;
    *(uint8_t*)0x7fff001fedd1 = t376;
    *(uint64_t*)0x7fff001fedd0 = v7659;

    // 0x140b0e495: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t377;
    *(uint8_t*)0x7fff001feda6 = t378;
    *(uint8_t*)0x7fff001feda5 = t379;
    *(uint8_t*)0x7fff001feda4 = t380;
    *(uint8_t*)0x7fff001feda3 = t381;
    *(uint8_t*)0x7fff001feda2 = t382;
    *(uint8_t*)0x7fff001feda1 = t383;
    *(uint64_t*)0x7fff001feda0 = v7743;

    // 0x140b0e523: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t384;
    *(uint8_t*)0x7fff001fedee = t385;
    *(uint8_t*)0x7fff001feded = t386;
    *(uint8_t*)0x7fff001fedec = t387;
    *(uint8_t*)0x7fff001fedeb = t388;
    *(uint8_t*)0x7fff001fedea = t389;
    *(uint8_t*)0x7fff001fede9 = t390;
    *(uint64_t*)0x7fff001fede8 = v7910;

    // 0x140b0e538: mov eax, edx
    *(bytes<0>*)<sym> = t391;

    // 0x140b0e552: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7238;

    // 0x140b0e55b: movzx eax, al
    *(bytes<0>*)<sym> = t392;
    *(bytes<0>*)<sym> = t393;

    // 0x140b0e5e7: or ebx, esi
    *(bytes<0>*)<sym> = t394;

    // 0x140b0e5e9: cmp rdi, r9
    *(bytes<0>*)<sym> = t395;

    // 0x140b0e5ec: adc ecx, esi
    *(bytes<0>*)<sym> = t396;

    // 0x140b0e5f1: cmp rdi, rdx
    *(bytes<0>*)<sym> = v8098;

    // 0x140b0e5f4: sbb ecx, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x140b0e616: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8052;

    // 0x140b0e70d: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x1dd4;

    // 0x140b0e713: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0e721: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001fee47 = t398;
    *(uint8_t*)0x7fff001fee46 = t399;
    *(uint8_t*)0x7fff001fee45 = t400;
    *(uint8_t*)0x7fff001fee44 = t401;
    *(uint8_t*)0x7fff001fee43 = t402;
    *(uint8_t*)0x7fff001fee42 = t403;
    *(uint8_t*)0x7fff001fee41 = t404;
    *(uint64_t*)0x7fff001fee40 = v8554;

    // 0x140b0e72b: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
    *(uint64_t*)0x7fff001fee48 = v8567;

    // 0x140b0e733: mov qword ptr [r11 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t412;
    *(uint8_t*)0x7fff001fee76 = t413;
    *(uint8_t*)0x7fff001fee75 = t414;
    *(uint8_t*)0x7fff001fee74 = t415;
    *(uint8_t*)0x7fff001fee73 = t416;
    *(uint8_t*)0x7fff001fee72 = t417;
    *(uint8_t*)0x7fff001fee71 = t418;
    *(uint64_t*)0x7fff001fee70 = v8580;

    // 0x140b0e737: mov qword ptr [r11 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t419;
    *(uint8_t*)0x7fff001feeee = t420;
    *(uint8_t*)0x7fff001feeed = t421;
    *(uint8_t*)0x7fff001feeec = t422;
    *(uint8_t*)0x7fff001feeeb = t423;
    *(uint8_t*)0x7fff001feeea = t424;
    *(uint8_t*)0x7fff001feee9 = t425;
    *(uint64_t*)0x7fff001feee8 = v8054;

    // 0x140b0e73e: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t426;
    *(uint8_t*)0x7fff001fef2e = t427;
    *(uint8_t*)0x7fff001fef2d = t428;
    *(uint8_t*)0x7fff001fef2c = t429;
    *(uint8_t*)0x7fff001fef2b = t430;
    *(uint8_t*)0x7fff001fef2a = t431;
    *(uint8_t*)0x7fff001fef29 = t432;
    *(uint64_t*)0x7fff001fef28 = v8238;

    // 0x140b0e745: mov qword ptr [r11 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t433;
    *(uint8_t*)0x7fff001fef36 = t434;
    *(uint8_t*)0x7fff001fef35 = t435;
    *(uint8_t*)0x7fff001fef34 = t436;
    *(uint8_t*)0x7fff001fef33 = t437;
    *(uint8_t*)0x7fff001fef32 = t438;
    *(uint8_t*)0x7fff001fef31 = t439;
    *(uint64_t*)0x7fff001fef30 = v8369;

    // 0x140b0e78b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t440;
    *(uint8_t*)0x7fff001fede6 = t441;
    *(uint8_t*)0x7fff001fede5 = t442;
    *(uint8_t*)0x7fff001fede4 = t443;
    *(uint8_t*)0x7fff001fede3 = t444;
    *(uint8_t*)0x7fff001fede2 = t445;
    *(uint8_t*)0x7fff001fede1 = t446;
    *(uint64_t*)0x7fff001fede0 = v8688;

    // 0x140b0e792: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t447;
    *(uint8_t*)0x7fff001fedee = t448;
    *(uint8_t*)0x7fff001feded = t449;
    *(uint8_t*)0x7fff001fedec = t450;
    *(uint8_t*)0x7fff001fedeb = t451;
    *(uint8_t*)0x7fff001fedea = t452;
    *(uint8_t*)0x7fff001fede9 = t453;
    *(uint64_t*)0x7fff001fede8 = v8707;

    // 0x140b0e796: sub qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t454;
    *(uint8_t*)0x7fff001fedde = t455;
    *(uint8_t*)0x7fff001feddd = t456;
    *(uint8_t*)0x7fff001feddc = t457;
    *(uint8_t*)0x7fff001feddb = t458;
    *(uint8_t*)0x7fff001fedda = t459;
    *(uint8_t*)0x7fff001fedd9 = t460;
    *(uint64_t*)0x7fff001fedd8 = t137;

    // 0x140b0e89b: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t461;
    *(uint8_t*)0x7fff001fed96 = t462;
    *(uint8_t*)0x7fff001fed95 = t463;
    *(uint8_t*)0x7fff001fed94 = t464;
    *(uint8_t*)0x7fff001fed93 = t465;
    *(uint8_t*)0x7fff001fed92 = t466;
    *(uint8_t*)0x7fff001fed91 = t467;
    *(uint64_t*)0x7fff001fed90 = v8984;

    // 0x140b0e8bb: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t468;
    *(uint8_t*)0x7fff001fedd6 = t469;
    *(uint8_t*)0x7fff001fedd5 = t470;
    *(uint8_t*)0x7fff001fedd4 = t471;
    *(uint8_t*)0x7fff001fedd3 = t472;
    *(uint8_t*)0x7fff001fedd2 = t473;
    *(uint8_t*)0x7fff001fedd1 = t474;
    *(uint64_t*)0x7fff001fedd0 = v9021;

    // 0x140b0e8e2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9080;

    // 0x140b0e925: mov qword ptr [r14 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t475;
    *(uint8_t*)0x7fff001fef96 = t476;
    *(uint8_t*)0x7fff001fef95 = t477;
    *(uint8_t*)0x7fff001fef94 = t478;
    *(uint8_t*)0x7fff001fef93 = t479;
    *(uint8_t*)0x7fff001fef92 = t480;
    *(uint8_t*)0x7fff001fef91 = t481;
    *(uint64_t*)0x7fff001fef90 = v9166;

    // 0x140b0e933: mov qword ptr [r14 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t482;
    *(uint8_t*)0x7fff001fef9e = t483;
    *(uint8_t*)0x7fff001fef9d = t484;
    *(uint8_t*)0x7fff001fef9c = t485;
    *(uint8_t*)0x7fff001fef9b = t486;
    *(uint8_t*)0x7fff001fef9a = t487;
    *(uint8_t*)0x7fff001fef99 = t488;
    *(uint64_t*)0x7fff001fef98 = v9187;

    // 0x140b0e956: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t489;
    *(uint8_t*)0x7fff001fefb6 = t490;
    *(uint8_t*)0x7fff001fefb5 = t491;
    *(uint8_t*)0x7fff001fefb4 = t492;
    *(uint8_t*)0x7fff001fefb3 = t493;
    *(uint8_t*)0x7fff001fefb2 = t494;
    *(uint8_t*)0x7fff001fefb1 = t495;
    *(uint64_t*)0x7fff001fefb0 = v9228;

    // 0x140b0e974: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t496;
    *(uint8_t*)0x7fff001fefde = t497;
    *(uint8_t*)0x7fff001fefdd = t498;
    *(uint8_t*)0x7fff001fefdc = t499;
    *(uint8_t*)0x7fff001fefdb = t500;
    *(uint8_t*)0x7fff001fefda = t501;
    *(uint8_t*)0x7fff001fefd9 = t502;
    *(uint64_t*)0x7fff001fefd8 = v9273;

    // 0x140b0e98b: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9302;

    // 0x140b0e9cc: mov qword ptr [r14 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t503;
    *(uint8_t*)0x7fff001fefee = t504;
    *(uint8_t*)0x7fff001fefed = t505;
    *(uint8_t*)0x7fff001fefec = t506;
    *(uint8_t*)0x7fff001fefeb = t507;
    *(uint8_t*)0x7fff001fefea = t508;
    *(uint8_t*)0x7fff001fefe9 = t509;
    *(uint64_t*)0x7fff001fefe8 = v9359;

    // 0x14045df87: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x14045df8c;

    // 0x14045df94: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x14045df98;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t510;
    *(uint8_t*)0x7fff001feff6 = t511;
    *(uint8_t*)0x7fff001feff5 = t512;
    *(uint8_t*)0x7fff001feff4 = t513;
    *(uint8_t*)0x7fff001feff3 = t514;
    *(uint8_t*)0x7fff001feff2 = t515;
    *(uint8_t*)0x7fff001feff1 = t516;
    *(uint64_t*)0x7fff001feff0 = v9464;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t517;
    *(uint8_t*)0x7fff001fefee = t518;
    *(uint8_t*)0x7fff001fefed = t519;
    *(uint8_t*)0x7fff001fefec = t520;
    *(uint8_t*)0x7fff001fefeb = t521;
    *(uint8_t*)0x7fff001fefea = t522;
    *(uint8_t*)0x7fff001fefe9 = t523;
    *(uint64_t*)0x7fff001fefe8 = v9472;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t524;
    *(uint8_t*)0x7fff001fefe6 = t525;
    *(uint8_t*)0x7fff001fefe5 = t526;
    *(uint8_t*)0x7fff001fefe4 = t527;
    *(uint8_t*)0x7fff001fefe3 = t528;
    *(uint8_t*)0x7fff001fefe2 = t529;
    *(uint8_t*)0x7fff001fefe1 = t530;
    *(uint64_t*)0x7fff001fefe0 = v9504;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t531;
    *(uint8_t*)0x7fff001fefde = t532;
    *(uint8_t*)0x7fff001fefdd = t533;
    *(uint8_t*)0x7fff001fefdc = t534;
    *(uint8_t*)0x7fff001fefdb = t535;
    *(uint8_t*)0x7fff001fefda = t536;
    *(uint8_t*)0x7fff001fefd9 = t537;
    *(uint64_t*)0x7fff001fefd8 = v9502;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x4e79c6cb56e78bb0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x4e79c6cb56e78bb2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x4e79c6cb56e78bb4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x4e79c6cb56e78bb6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x4e79c6cb56e78bb8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x4e79c6cb56e78bba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x4e79c6cb56e78bbc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x4e79c6cb56e78bbe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x4e79c6cb56e78bc0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x4e79c6cb56e78bc2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x4e79c6cb56e78bc4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x4e79c6cb56e78bc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x4e79c6cb56e78bc8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x4e79c6cb56e78bca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x4e79c6cb56e78bcc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x4e79c6cb56e78bce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x4e79c6cb56e78bd0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x4e79c6cb56e78bd2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x4e79c6cb56e78bd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x4e79c6cb56e78bd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x4e79c6cb56e78bd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x4e79c6cb56e78bda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x4e79c6cb56e78bdc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x4e79c6cb56e78bde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x4e79c6cb56e78be0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x4e79c6cb56e78be2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x4e79c6cb56e78be4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x4e79c6cb56e78be6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x4e79c6cb56e78be8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x4e79c6cb56e78bea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x4e79c6cb56e78bec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x4e79c6cb56e78bee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x4e79c6cb56e78bf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x4e79c6cb56e78bf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x4e79c6cb56e78bf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x4e79c6cb56e78bf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x4e79c6cb56e78bf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x4e79c6cb56e78bfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x4e79c6cb56e78bfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x4e79c6cb56e78bfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x4e79c6cb56e78c00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x4e79c6cb56e78c02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x4e79c6cb56e78c04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;
```
