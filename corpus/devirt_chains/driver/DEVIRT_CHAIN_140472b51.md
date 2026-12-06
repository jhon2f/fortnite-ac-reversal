# Devirtualized pseudocode — chain driver_140472b51

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140472b51` |
| seed | `0x8f2d3a95f0ce323b` |
| insns_emulated | `4000` |
| expected_insns | `1374` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259d0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1328 |
| raw mem_writes | 6401 |
| stmts after lifting | 2755 |
| constant-only writes before fold | 1286 |
| constant-only writes after fold  | 1286 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 756 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259d2
```

## CSE common sub-expressions

```
    t1 = (v3195 + v3176)
    t2 = (v3216 + v3176)
    t3 = concat(v3866, v3867, v3868, v3869, v3870, v3871, v3872, v4019)
    t4 = (v3328 - v4133)
    t5 = (v4203 - v4150)
    t6 = (v4211 + v4227)
    t7 = -(v4227)
    t8 = (v4327 ^ v4325)
    t9 = (v4329 * v4325)
   t10 = (v4340 >> 0x3c)
   t11 = (v4349 >> 0x20)
   t12 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
   t13 = (v4358 ^ v4336)
   t14 = (v4374 ^ v4372)
   t15 = (v4376 * v4372)
   t16 = (v4387 >> 0x3c)
   t17 = (v4396 >> 0x20)
   t18 = (v4398 >> (zext<64>(extract<7:0>(v4389)) & 0x3f))
   t19 = (v4365 * v4325)
   t20 = (v4405 ^ v4383)
   t21 = (v4416 * v4372)
   t22 = (v4412 ^ v4423)
   t23 = concat(0x0, ((v4451 == 1) ? 0x1 : 0x0))
   t24 = (v4457 ^ v4455)
   t25 = (v4470 * v4455)
   t26 = (v4481 >> 0x3c)
   t27 = (v4490 >> 0x20)
   t28 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t29 = (v4499 ^ v4477)
   t30 = (v4506 * v4455)
   t31 = (v4513 ^ v4434)
   t32 = concat(0x0, ((v4543 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4549)
   t34 = (v4282 ^ v4566)
   t35 = (v4568 * v4566)
   t36 = (v4579 >> 0x3c)
   t37 = (v4588 >> 0x20)
   t38 = (v4590 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
   t39 = (v4597 ^ v4575)
   t40 = (v4604 * v4566)
   t41 = (v4611 ^ v4434)
   t42 = concat(0x0, ((v4637 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4688)
   t44 = (v4317 * v4689)
   t45 = (v4678 + v4707)
   t46 = (v4719 + v4735)
   t47 = -(v4735)
   t48 = (v5046 - v5065)
   t49 = (v5075 + v5065)
   t50 = (v5148 * v5204)
   t51 = (v5196 + v5206)
   t52 = (v5239 - v5235)
   t53 = (v5255 + v5247)
   t54 = (v5273 + v5235)
   t55 = (v5281 + v5289)
   t56 = zext<?>(v5303)
   t57 = zext<?>(v5306)
   t58 = zext<?>(v5314)
   t59 = zext<?>(v5317)
   t60 = (v5325 >> 0x1d)
   t61 = zext<?>(v5334)
   t62 = zext<?>(v5337)
   t63 = zext<?>(v5353)
   t64 = zext<?>(v5362)
   t65 = (v5354 << 0x1d)
   t66 = (v5318 | v5370)
   t67 = (v5384 >> 0x3a)
   t68 = concat(extract<63:8>(v5386), (extract<7:0>(v5386) + zext<?>(v5395)))
   t69 = (v5377 & v5424)
   t70 = zext<?>(v5434)
   t71 = (v5435 << 0x3a)
   t72 = (v5426 | v5437)
   t73 = (v4796 - v5444)
   t74 = (v5462 + v5609)
   t75 = (v5472 + v5609)
   t76 = (v5444 + v5633)
   t77 = (v5625 - v5633)
   t78 = (v5653 + v5645)
   t79 = (v5501 * v5204)
   t80 = (v5655 + v5665)
   t81 = (v5688 - v5637)
   t82 = (v5690 + v5679)
   t83 = (v5637 + v5708)
   t84 = (v5698 - v5708)
   t85 = (v5728 + v5720)
   t86 = (v5748 * v5663)
   t87 = (v5762 + v5756)
   t88 = (v5593 - v5778)
   t89 = (v5790 + v5782)
   t90 = (v5601 + v5778)
   t91 = (v5800 + v5808)
   t92 = (v6613 ^ v6609)
   t93 = (v6615 * v6609)
   t94 = (v6626 >> 0x3c)
   t95 = (v6635 >> 0x20)
   t96 = (v6637 >> (zext<64>(extract<7:0>(v6628)) & 0x3f))
   t97 = (v6644 ^ v6622)
   t98 = (v6660 ^ v6658)
   t99 = (v6662 * v6658)
  t100 = (v6673 >> 0x3c)
  t101 = (v6682 >> 0x20)
  t102 = (v6684 >> (zext<64>(extract<7:0>(v6675)) & 0x3f))
  t103 = (v6651 * v6609)
  t104 = (v6691 ^ v6669)
  t105 = (v6702 * v6658)
  t106 = (v6709 ^ v6698)
  t107 = (v6722 ^ v6720)
  t108 = (v6724 * v6720)
  t109 = (v6735 >> 0x3c)
  t110 = (v6744 >> 0x20)
  t111 = (v6746 >> (zext<64>(extract<7:0>(v6737)) & 0x3f))
  t112 = (v6760 ^ v6713)
  t113 = (v6753 ^ v6731)
  t114 = (v6769 * v6720)
  t115 = (v6776 ^ v6698)
  t116 = (v6787 ^ v6780)
  t117 = (v6789 | v6762)
  t118 = (v6805 ^ v6803)
  t119 = (v6807 * v6803)
  t120 = (v6818 >> 0x3c)
  t121 = (v6827 >> 0x20)
  t122 = (v6829 >> (zext<64>(extract<7:0>(v6820)) & 0x3f))
  t123 = (v6836 ^ v6814)
  t124 = (v6843 * v6803)
  t125 = (v6850 ^ v6698)
  t126 = (v6861 ^ v6854)
  t127 = (v6863 | v6796)
  t128 = concat(0x0, ((v6900 == 1) ? 0x1 : 0x0))
  t129 = (v6908 ^ v6906)
  t130 = (v6910 * v6906)
  t131 = (v6921 >> 0x3c)
  t132 = (v6930 >> 0x20)
  t133 = (v6932 >> (zext<64>(extract<7:0>(v6923)) & 0x3f))
  t134 = zext<?>(v6946)
  t135 = (v6939 ^ v6917)
  t136 = (v6965 * v6906)
  t137 = (v6972 ^ v6698)
  t138 = (v6976 - v6983)
  t139 = (v6999 + v6991)
  t140 = (v7001 * v6947)
  t141 = (v7009 + v6983)
  t142 = (v7023 ^ v7021)
  t143 = (v7025 * v7021)
  t144 = (v7036 >> 0x3c)
  t145 = (v7045 >> 0x20)
  t146 = (v7047 >> (zext<64>(extract<7:0>(v7038)) & 0x3f))
  t147 = (v7054 ^ v7032)
  t148 = (v7070 ^ v7068)
  t149 = (v7072 * v7068)
  t150 = (v7083 >> 0x3c)
  t151 = (v7092 >> 0x20)
  t152 = (v7094 >> (zext<64>(extract<7:0>(v7085)) & 0x3f))
  t153 = (v7061 * v7021)
  t154 = (v7101 ^ v7079)
  t155 = (v7112 * v7068)
  t156 = (v7108 ^ v7119)
  t157 = (v7132 ^ v7130)
  t158 = (v7134 * v7130)
  t159 = (v7145 >> 0x3c)
  t160 = (v7154 >> 0x20)
  t161 = (v7156 >> (zext<64>(extract<7:0>(v7147)) & 0x3f))
  t162 = (v7170 ^ v7123)
  t163 = (v7163 ^ v7141)
  t164 = (v7179 * v7130)
  t165 = (v7186 ^ v7119)
  t166 = (v7197 ^ v7190)
  t167 = (v7199 | v7172)
  t168 = (v7215 ^ v7213)
  t169 = (v7217 * v7213)
  t170 = (v7228 >> 0x3c)
  t171 = (v7237 >> 0x20)
  t172 = (v7239 >> (zext<64>(extract<7:0>(v7230)) & 0x3f))
  t173 = (v7246 ^ v7224)
  t174 = (v7253 * v7213)
  t175 = (v7260 ^ v7119)
  t176 = (v7271 ^ v7264)
  t177 = (v7289 - v7013)
  t178 = (v7273 | v7206)
  t179 = concat(0x0, ((v7321 == 0) ? 0x1 : 0x0))
  t180 = zext<?>(v7327)
  t181 = zext<?>(v7335)
  t182 = (v7347 ^ v7345)
  t183 = (v7349 * v7345)
  t184 = (v7360 >> 0x3c)
  t185 = (v7369 >> 0x20)
  t186 = (v7371 >> (zext<64>(extract<7:0>(v7362)) & 0x3f))
  t187 = zext<?>(v7385)
  t188 = (v7378 ^ v7356)
  t189 = (v7406 * v7345)
  t190 = (v7413 ^ v4434)
  t191 = (v7435 - v7013)
  t192 = (v7437 - v7312)
  t193 = (v7457 ^ v7453)
  t194 = (v7459 * v7453)
  t195 = (v7470 >> 0x3c)
  t196 = (v7479 >> 0x20)
  t197 = (v7481 >> (zext<64>(extract<7:0>(v7472)) & 0x3f))
  t198 = (v7495 + v7445)
  t199 = (v7488 ^ v7466)
  t200 = (v7505 * v7453)
  t201 = (v7518 ^ v7516)
  t202 = (v7520 * v7516)
  t203 = (v7531 >> 0x3c)
  t204 = (v7540 >> 0x20)
  t205 = (v7542 >> (zext<64>(extract<7:0>(v7533)) & 0x3f))
  t206 = (v7549 ^ v7527)
  t207 = (v7556 * v7516)
  t208 = (v7512 ^ v7563)
  t209 = (v7574 ^ v7567)
  t210 = (v7585 ^ v7583)
  t211 = (v7587 * v7583)
  t212 = (v7598 >> 0x3c)
  t213 = (v7607 >> 0x20)
  t214 = (v7609 >> (zext<64>(extract<7:0>(v7600)) & 0x3f))
  t215 = (v7616 ^ v7594)
  t216 = (v7623 * v7583)
  t217 = (v7630 ^ v7563)
  t218 = (v7641 ^ v7634)
  t219 = (v7497 * v7393)
  t220 = (v7312 + v7650)
  t221 = (v7665 + v7013)
  t222 = (v7675 - v7667)
  t223 = (v7643 | v7576)
  t224 = concat(extract<63:8>(v7576), ((v7707 == 1) ? 0x1 : 0x0))
  t225 = (v7713 ^ v7711)
  t226 = (v7715 * v7711)
  t227 = (v7726 >> 0x3c)
  t228 = (v7735 >> 0x20)
  t229 = (v7737 >> (zext<64>(extract<7:0>(v7728)) & 0x3f))
  t230 = concat(extract<63:8>(v7576), (((v7707 == 1) ? 0x1 : 0x0) & 0x1))
  t231 = (v7744 ^ v7722)
  t232 = (v7758 * v7711)
  t233 = (v7765 ^ v7563)
  t234 = concat(0x0, ((v7791 == 1) ? 0x1 : 0x0))
  t235 = (v7455 ^ v7797)
  t236 = (v7799 * v7797)
  t237 = (v7810 >> 0x3c)
  t238 = (v7819 >> 0x20)
  t239 = (v7821 >> (zext<64>(extract<7:0>(v7812)) & 0x3f))
  t240 = zext<?>(v7836)
  t241 = zext<?>(v7839)
  t242 = (v7828 ^ v7806)
  t243 = (v7847 * v7797)
  t244 = (v7854 ^ v7563)
  t245 = (v7876 - v7013)
  t246 = (v7878 - v7312)
  t247 = (v7886 - v7650)
  t248 = (v7894 - v7698)
  t249 = (v7910 + v7902)
  t250 = (v7667 + v3237)
  t251 = (v7920 + v7698)
  t252 = (v7936 + v7928)
  t253 = (v7912 * v7840)
  t254 = (v7938 + v7946)
  t255 = -(v7975)
  t256 = (v7985 + v7975)
  t257 = (v7997 - v7989)
  t258 = (v8007 * v8009)
  t259 = (v8032 >> 0x34)
  t260 = (v7989 + v8011)
  t261 = (v8034 - v8069)
  t262 = -(v8069)
  t263 = (v8011 + v8089)
  t264 = (v8079 - v8089)
  t265 = (v7999 - v8093)
  t266 = (v8093 + v7989)
  t267 = (v8127 * v8109)
  t268 = (v8101 - v8131)
  t269 = (v8129 - v8131)
  t270 = (v8117 + v8131)
  t271 = (v8143 - v8161)
  t272 = (v8151 + v8161)
  t273 = (v8165 * v7950)
  t274 = (v8173 + v8181)
  t275 = (v8204 * v8208)
  t276 = (v8216 - v8210)
  t277 = (v8210 + v8228)
  t278 = (v8218 + v8240)
  t279 = (v8242 - v8228)
  t280 = (v8208 - v8232)
  t281 = (v8289 * v8279)
  t282 = (v8250 - v8291)
  t283 = (v8279 - v8291)
  t284 = (v8232 + v8260)
  t285 = (v8311 + v8291)
  t286 = (v8333 - v8329)
  t287 = (v8319 + v8329)
  t288 = (v8335 * v7950)
  t289 = (v8343 + v8362)
  t290 = (v8396 - v8394)
  t291 = (v7950 | v8327)
  t292 = (v8424 | v8125)
  t293 = (v8431 * v8398)
  t294 = (v8446 | v8448)
  t295 = (v8444 + v8448)
  t296 = (v8457 - v8450)
  t297 = (v8442 + v8394)
  t298 = (v8490 * v8492)
  t299 = (v8500 & v8498)
  t300 = (v8461 & v8498)
  t301 = (v8516 >> 0x2a)
  t302 = (v8459 >> 0x2a)
  t303 = zext<?>(v8534)
  t304 = zext<?>(v8537)
  t305 = zext<?>(v8553)
  t306 = (v8463 & v8498)
  t307 = zext<?>(v8577)
  t308 = (v8578 << 0x2a)
  t309 = (v8214 - v8494)
  t310 = (v8562 + v8593)
  t311 = (v8612 + v8586)
  t312 = (v8632 - v8494)
  t313 = (v8634 - v8628)
  t314 = zext<?>(v8665)
  t315 = zext<?>(v8673)
  t316 = (v8287 * v8642)
  t317 = zext<?>(v8705)
  t318 = zext<?>(v8708)
  t319 = zext<?>(v8716)
  t320 = (v8731 >> 0x19)
  t321 = zext<?>(v8740)
  t322 = zext<?>(v8743)
  t323 = zext<?>(v8760)
  t324 = zext<?>(v8763)
  t325 = concat(0x0, (((~(v8797) & ~(v8801)) == 1) ? 0x1 : 0x0))
  t326 = zext<?>(v8805)
  t327 = zext<?>(v8825)
  t328 = zext<?>(v8841)
  t329 = zext<?>(v8850)
  t330 = (v8842 << 0x19)
  t331 = (v8518 >> 0x32)
  t332 = zext<?>(v8901)
  t333 = concat(0x0, (((~(v8997) & ~(v9001)) == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v9057)
  t335 = zext<?>(v9060)
  t336 = zext<?>(v9069)
  t337 = concat(0x0, ((v9090 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v9094)
  t339 = zext<?>(v9102)
  t340 = zext<?>(v9110)
  t341 = zext<?>(v9119)
  t342 = zext<?>(v9136)
  t343 = (v9145 & v8865)
  t344 = (v9154 - v9156)
  t345 = (v9158 + v9147)
  t346 = (v9137 << 0x32)
  t347 = (v9166 - v8628)
  t348 = (v9181 + v9174)
  t349 = (v8494 + v8260)
  t350 = (v9197 + v8628)
  t351 = (v9213 - v9156)
  t352 = (v9205 + v9156)
  t353 = (v9215 - v9231)
  t354 = (v9223 + v9231)
  t355 = (v9235 * v7950)
  t356 = (v9243 + v9251)
  t357 = (v9276 - v9274)
  t358 = (v9288 + v9274)
  t359 = (v9346 - v9338)
  t360 = (v9356 * v9358)
  t361 = (v9374 * v9358)
  t362 = (v9358 | v9386)
  t363 = -(v9292)
  t364 = (v9388 * v9403)
  t365 = (v9415 - v9411)
  t366 = (v9423 * v9431)
  t367 = (v9403 - v9411)
  t368 = (v9437 - v9433)
  t369 = (v9445 * v8406)
  t370 = (v9411 + v9292)
  t371 = (v9457 + v9433)
  t372 = (v9465 + v9453)
  t373 = (v9494 + v9360)
  t374 = -(v9496)
  t375 = (v9360 + v9512)
  t376 = (v9348 - v9516)
  t377 = (v9516 + v9338)
  t378 = (v9536 - v9360)
  t379 = (v9544 - v9512)
  t380 = (v9364 - v9382)
  t381 = (v9570 + v9562)
  t382 = (v9562 - v9580)
  t383 = (v9592 + v9584)
  t384 = (v9594 * v9431)
  t385 = (v9431 * v9518)
  t386 = (v9526 + v9606)
  t387 = (v9560 - v9606)
  t388 = (v9518 - v9606)
  t389 = (v9610 + v9636)
  t390 = (v9648 - v9636)
  t391 = (v9650 * v9658)
  t392 = (v9660 + v9640)
  t393 = (v9685 - v9683)
  t394 = (v9695 + v9687)
  t395 = (v9683 + v3237)
  t396 = (v9715 + v9713)
  t397 = (v9697 * v9658)
  t398 = (v9717 + v9725)
  t399 = (v9584 - v9602)
  t400 = (v9762 + v9754)
  t401 = (v9754 - v9772)
  t402 = (v9784 + v9776)
  t403 = (v9786 * v9658)
  t404 = (v9806 + v9382)
  t405 = (v9814 + v9580)
  t406 = (v9822 + v9602)
  t407 = (v9830 + v9772)
  t408 = (v9838 + v9794)
  t409 = (v9854 + v9846)
  t410 = (v9856 + v7952)
  t411 = (v10040 * v10038)
  t412 = (v10046 >> 0x20)
  t413 = (v10055 >> 0x3c)
  t414 = (v10048 >> (zext<64>(extract<7:0>(v10057)) & 0x3f))
  t415 = (v10064 ^ v10042)
  t416 = (v10073 * v10038)
  t417 = (v10080 ^ v10034)
  t418 = (v10036 << 0x30)
  t419 = (v10091 | v9930)
  t420 = (v10105 * v10084)
  t421 = -(v10107)
  t422 = (v10123 * v10084)
  t423 = (v10129 ^ v10034)
  t424 = (v10131 ^ v10125)
  t425 = (v10145 * v10084)
  t426 = (v10151 - v10147)
  t427 = extract<63:56>(v2048)
  t428 = extract<55:48>(v2048)
  t429 = extract<47:40>(v2048)
  t430 = extract<39:32>(v2048)
  t431 = extract<31:24>(v2048)
  t432 = extract<23:16>(v2048)
  t433 = extract<15:8>(v2048)
  t434 = extract<63:56>(v2050)
  t435 = extract<55:48>(v2050)
  t436 = extract<47:40>(v2050)
  t437 = extract<39:32>(v2050)
  t438 = extract<31:24>(v2050)
  t439 = extract<23:16>(v2050)
  t440 = extract<15:8>(v2050)
  t441 = extract<63:56>(v2054)
  t442 = extract<55:48>(v2054)
  t443 = extract<47:40>(v2054)
  t444 = extract<39:32>(v2054)
  t445 = extract<31:24>(v2054)
  t446 = extract<23:16>(v2054)
  t447 = extract<15:8>(v2054)
  t448 = extract<63:56>(v2058)
  t449 = extract<55:48>(v2058)
  t450 = extract<47:40>(v2058)
  t451 = extract<39:32>(v2058)
  t452 = extract<31:24>(v2058)
  t453 = extract<23:16>(v2058)
  t454 = extract<15:8>(v2058)
  t455 = extract<63:56>(v2056)
  t456 = extract<55:48>(v2056)
  t457 = extract<47:40>(v2056)
  t458 = extract<39:32>(v2056)
  t459 = extract<31:24>(v2056)
  t460 = extract<23:16>(v2056)
  t461 = extract<15:8>(v2056)
  t462 = extract<63:56>(v2051)
  t463 = extract<55:48>(v2051)
  t464 = extract<47:40>(v2051)
  t465 = extract<39:32>(v2051)
  t466 = extract<31:24>(v2051)
  t467 = extract<23:16>(v2051)
  t468 = extract<15:8>(v2051)
  t469 = extract<63:56>(v2053)
  t470 = extract<55:48>(v2053)
  t471 = extract<47:40>(v2053)
  t472 = extract<39:32>(v2053)
  t473 = extract<31:24>(v2053)
  t474 = extract<23:16>(v2053)
  t475 = extract<15:8>(v2053)
  t476 = extract<63:56>(v2055)
  t477 = extract<55:48>(v2055)
  t478 = extract<47:40>(v2055)
  t479 = extract<39:32>(v2055)
  t480 = extract<31:24>(v2055)
  t481 = extract<23:16>(v2055)
  t482 = extract<15:8>(v2055)
  t483 = extract<63:56>(v2057)
  t484 = extract<55:48>(v2057)
  t485 = extract<47:40>(v2057)
  t486 = extract<39:32>(v2057)
  t487 = extract<31:24>(v2057)
  t488 = extract<23:16>(v2057)
  t489 = extract<15:8>(v2057)
  t490 = extract<63:56>(v2403)
  t491 = extract<55:48>(v2403)
  t492 = extract<47:40>(v2403)
  t493 = extract<39:32>(v2403)
  t494 = extract<31:24>(v2403)
  t495 = extract<23:16>(v2403)
  t496 = extract<15:8>(v2403)
  t497 = extract<63:56>(v2059)
  t498 = extract<55:48>(v2059)
  t499 = extract<47:40>(v2059)
  t500 = extract<39:32>(v2059)
  t501 = extract<31:24>(v2059)
  t502 = extract<23:16>(v2059)
  t503 = extract<15:8>(v2059)
  t504 = extract<63:56>(v2049)
  t505 = extract<55:48>(v2049)
  t506 = extract<47:40>(v2049)
  t507 = extract<39:32>(v2049)
  t508 = extract<31:24>(v2049)
  t509 = extract<23:16>(v2049)
  t510 = extract<15:8>(v2049)
  t511 = extract<63:56>(v3197)
  t512 = extract<55:48>(v3197)
  t513 = extract<47:40>(v3197)
  t514 = extract<39:32>(v3197)
  t515 = extract<31:24>(v3197)
  t516 = extract<23:16>(v3197)
  t517 = extract<15:8>(v3197)
  t518 = extract<63:56>(v3218)
  t519 = extract<55:48>(v3218)
  t520 = extract<47:40>(v3218)
  t521 = extract<39:32>(v3218)
  t522 = extract<31:24>(v3218)
  t523 = extract<23:16>(v3218)
  t524 = extract<15:8>(v3218)
  t525 = extract<63:56>(v3250)
  t526 = extract<55:48>(v3250)
  t527 = extract<47:40>(v3250)
  t528 = extract<39:32>(v3250)
  t529 = extract<31:24>(v3250)
  t530 = extract<23:16>(v3250)
  t531 = extract<15:8>(v3250)
  t532 = extract<63:56>(v3263)
  t533 = extract<55:48>(v3263)
  t534 = extract<47:40>(v3263)
  t535 = extract<39:32>(v3263)
  t536 = extract<31:24>(v3263)
  t537 = extract<23:16>(v3263)
  t538 = extract<15:8>(v3263)
  t539 = extract<63:56>(v3276)
  t540 = extract<55:48>(v3276)
  t541 = extract<47:40>(v3276)
  t542 = extract<39:32>(v3276)
  t543 = extract<31:24>(v3276)
  t544 = extract<23:16>(v3276)
  t545 = extract<15:8>(v3276)
  t546 = extract<63:56>(v3330)
  t547 = extract<55:48>(v3330)
  t548 = extract<47:40>(v3330)
  t549 = extract<39:32>(v3330)
  t550 = extract<31:24>(v3330)
  t551 = extract<23:16>(v3330)
  t552 = extract<15:8>(v3330)
  t553 = extract<63:56>(v3343)
  t554 = extract<55:48>(v3343)
  t555 = extract<47:40>(v3343)
  t556 = extract<39:32>(v3343)
  t557 = extract<31:24>(v3343)
  t558 = extract<23:16>(v3343)
  t559 = extract<15:8>(v3343)
  t560 = extract<63:56>(v3356)
  t561 = extract<55:48>(v3356)
  t562 = extract<47:40>(v3356)
  t563 = extract<39:32>(v3356)
  t564 = extract<31:24>(v3356)
  t565 = extract<23:16>(v3356)
  t566 = extract<15:8>(v3356)
  t567 = extract<63:56>(v3863)
  t568 = extract<55:48>(v3863)
  t569 = extract<47:40>(v3863)
  t570 = extract<39:32>(v3863)
  t571 = extract<31:24>(v3863)
  t572 = extract<23:16>(v3863)
  t573 = extract<15:8>(v3863)
  t574 = (v4427 - v4436)
  t575 = extract<63:56>(v4434)
  t576 = extract<55:48>(v4434)
  t577 = extract<47:40>(v4434)
  t578 = extract<39:32>(v4434)
  t579 = extract<31:24>(v4434)
  t580 = extract<23:16>(v4434)
  t581 = extract<15:8>(v4434)
  t582 = (v4517 - v4535)
  t583 = (extract<31:0>(v4547) & extract<31:0>(v4453))
  t584 = extract<31:24>(v4549)
  t585 = extract<23:16>(v4549)
  t586 = extract<15:8>(v4549)
  t587 = (v4615 - v4622)
  t588 = extract<31:0>(v4639)
  t589 = (v4549 & extract<31:0>(v4639))
  t590 = extract<63:56>(v4689)
  t591 = extract<55:48>(v4689)
  t592 = extract<47:40>(v4689)
  t593 = extract<39:32>(v4689)
  t594 = extract<31:24>(v4688)
  t595 = extract<23:16>(v4688)
  t596 = extract<15:8>(v4688)
  t597 = extract<63:56>(v5079)
  t598 = extract<55:48>(v5079)
  t599 = extract<47:40>(v5079)
  t600 = extract<39:32>(v5079)
  t601 = extract<31:24>(v5079)
  t602 = extract<23:16>(v5079)
  t603 = extract<15:8>(v5079)
  t604 = extract<31:0>(v5301)
  t605 = (v5303 & 0x1fffffff)
  t606 = extract<31:0>((0x20 + v5301))
  t607 = (v5314 & 0x1fffffff)
  t608 = extract<31:0>(v5327)
  t609 = (v5334 & 0x1fffffff)
  t610 = (v5317 - v5306)
  t611 = (extract<31:0>(v5327) + zext<?>(v5347))
  t612 = (0x1fffffff & v5353)
  t613 = (v5362 - v5337)
  t614 = (extract<7:0>(v5386) + zext<?>(v5395))
  t615 = zext<?>(v5433)
  t616 = extract<63:56>(v5814)
  t617 = extract<55:48>(v5814)
  t618 = extract<47:40>(v5814)
  t619 = extract<39:32>(v5814)
  t620 = extract<31:24>(v5814)
  t621 = extract<23:16>(v5814)
  t622 = extract<15:8>(v5814)
  t623 = (extract<31:0>(v6904) & 0x1)
  t624 = extract<63:56>(v6947)
  t625 = extract<55:48>(v6947)
  t626 = extract<47:40>(v6947)
  t627 = extract<39:32>(v6947)
  t628 = extract<31:24>(v6946)
  t629 = extract<23:16>(v6946)
  t630 = extract<15:8>(v6946)
  t631 = (extract<31:0>(v7325) & 0x1)
  t632 = (v7327 & extract<31:0>(v4639))
  t633 = (v7335 & v4549)
  t634 = extract<63:56>(v7386)
  t635 = extract<55:48>(v7386)
  t636 = extract<47:40>(v7386)
  t637 = extract<39:32>(v7386)
  t638 = extract<31:24>(v7385)
  t639 = extract<23:16>(v7385)
  t640 = extract<15:8>(v7385)
  t641 = extract<63:56>(v7417)
  t642 = extract<55:48>(v7417)
  t643 = extract<47:40>(v7417)
  t644 = extract<39:32>(v7417)
  t645 = extract<31:24>(v7417)
  t646 = extract<23:16>(v7417)
  t647 = extract<15:8>(v7417)
  t648 = (v7769 - v7776)
  t649 = (((v7707 == 1) ? 0x1 : 0x0) & 0x1)
  t650 = zext<?>(v7835)
  t651 = (extract<31:0>(v7795) & v7836)
  t652 = extract<63:56>(v7858)
  t653 = extract<55:48>(v7858)
  t654 = extract<47:40>(v7858)
  t655 = extract<39:32>(v7858)
  t656 = extract<31:24>(v7858)
  t657 = extract<23:16>(v7858)
  t658 = extract<15:8>(v7858)
  t659 = extract<63:56>(v7952)
  t660 = extract<55:48>(v7952)
  t661 = extract<47:40>(v7952)
  t662 = extract<39:32>(v7952)
  t663 = extract<31:24>(v7952)
  t664 = extract<23:16>(v7952)
  t665 = extract<15:8>(v7952)
  t666 = extract<63:56>(v8185)
  t667 = extract<55:48>(v8185)
  t668 = extract<47:40>(v8185)
  t669 = extract<39:32>(v8185)
  t670 = extract<31:24>(v8185)
  t671 = extract<23:16>(v8185)
  t672 = extract<15:8>(v8185)
  t673 = extract<63:56>(v7950)
  t674 = extract<55:48>(v7950)
  t675 = extract<47:40>(v7950)
  t676 = extract<39:32>(v7950)
  t677 = extract<31:24>(v7839)
  t678 = extract<23:16>(v7839)
  t679 = extract<15:8>(v7839)
  t680 = extract<63:56>(v8406)
  t681 = extract<55:48>(v8406)
  t682 = extract<47:40>(v8406)
  t683 = extract<39:32>(v8406)
  t684 = extract<31:24>(v8406)
  t685 = extract<23:16>(v8406)
  t686 = extract<15:8>(v8406)
  t687 = extract<63:56>(v8471)
  t688 = extract<55:48>(v8471)
  t689 = extract<47:40>(v8471)
  t690 = extract<39:32>(v8471)
  t691 = extract<31:24>(v8471)
  t692 = extract<23:16>(v8471)
  t693 = extract<15:8>(v8471)
  t694 = extract<31:0>(v8527)
  t695 = (v8534 | extract<31:0>(v8520))
  t696 = (v8509 - v8502)
  t697 = ((extract<31:0>(v8527) + extract<31:0>(v8520)) + zext<?>(v8547))
  t698 = (v8509 - v8562)
  t699 = (v8553 - (v8537 + zext<?>(v8571)))
  t700 = extract<63:56>(v8593)
  t701 = extract<55:48>(v8593)
  t702 = extract<47:40>(v8593)
  t703 = extract<39:32>(v8593)
  t704 = extract<31:24>(v8593)
  t705 = extract<23:16>(v8593)
  t706 = extract<15:8>(v8593)
  t707 = extract<63:56>(v8642)
  t708 = extract<55:48>(v8642)
  t709 = extract<47:40>(v8642)
  t710 = extract<39:32>(v8642)
  t711 = extract<31:24>(v8642)
  t712 = extract<23:16>(v8642)
  t713 = extract<15:8>(v8642)
  t714 = extract<31:0>(v8518)
  t715 = extract<63:56>(v8688)
  t716 = extract<55:48>(v8688)
  t717 = extract<47:40>(v8688)
  t718 = extract<39:32>(v8688)
  t719 = extract<31:24>(v8688)
  t720 = extract<23:16>(v8688)
  t721 = extract<15:8>(v8688)
  t722 = (v8705 & 0x1ffffff)
  t723 = (v8673 & 0x1ffffff)
  t724 = extract<31:0>(v8733)
  t725 = (v8740 & 0x1ffffff)
  t726 = -(v8716)
  t727 = extract<31:0>(v8803)
  t728 = (v8760 & 0x1ffffff)
  t729 = -(v8805)
  t730 = (0x1ffffff & v8841)
  t731 = extract<63:56>(v8881)
  t732 = extract<55:48>(v8881)
  t733 = extract<47:40>(v8881)
  t734 = extract<39:32>(v8881)
  t735 = extract<31:24>(v8881)
  t736 = extract<23:16>(v8881)
  t737 = extract<15:8>(v8881)
  t738 = extract<31:0>(v8881)
  t739 = (v8850 - v8825)
  t740 = extract<63:56>(v9005)
  t741 = extract<55:48>(v9005)
  t742 = extract<47:40>(v9005)
  t743 = extract<39:32>(v9005)
  t744 = extract<31:24>(v9005)
  t745 = extract<23:16>(v9005)
  t746 = extract<15:8>(v9005)
  t747 = extract<63:56>(v9018)
  t748 = extract<55:48>(v9018)
  t749 = extract<47:40>(v9018)
  t750 = extract<39:32>(v9018)
  t751 = extract<31:24>(v9018)
  t752 = extract<23:16>(v9018)
  t753 = extract<15:8>(v9018)
  t754 = extract<63:56>(v8366)
  t755 = extract<55:48>(v8366)
  t756 = extract<47:40>(v8366)
  t757 = extract<39:32>(v8366)
  t758 = extract<31:24>(v8366)
  t759 = extract<23:16>(v8366)
  t760 = extract<15:8>(v8366)
  t761 = extract<63:56>(v9042)
  t762 = extract<55:48>(v9042)
  t763 = extract<47:40>(v9042)
  t764 = extract<39:32>(v9042)
  t765 = extract<31:24>(v9042)
  t766 = extract<23:16>(v9042)
  t767 = extract<15:8>(v9042)
  t768 = (v8763 + v9057)
  t769 = -(v9060)
  t770 = (v9069 & 0x1ffffff)
  t771 = (extract<31:0>(v9092) & v9057)
  t772 = (v9094 | extract<31:0>(v9055))
  t773 = (v9102 + v8901)
  t774 = (v9119 - v9110)
  t775 = extract<63:56>(v9255)
  t776 = extract<55:48>(v9255)
  t777 = extract<47:40>(v9255)
  t778 = extract<39:32>(v9255)
  t779 = extract<31:24>(v9255)
  t780 = extract<23:16>(v9255)
  t781 = extract<15:8>(v9255)
  t782 = extract<63:56>(v9473)
  t783 = extract<55:48>(v9473)
  t784 = extract<47:40>(v9473)
  t785 = extract<39:32>(v9473)
  t786 = extract<31:24>(v9473)
  t787 = extract<23:16>(v9473)
  t788 = extract<15:8>(v9473)
  t789 = extract<63:56>(v9664)
  t790 = extract<55:48>(v9664)
  t791 = extract<47:40>(v9664)
  t792 = extract<39:32>(v9664)
  t793 = extract<31:24>(v9664)
  t794 = extract<23:16>(v9664)
  t795 = extract<15:8>(v9664)
  t796 = extract<63:56>(v9729)
  t797 = extract<55:48>(v9729)
  t798 = extract<47:40>(v9729)
  t799 = extract<39:32>(v9729)
  t800 = extract<31:24>(v9729)
  t801 = extract<23:16>(v9729)
  t802 = extract<15:8>(v9729)
  t803 = extract<63:56>(v9912)
  t804 = extract<55:48>(v9912)
  t805 = extract<47:40>(v9912)
  t806 = extract<39:32>(v9912)
  t807 = extract<31:24>(v9912)
  t808 = extract<23:16>(v9912)
  t809 = extract<15:8>(v9912)
  t810 = extract<63:56>(v9920)
  t811 = extract<55:48>(v9920)
  t812 = extract<47:40>(v9920)
  t813 = extract<39:32>(v9920)
  t814 = extract<31:24>(v9920)
  t815 = extract<23:16>(v9920)
  t816 = extract<15:8>(v9920)
  t817 = extract<63:56>(v9952)
  t818 = extract<55:48>(v9952)
  t819 = extract<47:40>(v9952)
  t820 = extract<39:32>(v9952)
  t821 = extract<31:24>(v9952)
  t822 = extract<23:16>(v9952)
  t823 = extract<15:8>(v9952)
  t824 = extract<63:56>(v9950)
  t825 = extract<55:48>(v9950)
  t826 = extract<47:40>(v9950)
  t827 = extract<39:32>(v9950)
  t828 = extract<31:24>(v9950)
  t829 = extract<23:16>(v9950)
  t830 = extract<15:8>(v9950)
  t831 = extract<7:0>(v10098)
  t832 = (0x2 * extract<7:0>(v10098))
  t833 = (0x3 * extract<7:0>(v10098))
  t834 = (0x4 * extract<7:0>(v10098))
  t835 = (0x5 * extract<7:0>(v10098))
  t836 = (0x6 * extract<7:0>(v10098))
  t837 = (0x7 * extract<7:0>(v10098))
  t838 = (0x8 * extract<7:0>(v10098))
  t839 = (0x9 * extract<7:0>(v10098))
  t840 = (0xa * extract<7:0>(v10098))
  t841 = (0xb * extract<7:0>(v10098))
  t842 = (0xc * extract<7:0>(v10098))
  t843 = (0xd * extract<7:0>(v10098))
  t844 = (0xe * extract<7:0>(v10098))
  t845 = (0xf * extract<7:0>(v10098))
  t846 = (0x10 * extract<7:0>(v10098))
  t847 = (0x11 * extract<7:0>(v10098))
  t848 = (0x12 * extract<7:0>(v10098))
  t849 = (0x13 * extract<7:0>(v10098))
  t850 = (0x14 * extract<7:0>(v10098))
  t851 = (0x15 * extract<7:0>(v10098))
  t852 = (0x16 * extract<7:0>(v10098))
  t853 = (0x17 * extract<7:0>(v10098))
  t854 = (0x18 * extract<7:0>(v10098))
  t855 = (0x19 * extract<7:0>(v10098))
  t856 = (0x1a * extract<7:0>(v10098))
  t857 = (0x1b * extract<7:0>(v10098))
  t858 = (0x1c * extract<7:0>(v10098))
  t859 = (0x1d * extract<7:0>(v10098))
  t860 = (0x1e * extract<7:0>(v10098))
  t861 = (0x1f * extract<7:0>(v10098))
  t862 = (0x20 * extract<7:0>(v10098))
  t863 = (0x21 * extract<7:0>(v10098))
  t864 = (0x22 * extract<7:0>(v10098))
  t865 = (0x23 * extract<7:0>(v10098))
  t866 = (0x24 * extract<7:0>(v10098))
  t867 = (0x25 * extract<7:0>(v10098))
  t868 = (0x26 * extract<7:0>(v10098))
  t869 = (0x27 * extract<7:0>(v10098))
  t870 = (0x28 * extract<7:0>(v10098))
  t871 = (0x29 * extract<7:0>(v10098))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140077fed: mov rax, qword ptr [r12]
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
    rax = t1;

    // 0x1404e58f6: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1404e58fe: add rax, rcx
    rax = t2;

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
    rcx = t3;

    // 0x1404e5b7f: mov rcx, qword ptr [rbp - 8]
    rcx = v2900;

    // 0x1404e5b90: or rax, rcx
    rax = v4126;

    // 0x1404e5b93: mov rcx, r15
    rcx = v3711;

    // 0x1404e5b99: imul r14, rcx
    r14 = v4142;

    // 0x1404e5bc7: sub r12, rax
    r12 = t4;

    // 0x1404e5bcd: sub r12, r14
    r12 = t5;

    // 0x1404e5bd0: imul r12, rdi
    r12 = v4219;

    // 0x1404e5bd4: mov r15, rdi
    r15 = v4201;

    // 0x1404e5bd7: add rax, r12
    rax = t6;

    // 0x1404e5bf0: sub rcx, r12
    rcx = t7;

    // 0x1404e5bf3: imul rcx, rdi
    rcx = v4268;

    // 0x1404e5bf7: mov r12, rdi
    r12 = v4258;

    // 0x1404e5bfa: mov rdx, qword ptr [rcx + rax]
    rdx = t3;

    // 0x1404e5c12: mov r14, qword ptr [rbp - 0x70]
    r14 = v3302;

    // 0x1404e5c19: mov rcx, r13
    rcx = v4297;

    // 0x1404e5c36: mov r9, rdx
    r9 = v4282;

    // 0x1404e5c39: xor r9, r10
    r9 = t8;

    // 0x1404e5c3c: imul r9, r10
    r9 = t9;

    // 0x1404e5c40: mov rcx, r9
    rcx = v4336;

    // 0x1404e5c43: shr rcx, 0x3c
    rcx = t10;

    // 0x1404e5c47: mov rdi, r9
    rdi = v4336;

    // 0x1404e5c4a: shr rdi, 0x20
    rdi = t11;

    // 0x1404e5c4e: shr rdi, cl
    rdi = t12;

    // 0x1404e5c51: xor rdi, r9
    rdi = t13;

    // 0x1404e5c5e: mov rax, rdx
    rax = v4282;

    // 0x1404e5c61: xor rax, r9
    rax = t14;

    // 0x1404e5c64: imul rax, r9
    rax = t15;

    // 0x1404e5c68: mov rcx, rax
    rcx = v4383;

    // 0x1404e5c6b: shr rcx, 0x3c
    rcx = t16;

    // 0x1404e5c6f: mov rbx, rax
    rbx = v4383;

    // 0x1404e5c72: shr rbx, 0x20
    rbx = t17;

    // 0x1404e5c76: shr rbx, cl
    rbx = t18;

    // 0x1404e5c79: imul rdi, r10
    rdi = t19;

    // 0x1404e5c7d: xor rbx, rax
    rbx = t20;

    // 0x1404e5c80: imul rbx, r9
    rbx = t21;

    // 0x1404e5c84: xor rdi, rbx
    rdi = t22;

    // 0x1404e5c87: mov rax, rbx
    rax = v4423;

    // 0x1404e5c99: sete bl
    rbx = t23;

    // 0x1404e5ca6: mov r9, rdx
    r9 = v4282;

    // 0x1404e5cad: xor r9, rdi
    r9 = t24;

    // 0x1404e5cb0: imul r9, rdi
    r9 = t25;

    // 0x1404e5cb4: mov rcx, r9
    rcx = v4477;

    // 0x1404e5cb7: shr rcx, 0x3c
    rcx = t26;

    // 0x1404e5cbb: mov r10, r9
    r10 = v4477;

    // 0x1404e5cbe: shr r10, 0x20
    r10 = t27;

    // 0x1404e5cc2: shr r10, cl
    r10 = t28;

    // 0x1404e5cc5: xor r10, r9
    r10 = t29;

    // 0x1404e5cc8: imul r10, rdi
    r10 = t30;

    // 0x1404e5ccc: xor r10, rax
    r10 = t31;

    // 0x1404e5ce5: sete cl
    rcx = t32;

    // 0x1404e5ce8: and ecx, ebx
    rcx = t33;

    // 0x1404e5cea: mov ebx, ecx
    rbx = t33;

    // 0x1404e5cf9: xor rdx, rdi
    rdx = t34;

    // 0x1404e5cfc: imul rdx, rdi
    rdx = t35;

    // 0x1404e5d00: mov rcx, rdx
    rcx = v4575;

    // 0x1404e5d03: shr rcx, 0x3c
    rcx = t36;

    // 0x1404e5d07: mov r10, rdx
    r10 = v4575;

    // 0x1404e5d0a: shr r10, 0x20
    r10 = t37;

    // 0x1404e5d0e: shr r10, cl
    r10 = t38;

    // 0x1404e5d11: xor r10, rdx
    r10 = t39;

    // 0x1404e5d14: imul r10, rdi
    r10 = t40;

    // 0x1404e5d18: xor r10, rax
    r10 = t41;

    // 0x1404e5d2a: sete al
    rax = t42;

    // 0x1404e5d33: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2971;

    // 0x1404e5d3d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3146;

    // 0x1404e5d54: mov esi, ebx
    rsi = t33;

    // 0x1404e5d56: and esi, eax
    rsi = t43;

    // 0x1404e5d5f: imul r8, rsi
    r8 = t44;

    // 0x1404e5d63: add rdi, r8
    rdi = t45;

    // 0x1404e5d6a: mov rax, rcx
    rax = v4666;

    // 0x1404e5d6d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3114;

    // 0x1404e5d74: mov rax, r15
    rax = v4231;

    // 0x1404e5d77: imul rdi, r15
    rdi = v4711;

    // 0x1404e5d7b: add rsi, rdi
    rsi = t46;

    // 0x1404e5d7e: sub rcx, rdi
    rcx = t47;

    // 0x1404e5d81: mov rbx, r12
    rbx = v4280;

    // 0x1404e5d88: imul rcx, r12
    rcx = v4747;

    // 0x1404e5d8c: mov r9, qword ptr [rcx + rsi]
    r9 = t3;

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

    // 0x1404e5e67: imul r9, rax
    r9 = v4995;

    // 0x1404e5e6b: mov rdx, rax
    rdx = v4733;

    // 0x1404e5e8d: mov rax, qword ptr [rbp - 0x68]
    rax = v3330;

    // 0x1404e5e91: sub rdi, rax
    rdi = t48;

    // 0x1404e5e94: imul rdi, r12
    rdi = v5067;

    // 0x1404e5e98: add rdi, rax
    rdi = t49;

    // 0x1404e5ed3: mov r15, r10
    r15 = v4951;

    // 0x1404e5ee6: imul rdi, r12
    rdi = v5119;

    // 0x1404e5eea: mov rax, r14
    rax = v4295;

    // 0x1404e5f06: mov r14, qword ptr [rbp - 0x88]
    r14 = v4689;

    // 0x1404e5f0d: imul r9, r14
    r9 = t50;

    // 0x1404e5f11: add r10, r9
    r10 = t51;

    // 0x1404e5f24: imul r10, rdx
    r10 = v5210;

    // 0x1404e5f2b: sub r8, r10
    r8 = t52;

    // 0x1404e5f38: add rax, r8
    rax = t53;

    // 0x1404e5f41: add rsi, r10
    rsi = t54;

    // 0x1404e5f44: imul rax, rbx
    rax = v5257;

    // 0x1404e5f48: add rsi, rax
    rsi = t55;

    // 0x1404e5f4b: mov r13, qword ptr [rbp - 0x28]
    r13 = v4282;

    // 0x1404e5f4f: mov edi, r13d
    rdi = t56;

    // 0x1404e5f52: and edi, r11d
    rdi = t57;

    // 0x1404e5f55: lea eax, [r13 + 0x20]
    rax = t58;

    // 0x1404e5f59: and eax, r11d
    rax = t59;

    // 0x1404e5f5c: mov r8, r13
    r8 = v5301;

    // 0x1404e5f5f: shr r8, 0x1d
    r8 = t60;

    // 0x1404e5f63: mov ebx, r8d
    rbx = t61;

    // 0x1404e5f66: and ebx, r11d
    rbx = t62;

    // 0x1404e5f6b: adc r8d, 0
    r8 = t63;

    // 0x1404e5f6f: and r11d, r8d
    r11 = t64;

    // 0x1404e5f72: shl r8, 0x1d
    r8 = t65;

    // 0x1404e5f76: or rax, r8
    rax = t66;

    // 0x1404e5f79: mov rdi, r13
    rdi = v5301;

    // 0x1404e5f7c: shr rdi, 0x3a
    rdi = t67;

    // 0x1404e5f83: adc dil, 0
    rdi = t68;

    // 0x1404e5fa3: and rax, rdx
    rax = t69;

    // 0x1404e5fa6: movzx esi, dil
    rsi = t70;

    // 0x1404e5faa: shl rsi, 0x3a
    rsi = t71;

    // 0x1404e5fae: or rax, rsi
    rax = t72;

    // 0x1404e5fe2: mov r9, rdx
    r9 = v5481;

    // 0x1404e601f: imul r11, r12
    r11 = v5537;

    // 0x1404e6023: mov rbx, r11
    rbx = v5545;

    // 0x1404e604f: sub rcx, rax
    rcx = t73;

    // 0x1404e6052: add rsi, rcx
    rsi = t74;

    // 0x1404e6055: add rdi, rcx
    rdi = t75;

    // 0x1404e6058: imul rsi, r12
    rsi = v5617;

    // 0x1404e605c: add rax, rsi
    rax = t76;

    // 0x1404e605f: sub rdi, rsi
    rdi = t77;

    // 0x1404e606c: add rsi, rdi
    rsi = t78;

    // 0x1404e606f: mov rcx, r14
    rcx = v5204;

    // 0x1404e6072: imul r8, r14
    r8 = t79;

    // 0x1404e6076: add rsi, r8
    rsi = t80;

    // 0x1404e6086: mov r14, qword ptr [rbp - 0x70]
    r14 = v3302;

    // 0x1404e608a: mov r8, r14
    r8 = v5686;

    // 0x1404e608d: sub r8, rax
    r8 = t81;

    // 0x1404e6090: add r8, rdi
    r8 = t82;

    // 0x1404e6093: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4733;

    // 0x1404e609a: imul rsi, r11
    rsi = v5669;

    // 0x1404e609e: add rax, rsi
    rax = t83;

    // 0x1404e60a1: sub r8, rsi
    r8 = t84;

    // 0x1404e60ae: add rsi, r8
    rsi = t85;

    // 0x1404e60b1: mov rdi, qword ptr [rbp - 8]
    rdi = v4280;

    // 0x1404e60b5: imul rsi, rdi
    rsi = v5730;

    // 0x1404e60ca: imul rax, rcx
    rax = t86;

    // 0x1404e60db: add rcx, rax
    rcx = t87;

    // 0x1404e60de: imul rcx, r11
    rcx = v5770;

    // 0x1404e60e2: sub r10, rcx
    r10 = t88;

    // 0x1404e60ef: add rax, r10
    rax = t89;

    // 0x1404e60f2: add rbx, rcx
    rbx = t90;

    // 0x1404e60f5: imul rax, rdi
    rax = v5792;

    // 0x1404e60f9: mov r10, rdi
    r10 = v5738;

    // 0x1404e60fc: add rbx, rax
    rbx = t91;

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

    // 0x1404e6212: imul rsi, r11
    rsi = v6152;

    // 0x1404e6229: imul rdx, r10
    rdx = v6215;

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
    rdi = t92;

    // 0x1404e6388: imul rdi, rsi
    rdi = t93;

    // 0x1404e638c: mov rcx, rdi
    rcx = v6622;

    // 0x1404e638f: shr rcx, 0x3c
    rcx = t94;

    // 0x1404e6393: mov rdx, rdi
    rdx = v6622;

    // 0x1404e6396: shr rdx, 0x20
    rdx = t95;

    // 0x1404e639a: shr rdx, cl
    rdx = t96;

    // 0x1404e639d: xor rdx, rdi
    rdx = t97;

    // 0x1404e63aa: mov r9, r14
    r9 = v6611;

    // 0x1404e63ad: xor r9, r8
    r9 = t98;

    // 0x1404e63b0: imul r9, r8
    r9 = t99;

    // 0x1404e63b4: mov rcx, r9
    rcx = v6669;

    // 0x1404e63b7: shr rcx, 0x3c
    rcx = t100;

    // 0x1404e63bb: mov rdi, r9
    rdi = v6669;

    // 0x1404e63be: shr rdi, 0x20
    rdi = t101;

    // 0x1404e63c2: shr rdi, cl
    rdi = t102;

    // 0x1404e63c5: imul rdx, rsi
    rdx = t103;

    // 0x1404e63c9: xor rdi, r9
    rdi = t104;

    // 0x1404e63cc: imul rdi, r8
    rdi = t105;

    // 0x1404e63d0: xor rdi, rdx
    rdi = t106;

    // 0x1404e63dd: mov r8, r14
    r8 = v6611;

    // 0x1404e63e0: xor r8, rsi
    r8 = t107;

    // 0x1404e63e3: imul r8, rsi
    r8 = t108;

    // 0x1404e63e7: mov rcx, r8
    rcx = v6731;

    // 0x1404e63ea: shr rcx, 0x3c
    rcx = t109;

    // 0x1404e63ee: mov r9, r8
    r9 = v6731;

    // 0x1404e63f1: shr r9, 0x20
    r9 = t110;

    // 0x1404e63f5: shr r9, cl
    r9 = t111;

    // 0x1404e6402: xor rcx, rdi
    rcx = t112;

    // 0x1404e6405: xor r9, r8
    r9 = t113;

    // 0x1404e6408: imul r9, rsi
    r9 = t114;

    // 0x1404e640c: xor r9, rdx
    r9 = t115;

    // 0x1404e6419: xor rdi, r9
    rdi = t116;

    // 0x1404e641c: or rdi, rcx
    rdi = t117;

    // 0x1404e6429: mov r8, r14
    r8 = v6611;

    // 0x1404e642c: xor r8, rsi
    r8 = t118;

    // 0x1404e642f: imul r8, rsi
    r8 = t119;

    // 0x1404e6433: mov rcx, r8
    rcx = v6814;

    // 0x1404e6436: shr rcx, 0x3c
    rcx = t120;

    // 0x1404e643a: mov r9, r8
    r9 = v6814;

    // 0x1404e643d: shr r9, 0x20
    r9 = t121;

    // 0x1404e6441: shr r9, cl
    r9 = t122;

    // 0x1404e6444: xor r9, r8
    r9 = t123;

    // 0x1404e6447: imul r9, rsi
    r9 = t124;

    // 0x1404e644b: xor r9, rdx
    r9 = t125;

    // 0x1404e6458: xor rcx, r9
    rcx = t126;

    // 0x1404e6469: sub rsi, rax
    rsi = v6874;

    // 0x1404e646c: imul rsi, qword ptr [rbp - 0xb8]
    rsi = v6876;

    // 0x1404e6477: or rcx, rdi
    rcx = t127;

    // 0x1404e647a: sete r8b
    r8 = t128;

    // 0x1404e647e: mov r10, r8
    r10 = v6902;

    // 0x1404e648b: mov r8, r14
    r8 = v6611;

    // 0x1404e648e: xor r8, rdi
    r8 = t129;

    // 0x1404e6491: imul r8, rdi
    r8 = t130;

    // 0x1404e6495: mov rcx, r8
    rcx = v6917;

    // 0x1404e6498: shr rcx, 0x3c
    rcx = t131;

    // 0x1404e649c: mov r9, r8
    r9 = v6917;

    // 0x1404e649f: shr r9, 0x20
    r9 = t132;

    // 0x1404e64a3: shr r9, cl
    r9 = t133;

    // 0x1404e64a6: and r10d, r12d
    r10 = t134;

    // 0x1404e64ad: xor r9, r8
    r9 = t135;

    // 0x1404e64b0: imul r9, rdi
    r9 = t136;

    // 0x1404e64b4: xor r9, rdx
    r9 = t137;

    // 0x1404e64b7: add rsi, rax
    rsi = v6884;

    // 0x1404e64ba: sub r9, rsi
    r9 = t138;

    // 0x1404e64c7: add r13, r9
    r13 = t139;

    // 0x1404e64ca: imul r13, r10
    r13 = t140;

    // 0x1404e64ce: add r13, rsi
    r13 = t141;

    // 0x1404e64db: mov rax, r14
    rax = v6611;

    // 0x1404e64de: xor rax, rsi
    rax = t142;

    // 0x1404e64e1: imul rax, rsi
    rax = t143;

    // 0x1404e64e5: mov rcx, rax
    rcx = v7032;

    // 0x1404e64e8: shr rcx, 0x3c
    rcx = t144;

    // 0x1404e64ec: mov rdx, rax
    rdx = v7032;

    // 0x1404e64ef: shr rdx, 0x20
    rdx = t145;

    // 0x1404e64f3: shr rdx, cl
    rdx = t146;

    // 0x1404e64f6: xor rdx, rax
    rdx = t147;

    // 0x1404e6503: mov r8, r14
    r8 = v6611;

    // 0x1404e6506: xor r8, rdi
    r8 = t148;

    // 0x1404e6509: imul r8, rdi
    r8 = t149;

    // 0x1404e650d: mov rcx, r8
    rcx = v7079;

    // 0x1404e6510: shr rcx, 0x3c
    rcx = t150;

    // 0x1404e6514: mov rax, r8
    rax = v7079;

    // 0x1404e6517: shr rax, 0x20
    rax = t151;

    // 0x1404e651b: shr rax, cl
    rax = t152;

    // 0x1404e651e: imul rdx, rsi
    rdx = t153;

    // 0x1404e6522: xor rax, r8
    rax = t154;

    // 0x1404e6525: imul rax, rdi
    rax = t155;

    // 0x1404e6529: xor rdx, rax
    rdx = t156;

    // 0x1404e6536: mov rdi, r14
    rdi = v6611;

    // 0x1404e6539: xor rdi, rsi
    rdi = t157;

    // 0x1404e653c: imul rdi, rsi
    rdi = t158;

    // 0x1404e6540: mov rcx, rdi
    rcx = v7141;

    // 0x1404e6543: shr rcx, 0x3c
    rcx = t159;

    // 0x1404e6547: mov r8, rdi
    r8 = v7141;

    // 0x1404e654a: shr r8, 0x20
    r8 = t160;

    // 0x1404e654e: shr r8, cl
    r8 = t161;

    // 0x1404e655b: xor rcx, rdx
    rcx = t162;

    // 0x1404e655e: xor r8, rdi
    r8 = t163;

    // 0x1404e6561: imul r8, rsi
    r8 = t164;

    // 0x1404e6565: xor r8, rax
    r8 = t165;

    // 0x1404e6572: xor rdx, r8
    rdx = t166;

    // 0x1404e6575: or rdx, rcx
    rdx = t167;

    // 0x1404e6582: mov rdi, r14
    rdi = v6611;

    // 0x1404e6585: xor rdi, rsi
    rdi = t168;

    // 0x1404e6588: imul rdi, rsi
    rdi = t169;

    // 0x1404e658c: mov rcx, rdi
    rcx = v7224;

    // 0x1404e658f: shr rcx, 0x3c
    rcx = t170;

    // 0x1404e6593: mov r8, rdi
    r8 = v7224;

    // 0x1404e6596: shr r8, 0x20
    r8 = t171;

    // 0x1404e659a: shr r8, cl
    r8 = t172;

    // 0x1404e659d: xor r8, rdi
    r8 = t173;

    // 0x1404e65a0: imul r8, rsi
    r8 = t174;

    // 0x1404e65a4: xor r8, rax
    r8 = t175;

    // 0x1404e65b1: xor rax, r8
    rax = t176;

    // 0x1404e65c4: sub r9, r13
    r9 = t177;

    // 0x1404e65ce: imul r9, rcx
    r9 = v7291;

    // 0x1404e65d2: or rax, rdx
    rax = t178;

    // 0x1404e65da: setne al
    rax = t179;

    // 0x1404e65dd: and eax, r11d
    rax = t180;

    // 0x1404e65e0: and eax, dword ptr [rbp - 0x78]
    rax = t181;

    // 0x1404e65e3: mov rdi, rax
    rdi = v7336;

    // 0x1404e65f0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4282;

    // 0x1404e65f4: xor rdx, rax
    rdx = t182;

    // 0x1404e65f7: imul rdx, rax
    rdx = t183;

    // 0x1404e65fb: mov rcx, rdx
    rcx = v7356;

    // 0x1404e65fe: shr rcx, 0x3c
    rcx = t184;

    // 0x1404e6602: mov rsi, rdx
    rsi = v7356;

    // 0x1404e6605: shr rsi, 0x20
    rsi = t185;

    // 0x1404e6609: shr rsi, cl
    rsi = t186;

    // 0x1404e660c: and edi, dword ptr [rbp - 0x10]
    rdi = t187;

    // 0x1404e660f: mov r11, rdi
    r11 = v7386;

    // 0x1404e6616: xor rsi, rdx
    rsi = t188;

    // 0x1404e6619: imul rsi, rax
    rsi = t189;

    // 0x1404e661d: xor rsi, qword ptr [rbp - 0x80]
    rsi = t190;

    // 0x1404e6625: mov rdx, rsi
    rdx = v7417;

    // 0x1404e6628: sub rdx, r13
    rdx = t191;

    // 0x1404e662b: sub rdx, r9
    rdx = t192;

    // 0x1404e6638: mov r14, qword ptr [rbp - 0x60]
    r14 = v3343;

    // 0x1404e663c: mov r8, r14
    r8 = v7455;

    // 0x1404e663f: xor r8, rdi
    r8 = t193;

    // 0x1404e6642: imul r8, rdi
    r8 = t194;

    // 0x1404e6646: mov rcx, r8
    rcx = v7466;

    // 0x1404e6649: shr rcx, 0x3c
    rcx = t195;

    // 0x1404e664d: mov rsi, r8
    rsi = v7466;

    // 0x1404e6650: shr rsi, 0x20
    rsi = t196;

    // 0x1404e6654: shr rsi, cl
    rsi = t197;

    // 0x1404e6661: add rax, rdx
    rax = t198;

    // 0x1404e6664: xor rsi, r8
    rsi = t199;

    // 0x1404e6667: imul rsi, rdi
    rsi = t200;

    // 0x1404e6675: mov rdi, r14
    rdi = v7455;

    // 0x1404e6678: xor rdi, rdx
    rdi = t201;

    // 0x1404e667b: imul rdi, rdx
    rdi = t202;

    // 0x1404e667f: mov rcx, rdi
    rcx = v7527;

    // 0x1404e6682: shr rcx, 0x3c
    rcx = t203;

    // 0x1404e6686: mov r8, rdi
    r8 = v7527;

    // 0x1404e6689: shr r8, 0x20
    r8 = t204;

    // 0x1404e668d: shr r8, cl
    r8 = t205;

    // 0x1404e6690: xor r8, rdi
    r8 = t206;

    // 0x1404e6693: imul r8, rdx
    r8 = t207;

    // 0x1404e6697: xor rsi, r8
    rsi = t208;

    // 0x1404e66a4: xor rdx, rsi
    rdx = t209;

    // 0x1404e66b1: mov rdi, r14
    rdi = v7455;

    // 0x1404e66b4: xor rdi, rsi
    rdi = t210;

    // 0x1404e66b7: imul rdi, rsi
    rdi = t211;

    // 0x1404e66bb: mov rcx, rdi
    rcx = v7594;

    // 0x1404e66be: shr rcx, 0x3c
    rcx = t212;

    // 0x1404e66c2: mov r10, rdi
    r10 = v7594;

    // 0x1404e66c5: shr r10, 0x20
    r10 = t213;

    // 0x1404e66c9: shr r10, cl
    r10 = t214;

    // 0x1404e66cc: xor r10, rdi
    r10 = t215;

    // 0x1404e66cf: imul r10, rsi
    r10 = t216;

    // 0x1404e66d3: xor r10, r8
    r10 = t217;

    // 0x1404e66e0: xor rcx, r10
    rcx = t218;

    // 0x1404e66e3: imul rax, r11
    rax = t219;

    // 0x1404e66ea: mov rsi, qword ptr [rbp - 8]
    rsi = v4280;

    // 0x1404e66f1: lea r12, [r9 + rax]
    r12 = t220;

    // 0x1404e66f5: add r12, r13
    r12 = t221;

    // 0x1404e6702: sub r11, r12
    r11 = t222;

    // 0x1404e670c: imul r11, rdi
    r11 = v7677;

    // 0x1404e6710: or rcx, rdx
    rcx = t223;

    // 0x1404e6713: sete dl
    rdx = t224;

    // 0x1404e6720: mov rdi, r14
    rdi = v7455;

    // 0x1404e6723: xor rdi, rbx
    rdi = t225;

    // 0x1404e6726: imul rdi, rbx
    rdi = t226;

    // 0x1404e672a: mov rcx, rdi
    rcx = v7722;

    // 0x1404e672d: shr rcx, 0x3c
    rcx = t227;

    // 0x1404e6731: mov r10, rdi
    r10 = v7722;

    // 0x1404e6734: shr r10, 0x20
    r10 = t228;

    // 0x1404e6738: shr r10, cl
    r10 = t229;

    // 0x1404e673b: and dl, sil
    rdx = t230;

    // 0x1404e673e: xor r10, rdi
    r10 = t231;

    // 0x1404e6741: imul r10, rbx
    r10 = t232;

    // 0x1404e6745: xor r10, r8
    r10 = t233;

    // 0x1404e6757: sete sil
    rsi = t234;

    // 0x1404e675b: mov rbx, rsi
    rbx = v7793;

    // 0x1404e6768: xor r14, rsi
    r14 = t235;

    // 0x1404e676b: imul r14, rsi
    r14 = t236;

    // 0x1404e676f: mov rcx, r14
    rcx = v7806;

    // 0x1404e6772: shr rcx, 0x3c
    rcx = t237;

    // 0x1404e6776: mov r10, r14
    r10 = v7806;

    // 0x1404e6779: shr r10, 0x20
    r10 = t238;

    // 0x1404e677d: shr r10, cl
    r10 = t239;

    // 0x1404e6780: movzx ecx, dl
    rcx = t240;

    // 0x1404e6783: and ebx, ecx
    rbx = t241;

    // 0x1404e6785: xor r10, r14
    r10 = t242;

    // 0x1404e6788: imul r10, rsi
    r10 = t243;

    // 0x1404e678c: xor r10, r8
    r10 = t244;

    // 0x1404e6793: mov rcx, r10
    rcx = v7858;

    // 0x1404e6796: sub rcx, r13
    rcx = t245;

    // 0x1404e6799: sub rcx, r9
    rcx = t246;

    // 0x1404e679c: sub rcx, rax
    rcx = t247;

    // 0x1404e679f: sub rcx, r11
    rcx = t248;

    // 0x1404e67ac: add rax, rcx
    rax = t249;

    // 0x1404e67af: add r12, qword ptr [rbp - 0xe8]
    r12 = t250;

    // 0x1404e67b6: add r12, r11
    r12 = t251;

    // 0x1404e67c3: add rcx, r12
    rcx = t252;

    // 0x1404e67c6: imul rax, rbx
    rax = t253;

    // 0x1404e67ca: mov r12, rbx
    r12 = v7840;

    // 0x1404e67cd: add rcx, rax
    rcx = t254;

    // 0x1404e67d4: mov r10, qword ptr [rbp - 0x68]
    r10 = v5744;

    // 0x1404e67d8: mov rdx, r10
    rdx = v7971;

    // 0x1404e67db: mov rax, qword ptr [rbp - 0x108]
    rax = v4094;

    // 0x1404e67e2: sub rdx, rax
    rdx = t255;

    // 0x1404e67e5: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v7977;

    // 0x1404e67ed: add rdx, rax
    rdx = t256;

    // 0x1404e67f0: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3250;

    // 0x1404e67f7: sub r8, rdx
    r8 = t257;

    // 0x1404e67fa: mov r14, r8
    r14 = v7999;

    // 0x1404e67fd: mov r11, qword ptr [rbp - 0x58]
    r11 = v6947;

    // 0x1404e6801: imul r14, r11
    r14 = t258;

    // 0x1404e680e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4772;

    // 0x1404e6812: shr rdi, cl
    rdi = t259;

    // 0x1404e6820: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5411;

    // 0x1404e682a: lea rcx, [rdx + r14]
    rcx = t260;

    // 0x1404e682e: sub rdi, rcx
    rdi = t261;

    // 0x1404e6831: sub rsi, rcx
    rsi = t262;

    // 0x1404e6834: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7299;

    // 0x1404e6838: imul rdi, rbx
    rdi = v8071;

    // 0x1404e683c: add r14, rdi
    r14 = t263;

    // 0x1404e683f: sub rsi, rdi
    rsi = t264;

    // 0x1404e6842: sub r8, r14
    r8 = t265;

    // 0x1404e6845: add r14, rdx
    r14 = t266;

    // 0x1404e6848: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7386;

    // 0x1404e684c: mov rcx, rdi
    rcx = v8125;

    // 0x1404e684f: mov rdx, r8
    rdx = v8109;

    // 0x1404e6852: imul rcx, r8
    rcx = t267;

    // 0x1404e6856: sub rsi, rcx
    rsi = t268;

    // 0x1404e6859: sub rdx, rcx
    rdx = t269;

    // 0x1404e685c: add r14, rcx
    r14 = t270;

    // 0x1404e685f: mov rax, qword ptr [rbp - 0x20]
    rax = v7685;

    // 0x1404e6863: imul rsi, rax
    rsi = v8135;

    // 0x1404e6867: sub rdx, rsi
    rdx = t271;

    // 0x1404e686a: add r14, rsi
    r14 = t272;

    // 0x1404e686d: imul rdx, r12
    rdx = t273;

    // 0x1404e6871: add r14, rdx
    r14 = t274;

    // 0x1404e687b: mov r15, r11
    r15 = v8009;

    // 0x1404e687e: mov r13, r11
    r13 = v8009;

    // 0x1404e6881: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3197;

    // 0x1404e6888: imul r15, rsi
    r15 = t275;

    // 0x1404e688c: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3176;

    // 0x1404e6893: mov rcx, r14
    rcx = v8214;

    // 0x1404e6896: sub rcx, r15
    rcx = t276;

    // 0x1404e6899: lea rdx, [rcx + r10]
    rdx = v8218;

    // 0x1404e689d: imul rdx, rbx
    rdx = v8226;

    // 0x1404e68a1: add r15, rdx
    r15 = t277;

    // 0x1404e68a4: mov r10, qword ptr [rbp - 0x48]
    r10 = v3276;

    // 0x1404e68a8: add rcx, r10
    rcx = t278;

    // 0x1404e68ab: sub rcx, rdx
    rcx = t279;

    // 0x1404e68c3: sub rsi, r15
    rsi = t280;

    // 0x1404e68c6: mov r11, rdi
    r11 = v8125;

    // 0x1404e68c9: mov rdx, rdi
    rdx = v8125;

    // 0x1404e68cc: imul rdx, rsi
    rdx = t281;

    // 0x1404e68d0: sub rcx, rdx
    rcx = t282;

    // 0x1404e68d3: sub rsi, rdx
    rsi = t283;

    // 0x1404e68d6: add r15, r8
    r15 = t284;

    // 0x1404e68d9: add r15, rdx
    r15 = t285;

    // 0x1404e68dc: mov r8, rax
    r8 = v8159;

    // 0x1404e68df: imul rcx, rax
    rcx = v8295;

    // 0x1404e68e3: mov rdx, rsi
    rdx = v8303;

    // 0x1404e68e6: sub rdx, rcx
    rdx = t286;

    // 0x1404e68e9: add r15, rcx
    r15 = t287;

    // 0x1404e68f0: imul rdx, r12
    rdx = t288;

    // 0x1404e68f4: add r15, rdx
    r15 = t289;

    // 0x1404e6901: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4171;

    // 0x1404e6905: or rcx, rax
    rcx = v8378;

    // 0x1404e6908: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4282;

    // 0x1404e690c: mov rax, r10
    rax = v8240;

    // 0x1404e690f: sub rax, rdx
    rax = t290;

    // 0x1404e6912: or r12, r8
    r12 = t291;

    // 0x1404e6919: or rcx, r12
    rcx = v8406;

    // 0x1404e691c: or rcx, rdi
    rcx = t292;

    // 0x1404e691f: imul rcx, rax
    rcx = t293;

    // 0x1404e6923: mov rsi, rcx
    rsi = v8438;

    // 0x1404e6926: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4772;

    // 0x1404e692a: mov rax, rcx
    rax = v8444;

    // 0x1404e692d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3263;

    // 0x1404e6934: or rax, rdi
    rax = t294;

    // 0x1404e6937: lea r9, [rcx + rdi]
    r9 = t295;

    // 0x1404e693b: mov rbx, rcx
    rbx = v8444;

    // 0x1404e693e: mov rcx, r9
    rcx = v8457;

    // 0x1404e6941: sub r9, rax
    r9 = t296;

    // 0x1404e6944: add rsi, rdx
    rsi = t297;

    // 0x1404e694b: mov r10, r13
    r10 = v8206;

    // 0x1404e694e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3218;

    // 0x1404e6955: imul r10, r8
    r10 = t298;

    // 0x1404e6963: mov rdx, rdi
    rdx = v8448;

    // 0x1404e6966: and rdx, rax
    rdx = t299;

    // 0x1404e6969: and rcx, rax
    rcx = t300;

    // 0x1404e696c: mov rsi, rdi
    rsi = v8448;

    // 0x1404e696f: mov r13, rdi
    r13 = v8448;

    // 0x1404e6972: shr rsi, 0x2a
    rsi = t301;

    // 0x1404e6976: shr rbx, 0x2a
    rbx = t302;

    // 0x1404e697a: mov edi, ebx
    rdi = t303;

    // 0x1404e697c: or edi, esi
    rdi = t304;

    // 0x1404e6981: adc ebx, esi
    rbx = t305;

    // 0x1404e6983: and r9, rax
    r9 = t306;

    // 0x1404e6989: sbb ebx, edi
    rbx = t307;

    // 0x1404e698b: shl rbx, 0x2a
    rbx = t308;

    // 0x1404e698f: sub r14, r10
    r14 = t309;

    // 0x1404e6999: add r9, r14
    r9 = t310;

    // 0x1404e699c: add r9, rbx
    r9 = t311;

    // 0x1404e699f: imul r9, qword ptr [rbp - 0x38]
    r9 = v8620;

    // 0x1404e69a4: mov rdx, r8
    rdx = v8492;

    // 0x1404e69a7: sub rdx, r10
    rdx = t312;

    // 0x1404e69aa: sub rdx, r9
    rdx = t313;

    // 0x1404e69b4: mov rax, qword ptr [rbp - 0x40]
    rax = v5411;

    // 0x1404e69ba: or ecx, r13d
    rcx = t314;

    // 0x1404e69bd: lea r12d, [rax + r13]
    r12 = t315;

    // 0x1404e69c1: mov rsi, rax
    rsi = v8661;

    // 0x1404e69c4: mov eax, r12d
    rax = t315;

    // 0x1404e69ca: imul r11, rdx
    r11 = t316;

    // 0x1404e69d7: mov ebx, r13d
    rbx = t317;

    // 0x1404e69da: and ebx, edi
    rbx = t318;

    // 0x1404e69dc: and eax, edi
    rax = t319;

    // 0x1404e69e1: mov rcx, r13
    rcx = v8518;

    // 0x1404e69e4: shr rcx, 0x19
    rcx = t320;

    // 0x1404e69e8: mov r14d, ecx
    r14 = t321;

    // 0x1404e69eb: and r14d, edi
    r14 = t322;

    // 0x1404e69ee: mov rdx, rsi
    rdx = v8676;

    // 0x1404e69f5: lea r11d, [rdx + rcx]
    r11 = t323;

    // 0x1404e69f9: or ecx, edx
    rcx = t324;

    // 0x1404e6a09: seta bl
    rbx = t325;

    // 0x1404e6a0c: mov eax, ebx
    rax = t326;

    // 0x1404e6a14: add r11d, r8d
    r11 = t323;

    // 0x1404e6a17: mov ebx, r11d
    rbx = t323;

    // 0x1404e6a1a: and ebx, edi
    rbx = t327;

    // 0x1404e6a1f: sub r11d, eax
    r11 = t328;

    // 0x1404e6a22: and edi, r11d
    rdi = t329;

    // 0x1404e6a25: shl r11, 0x19
    r11 = t330;

    // 0x1404e6a29: or r12, r11
    r12 = v8858;

    // 0x1404e6a2c: mov rax, rsi
    rax = v8676;

    // 0x1404e6a33: shr r13, 0x32
    r13 = t331;

    // 0x1404e6a40: or esi, r13d
    rsi = t332;

    // 0x1404e6a5c: mov r11, qword ptr [rbp - 0x90]
    r11 = v5814;

    // 0x1404e6a63: mov r13, qword ptr [rbp - 0x100]
    r13 = v6227;

    // 0x1404e6a88: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2673;

    // 0x1404e6a8f: mov rsi, qword ptr [rbp - 8]
    rsi = v7952;

    // 0x1404e6a96: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8185;

    // 0x1404e6aa5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8471;

    // 0x1404e6ab0: seta dl
    rdx = t333;

    // 0x1404e6ab3: mov edi, dword ptr [rbp - 0xb0]
    rdi = t334;

    // 0x1404e6ab9: add ecx, edi
    rcx = t335;

    // 0x1404e6abb: neg ecx
    rcx = t336;

    // 0x1404e6ac5: sete sil
    rsi = t337;

    // 0x1404e6ac9: and esi, edi
    rsi = t338;

    // 0x1404e6acb: or esi, edx
    rsi = t339;

    // 0x1404e6acd: add esi, dword ptr [rbp - 0xa8]
    rsi = t340;

    // 0x1404e6ad3: add eax, dword ptr [rbp - 0xc8]
    rax = t341;

    // 0x1404e6ad9: add eax, r14d
    rax = t341;

    // 0x1404e6adc: sub eax, esi
    rax = t342;

    // 0x1404e6ae8: and rcx, r12
    rcx = t343;

    // 0x1404e6aeb: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8593;

    // 0x1404e6af2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8688;

    // 0x1404e6af6: sub rdx, rsi
    rdx = t344;

    // 0x1404e6af9: add rdx, rcx
    rdx = t345;

    // 0x1404e6afc: shl rax, 0x32
    rax = t346;

    // 0x1404e6b00: sub rdx, r9
    rdx = t347;

    // 0x1404e6b03: add rdx, rax
    rdx = t348;

    // 0x1404e6b06: add r10, qword ptr [rbp - 0x30]
    r10 = t349;

    // 0x1404e6b0a: add r10, r9
    r10 = t350;

    // 0x1404e6b0d: mov rax, qword ptr [rbp - 0xd0]
    rax = v8642;

    // 0x1404e6b14: sub rax, rsi
    rax = t351;

    // 0x1404e6b17: add r10, rsi
    r10 = t352;

    // 0x1404e6b1a: imul rdx, qword ptr [rbp - 0x20]
    rdx = v9189;

    // 0x1404e6b1f: sub rax, rdx
    rax = t353;

    // 0x1404e6b22: add r10, rdx
    r10 = t354;

    // 0x1404e6b25: imul rax, qword ptr [rbp - 0x60]
    rax = t355;

    // 0x1404e6b2a: add r10, rax
    r10 = t356;

    // 0x1404e6b34: mov rax, qword ptr [rbp - 0x28]
    rax = v4282;

    // 0x1404e6b38: mov r15, qword ptr [rbp - 0x88]
    r15 = v6072;

    // 0x1404e6b3f: sub r15, rax
    r15 = t357;

    // 0x1404e6b42: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3054;

    // 0x1404e6b49: imul r15, rdx
    r15 = v9278;

    // 0x1404e6b4d: add r15, rax
    r15 = t358;

    // 0x1404e6b50: mov r11, qword ptr [rbp - 0x98]
    r11 = v5046;

    // 0x1404e6b57: mov r14, qword ptr [rbp - 0x40]
    r14 = v5411;

    // 0x1404e6b5b: sub r11, r14
    r11 = v9300;

    // 0x1404e6b5e: imul r11, rdx
    r11 = v9304;

    // 0x1404e6b6c: mov r12, qword ptr [rbp - 0xf8]
    r12 = v6589;

    // 0x1404e6b81: add rax, rcx
    rax = v9324;

    // 0x1404e6b84: imul rax, rdx
    rax = v9326;

    // 0x1404e6b88: add r14, r11
    r14 = v9312;

    // 0x1404e6b8b: mov r10, qword ptr [rbp - 0x110]
    r10 = v3356;

    // 0x1404e6b92: sub r10, r14
    r10 = t359;

    // 0x1404e6b95: mov rdx, r10
    rdx = v9348;

    // 0x1404e6b98: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6947;

    // 0x1404e6b9c: imul rdx, rsi
    rdx = t360;

    // 0x1404e6bb0: imul r8, rsi
    r8 = t361;

    // 0x1404e6bb4: mov r13, qword ptr [rbp - 0x38]
    r13 = v7299;

    // 0x1404e6bb8: or rsi, r13
    rsi = t362;

    // 0x1404e6bc5: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3315;

    // 0x1404e6bd0: sub r9, r15
    r9 = t363;

    // 0x1404e6bd3: imul rsi, r9
    rsi = t364;

    // 0x1404e6bd7: sub rdi, r15
    rdi = t363;

    // 0x1404e6bda: sub rdi, rsi
    rdi = t365;

    // 0x1404e6bdd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7386;

    // 0x1404e6be1: imul rdi, rbx
    rdi = t366;

    // 0x1404e6be5: sub r9, rsi
    r9 = t367;

    // 0x1404e6be8: sub r9, rdi
    r9 = t368;

    // 0x1404e6beb: imul r9, qword ptr [rbp - 0x48]
    r9 = t369;

    // 0x1404e6bf0: add rsi, r15
    rsi = t370;

    // 0x1404e6bf3: add rsi, rdi
    rsi = t371;

    // 0x1404e6bf6: add rsi, r9
    rsi = t372;

    // 0x1404e6bf9: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2673;

    // 0x1404e6c07: mov rsi, r11
    rsi = v9312;

    // 0x1404e6c0a: add rsi, rdx
    rsi = t373;

    // 0x1404e6c0d: neg rsi
    rsi = t374;

    // 0x1404e6c10: imul rsi, r13
    rsi = v9504;

    // 0x1404e6c14: lea rdi, [rdx + rsi]
    rdi = t375;

    // 0x1404e6c18: sub r10, rdi
    r10 = t376;

    // 0x1404e6c1b: add rdi, r14
    rdi = t377;

    // 0x1404e6c1e: mov r9, qword ptr [rbp - 0x68]
    r9 = v5744;

    // 0x1404e6c25: sub r9, rdx
    r9 = t378;

    // 0x1404e6c28: sub r9, rsi
    r9 = t379;

    // 0x1404e6c2b: mov r11, r9
    r11 = v9552;

    // 0x1404e6c2e: sub rcx, r8
    rcx = t380;

    // 0x1404e6c3b: add rdx, rcx
    rdx = t381;

    // 0x1404e6c3e: imul rdx, r13
    rdx = v9572;

    // 0x1404e6c42: sub rcx, rdx
    rcx = t382;

    // 0x1404e6c4f: add rsi, rcx
    rsi = t383;

    // 0x1404e6c52: imul rsi, rbx
    rsi = t384;

    // 0x1404e6c56: imul rbx, r10
    rbx = t385;

    // 0x1404e6c5a: add rdi, rbx
    rdi = t386;

    // 0x1404e6c5d: sub r11, rbx
    r11 = t387;

    // 0x1404e6c60: sub r10, rbx
    r10 = t388;

    // 0x1404e6c63: mov r14, qword ptr [rbp - 0x20]
    r14 = v7685;

    // 0x1404e6c67: imul r11, r14
    r11 = v9618;

    // 0x1404e6c6b: add rdi, r11
    rdi = t389;

    // 0x1404e6c6e: mov r9, r10
    r9 = v9626;

    // 0x1404e6c71: sub r9, r11
    r9 = t390;

    // 0x1404e6c74: mov r11, qword ptr [rbp - 0x60]
    r11 = v7950;

    // 0x1404e6c78: imul r9, r11
    r9 = t391;

    // 0x1404e6c7c: add r9, rdi
    r9 = t392;

    // 0x1404e6c86: mov r9, qword ptr [rbp - 0x80]
    r9 = v7417;

    // 0x1404e6c8a: mov r10, qword ptr [rbp - 0x78]
    r10 = v7858;

    // 0x1404e6c8e: sub r10, r9
    r10 = t393;

    // 0x1404e6c9b: add rdi, r10
    rdi = t394;

    // 0x1404e6c9e: add r9, qword ptr [rbp - 0xe8]
    r9 = t395;

    // 0x1404e6ca5: mov r10, r9
    r10 = v9705;

    // 0x1404e6cb2: add r9, r10
    r9 = t396;

    // 0x1404e6cb5: imul rdi, r11
    rdi = t397;

    // 0x1404e6cb9: add r9, rdi
    r9 = t398;

    // 0x1404e6cd1: sub rcx, rsi
    rcx = t399;

    // 0x1404e6cde: add r9, rcx
    r9 = t400;

    // 0x1404e6ce1: imul r9, r14
    r9 = v9764;

    // 0x1404e6ce5: sub rcx, r9
    rcx = t401;

    // 0x1404e6cf2: add r10, rcx
    r10 = t402;

    // 0x1404e6cf5: imul r10, r11
    r10 = t403;

    // 0x1404e6cf9: add rdi, qword ptr [rbp - 0x70]
    rdi = v3302;

    // 0x1404e6d00: add rdi, r8
    rdi = t404;

    // 0x1404e6d03: add rdi, rdx
    rdi = t405;

    // 0x1404e6d06: add rdi, rsi
    rdi = t406;

    // 0x1404e6d09: add rdi, r9
    rdi = t407;

    // 0x1404e6d0c: add rdi, r10
    rdi = t408;

    // 0x1404e6d19: add rax, rdi
    rax = t409;

    // 0x1404e6d1c: add rax, qword ptr [rbp - 8]
    rax = t410;

    // 0x1404e6d20: mov r12, r15
    r12 = v9481;

    // 0x1404e6d2a: pop rbp
    rbp = v2057;

    // 0x140410d14: mov rsp, r12
    rsp = v9872;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9018;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8366;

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
    rsi = v9042;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9255;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9473;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9664;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9906;

    // 0x14014ff7b: mov rax, rcx
    rax = v9900;

    // 0x14014ff88: mov r10, rsi
    r10 = v10034;

    // 0x14014ff8b: imul r10, r8
    r10 = t411;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10042;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t412;

    // 0x14014ff96: mov rcx, r10
    rcx = v10042;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t413;

    // 0x14014ff9d: shr rbx, cl
    rbx = t414;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9956;

    // 0x14014ffa3: xor rbx, r10
    rbx = t415;

    // 0x14014ffa6: imul rbx, r8
    rbx = t416;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t417;

    // 0x14014ffad: shl rax, 0x30
    rax = t418;

    // 0x14014ffb1: or rax, r9
    rax = t419;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t420;

    // 0x14014ffc9: neg rcx
    rcx = t421;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t422;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t423;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t424;

    // 0x14014fff8: imul rdx, rbx
    rdx = t425;

    // 0x140150003: sub r9, rdx
    r9 = t426;

    // 0x140150006: mov rdx, rax
    rdx = v10098;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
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
    *(uint8_t*)0x7fff001fee77 = t434;
    *(uint8_t*)0x7fff001fee76 = t435;
    *(uint8_t*)0x7fff001fee75 = t436;
    *(uint8_t*)0x7fff001fee74 = t437;
    *(uint8_t*)0x7fff001fee73 = t438;
    *(uint8_t*)0x7fff001fee72 = t439;
    *(uint8_t*)0x7fff001fee71 = t440;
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
    *(uint8_t*)0x7fff001fee97 = t441;
    *(uint8_t*)0x7fff001fee96 = t442;
    *(uint8_t*)0x7fff001fee95 = t443;
    *(uint8_t*)0x7fff001fee94 = t444;
    *(uint8_t*)0x7fff001fee93 = t445;
    *(uint8_t*)0x7fff001fee92 = t446;
    *(uint8_t*)0x7fff001fee91 = t447;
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
    *(uint8_t*)0x7fff001feecf = t448;
    *(uint8_t*)0x7fff001feece = t449;
    *(uint8_t*)0x7fff001feecd = t450;
    *(uint8_t*)0x7fff001feecc = t451;
    *(uint8_t*)0x7fff001feecb = t452;
    *(uint8_t*)0x7fff001feeca = t453;
    *(uint8_t*)0x7fff001feec9 = t454;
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
    *(uint8_t*)0x7fff001fee27 = t455;
    *(uint8_t*)0x7fff001fee26 = t456;
    *(uint8_t*)0x7fff001fee25 = t457;
    *(uint8_t*)0x7fff001fee24 = t458;
    *(uint8_t*)0x7fff001fee23 = t459;
    *(uint8_t*)0x7fff001fee22 = t460;
    *(uint8_t*)0x7fff001fee21 = t461;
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
    *(uint8_t*)0x7fff001fef2f = t462;
    *(uint8_t*)0x7fff001fef2e = t463;
    *(uint8_t*)0x7fff001fef2d = t464;
    *(uint8_t*)0x7fff001fef2c = t465;
    *(uint8_t*)0x7fff001fef2b = t466;
    *(uint8_t*)0x7fff001fef2a = t467;
    *(uint8_t*)0x7fff001fef29 = t468;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t469;
    *(uint8_t*)0x7fff001fef3e = t470;
    *(uint8_t*)0x7fff001fef3d = t471;
    *(uint8_t*)0x7fff001fef3c = t472;
    *(uint8_t*)0x7fff001fef3b = t473;
    *(uint8_t*)0x7fff001fef3a = t474;
    *(uint8_t*)0x7fff001fef39 = t475;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t476;
    *(uint8_t*)0x7fff001fef46 = t477;
    *(uint8_t*)0x7fff001fef45 = t478;
    *(uint8_t*)0x7fff001fef44 = t479;
    *(uint8_t*)0x7fff001fef43 = t480;
    *(uint8_t*)0x7fff001fef42 = t481;
    *(uint8_t*)0x7fff001fef41 = t482;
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
    *(uint8_t*)0x7fff001fef67 = t483;
    *(uint8_t*)0x7fff001fef66 = t484;
    *(uint8_t*)0x7fff001fef65 = t485;
    *(uint8_t*)0x7fff001fef64 = t486;
    *(uint8_t*)0x7fff001fef63 = t487;
    *(uint8_t*)0x7fff001fef62 = t488;
    *(uint8_t*)0x7fff001fef61 = t489;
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
    *(uint8_t*)0x7fff001fef97 = t490;
    *(uint8_t*)0x7fff001fef96 = t491;
    *(uint8_t*)0x7fff001fef95 = t492;
    *(uint8_t*)0x7fff001fef94 = t493;
    *(uint8_t*)0x7fff001fef93 = t494;
    *(uint8_t*)0x7fff001fef92 = t495;
    *(uint8_t*)0x7fff001fef91 = t496;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t497;
    *(uint8_t*)0x7fff001fef9e = t498;
    *(uint8_t*)0x7fff001fef9d = t499;
    *(uint8_t*)0x7fff001fef9c = t500;
    *(uint8_t*)0x7fff001fef9b = t501;
    *(uint8_t*)0x7fff001fef9a = t502;
    *(uint8_t*)0x7fff001fef99 = t503;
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
    *(uint8_t*)0x7fff001fefb7 = t504;
    *(uint8_t*)0x7fff001fefb6 = t505;
    *(uint8_t*)0x7fff001fefb5 = t506;
    *(uint8_t*)0x7fff001fefb4 = t507;
    *(uint8_t*)0x7fff001fefb3 = t508;
    *(uint8_t*)0x7fff001fefb2 = t509;
    *(uint8_t*)0x7fff001fefb1 = t510;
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

    // 0x140472b68: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140077ffe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14007800f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404e579c: push rbp
    *(uint8_t*)0x7fff001fee37 = t483;
    *(uint8_t*)0x7fff001fee36 = t484;
    *(uint8_t*)0x7fff001fee35 = t485;
    *(uint8_t*)0x7fff001fee34 = t486;
    *(uint8_t*)0x7fff001fee33 = t487;
    *(uint8_t*)0x7fff001fee32 = t488;
    *(uint8_t*)0x7fff001fee31 = t489;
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
    *(bytes<0>*)<sym> = 0x556c8879851a3138;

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
    *(uint8_t*)0x7fff001fed87 = 0xd2;
    *(uint8_t*)0x7fff001fed86 = 0x8c;
    *(uint8_t*)0x7fff001fed85 = 0xee;
    *(uint8_t*)0x7fff001fed84 = 0x5e;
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
    *(uint8_t*)0x7fff001fed8f = t511;
    *(uint8_t*)0x7fff001fed8e = t512;
    *(uint8_t*)0x7fff001fed8d = t513;
    *(uint8_t*)0x7fff001fed8c = t514;
    *(uint8_t*)0x7fff001fed8b = t515;
    *(uint8_t*)0x7fff001fed8a = t516;
    *(uint8_t*)0x7fff001fed89 = t517;
    *(uint64_t*)0x7fff001fed88 = v3197;

    // 0x1404e5901: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t518;
    *(uint8_t*)0x7fff001fed66 = t519;
    *(uint8_t*)0x7fff001fed65 = t520;
    *(uint8_t*)0x7fff001fed64 = t521;
    *(uint8_t*)0x7fff001fed63 = t522;
    *(uint8_t*)0x7fff001fed62 = t523;
    *(uint8_t*)0x7fff001fed61 = t524;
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
    *(uint8_t*)0x7fff001fed97 = t525;
    *(uint8_t*)0x7fff001fed96 = t526;
    *(uint8_t*)0x7fff001fed95 = t527;
    *(uint8_t*)0x7fff001fed94 = t528;
    *(uint8_t*)0x7fff001fed93 = t529;
    *(uint8_t*)0x7fff001fed92 = t530;
    *(uint8_t*)0x7fff001fed91 = t531;
    *(uint64_t*)0x7fff001fed90 = v3250;

    // 0x1404e5924: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t532;
    *(uint8_t*)0x7fff001fed6e = t533;
    *(uint8_t*)0x7fff001fed6d = t534;
    *(uint8_t*)0x7fff001fed6c = t535;
    *(uint8_t*)0x7fff001fed6b = t536;
    *(uint8_t*)0x7fff001fed6a = t537;
    *(uint8_t*)0x7fff001fed69 = t538;
    *(uint64_t*)0x7fff001fed68 = v3263;

    // 0x1404e5933: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t539;
    *(uint8_t*)0x7fff001fedee = t540;
    *(uint8_t*)0x7fff001feded = t541;
    *(uint8_t*)0x7fff001fedec = t542;
    *(uint8_t*)0x7fff001fedeb = t543;
    *(uint8_t*)0x7fff001fedea = t544;
    *(uint8_t*)0x7fff001fede9 = t545;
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
    *(uint8_t*)0x7fff001fedcf = t546;
    *(uint8_t*)0x7fff001fedce = t547;
    *(uint8_t*)0x7fff001fedcd = t548;
    *(uint8_t*)0x7fff001fedcc = t549;
    *(uint8_t*)0x7fff001fedcb = t550;
    *(uint8_t*)0x7fff001fedca = t551;
    *(uint8_t*)0x7fff001fedc9 = t552;
    *(uint64_t*)0x7fff001fedc8 = v3330;

    // 0x1404e5978: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t553;
    *(uint8_t*)0x7fff001fedd6 = t554;
    *(uint8_t*)0x7fff001fedd5 = t555;
    *(uint8_t*)0x7fff001fedd4 = t556;
    *(uint8_t*)0x7fff001fedd3 = t557;
    *(uint8_t*)0x7fff001fedd2 = t558;
    *(uint8_t*)0x7fff001fedd1 = t559;
    *(uint64_t*)0x7fff001fedd0 = v3343;

    // 0x1404e5983: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t560;
    *(uint8_t*)0x7fff001fed26 = t561;
    *(uint8_t*)0x7fff001fed25 = t562;
    *(uint8_t*)0x7fff001fed24 = t563;
    *(uint8_t*)0x7fff001fed23 = t564;
    *(uint8_t*)0x7fff001fed22 = t565;
    *(uint8_t*)0x7fff001fed21 = t566;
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
    *(uint8_t*)0x7fff001fed07 = t567;
    *(uint8_t*)0x7fff001fed06 = t568;
    *(uint8_t*)0x7fff001fed05 = t569;
    *(uint8_t*)0x7fff001fed04 = t570;
    *(uint8_t*)0x7fff001fed03 = t571;
    *(uint8_t*)0x7fff001fed02 = t572;
    *(uint8_t*)0x7fff001fed01 = t573;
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
    *(bytes<0>*)<sym> = 0x4339275cfdda5255;

    // 0x1404e5bb0: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4171;

    // 0x1404e5bc0: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x4339275cfdda5256;

    // 0x1404e5be6: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x188446d391e4f666;

    // 0x1404e5c96: cmp rdi, rcx
    *(bytes<0>*)<sym> = t574;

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
    *(uint8_t*)0x7fff001fedb7 = t575;
    *(uint8_t*)0x7fff001fedb6 = t576;
    *(uint8_t*)0x7fff001fedb5 = t577;
    *(uint8_t*)0x7fff001fedb4 = t578;
    *(uint8_t*)0x7fff001fedb3 = t579;
    *(uint8_t*)0x7fff001fedb2 = t580;
    *(uint8_t*)0x7fff001fedb1 = t581;
    *(uint64_t*)0x7fff001fedb0 = v4434;

    // 0x1404e5cdd: cmp r10, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x1404e5ce8: and ecx, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x1404e5cec: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t584;
    *(uint8_t*)0x7fff001fee22 = t585;
    *(uint8_t*)0x7fff001fee21 = t586;
    *(uint32_t*)0x7fff001fee20 = v4549;

    // 0x1404e5d27: cmp r10, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x1404e5d2d: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = t588;

    // 0x1404e5d56: and esi, eax
    *(bytes<0>*)<sym> = t589;

    // 0x1404e5d58: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t590;
    *(uint8_t*)0x7fff001fedae = t591;
    *(uint8_t*)0x7fff001fedad = t592;
    *(uint8_t*)0x7fff001fedac = t593;
    *(uint8_t*)0x7fff001fedab = t594;
    *(uint8_t*)0x7fff001fedaa = t595;
    *(uint8_t*)0x7fff001feda9 = t596;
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
    *(uint8_t*)0x7fff001fed9f = 0xae;
    *(uint8_t*)0x7fff001fed9e = 0x62;
    *(uint8_t*)0x7fff001fed9d = 0xc8;
    *(uint8_t*)0x7fff001fed9c = 0x4b;
    *(uint8_t*)0x7fff001fed9b = 0xc6;
    *(uint8_t*)0x7fff001fed9a = 0xb6;
    *(uint8_t*)0x7fff001fed99 = 0x87;
    *(uint64_t*)0x7fff001fed98 = v5046;

    // 0x1404e5ea5: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fed07 = t597;
    *(uint8_t*)0x7fff001fed06 = t598;
    *(uint8_t*)0x7fff001fed05 = t599;
    *(uint8_t*)0x7fff001fed04 = t600;
    *(uint8_t*)0x7fff001fed03 = t601;
    *(uint8_t*)0x7fff001fed02 = t602;
    *(uint8_t*)0x7fff001fed01 = t603;
    *(uint64_t*)0x7fff001fed00 = v5079;

    // 0x1404e5f4f: mov edi, r13d
    *(bytes<0>*)<sym> = t604;

    // 0x1404e5f52: and edi, r11d
    *(bytes<0>*)<sym> = t605;

    // 0x1404e5f55: lea eax, [r13 + 0x20]
    *(bytes<0>*)<sym> = t606;

    // 0x1404e5f59: and eax, r11d
    *(bytes<0>*)<sym> = t607;

    // 0x1404e5f63: mov ebx, r8d
    *(bytes<0>*)<sym> = t608;

    // 0x1404e5f66: and ebx, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x1404e5f69: cmp eax, edi
    *(bytes<0>*)<sym> = t610;

    // 0x1404e5f6b: adc r8d, 0
    *(bytes<0>*)<sym> = t611;

    // 0x1404e5f6f: and r11d, r8d
    *(bytes<0>*)<sym> = t612;

    // 0x1404e5f80: cmp r11d, ebx
    *(bytes<0>*)<sym> = t613;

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
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x1404e60ff: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t616;
    *(uint8_t*)0x7fff001feda6 = t617;
    *(uint8_t*)0x7fff001feda5 = t618;
    *(uint8_t*)0x7fff001feda4 = t619;
    *(uint8_t*)0x7fff001feda3 = t620;
    *(uint8_t*)0x7fff001feda2 = t621;
    *(uint8_t*)0x7fff001feda1 = t622;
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
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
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
    *(bytes<0>*)<sym> = t623;

    // 0x1404e64a9: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t624;
    *(uint8_t*)0x7fff001fedde = t625;
    *(uint8_t*)0x7fff001feddd = t626;
    *(uint8_t*)0x7fff001feddc = t627;
    *(uint8_t*)0x7fff001feddb = t628;
    *(uint8_t*)0x7fff001fedda = t629;
    *(uint8_t*)0x7fff001fedd9 = t630;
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

    // 0x1404e65dd: and eax, r11d
    *(bytes<0>*)<sym> = t631;

    // 0x1404e65e0: and eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t632;

    // 0x1404e660c: and edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t633;

    // 0x1404e6612: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t634;
    *(uint8_t*)0x7fff001fee26 = t635;
    *(uint8_t*)0x7fff001fee25 = t636;
    *(uint8_t*)0x7fff001fee24 = t637;
    *(uint8_t*)0x7fff001fee23 = t638;
    *(uint8_t*)0x7fff001fee22 = t639;
    *(uint8_t*)0x7fff001fee21 = t640;
    *(uint64_t*)0x7fff001fee20 = v7386;

    // 0x1404e6621: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t641;
    *(uint8_t*)0x7fff001fedb6 = t642;
    *(uint8_t*)0x7fff001fedb5 = t643;
    *(uint8_t*)0x7fff001fedb4 = t644;
    *(uint8_t*)0x7fff001fedb3 = t645;
    *(uint8_t*)0x7fff001fedb2 = t646;
    *(uint8_t*)0x7fff001fedb1 = t647;
    *(uint64_t*)0x7fff001fedb0 = v7417;

    // 0x1404e6708: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7685;

    // 0x1404e6754: cmp r10, rcx
    *(bytes<0>*)<sym> = t648;

    // 0x1404e6780: movzx ecx, dl
    *(bytes<0>*)<sym> = t649;
    *(bytes<0>*)<sym> = t650;

    // 0x1404e6783: and ebx, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x1404e678f: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t652;
    *(uint8_t*)0x7fff001fedbe = t653;
    *(uint8_t*)0x7fff001fedbd = t654;
    *(uint8_t*)0x7fff001fedbc = t655;
    *(uint8_t*)0x7fff001fedbb = t656;
    *(uint8_t*)0x7fff001fedba = t657;
    *(uint8_t*)0x7fff001fedb9 = t658;
    *(uint64_t*)0x7fff001fedb8 = v7858;

    // 0x1404e67d0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t659;
    *(uint8_t*)0x7fff001fee2e = t660;
    *(uint8_t*)0x7fff001fee2d = t661;
    *(uint8_t*)0x7fff001fee2c = t662;
    *(uint8_t*)0x7fff001fee2b = t663;
    *(uint8_t*)0x7fff001fee2a = t664;
    *(uint8_t*)0x7fff001fee29 = t665;
    *(uint64_t*)0x7fff001fee28 = v7952;

    // 0x1404e6874: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t666;
    *(uint8_t*)0x7fff001fed96 = t667;
    *(uint8_t*)0x7fff001fed95 = t668;
    *(uint8_t*)0x7fff001fed94 = t669;
    *(uint8_t*)0x7fff001fed93 = t670;
    *(uint8_t*)0x7fff001fed92 = t671;
    *(uint8_t*)0x7fff001fed91 = t672;
    *(uint64_t*)0x7fff001fed90 = v8185;

    // 0x1404e68bf: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xae;
    *(uint8_t*)0x7fff001fee06 = 0x62;
    *(uint8_t*)0x7fff001fee05 = 0xc8;
    *(uint8_t*)0x7fff001fee04 = 0x4b;
    *(uint8_t*)0x7fff001fee03 = 0xc6;
    *(uint8_t*)0x7fff001fee02 = 0xb6;
    *(uint8_t*)0x7fff001fee01 = 0x87;
    *(uint64_t*)0x7fff001fee00 = v8260;

    // 0x1404e68ec: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t673;
    *(uint8_t*)0x7fff001fedd6 = t674;
    *(uint8_t*)0x7fff001fedd5 = t675;
    *(uint8_t*)0x7fff001fedd4 = t676;
    *(uint8_t*)0x7fff001fedd3 = t677;
    *(uint8_t*)0x7fff001fedd2 = t678;
    *(uint8_t*)0x7fff001fedd1 = t679;
    *(uint64_t*)0x7fff001fedd0 = v7950;

    // 0x1404e6915: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t680;
    *(uint8_t*)0x7fff001fedee = t681;
    *(uint8_t*)0x7fff001feded = t682;
    *(uint8_t*)0x7fff001fedec = t683;
    *(uint8_t*)0x7fff001fedeb = t684;
    *(uint8_t*)0x7fff001fedea = t685;
    *(uint8_t*)0x7fff001fede9 = t686;
    *(uint64_t*)0x7fff001fede8 = v8406;

    // 0x1404e6947: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t687;
    *(uint8_t*)0x7fff001fede6 = t688;
    *(uint8_t*)0x7fff001fede5 = t689;
    *(uint8_t*)0x7fff001fede4 = t690;
    *(uint8_t*)0x7fff001fede3 = t691;
    *(uint8_t*)0x7fff001fede2 = t692;
    *(uint8_t*)0x7fff001fede1 = t693;
    *(uint64_t*)0x7fff001fede0 = v8471;

    // 0x1404e697a: mov edi, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x1404e697c: or edi, esi
    *(bytes<0>*)<sym> = t695;

    // 0x1404e697e: cmp rcx, rdx
    *(bytes<0>*)<sym> = t696;

    // 0x1404e6981: adc ebx, esi
    *(bytes<0>*)<sym> = t697;

    // 0x1404e6986: cmp rcx, r9
    *(bytes<0>*)<sym> = t698;

    // 0x1404e6989: sbb ebx, edi
    *(bytes<0>*)<sym> = t699;

    // 0x1404e6992: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t700;
    *(uint8_t*)0x7fff001fed76 = t701;
    *(uint8_t*)0x7fff001fed75 = t702;
    *(uint8_t*)0x7fff001fed74 = t703;
    *(uint8_t*)0x7fff001fed73 = t704;
    *(uint8_t*)0x7fff001fed72 = t705;
    *(uint8_t*)0x7fff001fed71 = t706;
    *(uint64_t*)0x7fff001fed70 = v8593;

    // 0x1404e69ad: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t707;
    *(uint8_t*)0x7fff001fed66 = t708;
    *(uint8_t*)0x7fff001fed65 = t709;
    *(uint8_t*)0x7fff001fed64 = t710;
    *(uint8_t*)0x7fff001fed63 = t711;
    *(uint8_t*)0x7fff001fed62 = t712;
    *(uint8_t*)0x7fff001fed61 = t713;
    *(uint64_t*)0x7fff001fed60 = v8642;

    // 0x1404e69ba: or ecx, r13d
    *(bytes<0>*)<sym> = t714;

    // 0x1404e69bd: lea r12d, [rax + r13]
    *(bytes<0>*)<sym> = t714;

    // 0x1404e69ce: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t715;
    *(uint8_t*)0x7fff001fee1e = t716;
    *(uint8_t*)0x7fff001fee1d = t717;
    *(uint8_t*)0x7fff001fee1c = t718;
    *(uint8_t*)0x7fff001fee1b = t719;
    *(uint8_t*)0x7fff001fee1a = t720;
    *(uint8_t*)0x7fff001fee19 = t721;
    *(uint64_t*)0x7fff001fee18 = v8688;

    // 0x1404e69d7: mov ebx, r13d
    *(bytes<0>*)<sym> = t714;

    // 0x1404e69da: and ebx, edi
    *(bytes<0>*)<sym> = t722;

    // 0x1404e69dc: and eax, edi
    *(bytes<0>*)<sym> = t723;

    // 0x1404e69e8: mov r14d, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x1404e69eb: and r14d, edi
    *(bytes<0>*)<sym> = t725;

    // 0x1404e69f5: lea r11d, [rdx + rcx]
    *(bytes<0>*)<sym> = t724;

    // 0x1404e69f9: or ecx, edx
    *(bytes<0>*)<sym> = t724;

    // 0x1404e69fe: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e6a06: cmp r12d, eax
    *(bytes<0>*)<sym> = t726;

    // 0x1404e6a0c: mov eax, ebx
    *(bytes<0>*)<sym> = t727;

    // 0x1404e6a0e: mov dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = t727;

    // 0x1404e6a1a: and ebx, edi
    *(bytes<0>*)<sym> = t728;

    // 0x1404e6a1f: sub r11d, eax
    *(bytes<0>*)<sym> = t729;

    // 0x1404e6a22: and edi, r11d
    *(bytes<0>*)<sym> = t730;

    // 0x1404e6a37: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t731;
    *(uint8_t*)0x7fff001fed6e = t732;
    *(uint8_t*)0x7fff001fed6d = t733;
    *(uint8_t*)0x7fff001fed6c = t734;
    *(uint8_t*)0x7fff001fed6b = t735;
    *(uint8_t*)0x7fff001fed6a = t736;
    *(uint8_t*)0x7fff001fed69 = t737;
    *(uint64_t*)0x7fff001fed68 = v8881;

    // 0x1404e6a40: or esi, r13d
    *(bytes<0>*)<sym> = t738;

    // 0x1404e6a43: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = t735;
    *(uint8_t*)0x7fff001fed8a = t736;
    *(uint8_t*)0x7fff001fed89 = t737;
    *(uint32_t*)0x7fff001fed88 = v8901;

    // 0x1404e6a4b: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e6a6a: mov qword ptr [r14 + r11], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8937;

    // 0x1404e6a74: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e6a86: cmp edi, ebx
    *(bytes<0>*)<sym> = t739;

    // 0x1404e6a93: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t740;
    *(uint8_t*)0x7fff001fee46 = t741;
    *(uint8_t*)0x7fff001fee45 = t742;
    *(uint8_t*)0x7fff001fee44 = t743;
    *(uint8_t*)0x7fff001fee43 = t744;
    *(uint8_t*)0x7fff001fee42 = t745;
    *(uint8_t*)0x7fff001fee41 = t746;
    *(uint64_t*)0x7fff001fee40 = v9005;

    // 0x1404e6a9d: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t747;
    *(uint8_t*)0x7fff001fee4e = t748;
    *(uint8_t*)0x7fff001fee4d = t749;
    *(uint8_t*)0x7fff001fee4c = t750;
    *(uint8_t*)0x7fff001fee4b = t751;
    *(uint8_t*)0x7fff001fee4a = t752;
    *(uint8_t*)0x7fff001fee49 = t753;
    *(uint64_t*)0x7fff001fee48 = v9018;

    // 0x1404e6aa1: mov qword ptr [rbx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t754;
    *(uint8_t*)0x7fff001fee76 = t755;
    *(uint8_t*)0x7fff001fee75 = t756;
    *(uint8_t*)0x7fff001fee74 = t757;
    *(uint8_t*)0x7fff001fee73 = t758;
    *(uint8_t*)0x7fff001fee72 = t759;
    *(uint8_t*)0x7fff001fee71 = t760;
    *(uint64_t*)0x7fff001fee70 = v8366;

    // 0x1404e6aa9: mov qword ptr [rbx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t761;
    *(uint8_t*)0x7fff001feece = t762;
    *(uint8_t*)0x7fff001feecd = t763;
    *(uint8_t*)0x7fff001feecc = t764;
    *(uint8_t*)0x7fff001feecb = t765;
    *(uint8_t*)0x7fff001feeca = t766;
    *(uint8_t*)0x7fff001feec9 = t767;
    *(uint64_t*)0x7fff001feec8 = v9042;

    // 0x1404e6ab3: mov edi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t727;

    // 0x1404e6ab9: add ecx, edi
    *(bytes<0>*)<sym> = t768;

    // 0x1404e6abb: neg ecx
    *(bytes<0>*)<sym> = t769;

    // 0x1404e6abf: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t770;

    // 0x1404e6ac9: and esi, edi
    *(bytes<0>*)<sym> = t771;

    // 0x1404e6acb: or esi, edx
    *(bytes<0>*)<sym> = t772;

    // 0x1404e6acd: add esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t773;

    // 0x1404e6ad3: add eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t738;

    // 0x1404e6adc: sub eax, esi
    *(bytes<0>*)<sym> = t774;

    // 0x1404e6b2d: mov qword ptr [rbx + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t775;
    *(uint8_t*)0x7fff001fef2e = t776;
    *(uint8_t*)0x7fff001fef2d = t777;
    *(uint8_t*)0x7fff001fef2c = t778;
    *(uint8_t*)0x7fff001fef2b = t779;
    *(uint8_t*)0x7fff001fef2a = t780;
    *(uint8_t*)0x7fff001fef29 = t781;
    *(uint64_t*)0x7fff001fef28 = v9255;

    // 0x1404e6c00: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t782;
    *(uint8_t*)0x7fff001fef36 = t783;
    *(uint8_t*)0x7fff001fef35 = t784;
    *(uint8_t*)0x7fff001fef34 = t785;
    *(uint8_t*)0x7fff001fef33 = t786;
    *(uint8_t*)0x7fff001fef32 = t787;
    *(uint8_t*)0x7fff001fef31 = t788;
    *(uint64_t*)0x7fff001fef30 = v9473;

    // 0x1404e6c7f: mov qword ptr [r15 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t789;
    *(uint8_t*)0x7fff001fefb6 = t790;
    *(uint8_t*)0x7fff001fefb5 = t791;
    *(uint8_t*)0x7fff001fefb4 = t792;
    *(uint8_t*)0x7fff001fefb3 = t793;
    *(uint8_t*)0x7fff001fefb2 = t794;
    *(uint8_t*)0x7fff001fefb1 = t795;
    *(uint64_t*)0x7fff001fefb0 = v9664;

    // 0x1404e6cbc: mov qword ptr [r15 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t796;
    *(uint8_t*)0x7fff001fefde = t797;
    *(uint8_t*)0x7fff001fefdd = t798;
    *(uint8_t*)0x7fff001fefdc = t799;
    *(uint8_t*)0x7fff001fefdb = t800;
    *(uint8_t*)0x7fff001fefda = t801;
    *(uint8_t*)0x7fff001fefd9 = t802;
    *(uint64_t*)0x7fff001fefd8 = v9729;

    // 0x140410d17: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x140410d1c;

    // 0x140410d24: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x140410d28;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t803;
    *(uint8_t*)0x7fff001feff6 = t804;
    *(uint8_t*)0x7fff001feff5 = t805;
    *(uint8_t*)0x7fff001feff4 = t806;
    *(uint8_t*)0x7fff001feff3 = t807;
    *(uint8_t*)0x7fff001feff2 = t808;
    *(uint8_t*)0x7fff001feff1 = t809;
    *(uint64_t*)0x7fff001feff0 = v9912;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t810;
    *(uint8_t*)0x7fff001fefee = t811;
    *(uint8_t*)0x7fff001fefed = t812;
    *(uint8_t*)0x7fff001fefec = t813;
    *(uint8_t*)0x7fff001fefeb = t814;
    *(uint8_t*)0x7fff001fefea = t815;
    *(uint8_t*)0x7fff001fefe9 = t816;
    *(uint64_t*)0x7fff001fefe8 = v9920;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t817;
    *(uint8_t*)0x7fff001fefe6 = t818;
    *(uint8_t*)0x7fff001fefe5 = t819;
    *(uint8_t*)0x7fff001fefe4 = t820;
    *(uint8_t*)0x7fff001fefe3 = t821;
    *(uint8_t*)0x7fff001fefe2 = t822;
    *(uint8_t*)0x7fff001fefe1 = t823;
    *(uint64_t*)0x7fff001fefe0 = v9952;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t824;
    *(uint8_t*)0x7fff001fefde = t825;
    *(uint8_t*)0x7fff001fefdd = t826;
    *(uint8_t*)0x7fff001fefdc = t827;
    *(uint8_t*)0x7fff001fefdb = t828;
    *(uint8_t*)0x7fff001fefda = t829;
    *(uint8_t*)0x7fff001fefd9 = t830;
    *(uint64_t*)0x7fff001fefd8 = v9950;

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
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;
```
