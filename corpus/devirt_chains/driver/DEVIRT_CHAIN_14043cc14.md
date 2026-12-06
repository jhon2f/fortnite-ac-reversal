# Devirtualized pseudocode — chain driver_14043cc14

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043cc14` |
| seed | `0xcb3a43a29d4e6f7b` |
| insns_emulated | `4000` |
| expected_insns | `1374` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d25652` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1291 |
| raw mem_writes | 6424 |
| stmts after lifting | 2671 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 770 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d25654
```

## CSE common sub-expressions

```
    t1 = concat(v3866, v3867, v3868, v3869, v3870, v3871, v3872, v4019)
    t2 = (v3328 - v4133)
    t3 = (v4203 - v4150)
    t4 = (v4327 ^ v4325)
    t5 = (v4329 * v4325)
    t6 = (v4340 >> 0x3c)
    t7 = (v4349 >> 0x20)
    t8 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
    t9 = (v4358 ^ v4336)
   t10 = (v4374 ^ v4372)
   t11 = (v4376 * v4372)
   t12 = (v4387 >> 0x3c)
   t13 = (v4396 >> 0x20)
   t14 = (v4398 >> (zext<64>(extract<7:0>(v4389)) & 0x3f))
   t15 = (v4365 * v4325)
   t16 = (v4405 ^ v4383)
   t17 = (v4416 * v4372)
   t18 = (v4412 ^ v4423)
   t19 = concat(0x0, ((v4451 == 1) ? 0x1 : 0x0))
   t20 = (v4457 ^ v4455)
   t21 = (v4470 * v4455)
   t22 = (v4481 >> 0x3c)
   t23 = (v4490 >> 0x20)
   t24 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t25 = (v4499 ^ v4477)
   t26 = (v4506 * v4455)
   t27 = (v4513 ^ v4434)
   t28 = concat(0x0, ((v4543 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4549)
   t30 = (v4282 ^ v4566)
   t31 = (v4568 * v4566)
   t32 = (v4579 >> 0x3c)
   t33 = (v4588 >> 0x20)
   t34 = (v4590 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
   t35 = (v4597 ^ v4575)
   t36 = (v4604 * v4566)
   t37 = (v4611 ^ v4434)
   t38 = concat(0x0, ((v4637 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4688)
   t40 = (v4317 * v4689)
   t41 = (v4678 + v4707)
   t42 = -(v5065)
   t43 = (v5075 + v5065)
   t44 = (v5148 * v5204)
   t45 = (v5196 + v5206)
   t46 = zext<?>(v5303)
   t47 = zext<?>(v5306)
   t48 = zext<?>(v5314)
   t49 = zext<?>(v5317)
   t50 = (v5325 >> 0x1d)
   t51 = zext<?>(v5334)
   t52 = zext<?>(v5337)
   t53 = zext<?>(v5353)
   t54 = zext<?>(v5362)
   t55 = (v5354 << 0x1d)
   t56 = (v5318 | v5370)
   t57 = (v5384 >> 0x3a)
   t58 = concat(extract<63:8>(v5386), (extract<7:0>(v5386) + zext<?>(v5395)))
   t59 = (v5377 & v5424)
   t60 = zext<?>(v5434)
   t61 = (v5435 << 0x3a)
   t62 = (v5426 | v5437)
   t63 = (v4796 - v5444)
   t64 = (v5462 + v5609)
   t65 = (v5472 + v5609)
   t66 = (v5444 + v5633)
   t67 = (v5625 - v5633)
   t68 = (v5653 + v5645)
   t69 = (v5501 * v5204)
   t70 = (v5655 + v5665)
   t71 = (v5688 - v5637)
   t72 = (v5690 + v5679)
   t73 = (v5728 + v5720)
   t74 = (v5748 * v5663)
   t75 = (v5762 + v5756)
   t76 = (v6613 ^ v6609)
   t77 = (v6615 * v6609)
   t78 = (v6626 >> 0x3c)
   t79 = (v6635 >> 0x20)
   t80 = (v6637 >> (zext<64>(extract<7:0>(v6628)) & 0x3f))
   t81 = (v6644 ^ v6622)
   t82 = (v6660 ^ v6658)
   t83 = (v6662 * v6658)
   t84 = (v6673 >> 0x3c)
   t85 = (v6682 >> 0x20)
   t86 = (v6684 >> (zext<64>(extract<7:0>(v6675)) & 0x3f))
   t87 = (v6651 * v6609)
   t88 = (v6691 ^ v6669)
   t89 = (v6702 * v6658)
   t90 = (v6709 ^ v6698)
   t91 = (v6722 ^ v6720)
   t92 = (v6724 * v6720)
   t93 = (v6735 >> 0x3c)
   t94 = (v6744 >> 0x20)
   t95 = (v6746 >> (zext<64>(extract<7:0>(v6737)) & 0x3f))
   t96 = (v6760 ^ v6713)
   t97 = (v6753 ^ v6731)
   t98 = (v6769 * v6720)
   t99 = (v6776 ^ v6698)
  t100 = (v6787 ^ v6780)
  t101 = (v6789 | v6762)
  t102 = (v6805 ^ v6803)
  t103 = (v6807 * v6803)
  t104 = (v6818 >> 0x3c)
  t105 = (v6827 >> 0x20)
  t106 = (v6829 >> (zext<64>(extract<7:0>(v6820)) & 0x3f))
  t107 = (v6836 ^ v6814)
  t108 = (v6843 * v6803)
  t109 = (v6850 ^ v6698)
  t110 = (v6861 ^ v6854)
  t111 = (v6863 | v6796)
  t112 = concat(0x0, ((v6900 == 1) ? 0x1 : 0x0))
  t113 = (v6908 ^ v6906)
  t114 = (v6910 * v6906)
  t115 = (v6921 >> 0x3c)
  t116 = (v6930 >> 0x20)
  t117 = (v6932 >> (zext<64>(extract<7:0>(v6923)) & 0x3f))
  t118 = zext<?>(v6946)
  t119 = (v6939 ^ v6917)
  t120 = (v6965 * v6906)
  t121 = (v6972 ^ v6698)
  t122 = (v6976 - v6983)
  t123 = (v6999 + v6991)
  t124 = (v7001 * v6947)
  t125 = (v7009 + v6983)
  t126 = (v7023 ^ v7021)
  t127 = (v7025 * v7021)
  t128 = (v7036 >> 0x3c)
  t129 = (v7045 >> 0x20)
  t130 = (v7047 >> (zext<64>(extract<7:0>(v7038)) & 0x3f))
  t131 = (v7054 ^ v7032)
  t132 = (v7070 ^ v7068)
  t133 = (v7072 * v7068)
  t134 = (v7083 >> 0x3c)
  t135 = (v7092 >> 0x20)
  t136 = (v7094 >> (zext<64>(extract<7:0>(v7085)) & 0x3f))
  t137 = (v7061 * v7021)
  t138 = (v7101 ^ v7079)
  t139 = (v7112 * v7068)
  t140 = (v7108 ^ v7119)
  t141 = (v7132 ^ v7130)
  t142 = (v7134 * v7130)
  t143 = (v7145 >> 0x3c)
  t144 = (v7154 >> 0x20)
  t145 = (v7156 >> (zext<64>(extract<7:0>(v7147)) & 0x3f))
  t146 = (v7170 ^ v7123)
  t147 = (v7163 ^ v7141)
  t148 = (v7179 * v7130)
  t149 = (v7186 ^ v7119)
  t150 = (v7197 ^ v7190)
  t151 = (v7199 | v7172)
  t152 = (v7215 ^ v7213)
  t153 = (v7217 * v7213)
  t154 = (v7228 >> 0x3c)
  t155 = (v7237 >> 0x20)
  t156 = (v7239 >> (zext<64>(extract<7:0>(v7230)) & 0x3f))
  t157 = (v7246 ^ v7224)
  t158 = (v7253 * v7213)
  t159 = (v7260 ^ v7119)
  t160 = (v7271 ^ v7264)
  t161 = (v7289 - v7013)
  t162 = (v7273 | v7206)
  t163 = concat(0x0, ((v7321 == 0) ? 0x1 : 0x0))
  t164 = (v7345 ^ v7343)
  t165 = (v7347 * v7343)
  t166 = (v7358 >> 0x3c)
  t167 = (v7367 >> 0x20)
  t168 = (v7369 >> (zext<64>(extract<7:0>(v7360)) & 0x3f))
  t169 = (v7376 ^ v7354)
  t170 = (v7403 * v7343)
  t171 = (v7410 ^ v4434)
  t172 = (v7432 - v7013)
  t173 = (v7454 ^ v7450)
  t174 = (v7456 * v7450)
  t175 = (v7467 >> 0x3c)
  t176 = (v7476 >> 0x20)
  t177 = (v7478 >> (zext<64>(extract<7:0>(v7469)) & 0x3f))
  t178 = (v7492 + v7442)
  t179 = (v7485 ^ v7463)
  t180 = (v7502 * v7450)
  t181 = (v7515 ^ v7513)
  t182 = (v7517 * v7513)
  t183 = (v7528 >> 0x3c)
  t184 = (v7537 >> 0x20)
  t185 = (v7539 >> (zext<64>(extract<7:0>(v7530)) & 0x3f))
  t186 = (v7546 ^ v7524)
  t187 = (v7553 * v7513)
  t188 = (v7509 ^ v7560)
  t189 = (v7571 ^ v7564)
  t190 = (v7582 ^ v7580)
  t191 = (v7584 * v7580)
  t192 = (v7595 >> 0x3c)
  t193 = (v7604 >> 0x20)
  t194 = (v7606 >> (zext<64>(extract<7:0>(v7597)) & 0x3f))
  t195 = (v7613 ^ v7591)
  t196 = (v7620 * v7580)
  t197 = (v7627 ^ v7560)
  t198 = (v7638 ^ v7631)
  t199 = (v7672 - v7664)
  t200 = (v7640 | v7573)
  t201 = concat(extract<63:8>(v7573), ((v7704 == 1) ? 0x1 : 0x0))
  t202 = (v7710 ^ v7708)
  t203 = (v7712 * v7708)
  t204 = (v7723 >> 0x3c)
  t205 = (v7732 >> 0x20)
  t206 = (v7734 >> (zext<64>(extract<7:0>(v7725)) & 0x3f))
  t207 = concat(extract<63:8>(v7573), 0x0)
  t208 = (v7741 ^ v7719)
  t209 = (v7755 * v7708)
  t210 = (v7762 ^ v7560)
  t211 = concat(0x0, ((v7788 == 1) ? 0x1 : 0x0))
  t212 = (v7452 ^ v7794)
  t213 = (v7796 * v7794)
  t214 = (v7807 >> 0x3c)
  t215 = (v7816 >> 0x20)
  t216 = (v7818 >> (zext<64>(extract<7:0>(v7809)) & 0x3f))
  t217 = (v7825 ^ v7803)
  t218 = (v7841 * v7794)
  t219 = (v7848 ^ v7560)
  t220 = (v7870 - v7013)
  t221 = (v7904 + v7896)
  t222 = (v7664 + v3237)
  t223 = (v7930 + v7922)
  t224 = -(v7969)
  t225 = (v7979 + v7969)
  t226 = (v7991 - v7983)
  t227 = (v8001 * v8003)
  t228 = (v8026 >> 0x22)
  t229 = (v7983 + v8005)
  t230 = (v8028 - v8063)
  t231 = -(v8063)
  t232 = (v7993 - v8087)
  t233 = (v8087 + v7983)
  t234 = (v8198 * v8202)
  t235 = -(v8204)
  t236 = (v8212 + v8234)
  t237 = (v8202 - v8226)
  t238 = (v8390 - v8388)
  t239 = (v8440 | v8442)
  t240 = (v8438 + v8442)
  t241 = (v8451 - v8444)
  t242 = (v8436 + v8388)
  t243 = (v8484 * v8486)
  t244 = (v8494 & v8492)
  t245 = (v8455 & v8492)
  t246 = (v8510 >> 0x2a)
  t247 = (v8453 >> 0x2a)
  t248 = zext<?>(v8528)
  t249 = zext<?>(v8531)
  t250 = zext<?>(v8547)
  t251 = (v8457 & v8492)
  t252 = zext<?>(v8571)
  t253 = (v8572 << 0x2a)
  t254 = -(v8488)
  t255 = (v8556 + v8587)
  t256 = (v8606 + v8580)
  t257 = (v8626 - v8488)
  t258 = zext<?>(v8659)
  t259 = zext<?>(v8667)
  t260 = zext<?>(v8699)
  t261 = zext<?>(v8702)
  t262 = zext<?>(v8710)
  t263 = (v8725 >> 0x19)
  t264 = zext<?>(v8734)
  t265 = zext<?>(v8737)
  t266 = zext<?>(v8754)
  t267 = zext<?>(v8757)
  t268 = concat(0x0, (((~(v8791) & ~(v8795)) == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v8799)
  t270 = zext<?>(v8819)
  t271 = zext<?>(v8835)
  t272 = zext<?>(v8844)
  t273 = (v8836 << 0x19)
  t274 = (v8512 >> 0x32)
  t275 = zext<?>(v8895)
  t276 = concat(0x0, (((~(v8991) & ~(v8995)) == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v9051)
  t278 = zext<?>(v9054)
  t279 = zext<?>(v9063)
  t280 = concat(0x0, ((v9084 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v9088)
  t282 = zext<?>(v9096)
  t283 = zext<?>(v9104)
  t284 = zext<?>(v9113)
  t285 = zext<?>(v9130)
  t286 = (v9139 & v8859)
  t287 = (v9152 + v9141)
  t288 = (v9131 << 0x32)
  t289 = (v9175 + v9168)
  t290 = (v9270 - v9268)
  t291 = (v9282 + v9268)
  t292 = (v9350 * v9352)
  t293 = (v9368 * v9352)
  t294 = -(v9286)
  t295 = (v9382 * v9397)
  t296 = (v9409 - v9405)
  t297 = (v9397 - v9405)
  t298 = (v9405 + v9286)
  t299 = -(v9490)
  t300 = (v9342 - v9510)
  t301 = -(v9354)
  t302 = (v9358 - v9376)
  t303 = (v9564 + v9556)
  t304 = (v9586 + v9578)
  t305 = (v9679 - v9677)
  t306 = (v9689 + v9681)
  t307 = (v9677 + v3237)
  t308 = (v9709 + v9707)
  t309 = (v9756 + v9748)
  t310 = (v9778 + v9770)
  t311 = (v9800 + v9376)
  t312 = (v9848 + v9840)
  t313 = (v9850 + v7946)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2050)
  t322 = extract<55:48>(v2050)
  t323 = extract<47:40>(v2050)
  t324 = extract<39:32>(v2050)
  t325 = extract<31:24>(v2050)
  t326 = extract<23:16>(v2050)
  t327 = extract<15:8>(v2050)
  t328 = extract<63:56>(v2054)
  t329 = extract<55:48>(v2054)
  t330 = extract<47:40>(v2054)
  t331 = extract<39:32>(v2054)
  t332 = extract<31:24>(v2054)
  t333 = extract<23:16>(v2054)
  t334 = extract<15:8>(v2054)
  t335 = extract<63:56>(v2058)
  t336 = extract<55:48>(v2058)
  t337 = extract<47:40>(v2058)
  t338 = extract<39:32>(v2058)
  t339 = extract<31:24>(v2058)
  t340 = extract<23:16>(v2058)
  t341 = extract<15:8>(v2058)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2051)
  t350 = extract<55:48>(v2051)
  t351 = extract<47:40>(v2051)
  t352 = extract<39:32>(v2051)
  t353 = extract<31:24>(v2051)
  t354 = extract<23:16>(v2051)
  t355 = extract<15:8>(v2051)
  t356 = extract<63:56>(v2053)
  t357 = extract<55:48>(v2053)
  t358 = extract<47:40>(v2053)
  t359 = extract<39:32>(v2053)
  t360 = extract<31:24>(v2053)
  t361 = extract<23:16>(v2053)
  t362 = extract<15:8>(v2053)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2403)
  t378 = extract<55:48>(v2403)
  t379 = extract<47:40>(v2403)
  t380 = extract<39:32>(v2403)
  t381 = extract<31:24>(v2403)
  t382 = extract<23:16>(v2403)
  t383 = extract<15:8>(v2403)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2049)
  t392 = extract<55:48>(v2049)
  t393 = extract<47:40>(v2049)
  t394 = extract<39:32>(v2049)
  t395 = extract<31:24>(v2049)
  t396 = extract<23:16>(v2049)
  t397 = extract<15:8>(v2049)
  t398 = extract<63:56>(v3197)
  t399 = extract<55:48>(v3197)
  t400 = extract<47:40>(v3197)
  t401 = extract<39:32>(v3197)
  t402 = extract<31:24>(v3197)
  t403 = extract<23:16>(v3197)
  t404 = extract<15:8>(v3197)
  t405 = extract<63:56>(v3218)
  t406 = extract<55:48>(v3218)
  t407 = extract<47:40>(v3218)
  t408 = extract<39:32>(v3218)
  t409 = extract<31:24>(v3218)
  t410 = extract<23:16>(v3218)
  t411 = extract<15:8>(v3218)
  t412 = extract<63:56>(v3250)
  t413 = extract<55:48>(v3250)
  t414 = extract<47:40>(v3250)
  t415 = extract<39:32>(v3250)
  t416 = extract<31:24>(v3250)
  t417 = extract<23:16>(v3250)
  t418 = extract<15:8>(v3250)
  t419 = extract<63:56>(v3263)
  t420 = extract<55:48>(v3263)
  t421 = extract<47:40>(v3263)
  t422 = extract<39:32>(v3263)
  t423 = extract<31:24>(v3263)
  t424 = extract<23:16>(v3263)
  t425 = extract<15:8>(v3263)
  t426 = extract<63:56>(v3276)
  t427 = extract<55:48>(v3276)
  t428 = extract<47:40>(v3276)
  t429 = extract<39:32>(v3276)
  t430 = extract<31:24>(v3276)
  t431 = extract<23:16>(v3276)
  t432 = extract<15:8>(v3276)
  t433 = extract<63:56>(v3330)
  t434 = extract<55:48>(v3330)
  t435 = extract<47:40>(v3330)
  t436 = extract<39:32>(v3330)
  t437 = extract<31:24>(v3330)
  t438 = extract<23:16>(v3330)
  t439 = extract<15:8>(v3330)
  t440 = extract<63:56>(v3343)
  t441 = extract<55:48>(v3343)
  t442 = extract<47:40>(v3343)
  t443 = extract<39:32>(v3343)
  t444 = extract<31:24>(v3343)
  t445 = extract<23:16>(v3343)
  t446 = extract<15:8>(v3343)
  t447 = extract<63:56>(v3356)
  t448 = extract<55:48>(v3356)
  t449 = extract<47:40>(v3356)
  t450 = extract<39:32>(v3356)
  t451 = extract<31:24>(v3356)
  t452 = extract<23:16>(v3356)
  t453 = extract<15:8>(v3356)
  t454 = extract<63:56>(v3863)
  t455 = extract<55:48>(v3863)
  t456 = extract<47:40>(v3863)
  t457 = extract<39:32>(v3863)
  t458 = extract<31:24>(v3863)
  t459 = extract<23:16>(v3863)
  t460 = extract<15:8>(v3863)
  t461 = (v4427 - v4436)
  t462 = extract<63:56>(v4434)
  t463 = extract<55:48>(v4434)
  t464 = extract<47:40>(v4434)
  t465 = extract<39:32>(v4434)
  t466 = extract<31:24>(v4434)
  t467 = extract<23:16>(v4434)
  t468 = extract<15:8>(v4434)
  t469 = (v4517 - v4535)
  t470 = (extract<31:0>(v4547) & extract<31:0>(v4453))
  t471 = extract<31:24>(v4549)
  t472 = extract<23:16>(v4549)
  t473 = extract<15:8>(v4549)
  t474 = (v4615 - v4622)
  t475 = extract<31:0>(v4639)
  t476 = (v4549 & extract<31:0>(v4639))
  t477 = extract<63:56>(v4689)
  t478 = extract<55:48>(v4689)
  t479 = extract<47:40>(v4689)
  t480 = extract<39:32>(v4689)
  t481 = extract<31:24>(v4688)
  t482 = extract<23:16>(v4688)
  t483 = extract<15:8>(v4688)
  t484 = extract<63:56>(v5079)
  t485 = extract<55:48>(v5079)
  t486 = extract<47:40>(v5079)
  t487 = extract<39:32>(v5079)
  t488 = extract<31:24>(v5079)
  t489 = extract<23:16>(v5079)
  t490 = extract<15:8>(v5079)
  t491 = extract<31:0>(v5301)
  t492 = (v5303 & 0x1fffffff)
  t493 = extract<31:0>((0x20 + v5301))
  t494 = (v5314 & 0x1fffffff)
  t495 = extract<31:0>(v5327)
  t496 = (v5334 & 0x1fffffff)
  t497 = (v5317 - v5306)
  t498 = (extract<31:0>(v5327) + zext<?>(v5347))
  t499 = (0x1fffffff & v5353)
  t500 = (v5362 - v5337)
  t501 = (extract<7:0>(v5386) + zext<?>(v5395))
  t502 = zext<?>(v5433)
  t503 = (extract<31:0>(v6904) & 0x1)
  t504 = extract<63:56>(v6947)
  t505 = extract<55:48>(v6947)
  t506 = extract<47:40>(v6947)
  t507 = extract<39:32>(v6947)
  t508 = extract<31:24>(v6946)
  t509 = extract<23:16>(v6946)
  t510 = extract<15:8>(v6946)
  t511 = extract<63:56>(v7414)
  t512 = extract<55:48>(v7414)
  t513 = extract<47:40>(v7414)
  t514 = extract<39:32>(v7414)
  t515 = extract<31:24>(v7414)
  t516 = extract<23:16>(v7414)
  t517 = extract<15:8>(v7414)
  t518 = (v7766 - v7773)
  t519 = extract<63:56>(v7852)
  t520 = extract<55:48>(v7852)
  t521 = extract<47:40>(v7852)
  t522 = extract<39:32>(v7852)
  t523 = extract<31:24>(v7852)
  t524 = extract<23:16>(v7852)
  t525 = extract<15:8>(v7852)
  t526 = extract<63:56>(v7946)
  t527 = extract<55:48>(v7946)
  t528 = extract<47:40>(v7946)
  t529 = extract<39:32>(v7946)
  t530 = extract<31:24>(v7946)
  t531 = extract<23:16>(v7946)
  t532 = extract<15:8>(v7946)
  t533 = extract<63:56>(v8179)
  t534 = extract<55:48>(v8179)
  t535 = extract<47:40>(v8179)
  t536 = extract<39:32>(v8179)
  t537 = extract<31:24>(v8179)
  t538 = extract<23:16>(v8179)
  t539 = extract<15:8>(v8179)
  t540 = extract<63:56>(v8465)
  t541 = extract<55:48>(v8465)
  t542 = extract<47:40>(v8465)
  t543 = extract<39:32>(v8465)
  t544 = extract<31:24>(v8465)
  t545 = extract<23:16>(v8465)
  t546 = extract<15:8>(v8465)
  t547 = extract<31:0>(v8521)
  t548 = (v8528 | extract<31:0>(v8514))
  t549 = (v8503 - v8496)
  t550 = ((extract<31:0>(v8521) + extract<31:0>(v8514)) + zext<?>(v8541))
  t551 = (v8503 - v8556)
  t552 = (v8547 - (v8531 + zext<?>(v8565)))
  t553 = extract<63:56>(v8587)
  t554 = extract<55:48>(v8587)
  t555 = extract<47:40>(v8587)
  t556 = extract<39:32>(v8587)
  t557 = extract<31:24>(v8587)
  t558 = extract<23:16>(v8587)
  t559 = extract<15:8>(v8587)
  t560 = extract<63:56>(v8636)
  t561 = extract<55:48>(v8636)
  t562 = extract<47:40>(v8636)
  t563 = extract<39:32>(v8636)
  t564 = extract<31:24>(v8636)
  t565 = extract<23:16>(v8636)
  t566 = extract<15:8>(v8636)
  t567 = extract<31:0>(v8512)
  t568 = (v8699 & 0x1ffffff)
  t569 = (v8667 & 0x1ffffff)
  t570 = extract<31:0>(v8727)
  t571 = (v8734 & 0x1ffffff)
  t572 = -(v8710)
  t573 = extract<31:0>(v8797)
  t574 = (v8754 & 0x1ffffff)
  t575 = -(v8799)
  t576 = (0x1ffffff & v8835)
  t577 = extract<63:56>(v8875)
  t578 = extract<55:48>(v8875)
  t579 = extract<47:40>(v8875)
  t580 = extract<39:32>(v8875)
  t581 = extract<31:24>(v8875)
  t582 = extract<23:16>(v8875)
  t583 = extract<15:8>(v8875)
  t584 = extract<31:0>(v8875)
  t585 = (v8844 - v8819)
  t586 = extract<63:56>(v8999)
  t587 = extract<55:48>(v8999)
  t588 = extract<47:40>(v8999)
  t589 = extract<39:32>(v8999)
  t590 = extract<31:24>(v8999)
  t591 = extract<23:16>(v8999)
  t592 = extract<15:8>(v8999)
  t593 = extract<63:56>(v9012)
  t594 = extract<55:48>(v9012)
  t595 = extract<47:40>(v9012)
  t596 = extract<39:32>(v9012)
  t597 = extract<31:24>(v9012)
  t598 = extract<23:16>(v9012)
  t599 = extract<15:8>(v9012)
  t600 = extract<63:56>(v8360)
  t601 = extract<55:48>(v8360)
  t602 = extract<47:40>(v8360)
  t603 = extract<39:32>(v8360)
  t604 = extract<31:24>(v8360)
  t605 = extract<23:16>(v8360)
  t606 = extract<15:8>(v8360)
  t607 = extract<63:56>(v9036)
  t608 = extract<55:48>(v9036)
  t609 = extract<47:40>(v9036)
  t610 = extract<39:32>(v9036)
  t611 = extract<31:24>(v9036)
  t612 = extract<23:16>(v9036)
  t613 = extract<15:8>(v9036)
  t614 = (v8757 + v9051)
  t615 = -(v9054)
  t616 = (v9063 & 0x1ffffff)
  t617 = (extract<31:0>(v9086) & v9051)
  t618 = (v9088 | extract<31:0>(v9049))
  t619 = (v9096 + v8895)
  t620 = (v9113 - v9104)
  t621 = extract<63:56>(v9249)
  t622 = extract<55:48>(v9249)
  t623 = extract<47:40>(v9249)
  t624 = extract<39:32>(v9249)
  t625 = extract<31:24>(v9249)
  t626 = extract<23:16>(v9249)
  t627 = extract<15:8>(v9249)
  t628 = extract<63:56>(v9467)
  t629 = extract<55:48>(v9467)
  t630 = extract<47:40>(v9467)
  t631 = extract<39:32>(v9467)
  t632 = extract<31:24>(v9467)
  t633 = extract<23:16>(v9467)
  t634 = extract<15:8>(v9467)
  t635 = extract<63:56>(v9658)
  t636 = extract<55:48>(v9658)
  t637 = extract<47:40>(v9658)
  t638 = extract<39:32>(v9658)
  t639 = extract<31:24>(v9658)
  t640 = extract<23:16>(v9658)
  t641 = extract<15:8>(v9658)
  t642 = extract<63:56>(v9723)
  t643 = extract<55:48>(v9723)
  t644 = extract<47:40>(v9723)
  t645 = extract<39:32>(v9723)
  t646 = extract<31:24>(v9723)
  t647 = extract<23:16>(v9723)
  t648 = extract<15:8>(v9723)
  t649 = extract<7:0>(v9926)
  t650 = (0x2 * extract<7:0>(v9926))
  t651 = (0x3 * extract<7:0>(v9926))
  t652 = (0x4 * extract<7:0>(v9926))
  t653 = (0x5 * extract<7:0>(v9926))
  t654 = (0x6 * extract<7:0>(v9926))
  t655 = (0x7 * extract<7:0>(v9926))
  t656 = (0x8 * extract<7:0>(v9926))
  t657 = (0x9 * extract<7:0>(v9926))
  t658 = (0xa * extract<7:0>(v9926))
  t659 = (0xb * extract<7:0>(v9926))
  t660 = (0xc * extract<7:0>(v9926))
  t661 = (0xd * extract<7:0>(v9926))
  t662 = (0xe * extract<7:0>(v9926))
  t663 = (0xf * extract<7:0>(v9926))
  t664 = (0x10 * extract<7:0>(v9926))
  t665 = (0x11 * extract<7:0>(v9926))
  t666 = (0x12 * extract<7:0>(v9926))
  t667 = (0x13 * extract<7:0>(v9926))
  t668 = (0x14 * extract<7:0>(v9926))
  t669 = (0x15 * extract<7:0>(v9926))
  t670 = (0x16 * extract<7:0>(v9926))
  t671 = (0x17 * extract<7:0>(v9926))
  t672 = (0x18 * extract<7:0>(v9926))
  t673 = (0x19 * extract<7:0>(v9926))
  t674 = (0x1a * extract<7:0>(v9926))
  t675 = (0x1b * extract<7:0>(v9926))
  t676 = (0x1c * extract<7:0>(v9926))
  t677 = (0x1d * extract<7:0>(v9926))
  t678 = (0x1e * extract<7:0>(v9926))
  t679 = (0x1f * extract<7:0>(v9926))
  t680 = (0x20 * extract<7:0>(v9926))
  t681 = (0x21 * extract<7:0>(v9926))
  t682 = (0x22 * extract<7:0>(v9926))
  t683 = (0x23 * extract<7:0>(v9926))
  t684 = (0x24 * extract<7:0>(v9926))
  t685 = (0x25 * extract<7:0>(v9926))
  t686 = (0x26 * extract<7:0>(v9926))
  t687 = (0x27 * extract<7:0>(v9926))
  t688 = (0x28 * extract<7:0>(v9926))
  t689 = (0x29 * extract<7:0>(v9926))
  t690 = (0x2a * extract<7:0>(v9926))
  t691 = (0x2b * extract<7:0>(v9926))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142970730: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404e579d: mov rbp, rsp
    rbp = v2770;

    // 0x1404e57ac: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1404e57c2: mov rsi, r12
    rsi = v2673;

    // 0x1404e57cc: mov r13, rax
    r13 = v2792;

    // 0x1404e57cf: mov r8, rax
    r8 = v2792;

    // 0x1404e57f0: mov rdx, rcx
    rdx = v2880;

    // 0x1404e57fa: mov rdx, r8
    rdx = v2827;

    // 0x1404e5823: mov rdx, r9
    rdx = v2891;

    // 0x1404e5829: mov r9, rcx
    r9 = v2951;

    // 0x1404e582c: or rdx, rax
    rdx = v2955;

    // 0x1404e582f: mov rbx, rdx
    rbx = v2964;

    // 0x1404e5844: mov r8, rcx
    r8 = v2990;

    // 0x1404e5885: imul rdx, rcx
    rdx = v3044;

    // 0x1404e58aa: mov rax, rcx
    rax = v3108;

    // 0x1404e58ad: mov r10, rcx
    r10 = v3108;

    // 0x1404e58be: mov rcx, rax
    rcx = v3114;

    // 0x1404e58c1: imul rcx, r8
    rcx = v3144;

    // 0x1404e58c9: mov rdi, rcx
    rdi = v3146;

    // 0x1404e58e7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1404e58ec: add rax, rcx
    rax = v3195;

    // 0x1404e58f6: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1404e58fe: add rax, rcx
    rax = v3216;

    // 0x1404e5908: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1404e5913: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1404e591f: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1404e592b: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1404e5937: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1404e5943: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1404e594f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1404e595e: mov r12, qword ptr [r12 + 0x120]
    r12 = v2057;

    // 0x1404e5966: mov rax, qword ptr [rsi + 0x150]
    rax = v2403;

    // 0x1404e5971: mov rax, qword ptr [rsi + 0x158]
    rax = v2059;

    // 0x1404e597c: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x1404e599c: mov rdx, rsi
    rdx = v3369;

    // 0x1404e599f: mov rdi, rsi
    rdi = v3369;

    // 0x1404e59ba: or rax, rdx
    rax = v3382;

    // 0x1404e59c0: mov rdx, rdi
    rdx = v3391;

    // 0x1404e59d6: mov r15, r9
    r15 = v2962;

    // 0x1404e59d9: or rax, rcx
    rax = v3493;

    // 0x1404e59dc: mov rcx, r10
    rcx = v3112;

    // 0x1404e59df: mov r14, r10
    r14 = v3112;

    // 0x1404e59e5: imul rcx, r8
    rcx = v3513;

    // 0x1404e59ff: mov rdi, r9
    rdi = v3525;

    // 0x1404e5a1a: mov r8, rcx
    r8 = v3584;

    // 0x1404e5a24: mov r8, r9
    r8 = v3525;

    // 0x1404e5a78: mov r15, r14
    r15 = v3511;

    // 0x1404e5a7b: mov rax, r14
    rax = v3511;

    // 0x1404e5a81: mov r14, qword ptr [rbp - 0x20]
    r14 = v2992;

    // 0x1404e5a85: imul rax, r14
    rax = v3715;

    // 0x1404e5ad5: mov rcx, r15
    rcx = v3711;

    // 0x1404e5adb: imul rcx, r14
    rcx = v3851;

    // 0x1404e5adf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3276;

    // 0x1404e5b2f: mov rcx, r15
    rcx = v3711;

    // 0x1404e5b35: imul rcx, r14
    rcx = v3987;

    // 0x1404e5b39: mov r8, qword ptr [rbp - 0x30]
    r8 = v2794;

    // 0x1404e5b49: mov rcx, r15
    rcx = v3711;

    // 0x1404e5b4c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2792;

    // 0x1404e5b53: imul rcx, r14
    rcx = v4026;

    // 0x1404e5b74: mov rcx, qword ptr [rcx + rsi]
    rcx = t1;

    // 0x1404e5b7f: mov rcx, qword ptr [rbp - 8]
    rcx = v2900;

    // 0x1404e5b90: or rax, rcx
    rax = v4126;

    // 0x1404e5b93: mov rcx, r15
    rcx = v3711;

    // 0x1404e5b99: imul r14, rcx
    r14 = v4142;

    // 0x1404e5bc7: sub r12, rax
    r12 = t2;

    // 0x1404e5bcd: sub r12, r14
    r12 = t3;

    // 0x1404e5bd4: mov r15, rdi
    r15 = v4201;

    // 0x1404e5bd7: add rax, r12
    rax = v4211;

    // 0x1404e5bf0: sub rcx, r12
    rcx = v4260;

    // 0x1404e5bf7: mov r12, rdi
    r12 = v4258;

    // 0x1404e5bfa: mov rdx, qword ptr [rcx + rax]
    rdx = t1;

    // 0x1404e5c12: mov r14, qword ptr [rbp - 0x70]
    r14 = v3302;

    // 0x1404e5c19: mov rcx, r13
    rcx = v4297;

    // 0x1404e5c36: mov r9, rdx
    r9 = v4282;

    // 0x1404e5c39: xor r9, r10
    r9 = t4;

    // 0x1404e5c3c: imul r9, r10
    r9 = t5;

    // 0x1404e5c40: mov rcx, r9
    rcx = v4336;

    // 0x1404e5c43: shr rcx, 0x3c
    rcx = t6;

    // 0x1404e5c47: mov rdi, r9
    rdi = v4336;

    // 0x1404e5c4a: shr rdi, 0x20
    rdi = t7;

    // 0x1404e5c4e: shr rdi, cl
    rdi = t8;

    // 0x1404e5c51: xor rdi, r9
    rdi = t9;

    // 0x1404e5c5e: mov rax, rdx
    rax = v4282;

    // 0x1404e5c61: xor rax, r9
    rax = t10;

    // 0x1404e5c64: imul rax, r9
    rax = t11;

    // 0x1404e5c68: mov rcx, rax
    rcx = v4383;

    // 0x1404e5c6b: shr rcx, 0x3c
    rcx = t12;

    // 0x1404e5c6f: mov rbx, rax
    rbx = v4383;

    // 0x1404e5c72: shr rbx, 0x20
    rbx = t13;

    // 0x1404e5c76: shr rbx, cl
    rbx = t14;

    // 0x1404e5c79: imul rdi, r10
    rdi = t15;

    // 0x1404e5c7d: xor rbx, rax
    rbx = t16;

    // 0x1404e5c80: imul rbx, r9
    rbx = t17;

    // 0x1404e5c84: xor rdi, rbx
    rdi = t18;

    // 0x1404e5c87: mov rax, rbx
    rax = v4423;

    // 0x1404e5c99: sete bl
    rbx = t19;

    // 0x1404e5ca6: mov r9, rdx
    r9 = v4282;

    // 0x1404e5cad: xor r9, rdi
    r9 = t20;

    // 0x1404e5cb0: imul r9, rdi
    r9 = t21;

    // 0x1404e5cb4: mov rcx, r9
    rcx = v4477;

    // 0x1404e5cb7: shr rcx, 0x3c
    rcx = t22;

    // 0x1404e5cbb: mov r10, r9
    r10 = v4477;

    // 0x1404e5cbe: shr r10, 0x20
    r10 = t23;

    // 0x1404e5cc2: shr r10, cl
    r10 = t24;

    // 0x1404e5cc5: xor r10, r9
    r10 = t25;

    // 0x1404e5cc8: imul r10, rdi
    r10 = t26;

    // 0x1404e5ccc: xor r10, rax
    r10 = t27;

    // 0x1404e5ce5: sete cl
    rcx = t28;

    // 0x1404e5ce8: and ecx, ebx
    rcx = t29;

    // 0x1404e5cea: mov ebx, ecx
    rbx = t29;

    // 0x1404e5cf9: xor rdx, rdi
    rdx = t30;

    // 0x1404e5cfc: imul rdx, rdi
    rdx = t31;

    // 0x1404e5d00: mov rcx, rdx
    rcx = v4575;

    // 0x1404e5d03: shr rcx, 0x3c
    rcx = t32;

    // 0x1404e5d07: mov r10, rdx
    r10 = v4575;

    // 0x1404e5d0a: shr r10, 0x20
    r10 = t33;

    // 0x1404e5d0e: shr r10, cl
    r10 = t34;

    // 0x1404e5d11: xor r10, rdx
    r10 = t35;

    // 0x1404e5d14: imul r10, rdi
    r10 = t36;

    // 0x1404e5d18: xor r10, rax
    r10 = t37;

    // 0x1404e5d2a: sete al
    rax = t38;

    // 0x1404e5d33: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2971;

    // 0x1404e5d3d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3146;

    // 0x1404e5d54: mov esi, ebx
    rsi = t29;

    // 0x1404e5d56: and esi, eax
    rsi = t39;

    // 0x1404e5d5f: imul r8, rsi
    r8 = t40;

    // 0x1404e5d63: add rdi, r8
    rdi = t41;

    // 0x1404e5d6a: mov rax, rcx
    rax = v4666;

    // 0x1404e5d6d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3114;

    // 0x1404e5d74: mov rax, r15
    rax = v4231;

    // 0x1404e5d7b: add rsi, rdi
    rsi = v4719;

    // 0x1404e5d7e: sub rcx, rdi
    rcx = v4725;

    // 0x1404e5d81: mov rbx, r12
    rbx = v4280;

    // 0x1404e5d8c: mov r9, qword ptr [rcx + rsi]
    r9 = t1;

    // 0x1404e5d9e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2794;

    // 0x1404e5da5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3289;

    // 0x1404e5db3: mov rdi, r15
    rdi = v4800;

    // 0x1404e5dc6: mov r12, qword ptr [rbp - 0x20]
    r12 = v2992;

    // 0x1404e5dca: imul r8, r12
    r8 = v4820;

    // 0x1404e5def: mov rdi, r15
    rdi = v4800;

    // 0x1404e5e02: imul r8, r12
    r8 = v4884;

    // 0x1404e5e34: mov r10, rdx
    r10 = v4787;

    // 0x1404e5e47: imul r8, r12
    r8 = v4963;

    // 0x1404e5e4b: mov rdi, r15
    rdi = v4800;

    // 0x1404e5e6b: mov rdx, rax
    rdx = v4733;

    // 0x1404e5e75: add rsi, r9
    rsi = v5011;

    // 0x1404e5e8d: mov rax, qword ptr [rbp - 0x68]
    rax = v3330;

    // 0x1404e5e91: sub rdi, rax
    rdi = t42;

    // 0x1404e5e94: imul rdi, r12
    rdi = v5067;

    // 0x1404e5e98: add rdi, rax
    rdi = t43;

    // 0x1404e5ed3: mov r15, r10
    r15 = v4951;

    // 0x1404e5ee6: imul rdi, r12
    rdi = v5119;

    // 0x1404e5eea: mov rax, r14
    rax = v4295;

    // 0x1404e5f06: mov r14, qword ptr [rbp - 0x88]
    r14 = v4689;

    // 0x1404e5f0d: imul r9, r14
    r9 = t44;

    // 0x1404e5f11: add r10, r9
    r10 = t45;

    // 0x1404e5f2b: sub r8, r10
    r8 = v5239;

    // 0x1404e5f41: add rsi, r10
    rsi = v5273;

    // 0x1404e5f48: add rsi, rax
    rsi = v5281;

    // 0x1404e5f4b: mov r13, qword ptr [rbp - 0x28]
    r13 = v4282;

    // 0x1404e5f4f: mov edi, r13d
    rdi = t46;

    // 0x1404e5f52: and edi, r11d
    rdi = t47;

    // 0x1404e5f55: lea eax, [r13 + 0x20]
    rax = t48;

    // 0x1404e5f59: and eax, r11d
    rax = t49;

    // 0x1404e5f5c: mov r8, r13
    r8 = v5301;

    // 0x1404e5f5f: shr r8, 0x1d
    r8 = t50;

    // 0x1404e5f63: mov ebx, r8d
    rbx = t51;

    // 0x1404e5f66: and ebx, r11d
    rbx = t52;

    // 0x1404e5f6b: adc r8d, 0
    r8 = t53;

    // 0x1404e5f6f: and r11d, r8d
    r11 = t54;

    // 0x1404e5f72: shl r8, 0x1d
    r8 = t55;

    // 0x1404e5f76: or rax, r8
    rax = t56;

    // 0x1404e5f79: mov rdi, r13
    rdi = v5301;

    // 0x1404e5f7c: shr rdi, 0x3a
    rdi = t57;

    // 0x1404e5f83: adc dil, 0
    rdi = t58;

    // 0x1404e5fa3: and rax, rdx
    rax = t59;

    // 0x1404e5fa6: movzx esi, dil
    rsi = t60;

    // 0x1404e5faa: shl rsi, 0x3a
    rsi = t61;

    // 0x1404e5fae: or rax, rsi
    rax = t62;

    // 0x1404e5fe2: mov r9, rdx
    r9 = v5481;

    // 0x1404e601f: imul r11, r12
    r11 = v5537;

    // 0x1404e6023: mov rbx, r11
    rbx = v5545;

    // 0x1404e604f: sub rcx, rax
    rcx = t63;

    // 0x1404e6052: add rsi, rcx
    rsi = t64;

    // 0x1404e6055: add rdi, rcx
    rdi = t65;

    // 0x1404e6058: imul rsi, r12
    rsi = v5617;

    // 0x1404e605c: add rax, rsi
    rax = t66;

    // 0x1404e605f: sub rdi, rsi
    rdi = t67;

    // 0x1404e606c: add rsi, rdi
    rsi = t68;

    // 0x1404e606f: mov rcx, r14
    rcx = v5204;

    // 0x1404e6072: imul r8, r14
    r8 = t69;

    // 0x1404e6076: add rsi, r8
    rsi = t70;

    // 0x1404e6086: mov r14, qword ptr [rbp - 0x70]
    r14 = v3302;

    // 0x1404e608a: mov r8, r14
    r8 = v5686;

    // 0x1404e608d: sub r8, rax
    r8 = t71;

    // 0x1404e6090: add r8, rdi
    r8 = t72;

    // 0x1404e6093: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4733;

    // 0x1404e609e: add rax, rsi
    rax = v5637;

    // 0x1404e60a1: sub r8, rsi
    r8 = v5698;

    // 0x1404e60ae: add rsi, r8
    rsi = t73;

    // 0x1404e60b1: mov rdi, qword ptr [rbp - 8]
    rdi = v4280;

    // 0x1404e60ca: imul rax, rcx
    rax = t74;

    // 0x1404e60db: add rcx, rax
    rcx = t75;

    // 0x1404e60e2: sub r10, rcx
    r10 = v5593;

    // 0x1404e60f2: add rbx, rcx
    rbx = v5601;

    // 0x1404e60f9: mov r10, rdi
    r10 = v5738;

    // 0x1404e60fc: add rbx, rax
    rbx = v5800;

    // 0x1404e6106: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3315;

    // 0x1404e610d: mov rdi, r9
    rdi = v5833;

    // 0x1404e611e: mov rax, rdi
    rax = v5837;

    // 0x1404e6124: mov rcx, rax
    rcx = v5848;

    // 0x1404e6136: mov rdx, r9
    rdx = v5833;

    // 0x1404e6152: add rax, rcx
    rax = v5853;

    // 0x1404e6161: add rcx, rax
    rcx = v5926;

    // 0x1404e6171: add rsi, rsi
    rsi = v5938;

    // 0x1404e6174: mov rdi, rcx
    rdi = v5928;

    // 0x1404e6177: sub rcx, rsi
    rcx = v5928;

    // 0x1404e617d: mov r9, rax
    r9 = v5910;

    // 0x1404e6191: mov rsi, rax
    rsi = v5910;

    // 0x1404e61c8: mov rax, r9
    rax = v6072;

    // 0x1404e61cb: sub rax, r8
    rax = v6090;

    // 0x1404e61ce: imul rax, r12
    rax = v6092;

    // 0x1404e61df: mov rdx, r14
    rdx = v5686;

    // 0x1404e61e2: sub rdx, r8
    rdx = v6113;

    // 0x1404e620f: add rax, r8
    rax = v6100;

    // 0x1404e6216: add rax, rsi
    rax = v6185;

    // 0x1404e6219: sub rcx, rsi
    rcx = v6177;

    // 0x1404e622d: add rdx, rax
    rdx = v6197;

    // 0x1404e6241: mov r10, qword ptr [rbp - 0x38]
    r10 = v3369;

    // 0x1404e6245: mov rdi, r10
    rdi = v6248;

    // 0x1404e6248: xor rdi, rax
    rdi = v6246;

    // 0x1404e624f: mov rcx, rdi
    rcx = v6259;

    // 0x1404e6256: mov rsi, rdi
    rsi = v6259;

    // 0x1404e626a: mov r9, r10
    r9 = v6248;

    // 0x1404e626d: xor r9, r8
    r9 = v6288;

    // 0x1404e6274: mov rcx, r9
    rcx = v6299;

    // 0x1404e627b: mov rdx, r9
    rdx = v6299;

    // 0x1404e62ad: mov rdi, r10
    rdi = v6248;

    // 0x1404e62b0: xor rdi, rsi
    rdi = v6367;

    // 0x1404e62b7: mov rcx, rdi
    rcx = v6378;

    // 0x1404e62be: mov r8, rdi
    r8 = v6378;

    // 0x1404e62e9: mov r8, r10
    r8 = v6248;

    // 0x1404e62ec: xor r8, rsi
    r8 = v6434;

    // 0x1404e62f3: mov rcx, r8
    rcx = v6445;

    // 0x1404e62fa: mov r9, r8
    r9 = v6445;

    // 0x1404e632e: mov r9, r10
    r9 = v6248;

    // 0x1404e6331: xor r9, rdi
    r9 = v6517;

    // 0x1404e6338: mov rcx, r9
    rcx = v6528;

    // 0x1404e633f: mov r8, r9
    r8 = v6528;

    // 0x1404e636a: mov r10, rcx
    r10 = v6589;

    // 0x1404e637e: mov r14, qword ptr [rbp - 0x48]
    r14 = v3276;

    // 0x1404e6382: mov rdi, r14
    rdi = v6611;

    // 0x1404e6385: xor rdi, rsi
    rdi = t76;

    // 0x1404e6388: imul rdi, rsi
    rdi = t77;

    // 0x1404e638c: mov rcx, rdi
    rcx = v6622;

    // 0x1404e638f: shr rcx, 0x3c
    rcx = t78;

    // 0x1404e6393: mov rdx, rdi
    rdx = v6622;

    // 0x1404e6396: shr rdx, 0x20
    rdx = t79;

    // 0x1404e639a: shr rdx, cl
    rdx = t80;

    // 0x1404e639d: xor rdx, rdi
    rdx = t81;

    // 0x1404e63aa: mov r9, r14
    r9 = v6611;

    // 0x1404e63ad: xor r9, r8
    r9 = t82;

    // 0x1404e63b0: imul r9, r8
    r9 = t83;

    // 0x1404e63b4: mov rcx, r9
    rcx = v6669;

    // 0x1404e63b7: shr rcx, 0x3c
    rcx = t84;

    // 0x1404e63bb: mov rdi, r9
    rdi = v6669;

    // 0x1404e63be: shr rdi, 0x20
    rdi = t85;

    // 0x1404e63c2: shr rdi, cl
    rdi = t86;

    // 0x1404e63c5: imul rdx, rsi
    rdx = t87;

    // 0x1404e63c9: xor rdi, r9
    rdi = t88;

    // 0x1404e63cc: imul rdi, r8
    rdi = t89;

    // 0x1404e63d0: xor rdi, rdx
    rdi = t90;

    // 0x1404e63dd: mov r8, r14
    r8 = v6611;

    // 0x1404e63e0: xor r8, rsi
    r8 = t91;

    // 0x1404e63e3: imul r8, rsi
    r8 = t92;

    // 0x1404e63e7: mov rcx, r8
    rcx = v6731;

    // 0x1404e63ea: shr rcx, 0x3c
    rcx = t93;

    // 0x1404e63ee: mov r9, r8
    r9 = v6731;

    // 0x1404e63f1: shr r9, 0x20
    r9 = t94;

    // 0x1404e63f5: shr r9, cl
    r9 = t95;

    // 0x1404e6402: xor rcx, rdi
    rcx = t96;

    // 0x1404e6405: xor r9, r8
    r9 = t97;

    // 0x1404e6408: imul r9, rsi
    r9 = t98;

    // 0x1404e640c: xor r9, rdx
    r9 = t99;

    // 0x1404e6419: xor rdi, r9
    rdi = t100;

    // 0x1404e641c: or rdi, rcx
    rdi = t101;

    // 0x1404e6429: mov r8, r14
    r8 = v6611;

    // 0x1404e642c: xor r8, rsi
    r8 = t102;

    // 0x1404e642f: imul r8, rsi
    r8 = t103;

    // 0x1404e6433: mov rcx, r8
    rcx = v6814;

    // 0x1404e6436: shr rcx, 0x3c
    rcx = t104;

    // 0x1404e643a: mov r9, r8
    r9 = v6814;

    // 0x1404e643d: shr r9, 0x20
    r9 = t105;

    // 0x1404e6441: shr r9, cl
    r9 = t106;

    // 0x1404e6444: xor r9, r8
    r9 = t107;

    // 0x1404e6447: imul r9, rsi
    r9 = t108;

    // 0x1404e644b: xor r9, rdx
    r9 = t109;

    // 0x1404e6458: xor rcx, r9
    rcx = t110;

    // 0x1404e6469: sub rsi, rax
    rsi = v6874;

    // 0x1404e646c: imul rsi, qword ptr [rbp - 0xb8]
    rsi = v6876;

    // 0x1404e6477: or rcx, rdi
    rcx = t111;

    // 0x1404e647a: sete r8b
    r8 = t112;

    // 0x1404e647e: mov r10, r8
    r10 = v6902;

    // 0x1404e648b: mov r8, r14
    r8 = v6611;

    // 0x1404e648e: xor r8, rdi
    r8 = t113;

    // 0x1404e6491: imul r8, rdi
    r8 = t114;

    // 0x1404e6495: mov rcx, r8
    rcx = v6917;

    // 0x1404e6498: shr rcx, 0x3c
    rcx = t115;

    // 0x1404e649c: mov r9, r8
    r9 = v6917;

    // 0x1404e649f: shr r9, 0x20
    r9 = t116;

    // 0x1404e64a3: shr r9, cl
    r9 = t117;

    // 0x1404e64a6: and r10d, r12d
    r10 = t118;

    // 0x1404e64ad: xor r9, r8
    r9 = t119;

    // 0x1404e64b0: imul r9, rdi
    r9 = t120;

    // 0x1404e64b4: xor r9, rdx
    r9 = t121;

    // 0x1404e64b7: add rsi, rax
    rsi = v6884;

    // 0x1404e64ba: sub r9, rsi
    r9 = t122;

    // 0x1404e64c7: add r13, r9
    r13 = t123;

    // 0x1404e64ca: imul r13, r10
    r13 = t124;

    // 0x1404e64ce: add r13, rsi
    r13 = t125;

    // 0x1404e64db: mov rax, r14
    rax = v6611;

    // 0x1404e64de: xor rax, rsi
    rax = t126;

    // 0x1404e64e1: imul rax, rsi
    rax = t127;

    // 0x1404e64e5: mov rcx, rax
    rcx = v7032;

    // 0x1404e64e8: shr rcx, 0x3c
    rcx = t128;

    // 0x1404e64ec: mov rdx, rax
    rdx = v7032;

    // 0x1404e64ef: shr rdx, 0x20
    rdx = t129;

    // 0x1404e64f3: shr rdx, cl
    rdx = t130;

    // 0x1404e64f6: xor rdx, rax
    rdx = t131;

    // 0x1404e6503: mov r8, r14
    r8 = v6611;

    // 0x1404e6506: xor r8, rdi
    r8 = t132;

    // 0x1404e6509: imul r8, rdi
    r8 = t133;

    // 0x1404e650d: mov rcx, r8
    rcx = v7079;

    // 0x1404e6510: shr rcx, 0x3c
    rcx = t134;

    // 0x1404e6514: mov rax, r8
    rax = v7079;

    // 0x1404e6517: shr rax, 0x20
    rax = t135;

    // 0x1404e651b: shr rax, cl
    rax = t136;

    // 0x1404e651e: imul rdx, rsi
    rdx = t137;

    // 0x1404e6522: xor rax, r8
    rax = t138;

    // 0x1404e6525: imul rax, rdi
    rax = t139;

    // 0x1404e6529: xor rdx, rax
    rdx = t140;

    // 0x1404e6536: mov rdi, r14
    rdi = v6611;

    // 0x1404e6539: xor rdi, rsi
    rdi = t141;

    // 0x1404e653c: imul rdi, rsi
    rdi = t142;

    // 0x1404e6540: mov rcx, rdi
    rcx = v7141;

    // 0x1404e6543: shr rcx, 0x3c
    rcx = t143;

    // 0x1404e6547: mov r8, rdi
    r8 = v7141;

    // 0x1404e654a: shr r8, 0x20
    r8 = t144;

    // 0x1404e654e: shr r8, cl
    r8 = t145;

    // 0x1404e655b: xor rcx, rdx
    rcx = t146;

    // 0x1404e655e: xor r8, rdi
    r8 = t147;

    // 0x1404e6561: imul r8, rsi
    r8 = t148;

    // 0x1404e6565: xor r8, rax
    r8 = t149;

    // 0x1404e6572: xor rdx, r8
    rdx = t150;

    // 0x1404e6575: or rdx, rcx
    rdx = t151;

    // 0x1404e6582: mov rdi, r14
    rdi = v6611;

    // 0x1404e6585: xor rdi, rsi
    rdi = t152;

    // 0x1404e6588: imul rdi, rsi
    rdi = t153;

    // 0x1404e658c: mov rcx, rdi
    rcx = v7224;

    // 0x1404e658f: shr rcx, 0x3c
    rcx = t154;

    // 0x1404e6593: mov r8, rdi
    r8 = v7224;

    // 0x1404e6596: shr r8, 0x20
    r8 = t155;

    // 0x1404e659a: shr r8, cl
    r8 = t156;

    // 0x1404e659d: xor r8, rdi
    r8 = t157;

    // 0x1404e65a0: imul r8, rsi
    r8 = t158;

    // 0x1404e65a4: xor r8, rax
    r8 = t159;

    // 0x1404e65b1: xor rax, r8
    rax = t160;

    // 0x1404e65c4: sub r9, r13
    r9 = t161;

    // 0x1404e65d2: or rax, rdx
    rax = t162;

    // 0x1404e65da: setne al
    rax = t163;

    // 0x1404e65e3: mov rdi, rax
    rdi = v7334;

    // 0x1404e65f0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4282;

    // 0x1404e65f4: xor rdx, rax
    rdx = t164;

    // 0x1404e65f7: imul rdx, rax
    rdx = t165;

    // 0x1404e65fb: mov rcx, rdx
    rcx = v7354;

    // 0x1404e65fe: shr rcx, 0x3c
    rcx = t166;

    // 0x1404e6602: mov rsi, rdx
    rsi = v7354;

    // 0x1404e6605: shr rsi, 0x20
    rsi = t167;

    // 0x1404e6609: shr rsi, cl
    rsi = t168;

    // 0x1404e660f: mov r11, rdi
    r11 = v7383;

    // 0x1404e6616: xor rsi, rdx
    rsi = t169;

    // 0x1404e6619: imul rsi, rax
    rsi = t170;

    // 0x1404e661d: xor rsi, qword ptr [rbp - 0x80]
    rsi = t171;

    // 0x1404e6625: mov rdx, rsi
    rdx = v7414;

    // 0x1404e6628: sub rdx, r13
    rdx = t172;

    // 0x1404e662b: sub rdx, r9
    rdx = v7434;

    // 0x1404e6638: mov r14, qword ptr [rbp - 0x60]
    r14 = v3343;

    // 0x1404e663c: mov r8, r14
    r8 = v7452;

    // 0x1404e663f: xor r8, rdi
    r8 = t173;

    // 0x1404e6642: imul r8, rdi
    r8 = t174;

    // 0x1404e6646: mov rcx, r8
    rcx = v7463;

    // 0x1404e6649: shr rcx, 0x3c
    rcx = t175;

    // 0x1404e664d: mov rsi, r8
    rsi = v7463;

    // 0x1404e6650: shr rsi, 0x20
    rsi = t176;

    // 0x1404e6654: shr rsi, cl
    rsi = t177;

    // 0x1404e6661: add rax, rdx
    rax = t178;

    // 0x1404e6664: xor rsi, r8
    rsi = t179;

    // 0x1404e6667: imul rsi, rdi
    rsi = t180;

    // 0x1404e6675: mov rdi, r14
    rdi = v7452;

    // 0x1404e6678: xor rdi, rdx
    rdi = t181;

    // 0x1404e667b: imul rdi, rdx
    rdi = t182;

    // 0x1404e667f: mov rcx, rdi
    rcx = v7524;

    // 0x1404e6682: shr rcx, 0x3c
    rcx = t183;

    // 0x1404e6686: mov r8, rdi
    r8 = v7524;

    // 0x1404e6689: shr r8, 0x20
    r8 = t184;

    // 0x1404e668d: shr r8, cl
    r8 = t185;

    // 0x1404e6690: xor r8, rdi
    r8 = t186;

    // 0x1404e6693: imul r8, rdx
    r8 = t187;

    // 0x1404e6697: xor rsi, r8
    rsi = t188;

    // 0x1404e66a4: xor rdx, rsi
    rdx = t189;

    // 0x1404e66b1: mov rdi, r14
    rdi = v7452;

    // 0x1404e66b4: xor rdi, rsi
    rdi = t190;

    // 0x1404e66b7: imul rdi, rsi
    rdi = t191;

    // 0x1404e66bb: mov rcx, rdi
    rcx = v7591;

    // 0x1404e66be: shr rcx, 0x3c
    rcx = t192;

    // 0x1404e66c2: mov r10, rdi
    r10 = v7591;

    // 0x1404e66c5: shr r10, 0x20
    r10 = t193;

    // 0x1404e66c9: shr r10, cl
    r10 = t194;

    // 0x1404e66cc: xor r10, rdi
    r10 = t195;

    // 0x1404e66cf: imul r10, rsi
    r10 = t196;

    // 0x1404e66d3: xor r10, r8
    r10 = t197;

    // 0x1404e66e0: xor rcx, r10
    rcx = t198;

    // 0x1404e66ea: mov rsi, qword ptr [rbp - 8]
    rsi = v4280;

    // 0x1404e66f5: add r12, r13
    r12 = v7013;

    // 0x1404e6702: sub r11, r12
    r11 = t199;

    // 0x1404e6710: or rcx, rdx
    rcx = t200;

    // 0x1404e6713: sete dl
    rdx = t201;

    // 0x1404e6720: mov rdi, r14
    rdi = v7452;

    // 0x1404e6723: xor rdi, rbx
    rdi = t202;

    // 0x1404e6726: imul rdi, rbx
    rdi = t203;

    // 0x1404e672a: mov rcx, rdi
    rcx = v7719;

    // 0x1404e672d: shr rcx, 0x3c
    rcx = t204;

    // 0x1404e6731: mov r10, rdi
    r10 = v7719;

    // 0x1404e6734: shr r10, 0x20
    r10 = t205;

    // 0x1404e6738: shr r10, cl
    r10 = t206;

    // 0x1404e673b: and dl, sil
    rdx = t207;

    // 0x1404e673e: xor r10, rdi
    r10 = t208;

    // 0x1404e6741: imul r10, rbx
    r10 = t209;

    // 0x1404e6745: xor r10, r8
    r10 = t210;

    // 0x1404e6757: sete sil
    rsi = t211;

    // 0x1404e675b: mov rbx, rsi
    rbx = v7790;

    // 0x1404e6768: xor r14, rsi
    r14 = t212;

    // 0x1404e676b: imul r14, rsi
    r14 = t213;

    // 0x1404e676f: mov rcx, r14
    rcx = v7803;

    // 0x1404e6772: shr rcx, 0x3c
    rcx = t214;

    // 0x1404e6776: mov r10, r14
    r10 = v7803;

    // 0x1404e6779: shr r10, 0x20
    r10 = t215;

    // 0x1404e677d: shr r10, cl
    r10 = t216;

    // 0x1404e6785: xor r10, r14
    r10 = t217;

    // 0x1404e6788: imul r10, rsi
    r10 = t218;

    // 0x1404e678c: xor r10, r8
    r10 = t219;

    // 0x1404e6793: mov rcx, r10
    rcx = v7852;

    // 0x1404e6796: sub rcx, r13
    rcx = t220;

    // 0x1404e6799: sub rcx, r9
    rcx = v7872;

    // 0x1404e679c: sub rcx, rax
    rcx = v7880;

    // 0x1404e679f: sub rcx, r11
    rcx = v7888;

    // 0x1404e67ac: add rax, rcx
    rax = t221;

    // 0x1404e67af: add r12, qword ptr [rbp - 0xe8]
    r12 = t222;

    // 0x1404e67b6: add r12, r11
    r12 = v7914;

    // 0x1404e67c3: add rcx, r12
    rcx = t223;

    // 0x1404e67ca: mov r12, rbx
    r12 = v7834;

    // 0x1404e67cd: add rcx, rax
    rcx = v7932;

    // 0x1404e67d4: mov r10, qword ptr [rbp - 0x68]
    r10 = v5744;

    // 0x1404e67d8: mov rdx, r10
    rdx = v7965;

    // 0x1404e67db: mov rax, qword ptr [rbp - 0x108]
    rax = v4094;

    // 0x1404e67e2: sub rdx, rax
    rdx = t224;

    // 0x1404e67e5: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v7971;

    // 0x1404e67ed: add rdx, rax
    rdx = t225;

    // 0x1404e67f0: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3250;

    // 0x1404e67f7: sub r8, rdx
    r8 = t226;

    // 0x1404e67fa: mov r14, r8
    r14 = v7993;

    // 0x1404e67fd: mov r11, qword ptr [rbp - 0x58]
    r11 = v6947;

    // 0x1404e6801: imul r14, r11
    r14 = t227;

    // 0x1404e680e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4772;

    // 0x1404e6812: shr rdi, cl
    rdi = t228;

    // 0x1404e6820: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5411;

    // 0x1404e682a: lea rcx, [rdx + r14]
    rcx = t229;

    // 0x1404e682e: sub rdi, rcx
    rdi = t230;

    // 0x1404e6831: sub rsi, rcx
    rsi = t231;

    // 0x1404e6834: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7299;

    // 0x1404e683c: add r14, rdi
    r14 = v8005;

    // 0x1404e683f: sub rsi, rdi
    rsi = v8073;

    // 0x1404e6842: sub r8, r14
    r8 = t232;

    // 0x1404e6845: add r14, rdx
    r14 = t233;

    // 0x1404e6848: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7383;

    // 0x1404e684c: mov rcx, rdi
    rcx = v8119;

    // 0x1404e684f: mov rdx, r8
    rdx = v8103;

    // 0x1404e6856: sub rsi, rcx
    rsi = v8095;

    // 0x1404e6859: sub rdx, rcx
    rdx = v8123;

    // 0x1404e685c: add r14, rcx
    r14 = v8111;

    // 0x1404e685f: mov rax, qword ptr [rbp - 0x20]
    rax = v7682;

    // 0x1404e6867: sub rdx, rsi
    rdx = v8137;

    // 0x1404e686a: add r14, rsi
    r14 = v8145;

    // 0x1404e6871: add r14, rdx
    r14 = v8167;

    // 0x1404e687b: mov r15, r11
    r15 = v8003;

    // 0x1404e687e: mov r13, r11
    r13 = v8003;

    // 0x1404e6881: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3197;

    // 0x1404e6888: imul r15, rsi
    r15 = t234;

    // 0x1404e688c: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3176;

    // 0x1404e6893: mov rcx, r14
    rcx = v8208;

    // 0x1404e6896: sub rcx, r15
    rcx = t235;

    // 0x1404e6899: lea rdx, [rcx + r10]
    rdx = v8212;

    // 0x1404e68a1: add r15, rdx
    r15 = v8204;

    // 0x1404e68a4: mov r10, qword ptr [rbp - 0x48]
    r10 = v3276;

    // 0x1404e68a8: add rcx, r10
    rcx = t236;

    // 0x1404e68ab: sub rcx, rdx
    rcx = v8236;

    // 0x1404e68c3: sub rsi, r15
    rsi = t237;

    // 0x1404e68c6: mov r11, rdi
    r11 = v8119;

    // 0x1404e68c9: mov rdx, rdi
    rdx = v8119;

    // 0x1404e68d0: sub rcx, rdx
    rcx = v8244;

    // 0x1404e68d3: sub rsi, rdx
    rsi = v8273;

    // 0x1404e68d6: add r15, r8
    r15 = v8226;

    // 0x1404e68d9: add r15, rdx
    r15 = v8305;

    // 0x1404e68dc: mov r8, rax
    r8 = v8153;

    // 0x1404e68e3: mov rdx, rsi
    rdx = v8297;

    // 0x1404e68e6: sub rdx, rcx
    rdx = v8327;

    // 0x1404e68e9: add r15, rcx
    r15 = v8313;

    // 0x1404e68f4: add r15, rdx
    r15 = v8337;

    // 0x1404e6901: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4171;

    // 0x1404e6905: or rcx, rax
    rcx = v8379;

    // 0x1404e6908: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4282;

    // 0x1404e690c: mov rax, r10
    rax = v8234;

    // 0x1404e690f: sub rax, rdx
    rax = t238;

    // 0x1404e6912: or r12, r8
    r12 = v8321;

    // 0x1404e6919: or rcx, r12
    rcx = v8381;

    // 0x1404e691c: or rcx, rdi
    rcx = v8418;

    // 0x1404e691f: imul rcx, rax
    rcx = v8392;

    // 0x1404e6923: mov rsi, rcx
    rsi = v8432;

    // 0x1404e6926: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4772;

    // 0x1404e692a: mov rax, rcx
    rax = v8438;

    // 0x1404e692d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3263;

    // 0x1404e6934: or rax, rdi
    rax = t239;

    // 0x1404e6937: lea r9, [rcx + rdi]
    r9 = t240;

    // 0x1404e693b: mov rbx, rcx
    rbx = v8438;

    // 0x1404e693e: mov rcx, r9
    rcx = v8451;

    // 0x1404e6941: sub r9, rax
    r9 = t241;

    // 0x1404e6944: add rsi, rdx
    rsi = t242;

    // 0x1404e694b: mov r10, r13
    r10 = v8200;

    // 0x1404e694e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3218;

    // 0x1404e6955: imul r10, r8
    r10 = t243;

    // 0x1404e6963: mov rdx, rdi
    rdx = v8442;

    // 0x1404e6966: and rdx, rax
    rdx = t244;

    // 0x1404e6969: and rcx, rax
    rcx = t245;

    // 0x1404e696c: mov rsi, rdi
    rsi = v8442;

    // 0x1404e696f: mov r13, rdi
    r13 = v8442;

    // 0x1404e6972: shr rsi, 0x2a
    rsi = t246;

    // 0x1404e6976: shr rbx, 0x2a
    rbx = t247;

    // 0x1404e697a: mov edi, ebx
    rdi = t248;

    // 0x1404e697c: or edi, esi
    rdi = t249;

    // 0x1404e6981: adc ebx, esi
    rbx = t250;

    // 0x1404e6983: and r9, rax
    r9 = t251;

    // 0x1404e6989: sbb ebx, edi
    rbx = t252;

    // 0x1404e698b: shl rbx, 0x2a
    rbx = t253;

    // 0x1404e698f: sub r14, r10
    r14 = t254;

    // 0x1404e6999: add r9, r14
    r9 = t255;

    // 0x1404e699c: add r9, rbx
    r9 = t256;

    // 0x1404e69a4: mov rdx, r8
    rdx = v8486;

    // 0x1404e69a7: sub rdx, r10
    rdx = t257;

    // 0x1404e69aa: sub rdx, r9
    rdx = v8628;

    // 0x1404e69b4: mov rax, qword ptr [rbp - 0x40]
    rax = v5411;

    // 0x1404e69ba: or ecx, r13d
    rcx = t258;

    // 0x1404e69bd: lea r12d, [rax + r13]
    r12 = t259;

    // 0x1404e69c1: mov rsi, rax
    rsi = v8655;

    // 0x1404e69c4: mov eax, r12d
    rax = t259;

    // 0x1404e69d7: mov ebx, r13d
    rbx = t260;

    // 0x1404e69da: and ebx, edi
    rbx = t261;

    // 0x1404e69dc: and eax, edi
    rax = t262;

    // 0x1404e69e1: mov rcx, r13
    rcx = v8512;

    // 0x1404e69e4: shr rcx, 0x19
    rcx = t263;

    // 0x1404e69e8: mov r14d, ecx
    r14 = t264;

    // 0x1404e69eb: and r14d, edi
    r14 = t265;

    // 0x1404e69ee: mov rdx, rsi
    rdx = v8670;

    // 0x1404e69f5: lea r11d, [rdx + rcx]
    r11 = t266;

    // 0x1404e69f9: or ecx, edx
    rcx = t267;

    // 0x1404e6a09: seta bl
    rbx = t268;

    // 0x1404e6a0c: mov eax, ebx
    rax = t269;

    // 0x1404e6a14: add r11d, r8d
    r11 = t266;

    // 0x1404e6a17: mov ebx, r11d
    rbx = t266;

    // 0x1404e6a1a: and ebx, edi
    rbx = t270;

    // 0x1404e6a1f: sub r11d, eax
    r11 = t271;

    // 0x1404e6a22: and edi, r11d
    rdi = t272;

    // 0x1404e6a25: shl r11, 0x19
    r11 = t273;

    // 0x1404e6a29: or r12, r11
    r12 = v8852;

    // 0x1404e6a2c: mov rax, rsi
    rax = v8670;

    // 0x1404e6a33: shr r13, 0x32
    r13 = t274;

    // 0x1404e6a40: or esi, r13d
    rsi = t275;

    // 0x1404e6a5c: mov r11, qword ptr [rbp - 0x90]
    r11 = v5814;

    // 0x1404e6a63: mov r13, qword ptr [rbp - 0x100]
    r13 = v6227;

    // 0x1404e6a88: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2673;

    // 0x1404e6a8f: mov rsi, qword ptr [rbp - 8]
    rsi = v7946;

    // 0x1404e6a96: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8179;

    // 0x1404e6aa5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8465;

    // 0x1404e6ab0: seta dl
    rdx = t276;

    // 0x1404e6ab3: mov edi, dword ptr [rbp - 0xb0]
    rdi = t277;

    // 0x1404e6ab9: add ecx, edi
    rcx = t278;

    // 0x1404e6abb: neg ecx
    rcx = t279;

    // 0x1404e6ac5: sete sil
    rsi = t280;

    // 0x1404e6ac9: and esi, edi
    rsi = t281;

    // 0x1404e6acb: or esi, edx
    rsi = t282;

    // 0x1404e6acd: add esi, dword ptr [rbp - 0xa8]
    rsi = t283;

    // 0x1404e6ad3: add eax, dword ptr [rbp - 0xc8]
    rax = t284;

    // 0x1404e6ad9: add eax, r14d
    rax = t284;

    // 0x1404e6adc: sub eax, esi
    rax = t285;

    // 0x1404e6ae8: and rcx, r12
    rcx = t286;

    // 0x1404e6aeb: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8587;

    // 0x1404e6af2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8682;

    // 0x1404e6af6: sub rdx, rsi
    rdx = v9148;

    // 0x1404e6af9: add rdx, rcx
    rdx = t287;

    // 0x1404e6afc: shl rax, 0x32
    rax = t288;

    // 0x1404e6b00: sub rdx, r9
    rdx = v9160;

    // 0x1404e6b03: add rdx, rax
    rdx = t289;

    // 0x1404e6b06: add r10, qword ptr [rbp - 0x30]
    r10 = v8488;

    // 0x1404e6b0a: add r10, r9
    r10 = v9191;

    // 0x1404e6b0d: mov rax, qword ptr [rbp - 0xd0]
    rax = v8636;

    // 0x1404e6b14: sub rax, rsi
    rax = v9207;

    // 0x1404e6b17: add r10, rsi
    r10 = v9199;

    // 0x1404e6b1f: sub rax, rdx
    rax = v9209;

    // 0x1404e6b22: add r10, rdx
    r10 = v9217;

    // 0x1404e6b2a: add r10, rax
    r10 = v9237;

    // 0x1404e6b34: mov rax, qword ptr [rbp - 0x28]
    rax = v4282;

    // 0x1404e6b38: mov r15, qword ptr [rbp - 0x88]
    r15 = v6072;

    // 0x1404e6b3f: sub r15, rax
    r15 = t290;

    // 0x1404e6b42: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3054;

    // 0x1404e6b49: imul r15, rdx
    r15 = v9272;

    // 0x1404e6b4d: add r15, rax
    r15 = t291;

    // 0x1404e6b50: mov r11, qword ptr [rbp - 0x98]
    r11 = v5046;

    // 0x1404e6b57: mov r14, qword ptr [rbp - 0x40]
    r14 = v5411;

    // 0x1404e6b5b: sub r11, r14
    r11 = v9294;

    // 0x1404e6b6c: mov r12, qword ptr [rbp - 0xf8]
    r12 = v6589;

    // 0x1404e6b81: add rax, rcx
    rax = v9318;

    // 0x1404e6b84: imul rax, rdx
    rax = v9320;

    // 0x1404e6b88: add r14, r11
    r14 = v9306;

    // 0x1404e6b8b: mov r10, qword ptr [rbp - 0x110]
    r10 = v3356;

    // 0x1404e6b92: sub r10, r14
    r10 = v9340;

    // 0x1404e6b95: mov rdx, r10
    rdx = v9342;

    // 0x1404e6b98: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6947;

    // 0x1404e6b9c: imul rdx, rsi
    rdx = t292;

    // 0x1404e6bb0: imul r8, rsi
    r8 = t293;

    // 0x1404e6bb4: mov r13, qword ptr [rbp - 0x38]
    r13 = v7299;

    // 0x1404e6bb8: or rsi, r13
    rsi = v9352;

    // 0x1404e6bc5: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3315;

    // 0x1404e6bd0: sub r9, r15
    r9 = t294;

    // 0x1404e6bd3: imul rsi, r9
    rsi = t295;

    // 0x1404e6bd7: sub rdi, r15
    rdi = t294;

    // 0x1404e6bda: sub rdi, rsi
    rdi = t296;

    // 0x1404e6bdd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7383;

    // 0x1404e6be5: sub r9, rsi
    r9 = t297;

    // 0x1404e6be8: sub r9, rdi
    r9 = v9431;

    // 0x1404e6bf0: add rsi, r15
    rsi = t298;

    // 0x1404e6bf3: add rsi, rdi
    rsi = v9451;

    // 0x1404e6bf6: add rsi, r9
    rsi = v9459;

    // 0x1404e6bf9: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2673;

    // 0x1404e6c07: mov rsi, r11
    rsi = v9306;

    // 0x1404e6c0a: add rsi, rdx
    rsi = v9354;

    // 0x1404e6c0d: neg rsi
    rsi = t299;

    // 0x1404e6c14: lea rdi, [rdx + rsi]
    rdi = v9354;

    // 0x1404e6c18: sub r10, rdi
    r10 = t300;

    // 0x1404e6c1b: add rdi, r14
    rdi = v9510;

    // 0x1404e6c1e: mov r9, qword ptr [rbp - 0x68]
    r9 = v5744;

    // 0x1404e6c22: sub r9, r14
    r9 = v9528;

    // 0x1404e6c25: sub r9, rdx
    r9 = t301;

    // 0x1404e6c28: sub r9, rsi
    r9 = v9538;

    // 0x1404e6c2b: mov r11, r9
    r11 = v9546;

    // 0x1404e6c2e: sub rcx, r8
    rcx = t302;

    // 0x1404e6c3b: add rdx, rcx
    rdx = t303;

    // 0x1404e6c42: sub rcx, rdx
    rcx = v9556;

    // 0x1404e6c4f: add rsi, rcx
    rsi = t304;

    // 0x1404e6c5a: add rdi, rbx
    rdi = v9520;

    // 0x1404e6c5d: sub r11, rbx
    r11 = v9554;

    // 0x1404e6c60: sub r10, rbx
    r10 = v9512;

    // 0x1404e6c63: mov r14, qword ptr [rbp - 0x20]
    r14 = v7682;

    // 0x1404e6c6b: add rdi, r11
    rdi = v9604;

    // 0x1404e6c6e: mov r9, r10
    r9 = v9620;

    // 0x1404e6c71: sub r9, r11
    r9 = v9642;

    // 0x1404e6c74: mov r11, qword ptr [rbp - 0x60]
    r11 = v7944;

    // 0x1404e6c7c: add r9, rdi
    r9 = v9634;

    // 0x1404e6c86: mov r9, qword ptr [rbp - 0x80]
    r9 = v7414;

    // 0x1404e6c8a: mov r10, qword ptr [rbp - 0x78]
    r10 = v7852;

    // 0x1404e6c8e: sub r10, r9
    r10 = t305;

    // 0x1404e6c9b: add rdi, r10
    rdi = t306;

    // 0x1404e6c9e: add r9, qword ptr [rbp - 0xe8]
    r9 = t307;

    // 0x1404e6ca5: mov r10, r9
    r10 = v9699;

    // 0x1404e6cb2: add r9, r10
    r9 = t308;

    // 0x1404e6cb9: add r9, rdi
    r9 = v9711;

    // 0x1404e6cd1: sub rcx, rsi
    rcx = v9578;

    // 0x1404e6cde: add r9, rcx
    r9 = t309;

    // 0x1404e6ce5: sub rcx, r9
    rcx = v9748;

    // 0x1404e6cf2: add r10, rcx
    r10 = t310;

    // 0x1404e6cf9: add rdi, qword ptr [rbp - 0x70]
    rdi = v3302;

    // 0x1404e6d00: add rdi, r8
    rdi = t311;

    // 0x1404e6d03: add rdi, rdx
    rdi = v9808;

    // 0x1404e6d06: add rdi, rsi
    rdi = v9816;

    // 0x1404e6d09: add rdi, r9
    rdi = v9824;

    // 0x1404e6d0c: add rdi, r10
    rdi = v9832;

    // 0x1404e6d19: add rax, rdi
    rax = t312;

    // 0x1404e6d1c: add rax, qword ptr [rbp - 8]
    rax = t313;

    // 0x1404e6d20: mov r12, r15
    r12 = v9475;

    // 0x1404e6d2a: pop rbp
    rbp = v2057;

    // 0x14048f2ee: mov rsp, r12
    rsp = v9866;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9012;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8360;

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
    rsi = v9036;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9249;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9467;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v9658;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048f2fe: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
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
    *(uint8_t*)0x7fff001fee77 = t321;
    *(uint8_t*)0x7fff001fee76 = t322;
    *(uint8_t*)0x7fff001fee75 = t323;
    *(uint8_t*)0x7fff001fee74 = t324;
    *(uint8_t*)0x7fff001fee73 = t325;
    *(uint8_t*)0x7fff001fee72 = t326;
    *(uint8_t*)0x7fff001fee71 = t327;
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
    *(uint8_t*)0x7fff001fee97 = t328;
    *(uint8_t*)0x7fff001fee96 = t329;
    *(uint8_t*)0x7fff001fee95 = t330;
    *(uint8_t*)0x7fff001fee94 = t331;
    *(uint8_t*)0x7fff001fee93 = t332;
    *(uint8_t*)0x7fff001fee92 = t333;
    *(uint8_t*)0x7fff001fee91 = t334;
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
    *(uint8_t*)0x7fff001feecf = t335;
    *(uint8_t*)0x7fff001feece = t336;
    *(uint8_t*)0x7fff001feecd = t337;
    *(uint8_t*)0x7fff001feecc = t338;
    *(uint8_t*)0x7fff001feecb = t339;
    *(uint8_t*)0x7fff001feeca = t340;
    *(uint8_t*)0x7fff001feec9 = t341;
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
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t356;
    *(uint8_t*)0x7fff001fef3e = t357;
    *(uint8_t*)0x7fff001fef3d = t358;
    *(uint8_t*)0x7fff001fef3c = t359;
    *(uint8_t*)0x7fff001fef3b = t360;
    *(uint8_t*)0x7fff001fef3a = t361;
    *(uint8_t*)0x7fff001fef39 = t362;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t363;
    *(uint8_t*)0x7fff001fef46 = t364;
    *(uint8_t*)0x7fff001fef45 = t365;
    *(uint8_t*)0x7fff001fef44 = t366;
    *(uint8_t*)0x7fff001fef43 = t367;
    *(uint8_t*)0x7fff001fef42 = t368;
    *(uint8_t*)0x7fff001fef41 = t369;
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
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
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
    *(uint8_t*)0x7fff001fef97 = t377;
    *(uint8_t*)0x7fff001fef96 = t378;
    *(uint8_t*)0x7fff001fef95 = t379;
    *(uint8_t*)0x7fff001fef94 = t380;
    *(uint8_t*)0x7fff001fef93 = t381;
    *(uint8_t*)0x7fff001fef92 = t382;
    *(uint8_t*)0x7fff001fef91 = t383;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t384;
    *(uint8_t*)0x7fff001fef9e = t385;
    *(uint8_t*)0x7fff001fef9d = t386;
    *(uint8_t*)0x7fff001fef9c = t387;
    *(uint8_t*)0x7fff001fef9b = t388;
    *(uint8_t*)0x7fff001fef9a = t389;
    *(uint8_t*)0x7fff001fef99 = t390;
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
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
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

    // 0x14043cc2b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142970741: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142970752: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404e579c: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404e57bf: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x400;

    // 0x1404e57d2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1404e57e0: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x30000;

    // 0x1404e57e5: cmp r9d, 0x38
    *(bytes<0>*)<sym> = 0x400;

    // 0x1404e5801: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2900;

    // 0x1404e5805: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x30000;

    // 0x1404e583e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7cbd0b4bfc89986;

    // 0x1404e5854: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2996;

    // 0x1404e5865: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1404e587e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3054;

    // 0x1404e588c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x24;
    *(uint8_t*)0x7fff001fed86 = 0x2a;
    *(uint8_t*)0x7fff001fed85 = 0x26;
    *(uint8_t*)0x7fff001fed84 = 0x12;
    *(uint64_t*)0x7fff001fed80 = v3076;

    // 0x1404e5893: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1404e58b3: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v2971;

    // 0x1404e58ba: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3114;

    // 0x1404e58c5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2992;

    // 0x1404e58cc: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3146;

    // 0x1404e58e0: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3176;

    // 0x1404e58ef: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t398;
    *(uint8_t*)0x7fff001fed8e = t399;
    *(uint8_t*)0x7fff001fed8d = t400;
    *(uint8_t*)0x7fff001fed8c = t401;
    *(uint8_t*)0x7fff001fed8b = t402;
    *(uint8_t*)0x7fff001fed8a = t403;
    *(uint8_t*)0x7fff001fed89 = t404;
    *(uint64_t*)0x7fff001fed88 = v3197;

    // 0x1404e5901: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t405;
    *(uint8_t*)0x7fff001fed66 = t406;
    *(uint8_t*)0x7fff001fed65 = t407;
    *(uint8_t*)0x7fff001fed64 = t408;
    *(uint8_t*)0x7fff001fed63 = t409;
    *(uint8_t*)0x7fff001fed62 = t410;
    *(uint8_t*)0x7fff001fed61 = t411;
    *(uint64_t*)0x7fff001fed60 = v3218;

    // 0x1404e590c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x38;
    *(uint8_t*)0x7fff001fed4e = 0xcf;
    *(uint8_t*)0x7fff001fed4d = 0x15;
    *(uint8_t*)0x7fff001fed4c = 0x63;
    *(uint8_t*)0x7fff001fed4b = 0x4f;
    *(uint8_t*)0x7fff001fed4a = 0x19;
    *(uint8_t*)0x7fff001fed49 = 0xa3;
    *(uint64_t*)0x7fff001fed48 = v3237;

    // 0x1404e5918: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t412;
    *(uint8_t*)0x7fff001fed96 = t413;
    *(uint8_t*)0x7fff001fed95 = t414;
    *(uint8_t*)0x7fff001fed94 = t415;
    *(uint8_t*)0x7fff001fed93 = t416;
    *(uint8_t*)0x7fff001fed92 = t417;
    *(uint8_t*)0x7fff001fed91 = t418;
    *(uint64_t*)0x7fff001fed90 = v3250;

    // 0x1404e5924: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t419;
    *(uint8_t*)0x7fff001fed6e = t420;
    *(uint8_t*)0x7fff001fed6d = t421;
    *(uint8_t*)0x7fff001fed6c = t422;
    *(uint8_t*)0x7fff001fed6b = t423;
    *(uint8_t*)0x7fff001fed6a = t424;
    *(uint8_t*)0x7fff001fed69 = t425;
    *(uint64_t*)0x7fff001fed68 = v3263;

    // 0x1404e5933: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t426;
    *(uint8_t*)0x7fff001fedee = t427;
    *(uint8_t*)0x7fff001feded = t428;
    *(uint8_t*)0x7fff001fedec = t429;
    *(uint8_t*)0x7fff001fedeb = t430;
    *(uint8_t*)0x7fff001fedea = t431;
    *(uint8_t*)0x7fff001fede9 = t432;
    *(uint64_t*)0x7fff001fede8 = v3276;

    // 0x1404e593f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3289;

    // 0x1404e594b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3302;

    // 0x1404e5957: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3315;

    // 0x1404e596d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t433;
    *(uint8_t*)0x7fff001fedce = t434;
    *(uint8_t*)0x7fff001fedcd = t435;
    *(uint8_t*)0x7fff001fedcc = t436;
    *(uint8_t*)0x7fff001fedcb = t437;
    *(uint8_t*)0x7fff001fedca = t438;
    *(uint8_t*)0x7fff001fedc9 = t439;
    *(uint64_t*)0x7fff001fedc8 = v3330;

    // 0x1404e5978: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t440;
    *(uint8_t*)0x7fff001fedd6 = t441;
    *(uint8_t*)0x7fff001fedd5 = t442;
    *(uint8_t*)0x7fff001fedd4 = t443;
    *(uint8_t*)0x7fff001fedd3 = t444;
    *(uint8_t*)0x7fff001fedd2 = t445;
    *(uint8_t*)0x7fff001fedd1 = t446;
    *(uint64_t*)0x7fff001fedd0 = v3343;

    // 0x1404e5983: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t447;
    *(uint8_t*)0x7fff001fed26 = t448;
    *(uint8_t*)0x7fff001fed25 = t449;
    *(uint8_t*)0x7fff001fed24 = t450;
    *(uint8_t*)0x7fff001fed23 = t451;
    *(uint8_t*)0x7fff001fed22 = t452;
    *(uint8_t*)0x7fff001fed21 = t453;
    *(uint64_t*)0x7fff001fed20 = v3356;

    // 0x1404e59a2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3369;

    // 0x1404e59af: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xb8;

    // 0x1404e59c7: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e5a0e: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e5a2d: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e5a36: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e5a89: mov qword ptr [rax + rdx], rcx
    *(uint64_t*)0x7fff001fed00 = v3703;

    // 0x1404e5a99: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xe0000008;

    // 0x1404e5ab3: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x1404e5ae3: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed07 = t454;
    *(uint8_t*)0x7fff001fed06 = t455;
    *(uint8_t*)0x7fff001fed05 = t456;
    *(uint8_t*)0x7fff001fed04 = t457;
    *(uint8_t*)0x7fff001fed03 = t458;
    *(uint8_t*)0x7fff001fed02 = t459;
    *(uint8_t*)0x7fff001fed01 = t460;
    *(uint64_t*)0x7fff001fed00 = v3863;

    // 0x1404e5af3: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xe0000045;

    // 0x1404e5b0d: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x1404e5b5d: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x8;

    // 0x1404e5b71: cmp edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e5b78: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = v3866;
    *(uint8_t*)0x7fff001fed2e = v3867;
    *(uint8_t*)0x7fff001fed2d = v3868;
    *(uint8_t*)0x7fff001fed2c = v3869;
    *(uint8_t*)0x7fff001fed2b = v3870;
    *(uint8_t*)0x7fff001fed2a = v3871;
    *(uint8_t*)0x7fff001fed29 = v3872;
    *(uint64_t*)0x7fff001fed28 = v4094;

    // 0x1404e5ba9: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xf5986f983888baa3;

    // 0x1404e5bb0: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4171;

    // 0x1404e5bc0: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xf5986f983888baa4;

    // 0x1404e5be6: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xcae38f0ecc935eb4;

    // 0x1404e5c96: cmp rdi, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x1404e5ca9: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = v3866;
    *(uint8_t*)0x7fff001fee0e = v3867;
    *(uint8_t*)0x7fff001fee0d = v3868;
    *(uint8_t*)0x7fff001fee0c = v3869;
    *(uint8_t*)0x7fff001fee0b = v3870;
    *(uint8_t*)0x7fff001fee0a = v3871;
    *(uint8_t*)0x7fff001fee09 = v3872;
    *(uint64_t*)0x7fff001fee08 = v4282;

    // 0x1404e5ccf: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t462;
    *(uint8_t*)0x7fff001fedb6 = t463;
    *(uint8_t*)0x7fff001fedb5 = t464;
    *(uint8_t*)0x7fff001fedb4 = t465;
    *(uint8_t*)0x7fff001fedb3 = t466;
    *(uint8_t*)0x7fff001fedb2 = t467;
    *(uint8_t*)0x7fff001fedb1 = t468;
    *(uint64_t*)0x7fff001fedb0 = v4434;

    // 0x1404e5cdd: cmp r10, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x1404e5ce8: and ecx, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x1404e5cec: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
    *(uint32_t*)0x7fff001fee20 = v4549;

    // 0x1404e5d27: cmp r10, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x1404e5d2d: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = t475;

    // 0x1404e5d56: and esi, eax
    *(bytes<0>*)<sym> = t476;

    // 0x1404e5d58: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t477;
    *(uint8_t*)0x7fff001fedae = t478;
    *(uint8_t*)0x7fff001fedad = t479;
    *(uint8_t*)0x7fff001fedac = t480;
    *(uint8_t*)0x7fff001fedab = t481;
    *(uint8_t*)0x7fff001fedaa = t482;
    *(uint8_t*)0x7fff001feda9 = t483;
    *(uint64_t*)0x7fff001feda8 = v4689;

    // 0x1404e5d84: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v4280;

    // 0x1404e5d90: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = v3866;
    *(uint8_t*)0x7fff001fee1e = v3867;
    *(uint8_t*)0x7fff001fee1d = v3868;
    *(uint8_t*)0x7fff001fee1c = v3869;
    *(uint8_t*)0x7fff001fee1b = v3870;
    *(uint8_t*)0x7fff001fee1a = v3871;
    *(uint8_t*)0x7fff001fee19 = v3872;
    *(uint64_t*)0x7fff001fee18 = v4772;

    // 0x1404e5dde: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fed07 = v3866;
    *(uint8_t*)0x7fff001fed06 = v3867;
    *(uint8_t*)0x7fff001fed05 = v3868;
    *(uint8_t*)0x7fff001fed04 = v3869;
    *(uint8_t*)0x7fff001fed03 = v3870;
    *(uint8_t*)0x7fff001fed02 = v3871;
    *(uint8_t*)0x7fff001fed01 = v3872;
    *(uint64_t*)0x7fff001fed00 = v4772;

    // 0x1404e5e16: movups xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x1404e5e6e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4733;

    // 0x1404e5e86: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5046;

    // 0x1404e5ea5: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001ff027 = t484;
    *(uint8_t*)0x7fff001ff026 = t485;
    *(uint8_t*)0x7fff001ff025 = t486;
    *(uint8_t*)0x7fff001ff024 = t487;
    *(uint8_t*)0x7fff001ff023 = t488;
    *(uint8_t*)0x7fff001ff022 = t489;
    *(uint8_t*)0x7fff001ff021 = t490;
    *(uint64_t*)0x7fff001ff020 = v5079;

    // 0x1404e5f4f: mov edi, r13d
    *(bytes<0>*)<sym> = t491;

    // 0x1404e5f52: and edi, r11d
    *(bytes<0>*)<sym> = t492;

    // 0x1404e5f55: lea eax, [r13 + 0x20]
    *(bytes<0>*)<sym> = t493;

    // 0x1404e5f59: and eax, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x1404e5f63: mov ebx, r8d
    *(bytes<0>*)<sym> = t495;

    // 0x1404e5f66: and ebx, r11d
    *(bytes<0>*)<sym> = t496;

    // 0x1404e5f69: cmp eax, edi
    *(bytes<0>*)<sym> = t497;

    // 0x1404e5f6b: adc r8d, 0
    *(bytes<0>*)<sym> = t498;

    // 0x1404e5f6f: and r11d, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x1404e5f80: cmp r11d, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x1404e5f95: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5411;

    // 0x1404e5fa6: movzx esi, dil
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x1404e60ff: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x51;
    *(uint8_t*)0x7fff001feda6 = 0x63;
    *(uint8_t*)0x7fff001feda5 = 0xf;
    *(uint8_t*)0x7fff001feda4 = 0x1e;
    *(uint8_t*)0x7fff001feda3 = 0xdb;
    *(uint8_t*)0x7fff001feda2 = 0xee;
    *(uint8_t*)0x7fff001feda1 = 0x8f;
    *(uint64_t*)0x7fff001feda0 = v5814;

    // 0x1404e61a3: cmp rdi, rsi
    *(bytes<0>*)<sym> = v5997;

    // 0x1404e61ad: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e61c1: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x13;
    *(uint8_t*)0x7fff001fedae = 0xd7;
    *(uint8_t*)0x7fff001fedad = 0x55;
    *(uint8_t*)0x7fff001fedac = 0x1e;
    *(uint8_t*)0x7fff001fedab = 0x38;
    *(uint8_t*)0x7fff001fedaa = 0xd2;
    *(uint8_t*)0x7fff001feda9 = 0x42;
    *(uint64_t*)0x7fff001feda8 = v6072;

    // 0x1404e61e5: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5744;

    // 0x1404e6230: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x13;
    *(uint8_t*)0x7fff001fed36 = 0xd7;
    *(uint8_t*)0x7fff001fed35 = 0x55;
    *(uint8_t*)0x7fff001fed34 = 0x1e;
    *(uint8_t*)0x7fff001fed33 = 0x38;
    *(uint8_t*)0x7fff001fed32 = 0xd2;
    *(uint8_t*)0x7fff001fed31 = 0x42;
    *(uint64_t*)0x7fff001fed30 = v6227;

    // 0x1404e635d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6cbbe20c1bfa4ace;

    // 0x1404e636d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6589;

    // 0x1404e64a6: and r10d, r12d
    *(bytes<0>*)<sym> = t503;

    // 0x1404e64a9: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t504;
    *(uint8_t*)0x7fff001fedde = t505;
    *(uint8_t*)0x7fff001feddd = t506;
    *(uint8_t*)0x7fff001feddc = t507;
    *(uint8_t*)0x7fff001feddb = t508;
    *(uint8_t*)0x7fff001fedda = t509;
    *(uint8_t*)0x7fff001fedd9 = t510;
    *(uint64_t*)0x7fff001fedd8 = v6947;

    // 0x1404e65ca: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7299;

    // 0x1404e6612: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7383;

    // 0x1404e6621: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t511;
    *(uint8_t*)0x7fff001fedb6 = t512;
    *(uint8_t*)0x7fff001fedb5 = t513;
    *(uint8_t*)0x7fff001fedb4 = t514;
    *(uint8_t*)0x7fff001fedb3 = t515;
    *(uint8_t*)0x7fff001fedb2 = t516;
    *(uint8_t*)0x7fff001fedb1 = t517;
    *(uint64_t*)0x7fff001fedb0 = v7414;

    // 0x1404e6708: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7682;

    // 0x1404e6754: cmp r10, rcx
    *(bytes<0>*)<sym> = t518;

    // 0x1404e678f: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t519;
    *(uint8_t*)0x7fff001fedbe = t520;
    *(uint8_t*)0x7fff001fedbd = t521;
    *(uint8_t*)0x7fff001fedbc = t522;
    *(uint8_t*)0x7fff001fedbb = t523;
    *(uint8_t*)0x7fff001fedba = t524;
    *(uint8_t*)0x7fff001fedb9 = t525;
    *(uint64_t*)0x7fff001fedb8 = v7852;

    // 0x1404e67d0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t526;
    *(uint8_t*)0x7fff001fee2e = t527;
    *(uint8_t*)0x7fff001fee2d = t528;
    *(uint8_t*)0x7fff001fee2c = t529;
    *(uint8_t*)0x7fff001fee2b = t530;
    *(uint8_t*)0x7fff001fee2a = t531;
    *(uint8_t*)0x7fff001fee29 = t532;
    *(uint64_t*)0x7fff001fee28 = v7946;

    // 0x1404e6874: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t533;
    *(uint8_t*)0x7fff001fed96 = t534;
    *(uint8_t*)0x7fff001fed95 = t535;
    *(uint8_t*)0x7fff001fed94 = t536;
    *(uint8_t*)0x7fff001fed93 = t537;
    *(uint8_t*)0x7fff001fed92 = t538;
    *(uint8_t*)0x7fff001fed91 = t539;
    *(uint64_t*)0x7fff001fed90 = v8179;

    // 0x1404e68bf: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8254;

    // 0x1404e68ec: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7944;

    // 0x1404e6915: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8400;

    // 0x1404e6947: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t540;
    *(uint8_t*)0x7fff001fede6 = t541;
    *(uint8_t*)0x7fff001fede5 = t542;
    *(uint8_t*)0x7fff001fede4 = t543;
    *(uint8_t*)0x7fff001fede3 = t544;
    *(uint8_t*)0x7fff001fede2 = t545;
    *(uint8_t*)0x7fff001fede1 = t546;
    *(uint64_t*)0x7fff001fede0 = v8465;

    // 0x1404e697a: mov edi, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x1404e697c: or edi, esi
    *(bytes<0>*)<sym> = t548;

    // 0x1404e697e: cmp rcx, rdx
    *(bytes<0>*)<sym> = t549;

    // 0x1404e6981: adc ebx, esi
    *(bytes<0>*)<sym> = t550;

    // 0x1404e6986: cmp rcx, r9
    *(bytes<0>*)<sym> = t551;

    // 0x1404e6989: sbb ebx, edi
    *(bytes<0>*)<sym> = t552;

    // 0x1404e6992: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t553;
    *(uint8_t*)0x7fff001fed76 = t554;
    *(uint8_t*)0x7fff001fed75 = t555;
    *(uint8_t*)0x7fff001fed74 = t556;
    *(uint8_t*)0x7fff001fed73 = t557;
    *(uint8_t*)0x7fff001fed72 = t558;
    *(uint8_t*)0x7fff001fed71 = t559;
    *(uint64_t*)0x7fff001fed70 = v8587;

    // 0x1404e69ad: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t560;
    *(uint8_t*)0x7fff001fed66 = t561;
    *(uint8_t*)0x7fff001fed65 = t562;
    *(uint8_t*)0x7fff001fed64 = t563;
    *(uint8_t*)0x7fff001fed63 = t564;
    *(uint8_t*)0x7fff001fed62 = t565;
    *(uint8_t*)0x7fff001fed61 = t566;
    *(uint64_t*)0x7fff001fed60 = v8636;

    // 0x1404e69ba: or ecx, r13d
    *(bytes<0>*)<sym> = t567;

    // 0x1404e69bd: lea r12d, [rax + r13]
    *(bytes<0>*)<sym> = t567;

    // 0x1404e69ce: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8682;

    // 0x1404e69d7: mov ebx, r13d
    *(bytes<0>*)<sym> = t567;

    // 0x1404e69da: and ebx, edi
    *(bytes<0>*)<sym> = t568;

    // 0x1404e69dc: and eax, edi
    *(bytes<0>*)<sym> = t569;

    // 0x1404e69e8: mov r14d, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x1404e69eb: and r14d, edi
    *(bytes<0>*)<sym> = t571;

    // 0x1404e69f5: lea r11d, [rdx + rcx]
    *(bytes<0>*)<sym> = t570;

    // 0x1404e69f9: or ecx, edx
    *(bytes<0>*)<sym> = t570;

    // 0x1404e69fe: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e6a06: cmp r12d, eax
    *(bytes<0>*)<sym> = t572;

    // 0x1404e6a0c: mov eax, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x1404e6a0e: mov dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = t573;

    // 0x1404e6a1a: and ebx, edi
    *(bytes<0>*)<sym> = t574;

    // 0x1404e6a1f: sub r11d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x1404e6a22: and edi, r11d
    *(bytes<0>*)<sym> = t576;

    // 0x1404e6a37: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t577;
    *(uint8_t*)0x7fff001fed6e = t578;
    *(uint8_t*)0x7fff001fed6d = t579;
    *(uint8_t*)0x7fff001fed6c = t580;
    *(uint8_t*)0x7fff001fed6b = t581;
    *(uint8_t*)0x7fff001fed6a = t582;
    *(uint8_t*)0x7fff001fed69 = t583;
    *(uint64_t*)0x7fff001fed68 = v8875;

    // 0x1404e6a40: or esi, r13d
    *(bytes<0>*)<sym> = t584;

    // 0x1404e6a43: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = t581;
    *(uint8_t*)0x7fff001fed8a = t582;
    *(uint8_t*)0x7fff001fed89 = t583;
    *(uint32_t*)0x7fff001fed88 = v8895;

    // 0x1404e6a4b: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e6a6a: mov qword ptr [r14 + r11], r13
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v8931;

    // 0x1404e6a74: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e6a86: cmp edi, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x1404e6a93: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t586;
    *(uint8_t*)0x7fff001fee46 = t587;
    *(uint8_t*)0x7fff001fee45 = t588;
    *(uint8_t*)0x7fff001fee44 = t589;
    *(uint8_t*)0x7fff001fee43 = t590;
    *(uint8_t*)0x7fff001fee42 = t591;
    *(uint8_t*)0x7fff001fee41 = t592;
    *(uint64_t*)0x7fff001fee40 = v8999;

    // 0x1404e6a9d: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t593;
    *(uint8_t*)0x7fff001fee4e = t594;
    *(uint8_t*)0x7fff001fee4d = t595;
    *(uint8_t*)0x7fff001fee4c = t596;
    *(uint8_t*)0x7fff001fee4b = t597;
    *(uint8_t*)0x7fff001fee4a = t598;
    *(uint8_t*)0x7fff001fee49 = t599;
    *(uint64_t*)0x7fff001fee48 = v9012;

    // 0x1404e6aa1: mov qword ptr [rbx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t600;
    *(uint8_t*)0x7fff001fee76 = t601;
    *(uint8_t*)0x7fff001fee75 = t602;
    *(uint8_t*)0x7fff001fee74 = t603;
    *(uint8_t*)0x7fff001fee73 = t604;
    *(uint8_t*)0x7fff001fee72 = t605;
    *(uint8_t*)0x7fff001fee71 = t606;
    *(uint64_t*)0x7fff001fee70 = v8360;

    // 0x1404e6aa9: mov qword ptr [rbx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t607;
    *(uint8_t*)0x7fff001feece = t608;
    *(uint8_t*)0x7fff001feecd = t609;
    *(uint8_t*)0x7fff001feecc = t610;
    *(uint8_t*)0x7fff001feecb = t611;
    *(uint8_t*)0x7fff001feeca = t612;
    *(uint8_t*)0x7fff001feec9 = t613;
    *(uint64_t*)0x7fff001feec8 = v9036;

    // 0x1404e6ab3: mov edi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t573;

    // 0x1404e6ab9: add ecx, edi
    *(bytes<0>*)<sym> = t614;

    // 0x1404e6abb: neg ecx
    *(bytes<0>*)<sym> = t615;

    // 0x1404e6abf: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t616;

    // 0x1404e6ac9: and esi, edi
    *(bytes<0>*)<sym> = t617;

    // 0x1404e6acb: or esi, edx
    *(bytes<0>*)<sym> = t618;

    // 0x1404e6acd: add esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t619;

    // 0x1404e6ad3: add eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t584;

    // 0x1404e6adc: sub eax, esi
    *(bytes<0>*)<sym> = t620;

    // 0x1404e6b2d: mov qword ptr [rbx + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t621;
    *(uint8_t*)0x7fff001fef2e = t622;
    *(uint8_t*)0x7fff001fef2d = t623;
    *(uint8_t*)0x7fff001fef2c = t624;
    *(uint8_t*)0x7fff001fef2b = t625;
    *(uint8_t*)0x7fff001fef2a = t626;
    *(uint8_t*)0x7fff001fef29 = t627;
    *(uint64_t*)0x7fff001fef28 = v9249;

    // 0x1404e6c00: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t628;
    *(uint8_t*)0x7fff001fef36 = t629;
    *(uint8_t*)0x7fff001fef35 = t630;
    *(uint8_t*)0x7fff001fef34 = t631;
    *(uint8_t*)0x7fff001fef33 = t632;
    *(uint8_t*)0x7fff001fef32 = t633;
    *(uint8_t*)0x7fff001fef31 = t634;
    *(uint64_t*)0x7fff001fef30 = v9467;

    // 0x1404e6c7f: mov qword ptr [r15 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t635;
    *(uint8_t*)0x7fff001fefb6 = t636;
    *(uint8_t*)0x7fff001fefb5 = t637;
    *(uint8_t*)0x7fff001fefb4 = t638;
    *(uint8_t*)0x7fff001fefb3 = t639;
    *(uint8_t*)0x7fff001fefb2 = t640;
    *(uint8_t*)0x7fff001fefb1 = t641;
    *(uint64_t*)0x7fff001fefb0 = v9658;

    // 0x1404e6cbc: mov qword ptr [r15 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t642;
    *(uint8_t*)0x7fff001fefde = t643;
    *(uint8_t*)0x7fff001fefdd = t644;
    *(uint8_t*)0x7fff001fefdc = t645;
    *(uint8_t*)0x7fff001fefdb = t646;
    *(uint8_t*)0x7fff001fefda = t647;
    *(uint8_t*)0x7fff001fefd9 = t648;
    *(uint64_t*)0x7fff001fefd8 = v9723;

    // 0x14048f2f1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x14048f2f6;

    // 0x14048f2fe: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x14048f302;

    // 0x13d7551e38d2424a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t649;
    *(uint8_t*)0x13d7551e38d2424a = t649;

    // 0x13d7551e38d2424c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t650;
    *(uint8_t*)0x13d7551e38d2424a = t650;

    // 0x13d7551e38d2424e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t651;
    *(uint8_t*)0x13d7551e38d2424a = t651;

    // 0x13d7551e38d24250: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t652;
    *(uint8_t*)0x13d7551e38d2424a = t652;

    // 0x13d7551e38d24252: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t653;
    *(uint8_t*)0x13d7551e38d2424a = t653;

    // 0x13d7551e38d24254: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t654;
    *(uint8_t*)0x13d7551e38d2424a = t654;

    // 0x13d7551e38d24256: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t655;
    *(uint8_t*)0x13d7551e38d2424a = t655;

    // 0x13d7551e38d24258: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t656;
    *(uint8_t*)0x13d7551e38d2424a = t656;

    // 0x13d7551e38d2425a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t657;
    *(uint8_t*)0x13d7551e38d2424a = t657;

    // 0x13d7551e38d2425c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t658;
    *(uint8_t*)0x13d7551e38d2424a = t658;

    // 0x13d7551e38d2425e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t659;
    *(uint8_t*)0x13d7551e38d2424a = t659;

    // 0x13d7551e38d24260: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t660;
    *(uint8_t*)0x13d7551e38d2424a = t660;

    // 0x13d7551e38d24262: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t661;
    *(uint8_t*)0x13d7551e38d2424a = t661;

    // 0x13d7551e38d24264: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t662;
    *(uint8_t*)0x13d7551e38d2424a = t662;

    // 0x13d7551e38d24266: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t663;
    *(uint8_t*)0x13d7551e38d2424a = t663;

    // 0x13d7551e38d24268: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t664;
    *(uint8_t*)0x13d7551e38d2424a = t664;

    // 0x13d7551e38d2426a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t665;
    *(uint8_t*)0x13d7551e38d2424a = t665;

    // 0x13d7551e38d2426c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t666;
    *(uint8_t*)0x13d7551e38d2424a = t666;

    // 0x13d7551e38d2426e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t667;
    *(uint8_t*)0x13d7551e38d2424a = t667;

    // 0x13d7551e38d24270: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t668;
    *(uint8_t*)0x13d7551e38d2424a = t668;

    // 0x13d7551e38d24272: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t669;
    *(uint8_t*)0x13d7551e38d2424a = t669;

    // 0x13d7551e38d24274: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t670;
    *(uint8_t*)0x13d7551e38d2424a = t670;

    // 0x13d7551e38d24276: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t671;
    *(uint8_t*)0x13d7551e38d2424a = t671;

    // 0x13d7551e38d24278: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t672;
    *(uint8_t*)0x13d7551e38d2424a = t672;

    // 0x13d7551e38d2427a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t673;
    *(uint8_t*)0x13d7551e38d2424a = t673;

    // 0x13d7551e38d2427c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t674;
    *(uint8_t*)0x13d7551e38d2424a = t674;

    // 0x13d7551e38d2427e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t675;
    *(uint8_t*)0x13d7551e38d2424a = t675;

    // 0x13d7551e38d24280: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t676;
    *(uint8_t*)0x13d7551e38d2424a = t676;

    // 0x13d7551e38d24282: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t677;
    *(uint8_t*)0x13d7551e38d2424a = t677;

    // 0x13d7551e38d24284: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t678;
    *(uint8_t*)0x13d7551e38d2424a = t678;

    // 0x13d7551e38d24286: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t679;
    *(uint8_t*)0x13d7551e38d2424a = t679;

    // 0x13d7551e38d24288: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t680;
    *(uint8_t*)0x13d7551e38d2424a = t680;

    // 0x13d7551e38d2428a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t681;
    *(uint8_t*)0x13d7551e38d2424a = t681;

    // 0x13d7551e38d2428c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t682;
    *(uint8_t*)0x13d7551e38d2424a = t682;

    // 0x13d7551e38d2428e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t683;
    *(uint8_t*)0x13d7551e38d2424a = t683;

    // 0x13d7551e38d24290: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t684;
    *(uint8_t*)0x13d7551e38d2424a = t684;

    // 0x13d7551e38d24292: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t685;
    *(uint8_t*)0x13d7551e38d2424a = t685;

    // 0x13d7551e38d24294: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t686;
    *(uint8_t*)0x13d7551e38d2424a = t686;

    // 0x13d7551e38d24296: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t687;
    *(uint8_t*)0x13d7551e38d2424a = t687;

    // 0x13d7551e38d24298: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t688;
    *(uint8_t*)0x13d7551e38d2424a = t688;

    // 0x13d7551e38d2429a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t689;
    *(uint8_t*)0x13d7551e38d2424a = t689;

    // 0x13d7551e38d2429c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t690;
    *(uint8_t*)0x13d7551e38d2424a = t690;

    // 0x13d7551e38d2429e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t691;
    *(uint8_t*)0x13d7551e38d2424a = t691;
```
