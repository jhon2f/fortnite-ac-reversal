# Devirtualized pseudocode — chain bdll_18039dae9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039dae9` |
| seed | `0x3286976a309b562d` |
| insns_emulated | `3804` |
| expected_insns | `663` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x910e2cf873b0e368` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1342 |
| raw mem_writes | 6829 |
| stmts after lifting | 3713 |
| constant-only writes before fold | 2276 |
| constant-only writes after fold  | 2276 |
| byte-stores coalesced | 228 |
| stmts killed by DCE | 1737 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.87 |

## Final register state (meta.final_regs)

```
   rax = 0x910e2cf873b0d1ae
   rcx = 0x0
   rdx = 0x7fff001fefc6
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x910e2cf873b0e36a
```

## CSE common sub-expressions

```
    t1 = (v3964 ^ v3962)
    t2 = (v3966 * v3962)
    t3 = (v3977 >> 0x3c)
    t4 = (v3986 >> 0x20)
    t5 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
    t6 = (v3995 ^ v3973)
    t7 = (v4030 * v3962)
    t8 = (v4043 ^ v4041)
    t9 = (v4045 * v4041)
   t10 = (v4056 >> 0x3c)
   t11 = (v4065 >> 0x20)
   t12 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
   t13 = (v4074 ^ v4052)
   t14 = (v4081 * v4041)
   t15 = (v4037 ^ v4088)
   t16 = (v4101 ^ v4099)
   t17 = (v4103 * v4099)
   t18 = (v4114 >> 0x3c)
   t19 = (v4123 >> 0x20)
   t20 = (v4125 >> (zext<64>(extract<7:0>(v4116)) & 0x3f))
   t21 = (v4139 ^ v4092)
   t22 = (v4132 ^ v4110)
   t23 = (v4148 * v4099)
   t24 = (v4155 ^ v4088)
   t25 = (v4166 ^ v4159)
   t26 = (v4168 | v4141)
   t27 = (v4184 ^ v4182)
   t28 = (v4186 * v4182)
   t29 = (v4197 >> 0x3c)
   t30 = (v4206 >> 0x20)
   t31 = (v4208 >> (zext<64>(extract<7:0>(v4199)) & 0x3f))
   t32 = (v4215 ^ v4193)
   t33 = (v4222 * v4182)
   t34 = (v4229 ^ v4088)
   t35 = (v4240 ^ v4233)
   t36 = (v4242 | v4175)
   t37 = concat(0x0, ((v4314 == 1) ? 0x1 : 0x0))
   t38 = (v2844 ^ v4338)
   t39 = (v4340 * v4338)
   t40 = (v4351 >> 0x3c)
   t41 = (v4360 >> 0x20)
   t42 = (v4362 >> (zext<64>(extract<7:0>(v4353)) & 0x3f))
   t43 = (v4369 ^ v4347)
   t44 = (v4376 * v4338)
   t45 = (v4383 ^ v4088)
   t46 = (v4436 + v4415)
   t47 = (v4387 - v5104)
   t48 = (v5198 + v5190)
   t49 = (v5435 - v5437)
   t50 = (v5494 - v5496)
   t51 = -(v5459)
   t52 = (v5479 + v5506)
   t53 = (v5490 + v5506)
   t54 = (v5433 + v5506)
   t55 = (v5632 - v5630)
   t56 = (v5506 + v3071)
   t57 = (v5848 - v5850)
   t58 = (v8284 ^ v8282)
   t59 = (v8286 * v8282)
   t60 = (v8297 >> 0x3c)
   t61 = (v8306 >> 0x20)
   t62 = (v8308 >> (zext<64>(extract<7:0>(v8299)) & 0x3f))
   t63 = (v8315 ^ v8293)
   t64 = (v8350 * v8282)
   t65 = (v8363 ^ v8361)
   t66 = (v8365 * v8361)
   t67 = (v8376 >> 0x3c)
   t68 = (v8385 >> 0x20)
   t69 = (v8387 >> (zext<64>(extract<7:0>(v8378)) & 0x3f))
   t70 = (v8394 ^ v8372)
   t71 = (v8401 * v8361)
   t72 = (v8357 ^ v8408)
   t73 = (v8421 ^ v8419)
   t74 = (v8423 * v8419)
   t75 = (v8434 >> 0x3c)
   t76 = (v8443 >> 0x20)
   t77 = (v8445 >> (zext<64>(extract<7:0>(v8436)) & 0x3f))
   t78 = (v8459 ^ v8412)
   t79 = (v8452 ^ v8430)
   t80 = (v8468 * v8419)
   t81 = (v8475 ^ v8408)
   t82 = (v8486 ^ v8479)
   t83 = (v8488 | v8461)
   t84 = (v8504 ^ v8502)
   t85 = (v8506 * v8502)
   t86 = (v8517 >> 0x3c)
   t87 = (v8526 >> 0x20)
   t88 = (v8528 >> (zext<64>(extract<7:0>(v8519)) & 0x3f))
   t89 = (v8535 ^ v8513)
   t90 = (v8542 * v8502)
   t91 = (v8549 ^ v8408)
   t92 = (v8560 ^ v8553)
   t93 = (v8562 | v8495)
   t94 = concat(0x0, ((v8634 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v8640)
   t96 = (v7164 ^ v8659)
   t97 = (v8661 * v8659)
   t98 = (v8672 >> 0x3c)
   t99 = (v8681 >> 0x20)
  t100 = (v8683 >> (zext<64>(extract<7:0>(v8674)) & 0x3f))
  t101 = (v8690 ^ v8668)
  t102 = (v8697 * v8659)
  t103 = (v8704 ^ v8408)
  t104 = (v8715 - v8342)
  t105 = (v8717 - v8618)
  t106 = (v8757 + v8736)
  t107 = (v8759 * v8641)
  t108 = (v8744 + v8767)
  t109 = (v9016 + v8342)
  t110 = (v9026 - v9018)
  t111 = concat(extract<63:8>(v8767), 0x0)
  t112 = (v9324 - v8767)
  t113 = (v9332 - v9036)
  t114 = (v9348 + v9340)
  t115 = (v9018 + v7151)
  t116 = (v9358 + v9036)
  t117 = (v9374 + v9366)
  t118 = (v8708 - v9425)
  t119 = (v9495 - v9447)
  t120 = (v9503 - v9480)
  t121 = (v9519 + v9511)
  t122 = (v9605 | v9612)
  t123 = (v9529 * v9612)
  t124 = (v9644 * v9612)
  t125 = (v9612 | v9478)
  t126 = (v9636 - v9652)
  t127 = (v9682 + v9674)
  t128 = (v9674 - v9692)
  t129 = (v9715 + v9707)
  t130 = (v9815 - v9817)
  t131 = -(v9780)
  t132 = (v9800 + v9827)
  t133 = (v9811 + v9827)
  t134 = (v9881 - v9843)
  t135 = (v9754 + v9827)
  t136 = (v9901 - v9843)
  t137 = (v9909 - v9897)
  t138 = (v9917 * v9667)
  t139 = (v9667 | v9874)
  t140 = (v9819 * v9940)
  t141 = (v9953 - v9951)
  t142 = (v9955 - v9947)
  t143 = (v9947 + v9951)
  t144 = (v9979 + v9971)
  t145 = (v10021 * v9940)
  t146 = (v10033 - v10029)
  t147 = (v10049 + v10029)
  t148 = (v9827 + v7391)
  t149 = (v10080 - v9843)
  t150 = (v10088 - v9897)
  t151 = (v10096 - v10104)
  t152 = (v10118 + v9843)
  t153 = (v10126 + v9897)
  t154 = (v10134 + v10104)
  t155 = (v10142 + v10114)
  t156 = (v9874 | v9725)
  t157 = (v10314 + v9621)
  t158 = (v10359 + v9652)
  t159 = (v10367 + v9692)
  t160 = (v10391 + v10383)
  t161 = (v10393 + v9388)
  t162 = (v10597 * v10595)
  t163 = (v10603 >> 0x20)
  t164 = (v10612 >> 0x3c)
  t165 = (v10605 >> (zext<64>(extract<7:0>(v10614)) & 0x3f))
  t166 = (v10621 ^ v10599)
  t167 = (v10630 * v10595)
  t168 = (v10637 ^ v10441)
  t169 = (v10650 * v10641)
  t170 = (v10656 ^ v10652)
  t171 = zext<?>(v10665)
  t172 = concat(extract<63:8>(v10666), (extract<7:0>(v10665) ^ 0xa5))
  t173 = (v10713 * v10641)
  t174 = (v10719 ^ v10441)
  t175 = (v10721 ^ v10715)
  t176 = (v10735 * v10641)
  t177 = (v10741 ^ v10737)
  t178 = (v10702 * v10641)
  t179 = (v10754 - v10750)
  t180 = extract<63:56>(v2059)
  t181 = extract<55:48>(v2059)
  t182 = extract<47:40>(v2059)
  t183 = extract<39:32>(v2059)
  t184 = extract<31:24>(v2059)
  t185 = extract<23:16>(v2059)
  t186 = extract<15:8>(v2059)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2056)
  t195 = extract<55:48>(v2056)
  t196 = extract<47:40>(v2056)
  t197 = extract<39:32>(v2056)
  t198 = extract<31:24>(v2056)
  t199 = extract<23:16>(v2056)
  t200 = extract<15:8>(v2056)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2049)
  t209 = extract<55:48>(v2049)
  t210 = extract<47:40>(v2049)
  t211 = extract<39:32>(v2049)
  t212 = extract<31:24>(v2049)
  t213 = extract<23:16>(v2049)
  t214 = extract<15:8>(v2049)
  t215 = extract<63:56>(v2055)
  t216 = extract<55:48>(v2055)
  t217 = extract<47:40>(v2055)
  t218 = extract<39:32>(v2055)
  t219 = extract<31:24>(v2055)
  t220 = extract<23:16>(v2055)
  t221 = extract<15:8>(v2055)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2051)
  t230 = extract<55:48>(v2051)
  t231 = extract<47:40>(v2051)
  t232 = extract<39:32>(v2051)
  t233 = extract<31:24>(v2051)
  t234 = extract<23:16>(v2051)
  t235 = extract<15:8>(v2051)
  t236 = extract<63:56>(v2247)
  t237 = extract<55:48>(v2247)
  t238 = extract<47:40>(v2247)
  t239 = extract<39:32>(v2247)
  t240 = extract<31:24>(v2247)
  t241 = extract<23:16>(v2247)
  t242 = extract<15:8>(v2247)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2846)
  t265 = extract<55:48>(v2846)
  t266 = extract<47:40>(v2846)
  t267 = extract<39:32>(v2846)
  t268 = extract<31:24>(v2846)
  t269 = extract<23:16>(v2846)
  t270 = extract<15:8>(v2846)
  t271 = extract<63:56>(v2872)
  t272 = extract<55:48>(v2872)
  t273 = extract<47:40>(v2872)
  t274 = extract<39:32>(v2872)
  t275 = extract<31:24>(v2872)
  t276 = extract<23:16>(v2872)
  t277 = extract<15:8>(v2872)
  t278 = extract<63:56>(v2947)
  t279 = extract<55:48>(v2947)
  t280 = extract<47:40>(v2947)
  t281 = extract<39:32>(v2947)
  t282 = extract<31:24>(v2947)
  t283 = extract<23:16>(v2947)
  t284 = extract<15:8>(v2947)
  t285 = extract<63:56>(v2980)
  t286 = extract<55:48>(v2980)
  t287 = extract<47:40>(v2980)
  t288 = extract<39:32>(v2980)
  t289 = extract<31:24>(v2980)
  t290 = extract<23:16>(v2980)
  t291 = extract<15:8>(v2980)
  t292 = extract<63:56>(v2993)
  t293 = extract<55:48>(v2993)
  t294 = extract<47:40>(v2993)
  t295 = extract<39:32>(v2993)
  t296 = extract<31:24>(v2993)
  t297 = extract<23:16>(v2993)
  t298 = extract<15:8>(v2993)
  t299 = extract<63:56>(v3006)
  t300 = extract<55:48>(v3006)
  t301 = extract<47:40>(v3006)
  t302 = extract<39:32>(v3006)
  t303 = extract<31:24>(v3006)
  t304 = extract<23:16>(v3006)
  t305 = extract<15:8>(v3006)
  t306 = extract<63:56>(v3032)
  t307 = extract<55:48>(v3032)
  t308 = extract<47:40>(v3032)
  t309 = extract<39:32>(v3032)
  t310 = extract<31:24>(v3032)
  t311 = extract<23:16>(v3032)
  t312 = extract<15:8>(v3032)
  t313 = extract<63:56>(v3045)
  t314 = extract<55:48>(v3045)
  t315 = extract<47:40>(v3045)
  t316 = extract<39:32>(v3045)
  t317 = extract<31:24>(v3045)
  t318 = extract<23:16>(v3045)
  t319 = extract<15:8>(v3045)
  t320 = extract<63:56>(v3071)
  t321 = extract<55:48>(v3071)
  t322 = extract<47:40>(v3071)
  t323 = extract<39:32>(v3071)
  t324 = extract<31:24>(v3071)
  t325 = extract<23:16>(v3071)
  t326 = extract<15:8>(v3071)
  t327 = extract<63:56>(v4517)
  t328 = extract<55:48>(v4517)
  t329 = extract<47:40>(v4517)
  t330 = extract<39:32>(v4517)
  t331 = extract<31:24>(v4517)
  t332 = extract<23:16>(v4517)
  t333 = extract<15:8>(v4517)
  t334 = extract<63:56>(v5662)
  t335 = extract<55:48>(v5662)
  t336 = extract<47:40>(v5662)
  t337 = extract<39:32>(v5662)
  t338 = extract<31:24>(v5662)
  t339 = extract<23:16>(v5662)
  t340 = extract<15:8>(v5662)
  t341 = extract<63:56>(v5829)
  t342 = extract<55:48>(v5829)
  t343 = extract<47:40>(v5829)
  t344 = extract<39:32>(v5829)
  t345 = extract<31:24>(v5829)
  t346 = extract<23:16>(v5829)
  t347 = extract<15:8>(v5829)
  t348 = extract<63:56>(v6136)
  t349 = extract<55:48>(v6136)
  t350 = extract<47:40>(v6136)
  t351 = extract<39:32>(v6136)
  t352 = extract<31:24>(v6136)
  t353 = extract<23:16>(v6136)
  t354 = extract<15:8>(v6136)
  t355 = extract<63:56>(v6140)
  t356 = extract<55:48>(v6140)
  t357 = extract<47:40>(v6140)
  t358 = extract<39:32>(v6140)
  t359 = extract<31:24>(v6140)
  t360 = extract<23:16>(v6140)
  t361 = extract<15:8>(v6140)
  t362 = extract<63:56>(v6160)
  t363 = extract<55:48>(v6160)
  t364 = extract<47:40>(v6160)
  t365 = extract<39:32>(v6160)
  t366 = extract<31:24>(v6160)
  t367 = extract<23:16>(v6160)
  t368 = extract<15:8>(v6160)
  t369 = extract<63:56>(v6156)
  t370 = extract<55:48>(v6156)
  t371 = extract<47:40>(v6156)
  t372 = extract<39:32>(v6156)
  t373 = extract<31:24>(v6156)
  t374 = extract<23:16>(v6156)
  t375 = extract<15:8>(v6156)
  t376 = extract<63:56>(v6114)
  t377 = extract<55:48>(v6114)
  t378 = extract<47:40>(v6114)
  t379 = extract<39:32>(v6114)
  t380 = extract<31:24>(v6114)
  t381 = extract<23:16>(v6114)
  t382 = extract<15:8>(v6114)
  t383 = extract<63:56>(v6170)
  t384 = extract<55:48>(v6170)
  t385 = extract<47:40>(v6170)
  t386 = extract<39:32>(v6170)
  t387 = extract<31:24>(v6170)
  t388 = extract<23:16>(v6170)
  t389 = extract<15:8>(v6170)
  t390 = extract<63:56>(v6148)
  t391 = extract<55:48>(v6148)
  t392 = extract<47:40>(v6148)
  t393 = extract<39:32>(v6148)
  t394 = extract<31:24>(v6148)
  t395 = extract<23:16>(v6148)
  t396 = extract<15:8>(v6148)
  t397 = extract<63:56>(v6360)
  t398 = extract<55:48>(v6360)
  t399 = extract<47:40>(v6360)
  t400 = extract<39:32>(v6360)
  t401 = extract<31:24>(v6360)
  t402 = extract<23:16>(v6360)
  t403 = extract<15:8>(v6360)
  t404 = extract<63:56>(v6354)
  t405 = extract<55:48>(v6354)
  t406 = extract<47:40>(v6354)
  t407 = extract<39:32>(v6354)
  t408 = extract<31:24>(v6354)
  t409 = extract<23:16>(v6354)
  t410 = extract<15:8>(v6354)
  t411 = extract<63:56>(v6375)
  t412 = extract<55:48>(v6375)
  t413 = extract<47:40>(v6375)
  t414 = extract<39:32>(v6375)
  t415 = extract<31:24>(v6375)
  t416 = extract<23:16>(v6375)
  t417 = extract<15:8>(v6375)
  t418 = extract<63:56>(v6372)
  t419 = extract<55:48>(v6372)
  t420 = extract<47:40>(v6372)
  t421 = extract<39:32>(v6372)
  t422 = extract<31:24>(v6372)
  t423 = extract<23:16>(v6372)
  t424 = extract<15:8>(v6372)
  t425 = extract<63:56>(v6567)
  t426 = extract<55:48>(v6567)
  t427 = extract<47:40>(v6567)
  t428 = extract<39:32>(v6567)
  t429 = extract<31:24>(v6567)
  t430 = extract<23:16>(v6567)
  t431 = extract<15:8>(v6567)
  t432 = extract<63:56>(v6363)
  t433 = extract<55:48>(v6363)
  t434 = extract<47:40>(v6363)
  t435 = extract<39:32>(v6363)
  t436 = extract<31:24>(v6363)
  t437 = extract<23:16>(v6363)
  t438 = extract<15:8>(v6363)
  t439 = extract<63:56>(v6369)
  t440 = extract<55:48>(v6369)
  t441 = extract<47:40>(v6369)
  t442 = extract<39:32>(v6369)
  t443 = extract<31:24>(v6369)
  t444 = extract<23:16>(v6369)
  t445 = extract<15:8>(v6369)
  t446 = extract<63:56>(v6357)
  t447 = extract<55:48>(v6357)
  t448 = extract<47:40>(v6357)
  t449 = extract<39:32>(v6357)
  t450 = extract<31:24>(v6357)
  t451 = extract<23:16>(v6357)
  t452 = extract<15:8>(v6357)
  t453 = extract<63:56>(v7300)
  t454 = extract<55:48>(v7300)
  t455 = extract<47:40>(v7300)
  t456 = extract<39:32>(v7300)
  t457 = extract<31:24>(v7300)
  t458 = extract<23:16>(v7300)
  t459 = extract<15:8>(v7300)
  t460 = extract<63:56>(v7326)
  t461 = extract<55:48>(v7326)
  t462 = extract<47:40>(v7326)
  t463 = extract<39:32>(v7326)
  t464 = extract<31:24>(v7326)
  t465 = extract<23:16>(v7326)
  t466 = extract<15:8>(v7326)
  t467 = extract<63:56>(v7352)
  t468 = extract<55:48>(v7352)
  t469 = extract<47:40>(v7352)
  t470 = extract<39:32>(v7352)
  t471 = extract<31:24>(v7352)
  t472 = extract<23:16>(v7352)
  t473 = extract<15:8>(v7352)
  t474 = extract<63:56>(v7365)
  t475 = extract<55:48>(v7365)
  t476 = extract<47:40>(v7365)
  t477 = extract<39:32>(v7365)
  t478 = extract<31:24>(v7365)
  t479 = extract<23:16>(v7365)
  t480 = extract<15:8>(v7365)
  t481 = extract<63:56>(v7391)
  t482 = extract<55:48>(v7391)
  t483 = extract<47:40>(v7391)
  t484 = extract<39:32>(v7391)
  t485 = extract<31:24>(v7391)
  t486 = extract<23:16>(v7391)
  t487 = extract<15:8>(v7391)
  t488 = (0x1 & extract<31:0>(v8636))
  t489 = extract<63:56>(v8641)
  t490 = extract<55:48>(v8641)
  t491 = extract<47:40>(v8641)
  t492 = extract<39:32>(v8641)
  t493 = extract<31:24>(v8640)
  t494 = extract<23:16>(v8640)
  t495 = extract<15:8>(v8640)
  t496 = extract<63:56>(v8767)
  t497 = extract<55:48>(v8767)
  t498 = extract<47:40>(v8767)
  t499 = extract<39:32>(v8767)
  t500 = extract<31:24>(v8767)
  t501 = extract<23:16>(v8767)
  t502 = extract<15:8>(v8767)
  t503 = extract<63:56>(v8838)
  t504 = extract<55:48>(v8838)
  t505 = extract<47:40>(v8838)
  t506 = extract<39:32>(v8838)
  t507 = extract<31:24>(v8838)
  t508 = extract<23:16>(v8838)
  t509 = extract<15:8>(v8838)
  t510 = extract<63:56>(v9388)
  t511 = extract<55:48>(v9388)
  t512 = extract<47:40>(v9388)
  t513 = extract<39:32>(v9388)
  t514 = extract<31:24>(v9388)
  t515 = extract<23:16>(v9388)
  t516 = extract<15:8>(v9388)
  t517 = extract<63:56>(v9621)
  t518 = extract<55:48>(v9621)
  t519 = extract<47:40>(v9621)
  t520 = extract<39:32>(v9621)
  t521 = extract<31:24>(v9621)
  t522 = extract<23:16>(v9621)
  t523 = extract<15:8>(v9621)
  t524 = extract<63:56>(v9652)
  t525 = extract<55:48>(v9652)
  t526 = extract<47:40>(v9652)
  t527 = extract<39:32>(v9652)
  t528 = extract<31:24>(v9652)
  t529 = extract<23:16>(v9652)
  t530 = extract<15:8>(v9652)
  t531 = extract<63:56>(v9692)
  t532 = extract<55:48>(v9692)
  t533 = extract<47:40>(v9692)
  t534 = extract<39:32>(v9692)
  t535 = extract<31:24>(v9692)
  t536 = extract<23:16>(v9692)
  t537 = extract<15:8>(v9692)
  t538 = extract<63:56>(v9925)
  t539 = extract<55:48>(v9925)
  t540 = extract<47:40>(v9925)
  t541 = extract<39:32>(v9925)
  t542 = extract<31:24>(v9925)
  t543 = extract<23:16>(v9925)
  t544 = extract<15:8>(v9925)
  t545 = extract<63:56>(v9993)
  t546 = extract<55:48>(v9993)
  t547 = extract<47:40>(v9993)
  t548 = extract<39:32>(v9993)
  t549 = extract<31:24>(v9993)
  t550 = extract<23:16>(v9993)
  t551 = extract<15:8>(v9993)
  t552 = extract<63:56>(v9983)
  t553 = extract<55:48>(v9983)
  t554 = extract<47:40>(v9983)
  t555 = extract<39:32>(v9983)
  t556 = extract<31:24>(v9983)
  t557 = extract<23:16>(v9983)
  t558 = extract<15:8>(v9983)
  t559 = extract<63:56>(v10061)
  t560 = extract<55:48>(v10061)
  t561 = extract<47:40>(v10061)
  t562 = extract<39:32>(v10061)
  t563 = extract<31:24>(v10061)
  t564 = extract<23:16>(v10061)
  t565 = extract<15:8>(v10061)
  t566 = extract<63:56>(v10150)
  t567 = extract<55:48>(v10150)
  t568 = extract<47:40>(v10150)
  t569 = extract<39:32>(v10150)
  t570 = extract<31:24>(v10150)
  t571 = extract<23:16>(v10150)
  t572 = extract<15:8>(v10150)
  t573 = extract<63:56>(v10322)
  t574 = extract<55:48>(v10322)
  t575 = extract<47:40>(v10322)
  t576 = extract<39:32>(v10322)
  t577 = extract<31:24>(v10322)
  t578 = extract<23:16>(v10322)
  t579 = extract<15:8>(v10322)
  t580 = extract<63:56>(v10457)
  t581 = extract<55:48>(v10457)
  t582 = extract<47:40>(v10457)
  t583 = extract<39:32>(v10457)
  t584 = extract<31:24>(v10457)
  t585 = extract<23:16>(v10457)
  t586 = extract<15:8>(v10457)
  t587 = extract<63:56>(v10461)
  t588 = extract<55:48>(v10461)
  t589 = extract<47:40>(v10461)
  t590 = extract<39:32>(v10461)
  t591 = extract<31:24>(v10461)
  t592 = extract<23:16>(v10461)
  t593 = extract<15:8>(v10461)
  t594 = extract<63:56>(v10477)
  t595 = extract<55:48>(v10477)
  t596 = extract<47:40>(v10477)
  t597 = extract<39:32>(v10477)
  t598 = extract<31:24>(v10477)
  t599 = extract<23:16>(v10477)
  t600 = extract<15:8>(v10477)
  t601 = extract<63:56>(v10435)
  t602 = extract<55:48>(v10435)
  t603 = extract<47:40>(v10435)
  t604 = extract<39:32>(v10435)
  t605 = extract<31:24>(v10435)
  t606 = extract<23:16>(v10435)
  t607 = extract<15:8>(v10435)
  t608 = extract<63:56>(v10491)
  t609 = extract<55:48>(v10491)
  t610 = extract<47:40>(v10491)
  t611 = extract<39:32>(v10491)
  t612 = extract<31:24>(v10491)
  t613 = extract<23:16>(v10491)
  t614 = extract<15:8>(v10491)
  t615 = extract<63:56>(v10469)
  t616 = extract<55:48>(v10469)
  t617 = extract<47:40>(v10469)
  t618 = extract<39:32>(v10469)
  t619 = extract<31:24>(v10469)
  t620 = extract<23:16>(v10469)
  t621 = extract<15:8>(v10469)
  t622 = (extract<31:0>(v10641) * 0x3c)
  t623 = extract<63:56>(v10743)
  t624 = extract<55:48>(v10743)
  t625 = extract<47:40>(v10743)
  t626 = extract<39:32>(v10743)
  t627 = extract<31:24>(v10743)
  t628 = extract<23:16>(v10743)
  t629 = extract<15:8>(v10743)
  t630 = extract<7:0>(v10756)
  t631 = (0x2 * extract<7:0>(v10756))
  t632 = (0x3 * extract<7:0>(v10756))
  t633 = (0x4 * extract<7:0>(v10756))
  t634 = (0x5 * extract<7:0>(v10756))
  t635 = (0x6 * extract<7:0>(v10756))
  t636 = (0x7 * extract<7:0>(v10756))
  t637 = (0x8 * extract<7:0>(v10756))
  t638 = (0x9 * extract<7:0>(v10756))
  t639 = (0xa * extract<7:0>(v10756))
  t640 = (0xb * extract<7:0>(v10756))
  t641 = (0xc * extract<7:0>(v10756))
  t642 = (0xd * extract<7:0>(v10756))
  t643 = (0xe * extract<7:0>(v10756))
  t644 = (0xf * extract<7:0>(v10756))
  t645 = (0x10 * extract<7:0>(v10756))
  t646 = (0x11 * extract<7:0>(v10756))
  t647 = (0x12 * extract<7:0>(v10756))
  t648 = (0x13 * extract<7:0>(v10756))
  t649 = (0x14 * extract<7:0>(v10756))
  t650 = (0x15 * extract<7:0>(v10756))
  t651 = (0x16 * extract<7:0>(v10756))
  t652 = (0x17 * extract<7:0>(v10756))
  t653 = (0x18 * extract<7:0>(v10756))
  t654 = (0x19 * extract<7:0>(v10756))
  t655 = (0x1a * extract<7:0>(v10756))
  t656 = (0x1b * extract<7:0>(v10756))
  t657 = (0x1c * extract<7:0>(v10756))
  t658 = (0x1d * extract<7:0>(v10756))
  t659 = (0x1e * extract<7:0>(v10756))
  t660 = (0x1f * extract<7:0>(v10756))
  t661 = (0x20 * extract<7:0>(v10756))
  t662 = (0x21 * extract<7:0>(v10756))
  t663 = (0x22 * extract<7:0>(v10756))
  t664 = (0x23 * extract<7:0>(v10756))
  t665 = (0x24 * extract<7:0>(v10756))
  t666 = (0x25 * extract<7:0>(v10756))
  t667 = (0x26 * extract<7:0>(v10756))
  t668 = (0x27 * extract<7:0>(v10756))
  t669 = (0x28 * extract<7:0>(v10756))
  t670 = (0x29 * extract<7:0>(v10756))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180192944: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810da3a1: mov rbp, rsp
    rbp = v2809;

    // 0x1810da3ab: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810da3b3: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x1810da3b8: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1810da3c4: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1810da3d0: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1810da3dc: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v2770;

    // 0x1810da403: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1810da415: mov rdi, r10
    rdi = v2919;

    // 0x1810da428: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x1810da43b: add rsi, r9
    rsi = v2964;

    // 0x1810da43e: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1810da44d: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x1810da45c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1810da477: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1810da486: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x1810da492: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1810da49e: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1810da4ad: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1810da4b9: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2742;

    // 0x1810da502: add r9, rsi
    r9 = v3143;

    // 0x1810da50f: mov r10, rbx
    r10 = v3114;

    // 0x1810da512: xor rbx, rsi
    rbx = v3163;

    // 0x1810da519: mov rcx, rbx
    rcx = v3174;

    // 0x1810da520: mov rax, rbx
    rax = v3174;

    // 0x1810da534: mov r15, r10
    r15 = v3165;

    // 0x1810da537: mov r13, r10
    r13 = v3165;

    // 0x1810da53a: xor r15, r14
    r15 = v3203;

    // 0x1810da541: mov rcx, r15
    rcx = v3216;

    // 0x1810da548: mov r10, r15
    r10 = v3216;

    // 0x1810da54f: shr r10, cl
    r10 = v3231;

    // 0x1810da56a: mov r14, r13
    r14 = v3207;

    // 0x1810da56d: xor r14, rbx
    r14 = v3267;

    // 0x1810da574: mov rcx, r14
    rcx = v3278;

    // 0x1810da57b: mov rsi, r14
    rsi = v3278;

    // 0x1810da599: mov r14, r13
    r14 = v3207;

    // 0x1810da5a3: xor r14, rbx
    r14 = v3325;

    // 0x1810da5aa: mov rcx, r14
    rcx = v3347;

    // 0x1810da5b1: mov r15, r14
    r15 = v3347;

    // 0x1810da605: mov r15, r13
    r15 = v3207;

    // 0x1810da608: xor r15, r14
    r15 = v3456;

    // 0x1810da60f: mov rcx, r15
    rcx = v3467;

    // 0x1810da61d: mov r12, r15
    r12 = v3467;

    // 0x1810da624: shr r12, cl
    r12 = v3493;

    // 0x1810da666: sub rcx, rsi
    rcx = v3581;

    // 0x1810da691: mov rax, qword ptr [rbp - 0x20]
    rax = v3058;

    // 0x1810da695: mov r14, rax
    r14 = v3638;

    // 0x1810da698: xor r14, rbx
    r14 = v3636;

    // 0x1810da69f: mov rcx, r14
    rcx = v3649;

    // 0x1810da6a6: mov r10, r14
    r10 = v3649;

    // 0x1810da6ad: shr r10, cl
    r10 = v3664;

    // 0x1810da6ba: mov r12, rax
    r12 = v3638;

    // 0x1810da6bd: xor r12, r15
    r12 = v3678;

    // 0x1810da6c4: mov rcx, r12
    rcx = v3689;

    // 0x1810da6cb: mov r13, r12
    r13 = v3689;

    // 0x1810da6fd: mov r15, rax
    r15 = v3638;

    // 0x1810da700: xor r15, r14
    r15 = v3756;

    // 0x1810da707: mov rcx, r15
    rcx = v3767;

    // 0x1810da70e: mov r12, r15
    r12 = v3767;

    // 0x1810da739: mov r12, rax
    r12 = v3638;

    // 0x1810da73c: xor r12, r15
    r12 = v3823;

    // 0x1810da743: mov rcx, r12
    rcx = v3834;

    // 0x1810da74a: mov r13, r12
    r13 = v3834;

    // 0x1810da771: mov r13, r11
    r13 = v2885;

    // 0x1810da774: mov r11, qword ptr [rbp - 0x18]
    r11 = v3623;

    // 0x1810da7a2: mov r14, r8
    r14 = v2844;

    // 0x1810da7a5: xor r14, rdx
    r14 = t1;

    // 0x1810da7a8: imul r14, rdx
    r14 = t2;

    // 0x1810da7ac: mov rcx, r14
    rcx = v3973;

    // 0x1810da7af: shr rcx, 0x3c
    rcx = t3;

    // 0x1810da7b3: mov rdi, r14
    rdi = v3973;

    // 0x1810da7b6: shr rdi, 0x20
    rdi = t4;

    // 0x1810da7ba: shr rdi, cl
    rdi = t5;

    // 0x1810da7c3: mov r12, qword ptr [rbp - 8]
    r12 = v3591;

    // 0x1810da7c7: add r12, rsi
    r12 = v3557;

    // 0x1810da7ca: xor rdi, r14
    rdi = t6;

    // 0x1810da7cd: imul rdi, rdx
    rdi = t7;

    // 0x1810da7db: mov rbx, r8
    rbx = v2844;

    // 0x1810da7de: xor rbx, rsi
    rbx = t8;

    // 0x1810da7e1: imul rbx, rsi
    rbx = t9;

    // 0x1810da7e5: mov rcx, rbx
    rcx = v4052;

    // 0x1810da7e8: shr rcx, 0x3c
    rcx = t10;

    // 0x1810da7ec: mov rdx, rbx
    rdx = v4052;

    // 0x1810da7ef: shr rdx, 0x20
    rdx = t11;

    // 0x1810da7f3: shr rdx, cl
    rdx = t12;

    // 0x1810da7f6: xor rdx, rbx
    rdx = t13;

    // 0x1810da7f9: imul rdx, rsi
    rdx = t14;

    // 0x1810da7fd: xor rdi, rdx
    rdi = t15;

    // 0x1810da80a: mov rbx, r8
    rbx = v2844;

    // 0x1810da80d: xor rbx, rsi
    rbx = t16;

    // 0x1810da810: imul rbx, rsi
    rbx = t17;

    // 0x1810da814: mov rcx, rbx
    rcx = v4110;

    // 0x1810da817: shr rcx, 0x3c
    rcx = t18;

    // 0x1810da81b: mov r14, rbx
    r14 = v4110;

    // 0x1810da81e: shr r14, 0x20
    r14 = t19;

    // 0x1810da822: shr r14, cl
    r14 = t20;

    // 0x1810da82f: xor rcx, rdi
    rcx = t21;

    // 0x1810da832: xor r14, rbx
    r14 = t22;

    // 0x1810da835: imul r14, rsi
    r14 = t23;

    // 0x1810da839: xor r14, rdx
    r14 = t24;

    // 0x1810da846: xor rsi, r14
    rsi = t25;

    // 0x1810da849: or rsi, rcx
    rsi = t26;

    // 0x1810da856: mov rbx, r8
    rbx = v2844;

    // 0x1810da859: xor rbx, rdi
    rbx = t27;

    // 0x1810da85c: imul rbx, rdi
    rbx = t28;

    // 0x1810da860: mov rcx, rbx
    rcx = v4193;

    // 0x1810da863: shr rcx, 0x3c
    rcx = t29;

    // 0x1810da867: mov r14, rbx
    r14 = v4193;

    // 0x1810da86a: shr r14, 0x20
    r14 = t30;

    // 0x1810da86e: shr r14, cl
    r14 = t31;

    // 0x1810da871: xor r14, rbx
    r14 = t32;

    // 0x1810da874: imul r14, rdi
    r14 = t33;

    // 0x1810da878: xor r14, rdx
    r14 = t34;

    // 0x1810da885: xor rcx, r14
    rcx = t35;

    // 0x1810da890: or rax, rdi
    rax = v4249;

    // 0x1810da8a1: sub r10, r12
    r10 = v4280;

    // 0x1810da8b1: or rcx, rsi
    rcx = t36;

    // 0x1810da8b4: sete dil
    rdi = t37;

    // 0x1810da8b8: mov rbx, r11
    rbx = v3901;

    // 0x1810da8cb: xor r8, rdi
    r8 = t38;

    // 0x1810da8ce: imul r8, rdi
    r8 = t39;

    // 0x1810da8d2: mov rcx, r8
    rcx = v4347;

    // 0x1810da8d5: shr rcx, 0x3c
    rcx = t40;

    // 0x1810da8d9: mov rsi, r8
    rsi = v4347;

    // 0x1810da8dc: shr rsi, 0x20
    rsi = t41;

    // 0x1810da8e0: shr rsi, cl
    rsi = t42;

    // 0x1810da8e3: xor rsi, r8
    rsi = t43;

    // 0x1810da8e6: imul rsi, rdi
    rsi = t44;

    // 0x1810da8ea: xor rsi, rdx
    rsi = t45;

    // 0x1810da8ed: mov rax, rsi
    rax = v4387;

    // 0x1810da8f0: sub rax, r12
    rax = v4394;

    // 0x1810da8f7: sub rax, r10
    rax = v4396;

    // 0x1810da8fa: mov r11, r10
    r11 = v4298;

    // 0x1810da90b: add r10, rax
    r10 = t46;

    // 0x1810da930: mov r15, qword ptr [rbp - 0x20]
    r15 = v3058;

    // 0x1810da934: mov rbx, r15
    rbx = v4475;

    // 0x1810da937: xor rbx, rdi
    rbx = v4473;

    // 0x1810da93e: mov rcx, rbx
    rcx = v4486;

    // 0x1810da945: mov rdx, rbx
    rdx = v4486;

    // 0x1810da959: mov r8, qword ptr [rbp - 0x28]
    r8 = v3006;

    // 0x1810da972: mov rbx, r15
    rbx = v4475;

    // 0x1810da975: xor rbx, rdi
    rbx = v4541;

    // 0x1810da97c: mov rcx, rbx
    rcx = v4552;

    // 0x1810da983: mov r9, rbx
    r9 = v4552;

    // 0x1810da9a1: mov rbx, r15
    rbx = v4475;

    // 0x1810da9a4: xor rbx, rdi
    rbx = v4599;

    // 0x1810da9ab: mov rcx, rbx
    rcx = v4610;

    // 0x1810da9b2: mov r14, rbx
    r14 = v4610;

    // 0x1810da9f2: add rdx, r12
    rdx = v4022;

    // 0x1810da9ff: sub rdi, rdx
    rdi = v4705;

    // 0x1810daa17: mov rbx, r15
    rbx = v4475;

    // 0x1810daa1a: mov r11, r15
    r11 = v4475;

    // 0x1810daa1d: xor rbx, r8
    rbx = v4728;

    // 0x1810daa24: mov rcx, rbx
    rcx = v4741;

    // 0x1810daa2b: mov r14, rbx
    r14 = v4741;

    // 0x1810daa56: mov rax, r11
    rax = v4732;

    // 0x1810daa59: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3084;

    // 0x1810daa60: mov r12, qword ptr [rbp - 0x98]
    r12 = v3926;

    // 0x1810daa6b: add rax, rcx
    rax = v4816;

    // 0x1810daa7c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3539;

    // 0x1810daa80: mov r13, rbx
    r13 = v4846;

    // 0x1810daaa7: sub rcx, r11
    rcx = v4842;

    // 0x1810daab9: add r13, r11
    r13 = v4732;

    // 0x1810daaca: xor r11, rax
    r11 = v4930;

    // 0x1810daad1: mov rcx, r11
    rcx = v4939;

    // 0x1810daad8: mov r8, r11
    r8 = v4939;

    // 0x1810daaf3: sub r8, qword ptr [rbp - 8]
    r8 = v4988;

    // 0x1810daaf7: sub r8, qword ptr [rbp - 0x38]
    r8 = v4995;

    // 0x1810daafb: sub r8, qword ptr [rbp - 0x30]
    r8 = v5003;

    // 0x1810daaff: sub r8, rdi
    r8 = v5011;

    // 0x1810dab0f: add rdx, qword ptr [rbp - 0x78]
    rdx = v2831;

    // 0x1810dab13: add rdx, rdi
    rdx = v5037;

    // 0x1810dab27: add rcx, rax
    rcx = v5055;

    // 0x1810dab38: mov rax, qword ptr [rbp - 0x58]
    rax = v3412;

    // 0x1810dab3f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3563;

    // 0x1810dab4a: add r14, rax
    r14 = v5088;

    // 0x1810dab5f: mov rdi, rcx
    rdi = v5122;

    // 0x1810dab73: sub rdx, rcx
    rdx = v5141;

    // 0x1810dab76: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4249;

    // 0x1810dab82: sub rsi, r14
    rsi = t47;

    // 0x1810dab85: sub rsi, rdi
    rsi = v5174;

    // 0x1810dab88: sub rsi, rdx
    rsi = v5182;

    // 0x1810dab95: add rax, rsi
    rax = t48;

    // 0x1810dab98: mov rsi, rax
    rsi = v5200;

    // 0x1810dab9b: mov rax, rbx
    rax = v4846;

    // 0x1810dab9e: mov r11, rbx
    r11 = v4846;

    // 0x1810daba1: mov rdi, rbx
    rdi = v4846;

    // 0x1810dabce: lea r10, [rax + r9]
    r10 = v5239;

    // 0x1810dabd6: sub rax, r10
    rax = v5218;

    // 0x1810dabd9: mov rdi, rdx
    rdi = v5222;

    // 0x1810dabdc: add rdi, rax
    rdi = v5255;

    // 0x1810dabe8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4682;

    // 0x1810dabef: mov r13, rdx
    r13 = v5280;

    // 0x1810dabf2: or r13, rcx
    r13 = v5157;

    // 0x1810dabf5: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4320;

    // 0x1810dabf9: or r13, rbx
    r13 = v5291;

    // 0x1810dac04: sub rax, rdi
    rax = v5247;

    // 0x1810dac07: add r9, rax
    r9 = v5239;

    // 0x1810dac12: or rbx, rcx
    rbx = v5157;

    // 0x1810dac15: sub rax, r9
    rax = v5315;

    // 0x1810dac22: add rcx, rax
    rcx = v5361;

    // 0x1810dac2d: sub rax, rcx
    rax = v5353;

    // 0x1810dac3a: add rcx, rax
    rcx = v5394;

    // 0x1810dac3d: or r13, r15
    r13 = v4970;

    // 0x1810dac48: or r15, rdx
    r15 = v5280;

    // 0x1810dac4b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2947;

    // 0x1810dac4f: mov rax, rcx
    rax = v5433;

    // 0x1810dac52: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3097;

    // 0x1810dac59: sub rax, rdx
    rax = t49;

    // 0x1810dac60: add rax, rdx
    rax = v5437;

    // 0x1810dac63: mov r12, qword ptr [rbp - 0x70]
    r12 = v3045;

    // 0x1810dac9c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2846;

    // 0x1810daca3: mov rax, qword ptr [rbp - 0xc0]
    rax = v3032;

    // 0x1810dacaa: sub rdi, rax
    rdi = t50;

    // 0x1810dacad: sub rdx, r12
    rdx = t51;

    // 0x1810dacb0: add r9, rdx
    r9 = t52;

    // 0x1810dacb7: mov r12, qword ptr [rbp - 0x10]
    r12 = v4877;

    // 0x1810dacbb: add r12, qword ptr [rbp - 0x28]
    r12 = v5526;

    // 0x1810dacc7: mov r12, qword ptr [rbp - 0x60]
    r12 = v4002;

    // 0x1810daccb: or r8, r12
    r8 = v5551;

    // 0x1810dacce: add rsi, rdx
    rsi = t53;

    // 0x1810dacd1: sub rsi, r9
    rsi = v5560;

    // 0x1810dacd8: add rcx, rdx
    rcx = t54;

    // 0x1810dacdb: sub rcx, r9
    rcx = v5580;

    // 0x1810dacde: sub rcx, rsi
    rcx = v5588;

    // 0x1810dace9: or rbx, r8
    rbx = v5553;

    // 0x1810dacf0: mov rcx, rax
    rcx = v5496;

    // 0x1810dacf3: mov rax, qword ptr [rbp - 0xc8]
    rax = v2980;

    // 0x1810dacfa: sub rax, rcx
    rax = t55;

    // 0x1810dacfd: sub rax, rdi
    rax = v5634;

    // 0x1810dad00: add rdi, rcx
    rdi = v5630;

    // 0x1810dad07: add rax, rdi
    rax = v5650;

    // 0x1810dad0a: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1810dad11: mov rdi, qword ptr [rbp - 8]
    rdi = v5067;

    // 0x1810dad1e: mov rax, qword ptr [rbp - 0xf0]
    rax = v2872;

    // 0x1810dad25: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3207;

    // 0x1810dad2c: sub rax, rdi
    rax = v5696;

    // 0x1810dad33: sub rcx, rdi
    rcx = v5630;

    // 0x1810dad36: sub rcx, rax
    rcx = v5712;

    // 0x1810dad3d: add rcx, rax
    rcx = v5708;

    // 0x1810dad40: add rcx, rdi
    rcx = v5698;

    // 0x1810dad48: add rdx, qword ptr [rbp - 0xd0]
    rdx = t56;

    // 0x1810dad4f: sub rdx, r9
    rdx = v5759;

    // 0x1810dad52: sub rdx, rsi
    rdx = v5767;

    // 0x1810dad55: mov rax, qword ptr [rbp - 0x68]
    rax = v5604;

    // 0x1810dad59: sub rdx, rax
    rdx = v5775;

    // 0x1810dad60: add r11, qword ptr [rbp - 0x70]
    r11 = v3045;

    // 0x1810dad64: add r11, r9
    r11 = v5797;

    // 0x1810dad67: add r11, rsi
    r11 = v5805;

    // 0x1810dad6a: add r11, rax
    r11 = v5813;

    // 0x1810dad6d: add r11, rdx
    r11 = v5821;

    // 0x1810dad78: mov rax, qword ptr [rbp - 0xe0]
    rax = v2993;

    // 0x1810dad7f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3019;

    // 0x1810dad86: sub rax, rcx
    rax = t57;

    // 0x1810dad89: or r8, r13
    r8 = v5404;

    // 0x1810dad90: add r8, rcx
    r8 = v5850;

    // 0x1810dad9b: mov rax, qword ptr [rbp - 0x28]
    rax = v4856;

    // 0x1810dad9f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5536;

    // 0x1810dada3: sub rax, rsi
    rax = v5890;

    // 0x1810dada6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4896;

    // 0x1810dadad: add rcx, rax
    rcx = v5894;

    // 0x1810dadb5: sub rax, rcx
    rax = v5894;

    // 0x1810dadb8: mov rdx, rcx
    rdx = v5912;

    // 0x1810dadbf: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4911;

    // 0x1810dadc3: add rcx, rsi
    rcx = v5892;

    // 0x1810dadc6: add rcx, rdx
    rcx = v5924;

    // 0x1810dadc9: add rcx, rax
    rcx = v5926;

    // 0x1810dadd8: add r14, qword ptr [rbp - 0x20]
    r14 = v5967;

    // 0x1810daddc: add r14, qword ptr [rbp - 0x58]
    r14 = v5975;

    // 0x1810daded: add rax, qword ptr [rbp - 0x38]
    rax = v5993;

    // 0x1810dadf9: mov rax, qword ptr [rbp - 0x50]
    rax = v5224;

    // 0x1810dadfd: add rax, qword ptr [rbp - 0xf8]
    rax = v2859;

    // 0x1810dae04: add r10, rax
    r10 = v6022;

    // 0x1810dae07: add r10, qword ptr [rbp - 0x48]
    r10 = v6030;

    // 0x1810dae0b: add r10, qword ptr [rbp - 0x30]
    r10 = v6038;

    // 0x1810dae0f: add r10, qword ptr [rbp - 0x18]
    r10 = v6046;

    // 0x1810dae13: add r10, qword ptr [rbp - 0x40]
    r10 = v6054;

    // 0x1810dae2f: pop rbp
    rbp = v2057;

    // 0x1803c54e5: mov rsp, r12
    rsp = v5670;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5662;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5740;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5829;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5871;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5948;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180019c50: mov r15, r8
    r15 = v6120;

    // 0x180019c53: mov rbp, rdx
    rbp = v6130;

    // 0x180019c56: mov rsi, rcx
    rsi = v6128;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4517;

    // 0x180019c6b: mov rdi, r9
    rdi = v6142;

    // 0x180019c72: mov r8, rdi
    r8 = v6308;

    // 0x180019c79: mov rcx, rdi
    rcx = v6308;

    // 0x180019e8d: pop rbx
    rbx = v6148;

    // 0x180019e8e: pop rbp
    rbp = v6170;

    // 0x180019e8f: pop rdi
    rdi = v6114;

    // 0x180019e90: pop rsi
    rsi = v6156;

    // 0x180019e91: pop r12
    r12 = v6150;

    // 0x180019e93: pop r13
    r13 = v6160;

    // 0x180019e95: pop r14
    r14 = v6140;

    // 0x180019e97: pop r15
    r15 = v6136;

    // 0x180390143: pop rax
    rax = v6168;

    // 0x18039025e: pop rbx
    rbx = v6354;

    // 0x18039025f: pop rax
    rax = v6443;

    // 0x1803901b4: pop rax
    rax = v6570;

    // 0x1801de79b: mov rax, qword ptr [r12]
    rax = v6997;

    // 0x1810da3a1: mov rbp, rsp
    rbp = v7129;

    // 0x1810da3ab: mov rax, qword ptr [r12]
    rax = v7030;

    // 0x1810da3b3: mov r8, qword ptr [r12 + 8]
    r8 = v6360;

    // 0x1810da3b8: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6330;

    // 0x1810da3c4: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6554;

    // 0x1810da3d0: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6323;

    // 0x1810da3dc: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v7090;

    // 0x1810da403: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v6718;

    // 0x1810da415: mov rdi, r10
    rdi = v7239;

    // 0x1810da428: mov rdi, qword ptr [r12 + 0x80]
    rdi = v6304;

    // 0x1810da434: imul r9, rdx
    r9 = v7259;

    // 0x1810da43e: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v6372;

    // 0x1810da44d: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v6142;

    // 0x1810da45c: mov rax, qword ptr [r12 + 0xf0]
    rax = v6567;

    // 0x1810da468: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v6366;

    // 0x1810da477: mov rdi, qword ptr [r12 + 0x120]
    rdi = v6363;

    // 0x1810da486: mov rdi, qword ptr [r12 + 0x138]
    rdi = v6369;

    // 0x1810da492: mov rax, qword ptr [r12 + 0x170]
    rax = v6731;

    // 0x1810da49e: mov rdi, qword ptr [r12 + 0x178]
    rdi = v6357;

    // 0x1810da4ad: mov rax, qword ptr [r12 + 0x198]
    rax = v7049;

    // 0x1810da4b9: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v7062;

    // 0x1810da4fe: imul rsi, rdx
    rsi = v7455;

    // 0x1810da50f: mov r10, rbx
    r10 = v7434;

    // 0x1810da512: xor rbx, rsi
    rbx = v7483;

    // 0x1810da519: mov rcx, rbx
    rcx = v7494;

    // 0x1810da520: mov rax, rbx
    rax = v7494;

    // 0x1810da534: mov r15, r10
    r15 = v7485;

    // 0x1810da537: mov r13, r10
    r13 = v7485;

    // 0x1810da53a: xor r15, r14
    r15 = v7523;

    // 0x1810da541: mov rcx, r15
    rcx = v7536;

    // 0x1810da548: mov r10, r15
    r10 = v7536;

    // 0x1810da54f: shr r10, cl
    r10 = v7551;

    // 0x1810da56a: mov r14, r13
    r14 = v7527;

    // 0x1810da56d: xor r14, rbx
    r14 = v7587;

    // 0x1810da574: mov rcx, r14
    rcx = v7598;

    // 0x1810da57b: mov rsi, r14
    rsi = v7598;

    // 0x1810da599: mov r14, r13
    r14 = v7527;

    // 0x1810da5a3: xor r14, rbx
    r14 = v7645;

    // 0x1810da5aa: mov rcx, r14
    rcx = v7667;

    // 0x1810da5b1: mov r15, r14
    r15 = v7667;

    // 0x1810da605: mov r15, r13
    r15 = v7527;

    // 0x1810da608: xor r15, r14
    r15 = v7776;

    // 0x1810da60f: mov rcx, r15
    rcx = v7787;

    // 0x1810da61d: mov r12, r15
    r12 = v7787;

    // 0x1810da624: shr r12, cl
    r12 = v7813;

    // 0x1810da666: sub rcx, rsi
    rcx = v7901;

    // 0x1810da669: imul rcx, rax
    rcx = v7903;

    // 0x1810da691: mov rax, qword ptr [rbp - 0x20]
    rax = v7378;

    // 0x1810da695: mov r14, rax
    r14 = v7958;

    // 0x1810da698: xor r14, rbx
    r14 = v7956;

    // 0x1810da69f: mov rcx, r14
    rcx = v7969;

    // 0x1810da6a6: mov r10, r14
    r10 = v7969;

    // 0x1810da6ad: shr r10, cl
    r10 = v7984;

    // 0x1810da6ba: mov r12, rax
    r12 = v7958;

    // 0x1810da6bd: xor r12, r15
    r12 = v7998;

    // 0x1810da6c4: mov rcx, r12
    rcx = v8009;

    // 0x1810da6cb: mov r13, r12
    r13 = v8009;

    // 0x1810da6fd: mov r15, rax
    r15 = v7958;

    // 0x1810da700: xor r15, r14
    r15 = v8076;

    // 0x1810da707: mov rcx, r15
    rcx = v8087;

    // 0x1810da70e: mov r12, r15
    r12 = v8087;

    // 0x1810da739: mov r12, rax
    r12 = v7958;

    // 0x1810da73c: xor r12, r15
    r12 = v8143;

    // 0x1810da743: mov rcx, r12
    rcx = v8154;

    // 0x1810da74a: mov r13, r12
    r13 = v8154;

    // 0x1810da771: mov r13, r11
    r13 = v7205;

    // 0x1810da774: mov r11, qword ptr [rbp - 0x18]
    r11 = v7943;

    // 0x1810da7a2: mov r14, r8
    r14 = v7164;

    // 0x1810da7a5: xor r14, rdx
    r14 = t58;

    // 0x1810da7a8: imul r14, rdx
    r14 = t59;

    // 0x1810da7ac: mov rcx, r14
    rcx = v8293;

    // 0x1810da7af: shr rcx, 0x3c
    rcx = t60;

    // 0x1810da7b3: mov rdi, r14
    rdi = v8293;

    // 0x1810da7b6: shr rdi, 0x20
    rdi = t61;

    // 0x1810da7ba: shr rdi, cl
    rdi = t62;

    // 0x1810da7c3: mov r12, qword ptr [rbp - 8]
    r12 = v7911;

    // 0x1810da7c7: add r12, rsi
    r12 = v8340;

    // 0x1810da7ca: xor rdi, r14
    rdi = t63;

    // 0x1810da7cd: imul rdi, rdx
    rdi = t64;

    // 0x1810da7db: mov rbx, r8
    rbx = v7164;

    // 0x1810da7de: xor rbx, rsi
    rbx = t65;

    // 0x1810da7e1: imul rbx, rsi
    rbx = t66;

    // 0x1810da7e5: mov rcx, rbx
    rcx = v8372;

    // 0x1810da7e8: shr rcx, 0x3c
    rcx = t67;

    // 0x1810da7ec: mov rdx, rbx
    rdx = v8372;

    // 0x1810da7ef: shr rdx, 0x20
    rdx = t68;

    // 0x1810da7f3: shr rdx, cl
    rdx = t69;

    // 0x1810da7f6: xor rdx, rbx
    rdx = t70;

    // 0x1810da7f9: imul rdx, rsi
    rdx = t71;

    // 0x1810da7fd: xor rdi, rdx
    rdi = t72;

    // 0x1810da80a: mov rbx, r8
    rbx = v7164;

    // 0x1810da80d: xor rbx, rsi
    rbx = t73;

    // 0x1810da810: imul rbx, rsi
    rbx = t74;

    // 0x1810da814: mov rcx, rbx
    rcx = v8430;

    // 0x1810da817: shr rcx, 0x3c
    rcx = t75;

    // 0x1810da81b: mov r14, rbx
    r14 = v8430;

    // 0x1810da81e: shr r14, 0x20
    r14 = t76;

    // 0x1810da822: shr r14, cl
    r14 = t77;

    // 0x1810da82f: xor rcx, rdi
    rcx = t78;

    // 0x1810da832: xor r14, rbx
    r14 = t79;

    // 0x1810da835: imul r14, rsi
    r14 = t80;

    // 0x1810da839: xor r14, rdx
    r14 = t81;

    // 0x1810da846: xor rsi, r14
    rsi = t82;

    // 0x1810da849: or rsi, rcx
    rsi = t83;

    // 0x1810da856: mov rbx, r8
    rbx = v7164;

    // 0x1810da859: xor rbx, rdi
    rbx = t84;

    // 0x1810da85c: imul rbx, rdi
    rbx = t85;

    // 0x1810da860: mov rcx, rbx
    rcx = v8513;

    // 0x1810da863: shr rcx, 0x3c
    rcx = t86;

    // 0x1810da867: mov r14, rbx
    r14 = v8513;

    // 0x1810da86a: shr r14, 0x20
    r14 = t87;

    // 0x1810da86e: shr r14, cl
    r14 = t88;

    // 0x1810da871: xor r14, rbx
    r14 = t89;

    // 0x1810da874: imul r14, rdi
    r14 = t90;

    // 0x1810da878: xor r14, rdx
    r14 = t91;

    // 0x1810da885: xor rcx, r14
    rcx = t92;

    // 0x1810da890: or rax, rdi
    rax = v8322;

    // 0x1810da8ab: imul r10, rax
    r10 = v8610;

    // 0x1810da8b1: or rcx, rsi
    rcx = t93;

    // 0x1810da8b4: sete dil
    rdi = t94;

    // 0x1810da8b8: mov rbx, r11
    rbx = v8221;

    // 0x1810da8bb: and ebx, edi
    rbx = t95;

    // 0x1810da8cb: xor r8, rdi
    r8 = t96;

    // 0x1810da8ce: imul r8, rdi
    r8 = t97;

    // 0x1810da8d2: mov rcx, r8
    rcx = v8668;

    // 0x1810da8d5: shr rcx, 0x3c
    rcx = t98;

    // 0x1810da8d9: mov rsi, r8
    rsi = v8668;

    // 0x1810da8dc: shr rsi, 0x20
    rsi = t99;

    // 0x1810da8e0: shr rsi, cl
    rsi = t100;

    // 0x1810da8e3: xor rsi, r8
    rsi = t101;

    // 0x1810da8e6: imul rsi, rdi
    rsi = t102;

    // 0x1810da8ea: xor rsi, rdx
    rsi = t103;

    // 0x1810da8ed: mov rax, rsi
    rax = v8708;

    // 0x1810da8f0: sub rax, r12
    rax = t104;

    // 0x1810da8f7: sub rax, r10
    rax = t105;

    // 0x1810da8fa: mov r11, r10
    r11 = v8618;

    // 0x1810da90b: add r10, rax
    r10 = t106;

    // 0x1810da90e: imul r10, rbx
    r10 = t107;

    // 0x1810da930: mov r15, qword ptr [rbp - 0x20]
    r15 = v7378;

    // 0x1810da934: mov rbx, r15
    rbx = v8796;

    // 0x1810da937: xor rbx, rdi
    rbx = v8794;

    // 0x1810da93e: mov rcx, rbx
    rcx = v8807;

    // 0x1810da945: mov rdx, rbx
    rdx = v8807;

    // 0x1810da959: mov r8, qword ptr [rbp - 0x28]
    r8 = v7326;

    // 0x1810da972: mov rbx, r15
    rbx = v8796;

    // 0x1810da975: xor rbx, rdi
    rbx = v8862;

    // 0x1810da97c: mov rcx, rbx
    rcx = v8873;

    // 0x1810da983: mov r9, rbx
    r9 = v8873;

    // 0x1810da9a1: mov rbx, r15
    rbx = v8796;

    // 0x1810da9a4: xor rbx, rdi
    rbx = v8920;

    // 0x1810da9ab: mov rcx, rbx
    rcx = v8931;

    // 0x1810da9b2: mov r14, rbx
    r14 = v8931;

    // 0x1810da9ee: lea rdx, [r11 + r10]
    rdx = t108;

    // 0x1810da9f2: add rdx, r12
    rdx = t109;

    // 0x1810da9ff: sub rdi, rdx
    rdi = t110;

    // 0x1810daa02: imul rdi, r8
    rdi = v9028;

    // 0x1810daa09: sete r10b
    r10 = t111;

    // 0x1810daa17: mov rbx, r15
    rbx = v8796;

    // 0x1810daa1a: mov r11, r15
    r11 = v8796;

    // 0x1810daa1d: xor rbx, r8
    rbx = v9049;

    // 0x1810daa24: mov rcx, rbx
    rcx = v9062;

    // 0x1810daa2b: mov r14, rbx
    r14 = v9062;

    // 0x1810daa3c: and r10b, al
    r10 = t111;

    // 0x1810daa56: mov rax, r11
    rax = v9053;

    // 0x1810daa59: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7404;

    // 0x1810daa60: mov r12, qword ptr [rbp - 0x98]
    r12 = v8246;

    // 0x1810daa67: imul rax, r12
    rax = v9139;

    // 0x1810daa7c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7859;

    // 0x1810daa80: mov r13, rbx
    r13 = v9167;

    // 0x1810daaa7: sub rcx, r11
    rcx = v9163;

    // 0x1810daab9: add r13, r11
    r13 = v9053;

    // 0x1810daaca: xor r11, rax
    r11 = v9251;

    // 0x1810daad1: mov rcx, r11
    rcx = v9260;

    // 0x1810daad8: mov r8, r11
    r8 = v9260;

    // 0x1810daafb: sub r8, qword ptr [rbp - 0x30]
    r8 = t112;

    // 0x1810daaff: sub r8, rdi
    r8 = t113;

    // 0x1810dab0c: add rax, r8
    rax = t114;

    // 0x1810dab0f: add rdx, qword ptr [rbp - 0x78]
    rdx = t115;

    // 0x1810dab13: add rdx, rdi
    rdx = t116;

    // 0x1810dab20: add rcx, rdx
    rcx = t117;

    // 0x1810dab27: add rcx, rax
    rcx = v9376;

    // 0x1810dab38: mov rax, qword ptr [rbp - 0x58]
    rax = v7732;

    // 0x1810dab3f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7883;

    // 0x1810dab46: imul r14, r8
    r14 = v9411;

    // 0x1810dab5a: imul rcx, qword ptr [rbp - 0x60]
    rcx = v9435;

    // 0x1810dab5f: mov rdi, rcx
    rdi = v9443;

    // 0x1810dab76: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8569;

    // 0x1810dab7a: imul rdx, rcx
    rdx = v9470;

    // 0x1810dab82: sub rsi, r14
    rsi = t118;

    // 0x1810dab85: sub rsi, rdi
    rsi = t119;

    // 0x1810dab88: sub rsi, rdx
    rsi = t120;

    // 0x1810dab95: add rax, rsi
    rax = t121;

    // 0x1810dab98: mov rsi, rax
    rsi = v9521;

    // 0x1810dab9b: mov rax, rbx
    rax = v9167;

    // 0x1810dab9e: mov r11, rbx
    r11 = v9167;

    // 0x1810daba1: mov rdi, rbx
    rdi = v9167;

    // 0x1810dabce: lea r10, [rax + r9]
    r10 = v9560;

    // 0x1810dabd2: imul r10, r8
    r10 = v9562;

    // 0x1810dabd9: mov rdi, rdx
    rdi = v9543;

    // 0x1810dabdf: imul rdi, qword ptr [rbp - 0x48]
    rdi = v9578;

    // 0x1810dabe8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9003;

    // 0x1810dabef: mov r13, rdx
    r13 = v9601;

    // 0x1810dabf5: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8641;

    // 0x1810dabf9: or r13, rbx
    r13 = t122;

    // 0x1810dabfc: imul rsi, rbx
    rsi = t123;

    // 0x1810dac0a: imul r9, rbx
    r9 = t124;

    // 0x1810dac12: or rbx, rcx
    rbx = t125;

    // 0x1810dac15: sub rax, r9
    rax = t126;

    // 0x1810dac22: add rcx, rax
    rcx = t127;

    // 0x1810dac25: imul rcx, rdx
    rcx = v9684;

    // 0x1810dac2d: sub rax, rcx
    rax = t128;

    // 0x1810dac3a: add rcx, rax
    rcx = t129;

    // 0x1810dac3d: or r13, r15
    r13 = v9614;

    // 0x1810dac48: or r15, rdx
    r15 = v9601;

    // 0x1810dac4b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7267;

    // 0x1810dac4f: mov rax, rcx
    rax = v9754;

    // 0x1810dac52: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7417;

    // 0x1810dac5c: imul rax, r12
    rax = v9760;

    // 0x1810dac63: mov r12, qword ptr [rbp - 0x70]
    r12 = v7365;

    // 0x1810dac9c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v7166;

    // 0x1810daca3: mov rax, qword ptr [rbp - 0xc0]
    rax = v7352;

    // 0x1810dacaa: sub rdi, rax
    rdi = t130;

    // 0x1810dacad: sub rdx, r12
    rdx = t131;

    // 0x1810dacb0: add r9, rdx
    r9 = t132;

    // 0x1810dacb3: imul r9, r8
    r9 = v9835;

    // 0x1810dacb7: mov r12, qword ptr [rbp - 0x10]
    r12 = v9198;

    // 0x1810dacbb: add r12, qword ptr [rbp - 0x28]
    r12 = v9177;

    // 0x1810dacc7: mov r12, qword ptr [rbp - 0x60]
    r12 = v8322;

    // 0x1810daccb: or r8, r12
    r8 = v9419;

    // 0x1810dacce: add rsi, rdx
    rsi = t133;

    // 0x1810dacd1: sub rsi, r9
    rsi = t134;

    // 0x1810dacd4: imul rsi, r12
    rsi = v9889;

    // 0x1810dacd8: add rcx, rdx
    rcx = t135;

    // 0x1810dacdb: sub rcx, r9
    rcx = t136;

    // 0x1810dacde: sub rcx, rsi
    rcx = t137;

    // 0x1810dace1: imul rcx, rbx
    rcx = t138;

    // 0x1810dace9: or rbx, r8
    rbx = t139;

    // 0x1810dacec: imul rdi, rbx
    rdi = t140;

    // 0x1810dacf0: mov rcx, rax
    rcx = v9817;

    // 0x1810dacf3: mov rax, qword ptr [rbp - 0xc8]
    rax = v7300;

    // 0x1810dacfa: sub rax, rcx
    rax = t141;

    // 0x1810dacfd: sub rax, rdi
    rax = t142;

    // 0x1810dad00: add rdi, rcx
    rdi = t143;

    // 0x1810dad03: imul rax, r15
    rax = v9963;

    // 0x1810dad07: add rax, rdi
    rax = t144;

    // 0x1810dad0a: mov r12, qword ptr [rbp - 0xa8]
    r12 = v6993;

    // 0x1810dad11: mov rdi, qword ptr [rbp - 8]
    rdi = v9388;

    // 0x1810dad1e: mov rax, qword ptr [rbp - 0xf0]
    rax = v7192;

    // 0x1810dad25: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7527;

    // 0x1810dad2c: sub rax, rdi
    rax = v10017;

    // 0x1810dad2f: imul rax, rbx
    rax = t145;

    // 0x1810dad33: sub rcx, rdi
    rcx = v9951;

    // 0x1810dad36: sub rcx, rax
    rcx = t146;

    // 0x1810dad39: imul rcx, r15
    rcx = v10041;

    // 0x1810dad3d: add rcx, rax
    rcx = t147;

    // 0x1810dad40: add rcx, rdi
    rcx = v10053;

    // 0x1810dad48: add rdx, qword ptr [rbp - 0xd0]
    rdx = t148;

    // 0x1810dad4f: sub rdx, r9
    rdx = t149;

    // 0x1810dad52: sub rdx, rsi
    rdx = t150;

    // 0x1810dad55: mov rax, qword ptr [rbp - 0x68]
    rax = v9925;

    // 0x1810dad59: sub rdx, rax
    rdx = t151;

    // 0x1810dad5c: imul rdx, r15
    rdx = v10106;

    // 0x1810dad60: add r11, qword ptr [rbp - 0x70]
    r11 = v7365;

    // 0x1810dad64: add r11, r9
    r11 = t152;

    // 0x1810dad67: add r11, rsi
    r11 = t153;

    // 0x1810dad6a: add r11, rax
    r11 = t154;

    // 0x1810dad6d: add r11, rdx
    r11 = t155;

    // 0x1810dad78: mov rax, qword ptr [rbp - 0xe0]
    rax = v7313;

    // 0x1810dad7f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7339;

    // 0x1810dad89: or r8, r13
    r8 = t156;

    // 0x1810dad90: add r8, rcx
    r8 = v10171;

    // 0x1810dad9b: mov rax, qword ptr [rbp - 0x28]
    rax = v9177;

    // 0x1810dad9f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9857;

    // 0x1810dada3: sub rax, rsi
    rax = v10211;

    // 0x1810dada6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9217;

    // 0x1810dadad: add rcx, rax
    rcx = v10215;

    // 0x1810dadb5: sub rax, rcx
    rax = v10215;

    // 0x1810dadb8: mov rdx, rcx
    rdx = v10233;

    // 0x1810dadbf: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9232;

    // 0x1810dadc3: add rcx, rsi
    rcx = v10213;

    // 0x1810dadc6: add rcx, rdx
    rcx = v10245;

    // 0x1810dadc9: add rcx, rax
    rcx = v10247;

    // 0x1810daded: add rax, qword ptr [rbp - 0x38]
    rax = t157;

    // 0x1810dadf9: mov rax, qword ptr [rbp - 0x50]
    rax = v9545;

    // 0x1810dadfd: add rax, qword ptr [rbp - 0xf8]
    rax = v7179;

    // 0x1810dae0b: add r10, qword ptr [rbp - 0x30]
    r10 = t158;

    // 0x1810dae0f: add r10, qword ptr [rbp - 0x18]
    r10 = t159;

    // 0x1810dae13: add r10, qword ptr [rbp - 0x40]
    r10 = v10375;

    // 0x1810dae21: add rax, r10
    rax = t160;

    // 0x1810dae24: add rax, qword ptr [rbp - 8]
    rax = t161;

    // 0x1810dae2f: pop rbp
    rbp = v6357;

    // 0x1803e7ddc: mov rsp, r12
    rsp = v9991;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6360;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9983;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10061;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10150;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6132;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6375;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6372;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10192;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6567;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6366;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6363;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6369;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10269;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6357;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6174;

    // 0x180032a7c: mov rsi, rcx
    rsi = v10449;

    // 0x180032a89: mov r9, r8
    r9 = v10441;

    // 0x180032a8c: imul r9, rax
    r9 = t162;

    // 0x180032a90: mov r14, r9
    r14 = v10599;

    // 0x180032a93: shr r14, 0x20
    r14 = t163;

    // 0x180032a97: mov rcx, r9
    rcx = v10599;

    // 0x180032a9a: shr rcx, 0x3c
    rcx = t164;

    // 0x180032a9e: shr r14, cl
    r14 = t165;

    // 0x180032aa1: mov rdi, rdx
    rdi = v10451;

    // 0x180032aa4: xor r14, r9
    r14 = t166;

    // 0x180032aa7: imul r14, rax
    r14 = t167;

    // 0x180032aab: xor r14, r8
    r14 = t168;

    // 0x180032abc: imul rcx, r14
    rcx = t169;

    // 0x180032aca: xor rdx, rcx
    rdx = t170;

    // 0x180032acd: imul ecx, r14d, 0x3c
    rcx = t171;

    // 0x180032ad1: xor cl, 0xa5
    rcx = t172;

    // 0x180032adf: cmove ebp, r9d
    rbp = 0x0;

    // 0x180032aed: lea rdx, [rsp + 0x36]
    rdx = 0x7fff001fefc6;

    // 0x180032af5: mov rcx, qword ptr [rsi + 8]
    rcx = 0x0;

    // 0x180032b03: imul rax, r14
    rax = t173;

    // 0x180032b11: xor rbx, r8
    rbx = t174;

    // 0x180032b14: xor rbx, rax
    rbx = t175;

    // 0x180032b21: imul rax, r14
    rax = t176;

    // 0x180032b2f: xor r8, rax
    r8 = t177;

    // 0x180032b32: imul r15, r14
    r15 = t178;

    // 0x180032b3d: sub rax, r15
    rax = t179;

    // 0x180032b45: mov r8, rsi
    r8 = v10593;

    // 0x180032b48: mov r9, rbx
    r9 = v10728;

    // 0x180032b4b: call rax
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t187;
    *(uint8_t*)0x7fff001fee7e = t188;
    *(uint8_t*)0x7fff001fee7d = t189;
    *(uint8_t*)0x7fff001fee7c = t190;
    *(uint8_t*)0x7fff001fee7b = t191;
    *(uint8_t*)0x7fff001fee7a = t192;
    *(uint8_t*)0x7fff001fee79 = t193;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t194;
    *(uint8_t*)0x7fff001fee26 = t195;
    *(uint8_t*)0x7fff001fee25 = t196;
    *(uint8_t*)0x7fff001fee24 = t197;
    *(uint8_t*)0x7fff001fee23 = t198;
    *(uint8_t*)0x7fff001fee22 = t199;
    *(uint8_t*)0x7fff001fee21 = t200;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t201;
    *(uint8_t*)0x7fff001feebe = t202;
    *(uint8_t*)0x7fff001feebd = t203;
    *(uint8_t*)0x7fff001feebc = t204;
    *(uint8_t*)0x7fff001feebb = t205;
    *(uint8_t*)0x7fff001feeba = t206;
    *(uint8_t*)0x7fff001feeb9 = t207;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t208;
    *(uint8_t*)0x7fff001feec6 = t209;
    *(uint8_t*)0x7fff001feec5 = t210;
    *(uint8_t*)0x7fff001feec4 = t211;
    *(uint8_t*)0x7fff001feec3 = t212;
    *(uint8_t*)0x7fff001feec2 = t213;
    *(uint8_t*)0x7fff001feec1 = t214;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t215;
    *(uint8_t*)0x7fff001feee6 = t216;
    *(uint8_t*)0x7fff001feee5 = t217;
    *(uint8_t*)0x7fff001feee4 = t218;
    *(uint8_t*)0x7fff001feee3 = t219;
    *(uint8_t*)0x7fff001feee2 = t220;
    *(uint8_t*)0x7fff001feee1 = t221;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t222;
    *(uint8_t*)0x7fff001feefe = t223;
    *(uint8_t*)0x7fff001feefd = t224;
    *(uint8_t*)0x7fff001feefc = t225;
    *(uint8_t*)0x7fff001feefb = t226;
    *(uint8_t*)0x7fff001feefa = t227;
    *(uint8_t*)0x7fff001feef9 = t228;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t229;
    *(uint8_t*)0x7fff001fef0e = t230;
    *(uint8_t*)0x7fff001fef0d = t231;
    *(uint8_t*)0x7fff001fef0c = t232;
    *(uint8_t*)0x7fff001fef0b = t233;
    *(uint8_t*)0x7fff001fef0a = t234;
    *(uint8_t*)0x7fff001fef09 = t235;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t236;
    *(uint8_t*)0x7fff001fef36 = t237;
    *(uint8_t*)0x7fff001fef35 = t238;
    *(uint8_t*)0x7fff001fef34 = t239;
    *(uint8_t*)0x7fff001fef33 = t240;
    *(uint8_t*)0x7fff001fef32 = t241;
    *(uint8_t*)0x7fff001fef31 = t242;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t243;
    *(uint8_t*)0x7fff001fef66 = t244;
    *(uint8_t*)0x7fff001fef65 = t245;
    *(uint8_t*)0x7fff001fef64 = t246;
    *(uint8_t*)0x7fff001fef63 = t247;
    *(uint8_t*)0x7fff001fef62 = t248;
    *(uint8_t*)0x7fff001fef61 = t249;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t250;
    *(uint8_t*)0x7fff001fef7e = t251;
    *(uint8_t*)0x7fff001fef7d = t252;
    *(uint8_t*)0x7fff001fef7c = t253;
    *(uint8_t*)0x7fff001fef7b = t254;
    *(uint8_t*)0x7fff001fef7a = t255;
    *(uint8_t*)0x7fff001fef79 = t256;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t257;
    *(uint8_t*)0x7fff001fefbe = t258;
    *(uint8_t*)0x7fff001fefbd = t259;
    *(uint8_t*)0x7fff001fefbc = t260;
    *(uint8_t*)0x7fff001fefbb = t261;
    *(uint8_t*)0x7fff001fefba = t262;
    *(uint8_t*)0x7fff001fefb9 = t263;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x18039db00: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180192955: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180192963: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180192975: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180192987: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18019299c: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1810da3a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810da3af: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x1810da3bd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t264;
    *(uint8_t*)0x7fff001fed4e = t265;
    *(uint8_t*)0x7fff001fed4d = t266;
    *(uint8_t*)0x7fff001fed4c = t267;
    *(uint8_t*)0x7fff001fed4b = t268;
    *(uint8_t*)0x7fff001fed4a = t269;
    *(uint8_t*)0x7fff001fed49 = t270;
    *(uint64_t*)0x7fff001fed48 = v2846;

    // 0x1810da3c9: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v2859;

    // 0x1810da3d5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t271;
    *(uint8_t*)0x7fff001fed46 = t272;
    *(uint8_t*)0x7fff001fed45 = t273;
    *(uint8_t*)0x7fff001fed44 = t274;
    *(uint8_t*)0x7fff001fed43 = t275;
    *(uint8_t*)0x7fff001fed42 = t276;
    *(uint8_t*)0x7fff001fed41 = t277;
    *(uint64_t*)0x7fff001fed40 = v2872;

    // 0x1810da3fd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf38576c367dab772;

    // 0x1810da430: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t278;
    *(uint8_t*)0x7fff001fedce = t279;
    *(uint8_t*)0x7fff001fedcd = t280;
    *(uint8_t*)0x7fff001fedcc = t281;
    *(uint8_t*)0x7fff001fedcb = t282;
    *(uint8_t*)0x7fff001fedca = t283;
    *(uint8_t*)0x7fff001fedc9 = t284;
    *(uint64_t*)0x7fff001fedc8 = v2947;

    // 0x1810da446: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t285;
    *(uint8_t*)0x7fff001fed6e = t286;
    *(uint8_t*)0x7fff001fed6d = t287;
    *(uint8_t*)0x7fff001fed6c = t288;
    *(uint8_t*)0x7fff001fed6b = t289;
    *(uint8_t*)0x7fff001fed6a = t290;
    *(uint8_t*)0x7fff001fed69 = t291;
    *(uint64_t*)0x7fff001fed68 = v2980;

    // 0x1810da455: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t292;
    *(uint8_t*)0x7fff001fed56 = t293;
    *(uint8_t*)0x7fff001fed55 = t294;
    *(uint8_t*)0x7fff001fed54 = t295;
    *(uint8_t*)0x7fff001fed53 = t296;
    *(uint8_t*)0x7fff001fed52 = t297;
    *(uint8_t*)0x7fff001fed51 = t298;
    *(uint64_t*)0x7fff001fed50 = v2993;

    // 0x1810da464: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t299;
    *(uint8_t*)0x7fff001fee0e = t300;
    *(uint8_t*)0x7fff001fee0d = t301;
    *(uint8_t*)0x7fff001fee0c = t302;
    *(uint8_t*)0x7fff001fee0b = t303;
    *(uint8_t*)0x7fff001fee0a = t304;
    *(uint8_t*)0x7fff001fee09 = t305;
    *(uint64_t*)0x7fff001fee08 = v3006;

    // 0x1810da470: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v3019;

    // 0x1810da47f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t306;
    *(uint8_t*)0x7fff001fed76 = t307;
    *(uint8_t*)0x7fff001fed75 = t308;
    *(uint8_t*)0x7fff001fed74 = t309;
    *(uint8_t*)0x7fff001fed73 = t310;
    *(uint8_t*)0x7fff001fed72 = t311;
    *(uint8_t*)0x7fff001fed71 = t312;
    *(uint64_t*)0x7fff001fed70 = v3032;

    // 0x1810da48e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t313;
    *(uint8_t*)0x7fff001fedc6 = t314;
    *(uint8_t*)0x7fff001fedc5 = t315;
    *(uint8_t*)0x7fff001fedc4 = t316;
    *(uint8_t*)0x7fff001fedc3 = t317;
    *(uint8_t*)0x7fff001fedc2 = t318;
    *(uint8_t*)0x7fff001fedc1 = t319;
    *(uint64_t*)0x7fff001fedc0 = v3045;

    // 0x1810da49a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3058;

    // 0x1810da4a6: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t320;
    *(uint8_t*)0x7fff001fed66 = t321;
    *(uint8_t*)0x7fff001fed65 = t322;
    *(uint8_t*)0x7fff001fed64 = t323;
    *(uint8_t*)0x7fff001fed63 = t324;
    *(uint8_t*)0x7fff001fed62 = t325;
    *(uint8_t*)0x7fff001fed61 = t326;
    *(uint64_t*)0x7fff001fed60 = v3071;

    // 0x1810da4b5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3084;

    // 0x1810da4c1: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3097;

    // 0x1810da59c: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v3207;

    // 0x1810da5e2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x1810da616: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1810da63b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa40f4d5a455b79a;

    // 0x1810da648: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3539;

    // 0x1810da655: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3563;

    // 0x1810da66d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3591;

    // 0x1810da67d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5426f56645a8eb06;

    // 0x1810da683: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3623;

    // 0x1810da786: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3926;

    // 0x1810da7bf: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4002;

    // 0x1810da88c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4249;

    // 0x1810da893: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4262;

    // 0x1810da8bd: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4320;

    // 0x1810da8f3: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v4022;

    // 0x1810da8fd: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4298;

    // 0x1810da912: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4446;

    // 0x1810da920: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2609f3ba92bc6cc6;

    // 0x1810da95d: mov qword ptr [rcx + r9], r8
    *(uint8_t*)0x7fff001ff027 = t327;
    *(uint8_t*)0x7fff001ff026 = t328;
    *(uint8_t*)0x7fff001ff025 = t329;
    *(uint8_t*)0x7fff001ff024 = t330;
    *(uint8_t*)0x7fff001ff023 = t331;
    *(uint8_t*)0x7fff001ff022 = t332;
    *(uint8_t*)0x7fff001ff021 = t333;
    *(uint64_t*)0x7fff001ff020 = v4517;

    // 0x1810da9e7: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4682;

    // 0x1810daa4f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1d0289db9f3237d;

    // 0x1810daa95: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4856;

    // 0x1810daaaa: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4877;

    // 0x1810daab2: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4896;

    // 0x1810daabc: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v4911;

    // 0x1810dab2a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5067;

    // 0x1810dab62: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5122;

    // 0x1810dab7e: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5159;

    // 0x1810dabc0: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5224;

    // 0x1810dabe4: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5265;

    // 0x1810dac00: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5300;

    // 0x1810dac0e: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5331;

    // 0x1810dac29: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5371;

    // 0x1810dac44: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5411;

    // 0x1810dacc3: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5536;

    // 0x1810dace5: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5604;

    // 0x1810dad15: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v5672;

    // 0x1810dad19: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t334;
    *(uint8_t*)0x7fff001fee7e = t335;
    *(uint8_t*)0x7fff001fee7d = t336;
    *(uint8_t*)0x7fff001fee7c = t337;
    *(uint8_t*)0x7fff001fee7b = t338;
    *(uint8_t*)0x7fff001fee7a = t339;
    *(uint8_t*)0x7fff001fee79 = t340;
    *(uint64_t*)0x7fff001fee78 = v5662;

    // 0x1810dad43: mov qword ptr [r12 + 0x78], rcx
    *(uint64_t*)0x7fff001feeb8 = v5740;

    // 0x1810dad70: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t341;
    *(uint8_t*)0x7fff001feec6 = t342;
    *(uint8_t*)0x7fff001feec5 = t343;
    *(uint8_t*)0x7fff001feec4 = t344;
    *(uint8_t*)0x7fff001feec3 = t345;
    *(uint8_t*)0x7fff001feec2 = t346;
    *(uint8_t*)0x7fff001feec1 = t347;
    *(uint64_t*)0x7fff001feec0 = v5829;

    // 0x1810dad93: mov qword ptr [r12 + 0xc8], r8
    *(uint64_t*)0x7fff001fef08 = v5871;

    // 0x1810dadcc: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v5948;

    // 0x1810dadf1: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6001;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t348;
    *(uint8_t*)0x7fff001feff6 = t349;
    *(uint8_t*)0x7fff001feff5 = t350;
    *(uint8_t*)0x7fff001feff4 = t351;
    *(uint8_t*)0x7fff001feff3 = t352;
    *(uint8_t*)0x7fff001feff2 = t353;
    *(uint8_t*)0x7fff001feff1 = t354;
    *(uint64_t*)0x7fff001feff0 = v6136;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t355;
    *(uint8_t*)0x7fff001fefee = t356;
    *(uint8_t*)0x7fff001fefed = t357;
    *(uint8_t*)0x7fff001fefec = t358;
    *(uint8_t*)0x7fff001fefeb = t359;
    *(uint8_t*)0x7fff001fefea = t360;
    *(uint8_t*)0x7fff001fefe9 = t361;
    *(uint64_t*)0x7fff001fefe8 = v6140;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t362;
    *(uint8_t*)0x7fff001fefe6 = t363;
    *(uint8_t*)0x7fff001fefe5 = t364;
    *(uint8_t*)0x7fff001fefe4 = t365;
    *(uint8_t*)0x7fff001fefe3 = t366;
    *(uint8_t*)0x7fff001fefe2 = t367;
    *(uint8_t*)0x7fff001fefe1 = t368;
    *(uint64_t*)0x7fff001fefe0 = v6160;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v6150;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t369;
    *(uint8_t*)0x7fff001fefd6 = t370;
    *(uint8_t*)0x7fff001fefd5 = t371;
    *(uint8_t*)0x7fff001fefd4 = t372;
    *(uint8_t*)0x7fff001fefd3 = t373;
    *(uint8_t*)0x7fff001fefd2 = t374;
    *(uint8_t*)0x7fff001fefd1 = t375;
    *(uint64_t*)0x7fff001fefd0 = v6156;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t376;
    *(uint8_t*)0x7fff001fefce = t377;
    *(uint8_t*)0x7fff001fefcd = t378;
    *(uint8_t*)0x7fff001fefcc = t379;
    *(uint8_t*)0x7fff001fefcb = t380;
    *(uint8_t*)0x7fff001fefca = t381;
    *(uint8_t*)0x7fff001fefc9 = t382;
    *(uint64_t*)0x7fff001fefc8 = v6114;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t383;
    *(uint8_t*)0x7fff001fefc6 = t384;
    *(uint8_t*)0x7fff001fefc5 = t385;
    *(uint8_t*)0x7fff001fefc4 = t386;
    *(uint8_t*)0x7fff001fefc3 = t387;
    *(uint8_t*)0x7fff001fefc2 = t388;
    *(uint8_t*)0x7fff001fefc1 = t389;
    *(uint64_t*)0x7fff001fefc0 = v6170;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t390;
    *(uint8_t*)0x7fff001fefbe = t391;
    *(uint8_t*)0x7fff001fefbd = t392;
    *(uint8_t*)0x7fff001fefbc = t393;
    *(uint8_t*)0x7fff001fefbb = t394;
    *(uint8_t*)0x7fff001fefba = t395;
    *(uint8_t*)0x7fff001fefb9 = t396;
    *(uint64_t*)0x7fff001fefb8 = v6148;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v6302;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
    *(uint64_t*)0x7fff001fee48 = v6360;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v6168;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6429;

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
    *(uint64_t*)0x7fff001fee78 = v6330;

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
    *(uint64_t*)0x7fff001fee28 = v6443;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
    *(uint64_t*)0x7fff001fee20 = v6354;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6554;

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
    *(uint64_t*)0x7fff001feeb8 = v6323;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v6304;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6132;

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
    *(uint8_t*)0x7fff001feee7 = t411;
    *(uint8_t*)0x7fff001feee6 = t412;
    *(uint8_t*)0x7fff001feee5 = t413;
    *(uint8_t*)0x7fff001feee4 = t414;
    *(uint8_t*)0x7fff001feee3 = t415;
    *(uint8_t*)0x7fff001feee2 = t416;
    *(uint8_t*)0x7fff001feee1 = t417;
    *(uint64_t*)0x7fff001feee0 = v6375;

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
    *(uint8_t*)0x7fff001feeff = t418;
    *(uint8_t*)0x7fff001feefe = t419;
    *(uint8_t*)0x7fff001feefd = t420;
    *(uint8_t*)0x7fff001feefc = t421;
    *(uint8_t*)0x7fff001feefb = t422;
    *(uint8_t*)0x7fff001feefa = t423;
    *(uint8_t*)0x7fff001feef9 = t424;
    *(uint64_t*)0x7fff001feef8 = v6372;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6570;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6718;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v6142;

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
    *(uint8_t*)0x7fff001fef37 = t425;
    *(uint8_t*)0x7fff001fef36 = t426;
    *(uint8_t*)0x7fff001fef35 = t427;
    *(uint8_t*)0x7fff001fef34 = t428;
    *(uint8_t*)0x7fff001fef33 = t429;
    *(uint8_t*)0x7fff001fef32 = t430;
    *(uint8_t*)0x7fff001fef31 = t431;
    *(uint64_t*)0x7fff001fef30 = v6567;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6366;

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
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
    *(uint64_t*)0x7fff001fef60 = v6363;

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
    *(uint8_t*)0x7fff001fef7f = t439;
    *(uint8_t*)0x7fff001fef7e = t440;
    *(uint8_t*)0x7fff001fef7d = t441;
    *(uint8_t*)0x7fff001fef7c = t442;
    *(uint8_t*)0x7fff001fef7b = t443;
    *(uint8_t*)0x7fff001fef7a = t444;
    *(uint8_t*)0x7fff001fef79 = t445;
    *(uint64_t*)0x7fff001fef78 = v6369;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint64_t*)0x7fff001fefb0 = v6731;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t446;
    *(uint8_t*)0x7fff001fefbe = t447;
    *(uint8_t*)0x7fff001fefbd = t448;
    *(uint8_t*)0x7fff001fefbc = t449;
    *(uint8_t*)0x7fff001fefbb = t450;
    *(uint8_t*)0x7fff001fefba = t451;
    *(uint8_t*)0x7fff001fefb9 = t452;
    *(uint64_t*)0x7fff001fefb8 = v6357;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6174;

    // 0x1803c5511: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6997;

    // 0x1801de7ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7030;

    // 0x1801de7ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7049;

    // 0x1801de7cc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7062;

    // 0x1801de7de: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7075;

    // 0x1801de7f3: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v7090;

    // 0x1810da3a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t446;
    *(uint8_t*)0x7fff001fee36 = t447;
    *(uint8_t*)0x7fff001fee35 = t448;
    *(uint8_t*)0x7fff001fee34 = t449;
    *(uint8_t*)0x7fff001fee33 = t450;
    *(uint8_t*)0x7fff001fee32 = t451;
    *(uint8_t*)0x7fff001fee31 = t452;
    *(uint64_t*)0x7fff001fee30 = v6357;

    // 0x1810da3af: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xd5;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0x39;
    *(uint8_t*)0x7fff001fedbc = 0x4c;
    *(uint8_t*)0x7fff001fedbb = 0x3e;
    *(uint8_t*)0x7fff001fedba = 0xba;
    *(uint8_t*)0x7fff001fedb9 = 0x23;
    *(uint64_t*)0x7fff001fedb8 = v7151;

    // 0x1810da3bd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x29;
    *(uint8_t*)0x7fff001fed49 = 0xf7;
    *(uint64_t*)0x7fff001fed48 = v7166;

    // 0x1810da3c9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v7179;

    // 0x1810da3d5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7192;

    // 0x1810da3fd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe223dad90892feda;

    // 0x1810da430: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v7267;

    // 0x1810da446: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t453;
    *(uint8_t*)0x7fff001fed6e = t454;
    *(uint8_t*)0x7fff001fed6d = t455;
    *(uint8_t*)0x7fff001fed6c = t456;
    *(uint8_t*)0x7fff001fed6b = t457;
    *(uint8_t*)0x7fff001fed6a = t458;
    *(uint8_t*)0x7fff001fed69 = t459;
    *(uint64_t*)0x7fff001fed68 = v7300;

    // 0x1810da455: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v7313;

    // 0x1810da464: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t460;
    *(uint8_t*)0x7fff001fee0e = t461;
    *(uint8_t*)0x7fff001fee0d = t462;
    *(uint8_t*)0x7fff001fee0c = t463;
    *(uint8_t*)0x7fff001fee0b = t464;
    *(uint8_t*)0x7fff001fee0a = t465;
    *(uint8_t*)0x7fff001fee09 = t466;
    *(uint64_t*)0x7fff001fee08 = v7326;

    // 0x1810da470: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v7339;

    // 0x1810da47f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t467;
    *(uint8_t*)0x7fff001fed76 = t468;
    *(uint8_t*)0x7fff001fed75 = t469;
    *(uint8_t*)0x7fff001fed74 = t470;
    *(uint8_t*)0x7fff001fed73 = t471;
    *(uint8_t*)0x7fff001fed72 = t472;
    *(uint8_t*)0x7fff001fed71 = t473;
    *(uint64_t*)0x7fff001fed70 = v7352;

    // 0x1810da48e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t474;
    *(uint8_t*)0x7fff001fedc6 = t475;
    *(uint8_t*)0x7fff001fedc5 = t476;
    *(uint8_t*)0x7fff001fedc4 = t477;
    *(uint8_t*)0x7fff001fedc3 = t478;
    *(uint8_t*)0x7fff001fedc2 = t479;
    *(uint8_t*)0x7fff001fedc1 = t480;
    *(uint64_t*)0x7fff001fedc0 = v7365;

    // 0x1810da49a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7378;

    // 0x1810da4a6: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t481;
    *(uint8_t*)0x7fff001fed66 = t482;
    *(uint8_t*)0x7fff001fed65 = t483;
    *(uint8_t*)0x7fff001fed64 = t484;
    *(uint8_t*)0x7fff001fed63 = t485;
    *(uint8_t*)0x7fff001fed62 = t486;
    *(uint8_t*)0x7fff001fed61 = t487;
    *(uint64_t*)0x7fff001fed60 = v7391;

    // 0x1810da4b5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7404;

    // 0x1810da4c1: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x3b;
    *(uint8_t*)0x7fff001fed7e = 0x38;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x94;
    *(uint8_t*)0x7fff001fed7b = 0x95;
    *(uint8_t*)0x7fff001fed7a = 0xbd;
    *(uint8_t*)0x7fff001fed79 = 0x24;
    *(uint64_t*)0x7fff001fed78 = v7417;

    // 0x1810da59c: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7527;

    // 0x1810da5e2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7732;

    // 0x1810da616: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v6993;

    // 0x1810da63b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa40f4d5a455b79a;

    // 0x1810da648: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7859;

    // 0x1810da655: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7883;

    // 0x1810da66d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7911;

    // 0x1810da67d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x42c5597be661326e;

    // 0x1810da683: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7943;

    // 0x1810da786: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8246;

    // 0x1810da7bf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8322;

    // 0x1810da88c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8569;

    // 0x1810da893: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8582;

    // 0x1810da8bb: and ebx, edi
    *(bytes<0>*)<sym> = t488;

    // 0x1810da8bd: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t489;
    *(uint8_t*)0x7fff001fee1e = t490;
    *(uint8_t*)0x7fff001fee1d = t491;
    *(uint8_t*)0x7fff001fee1c = t492;
    *(uint8_t*)0x7fff001fee1b = t493;
    *(uint8_t*)0x7fff001fee1a = t494;
    *(uint8_t*)0x7fff001fee19 = t495;
    *(uint64_t*)0x7fff001fee18 = v8641;

    // 0x1810da8f3: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v8342;

    // 0x1810da8fd: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v8618;

    // 0x1810da912: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t496;
    *(uint8_t*)0x7fff001fee06 = t497;
    *(uint8_t*)0x7fff001fee05 = t498;
    *(uint8_t*)0x7fff001fee04 = t499;
    *(uint8_t*)0x7fff001fee03 = t500;
    *(uint8_t*)0x7fff001fee02 = t501;
    *(uint8_t*)0x7fff001fee01 = t502;
    *(uint64_t*)0x7fff001fee00 = v8767;

    // 0x1810da920: cmp r13, rax
    *(bytes<0>*)<sym> = 0x14a857d03374b42e;

    // 0x1810da95d: mov qword ptr [rcx + r9], r8
    *(uint8_t*)0x7fff001fed37 = t503;
    *(uint8_t*)0x7fff001fed36 = t504;
    *(uint8_t*)0x7fff001fed35 = t505;
    *(uint8_t*)0x7fff001fed34 = t506;
    *(uint8_t*)0x7fff001fed33 = t507;
    *(uint8_t*)0x7fff001fed32 = t508;
    *(uint8_t*)0x7fff001fed31 = t509;
    *(uint64_t*)0x7fff001fed30 = v8838;

    // 0x1810da9e7: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9003;

    // 0x1810daa4f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1d0289db9f3237d;

    // 0x1810daa95: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9177;

    // 0x1810daaaa: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9198;

    // 0x1810daab2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9217;

    // 0x1810daabc: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9232;

    // 0x1810dab2a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t510;
    *(uint8_t*)0x7fff001fee2e = t511;
    *(uint8_t*)0x7fff001fee2d = t512;
    *(uint8_t*)0x7fff001fee2c = t513;
    *(uint8_t*)0x7fff001fee2b = t514;
    *(uint8_t*)0x7fff001fee2a = t515;
    *(uint8_t*)0x7fff001fee29 = t516;
    *(uint64_t*)0x7fff001fee28 = v9388;

    // 0x1810dab62: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x9;
    *(uint8_t*)0x7fff001fee16 = 0x1a;
    *(uint8_t*)0x7fff001fee15 = 0x75;
    *(uint8_t*)0x7fff001fee14 = 0xab;
    *(uint8_t*)0x7fff001fee13 = 0x95;
    *(uint8_t*)0x7fff001fee12 = 0xba;
    *(uint8_t*)0x7fff001fee11 = 0xf6;
    *(uint64_t*)0x7fff001fee10 = v9443;

    // 0x1810dab7e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xdc;
    *(uint8_t*)0x7fff001fedde = 0x4d;
    *(uint8_t*)0x7fff001feddd = 0x98;
    *(uint8_t*)0x7fff001feddc = 0xda;
    *(uint8_t*)0x7fff001feddb = 0xbf;
    *(uint8_t*)0x7fff001fedda = 0x54;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9480;

    // 0x1810dabc0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9545;

    // 0x1810dabe4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xaf;
    *(uint8_t*)0x7fff001fedee = 0x23;
    *(uint8_t*)0x7fff001feded = 0x4c;
    *(uint8_t*)0x7fff001fedec = 0xd7;
    *(uint8_t*)0x7fff001fedeb = 0x92;
    *(uint8_t*)0x7fff001fedea = 0x10;
    *(uint8_t*)0x7fff001fede9 = 0xb0;
    *(uint64_t*)0x7fff001fede8 = v9586;

    // 0x1810dac00: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t517;
    *(uint8_t*)0x7fff001fedfe = t518;
    *(uint8_t*)0x7fff001fedfd = t519;
    *(uint8_t*)0x7fff001fedfc = t520;
    *(uint8_t*)0x7fff001fedfb = t521;
    *(uint8_t*)0x7fff001fedfa = t522;
    *(uint8_t*)0x7fff001fedf9 = t523;
    *(uint64_t*)0x7fff001fedf8 = v9621;

    // 0x1810dac0e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t524;
    *(uint8_t*)0x7fff001fee06 = t525;
    *(uint8_t*)0x7fff001fee05 = t526;
    *(uint8_t*)0x7fff001fee04 = t527;
    *(uint8_t*)0x7fff001fee03 = t528;
    *(uint8_t*)0x7fff001fee02 = t529;
    *(uint8_t*)0x7fff001fee01 = t530;
    *(uint64_t*)0x7fff001fee00 = v9652;

    // 0x1810dac29: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t531;
    *(uint8_t*)0x7fff001fee1e = t532;
    *(uint8_t*)0x7fff001fee1d = t533;
    *(uint8_t*)0x7fff001fee1c = t534;
    *(uint8_t*)0x7fff001fee1b = t535;
    *(uint8_t*)0x7fff001fee1a = t536;
    *(uint8_t*)0x7fff001fee19 = t537;
    *(uint64_t*)0x7fff001fee18 = v9692;

    // 0x1810dac44: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9732;

    // 0x1810dacc3: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9857;

    // 0x1810dace5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t538;
    *(uint8_t*)0x7fff001fedce = t539;
    *(uint8_t*)0x7fff001fedcd = t540;
    *(uint8_t*)0x7fff001fedcc = t541;
    *(uint8_t*)0x7fff001fedcb = t542;
    *(uint8_t*)0x7fff001fedca = t543;
    *(uint8_t*)0x7fff001fedc9 = t544;
    *(uint64_t*)0x7fff001fedc8 = v9925;

    // 0x1810dad15: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t545;
    *(uint8_t*)0x7fff001fee46 = t546;
    *(uint8_t*)0x7fff001fee45 = t547;
    *(uint8_t*)0x7fff001fee44 = t548;
    *(uint8_t*)0x7fff001fee43 = t549;
    *(uint8_t*)0x7fff001fee42 = t550;
    *(uint8_t*)0x7fff001fee41 = t551;
    *(uint64_t*)0x7fff001fee40 = v9993;

    // 0x1810dad19: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t552;
    *(uint8_t*)0x7fff001fee7e = t553;
    *(uint8_t*)0x7fff001fee7d = t554;
    *(uint8_t*)0x7fff001fee7c = t555;
    *(uint8_t*)0x7fff001fee7b = t556;
    *(uint8_t*)0x7fff001fee7a = t557;
    *(uint8_t*)0x7fff001fee79 = t558;
    *(uint64_t*)0x7fff001fee78 = v9983;

    // 0x1810dad43: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t559;
    *(uint8_t*)0x7fff001feebe = t560;
    *(uint8_t*)0x7fff001feebd = t561;
    *(uint8_t*)0x7fff001feebc = t562;
    *(uint8_t*)0x7fff001feebb = t563;
    *(uint8_t*)0x7fff001feeba = t564;
    *(uint8_t*)0x7fff001feeb9 = t565;
    *(uint64_t*)0x7fff001feeb8 = v10061;

    // 0x1810dad70: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t566;
    *(uint8_t*)0x7fff001feec6 = t567;
    *(uint8_t*)0x7fff001feec5 = t568;
    *(uint8_t*)0x7fff001feec4 = t569;
    *(uint8_t*)0x7fff001feec3 = t570;
    *(uint8_t*)0x7fff001feec2 = t571;
    *(uint8_t*)0x7fff001feec1 = t572;
    *(uint64_t*)0x7fff001feec0 = v10150;

    // 0x1810dad93: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v10192;

    // 0x1810dadcc: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v10269;

    // 0x1810dadf1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t573;
    *(uint8_t*)0x7fff001fefde = t574;
    *(uint8_t*)0x7fff001fefdd = t575;
    *(uint8_t*)0x7fff001fefdc = t576;
    *(uint8_t*)0x7fff001fefdb = t577;
    *(uint8_t*)0x7fff001fefda = t578;
    *(uint8_t*)0x7fff001fefd9 = t579;
    *(uint64_t*)0x7fff001fefd8 = v10322;

    // 0x1803e7ddf: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x1803e7de4;

    // 0x1803e7dec: call 0x180032a70
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x1803e7df1;

    // 0x180032a70: push r15
    *(uint8_t*)0x7fff001feff7 = t580;
    *(uint8_t*)0x7fff001feff6 = t581;
    *(uint8_t*)0x7fff001feff5 = t582;
    *(uint8_t*)0x7fff001feff4 = t583;
    *(uint8_t*)0x7fff001feff3 = t584;
    *(uint8_t*)0x7fff001feff2 = t585;
    *(uint8_t*)0x7fff001feff1 = t586;
    *(uint64_t*)0x7fff001feff0 = v10457;

    // 0x180032a72: push r14
    *(uint8_t*)0x7fff001fefef = t587;
    *(uint8_t*)0x7fff001fefee = t588;
    *(uint8_t*)0x7fff001fefed = t589;
    *(uint8_t*)0x7fff001fefec = t590;
    *(uint8_t*)0x7fff001fefeb = t591;
    *(uint8_t*)0x7fff001fefea = t592;
    *(uint8_t*)0x7fff001fefe9 = t593;
    *(uint64_t*)0x7fff001fefe8 = v10461;

    // 0x180032a74: push rsi
    *(uint8_t*)0x7fff001fefe7 = t594;
    *(uint8_t*)0x7fff001fefe6 = t595;
    *(uint8_t*)0x7fff001fefe5 = t596;
    *(uint8_t*)0x7fff001fefe4 = t597;
    *(uint8_t*)0x7fff001fefe3 = t598;
    *(uint8_t*)0x7fff001fefe2 = t599;
    *(uint8_t*)0x7fff001fefe1 = t600;
    *(uint64_t*)0x7fff001fefe0 = v10477;

    // 0x180032a75: push rdi
    *(uint8_t*)0x7fff001fefdf = t601;
    *(uint8_t*)0x7fff001fefde = t602;
    *(uint8_t*)0x7fff001fefdd = t603;
    *(uint8_t*)0x7fff001fefdc = t604;
    *(uint8_t*)0x7fff001fefdb = t605;
    *(uint8_t*)0x7fff001fefda = t606;
    *(uint8_t*)0x7fff001fefd9 = t607;
    *(uint64_t*)0x7fff001fefd8 = v10435;

    // 0x180032a76: push rbp
    *(uint8_t*)0x7fff001fefd7 = t608;
    *(uint8_t*)0x7fff001fefd6 = t609;
    *(uint8_t*)0x7fff001fefd5 = t610;
    *(uint8_t*)0x7fff001fefd4 = t611;
    *(uint8_t*)0x7fff001fefd3 = t612;
    *(uint8_t*)0x7fff001fefd2 = t613;
    *(uint8_t*)0x7fff001fefd1 = t614;
    *(uint64_t*)0x7fff001fefd0 = v10491;

    // 0x180032a77: push rbx
    *(uint8_t*)0x7fff001fefcf = t615;
    *(uint8_t*)0x7fff001fefce = t616;
    *(uint8_t*)0x7fff001fefcd = t617;
    *(uint8_t*)0x7fff001fefcc = t618;
    *(uint8_t*)0x7fff001fefcb = t619;
    *(uint8_t*)0x7fff001fefca = t620;
    *(uint8_t*)0x7fff001fefc9 = t621;
    *(uint64_t*)0x7fff001fefc8 = v10469;

    // 0x180032acd: imul ecx, r14d, 0x3c
    *(bytes<0>*)<sym> = t622;

    // 0x180032adc: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032af2: mov word ptr [rdx], bp
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint16_t*)0x7fff001fefc6 = 0x0;

    // 0x180032b40: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefb7 = t623;
    *(uint8_t*)0x7fff001fefb6 = t624;
    *(uint8_t*)0x7fff001fefb5 = t625;
    *(uint8_t*)0x7fff001fefb4 = t626;
    *(uint8_t*)0x7fff001fefb3 = t627;
    *(uint8_t*)0x7fff001fefb2 = t628;
    *(uint8_t*)0x7fff001fefb1 = t629;
    *(uint64_t*)0x7fff001fefb0 = v10743;

    // 0x180032b4b: call rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x3;
    *(uint8_t*)0x7fff001fef89 = 0x2b;
    *(uint64_t*)0x7fff001fef88 = 0x180032b4d;

    // 0x910e2cf873b0d1ae: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t630;
    *(uint8_t*)0x910e2cf873b0d1ae = t630;

    // 0x910e2cf873b0d1b0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t631;
    *(uint8_t*)0x910e2cf873b0d1ae = t631;

    // 0x910e2cf873b0d1b2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t632;
    *(uint8_t*)0x910e2cf873b0d1ae = t632;

    // 0x910e2cf873b0d1b4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t633;
    *(uint8_t*)0x910e2cf873b0d1ae = t633;

    // 0x910e2cf873b0d1b6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t634;
    *(uint8_t*)0x910e2cf873b0d1ae = t634;

    // 0x910e2cf873b0d1b8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t635;
    *(uint8_t*)0x910e2cf873b0d1ae = t635;

    // 0x910e2cf873b0d1ba: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t636;
    *(uint8_t*)0x910e2cf873b0d1ae = t636;

    // 0x910e2cf873b0d1bc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t637;
    *(uint8_t*)0x910e2cf873b0d1ae = t637;

    // 0x910e2cf873b0d1be: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t638;
    *(uint8_t*)0x910e2cf873b0d1ae = t638;

    // 0x910e2cf873b0d1c0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t639;
    *(uint8_t*)0x910e2cf873b0d1ae = t639;

    // 0x910e2cf873b0d1c2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t640;
    *(uint8_t*)0x910e2cf873b0d1ae = t640;

    // 0x910e2cf873b0d1c4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t641;
    *(uint8_t*)0x910e2cf873b0d1ae = t641;

    // 0x910e2cf873b0d1c6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t642;
    *(uint8_t*)0x910e2cf873b0d1ae = t642;

    // 0x910e2cf873b0d1c8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t643;
    *(uint8_t*)0x910e2cf873b0d1ae = t643;

    // 0x910e2cf873b0d1ca: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t644;
    *(uint8_t*)0x910e2cf873b0d1ae = t644;

    // 0x910e2cf873b0d1cc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t645;
    *(uint8_t*)0x910e2cf873b0d1ae = t645;

    // 0x910e2cf873b0d1ce: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t646;
    *(uint8_t*)0x910e2cf873b0d1ae = t646;

    // 0x910e2cf873b0d1d0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t647;
    *(uint8_t*)0x910e2cf873b0d1ae = t647;

    // 0x910e2cf873b0d1d2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t648;
    *(uint8_t*)0x910e2cf873b0d1ae = t648;

    // 0x910e2cf873b0d1d4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t649;
    *(uint8_t*)0x910e2cf873b0d1ae = t649;

    // 0x910e2cf873b0d1d6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t650;
    *(uint8_t*)0x910e2cf873b0d1ae = t650;

    // 0x910e2cf873b0d1d8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t651;
    *(uint8_t*)0x910e2cf873b0d1ae = t651;

    // 0x910e2cf873b0d1da: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t652;
    *(uint8_t*)0x910e2cf873b0d1ae = t652;

    // 0x910e2cf873b0d1dc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t653;
    *(uint8_t*)0x910e2cf873b0d1ae = t653;

    // 0x910e2cf873b0d1de: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t654;
    *(uint8_t*)0x910e2cf873b0d1ae = t654;

    // 0x910e2cf873b0d1e0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t655;
    *(uint8_t*)0x910e2cf873b0d1ae = t655;

    // 0x910e2cf873b0d1e2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t656;
    *(uint8_t*)0x910e2cf873b0d1ae = t656;

    // 0x910e2cf873b0d1e4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t657;
    *(uint8_t*)0x910e2cf873b0d1ae = t657;

    // 0x910e2cf873b0d1e6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t658;
    *(uint8_t*)0x910e2cf873b0d1ae = t658;

    // 0x910e2cf873b0d1e8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t659;
    *(uint8_t*)0x910e2cf873b0d1ae = t659;

    // 0x910e2cf873b0d1ea: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t660;
    *(uint8_t*)0x910e2cf873b0d1ae = t660;

    // 0x910e2cf873b0d1ec: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t661;
    *(uint8_t*)0x910e2cf873b0d1ae = t661;

    // 0x910e2cf873b0d1ee: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t662;
    *(uint8_t*)0x910e2cf873b0d1ae = t662;

    // 0x910e2cf873b0d1f0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t663;
    *(uint8_t*)0x910e2cf873b0d1ae = t663;

    // 0x910e2cf873b0d1f2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t664;
    *(uint8_t*)0x910e2cf873b0d1ae = t664;

    // 0x910e2cf873b0d1f4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t665;
    *(uint8_t*)0x910e2cf873b0d1ae = t665;

    // 0x910e2cf873b0d1f6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t666;
    *(uint8_t*)0x910e2cf873b0d1ae = t666;

    // 0x910e2cf873b0d1f8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t667;
    *(uint8_t*)0x910e2cf873b0d1ae = t667;

    // 0x910e2cf873b0d1fa: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t668;
    *(uint8_t*)0x910e2cf873b0d1ae = t668;

    // 0x910e2cf873b0d1fc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t669;
    *(uint8_t*)0x910e2cf873b0d1ae = t669;

    // 0x910e2cf873b0d1fe: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t670;
    *(uint8_t*)0x910e2cf873b0d1ae = t670;
```
