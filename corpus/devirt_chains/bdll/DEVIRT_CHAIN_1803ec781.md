# Devirtualized pseudocode — chain bdll_1803ec781

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ec781` |
| seed | `0xec9e717cb9da51c1` |
| insns_emulated | `4000` |
| expected_insns | `1300` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd712` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1255 |
| raw mem_writes | 6561 |
| stmts after lifting | 2724 |
| constant-only writes before fold | 1617 |
| constant-only writes after fold  | 1617 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 969 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd714
```

## CSE common sub-expressions

```
    t1 = -(v4226)
    t2 = -(zext<?>(v4241))
    t3 = (v4401 - v4224)
    t4 = -(zext<?>(v4405))
    t5 = (v4239 - v4438)
    t6 = (v4249 - (v4423 + zext<?>(v4455)))
    t7 = (v4472 + zext<?>(v4493))
    t8 = zext<?>(v6313)
    t9 = zext<?>(v6316)
   t10 = (v6324 >> 0x1e)
   t11 = concat(0x0, ((v6344 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v6352)
   t13 = (v6361 << 0x1e)
   t14 = (v6317 | v6363)
   t15 = (v6377 >> 0x3c)
   t16 = concat(extract<63:8>(v6353), ((v6391 == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, (((v6344 == 1) ? 0x1 : 0x0) & ((v6391 == 1) ? 0x1 : 0x0)))
   t18 = concat(0x0, ((((v6344 == 1) ? 0x1 : 0x0) & ((v6391 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6379)))
   t19 = (v6410 & v6370)
   t20 = zext<?>(v6420)
   t21 = (v6421 << 0x3c)
   t22 = (v6412 | v6423)
   t23 = (v6448 - v6430)
   t24 = -((v6326 + zext<?>(v6452)))
   t25 = (v6476 + v6430)
   t26 = ((v6488 + v6326) + zext<?>(v6482))
   t27 = -(v6500)
   t28 = -((v6326 + zext<?>(v6504)))
   t29 = (v6502 + v5639)
   t30 = (v6512 + zext<?>(v6524))
   t31 = (v6581 - v6478)
   t32 = (v6541 - (v6490 + zext<?>(v6585)))
   t33 = (v6603 + v6480)
   t34 = ((v6599 + v6492) + zext<?>(v6609))
   t35 = (v6627 ^ v6623)
   t36 = (v6629 * v6623)
   t37 = (v6640 >> 0x3c)
   t38 = (v6658 >> 0x26)
   t39 = zext<?>(v6669)
   t40 = (v6662 >> (zext<64>(extract<7:0>(v6642)) & 0x3f))
   t41 = (v6702 ^ v6700)
   t42 = (v6704 * v6700)
   t43 = (v6715 >> 0x3c)
   t44 = (v6724 >> 0x26)
   t45 = zext<?>(v6735)
   t46 = (v6728 >> (zext<64>(extract<7:0>(v6717)) & 0x3f))
   t47 = (v6672 ^ v6636)
   t48 = (v6745 * v6623)
   t49 = (v6738 ^ v6711)
   t50 = (v6756 * v6700)
   t51 = (v6752 ^ v6763)
   t52 = (v6776 ^ v6774)
   t53 = (v6778 * v6774)
   t54 = (v6789 >> 0x3c)
   t55 = (v6798 >> 0x26)
   t56 = zext<?>(v6809)
   t57 = (v6802 >> (zext<64>(extract<7:0>(v6791)) & 0x3f))
   t58 = (v6819 + v6767)
   t59 = (v6812 ^ v6785)
   t60 = (v6829 * v6774)
   t61 = (v6836 ^ v6763)
   t62 = (v6849 ^ v6847)
   t63 = (v6851 * v6847)
   t64 = (v6862 >> 0x3c)
   t65 = (v6871 >> 0x26)
   t66 = zext<?>(v6882)
   t67 = (v6875 >> (zext<64>(extract<7:0>(v6864)) & 0x3f))
   t68 = (v6892 ^ v6840)
   t69 = (v6885 ^ v6858)
   t70 = (v6901 * v6847)
   t71 = (v6908 ^ v6763)
   t72 = (v6919 ^ v6912)
   t73 = (v6921 | v6894)
   t74 = concat(0x0, ((v6940 == 1) ? 0x1 : 0x0))
   t75 = (v6946 ^ v6944)
   t76 = (v6948 * v6944)
   t77 = (v6959 >> 0x3c)
   t78 = (v6968 >> 0x26)
   t79 = zext<?>(v6981)
   t80 = (v6974 >> (zext<64>(extract<7:0>(v6961)) & 0x3f))
   t81 = (v6984 ^ v6970)
   t82 = (v6991 * v6944)
   t83 = (v6998 ^ v6763)
   t84 = concat(0x0, ((v7017 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v7023)
   t86 = concat(extract<63:8>(v7002), 0xde)
   t87 = zext<?>(v7074)
   t88 = zext<?>(v7130)
   t89 = (v6821 * v7031)
   t90 = (v7186 - v7160)
   t91 = concat(extract<63:8>(v7160), 0x1)
   t92 = zext<?>(v7272)
   t93 = zext<?>(v7291)
   t94 = zext<?>(v7294)
   t95 = zext<?>(v7335)
   t96 = zext<?>(v7370)
   t97 = zext<?>(v7522)
   t98 = (v7209 + v7160)
   t99 = (v7589 - v7581)
  t100 = (v7599 + v7591)
  t101 = (v7613 - v7581)
  t102 = (v8052 - v7581)
  t103 = (v8067 - v7767)
  t104 = (v8083 + v8075)
  t105 = (v7581 + v4278)
  t106 = (v8101 + v7767)
  t107 = (v8117 + v8109)
  t108 = (v8165 - v8163)
  t109 = (v8246 + v8163)
  t110 = (v8334 - v8326)
  t111 = (v8344 + v8336)
  t112 = -(v8438)
  t113 = (v8463 - v8438)
  t114 = (v8465 - v8457)
  t115 = (v8457 + v8438)
  t116 = (v8489 + v8481)
  t117 = -((v8461 + zext<?>(v8505)))
  t118 = extract<127:64>(zext<?>(v8503))
  t119 = (v8589 + v8584)
  t120 = (v8438 + v8588)
  t121 = ((v8609 + v8521) + zext<?>(v8603))
  t122 = (v8662 - v8588)
  t123 = (v8672 - (v8593 + zext<?>(v8666)))
  t124 = (v8697 + v8601)
  t125 = ((v8693 + v8611) + zext<?>(v8703))
  t126 = (v8839 + v4224)
  t127 = (v8849 + zext<?>(v8843))
  t128 = (v8851 + zext<?>(v8873))
  t129 = (v8918 + zext<?>(v8912))
  t130 = (v8920 - zext<?>(v8943))
  t131 = (v8972 + v8879)
  t132 = ((v8968 + v8891) + zext<?>(v8978))
  t133 = (v9045 * v9047)
  t134 = (v9053 * v9047)
  t135 = (v9059 + v9055)
  t136 = (v9055 - v9069)
  t137 = (v9081 + v9073)
  t138 = (v9103 + v9095)
  t139 = (v9095 - v9113)
  t140 = (v9125 + v9117)
  t141 = (v9049 + v4291)
  t142 = (v9139 + v9069)
  t143 = (v9155 + v9113)
  t144 = (v9179 + v9171)
  t145 = (v9181 + v8144)
  t146 = zext<?>(v9271)
  t147 = zext<?>(v9282)
  t148 = (v9389 * v9387)
  t149 = (v9395 >> 0x20)
  t150 = (v9404 >> 0x3c)
  t151 = (v9397 >> (zext<64>(extract<7:0>(v9406)) & 0x3f))
  t152 = (v9413 ^ v9391)
  t153 = (v9420 * v9387)
  t154 = (v9427 ^ v9385)
  t155 = (v9438 * v9431)
  t156 = -(v9440)
  t157 = (v9456 * v9431)
  t158 = -(v9458)
  t159 = (v9474 * v9431)
  t160 = -(v9476)
  t161 = (v9492 * v9431)
  t162 = -(v9494)
  t163 = (v9510 * v9431)
  t164 = (v9516 ^ v9385)
  t165 = (v9518 ^ v9512)
  t166 = (v9532 * v9431)
  t167 = (v9538 - v9534)
  t168 = extract<63:56>(v2059)
  t169 = extract<55:48>(v2059)
  t170 = extract<47:40>(v2059)
  t171 = extract<39:32>(v2059)
  t172 = extract<31:24>(v2059)
  t173 = extract<23:16>(v2059)
  t174 = extract<15:8>(v2059)
  t175 = extract<63:56>(v2050)
  t176 = extract<55:48>(v2050)
  t177 = extract<47:40>(v2050)
  t178 = extract<39:32>(v2050)
  t179 = extract<31:24>(v2050)
  t180 = extract<23:16>(v2050)
  t181 = extract<15:8>(v2050)
  t182 = extract<63:56>(v2056)
  t183 = extract<55:48>(v2056)
  t184 = extract<47:40>(v2056)
  t185 = extract<39:32>(v2056)
  t186 = extract<31:24>(v2056)
  t187 = extract<23:16>(v2056)
  t188 = extract<15:8>(v2056)
  t189 = extract<63:56>(v2048)
  t190 = extract<55:48>(v2048)
  t191 = extract<47:40>(v2048)
  t192 = extract<39:32>(v2048)
  t193 = extract<31:24>(v2048)
  t194 = extract<23:16>(v2048)
  t195 = extract<15:8>(v2048)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v2055)
  t204 = extract<55:48>(v2055)
  t205 = extract<47:40>(v2055)
  t206 = extract<39:32>(v2055)
  t207 = extract<31:24>(v2055)
  t208 = extract<23:16>(v2055)
  t209 = extract<15:8>(v2055)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2247)
  t225 = extract<55:48>(v2247)
  t226 = extract<47:40>(v2247)
  t227 = extract<39:32>(v2247)
  t228 = extract<31:24>(v2247)
  t229 = extract<23:16>(v2247)
  t230 = extract<15:8>(v2247)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2057)
  t246 = extract<55:48>(v2057)
  t247 = extract<47:40>(v2057)
  t248 = extract<39:32>(v2057)
  t249 = extract<31:24>(v2057)
  t250 = extract<23:16>(v2057)
  t251 = extract<15:8>(v2057)
  t252 = extract<63:56>(v4224)
  t253 = extract<55:48>(v4224)
  t254 = extract<47:40>(v4224)
  t255 = extract<39:32>(v4224)
  t256 = extract<31:24>(v4224)
  t257 = extract<23:16>(v4224)
  t258 = extract<15:8>(v4224)
  t259 = extract<63:56>(v4304)
  t260 = extract<55:48>(v4304)
  t261 = extract<47:40>(v4304)
  t262 = extract<39:32>(v4304)
  t263 = extract<31:24>(v4304)
  t264 = extract<23:16>(v4304)
  t265 = extract<15:8>(v4304)
  t266 = extract<63:56>(v4317)
  t267 = extract<55:48>(v4317)
  t268 = extract<47:40>(v4317)
  t269 = extract<39:32>(v4317)
  t270 = extract<31:24>(v4317)
  t271 = extract<23:16>(v4317)
  t272 = extract<15:8>(v4317)
  t273 = extract<63:56>(v4330)
  t274 = extract<55:48>(v4330)
  t275 = extract<47:40>(v4330)
  t276 = extract<39:32>(v4330)
  t277 = extract<31:24>(v4330)
  t278 = extract<23:16>(v4330)
  t279 = extract<15:8>(v4330)
  t280 = extract<63:56>(v4343)
  t281 = extract<55:48>(v4343)
  t282 = extract<47:40>(v4343)
  t283 = extract<39:32>(v4343)
  t284 = extract<31:24>(v4343)
  t285 = extract<23:16>(v4343)
  t286 = extract<15:8>(v4343)
  t287 = extract<63:56>(v4382)
  t288 = extract<55:48>(v4382)
  t289 = extract<47:40>(v4382)
  t290 = extract<39:32>(v4382)
  t291 = extract<31:24>(v4382)
  t292 = extract<23:16>(v4382)
  t293 = extract<15:8>(v4382)
  t294 = extract<63:56>(v4423)
  t295 = extract<55:48>(v4423)
  t296 = extract<47:40>(v4423)
  t297 = extract<39:32>(v4423)
  t298 = extract<31:24>(v4423)
  t299 = extract<23:16>(v4423)
  t300 = extract<15:8>(v4423)
  t301 = extract<63:56>(v4438)
  t302 = extract<55:48>(v4438)
  t303 = extract<47:40>(v4438)
  t304 = extract<39:32>(v4438)
  t305 = extract<31:24>(v4438)
  t306 = extract<23:16>(v4438)
  t307 = extract<15:8>(v4438)
  t308 = extract<63:56>(v4453)
  t309 = extract<55:48>(v4453)
  t310 = extract<47:40>(v4453)
  t311 = extract<39:32>(v4453)
  t312 = extract<31:24>(v4453)
  t313 = extract<23:16>(v4453)
  t314 = extract<15:8>(v4453)
  t315 = extract<63:56>(v4472)
  t316 = extract<55:48>(v4472)
  t317 = extract<47:40>(v4472)
  t318 = extract<39:32>(v4472)
  t319 = extract<31:24>(v4472)
  t320 = extract<23:16>(v4472)
  t321 = extract<15:8>(v4472)
  t322 = extract<63:56>(v4491)
  t323 = extract<55:48>(v4491)
  t324 = extract<47:40>(v4491)
  t325 = extract<39:32>(v4491)
  t326 = extract<31:24>(v4491)
  t327 = extract<23:16>(v4491)
  t328 = extract<15:8>(v4491)
  t329 = extract<63:56>(v4510)
  t330 = extract<55:48>(v4510)
  t331 = extract<47:40>(v4510)
  t332 = extract<39:32>(v4510)
  t333 = extract<31:24>(v4510)
  t334 = extract<23:16>(v4510)
  t335 = extract<15:8>(v4510)
  t336 = extract<31:0>((0x10 + v6311))
  t337 = (v6313 & 0x3fffffff)
  t338 = (v6316 - 0x10)
  t339 = (extract<31:0>(v6328) + extract<31:0>(v6350))
  t340 = (v6352 & 0x3fffffff)
  t341 = ((((v6344 == 1) ? 0x1 : 0x0) & ((v6391 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6379))
  t342 = zext<?>(v6419)
  t343 = extract<63:56>(v6430)
  t344 = extract<55:48>(v6430)
  t345 = extract<47:40>(v6430)
  t346 = extract<39:32>(v6430)
  t347 = extract<31:24>(v6430)
  t348 = extract<23:16>(v6430)
  t349 = extract<15:8>(v6430)
  t350 = extract<63:56>(v6522)
  t351 = extract<55:48>(v6522)
  t352 = extract<47:40>(v6522)
  t353 = extract<39:32>(v6522)
  t354 = extract<31:24>(v6522)
  t355 = extract<23:16>(v6522)
  t356 = extract<15:8>(v6522)
  t357 = extract<63:56>(v6541)
  t358 = extract<55:48>(v6541)
  t359 = extract<47:40>(v6541)
  t360 = extract<39:32>(v6541)
  t361 = extract<31:24>(v6541)
  t362 = extract<23:16>(v6541)
  t363 = extract<15:8>(v6541)
  t364 = extract<31:0>(v6642)
  t365 = extract<31:0>(v6717)
  t366 = extract<31:0>(v6791)
  t367 = extract<31:0>(v6864)
  t368 = extract<31:0>(v6961)
  t369 = (v7002 - v7009)
  t370 = (extract<31:0>(v7021) & extract<31:0>(v6942))
  t371 = extract<63:56>(v7024)
  t372 = extract<55:48>(v7024)
  t373 = extract<47:40>(v7024)
  t374 = extract<39:32>(v7024)
  t375 = extract<31:24>(v7023)
  t376 = extract<23:16>(v7023)
  t377 = extract<15:8>(v7023)
  t378 = extract<31:0>(v7072)
  t379 = extract<63:56>(v7160)
  t380 = extract<55:48>(v7160)
  t381 = extract<47:40>(v7160)
  t382 = extract<39:32>(v7160)
  t383 = extract<31:24>(v7160)
  t384 = extract<23:16>(v7160)
  t385 = extract<15:8>(v7160)
  t386 = zext<?>(v6615)
  t387 = zext<?>(v6607)
  t388 = concat(v6615, v6607)
  t389 = extract<63:56>(v6615)
  t390 = extract<55:48>(v6615)
  t391 = extract<47:40>(v6615)
  t392 = extract<39:32>(v6615)
  t393 = extract<31:24>(v6615)
  t394 = extract<23:16>(v6615)
  t395 = extract<15:8>(v6615)
  t396 = extract<7:0>(v6615)
  t397 = extract<63:56>(v6607)
  t398 = extract<55:48>(v6607)
  t399 = extract<47:40>(v6607)
  t400 = extract<39:32>(v6607)
  t401 = extract<31:24>(v6607)
  t402 = extract<23:16>(v6607)
  t403 = extract<15:8>(v6607)
  t404 = extract<63:56>(v8144)
  t405 = extract<55:48>(v8144)
  t406 = extract<47:40>(v8144)
  t407 = extract<39:32>(v8144)
  t408 = extract<31:24>(v8144)
  t409 = extract<23:16>(v8144)
  t410 = extract<15:8>(v8144)
  t411 = extract<63:56>(v8250)
  t412 = extract<55:48>(v8250)
  t413 = extract<47:40>(v8250)
  t414 = extract<39:32>(v8250)
  t415 = extract<31:24>(v8250)
  t416 = extract<23:16>(v8250)
  t417 = extract<15:8>(v8250)
  t418 = extract<63:56>(v8493)
  t419 = extract<55:48>(v8493)
  t420 = extract<47:40>(v8493)
  t421 = extract<39:32>(v8493)
  t422 = extract<31:24>(v8493)
  t423 = extract<23:16>(v8493)
  t424 = extract<15:8>(v8493)
  t425 = extract<63:56>(v8701)
  t426 = extract<55:48>(v8701)
  t427 = extract<47:40>(v8701)
  t428 = extract<39:32>(v8701)
  t429 = extract<31:24>(v8701)
  t430 = extract<23:16>(v8701)
  t431 = extract<15:8>(v8701)
  t432 = extract<63:56>(v8728)
  t433 = extract<55:48>(v8728)
  t434 = extract<47:40>(v8728)
  t435 = extract<39:32>(v8728)
  t436 = extract<31:24>(v8728)
  t437 = extract<23:16>(v8728)
  t438 = extract<15:8>(v8728)
  t439 = extract<63:56>(v8928)
  t440 = extract<55:48>(v8928)
  t441 = extract<47:40>(v8928)
  t442 = extract<39:32>(v8928)
  t443 = extract<31:24>(v8928)
  t444 = extract<23:16>(v8928)
  t445 = extract<15:8>(v8928)
  t446 = extract<63:56>(v8984)
  t447 = extract<55:48>(v8984)
  t448 = extract<47:40>(v8984)
  t449 = extract<39:32>(v8984)
  t450 = extract<31:24>(v8984)
  t451 = extract<23:16>(v8984)
  t452 = extract<15:8>(v8984)
  t453 = extract<63:56>(v8976)
  t454 = extract<55:48>(v8976)
  t455 = extract<47:40>(v8976)
  t456 = extract<39:32>(v8976)
  t457 = extract<31:24>(v8976)
  t458 = extract<23:16>(v8976)
  t459 = extract<15:8>(v8976)
  t460 = concat(v8898, v8899, v8900, v8901, v8902, v8903, v8904, v8905, v8931, v8932, v8933, v8934, v8935, v8936, v8937, v8938)
  t461 = concat(v8993, v8994, v8995, v8996, v8997, v8998, v8999, v9000, v9004, v9005, v9006, v9007, v9008, v9009, v9010, v9011)
  t462 = extract<63:56>(v9245)
  t463 = extract<55:48>(v9245)
  t464 = extract<47:40>(v9245)
  t465 = extract<39:32>(v9245)
  t466 = extract<31:24>(v9245)
  t467 = extract<23:16>(v9245)
  t468 = extract<15:8>(v9245)
  t469 = extract<63:56>(v9249)
  t470 = extract<55:48>(v9249)
  t471 = extract<47:40>(v9249)
  t472 = extract<39:32>(v9249)
  t473 = extract<31:24>(v9249)
  t474 = extract<23:16>(v9249)
  t475 = extract<15:8>(v9249)
  t476 = extract<63:56>(v9265)
  t477 = extract<55:48>(v9265)
  t478 = extract<47:40>(v9265)
  t479 = extract<39:32>(v9265)
  t480 = extract<31:24>(v9265)
  t481 = extract<23:16>(v9265)
  t482 = extract<15:8>(v9265)
  t483 = extract<63:56>(v9223)
  t484 = extract<55:48>(v9223)
  t485 = extract<47:40>(v9223)
  t486 = extract<39:32>(v9223)
  t487 = extract<31:24>(v9223)
  t488 = extract<23:16>(v9223)
  t489 = extract<15:8>(v9223)
  t490 = extract<63:56>(v9257)
  t491 = extract<55:48>(v9257)
  t492 = extract<47:40>(v9257)
  t493 = extract<39:32>(v9257)
  t494 = extract<31:24>(v9257)
  t495 = extract<23:16>(v9257)
  t496 = extract<15:8>(v9257)
  t497 = extract<7:0>(v9534)
  t498 = (0x2 * extract<7:0>(v9534))
  t499 = (0x3 * extract<7:0>(v9534))
  t500 = (0x4 * extract<7:0>(v9534))
  t501 = (0x5 * extract<7:0>(v9534))
  t502 = (0x6 * extract<7:0>(v9534))
  t503 = (0x7 * extract<7:0>(v9534))
  t504 = (0x8 * extract<7:0>(v9534))
  t505 = (0x9 * extract<7:0>(v9534))
  t506 = (0xa * extract<7:0>(v9534))
  t507 = (0xb * extract<7:0>(v9534))
  t508 = (0xc * extract<7:0>(v9534))
  t509 = (0xd * extract<7:0>(v9534))
  t510 = (0xe * extract<7:0>(v9534))
  t511 = (0xf * extract<7:0>(v9534))
  t512 = (0x10 * extract<7:0>(v9534))
  t513 = (0x11 * extract<7:0>(v9534))
  t514 = (0x12 * extract<7:0>(v9534))
  t515 = (0x13 * extract<7:0>(v9534))
  t516 = (0x14 * extract<7:0>(v9534))
  t517 = (0x15 * extract<7:0>(v9534))
  t518 = (0x16 * extract<7:0>(v9534))
  t519 = (0x17 * extract<7:0>(v9534))
  t520 = (0x18 * extract<7:0>(v9534))
  t521 = (0x19 * extract<7:0>(v9534))
  t522 = (0x1a * extract<7:0>(v9534))
  t523 = (0x1b * extract<7:0>(v9534))
  t524 = (0x1c * extract<7:0>(v9534))
  t525 = (0x1d * extract<7:0>(v9534))
  t526 = (0x1e * extract<7:0>(v9534))
  t527 = (0x1f * extract<7:0>(v9534))
  t528 = (0x20 * extract<7:0>(v9534))
  t529 = (0x21 * extract<7:0>(v9534))
  t530 = (0x22 * extract<7:0>(v9534))
  t531 = (0x23 * extract<7:0>(v9534))
  t532 = (0x24 * extract<7:0>(v9534))
  t533 = (0x25 * extract<7:0>(v9534))
  t534 = (0x26 * extract<7:0>(v9534))
  t535 = (0x27 * extract<7:0>(v9534))
  t536 = (0x28 * extract<7:0>(v9534))
  t537 = (0x29 * extract<7:0>(v9534))
  t538 = (0x2a * extract<7:0>(v9534))
  t539 = (0x2b * extract<7:0>(v9534))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18128f9bb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1817300f9: mov rbp, rsp
    rbp = v2770;

    // 0x181730103: mov rsi, r12
    rsi = v2673;

    // 0x18173010d: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18173014a: mov r14, qword ptr [rsi + 0x170]
    r14 = v2411;

    // 0x181730167: mov rdx, r14
    rdx = v2878;

    // 0x181730184: mov rdx, rcx
    rdx = v2962;

    // 0x18173018b: or rdi, rdx
    rdi = v2902;

    // 0x18173018e: mov rdx, r14
    rdx = v2878;

    // 0x181730195: mov rsi, rdx
    rsi = v2982;

    // 0x1817301bc: or rdi, rdx
    rdi = v3042;

    // 0x1817301c9: mov r9, r14
    r9 = v2878;

    // 0x1817301cc: xor r9, r8
    r9 = v3056;

    // 0x1817301d3: mov rax, r9
    rax = v3067;

    // 0x1817301e5: mov rdx, r9
    rdx = v3067;

    // 0x181730204: mov r9, r14
    r9 = v2878;

    // 0x181730207: xor r9, r8
    r9 = v3128;

    // 0x18173020e: mov rax, r9
    rax = v3139;

    // 0x181730215: mov rsi, r9
    rsi = v3139;

    // 0x181730231: mov r8, rdi
    r8 = v3049;

    // 0x18173026c: mov r9, r14
    r9 = v2878;

    // 0x18173026f: xor r9, rdx
    r9 = v3250;

    // 0x181730276: mov rax, r9
    rax = v3261;

    // 0x18173027d: mov r11, r9
    r11 = v3261;

    // 0x1817302d1: mov r9, r14
    r9 = v2878;

    // 0x1817302d4: xor r9, rdx
    r9 = v3375;

    // 0x1817302db: mov rax, r9
    rax = v3386;

    // 0x1817302e2: mov r11, r9
    r11 = v3386;

    // 0x18173033f: add r9, r8
    r9 = v3187;

    // 0x181730342: imul r9, r12
    r9 = v3526;

    // 0x181730352: mov r8, qword ptr [rbp - 0x20]
    r8 = v2805;

    // 0x181730370: mov rax, r14
    rax = v2878;

    // 0x181730379: mov rdx, rax
    rdx = v3597;

    // 0x181730391: mov rdi, rcx
    rdi = v3650;

    // 0x181730398: or r10, rdi
    r10 = v3588;

    // 0x18173039b: mov rdx, r14
    rdx = v2878;

    // 0x1817303c7: mov r15, r14
    r15 = v2878;

    // 0x1817303ca: xor r15, rbx
    r15 = v3726;

    // 0x1817303d1: mov rax, r15
    rax = v3737;

    // 0x1817303dc: mov rdi, r15
    rdi = v3737;

    // 0x1817303f7: or r10, r11
    r10 = v3779;

    // 0x18173040b: mov rbx, r14
    rbx = v2878;

    // 0x18173040e: xor rbx, r11
    rbx = v3804;

    // 0x181730415: mov rax, rbx
    rax = v3815;

    // 0x18173041c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x181730423: mov r12, rbx
    r12 = v3815;

    // 0x181730452: mov rbx, r14
    rbx = v2878;

    // 0x181730455: xor rbx, r11
    rbx = v3877;

    // 0x18173045c: mov rax, rbx
    rax = v3888;

    // 0x181730463: mov r12, rbx
    r12 = v3888;

    // 0x18173048c: mov r11, r10
    r11 = v3786;

    // 0x18173049b: or rax, r15
    rax = v3870;

    // 0x1817304ab: mov r12, r14
    r12 = v2878;

    // 0x1817304ae: xor r12, r15
    r12 = v3980;

    // 0x1817304b5: mov rax, r12
    rax = v3991;

    // 0x1817304bc: mov r13, r12
    r13 = v3991;

    // 0x1817304f9: imul rax, rcx
    rax = v4076;

    // 0x181730503: imul rax, qword ptr [rbp - 0x28]
    rax = v4096;

    // 0x181730512: mov r8, qword ptr [rbp - 0x20]
    r8 = v2805;

    // 0x181730520: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2398;

    // 0x18173054b: mov r10, rcx
    r10 = v4162;

    // 0x181730572: mov rsi, qword ptr [rdx + 0xb8]
    rsi = v2054;

    // 0x181730579: mov rbx, rsi
    rbx = v4224;

    // 0x181730583: neg rbx
    rbx = t1;

    // 0x18173058c: sbb r15, r15
    r15 = t2;

    // 0x1817305a0: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x1817305aa: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2234;

    // 0x1817305b5: mov r9, qword ptr [rdx + 0x78]
    r9 = v2048;

    // 0x1817305c0: mov r9, qword ptr [rdx + 0x80]
    r9 = v2049;

    // 0x1817305ce: mov r8, qword ptr [rdx + 0xc8]
    r8 = v2051;

    // 0x1817305dc: mov r11, qword ptr [rdx + 0x120]
    r11 = v2058;

    // 0x181730606: mov r11, qword ptr [rdx + 0x178]
    r11 = v2057;

    // 0x18173061b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4259;

    // 0x181730626: mov rdx, r10
    rdx = v4170;

    // 0x181730629: sub rdx, rsi
    rdx = t3;

    // 0x18173062c: mov rax, rdi
    rax = v4185;

    // 0x18173062f: sbb rax, 0
    rax = t4;

    // 0x181730633: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4206;

    // 0x18173063a: imul rax, rdi
    rax = v4413;

    // 0x181730645: imul rdx, rdi
    rdx = v4403;

    // 0x181730650: sub rbx, rdx
    rbx = t5;

    // 0x18173065a: sbb r15, rax
    r15 = t6;

    // 0x181730664: add r12, rbx
    r12 = v4453;

    // 0x18173066e: adc r13, r15
    r13 = t7;

    // 0x181730678: mov rsi, r14
    rsi = v2878;

    // 0x18173068c: mov rax, r8
    rax = v4541;

    // 0x18173068f: sub rax, r14
    rax = v4543;

    // 0x181730692: mov rdi, r14
    rdi = v2878;

    // 0x181730699: mov r9, qword ptr [rbp - 0x78]
    r9 = v3504;

    // 0x18173069d: mov r11, r9
    r11 = v4566;

    // 0x1817306a4: add r11, rsi
    r11 = v4533;

    // 0x1817306a7: imul rax, qword ptr [rbp - 0x60]
    rax = v4545;

    // 0x1817306b9: mov r10, qword ptr [rbp - 0x20]
    r10 = v2805;

    // 0x1817306ed: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3557;

    // 0x1817306f1: imul r15, rcx
    r15 = v4624;

    // 0x1817306f8: mov r14, qword ptr [rbp - 0x50]
    r14 = v2865;

    // 0x1817306fc: imul r11, r14
    r11 = v4574;

    // 0x181730706: imul rax, rcx
    rax = v4670;

    // 0x181730721: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2911;

    // 0x181730727: mov r15, rcx
    r15 = v4722;

    // 0x18173072e: or rbx, r15
    rbx = v4696;

    // 0x181730756: or rbx, r15
    rbx = v4786;

    // 0x181730759: mov rsi, r8
    rsi = v4541;

    // 0x18173075f: mov r15, rdx
    r15 = v4531;

    // 0x181730769: mov rdx, r9
    rdx = v4566;

    // 0x18173076c: add rsi, rbx
    rsi = v4812;

    // 0x18173076f: imul rsi, r14
    rsi = v4826;

    // 0x181730780: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3597;

    // 0x18173078d: or r12, rcx
    r12 = v4840;

    // 0x181730798: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3670;

    // 0x1817307b4: or r12, rcx
    r12 = v4928;

    // 0x1817307b7: mov r11, r8
    r11 = v4541;

    // 0x1817307c0: imul r11, qword ptr [rbp - 0x60]
    r11 = v4944;

    // 0x1817307c8: mov rax, r10
    rax = v4596;

    // 0x1817307d6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3557;

    // 0x1817307e2: imul r11, rdi
    r11 = v5020;

    // 0x1817307e8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2878;

    // 0x181730802: mov r14, qword ptr [rbp - 0x10]
    r14 = v2911;

    // 0x18173080a: mov r13, r15
    r13 = v5074;

    // 0x181730811: or rbx, r13
    rbx = v5048;

    // 0x181730825: mov r9, qword ptr [rbp - 0x48]
    r9 = v2982;

    // 0x18173083d: or rbx, r13
    rbx = v5134;

    // 0x181730840: mov r13, r8
    r13 = v4541;

    // 0x181730854: mov r15, rdx
    r15 = v4824;

    // 0x181730857: add r13, rbx
    r13 = v5160;

    // 0x18173085a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2865;

    // 0x18173085e: imul r13, rdx
    r13 = v5174;

    // 0x18173086e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3597;

    // 0x18173087b: or r12, rcx
    r12 = v5190;

    // 0x181730887: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3670;

    // 0x1817308a5: or r12, rsi
    r12 = v5273;

    // 0x1817308a8: mov rax, r8
    rax = v4541;

    // 0x1817308b1: mov r11, r10
    r11 = v5158;

    // 0x1817308b4: mov r8, qword ptr [rbp - 0x60]
    r8 = v4056;

    // 0x1817308b8: imul rax, r8
    rax = v5289;

    // 0x1817308bf: mov r10, qword ptr [rbp - 0x20]
    r10 = v2805;

    // 0x1817308dd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3557;

    // 0x1817308f3: mov r13, r11
    r13 = v5305;

    // 0x1817308f6: imul rax, rdi
    rax = v5379;

    // 0x1817308fd: mov r12, qword ptr [rbp - 0x58]
    r12 = v2878;

    // 0x18173091b: mov r11, rsi
    r11 = v5434;

    // 0x181730922: or rax, r11
    rax = v5410;

    // 0x181730949: or rax, r11
    rax = v5492;

    // 0x181730953: mov rsi, r9
    rsi = v5506;

    // 0x18173095c: mov r14, r13
    r14 = v5389;

    // 0x181730963: add rsi, rax
    rsi = v5518;

    // 0x181730966: imul rsi, rdx
    rsi = v5532;

    // 0x181730979: mov r13, qword ptr [rbp - 0x18]
    r13 = v3597;

    // 0x181730981: mov r11, rcx
    r11 = v5572;

    // 0x181730988: or rdi, r11
    rdi = v5546;

    // 0x18173099b: mov rdx, rbx
    rdx = v5248;

    // 0x1817309b2: or rdi, r11
    rdi = v5632;

    // 0x1817309bc: mov rax, rdi
    rax = v5639;

    // 0x1817309c2: mov r11, r9
    r11 = v5506;

    // 0x1817309c8: imul r11, r8
    r11 = v5669;

    // 0x1817309cc: mov r9, r8
    r9 = v5307;

    // 0x181730a1a: mov r8, qword ptr [rbp - 0x28]
    r8 = v3557;

    // 0x181730a1e: imul r11, r8
    r11 = v5756;

    // 0x181730a22: imul rax, r8
    rax = v5719;

    // 0x181730a29: mov rdi, r12
    rdi = v5402;

    // 0x181730a4c: or r15, rcx
    r15 = v5796;

    // 0x181730a57: mov r14, rdx
    r14 = v5613;

    // 0x181730a6e: or r15, rcx
    r15 = v5873;

    // 0x181730a85: imul rbx, r9
    rbx = v5889;

    // 0x181730a8c: imul rbx, r8
    rbx = v5911;

    // 0x181730aae: mov r10, rdx
    r10 = v5897;

    // 0x181730ad1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3597;

    // 0x181730ad7: mov rsi, rdx
    rsi = v5997;

    // 0x181730ade: or rax, rsi
    rax = v5971;

    // 0x181730b03: or rax, rsi
    rax = v6054;

    // 0x181730b0d: mov r11, rdx
    r11 = v6075;

    // 0x181730b13: imul r11, r9
    r11 = v6079;

    // 0x181730b1d: imul r11, r8
    r11 = v6099;

    // 0x181730b2d: mov rax, qword ptr [rbp - 0x10]
    rax = v2911;

    // 0x181730b3a: or r12, rax
    r12 = v6113;

    // 0x181730b4a: mov rax, qword ptr [rbp - 0x48]
    rax = v2982;

    // 0x181730b62: or r12, rax
    r12 = v6183;

    // 0x181730b65: mov rax, rdx
    rax = v6075;

    // 0x181730b70: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4132;

    // 0x181730b87: add rsi, rax
    rsi = v6230;

    // 0x181730b94: mov r12, qword ptr [rbp - 0x20]
    r12 = v2805;

    // 0x181730ba2: mov r9, qword ptr [rbp - 0x50]
    r9 = v2865;

    // 0x181730ba6: imul rsi, r9
    rsi = v6238;

    // 0x181730bbd: imul rcx, r8
    rcx = v6281;

    // 0x181730bc1: mov r14, r8
    r14 = v5764;

    // 0x181730bc7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4224;

    // 0x181730bce: lea eax, [rcx + 0x10]
    rax = t8;

    // 0x181730bd1: and eax, 0x3fffffff
    rax = t9;

    // 0x181730bd6: mov rdx, rcx
    rdx = v6311;

    // 0x181730bd9: mov r8, rcx
    r8 = v6311;

    // 0x181730bdc: shr rdx, 0x1e
    rdx = t10;

    // 0x181730be5: setb cl
    rcx = t11;

    // 0x181730be8: add edx, ecx
    rdx = t12;

    // 0x181730bea: mov rdi, rdx
    rdi = v6353;

    // 0x181730bed: shl rdi, 0x1e
    rdi = t13;

    // 0x181730bf1: or rax, rdi
    rax = t14;

    // 0x181730bf4: mov rdi, r8
    rdi = v6326;

    // 0x181730bf7: shr rdi, 0x3c
    rdi = t15;

    // 0x181730c01: sete dl
    rdx = t16;

    // 0x181730c04: and cl, dl
    rcx = t17;

    // 0x181730c06: add cl, dil
    rcx = t18;

    // 0x181730c13: and rdi, rax
    rdi = t19;

    // 0x181730c16: movzx eax, cl
    rax = t20;

    // 0x181730c19: shl rax, 0x3c
    rax = t21;

    // 0x181730c1d: or rdi, rax
    rdi = t22;

    // 0x181730c24: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4162;

    // 0x181730c2b: sub rcx, rdi
    rcx = t23;

    // 0x181730c2e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4185;

    // 0x181730c35: sbb rdx, r8
    rdx = t24;

    // 0x181730c38: imul rdx, r9
    rdx = v6460;

    // 0x181730c3c: imul rcx, r9
    rcx = v6450;

    // 0x181730c40: mov rax, rcx
    rax = v6472;

    // 0x181730c43: mov r15, rcx
    r15 = v6472;

    // 0x181730c46: add rax, rdi
    rax = t25;

    // 0x181730c49: mov rcx, rdx
    rcx = v6468;

    // 0x181730c4c: mov r13, rdx
    r13 = v6468;

    // 0x181730c4f: adc rcx, r8
    rcx = t26;

    // 0x181730c52: mov rdx, rdi
    rdx = v6430;

    // 0x181730c55: neg rdx
    rdx = t27;

    // 0x181730c58: mov r10, qword ptr [rbp - 0x58]
    r10 = v2878;

    // 0x181730c5c: sbb r10, r8
    r10 = t28;

    // 0x181730c63: add rdx, qword ptr [rbp - 0x88]
    rdx = t29;

    // 0x181730c6e: adc r10, 0
    r10 = t30;

    // 0x181730c82: mov r8, rdx
    r8 = v6522;

    // 0x181730c85: sub r8, r15
    r8 = t31;

    // 0x181730c88: sbb r10, r13
    r10 = t32;

    // 0x181730c8b: imul r10, r14
    r10 = v6591;

    // 0x181730c8f: imul r8, r14
    r8 = v6583;

    // 0x181730c93: add r8, rax
    r8 = t33;

    // 0x181730c96: adc r10, rcx
    r10 = t34;

    // 0x181730ca3: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4330;

    // 0x181730caa: mov r15, r9
    r15 = v6625;

    // 0x181730cad: xor r15, rbx
    r15 = t35;

    // 0x181730cb0: imul r15, rbx
    r15 = t36;

    // 0x181730cb4: mov rdi, r15
    rdi = v6636;

    // 0x181730cb7: shr rdi, 0x3c
    rdi = t37;

    // 0x181730cc0: mov r14, r15
    r14 = v6636;

    // 0x181730cc5: shr r14, cl
    r14 = t38;

    // 0x181730cc8: mov ecx, edi
    rcx = t39;

    // 0x181730cca: shr r14, cl
    r14 = t40;

    // 0x181730ce4: mov r13, r9
    r13 = v6625;

    // 0x181730ce7: xor r13, r11
    r13 = t41;

    // 0x181730cea: imul r13, r11
    r13 = t42;

    // 0x181730cee: mov rdi, r13
    rdi = v6711;

    // 0x181730cf1: shr rdi, 0x3c
    rdi = t43;

    // 0x181730cf5: mov rdx, r13
    rdx = v6711;

    // 0x181730cfa: shr rdx, cl
    rdx = t44;

    // 0x181730cfd: mov ecx, edi
    rcx = t45;

    // 0x181730cff: shr rdx, cl
    rdx = t46;

    // 0x181730d02: xor r14, r15
    r14 = t47;

    // 0x181730d05: imul r14, rbx
    r14 = t48;

    // 0x181730d09: xor rdx, r13
    rdx = t49;

    // 0x181730d0c: imul rdx, r11
    rdx = t50;

    // 0x181730d10: xor r14, rdx
    r14 = t51;

    // 0x181730d1d: mov r13, r9
    r13 = v6625;

    // 0x181730d20: xor r13, r15
    r13 = t52;

    // 0x181730d23: imul r13, r15
    r13 = t53;

    // 0x181730d27: mov rdi, r13
    rdi = v6785;

    // 0x181730d2a: shr rdi, 0x3c
    rdi = t54;

    // 0x181730d2e: mov r11, r13
    r11 = v6785;

    // 0x181730d33: shr r11, cl
    r11 = t55;

    // 0x181730d36: mov ecx, edi
    rcx = t56;

    // 0x181730d38: shr r11, cl
    r11 = t57;

    // 0x181730d45: add rbx, r14
    rbx = t58;

    // 0x181730d48: xor r11, r13
    r11 = t59;

    // 0x181730d4b: imul r11, r15
    r11 = t60;

    // 0x181730d4f: xor r11, rdx
    r11 = t61;

    // 0x181730d5c: mov r15, r9
    r15 = v6625;

    // 0x181730d5f: xor r15, r14
    r15 = t62;

    // 0x181730d62: imul r15, r14
    r15 = t63;

    // 0x181730d66: mov rdi, r15
    rdi = v6858;

    // 0x181730d69: shr rdi, 0x3c
    rdi = t64;

    // 0x181730d6d: mov r13, r15
    r13 = v6858;

    // 0x181730d72: shr r13, cl
    r13 = t65;

    // 0x181730d75: mov ecx, edi
    rcx = t66;

    // 0x181730d77: shr r13, cl
    r13 = t67;

    // 0x181730d84: xor rcx, r11
    rcx = t68;

    // 0x181730d87: xor r13, r15
    r13 = t69;

    // 0x181730d8a: imul r13, r14
    r13 = t70;

    // 0x181730d8e: xor r13, rdx
    r13 = t71;

    // 0x181730d9b: xor rdi, r13
    rdi = t72;

    // 0x181730da1: or rdi, rcx
    rdi = t73;

    // 0x181730da4: sete r11b
    r11 = t74;

    // 0x181730db2: mov rcx, r9
    rcx = v6625;

    // 0x181730db5: xor rcx, r14
    rcx = t75;

    // 0x181730db8: imul rcx, r14
    rcx = t76;

    // 0x181730dbc: mov rdi, rcx
    rdi = v6955;

    // 0x181730dbf: shr rdi, 0x3c
    rdi = t77;

    // 0x181730dc3: mov r15, rcx
    r15 = v6955;

    // 0x181730dc6: mov r9, rcx
    r9 = v6955;

    // 0x181730dcb: shr r15, cl
    r15 = t78;

    // 0x181730dce: mov ecx, edi
    rcx = t79;

    // 0x181730dd0: shr r15, cl
    r15 = t80;

    // 0x181730dd3: xor r15, r9
    r15 = t81;

    // 0x181730dd6: imul r15, r14
    r15 = t82;

    // 0x181730dda: xor r15, rdx
    r15 = t83;

    // 0x181730def: sete al
    rax = t84;

    // 0x181730df2: and eax, r11d
    rax = t85;

    // 0x181730df5: mov r14, rax
    r14 = v7024;

    // 0x181730e06: mov r13, qword ptr [rbp - 0x58]
    r13 = v2878;

    // 0x181730e0a: mov r9, r13
    r9 = v7046;

    // 0x181730e0d: xor r9, rdx
    r9 = v7044;

    // 0x181730e14: mov rax, r9
    rax = v7057;

    // 0x181730e1b: mov rdi, r9
    rdi = v7057;

    // 0x181730e1e: mov r15b, byte ptr [rbp - 0x34]
    r15 = t86;

    // 0x181730e22: mov ecx, r15d
    rcx = t87;

    // 0x181730e3e: mov r9, r13
    r9 = v7046;

    // 0x181730e41: xor r9, rdx
    r9 = v7104;

    // 0x181730e48: mov rax, r9
    rax = v7115;

    // 0x181730e4f: mov r11, r9
    r11 = v7115;

    // 0x181730e52: mov ecx, r15d
    rcx = t88;

    // 0x181730e64: imul rbx, r14
    rbx = t89;

    // 0x181730e6c: mov r12, qword ptr [rbp - 0x50]
    r12 = v2865;

    // 0x181730e80: sub rdx, rbx
    rdx = t90;

    // 0x181730e8a: imul rdx, rax
    rdx = v7188;

    // 0x181730ea5: setne bl
    rbx = t91;

    // 0x181730eb5: mov r11, r13
    r11 = v7046;

    // 0x181730eb8: xor r11, r9
    r11 = v7246;

    // 0x181730ebf: mov rax, r11
    rax = v7257;

    // 0x181730ec6: mov r14, r11
    r14 = v7257;

    // 0x181730ec9: mov ecx, r15d
    rcx = t92;

    // 0x181730ed4: movq xmm0, r10
    zmm0 = t93;

    // 0x181730ed9: movq xmm1, r8
    zmm1 = t94;

    // 0x181730efc: punpcklqdq xmm1, xmm0
    zmm1 = t95;

    // 0x181730f12: mov r9, r13
    r9 = v7046;

    // 0x181730f15: xor r9, r8
    r9 = v7344;

    // 0x181730f1c: mov rax, r9
    rax = v7355;

    // 0x181730f23: mov r10, r9
    r10 = v7355;

    // 0x181730f26: mov ecx, r15d
    rcx = t96;

    // 0x181730f88: mov r10, r13
    r10 = v7046;

    // 0x181730f8b: xor r10, r8
    r10 = v7496;

    // 0x181730f92: mov rax, r10
    rax = v7507;

    // 0x181730f99: mov r12, r10
    r12 = v7507;

    // 0x181730f9c: mov ecx, r15d
    rcx = t97;

    // 0x181730fad: mov rcx, rax
    rcx = v7543;

    // 0x181730fc2: add rdx, qword ptr [rbp - 0x10]
    rdx = t98;

    // 0x181730fc6: mov rax, r12
    rax = v7574;

    // 0x181730fc9: sub rax, rdx
    rax = t99;

    // 0x181730fd6: add r9, rax
    r9 = t100;

    // 0x181730fe7: sub r11, rdx
    r11 = t101;

    // 0x181730fea: sub r11, r9
    r11 = v7615;

    // 0x181730ff7: mov rsi, r13
    rsi = v7046;

    // 0x181730ffa: xor rsi, rdi
    rsi = v7631;

    // 0x181731001: mov rax, rsi
    rax = v7642;

    // 0x181731008: mov r10, rsi
    r10 = v7642;

    // 0x181731027: mov r15, r13
    r15 = v7046;

    // 0x18173102a: xor r15, rbx
    r15 = v7684;

    // 0x181731031: mov rax, r15
    rax = v7695;

    // 0x181731038: mov rsi, r15
    rsi = v7695;

    // 0x181731051: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3557;

    // 0x181731061: imul r11, rax
    r11 = v7623;

    // 0x18173108a: mov rbx, r13
    rbx = v7046;

    // 0x18173108d: xor rbx, r10
    rbx = v7806;

    // 0x181731094: mov rax, rbx
    rax = v7817;

    // 0x18173109b: mov r15, rbx
    r15 = v7817;

    // 0x1817310d5: mov rax, r13
    rax = v7046;

    // 0x1817310d8: mov r8, r13
    r8 = v7046;

    // 0x1817310db: xor rax, r15
    rax = v7896;

    // 0x1817310e2: mov rdi, rax
    rdi = v7909;

    // 0x1817310e9: mov r13, rax
    r13 = v7909;

    // 0x181731123: mov r15, rax
    r15 = v7990;

    // 0x181731130: xor r8, rdi
    r8 = v7999;

    // 0x181731137: mov rax, r8
    rax = v8008;

    // 0x18173113e: mov r13, r8
    r13 = v8008;

    // 0x181731156: sub r13, rdx
    r13 = t102;

    // 0x181731159: sub r13, r9
    r13 = v8059;

    // 0x18173115c: sub r13, r11
    r13 = t103;

    // 0x181731169: add rax, r13
    rax = t104;

    // 0x18173116c: add rdx, qword ptr [rbp - 0x118]
    rdx = t105;

    // 0x181731173: add rdx, r9
    rdx = v8093;

    // 0x181731176: add rdx, r11
    rdx = t106;

    // 0x181731183: add rcx, rdx
    rcx = t107;

    // 0x181731186: mov r8, r15
    r8 = v7997;

    // 0x181731194: add rcx, rax
    rcx = v8119;

    // 0x18173119e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4304;

    // 0x1817311a5: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4343;

    // 0x1817311ac: sub rsi, rdx
    rsi = t108;

    // 0x1817311b1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7317;

    // 0x1817311c2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7454;

    // 0x1817311cb: mov rax, qword ptr [rbp - 0x198]
    rax = v3226;

    // 0x1817311d2: or rax, qword ptr [rbp - 0x1a0]
    rax = v8202;

    // 0x1817311e0: or rax, qword ptr [rbp - 0x188]
    rax = v8211;

    // 0x1817311e7: or r8, qword ptr [rbp - 0x10]
    r8 = v7754;

    // 0x1817311eb: or rax, r8
    rax = v8218;

    // 0x1817311ee: or rax, rdi
    rax = v8232;

    // 0x1817311f1: imul rax, rsi
    rax = v8167;

    // 0x1817311f5: add rax, rdx
    rax = t109;

    // 0x1817311f8: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2673;

    // 0x181731211: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x181731235: mov r9, qword ptr [rbp - 0x48]
    r9 = v7196;

    // 0x181731239: imul rsi, r9
    rsi = v8312;

    // 0x181731240: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4317;

    // 0x181731247: sub rdx, rsi
    rdx = t110;

    // 0x181731254: add rax, rdx
    rax = t111;

    // 0x181731257: mov r10, qword ptr [rbp - 0x40]
    r10 = v7543;

    // 0x18173126f: sub rdx, rax
    rdx = v8369;

    // 0x18173127f: add rax, rsi
    rax = v8326;

    // 0x18173128f: imul rdi, r8
    rdi = v8387;

    // 0x18173129d: mov rax, qword ptr [rbp - 0x58]
    rax = v2878;

    // 0x1817312a1: mov r15, qword ptr [rbp - 0x60]
    r15 = v6430;

    // 0x1817312a5: sub rax, r15
    rax = t112;

    // 0x1817312a8: mov rdx, r10
    rdx = v8354;

    // 0x1817312ab: or rdx, r9
    rdx = v8320;

    // 0x1817312ae: imul rdx, rax
    rdx = v8440;

    // 0x1817312b2: mov rax, qword ptr [rbp - 0xd8]
    rax = v4224;

    // 0x1817312b9: mov r14, rax
    r14 = v8461;

    // 0x1817312bc: sub r14, r15
    r14 = t113;

    // 0x1817312bf: sub r14, rdx
    r14 = t114;

    // 0x1817312c2: add rdx, r15
    rdx = t115;

    // 0x1817312c5: imul r14, r8
    r14 = v8473;

    // 0x1817312c9: add r14, rdx
    r14 = t116;

    // 0x1817312cc: mov r9, qword ptr [rbp - 0x148]
    r9 = v4369;

    // 0x1817312d3: sub r9, r15
    r9 = t112;

    // 0x1817312d6: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4356;

    // 0x1817312dd: sbb rdi, rax
    rdi = t117;

    // 0x1817312e0: mov r11, rax
    r11 = v8461;

    // 0x181731308: mov rax, qword ptr [rbp - 0x110]
    rax = v4206;

    // 0x18173130f: or rax, rsi
    rax = v8575;

    // 0x181731312: imul rdi, rax
    rdi = v8513;

    // 0x181731316: mul r9
    rax = v8503;
    rdx = t118;

    // 0x181731319: add rdx, rdi
    rdx = t119;

    // 0x18173131c: add r15, rax
    r15 = t120;

    // 0x18173131f: mov r10, rdx
    r10 = v8593;

    // 0x181731322: adc r10, r11
    r10 = t121;

    // 0x181731325: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3557;

    // 0x181731345: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6522;

    // 0x181731349: sub rcx, rax
    rcx = t122;

    // 0x18173134c: mov rax, qword ptr [rbp - 0x68]
    rax = v6541;

    // 0x181731350: sbb rax, rdx
    rax = t123;

    // 0x18173135a: imul rax, rdi
    rax = v8674;

    // 0x18173135e: imul rcx, rdi
    rcx = v8664;

    // 0x181731362: add rcx, r15
    rcx = t124;

    // 0x181731369: adc rax, r10
    rax = t125;

    // 0x18173136c: mov rcx, rax
    rcx = v8720;

    // 0x181731379: mov r10, qword ptr [rbp - 0x58]
    r10 = v2878;

    // 0x18173138b: mov rax, r10
    rax = v8732;

    // 0x181731392: mov r11, qword ptr [rbp - 0x128]
    r11 = v5737;

    // 0x181731399: add r11, rax
    r11 = v8746;

    // 0x18173139c: mov r15, qword ptr [rbp - 0x48]
    r15 = v7196;

    // 0x1817313a0: imul r11, r15
    r11 = v8748;

    // 0x1817313a4: add rdx, r11
    rdx = v8758;

    // 0x1817313bb: mov r13, qword ptr [rbp - 0x40]
    r13 = v7543;

    // 0x1817313c3: add rdx, r9
    rdx = v8762;

    // 0x1817313c6: sub rax, r9
    rax = v8797;

    // 0x1817313c9: imul rax, r8
    rax = v8819;

    // 0x1817313d0: mov r9, qword ptr [rbp - 0x158]
    r9 = v4438;

    // 0x1817313d7: add r9, qword ptr [rbp - 0xd8]
    r9 = t126;

    // 0x1817313de: mov r11, qword ptr [rbp - 0x168]
    r11 = v4423;

    // 0x1817313e5: adc r11, 0
    r11 = t127;

    // 0x1817313e9: mov r8, qword ptr [rbp - 0x160]
    r8 = v4510;

    // 0x1817313f4: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4491;

    // 0x1817313ff: add r9, rdx
    r9 = v8841;

    // 0x181731402: mov r14, r9
    r14 = v8871;

    // 0x181731405: mov r9, rdx
    r9 = v8867;

    // 0x181731408: adc r11, r8
    r11 = t128;

    // 0x18173140b: mov rbx, r11
    rbx = v8883;

    // 0x18173140e: mov r11, r8
    r11 = v8861;

    // 0x181731411: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x18173141f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4453;

    // 0x181731426: add rsi, r10
    rsi = v8908;

    // 0x181731429: mov r8, qword ptr [rbp - 0x180]
    r8 = v4472;

    // 0x181731430: adc r8, 0
    r8 = t129;

    // 0x181731434: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8701;

    // 0x18173143f: sub rsi, r9
    rsi = v8910;

    // 0x181731442: sbb r8, r11
    r8 = t130;

    // 0x18173144c: imul r8, rdi
    r8 = v8949;

    // 0x181731450: imul rsi, rdi
    rsi = v8941;

    // 0x181731454: add rsi, r14
    rsi = t131;

    // 0x181731457: adc r8, rbx
    r8 = t132;

    // 0x181731483: mov r12, rdx
    r12 = v8895;

    // 0x181731490: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7024;

    // 0x181731494: imul rax, rcx
    rax = t133;

    // 0x1817314a2: imul rsi, rcx
    rsi = t134;

    // 0x1817314b0: add rdx, rsi
    rdx = t135;

    // 0x1817314b3: imul rdx, r15
    rdx = v9061;

    // 0x1817314b7: sub rsi, rdx
    rsi = t136;

    // 0x1817314c4: add rdi, rsi
    rdi = t137;

    // 0x1817314cb: sub rsi, rdi
    rsi = v9073;

    // 0x1817314d8: add r8, rsi
    r8 = t138;

    // 0x1817314db: imul r8, qword ptr [rbp - 0x10]
    r8 = v9105;

    // 0x1817314e0: sub rsi, r8
    rsi = t139;

    // 0x1817314ed: add r9, rsi
    r9 = t140;

    // 0x1817314f8: add rax, qword ptr [rbp - 0x108]
    rax = t141;

    // 0x1817314ff: add rax, rdx
    rax = t142;

    // 0x181731502: add rax, rdi
    rax = v9147;

    // 0x181731505: add rax, r8
    rax = t143;

    // 0x181731508: add rax, r9
    rax = v9163;

    // 0x181731515: add rdx, rax
    rdx = t144;

    // 0x181731518: add rdx, qword ptr [rbp - 0xd0]
    rdx = t145;

    // 0x181731526: pop rbp
    rbp = v2057;

    // 0x1803bf36c: mov rsp, r12
    rsp = v9043;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8250;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8417;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8493;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t146;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8831;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t147;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9239;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9237;

    // 0x180185aad: mov rdx, rcx
    rdx = v9237;

    // 0x180185ab0: imul rdx, rax
    rdx = t148;

    // 0x180185ab4: mov r15, rdx
    r15 = v9391;

    // 0x180185ab7: shr r15, 0x20
    r15 = t149;

    // 0x180185abb: mov rcx, rdx
    rcx = v9391;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t150;

    // 0x180185ac2: shr r15, cl
    r15 = t151;

    // 0x180185ac5: xor r15, rdx
    r15 = t152;

    // 0x180185ac8: imul r15, rax
    r15 = t153;

    // 0x180185acc: xor r15, rbx
    r15 = t154;

    // 0x180185ad9: imul rax, r15
    rax = t155;

    // 0x180185ae4: neg rax
    rax = t156;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t157;

    // 0x180185b00: neg rax
    rax = t158;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t159;

    // 0x180185b1c: neg rax
    rax = t160;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t161;

    // 0x180185b38: neg rax
    rax = t162;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t163;

    // 0x180185b57: xor r8, rbx
    r8 = t164;

    // 0x180185b5a: xor r8, rax
    r8 = t165;

    // 0x180185b67: imul rax, r15
    rax = t166;

    // 0x180185b72: sub r9, rax
    r9 = t167;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t168;
    *(uint8_t*)0x7fff001fee4e = t169;
    *(uint8_t*)0x7fff001fee4d = t170;
    *(uint8_t*)0x7fff001fee4c = t171;
    *(uint8_t*)0x7fff001fee4b = t172;
    *(uint8_t*)0x7fff001fee4a = t173;
    *(uint8_t*)0x7fff001fee49 = t174;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t175;
    *(uint8_t*)0x7fff001fee7e = t176;
    *(uint8_t*)0x7fff001fee7d = t177;
    *(uint8_t*)0x7fff001fee7c = t178;
    *(uint8_t*)0x7fff001fee7b = t179;
    *(uint8_t*)0x7fff001fee7a = t180;
    *(uint8_t*)0x7fff001fee79 = t181;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t182;
    *(uint8_t*)0x7fff001fee26 = t183;
    *(uint8_t*)0x7fff001fee25 = t184;
    *(uint8_t*)0x7fff001fee24 = t185;
    *(uint8_t*)0x7fff001fee23 = t186;
    *(uint8_t*)0x7fff001fee22 = t187;
    *(uint8_t*)0x7fff001fee21 = t188;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t189;
    *(uint8_t*)0x7fff001feebe = t190;
    *(uint8_t*)0x7fff001feebd = t191;
    *(uint8_t*)0x7fff001feebc = t192;
    *(uint8_t*)0x7fff001feebb = t193;
    *(uint8_t*)0x7fff001feeba = t194;
    *(uint8_t*)0x7fff001feeb9 = t195;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t196;
    *(uint8_t*)0x7fff001feec6 = t197;
    *(uint8_t*)0x7fff001feec5 = t198;
    *(uint8_t*)0x7fff001feec4 = t199;
    *(uint8_t*)0x7fff001feec3 = t200;
    *(uint8_t*)0x7fff001feec2 = t201;
    *(uint8_t*)0x7fff001feec1 = t202;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t203;
    *(uint8_t*)0x7fff001feee6 = t204;
    *(uint8_t*)0x7fff001feee5 = t205;
    *(uint8_t*)0x7fff001feee4 = t206;
    *(uint8_t*)0x7fff001feee3 = t207;
    *(uint8_t*)0x7fff001feee2 = t208;
    *(uint8_t*)0x7fff001feee1 = t209;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t210;
    *(uint8_t*)0x7fff001feefe = t211;
    *(uint8_t*)0x7fff001feefd = t212;
    *(uint8_t*)0x7fff001feefc = t213;
    *(uint8_t*)0x7fff001feefb = t214;
    *(uint8_t*)0x7fff001feefa = t215;
    *(uint8_t*)0x7fff001feef9 = t216;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t217;
    *(uint8_t*)0x7fff001fef0e = t218;
    *(uint8_t*)0x7fff001fef0d = t219;
    *(uint8_t*)0x7fff001fef0c = t220;
    *(uint8_t*)0x7fff001fef0b = t221;
    *(uint8_t*)0x7fff001fef0a = t222;
    *(uint8_t*)0x7fff001fef09 = t223;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t224;
    *(uint8_t*)0x7fff001fef36 = t225;
    *(uint8_t*)0x7fff001fef35 = t226;
    *(uint8_t*)0x7fff001fef34 = t227;
    *(uint8_t*)0x7fff001fef33 = t228;
    *(uint8_t*)0x7fff001fef32 = t229;
    *(uint8_t*)0x7fff001fef31 = t230;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t231;
    *(uint8_t*)0x7fff001fef66 = t232;
    *(uint8_t*)0x7fff001fef65 = t233;
    *(uint8_t*)0x7fff001fef64 = t234;
    *(uint8_t*)0x7fff001fef63 = t235;
    *(uint8_t*)0x7fff001fef62 = t236;
    *(uint8_t*)0x7fff001fef61 = t237;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t238;
    *(uint8_t*)0x7fff001fef7e = t239;
    *(uint8_t*)0x7fff001fef7d = t240;
    *(uint8_t*)0x7fff001fef7c = t241;
    *(uint8_t*)0x7fff001fef7b = t242;
    *(uint8_t*)0x7fff001fef7a = t243;
    *(uint8_t*)0x7fff001fef79 = t244;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t245;
    *(uint8_t*)0x7fff001fefbe = t246;
    *(uint8_t*)0x7fff001fefbd = t247;
    *(uint8_t*)0x7fff001fefbc = t248;
    *(uint8_t*)0x7fff001fefbb = t249;
    *(uint8_t*)0x7fff001fefba = t250;
    *(uint8_t*)0x7fff001fefb9 = t251;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ec798: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18128f9cc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18128f9dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1817300f8: push rbp
    *(uint8_t*)0x7fff001fee37 = t245;
    *(uint8_t*)0x7fff001fee36 = t246;
    *(uint8_t*)0x7fff001fee35 = t247;
    *(uint8_t*)0x7fff001fee34 = t248;
    *(uint8_t*)0x7fff001fee33 = t249;
    *(uint8_t*)0x7fff001fee32 = t250;
    *(uint8_t*)0x7fff001fee31 = t251;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181730106: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x181730121: cmp r11, rax
    *(bytes<0>*)<sym> = 0x60194d13a434724f;

    // 0x181730127: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v2824;

    // 0x18173013b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x60194d13a4347250;

    // 0x18173013e: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0xd8;
    *(uint8_t*)0x7fff001fee16 = 0x5c;
    *(uint8_t*)0x7fff001fee15 = 0xb;
    *(uint8_t*)0x7fff001fee14 = 0xf5;
    *(uint8_t*)0x7fff001fee13 = 0x63;
    *(uint8_t*)0x7fff001fee12 = 0x68;
    *(uint8_t*)0x7fff001fee11 = 0x2b;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x181730146: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2865;

    // 0x18173015b: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x181730170: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2911;

    // 0x181730176: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x18173017b: cmp edi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730198: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2982;

    // 0x18173019e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730249: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5ed287f97927d10b;

    // 0x181730250: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3226;

    // 0x18173025c: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x181730299: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3179;

    // 0x1817302ae: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9a192b74a381c1e1;

    // 0x1817302b4: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3351;

    // 0x1817302c1: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1817302fa: mov dword ptr [rbp - 0xc8], r15d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x181730310: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3ae546a0defccc93;

    // 0x181730316: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3468;

    // 0x181730325: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x181730337: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3504;

    // 0x181730356: cmp r8, rax
    *(bytes<0>*)<sym> = 0x14447d7ce2465d60;

    // 0x18173035c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3557;

    // 0x18173036a: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18173037c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3597;

    // 0x181730382: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181730387: cmp r10d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817303a2: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3670;

    // 0x1817303a9: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730469: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0xa0;

    // 0x1817304de: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817304eb: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4056;

    // 0x181730519: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x58;
    *(uint8_t*)0x7fff001fed8e = 0xda;
    *(uint8_t*)0x7fff001fed8d = 0x7d;
    *(uint8_t*)0x7fff001fed8c = 0x45;
    *(uint64_t*)0x7fff001fed88 = v4112;

    // 0x18173052a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x58;
    *(uint8_t*)0x7fff001fed16 = 0xda;
    *(uint8_t*)0x7fff001fed15 = 0xfd;
    *(uint8_t*)0x7fff001fed14 = 0x44;
    *(uint8_t*)0x7fff001fed13 = 0xc9;
    *(uint8_t*)0x7fff001fed12 = 0x90;
    *(uint8_t*)0x7fff001fed11 = 0x73;
    *(uint64_t*)0x7fff001fed10 = v4132;

    // 0x18173054e: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4162;

    // 0x18173055e: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v4185;

    // 0x18173056b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4206;

    // 0x18173057c: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t252;
    *(uint8_t*)0x7fff001fed5e = t253;
    *(uint8_t*)0x7fff001fed5d = t254;
    *(uint8_t*)0x7fff001fed5c = t255;
    *(uint8_t*)0x7fff001fed5b = t256;
    *(uint8_t*)0x7fff001fed5a = t257;
    *(uint8_t*)0x7fff001fed59 = t258;
    *(uint64_t*)0x7fff001fed58 = v4224;

    // 0x181730599: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4259;

    // 0x1817305a3: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x2b;
    *(uint8_t*)0x7fff001fed1e = 0x29;
    *(uint8_t*)0x7fff001fed1d = 0x76;
    *(uint8_t*)0x7fff001fed1c = 0x6b;
    *(uint8_t*)0x7fff001fed1b = 0x93;
    *(uint8_t*)0x7fff001fed1a = 0xc1;
    *(uint8_t*)0x7fff001fed19 = 0xac;
    *(uint64_t*)0x7fff001fed18 = v4278;

    // 0x1817305ae: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v4291;

    // 0x1817305b9: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t259;
    *(uint8_t*)0x7fff001fecfe = t260;
    *(uint8_t*)0x7fff001fecfd = t261;
    *(uint8_t*)0x7fff001fecfc = t262;
    *(uint8_t*)0x7fff001fecfb = t263;
    *(uint8_t*)0x7fff001fecfa = t264;
    *(uint8_t*)0x7fff001fecf9 = t265;
    *(uint64_t*)0x7fff001fecf8 = v4304;

    // 0x1817305c7: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t266;
    *(uint8_t*)0x7fff001fecf6 = t267;
    *(uint8_t*)0x7fff001fecf5 = t268;
    *(uint8_t*)0x7fff001fecf4 = t269;
    *(uint8_t*)0x7fff001fecf3 = t270;
    *(uint8_t*)0x7fff001fecf2 = t271;
    *(uint8_t*)0x7fff001fecf1 = t272;
    *(uint64_t*)0x7fff001fecf0 = v4317;

    // 0x1817305d5: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t273;
    *(uint8_t*)0x7fff001fed76 = t274;
    *(uint8_t*)0x7fff001fed75 = t275;
    *(uint8_t*)0x7fff001fed74 = t276;
    *(uint8_t*)0x7fff001fed73 = t277;
    *(uint8_t*)0x7fff001fed72 = t278;
    *(uint8_t*)0x7fff001fed71 = t279;
    *(uint64_t*)0x7fff001fed70 = v4330;

    // 0x1817305e3: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t280;
    *(uint8_t*)0x7fff001fed06 = t281;
    *(uint8_t*)0x7fff001fed05 = t282;
    *(uint8_t*)0x7fff001fed04 = t283;
    *(uint8_t*)0x7fff001fed03 = t284;
    *(uint8_t*)0x7fff001fed02 = t285;
    *(uint8_t*)0x7fff001fed01 = t286;
    *(uint64_t*)0x7fff001fed00 = v4343;

    // 0x1817305f1: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4356;

    // 0x1817305ff: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4369;

    // 0x181730622: mov qword ptr [rax + rdx], r11
    *(uint8_t*)0x7fff001fed37 = t287;
    *(uint8_t*)0x7fff001fed36 = t288;
    *(uint8_t*)0x7fff001fed35 = t289;
    *(uint8_t*)0x7fff001fed34 = t290;
    *(uint8_t*)0x7fff001fed33 = t291;
    *(uint8_t*)0x7fff001fed32 = t292;
    *(uint8_t*)0x7fff001fed31 = t293;
    *(uint64_t*)0x7fff001fed30 = v4382;

    // 0x18173063e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t294;
    *(uint8_t*)0x7fff001fecce = t295;
    *(uint8_t*)0x7fff001feccd = t296;
    *(uint8_t*)0x7fff001feccc = t297;
    *(uint8_t*)0x7fff001feccb = t298;
    *(uint8_t*)0x7fff001fecca = t299;
    *(uint8_t*)0x7fff001fecc9 = t300;
    *(uint64_t*)0x7fff001fecc8 = v4423;

    // 0x181730649: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t301;
    *(uint8_t*)0x7fff001fecde = t302;
    *(uint8_t*)0x7fff001fecdd = t303;
    *(uint8_t*)0x7fff001fecdc = t304;
    *(uint8_t*)0x7fff001fecdb = t305;
    *(uint8_t*)0x7fff001fecda = t306;
    *(uint8_t*)0x7fff001fecd9 = t307;
    *(uint64_t*)0x7fff001fecd8 = v4438;

    // 0x181730653: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t308;
    *(uint8_t*)0x7fff001fecbe = t309;
    *(uint8_t*)0x7fff001fecbd = t310;
    *(uint8_t*)0x7fff001fecbc = t311;
    *(uint8_t*)0x7fff001fecbb = t312;
    *(uint8_t*)0x7fff001fecba = t313;
    *(uint8_t*)0x7fff001fecb9 = t314;
    *(uint64_t*)0x7fff001fecb8 = v4453;

    // 0x18173065d: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = t315;
    *(uint8_t*)0x7fff001fecb6 = t316;
    *(uint8_t*)0x7fff001fecb5 = t317;
    *(uint8_t*)0x7fff001fecb4 = t318;
    *(uint8_t*)0x7fff001fecb3 = t319;
    *(uint8_t*)0x7fff001fecb2 = t320;
    *(uint8_t*)0x7fff001fecb1 = t321;
    *(uint64_t*)0x7fff001fecb0 = v4472;

    // 0x181730667: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = t322;
    *(uint8_t*)0x7fff001fecc6 = t323;
    *(uint8_t*)0x7fff001fecc5 = t324;
    *(uint8_t*)0x7fff001fecc4 = t325;
    *(uint8_t*)0x7fff001fecc3 = t326;
    *(uint8_t*)0x7fff001fecc2 = t327;
    *(uint8_t*)0x7fff001fecc1 = t328;
    *(uint64_t*)0x7fff001fecc0 = v4491;

    // 0x181730671: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t329;
    *(uint8_t*)0x7fff001fecd6 = t330;
    *(uint8_t*)0x7fff001fecd5 = t331;
    *(uint8_t*)0x7fff001fecd4 = t332;
    *(uint8_t*)0x7fff001fecd3 = t333;
    *(uint8_t*)0x7fff001fecd2 = t334;
    *(uint8_t*)0x7fff001fecd1 = t335;
    *(uint64_t*)0x7fff001fecd0 = v4510;

    // 0x181730695: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2878;

    // 0x18173071a: cmp ebx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730734: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173077c: cmp r12d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x18;

    // 0x181730796: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173079f: mov qword ptr [rax + r11], r13
    *(uint64_t*)0x7fff001fed30 = v4656;

    // 0x1817307fc: cmp ebx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730817: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173086a: cmp r12d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x181730880: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817308fa: mov dword ptr [rax + rsi], ecx
    *(uint32_t*)0x7fff001fed30 = 0xa;

    // 0x181730911: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730928: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730973: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173098e: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817309b5: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5639;

    // 0x181730a10: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xb0;
    *(uint8_t*)0x7fff001fed0e = 0x8d;
    *(uint8_t*)0x7fff001fed0d = 0x48;
    *(uint8_t*)0x7fff001fed0c = 0x4b;
    *(uint8_t*)0x7fff001fed0b = 0x37;
    *(uint8_t*)0x7fff001fed0a = 0xb9;
    *(uint8_t*)0x7fff001fed09 = 0x35;
    *(uint64_t*)0x7fff001fed08 = v5737;

    // 0x181730a3c: cmp r15d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x20;

    // 0x181730a52: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730abb: mov qword ptr [r11 + rcx], rax
    *(uint64_t*)0x7fff001fed30 = v5774;

    // 0x181730acb: cmp eax, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730ae3: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730b29: cmp r12d, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = 0x20;

    // 0x181730b3d: cmp ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730bce: lea eax, [rcx + 0x10]
    *(bytes<0>*)<sym> = t336;

    // 0x181730bd1: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t337;

    // 0x181730be2: cmp eax, 0x10
    *(bytes<0>*)<sym> = t338;

    // 0x181730be8: add edx, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x181730bfb: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t340;

    // 0x181730c16: movzx eax, cl
    *(bytes<0>*)<sym> = t341;
    *(bytes<0>*)<sym> = t342;

    // 0x181730c20: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t343;
    *(uint8_t*)0x7fff001fedd6 = t344;
    *(uint8_t*)0x7fff001fedd5 = t345;
    *(uint8_t*)0x7fff001fedd4 = t346;
    *(uint8_t*)0x7fff001fedd3 = t347;
    *(uint8_t*)0x7fff001fedd2 = t348;
    *(uint8_t*)0x7fff001fedd1 = t349;
    *(uint64_t*)0x7fff001fedd0 = v6430;

    // 0x181730c6a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t350;
    *(uint8_t*)0x7fff001fee1e = t351;
    *(uint8_t*)0x7fff001fee1d = t352;
    *(uint8_t*)0x7fff001fee1c = t353;
    *(uint8_t*)0x7fff001fee1b = t354;
    *(uint8_t*)0x7fff001fee1a = t355;
    *(uint8_t*)0x7fff001fee19 = t356;
    *(uint64_t*)0x7fff001fee18 = v6522;

    // 0x181730c72: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t357;
    *(uint8_t*)0x7fff001fedce = t358;
    *(uint8_t*)0x7fff001fedcd = t359;
    *(uint8_t*)0x7fff001fedcc = t360;
    *(uint8_t*)0x7fff001fedcb = t361;
    *(uint8_t*)0x7fff001fedca = t362;
    *(uint8_t*)0x7fff001fedc9 = t363;
    *(uint64_t*)0x7fff001fedc8 = v6541;

    // 0x181730cc8: mov ecx, edi
    *(bytes<0>*)<sym> = t364;

    // 0x181730cd4: movdqu xmmword ptr [r11 + rcx], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x181730cfd: mov ecx, edi
    *(bytes<0>*)<sym> = t365;

    // 0x181730d36: mov ecx, edi
    *(bytes<0>*)<sym> = t366;

    // 0x181730d75: mov ecx, edi
    *(bytes<0>*)<sym> = t367;

    // 0x181730dce: mov ecx, edi
    *(bytes<0>*)<sym> = t368;

    // 0x181730de7: cmp r15, rax
    *(bytes<0>*)<sym> = t369;

    // 0x181730df2: and eax, r11d
    *(bytes<0>*)<sym> = t370;

    // 0x181730df8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t371;
    *(uint8_t*)0x7fff001fedb6 = t372;
    *(uint8_t*)0x7fff001fedb5 = t373;
    *(uint8_t*)0x7fff001fedb4 = t374;
    *(uint8_t*)0x7fff001fedb3 = t375;
    *(uint8_t*)0x7fff001fedb2 = t376;
    *(uint8_t*)0x7fff001fedb1 = t377;
    *(uint64_t*)0x7fff001fedb0 = v7024;

    // 0x181730e22: mov ecx, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x181730e52: mov ecx, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x181730e68: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
    *(uint64_t*)0x7fff001fee20 = v7160;

    // 0x181730e86: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7196;

    // 0x181730e9e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x23;
    *(uint8_t*)0x7fff001fed76 = 0x23;
    *(uint8_t*)0x7fff001fed75 = 0xc5;
    *(uint8_t*)0x7fff001fed74 = 0xed;
    *(uint8_t*)0x7fff001fed73 = 0x3f;
    *(uint8_t*)0x7fff001fed72 = 0x19;
    *(uint8_t*)0x7fff001fed71 = 0x93;
    *(uint64_t*)0x7fff001fed70 = v7222;

    // 0x181730ea8: mov byte ptr [rbp - 0x30], bl
    *(uint8_t*)0x7fff001fee00 = 0x1;

    // 0x181730ec9: mov ecx, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x181730ed4: movq xmm0, r10
    *(bytes<0>*)<sym> = t386;

    // 0x181730ed9: movq xmm1, r8
    *(bytes<0>*)<sym> = t387;

    // 0x181730ef5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x3c;
    *(uint8_t*)0x7fff001fed7e = 0x7;
    *(uint8_t*)0x7fff001fed7d = 0x94;
    *(uint8_t*)0x7fff001fed7c = 0x4d;
    *(uint8_t*)0x7fff001fed7b = 0xd4;
    *(uint8_t*)0x7fff001fed7a = 0x8e;
    *(uint8_t*)0x7fff001fed79 = 0x3c;
    *(uint64_t*)0x7fff001fed78 = v7317;

    // 0x181730efc: punpcklqdq xmm1, xmm0
    *(bytes<0>*)<sym> = t388;

    // 0x181730f26: mov ecx, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x181730f3b: movdqu xmmword ptr [rax + rsi], xmm1
    *(uint8_t*)0x7fff001ff12f = t389;
    *(uint8_t*)0x7fff001ff12e = t390;
    *(uint8_t*)0x7fff001ff12d = t391;
    *(uint8_t*)0x7fff001ff12c = t392;
    *(uint8_t*)0x7fff001ff12b = t393;
    *(uint8_t*)0x7fff001ff12a = t394;
    *(uint8_t*)0x7fff001ff129 = t395;
    *(uint8_t*)0x7fff001ff128 = t396;
    *(uint8_t*)0x7fff001ff127 = t397;
    *(uint8_t*)0x7fff001ff126 = t398;
    *(uint8_t*)0x7fff001ff125 = t399;
    *(uint8_t*)0x7fff001ff124 = t400;
    *(uint8_t*)0x7fff001ff123 = t401;
    *(uint8_t*)0x7fff001ff122 = t402;
    *(uint8_t*)0x7fff001ff121 = t403;
    *(uint128_t*)0x7fff001ff120 = v7335;

    // 0x181730f5c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc0e09b15b8ab7127;

    // 0x181730f62: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7454;

    // 0x181730f6c: mov byte ptr [rbp - 0x2c], al
    *(uint8_t*)0x7fff001fee04 = 0x1;

    // 0x181730f9c: mov ecx, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x181730fb0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7543;

    // 0x18173105d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7754;

    // 0x181731074: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2d2ae4645c56a209;

    // 0x18173107d: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1817310c5: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc2303a01c1ba2131;

    // 0x18173110b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x90daa470abb5b6b2;

    // 0x181731116: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x181731189: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7997;

    // 0x181731197: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t404;
    *(uint8_t*)0x7fff001fed66 = t405;
    *(uint8_t*)0x7fff001fed65 = t406;
    *(uint8_t*)0x7fff001fed64 = t407;
    *(uint8_t*)0x7fff001fed63 = t408;
    *(uint8_t*)0x7fff001fed62 = t409;
    *(uint8_t*)0x7fff001fed61 = t410;
    *(uint64_t*)0x7fff001fed60 = v8144;

    // 0x1817311ff: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t404;
    *(uint8_t*)0x7fff001fee46 = t405;
    *(uint8_t*)0x7fff001fee45 = t406;
    *(uint8_t*)0x7fff001fee44 = t407;
    *(uint8_t*)0x7fff001fee43 = t408;
    *(uint8_t*)0x7fff001fee42 = t409;
    *(uint8_t*)0x7fff001fee41 = t410;
    *(uint64_t*)0x7fff001fee40 = v8144;

    // 0x181731203: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t411;
    *(uint8_t*)0x7fff001feebe = t412;
    *(uint8_t*)0x7fff001feebd = t413;
    *(uint8_t*)0x7fff001feebc = t414;
    *(uint8_t*)0x7fff001feebb = t415;
    *(uint8_t*)0x7fff001feeba = t416;
    *(uint8_t*)0x7fff001feeb9 = t417;
    *(uint64_t*)0x7fff001feeb8 = v8250;

    // 0x181731296: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8417;

    // 0x181731353: mov qword ptr [r13 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t418;
    *(uint8_t*)0x7fff001feefe = t419;
    *(uint8_t*)0x7fff001feefd = t420;
    *(uint8_t*)0x7fff001feefc = t421;
    *(uint8_t*)0x7fff001feefb = t422;
    *(uint8_t*)0x7fff001feefa = t423;
    *(uint8_t*)0x7fff001feef9 = t424;
    *(uint64_t*)0x7fff001feef8 = v8493;

    // 0x181731365: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t425;
    *(uint8_t*)0x7fff001fee1e = t426;
    *(uint8_t*)0x7fff001fee1d = t427;
    *(uint8_t*)0x7fff001fee1c = t428;
    *(uint8_t*)0x7fff001fee1b = t429;
    *(uint8_t*)0x7fff001fee1a = t430;
    *(uint8_t*)0x7fff001fee19 = t431;
    *(uint64_t*)0x7fff001fee18 = v8701;

    // 0x181731418: mov qword ptr [rdx + 0x148], rcx
    *(uint8_t*)0x7fff001fef8f = t432;
    *(uint8_t*)0x7fff001fef8e = t433;
    *(uint8_t*)0x7fff001fef8d = t434;
    *(uint8_t*)0x7fff001fef8c = t435;
    *(uint8_t*)0x7fff001fef8b = t436;
    *(uint8_t*)0x7fff001fef8a = t437;
    *(uint8_t*)0x7fff001fef89 = t438;
    *(uint64_t*)0x7fff001fef88 = v8728;

    // 0x181731438: mov qword ptr [rdx + 0x140], rcx
    *(uint8_t*)0x7fff001fef87 = t439;
    *(uint8_t*)0x7fff001fef86 = t440;
    *(uint8_t*)0x7fff001fef85 = t441;
    *(uint8_t*)0x7fff001fef84 = t442;
    *(uint8_t*)0x7fff001fef83 = t443;
    *(uint8_t*)0x7fff001fef82 = t444;
    *(uint8_t*)0x7fff001fef81 = t445;
    *(uint64_t*)0x7fff001fef80 = v8928;

    // 0x181731445: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8831;

    // 0x18173145a: mov qword ptr [rdx + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = t446;
    *(uint8_t*)0x7fff001fefce = t447;
    *(uint8_t*)0x7fff001fefcd = t448;
    *(uint8_t*)0x7fff001fefcc = t449;
    *(uint8_t*)0x7fff001fefcb = t450;
    *(uint8_t*)0x7fff001fefca = t451;
    *(uint8_t*)0x7fff001fefc9 = t452;
    *(uint64_t*)0x7fff001fefc8 = v8984;

    // 0x181731461: mov qword ptr [rdx + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = t453;
    *(uint8_t*)0x7fff001fefc6 = t454;
    *(uint8_t*)0x7fff001fefc5 = t455;
    *(uint8_t*)0x7fff001fefc4 = t456;
    *(uint8_t*)0x7fff001fefc3 = t457;
    *(uint8_t*)0x7fff001fefc2 = t458;
    *(uint8_t*)0x7fff001fefc1 = t459;
    *(uint64_t*)0x7fff001fefc0 = v8976;

    // 0x18173147c: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9024;

    // 0x1803bf36f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x1803bf374;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t460;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t461;

    // 0x1803bf37c: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x1803bf381;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t462;
    *(uint8_t*)0x7fff001feff6 = t463;
    *(uint8_t*)0x7fff001feff5 = t464;
    *(uint8_t*)0x7fff001feff4 = t465;
    *(uint8_t*)0x7fff001feff3 = t466;
    *(uint8_t*)0x7fff001feff2 = t467;
    *(uint8_t*)0x7fff001feff1 = t468;
    *(uint64_t*)0x7fff001feff0 = v9245;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t469;
    *(uint8_t*)0x7fff001fefee = t470;
    *(uint8_t*)0x7fff001fefed = t471;
    *(uint8_t*)0x7fff001fefec = t472;
    *(uint8_t*)0x7fff001fefeb = t473;
    *(uint8_t*)0x7fff001fefea = t474;
    *(uint8_t*)0x7fff001fefe9 = t475;
    *(uint64_t*)0x7fff001fefe8 = v9249;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9259;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t476;
    *(uint8_t*)0x7fff001fefde = t477;
    *(uint8_t*)0x7fff001fefdd = t478;
    *(uint8_t*)0x7fff001fefdc = t479;
    *(uint8_t*)0x7fff001fefdb = t480;
    *(uint8_t*)0x7fff001fefda = t481;
    *(uint8_t*)0x7fff001fefd9 = t482;
    *(uint64_t*)0x7fff001fefd8 = v9265;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t483;
    *(uint8_t*)0x7fff001fefd6 = t484;
    *(uint8_t*)0x7fff001fefd5 = t485;
    *(uint8_t*)0x7fff001fefd4 = t486;
    *(uint8_t*)0x7fff001fefd3 = t487;
    *(uint8_t*)0x7fff001fefd2 = t488;
    *(uint8_t*)0x7fff001fefd1 = t489;
    *(uint64_t*)0x7fff001fefd0 = v9223;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t490;
    *(uint8_t*)0x7fff001fefce = t491;
    *(uint8_t*)0x7fff001fefcd = t492;
    *(uint8_t*)0x7fff001fefcc = t493;
    *(uint8_t*)0x7fff001fefcb = t494;
    *(uint8_t*)0x7fff001fefca = t495;
    *(uint8_t*)0x7fff001fefc9 = t496;
    *(uint64_t*)0x7fff001fefc8 = v9257;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;
```
