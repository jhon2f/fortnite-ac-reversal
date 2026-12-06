# Devirtualized pseudocode — chain driver_1403daee6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403daee6` |
| seed | `0xdfc0d94897934dec` |
| insns_emulated | `3552` |
| expected_insns | `1168` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b590` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1105 |
| raw mem_writes | 5749 |
| stmts after lifting | 2294 |
| constant-only writes before fold | 1379 |
| constant-only writes after fold  | 1379 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 820 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.18 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x1403352d0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b592
```

## CSE common sub-expressions

```
    t1 = (v3130 + v3178)
    t2 = concat(extract<63:8>(v2053), 0x0)
    t3 = (v5644 ^ v5640)
    t4 = (v5646 * v5640)
    t5 = (v5657 >> 0x3c)
    t6 = (v5666 >> 0x20)
    t7 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
    t8 = (v5684 ^ v5682)
    t9 = (v5688 * v5682)
   t10 = (v5699 >> 0x3c)
   t11 = (v5708 >> 0x20)
   t12 = (v5710 >> (zext<64>(extract<7:0>(v5701)) & 0x3f))
   t13 = (v5675 ^ v5653)
   t14 = (v5724 * v5640)
   t15 = (v5717 ^ v5695)
   t16 = (v5735 * v5682)
   t17 = (v5742 ^ v5731)
   t18 = (v5753 + v5746)
   t19 = (v5765 ^ v5763)
   t20 = (v5767 * v5763)
   t21 = (v5778 >> 0x3c)
   t22 = (v5787 >> 0x20)
   t23 = (v5789 >> (zext<64>(extract<7:0>(v5780)) & 0x3f))
   t24 = (v5796 ^ v5774)
   t25 = (v5803 * v5763)
   t26 = (v5810 ^ v5731)
   t27 = (v5821 ^ v5814)
   t28 = (v5832 ^ v5830)
   t29 = (v5836 * v5830)
   t30 = (v5847 >> 0x3c)
   t31 = (v5856 >> 0x20)
   t32 = (v5858 >> (zext<64>(extract<7:0>(v5849)) & 0x3f))
   t33 = (v5865 ^ v5843)
   t34 = (v5872 * v5830)
   t35 = (v5879 ^ v5731)
   t36 = (v5890 ^ v5883)
   t37 = (v5892 | v5823)
   t38 = concat(0x0, ((v5911 == 1) ? 0x1 : 0x0))
   t39 = (v5917 ^ v5915)
   t40 = (v5919 * v5915)
   t41 = (v5930 >> 0x3c)
   t42 = (v5939 >> 0x20)
   t43 = (v5941 >> (zext<64>(extract<7:0>(v5932)) & 0x3f))
   t44 = (v5948 ^ v5926)
   t45 = (v5970 * v5915)
   t46 = (v5977 ^ v5731)
   t47 = concat(0x0, ((v6003 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v6007)
   t49 = (v6008 * v5755)
   t50 = (v6232 - v6015)
   t51 = (v6234 + 0x1ba15)
   t52 = (v6440 + v6015)
   t53 = (v6015 + v6250)
   t54 = (v6469 - v6461)
   t55 = (v6479 + v6471)
   t56 = (v6493 ^ v6489)
   t57 = (v6495 * v6489)
   t58 = (v6506 >> 0x3c)
   t59 = (v6515 >> 0x20)
   t60 = (v6517 >> (zext<64>(extract<7:0>(v6508)) & 0x3f))
   t61 = (v6524 ^ v6502)
   t62 = (v6540 ^ v6538)
   t63 = (v6542 * v6538)
   t64 = (v6553 >> 0x3c)
   t65 = (v6562 >> 0x20)
   t66 = (v6564 >> (zext<64>(extract<7:0>(v6555)) & 0x3f))
   t67 = (v6531 * v6489)
   t68 = (v6571 ^ v6549)
   t69 = (v6582 * v6538)
   t70 = (v6589 ^ v6578)
   t71 = (v6602 ^ v6600)
   t72 = (v6604 * v6600)
   t73 = (v6615 >> 0x3c)
   t74 = (v6624 >> 0x20)
   t75 = (v6626 >> (zext<64>(extract<7:0>(v6617)) & 0x3f))
   t76 = (v6640 ^ v6593)
   t77 = (v6633 ^ v6611)
   t78 = (v6649 * v6600)
   t79 = (v6656 ^ v6578)
   t80 = (v6667 ^ v6660)
   t81 = (v6710 - v6702)
   t82 = -(v6702)
   t83 = (v6669 | v6642)
   t84 = concat(extract<63:8>(v6745), ((v6750 == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v6745), (((v6750 == 1) ? 0x1 : 0x0) & 0x1))
   t86 = (v6765 ^ v6761)
   t87 = (v6767 * v6761)
   t88 = (v6778 >> 0x3c)
   t89 = (v6787 >> 0x20)
   t90 = (v6789 >> (zext<64>(extract<7:0>(v6780)) & 0x3f))
   t91 = (v6796 ^ v6774)
   t92 = (v6803 * v6761)
   t93 = (v6810 ^ v6578)
   t94 = concat(0x0, ((v6829 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v6836)
   t96 = zext<?>(v6839)
   t97 = (v6862 ^ v6860)
   t98 = (v6864 * v6860)
   t99 = (v6875 >> 0x3c)
  t100 = (v6884 >> 0x20)
  t101 = (v6886 >> (zext<64>(extract<7:0>(v6877)) & 0x3f))
  t102 = (v6893 ^ v6871)
  t103 = (v6900 * v6860)
  t104 = (v6907 ^ v6578)
  t105 = (v6929 - v6741)
  t106 = (v6939 + v6911)
  t107 = (v6941 + v6931)
  t108 = (v6949 * v6847)
  t109 = (v6741 + v6957)
  t110 = (v6720 - v6961)
  t111 = (v7019 + v6969)
  t112 = (v6931 + v7355)
  t113 = (v7362 - v6957)
  t114 = (v7386 + v7378)
  t115 = (v6250 + v6442)
  t116 = (v7404 + v6961)
  t117 = (v7428 + v7420)
  t118 = (v7497 - v7495)
  t119 = (v7539 - v7531)
  t120 = (v7476 + v7541)
  t121 = (v7557 | v6728)
  t122 = (v7549 * v7559)
  t123 = (v7587 - v7531)
  t124 = (v7531 + v7594)
  t125 = (v7598 - v7594)
  t126 = (v7630 - v7622)
  t127 = (v7711 * v7713)
  t128 = (v7713 - v7719)
  t129 = (v7719 + v7729)
  t130 = (v7715 - v7733)
  t131 = (v7755 - v7749)
  t132 = -(v7767)
  t133 = (v7791 * v7783)
  t134 = (v7765 + v7793)
  t135 = (v7775 - v7793)
  t136 = (v7783 - v7793)
  t137 = (v7866 | v7868)
  t138 = (v7583 + v7868)
  t139 = (v7877 - v7870)
  t140 = (v7889 * v7896)
  t141 = (v7879 & v7904)
  t142 = (v7868 >> 0x28)
  t143 = zext<?>(v7936)
  t144 = zext<?>(v7952)
  t145 = (v7881 & v7904)
  t146 = zext<?>(v7976)
  t147 = (v7961 + v3178)
  t148 = (v7977 << 0x28)
  t149 = (v7985 - v7898)
  t150 = (v8000 + v7993)
  t151 = (v7896 - v7898)
  t152 = (v7898 + v4177)
  t153 = (v8150 * v7559)
  t154 = (v8168 - v8192)
  t155 = (v8176 + v8192)
  t156 = (v8184 + v8192)
  t157 = -(v8224)
  t158 = (v8277 - v8284)
  t159 = (v8294 + v8286)
  t160 = (v8284 + v8304)
  t161 = (v8316 - v8308)
  t162 = (v8330 - v8308)
  t163 = -(v8348)
  t164 = (v7559 * v8364)
  t165 = (v8340 + v8372)
  t166 = (v8356 - v8372)
  t167 = (v8364 - v8372)
  t168 = (v8482 + v6911)
  t169 = (v8484 + v8506)
  t170 = (v8514 * v8522)
  t171 = (v8506 - v8524)
  t172 = (v8494 + v8528)
  t173 = (v8544 + v8524)
  t174 = (v8560 + v8552)
  t175 = (v8601 + v6442)
  t176 = (v8680 * v8522)
  t177 = (v8672 - v8688)
  t178 = (v8700 + v8692)
  t179 = (v8722 + v8714)
  t180 = (v8752 + v8688)
  t181 = (v8784 + v8776)
  t182 = (v8786 + v7444)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2056)
  t212 = extract<55:48>(v2056)
  t213 = extract<47:40>(v2056)
  t214 = extract<39:32>(v2056)
  t215 = extract<31:24>(v2056)
  t216 = extract<23:16>(v2056)
  t217 = extract<15:8>(v2056)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2055)
  t233 = extract<55:48>(v2055)
  t234 = extract<47:40>(v2055)
  t235 = extract<39:32>(v2055)
  t236 = extract<31:24>(v2055)
  t237 = extract<23:16>(v2055)
  t238 = extract<15:8>(v2055)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2403)
  t247 = extract<55:48>(v2403)
  t248 = extract<47:40>(v2403)
  t249 = extract<39:32>(v2403)
  t250 = extract<31:24>(v2403)
  t251 = extract<23:16>(v2403)
  t252 = extract<15:8>(v2403)
  t253 = extract<63:56>(v2059)
  t254 = extract<55:48>(v2059)
  t255 = extract<47:40>(v2059)
  t256 = extract<39:32>(v2059)
  t257 = extract<31:24>(v2059)
  t258 = extract<23:16>(v2059)
  t259 = extract<15:8>(v2059)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v3013)
  t268 = extract<55:48>(v3013)
  t269 = extract<47:40>(v3013)
  t270 = extract<39:32>(v3013)
  t271 = extract<31:24>(v3013)
  t272 = extract<23:16>(v3013)
  t273 = extract<15:8>(v3013)
  t274 = extract<63:56>(v3026)
  t275 = extract<55:48>(v3026)
  t276 = extract<47:40>(v3026)
  t277 = extract<39:32>(v3026)
  t278 = extract<31:24>(v3026)
  t279 = extract<23:16>(v3026)
  t280 = extract<15:8>(v3026)
  t281 = extract<63:56>(v3065)
  t282 = extract<55:48>(v3065)
  t283 = extract<47:40>(v3065)
  t284 = extract<39:32>(v3065)
  t285 = extract<31:24>(v3065)
  t286 = extract<23:16>(v3065)
  t287 = extract<15:8>(v3065)
  t288 = extract<63:56>(v3078)
  t289 = extract<55:48>(v3078)
  t290 = extract<47:40>(v3078)
  t291 = extract<39:32>(v3078)
  t292 = extract<31:24>(v3078)
  t293 = extract<23:16>(v3078)
  t294 = extract<15:8>(v3078)
  t295 = extract<63:56>(v3091)
  t296 = extract<55:48>(v3091)
  t297 = extract<47:40>(v3091)
  t298 = extract<39:32>(v3091)
  t299 = extract<31:24>(v3091)
  t300 = extract<23:16>(v3091)
  t301 = extract<15:8>(v3091)
  t302 = extract<63:56>(v3104)
  t303 = extract<55:48>(v3104)
  t304 = extract<47:40>(v3104)
  t305 = extract<39:32>(v3104)
  t306 = extract<31:24>(v3104)
  t307 = extract<23:16>(v3104)
  t308 = extract<15:8>(v3104)
  t309 = extract<63:56>(v3117)
  t310 = extract<55:48>(v3117)
  t311 = extract<47:40>(v3117)
  t312 = extract<39:32>(v3117)
  t313 = extract<31:24>(v3117)
  t314 = extract<23:16>(v3117)
  t315 = extract<15:8>(v3117)
  t316 = extract<63:56>(v3197)
  t317 = extract<55:48>(v3197)
  t318 = extract<47:40>(v3197)
  t319 = extract<39:32>(v3197)
  t320 = extract<31:24>(v3197)
  t321 = extract<23:16>(v3197)
  t322 = extract<15:8>(v3197)
  t323 = (v5981 - v5988)
  t324 = (extract<31:0>(v6005) & extract<31:0>(v5913))
  t325 = extract<63:56>(v6442)
  t326 = extract<55:48>(v6442)
  t327 = extract<47:40>(v6442)
  t328 = extract<39:32>(v6442)
  t329 = extract<31:24>(v6442)
  t330 = extract<23:16>(v6442)
  t331 = extract<15:8>(v6442)
  t332 = (v6814 - v6821)
  t333 = (((v6750 == 1) ? 0x1 : 0x0) & 0x1)
  t334 = zext<?>(v6835)
  t335 = (extract<31:0>(v6833) & v6836)
  t336 = extract<63:56>(v6840)
  t337 = extract<55:48>(v6840)
  t338 = extract<47:40>(v6840)
  t339 = extract<39:32>(v6840)
  t340 = extract<31:24>(v6839)
  t341 = extract<23:16>(v6839)
  t342 = extract<15:8>(v6839)
  t343 = extract<63:56>(v6911)
  t344 = extract<55:48>(v6911)
  t345 = extract<47:40>(v6911)
  t346 = extract<39:32>(v6911)
  t347 = extract<31:24>(v6911)
  t348 = extract<23:16>(v6911)
  t349 = extract<15:8>(v6911)
  t350 = extract<63:56>(v7444)
  t351 = extract<55:48>(v7444)
  t352 = extract<47:40>(v7444)
  t353 = extract<39:32>(v7444)
  t354 = extract<31:24>(v7444)
  t355 = extract<23:16>(v7444)
  t356 = extract<15:8>(v7444)
  t357 = extract<63:56>(v7687)
  t358 = extract<55:48>(v7687)
  t359 = extract<47:40>(v7687)
  t360 = extract<39:32>(v7687)
  t361 = extract<31:24>(v7687)
  t362 = extract<23:16>(v7687)
  t363 = extract<15:8>(v7687)
  t364 = extract<63:56>(v7677)
  t365 = extract<55:48>(v7677)
  t366 = extract<47:40>(v7677)
  t367 = extract<39:32>(v7677)
  t368 = extract<31:24>(v7677)
  t369 = extract<23:16>(v7677)
  t370 = extract<15:8>(v7677)
  t371 = extract<63:56>(v7845)
  t372 = extract<55:48>(v7845)
  t373 = extract<47:40>(v7845)
  t374 = extract<39:32>(v7845)
  t375 = extract<31:24>(v7845)
  t376 = extract<23:16>(v7845)
  t377 = extract<15:8>(v7845)
  t378 = (0xf95f6d | extract<31:0>(v7920))
  t379 = (v7913 - v7906)
  t380 = ((0xf95f6d + extract<31:0>(v7920)) + zext<?>(v7946))
  t381 = (v7913 - v7961)
  t382 = (v7952 - (v7936 + zext<?>(v7970)))
  t383 = extract<63:56>(v8060)
  t384 = extract<55:48>(v8060)
  t385 = extract<47:40>(v8060)
  t386 = extract<39:32>(v8060)
  t387 = extract<31:24>(v8060)
  t388 = extract<23:16>(v8060)
  t389 = extract<15:8>(v8060)
  t390 = extract<63:56>(v8254)
  t391 = extract<55:48>(v8254)
  t392 = extract<47:40>(v8254)
  t393 = extract<39:32>(v8254)
  t394 = extract<31:24>(v8254)
  t395 = extract<23:16>(v8254)
  t396 = extract<15:8>(v8254)
  t397 = extract<63:56>(v8424)
  t398 = extract<55:48>(v8424)
  t399 = extract<47:40>(v8424)
  t400 = extract<39:32>(v8424)
  t401 = extract<31:24>(v8424)
  t402 = extract<23:16>(v8424)
  t403 = extract<15:8>(v8424)
  t404 = extract<63:56>(v8576)
  t405 = extract<55:48>(v8576)
  t406 = extract<47:40>(v8576)
  t407 = extract<39:32>(v8576)
  t408 = extract<31:24>(v8576)
  t409 = extract<23:16>(v8576)
  t410 = extract<15:8>(v8576)
  t411 = extract<63:56>(v8609)
  t412 = extract<55:48>(v8609)
  t413 = extract<47:40>(v8609)
  t414 = extract<39:32>(v8609)
  t415 = extract<31:24>(v8609)
  t416 = extract<23:16>(v8609)
  t417 = extract<15:8>(v8609)
  t418 = extract<7:0>(v8860)
  t419 = (0x2 * extract<7:0>(v8860))
  t420 = (0x3 * extract<7:0>(v8860))
  t421 = (0x4 * extract<7:0>(v8860))
  t422 = (0x5 * extract<7:0>(v8860))
  t423 = (0x6 * extract<7:0>(v8860))
  t424 = (0x7 * extract<7:0>(v8860))
  t425 = (0x8 * extract<7:0>(v8860))
  t426 = (0x9 * extract<7:0>(v8860))
  t427 = (0xa * extract<7:0>(v8860))
  t428 = (0xb * extract<7:0>(v8860))
  t429 = (0xc * extract<7:0>(v8860))
  t430 = (0xd * extract<7:0>(v8860))
  t431 = (0xe * extract<7:0>(v8860))
  t432 = (0xf * extract<7:0>(v8860))
  t433 = (0x10 * extract<7:0>(v8860))
  t434 = (0x11 * extract<7:0>(v8860))
  t435 = (0x12 * extract<7:0>(v8860))
  t436 = (0x13 * extract<7:0>(v8860))
  t437 = (0x14 * extract<7:0>(v8860))
  t438 = (0x15 * extract<7:0>(v8860))
  t439 = (0x16 * extract<7:0>(v8860))
  t440 = (0x17 * extract<7:0>(v8860))
  t441 = (0x18 * extract<7:0>(v8860))
  t442 = (0x19 * extract<7:0>(v8860))
  t443 = (0x1a * extract<7:0>(v8860))
  t444 = (0x1b * extract<7:0>(v8860))
  t445 = (0x1c * extract<7:0>(v8860))
  t446 = (0x1d * extract<7:0>(v8860))
  t447 = (0x1e * extract<7:0>(v8860))
  t448 = (0x1f * extract<7:0>(v8860))
  t449 = (0x20 * extract<7:0>(v8860))
  t450 = (0x21 * extract<7:0>(v8860))
  t451 = (0x22 * extract<7:0>(v8860))
  t452 = (0x23 * extract<7:0>(v8860))
  t453 = (0x24 * extract<7:0>(v8860))
  t454 = (0x25 * extract<7:0>(v8860))
  t455 = (0x26 * extract<7:0>(v8860))
  t456 = (0x27 * extract<7:0>(v8860))
  t457 = (0x28 * extract<7:0>(v8860))
  t458 = (0x29 * extract<7:0>(v8860))
  t459 = (0x2a * extract<7:0>(v8860))
  t460 = (0x2b * extract<7:0>(v8860))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417925bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f2836b: mov rbp, rsp
    rbp = v2770;

    // 0x140f28375: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140f28380: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140f28388: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140f283a4: mov rcx, r9
    rcx = v2818;

    // 0x140f2840a: imul rdx, rcx
    rdx = v2851;

    // 0x140f28435: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140f28441: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140f2844d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140f28459: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140f28468: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140f28477: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140f28486: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140f28495: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140f284a4: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140f284b3: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140f284f2: add rdi, rax
    rdi = t1;

    // 0x140f2853b: mov r12, qword ptr [r14 + r9]
    r12 = v3005;

    // 0x140f2853f: mov r10, r9
    r10 = v2818;

    // 0x140f2854c: mov rax, r12
    rax = v3285;

    // 0x140f28555: lea rdx, [r12 + r9]
    rdx = v3285;

    // 0x140f2855c: mov rbx, r12
    rbx = v3285;

    // 0x140f28577: mov rdi, r12
    rdi = v3285;

    // 0x140f28581: mov rcx, rdi
    rcx = v3354;

    // 0x140f28588: mov rax, rdi
    rax = v3354;

    // 0x140f285a6: mov rdi, r12
    rdi = v3285;

    // 0x140f285b0: mov rcx, rdi
    rcx = v3412;

    // 0x140f285b7: mov rsi, rdi
    rsi = v3412;

    // 0x140f285be: shr rsi, cl
    rsi = v3427;

    // 0x140f285fb: mov rdx, r12
    rdx = v3285;

    // 0x140f28605: mov rcx, rdx
    rcx = v3515;

    // 0x140f2860c: mov rdi, rdx
    rdi = v3515;

    // 0x140f2862d: sete r13b
    r13 = t2;

    // 0x140f28649: mov rcx, r12
    rcx = v3587;

    // 0x140f28650: mov rdx, r12
    rdx = v3587;

    // 0x140f28664: and r13b, r8b
    r13 = t2;

    // 0x140f28685: mov rsi, r9
    rsi = v3300;

    // 0x140f28688: xor rsi, rax
    rsi = v3660;

    // 0x140f2868f: mov rcx, rsi
    rcx = v3671;

    // 0x140f28696: mov rdx, rsi
    rdx = v3671;

    // 0x140f286b1: mov rdi, r9
    rdi = v3300;

    // 0x140f286b4: xor rdi, rax
    rdi = v3711;

    // 0x140f286bb: mov rcx, rdi
    rcx = v3722;

    // 0x140f286c2: mov rsi, rdi
    rsi = v3722;

    // 0x140f286e0: mov r8, r9
    r8 = v3300;

    // 0x140f286e3: xor r8, r10
    r8 = v3769;

    // 0x140f286ea: mov rcx, r8
    rcx = v3780;

    // 0x140f286f1: mov rax, r8
    rax = v3780;

    // 0x140f2871c: xor r9, rdx
    r9 = v3836;

    // 0x140f28723: mov rcx, r9
    rcx = v3845;

    // 0x140f2872a: mov r8, r9
    r8 = v3845;

    // 0x140f28766: or r10, rdi
    r10 = v3811;

    // 0x140f28772: imul rdx, qword ptr [rbp - 0x18]
    rdx = v3454;

    // 0x140f28799: mov r9, qword ptr [rbp - 0x50]
    r9 = v2807;

    // 0x140f287da: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2822;

    // 0x140f287ee: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4100;

    // 0x140f2881e: add rcx, rdi
    rcx = v4155;

    // 0x140f28842: mov rax, qword ptr [rbp - 0xa8]
    rax = v3178;

    // 0x140f28850: add rax, rsi
    rax = v4177;

    // 0x140f28861: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3039;

    // 0x140f288c3: mov rdx, r8
    rdx = v4005;

    // 0x140f288c6: mov rax, qword ptr [rax + r8]
    rax = v4227;

    // 0x140f288d9: mov rax, qword ptr [rcx + r8]
    rax = v4227;

    // 0x140f288e1: imul rsi, qword ptr [rbp - 0x40]
    rsi = v4331;

    // 0x140f28919: imul rcx, qword ptr [rbp - 0x38]
    rcx = v4425;

    // 0x140f2893a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3052;

    // 0x140f28941: mov rsi, rdx
    rsi = v4493;

    // 0x140f28947: mov rdi, rdx
    rdi = v4493;

    // 0x140f2894a: mov rbx, rdx
    rbx = v4493;

    // 0x140f28960: mov rdx, rsi
    rdx = v4497;

    // 0x140f2896a: mov r8, rcx
    r8 = v4550;

    // 0x140f2897c: add r8, r14
    r8 = v4563;

    // 0x140f28986: mov r9, rdi
    r9 = v4586;

    // 0x140f2898d: add r9, r8
    r9 = v4578;

    // 0x140f289e4: mov r12, r9
    r12 = v4655;

    // 0x140f289ef: mov r11, rbx
    r11 = v4506;

    // 0x140f28a80: mov r8, qword ptr [rbp - 0x78]
    r8 = v4671;

    // 0x140f28af6: mov r9, rax
    r9 = v5183;

    // 0x140f28afd: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4497;

    // 0x140f28b08: mov r10, rdx
    r10 = v5205;

    // 0x140f28b16: add r10, r14
    r10 = v5218;

    // 0x140f28b19: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4515;

    // 0x140f28b24: mov rax, rsi
    rax = v5232;

    // 0x140f28b2b: add rax, r10
    rax = v5222;

    // 0x140f28b41: add r8, r8
    r8 = v5269;

    // 0x140f28b4e: add rax, rcx
    rax = v5284;

    // 0x140f28b51: mov rcx, rax
    rcx = v5286;

    // 0x140f28b54: sub rax, r8
    rax = v5286;

    // 0x140f28b72: mov r12, r15
    r12 = v5260;

    // 0x140f28c00: mov rax, r12
    rax = v5541;

    // 0x140f28c06: mov r15, qword ptr [rbp - 0x38]
    r15 = v2876;

    // 0x140f28c0a: imul rax, r15
    rax = v5561;

    // 0x140f28c18: mov r11, qword ptr [rbp - 0x50]
    r11 = v2807;

    // 0x140f28c3e: add rdx, rax
    rdx = v5620;

    // 0x140f28c4b: mov r10, qword ptr [rbp - 0x98]
    r10 = v3013;

    // 0x140f28c52: mov rdi, r10
    rdi = v5642;

    // 0x140f28c55: xor rdi, rsi
    rdi = t3;

    // 0x140f28c58: imul rdi, rsi
    rdi = t4;

    // 0x140f28c5c: mov rcx, rdi
    rcx = v5653;

    // 0x140f28c5f: shr rcx, 0x3c
    rcx = t5;

    // 0x140f28c63: mov rax, rdi
    rax = v5653;

    // 0x140f28c66: shr rax, 0x20
    rax = t6;

    // 0x140f28c6a: shr rax, cl
    rax = t7;

    // 0x140f28c77: mov r9, r10
    r9 = v5642;

    // 0x140f28c7a: mov rbx, r10
    rbx = v5642;

    // 0x140f28c7d: xor r9, r8
    r9 = t8;

    // 0x140f28c80: imul r9, r8
    r9 = t9;

    // 0x140f28c84: mov rcx, r9
    rcx = v5695;

    // 0x140f28c87: shr rcx, 0x3c
    rcx = t10;

    // 0x140f28c8b: mov r10, r9
    r10 = v5695;

    // 0x140f28c8e: shr r10, 0x20
    r10 = t11;

    // 0x140f28c92: shr r10, cl
    r10 = t12;

    // 0x140f28c95: xor rax, rdi
    rax = t13;

    // 0x140f28c98: imul rax, rsi
    rax = t14;

    // 0x140f28c9c: xor r10, r9
    r10 = t15;

    // 0x140f28c9f: imul r10, r8
    r10 = t16;

    // 0x140f28ca3: xor r10, rax
    r10 = t17;

    // 0x140f28cb0: add rsi, r10
    rsi = t18;

    // 0x140f28cbd: mov r8, rbx
    r8 = v5686;

    // 0x140f28cc0: xor r8, rdi
    r8 = t19;

    // 0x140f28cc3: imul r8, rdi
    r8 = t20;

    // 0x140f28cc7: mov rcx, r8
    rcx = v5774;

    // 0x140f28cca: shr rcx, 0x3c
    rcx = t21;

    // 0x140f28cce: mov r9, r8
    r9 = v5774;

    // 0x140f28cd1: shr r9, 0x20
    r9 = t22;

    // 0x140f28cd5: shr r9, cl
    r9 = t23;

    // 0x140f28cd8: xor r9, r8
    r9 = t24;

    // 0x140f28cdb: imul r9, rdi
    r9 = t25;

    // 0x140f28cdf: xor r9, rax
    r9 = t26;

    // 0x140f28cec: xor rdi, r9
    rdi = t27;

    // 0x140f28cf9: mov r9, rbx
    r9 = v5686;

    // 0x140f28cfc: mov r12, rbx
    r12 = v5686;

    // 0x140f28cff: xor r9, r8
    r9 = t28;

    // 0x140f28d02: imul r9, r8
    r9 = t29;

    // 0x140f28d06: mov rcx, r9
    rcx = v5843;

    // 0x140f28d09: shr rcx, 0x3c
    rcx = t30;

    // 0x140f28d0d: mov r10, r9
    r10 = v5843;

    // 0x140f28d10: shr r10, 0x20
    r10 = t31;

    // 0x140f28d14: shr r10, cl
    r10 = t32;

    // 0x140f28d17: xor r10, r9
    r10 = t33;

    // 0x140f28d1a: imul r10, r8
    r10 = t34;

    // 0x140f28d1e: xor r10, rax
    r10 = t35;

    // 0x140f28d2b: xor rcx, r10
    rcx = t36;

    // 0x140f28d30: or rcx, rdi
    rcx = t37;

    // 0x140f28d33: sete bl
    rbx = t38;

    // 0x140f28d40: mov r8, r12
    r8 = v5834;

    // 0x140f28d43: xor r8, rdi
    r8 = t39;

    // 0x140f28d46: imul r8, rdi
    r8 = t40;

    // 0x140f28d4a: mov rcx, r8
    rcx = v5926;

    // 0x140f28d4d: shr rcx, 0x3c
    rcx = t41;

    // 0x140f28d51: mov r9, r8
    r9 = v5926;

    // 0x140f28d54: shr r9, 0x20
    r9 = t42;

    // 0x140f28d58: shr r9, cl
    r9 = t43;

    // 0x140f28d5b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4454;

    // 0x140f28d5f: mov r10, qword ptr [rbp - 0x20]
    r10 = v4533;

    // 0x140f28d67: xor r9, r8
    r9 = t44;

    // 0x140f28d6a: imul r9, rdi
    r9 = t45;

    // 0x140f28d6e: xor r9, rax
    r9 = t46;

    // 0x140f28d80: sete dil
    rdi = t47;

    // 0x140f28d84: and edi, ebx
    rdi = t48;

    // 0x140f28d86: imul rdi, rsi
    rdi = t49;

    // 0x140f28d94: mov r10, qword ptr [rbp - 0x90]
    r10 = v3052;

    // 0x140f28d9b: mov rax, r10
    rax = v6021;

    // 0x140f28d9e: xor rax, rsi
    rax = v6019;

    // 0x140f28da5: mov rcx, rax
    rcx = v6032;

    // 0x140f28dac: mov rdx, rax
    rdx = v6032;

    // 0x140f28dc3: mov r9, r10
    r9 = v6021;

    // 0x140f28dc6: xor r9, r8
    r9 = v6068;

    // 0x140f28dcd: mov rcx, r9
    rcx = v6079;

    // 0x140f28dd4: mov rax, r9
    rax = v6079;

    // 0x140f28df6: mov r8, r10
    r8 = v6021;

    // 0x140f28df9: mov rbx, r10
    rbx = v6021;

    // 0x140f28dfc: xor r8, rsi
    r8 = v6130;

    // 0x140f28e03: mov rcx, r8
    rcx = v6143;

    // 0x140f28e0a: mov r9, r8
    r9 = v6143;

    // 0x140f28e3b: mov r12, r11
    r12 = v5577;

    // 0x140f28e3e: mov r10, qword ptr [rbp - 0x40]
    r10 = v2906;

    // 0x140f28e53: sub r14, rdi
    r14 = t50;

    // 0x140f28e56: add r14, 0x1ba15
    r14 = t51;

    // 0x140f28e5d: imul r14, rsi
    r14 = v6242;

    // 0x140f28e71: mov r8, rbx
    r8 = v6134;

    // 0x140f28e74: xor r8, rsi
    r8 = v6263;

    // 0x140f28e7b: mov rcx, r8
    rcx = v6274;

    // 0x140f28e82: mov r9, r8
    r9 = v6274;

    // 0x140f28eab: mov r8, rdx
    r8 = v6345;

    // 0x140f28eb8: mov rsi, rbx
    rsi = v6134;

    // 0x140f28ebb: xor rsi, rdx
    rsi = v6349;

    // 0x140f28ec2: mov rcx, rsi
    rcx = v6360;

    // 0x140f28ec9: mov r9, rsi
    r9 = v6360;

    // 0x140f28eda: mov rbx, r8
    rbx = v6391;

    // 0x140f28eef: mov rax, qword ptr [rbp - 0xb0]
    rax = v2792;

    // 0x140f28ef6: add rax, rdi
    rax = t52;

    // 0x140f28efd: add rdi, r14
    rdi = t53;

    // 0x140f28f00: mov rax, r9
    rax = v6422;

    // 0x140f28f03: sub rax, rdi
    rax = t54;

    // 0x140f28f10: add r11, rax
    r11 = t55;

    // 0x140f28f1d: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3104;

    // 0x140f28f24: mov rsi, r10
    rsi = v6491;

    // 0x140f28f27: xor rsi, rdx
    rsi = t56;

    // 0x140f28f2a: imul rsi, rdx
    rsi = t57;

    // 0x140f28f2e: mov rcx, rsi
    rcx = v6502;

    // 0x140f28f31: shr rcx, 0x3c
    rcx = t58;

    // 0x140f28f35: mov rax, rsi
    rax = v6502;

    // 0x140f28f38: shr rax, 0x20
    rax = t59;

    // 0x140f28f3c: shr rax, cl
    rax = t60;

    // 0x140f28f3f: xor rax, rsi
    rax = t61;

    // 0x140f28f4c: mov r9, r10
    r9 = v6491;

    // 0x140f28f4f: xor r9, r8
    r9 = t62;

    // 0x140f28f52: imul r9, r8
    r9 = t63;

    // 0x140f28f56: mov rcx, r9
    rcx = v6549;

    // 0x140f28f59: shr rcx, 0x3c
    rcx = t64;

    // 0x140f28f5d: mov rsi, r9
    rsi = v6549;

    // 0x140f28f60: shr rsi, 0x20
    rsi = t65;

    // 0x140f28f64: shr rsi, cl
    rsi = t66;

    // 0x140f28f67: imul rax, rdx
    rax = t67;

    // 0x140f28f6b: xor rsi, r9
    rsi = t68;

    // 0x140f28f6e: imul rsi, r8
    rsi = t69;

    // 0x140f28f72: xor rsi, rax
    rsi = t70;

    // 0x140f28f7f: mov r8, r10
    r8 = v6491;

    // 0x140f28f82: xor r8, rdx
    r8 = t71;

    // 0x140f28f85: imul r8, rdx
    r8 = t72;

    // 0x140f28f89: mov rcx, r8
    rcx = v6611;

    // 0x140f28f8c: shr rcx, 0x3c
    rcx = t73;

    // 0x140f28f90: mov r9, r8
    r9 = v6611;

    // 0x140f28f93: shr r9, 0x20
    r9 = t74;

    // 0x140f28f97: shr r9, cl
    r9 = t75;

    // 0x140f28fa4: xor rcx, rsi
    rcx = t76;

    // 0x140f28fa7: xor r9, r8
    r9 = t77;

    // 0x140f28faa: imul r9, rdx
    r9 = t78;

    // 0x140f28fae: xor r9, rax
    r9 = t79;

    // 0x140f28fbb: xor rdx, r9
    rdx = t80;

    // 0x140f28fcc: mov rsi, r15
    rsi = v5569;

    // 0x140f28fd2: add rdi, r11
    rdi = v6461;

    // 0x140f28fdf: sub r15, rdi
    r15 = t81;

    // 0x140f28fe2: neg rdi
    rdi = t82;

    // 0x140f28fed: imul r15, r8
    r15 = v6712;

    // 0x140f28ff1: or rdx, rcx
    rdx = t83;

    // 0x140f28ff4: sete dl
    rdx = t84;

    // 0x140f28ff7: and dl, sil
    rdx = t85;

    // 0x140f29004: mov r11, r10
    r11 = v6491;

    // 0x140f29007: mov r8, r10
    r8 = v6491;

    // 0x140f2900a: xor r8, rsi
    r8 = t86;

    // 0x140f2900d: imul r8, rsi
    r8 = t87;

    // 0x140f29011: mov rcx, r8
    rcx = v6774;

    // 0x140f29014: shr rcx, 0x3c
    rcx = t88;

    // 0x140f29018: mov r9, r8
    r9 = v6774;

    // 0x140f2901b: shr r9, 0x20
    r9 = t89;

    // 0x140f2901f: shr r9, cl
    r9 = t90;

    // 0x140f29022: xor r9, r8
    r9 = t91;

    // 0x140f29025: imul r9, rsi
    r9 = t92;

    // 0x140f29029: xor r9, rax
    r9 = t93;

    // 0x140f2903e: sete sil
    rsi = t94;

    // 0x140f29042: movzx ecx, dl
    rcx = t95;

    // 0x140f29045: and esi, ecx
    rsi = t96;

    // 0x140f29047: mov r10, rsi
    r10 = v6840;

    // 0x140f29058: mov rsi, r11
    rsi = v6763;

    // 0x140f2905b: xor rsi, rdx
    rsi = t97;

    // 0x140f2905e: imul rsi, rdx
    rsi = t98;

    // 0x140f29062: mov rcx, rsi
    rcx = v6871;

    // 0x140f29065: shr rcx, 0x3c
    rcx = t99;

    // 0x140f29069: mov rbx, rsi
    rbx = v6871;

    // 0x140f2906c: shr rbx, 0x20
    rbx = t100;

    // 0x140f29070: shr rbx, cl
    rbx = t101;

    // 0x140f29073: xor rbx, rsi
    rbx = t102;

    // 0x140f29076: imul rbx, rdx
    rbx = t103;

    // 0x140f2907a: xor rbx, rax
    rbx = t104;

    // 0x140f29081: mov r9, rdi
    r9 = v6720;

    // 0x140f29084: sub r9, r15
    r9 = t105;

    // 0x140f29091: add r11, rbx
    r11 = t106;

    // 0x140f29094: add r11, r9
    r11 = t107;

    // 0x140f29097: imul r11, r10
    r11 = t108;

    // 0x140f2909b: add r15, r11
    r15 = t109;

    // 0x140f2909e: sub rdi, r15
    rdi = t110;

    // 0x140f290ab: mov r8, qword ptr [rbp - 0x48]
    r8 = v4373;

    // 0x140f290af: mov rbx, r8
    rbx = v6979;

    // 0x140f290b9: mov rcx, rbx
    rcx = v6990;

    // 0x140f290c0: mov rdx, rbx
    rdx = v6990;

    // 0x140f290d4: add r10, rdi
    r10 = t111;

    // 0x140f290e8: mov rbx, r8
    rbx = v6979;

    // 0x140f290f2: mov rcx, rbx
    rcx = v7051;

    // 0x140f290f9: mov rsi, rbx
    rsi = v7051;

    // 0x140f29124: mov rax, r8
    rax = v6979;

    // 0x140f2912e: mov rcx, rax
    rcx = v7118;

    // 0x140f29135: mov rbx, rax
    rbx = v7118;

    // 0x140f29159: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3233;

    // 0x140f2917c: mov rbx, r8
    rbx = v6979;

    // 0x140f29186: mov rcx, rbx
    rcx = v7229;

    // 0x140f2918d: mov rdi, rbx
    rdi = v7229;

    // 0x140f291b3: mov rbx, rcx
    rbx = v7293;

    // 0x140f291c7: mov rcx, r8
    rcx = v7306;

    // 0x140f291ce: mov r12, r8
    r12 = v7306;

    // 0x140f291e7: add r9, r12
    r9 = t112;

    // 0x140f291ea: sub r9, r11
    r9 = t113;

    // 0x140f291ed: sub r9, r10
    r9 = v7370;

    // 0x140f291fa: add rax, r9
    rax = t114;

    // 0x140f291fd: add r14, qword ptr [rbp - 0x40]
    r14 = t115;

    // 0x140f29201: add r14, qword ptr [rbp - 0xc0]
    r14 = v7396;

    // 0x140f29208: add r14, r15
    r14 = t116;

    // 0x140f2920b: add r14, r10
    r14 = v7412;

    // 0x140f29218: add rcx, r14
    rcx = t117;

    // 0x140f2921f: mov r15, rbx
    r15 = v7337;

    // 0x140f29222: add rcx, rax
    rcx = v7430;

    // 0x140f29233: mov r14, qword ptr [rbp - 0x50]
    r14 = v2807;

    // 0x140f2924f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3065;

    // 0x140f29256: mov r11, qword ptr [rbp - 0x98]
    r11 = v3013;

    // 0x140f2925d: sub r11, rsi
    r11 = t118;

    // 0x140f29268: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6391;

    // 0x140f2926c: or r10, rdx
    r10 = v7516;

    // 0x140f2926f: mov r9, r10
    r9 = v7518;

    // 0x140f29276: add rsi, r9
    rsi = v7495;

    // 0x140f29279: mov rax, qword ptr [rbp - 0x58]
    rax = v3039;

    // 0x140f2927d: sub rax, rsi
    rax = t119;

    // 0x140f29280: add r8, rax
    r8 = t120;

    // 0x140f29283: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6840;

    // 0x140f29287: or rbx, qword ptr [rbp - 0x10]
    rbx = t121;

    // 0x140f29294: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4345;

    // 0x140f2929b: mov rdi, r14
    rdi = v7583;

    // 0x140f292a1: imul r8, rbx
    r8 = t122;

    // 0x140f292a5: sub rdi, rsi
    rdi = t123;

    // 0x140f292a8: add rsi, r8
    rsi = t124;

    // 0x140f292ab: sub rdi, r8
    rdi = t125;

    // 0x140f292ae: add r8, r9
    r8 = v7594;

    // 0x140f292b1: mov rax, r11
    rax = v7499;

    // 0x140f292b4: sub rax, r8
    rax = t126;

    // 0x140f292b7: mov r9, qword ptr [rbp - 0x18]
    r9 = v7185;

    // 0x140f292bf: add rsi, rdi
    rsi = v7606;

    // 0x140f292c2: sub rax, rdi
    rax = v7632;

    // 0x140f292d0: add rax, rsi
    rax = v7646;

    // 0x140f292d3: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2673;

    // 0x140f292da: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7444;

    // 0x140f292ef: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3078;

    // 0x140f292f6: imul rdi, rcx
    rdi = t127;

    // 0x140f292fa: mov rax, qword ptr [rbp - 0xe8]
    rax = v3026;

    // 0x140f29301: sub rcx, rax
    rcx = t128;

    // 0x140f29304: imul rcx, qword ptr [rbp - 0x28]
    rcx = v7721;

    // 0x140f29309: add rax, rcx
    rax = t129;

    // 0x140f2930c: sub rdi, rax
    rdi = t130;

    // 0x140f2930f: mov rsi, rax
    rsi = v7733;

    // 0x140f29316: mov rax, qword ptr [rbp - 0xf0]
    rax = v3091;

    // 0x140f2931d: sub rax, rsi
    rax = t131;

    // 0x140f29320: lea r8, [rsi + rdi]
    r8 = v7749;

    // 0x140f29324: add rcx, rdi
    rcx = v7729;

    // 0x140f29327: sub rax, rdi
    rax = v7757;

    // 0x140f2932a: neg rcx
    rcx = t132;

    // 0x140f2932d: mov rdi, rbx
    rdi = v7559;

    // 0x140f29330: imul rdi, rcx
    rdi = t133;

    // 0x140f29334: add r8, rdi
    r8 = t134;

    // 0x140f29337: sub rax, rdi
    rax = t135;

    // 0x140f2933a: sub rcx, rdi
    rcx = t136;

    // 0x140f29341: add r8, rax
    r8 = v7797;

    // 0x140f29344: sub rcx, rax
    rcx = v7813;

    // 0x140f2934b: add rcx, r8
    rcx = v7825;

    // 0x140f29352: mov r15, r11
    r15 = v7685;

    // 0x140f29355: mov rsi, r14
    rsi = v7583;

    // 0x140f29358: mov rax, qword ptr [rbp - 0xa0]
    rax = v3104;

    // 0x140f2935f: or rsi, rax
    rsi = t137;

    // 0x140f29362: lea rcx, [r14 + rax]
    rcx = t138;

    // 0x140f29366: mov r8, rcx
    r8 = v7877;

    // 0x140f29369: sub rcx, rsi
    rcx = t139;

    // 0x140f2936c: or r10, rbx
    r10 = v7559;

    // 0x140f2936f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3197;

    // 0x140f29376: imul r10, rsi
    r10 = t140;

    // 0x140f2937a: mov rdx, r14
    rdx = v7583;

    // 0x140f2938a: and r8, r11
    r8 = t141;

    // 0x140f2938d: shr rax, 0x28
    rax = t142;

    // 0x140f29398: or r9d, eax
    r9 = t143;

    // 0x140f2939e: adc r14d, eax
    r14 = t144;

    // 0x140f293a1: and rcx, r11
    rcx = t145;

    // 0x140f293a7: sbb r14d, r9d
    r14 = t146;

    // 0x140f293aa: add rcx, qword ptr [rbp - 0xa8]
    rcx = t147;

    // 0x140f293b1: shl r14, 0x28
    r14 = t148;

    // 0x140f293b5: sub rcx, r10
    rcx = t149;

    // 0x140f293b8: add rcx, r14
    rcx = t150;

    // 0x140f293bb: sub rsi, r10
    rsi = t151;

    // 0x140f293be: add r10, qword ptr [rbp - 0x80]
    r10 = t152;

    // 0x140f293c2: mov r11, qword ptr [rbp - 0x18]
    r11 = v7185;

    // 0x140f293ca: sub rsi, rcx
    rsi = v8016;

    // 0x140f293cd: add r10, rcx
    r10 = v8024;

    // 0x140f293d0: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7442;

    // 0x140f293db: add r10, rsi
    r10 = v8046;

    // 0x140f293ef: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3052;

    // 0x140f293f9: add rdx, qword ptr [rbp - 0x78]
    rdx = v5183;

    // 0x140f2940b: sub r13, rdi
    r13 = v5319;

    // 0x140f2940e: mov r14, qword ptr [rbp - 0x28]
    r14 = v6214;

    // 0x140f29412: imul r13, r14
    r13 = v8104;

    // 0x140f29416: add rdi, r13
    rdi = v8114;

    // 0x140f2941c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6391;

    // 0x140f29424: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5541;

    // 0x140f2942b: sub rdx, rcx
    rdx = v8142;

    // 0x140f2942e: mov rax, qword ptr [rbp - 0x88]
    rax = v4200;

    // 0x140f29438: sub rax, rcx
    rax = v8160;

    // 0x140f2943b: add r13, rcx
    r13 = v8114;

    // 0x140f2943e: add rcx, rdi
    rcx = v8118;

    // 0x140f29441: imul rdx, rbx
    rdx = t153;

    // 0x140f29445: sub rax, rdx
    rax = t154;

    // 0x140f29448: add r13, rdx
    r13 = t155;

    // 0x140f2944b: add rcx, rdx
    rcx = t156;

    // 0x140f29452: add r13, rax
    r13 = v8204;

    // 0x140f29455: add rcx, rax
    rcx = v8212;

    // 0x140f29458: neg r13
    r13 = t157;

    // 0x140f2945f: mov r10, r8
    r10 = v8054;

    // 0x140f29462: add rcx, r13
    rcx = v8232;

    // 0x140f29476: mov r9, qword ptr [rbp - 0x50]
    r9 = v2807;

    // 0x140f2947d: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3117;

    // 0x140f29484: sub rdx, rdi
    rdx = t158;

    // 0x140f29491: add rcx, rdx
    rcx = t159;

    // 0x140f29494: imul rcx, r14
    rcx = v8296;

    // 0x140f29498: add rdi, rcx
    rdi = t160;

    // 0x140f294a5: sub rdx, rdi
    rdx = t161;

    // 0x140f294ac: mov rax, qword ptr [rbp - 0x48]
    rax = v4373;

    // 0x140f294b0: sub rax, rdi
    rax = t162;

    // 0x140f294b3: add rdi, rdx
    rdi = v8308;

    // 0x140f294b6: add rcx, rdx
    rcx = v8304;

    // 0x140f294b9: sub rax, rdx
    rax = v8332;

    // 0x140f294bc: neg rcx
    rcx = t163;

    // 0x140f294bf: imul rbx, rcx
    rbx = t164;

    // 0x140f294c3: add rdi, rbx
    rdi = t165;

    // 0x140f294c6: sub rax, rbx
    rax = t166;

    // 0x140f294c9: sub rcx, rbx
    rcx = t167;

    // 0x140f294d0: add rdi, rax
    rdi = v8376;

    // 0x140f294d3: sub rcx, rax
    rcx = v8392;

    // 0x140f294da: add rcx, rdi
    rcx = v8404;

    // 0x140f294e4: mov rbx, r15
    rbx = v7864;

    // 0x140f294f4: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2792;

    // 0x140f29519: add rdx, qword ptr [rbp - 0x60]
    rdx = t168;

    // 0x140f2952e: sub r8, rcx
    r8 = v8456;

    // 0x140f29531: add rdx, r8
    rdx = t169;

    // 0x140f29534: mov r9, qword ptr [rbp - 0x38]
    r9 = v6840;

    // 0x140f29538: imul rdx, r9
    rdx = t170;

    // 0x140f2953c: sub r8, rdx
    r8 = t171;

    // 0x140f2953f: add rdi, r8
    rdi = t172;

    // 0x140f29542: add rcx, rax
    rcx = v8447;

    // 0x140f29545: add rcx, rdx
    rcx = t173;

    // 0x140f29552: add rax, rcx
    rax = t174;

    // 0x140f29559: mov r15, r10
    r15 = v8252;

    // 0x140f2955c: add rax, rdi
    rax = v8562;

    // 0x140f2955f: mov r12, rbx
    r12 = v8443;

    // 0x140f29573: mov r10, qword ptr [rbp - 0x58]
    r10 = v3039;

    // 0x140f2957a: add rax, qword ptr [rbp - 0x40]
    rax = t175;

    // 0x140f2958f: mov rbx, r14
    rbx = v8112;

    // 0x140f29592: imul rax, r14
    rax = v8628;

    // 0x140f295a0: imul rbx, rcx
    rbx = v8636;

    // 0x140f295b6: sub rbx, rdx
    rbx = v8638;

    // 0x140f295c6: imul rdi, qword ptr [rbp - 0x10]
    rdi = v8660;

    // 0x140f295d1: imul rcx, r9
    rcx = t176;

    // 0x140f295d5: sub rbx, rcx
    rbx = t177;

    // 0x140f295e2: add r8, rbx
    r8 = t178;

    // 0x140f295e9: sub rbx, r8
    rbx = v8692;

    // 0x140f295f6: add r9, rbx
    r9 = t179;

    // 0x140f29600: add rax, rdx
    rax = v8736;

    // 0x140f29606: add rax, rcx
    rax = t180;

    // 0x140f29609: add rax, r8
    rax = v8760;

    // 0x140f2960c: add rax, r9
    rax = v8768;

    // 0x140f29619: add rcx, rax
    rcx = t181;

    // 0x140f2961c: add rcx, qword ptr [rbp - 0x30]
    rcx = t182;

    // 0x140f29627: pop rbp
    rbp = v2057;

    // 0x14039168f: mov rsp, r12
    rsp = v8584;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7677;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7845;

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
    r9 = v8060;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8254;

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
    rdx = v8424;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039169f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee77 = t190;
    *(uint8_t*)0x7fff001fee76 = t191;
    *(uint8_t*)0x7fff001fee75 = t192;
    *(uint8_t*)0x7fff001fee74 = t193;
    *(uint8_t*)0x7fff001fee73 = t194;
    *(uint8_t*)0x7fff001fee72 = t195;
    *(uint8_t*)0x7fff001fee71 = t196;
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
    *(uint8_t*)0x7fff001fee97 = t197;
    *(uint8_t*)0x7fff001fee96 = t198;
    *(uint8_t*)0x7fff001fee95 = t199;
    *(uint8_t*)0x7fff001fee94 = t200;
    *(uint8_t*)0x7fff001fee93 = t201;
    *(uint8_t*)0x7fff001fee92 = t202;
    *(uint8_t*)0x7fff001fee91 = t203;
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
    *(uint8_t*)0x7fff001feecf = t204;
    *(uint8_t*)0x7fff001feece = t205;
    *(uint8_t*)0x7fff001feecd = t206;
    *(uint8_t*)0x7fff001feecc = t207;
    *(uint8_t*)0x7fff001feecb = t208;
    *(uint8_t*)0x7fff001feeca = t209;
    *(uint8_t*)0x7fff001feec9 = t210;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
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
    *(uint8_t*)0x7fff001fef2f = t218;
    *(uint8_t*)0x7fff001fef2e = t219;
    *(uint8_t*)0x7fff001fef2d = t220;
    *(uint8_t*)0x7fff001fef2c = t221;
    *(uint8_t*)0x7fff001fef2b = t222;
    *(uint8_t*)0x7fff001fef2a = t223;
    *(uint8_t*)0x7fff001fef29 = t224;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t225;
    *(uint8_t*)0x7fff001fef3e = t226;
    *(uint8_t*)0x7fff001fef3d = t227;
    *(uint8_t*)0x7fff001fef3c = t228;
    *(uint8_t*)0x7fff001fef3b = t229;
    *(uint8_t*)0x7fff001fef3a = t230;
    *(uint8_t*)0x7fff001fef39 = t231;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t232;
    *(uint8_t*)0x7fff001fef46 = t233;
    *(uint8_t*)0x7fff001fef45 = t234;
    *(uint8_t*)0x7fff001fef44 = t235;
    *(uint8_t*)0x7fff001fef43 = t236;
    *(uint8_t*)0x7fff001fef42 = t237;
    *(uint8_t*)0x7fff001fef41 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef97 = t246;
    *(uint8_t*)0x7fff001fef96 = t247;
    *(uint8_t*)0x7fff001fef95 = t248;
    *(uint8_t*)0x7fff001fef94 = t249;
    *(uint8_t*)0x7fff001fef93 = t250;
    *(uint8_t*)0x7fff001fef92 = t251;
    *(uint8_t*)0x7fff001fef91 = t252;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t253;
    *(uint8_t*)0x7fff001fef9e = t254;
    *(uint8_t*)0x7fff001fef9d = t255;
    *(uint8_t*)0x7fff001fef9c = t256;
    *(uint8_t*)0x7fff001fef9b = t257;
    *(uint8_t*)0x7fff001fef9a = t258;
    *(uint8_t*)0x7fff001fef99 = t259;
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
    *(uint8_t*)0x7fff001fefb7 = t260;
    *(uint8_t*)0x7fff001fefb6 = t261;
    *(uint8_t*)0x7fff001fefb5 = t262;
    *(uint8_t*)0x7fff001fefb4 = t263;
    *(uint8_t*)0x7fff001fefb3 = t264;
    *(uint8_t*)0x7fff001fefb2 = t265;
    *(uint8_t*)0x7fff001fefb1 = t266;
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

    // 0x1403daefd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417925ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417925df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f2836a: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f28379: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x61;
    *(uint8_t*)0x7fff001fed86 = 0x18;
    *(uint8_t*)0x7fff001fed85 = 0x19;
    *(uint8_t*)0x7fff001fed84 = 0x69;
    *(uint8_t*)0x7fff001fed83 = 0xf4;
    *(uint8_t*)0x7fff001fed82 = 0xac;
    *(uint8_t*)0x7fff001fed81 = 0xc7;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x140f283aa: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2822;

    // 0x140f283ca: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xdff9d47f3dfc9b2;

    // 0x140f283d1: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2876;

    // 0x140f283e2: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3b86563a621d6882;

    // 0x140f283e9: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2906;

    // 0x140f283f7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3b86563a621d6881;

    // 0x140f283fd: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140f28406: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2942;

    // 0x140f2842e: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x140f2843a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t267;
    *(uint8_t*)0x7fff001fed9e = t268;
    *(uint8_t*)0x7fff001fed9d = t269;
    *(uint8_t*)0x7fff001fed9c = t270;
    *(uint8_t*)0x7fff001fed9b = t271;
    *(uint8_t*)0x7fff001fed9a = t272;
    *(uint8_t*)0x7fff001fed99 = t273;
    *(uint64_t*)0x7fff001fed98 = v3013;

    // 0x140f28446: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t274;
    *(uint8_t*)0x7fff001fed4e = t275;
    *(uint8_t*)0x7fff001fed4d = t276;
    *(uint8_t*)0x7fff001fed4c = t277;
    *(uint8_t*)0x7fff001fed4b = t278;
    *(uint8_t*)0x7fff001fed4a = t279;
    *(uint8_t*)0x7fff001fed49 = t280;
    *(uint64_t*)0x7fff001fed48 = v3026;

    // 0x140f28455: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3039;

    // 0x140f28461: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3052;

    // 0x140f28470: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t281;
    *(uint8_t*)0x7fff001fed66 = t282;
    *(uint8_t*)0x7fff001fed65 = t283;
    *(uint8_t*)0x7fff001fed64 = t284;
    *(uint8_t*)0x7fff001fed63 = t285;
    *(uint8_t*)0x7fff001fed62 = t286;
    *(uint8_t*)0x7fff001fed61 = t287;
    *(uint64_t*)0x7fff001fed60 = v3065;

    // 0x140f2847f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t288;
    *(uint8_t*)0x7fff001fed56 = t289;
    *(uint8_t*)0x7fff001fed55 = t290;
    *(uint8_t*)0x7fff001fed54 = t291;
    *(uint8_t*)0x7fff001fed53 = t292;
    *(uint8_t*)0x7fff001fed52 = t293;
    *(uint8_t*)0x7fff001fed51 = t294;
    *(uint64_t*)0x7fff001fed50 = v3078;

    // 0x140f2848e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t295;
    *(uint8_t*)0x7fff001fed46 = t296;
    *(uint8_t*)0x7fff001fed45 = t297;
    *(uint8_t*)0x7fff001fed44 = t298;
    *(uint8_t*)0x7fff001fed43 = t299;
    *(uint8_t*)0x7fff001fed42 = t300;
    *(uint8_t*)0x7fff001fed41 = t301;
    *(uint64_t*)0x7fff001fed40 = v3091;

    // 0x140f2849d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t302;
    *(uint8_t*)0x7fff001fed96 = t303;
    *(uint8_t*)0x7fff001fed95 = t304;
    *(uint8_t*)0x7fff001fed94 = t305;
    *(uint8_t*)0x7fff001fed93 = t306;
    *(uint8_t*)0x7fff001fed92 = t307;
    *(uint8_t*)0x7fff001fed91 = t308;
    *(uint64_t*)0x7fff001fed90 = v3104;

    // 0x140f284ac: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t309;
    *(uint8_t*)0x7fff001fed36 = t310;
    *(uint8_t*)0x7fff001fed35 = t311;
    *(uint8_t*)0x7fff001fed34 = t312;
    *(uint8_t*)0x7fff001fed33 = t313;
    *(uint8_t*)0x7fff001fed32 = t314;
    *(uint8_t*)0x7fff001fed31 = t315;
    *(uint64_t*)0x7fff001fed30 = v3117;

    // 0x140f284c5: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed28 = v3005;

    // 0x140f284d3: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x79;
    *(uint8_t*)0x7fff001fede6 = 0x17;
    *(uint8_t*)0x7fff001fede5 = 0xd9;
    *(uint8_t*)0x7fff001fede4 = 0x46;
    *(uint8_t*)0x7fff001fede3 = 0x68;
    *(uint8_t*)0x7fff001fede2 = 0x87;
    *(uint8_t*)0x7fff001fede1 = 0xc4;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x140f284da: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3158;

    // 0x140f284eb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x6;
    *(uint8_t*)0x7fff001fed8e = 0xa0;
    *(uint8_t*)0x7fff001fed8d = 0x92;
    *(uint8_t*)0x7fff001fed8c = 0x6d;
    *(uint8_t*)0x7fff001fed8b = 0x2f;
    *(uint8_t*)0x7fff001fed8a = 0x44;
    *(uint8_t*)0x7fff001fed89 = 0xb7;
    *(uint64_t*)0x7fff001fed88 = v3178;

    // 0x140f284f5: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t316;
    *(uint8_t*)0x7fff001fed3e = t317;
    *(uint8_t*)0x7fff001fed3d = t318;
    *(uint8_t*)0x7fff001fed3c = t319;
    *(uint8_t*)0x7fff001fed3b = t320;
    *(uint8_t*)0x7fff001fed3a = t321;
    *(uint8_t*)0x7fff001fed39 = t322;
    *(uint64_t*)0x7fff001fed38 = v3197;

    // 0x140f28509: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc766119da86379dc;

    // 0x140f28534: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140f28563: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f285d2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3454;

    // 0x140f285e6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe528596804e4477b;

    // 0x140f2862a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6e852c1ec189ee4c;

    // 0x140f28674: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1d3d91aad0984964;

    // 0x140f2875e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f2882f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xf9;
    *(uint8_t*)0x7fff001fedb6 = 0x5f;
    *(uint8_t*)0x7fff001fedb5 = 0x6d;
    *(uint8_t*)0x7fff001fedb4 = 0x92;
    *(uint8_t*)0x7fff001fedb3 = 0xd0;
    *(uint8_t*)0x7fff001fedb2 = 0xbb;
    *(uint8_t*)0x7fff001fedb1 = 0x48;
    *(uint64_t*)0x7fff001fedb0 = v4177;

    // 0x140f2883b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0x9f;
    *(uint8_t*)0x7fff001fedad = 0xed;
    *(uint8_t*)0x7fff001fedac = 0x6e;
    *(uint8_t*)0x7fff001fedab = 0x4f;
    *(uint8_t*)0x7fff001fedaa = 0xeb;
    *(uint8_t*)0x7fff001feda9 = 0xa8;
    *(uint64_t*)0x7fff001feda8 = v4200;

    // 0x140f2885d: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed2f = 0xf9;
    *(uint8_t*)0x7fff001fed2e = 0x5f;
    *(uint8_t*)0x7fff001fed2d = 0x6d;
    *(uint8_t*)0x7fff001fed2c = 0x92;
    *(uint8_t*)0x7fff001fed2b = 0xd0;
    *(uint8_t*)0x7fff001fed2a = 0xbb;
    *(uint8_t*)0x7fff001fed29 = 0x48;
    *(uint64_t*)0x7fff001fed28 = v4227;

    // 0x140f288ca: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xf9;
    *(uint8_t*)0x7fff001fed6e = 0x5f;
    *(uint8_t*)0x7fff001fed6d = 0x6d;
    *(uint8_t*)0x7fff001fed6c = 0x92;
    *(uint8_t*)0x7fff001fed6b = 0xd0;
    *(uint8_t*)0x7fff001fed6a = 0xbb;
    *(uint8_t*)0x7fff001fed69 = 0x48;
    *(uint64_t*)0x7fff001fed68 = v4345;

    // 0x140f288d5: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3233;

    // 0x140f288dd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xf9;
    *(uint8_t*)0x7fff001fedee = 0x5f;
    *(uint8_t*)0x7fff001feded = 0x6d;
    *(uint8_t*)0x7fff001fedec = 0x92;
    *(uint8_t*)0x7fff001fedeb = 0xd0;
    *(uint8_t*)0x7fff001fedea = 0xbb;
    *(uint8_t*)0x7fff001fede9 = 0x48;
    *(uint64_t*)0x7fff001fede8 = v4373;

    // 0x140f28921: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4454;

    // 0x140f28954: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4515;

    // 0x140f2895c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4533;

    // 0x140f28978: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4497;

    // 0x140f289cb: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4671;

    // 0x140f289d2: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f289db: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f289e1: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140f289f8: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140f28a08: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140f28a22: cmp r14, r8
    *(bytes<0>*)<sym> = v4563;

    // 0x140f28a44: cmp r9, r8
    *(bytes<0>*)<sym> = v4655;

    // 0x140f28aa6: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f28abd: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f28ac9: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f28ad8: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f28af9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x3a;
    *(uint8_t*)0x7fff001fedbd = 0xce;
    *(uint8_t*)0x7fff001fedbc = 0x79;
    *(uint8_t*)0x7fff001fedbb = 0x2e;
    *(uint8_t*)0x7fff001fedba = 0xcd;
    *(uint8_t*)0x7fff001fedb9 = 0xb7;
    *(uint64_t*)0x7fff001fedb8 = v5183;

    // 0x140f28b91: cmp r14, r10
    *(bytes<0>*)<sym> = v5218;

    // 0x140f28bb5: cmp r15, r10
    *(bytes<0>*)<sym> = v5260;

    // 0x140f28bdf: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f28be8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f28bfc: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x51;
    *(uint8_t*)0x7fff001fedc6 = 0x5a;
    *(uint8_t*)0x7fff001fedc5 = 0x8;
    *(uint8_t*)0x7fff001fedc4 = 0xd0;
    *(uint8_t*)0x7fff001fedc3 = 0x96;
    *(uint8_t*)0x7fff001fedc2 = 0x27;
    *(uint8_t*)0x7fff001fedc1 = 0xa3;
    *(uint64_t*)0x7fff001fedc0 = v5541;

    // 0x140f28d63: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v5632;

    // 0x140f28d7d: cmp r9, rax
    *(bytes<0>*)<sym> = t323;

    // 0x140f28d84: and edi, ebx
    *(bytes<0>*)<sym> = t324;

    // 0x140f28e45: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6214;

    // 0x140f28ea5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb807eb871507ad71;

    // 0x140f28edd: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6391;

    // 0x140f28eeb: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x51;
    *(uint8_t*)0x7fff001fedce = 0x2e;
    *(uint8_t*)0x7fff001fedcd = 0xf2;
    *(uint8_t*)0x7fff001fedcc = 0xe8;
    *(uint8_t*)0x7fff001fedcb = 0xf8;
    *(uint8_t*)0x7fff001fedca = 0xb0;
    *(uint8_t*)0x7fff001fedc9 = 0xa4;
    *(uint64_t*)0x7fff001fedc8 = v6422;

    // 0x140f28ef9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t325;
    *(uint8_t*)0x7fff001fedf6 = t326;
    *(uint8_t*)0x7fff001fedf5 = t327;
    *(uint8_t*)0x7fff001fedf4 = t328;
    *(uint8_t*)0x7fff001fedf3 = t329;
    *(uint8_t*)0x7fff001fedf2 = t330;
    *(uint8_t*)0x7fff001fedf1 = t331;
    *(uint64_t*)0x7fff001fedf0 = v6442;

    // 0x140f28fc2: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6676;

    // 0x140f28fe9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6728;

    // 0x140f29036: cmp r9, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x140f29042: movzx ecx, dl
    *(bytes<0>*)<sym> = t333;
    *(bytes<0>*)<sym> = t334;

    // 0x140f29045: and esi, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x140f2904a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t336;
    *(uint8_t*)0x7fff001fedfe = t337;
    *(uint8_t*)0x7fff001fedfd = t338;
    *(uint8_t*)0x7fff001fedfc = t339;
    *(uint8_t*)0x7fff001fedfb = t340;
    *(uint8_t*)0x7fff001fedfa = t341;
    *(uint8_t*)0x7fff001fedf9 = t342;
    *(uint64_t*)0x7fff001fedf8 = v6840;

    // 0x140f2907d: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t343;
    *(uint8_t*)0x7fff001fedd6 = t344;
    *(uint8_t*)0x7fff001fedd5 = t345;
    *(uint8_t*)0x7fff001fedd4 = t346;
    *(uint8_t*)0x7fff001fedd3 = t347;
    *(uint8_t*)0x7fff001fedd2 = t348;
    *(uint8_t*)0x7fff001fedd1 = t349;
    *(uint64_t*)0x7fff001fedd0 = v6911;

    // 0x140f29162: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7185;

    // 0x140f291ad: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6d74b574b50cba62;

    // 0x140f29225: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t350;
    *(uint8_t*)0x7fff001fee06 = t351;
    *(uint8_t*)0x7fff001fee05 = t352;
    *(uint8_t*)0x7fff001fee04 = t353;
    *(uint8_t*)0x7fff001fee03 = t354;
    *(uint8_t*)0x7fff001fee02 = t355;
    *(uint8_t*)0x7fff001fee01 = t356;
    *(uint64_t*)0x7fff001fee00 = v7444;

    // 0x140f292c9: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7442;

    // 0x140f292de: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t357;
    *(uint8_t*)0x7fff001fee46 = t358;
    *(uint8_t*)0x7fff001fee45 = t359;
    *(uint8_t*)0x7fff001fee44 = t360;
    *(uint8_t*)0x7fff001fee43 = t361;
    *(uint8_t*)0x7fff001fee42 = t362;
    *(uint8_t*)0x7fff001fee41 = t363;
    *(uint64_t*)0x7fff001fee40 = v7687;

    // 0x140f292e1: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
    *(uint64_t*)0x7fff001fee48 = v7677;

    // 0x140f2934e: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t371;
    *(uint8_t*)0x7fff001fee76 = t372;
    *(uint8_t*)0x7fff001fee75 = t373;
    *(uint8_t*)0x7fff001fee74 = t374;
    *(uint8_t*)0x7fff001fee73 = t375;
    *(uint8_t*)0x7fff001fee72 = t376;
    *(uint8_t*)0x7fff001fee71 = t377;
    *(uint64_t*)0x7fff001fee70 = v7845;

    // 0x140f29398: or r9d, eax
    *(bytes<0>*)<sym> = t378;

    // 0x140f2939b: cmp r8, rdx
    *(bytes<0>*)<sym> = t379;

    // 0x140f2939e: adc r14d, eax
    *(bytes<0>*)<sym> = t380;

    // 0x140f293a4: cmp r8, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x140f293a7: sbb r14d, r9d
    *(bytes<0>*)<sym> = t382;

    // 0x140f293de: mov qword ptr [r15 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t383;
    *(uint8_t*)0x7fff001fef2e = t384;
    *(uint8_t*)0x7fff001fef2d = t385;
    *(uint8_t*)0x7fff001fef2c = t386;
    *(uint8_t*)0x7fff001fef2b = t387;
    *(uint8_t*)0x7fff001fef2a = t388;
    *(uint8_t*)0x7fff001fef29 = t389;
    *(uint64_t*)0x7fff001fef28 = v8060;

    // 0x140f29465: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t390;
    *(uint8_t*)0x7fff001fef36 = t391;
    *(uint8_t*)0x7fff001fef35 = t392;
    *(uint8_t*)0x7fff001fef34 = t393;
    *(uint8_t*)0x7fff001fef33 = t394;
    *(uint8_t*)0x7fff001fef32 = t395;
    *(uint8_t*)0x7fff001fef31 = t396;
    *(uint64_t*)0x7fff001fef30 = v8254;

    // 0x140f294dd: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
    *(uint64_t*)0x7fff001fefb0 = v8424;

    // 0x140f29562: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t404;
    *(uint8_t*)0x7fff001fefde = t405;
    *(uint8_t*)0x7fff001fefdd = t406;
    *(uint8_t*)0x7fff001fefdc = t407;
    *(uint8_t*)0x7fff001fefdb = t408;
    *(uint8_t*)0x7fff001fefda = t409;
    *(uint8_t*)0x7fff001fefd9 = t410;
    *(uint64_t*)0x7fff001fefd8 = v8576;

    // 0x140f2957e: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t411;
    *(uint8_t*)0x7fff001fefe6 = t412;
    *(uint8_t*)0x7fff001fefe5 = t413;
    *(uint8_t*)0x7fff001fefe4 = t414;
    *(uint8_t*)0x7fff001fefe3 = t415;
    *(uint8_t*)0x7fff001fefe2 = t416;
    *(uint8_t*)0x7fff001fefe1 = t417;
    *(uint64_t*)0x7fff001fefe0 = v8609;

    // 0x140391692: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x140391697;

    // 0x14039169f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x1403916a3;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t418;
    *(uint8_t*)0x515a08d09627a36c = t418;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t419;
    *(uint8_t*)0x515a08d09627a36c = t419;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t420;
    *(uint8_t*)0x515a08d09627a36c = t420;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t421;
    *(uint8_t*)0x515a08d09627a36c = t421;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t422;
    *(uint8_t*)0x515a08d09627a36c = t422;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t423;
    *(uint8_t*)0x515a08d09627a36c = t423;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t424;
    *(uint8_t*)0x515a08d09627a36c = t424;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t425;
    *(uint8_t*)0x515a08d09627a36c = t425;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t426;
    *(uint8_t*)0x515a08d09627a36c = t426;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t427;
    *(uint8_t*)0x515a08d09627a36c = t427;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t428;
    *(uint8_t*)0x515a08d09627a36c = t428;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t429;
    *(uint8_t*)0x515a08d09627a36c = t429;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t430;
    *(uint8_t*)0x515a08d09627a36c = t430;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t431;
    *(uint8_t*)0x515a08d09627a36c = t431;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t432;
    *(uint8_t*)0x515a08d09627a36c = t432;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t433;
    *(uint8_t*)0x515a08d09627a36c = t433;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t434;
    *(uint8_t*)0x515a08d09627a36c = t434;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t435;
    *(uint8_t*)0x515a08d09627a36c = t435;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t436;
    *(uint8_t*)0x515a08d09627a36c = t436;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t437;
    *(uint8_t*)0x515a08d09627a36c = t437;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t438;
    *(uint8_t*)0x515a08d09627a36c = t438;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t439;
    *(uint8_t*)0x515a08d09627a36c = t439;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t440;
    *(uint8_t*)0x515a08d09627a36c = t440;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t441;
    *(uint8_t*)0x515a08d09627a36c = t441;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t442;
    *(uint8_t*)0x515a08d09627a36c = t442;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t443;
    *(uint8_t*)0x515a08d09627a36c = t443;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t444;
    *(uint8_t*)0x515a08d09627a36c = t444;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t445;
    *(uint8_t*)0x515a08d09627a36c = t445;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t446;
    *(uint8_t*)0x515a08d09627a36c = t446;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t447;
    *(uint8_t*)0x515a08d09627a36c = t447;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t448;
    *(uint8_t*)0x515a08d09627a36c = t448;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t449;
    *(uint8_t*)0x515a08d09627a36c = t449;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t450;
    *(uint8_t*)0x515a08d09627a36c = t450;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t451;
    *(uint8_t*)0x515a08d09627a36c = t451;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t452;
    *(uint8_t*)0x515a08d09627a36c = t452;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t453;
    *(uint8_t*)0x515a08d09627a36c = t453;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t454;
    *(uint8_t*)0x515a08d09627a36c = t454;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t455;
    *(uint8_t*)0x515a08d09627a36c = t455;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t456;
    *(uint8_t*)0x515a08d09627a36c = t456;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t457;
    *(uint8_t*)0x515a08d09627a36c = t457;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t458;
    *(uint8_t*)0x515a08d09627a36c = t458;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t459;
    *(uint8_t*)0x515a08d09627a36c = t459;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t460;
    *(uint8_t*)0x515a08d09627a36c = t460;
```
