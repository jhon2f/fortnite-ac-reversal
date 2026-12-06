# Devirtualized pseudocode — chain driver_1403c19b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c19b8` |
| seed | `0x4e70a32bcb55aa96` |
| insns_emulated | `4000` |
| expected_insns | `1671` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc5bdb78519c47a38` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1591 |
| raw mem_writes | 6174 |
| stmts after lifting | 3373 |
| constant-only writes before fold | 2087 |
| constant-only writes after fold  | 2087 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 1246 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.16 |

## Final register state (meta.final_regs)

```
   rax = 0xc5bdb78519c468c0
   rcx = 0x26e25180e6bb862c
   rdx = 0x7ff4394d434a408e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc5bdb78519c47a3a
```

## CSE common sub-expressions

```
    t1 = (v2965 * v2048)
    t2 = (v3110 + v3185)
    t3 = (v6183 ^ v6179)
    t4 = (v6185 * v6179)
    t5 = (v6196 >> 0x3c)
    t6 = (v6205 >> 0x20)
    t7 = (v6207 >> (zext<64>(extract<7:0>(v6198)) & 0x3f))
    t8 = (v6214 ^ v6192)
    t9 = (v6231 * v6179)
   t10 = (v6244 ^ v6242)
   t11 = (v6248 * v6242)
   t12 = (v6259 >> 0x3c)
   t13 = (v6268 >> 0x20)
   t14 = (v6270 >> (zext<64>(extract<7:0>(v6261)) & 0x3f))
   t15 = (v6277 ^ v6255)
   t16 = (v6284 * v6242)
   t17 = (v6291 ^ v6238)
   t18 = (v6302 ^ v6295)
   t19 = (v6326 ^ v6324)
   t20 = (v6328 * v6324)
   t21 = (v6339 >> 0x3c)
   t22 = (v6348 >> 0x20)
   t23 = (v6350 >> (zext<64>(extract<7:0>(v6341)) & 0x3f))
   t24 = (v6357 ^ v6335)
   t25 = (v6364 * v6324)
   t26 = (v6371 ^ v6238)
   t27 = (v6382 ^ v6375)
   t28 = (v6384 | v6311)
   t29 = concat(0x0, ((v6438 == 1) ? 0x1 : 0x0))
   t30 = (v6444 ^ v6442)
   t31 = (v6446 * v6442)
   t32 = (v6457 >> 0x3c)
   t33 = (v6466 >> 0x20)
   t34 = (v6468 >> (zext<64>(extract<7:0>(v6459)) & 0x3f))
   t35 = (v6475 ^ v6453)
   t36 = (v6482 * v6442)
   t37 = (v6489 ^ v6238)
   t38 = (v6500 ^ v6493)
   t39 = concat(0x0, ((v6507 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v6524)
   t41 = (v6534 ^ v6532)
   t42 = (v6536 * v6532)
   t43 = (v6547 >> 0x3c)
   t44 = (v6556 >> 0x20)
   t45 = (v6558 >> (zext<64>(extract<7:0>(v6549)) & 0x3f))
   t46 = (v6565 ^ v6543)
   t47 = (v6572 * v6532)
   t48 = (v6579 ^ v6238)
   t49 = (v6648 + v6598)
   t50 = (v6650 * v6525)
   t51 = (v6837 - v6829)
   t52 = (v7046 - v6803)
   t53 = (v7054 - v6860)
   t54 = (v7070 + v7062)
   t55 = (v6829 + v2792)
   t56 = (v7100 + v6860)
   t57 = (v7116 + v7108)
   t58 = (v7200 + v7196)
   t59 = (v7202 + v7210)
   t60 = (v7255 + v7202)
   t61 = (v7418 * v6525)
   t62 = (v7821 - v7426)
   t63 = (v7829 + v7426)
   t64 = (v7853 + v7845)
   t65 = (v7855 + v7872)
   t66 = (v7895 * v7897)
   t67 = (v7982 * v7897)
   t68 = (v7897 * v7980)
   t69 = (v7988 + v8037)
   t70 = (v8055 * v8071)
   t71 = (v7966 + v8073)
   t72 = (v8063 - v8073)
   t73 = (v8093 + v8077)
   t74 = (v8270 * v8071)
   t75 = (v8278 - v8294)
   t76 = (v8286 + v8294)
   t77 = (v8314 + v8306)
   t78 = (v8316 + v8324)
   t79 = (v8351 & v8347)
   t80 = (v8353 + v4996)
   t81 = (v8368 * v8360)
   t82 = (v8402 * v8400)
   t83 = (v8386 * v8360)
   t84 = (v8412 * v8360)
   t85 = (v8423 * v8349)
   t86 = (v8425 + v8404)
   t87 = (v8404 + v8349)
   t88 = (v8593 * v8071)
   t89 = (v8601 - v8617)
   t90 = (v8609 + v8617)
   t91 = (v8629 + v8637)
   t92 = concat(extract<63:8>(v8641), 0x1)
   t93 = zext<?>(v8832)
   t94 = (v8833 * v8693)
   t95 = -(v8840)
   t96 = (v8868 + v8852)
   t97 = (v8891 | v6304)
   t98 = (v8893 | v6384)
   t99 = concat(0x0, ((v8915 == 0) ? 0x1 : 0x0))
  t100 = (v9019 | v8071)
  t101 = (v9053 - v9051)
  t102 = (v9055 + v7996)
  t103 = (v9071 + v9051)
  t104 = (v10381 & v10379)
  t105 = (v10390 | v10383)
  t106 = (v10399 * v10392)
  t107 = (v10407 * v10405)
  t108 = (v10426 * v10392)
  t109 = (v10437 + v10413)
  t110 = (v10470 * v10098)
  t111 = (v10462 + v10478)
  t112 = zext<?>(v10494)
  t113 = zext<?>(v10497)
  t114 = zext<?>(v10505)
  t115 = zext<?>(v10514)
  t116 = zext<?>(v10519)
  t117 = zext<?>(v10527)
  t118 = zext<?>(v10536)
  t119 = zext<?>(v10545)
  t120 = zext<?>(v10554)
  t121 = (v10564 >> 0x16)
  t122 = (v10573 >> 0x15)
  t123 = zext<?>(v10582)
  t124 = concat(0x0, ((v10599 == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, (((~(v10616) & ~(v10620)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v10624)
  t127 = zext<?>(v10635)
  t128 = zext<?>(v10640)
  t129 = zext<?>(v10648)
  t130 = zext<?>(v10657)
  t131 = zext<?>(v10666)
  t132 = (v10658 << 0x16)
  t133 = (v10555 | v10674)
  t134 = (v10688 >> 0x2c)
  t135 = (v10492 >> 0x2b)
  t136 = zext<?>(v10704)
  t137 = concat(0x0, ((v10721 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, ((v10741 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v10745)
  t140 = zext<?>(v10753)
  t141 = concat(0x0, (((~(v10770) & ~(v10774)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v10928)
  t143 = concat(0x0, ((v10934 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v10938)
  t145 = zext<?>(v10946)
  t146 = zext<?>(v10954)
  t147 = zext<?>(v10963)
  t148 = zext<?>(v10972)
  t149 = (v10681 & v10981)
  t150 = (v10983 + v10409)
  t151 = zext<?>(v10998)
  t152 = (v10999 << 0x2c)
  t153 = (v10990 + v11007)
  t154 = (v11022 - v10478)
  t155 = (v11038 + v10482)
  t156 = (v11315 * v6525)
  t157 = -(v11323)
  t158 = (v11335 + v11327)
  t159 = (v11327 - v11345)
  t160 = (v11357 + v11349)
  t161 = (v11371 + v11323)
  t162 = (v11379 + v11345)
  t163 = (v11403 + v11395)
  t164 = (v11405 + v10778)
  t165 = (v11589 * v11587)
  t166 = (v11595 >> 0x20)
  t167 = (v11604 >> 0x3c)
  t168 = (v11597 >> (zext<64>(extract<7:0>(v11606)) & 0x3f))
  t169 = (v11613 ^ v11591)
  t170 = (v11620 * v11587)
  t171 = (v11627 ^ v11503)
  t172 = (v11651 * v11631)
  t173 = (v11657 ^ v11503)
  t174 = (v11659 ^ v11653)
  t175 = (v11631 * v11585)
  t176 = (v11677 - v11673)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2050)
  t185 = extract<55:48>(v2050)
  t186 = extract<47:40>(v2050)
  t187 = extract<39:32>(v2050)
  t188 = extract<31:24>(v2050)
  t189 = extract<23:16>(v2050)
  t190 = extract<15:8>(v2050)
  t191 = extract<63:56>(v2054)
  t192 = extract<55:48>(v2054)
  t193 = extract<47:40>(v2054)
  t194 = extract<39:32>(v2054)
  t195 = extract<31:24>(v2054)
  t196 = extract<23:16>(v2054)
  t197 = extract<15:8>(v2054)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2056)
  t206 = extract<55:48>(v2056)
  t207 = extract<47:40>(v2056)
  t208 = extract<39:32>(v2056)
  t209 = extract<31:24>(v2056)
  t210 = extract<23:16>(v2056)
  t211 = extract<15:8>(v2056)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2055)
  t227 = extract<55:48>(v2055)
  t228 = extract<47:40>(v2055)
  t229 = extract<39:32>(v2055)
  t230 = extract<31:24>(v2055)
  t231 = extract<23:16>(v2055)
  t232 = extract<15:8>(v2055)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v2403)
  t241 = extract<55:48>(v2403)
  t242 = extract<47:40>(v2403)
  t243 = extract<39:32>(v2403)
  t244 = extract<31:24>(v2403)
  t245 = extract<23:16>(v2403)
  t246 = extract<15:8>(v2403)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v2805)
  t262 = extract<55:48>(v2805)
  t263 = extract<47:40>(v2805)
  t264 = extract<39:32>(v2805)
  t265 = extract<31:24>(v2805)
  t266 = extract<23:16>(v2805)
  t267 = extract<15:8>(v2805)
  t268 = extract<63:56>(v2818)
  t269 = extract<55:48>(v2818)
  t270 = extract<47:40>(v2818)
  t271 = extract<39:32>(v2818)
  t272 = extract<31:24>(v2818)
  t273 = extract<23:16>(v2818)
  t274 = extract<15:8>(v2818)
  t275 = extract<63:56>(v2967)
  t276 = extract<55:48>(v2967)
  t277 = extract<47:40>(v2967)
  t278 = extract<39:32>(v2967)
  t279 = extract<31:24>(v2967)
  t280 = extract<23:16>(v2967)
  t281 = extract<15:8>(v2967)
  t282 = extract<63:56>(v2995)
  t283 = extract<55:48>(v2995)
  t284 = extract<47:40>(v2995)
  t285 = extract<39:32>(v2995)
  t286 = extract<31:24>(v2995)
  t287 = extract<23:16>(v2995)
  t288 = extract<15:8>(v2995)
  t289 = extract<63:56>(v3047)
  t290 = extract<55:48>(v3047)
  t291 = extract<47:40>(v3047)
  t292 = extract<39:32>(v3047)
  t293 = extract<31:24>(v3047)
  t294 = extract<23:16>(v3047)
  t295 = extract<15:8>(v3047)
  t296 = extract<63:56>(v3086)
  t297 = extract<55:48>(v3086)
  t298 = extract<47:40>(v3086)
  t299 = extract<39:32>(v3086)
  t300 = extract<31:24>(v3086)
  t301 = extract<23:16>(v3086)
  t302 = extract<15:8>(v3086)
  t303 = extract<63:56>(v3260)
  t304 = extract<55:48>(v3260)
  t305 = extract<47:40>(v3260)
  t306 = extract<39:32>(v3260)
  t307 = extract<31:24>(v3260)
  t308 = extract<23:16>(v3260)
  t309 = extract<15:8>(v3260)
  t310 = extract<63:56>(v6304)
  t311 = extract<55:48>(v6304)
  t312 = extract<47:40>(v6304)
  t313 = extract<39:32>(v6304)
  t314 = extract<31:24>(v6304)
  t315 = extract<23:16>(v6304)
  t316 = extract<15:8>(v6304)
  t317 = extract<63:56>(v6384)
  t318 = extract<55:48>(v6384)
  t319 = extract<47:40>(v6384)
  t320 = extract<39:32>(v6384)
  t321 = extract<31:24>(v6384)
  t322 = extract<23:16>(v6384)
  t323 = extract<15:8>(v6384)
  t324 = extract<63:56>(v6502)
  t325 = extract<55:48>(v6502)
  t326 = extract<47:40>(v6502)
  t327 = extract<39:32>(v6502)
  t328 = extract<31:24>(v6502)
  t329 = extract<23:16>(v6502)
  t330 = extract<15:8>(v6502)
  t331 = (extract<31:0>(v6522) & extract<31:0>(v6440))
  t332 = extract<63:56>(v6525)
  t333 = extract<55:48>(v6525)
  t334 = extract<47:40>(v6525)
  t335 = extract<39:32>(v6525)
  t336 = extract<31:24>(v6524)
  t337 = extract<23:16>(v6524)
  t338 = extract<15:8>(v6524)
  t339 = extract<63:56>(v7130)
  t340 = extract<55:48>(v7130)
  t341 = extract<47:40>(v7130)
  t342 = extract<39:32>(v7130)
  t343 = extract<31:24>(v7130)
  t344 = extract<23:16>(v7130)
  t345 = extract<15:8>(v7130)
  t346 = extract<63:56>(v7876)
  t347 = extract<55:48>(v7876)
  t348 = extract<47:40>(v7876)
  t349 = extract<39:32>(v7876)
  t350 = extract<31:24>(v7876)
  t351 = extract<23:16>(v7876)
  t352 = extract<15:8>(v7876)
  t353 = extract<63:56>(v8097)
  t354 = extract<55:48>(v8097)
  t355 = extract<47:40>(v8097)
  t356 = extract<39:32>(v8097)
  t357 = extract<31:24>(v8097)
  t358 = extract<23:16>(v8097)
  t359 = extract<15:8>(v8097)
  t360 = extract<63:56>(v8328)
  t361 = extract<55:48>(v8328)
  t362 = extract<47:40>(v8328)
  t363 = extract<39:32>(v8328)
  t364 = extract<31:24>(v8328)
  t365 = extract<23:16>(v8328)
  t366 = extract<15:8>(v8328)
  t367 = extract<63:56>(v8641)
  t368 = extract<55:48>(v8641)
  t369 = extract<47:40>(v8641)
  t370 = extract<39:32>(v8641)
  t371 = extract<31:24>(v8641)
  t372 = extract<23:16>(v8641)
  t373 = extract<15:8>(v8641)
  t374 = (0x1 | v6524)
  t375 = extract<63:56>(v8872)
  t376 = extract<55:48>(v8872)
  t377 = extract<47:40>(v8872)
  t378 = extract<39:32>(v8872)
  t379 = extract<31:24>(v8872)
  t380 = extract<23:16>(v8872)
  t381 = extract<15:8>(v8872)
  t382 = extract<63:56>(v9075)
  t383 = extract<55:48>(v9075)
  t384 = extract<47:40>(v9075)
  t385 = extract<39:32>(v9075)
  t386 = extract<31:24>(v9075)
  t387 = extract<23:16>(v9075)
  t388 = extract<15:8>(v9075)
  t389 = extract<63:56>(v10409)
  t390 = extract<55:48>(v10409)
  t391 = extract<47:40>(v10409)
  t392 = extract<39:32>(v10409)
  t393 = extract<31:24>(v10409)
  t394 = extract<23:16>(v10409)
  t395 = extract<15:8>(v10409)
  t396 = extract<31:0>(v10492)
  t397 = (v10494 & 0xa408e)
  t398 = (v10497 + v10497)
  t399 = extract<31:0>((v10492 + v10490))
  t400 = (v10514 & 0x3fffff)
  t401 = -(v10505)
  t402 = (v10527 + extract<31:0>(v10492))
  t403 = (v10536 + 0xa408e)
  t404 = (v10545 & 0x3fffff)
  t405 = (extract<31:0>(v10575) & 0xa6a1a)
  t406 = (v10519 - 0xa408e)
  t407 = (v10554 - v10519)
  t408 = (extract<31:0>(v10566) + extract<31:0>(v10605))
  t409 = extract<31:0>((v10625 + v10633))
  t410 = (v10635 & 0x3fffff)
  t411 = (v10635 - v10582)
  t412 = (v10648 - extract<31:0>(v10622))
  t413 = (0x3fffff & v10657)
  t414 = (extract<31:0>(v10697) & 0xffe87)
  t415 = (v10640 - 0x25350d)
  t416 = (v10624 & 0x3fffff)
  t417 = (extract<31:0>(v10743) & extract<31:0>(v10605))
  t418 = (v10745 | extract<31:0>(v10727))
  t419 = (v10666 - v10640)
  t420 = extract<63:56>(v10778)
  t421 = extract<55:48>(v10778)
  t422 = extract<47:40>(v10778)
  t423 = extract<39:32>(v10778)
  t424 = extract<31:24>(v10778)
  t425 = extract<23:16>(v10778)
  t426 = extract<15:8>(v10778)
  t427 = extract<63:56>(v10791)
  t428 = extract<55:48>(v10791)
  t429 = extract<47:40>(v10791)
  t430 = extract<39:32>(v10791)
  t431 = extract<31:24>(v10791)
  t432 = extract<23:16>(v10791)
  t433 = extract<15:8>(v10791)
  t434 = extract<63:56>(v10804)
  t435 = extract<55:48>(v10804)
  t436 = extract<47:40>(v10804)
  t437 = extract<39:32>(v10804)
  t438 = extract<31:24>(v10804)
  t439 = extract<23:16>(v10804)
  t440 = extract<15:8>(v10804)
  t441 = extract<63:56>(v10817)
  t442 = extract<55:48>(v10817)
  t443 = extract<47:40>(v10817)
  t444 = extract<39:32>(v10817)
  t445 = extract<31:24>(v10817)
  t446 = extract<23:16>(v10817)
  t447 = extract<15:8>(v10817)
  t448 = extract<63:56>(v10830)
  t449 = extract<55:48>(v10830)
  t450 = extract<47:40>(v10830)
  t451 = extract<39:32>(v10830)
  t452 = extract<31:24>(v10830)
  t453 = extract<23:16>(v10830)
  t454 = extract<15:8>(v10830)
  t455 = extract<63:56>(v10843)
  t456 = extract<55:48>(v10843)
  t457 = extract<47:40>(v10843)
  t458 = extract<39:32>(v10843)
  t459 = extract<31:24>(v10843)
  t460 = extract<23:16>(v10843)
  t461 = extract<15:8>(v10843)
  t462 = extract<63:56>(v10882)
  t463 = extract<55:48>(v10882)
  t464 = extract<47:40>(v10882)
  t465 = extract<39:32>(v10882)
  t466 = extract<31:24>(v10882)
  t467 = extract<23:16>(v10882)
  t468 = extract<15:8>(v10882)
  t469 = (v10582 | extract<31:0>(v10622))
  t470 = (extract<31:0>(v10936) & extract<31:0>(v10622))
  t471 = (v10938 | extract<31:0>(v10919))
  t472 = (v10946 + v10704)
  t473 = (v10753 + extract<31:0>(v10690))
  t474 = (v10963 - v10954)
  t475 = (v10972 + 0x7ff43)
  t476 = extract<63:56>(v11042)
  t477 = extract<55:48>(v11042)
  t478 = extract<47:40>(v11042)
  t479 = extract<39:32>(v11042)
  t480 = extract<31:24>(v11042)
  t481 = extract<23:16>(v11042)
  t482 = extract<15:8>(v11042)
  t483 = extract<63:56>(v11459)
  t484 = extract<55:48>(v11459)
  t485 = extract<47:40>(v11459)
  t486 = extract<39:32>(v11459)
  t487 = extract<31:24>(v11459)
  t488 = extract<23:16>(v11459)
  t489 = extract<15:8>(v11459)
  t490 = extract<63:56>(v11467)
  t491 = extract<55:48>(v11467)
  t492 = extract<47:40>(v11467)
  t493 = extract<39:32>(v11467)
  t494 = extract<31:24>(v11467)
  t495 = extract<23:16>(v11467)
  t496 = extract<15:8>(v11467)
  t497 = extract<63:56>(v11499)
  t498 = extract<55:48>(v11499)
  t499 = extract<47:40>(v11499)
  t500 = extract<39:32>(v11499)
  t501 = extract<31:24>(v11499)
  t502 = extract<23:16>(v11499)
  t503 = extract<15:8>(v11499)
  t504 = extract<63:56>(v11497)
  t505 = extract<55:48>(v11497)
  t506 = extract<47:40>(v11497)
  t507 = extract<39:32>(v11497)
  t508 = extract<31:24>(v11497)
  t509 = extract<23:16>(v11497)
  t510 = extract<15:8>(v11497)
  t511 = extract<63:56>(v11583)
  t512 = extract<55:48>(v11583)
  t513 = extract<47:40>(v11583)
  t514 = extract<39:32>(v11583)
  t515 = extract<31:24>(v11583)
  t516 = extract<23:16>(v11583)
  t517 = extract<15:8>(v11583)
  t518 = extract<7:0>(v11679)
  t519 = (0x2 * extract<7:0>(v11679))
  t520 = (0x3 * extract<7:0>(v11679))
  t521 = (0x4 * extract<7:0>(v11679))
  t522 = (0x5 * extract<7:0>(v11679))
  t523 = (0x6 * extract<7:0>(v11679))
  t524 = (0x7 * extract<7:0>(v11679))
  t525 = (0x8 * extract<7:0>(v11679))
  t526 = (0x9 * extract<7:0>(v11679))
  t527 = (0xa * extract<7:0>(v11679))
  t528 = (0xb * extract<7:0>(v11679))
  t529 = (0xc * extract<7:0>(v11679))
  t530 = (0xd * extract<7:0>(v11679))
  t531 = (0xe * extract<7:0>(v11679))
  t532 = (0xf * extract<7:0>(v11679))
  t533 = (0x10 * extract<7:0>(v11679))
  t534 = (0x11 * extract<7:0>(v11679))
  t535 = (0x12 * extract<7:0>(v11679))
  t536 = (0x13 * extract<7:0>(v11679))
  t537 = (0x14 * extract<7:0>(v11679))
  t538 = (0x15 * extract<7:0>(v11679))
  t539 = (0x16 * extract<7:0>(v11679))
  t540 = (0x17 * extract<7:0>(v11679))
  t541 = (0x18 * extract<7:0>(v11679))
  t542 = (0x19 * extract<7:0>(v11679))
  t543 = (0x1a * extract<7:0>(v11679))
  t544 = (0x1b * extract<7:0>(v11679))
  t545 = (0x1c * extract<7:0>(v11679))
  t546 = (0x1d * extract<7:0>(v11679))
  t547 = (0x1e * extract<7:0>(v11679))
  t548 = (0x1f * extract<7:0>(v11679))
  t549 = (0x20 * extract<7:0>(v11679))
  t550 = (0x21 * extract<7:0>(v11679))
  t551 = (0x22 * extract<7:0>(v11679))
  t552 = (0x23 * extract<7:0>(v11679))
  t553 = (0x24 * extract<7:0>(v11679))
  t554 = (0x25 * extract<7:0>(v11679))
  t555 = (0x26 * extract<7:0>(v11679))
  t556 = (0x27 * extract<7:0>(v11679))
  t557 = (0x28 * extract<7:0>(v11679))
  t558 = (0x29 * extract<7:0>(v11679))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414ebbb3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141036764: mov rbp, rsp
    rbp = v2770;

    // 0x14103676e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141036779: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141036785: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141036791: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141036799: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1410367b3: mov r10, rcx
    r10 = v2852;

    // 0x1410367cd: mov rax, rsi
    rax = v2867;

    // 0x1410367e7: imul rdx, r10
    rdx = v2898;

    // 0x141036805: mov rdx, r13
    rdx = v2831;

    // 0x141036825: imul rdx, qword ptr [r12 + 8]
    rdx = t1;

    // 0x14103682f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14103683e: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14103684d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141036877: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1410368a4: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1410368ba: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1410368f1: mov r9, rcx
    r9 = v3131;

    // 0x1410368f4: mov r14, rcx
    r14 = v3131;

    // 0x1410368f7: xor r9, r8
    r9 = v3133;

    // 0x1410368fe: mov rcx, r9
    rcx = v3146;

    // 0x141036905: mov rdx, r9
    rdx = v3146;

    // 0x14103691c: mov rbx, rcx
    rbx = v3177;

    // 0x141036937: mov r9, r14
    r9 = v3137;

    // 0x14103693a: xor r9, rdi
    r9 = v3209;

    // 0x141036941: mov rcx, r9
    rcx = v3220;

    // 0x141036948: mov r8, r9
    r8 = v3220;

    // 0x141036959: add r11, rbx
    r11 = t2;

    // 0x14103698f: mov r11, r14
    r11 = v3137;

    // 0x141036996: mov rdi, r14
    rdi = v3137;

    // 0x141036999: xor rdi, rdx
    rdi = v3318;

    // 0x1410369a0: mov rcx, rdi
    rcx = v3342;

    // 0x1410369a7: mov r9, rdi
    r9 = v3342;

    // 0x1410369bb: mov r14, r8
    r14 = v3256;

    // 0x1410369ee: mov rdi, r11
    rdi = v3320;

    // 0x1410369f1: xor rdi, rdx
    rdi = v3440;

    // 0x1410369f8: mov rcx, rdi
    rcx = v3451;

    // 0x1410369ff: mov r9, rdi
    r9 = v3451;

    // 0x141036a4e: mov rcx, r12
    rcx = v3562;

    // 0x141036a5b: sub rcx, rax
    rcx = v3568;

    // 0x141036a5e: add rax, rdi
    rax = v3566;

    // 0x141036a61: imul rcx, r10
    rcx = v3576;

    // 0x141036a79: mov rdx, rcx
    rdx = v3600;

    // 0x141036a95: imul rsi, r10
    rsi = v3630;

    // 0x141036ab8: sub r12, rax
    r12 = v3562;

    // 0x141036abb: imul r12, r10
    r12 = v3706;

    // 0x141036b05: mov rdx, r13
    rdx = v2831;

    // 0x141036b0f: mov rcx, rdx
    rcx = v3802;

    // 0x141036b16: mov r14, rdx
    r14 = v3802;

    // 0x141036b31: mov rdx, r13
    rdx = v2831;

    // 0x141036b3b: mov rcx, rdx
    rcx = v3853;

    // 0x141036b42: mov r9, rdx
    r9 = v3853;

    // 0x141036b64: mov r10, rdi
    r10 = v3566;

    // 0x141036b67: mov r15, rdi
    r15 = v3566;

    // 0x141036ba3: mov rax, r13
    rax = v2831;

    // 0x141036bb1: mov rcx, rax
    rcx = v3990;

    // 0x141036bb8: mov r9, rax
    r9 = v3990;

    // 0x141036be5: mov r8, rax
    r8 = v4064;

    // 0x141036bf9: mov rsi, r13
    rsi = v2831;

    // 0x141036c03: mov rcx, rsi
    rcx = v4090;

    // 0x141036c0a: mov r9, rsi
    r9 = v4090;

    // 0x141036c4f: mov r9, r11
    r9 = v3596;

    // 0x141036c52: xor r9, rsi
    r9 = v4184;

    // 0x141036c59: mov rcx, r9
    rcx = v4195;

    // 0x141036c60: mov r13, r9
    r13 = v4195;

    // 0x141036c7b: mov rax, r11
    rax = v3596;

    // 0x141036c7e: xor rax, rsi
    rax = v4235;

    // 0x141036c85: mov rcx, rax
    rcx = v4246;

    // 0x141036c8c: mov r9, rax
    r9 = v4246;

    // 0x141036c93: shr r9, cl
    r9 = v4261;

    // 0x141036cb1: mov rdi, r11
    rdi = v3596;

    // 0x141036cb4: sub r10, r11
    r10 = v3913;

    // 0x141036ce7: mov r9, rdi
    r9 = v4312;

    // 0x141036cea: mov r10, rdi
    r10 = v4312;

    // 0x141036ced: xor r9, rsi
    r9 = v4370;

    // 0x141036cf4: mov rcx, r9
    rcx = v4383;

    // 0x141036cfb: mov rbx, r9
    rbx = v4383;

    // 0x141036d37: mov r9, rdi
    r9 = v4312;

    // 0x141036d41: xor r9, r8
    r9 = v4464;

    // 0x141036d48: mov rcx, r9
    rcx = v4486;

    // 0x141036d4f: mov rbx, r9
    rbx = v4486;

    // 0x141036d88: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3693;

    // 0x141036dae: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4314;

    // 0x141036db2: imul rsi, r12
    rsi = v4603;

    // 0x141036dba: mov rcx, rdx
    rcx = v3927;

    // 0x141036dbd: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2831;

    // 0x141036dc4: add rcx, r10
    rcx = v4624;

    // 0x141036dc7: sub rcx, rax
    rcx = v4632;

    // 0x141036dec: mov r10, qword ptr [rbp - 0x60]
    r10 = v3540;

    // 0x141036df4: sub rdx, rax
    rdx = v4656;

    // 0x141036df7: sub rdx, rcx
    rdx = v4699;

    // 0x141036dfa: add rax, rsi
    rax = v4674;

    // 0x141036dfd: add rax, rcx
    rax = v4715;

    // 0x141036e00: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4707;

    // 0x141036e24: mov rsi, rax
    rsi = v4735;

    // 0x141036e27: mov r11, rax
    r11 = v4735;

    // 0x141036e31: mov rcx, rsi
    rcx = v4768;

    // 0x141036e38: mov rax, rsi
    rax = v4768;

    // 0x141036e4f: mov rdi, r11
    rdi = v4759;

    // 0x141036e59: mov rcx, rdi
    rcx = v4815;

    // 0x141036e60: mov r9, rdi
    r9 = v4815;

    // 0x141036e91: mov r8, rcx
    r8 = v4893;

    // 0x141036ea2: mov rsi, r11
    rsi = v4759;

    // 0x141036eac: mov rcx, rsi
    rcx = v4919;

    // 0x141036eb3: mov rdi, rsi
    rdi = v4919;

    // 0x141036eed: mov rsi, r11
    rsi = v4759;

    // 0x141036ef0: mov rbx, r11
    rbx = v4759;

    // 0x141036efa: mov rcx, rsi
    rcx = v5005;

    // 0x141036f01: mov rdi, rsi
    rdi = v5005;

    // 0x141036f43: mov rsi, rdx
    rsi = v5094;

    // 0x141036f46: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4288;

    // 0x141036f4d: or rsi, r11
    rsi = v5103;

    // 0x141036f58: mov rcx, rdx
    rcx = v5094;

    // 0x141036f5b: mov r9, rdx
    r9 = v5094;

    // 0x141036f65: or rcx, r12
    rcx = v4596;

    // 0x141036f68: imul rcx, r15
    rcx = v4747;

    // 0x141036f6c: sub rcx, rsi
    rcx = v5149;

    // 0x141036f6f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3630;

    // 0x141036f73: sub rdx, rsi
    rdx = v5161;

    // 0x141036f76: add rsi, qword ptr [rbp - 0x38]
    rsi = v3674;

    // 0x141036f7e: sub rdx, rcx
    rdx = v5163;

    // 0x141036f81: mov r15, rdx
    r15 = v5183;

    // 0x141036f84: add rsi, rcx
    rsi = v5171;

    // 0x141036f98: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2833;

    // 0x141036f9f: mov r12, qword ptr [rbp - 0x20]
    r12 = v2831;

    // 0x141036fa3: mov rdx, r12
    rdx = v5223;

    // 0x141036fc0: mov r8, rcx
    r8 = v5247;

    // 0x141036fde: mov rdi, rbx
    rdi = v4996;

    // 0x141036fe8: mov rcx, rdi
    rcx = v5288;

    // 0x141036fef: mov r10, rdi
    r10 = v5288;

    // 0x141037025: mov rsi, r12
    rsi = v5223;

    // 0x14103702f: mov rcx, rsi
    rcx = v5368;

    // 0x141037036: mov rdi, rsi
    rdi = v5368;

    // 0x14103706c: mov rdx, rdi
    rdx = v5426;

    // 0x14103706f: sub rdx, rsi
    rdx = v5458;

    // 0x14103707c: mov rax, qword ptr [rbp - 0x50]
    rax = v3137;

    // 0x141037080: xor rax, rdi
    rax = v5468;

    // 0x141037087: mov rcx, rax
    rcx = v5479;

    // 0x14103708e: mov r9, rax
    r9 = v5479;

    // 0x141037091: mov r10, rax
    r10 = v5479;

    // 0x1410370b3: mov r14, r9
    r14 = v5531;

    // 0x1410370bf: or rdx, rbx
    rdx = v4996;

    // 0x1410370cc: mov r10, rdx
    r10 = v5551;

    // 0x1410370d6: mov rcx, r10
    rcx = v5569;

    // 0x1410370dd: mov rdi, r10
    rdi = v5569;

    // 0x1410370eb: add rax, rsi
    rax = v5454;

    // 0x1410370ff: mov r10, rdx
    r10 = v5551;

    // 0x141037109: mov rcx, r10
    rcx = v5632;

    // 0x141037110: mov rsi, r10
    rsi = v5632;

    // 0x14103712e: mov r10, rdx
    r10 = v5551;

    // 0x141037138: mov rcx, r10
    rcx = v5690;

    // 0x14103713f: mov r11, r10
    r11 = v5690;

    // 0x14103716d: mov r9, rsi
    r9 = v5748;

    // 0x141037170: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2854;

    // 0x141037174: imul r15, rsi
    r15 = v5191;

    // 0x14103717c: imul r8, rsi
    r8 = v5255;

    // 0x141037187: mov rsi, r14
    rsi = v5538;

    // 0x141037191: sub rsi, rax
    rsi = v5789;

    // 0x1410371a1: mov r15, qword ptr [rbp - 0x60]
    r15 = v3540;

    // 0x1410371c2: mov r10, rdx
    r10 = v5551;

    // 0x1410371cc: mov rcx, r10
    rcx = v5864;

    // 0x1410371d3: mov r11, r10
    r11 = v5864;

    // 0x141037205: mov r10, rcx
    r10 = v5935;

    // 0x14103721d: mov rcx, rdx
    rcx = v5964;

    // 0x141037224: mov r8, rdx
    r8 = v5964;

    // 0x14103723f: add rsi, rax
    rsi = v5602;

    // 0x141037242: mov rcx, r8
    rcx = v6004;

    // 0x141037245: sub rcx, rsi
    rcx = v6030;

    // 0x14103725f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4312;

    // 0x141037266: xor rdi, rdx
    rdi = v6050;

    // 0x14103726d: mov rcx, rdi
    rcx = v6061;

    // 0x141037274: mov r9, rdi
    r9 = v6061;

    // 0x141037281: mov rax, qword ptr [rbp - 0x68]
    rax = v2833;

    // 0x141037290: mov rdi, r14
    rdi = v5538;

    // 0x1410372b3: mov r9, rdi
    r9 = v6133;

    // 0x1410372b6: sub r9, rdx
    r9 = v6169;

    // 0x1410372c3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2967;

    // 0x1410372c7: mov r11, rdi
    r11 = v6181;

    // 0x1410372ca: xor r11, r10
    r11 = t3;

    // 0x1410372cd: imul r11, r10
    r11 = t4;

    // 0x1410372d1: mov rcx, r11
    rcx = v6192;

    // 0x1410372d4: shr rcx, 0x3c
    rcx = t5;

    // 0x1410372d8: mov r8, r11
    r8 = v6192;

    // 0x1410372db: shr r8, 0x20
    r8 = t6;

    // 0x1410372df: shr r8, cl
    r8 = t7;

    // 0x1410372ef: xor r8, r11
    r8 = t8;

    // 0x1410372f2: imul r8, r10
    r8 = t9;

    // 0x141037300: mov r10, rdi
    r10 = v6181;

    // 0x141037303: mov r14, rdi
    r14 = v6181;

    // 0x141037306: xor r10, r9
    r10 = t10;

    // 0x141037309: imul r10, r9
    r10 = t11;

    // 0x14103730d: mov rcx, r10
    rcx = v6255;

    // 0x141037310: shr rcx, 0x3c
    rcx = t12;

    // 0x141037314: mov r11, r10
    r11 = v6255;

    // 0x141037317: shr r11, 0x20
    r11 = t13;

    // 0x14103731b: shr r11, cl
    r11 = t14;

    // 0x14103731e: xor r11, r10
    r11 = t15;

    // 0x141037321: imul r11, r9
    r11 = t16;

    // 0x141037325: xor r11, r8
    r11 = t17;

    // 0x141037332: xor rcx, r11
    rcx = t18;

    // 0x141037335: mov rdi, rcx
    rdi = v6304;

    // 0x141037349: mov r10, r14
    r10 = v6246;

    // 0x14103734c: xor r10, r9
    r10 = t19;

    // 0x14103734f: imul r10, r9
    r10 = t20;

    // 0x141037353: mov rcx, r10
    rcx = v6335;

    // 0x141037356: shr rcx, 0x3c
    rcx = t21;

    // 0x14103735a: mov r11, r10
    r11 = v6335;

    // 0x14103735d: shr r11, 0x20
    r11 = t22;

    // 0x141037361: shr r11, cl
    r11 = t23;

    // 0x141037364: xor r11, r10
    r11 = t24;

    // 0x141037367: imul r11, r9
    r11 = t25;

    // 0x14103736b: xor r11, r8
    r11 = t26;

    // 0x141037378: xor rcx, r11
    rcx = t27;

    // 0x141037382: mov r9, qword ptr [rbp - 0x70]
    r9 = v4596;

    // 0x141037393: or rcx, rdi
    rcx = t28;

    // 0x141037396: sete bl
    rbx = t29;

    // 0x1410373a3: mov r10, r14
    r10 = v6246;

    // 0x1410373a6: xor r10, r9
    r10 = t30;

    // 0x1410373a9: imul r10, r9
    r10 = t31;

    // 0x1410373ad: mov rcx, r10
    rcx = v6453;

    // 0x1410373b0: shr rcx, 0x3c
    rcx = t32;

    // 0x1410373b4: mov r11, r10
    r11 = v6453;

    // 0x1410373b7: shr r11, 0x20
    r11 = t33;

    // 0x1410373bb: shr r11, cl
    r11 = t34;

    // 0x1410373be: xor r11, r10
    r11 = t35;

    // 0x1410373c1: imul r11, r9
    r11 = t36;

    // 0x1410373c5: xor r11, r8
    r11 = t37;

    // 0x1410373d2: xor rcx, r11
    rcx = t38;

    // 0x1410373e2: sete r12b
    r12 = t39;

    // 0x1410373e6: and r12d, ebx
    r12 = t40;

    // 0x1410373f3: mov r11, r14
    r11 = v6246;

    // 0x1410373f6: xor r11, r10
    r11 = t41;

    // 0x1410373f9: imul r11, r10
    r11 = t42;

    // 0x1410373fd: mov rcx, r11
    rcx = v6543;

    // 0x141037400: shr rcx, 0x3c
    rcx = t43;

    // 0x141037404: mov r9, r11
    r9 = v6543;

    // 0x141037407: shr r9, 0x20
    r9 = t44;

    // 0x14103740b: shr r9, cl
    r9 = t45;

    // 0x14103740e: xor r9, r11
    r9 = t46;

    // 0x141037411: imul r9, r10
    r9 = t47;

    // 0x141037415: xor r9, r8
    r9 = t48;

    // 0x141037418: add rdx, rax
    rdx = v6422;

    // 0x14103741b: sub r9, rdx
    r9 = v6583;

    // 0x141037428: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3008;

    // 0x14103742c: mov rbx, rdi
    rbx = v6608;

    // 0x14103742f: xor rbx, r11
    rbx = v6606;

    // 0x141037436: mov rcx, rbx
    rcx = v6619;

    // 0x14103743d: mov r10, rbx
    r10 = v6619;

    // 0x141037451: add r8, r9
    r8 = t49;

    // 0x141037465: mov rbx, rdi
    rbx = v6608;

    // 0x141037468: xor rbx, r11
    rbx = v6669;

    // 0x14103746f: mov rcx, rbx
    rcx = v6680;

    // 0x141037476: mov r9, rbx
    r9 = v6680;

    // 0x141037494: mov rbx, rdi
    rbx = v6608;

    // 0x141037497: xor rbx, r11
    rbx = v6727;

    // 0x14103749e: mov rcx, rbx
    rcx = v6738;

    // 0x1410374a5: mov r14, rbx
    r14 = v6738;

    // 0x1410374d3: imul r8, r12
    r8 = t50;

    // 0x1410374db: mov r13, qword ptr [rbp - 0x10]
    r13 = v2854;

    // 0x1410374e5: add rdx, r8
    rdx = v6803;

    // 0x1410374f2: sub r10, rdx
    r10 = t51;

    // 0x1410374fc: imul r10, rbx
    r10 = v6839;

    // 0x141037510: mov r14, rdi
    r14 = v6608;

    // 0x141037513: xor r14, r11
    r14 = v6873;

    // 0x14103751a: mov rcx, r14
    rcx = v6884;

    // 0x141037521: mov r15, r14
    r15 = v6884;

    // 0x14103754c: mov r15, r11
    r15 = v6955;

    // 0x141037559: mov r14, rdi
    r14 = v6608;

    // 0x14103755c: xor r14, r11
    r14 = v6959;

    // 0x141037563: mov rcx, r14
    rcx = v6970;

    // 0x14103756a: mov r13, r14
    r13 = v6970;

    // 0x141037585: mov rcx, r13
    rcx = v7010;

    // 0x141037588: sub rcx, rsi
    rcx = v7028;

    // 0x14103758b: sub rcx, qword ptr [rbp - 0x38]
    rcx = v7030;

    // 0x14103758f: sub rcx, rax
    rcx = v7038;

    // 0x141037592: sub rcx, r8
    rcx = t52;

    // 0x141037595: sub rcx, r10
    rcx = t53;

    // 0x1410375a2: add rax, rcx
    rax = t54;

    // 0x1410375af: add rdx, qword ptr [rbp - 0x118]
    rdx = t55;

    // 0x1410375b6: add rdx, r10
    rdx = t56;

    // 0x1410375c3: add rcx, rdx
    rcx = t57;

    // 0x1410375ca: add rcx, rax
    rcx = v7118;

    // 0x1410375de: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4312;

    // 0x1410375e5: mov rcx, rsi
    rcx = v7151;

    // 0x1410375ef: mov r9, rsi
    r9 = v7151;

    // 0x1410375ff: mov rax, qword ptr [rbp - 0x20]
    rax = v2831;

    // 0x141037603: mov rsi, rax
    rsi = v7175;

    // 0x14103761c: mov rax, qword ptr [rbp - 0x40]
    rax = v2967;

    // 0x141037620: add rax, r14
    rax = t58;

    // 0x14103762d: lea r8, [rax + rbx]
    r8 = t59;

    // 0x141037645: or r9, rdx
    r9 = v7166;

    // 0x141037648: sub rbx, r8
    rbx = v7210;

    // 0x14103764e: add rbx, rax
    rbx = t60;

    // 0x141037651: mov rsi, rdi
    rsi = v6608;

    // 0x141037662: mov rax, rsi
    rax = v7281;

    // 0x141037668: mov rcx, rax
    rcx = v7292;

    // 0x141037682: mov r15, rdi
    r15 = v6608;

    // 0x141037695: mov rsi, rdx
    rsi = v7332;

    // 0x1410376a9: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5935;

    // 0x1410376ad: or rdx, qword ptr [rbp - 0x70]
    rdx = v6404;

    // 0x1410376b8: sub rbx, r10
    rbx = v7271;

    // 0x1410376c2: sub r9, r10
    r9 = v7402;

    // 0x1410376c5: sub r9, rbx
    r9 = v7410;

    // 0x1410376c8: imul r9, r12
    r9 = t61;

    // 0x1410376cc: add rax, rcx
    rax = v7297;

    // 0x141037700: mov r11, rax
    r11 = v7430;

    // 0x14103770d: mov r13, rax
    r13 = v7430;

    // 0x141037740: mov r12, rax
    r12 = v7430;

    // 0x1410377a6: add r8, qword ptr [rbp - 0x10]
    r8 = v7179;

    // 0x1410377aa: sub rcx, r10
    rcx = v7789;

    // 0x1410377ad: add r8, r10
    r8 = v7797;

    // 0x1410377b0: sub rcx, rbx
    rcx = v7805;

    // 0x1410377b3: add r8, rbx
    r8 = v7813;

    // 0x1410377b6: sub rcx, r9
    rcx = t62;

    // 0x1410377b9: add r8, r9
    r8 = t63;

    // 0x1410377c6: add rdx, r8
    rdx = t64;

    // 0x1410377c9: mov r14, qword ptr [rbp - 0x38]
    r14 = v7082;

    // 0x1410377cd: or r14, qword ptr [rbp - 0x80]
    r14 = v6847;

    // 0x1410377d1: imul rcx, r14
    rcx = v7837;

    // 0x1410377d5: add rdx, rcx
    rdx = t65;

    // 0x1410377e9: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2805;

    // 0x1410377f0: imul rax, r9
    rax = t66;

    // 0x1410377f4: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3509;

    // 0x141037811: mov r10, qword ptr [rbp - 0x30]
    r10 = v5105;

    // 0x141037818: mov rbx, qword ptr [rbp - 0x138]
    rbx = v7372;

    // 0x14103781f: or rsi, rbx
    rsi = v7936;

    // 0x141037838: add rdx, rax
    rdx = v7899;

    // 0x141037857: imul rsi, r9
    rsi = t67;

    // 0x14103785b: imul r9, rax
    r9 = t68;

    // 0x141037869: mov r15, qword ptr [rbp - 0x68]
    r15 = v2833;

    // 0x141037881: mov r11, qword ptr [rbp - 0x20]
    r11 = v2831;

    // 0x14103788f: add r9, r8
    r9 = t69;

    // 0x141037892: mov r8, r9
    r8 = v8045;

    // 0x141037895: add rsi, rdi
    rsi = v7984;

    // 0x141037898: add r8, rdi
    r8 = v8053;

    // 0x14103789b: mov r12, qword ptr [rbp - 0x50]
    r12 = v6525;

    // 0x14103789f: imul rsi, r12
    rsi = t70;

    // 0x1410378a3: add rdx, rsi
    rdx = t71;

    // 0x1410378a6: sub r8, rsi
    r8 = t72;

    // 0x1410378a9: imul r8, r14
    r8 = v8085;

    // 0x1410378ad: add r8, rdx
    r8 = t73;

    // 0x1410378d6: mov rsi, r11
    rsi = v8016;

    // 0x1410378e7: mov r9, qword ptr [rbp - 0x98]
    r9 = v4312;

    // 0x1410378f2: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v3177;

    // 0x1410378f9: add rdi, r10
    rdi = v8150;

    // 0x1410378fc: sub rdi, rdx
    rdi = v8152;

    // 0x1410378ff: mov r11, qword ptr [rbp - 0x60]
    r11 = v3540;

    // 0x141037915: add r8, r10
    r8 = v8150;

    // 0x141037918: sub r8, rdx
    r8 = v8180;

    // 0x14103791b: sub r8, rdi
    r8 = v8188;

    // 0x141037922: add r10, r9
    r10 = v8150;

    // 0x141037925: sub r10, rdx
    r10 = v8208;

    // 0x141037928: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v3260;

    // 0x14103792f: sub r9, rdx
    r9 = v8224;

    // 0x141037932: add rdx, rsi
    rdx = v8140;

    // 0x141037935: sub r10, rdi
    r10 = v8216;

    // 0x141037938: sub r9, rdi
    r9 = v8226;

    // 0x14103793b: mov rsi, r9
    rsi = v8250;

    // 0x14103793e: add rdx, rdi
    rdx = v8234;

    // 0x141037941: mov rdi, r10
    rdi = v8242;

    // 0x141037944: sub rdi, r8
    rdi = v8268;

    // 0x141037947: sub rsi, r8
    rsi = v8258;

    // 0x14103794a: add rdx, r8
    rdx = v8260;

    // 0x14103794d: imul rdi, r12
    rdi = t74;

    // 0x141037951: sub rsi, rdi
    rsi = t75;

    // 0x141037954: add rdx, rdi
    rdx = t76;

    // 0x141037961: add rdi, rdx
    rdi = t77;

    // 0x141037964: imul rsi, r14
    rsi = v8298;

    // 0x141037968: add rdi, rsi
    rdi = t78;

    // 0x141037976: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2995;

    // 0x14103797d: mov r10, rbx
    r10 = v8349;

    // 0x141037980: and r10, rax
    r10 = t79;

    // 0x141037983: add r10, qword ptr [rbp - 0x28]
    r10 = t80;

    // 0x141037991: imul rdx, r10
    rdx = t81;

    // 0x141037995: mov r8, qword ptr [rbp - 0x90]
    r8 = v5094;

    // 0x1410379bc: add r8, rdx
    r8 = v8370;

    // 0x1410379c9: mov rdx, r10
    rdx = v8360;

    // 0x1410379cc: imul rdx, rsi
    rdx = t82;

    // 0x1410379d0: imul rdi, r10
    rdi = t83;

    // 0x1410379d7: imul rsi, r10
    rsi = t84;

    // 0x1410379e5: imul r10, rbx
    r10 = t85;

    // 0x1410379e9: add r10, rdx
    r10 = t86;

    // 0x1410379ec: add rdx, rbx
    rdx = t87;

    // 0x1410379ef: add r10, r9
    r10 = v8429;

    // 0x1410379f2: mov rbx, r10
    rbx = v8445;

    // 0x1410379fd: sub r9, rbx
    r9 = v8382;

    // 0x141037a00: add rdi, r9
    rdi = v8408;

    // 0x141037a03: add rsi, r9
    rsi = v8419;

    // 0x141037a06: add rdx, r9
    rdx = v8437;

    // 0x141037a0d: mov rax, r11
    rax = v8168;

    // 0x141037a10: sub r10, rbx
    r10 = v8445;

    // 0x141037a13: sub r10, r9
    r10 = v8497;

    // 0x141037a16: add rbx, r8
    rbx = v8392;

    // 0x141037a19: sub rdi, r9
    rdi = v8467;

    // 0x141037a1c: sub rsi, r9
    rsi = v8475;

    // 0x141037a1f: sub rdx, r9
    rdx = v8483;

    // 0x141037a22: add rbx, r9
    rbx = v8513;

    // 0x141037a2a: sub r10, rdi
    r10 = v8505;

    // 0x141037a2d: sub rsi, rdi
    rsi = v8529;

    // 0x141037a30: sub rdx, rdi
    rdx = v8537;

    // 0x141037a33: add rbx, rdi
    rbx = v8545;

    // 0x141037a3b: sub rsi, r10
    rsi = v8565;

    // 0x141037a3e: sub rdx, r10
    rdx = v8573;

    // 0x141037a41: add rbx, r10
    rbx = v8581;

    // 0x141037a44: imul rsi, r12
    rsi = t88;

    // 0x141037a48: sub rdx, rsi
    rdx = t89;

    // 0x141037a4b: add rbx, rsi
    rbx = t90;

    // 0x141037a4e: imul rdx, r14
    rdx = v8621;

    // 0x141037a52: add rbx, rdx
    rbx = t91;

    // 0x141037a66: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3693;

    // 0x141037a99: add rsi, r10
    rsi = v8685;

    // 0x141037a9c: mov rdi, qword ptr [rbp - 0x160]
    rdi = v5913;

    // 0x141037aaa: setne bl
    rbx = t92;

    // 0x141037aad: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v4155;

    // 0x141037ae0: mov rcx, qword ptr [rbp - 0x180]
    rcx = v5063;

    // 0x141037af7: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5193;

    // 0x141037afe: mov r8, qword ptr [rbp - 0x58]
    r8 = v5759;

    // 0x141037b13: or edi, r12d
    rdi = t93;

    // 0x141037b16: imul rdi, rsi
    rdi = t94;

    // 0x141037b1a: add r10, qword ptr [rbp - 0x78]
    r10 = v3008;

    // 0x141037b1e: add rdx, rdi
    rdx = v8840;

    // 0x141037b21: sub r10, rdi
    r10 = t95;

    // 0x141037b24: imul r10, r14
    r10 = v8860;

    // 0x141037b28: add r10, rdx
    r10 = t96;

    // 0x141037b2f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6502;

    // 0x141037b36: or rsi, qword ptr [rbp - 0x148]
    rsi = t97;

    // 0x141037b3d: mov rdx, qword ptr [rbp - 0x218]
    rdx = v3021;

    // 0x141037b47: or rsi, qword ptr [rbp - 0x150]
    rsi = t98;

    // 0x141037b53: setne sil
    rsi = t99;

    // 0x141037b57: mov rax, qword ptr [rbp - 0x10]
    rax = v7938;

    // 0x141037b5d: or rsi, r14
    rsi = v7865;

    // 0x141037b60: imul rsi, rdx
    rsi = v8902;

    // 0x141037b78: mov rdi, qword ptr [rbp - 0x220]
    rdi = v3034;

    // 0x141037b83: mov rdx, rax
    rdx = v8921;

    // 0x141037b98: add rsi, rcx
    rsi = v8964;

    // 0x141037bb7: add rax, rcx
    rax = v8990;

    // 0x141037bc1: mov rcx, r14
    rcx = v7865;

    // 0x141037bc4: or rcx, r12
    rcx = t100;

    // 0x141037bcb: add rax, rsi
    rax = v8980;

    // 0x141037bd2: mov rcx, qword ptr [rbp - 0x228]
    rcx = v3047;

    // 0x141037bd9: mov rax, qword ptr [rbp - 0x40]
    rax = v8018;

    // 0x141037bdd: sub rax, rcx
    rax = t101;

    // 0x141037be0: add rax, qword ptr [rbp - 0xa0]
    rax = t102;

    // 0x141037be7: imul rax, r14
    rax = v9063;

    // 0x141037beb: add rax, rcx
    rax = t103;

    // 0x141037bfe: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4893;

    // 0x141037c08: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3720;

    // 0x141037c0f: mov r10, r8
    r10 = v9125;

    // 0x141037c32: mov r9, qword ptr [rbp - 0x28]
    r9 = v4996;

    // 0x141037c36: mov rsi, r9
    rsi = v9151;

    // 0x141037c40: mov rcx, rsi
    rcx = v9162;

    // 0x141037c47: mov rdx, rsi
    rdx = v9162;

    // 0x141037c65: mov rcx, r9
    rcx = v9207;

    // 0x141037c6c: mov rdi, r9
    rdi = v9207;

    // 0x141037c9b: mov rax, rcx
    rax = v9260;

    // 0x141037cf6: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v4674;

    // 0x141037cfd: mov rsi, r8
    rsi = v9351;

    // 0x141037d07: mov rcx, rsi
    rcx = v9362;

    // 0x141037d0e: mov rdx, rsi
    rdx = v9362;

    // 0x141037d25: mov rax, r8
    rax = v9351;

    // 0x141037d2f: mov rcx, rax
    rcx = v9404;

    // 0x141037d32: mov r9, rax
    r9 = v9404;

    // 0x141037d40: mov r8, qword ptr [rbp - 0x200]
    r8 = v4064;

    // 0x141037d68: mov rcx, rax
    rcx = v9473;

    // 0x141037d90: mov rsi, r14
    rsi = v9332;

    // 0x141037d93: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9107;

    // 0x141037d9f: sub r10, rcx
    r10 = v9129;

    // 0x141037da2: mov rdi, rcx
    rdi = v9523;

    // 0x141037da9: mov r15, r13
    r15 = v9141;

    // 0x141037dac: sbb r15, rsi
    r15 = v9548;

    // 0x141037daf: mov r13, rsi
    r13 = v9519;

    // 0x141037dda: mov rdx, r15
    rdx = v9607;

    // 0x141037dfd: mov r15, rdi
    r15 = v9535;

    // 0x141037e00: add r15, r10
    r15 = v9624;

    // 0x141037e06: mov rdi, r15
    rdi = v9650;

    // 0x141037e11: sbb rsi, r13
    rsi = v9676;

    // 0x141037e14: mov rbx, rsi
    rbx = v9678;

    // 0x141037e1f: sub r11, r15
    r11 = v9322;

    // 0x141037e22: sbb r14, r13
    r14 = v9332;

    // 0x141037e25: sub r11, r9
    r11 = v9696;

    // 0x141037e28: sbb r14, rbx
    r14 = v9704;

    // 0x141037e33: mov rax, qword ptr [rbp - 0xb8]
    rax = v4447;

    // 0x141037e4b: mov r8, qword ptr [rbp - 0x98]
    r8 = v4312;

    // 0x141037e52: mov rax, r8
    rax = v9771;

    // 0x141037e5f: xor rax, rcx
    rax = v9775;

    // 0x141037e66: mov rcx, rax
    rcx = v9784;

    // 0x141037e6d: mov rdx, rax
    rdx = v9784;

    // 0x141037e92: xor r8, rcx
    r8 = v9826;

    // 0x141037e99: mov rcx, r8
    rcx = v9835;

    // 0x141037ea0: mov rax, r8
    rax = v9835;

    // 0x141037eec: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5935;

    // 0x141037f12: sub rax, r9
    rax = v9950;

    // 0x141037f15: sbb rdx, rbx
    rdx = v9958;

    // 0x141037f18: sub rax, r11
    rax = v9966;

    // 0x141037f1b: sbb rdx, r14
    rdx = v9974;

    // 0x141037f38: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9753;

    // 0x141037f47: mov rcx, r9
    rcx = v9692;

    // 0x141037f4a: add rcx, r11
    rcx = v9928;

    // 0x141037f4d: mov r12, rbx
    r12 = v9688;

    // 0x141037f53: add rcx, r15
    rcx = v9650;

    // 0x141037f59: add rcx, rax
    rcx = v10024;

    // 0x141037f68: sbb r15, r12
    r15 = v10088;

    // 0x141037f6b: mov r13, qword ptr [rbp - 0x50]
    r13 = v6525;

    // 0x141037f73: mov r12, r15
    r12 = v10100;

    // 0x141037f7a: add rdi, qword ptr [rbp - 0x230]
    rdi = v9932;

    // 0x141037f81: adc rsi, qword ptr [rbp - 0x238]
    rsi = v9942;

    // 0x141037f88: sub rdi, r9
    rdi = v10110;

    // 0x141037f8b: sbb rsi, rbx
    rsi = v10118;

    // 0x141037f8e: sub rdi, r11
    rdi = v10126;

    // 0x141037f91: sbb rsi, r14
    rsi = v10134;

    // 0x141037f94: sub rdi, rax
    rdi = v10142;

    // 0x141037f97: sbb rsi, rdx
    rsi = v10150;

    // 0x141037f9a: sub rdi, rcx
    rdi = v10158;

    // 0x141037f9d: sbb rsi, r15
    rsi = v10166;

    // 0x141037fba: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v7865;

    // 0x141037fc1: imul rsi, rdi
    rsi = v10202;

    // 0x141037fc5: imul r15, rdi
    r15 = v10192;

    // 0x141037fc9: add r10, qword ptr [rbp - 0x108]
    r10 = v3751;

    // 0x141037fd0: mov r8, qword ptr [rbp - 0x20]
    r8 = v9607;

    // 0x141037fdb: add r10, qword ptr [rbp - 0x18]
    r10 = v10220;

    // 0x141037fe3: add r10, r9
    r10 = v10238;

    // 0x141037fe9: add r10, r11
    r10 = v10254;

    // 0x141037fef: add r10, rax
    r10 = v10270;

    // 0x141037ffc: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v5327;

    // 0x141038003: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v5774;

    // 0x14103800e: add r10, rcx
    r10 = v10286;

    // 0x14103801e: mov rax, qword ptr [rbp - 0x68]
    rax = v2833;

    // 0x141038026: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3086;

    // 0x141038034: and rcx, rdi
    rcx = t104;

    // 0x14103803a: or rsi, rcx
    rsi = t105;

    // 0x141038047: imul rdx, rsi
    rdx = t106;

    // 0x141038055: mov rax, rsi
    rax = v10392;

    // 0x141038058: imul rax, rcx
    rax = t107;

    // 0x14103805c: mov r8, rax
    r8 = v10409;

    // 0x141038066: imul rcx, rsi
    rcx = t108;

    // 0x14103806a: mov rax, rdi
    rax = v10379;

    // 0x14103806d: add rax, r8
    rax = t109;

    // 0x14103807c: add rdx, rax
    rdx = v10401;

    // 0x14103807f: sub rcx, rax
    rcx = v10433;

    // 0x141038082: imul rcx, r13
    rcx = t110;

    // 0x141038086: add rdx, rcx
    rdx = t111;

    // 0x14103808f: mov rax, qword ptr [rbp - 0x240]
    rax = v2818;

    // 0x141038096: mov esi, eax
    rsi = t112;

    // 0x141038098: and esi, r8d
    rsi = t113;

    // 0x14103809b: add esi, esi
    rsi = t114;

    // 0x14103809d: lea r14d, [rax + r8]
    r14 = t115;

    // 0x1410380a6: and r14d, edi
    r14 = t116;

    // 0x1410380a9: neg esi
    rsi = t117;

    // 0x1410380ab: add esi, eax
    rsi = t118;

    // 0x1410380ad: add esi, 0xa408e
    rsi = t119;

    // 0x1410380b3: and esi, edi
    rsi = t120;

    // 0x1410380bb: mov r11, rax
    r11 = v10492;

    // 0x1410380be: shr r11, 0x16
    r11 = t121;

    // 0x1410380c2: mov rdi, rax
    rdi = v10492;

    // 0x1410380c5: shr rdi, 0x15
    rdi = t122;

    // 0x1410380c9: and edi, 0xa6a1a
    rdi = t123;

    // 0x1410380d5: setb r15b
    r15 = t124;

    // 0x1410380de: seta bl
    rbx = t125;

    // 0x1410380e1: add r11d, r15d
    r11 = t126;

    // 0x1410380ea: lea r14d, [r11 + r8]
    r14 = t127;

    // 0x1410380ee: mov r12d, r14d
    r12 = t127;

    // 0x1410380f1: and r12d, r9d
    r12 = t128;

    // 0x1410380f4: sub r14d, edi
    r14 = t129;

    // 0x1410380f7: sub r14d, ebx
    r14 = t130;

    // 0x1410380fa: and r9d, r14d
    r9 = t131;

    // 0x1410380fd: shl r14, 0x16
    r14 = t132;

    // 0x141038101: or rsi, r14
    rsi = t133;

    // 0x141038104: mov r14, rax
    r14 = v10492;

    // 0x141038107: shr r14, 0x2c
    r14 = t134;

    // 0x14103810b: shr rax, 0x2b
    rax = t135;

    // 0x14103810f: and eax, 0xffe87
    rax = t136;

    // 0x14103811a: setb r13b
    r13 = t137;

    // 0x141038128: sete r8b
    r8 = t138;

    // 0x14103812c: and r8d, r15d
    r8 = t139;

    // 0x14103812f: or r8d, r13d
    r8 = t140;

    // 0x141038138: mov r12, qword ptr [rbp - 0x248]
    r12 = v2673;

    // 0x14103813f: mov r15, qword ptr [rbp - 0x170]
    r15 = v7130;

    // 0x14103814a: mov r9, qword ptr [rbp - 0x158]
    r9 = v7876;

    // 0x141038156: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8097;

    // 0x141038162: mov r9, qword ptr [rbp - 0x30]
    r9 = v8328;

    // 0x14103816e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8641;

    // 0x14103817d: mov r9, qword ptr [rbp - 0x58]
    r9 = v8872;

    // 0x141038189: mov r9, qword ptr [rbp - 0x88]
    r9 = v8941;

    // 0x141038198: mov r9, qword ptr [rbp - 0x78]
    r9 = v9032;

    // 0x1410381a4: mov r9, qword ptr [rbp - 0x40]
    r9 = v9075;

    // 0x1410381b8: mov r9, qword ptr [rbp - 0x20]
    r9 = v10343;

    // 0x1410381c4: seta r11b
    r11 = t141;

    // 0x1410381cb: or edi, ebx
    rdi = t142;

    // 0x1410381cd: sete r9b
    r9 = t143;

    // 0x1410381d1: and r9d, ebx
    r9 = t144;

    // 0x1410381d4: or r9d, r11d
    r9 = t145;

    // 0x1410381d7: add r9d, eax
    r9 = t146;

    // 0x1410381da: add r8d, r14d
    r8 = t147;

    // 0x1410381dd: sub r8d, r9d
    r8 = t148;

    // 0x1410381ea: and rsi, rax
    rsi = t149;

    // 0x1410381ed: add rsi, qword ptr [rbp - 0x18]
    rsi = t150;

    // 0x1410381f1: add r8d, 0x7ff43
    r8 = t151;

    // 0x1410381f8: shl r8, 0x2c
    r8 = t152;

    // 0x1410381fc: add rsi, r8
    rsi = t153;

    // 0x1410381ff: sub rsi, qword ptr [rbp - 0xc8]
    rsi = v11014;

    // 0x141038206: sub rsi, rcx
    rsi = t154;

    // 0x141038209: imul rsi, qword ptr [rbp - 0xf0]
    rsi = v11030;

    // 0x141038211: add rsi, rdx
    rsi = t155;

    // 0x141038235: mov rdx, qword ptr [rbp - 0x210]
    rdx = v5426;

    // 0x14103823c: sub rdx, rax
    rdx = v11075;

    // 0x141038254: add rcx, rax
    rcx = v11071;

    // 0x141038257: mov rax, qword ptr [rbp - 0x1e0]
    rax = v5538;

    // 0x14103825e: sub rax, rcx
    rax = v11107;

    // 0x141038273: add rax, rcx
    rax = v11099;

    // 0x141038276: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v6004;

    // 0x14103827d: sub rdx, rax
    rdx = v11139;

    // 0x141038280: mov rcx, rax
    rcx = v11131;

    // 0x141038295: add rax, rcx
    rax = v11149;

    // 0x141038298: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v6133;

    // 0x14103829f: sub rdx, rax
    rdx = v11173;

    // 0x1410382b4: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2792;

    // 0x1410382bb: lea rdx, [rcx + rdi]
    rdx = v11197;

    // 0x1410382bf: add rdx, rax
    rdx = v11199;

    // 0x1410382cf: add rax, rdi
    rax = v11197;

    // 0x1410382d2: add rax, rcx
    rax = v11219;

    // 0x1410382e2: mov r8, qword ptr [rbp - 0x38]
    r8 = v7082;

    // 0x1410382ea: add rcx, rsi
    rcx = v11237;

    // 0x14103831b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7938;

    // 0x14103833b: add rdx, rcx
    rdx = v11313;

    // 0x14103833e: imul rdx, qword ptr [rbp - 0x50]
    rdx = t156;

    // 0x141038343: sub rcx, rdx
    rcx = t157;

    // 0x141038350: add rsi, rcx
    rsi = t158;

    // 0x141038353: imul rsi, qword ptr [rbp - 0x80]
    rsi = v11337;

    // 0x141038358: sub rcx, rsi
    rcx = t159;

    // 0x141038365: add rdi, rcx
    rdi = t160;

    // 0x14103836c: add rax, qword ptr [rbp - 0x110]
    rax = v2982;

    // 0x141038373: add rax, rdx
    rax = t161;

    // 0x141038376: add rax, rsi
    rax = t162;

    // 0x141038379: add rax, rdi
    rax = v11387;

    // 0x141038386: add rcx, rax
    rcx = t163;

    // 0x141038389: add rcx, r15
    rcx = t164;

    // 0x141038393: pop rbp
    rbp = v2057;

    // 0x14041d4c0: mov rsp, r12
    rsp = v10776;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10791;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10804;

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
    rsi = v10817;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10830;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10843;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10856;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10869;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10882;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11042;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fa95: mov rsi, r8
    rsi = v11453;

    // 0x14008fa98: mov rax, rcx
    rax = v11447;

    // 0x14008fa9b: movabs r8, 0x34bbb8017659093c
    r8 = 0x34bbb8017659093c;

    // 0x14008faa5: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008faaf: mov r10, rdx
    r10 = v11503;

    // 0x14008fab2: imul r10, r9
    r10 = t165;

    // 0x14008fab6: mov rbx, r10
    rbx = v11591;

    // 0x14008fab9: shr rbx, 0x20
    rbx = t166;

    // 0x14008fabd: mov rcx, r10
    rcx = v11591;

    // 0x14008fac0: shr rcx, 0x3c
    rcx = t167;

    // 0x14008fac4: shr rbx, cl
    rbx = t168;

    // 0x14008fac7: xor rbx, r10
    rbx = t169;

    // 0x14008faca: imul rbx, r9
    rbx = t170;

    // 0x14008face: xor rbx, rdx
    rbx = t171;

    // 0x14008fad4: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008fae7: imul rax, rbx
    rax = t172;

    // 0x14008faf5: xor rdi, rdx
    rdi = t173;

    // 0x14008faf8: xor rdi, rax
    rdi = t174;

    // 0x14008fafb: imul rbx, r8
    rbx = t175;

    // 0x14008fb06: sub rax, rbx
    rax = t176;

    // 0x14008fb09: mov rcx, rdi
    rcx = v11666;

    // 0x14008fb0c: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t177;
    *(uint8_t*)0x7fff001fee4e = t178;
    *(uint8_t*)0x7fff001fee4d = t179;
    *(uint8_t*)0x7fff001fee4c = t180;
    *(uint8_t*)0x7fff001fee4b = t181;
    *(uint8_t*)0x7fff001fee4a = t182;
    *(uint8_t*)0x7fff001fee49 = t183;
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
    *(uint8_t*)0x7fff001fee77 = t184;
    *(uint8_t*)0x7fff001fee76 = t185;
    *(uint8_t*)0x7fff001fee75 = t186;
    *(uint8_t*)0x7fff001fee74 = t187;
    *(uint8_t*)0x7fff001fee73 = t188;
    *(uint8_t*)0x7fff001fee72 = t189;
    *(uint8_t*)0x7fff001fee71 = t190;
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
    *(uint8_t*)0x7fff001fee97 = t191;
    *(uint8_t*)0x7fff001fee96 = t192;
    *(uint8_t*)0x7fff001fee95 = t193;
    *(uint8_t*)0x7fff001fee94 = t194;
    *(uint8_t*)0x7fff001fee93 = t195;
    *(uint8_t*)0x7fff001fee92 = t196;
    *(uint8_t*)0x7fff001fee91 = t197;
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
    *(uint8_t*)0x7fff001feecf = t198;
    *(uint8_t*)0x7fff001feece = t199;
    *(uint8_t*)0x7fff001feecd = t200;
    *(uint8_t*)0x7fff001feecc = t201;
    *(uint8_t*)0x7fff001feecb = t202;
    *(uint8_t*)0x7fff001feeca = t203;
    *(uint8_t*)0x7fff001feec9 = t204;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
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
    *(uint8_t*)0x7fff001fef2f = t212;
    *(uint8_t*)0x7fff001fef2e = t213;
    *(uint8_t*)0x7fff001fef2d = t214;
    *(uint8_t*)0x7fff001fef2c = t215;
    *(uint8_t*)0x7fff001fef2b = t216;
    *(uint8_t*)0x7fff001fef2a = t217;
    *(uint8_t*)0x7fff001fef29 = t218;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t219;
    *(uint8_t*)0x7fff001fef3e = t220;
    *(uint8_t*)0x7fff001fef3d = t221;
    *(uint8_t*)0x7fff001fef3c = t222;
    *(uint8_t*)0x7fff001fef3b = t223;
    *(uint8_t*)0x7fff001fef3a = t224;
    *(uint8_t*)0x7fff001fef39 = t225;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t226;
    *(uint8_t*)0x7fff001fef46 = t227;
    *(uint8_t*)0x7fff001fef45 = t228;
    *(uint8_t*)0x7fff001fef44 = t229;
    *(uint8_t*)0x7fff001fef43 = t230;
    *(uint8_t*)0x7fff001fef42 = t231;
    *(uint8_t*)0x7fff001fef41 = t232;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t240;
    *(uint8_t*)0x7fff001fef96 = t241;
    *(uint8_t*)0x7fff001fef95 = t242;
    *(uint8_t*)0x7fff001fef94 = t243;
    *(uint8_t*)0x7fff001fef93 = t244;
    *(uint8_t*)0x7fff001fef92 = t245;
    *(uint8_t*)0x7fff001fef91 = t246;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t247;
    *(uint8_t*)0x7fff001fef9e = t248;
    *(uint8_t*)0x7fff001fef9d = t249;
    *(uint8_t*)0x7fff001fef9c = t250;
    *(uint8_t*)0x7fff001fef9b = t251;
    *(uint8_t*)0x7fff001fef9a = t252;
    *(uint8_t*)0x7fff001fef99 = t253;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t254;
    *(uint8_t*)0x7fff001fefb6 = t255;
    *(uint8_t*)0x7fff001fefb5 = t256;
    *(uint8_t*)0x7fff001fefb4 = t257;
    *(uint8_t*)0x7fff001fefb3 = t258;
    *(uint8_t*)0x7fff001fefb2 = t259;
    *(uint8_t*)0x7fff001fefb1 = t260;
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

    // 0x1403c19cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414ebbc4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414ebbd5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141036763: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141036772: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x82;
    *(uint8_t*)0x7fff001fed1e = 0x1d;
    *(uint8_t*)0x7fff001fed1d = 0xbd;
    *(uint8_t*)0x7fff001fed1c = 0x3c;
    *(uint8_t*)0x7fff001fed1b = 0x64;
    *(uint8_t*)0x7fff001fed1a = 0x76;
    *(uint8_t*)0x7fff001fed19 = 0x55;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x14103677e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t261;
    *(uint8_t*)0x7fff001fed86 = t262;
    *(uint8_t*)0x7fff001fed85 = t263;
    *(uint8_t*)0x7fff001fed84 = t264;
    *(uint8_t*)0x7fff001fed83 = t265;
    *(uint8_t*)0x7fff001fed82 = t266;
    *(uint8_t*)0x7fff001fed81 = t267;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x14103678a: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = t268;
    *(uint8_t*)0x7fff001febf6 = t269;
    *(uint8_t*)0x7fff001febf5 = t270;
    *(uint8_t*)0x7fff001febf4 = t271;
    *(uint8_t*)0x7fff001febf3 = t272;
    *(uint8_t*)0x7fff001febf2 = t273;
    *(uint8_t*)0x7fff001febf1 = t274;
    *(uint64_t*)0x7fff001febf0 = v2818;

    // 0x1410367ad: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4d864baa44db60b4;

    // 0x1410367d0: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2867;

    // 0x14103682b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t275;
    *(uint8_t*)0x7fff001fedf6 = t276;
    *(uint8_t*)0x7fff001fedf5 = t277;
    *(uint8_t*)0x7fff001fedf4 = t278;
    *(uint8_t*)0x7fff001fedf3 = t279;
    *(uint8_t*)0x7fff001fedf2 = t280;
    *(uint8_t*)0x7fff001fedf1 = t281;
    *(uint64_t*)0x7fff001fedf0 = v2967;

    // 0x141036837: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v2982;

    // 0x141036846: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t282;
    *(uint8_t*)0x7fff001fed8e = t283;
    *(uint8_t*)0x7fff001fed8d = t284;
    *(uint8_t*)0x7fff001fed8c = t285;
    *(uint8_t*)0x7fff001fed8b = t286;
    *(uint8_t*)0x7fff001fed8a = t287;
    *(uint8_t*)0x7fff001fed89 = t288;
    *(uint64_t*)0x7fff001fed88 = v2995;

    // 0x141036855: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3008;

    // 0x141036861: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3021;

    // 0x141036870: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3034;

    // 0x14103687f: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = t289;
    *(uint8_t*)0x7fff001fec0e = t290;
    *(uint8_t*)0x7fff001fec0d = t291;
    *(uint8_t*)0x7fff001fec0c = t292;
    *(uint8_t*)0x7fff001fec0b = t293;
    *(uint8_t*)0x7fff001fec0a = t294;
    *(uint8_t*)0x7fff001fec09 = t295;
    *(uint64_t*)0x7fff001fec08 = v3047;

    // 0x14103688e: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3060;

    // 0x14103689d: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3073;

    // 0x1410368ac: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t296;
    *(uint8_t*)0x7fff001fed6e = t297;
    *(uint8_t*)0x7fff001fed6d = t298;
    *(uint8_t*)0x7fff001fed6c = t299;
    *(uint8_t*)0x7fff001fed6b = t300;
    *(uint8_t*)0x7fff001fed6a = t301;
    *(uint8_t*)0x7fff001fed69 = t302;
    *(uint64_t*)0x7fff001fed68 = v3086;

    // 0x1410368b3: mov qword ptr [rbp - 0x248], r12
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x7f;
    *(uint8_t*)0x7fff001febec = 0xff;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x1f;
    *(uint8_t*)0x7fff001febe9 = 0xee;
    *(uint64_t*)0x7fff001febe8 = v2673;

    // 0x1410368d0: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14103691f: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x89;
    *(uint8_t*)0x7fff001fec86 = 0x4d;
    *(uint8_t*)0x7fff001fec85 = 0xa3;
    *(uint8_t*)0x7fff001fec84 = 0xfe;
    *(uint8_t*)0x7fff001fec83 = 0x46;
    *(uint8_t*)0x7fff001fec82 = 0x35;
    *(uint8_t*)0x7fff001fec81 = 0xac;
    *(uint64_t*)0x7fff001fec80 = v3177;

    // 0x14103695c: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = t303;
    *(uint8_t*)0x7fff001fec6e = t304;
    *(uint8_t*)0x7fff001fec6d = t305;
    *(uint8_t*)0x7fff001fec6c = t306;
    *(uint8_t*)0x7fff001fec6b = t307;
    *(uint8_t*)0x7fff001fec6a = t308;
    *(uint8_t*)0x7fff001fec69 = t309;
    *(uint64_t*)0x7fff001fec68 = v3260;

    // 0x141036972: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8a54abf31fe4f2ee;

    // 0x14103697b: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141036981: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141036992: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3137;

    // 0x1410369be: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3256;

    // 0x1410369d1: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3411;

    // 0x1410369de: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x141036a25: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x6f;
    *(uint8_t*)0x7fff001fec96 = 0xe1;
    *(uint8_t*)0x7fff001fec95 = 0xaa;
    *(uint8_t*)0x7fff001fec94 = 0x86;
    *(uint8_t*)0x7fff001fec93 = 0xde;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0xcd;
    *(uint64_t*)0x7fff001fec90 = v3509;

    // 0x141036a34: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x141036a3f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3540;

    // 0x141036a7c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3600;

    // 0x141036a8d: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3630;

    // 0x141036a91: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x141036aa9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3674;

    // 0x141036ab1: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3693;

    // 0x141036acc: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0xfe;
    *(uint8_t*)0x7fff001fedce = 0xef;
    *(uint8_t*)0x7fff001fedcd = 0x21;
    *(uint8_t*)0x7fff001fedcc = 0x87;
    *(uint8_t*)0x7fff001fedcb = 0x9a;
    *(uint8_t*)0x7fff001fedca = 0xc;
    *(uint8_t*)0x7fff001fedc9 = 0xe0;
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x141036ad0: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x80;
    *(uint8_t*)0x7fff001fed3e = 0x80;
    *(uint8_t*)0x7fff001fed3d = 0x8a;
    *(uint8_t*)0x7fff001fed3c = 0x7c;
    *(uint8_t*)0x7fff001fed3b = 0x2b;
    *(uint8_t*)0x7fff001fed3a = 0x5b;
    *(uint8_t*)0x7fff001fed39 = 0xfc;
    *(uint64_t*)0x7fff001fed38 = v3720;

    // 0x141036ae4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x45;
    *(uint8_t*)0x7fff001fed2e = 0xd6;
    *(uint8_t*)0x7fff001fed2d = 0xcf;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x93;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x65;
    *(uint64_t*)0x7fff001fed28 = v3751;

    // 0x141036af4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3772;

    // 0x141036b60: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3895;

    // 0x141036b8a: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x36;
    *(uint8_t*)0x7fff001fec5e = 0x9f;
    *(uint8_t*)0x7fff001fec5d = 0xb8;
    *(uint8_t*)0x7fff001fec5c = 0xd7;
    *(uint8_t*)0x7fff001fec5b = 0x6a;
    *(uint8_t*)0x7fff001fec5a = 0x7b;
    *(uint8_t*)0x7fff001fec59 = 0xa3;
    *(uint64_t*)0x7fff001fec58 = v3944;

    // 0x141036b95: mov byte ptr [rbp - 6], dil
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141036ba6: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x141036bdb: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x80;
    *(uint8_t*)0x7fff001fec76 = 0x27;
    *(uint8_t*)0x7fff001fec75 = 0x9d;
    *(uint8_t*)0x7fff001fec74 = 0x5e;
    *(uint8_t*)0x7fff001fec73 = 0xc;
    *(uint8_t*)0x7fff001fec72 = 0x43;
    *(uint8_t*)0x7fff001fec71 = 0x52;
    *(uint64_t*)0x7fff001fec70 = v4046;

    // 0x141036be8: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v4064;

    // 0x141036c33: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0xfe;
    *(uint8_t*)0x7fff001fec8e = 0x9c;
    *(uint8_t*)0x7fff001fec8d = 0x6b;
    *(uint8_t*)0x7fff001fec8c = 0x5d;
    *(uint8_t*)0x7fff001fec8b = 0xcb;
    *(uint8_t*)0x7fff001fec8a = 0x9d;
    *(uint8_t*)0x7fff001fec89 = 0x2e;
    *(uint64_t*)0x7fff001fec88 = v4155;

    // 0x141036c3f: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141036ca2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4288;

    // 0x141036cb7: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4314;

    // 0x141036ccb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141036cd2: mov dword ptr [rbp - 0xd8], r11d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x1;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x141036cd9: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141036d1b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141036d22: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4447;

    // 0x141036d29: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141036d3a: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4312;

    // 0x141036d72: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141036d8f: movups xmmword ptr [r12 + rsi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x45;
    *(uint8_t*)0x7fff001fed06 = 0xd6;
    *(uint8_t*)0x7fff001fed05 = 0xcf;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x93;
    *(uint8_t*)0x7fff001fed02 = 0xf3;
    *(uint8_t*)0x7fff001fed01 = 0x65;
    *(uint128_t*)0x7fff001fed00 = 0x45d6cfff93f3653e;

    // 0x141036d9d: mov dword ptr [rbp - 0xd4], esi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint32_t*)0x7fff001fed5c = 0x1;

    // 0x141036da3: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141036db6: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v4596;

    // 0x141036de5: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0xa5;
    *(uint8_t*)0x7fff001fec66 = 0xe9;
    *(uint8_t*)0x7fff001fec65 = 0x8f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x63;
    *(uint8_t*)0x7fff001fec62 = 0xf0;
    *(uint8_t*)0x7fff001fec61 = 0xd7;
    *(uint64_t*)0x7fff001fec60 = v4674;

    // 0x141036e87: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x1d;
    *(uint8_t*)0x7fff001feca6 = 0xa2;
    *(uint8_t*)0x7fff001feca5 = 0x83;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x42;
    *(uint8_t*)0x7fff001feca2 = 0xe9;
    *(uint8_t*)0x7fff001feca1 = 0x28;
    *(uint64_t*)0x7fff001feca0 = v4875;

    // 0x141036e94: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4893;

    // 0x141036ed4: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xce;
    *(uint8_t*)0x7fff001fecae = 0x7a;
    *(uint8_t*)0x7fff001fecad = 0x19;
    *(uint8_t*)0x7fff001fecac = 0x61;
    *(uint8_t*)0x7fff001fecab = 0x1e;
    *(uint8_t*)0x7fff001fecaa = 0x44;
    *(uint8_t*)0x7fff001feca9 = 0x35;
    *(uint64_t*)0x7fff001feca8 = v4968;

    // 0x141036edf: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141036f28: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x8d;
    *(uint8_t*)0x7fff001fecb6 = 0x8c;
    *(uint8_t*)0x7fff001fecb5 = 0x9d;
    *(uint8_t*)0x7fff001fecb4 = 0x3c;
    *(uint8_t*)0x7fff001fecb3 = 0xe8;
    *(uint8_t*)0x7fff001fecb2 = 0xc2;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v5063;

    // 0x141036f38: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141036f50: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5105;

    // 0x141036f5e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5094;

    // 0x141036f87: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x7a;
    *(uint8_t*)0x7fff001fecbe = 0x27;
    *(uint8_t*)0x7fff001fecbd = 0x6f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x44;
    *(uint8_t*)0x7fff001fecba = 0x2d;
    *(uint8_t*)0x7fff001fecb9 = 0x57;
    *(uint64_t*)0x7fff001fecb8 = v5193;

    // 0x141036fda: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4996;

    // 0x14103700d: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x40;
    *(uint8_t*)0x7fff001fec3a = 0x8;
    *(uint8_t*)0x7fff001fec39 = 0xfa;
    *(uint64_t*)0x7fff001fec38 = v5327;

    // 0x141037043: mov qword ptr [rbp - 0x208], r10
    *(uint8_t*)0x7fff001fec2f = 0x36;
    *(uint8_t*)0x7fff001fec2e = 0x6d;
    *(uint8_t*)0x7fff001fec2d = 0x32;
    *(uint8_t*)0x7fff001fec2c = 0xbb;
    *(uint8_t*)0x7fff001fec2b = 0xff;
    *(uint8_t*)0x7fff001fec2a = 0xe1;
    *(uint8_t*)0x7fff001fec29 = 0xbc;
    *(uint64_t*)0x7fff001fec28 = v5397;

    // 0x141037054: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0xe1;
    *(uint8_t*)0x7fff001fec26 = 0x73;
    *(uint8_t*)0x7fff001fec25 = 0x67;
    *(uint8_t*)0x7fff001fec24 = 0x7c;
    *(uint8_t*)0x7fff001fec23 = 0x1f;
    *(uint8_t*)0x7fff001fec22 = 0x97;
    *(uint8_t*)0x7fff001fec21 = 0x33;
    *(uint64_t*)0x7fff001fec20 = v5426;

    // 0x141037178: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v5759;

    // 0x141037180: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x3;
    *(uint64_t*)0x7fff001fec78 = v5774;

    // 0x14103718a: mov qword ptr [rbp - 0x1e0], r14
    *(uint8_t*)0x7fff001fec57 = 0x6d;
    *(uint8_t*)0x7fff001fec56 = 0x74;
    *(uint8_t*)0x7fff001fec55 = 0x67;
    *(uint8_t*)0x7fff001fec54 = 0xc4;
    *(uint8_t*)0x7fff001fec53 = 0xdb;
    *(uint8_t*)0x7fff001fec52 = 0xeb;
    *(uint8_t*)0x7fff001fec51 = 0x47;
    *(uint64_t*)0x7fff001fec50 = v5538;

    // 0x1410371ae: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0xfb;
    *(uint8_t*)0x7fff001fecce = 0xdf;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xe8;
    *(uint8_t*)0x7fff001feccb = 0xbf;
    *(uint8_t*)0x7fff001fecca = 0xfb;
    *(uint8_t*)0x7fff001fecc9 = 0xfb;
    *(uint64_t*)0x7fff001fecc8 = v5833;

    // 0x1410371f4: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x9e;
    *(uint8_t*)0x7fff001fecd6 = 0x8b;
    *(uint8_t*)0x7fff001fecd5 = 0xe9;
    *(uint8_t*)0x7fff001fecd4 = 0x1c;
    *(uint8_t*)0x7fff001fecd3 = 0x99;
    *(uint8_t*)0x7fff001fecd2 = 0x33;
    *(uint8_t*)0x7fff001fecd1 = 0x25;
    *(uint64_t*)0x7fff001fecd0 = v5913;

    // 0x141037208: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5935;

    // 0x141037238: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0xff;
    *(uint8_t*)0x7fff001fec46 = 0xda;
    *(uint8_t*)0x7fff001fec45 = 0xc4;
    *(uint8_t*)0x7fff001fec44 = 0xee;
    *(uint8_t*)0x7fff001fec43 = 0x4e;
    *(uint8_t*)0x7fff001fec42 = 0x41;
    *(uint8_t*)0x7fff001fec41 = 0x7d;
    *(uint64_t*)0x7fff001fec40 = v6004;

    // 0x1410372a0: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0xc6;
    *(uint8_t*)0x7fff001fec4e = 0x7a;
    *(uint8_t*)0x7fff001fec4d = 0x39;
    *(uint8_t*)0x7fff001fec4c = 0x2a;
    *(uint8_t*)0x7fff001fec4b = 0xaf;
    *(uint8_t*)0x7fff001fec4a = 0x35;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v6133;

    // 0x1410372ab: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6152;

    // 0x141037338: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t310;
    *(uint8_t*)0x7fff001fecee = t311;
    *(uint8_t*)0x7fff001feced = t312;
    *(uint8_t*)0x7fff001fecec = t313;
    *(uint8_t*)0x7fff001feceb = t314;
    *(uint8_t*)0x7fff001fecea = t315;
    *(uint8_t*)0x7fff001fece9 = t316;
    *(uint64_t*)0x7fff001fece8 = v6304;

    // 0x14103737b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t317;
    *(uint8_t*)0x7fff001fece6 = t318;
    *(uint8_t*)0x7fff001fece5 = t319;
    *(uint8_t*)0x7fff001fece4 = t320;
    *(uint8_t*)0x7fff001fece3 = t321;
    *(uint8_t*)0x7fff001fece2 = t322;
    *(uint8_t*)0x7fff001fece1 = t323;
    *(uint64_t*)0x7fff001fece0 = v6384;

    // 0x141037389: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6404;

    // 0x1410373d5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t324;
    *(uint8_t*)0x7fff001fecf6 = t325;
    *(uint8_t*)0x7fff001fecf5 = t326;
    *(uint8_t*)0x7fff001fecf4 = t327;
    *(uint8_t*)0x7fff001fecf3 = t328;
    *(uint8_t*)0x7fff001fecf2 = t329;
    *(uint8_t*)0x7fff001fecf1 = t330;
    *(uint64_t*)0x7fff001fecf0 = v6502;

    // 0x1410373e6: and r12d, ebx
    *(bytes<0>*)<sym> = t331;

    // 0x1410374d7: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t332;
    *(uint8_t*)0x7fff001fede6 = t333;
    *(uint8_t*)0x7fff001fede5 = t334;
    *(uint8_t*)0x7fff001fede4 = t335;
    *(uint8_t*)0x7fff001fede3 = t336;
    *(uint8_t*)0x7fff001fede2 = t337;
    *(uint8_t*)0x7fff001fede1 = t338;
    *(uint64_t*)0x7fff001fede0 = v6525;

    // 0x1410374f8: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6847;

    // 0x141037545: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x532324309a3e176b;

    // 0x14103757e: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = 0xa3;
    *(uint8_t*)0x7fff001fec9e = 0x27;
    *(uint8_t*)0x7fff001fec9d = 0xd3;
    *(uint8_t*)0x7fff001fec9c = 0x9a;
    *(uint8_t*)0x7fff001fec9b = 0xc2;
    *(uint8_t*)0x7fff001fec9a = 0x50;
    *(uint8_t*)0x7fff001fec99 = 0x5a;
    *(uint64_t*)0x7fff001fec98 = v7010;

    // 0x1410375ab: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7082;

    // 0x1410375cd: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t339;
    *(uint8_t*)0x7fff001fecc6 = t340;
    *(uint8_t*)0x7fff001fecc5 = t341;
    *(uint8_t*)0x7fff001fecc4 = t342;
    *(uint8_t*)0x7fff001fecc3 = t343;
    *(uint8_t*)0x7fff001fecc2 = t344;
    *(uint8_t*)0x7fff001fecc1 = t345;
    *(uint64_t*)0x7fff001fecc0 = v7130;

    // 0x14103760a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7179;

    // 0x14103763a: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7166;

    // 0x1410376b1: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7372;

    // 0x14103771d: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141037723: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x355c43;

    // 0x141037765: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141037774: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103777e: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x3ea634;

    // 0x1410377d8: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t346;
    *(uint8_t*)0x7fff001fecde = t347;
    *(uint8_t*)0x7fff001fecdd = t348;
    *(uint8_t*)0x7fff001fecdc = t349;
    *(uint8_t*)0x7fff001fecdb = t350;
    *(uint8_t*)0x7fff001fecda = t351;
    *(uint8_t*)0x7fff001fecd9 = t352;
    *(uint64_t*)0x7fff001fecd8 = v7876;

    // 0x141037822: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7938;

    // 0x141037870: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x21;
    *(uint8_t*)0x7fff001fed96 = 0xda;
    *(uint8_t*)0x7fff001fed95 = 0xf3;
    *(uint8_t*)0x7fff001fed94 = 0xd;
    *(uint8_t*)0x7fff001fed93 = 0xd3;
    *(uint8_t*)0x7fff001fed92 = 0x4f;
    *(uint8_t*)0x7fff001fed91 = 0x5b;
    *(uint64_t*)0x7fff001fed90 = v7996;

    // 0x141037888: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v8018;

    // 0x1410378b0: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t353;
    *(uint8_t*)0x7fff001fed86 = t354;
    *(uint8_t*)0x7fff001fed85 = t355;
    *(uint8_t*)0x7fff001fed84 = t356;
    *(uint8_t*)0x7fff001fed83 = t357;
    *(uint8_t*)0x7fff001fed82 = t358;
    *(uint8_t*)0x7fff001fed81 = t359;
    *(uint64_t*)0x7fff001fed80 = v8097;

    // 0x14103796b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t360;
    *(uint8_t*)0x7fff001fee06 = t361;
    *(uint8_t*)0x7fff001fee05 = t362;
    *(uint8_t*)0x7fff001fee04 = t363;
    *(uint8_t*)0x7fff001fee03 = t364;
    *(uint8_t*)0x7fff001fee02 = t365;
    *(uint8_t*)0x7fff001fee01 = t366;
    *(uint64_t*)0x7fff001fee00 = v8328;

    // 0x141037a55: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t367;
    *(uint8_t*)0x7fff001fed8e = t368;
    *(uint8_t*)0x7fff001fed8d = t369;
    *(uint8_t*)0x7fff001fed8c = t370;
    *(uint8_t*)0x7fff001fed8b = t371;
    *(uint8_t*)0x7fff001fed8a = t372;
    *(uint8_t*)0x7fff001fed89 = t373;
    *(uint64_t*)0x7fff001fed88 = v8641;

    // 0x141037b13: or edi, r12d
    *(bytes<0>*)<sym> = t374;

    // 0x141037b2b: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t375;
    *(uint8_t*)0x7fff001fedde = t376;
    *(uint8_t*)0x7fff001feddd = t377;
    *(uint8_t*)0x7fff001feddc = t378;
    *(uint8_t*)0x7fff001feddb = t379;
    *(uint8_t*)0x7fff001fedda = t380;
    *(uint8_t*)0x7fff001fedd9 = t381;
    *(uint64_t*)0x7fff001fedd8 = v8872;

    // 0x141037b67: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8941;

    // 0x141037bba: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7865;

    // 0x141037bce: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9032;

    // 0x141037bee: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t382;
    *(uint8_t*)0x7fff001fedf6 = t383;
    *(uint8_t*)0x7fff001fedf5 = t384;
    *(uint8_t*)0x7fff001fedf4 = t385;
    *(uint8_t*)0x7fff001fedf3 = t386;
    *(uint8_t*)0x7fff001fedf2 = t387;
    *(uint8_t*)0x7fff001fedf1 = t388;
    *(uint64_t*)0x7fff001fedf0 = v9075;

    // 0x141037c04: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9107;

    // 0x141037da5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9523;

    // 0x141037db2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9519;

    // 0x141037ddd: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v9607;

    // 0x141037e44: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9753;

    // 0x14103800a: mov qword ptr [rdi + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfa;
    *(uint64_t*)0x7fff001ff008 = v10304;

    // 0x14103801a: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10343;

    // 0x14103805f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t389;
    *(uint8_t*)0x7fff001fee1e = t390;
    *(uint8_t*)0x7fff001fee1d = t391;
    *(uint8_t*)0x7fff001fee1c = t392;
    *(uint8_t*)0x7fff001fee1b = t393;
    *(uint8_t*)0x7fff001fee1a = t394;
    *(uint8_t*)0x7fff001fee19 = t395;
    *(uint64_t*)0x7fff001fee18 = v10409;

    // 0x141038075: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10447;

    // 0x141038096: mov esi, eax
    *(bytes<0>*)<sym> = t396;

    // 0x141038098: and esi, r8d
    *(bytes<0>*)<sym> = t397;

    // 0x14103809b: add esi, esi
    *(bytes<0>*)<sym> = t398;

    // 0x14103809d: lea r14d, [rax + r8]
    *(bytes<0>*)<sym> = t399;

    // 0x1410380a6: and r14d, edi
    *(bytes<0>*)<sym> = t400;

    // 0x1410380a9: neg esi
    *(bytes<0>*)<sym> = t401;

    // 0x1410380ab: add esi, eax
    *(bytes<0>*)<sym> = t402;

    // 0x1410380ad: add esi, 0xa408e
    *(bytes<0>*)<sym> = t403;

    // 0x1410380b3: and esi, edi
    *(bytes<0>*)<sym> = t404;

    // 0x1410380c9: and edi, 0xa6a1a
    *(bytes<0>*)<sym> = t405;

    // 0x1410380d2: cmp r14d, r8d
    *(bytes<0>*)<sym> = t406;

    // 0x1410380db: cmp esi, r14d
    *(bytes<0>*)<sym> = t407;

    // 0x1410380e1: add r11d, r15d
    *(bytes<0>*)<sym> = t408;

    // 0x1410380ea: lea r14d, [r11 + r8]
    *(bytes<0>*)<sym> = t409;

    // 0x1410380f1: and r12d, r9d
    *(bytes<0>*)<sym> = t410;

    // 0x1410380f4: sub r14d, edi
    *(bytes<0>*)<sym> = t411;

    // 0x1410380f7: sub r14d, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x1410380fa: and r9d, r14d
    *(bytes<0>*)<sym> = t413;

    // 0x14103810f: and eax, 0xffe87
    *(bytes<0>*)<sym> = t414;

    // 0x141038117: cmp r12d, r8d
    *(bytes<0>*)<sym> = t415;

    // 0x141038121: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t416;

    // 0x14103812c: and r8d, r15d
    *(bytes<0>*)<sym> = t417;

    // 0x14103812f: or r8d, r13d
    *(bytes<0>*)<sym> = t418;

    // 0x141038135: cmp r9d, r12d
    *(bytes<0>*)<sym> = t419;

    // 0x141038146: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t420;
    *(uint8_t*)0x7fff001fee46 = t421;
    *(uint8_t*)0x7fff001fee45 = t422;
    *(uint8_t*)0x7fff001fee44 = t423;
    *(uint8_t*)0x7fff001fee43 = t424;
    *(uint8_t*)0x7fff001fee42 = t425;
    *(uint8_t*)0x7fff001fee41 = t426;
    *(uint64_t*)0x7fff001fee40 = v10778;

    // 0x141038151: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
    *(uint64_t*)0x7fff001fee48 = v10791;

    // 0x14103815d: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t434;
    *(uint8_t*)0x7fff001fee76 = t435;
    *(uint8_t*)0x7fff001fee75 = t436;
    *(uint8_t*)0x7fff001fee74 = t437;
    *(uint8_t*)0x7fff001fee73 = t438;
    *(uint8_t*)0x7fff001fee72 = t439;
    *(uint8_t*)0x7fff001fee71 = t440;
    *(uint64_t*)0x7fff001fee70 = v10804;

    // 0x141038166: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t441;
    *(uint8_t*)0x7fff001feece = t442;
    *(uint8_t*)0x7fff001feecd = t443;
    *(uint8_t*)0x7fff001feecc = t444;
    *(uint8_t*)0x7fff001feecb = t445;
    *(uint8_t*)0x7fff001feeca = t446;
    *(uint8_t*)0x7fff001feec9 = t447;
    *(uint64_t*)0x7fff001feec8 = v10817;

    // 0x141038175: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t448;
    *(uint8_t*)0x7fff001fef2e = t449;
    *(uint8_t*)0x7fff001fef2d = t450;
    *(uint8_t*)0x7fff001fef2c = t451;
    *(uint8_t*)0x7fff001fef2b = t452;
    *(uint8_t*)0x7fff001fef2a = t453;
    *(uint8_t*)0x7fff001fef29 = t454;
    *(uint64_t*)0x7fff001fef28 = v10830;

    // 0x141038181: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t455;
    *(uint8_t*)0x7fff001fef36 = t456;
    *(uint8_t*)0x7fff001fef35 = t457;
    *(uint8_t*)0x7fff001fef34 = t458;
    *(uint8_t*)0x7fff001fef33 = t459;
    *(uint8_t*)0x7fff001fef32 = t460;
    *(uint8_t*)0x7fff001fef31 = t461;
    *(uint64_t*)0x7fff001fef30 = v10843;

    // 0x141038190: mov qword ptr [r12 + 0x108], r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10856;

    // 0x14103819c: mov qword ptr [r12 + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10869;

    // 0x1410381a8: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t462;
    *(uint8_t*)0x7fff001fef9e = t463;
    *(uint8_t*)0x7fff001fef9d = t464;
    *(uint8_t*)0x7fff001fef9c = t465;
    *(uint8_t*)0x7fff001fef9b = t466;
    *(uint8_t*)0x7fff001fef9a = t467;
    *(uint8_t*)0x7fff001fef99 = t468;
    *(uint64_t*)0x7fff001fef98 = v10882;

    // 0x1410381b0: mov qword ptr [r12 + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10335;

    // 0x1410381bc: mov qword ptr [r12 + 0x168], r9
    *(uint64_t*)0x7fff001fefa8 = v10906;

    // 0x1410381cb: or edi, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x1410381d1: and r9d, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x1410381d4: or r9d, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x1410381d7: add r9d, eax
    *(bytes<0>*)<sym> = t472;

    // 0x1410381da: add r8d, r14d
    *(bytes<0>*)<sym> = t473;

    // 0x1410381dd: sub r8d, r9d
    *(bytes<0>*)<sym> = t474;

    // 0x1410381f1: add r8d, 0x7ff43
    *(bytes<0>*)<sym> = t475;

    // 0x141038214: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t476;
    *(uint8_t*)0x7fff001fefb6 = t477;
    *(uint8_t*)0x7fff001fefb5 = t478;
    *(uint8_t*)0x7fff001fefb4 = t479;
    *(uint8_t*)0x7fff001fefb3 = t480;
    *(uint8_t*)0x7fff001fefb2 = t481;
    *(uint8_t*)0x7fff001fefb1 = t482;
    *(uint64_t*)0x7fff001fefb0 = v11042;

    // 0x1410382ed: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11251;

    // 0x141038309: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11280;

    // 0x14041d4c3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x14041d4c8;

    // 0x14041d4d0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x14041d4d4;

    // 0x14008fa8c: push r14
    *(uint8_t*)0x7fff001feff7 = t483;
    *(uint8_t*)0x7fff001feff6 = t484;
    *(uint8_t*)0x7fff001feff5 = t485;
    *(uint8_t*)0x7fff001feff4 = t486;
    *(uint8_t*)0x7fff001feff3 = t487;
    *(uint8_t*)0x7fff001feff2 = t488;
    *(uint8_t*)0x7fff001feff1 = t489;
    *(uint64_t*)0x7fff001feff0 = v11459;

    // 0x14008fa8e: push rsi
    *(uint8_t*)0x7fff001fefef = t490;
    *(uint8_t*)0x7fff001fefee = t491;
    *(uint8_t*)0x7fff001fefed = t492;
    *(uint8_t*)0x7fff001fefec = t493;
    *(uint8_t*)0x7fff001fefeb = t494;
    *(uint8_t*)0x7fff001fefea = t495;
    *(uint8_t*)0x7fff001fefe9 = t496;
    *(uint64_t*)0x7fff001fefe8 = v11467;

    // 0x14008fa8f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t497;
    *(uint8_t*)0x7fff001fefe6 = t498;
    *(uint8_t*)0x7fff001fefe5 = t499;
    *(uint8_t*)0x7fff001fefe4 = t500;
    *(uint8_t*)0x7fff001fefe3 = t501;
    *(uint8_t*)0x7fff001fefe2 = t502;
    *(uint8_t*)0x7fff001fefe1 = t503;
    *(uint64_t*)0x7fff001fefe0 = v11499;

    // 0x14008fa90: push rbx
    *(uint8_t*)0x7fff001fefdf = t504;
    *(uint8_t*)0x7fff001fefde = t505;
    *(uint8_t*)0x7fff001fefdd = t506;
    *(uint8_t*)0x7fff001fefdc = t507;
    *(uint8_t*)0x7fff001fefdb = t508;
    *(uint8_t*)0x7fff001fefda = t509;
    *(uint8_t*)0x7fff001fefd9 = t510;
    *(uint64_t*)0x7fff001fefd8 = v11497;

    // 0x14008fad1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff157 = t511;
    *(uint8_t*)0x7fff001ff156 = t512;
    *(uint8_t*)0x7fff001ff155 = t513;
    *(uint8_t*)0x7fff001ff154 = t514;
    *(uint8_t*)0x7fff001ff153 = t515;
    *(uint8_t*)0x7fff001ff152 = t516;
    *(uint8_t*)0x7fff001ff151 = t517;
    *(uint64_t*)0x7fff001ff150 = v11583;

    // 0x14008fb0c: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14008fb0e;

    // 0xc5bdb78519c468c0: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t518;
    *(uint8_t*)0xc5bdb78519c468c0 = t518;

    // 0xc5bdb78519c468c2: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t519;
    *(uint8_t*)0xc5bdb78519c468c0 = t519;

    // 0xc5bdb78519c468c4: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t520;
    *(uint8_t*)0xc5bdb78519c468c0 = t520;

    // 0xc5bdb78519c468c6: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t521;
    *(uint8_t*)0xc5bdb78519c468c0 = t521;

    // 0xc5bdb78519c468c8: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t522;
    *(uint8_t*)0xc5bdb78519c468c0 = t522;

    // 0xc5bdb78519c468ca: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t523;
    *(uint8_t*)0xc5bdb78519c468c0 = t523;

    // 0xc5bdb78519c468cc: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t524;
    *(uint8_t*)0xc5bdb78519c468c0 = t524;

    // 0xc5bdb78519c468ce: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t525;
    *(uint8_t*)0xc5bdb78519c468c0 = t525;

    // 0xc5bdb78519c468d0: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t526;
    *(uint8_t*)0xc5bdb78519c468c0 = t526;

    // 0xc5bdb78519c468d2: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t527;
    *(uint8_t*)0xc5bdb78519c468c0 = t527;

    // 0xc5bdb78519c468d4: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t528;
    *(uint8_t*)0xc5bdb78519c468c0 = t528;

    // 0xc5bdb78519c468d6: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t529;
    *(uint8_t*)0xc5bdb78519c468c0 = t529;

    // 0xc5bdb78519c468d8: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t530;
    *(uint8_t*)0xc5bdb78519c468c0 = t530;

    // 0xc5bdb78519c468da: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t531;
    *(uint8_t*)0xc5bdb78519c468c0 = t531;

    // 0xc5bdb78519c468dc: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t532;
    *(uint8_t*)0xc5bdb78519c468c0 = t532;

    // 0xc5bdb78519c468de: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t533;
    *(uint8_t*)0xc5bdb78519c468c0 = t533;

    // 0xc5bdb78519c468e0: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t534;
    *(uint8_t*)0xc5bdb78519c468c0 = t534;

    // 0xc5bdb78519c468e2: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t535;
    *(uint8_t*)0xc5bdb78519c468c0 = t535;

    // 0xc5bdb78519c468e4: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t536;
    *(uint8_t*)0xc5bdb78519c468c0 = t536;

    // 0xc5bdb78519c468e6: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t537;
    *(uint8_t*)0xc5bdb78519c468c0 = t537;

    // 0xc5bdb78519c468e8: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t538;
    *(uint8_t*)0xc5bdb78519c468c0 = t538;

    // 0xc5bdb78519c468ea: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t539;
    *(uint8_t*)0xc5bdb78519c468c0 = t539;

    // 0xc5bdb78519c468ec: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t540;
    *(uint8_t*)0xc5bdb78519c468c0 = t540;

    // 0xc5bdb78519c468ee: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t541;
    *(uint8_t*)0xc5bdb78519c468c0 = t541;

    // 0xc5bdb78519c468f0: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t542;
    *(uint8_t*)0xc5bdb78519c468c0 = t542;

    // 0xc5bdb78519c468f2: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t543;
    *(uint8_t*)0xc5bdb78519c468c0 = t543;

    // 0xc5bdb78519c468f4: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t544;
    *(uint8_t*)0xc5bdb78519c468c0 = t544;

    // 0xc5bdb78519c468f6: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t545;
    *(uint8_t*)0xc5bdb78519c468c0 = t545;

    // 0xc5bdb78519c468f8: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t546;
    *(uint8_t*)0xc5bdb78519c468c0 = t546;

    // 0xc5bdb78519c468fa: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t547;
    *(uint8_t*)0xc5bdb78519c468c0 = t547;

    // 0xc5bdb78519c468fc: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t548;
    *(uint8_t*)0xc5bdb78519c468c0 = t548;

    // 0xc5bdb78519c468fe: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t549;
    *(uint8_t*)0xc5bdb78519c468c0 = t549;

    // 0xc5bdb78519c46900: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t550;
    *(uint8_t*)0xc5bdb78519c468c0 = t550;

    // 0xc5bdb78519c46902: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t551;
    *(uint8_t*)0xc5bdb78519c468c0 = t551;

    // 0xc5bdb78519c46904: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t552;
    *(uint8_t*)0xc5bdb78519c468c0 = t552;

    // 0xc5bdb78519c46906: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t553;
    *(uint8_t*)0xc5bdb78519c468c0 = t553;

    // 0xc5bdb78519c46908: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t554;
    *(uint8_t*)0xc5bdb78519c468c0 = t554;

    // 0xc5bdb78519c4690a: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t555;
    *(uint8_t*)0xc5bdb78519c468c0 = t555;

    // 0xc5bdb78519c4690c: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t556;
    *(uint8_t*)0xc5bdb78519c468c0 = t556;

    // 0xc5bdb78519c4690e: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t557;
    *(uint8_t*)0xc5bdb78519c468c0 = t557;

    // 0xc5bdb78519c46910: add byte ptr [rax], al
    *(uint8_t*)0xc5bdb78519c468c0 = t558;
    *(uint8_t*)0xc5bdb78519c468c0 = t558;
```
