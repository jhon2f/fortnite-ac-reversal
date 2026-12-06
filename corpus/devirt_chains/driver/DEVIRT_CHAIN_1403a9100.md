# Devirtualized pseudocode — chain driver_1403a9100

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a9100` |
| seed | `0x394f986bc3a6236d` |
| insns_emulated | `3950` |
| expected_insns | `1397` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2593e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1358 |
| raw mem_writes | 6294 |
| stmts after lifting | 2824 |
| constant-only writes before fold | 1471 |
| constant-only writes after fold  | 1471 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 897 |
| CSE duplicate RHS avoided | 93 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.87 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25940
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3697)
    t2 = (v3662 * v3698)
    t3 = (v3689 + v3705)
    t4 = (v3745 + v3730)
    t5 = (v4119 * v3709)
    t6 = (v4131 + v4127)
    t7 = (v4139 - v4070)
    t8 = (v4155 + v4147)
    t9 = (v5642 * v5672)
   t10 = (v5678 + v5674)
   t11 = (v5686 - v5747)
   t12 = (v5759 + v5751)
   t13 = (v5779 + v5789)
   t14 = (v5824 * v5672)
   t15 = (v5852 + v5860)
   t16 = (v5895 ^ v5891)
   t17 = (v5897 * v5891)
   t18 = (v5908 >> 0x3c)
   t19 = (v5917 >> 0x20)
   t20 = (v5919 >> (zext<64>(extract<7:0>(v5910)) & 0x3f))
   t21 = (v5926 ^ v5904)
   t22 = (v5941 * v5891)
   t23 = (v5954 ^ v5952)
   t24 = (v5956 * v5952)
   t25 = (v5967 >> 0x3c)
   t26 = (v5976 >> 0x20)
   t27 = (v5978 >> (zext<64>(extract<7:0>(v5969)) & 0x3f))
   t28 = (v5985 ^ v5963)
   t29 = (v5992 * v5952)
   t30 = (v5999 ^ v5948)
   t31 = (v6040 ^ v6033)
   t32 = concat(0x0, ((v6054 == 0) ? 0x1 : 0x0))
   t33 = (v6071 ^ v6069)
   t34 = (v6073 * v6069)
   t35 = (v6084 >> 0x3c)
   t36 = (v6093 >> 0x20)
   t37 = (v6095 >> (zext<64>(extract<7:0>(v6086)) & 0x3f))
   t38 = (v6102 ^ v6080)
   t39 = (v6109 * v6069)
   t40 = (v6116 ^ v5948)
   t41 = (v6127 ^ v6120)
   t42 = concat(0x0, ((v6141 == 0) ? 0x1 : 0x0))
   t43 = (v6136 | v6049)
   t44 = concat(0x0, ((v6168 == 1) ? 0x1 : 0x0))
   t45 = (v6189 ^ v6187)
   t46 = (v6191 * v6187)
   t47 = (v6202 >> 0x3c)
   t48 = (v6211 >> 0x20)
   t49 = (v6213 >> (zext<64>(extract<7:0>(v6204)) & 0x3f))
   t50 = (v6220 ^ v6198)
   t51 = (v6240 * v6187)
   t52 = (v6247 ^ v5948)
   t53 = concat(0x0, ((v6273 == 0) ? 0x1 : 0x0))
   t54 = concat(0x0, ((v6273 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v6292)
   t56 = (v6315 ^ v6313)
   t57 = (v6317 * v6313)
   t58 = (v6328 >> 0x3c)
   t59 = (v6337 >> 0x20)
   t60 = (v6339 >> (zext<64>(extract<7:0>(v6330)) & 0x3f))
   t61 = (v6346 ^ v6324)
   t62 = (v6360 * v6313)
   t63 = (v6402 ^ v5948)
   t64 = concat(0x0, (0x1 & v3719))
   t65 = (v6549 + v6406)
   t66 = (v6559 * v6300)
   t67 = -(v6567)
   t68 = (v6581 + v6571)
   t69 = (v6611 + v6601)
   t70 = (v6601 - v6627)
   t71 = (v6659 + v6651)
   t72 = (v6673 - v6669)
   t73 = (v6725 + v6675)
   t74 = zext<?>(v6879)
   t75 = (v6727 * v6880)
   t76 = (v6651 + v7049)
   t77 = (v7067 - v6669)
   t78 = (v7075 - v6893)
   t79 = (v7091 + v7083)
   t80 = (v7101 + v6567)
   t81 = (v7117 + v6627)
   t82 = (v7125 + v6669)
   t83 = (v7133 + v6893)
   t84 = (v7149 + v7141)
   t85 = (v7247 * v7249)
   t86 = (v7263 * v7271)
   t87 = (v7277 - v7273)
   t88 = (v7225 * v7249)
   t89 = (v7333 - v7273)
   t90 = -(v7273)
   t91 = (v7365 * v7249)
   t92 = (v7371 - v7273)
   t93 = (v7387 - v7273)
   t94 = (v7425 - v7457)
   t95 = (v7433 - v7457)
   t96 = (v7441 - v7457)
   t97 = (v7449 + v7457)
   t98 = (v7469 - v7495)
   t99 = (v7477 - v7495)
  t100 = (v7485 + v7495)
  t101 = (v7499 * v7523)
  t102 = (v7507 - v7525)
  t103 = (v7515 + v7525)
  t104 = (v7574 * v7576)
  t105 = (v7598 * v7576)
  t106 = (v7612 * v7271)
  t107 = (v7624 - v7620)
  t108 = (v7656 - v7620)
  t109 = (v7672 - v7620)
  t110 = (v7664 - v7698)
  t111 = (v7680 - v7698)
  t112 = (v7688 + v7698)
  t113 = (v7710 - v7728)
  t114 = (v7718 + v7728)
  t115 = (v7732 * v7750)
  t116 = (v7740 + v7768)
  t117 = (v7791 | v6275)
  t118 = (v7800 | v7793)
  t119 = (v7726 | v7523)
  t120 = (v7838 | v7820)
  t121 = (v7860 | v7840)
  t122 = (v7874 * v7867)
  t123 = (v7880 + v7876)
  t124 = (v7882 * v2923)
  t125 = (v7914 | v7905)
  t126 = (v7948 * v7950)
  t127 = (v7950 - v7576)
  t128 = (v7952 - v7576)
  t129 = (v7980 * v7271)
  t130 = (v7978 + v7996)
  t131 = (v7988 - v7996)
  t132 = (v8010 * v7905)
  t133 = (v8018 + v8002)
  t134 = (v8178 * v7935)
  t135 = (v8258 * v8000)
  t136 = (v8275 - v8260)
  t137 = (v8295 - v8574)
  t138 = (v8584 + v8570)
  t139 = (v8600 + v8608)
  t140 = (v8250 - v8574)
  t141 = (v8641 - v8620)
  t142 = (v8649 * v8626)
  t143 = (v8661 + v8574)
  t144 = (v8677 + v8620)
  t145 = (v8693 + v8685)
  t146 = (v8695 + v8657)
  t147 = (v8890 * v8880)
  t148 = (v8938 | v8940)
  t149 = (v9026 * v8888)
  t150 = (v9034 + v9018)
  t151 = (v9061 * v9069)
  t152 = zext<?>(v9094)
  t153 = (v9097 * v9095)
  t154 = (v9103 * v9095)
  t155 = (v9105 + v3049)
  t156 = (v9109 * v9069)
  t157 = (v9117 + v9099)
  t158 = (v9140 - v8876)
  t159 = -(v8876)
  t160 = (v9160 | v9162)
  t161 = (v9171 * v9142)
  t162 = (v9158 + v9173)
  t163 = (v9150 - v9173)
  t164 = (v9142 - v9173)
  t165 = (v9177 + v9201)
  t166 = (v9193 - v9201)
  t167 = (v9213 * v8888)
  t168 = (v9221 + v9205)
  t169 = (v9246 - v9244)
  t170 = (v9256 | v9012)
  t171 = (v9258 * v9248)
  t172 = (v8840 - v9244)
  t173 = (v9269 - v9265)
  t174 = (v9285 + v9277)
  t175 = (v9265 + v9244)
  t176 = (v9287 * v8888)
  t177 = (v9303 + v9295)
  t178 = (v9326 * v9244)
  t179 = (v9328 - v8849)
  t180 = (v9332 + v9340)
  t181 = (v9350 + v9332)
  t182 = (v9368 * v9244)
  t183 = (v9370 + v9374)
  t184 = (v9382 * v9162)
  t185 = (v9374 - v9390)
  t186 = (v9394 + v9244)
  t187 = (v9360 - v9390)
  t188 = (v9404 - v9428)
  t189 = (v9412 - v9428)
  t190 = (v9444 - v9440)
  t191 = (v9452 * v8888)
  t192 = (v9464 + v9390)
  t193 = (v9472 + v9428)
  t194 = (v9480 + v9440)
  t195 = (v9496 + v9488)
  t196 = (v9498 + v9460)
  t197 = (v9525 + v6406)
  t198 = (v9551 * v9162)
  t199 = -(v9559)
  t200 = (v9537 + v9563)
  t201 = (v9585 + v9593)
  t202 = (v9613 - v9609)
  t203 = (v9623 + v9615)
  t204 = (v9593 + v7049)
  t205 = (v9625 * v9641)
  t206 = (v9633 - v9609)
  t207 = (v9647 - v9643)
  t208 = (v9663 + v9655)
  t209 = (v9679 + v9559)
  t210 = (v9695 + v9609)
  t211 = (v9703 + v9643)
  t212 = (v9719 + v9711)
  t213 = (v9774 * v9162)
  t214 = -(v9782)
  t215 = (v9786 + v9792)
  t216 = (v9792 - v9808)
  t217 = (v9822 + v9812)
  t218 = (v9812 - v9832)
  t219 = (v9844 + v9836)
  t220 = (v9846 * v9641)
  t221 = (v9836 - v9854)
  t222 = (v9868 + v9866)
  t223 = (v9882 + v9782)
  t224 = (v9890 + v9820)
  t225 = (v9898 + v9832)
  t226 = (v9906 + v9854)
  t227 = (v9930 + v9922)
  t228 = (v9932 + v7194)
  t229 = (v10114 * v10112)
  t230 = (v10120 >> 0x20)
  t231 = (v10129 >> 0x3c)
  t232 = (v10122 >> (zext<64>(extract<7:0>(v10131)) & 0x3f))
  t233 = (v10138 ^ v10116)
  t234 = (v10147 * v10112)
  t235 = (v10154 ^ v10108)
  t236 = (v10110 << 0x30)
  t237 = (v10165 | v10004)
  t238 = (v10179 * v10158)
  t239 = -(v10181)
  t240 = (v10197 * v10158)
  t241 = (v10203 ^ v10108)
  t242 = (v10205 ^ v10199)
  t243 = (v10219 * v10158)
  t244 = (v10225 - v10221)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2805)
  t330 = extract<55:48>(v2805)
  t331 = extract<47:40>(v2805)
  t332 = extract<39:32>(v2805)
  t333 = extract<31:24>(v2805)
  t334 = extract<23:16>(v2805)
  t335 = extract<15:8>(v2805)
  t336 = extract<63:56>(v2818)
  t337 = extract<55:48>(v2818)
  t338 = extract<47:40>(v2818)
  t339 = extract<39:32>(v2818)
  t340 = extract<31:24>(v2818)
  t341 = extract<23:16>(v2818)
  t342 = extract<15:8>(v2818)
  t343 = extract<63:56>(v2956)
  t344 = extract<55:48>(v2956)
  t345 = extract<47:40>(v2956)
  t346 = extract<39:32>(v2956)
  t347 = extract<31:24>(v2956)
  t348 = extract<23:16>(v2956)
  t349 = extract<15:8>(v2956)
  t350 = extract<63:56>(v2971)
  t351 = extract<55:48>(v2971)
  t352 = extract<47:40>(v2971)
  t353 = extract<39:32>(v2971)
  t354 = extract<31:24>(v2971)
  t355 = extract<23:16>(v2971)
  t356 = extract<15:8>(v2971)
  t357 = extract<63:56>(v2997)
  t358 = extract<55:48>(v2997)
  t359 = extract<47:40>(v2997)
  t360 = extract<39:32>(v2997)
  t361 = extract<31:24>(v2997)
  t362 = extract<23:16>(v2997)
  t363 = extract<15:8>(v2997)
  t364 = extract<63:56>(v3023)
  t365 = extract<55:48>(v3023)
  t366 = extract<47:40>(v3023)
  t367 = extract<39:32>(v3023)
  t368 = extract<31:24>(v3023)
  t369 = extract<23:16>(v3023)
  t370 = extract<15:8>(v3023)
  t371 = extract<63:56>(v3036)
  t372 = extract<55:48>(v3036)
  t373 = extract<47:40>(v3036)
  t374 = extract<39:32>(v3036)
  t375 = extract<31:24>(v3036)
  t376 = extract<23:16>(v3036)
  t377 = extract<15:8>(v3036)
  t378 = extract<63:56>(v3049)
  t379 = extract<55:48>(v3049)
  t380 = extract<47:40>(v3049)
  t381 = extract<39:32>(v3049)
  t382 = extract<31:24>(v3049)
  t383 = extract<23:16>(v3049)
  t384 = extract<15:8>(v3049)
  t385 = extract<63:56>(v3062)
  t386 = extract<55:48>(v3062)
  t387 = extract<47:40>(v3062)
  t388 = extract<39:32>(v3062)
  t389 = extract<31:24>(v3062)
  t390 = extract<23:16>(v3062)
  t391 = extract<15:8>(v3062)
  t392 = extract<63:56>(v3075)
  t393 = extract<55:48>(v3075)
  t394 = extract<47:40>(v3075)
  t395 = extract<39:32>(v3075)
  t396 = extract<31:24>(v3075)
  t397 = extract<23:16>(v3075)
  t398 = extract<15:8>(v3075)
  t399 = extract<63:56>(v3088)
  t400 = extract<55:48>(v3088)
  t401 = extract<47:40>(v3088)
  t402 = extract<39:32>(v3088)
  t403 = extract<31:24>(v3088)
  t404 = extract<23:16>(v3088)
  t405 = extract<15:8>(v3088)
  t406 = extract<63:56>(v3537)
  t407 = extract<55:48>(v3537)
  t408 = extract<47:40>(v3537)
  t409 = extract<39:32>(v3537)
  t410 = extract<31:24>(v3537)
  t411 = extract<23:16>(v3537)
  t412 = extract<15:8>(v3537)
  t413 = (extract<31:0>(v3537) >> 0x1f)
  t414 = extract<63:56>(v3698)
  t415 = extract<55:48>(v3698)
  t416 = extract<47:40>(v3698)
  t417 = extract<39:32>(v3698)
  t418 = extract<31:24>(v3697)
  t419 = extract<23:16>(v3697)
  t420 = extract<15:8>(v3697)
  t421 = (v6251 - v6258)
  t422 = (extract<31:0>(v6290) & extract<31:0>(v6185))
  t423 = extract<63:56>(v6293)
  t424 = extract<55:48>(v6293)
  t425 = extract<47:40>(v6293)
  t426 = extract<39:32>(v6293)
  t427 = extract<31:24>(v6292)
  t428 = extract<23:16>(v6292)
  t429 = extract<15:8>(v6292)
  t430 = extract<63:56>(v6406)
  t431 = extract<55:48>(v6406)
  t432 = extract<47:40>(v6406)
  t433 = extract<39:32>(v6406)
  t434 = extract<31:24>(v6406)
  t435 = extract<23:16>(v6406)
  t436 = extract<15:8>(v6406)
  t437 = (0x1 & v3719)
  t438 = zext<?>(v6878)
  t439 = extract<63:56>(v6880)
  t440 = extract<55:48>(v6880)
  t441 = extract<47:40>(v6880)
  t442 = extract<39:32>(v6880)
  t443 = extract<31:24>(v6879)
  t444 = extract<23:16>(v6879)
  t445 = extract<15:8>(v6879)
  t446 = extract<63:56>(v7194)
  t447 = extract<55:48>(v7194)
  t448 = extract<47:40>(v7194)
  t449 = extract<39:32>(v7194)
  t450 = extract<31:24>(v7194)
  t451 = extract<23:16>(v7194)
  t452 = extract<15:8>(v7194)
  t453 = extract<63:56>(v7549)
  t454 = extract<55:48>(v7549)
  t455 = extract<47:40>(v7549)
  t456 = extract<39:32>(v7549)
  t457 = extract<31:24>(v7549)
  t458 = extract<23:16>(v7549)
  t459 = extract<15:8>(v7549)
  t460 = extract<63:56>(v7750)
  t461 = extract<55:48>(v7750)
  t462 = extract<47:40>(v7750)
  t463 = extract<39:32>(v7750)
  t464 = extract<63:56>(v7772)
  t465 = extract<55:48>(v7772)
  t466 = extract<47:40>(v7772)
  t467 = extract<39:32>(v7772)
  t468 = extract<31:24>(v7772)
  t469 = extract<23:16>(v7772)
  t470 = extract<15:8>(v7772)
  t471 = extract<63:56>(v7802)
  t472 = extract<55:48>(v7802)
  t473 = extract<47:40>(v7802)
  t474 = extract<39:32>(v7802)
  t475 = extract<31:24>(v7802)
  t476 = extract<23:16>(v7802)
  t477 = extract<15:8>(v7802)
  t478 = extract<63:56>(v7820)
  t479 = extract<55:48>(v7820)
  t480 = extract<47:40>(v7820)
  t481 = extract<39:32>(v7820)
  t482 = extract<31:24>(v7820)
  t483 = extract<23:16>(v7820)
  t484 = extract<15:8>(v7820)
  t485 = extract<63:56>(v7890)
  t486 = extract<55:48>(v7890)
  t487 = extract<47:40>(v7890)
  t488 = extract<39:32>(v7890)
  t489 = extract<31:24>(v7890)
  t490 = extract<23:16>(v7890)
  t491 = extract<15:8>(v7890)
  t492 = extract<63:56>(v7928)
  t493 = extract<55:48>(v7928)
  t494 = extract<47:40>(v7928)
  t495 = extract<39:32>(v7928)
  t496 = extract<31:24>(v7928)
  t497 = extract<23:16>(v7928)
  t498 = extract<15:8>(v7928)
  t499 = extract<63:56>(v8190)
  t500 = extract<55:48>(v8190)
  t501 = extract<47:40>(v8190)
  t502 = extract<39:32>(v8190)
  t503 = extract<31:24>(v8190)
  t504 = extract<23:16>(v8190)
  t505 = extract<15:8>(v8190)
  t506 = extract<63:56>(v8260)
  t507 = extract<55:48>(v8260)
  t508 = extract<47:40>(v8260)
  t509 = extract<39:32>(v8260)
  t510 = extract<31:24>(v8260)
  t511 = extract<23:16>(v8260)
  t512 = extract<15:8>(v8260)
  t513 = extract<63:56>(v8434)
  t514 = extract<55:48>(v8434)
  t515 = extract<47:40>(v8434)
  t516 = extract<39:32>(v8434)
  t517 = extract<31:24>(v8434)
  t518 = extract<23:16>(v8434)
  t519 = extract<15:8>(v8434)
  t520 = extract<63:56>(v8447)
  t521 = extract<55:48>(v8447)
  t522 = extract<47:40>(v8447)
  t523 = extract<39:32>(v8447)
  t524 = extract<31:24>(v8447)
  t525 = extract<23:16>(v8447)
  t526 = extract<15:8>(v8447)
  t527 = extract<63:56>(v8460)
  t528 = extract<55:48>(v8460)
  t529 = extract<47:40>(v8460)
  t530 = extract<39:32>(v8460)
  t531 = extract<31:24>(v8460)
  t532 = extract<23:16>(v8460)
  t533 = extract<15:8>(v8460)
  t534 = extract<63:56>(v8473)
  t535 = extract<55:48>(v8473)
  t536 = extract<47:40>(v8473)
  t537 = extract<39:32>(v8473)
  t538 = extract<31:24>(v8473)
  t539 = extract<23:16>(v8473)
  t540 = extract<15:8>(v8473)
  t541 = extract<63:56>(v8486)
  t542 = extract<55:48>(v8486)
  t543 = extract<47:40>(v8486)
  t544 = extract<39:32>(v8486)
  t545 = extract<31:24>(v8486)
  t546 = extract<23:16>(v8486)
  t547 = extract<15:8>(v8486)
  t548 = extract<63:56>(v8022)
  t549 = extract<55:48>(v8022)
  t550 = extract<47:40>(v8022)
  t551 = extract<39:32>(v8022)
  t552 = extract<31:24>(v8022)
  t553 = extract<23:16>(v8022)
  t554 = extract<15:8>(v8022)
  t555 = extract<63:56>(v8703)
  t556 = extract<55:48>(v8703)
  t557 = extract<47:40>(v8703)
  t558 = extract<39:32>(v8703)
  t559 = extract<31:24>(v8703)
  t560 = extract<23:16>(v8703)
  t561 = extract<15:8>(v8703)
  t562 = extract<63:56>(v8901)
  t563 = extract<55:48>(v8901)
  t564 = extract<47:40>(v8901)
  t565 = extract<39:32>(v8901)
  t566 = extract<31:24>(v8901)
  t567 = extract<23:16>(v8901)
  t568 = extract<15:8>(v8901)
  t569 = extract<63:56>(v9038)
  t570 = extract<55:48>(v9038)
  t571 = extract<47:40>(v9038)
  t572 = extract<39:32>(v9038)
  t573 = extract<31:24>(v9038)
  t574 = extract<23:16>(v9038)
  t575 = extract<15:8>(v9038)
  t576 = extract<63:56>(v9075)
  t577 = extract<55:48>(v9075)
  t578 = extract<47:40>(v9075)
  t579 = extract<39:32>(v9075)
  t580 = extract<31:24>(v9075)
  t581 = extract<23:16>(v9075)
  t582 = extract<15:8>(v9075)
  t583 = extract<31:0>(v2805)
  t584 = extract<63:56>(v9121)
  t585 = extract<55:48>(v9121)
  t586 = extract<47:40>(v9121)
  t587 = extract<39:32>(v9121)
  t588 = extract<31:24>(v9121)
  t589 = extract<23:16>(v9121)
  t590 = extract<15:8>(v9121)
  t591 = extract<63:56>(v9225)
  t592 = extract<55:48>(v9225)
  t593 = extract<47:40>(v9225)
  t594 = extract<39:32>(v9225)
  t595 = extract<31:24>(v9225)
  t596 = extract<23:16>(v9225)
  t597 = extract<15:8>(v9225)
  t598 = extract<63:56>(v9307)
  t599 = extract<55:48>(v9307)
  t600 = extract<47:40>(v9307)
  t601 = extract<39:32>(v9307)
  t602 = extract<31:24>(v9307)
  t603 = extract<23:16>(v9307)
  t604 = extract<15:8>(v9307)
  t605 = extract<63:56>(v9506)
  t606 = extract<55:48>(v9506)
  t607 = extract<47:40>(v9506)
  t608 = extract<39:32>(v9506)
  t609 = extract<31:24>(v9506)
  t610 = extract<23:16>(v9506)
  t611 = extract<15:8>(v9506)
  t612 = extract<63:56>(v9735)
  t613 = extract<55:48>(v9735)
  t614 = extract<47:40>(v9735)
  t615 = extract<39:32>(v9735)
  t616 = extract<31:24>(v9735)
  t617 = extract<23:16>(v9735)
  t618 = extract<15:8>(v9735)
  t619 = extract<63:56>(v9986)
  t620 = extract<55:48>(v9986)
  t621 = extract<47:40>(v9986)
  t622 = extract<39:32>(v9986)
  t623 = extract<31:24>(v9986)
  t624 = extract<23:16>(v9986)
  t625 = extract<15:8>(v9986)
  t626 = extract<63:56>(v9994)
  t627 = extract<55:48>(v9994)
  t628 = extract<47:40>(v9994)
  t629 = extract<39:32>(v9994)
  t630 = extract<31:24>(v9994)
  t631 = extract<23:16>(v9994)
  t632 = extract<15:8>(v9994)
  t633 = extract<63:56>(v10026)
  t634 = extract<55:48>(v10026)
  t635 = extract<47:40>(v10026)
  t636 = extract<39:32>(v10026)
  t637 = extract<31:24>(v10026)
  t638 = extract<23:16>(v10026)
  t639 = extract<15:8>(v10026)
  t640 = extract<63:56>(v10024)
  t641 = extract<55:48>(v10024)
  t642 = extract<47:40>(v10024)
  t643 = extract<39:32>(v10024)
  t644 = extract<31:24>(v10024)
  t645 = extract<23:16>(v10024)
  t646 = extract<15:8>(v10024)
  t647 = extract<7:0>(v10172)
  t648 = (0x2 * extract<7:0>(v10172))
  t649 = (0x3 * extract<7:0>(v10172))
  t650 = (0x4 * extract<7:0>(v10172))
  t651 = (0x5 * extract<7:0>(v10172))
  t652 = (0x6 * extract<7:0>(v10172))
  t653 = (0x7 * extract<7:0>(v10172))
  t654 = (0x8 * extract<7:0>(v10172))
  t655 = (0x9 * extract<7:0>(v10172))
  t656 = (0xa * extract<7:0>(v10172))
  t657 = (0xb * extract<7:0>(v10172))
  t658 = (0xc * extract<7:0>(v10172))
  t659 = (0xd * extract<7:0>(v10172))
  t660 = (0xe * extract<7:0>(v10172))
  t661 = (0xf * extract<7:0>(v10172))
  t662 = (0x10 * extract<7:0>(v10172))
  t663 = (0x11 * extract<7:0>(v10172))
  t664 = (0x12 * extract<7:0>(v10172))
  t665 = (0x13 * extract<7:0>(v10172))
  t666 = (0x14 * extract<7:0>(v10172))
  t667 = (0x15 * extract<7:0>(v10172))
  t668 = (0x16 * extract<7:0>(v10172))
  t669 = (0x17 * extract<7:0>(v10172))
  t670 = (0x18 * extract<7:0>(v10172))
  t671 = (0x19 * extract<7:0>(v10172))
  t672 = (0x1a * extract<7:0>(v10172))
  t673 = (0x1b * extract<7:0>(v10172))
  t674 = (0x1c * extract<7:0>(v10172))
  t675 = (0x1d * extract<7:0>(v10172))
  t676 = (0x1e * extract<7:0>(v10172))
  t677 = (0x1f * extract<7:0>(v10172))
  t678 = (0x20 * extract<7:0>(v10172))
  t679 = (0x21 * extract<7:0>(v10172))
  t680 = (0x22 * extract<7:0>(v10172))
  t681 = (0x23 * extract<7:0>(v10172))
  t682 = (0x24 * extract<7:0>(v10172))
  t683 = (0x25 * extract<7:0>(v10172))
  t684 = (0x26 * extract<7:0>(v10172))
  t685 = (0x27 * extract<7:0>(v10172))
  t686 = (0x28 * extract<7:0>(v10172))
  t687 = (0x29 * extract<7:0>(v10172))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141157fba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407633fe: mov rbp, rsp
    rbp = v2770;

    // 0x140763408: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140763413: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14076341f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140763428: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14076346b: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14076347d: mov rsi, rax
    rsi = v2895;

    // 0x140763499: imul rdi, r10
    rdi = v2915;

    // 0x1407634a3: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x1407634b8: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1407634c4: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1407634d3: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1407634e2: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1407634f1: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1407634fd: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14076350c: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14076351b: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14076352a: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x140763539: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140763563: mov rsi, rax
    rsi = v2895;

    // 0x140763576: imul rdi, r10
    rdi = v3135;

    // 0x14076359b: mov rsi, rax
    rsi = v2895;

    // 0x1407635ae: imul rdi, r10
    rdi = v3197;

    // 0x1407635d3: mov rsi, rax
    rsi = v2895;

    // 0x1407635e6: imul rdi, r10
    rdi = v3259;

    // 0x14076360b: mov rsi, rax
    rsi = v2895;

    // 0x14076361e: imul rdi, r10
    rdi = v3321;

    // 0x140763643: mov rsi, rax
    rsi = v2895;

    // 0x140763656: imul rdi, r10
    rdi = v3383;

    // 0x14076367b: mov rsi, rax
    rsi = v2895;

    // 0x14076368e: imul rdi, r10
    rdi = v3445;

    // 0x1407636b3: mov rsi, rax
    rsi = v2895;

    // 0x1407636c6: imul rdi, r10
    rdi = v3507;

    // 0x1407636da: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3062;

    // 0x1407636f2: mov rsi, rax
    rsi = v2895;

    // 0x140763705: imul rdi, r10
    rdi = v3571;

    // 0x140763731: mov rsi, r14
    rsi = v3629;

    // 0x140763768: shr r9d, 0x1f
    r9 = t1;

    // 0x14076376c: imul rdi, r9
    rdi = t2;

    // 0x140763770: mov r15, r9
    r15 = v3698;

    // 0x140763777: add r8, rdi
    r8 = t3;

    // 0x14076377a: imul r8, r10
    r8 = v3722;

    // 0x140763788: add rsi, r8
    rsi = t4;

    // 0x1407637e0: imul rsi, r10
    rsi = v3784;

    // 0x1407637f5: mov rdx, r11
    rdx = v2831;

    // 0x140763803: mov r9, qword ptr [rbp - 0x88]
    r9 = v2984;

    // 0x14076381d: imul rdi, r10
    rdi = v3888;

    // 0x140763821: mov r11, r10
    r11 = v2889;

    // 0x14076382b: mov r10, r9
    r10 = v3868;

    // 0x14076384f: mov rax, r13
    rax = v3763;

    // 0x14076386d: or rcx, rsi
    rcx = v3957;

    // 0x140763873: mov rsi, r13
    rsi = v3763;

    // 0x140763895: or rcx, rdi
    rcx = v4063;

    // 0x1407638a5: mov r9, r14
    r9 = v3629;

    // 0x1407638a8: mov rdx, r10
    rdx = v3921;

    // 0x1407638c2: imul r10, r15
    r10 = t5;

    // 0x1407638c9: add r8, r10
    r8 = t6;

    // 0x1407638cc: sub r8, rcx
    r8 = t7;

    // 0x1407638d9: add r9, r8
    r9 = t8;

    // 0x1407638dc: imul r9, r11
    r9 = v4157;

    // 0x1407638ee: mov r8, rcx
    r8 = v4169;

    // 0x1407638f1: mov rdx, rcx
    rdx = v4169;

    // 0x1407638f4: xor r8, r10
    r8 = v4171;

    // 0x1407638fb: mov rcx, r8
    rcx = v4184;

    // 0x140763902: mov r9, r8
    r9 = v4184;

    // 0x140763919: mov rbx, rdx
    rbx = v4175;

    // 0x14076391c: xor rbx, r11
    rbx = v4220;

    // 0x140763923: mov rcx, rbx
    rcx = v4231;

    // 0x14076392a: mov rdi, rbx
    rdi = v4231;

    // 0x14076394c: mov r11, rdx
    r11 = v4175;

    // 0x140763953: xor r11, r10
    r11 = v4282;

    // 0x14076395a: mov rcx, r11
    rcx = v4304;

    // 0x140763961: mov rbx, r11
    rbx = v4304;

    // 0x140763993: mov r9, r14
    r9 = v3629;

    // 0x140763996: sub r9, r13
    r9 = v4380;

    // 0x14076399b: or r10, rcx
    r10 = v4335;

    // 0x1407639ab: mov r11, rdx
    r11 = v4175;

    // 0x1407639ae: xor r11, r10
    r11 = v4406;

    // 0x1407639b5: mov rcx, r11
    rcx = v4417;

    // 0x1407639bc: mov r15, r11
    r15 = v4417;

    // 0x1407639e8: imul r9, rdi
    r9 = v4382;

    // 0x1407639f7: mov rcx, rbx
    rcx = v4500;

    // 0x140763a01: sub rcx, r13
    rcx = v4502;

    // 0x140763a07: add r9, r13
    r9 = v4485;

    // 0x140763a0a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2889;

    // 0x140763a0e: imul rcx, rdx
    rcx = v4523;

    // 0x140763a2e: mov r9, rax
    r9 = v4575;

    // 0x140763a35: or r11, r9
    r11 = v4551;

    // 0x140763a63: mov r10, r15
    r10 = v4545;

    // 0x140763a6d: mov rcx, r10
    rcx = v4652;

    // 0x140763a74: mov rax, r10
    rax = v4652;

    // 0x140763a7e: or r11, rsi
    r11 = v4634;

    // 0x140763a92: mov r10, r15
    r10 = v4545;

    // 0x140763a95: mov rsi, r15
    rsi = v4545;

    // 0x140763a9f: mov rcx, r10
    rcx = v4712;

    // 0x140763aa6: mov r8, r10
    r8 = v4712;

    // 0x140763ad1: mov r10, r15
    r10 = v4545;

    // 0x140763adb: mov rcx, r10
    rcx = v4779;

    // 0x140763ae2: mov r15, r10
    r15 = v4779;

    // 0x140763b15: mov r10, rsi
    r10 = v4703;

    // 0x140763b1f: mov rcx, r10
    rcx = v4862;

    // 0x140763b26: mov r15, r10
    r15 = v4862;

    // 0x140763b55: mov rax, rcx
    rax = v4923;

    // 0x140763b58: or rax, rdi
    rax = v4478;

    // 0x140763b62: imul r14, rax
    r14 = v4961;

    // 0x140763b66: mov rax, rbx
    rax = v4500;

    // 0x140763b73: imul rax, rdx
    rax = v4985;

    // 0x140763b85: mov r13, qword ptr [rbp - 0x40]
    r13 = v2831;

    // 0x140763b8c: mov r10, qword ptr [rbp - 0x18]
    r10 = v3633;

    // 0x140763ba4: mov r12, rax
    r12 = v4997;

    // 0x140763bae: mov rcx, r12
    rcx = v5042;

    // 0x140763bb5: mov r11, r12
    r11 = v5042;

    // 0x140763bdd: mov r12, rax
    r12 = v4997;

    // 0x140763be7: mov rcx, r12
    rcx = v5103;

    // 0x140763bee: mov r10, r12
    r10 = v5103;

    // 0x140763bf5: shr r10, cl
    r10 = v5118;

    // 0x140763c0c: mov r9, rax
    r9 = v4997;

    // 0x140763c16: mov rcx, r9
    rcx = v5161;

    // 0x140763c1d: mov r12, r9
    r12 = v5161;

    // 0x140763c66: mov rcx, rax
    rcx = v5251;

    // 0x140763c6d: mov r15, rax
    r15 = v5251;

    // 0x140763c93: mov rbx, rcx
    rbx = v5315;

    // 0x140763ca0: mov r9, rsi
    r9 = v4703;

    // 0x140763caa: mov rcx, r9
    rcx = v5330;

    // 0x140763cb1: mov r10, r9
    r10 = v5330;

    // 0x140763cbe: mov r12, rbx
    r12 = v5359;

    // 0x140763cd2: mov r11, rsi
    r11 = v4703;

    // 0x140763cdc: mov rcx, r11
    rcx = v5390;

    // 0x140763ce3: mov r9, r11
    r9 = v5390;

    // 0x140763d0e: mov r11, rsi
    r11 = v4703;

    // 0x140763d1c: mov rcx, r11
    rcx = v5468;

    // 0x140763d23: mov r15, r11
    r15 = v5468;

    // 0x140763d5f: mov rcx, rsi
    rcx = v5549;

    // 0x140763d66: mov r15, rsi
    r15 = v5549;

    // 0x140763d92: mov r15, rax
    r15 = v5610;

    // 0x140763d9f: mov r9, r13
    r9 = v5001;

    // 0x140763da5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4090;

    // 0x140763db9: mov r11, qword ptr [rbp - 0x88]
    r11 = v2984;

    // 0x140763dc0: mov rdi, r11
    rdi = v5650;

    // 0x140763dc3: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2891;

    // 0x140763dd0: mov rbx, qword ptr [rbp - 8]
    rbx = v3698;

    // 0x140763dd4: imul rcx, rbx
    rcx = t9;

    // 0x140763ddb: add rdi, rcx
    rdi = t10;

    // 0x140763dde: mov rax, qword ptr [rbp - 0x78]
    rax = v4943;

    // 0x140763de2: or rax, r15
    rax = v5694;

    // 0x140763de5: mov rsi, r15
    rsi = v5617;

    // 0x140763dec: mov r15, r12
    r15 = v5366;

    // 0x140763df6: or rax, r12
    rax = v5696;

    // 0x140763e00: imul r14, rax
    r14 = v5073;

    // 0x140763e04: sub rdi, r14
    rdi = t11;

    // 0x140763e11: add rax, rdi
    rax = t12;

    // 0x140763e17: mov rdi, r10
    rdi = v5654;

    // 0x140763e1d: mov r13, qword ptr [rbp - 0x10]
    r13 = v2889;

    // 0x140763e21: imul rax, r13
    rax = v5761;

    // 0x140763e25: add rdx, rax
    rdx = t13;

    // 0x140763e35: mov r10, r9
    r10 = v5621;

    // 0x140763e38: mov r9, qword ptr [rbp - 0x18]
    r9 = v3633;

    // 0x140763e66: imul rcx, rbx
    rcx = t14;

    // 0x140763e6a: add r9, rcx
    r9 = t15;

    // 0x140763e91: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3088;

    // 0x140763e98: mov r14, rbx
    r14 = v5893;

    // 0x140763e9b: xor r14, r11
    r14 = t16;

    // 0x140763e9e: imul r14, r11
    r14 = t17;

    // 0x140763ea2: mov rcx, r14
    rcx = v5904;

    // 0x140763ea5: shr rcx, 0x3c
    rcx = t18;

    // 0x140763ea9: mov rdi, r14
    rdi = v5904;

    // 0x140763eac: shr rdi, 0x20
    rdi = t19;

    // 0x140763eb0: shr rdi, cl
    rdi = t20;

    // 0x140763eb6: xor rdi, r14
    rdi = t21;

    // 0x140763eb9: imul rdi, r11
    rdi = t22;

    // 0x140763ec7: mov r11, rbx
    r11 = v5893;

    // 0x140763eca: xor r11, rax
    r11 = t23;

    // 0x140763ecd: imul r11, rax
    r11 = t24;

    // 0x140763ed1: mov rcx, r11
    rcx = v5963;

    // 0x140763ed4: shr rcx, 0x3c
    rcx = t25;

    // 0x140763ed8: mov r12, r11
    r12 = v5963;

    // 0x140763edb: shr r12, 0x20
    r12 = t26;

    // 0x140763edf: shr r12, cl
    r12 = t27;

    // 0x140763ee2: xor r12, r11
    r12 = t28;

    // 0x140763ee5: imul r12, rax
    r12 = t29;

    // 0x140763ee9: imul r9, r13
    r9 = v5864;

    // 0x140763eed: mov r13, r15
    r13 = v5716;

    // 0x140763ef0: or r13, rsi
    r13 = v5703;

    // 0x140763f05: xor r12, rdi
    r12 = t30;

    // 0x140763f14: xor r15, r12
    r15 = t31;

    // 0x140763f17: setne al
    rax = t32;

    // 0x140763f28: mov r11, rbx
    r11 = v5893;

    // 0x140763f2b: xor r11, rax
    r11 = t33;

    // 0x140763f2e: imul r11, rax
    r11 = t34;

    // 0x140763f32: mov rcx, r11
    rcx = v6080;

    // 0x140763f35: shr rcx, 0x3c
    rcx = t35;

    // 0x140763f39: mov r12, r11
    r12 = v6080;

    // 0x140763f3c: shr r12, 0x20
    r12 = t36;

    // 0x140763f40: shr r12, cl
    r12 = t37;

    // 0x140763f43: xor r12, r11
    r12 = t38;

    // 0x140763f46: imul r12, rax
    r12 = t39;

    // 0x140763f4a: xor r12, rdi
    r12 = t40;

    // 0x140763f59: xor rax, r12
    rax = t41;

    // 0x140763f5c: setne cl
    rcx = t42;

    // 0x140763f69: or rax, r15
    rax = t43;

    // 0x140763f81: sete r11b
    r11 = t44;

    // 0x140763f8f: mov rdx, rbx
    rdx = v5893;

    // 0x140763f92: xor rdx, rax
    rdx = t45;

    // 0x140763f95: imul rdx, rax
    rdx = t46;

    // 0x140763f99: mov rcx, rdx
    rcx = v6198;

    // 0x140763f9c: shr rcx, 0x3c
    rcx = t47;

    // 0x140763fa0: mov r15, rdx
    r15 = v6198;

    // 0x140763fa3: shr r15, 0x20
    r15 = t48;

    // 0x140763fa7: shr r15, cl
    r15 = t49;

    // 0x140763fb5: xor r15, rdx
    r15 = t50;

    // 0x140763fb8: imul r15, rax
    r15 = t51;

    // 0x140763fbc: xor r15, rdi
    r15 = t52;

    // 0x140763fce: setne cl
    rcx = t53;

    // 0x140763fdd: sete al
    rax = t54;

    // 0x140763fe0: and eax, r11d
    rax = t55;

    // 0x140763fe3: mov rsi, rax
    rsi = v6293;

    // 0x140763ff7: mov rdx, rbx
    rdx = v5893;

    // 0x140763ffa: xor rdx, rax
    rdx = t56;

    // 0x140763ffd: imul rdx, rax
    rdx = t57;

    // 0x140764001: mov rcx, rdx
    rcx = v6324;

    // 0x140764004: shr rcx, 0x3c
    rcx = t58;

    // 0x140764008: mov r9, rdx
    r9 = v6324;

    // 0x14076400b: shr r9, 0x20
    r9 = t59;

    // 0x14076400f: shr r9, cl
    r9 = t60;

    // 0x140764012: xor r9, rdx
    r9 = t61;

    // 0x140764015: mov r10, r9
    r10 = v6353;

    // 0x140764022: mov r9, qword ptr [rbp - 0x30]
    r9 = v4703;

    // 0x14076402d: mov rcx, r9
    rcx = v6373;

    // 0x140764034: mov r11, r9
    r11 = v6373;

    // 0x14076403e: imul r10, rax
    r10 = t62;

    // 0x140764042: xor r10, rdi
    r10 = t63;

    // 0x14076405d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4175;

    // 0x140764061: xor rdx, rax
    rdx = v6435;

    // 0x140764068: mov rcx, rdx
    rcx = v6446;

    // 0x14076406f: mov rdi, rdx
    rdi = v6446;

    // 0x14076408e: mov rdx, rdi
    rdx = v6504;

    // 0x140764098: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2889;

    // 0x14076409e: and al, byte ptr [rbp - 8]
    rax = t64;

    // 0x1407640c6: add r9, r10
    r9 = t65;

    // 0x1407640c9: add r9, r8
    r9 = v6551;

    // 0x1407640cc: imul r9, rsi
    r9 = t66;

    // 0x1407640d0: sub r8, r9
    r8 = t67;

    // 0x1407640e0: add rsi, r8
    rsi = t68;

    // 0x1407640e8: sub r8, rsi
    r8 = v6571;

    // 0x1407640f8: add rdi, r8
    rdi = t69;

    // 0x1407640fb: imul rdi, qword ptr [rbp - 0x80]
    rdi = v6619;

    // 0x140764100: mov rax, qword ptr [rbp - 0x40]
    rax = v2831;

    // 0x14076410d: sub r8, rdi
    r8 = t70;

    // 0x14076411a: add r14, r8
    r14 = t71;

    // 0x14076411d: imul r14, rax
    r14 = v6661;

    // 0x140764121: mov r15, r8
    r15 = v6651;

    // 0x140764124: sub r15, r14
    r15 = t72;

    // 0x140764131: mov r10, qword ptr [rbp - 0x28]
    r10 = v4175;

    // 0x140764135: mov rax, r10
    rax = v6685;

    // 0x140764138: xor rax, r12
    rax = v6683;

    // 0x14076413f: mov rcx, rax
    rcx = v6696;

    // 0x140764146: mov rdx, rax
    rdx = v6696;

    // 0x14076415a: add rbx, r15
    rbx = t73;

    // 0x14076416e: mov r12, r10
    r12 = v6685;

    // 0x140764171: xor r12, rax
    r12 = v6746;

    // 0x140764178: mov rcx, r12
    rcx = v6757;

    // 0x14076417f: mov r15, r12
    r15 = v6757;

    // 0x14076419d: xor r10, r11
    r10 = v6804;

    // 0x1407641a4: mov rcx, r10
    rcx = v6813;

    // 0x1407641ab: mov r12, r10
    r12 = v6813;

    // 0x1407641d9: movzx r10d, byte ptr [rbp - 8]
    r10 = t74;

    // 0x1407641e2: imul rbx, r10
    rbx = t75;

    // 0x1407641f9: mov r11, qword ptr [rbp - 0x28]
    r11 = v4175;

    // 0x1407641fd: mov r15, r11
    r15 = v6915;

    // 0x140764200: xor r15, r10
    r15 = v6913;

    // 0x140764207: mov rcx, r15
    rcx = v6926;

    // 0x14076420e: mov r12, r15
    r12 = v6926;

    // 0x14076423c: mov r15, rcx
    r15 = v6989;

    // 0x140764249: mov r10, r11
    r10 = v6915;

    // 0x14076424c: xor r10, rax
    r10 = v6998;

    // 0x140764253: mov rcx, r10
    rcx = v7009;

    // 0x14076425a: mov r12, r10
    r12 = v7009;

    // 0x140764275: add r8, r12
    r8 = t76;

    // 0x140764278: sub r8, r14
    r8 = t77;

    // 0x14076427b: sub r8, rbx
    r8 = t78;

    // 0x140764288: add rax, r8
    rax = t79;

    // 0x14076428b: add r13, qword ptr [rbp - 0xd0]
    r13 = v2792;

    // 0x140764292: add r13, r9
    r13 = t80;

    // 0x140764295: add r13, rsi
    r13 = v7109;

    // 0x140764298: add r13, rdi
    r13 = t81;

    // 0x14076429b: add r13, r14
    r13 = t82;

    // 0x14076429e: add r13, rbx
    r13 = t83;

    // 0x1407642ab: add rcx, r13
    rcx = t84;

    // 0x1407642ae: mov rsi, rcx
    rsi = v7151;

    // 0x1407642b1: mov r9, qword ptr [rbp - 0x40]
    r9 = v2831;

    // 0x1407642bd: mov r10, qword ptr [rbp - 0x30]
    r10 = v4703;

    // 0x1407642ca: add rsi, rax
    rsi = v7159;

    // 0x1407642fb: add r10, rax
    r10 = v7227;

    // 0x1407642fe: mov r11, qword ptr [rbp - 0x20]
    r11 = v6009;

    // 0x140764302: mov rbx, r11
    rbx = v7239;

    // 0x140764313: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2805;

    // 0x14076431a: imul rsi, r8
    rsi = t85;

    // 0x14076431e: sub rax, rbx
    rax = v7221;

    // 0x140764321: add rsi, rax
    rsi = v7251;

    // 0x140764324: mov r12, qword ptr [rbp - 0x98]
    r12 = v6293;

    // 0x14076432b: imul rsi, r12
    rsi = t86;

    // 0x14076432f: sub r10, rbx
    r10 = v7231;

    // 0x140764332: sub r10, rsi
    r10 = t87;

    // 0x140764335: add rbx, rcx
    rbx = v7215;

    // 0x140764338: imul rdx, r8
    rdx = t88;

    // 0x140764345: mov r9, qword ptr [rbp - 0x28]
    r9 = v4175;

    // 0x140764349: mov rdi, r9
    rdi = v7322;

    // 0x14076434f: add rdx, rax
    rdx = v7301;

    // 0x140764352: sub rdx, rsi
    rdx = t89;

    // 0x140764355: add rdi, rax
    rdi = v7255;

    // 0x140764358: sub rdi, rsi
    rdi = t90;

    // 0x140764365: imul rcx, r8
    rcx = t91;

    // 0x140764369: add rcx, rax
    rcx = v7367;

    // 0x14076436c: sub rcx, rsi
    rcx = t92;

    // 0x14076436f: add rax, r8
    rax = v7249;

    // 0x140764372: sub rax, rsi
    rax = t93;

    // 0x140764375: add rbx, rsi
    rbx = v7273;

    // 0x140764378: mov rsi, r10
    rsi = v7285;

    // 0x140764380: sub rdx, rsi
    rdx = v7341;

    // 0x140764383: sub rdi, rsi
    rdi = v7357;

    // 0x140764386: sub rcx, rsi
    rcx = v7379;

    // 0x140764389: sub rax, rsi
    rax = v7395;

    // 0x14076438c: add rbx, rsi
    rbx = v7403;

    // 0x14076438f: imul rdx, qword ptr [rbp - 0x80]
    rdx = v7417;

    // 0x140764394: sub rdi, rdx
    rdi = t94;

    // 0x140764397: sub rcx, rdx
    rcx = t95;

    // 0x14076439a: sub rax, rdx
    rax = t96;

    // 0x14076439d: add rbx, rdx
    rbx = t97;

    // 0x1407643a0: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6633;

    // 0x1407643a7: imul rdi, r14
    rdi = v7461;

    // 0x1407643ab: sub rcx, rdi
    rcx = t98;

    // 0x1407643ae: sub rax, rdi
    rax = t99;

    // 0x1407643b1: add rbx, rdi
    rbx = t100;

    // 0x1407643b4: mov r13, qword ptr [rbp - 8]
    r13 = v6880;

    // 0x1407643b8: imul rcx, r13
    rcx = t101;

    // 0x1407643bc: sub rax, rcx
    rax = t102;

    // 0x1407643bf: add rbx, rcx
    rbx = t103;

    // 0x1407643c6: add rbx, rax
    rbx = v7537;

    // 0x1407643e8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2818;

    // 0x1407643ec: imul rcx, rdi
    rcx = t104;

    // 0x1407643f0: add rcx, rax
    rcx = v7578;

    // 0x1407643f3: mov rbx, r11
    rbx = v7239;

    // 0x1407643f6: mov r10, r11
    r10 = v7239;

    // 0x140764407: imul rdx, rdi
    rdx = t105;

    // 0x14076440b: sub rax, rbx
    rax = v7570;

    // 0x14076440e: add rdx, rax
    rdx = v7600;

    // 0x140764411: imul rdx, r12
    rdx = t106;

    // 0x140764415: sub rcx, rbx
    rcx = v7582;

    // 0x140764418: sub rcx, rdx
    rcx = t107;

    // 0x140764429: add rbx, rsi
    rbx = v7642;

    // 0x14076442c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3023;

    // 0x140764430: add rsi, rax
    rsi = v7654;

    // 0x140764433: sub rsi, rdx
    rsi = t108;

    // 0x140764436: add rax, rdi
    rax = v7576;

    // 0x140764439: sub rax, rdx
    rax = t109;

    // 0x14076443c: add rbx, rdx
    rbx = v7620;

    // 0x14076443f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4943;

    // 0x140764443: imul rcx, rdx
    rcx = v7632;

    // 0x140764447: sub rsi, rcx
    rsi = t110;

    // 0x14076444a: sub rax, rcx
    rax = t111;

    // 0x14076444d: add rbx, rcx
    rbx = t112;

    // 0x140764450: mov rcx, r14
    rcx = v7493;

    // 0x140764453: imul rsi, r14
    rsi = v7702;

    // 0x140764457: sub rax, rsi
    rax = t113;

    // 0x14076445a: add rbx, rsi
    rbx = t114;

    // 0x14076445d: mov rsi, r15
    rsi = v6996;

    // 0x140764460: or rsi, r13
    rsi = v7523;

    // 0x140764467: imul rax, rsi
    rax = t115;

    // 0x14076446b: add rbx, rax
    rbx = t116;

    // 0x140764475: mov rax, qword ptr [rbp - 0x100]
    rax = v6143;

    // 0x14076447c: or rax, qword ptr [rbp - 0xf8]
    rax = t117;

    // 0x140764483: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6056;

    // 0x140764487: or rsi, rax
    rsi = t118;

    // 0x14076448e: or rcx, r13
    rcx = t119;

    // 0x140764495: mov rax, rdx
    rax = v7696;

    // 0x140764498: or rax, rcx
    rax = t120;

    // 0x14076449b: mov rcx, rsi
    rcx = v7802;

    // 0x1407644a2: or rcx, r15
    rcx = v7847;

    // 0x1407644a5: or rcx, rax
    rcx = t121;

    // 0x1407644b2: imul rdx, rcx
    rdx = t122;

    // 0x1407644c0: add rcx, rdx
    rcx = t123;

    // 0x1407644c3: imul rcx, qword ptr [rbp - 0x58]
    rcx = t124;

    // 0x1407644cc: or rax, r15
    rax = v7840;

    // 0x1407644cf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5617;

    // 0x1407644d3: or rcx, r12
    rcx = v7271;

    // 0x1407644d6: or rcx, rax
    rcx = t125;

    // 0x1407644d9: or rcx, qword ptr [rbp - 0x108]
    rcx = v7921;

    // 0x1407644e0: mov r14, rcx
    r14 = v7928;

    // 0x1407644f1: mov r13, qword ptr [rbp - 0x60]
    r13 = v2971;

    // 0x1407644f5: imul rcx, r13
    rcx = t126;

    // 0x1407644f9: sub r13, rdi
    r13 = t127;

    // 0x1407644fc: mov rdx, r11
    rdx = v7239;

    // 0x140764503: sub rcx, rdi
    rcx = t128;

    // 0x140764506: lea rsi, [rdx + rdi]
    rsi = v7576;

    // 0x14076450a: sub rcx, rdx
    rcx = v7970;

    // 0x14076450d: sub r13, rdx
    r13 = v7956;

    // 0x140764510: imul rcx, r12
    rcx = t129;

    // 0x140764514: mov r15, r12
    r15 = v7271;

    // 0x140764517: add rsi, rcx
    rsi = t130;

    // 0x14076451a: sub r13, rcx
    r13 = t131;

    // 0x14076451d: imul r13, rax
    r13 = t132;

    // 0x140764521: add r13, rsi
    r13 = t133;

    // 0x14076452e: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2891;

    // 0x140764543: mov rdi, r9
    rdi = v7322;

    // 0x140764546: xor rdi, rsi
    rdi = v8038;

    // 0x14076454d: mov rcx, rdi
    rcx = v8049;

    // 0x140764554: mov rdx, rdi
    rdx = v8049;

    // 0x14076457c: xor r9, rax
    r9 = v8099;

    // 0x140764583: mov rcx, r9
    rcx = v8108;

    // 0x14076458a: mov rdi, r9
    rdi = v8108;

    // 0x1407645b8: mov rax, qword ptr [rbp - 0x90]
    rax = v2956;

    // 0x1407645bf: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6172;

    // 0x1407645c6: sub rax, rcx
    rax = v8174;

    // 0x1407645c9: imul rax, r14
    rax = t134;

    // 0x1407645cd: add rax, rcx
    rax = v8186;

    // 0x1407645e9: mov rdi, r10
    rdi = v7592;

    // 0x140764602: sub r10, rdi
    r10 = v8236;

    // 0x140764612: mov rax, r10
    rax = v8250;

    // 0x140764615: imul rax, r15
    rax = t135;

    // 0x14076461d: sub r11, rdi
    r11 = v8080;

    // 0x140764620: sub r11, rax
    r11 = t136;

    // 0x14076463d: mov rax, r12
    rax = v8032;

    // 0x140764650: mov rsi, r8
    rsi = v8166;

    // 0x14076467b: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x140764682: mov r9, qword ptr [rbp - 0x10]
    r9 = v7194;

    // 0x14076468a: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7549;

    // 0x140764696: mov r9, qword ptr [rbp - 0xe8]
    r9 = v7772;

    // 0x1407646a2: mov r9, qword ptr [rbp - 0x58]
    r9 = v7890;

    // 0x1407646ab: mov r9, qword ptr [rbp - 0x90]
    r9 = v8190;

    // 0x1407646e8: or rdx, rax
    rdx = v8545;

    // 0x1407646f9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8260;

    // 0x1407646fd: sub rbx, rcx
    rbx = t137;

    // 0x140764700: sub rbx, rdi
    rbx = v8576;

    // 0x140764703: add rbx, rax
    rbx = t138;

    // 0x140764706: sub rbx, r11
    rbx = v8592;

    // 0x140764713: add rbx, rax
    rbx = t139;

    // 0x140764716: mov r15, qword ptr [rbp - 0x80]
    r15 = v4478;

    // 0x14076471a: imul rbx, r15
    rbx = v8610;

    // 0x14076471e: mov rax, qword ptr [rbp - 0x50]
    rax = v7820;

    // 0x140764722: or rax, qword ptr [rbp - 0x38]
    rax = v8624;

    // 0x140764726: sub r10, rcx
    r10 = t140;

    // 0x140764729: sub r10, r11
    r10 = v8633;

    // 0x14076472c: sub r10, rbx
    r10 = t141;

    // 0x14076472f: imul r10, rax
    r10 = t142;

    // 0x140764733: add rdi, qword ptr [rbp - 0x68]
    rdi = v8211;

    // 0x140764737: add rdi, rcx
    rdi = t143;

    // 0x14076473a: add rdi, r11
    rdi = v8669;

    // 0x14076473d: add rdi, rbx
    rdi = t144;

    // 0x14076474a: add rax, rdi
    rax = t145;

    // 0x14076474d: add rax, r10
    rax = t146;

    // 0x140764758: mov rax, qword ptr [rbp - 0x28]
    rax = v4175;

    // 0x14076475c: mov rcx, rax
    rcx = v8722;

    // 0x140764770: mov r10, rax
    r10 = v8722;

    // 0x14076477d: and rdi, r8
    rdi = v8748;

    // 0x140764798: or rax, r8
    rax = v8782;

    // 0x1407647a5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2831;

    // 0x1407647d0: or rdi, qword ptr [rbp - 0x170]
    rdi = v2859;

    // 0x1407647d7: mov r9, qword ptr [rbp - 0x158]
    r9 = v2997;

    // 0x1407647de: mov r8, r9
    r8 = v8876;

    // 0x1407647e1: sub r8, rax
    r8 = v8878;

    // 0x1407647e4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7750;

    // 0x1407647e8: or rdi, rbx
    rdi = v8888;

    // 0x1407647eb: imul rdi, r8
    rdi = t147;

    // 0x1407647ef: add rdi, rax
    rdi = v8897;

    // 0x140764804: mov r8, qword ptr [rbp - 0x160]
    r8 = v3010;

    // 0x14076480b: mov rdi, r8
    rdi = v8922;

    // 0x140764812: add r10, rdi
    r10 = v8926;

    // 0x140764815: mov r11, qword ptr [rbp - 0x18]
    r11 = v7802;

    // 0x140764819: mov r13, qword ptr [rbp - 0x78]
    r13 = v4943;

    // 0x14076481d: or r11, r13
    r11 = t148;

    // 0x140764824: add rdx, rdi
    rdx = v8831;

    // 0x140764827: sub rdx, r11
    rdx = v8953;

    // 0x14076484c: add rdx, r11
    rdx = v8949;

    // 0x14076484f: sub rax, r11
    rax = v8992;

    // 0x140764852: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6633;

    // 0x140764859: imul rdi, r14
    rdi = v8971;

    // 0x14076485d: add rdx, rdi
    rdx = v9014;

    // 0x140764863: imul rax, rbx
    rax = t149;

    // 0x140764867: add rax, rdx
    rax = t150;

    // 0x140764872: mov rax, qword ptr [rbp - 0x168]
    rax = v3036;

    // 0x140764879: mov r8, qword ptr [rbp - 0x140]
    r8 = v3763;

    // 0x140764880: sub rax, r8
    rax = v9057;

    // 0x140764883: mov r10, qword ptr [rbp - 0x70]
    r10 = v7928;

    // 0x140764887: imul rax, r10
    rax = t151;

    // 0x14076488b: add rax, r8
    rax = v9071;

    // 0x140764896: mov eax, dword ptr [rbp - 0xc0]
    rax = t152;

    // 0x1407648a6: imul rdx, rax
    rdx = t153;

    // 0x1407648b4: imul rdi, rax
    rdi = t154;

    // 0x1407648b8: add rdi, qword ptr [rbp - 0x148]
    rdi = t155;

    // 0x1407648bf: imul rdi, r10
    rdi = t156;

    // 0x1407648c3: add rdi, rdx
    rdi = t157;

    // 0x1407648ce: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3062;

    // 0x1407648d5: sub rdi, r9
    rdi = t158;

    // 0x1407648d8: sub r8, r9
    r8 = t159;

    // 0x1407648db: mov rdx, r9
    rdx = v8876;

    // 0x1407648de: mov r9, qword ptr [rbp - 0x138]
    r9 = v5729;

    // 0x1407648e5: mov r11, qword ptr [rbp - 0x98]
    r11 = v6293;

    // 0x1407648ec: or r9, r11
    r9 = t160;

    // 0x1407648ef: mov rax, r9
    rax = v9164;

    // 0x1407648f2: imul rax, rdi
    rax = t161;

    // 0x1407648f6: add rdx, rax
    rdx = t162;

    // 0x1407648f9: sub r8, rax
    r8 = t163;

    // 0x1407648fc: sub rdi, rax
    rdi = t164;

    // 0x1407648ff: imul r8, r14
    r8 = v9185;

    // 0x140764903: add rdx, r8
    rdx = t165;

    // 0x140764906: sub rdi, r8
    rdi = t166;

    // 0x140764909: imul rdi, rbx
    rdi = t167;

    // 0x14076490d: add rdi, rdx
    rdi = t168;

    // 0x140764918: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3088;

    // 0x14076491f: mov rax, qword ptr [rbp - 0x150]
    rax = v3075;

    // 0x140764926: sub rax, r8
    rax = t169;

    // 0x140764929: mov rdx, r9
    rdx = v9164;

    // 0x14076492c: or rdx, r14
    rdx = t170;

    // 0x14076492f: imul rdx, rax
    rdx = t171;

    // 0x140764933: sub rsi, r8
    rsi = t172;

    // 0x140764936: sub rsi, rdx
    rsi = t173;

    // 0x140764943: add rax, rsi
    rax = t174;

    // 0x140764946: add rdx, r8
    rdx = t175;

    // 0x140764949: imul rax, rbx
    rax = t176;

    // 0x14076494d: add rax, rdx
    rax = t177;

    // 0x140764962: imul rdi, r8
    rdi = t178;

    // 0x140764966: sub rdi, rcx
    rdi = t179;

    // 0x140764973: lea rax, [rdi + rdx]
    rax = t180;

    // 0x140764977: mov r9, qword ptr [rbp - 0x20]
    r9 = v6009;

    // 0x14076497f: sub rdx, rax
    rdx = v9340;

    // 0x140764982: mov rsi, rdx
    rsi = v9350;

    // 0x140764985: add rdx, rdi
    rdx = t181;

    // 0x140764992: imul rdi, r8
    rdi = t182;

    // 0x140764999: add rdi, rsi
    rdi = t183;

    // 0x14076499c: imul rdi, r11
    rdi = t184;

    // 0x1407649a0: sub rsi, rdi
    rsi = t185;

    // 0x1407649a3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6172;

    // 0x1407649aa: add r10, rsi
    r10 = v9394;

    // 0x1407649ad: add rsi, r8
    rsi = t186;

    // 0x1407649b0: sub rdx, rdi
    rdx = t187;

    // 0x1407649b3: imul rdx, r13
    rdx = v9420;

    // 0x1407649b7: sub r10, rdx
    r10 = t188;

    // 0x1407649ba: imul r10, r14
    r10 = v9432;

    // 0x1407649be: sub rsi, rdx
    rsi = t189;

    // 0x1407649c1: sub rsi, r10
    rsi = t190;

    // 0x1407649c4: imul rsi, rbx
    rsi = t191;

    // 0x1407649c8: add rax, rcx
    rax = v8849;

    // 0x1407649cb: add rax, rdi
    rax = t192;

    // 0x1407649ce: add rax, rdx
    rax = t193;

    // 0x1407649d1: add rax, r10
    rax = t194;

    // 0x1407649de: add rcx, rax
    rcx = t195;

    // 0x1407649e1: add rcx, rsi
    rcx = t196;

    // 0x1407649f6: add rax, qword ptr [rbp - 0x118]
    rax = t197;

    // 0x140764a1c: add rax, rsi
    rax = v9527;

    // 0x140764a1f: imul rax, r11
    rax = t198;

    // 0x140764a23: sub rsi, rax
    rsi = t199;

    // 0x140764a26: add rcx, rsi
    rcx = t200;

    // 0x140764a3f: sub rsi, rcx
    rsi = v9563;

    // 0x140764a42: add rdx, rsi
    rdx = t201;

    // 0x140764a45: imul rdx, r15
    rdx = v9601;

    // 0x140764a49: mov rdi, rsi
    rdi = v9593;

    // 0x140764a4c: sub rdi, rdx
    rdi = t202;

    // 0x140764a59: add r8, rdi
    r8 = t203;

    // 0x140764a5c: add rsi, qword ptr [rbp - 0x110]
    rsi = t204;

    // 0x140764a63: mov r10, qword ptr [rbp - 8]
    r10 = v6880;

    // 0x140764a67: imul r8, r10
    r8 = t205;

    // 0x140764a6b: sub rsi, rdx
    rsi = t206;

    // 0x140764a6e: sub rsi, r8
    rsi = t207;

    // 0x140764a7b: add rdi, rsi
    rdi = t208;

    // 0x140764a8c: add rsi, qword ptr [rbp - 0xd0]
    rsi = v2792;

    // 0x140764a93: add rsi, rax
    rsi = t209;

    // 0x140764a96: add rsi, rcx
    rsi = v9687;

    // 0x140764a99: add rsi, rdx
    rsi = t210;

    // 0x140764a9c: add rsi, r8
    rsi = t211;

    // 0x140764aa9: add rax, rsi
    rax = t212;

    // 0x140764aac: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6996;

    // 0x140764ab4: add rax, rdi
    rax = v9721;

    // 0x140764ad1: mov rax, r9
    rax = v9344;

    // 0x140764ae2: add rcx, rdi
    rcx = v9772;

    // 0x140764ae5: imul rcx, r11
    rcx = t213;

    // 0x140764af7: sub rdi, rcx
    rdi = t214;

    // 0x140764afa: add rdx, rdi
    rdx = t215;

    // 0x140764afd: imul rdx, r13
    rdx = v9800;

    // 0x140764b01: sub rdi, rdx
    rdi = t216;

    // 0x140764b04: mov r9, rdx
    r9 = v9808;

    // 0x140764b11: add rdx, rdi
    rdx = t217;

    // 0x140764b14: imul rdx, r14
    rdx = v9824;

    // 0x140764b18: sub rdi, rdx
    rdi = t218;

    // 0x140764b25: add rsi, rdi
    rsi = t219;

    // 0x140764b28: imul rsi, r10
    rsi = t220;

    // 0x140764b2c: sub rdi, rsi
    rdi = t221;

    // 0x140764b2f: mov r8, rdi
    r8 = v9858;

    // 0x140764b3c: add rdi, r8
    rdi = t222;

    // 0x140764b43: add rax, qword ptr [rbp - 0x88]
    rax = v2984;

    // 0x140764b4a: add rax, rcx
    rax = t223;

    // 0x140764b4d: add rax, r9
    rax = t224;

    // 0x140764b50: add rax, rdx
    rax = t225;

    // 0x140764b53: add rax, rsi
    rax = t226;

    // 0x140764b56: add rax, rdi
    rax = v9914;

    // 0x140764b63: add rcx, rax
    rcx = t227;

    // 0x140764b66: add rcx, qword ptr [rbp - 0x10]
    rcx = t228;

    // 0x140764b71: pop rbp
    rbp = v2057;

    // 0x140399f98: mov rsp, r12
    rsp = v8432;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8447;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8460;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8473;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8486;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8022;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8901;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9038;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9075;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9121;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9225;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9307;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9506;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9980;

    // 0x14014ff7b: mov rax, rcx
    rax = v9974;

    // 0x14014ff88: mov r10, rsi
    r10 = v10108;

    // 0x14014ff8b: imul r10, r8
    r10 = t229;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10116;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t230;

    // 0x14014ff96: mov rcx, r10
    rcx = v10116;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t231;

    // 0x14014ff9d: shr rbx, cl
    rbx = t232;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10030;

    // 0x14014ffa3: xor rbx, r10
    rbx = t233;

    // 0x14014ffa6: imul rbx, r8
    rbx = t234;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t235;

    // 0x14014ffad: shl rax, 0x30
    rax = t236;

    // 0x14014ffb1: or rax, r9
    rax = t237;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t238;

    // 0x14014ffc9: neg rcx
    rcx = t239;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t240;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t241;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t242;

    // 0x14014fff8: imul rdx, rbx
    rdx = t243;

    // 0x140150003: sub r9, rdx
    r9 = t244;

    // 0x140150006: mov rdx, rax
    rdx = v10172;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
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
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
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

    // 0x1403a9117: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141157fcb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141157fdc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407633fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14076340c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x14;
    *(uint8_t*)0x7fff001fed66 = 0xe7;
    *(uint8_t*)0x7fff001fed65 = 0x5a;
    *(uint8_t*)0x7fff001fed64 = 0x1b;
    *(uint8_t*)0x7fff001fed63 = 0x80;
    *(uint8_t*)0x7fff001fed62 = 0x4a;
    *(uint8_t*)0x7fff001fed61 = 0x86;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x140763418: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t329;
    *(uint8_t*)0x7fff001fed76 = t330;
    *(uint8_t*)0x7fff001fed75 = t331;
    *(uint8_t*)0x7fff001fed74 = t332;
    *(uint8_t*)0x7fff001fed73 = t333;
    *(uint8_t*)0x7fff001fed72 = t334;
    *(uint8_t*)0x7fff001fed71 = t335;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x140763424: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t336;
    *(uint8_t*)0x7fff001fedce = t337;
    *(uint8_t*)0x7fff001fedcd = t338;
    *(uint8_t*)0x7fff001fedcc = t339;
    *(uint8_t*)0x7fff001fedcb = t340;
    *(uint8_t*)0x7fff001fedca = t341;
    *(uint8_t*)0x7fff001fedc9 = t342;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x140763449: cmp r11, rax
    *(bytes<0>*)<sym> = 0x387f87b646adef93;

    // 0x140763450: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2859;

    // 0x140763464: cmp r11, rax
    *(bytes<0>*)<sym> = 0x387f87b646adef94;

    // 0x140763495: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2923;

    // 0x1407634a8: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t343;
    *(uint8_t*)0x7fff001feda6 = t344;
    *(uint8_t*)0x7fff001feda5 = t345;
    *(uint8_t*)0x7fff001feda4 = t346;
    *(uint8_t*)0x7fff001feda3 = t347;
    *(uint8_t*)0x7fff001feda2 = t348;
    *(uint8_t*)0x7fff001feda1 = t349;
    *(uint64_t*)0x7fff001feda0 = v2956;

    // 0x1407634c0: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t350;
    *(uint8_t*)0x7fff001fedd6 = t351;
    *(uint8_t*)0x7fff001fedd5 = t352;
    *(uint8_t*)0x7fff001fedd4 = t353;
    *(uint8_t*)0x7fff001fedd3 = t354;
    *(uint8_t*)0x7fff001fedd2 = t355;
    *(uint8_t*)0x7fff001fedd1 = t356;
    *(uint64_t*)0x7fff001fedd0 = v2971;

    // 0x1407634cc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2984;

    // 0x1407634db: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t357;
    *(uint8_t*)0x7fff001fecde = t358;
    *(uint8_t*)0x7fff001fecdd = t359;
    *(uint8_t*)0x7fff001fecdc = t360;
    *(uint8_t*)0x7fff001fecdb = t361;
    *(uint8_t*)0x7fff001fecda = t362;
    *(uint8_t*)0x7fff001fecd9 = t363;
    *(uint64_t*)0x7fff001fecd8 = v2997;

    // 0x1407634ea: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3010;

    // 0x1407634f9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t364;
    *(uint8_t*)0x7fff001fede6 = t365;
    *(uint8_t*)0x7fff001fede5 = t366;
    *(uint8_t*)0x7fff001fede4 = t367;
    *(uint8_t*)0x7fff001fede3 = t368;
    *(uint8_t*)0x7fff001fede2 = t369;
    *(uint8_t*)0x7fff001fede1 = t370;
    *(uint64_t*)0x7fff001fede0 = v3023;

    // 0x140763505: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t371;
    *(uint8_t*)0x7fff001fecce = t372;
    *(uint8_t*)0x7fff001feccd = t373;
    *(uint8_t*)0x7fff001feccc = t374;
    *(uint8_t*)0x7fff001feccb = t375;
    *(uint8_t*)0x7fff001fecca = t376;
    *(uint8_t*)0x7fff001fecc9 = t377;
    *(uint64_t*)0x7fff001fecc8 = v3036;

    // 0x140763514: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t378;
    *(uint8_t*)0x7fff001fecee = t379;
    *(uint8_t*)0x7fff001feced = t380;
    *(uint8_t*)0x7fff001fecec = t381;
    *(uint8_t*)0x7fff001feceb = t382;
    *(uint8_t*)0x7fff001fecea = t383;
    *(uint8_t*)0x7fff001fece9 = t384;
    *(uint64_t*)0x7fff001fece8 = v3049;

    // 0x140763523: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t385;
    *(uint8_t*)0x7fff001fed6e = t386;
    *(uint8_t*)0x7fff001fed6d = t387;
    *(uint8_t*)0x7fff001fed6c = t388;
    *(uint8_t*)0x7fff001fed6b = t389;
    *(uint8_t*)0x7fff001fed6a = t390;
    *(uint8_t*)0x7fff001fed69 = t391;
    *(uint64_t*)0x7fff001fed68 = v3062;

    // 0x140763532: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t392;
    *(uint8_t*)0x7fff001fece6 = t393;
    *(uint8_t*)0x7fff001fece5 = t394;
    *(uint8_t*)0x7fff001fece4 = t395;
    *(uint8_t*)0x7fff001fece3 = t396;
    *(uint8_t*)0x7fff001fece2 = t397;
    *(uint8_t*)0x7fff001fece1 = t398;
    *(uint64_t*)0x7fff001fece0 = v3075;

    // 0x140763541: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t399;
    *(uint8_t*)0x7fff001fed7e = t400;
    *(uint8_t*)0x7fff001fed7d = t401;
    *(uint8_t*)0x7fff001fed7c = t402;
    *(uint8_t*)0x7fff001fed7b = t403;
    *(uint8_t*)0x7fff001fed7a = t404;
    *(uint8_t*)0x7fff001fed79 = t405;
    *(uint64_t*)0x7fff001fed78 = v3088;

    // 0x140763552: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fed57 = t371;
    *(uint8_t*)0x7fff001fed56 = t372;
    *(uint8_t*)0x7fff001fed55 = t373;
    *(uint8_t*)0x7fff001fed54 = t374;
    *(uint8_t*)0x7fff001fed53 = t375;
    *(uint8_t*)0x7fff001fed52 = t376;
    *(uint8_t*)0x7fff001fed51 = t377;
    *(uint64_t*)0x7fff001fed50 = v3036;

    // 0x14076358a: mov qword ptr [rsi + rcx], r14
    *(uint8_t*)0x7fff001fed57 = t343;
    *(uint8_t*)0x7fff001fed56 = t344;
    *(uint8_t*)0x7fff001fed55 = t345;
    *(uint8_t*)0x7fff001fed54 = t346;
    *(uint8_t*)0x7fff001fed53 = t347;
    *(uint8_t*)0x7fff001fed52 = t348;
    *(uint8_t*)0x7fff001fed51 = t349;
    *(uint64_t*)0x7fff001fed50 = v2956;

    // 0x1407635c2: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fed57 = t364;
    *(uint8_t*)0x7fff001fed56 = t365;
    *(uint8_t*)0x7fff001fed55 = t366;
    *(uint8_t*)0x7fff001fed54 = t367;
    *(uint8_t*)0x7fff001fed53 = t368;
    *(uint8_t*)0x7fff001fed52 = t369;
    *(uint8_t*)0x7fff001fed51 = t370;
    *(uint64_t*)0x7fff001fed50 = v3023;

    // 0x1407635fa: mov qword ptr [rsi + rcx], r13
    *(uint64_t*)0x7fff001fed50 = v2923;

    // 0x140763632: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001fed57 = t350;
    *(uint8_t*)0x7fff001fed56 = t351;
    *(uint8_t*)0x7fff001fed55 = t352;
    *(uint8_t*)0x7fff001fed54 = t353;
    *(uint8_t*)0x7fff001fed53 = t354;
    *(uint8_t*)0x7fff001fed52 = t355;
    *(uint8_t*)0x7fff001fed51 = t356;
    *(uint64_t*)0x7fff001fed50 = v2971;

    // 0x14076366a: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fed57 = t392;
    *(uint8_t*)0x7fff001fed56 = t393;
    *(uint8_t*)0x7fff001fed55 = t394;
    *(uint8_t*)0x7fff001fed54 = t395;
    *(uint8_t*)0x7fff001fed53 = t396;
    *(uint8_t*)0x7fff001fed52 = t397;
    *(uint8_t*)0x7fff001fed51 = t398;
    *(uint64_t*)0x7fff001fed50 = v3075;

    // 0x1407636a2: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fed57 = t378;
    *(uint8_t*)0x7fff001fed56 = t379;
    *(uint8_t*)0x7fff001fed55 = t380;
    *(uint8_t*)0x7fff001fed54 = t381;
    *(uint8_t*)0x7fff001fed53 = t382;
    *(uint8_t*)0x7fff001fed52 = t383;
    *(uint8_t*)0x7fff001fed51 = t384;
    *(uint64_t*)0x7fff001fed50 = v3049;

    // 0x1407636e1: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fed57 = t406;
    *(uint8_t*)0x7fff001fed56 = t407;
    *(uint8_t*)0x7fff001fed55 = t408;
    *(uint8_t*)0x7fff001fed54 = t409;
    *(uint8_t*)0x7fff001fed53 = t410;
    *(uint8_t*)0x7fff001fed52 = t411;
    *(uint8_t*)0x7fff001fed51 = t412;
    *(uint64_t*)0x7fff001fed50 = v3537;

    // 0x140763719: movups xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x140763737: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3633;

    // 0x140763768: shr r9d, 0x1f
    *(bytes<0>*)<sym> = t413;

    // 0x140763773: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t414;
    *(uint8_t*)0x7fff001fee2e = t415;
    *(uint8_t*)0x7fff001fee2d = t416;
    *(uint8_t*)0x7fff001fee2c = t417;
    *(uint8_t*)0x7fff001fee2b = t418;
    *(uint8_t*)0x7fff001fee2a = t419;
    *(uint8_t*)0x7fff001fee29 = t420;
    *(uint64_t*)0x7fff001fee28 = v3698;

    // 0x14076377e: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2891;

    // 0x1407637e4: mov qword ptr [rsi + rax], rdi
    *(uint64_t*)0x7fff001fed50 = v3821;

    // 0x1407637f8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xf2;
    *(uint8_t*)0x7fff001fedf6 = 0x82;
    *(uint8_t*)0x7fff001fedf5 = 0x6f;
    *(uint8_t*)0x7fff001fedf4 = 0xe9;
    *(uint8_t*)0x7fff001fedf3 = 0x4a;
    *(uint8_t*)0x7fff001fedf2 = 0x7d;
    *(uint8_t*)0x7fff001fedf1 = 0x94;
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x140763824: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2889;

    // 0x14076383b: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed57 = 0xda;
    *(uint8_t*)0x7fff001fed56 = 0xc2;
    *(uint8_t*)0x7fff001fed55 = 0x17;
    *(uint8_t*)0x7fff001fed54 = 0x5e;
    *(uint8_t*)0x7fff001fed53 = 0x35;
    *(uint8_t*)0x7fff001fed52 = 0xa0;
    *(uint8_t*)0x7fff001fed51 = 0x1a;
    *(uint64_t*)0x7fff001fed50 = v3802;

    // 0x140763860: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x14076387a: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407638ae: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4090;

    // 0x14076394f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4175;

    // 0x140763982: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4271;

    // 0x1407639da: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407639ec: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4478;

    // 0x1407639fa: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3763;

    // 0x140763a25: cmp r11d, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x140763a38: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140763b44: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x765cdfc05f710730;

    // 0x140763b51: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4923;

    // 0x140763b5b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4943;

    // 0x140763b9d: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x140763c8d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe0903e94fa15cab5;

    // 0x140763d11: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4703;

    // 0x140763d84: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7cf68de7e622c9f5;

    // 0x140763de8: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v5617;

    // 0x140763def: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5366;

    // 0x140763df9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5729;

    // 0x140763ef3: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6009;

    // 0x140763f1a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6056;

    // 0x140763f5f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6143;

    // 0x140763f7a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6172;

    // 0x140763fb1: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5933;

    // 0x140763fcb: cmp r15, rax
    *(bytes<0>*)<sym> = t421;

    // 0x140763fd1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6275;

    // 0x140763fe0: and eax, r11d
    *(bytes<0>*)<sym> = t422;

    // 0x140763fe6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t423;
    *(uint8_t*)0x7fff001fed9e = t424;
    *(uint8_t*)0x7fff001fed9d = t425;
    *(uint8_t*)0x7fff001fed9c = t426;
    *(uint8_t*)0x7fff001fed9b = t427;
    *(uint8_t*)0x7fff001fed9a = t428;
    *(uint8_t*)0x7fff001fed99 = t429;
    *(uint64_t*)0x7fff001fed98 = v6293;

    // 0x140764045: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t430;
    *(uint8_t*)0x7fff001fed1e = t431;
    *(uint8_t*)0x7fff001fed1d = t432;
    *(uint8_t*)0x7fff001fed1c = t433;
    *(uint8_t*)0x7fff001fed1b = t434;
    *(uint8_t*)0x7fff001fed1a = t435;
    *(uint8_t*)0x7fff001fed19 = t436;
    *(uint64_t*)0x7fff001fed18 = v6406;

    // 0x14076407c: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x99;
    *(uint8_t*)0x7fff001fed16 = 0x80;
    *(uint8_t*)0x7fff001fed15 = 0x85;
    *(uint8_t*)0x7fff001fed14 = 0xf0;
    *(uint8_t*)0x7fff001fed13 = 0x36;
    *(uint8_t*)0x7fff001fed12 = 0xe6;
    *(uint8_t*)0x7fff001fed11 = 0xf6;
    *(uint64_t*)0x7fff001fed10 = v6475;

    // 0x140764091: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x79;
    *(uint8_t*)0x7fff001fed0e = 0xc7;
    *(uint8_t*)0x7fff001fed0d = 0x9b;
    *(uint8_t*)0x7fff001fed0c = 0xa8;
    *(uint8_t*)0x7fff001fed0b = 0xaf;
    *(uint8_t*)0x7fff001fed0a = 0x55;
    *(uint8_t*)0x7fff001fed09 = 0x92;
    *(uint64_t*)0x7fff001fed08 = v6504;

    // 0x140764106: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6633;

    // 0x1407641d9: movzx r10d, byte ptr [rbp - 8]
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x1407641de: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t439;
    *(uint8_t*)0x7fff001fee2e = t440;
    *(uint8_t*)0x7fff001fee2d = t441;
    *(uint8_t*)0x7fff001fee2c = t442;
    *(uint8_t*)0x7fff001fee2b = t443;
    *(uint8_t*)0x7fff001fee2a = t444;
    *(uint8_t*)0x7fff001fee29 = t445;
    *(uint64_t*)0x7fff001fee28 = v6880;

    // 0x14076422c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfe9576c0093fe31c;

    // 0x14076426e: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0xe0;
    *(uint8_t*)0x7fff001fed26 = 0xc8;
    *(uint8_t*)0x7fff001fed25 = 0x3;
    *(uint8_t*)0x7fff001fed24 = 0xb1;
    *(uint8_t*)0x7fff001fed23 = 0xb0;
    *(uint8_t*)0x7fff001fed22 = 0x8e;
    *(uint8_t*)0x7fff001fed21 = 0x4c;
    *(uint64_t*)0x7fff001fed20 = v7049;

    // 0x1407642cd: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t446;
    *(uint8_t*)0x7fff001fee26 = t447;
    *(uint8_t*)0x7fff001fee25 = t448;
    *(uint8_t*)0x7fff001fee24 = t449;
    *(uint8_t*)0x7fff001fee23 = t450;
    *(uint8_t*)0x7fff001fee22 = t451;
    *(uint8_t*)0x7fff001fee21 = t452;
    *(uint64_t*)0x7fff001fee20 = v7194;

    // 0x1407643c9: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t453;
    *(uint8_t*)0x7fff001fed46 = t454;
    *(uint8_t*)0x7fff001fed45 = t455;
    *(uint8_t*)0x7fff001fed44 = t456;
    *(uint8_t*)0x7fff001fed43 = t457;
    *(uint8_t*)0x7fff001fed42 = t458;
    *(uint8_t*)0x7fff001fed41 = t459;
    *(uint64_t*)0x7fff001fed40 = v7549;

    // 0x140764463: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t460;
    *(uint8_t*)0x7fff001fee06 = t461;
    *(uint8_t*)0x7fff001fee05 = t462;
    *(uint8_t*)0x7fff001fee04 = t463;
    *(uint8_t*)0x7fff001fee03 = t443;
    *(uint8_t*)0x7fff001fee02 = t444;
    *(uint8_t*)0x7fff001fee01 = t445;
    *(uint64_t*)0x7fff001fee00 = v7750;

    // 0x14076446e: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t464;
    *(uint8_t*)0x7fff001fed4e = t465;
    *(uint8_t*)0x7fff001fed4d = t466;
    *(uint8_t*)0x7fff001fed4c = t467;
    *(uint8_t*)0x7fff001fed4b = t468;
    *(uint8_t*)0x7fff001fed4a = t469;
    *(uint8_t*)0x7fff001fed49 = t470;
    *(uint64_t*)0x7fff001fed48 = v7772;

    // 0x14076448a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t471;
    *(uint8_t*)0x7fff001fee1e = t472;
    *(uint8_t*)0x7fff001fee1d = t473;
    *(uint8_t*)0x7fff001fee1c = t474;
    *(uint8_t*)0x7fff001fee1b = t475;
    *(uint8_t*)0x7fff001fee1a = t476;
    *(uint8_t*)0x7fff001fee19 = t477;
    *(uint64_t*)0x7fff001fee18 = v7802;

    // 0x140764491: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t478;
    *(uint8_t*)0x7fff001fede6 = t479;
    *(uint8_t*)0x7fff001fede5 = t480;
    *(uint8_t*)0x7fff001fede4 = t481;
    *(uint8_t*)0x7fff001fede3 = t482;
    *(uint8_t*)0x7fff001fede2 = t483;
    *(uint8_t*)0x7fff001fede1 = t484;
    *(uint64_t*)0x7fff001fede0 = v7820;

    // 0x14076449e: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6996;

    // 0x1407644c8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t485;
    *(uint8_t*)0x7fff001fedde = t486;
    *(uint8_t*)0x7fff001feddd = t487;
    *(uint8_t*)0x7fff001feddc = t488;
    *(uint8_t*)0x7fff001feddb = t489;
    *(uint8_t*)0x7fff001fedda = t490;
    *(uint8_t*)0x7fff001fedd9 = t491;
    *(uint64_t*)0x7fff001fedd8 = v7890;

    // 0x1407644e3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t492;
    *(uint8_t*)0x7fff001fedc6 = t493;
    *(uint8_t*)0x7fff001fedc5 = t494;
    *(uint8_t*)0x7fff001fedc4 = t495;
    *(uint8_t*)0x7fff001fedc3 = t496;
    *(uint8_t*)0x7fff001fedc2 = t497;
    *(uint8_t*)0x7fff001fedc1 = t498;
    *(uint64_t*)0x7fff001fedc0 = v7928;

    // 0x1407645d0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t499;
    *(uint8_t*)0x7fff001feda6 = t500;
    *(uint8_t*)0x7fff001feda5 = t501;
    *(uint8_t*)0x7fff001feda4 = t502;
    *(uint8_t*)0x7fff001feda3 = t503;
    *(uint8_t*)0x7fff001feda2 = t504;
    *(uint8_t*)0x7fff001feda1 = t505;
    *(uint64_t*)0x7fff001feda0 = v8190;

    // 0x1407645e5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x61;
    *(uint8_t*)0x7fff001fedce = 0x4;
    *(uint8_t*)0x7fff001fedcd = 0x2d;
    *(uint8_t*)0x7fff001fedcc = 0xcd;
    *(uint8_t*)0x7fff001fedcb = 0x73;
    *(uint8_t*)0x7fff001fedca = 0xb0;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v8211;

    // 0x140764619: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t506;
    *(uint8_t*)0x7fff001fedd6 = t507;
    *(uint8_t*)0x7fff001fedd5 = t508;
    *(uint8_t*)0x7fff001fedd4 = t509;
    *(uint8_t*)0x7fff001fedd3 = t510;
    *(uint8_t*)0x7fff001fedd2 = t511;
    *(uint8_t*)0x7fff001fedd1 = t512;
    *(uint64_t*)0x7fff001fedd0 = v8260;

    // 0x140764659: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x288;

    // 0x140764678: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140764686: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t513;
    *(uint8_t*)0x7fff001fee46 = t514;
    *(uint8_t*)0x7fff001fee45 = t515;
    *(uint8_t*)0x7fff001fee44 = t516;
    *(uint8_t*)0x7fff001fee43 = t517;
    *(uint8_t*)0x7fff001fee42 = t518;
    *(uint8_t*)0x7fff001fee41 = t519;
    *(uint64_t*)0x7fff001fee40 = v8434;

    // 0x140764691: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t520;
    *(uint8_t*)0x7fff001fee4e = t521;
    *(uint8_t*)0x7fff001fee4d = t522;
    *(uint8_t*)0x7fff001fee4c = t523;
    *(uint8_t*)0x7fff001fee4b = t524;
    *(uint8_t*)0x7fff001fee4a = t525;
    *(uint8_t*)0x7fff001fee49 = t526;
    *(uint64_t*)0x7fff001fee48 = v8447;

    // 0x14076469d: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t527;
    *(uint8_t*)0x7fff001fee76 = t528;
    *(uint8_t*)0x7fff001fee75 = t529;
    *(uint8_t*)0x7fff001fee74 = t530;
    *(uint8_t*)0x7fff001fee73 = t531;
    *(uint8_t*)0x7fff001fee72 = t532;
    *(uint8_t*)0x7fff001fee71 = t533;
    *(uint64_t*)0x7fff001fee70 = v8460;

    // 0x1407646a6: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t534;
    *(uint8_t*)0x7fff001fee8e = t535;
    *(uint8_t*)0x7fff001fee8d = t536;
    *(uint8_t*)0x7fff001fee8c = t537;
    *(uint8_t*)0x7fff001fee8b = t538;
    *(uint8_t*)0x7fff001fee8a = t539;
    *(uint8_t*)0x7fff001fee89 = t540;
    *(uint64_t*)0x7fff001fee88 = v8473;

    // 0x1407646b2: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t541;
    *(uint8_t*)0x7fff001fee96 = t542;
    *(uint8_t*)0x7fff001fee95 = t543;
    *(uint8_t*)0x7fff001fee94 = t544;
    *(uint8_t*)0x7fff001fee93 = t545;
    *(uint8_t*)0x7fff001fee92 = t546;
    *(uint8_t*)0x7fff001fee91 = t547;
    *(uint64_t*)0x7fff001fee90 = v8486;

    // 0x1407646b7: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t548;
    *(uint8_t*)0x7fff001feece = t549;
    *(uint8_t*)0x7fff001feecd = t550;
    *(uint8_t*)0x7fff001feecc = t551;
    *(uint8_t*)0x7fff001feecb = t552;
    *(uint8_t*)0x7fff001feeca = t553;
    *(uint8_t*)0x7fff001feec9 = t554;
    *(uint64_t*)0x7fff001feec8 = v8022;

    // 0x1407646c2: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140764750: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t555;
    *(uint8_t*)0x7fff001feeee = t556;
    *(uint8_t*)0x7fff001feeed = t557;
    *(uint8_t*)0x7fff001feeec = t558;
    *(uint8_t*)0x7fff001feeeb = t559;
    *(uint8_t*)0x7fff001feeea = t560;
    *(uint8_t*)0x7fff001feee9 = t561;
    *(uint64_t*)0x7fff001feee8 = v8703;

    // 0x140764782: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076478d: cmp rdi, r8
    *(bytes<0>*)<sym> = v8750;

    // 0x1407647f2: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t562;
    *(uint8_t*)0x7fff001fef2e = t563;
    *(uint8_t*)0x7fff001fef2d = t564;
    *(uint8_t*)0x7fff001fef2c = t565;
    *(uint8_t*)0x7fff001fef2b = t566;
    *(uint8_t*)0x7fff001fef2a = t567;
    *(uint8_t*)0x7fff001fef29 = t568;
    *(uint64_t*)0x7fff001fef28 = v8901;

    // 0x14076486a: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t569;
    *(uint8_t*)0x7fff001fef36 = t570;
    *(uint8_t*)0x7fff001fef35 = t571;
    *(uint8_t*)0x7fff001fef34 = t572;
    *(uint8_t*)0x7fff001fef33 = t573;
    *(uint8_t*)0x7fff001fef32 = t574;
    *(uint8_t*)0x7fff001fef31 = t575;
    *(uint64_t*)0x7fff001fef30 = v9038;

    // 0x14076488e: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t576;
    *(uint8_t*)0x7fff001fef46 = t577;
    *(uint8_t*)0x7fff001fef45 = t578;
    *(uint8_t*)0x7fff001fef44 = t579;
    *(uint8_t*)0x7fff001fef43 = t580;
    *(uint8_t*)0x7fff001fef42 = t581;
    *(uint8_t*)0x7fff001fef41 = t582;
    *(uint64_t*)0x7fff001fef40 = v9075;

    // 0x140764896: mov eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t583;

    // 0x1407648c6: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t584;
    *(uint8_t*)0x7fff001fef66 = t585;
    *(uint8_t*)0x7fff001fef65 = t586;
    *(uint8_t*)0x7fff001fef64 = t587;
    *(uint8_t*)0x7fff001fef63 = t588;
    *(uint8_t*)0x7fff001fef62 = t589;
    *(uint8_t*)0x7fff001fef61 = t590;
    *(uint64_t*)0x7fff001fef60 = v9121;

    // 0x140764910: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t591;
    *(uint8_t*)0x7fff001fef96 = t592;
    *(uint8_t*)0x7fff001fef95 = t593;
    *(uint8_t*)0x7fff001fef94 = t594;
    *(uint8_t*)0x7fff001fef93 = t595;
    *(uint8_t*)0x7fff001fef92 = t596;
    *(uint8_t*)0x7fff001fef91 = t597;
    *(uint64_t*)0x7fff001fef90 = v9225;

    // 0x140764950: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t598;
    *(uint8_t*)0x7fff001fef9e = t599;
    *(uint8_t*)0x7fff001fef9d = t600;
    *(uint8_t*)0x7fff001fef9c = t601;
    *(uint8_t*)0x7fff001fef9b = t602;
    *(uint8_t*)0x7fff001fef9a = t603;
    *(uint8_t*)0x7fff001fef99 = t604;
    *(uint64_t*)0x7fff001fef98 = v9307;

    // 0x1407649e4: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t605;
    *(uint8_t*)0x7fff001fefb6 = t606;
    *(uint8_t*)0x7fff001fefb5 = t607;
    *(uint8_t*)0x7fff001fefb4 = t608;
    *(uint8_t*)0x7fff001fefb3 = t609;
    *(uint8_t*)0x7fff001fefb2 = t610;
    *(uint8_t*)0x7fff001fefb1 = t611;
    *(uint64_t*)0x7fff001fefb0 = v9506;

    // 0x140764ab7: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t612;
    *(uint8_t*)0x7fff001fefde = t613;
    *(uint8_t*)0x7fff001fefdd = t614;
    *(uint8_t*)0x7fff001fefdc = t615;
    *(uint8_t*)0x7fff001fefdb = t616;
    *(uint8_t*)0x7fff001fefda = t617;
    *(uint8_t*)0x7fff001fefd9 = t618;
    *(uint64_t*)0x7fff001fefd8 = v9735;

    // 0x140399f9b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x140399fa0;

    // 0x140399fa8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x140399fac;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t619;
    *(uint8_t*)0x7fff001feff6 = t620;
    *(uint8_t*)0x7fff001feff5 = t621;
    *(uint8_t*)0x7fff001feff4 = t622;
    *(uint8_t*)0x7fff001feff3 = t623;
    *(uint8_t*)0x7fff001feff2 = t624;
    *(uint8_t*)0x7fff001feff1 = t625;
    *(uint64_t*)0x7fff001feff0 = v9986;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t626;
    *(uint8_t*)0x7fff001fefee = t627;
    *(uint8_t*)0x7fff001fefed = t628;
    *(uint8_t*)0x7fff001fefec = t629;
    *(uint8_t*)0x7fff001fefeb = t630;
    *(uint8_t*)0x7fff001fefea = t631;
    *(uint8_t*)0x7fff001fefe9 = t632;
    *(uint64_t*)0x7fff001fefe8 = v9994;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t633;
    *(uint8_t*)0x7fff001fefe6 = t634;
    *(uint8_t*)0x7fff001fefe5 = t635;
    *(uint8_t*)0x7fff001fefe4 = t636;
    *(uint8_t*)0x7fff001fefe3 = t637;
    *(uint8_t*)0x7fff001fefe2 = t638;
    *(uint8_t*)0x7fff001fefe1 = t639;
    *(uint64_t*)0x7fff001fefe0 = v10026;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v10024;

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
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;
```
