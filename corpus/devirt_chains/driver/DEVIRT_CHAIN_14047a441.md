# Devirtualized pseudocode — chain driver_14047a441

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047a441` |
| seed | `0x769b201c119e9b9c` |
| insns_emulated | `4000` |
| expected_insns | `5316` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142844e63` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3426 |
| raw mem_writes | 3377 |
| stmts after lifting | 6803 |
| constant-only writes before fold | 5289 |
| constant-only writes after fold  | 5289 |
| byte-stores coalesced | 380 |
| stmts killed by DCE | 4044 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xdff7d8a5bb55829a
   rcx = 0x2008a75944ca6f8e
   rdx = 0x2d1a0e33627bdfc2
   r12 = 0x3482195c895cabb9
   r13 = 0x573acf4f39282c17
   rsp = 0x7fff001feca8
   rip = 0x142844e6a
```

## CSE common sub-expressions

```
    t1 = (v12577 + v2058)
    t2 = zext<?>(v12959)
    t3 = zext<?>(v13000)
    t4 = zext<?>(v13008)
    t5 = zext<?>(v13016)
    t6 = zext<?>(v13019)
    t7 = concat(0x0, (extract<15:0>(v13019) + zext<?>(v13059)))
    t8 = zext<?>(v13073)
    t9 = zext<?>(v13082)
   t10 = zext<?>(v13090)
   t11 = concat(0x0, 0x0, 0x0, 0x0, v13099, v13100, v13101, v13102)
   t12 = (v13385 * v12703)
   t13 = (v13378 + v12677)
   t14 = (v13444 * v13387)
   t15 = (v13446 + v2782)
   t16 = (v13450 + 0xfffffffffffffd90)
   t17 = (v13458 - v13436)
   t18 = (v13474 + v13466)
   t19 = (v13436 + v13400)
   t20 = (v13499 + v13495)
   t21 = (v13400 + v13530)
   t22 = (v13541 & v13528)
   t23 = (v13400 >> 0x24)
   t24 = zext<?>(v13574)
   t25 = (v13575 << 0x24)
   t26 = (v13583 | v13543)
   t27 = (v13608 - v13590)
   t28 = (v17891 ^ v17887)
   t29 = (v17893 * v17887)
   t30 = (v17904 >> 0x3c)
   t31 = (v17913 >> 0x20)
   t32 = (v17915 >> (zext<64>(extract<7:0>(v17906)) & 0x3f))
   t33 = (v17931 ^ v17929)
   t34 = (v17935 * v17929)
   t35 = (v17946 >> 0x3c)
   t36 = (v17955 >> 0x20)
   t37 = (v17957 >> (zext<64>(extract<7:0>(v17948)) & 0x3f))
   t38 = (v17922 ^ v17900)
   t39 = (v17971 * v17887)
   t40 = (v17964 ^ v17942)
   t41 = (v17982 * v17929)
   t42 = (v17989 ^ v17978)
   t43 = (v18000 ^ v17993)
   t44 = (v18011 ^ v18009)
   t45 = (v18013 * v18009)
   t46 = (v18024 >> 0x3c)
   t47 = (v18033 >> 0x20)
   t48 = (v18035 >> (zext<64>(extract<7:0>(v18026)) & 0x3f))
   t49 = (v18042 ^ v18020)
   t50 = (v18049 * v18009)
   t51 = (v18056 ^ v17978)
   t52 = (v18067 ^ v18060)
   t53 = (v18069 | v18002)
   t54 = concat(extract<63:8>(v18002), ((v18144 == 1) ? 0x1 : 0x0))
   t55 = concat(extract<63:8>(v18002), 0x0)
   t56 = (v18157 ^ v18155)
   t57 = (v18159 * v18155)
   t58 = (v18170 >> 0x3c)
   t59 = (v18179 >> 0x20)
   t60 = (v18181 >> (zext<64>(extract<7:0>(v18172)) & 0x3f))
   t61 = (v18188 ^ v18166)
   t62 = (v18195 * v18155)
   t63 = (v18202 ^ v17978)
   t64 = concat(0x0, ((v18228 == 1) ? 0x1 : 0x0))
   t65 = (v18236 ^ v18234)
   t66 = (v18238 * v18234)
   t67 = (v18249 >> 0x3c)
   t68 = (v18258 >> 0x20)
   t69 = (v18260 >> (zext<64>(extract<7:0>(v18251)) & 0x3f))
   t70 = (v18267 ^ v18245)
   t71 = (v18283 * v18234)
   t72 = (v18290 ^ v17978)
   t73 = (v18312 - v17458)
   t74 = (v18314 - v17763)
   t75 = (v18346 + v18338)
   t76 = zext<?>(v18406)
   t77 = (v18409 - v18407)
   t78 = (v18463 - v18407)
   t79 = (v18407 + v18457)
   t80 = (v18465 - v18457)
   t81 = (v18411 - v18457)
   t82 = (v18542 & v18461)
   t83 = (v18544 + v18544)
   t84 = (v18461 + v18559)
   t85 = (v18561 - v18551)
   t86 = (v18563 & v18573)
   t87 = (v18582 >> 0x2a)
   t88 = (v18461 >> 0x29)
   t89 = zext<?>(v18598)
   t90 = zext<?>(v18614)
   t91 = (v18565 & v18573)
   t92 = zext<?>(v18638)
   t93 = zext<?>(v18647)
   t94 = (v18648 << 0x2a)
   t95 = (v18656 | v18623)
   t96 = (v18672 - v18663)
   t97 = (v18663 + v18684)
   t98 = (v18696 * v18670)
   t99 = (v18698 - v18688)
  t100 = (v18674 - v18714)
  t101 = (v19229 + v18764)
  t102 = (v19245 * v12634)
  t103 = (v19251 - v19237)
  t104 = (v19247 - v19237)
  t105 = (v19377 + v19385)
  t106 = (v19419 + v19445)
  t107 = (v19453 * v19445)
  t108 = (v19455 + v19419)
  t109 = (v19459 - v19449)
  t110 = (v19449 + v19410)
  t111 = (v19483 + v19475)
  t112 = (v20004 * v20006)
  t113 = (v20012 * v20006)
  t114 = (v20006 - v20029)
  t115 = (v20039 + v20031)
  t116 = (v20184 + v20051)
  t117 = (v20008 - v20186)
  t118 = (v20213 + v20205)
  t119 = (v20215 + v20180)
  t120 = (v20031 - v20235)
  t121 = (v20311 - v20279)
  t122 = (v20329 + v20321)
  t123 = (v20441 - v20443)
  t124 = (v20445 - v20404)
  t125 = (v20546 * v12690)
  t126 = (v20556 - v20443)
  t127 = (v20558 - v20404)
  t128 = (v20770 + v20404)
  t129 = (v22919 ^ v22904)
  t130 = (v22921 * v22904)
  t131 = (v22932 >> 0x3c)
  t132 = (v22941 >> 0x20)
  t133 = (v22943 >> (zext<64>(extract<7:0>(v22934)) & 0x3f))
  t134 = (v22950 ^ v22928)
  t135 = (v22986 * v22904)
  t136 = (v22999 ^ v22997)
  t137 = (v23003 * v22997)
  t138 = (v23014 >> 0x3c)
  t139 = (v23023 >> 0x20)
  t140 = (v23025 >> (zext<64>(extract<7:0>(v23016)) & 0x3f))
  t141 = (v23032 ^ v23010)
  t142 = (v23039 * v22997)
  t143 = (v23046 ^ v22993)
  t144 = (v23059 ^ v23057)
  t145 = (v23061 * v23057)
  t146 = (v23072 >> 0x3c)
  t147 = (v23081 >> 0x20)
  t148 = (v23083 >> (zext<64>(extract<7:0>(v23074)) & 0x3f))
  t149 = (v23097 + v23050)
  t150 = (v23090 ^ v23068)
  t151 = (v23107 * v23057)
  t152 = (v23114 ^ v22993)
  t153 = (v23127 ^ v23125)
  t154 = (v23129 * v23125)
  t155 = (v23140 >> 0x3c)
  t156 = (v23149 >> 0x20)
  t157 = (v23151 >> (zext<64>(extract<7:0>(v23142)) & 0x3f))
  t158 = (v23165 ^ v23118)
  t159 = (v23158 ^ v23136)
  t160 = (v23174 * v23125)
  t161 = (v23181 ^ v22993)
  t162 = (v23192 ^ v23185)
  t163 = (v23194 | v23167)
  t164 = concat(0x0, ((v23230 == 1) ? 0x1 : 0x0))
  t165 = (v23236 ^ v23234)
  t166 = (v23238 * v23234)
  t167 = (v23249 >> 0x3c)
  t168 = (v23258 >> 0x20)
  t169 = (v23260 >> (zext<64>(extract<7:0>(v23251)) & 0x3f))
  t170 = (v23267 ^ v23245)
  t171 = (v23291 * v23234)
  t172 = (v23298 ^ v22993)
  t173 = concat(0x0, ((v23324 == 1) ? 0x1 : 0x0))
  t174 = (v23334 ^ v23330)
  t175 = (v23336 * v23330)
  t176 = (v23347 >> 0x3c)
  t177 = (v23356 >> 0x20)
  t178 = (v23358 >> (zext<64>(extract<7:0>(v23349)) & 0x3f))
  t179 = zext<?>(v23372)
  t180 = (v23365 ^ v23343)
  t181 = (v23393 * v23330)
  t182 = (v23406 ^ v23404)
  t183 = (v23408 * v23404)
  t184 = (v23419 >> 0x3c)
  t185 = (v23428 >> 0x20)
  t186 = (v23430 >> (zext<64>(extract<7:0>(v23421)) & 0x3f))
  t187 = (v23437 ^ v23415)
  t188 = (v23444 * v23404)
  t189 = (v23400 ^ v23451)
  t190 = (v23462 ^ v23455)
  t191 = (v23473 ^ v23471)
  t192 = (v23475 * v23471)
  t193 = (v23486 >> 0x3c)
  t194 = (v23495 >> 0x20)
  t195 = (v23497 >> (zext<64>(extract<7:0>(v23488)) & 0x3f))
  t196 = (v23504 ^ v23482)
  t197 = (v23511 * v23471)
  t198 = (v23518 ^ v23451)
  t199 = (v23531 ^ v23529)
  t200 = (v23533 * v23529)
  t201 = (v23544 >> 0x3c)
  t202 = (v23553 >> 0x20)
  t203 = (v23555 >> (zext<64>(extract<7:0>(v23546)) & 0x3f))
  t204 = (v23569 ^ v23522)
  t205 = (v23571 | v23464)
  t206 = (v23562 ^ v23540)
  t207 = (v23585 * v23529)
  t208 = (v23592 ^ v23451)
  t209 = (v23603 ^ v23596)
  t210 = (v23099 * v23380)
  t211 = (v23625 - v23612)
  t212 = (v23605 | v23578)
  t213 = concat(0x0, ((v23657 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v23667)
  t215 = (v23690 ^ v23688)
  t216 = (v23692 * v23688)
  t217 = (v23703 >> 0x3c)
  t218 = (v23712 >> 0x20)
  t219 = (v23714 >> (zext<64>(extract<7:0>(v23705)) & 0x3f))
  t220 = (v23721 ^ v23699)
  t221 = (v23728 * v23688)
  t222 = (v23735 ^ v23451)
  t223 = (v23648 + v23612)
  t224 = (v23765 - v23757)
  t225 = (v23775 + v23767)
  t226 = (v23777 * v23675)
  t227 = (v23785 + v23757)
  t228 = -(v23997)
  t229 = (v24007 - v23831)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v12583)
  t315 = extract<55:48>(v12583)
  t316 = extract<47:40>(v12583)
  t317 = extract<39:32>(v12583)
  t318 = extract<31:24>(v12583)
  t319 = extract<23:16>(v12583)
  t320 = extract<15:8>(v12583)
  t321 = extract<63:56>(v12621)
  t322 = extract<55:48>(v12621)
  t323 = extract<47:40>(v12621)
  t324 = extract<39:32>(v12621)
  t325 = extract<31:24>(v12621)
  t326 = extract<23:16>(v12621)
  t327 = extract<15:8>(v12621)
  t328 = extract<63:56>(v12636)
  t329 = extract<55:48>(v12636)
  t330 = extract<47:40>(v12636)
  t331 = extract<39:32>(v12636)
  t332 = extract<31:24>(v12636)
  t333 = extract<23:16>(v12636)
  t334 = extract<15:8>(v12636)
  t335 = extract<63:56>(v12664)
  t336 = extract<55:48>(v12664)
  t337 = extract<47:40>(v12664)
  t338 = extract<39:32>(v12664)
  t339 = extract<31:24>(v12664)
  t340 = extract<23:16>(v12664)
  t341 = extract<15:8>(v12664)
  t342 = extract<63:56>(v12677)
  t343 = extract<55:48>(v12677)
  t344 = extract<47:40>(v12677)
  t345 = extract<39:32>(v12677)
  t346 = extract<31:24>(v12677)
  t347 = extract<23:16>(v12677)
  t348 = extract<15:8>(v12677)
  t349 = extract<63:56>(v12690)
  t350 = extract<55:48>(v12690)
  t351 = extract<47:40>(v12690)
  t352 = extract<39:32>(v12690)
  t353 = extract<31:24>(v12690)
  t354 = extract<23:16>(v12690)
  t355 = extract<15:8>(v12690)
  t356 = extract<31:0>(v12634)
  t357 = extract<63:56>(v12634)
  t358 = extract<55:48>(v12634)
  t359 = extract<47:40>(v12634)
  t360 = extract<39:32>(v12634)
  t361 = extract<31:24>(v12634)
  t362 = extract<23:16>(v12634)
  t363 = extract<15:8>(v12634)
  t364 = (v12959 & 0x1ffff)
  t365 = (v13016 >> 0x11)
  t366 = extract<31:0>(v13065)
  t367 = (v13073 << 0x11)
  t368 = (v13082 | v13008)
  t369 = extract<31:24>(v13090)
  t370 = extract<23:16>(v13090)
  t371 = extract<15:8>(v13090)
  t372 = extract<63:56>(v12703)
  t373 = extract<55:48>(v12703)
  t374 = extract<47:40>(v12703)
  t375 = extract<39:32>(v12703)
  t376 = extract<31:24>(v12703)
  t377 = extract<23:16>(v12703)
  t378 = extract<15:8>(v12703)
  t379 = extract<63:56>(v13507)
  t380 = extract<55:48>(v13507)
  t381 = extract<47:40>(v13507)
  t382 = extract<39:32>(v13507)
  t383 = extract<31:24>(v13507)
  t384 = extract<23:16>(v13507)
  t385 = extract<15:8>(v13507)
  t386 = (v13543 - v13534)
  t387 = ((extract<31:0>(v13559) + 0x600) + zext<?>(v13568))
  t388 = extract<63:56>(v13590)
  t389 = extract<55:48>(v13590)
  t390 = extract<47:40>(v13590)
  t391 = extract<39:32>(v13590)
  t392 = extract<31:24>(v13590)
  t393 = extract<23:16>(v13590)
  t394 = extract<15:8>(v13590)
  t395 = extract<63:56>(v13618)
  t396 = extract<55:48>(v13618)
  t397 = extract<47:40>(v13618)
  t398 = extract<39:32>(v13618)
  t399 = extract<31:24>(v13618)
  t400 = extract<23:16>(v13618)
  t401 = extract<15:8>(v13618)
  t402 = (v18206 - v18213)
  t403 = extract<63:56>(v18294)
  t404 = extract<55:48>(v18294)
  t405 = extract<47:40>(v18294)
  t406 = extract<39:32>(v18294)
  t407 = extract<31:24>(v18294)
  t408 = extract<23:16>(v18294)
  t409 = extract<15:8>(v18294)
  t410 = extract<31:0>(v12664)
  t411 = extract<63:56>(v18523)
  t412 = extract<55:48>(v18523)
  t413 = extract<47:40>(v18523)
  t414 = extract<39:32>(v18523)
  t415 = extract<31:24>(v18523)
  t416 = extract<23:16>(v18523)
  t417 = extract<15:8>(v18523)
  t418 = (extract<31:0>(v18591) & 0x126ea9)
  t419 = (v18575 - v18559)
  t420 = (extract<31:0>(v18584) + zext<?>(v18608))
  t421 = (v18575 - v18623)
  t422 = (v18614 - (v18598 + zext<?>(v18632)))
  t423 = (v18638 + 0x293754)
  t424 = extract<63:56>(v19155)
  t425 = extract<55:48>(v19155)
  t426 = extract<47:40>(v19155)
  t427 = extract<39:32>(v19155)
  t428 = extract<31:24>(v19155)
  t429 = extract<23:16>(v19155)
  t430 = extract<15:8>(v19155)
  t431 = extract<63:56>(v19297)
  t432 = extract<55:48>(v19297)
  t433 = extract<47:40>(v19297)
  t434 = extract<39:32>(v19297)
  t435 = extract<31:24>(v19297)
  t436 = extract<23:16>(v19297)
  t437 = extract<15:8>(v19297)
  t438 = extract<63:56>(v19389)
  t439 = extract<55:48>(v19389)
  t440 = extract<47:40>(v19389)
  t441 = extract<39:32>(v19389)
  t442 = extract<31:24>(v19389)
  t443 = extract<23:16>(v19389)
  t444 = extract<15:8>(v19389)
  t445 = extract<63:56>(v19497)
  t446 = extract<55:48>(v19497)
  t447 = extract<47:40>(v19497)
  t448 = extract<39:32>(v19497)
  t449 = extract<31:24>(v19497)
  t450 = extract<23:16>(v19497)
  t451 = extract<15:8>(v19497)
  t452 = extract<63:56>(v20014)
  t453 = extract<55:48>(v20014)
  t454 = extract<47:40>(v20014)
  t455 = extract<39:32>(v20014)
  t456 = extract<31:24>(v20014)
  t457 = extract<23:16>(v20014)
  t458 = extract<15:8>(v20014)
  t459 = extract<63:56>(v20186)
  t460 = extract<55:48>(v20186)
  t461 = extract<47:40>(v20186)
  t462 = extract<39:32>(v20186)
  t463 = extract<31:24>(v20186)
  t464 = extract<23:16>(v20186)
  t465 = extract<15:8>(v20186)
  t466 = extract<63:56>(v20331)
  t467 = extract<55:48>(v20331)
  t468 = extract<47:40>(v20331)
  t469 = extract<39:32>(v20331)
  t470 = extract<31:24>(v20331)
  t471 = extract<23:16>(v20331)
  t472 = extract<15:8>(v20331)
  t473 = extract<63:56>(v20404)
  t474 = extract<55:48>(v20404)
  t475 = extract<47:40>(v20404)
  t476 = extract<39:32>(v20404)
  t477 = extract<31:24>(v20404)
  t478 = extract<23:16>(v20404)
  t479 = extract<15:8>(v20404)
  t480 = extract<63:56>(v20751)
  t481 = extract<55:48>(v20751)
  t482 = extract<47:40>(v20751)
  t483 = extract<39:32>(v20751)
  t484 = extract<31:24>(v20751)
  t485 = extract<23:16>(v20751)
  t486 = extract<15:8>(v20751)
  t487 = extract<63:56>(v20794)
  t488 = extract<55:48>(v20794)
  t489 = extract<47:40>(v20794)
  t490 = extract<39:32>(v20794)
  t491 = extract<31:24>(v20794)
  t492 = extract<23:16>(v20794)
  t493 = extract<15:8>(v20794)
  t494 = extract<63:56>(v20997)
  t495 = extract<55:48>(v20997)
  t496 = extract<47:40>(v20997)
  t497 = extract<39:32>(v20997)
  t498 = extract<31:24>(v20997)
  t499 = extract<23:16>(v20997)
  t500 = extract<15:8>(v20997)
  t501 = extract<63:56>(v21037)
  t502 = extract<55:48>(v21037)
  t503 = extract<47:40>(v21037)
  t504 = extract<39:32>(v21037)
  t505 = extract<31:24>(v21037)
  t506 = extract<23:16>(v21037)
  t507 = extract<15:8>(v21037)
  t508 = extract<63:56>(v21139)
  t509 = extract<55:48>(v21139)
  t510 = extract<47:40>(v21139)
  t511 = extract<39:32>(v21139)
  t512 = extract<31:24>(v21139)
  t513 = extract<23:16>(v21139)
  t514 = extract<15:8>(v21139)
  t515 = extract<63:56>(v21172)
  t516 = extract<55:48>(v21172)
  t517 = extract<47:40>(v21172)
  t518 = extract<39:32>(v21172)
  t519 = extract<31:24>(v21172)
  t520 = extract<23:16>(v21172)
  t521 = extract<15:8>(v21172)
  t522 = extract<63:56>(v21211)
  t523 = extract<55:48>(v21211)
  t524 = extract<47:40>(v21211)
  t525 = extract<39:32>(v21211)
  t526 = extract<31:24>(v21211)
  t527 = extract<23:16>(v21211)
  t528 = extract<15:8>(v21211)
  t529 = extract<63:56>(v21224)
  t530 = extract<55:48>(v21224)
  t531 = extract<47:40>(v21224)
  t532 = extract<39:32>(v21224)
  t533 = extract<31:24>(v21224)
  t534 = extract<23:16>(v21224)
  t535 = extract<15:8>(v21224)
  t536 = extract<63:56>(v21237)
  t537 = extract<55:48>(v21237)
  t538 = extract<47:40>(v21237)
  t539 = extract<39:32>(v21237)
  t540 = extract<31:24>(v21237)
  t541 = extract<23:16>(v21237)
  t542 = extract<15:8>(v21237)
  t543 = extract<63:56>(v21250)
  t544 = extract<55:48>(v21250)
  t545 = extract<47:40>(v21250)
  t546 = extract<39:32>(v21250)
  t547 = extract<31:24>(v21250)
  t548 = extract<23:16>(v21250)
  t549 = extract<15:8>(v21250)
  t550 = extract<63:56>(v21263)
  t551 = extract<55:48>(v21263)
  t552 = extract<47:40>(v21263)
  t553 = extract<39:32>(v21263)
  t554 = extract<31:24>(v21263)
  t555 = extract<23:16>(v21263)
  t556 = extract<15:8>(v21263)
  t557 = extract<63:56>(v21276)
  t558 = extract<55:48>(v21276)
  t559 = extract<47:40>(v21276)
  t560 = extract<39:32>(v21276)
  t561 = extract<31:24>(v21276)
  t562 = extract<23:16>(v21276)
  t563 = extract<15:8>(v21276)
  t564 = extract<63:56>(v21725)
  t565 = extract<55:48>(v21725)
  t566 = extract<47:40>(v21725)
  t567 = extract<39:32>(v21725)
  t568 = extract<31:24>(v21725)
  t569 = extract<23:16>(v21725)
  t570 = extract<15:8>(v21725)
  t571 = (v23302 - v23309)
  t572 = (extract<31:0>(v23328) & extract<31:0>(v23232))
  t573 = extract<63:56>(v23373)
  t574 = extract<55:48>(v23373)
  t575 = extract<47:40>(v23373)
  t576 = extract<39:32>(v23373)
  t577 = extract<31:24>(v23372)
  t578 = extract<23:16>(v23372)
  t579 = extract<15:8>(v23372)
  t580 = ((v23657 == 0) ? 0x1 : 0x0)
  t581 = (extract<31:0>(v23661) & 0x1)
  t582 = extract<63:56>(v23668)
  t583 = extract<55:48>(v23668)
  t584 = extract<47:40>(v23668)
  t585 = extract<39:32>(v23668)
  t586 = extract<31:24>(v23667)
  t587 = extract<23:16>(v23667)
  t588 = extract<15:8>(v23667)
  t589 = extract<63:56>(v23739)
  t590 = extract<55:48>(v23739)
  t591 = extract<47:40>(v23739)
  t592 = extract<39:32>(v23739)
  t593 = extract<31:24>(v23739)
  t594 = extract<23:16>(v23739)
  t595 = extract<15:8>(v23739)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401d8f36: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404df648: mov rbp, rsp
    rbp = v2770;

    // 0x1404df652: mov r10, r12
    r10 = v2673;

    // 0x1404df686: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1404df698: mov r9, rdi
    r9 = v2805;

    // 0x1404df6ac: mov rsi, rdi
    rsi = v2805;

    // 0x1404df704: mov r15, rsi
    r15 = v2998;

    // 0x1404df72a: add rdi, rax
    rdi = v3015;

    // 0x1404df737: mov rsi, rdi
    rsi = v3025;

    // 0x1404df741: xor rsi, rdx
    rsi = v3033;

    // 0x1404df748: mov rcx, rsi
    rcx = v3055;

    // 0x1404df74f: mov rax, rsi
    rax = v3055;

    // 0x1404df76a: mov rsi, rdi
    rsi = v3025;

    // 0x1404df76d: xor rsi, rdx
    rsi = v3095;

    // 0x1404df774: mov rcx, rsi
    rcx = v3106;

    // 0x1404df77b: mov r12, rsi
    r12 = v3106;

    // 0x1404df78c: mov rcx, r12
    rcx = v3142;

    // 0x1404df7af: mov r13, rdx
    r13 = v3173;

    // 0x1404df7d3: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x1404df7ef: mov rax, rdi
    rax = v3228;

    // 0x1404df7ff: mov r8, rax
    r8 = v3252;

    // 0x1404df809: mov rax, rcx
    rax = v3148;

    // 0x1404df819: mov rsi, rcx
    rsi = v3148;

    // 0x1404df847: imul rcx, r15
    rcx = v3346;

    // 0x1404df8ae: mov rax, qword ptr [rbp - 0xc8]
    rax = v2844;

    // 0x1404df919: mov rax, r11
    rax = v3205;

    // 0x1404df9ac: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3389;

    // 0x1404dfa38: mov rax, qword ptr [rbp - 0x158]
    rax = v3439;

    // 0x1404dfa3f: mov r8, qword ptr [rbp - 8]
    r8 = v3996;

    // 0x1404dfb03: add r11, rax
    r11 = v4445;

    // 0x1404dfb0a: add r11, rcx
    r11 = v4476;

    // 0x1404dfb0d: mov rax, qword ptr [rbp - 0x40]
    rax = v3610;

    // 0x1404dfb22: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3148;

    // 0x1404dfb7c: mov r13, rsi
    r13 = v4662;

    // 0x1404dfb82: mov r14, r11
    r14 = v4495;

    // 0x1404dfc37: mov rax, qword ptr [rbp - 0xc8]
    rax = v2844;

    // 0x1404dfc40: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3148;

    // 0x1404dfc5b: mov r10, rcx
    r10 = v5009;

    // 0x1404dfcdc: mov r10, qword ptr [rbp - 0x40]
    r10 = v4605;

    // 0x1404dfdb0: mov r9, qword ptr [rbp - 8]
    r9 = v5105;

    // 0x1404dfe0a: mov rbx, rax
    rbx = v5706;

    // 0x1404dfe3f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5309;

    // 0x1404dfe4f: mov r15, rcx
    r15 = v5809;

    // 0x1404dfe79: mov rbx, rax
    rbx = v5885;

    // 0x1404dfe91: mov rcx, rsi
    rcx = v5799;

    // 0x1404dfef0: mov rax, qword ptr [rbp - 0x20]
    rax = v5009;

    // 0x1404dfefb: mov rax, rcx
    rax = v5938;

    // 0x1404dff08: mov rax, qword ptr [rbp - 0x10]
    rax = v4626;

    // 0x1404dff0f: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4746;

    // 0x1404dff19: mov rax, qword ptr [rbp - 0xd8]
    rax = v4928;

    // 0x1404dff40: mov r15, rax
    r15 = v6190;

    // 0x1404dff97: mov rax, qword ptr [rbp - 0x88]
    rax = v5520;

    // 0x1404dffa8: mov rcx, qword ptr [rbp - 8]
    rcx = v5599;

    // 0x1404dffb7: mov rax, qword ptr [rbp - 0xa8]
    rax = v6015;

    // 0x1404dffc9: mov rax, qword ptr [rbp - 0xb0]
    rax = v6058;

    // 0x1404e005d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4605;

    // 0x1404e00fc: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6015;

    // 0x1404e0109: mov rax, qword ptr [rbp - 0x68]
    rax = v5834;

    // 0x1404e0197: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6058;

    // 0x1404e01c4: mov rax, qword ptr [rbp - 0x10]
    rax = v6190;

    // 0x1404e01f3: mov rbx, rdx
    rbx = v7173;

    // 0x1404e0208: mov r9, rdx
    r9 = v7203;

    // 0x1404e023c: mov r11, qword ptr [rbp - 0x278]
    r11 = v6395;

    // 0x1404e024a: mov rcx, rax
    rcx = v7291;

    // 0x1404e028b: mov r9, rbx
    r9 = v7177;

    // 0x1404e029b: mov r12, rcx
    r12 = v7293;

    // 0x1404e02ea: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6317;

    // 0x1404e0305: mov rsi, qword ptr [rbp - 8]
    rsi = v6337;

    // 0x1404e0315: mov rax, qword ptr [rbp - 0x140]
    rax = v6651;

    // 0x1404e031c: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6712;

    // 0x1404e032c: mov rax, qword ptr [rbp - 0x128]
    rax = v6742;

    // 0x1404e0351: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5706;

    // 0x1404e035b: mov rax, qword ptr [rbp - 0x10]
    rax = v7114;

    // 0x1404e0375: mov rax, qword ptr [rbp - 0xa8]
    rax = v7203;

    // 0x1404e039d: mov r9, qword ptr [rbp - 0x40]
    r9 = v7430;

    // 0x1404e03a7: mov rax, r9
    rax = v7755;

    // 0x1404e03b7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6474;

    // 0x1404e03d5: mov r9, qword ptr [rbp - 0x298]
    r9 = v4892;

    // 0x1404e03e3: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4928;

    // 0x1404e0598: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6712;

    // 0x1404e05f8: mov r9, qword ptr [rbp - 8]
    r9 = v7557;

    // 0x1404e0639: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v7628;

    // 0x1404e064a: mov r9, qword ptr [rbp - 0x68]
    r9 = v6815;

    // 0x1404e06ea: mov r10, qword ptr [rbp - 0x90]
    r10 = v7796;

    // 0x1404e0700: mov rax, qword ptr [rbp - 0x1e0]
    rax = v5199;

    // 0x1404e0710: mov rcx, rax
    rcx = v8887;

    // 0x1404e0717: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5327;

    // 0x1404e071e: mov r11, qword ptr [rbp - 0x290]
    r11 = v6428;

    // 0x1404e0772: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6449;

    // 0x1404e077c: mov r14, qword ptr [rbp - 0x40]
    r14 = v7755;

    // 0x1404e0827: mov r13, qword ptr [rbp - 0x30]
    r13 = v8829;

    // 0x1404e08ac: mov rax, rcx
    rax = v9556;

    // 0x1404e08bf: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v3173;

    // 0x1404e08c6: mov rdx, rsi
    rdx = v9578;

    // 0x1404e08ee: mov rax, qword ptr [rbp - 0x1f8]
    rax = v3572;

    // 0x1404e09ae: mov rdi, rcx
    rdi = v9626;

    // 0x1404e09b8: mov r13, rdi
    r13 = v9932;

    // 0x1404e0a5e: mov r9, rax
    r9 = v10197;

    // 0x1404e0a65: mov rsi, rcx
    rsi = v10217;

    // 0x1404e0b9f: mov r10, r9
    r10 = v10213;

    // 0x1404e0d58: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10009;

    // 0x1404e0d87: mov r8, rax
    r8 = v11378;

    // 0x1404e0dbf: mov rdx, rax
    rdx = v11469;

    // 0x1404e0e11: mov rax, qword ptr [rbp - 0x18]
    rax = v10213;

    // 0x1404e0e77: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v10705;

    // 0x1404e0e9c: mov r10, qword ptr [rbp - 8]
    r10 = v10806;

    // 0x1404e0ebe: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10213;

    // 0x1404e0f88: mov r9, qword ptr [rbp - 0x10]
    r9 = v11326;

    // 0x1404e0fce: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11271;

    // 0x1404e1073: mov rax, qword ptr [rbp - 0x60]
    rax = v12265;

    // 0x1404e108b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11862;

    // 0x1404e10a3: mov rcx, qword ptr [rbp - 8]
    rcx = v11819;

    // 0x1404e10c2: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v2673;

    // 0x1404e10c9: add rax, qword ptr [rdx + 0x88]
    rax = t1;

    // 0x1404e10e9: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1404e10f3: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x1404e10fb: mov r14, qword ptr [rdx + 0x30]
    r14 = v2050;

    // 0x1404e10ff: mov rax, qword ptr [rdx + 0x50]
    rax = v2054;

    // 0x1404e110a: mov rcx, qword ptr [rdx + 0xa8]
    rcx = v2315;

    // 0x1404e1111: mov r12, qword ptr [rdx + 0xc0]
    r12 = v2390;

    // 0x1404e111f: mov rax, qword ptr [rdx + 0xe8]
    rax = v2051;

    // 0x1404e112a: mov rax, qword ptr [rdx + 0x100]
    rax = v2055;

    // 0x1404e1135: mov rax, qword ptr [rdx + 0x158]
    rax = v2059;

    // 0x1404e1140: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x1404e1147: mov r11, qword ptr [rbp - 0x2a8]
    r11 = v2922;

    // 0x1404e114e: mov r13, qword ptr [rbp - 0x2a0]
    r13 = v3354;

    // 0x1404e1161: mov rdx, rsi
    rdx = v12604;

    // 0x1404e1169: mov rbx, rdx
    rbx = v12724;

    // 0x1404e11a9: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2805;

    // 0x1404e11c8: mov r15, qword ptr [rbp - 0x2b8]
    r15 = v2879;

    // 0x1404e11e6: mov rsi, r13
    rsi = v12930;

    // 0x1404e11ec: mov r11, qword ptr [rbp - 0x198]
    r11 = v2998;

    // 0x1404e11f3: imul rsi, r11
    rsi = v12934;

    // 0x1404e1201: lea ebx, [rdi + r14]
    rbx = t2;

    // 0x1404e120c: mov r9d, ebx
    r9 = t2;

    // 0x1404e120f: sub ebx, r8d
    rbx = t2;

    // 0x1404e1212: sub ebx, r8d
    rbx = t2;

    // 0x1404e121b: and r9d, edx
    r9 = t3;

    // 0x1404e121e: and ebx, edx
    rbx = t4;

    // 0x1404e1220: mov edx, r14d
    rdx = t5;

    // 0x1404e1223: shr edx, 0x11
    rdx = t6;

    // 0x1404e1238: adc di, dx
    rdi = t7;

    // 0x1404e123b: sub edi, r8d
    rdi = t8;

    // 0x1404e123e: shl edi, 0x11
    rdi = t9;

    // 0x1404e1241: or edi, ebx
    rdi = t10;

    // 0x1404e1254: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2844;

    // 0x1404e127c: mov rdi, r13
    rdi = v12930;

    // 0x1404e1298: mov r9, rcx
    r9 = v12649;

    // 0x1404e12bb: imul rsi, r11
    rsi = v13217;

    // 0x1404e12d6: add rdx, rdi
    rdx = v13247;

    // 0x1404e12f3: mov r9, r10
    r9 = v13114;

    // 0x1404e1321: add rdi, r8
    rdi = v13315;

    // 0x1404e1328: mov rcx, qword ptr [rcx + r13]
    rcx = t11;

    // 0x1404e1355: mov rdx, rax
    rdx = v12703;

    // 0x1404e135f: imul r10, rax
    r10 = t12;

    // 0x1404e1375: mov rdi, rax
    rdi = v13421;

    // 0x1404e137c: add rsi, qword ptr [rbp - 0x38]
    rsi = t13;

    // 0x1404e138a: imul rax, rdx
    rax = t14;

    // 0x1404e138e: add rax, rbp
    rax = t15;

    // 0x1404e1391: add rax, -0x270
    rax = t16;

    // 0x1404e1397: sub rax, rsi
    rax = t17;

    // 0x1404e13a4: add rcx, rax
    rcx = t18;

    // 0x1404e13a7: mov rax, qword ptr [rbp - 0x258]
    rax = v2968;

    // 0x1404e13b4: imul rcx, rax
    rcx = v13476;

    // 0x1404e13b8: add rsi, r10
    rsi = t19;

    // 0x1404e13bb: add rsi, rcx
    rsi = t20;

    // 0x1404e13be: mov r8, rsi
    r8 = v13507;

    // 0x1404e13d2: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2805;

    // 0x1404e13d9: mov rcx, rdi
    rcx = v13530;

    // 0x1404e13df: lea rdx, [r10 + rdi]
    rdx = t21;

    // 0x1404e13e3: and rdx, rsi
    rdx = t22;

    // 0x1404e13e6: mov rsi, rdi
    rsi = v13530;

    // 0x1404e13ed: shr r10, 0x24
    r10 = t23;

    // 0x1404e13f4: adc r10d, esi
    r10 = t24;

    // 0x1404e13f7: shl r10, 0x24
    r10 = t25;

    // 0x1404e13fb: or r10, rdx
    r10 = t26;

    // 0x1404e1405: mov rcx, r13
    rcx = v12930;

    // 0x1404e1408: sub rcx, r10
    rcx = t27;

    // 0x1404e140b: imul rcx, rax
    rcx = v13610;

    // 0x1404e1445: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v3252;

    // 0x1404e1455: mov rdx, rcx
    rdx = v13695;

    // 0x1404e1465: mov rdx, qword ptr [rbp - 0x250]
    rdx = v3228;

    // 0x1404e14a4: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3389;

    // 0x1404e14f3: mov r12, qword ptr [rbp - 0x158]
    r12 = v3439;

    // 0x1404e1552: mov rax, r12
    rax = v13964;

    // 0x1404e155f: mov r12, rax
    r12 = v14130;

    // 0x1404e1615: add rdx, rax
    rdx = v14388;

    // 0x1404e164d: mov r15, rdx
    r15 = v14405;

    // 0x1404e1736: mov r13, rdx
    r13 = v14846;

    // 0x1404e17f8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v14793;

    // 0x1404e1833: mov rax, qword ptr [rbp - 0x38]
    rax = v14775;

    // 0x1404e1846: mov rcx, qword ptr [rbp - 0x168]
    rcx = v14552;

    // 0x1404e1867: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14793;

    // 0x1404e189d: mov r15, qword ptr [rbp - 0x38]
    r15 = v15230;

    // 0x1404e18aa: mov r12, qword ptr [rbp - 0x158]
    r12 = v14846;

    // 0x1404e18cc: mov rsi, r12
    rsi = v15406;

    // 0x1404e18e3: mov r10, rsi
    r10 = v15489;

    // 0x1404e1955: mov r9, qword ptr [rbp - 0x160]
    r9 = v15157;

    // 0x1404e1a0c: mov r15, rdi
    r15 = v15873;

    // 0x1404e1b22: mov rbx, r10
    rbx = v16329;

    // 0x1404e1b41: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13667;

    // 0x1404e1b4a: mov rdi, rdx
    rdi = v16466;

    // 0x1404e1b7b: mov r10, qword ptr [rbp - 0x60]
    r10 = v12709;

    // 0x1404e1b7f: mov rdi, r10
    rdi = v16567;

    // 0x1404e1b82: xor rdi, rsi
    rdi = v16565;

    // 0x1404e1b89: mov rcx, rdi
    rcx = v16578;

    // 0x1404e1b90: mov rdx, rdi
    rdx = v16578;

    // 0x1404e1b97: shr rdx, cl
    rdx = v16593;

    // 0x1404e1bb4: mov rsi, r10
    rsi = v16567;

    // 0x1404e1bb7: xor rsi, rax
    rsi = v16636;

    // 0x1404e1bbe: mov rcx, rsi
    rcx = v16647;

    // 0x1404e1bc5: mov rdi, rsi
    rdi = v16647;

    // 0x1404e1bf0: mov r8, r10
    r8 = v16567;

    // 0x1404e1bf3: xor r8, rdi
    r8 = v16704;

    // 0x1404e1bfa: mov rcx, r8
    rcx = v16715;

    // 0x1404e1c01: mov rsi, r8
    rsi = v16715;

    // 0x1404e1c1f: mov r8, r10
    r8 = v16567;

    // 0x1404e1c22: xor r8, rdi
    r8 = v16762;

    // 0x1404e1c29: mov rcx, r8
    rcx = v16773;

    // 0x1404e1c30: mov r9, r8
    r9 = v16773;

    // 0x1404e1c71: mov r9, r10
    r9 = v16567;

    // 0x1404e1c74: xor r9, rdi
    r9 = v16854;

    // 0x1404e1c7b: mov rcx, r9
    rcx = v16865;

    // 0x1404e1c82: mov r8, r9
    r8 = v16865;

    // 0x1404e1ca8: mov r9, rdx
    r9 = v16929;

    // 0x1404e1cb5: mov r14, qword ptr [rbp - 0x2c8]
    r14 = v3025;

    // 0x1404e1cbc: mov r8, r14
    r8 = v16935;

    // 0x1404e1cbf: xor r8, rdi
    r8 = v16933;

    // 0x1404e1cc6: mov rcx, r8
    rcx = v16946;

    // 0x1404e1ccd: mov rdx, r8
    rdx = v16946;

    // 0x1404e1cd4: shr rdx, cl
    rdx = v16961;

    // 0x1404e1cef: mov rdi, r14
    rdi = v16935;

    // 0x1404e1cf2: xor rdi, rsi
    rdi = v17004;

    // 0x1404e1cf9: mov rcx, rdi
    rcx = v17015;

    // 0x1404e1d00: mov r8, rdi
    r8 = v17015;

    // 0x1404e1d15: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2844;

    // 0x1404e1d1f: mov r11, qword ptr [rbp - 0x198]
    r11 = v2998;

    // 0x1404e1d37: sub rsi, rax
    rsi = v17083;

    // 0x1404e1d3a: imul rsi, rcx
    rsi = v17085;

    // 0x1404e1d64: mov r9, r14
    r9 = v16935;

    // 0x1404e1d67: xor r9, r8
    r9 = v17133;

    // 0x1404e1d6e: mov rcx, r9
    rcx = v17144;

    // 0x1404e1d75: mov r10, r9
    r10 = v17144;

    // 0x1404e1db5: mov r9, r14
    r9 = v16935;

    // 0x1404e1db8: xor r9, r8
    r9 = v17229;

    // 0x1404e1dbf: mov rcx, r9
    rcx = v17240;

    // 0x1404e1dc6: mov r10, r9
    r10 = v17240;

    // 0x1404e1dd7: mov r8, r11
    r8 = v17063;

    // 0x1404e1e01: mov r11, rdi
    r11 = v17333;

    // 0x1404e1e0e: mov r9, r14
    r9 = v16935;

    // 0x1404e1e11: xor r9, rdi
    r9 = v17337;

    // 0x1404e1e18: mov rcx, r9
    rcx = v17348;

    // 0x1404e1e1f: mov r10, r9
    r10 = v17348;

    // 0x1404e1e45: add rsi, rax
    rsi = v17093;

    // 0x1404e1e48: mov rcx, r10
    rcx = v17408;

    // 0x1404e1e5f: add rbx, rsi
    rbx = v17426;

    // 0x1404e1e6c: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2805;

    // 0x1404e1e73: mov r8, rsi
    r8 = v17468;

    // 0x1404e1e7d: mov rcx, r8
    rcx = v17479;

    // 0x1404e1e84: mov rdi, r8
    rdi = v17479;

    // 0x1404e1e98: mov r10, rsi
    r10 = v17468;

    // 0x1404e1e9b: mov r11, rsi
    r11 = v17468;

    // 0x1404e1ea5: mov rcx, r10
    rcx = v17521;

    // 0x1404e1eac: mov rsi, r10
    rsi = v17521;

    // 0x1404e1eb3: shr rsi, cl
    rsi = v17536;

    // 0x1404e1ede: mov r8, r11
    r8 = v17512;

    // 0x1404e1ee8: mov rcx, r8
    rcx = v17599;

    // 0x1404e1eef: mov r9, r8
    r9 = v17599;

    // 0x1404e1f1a: mov r9, r11
    r9 = v17512;

    // 0x1404e1f24: mov rcx, r9
    rcx = v17666;

    // 0x1404e1f2b: mov r10, r9
    r10 = v17666;

    // 0x1404e1f52: mov r12, qword ptr [rbp - 0x48]
    r12 = v13421;

    // 0x1404e1f6e: imul rax, r8
    rax = v17742;

    // 0x1404e1f89: mov r8, r11
    r8 = v17512;

    // 0x1404e1f93: mov rcx, r8
    rcx = v17801;

    // 0x1404e1f9a: mov r9, r8
    r9 = v17801;

    // 0x1404e1fb5: mov rcx, r9
    rcx = v17841;

    // 0x1404e1fd5: mov r14, qword ptr [rbp - 0x40]
    r14 = v12690;

    // 0x1404e1fd9: mov r9, r14
    r9 = v17889;

    // 0x1404e1fdc: xor r9, r8
    r9 = t28;

    // 0x1404e1fdf: imul r9, r8
    r9 = t29;

    // 0x1404e1fe3: mov rcx, r9
    rcx = v17900;

    // 0x1404e1fe6: shr rcx, 0x3c
    rcx = t30;

    // 0x1404e1fea: mov rdi, r9
    rdi = v17900;

    // 0x1404e1fed: shr rdi, 0x20
    rdi = t31;

    // 0x1404e1ff1: shr rdi, cl
    rdi = t32;

    // 0x1404e1ffe: mov r11, r14
    r11 = v17889;

    // 0x1404e2001: mov r15, r14
    r15 = v17889;

    // 0x1404e2004: xor r11, r10
    r11 = t33;

    // 0x1404e2007: imul r11, r10
    r11 = t34;

    // 0x1404e200b: mov rcx, r11
    rcx = v17942;

    // 0x1404e200e: shr rcx, 0x3c
    rcx = t35;

    // 0x1404e2012: mov r14, r11
    r14 = v17942;

    // 0x1404e2015: shr r14, 0x20
    r14 = t36;

    // 0x1404e2019: shr r14, cl
    r14 = t37;

    // 0x1404e201c: xor rdi, r9
    rdi = t38;

    // 0x1404e201f: imul rdi, r8
    rdi = t39;

    // 0x1404e2023: xor r14, r11
    r14 = t40;

    // 0x1404e2026: imul r14, r10
    r14 = t41;

    // 0x1404e202a: xor r14, rdi
    r14 = t42;

    // 0x1404e2037: xor r9, r14
    r9 = t43;

    // 0x1404e2044: mov r10, r15
    r10 = v17933;

    // 0x1404e2047: xor r10, r8
    r10 = t44;

    // 0x1404e204a: imul r10, r8
    r10 = t45;

    // 0x1404e204e: mov rcx, r10
    rcx = v18020;

    // 0x1404e2051: shr rcx, 0x3c
    rcx = t46;

    // 0x1404e2055: mov r11, r10
    r11 = v18020;

    // 0x1404e2058: shr r11, 0x20
    r11 = t47;

    // 0x1404e205c: shr r11, cl
    r11 = t48;

    // 0x1404e205f: xor r11, r10
    r11 = t49;

    // 0x1404e2062: imul r11, r8
    r11 = t50;

    // 0x1404e2066: xor r11, rdi
    r11 = t51;

    // 0x1404e2073: xor rcx, r11
    rcx = t52;

    // 0x1404e2081: mov r11, qword ptr [rbp - 0xb8]
    r11 = v13124;

    // 0x1404e208b: lea rdx, [rax + rsi]
    rdx = v17763;

    // 0x1404e20ab: or rcx, r9
    rcx = t53;

    // 0x1404e20ae: sete r9b
    r9 = t54;

    // 0x1404e20b2: and r9b, r11b
    r9 = t55;

    // 0x1404e20bf: mov r11, r15
    r11 = v17933;

    // 0x1404e20c2: xor r11, r10
    r11 = t56;

    // 0x1404e20c5: imul r11, r10
    r11 = t57;

    // 0x1404e20c9: mov rcx, r11
    rcx = v18166;

    // 0x1404e20cc: shr rcx, 0x3c
    rcx = t58;

    // 0x1404e20d0: mov r14, r11
    r14 = v18166;

    // 0x1404e20d3: shr r14, 0x20
    r14 = t59;

    // 0x1404e20d7: shr r14, cl
    r14 = t60;

    // 0x1404e20da: xor r14, r11
    r14 = t61;

    // 0x1404e20dd: imul r14, r10
    r14 = t62;

    // 0x1404e20e1: xor r14, rdi
    r14 = t63;

    // 0x1404e20f4: sete r10b
    r10 = t64;

    // 0x1404e20f8: mov r13, r10
    r13 = v18230;

    // 0x1404e2105: mov r11, r15
    r11 = v17933;

    // 0x1404e2108: xor r11, r10
    r11 = t65;

    // 0x1404e210b: imul r11, r10
    r11 = t66;

    // 0x1404e210f: mov rcx, r11
    rcx = v18245;

    // 0x1404e2112: shr rcx, 0x3c
    rcx = t67;

    // 0x1404e2116: mov r14, r11
    r14 = v18245;

    // 0x1404e2119: shr r14, 0x20
    r14 = t68;

    // 0x1404e211d: shr r14, cl
    r14 = t69;

    // 0x1404e2127: xor r14, r11
    r14 = t70;

    // 0x1404e212a: imul r14, r10
    r14 = t71;

    // 0x1404e212e: xor r14, rdi
    r14 = t72;

    // 0x1404e2138: mov rcx, r14
    rcx = v18294;

    // 0x1404e213b: sub rcx, rbx
    rcx = t73;

    // 0x1404e213e: sub rcx, rax
    rcx = t74;

    // 0x1404e2141: sub rcx, rsi
    rcx = v18322;

    // 0x1404e2144: sub rcx, r8
    rcx = v18330;

    // 0x1404e2151: add rax, rcx
    rax = t75;

    // 0x1404e215b: add rdx, r8
    rdx = v18356;

    // 0x1404e2166: add rdx, rax
    rdx = v18364;

    // 0x1404e2170: mov eax, dword ptr [rbp - 0x68]
    rax = t76;

    // 0x1404e2173: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12621;

    // 0x1404e2177: sub rsi, rax
    rsi = t77;

    // 0x1404e217a: or r12, qword ptr [rbp - 0x50]
    r12 = v17750;

    // 0x1404e217e: mov rcx, r12
    rcx = v18419;

    // 0x1404e2185: mov r9, qword ptr [rbp - 0x10]
    r9 = v17065;

    // 0x1404e218c: mov rbx, qword ptr [rbp - 0x70]
    rbx = v17379;

    // 0x1404e2190: or rcx, rbx
    rcx = v18441;

    // 0x1404e2193: imul rcx, rsi
    rcx = v18411;

    // 0x1404e2197: mov r8, qword ptr [rbp - 0x138]
    r8 = v12636;

    // 0x1404e219e: mov rdx, r8
    rdx = v18461;

    // 0x1404e21a1: sub rdx, rax
    rdx = t78;

    // 0x1404e21a4: add rax, rcx
    rax = t79;

    // 0x1404e21a7: sub rdx, rcx
    rdx = t80;

    // 0x1404e21aa: sub rsi, rcx
    rsi = t81;

    // 0x1404e21b2: add rax, rdx
    rax = v18473;

    // 0x1404e21b5: mov rcx, rsi
    rcx = v18489;

    // 0x1404e21b8: sub rcx, rdx
    rcx = v18509;

    // 0x1404e21bf: add rcx, rax
    rcx = v18501;

    // 0x1404e21d0: and rax, r8
    rax = t82;

    // 0x1404e21d3: add rax, rax
    rax = t83;

    // 0x1404e21e0: lea rdx, [r8 + rcx]
    rdx = t84;

    // 0x1404e21e4: mov rdi, rdx
    rdi = v18561;

    // 0x1404e21e7: sub rdx, rax
    rdx = t85;

    // 0x1404e21f4: and rdi, rax
    rdi = t86;

    // 0x1404e21f7: mov rsi, r8
    rsi = v18461;

    // 0x1404e21fa: shr rsi, 0x2a
    rsi = t87;

    // 0x1404e21fe: shr r8, 0x29
    r8 = t88;

    // 0x1404e2202: and r8d, 0x126ea9
    r8 = t89;

    // 0x1404e220c: adc esi, 0
    rsi = t90;

    // 0x1404e220f: and rdx, rax
    rdx = t91;

    // 0x1404e2215: sbb esi, r8d
    rsi = t92;

    // 0x1404e2218: add esi, 0x293754
    rsi = t93;

    // 0x1404e221e: shl rsi, 0x2a
    rsi = t94;

    // 0x1404e2222: or rsi, rdx
    rsi = t95;

    // 0x1404e2225: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12634;

    // 0x1404e222c: mov r11, rcx
    r11 = v18670;

    // 0x1404e222f: sub r11, rsi
    r11 = t96;

    // 0x1404e2232: mov rax, r11
    rax = v18674;

    // 0x1404e2235: imul rax, r9
    rax = v18682;

    // 0x1404e2239: add rsi, rax
    rsi = t97;

    // 0x1404e2246: imul rdi, rcx
    rdi = t98;

    // 0x1404e224a: sub rdi, rsi
    rdi = t99;

    // 0x1404e2251: add rax, rdi
    rax = v18684;

    // 0x1404e2254: sub r11, rax
    r11 = t100;

    // 0x1404e2257: mov r8, qword ptr [rbp - 0x180]
    r8 = v3213;

    // 0x1404e225e: mov rcx, r8
    rcx = v18730;

    // 0x1404e226f: mov rax, rcx
    rax = v18734;

    // 0x1404e2275: mov r9, rax
    r9 = v18745;

    // 0x1404e2280: imul r11, r12
    r11 = v18722;

    // 0x1404e229e: mov r10, rdx
    r10 = v18780;

    // 0x1404e22a1: add rax, r9
    rax = v18750;

    // 0x1404e22a7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v13590;

    // 0x1404e22ae: mov rdx, qword ptr [rbp - 0x130]
    rdx = v13618;

    // 0x1404e22b5: mov r8, qword ptr [rbp - 0x148]
    r8 = v16607;

    // 0x1404e22eb: mov r14, rax
    r14 = v18786;

    // 0x1404e22f2: mov r9, rax
    r9 = v18786;

    // 0x1404e2335: mov rdx, rax
    rdx = v18786;

    // 0x1404e2387: mov r9, qword ptr [rbp - 0xc0]
    r9 = v13507;

    // 0x1404e239d: mov r15, qword ptr [rbp - 0x198]
    r15 = v18387;

    // 0x1404e23b3: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v2673;

    // 0x1404e23c0: mov r15, qword ptr [rbp - 0x18]
    r15 = v18523;

    // 0x1404e23ed: add rdi, rsi
    rdi = v18688;

    // 0x1404e23f0: add rdi, r11
    rdi = t101;

    // 0x1404e23fd: imul rax, qword ptr [rbp - 0x98]
    rax = t102;

    // 0x1404e2405: mov rcx, r12
    rcx = v19222;

    // 0x1404e2408: sub rcx, rdi
    rcx = t103;

    // 0x1404e240b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v18122;

    // 0x1404e2413: sub rax, rdi
    rax = t104;

    // 0x1404e2416: sub rax, rcx
    rax = v19267;

    // 0x1404e2419: add rcx, rdi
    rcx = v19237;

    // 0x1404e241c: mov r14, qword ptr [rbp - 0x20]
    r14 = v18276;

    // 0x1404e2424: add rcx, rax
    rcx = v19283;

    // 0x1404e242b: mov rax, qword ptr [rbp - 0x1a8]
    rax = v17207;

    // 0x1404e2432: or rax, qword ptr [rbp - 0x258]
    rax = v19316;

    // 0x1404e2439: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v17120;

    // 0x1404e2447: mov r10, qword ptr [rbp - 0x28]
    r10 = v18419;

    // 0x1404e244b: or r10, rsi
    r10 = v19334;

    // 0x1404e2451: mov rsi, r10
    rsi = v19336;

    // 0x1404e245b: or rcx, r14
    rcx = v19327;

    // 0x1404e2461: imul rcx, qword ptr [rbp - 0xf8]
    rcx = v12583;

    // 0x1404e2473: mov r10, qword ptr [rbp - 8]
    r10 = v12557;

    // 0x1404e247b: add rcx, rax
    rcx = t105;

    // 0x1404e24a3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v17065;

    // 0x1404e24aa: mov r13, qword ptr [rbp - 0x70]
    r13 = v17379;

    // 0x1404e24ae: or rsi, r13
    rsi = v19429;

    // 0x1404e24b1: mov r11, qword ptr [rbp - 0x68]
    r11 = v12664;

    // 0x1404e24b5: lea rdi, [rcx + r11]
    rdi = t106;

    // 0x1404e24b9: imul rsi, rdi
    rsi = v19447;

    // 0x1404e24c7: imul r8, r11
    r8 = t107;

    // 0x1404e24cb: add r8, rcx
    r8 = t108;

    // 0x1404e24ce: sub r8, rsi
    r8 = t109;

    // 0x1404e24d1: add rsi, rax
    rsi = t110;

    // 0x1404e24de: add rdi, rsi
    rdi = t111;

    // 0x1404e24e5: add rdi, r8
    rdi = v19485;

    // 0x1404e24e8: mov rcx, qword ptr [rbp - 0x160]
    rcx = v16437;

    // 0x1404e24f2: mov rax, qword ptr [rbp - 0x168]
    rax = v16112;

    // 0x1404e251f: or rcx, rax
    rcx = v19551;

    // 0x1404e2530: mov rsi, r10
    rsi = v19383;

    // 0x1404e2536: mov rcx, qword ptr [rbp - 0x140]
    rcx = v10217;

    // 0x1404e2542: mov r8, rsi
    r8 = v19573;

    // 0x1404e2545: mov r14, rsi
    r14 = v19573;

    // 0x1404e2555: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3213;

    // 0x1404e255c: mov rcx, rdx
    rcx = v19612;

    // 0x1404e2563: add rax, rcx
    rax = v19567;

    // 0x1404e2566: imul rax, rbx
    rax = v19620;

    // 0x1404e256a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v12724;

    // 0x1404e2571: add rbx, rax
    rbx = v19628;

    // 0x1404e2574: mov r10, rcx
    r10 = v19616;

    // 0x1404e2584: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v2673;

    // 0x1404e25a0: or r8, r11
    r8 = v19698;

    // 0x1404e25b8: mov r14, r13
    r14 = v19436;

    // 0x1404e25bb: add rax, rdi
    rax = v19628;

    // 0x1404e25c7: mov r8, rdx
    r8 = v19612;

    // 0x1404e25e2: add rdi, rbx
    rdi = v19634;

    // 0x1404e25e5: imul rsi, qword ptr [rbp - 0x28]
    rsi = v19782;

    // 0x1404e25f8: sub rdx, rcx
    rdx = v19818;

    // 0x1404e25fb: add rdi, rcx
    rdi = v19834;

    // 0x1404e2603: add rdi, rdx
    rdi = v19854;

    // 0x1404e2617: mov rax, qword ptr [rbp - 0x260]
    rax = v2818;

    // 0x1404e2637: mov rsi, rcx
    rsi = v19898;

    // 0x1404e263e: mov rcx, rax
    rcx = v19879;

    // 0x1404e2659: mov r9, qword ptr [rbp - 0x178]
    r9 = v3148;

    // 0x1404e267b: add rcx, rsi
    rcx = v19940;

    // 0x1404e267e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v17065;

    // 0x1404e2682: imul rcx, rsi
    rcx = v19942;

    // 0x1404e26ae: mov r13, qword ptr [rbp - 0x88]
    r13 = v12703;

    // 0x1404e26b5: imul r8, r13
    r8 = t112;

    // 0x1404e26c3: imul rcx, r13
    rcx = t113;

    // 0x1404e26ce: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2805;

    // 0x1404e26d5: sub r13, rcx
    r13 = t114;

    // 0x1404e26e2: add r15, r13
    r15 = t115;

    // 0x1404e26e5: mov rax, rsi
    rax = v19950;

    // 0x1404e26e8: imul r15, rsi
    r15 = v20041;

    // 0x1404e2705: add rbx, rsi
    rbx = v20061;

    // 0x1404e2708: imul rbx, rax
    rbx = v20063;

    // 0x1404e2713: mov rdx, qword ptr [rbp - 0x268]
    rdx = v2831;

    // 0x1404e2728: mov rdi, rax
    rdi = v20088;

    // 0x1404e274f: add rdi, rax
    rdi = v20119;

    // 0x1404e275a: sub rax, rdi
    rax = v20119;

    // 0x1404e275d: add r11, rax
    r11 = v20139;

    // 0x1404e276e: add r10, rax
    r10 = v20139;

    // 0x1404e278c: mov rax, rcx
    rax = v20029;

    // 0x1404e278f: add rax, r15
    rax = t116;

    // 0x1404e2799: sub r8, rax
    r8 = t117;

    // 0x1404e27a6: add rcx, r8
    rcx = t118;

    // 0x1404e27a9: add rcx, r9
    rcx = t119;

    // 0x1404e27b0: add r15, rcx
    r15 = v20051;

    // 0x1404e27b3: sub r13, r15
    r13 = t120;

    // 0x1404e27d5: sub r15, r8
    r15 = v20265;

    // 0x1404e27d8: imul r15, qword ptr [rbp - 0x50]
    r15 = v20267;

    // 0x1404e27dd: add r15, r8
    r15 = v20275;

    // 0x1404e27e0: mov r8, qword ptr [rbp - 0x158]
    r8 = v17841;

    // 0x1404e27fc: mov r8, qword ptr [rbp - 0x150]
    r8 = v18294;

    // 0x1404e2803: sub r8, r15
    r8 = t121;

    // 0x1404e2806: sub r8, r12
    r8 = v20313;

    // 0x1404e2813: add rax, r8
    rax = t122;

    // 0x1404e281a: mov rax, qword ptr [rbp - 8]
    rax = v19985;

    // 0x1404e2841: mov rdx, qword ptr [rbp - 0x28]
    rdx = v18419;

    // 0x1404e2845: mov r8, r13
    r8 = v20243;

    // 0x1404e2848: imul r8, rdx
    r8 = v20402;

    // 0x1404e2850: sub rsi, rax
    rsi = v20367;

    // 0x1404e2860: imul r13, rdx
    r13 = v20429;

    // 0x1404e2864: mov rax, qword ptr [rbp - 0x30]
    rax = v13350;

    // 0x1404e2868: mov r9, qword ptr [rbp - 0x100]
    r9 = v20186;

    // 0x1404e286f: sub rax, r9
    rax = t123;

    // 0x1404e2872: sub rax, r8
    rax = t124;

    // 0x1404e2875: sub rax, rcx
    rax = v20453;

    // 0x1404e2878: mov rbx, qword ptr [rbp - 0x38]
    rbx = v18122;

    // 0x1404e2898: sub rsi, r14
    rsi = v20486;

    // 0x1404e28a8: mov r8, qword ptr [rbp - 0x98]
    r8 = v19336;

    // 0x1404e28b3: sub r10, r11
    r10 = v20161;

    // 0x1404e28b6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v18276;

    // 0x1404e28c8: imul rsi, qword ptr [rbp - 0x40]
    rsi = t125;

    // 0x1404e28d1: mov rax, qword ptr [rbp - 0xc8]
    rax = v20014;

    // 0x1404e28d8: sub rax, r9
    rax = t126;

    // 0x1404e28db: sub rax, qword ptr [rbp - 0x48]
    rax = t127;

    // 0x1404e28df: sub rax, rcx
    rax = v20566;

    // 0x1404e28e2: sub rax, qword ptr [rbp - 0x30]
    rax = v20574;

    // 0x1404e28f1: mov rax, qword ptr [rbp - 0x18]
    rax = v20331;

    // 0x1404e2901: or rdx, r8
    rdx = v20526;

    // 0x1404e2904: mov r8, qword ptr [rbp - 0x180]
    r8 = v19881;

    // 0x1404e290b: mov r9, qword ptr [rbp - 0x90]
    r9 = v19952;

    // 0x1404e2912: add r8, r9
    r8 = v20635;

    // 0x1404e2915: mov rax, qword ptr [rbp - 0x68]
    rax = v19898;

    // 0x1404e291c: mov r9, qword ptr [rbp - 8]
    r9 = v20352;

    // 0x1404e2920: add r8, r9
    r8 = v20637;

    // 0x1404e2923: sub rax, r9
    rax = v20647;

    // 0x1404e2926: imul rax, rdx
    rax = v20665;

    // 0x1404e292d: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v2673;

    // 0x1404e2951: mov rax, qword ptr [rbp - 0x10]
    rax = v20096;

    // 0x1404e2955: add rax, rdx
    rax = v20702;

    // 0x1404e2958: add rdi, rax
    rdi = v20708;

    // 0x1404e295b: add rdi, r11
    rdi = v20528;

    // 0x1404e295e: add rdi, r10
    rdi = v20542;

    // 0x1404e2968: add rsi, qword ptr [rbp - 0x40]
    rsi = v12690;

    // 0x1404e2973: add rcx, qword ptr [rbp - 0x100]
    rcx = v20186;

    // 0x1404e297a: add rcx, qword ptr [rbp - 0x48]
    rcx = t128;

    // 0x1404e297e: add rcx, qword ptr [rbp - 0x30]
    rcx = v20778;

    // 0x1404e2982: add rcx, qword ptr [rbp - 0xc8]
    rcx = v20786;

    // 0x1404e2990: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12608;

    // 0x1404e299a: add r15, r12
    r15 = v20815;

    // 0x1404e29aa: add rax, qword ptr [rbp - 0x18]
    rax = v20833;

    // 0x1404e2a01: add rax, qword ptr [rbp - 0xe8]
    rax = v12651;

    // 0x1404e2a0f: add rax, qword ptr [rbp - 0x178]
    rax = v20929;

    // 0x1404e2a19: add rax, r14
    rax = v20945;

    // 0x1404e2a1c: add rax, rbx
    rax = v20953;

    // 0x1404e2a33: mov r12, r8
    r12 = v20685;

    // 0x1404e2a3d: pop rbp
    rbp = v2057;

    // 0x142844331: mov rbp, rsp
    rbp = v21002;

    // 0x142844334: sub rsp, 0x188
    rsp = 0x7fff001feca8;

    // 0x14284433b: mov rax, qword ptr [r12]
    rax = v19127;

    // 0x142844343: mov rax, qword ptr [r12 + 8]
    rax = v19155;

    // 0x142844358: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x142844360: mov r13, qword ptr [r12 + 0x198]
    r13 = v20841;

    // 0x1428443a4: mov rdx, rcx
    rdx = v21111;

    // 0x1428443b7: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1428443c3: imul rsi, r15
    rsi = v21131;

    // 0x1428443cd: mov rbx, qword ptr [r12 + 0x88]
    rbx = v19389;

    // 0x1428443dc: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1428443eb: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v19858;

    // 0x1428443fa: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x142844409: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142844418: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x142844427: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142844436: mov r8, qword ptr [r12 + 0x158]
    r8 = v20751;

    // 0x142844445: mov rdx, qword ptr [r12 + 0x170]
    rdx = v20794;

    // 0x14284446c: mov rdx, rcx
    rdx = v21111;

    // 0x14284447f: imul rsi, r15
    rsi = v21323;

    // 0x1428444a4: mov rdx, rcx
    rdx = v21111;

    // 0x1428444b7: imul rsi, r15
    rsi = v21385;

    // 0x1428444dc: mov rdx, rcx
    rdx = v21111;

    // 0x1428444ef: imul rsi, r15
    rsi = v21447;

    // 0x142844514: mov rdx, rcx
    rdx = v21111;

    // 0x142844527: imul rsi, r15
    rsi = v21509;

    // 0x14284454c: mov rdx, rcx
    rdx = v21111;

    // 0x14284455f: imul rsi, r15
    rsi = v21571;

    // 0x142844584: mov rdx, rcx
    rdx = v21111;

    // 0x142844597: imul rsi, r15
    rsi = v21633;

    // 0x1428445bc: mov rdx, rcx
    rdx = v21111;

    // 0x1428445cf: imul rsi, r15
    rsi = v21695;

    // 0x1428445e3: mov rsi, qword ptr [rbp - 0x110]
    rsi = v21250;

    // 0x142844636: imul rax, r15
    rax = v21806;

    // 0x142844666: mov r8, qword ptr [rbp - 0xd8]
    r8 = v21185;

    // 0x142844680: imul rdx, r15
    rdx = v21881;

    // 0x1428446b8: imul r11, r15
    r11 = v21948;

    // 0x142844720: mov r9, rdi
    r9 = v22065;

    // 0x142844723: mov rax, rcx
    rax = v21111;

    // 0x142844729: sub rax, rdx
    rax = v22071;

    // 0x14284473c: add r11, rdx
    r11 = v22097;

    // 0x142844743: add r11, rdi
    r11 = v22105;

    // 0x142844767: mov r11, r8
    r11 = v21861;

    // 0x14284477d: imul rdi, r15
    rdi = v22174;

    // 0x1428447a4: mov r14, r11
    r14 = v22154;

    // 0x1428447c2: add rdx, r8
    rdx = v22260;

    // 0x1428447d6: mov rax, rcx
    rax = v21111;

    // 0x1428447f9: add rdi, rdx
    rdi = v22327;

    // 0x14284480d: mov rdx, rcx
    rdx = v21111;

    // 0x142844827: mov r8, r10
    r8 = v21063;

    // 0x14284482a: add rsi, rdi
    rsi = v22387;

    // 0x14284483e: mov rdx, rcx
    rdx = v21111;

    // 0x142844858: add rsi, rdi
    rsi = v22449;

    // 0x14284486c: mov rdx, rcx
    rdx = v21111;

    // 0x142844886: add rsi, rdi
    rsi = v22509;

    // 0x14284489d: mov rdx, rcx
    rdx = v21111;

    // 0x1428448b7: add rsi, rdi
    rsi = v22569;

    // 0x1428448ce: mov rdx, rcx
    rdx = v21111;

    // 0x1428448e8: add rsi, rdi
    rsi = v22629;

    // 0x1428448ff: mov rdx, rcx
    rdx = v21111;

    // 0x142844920: add rsi, r10
    rsi = v22700;

    // 0x142844958: sub rax, r10
    rax = v22767;

    // 0x142844968: mov rax, rsi
    rax = v22729;

    // 0x14284496e: add rax, r10
    rax = v22795;

    // 0x142844979: add rax, rcx
    rax = v22803;

    // 0x14284498d: mov rcx, r8
    rcx = v22395;

    // 0x1428449cc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v21276;

    // 0x1428449d0: mov r12, rdx
    r12 = v22917;

    // 0x1428449d3: xor r12, r11
    r12 = t129;

    // 0x1428449d6: imul r12, r11
    r12 = t130;

    // 0x1428449da: mov rcx, r12
    rcx = v22928;

    // 0x1428449dd: shr rcx, 0x3c
    rcx = t131;

    // 0x1428449e1: mov r10, r12
    r10 = v22928;

    // 0x1428449e4: shr r10, 0x20
    r10 = t132;

    // 0x1428449e8: shr r10, cl
    r10 = t133;

    // 0x142844a02: xor r10, r12
    r10 = t134;

    // 0x142844a05: imul r10, r11
    r10 = t135;

    // 0x142844a13: mov r11, rdx
    r11 = v22917;

    // 0x142844a16: mov rdi, rdx
    rdi = v22917;

    // 0x142844a19: xor r11, rax
    r11 = t136;

    // 0x142844a1c: imul r11, rax
    r11 = t137;

    // 0x142844a20: mov rcx, r11
    rcx = v23010;

    // 0x142844a23: shr rcx, 0x3c
    rcx = t138;

    // 0x142844a27: mov r12, r11
    r12 = v23010;

    // 0x142844a2a: shr r12, 0x20
    r12 = t139;

    // 0x142844a2e: shr r12, cl
    r12 = t140;

    // 0x142844a31: xor r12, r11
    r12 = t141;

    // 0x142844a34: imul r12, rax
    r12 = t142;

    // 0x142844a38: xor r12, r10
    r12 = t143;

    // 0x142844a45: mov rax, rdi
    rax = v23001;

    // 0x142844a48: xor rax, rdx
    rax = t144;

    // 0x142844a4b: imul rax, rdx
    rax = t145;

    // 0x142844a4f: mov rcx, rax
    rcx = v23068;

    // 0x142844a52: shr rcx, 0x3c
    rcx = t146;

    // 0x142844a56: mov r11, rax
    r11 = v23068;

    // 0x142844a59: shr r11, 0x20
    r11 = t147;

    // 0x142844a5d: shr r11, cl
    r11 = t148;

    // 0x142844a6a: add r8, r12
    r8 = t149;

    // 0x142844a6d: xor r11, rax
    r11 = t150;

    // 0x142844a70: imul r11, rdx
    r11 = t151;

    // 0x142844a74: xor r11, r10
    r11 = t152;

    // 0x142844a81: mov rdx, rdi
    rdx = v23001;

    // 0x142844a84: xor rdx, rax
    rdx = t153;

    // 0x142844a87: imul rdx, rax
    rdx = t154;

    // 0x142844a8b: mov rcx, rdx
    rcx = v23136;

    // 0x142844a8e: shr rcx, 0x3c
    rcx = t155;

    // 0x142844a92: mov r12, rdx
    r12 = v23136;

    // 0x142844a95: shr r12, 0x20
    r12 = t156;

    // 0x142844a99: shr r12, cl
    r12 = t157;

    // 0x142844aa6: xor rcx, r11
    rcx = t158;

    // 0x142844aa9: xor r12, rdx
    r12 = t159;

    // 0x142844aac: imul r12, rax
    r12 = t160;

    // 0x142844ab0: xor r12, r10
    r12 = t161;

    // 0x142844abd: xor rax, r12
    rax = t162;

    // 0x142844ac0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v22876;

    // 0x142844acf: or rax, rcx
    rax = t163;

    // 0x142844ad2: sete r11b
    r11 = t164;

    // 0x142844ae0: mov rdx, rdi
    rdx = v23001;

    // 0x142844ae3: xor rdx, rax
    rdx = t165;

    // 0x142844ae6: imul rdx, rax
    rdx = t166;

    // 0x142844aea: mov rcx, rdx
    rcx = v23245;

    // 0x142844aed: shr rcx, 0x3c
    rcx = t167;

    // 0x142844af1: mov r12, rdx
    r12 = v23245;

    // 0x142844af4: shr r12, 0x20
    r12 = t168;

    // 0x142844af8: shr r12, cl
    r12 = t169;

    // 0x142844b05: mov r14, qword ptr [rbp - 0x108]
    r14 = v21820;

    // 0x142844b0c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v21901;

    // 0x142844b14: xor r12, rdx
    r12 = t170;

    // 0x142844b17: imul r12, rax
    r12 = t171;

    // 0x142844b1b: xor r12, r10
    r12 = t172;

    // 0x142844b2d: sete cl
    rcx = t173;

    // 0x142844b30: mov r10, rcx
    r10 = v23326;

    // 0x142844b3d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v21139;

    // 0x142844b44: mov rdx, rdi
    rdx = v23332;

    // 0x142844b47: xor rdx, rax
    rdx = t174;

    // 0x142844b4a: imul rdx, rax
    rdx = t175;

    // 0x142844b4e: mov rcx, rdx
    rcx = v23343;

    // 0x142844b51: shr rcx, 0x3c
    rcx = t176;

    // 0x142844b55: mov r12, rdx
    r12 = v23343;

    // 0x142844b58: shr r12, 0x20
    r12 = t177;

    // 0x142844b5c: shr r12, cl
    r12 = t178;

    // 0x142844b5f: and r10d, r11d
    r10 = t179;

    // 0x142844b62: mov r14, r10
    r14 = v23373;

    // 0x142844b6c: xor r12, rdx
    r12 = t180;

    // 0x142844b6f: imul r12, rax
    r12 = t181;

    // 0x142844b7d: mov rdx, rdi
    rdx = v23332;

    // 0x142844b80: xor rdx, rax
    rdx = t182;

    // 0x142844b83: imul rdx, rax
    rdx = t183;

    // 0x142844b87: mov rcx, rdx
    rcx = v23415;

    // 0x142844b8a: shr rcx, 0x3c
    rcx = t184;

    // 0x142844b8e: mov rsi, rdx
    rsi = v23415;

    // 0x142844b91: shr rsi, 0x20
    rsi = t185;

    // 0x142844b95: shr rsi, cl
    rsi = t186;

    // 0x142844b98: xor rsi, rdx
    rsi = t187;

    // 0x142844b9b: imul rsi, rax
    rsi = t188;

    // 0x142844b9f: xor r12, rsi
    r12 = t189;

    // 0x142844bac: xor r10, r12
    r10 = t190;

    // 0x142844bb9: mov rdx, rdi
    rdx = v23332;

    // 0x142844bbc: xor rdx, rax
    rdx = t191;

    // 0x142844bbf: imul rdx, rax
    rdx = t192;

    // 0x142844bc3: mov rcx, rdx
    rcx = v23482;

    // 0x142844bc6: shr rcx, 0x3c
    rcx = t193;

    // 0x142844bca: mov r11, rdx
    r11 = v23482;

    // 0x142844bcd: shr r11, 0x20
    r11 = t194;

    // 0x142844bd1: shr r11, cl
    r11 = t195;

    // 0x142844bd4: xor r11, rdx
    r11 = t196;

    // 0x142844bd7: imul r11, rax
    r11 = t197;

    // 0x142844bdb: xor r11, rsi
    r11 = t198;

    // 0x142844be8: mov rdx, rdi
    rdx = v23332;

    // 0x142844beb: xor rdx, rax
    rdx = t199;

    // 0x142844bee: imul rdx, rax
    rdx = t200;

    // 0x142844bf2: mov rcx, rdx
    rcx = v23540;

    // 0x142844bf5: shr rcx, 0x3c
    rcx = t201;

    // 0x142844bf9: mov r12, rdx
    r12 = v23540;

    // 0x142844bfc: shr r12, 0x20
    r12 = t202;

    // 0x142844c00: shr r12, cl
    r12 = t203;

    // 0x142844c0d: xor rcx, r11
    rcx = t204;

    // 0x142844c10: or rcx, r10
    rcx = t205;

    // 0x142844c13: xor r12, rdx
    r12 = t206;

    // 0x142844c16: imul r12, rax
    r12 = t207;

    // 0x142844c1a: xor r12, rsi
    r12 = t208;

    // 0x142844c27: xor rax, r12
    rax = t209;

    // 0x142844c2a: imul r8, r14
    r8 = t210;

    // 0x142844c3e: sub r11, r8
    r11 = t211;

    // 0x142844c48: imul r11, rdx
    r11 = v23627;

    // 0x142844c4c: or rax, rcx
    rax = t212;

    // 0x142844c54: sete al
    rax = t213;

    // 0x142844c5b: and eax, r15d
    rax = t214;

    // 0x142844c5e: mov r10, rax
    r10 = v23668;

    // 0x142844c6f: mov rdx, rdi
    rdx = v23332;

    // 0x142844c72: xor rdx, rax
    rdx = t215;

    // 0x142844c75: imul rdx, rax
    rdx = t216;

    // 0x142844c79: mov rcx, rdx
    rcx = v23699;

    // 0x142844c7c: shr rcx, 0x3c
    rcx = t217;

    // 0x142844c80: mov rdi, rdx
    rdi = v23699;

    // 0x142844c83: shr rdi, 0x20
    rdi = t218;

    // 0x142844c87: shr rdi, cl
    rdi = t219;

    // 0x142844c8a: xor rdi, rdx
    rdi = t220;

    // 0x142844c8d: imul rdi, rax
    rdi = t221;

    // 0x142844c91: xor rdi, rsi
    rdi = t222;

    // 0x142844c9b: add r11, r8
    r11 = t223;

    // 0x142844c9e: mov rax, rdi
    rax = v23739;

    // 0x142844ca1: sub rax, r11
    rax = t224;

    // 0x142844cae: add rsi, rax
    rsi = t225;

    // 0x142844cb1: imul rsi, r10
    rsi = t226;

    // 0x142844cbf: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v21198;

    // 0x142844cc6: mov rdx, rdi
    rdx = v23791;

    // 0x142844cc9: xor rdx, rax
    rdx = v23789;

    // 0x142844cd0: mov rcx, rdx
    rcx = v23802;

    // 0x142844cd7: mov r10, rdx
    r10 = v23802;

    // 0x142844ce1: add rsi, r11
    rsi = t227;

    // 0x142844ce7: imul r10, rax
    r10 = 0x1e8ab04736c9c827;

    // 0x142844cf5: mov rdx, rdi
    rdx = v23791;

    // 0x142844cf8: mov r8, rdi
    r8 = v23791;

    // 0x142844cfb: xor rdx, rax
    rdx = v23850;

    // 0x142844d02: mov rcx, rdx
    rcx = v23863;

    // 0x142844d09: mov rdi, rdx
    rdi = v23863;

    // 0x142844d34: mov rdx, r8
    rdx = v23854;

    // 0x142844d37: xor rdx, rax
    rdx = v23919;

    // 0x142844d3e: mov rcx, rdx
    rcx = v23930;

    // 0x142844d45: mov rdi, rdx
    rdi = v23930;

    // 0x142844d66: mov rax, qword ptr [rbp - 0xb8]
    rax = v22007;

    // 0x142844d72: mov r11, rsi
    r11 = v23831;

    // 0x142844d75: neg r11
    r11 = t228;

    // 0x142844d82: sub rbx, rsi
    rbx = t229;

    // 0x142844d8f: imul rbx, rdx
    rbx = 0x0;

    // 0x142844da4: mov rdi, r8
    rdi = v23854;

    // 0x142844da7: xor rdi, rdx
    rdi = v24043;

    // 0x142844daa: imul rdi, rdx
    rdi = 0xf4cd303df7fea91;

    // 0x142844dae: mov rcx, rdi
    rcx = v24054;

    // 0x142844db5: mov r12, rdi
    r12 = v24054;

    // 0x142844dbc: shr r12, cl
    r12 = v24069;

    // 0x142844dc9: mov r14, qword ptr [rbp - 0x10]
    r14 = v22264;

    // 0x142844dcd: mov r9, qword ptr [rbp - 0xb0]
    r9 = v22117;

    // 0x142844dd8: and r15b, al
    r15 = 0x8e8211a9caf3100;

    // 0x142844de2: xor r12, r10
    r12 = 0x3482195c895cabb9;

    // 0x142844dfc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v22335;

    // 0x142844e15: mov rax, qword ptr [rbp - 0x48]
    rax = v22397;

    // 0x142844e2e: mov rax, qword ptr [rbp - 0x40]
    rax = v22457;

    // 0x142844e47: mov rax, qword ptr [rbp - 0xa8]
    rax = v22517;

    // 0x142844e59: movabs rcx, 0x2008a75944ca6f8e
    rcx = 0x2008a75944ca6f8e;

    // 0x142844e63: mov rax, qword ptr [rbp - 0xa0]
    rax = v22577;

    // 0x14047a449: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xa4;
    *(uint64_t*)0x7fff001fee38 = 0x14047a44e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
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
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x14047a458: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401d8f47: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401d8f58: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404df647: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404df655: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v2673;

    // 0x1404df661: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x1404df670: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v2818;

    // 0x1404df67f: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v2831;

    // 0x1404df69e: mov qword ptr [rbp - 0x2b0], r9
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x4;
    *(uint64_t*)0x7fff001feb80 = v2850;

    // 0x1404df6b3: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v2879;

    // 0x1404df6ba: cmp rax, r9
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1404df6c9: mov qword ptr [rbp - 0x2a8], rbx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x60;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x4;
    *(uint64_t*)0x7fff001feb88 = v2922;

    // 0x1404df6dc: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v2844;

    // 0x1404df6e3: cmp r8, rax
    *(bytes<0>*)<sym> = 0x707a6f402ff9512b;

    // 0x1404df6ea: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v2968;

    // 0x1404df6fd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x707a6f402ff9512c;

    // 0x1404df707: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v2998;

    // 0x1404df73a: mov qword ptr [rbp - 0x2c8], rdi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v3025;

    // 0x1404df7b2: mov qword ptr [rbp - 0x1f0], rdx
    *(uint64_t*)0x7fff001fec40 = v3173;

    // 0x1404df7da: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v3213;

    // 0x1404df7f6: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3234;

    // 0x1404df802: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v3252;

    // 0x1404df81c: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3148;

    // 0x1404df84b: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x1f;
    *(uint8_t*)0x7fff001feb94 = 0xff;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x1f;
    *(uint8_t*)0x7fff001feb91 = 0xe7;
    *(uint64_t*)0x7fff001feb90 = v3354;

    // 0x1404df85d: mov dword ptr [rbp - 0x1a8], eax
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1404df868: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3389;

    // 0x1404df872: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1404df87d: mov dword ptr [rbp - 0x1a0], eax
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1404df888: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3439;

    // 0x1404df892: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1404df89d: mov dword ptr [rbp - 0x1b0], ecx
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1404df8a8: mov dword ptr [rbp - 0x168], ecx
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1404df8d8: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1404df8e7: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3572;

    // 0x1404df8f6: mov qword ptr [rbp - 0x1e8], r13
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3592;

    // 0x1404df904: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3610;

    // 0x1404df91f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3653;

    // 0x1404df93d: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404df948: cmp r14b, cl
    *(bytes<0>*)<sym> = 0xfa;

    // 0x1404df952: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0xfa;

    // 0x1404df968: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3228;

    // 0x1404df997: cmp word ptr [rbp - 0x1a8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404df9a5: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404df9d8: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3996;

    // 0x1404df9ed: cmp word ptr [rbp - 0x150], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404df9fd: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfa11: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfa24: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfa7c: cmp word ptr [rbp - 0x160], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfa91: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfaa0: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfab4: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfb4e: cmp word ptr [rbp - 0x18], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfb5c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4605;

    // 0x1404dfb66: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4626;

    // 0x1404dfb8b: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfb96: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfbb3: mov qword ptr [rbp - 0x188], r13
    *(uint64_t*)0x7fff001feca8 = v4746;

    // 0x1404dfbec: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfbf9: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfc11: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v4892;

    // 0x1404dfc5e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5009;

    // 0x1404dfc99: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5105;

    // 0x1404dfcd2: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v5199;

    // 0x1404dfcf5: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v4928;

    // 0x1404dfd17: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v5309;

    // 0x1404dfd20: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5327;

    // 0x1404dfd3e: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1404dfd49: cmp di, r15w
    *(bytes<0>*)<sym> = 0xfd1c;

    // 0x1404dfd74: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5470;

    // 0x1404dfda2: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5520;

    // 0x1404dfdd0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5599;

    // 0x1404dfdd7: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5614;

    // 0x1404dfdf2: cmp word ptr [rbp - 0x20], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfe0d: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v5706;

    // 0x1404dfe31: cmp word ptr [rbp - 0x18], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfe46: cmp r15w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfe52: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5809;

    // 0x1404dfe5f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5834;

    // 0x1404dfe7c: mov qword ptr [rbp - 0x1c0], rdi
    *(uint64_t*)0x7fff001fec70 = v5851;

    // 0x1404dfe8d: cmp si, r8w
    *(bytes<0>*)<sym> = 0xfd1c;

    // 0x1404dfea8: mov dword ptr [rbp - 0x1c8], eax
    *(uint32_t*)0x7fff001fec68 = 0x158;

    // 0x1404dfeb0: cmp word ptr [rbp - 0x28], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfec8: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v6015;

    // 0x1404dfedf: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v6058;

    // 0x1404dff27: mov dword ptr [rbp - 0x234], ecx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x1404dff36: mov dword ptr [rbp - 0x22c], esi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x1;
    *(uint8_t*)0x7fff001fec04 = 0x4a;
    *(uint32_t*)0x7fff001fec04 = 0x14a;

    // 0x1404dff43: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6190;

    // 0x1404dff55: mov dword ptr [rbp - 0x214], esi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0xb8;
    *(uint32_t*)0x7fff001fec1c = 0xb8;

    // 0x1404dff73: mov qword ptr [rbp - 0x138], r13
    *(uint64_t*)0x7fff001fecf8 = v6250;

    // 0x1404dff7a: mov dword ptr [rbp - 0x248], eax
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x1;
    *(uint32_t*)0x7fff001febe8 = 0x1;

    // 0x1404dff89: mov dword ptr [rbp - 0x244], ecx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x17;
    *(uint32_t*)0x7fff001febec = 0x17;

    // 0x1404dffa1: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6317;

    // 0x1404dffaf: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6337;

    // 0x1404dffd9: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v6395;

    // 0x1404dffee: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x5;
    *(uint8_t*)0x7fff001feba1 = 0x2d;
    *(uint64_t*)0x7fff001feba0 = v6428;

    // 0x1404dfffb: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v6449;

    // 0x1404e0008: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v6474;

    // 0x1404e0011: mov dword ptr [rbp - 0x228], ebx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x1404e001f: mov dword ptr [rbp - 0x23c], r10d
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x15;
    *(uint32_t*)0x7fff001febf4 = 0x15;

    // 0x1404e002d: mov dword ptr [rbp - 0x240], ecx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x54;
    *(uint32_t*)0x7fff001febf0 = 0x54;

    // 0x1404e0048: cmp word ptr [rbp - 0x140], bx
    *(bytes<0>*)<sym> = 0xfea8;

    // 0x1404e0054: mov dword ptr [rbp - 0x224], eax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x1404e0063: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x158;

    // 0x1404e0073: mov dword ptr [rbp - 0x220], r8d
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x1404e0093: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v6651;

    // 0x1404e009e: cmp word ptr [rbp - 0xc0], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e00c1: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6712;

    // 0x1404e00cf: mov dword ptr [rbp - 0x238], edx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0xc0;
    *(uint32_t*)0x7fff001febf8 = 0xc0;

    // 0x1404e00dc: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6742;

    // 0x1404e00e6: mov dword ptr [rbp - 0x230], ecx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1404e0110: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6815;

    // 0x1404e011f: cmp r15w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0126: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v6857;

    // 0x1404e012f: mov dword ptr [rbp - 0x200], eax
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x1404e0146: cmp word ptr [rbp - 0x120], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0152: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1404e016a: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0174: mov dword ptr [rbp - 0x218], esi
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x1;
    *(uint32_t*)0x7fff001fec18 = 0x1;

    // 0x1404e0181: mov dword ptr [rbp - 0x210], esi
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x1404e0189: cmp word ptr [rbp - 0x54], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e01ad: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e01cd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7114;

    // 0x1404e01e7: mov dword ptr [rbp - 0x1d0], ebx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0xa;

    // 0x1404e0201: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e020b: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v7203;

    // 0x1404e0219: mov dword ptr [rbp - 0x10c], edx
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x1404e0227: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0xa;

    // 0x1404e0243: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0259: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x158;

    // 0x1404e0264: mov dword ptr [rbp - 0x20c], r15d
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x1404e0276: cmp r11w, dx
    *(bytes<0>*)<sym> = 0xfea8;

    // 0x1404e027f: mov dword ptr [rbp - 0x204], eax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x1404e028e: mov qword ptr [rbp - 0x280], rbx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v7177;

    // 0x1404e029e: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7293;

    // 0x1404e02ae: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7430;

    // 0x1404e02b7: mov dword ptr [rbp - 0x208], ecx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x3;
    *(uint8_t*)0x7fff001fec28 = 0x67;
    *(uint32_t*)0x7fff001fec28 = 0x367;

    // 0x1404e02c0: cmp word ptr [rbp - 0xf8], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e02cb: mov dword ptr [rbp - 0x1fc], r13d
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x1404e02d5: test dword ptr [rbp - 0x104], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e02e3: mov dword ptr [rbp - 0x104], r14d
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x1404e0311: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7557;

    // 0x1404e034a: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7628;

    // 0x1404e037f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7693;

    // 0x1404e03aa: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v7755;

    // 0x1404e03c3: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7796;

    // 0x1404e0431: cmp word ptr [rbp - 0x228], dx
    *(bytes<0>*)<sym> = 0xfeb6;

    // 0x1404e0454: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x14a;

    // 0x1404e0465: cmp word ptr [rbp - 0x54], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e048f: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e04c3: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x14a;

    // 0x1404e04d7: cmp r14w, ax
    *(bytes<0>*)<sym> = 0xfeb6;

    // 0x1404e04e2: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x1404e04fb: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x10;

    // 0x1404e053f: cmp dx, word ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = 0x2e0;

    // 0x1404e0588: cmp cx, dx
    *(bytes<0>*)<sym> = 0xfe80;

    // 0x1404e05b1: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e05c6: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e061d: cmp r9w, dx
    *(bytes<0>*)<sym> = 0xb9;

    // 0x1404e062e: cmp word ptr [rbp - 0x280], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0643: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0677: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e069d: cmp r9w, bx
    *(bytes<0>*)<sym> = 0xfde3;

    // 0x1404e06aa: cmp dx, r14w
    *(bytes<0>*)<sym> = 0xfde3;

    // 0x1404e06de: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8829;

    // 0x1404e0750: cmp dx, ax
    *(bytes<0>*)<sym> = 0x11c;

    // 0x1404e075a: cmp di, ax
    *(bytes<0>*)<sym> = 0x278;

    // 0x1404e07b0: cmp bx, ax
    *(bytes<0>*)<sym> = 0xfea7;

    // 0x1404e07bd: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x159;

    // 0x1404e07d3: cmp dx, ax
    *(bytes<0>*)<sym> = 0xffdf;

    // 0x1404e07dc: mov dword ptr [rbp - 0x18], r15d
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1404e07e9: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x3df;

    // 0x1404e084b: cmp word ptr [rbp - 8], ax
    *(bytes<0>*)<sym> = 0xfca9;

    // 0x1404e085d: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x357;

    // 0x1404e086e: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0881: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0910: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x14;

    // 0x1404e0929: mov dword ptr [rbp - 0x68], r14d
    *(uint32_t*)0x7fff001fedc8 = 0x6;

    // 0x1404e0944: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1404e0966: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1404e0985: cmp di, r10w
    *(bytes<0>*)<sym> = 0xff42;

    // 0x1404e09c5: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0xff42;

    // 0x1404e09d0: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0xbe;

    // 0x1404e09ed: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v10009;

    // 0x1404e0a1d: cmp r8w, si
    *(bytes<0>*)<sym> = 0x267;

    // 0x1404e0a2b: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x199;

    // 0x1404e0a68: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v10217;

    // 0x1404e0a93: mov dword ptr [rbp - 0xe8], r10d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1404e0ac1: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1404e0aed: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1404e0b0b: mov dword ptr [rbp - 0x88], r12d
    *(uint32_t*)0x7fff001feda8 = 0x11;

    // 0x1404e0b52: cmp word ptr [rbp - 0x28], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0b5d: cmp ax, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0b7e: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1404e0ba2: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v10213;

    // 0x1404e0bb0: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x23a;

    // 0x1404e0bba: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v10705;

    // 0x1404e0bc3: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0bca: mov dword ptr [rbp - 0xcc], esi
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1404e0bd2: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0bd8: mov dword ptr [rbp - 0x188], ecx
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1404e0bee: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10806;

    // 0x1404e0c15: mov dword ptr [rbp - 0x9c], edx
    *(uint32_t*)0x7fff001fed94 = 0x23a;

    // 0x1404e0c22: mov dword ptr [rbp - 0x110], esi
    *(uint32_t*)0x7fff001fed20 = 0x23a;

    // 0x1404e0c33: mov dword ptr [rbp - 0x130], esi
    *(uint32_t*)0x7fff001fed00 = 0x8;

    // 0x1404e0c46: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0xa0;

    // 0x1404e0c4f: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x30;

    // 0x1404e0c62: mov dword ptr [rbp - 0x190], edi
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x1;

    // 0x1404e0c6e: mov dword ptr [rbp - 0x54], ecx
    *(uint32_t*)0x7fff001feddc = 0x14;

    // 0x1404e0c76: mov dword ptr [rbp - 0xb8], esi
    *(uint32_t*)0x7fff001fed78 = 0x280;

    // 0x1404e0c88: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x2a0;

    // 0x1404e0ca6: mov dword ptr [rbp - 0xc0], esi
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1404e0cbe: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1404e0cea: cmp word ptr [rbp - 0xe0], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0d0a: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0d1a: cmp word ptr [rbp - 0x74], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0d22: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1404e0d2e: mov dword ptr [rbp - 0x7c], r11d
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1404e0d3e: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v11271;

    // 0x1404e0d49: mov dword ptr [rbp - 0xe0], esi
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1404e0d61: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11326;

    // 0x1404e0d71: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x1404e0d80: cmp r9w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0d8a: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11378;

    // 0x1404e0d97: mov dword ptr [rbp - 0xd8], edi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1404e0dac: mov dword ptr [rbp - 0x74], ecx
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1404e0db7: cmp word ptr [rbp - 0x50], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0dc2: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v11469;

    // 0x1404e0dcb: cmp r13w, word ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0dd6: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1404e0deb: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x920;

    // 0x1404e0df8: mov dword ptr [rbp - 0x1e0], ebx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1404e0e02: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1404e0e0e: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x120;

    // 0x1404e0e2c: cmp word ptr [rbp - 0x78], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0e40: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0e65: cmp word ptr [rbp - 0x110], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0e85: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0ead: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v11819;

    // 0x1404e0ec5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v11862;

    // 0x1404e0ec9: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x120;

    // 0x1404e0ed6: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0xfee0;

    // 0x1404e0ee5: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0ef2: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0f49: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0xa3;

    // 0x1404e0f65: shr dword ptr [rbp - 0xf8], 5
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1404e0f79: cmp word ptr [rbp - 0x70], cx
    *(bytes<0>*)<sym> = 0x180;

    // 0x1404e0fb4: cmp word ptr [rbp - 0x1f8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0fc7: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0fe8: mov dword ptr [rbp - 0x48], r8d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1404e1007: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v12265;

    // 0x1404e1010: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1023: cmp r14w, si
    *(bytes<0>*)<sym> = 0xfee0;

    // 0x1404e102d: cmp di, word ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0xfee0;

    // 0x1404e104f: cmp ax, word ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = 0x200;

    // 0x1404e1060: cmp ax, word ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e106b: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1077: cmp ax, word ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e10b0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v12557;

    // 0x1404e10d0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t314;
    *(uint8_t*)0x7fff001fed3e = t315;
    *(uint8_t*)0x7fff001fed3d = t316;
    *(uint8_t*)0x7fff001fed3c = t317;
    *(uint8_t*)0x7fff001fed3b = t318;
    *(uint8_t*)0x7fff001fed3a = t319;
    *(uint8_t*)0x7fff001fed39 = t320;
    *(uint64_t*)0x7fff001fed38 = v12583;

    // 0x1404e10ec: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd4;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xb3;
    *(uint8_t*)0x7fff001fed44 = 0x1c;
    *(uint8_t*)0x7fff001fed43 = 0x3e;
    *(uint8_t*)0x7fff001fed42 = 0xc1;
    *(uint8_t*)0x7fff001fed41 = 0x86;
    *(uint64_t*)0x7fff001fed40 = v12608;

    // 0x1404e10f7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t321;
    *(uint8_t*)0x7fff001fee1e = t322;
    *(uint8_t*)0x7fff001fee1d = t323;
    *(uint8_t*)0x7fff001fee1c = t324;
    *(uint8_t*)0x7fff001fee1b = t325;
    *(uint8_t*)0x7fff001fee1a = t326;
    *(uint8_t*)0x7fff001fee19 = t327;
    *(uint64_t*)0x7fff001fee18 = v12621;

    // 0x1404e1103: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t328;
    *(uint8_t*)0x7fff001fecfe = t329;
    *(uint8_t*)0x7fff001fecfd = t330;
    *(uint8_t*)0x7fff001fecfc = t331;
    *(uint8_t*)0x7fff001fecfb = t332;
    *(uint8_t*)0x7fff001fecfa = t333;
    *(uint8_t*)0x7fff001fecf9 = t334;
    *(uint64_t*)0x7fff001fecf8 = v12636;

    // 0x1404e1118: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v12651;

    // 0x1404e1126: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t335;
    *(uint8_t*)0x7fff001fedce = t336;
    *(uint8_t*)0x7fff001fedcd = t337;
    *(uint8_t*)0x7fff001fedcc = t338;
    *(uint8_t*)0x7fff001fedcb = t339;
    *(uint8_t*)0x7fff001fedca = t340;
    *(uint8_t*)0x7fff001fedc9 = t341;
    *(uint64_t*)0x7fff001fedc8 = v12664;

    // 0x1404e1131: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t342;
    *(uint8_t*)0x7fff001fedfe = t343;
    *(uint8_t*)0x7fff001fedfd = t344;
    *(uint8_t*)0x7fff001fedfc = t345;
    *(uint8_t*)0x7fff001fedfb = t346;
    *(uint8_t*)0x7fff001fedfa = t347;
    *(uint8_t*)0x7fff001fedf9 = t348;
    *(uint64_t*)0x7fff001fedf8 = v12677;

    // 0x1404e113c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t349;
    *(uint8_t*)0x7fff001fedf6 = t350;
    *(uint8_t*)0x7fff001fedf5 = t351;
    *(uint8_t*)0x7fff001fedf4 = t352;
    *(uint8_t*)0x7fff001fedf3 = t353;
    *(uint8_t*)0x7fff001fedf2 = t354;
    *(uint8_t*)0x7fff001fedf1 = t355;
    *(uint64_t*)0x7fff001fedf0 = v12690;

    // 0x1404e115a: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v12709;

    // 0x1404e116c: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v12724;

    // 0x1404e1194: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e119b: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e11c1: cmp rsi, qword ptr [rbp - 0x2b0]
    *(bytes<0>*)<sym> = 0x20;

    // 0x1404e1201: lea ebx, [rdi + r14]
    *(bytes<0>*)<sym> = t356;

    // 0x1404e1205: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t357;
    *(uint8_t*)0x7fff001fed9e = t358;
    *(uint8_t*)0x7fff001fed9d = t359;
    *(uint8_t*)0x7fff001fed9c = t360;
    *(uint8_t*)0x7fff001fed9b = t361;
    *(uint8_t*)0x7fff001fed9a = t362;
    *(uint8_t*)0x7fff001fed99 = t363;
    *(uint64_t*)0x7fff001fed98 = v12634;

    // 0x1404e121b: and r9d, edx
    *(bytes<0>*)<sym> = t364;

    // 0x1404e121e: and ebx, edx
    *(bytes<0>*)<sym> = t364;

    // 0x1404e1220: mov edx, r14d
    *(bytes<0>*)<sym> = t356;

    // 0x1404e1223: shr edx, 0x11
    *(bytes<0>*)<sym> = t365;

    // 0x1404e122d: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1235: cmp r9d, r10d
    *(bytes<0>*)<sym> = v13000;

    // 0x1404e123b: sub edi, r8d
    *(bytes<0>*)<sym> = t366;

    // 0x1404e123e: shl edi, 0x11
    *(bytes<0>*)<sym> = t367;

    // 0x1404e1241: or edi, ebx
    *(bytes<0>*)<sym> = t368;

    // 0x1404e1243: mov dword ptr [rsi + r15], edi
    *(uint8_t*)0x7fff001febc3 = t369;
    *(uint8_t*)0x7fff001febc2 = t370;
    *(uint8_t*)0x7fff001febc1 = t371;
    *(uint32_t*)0x7fff001febc0 = v13090;

    // 0x1404e125b: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xe1bb5c9c61a4ed3a;

    // 0x1404e1316: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v13124;

    // 0x1404e132c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee03 = v13099;
    *(uint8_t*)0x7fff001fee02 = v13100;
    *(uint8_t*)0x7fff001fee01 = v13101;
    *(uint64_t*)0x7fff001fee00 = v13350;

    // 0x1404e133a: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001febc7 = 0x4d;
    *(uint8_t*)0x7fff001febc6 = 0xb0;
    *(uint8_t*)0x7fff001febc5 = 0x9a;
    *(uint8_t*)0x7fff001febc4 = 0x2f;
    *(uint8_t*)0x7fff001febc3 = 0x8c;
    *(uint8_t*)0x7fff001febc2 = 0x13;
    *(uint8_t*)0x7fff001febc1 = 0x41;
    *(uint64_t*)0x7fff001febc0 = v13338;

    // 0x1404e1358: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t372;
    *(uint8_t*)0x7fff001fedae = t373;
    *(uint8_t*)0x7fff001fedad = t374;
    *(uint8_t*)0x7fff001fedac = t375;
    *(uint8_t*)0x7fff001fedab = t376;
    *(uint8_t*)0x7fff001fedaa = t377;
    *(uint8_t*)0x7fff001feda9 = t378;
    *(uint64_t*)0x7fff001feda8 = v12703;

    // 0x1404e136f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x27eff81208786470;

    // 0x1404e1378: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v13421;

    // 0x1404e13c1: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t379;
    *(uint8_t*)0x7fff001fed76 = t380;
    *(uint8_t*)0x7fff001fed75 = t381;
    *(uint8_t*)0x7fff001fed74 = t382;
    *(uint8_t*)0x7fff001fed73 = t383;
    *(uint8_t*)0x7fff001fed72 = t384;
    *(uint8_t*)0x7fff001fed71 = t385;
    *(uint64_t*)0x7fff001fed70 = v13507;

    // 0x1404e13f1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x1404e13f4: adc r10d, esi
    *(bytes<0>*)<sym> = t387;

    // 0x1404e13fe: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t388;
    *(uint8_t*)0x7fff001fed56 = t389;
    *(uint8_t*)0x7fff001fed55 = t390;
    *(uint8_t*)0x7fff001fed54 = t391;
    *(uint8_t*)0x7fff001fed53 = t392;
    *(uint8_t*)0x7fff001fed52 = t393;
    *(uint8_t*)0x7fff001fed51 = t394;
    *(uint64_t*)0x7fff001fed50 = v13590;

    // 0x1404e140f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t395;
    *(uint8_t*)0x7fff001fed06 = t396;
    *(uint8_t*)0x7fff001fed05 = t397;
    *(uint8_t*)0x7fff001fed04 = t398;
    *(uint8_t*)0x7fff001fed03 = t399;
    *(uint8_t*)0x7fff001fed02 = t400;
    *(uint8_t*)0x7fff001fed01 = t401;
    *(uint64_t*)0x7fff001fed00 = v13618;

    // 0x1404e143c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v13667;

    // 0x1404e1452: cmp cl, 0x1f
    *(bytes<0>*)<sym> = 0xe5;

    // 0x1404e145b: cmp dl, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x1404e14af: cmp word ptr [rbp - 0x1a8], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e14bc: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e14f0: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1404e1500: cmp word ptr [rbp - 0x150], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1518: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e152d: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1534: mov dword ptr [rbp - 0x10], r13d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1404e1540: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e158c: cmp word ptr [rbp - 0x160], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e15a3: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e15b3: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e15c5: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1633: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1657: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1661: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1699: mov dword ptr [rbp - 0x28], r13d
    *(uint32_t*)0x7fff001fee08 = 0x29;

    // 0x1404e16b0: cmp r13w, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e16bf: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v14552;

    // 0x1404e16c6: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e16e6: mov dword ptr [rbp - 0x170], edx
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1404e16fb: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x2b9a;

    // 0x1404e170d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v14775;

    // 0x1404e1714: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v14793;

    // 0x1404e171d: cmp r10w, ax
    *(bytes<0>*)<sym> = 0xfe55;

    // 0x1404e1739: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v14846;

    // 0x1404e174e: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0xa;

    // 0x1404e1776: cmp bx, dx
    *(bytes<0>*)<sym> = 0xfff6;

    // 0x1404e17ab: cmp si, ax
    *(bytes<0>*)<sym> = 0xffbe;

    // 0x1404e17c9: cmp ax, dx
    *(bytes<0>*)<sym> = 0xffec;

    // 0x1404e17d1: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x14;

    // 0x1404e1801: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v15157;

    // 0x1404e183a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v15230;

    // 0x1404e183e: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e185e: cmp word ptr [rbp - 0x28], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1889: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e18c8: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x340;

    // 0x1404e18d5: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e190e: cmp dx, di
    *(bytes<0>*)<sym> = 0xfc66;

    // 0x1404e192b: cmp di, cx
    *(bytes<0>*)<sym> = 0x4;

    // 0x1404e1948: cmp ebx, 0x151
    *(bytes<0>*)<sym> = 0x2a5;

    // 0x1404e1970: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e198e: cmp ebx, 0x3d7
    *(bytes<0>*)<sym> = 0xffffff69;

    // 0x1404e199e: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e19ee: cmp ax, 0xb
    *(bytes<0>*)<sym> = 0x26c;

    // 0x1404e1a16: cmp dx, 0x28
    *(bytes<0>*)<sym> = 0xfff2;

    // 0x1404e1a21: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x3f2;

    // 0x1404e1a5f: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0xffffff4f;

    // 0x1404e1a77: mov qword ptr [rbp - 0x168], r11
    *(uint64_t*)0x7fff001fecc8 = v16112;

    // 0x1404e1a7e: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x34f;

    // 0x1404e1ad5: cmp si, bx
    *(bytes<0>*)<sym> = 0x200;

    // 0x1404e1ae1: cmp di, r10w
    *(bytes<0>*)<sym> = 0xfc90;

    // 0x1404e1afa: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1b06: cmp cx, r11w
    *(bytes<0>*)<sym> = 0xfff7;

    // 0x1404e1b0f: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x1a9;

    // 0x1404e1b30: mov qword ptr [rbp - 0x160], rbx
    *(uint64_t*)0x7fff001fecd0 = v16437;

    // 0x1404e1b62: cmp dl, byte ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x4;

    // 0x1404e1b6a: cmp dl, al
    *(bytes<0>*)<sym> = 0x8;

    // 0x1404e1b9c: mov qword ptr [rbp - 0x148], rbx
    *(uint64_t*)0x7fff001fece8 = v16607;

    // 0x1404e1ca2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2a6d0e6f86cad14e;

    // 0x1404e1cda: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v16975;

    // 0x1404e1d29: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v17065;

    // 0x1404e1d53: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v17120;

    // 0x1404e1d9d: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v17207;

    // 0x1404e1def: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x15a4a48be4842ae4;

    // 0x1404e1df6: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v17320;

    // 0x1404e1e30: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v17379;

    // 0x1404e1e3e: mov qword ptr [rbp - 0x170], r10
    *(uint64_t*)0x7fff001fecc0 = v17408;

    // 0x1404e1f6a: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v17750;

    // 0x1404e1fae: mov qword ptr [rbp - 0x158], r9
    *(uint64_t*)0x7fff001fecd8 = v17841;

    // 0x1404e2076: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v17783;

    // 0x1404e20a3: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v18122;

    // 0x1404e20f1: cmp r14, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x1404e2131: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t403;
    *(uint8_t*)0x7fff001fece6 = t404;
    *(uint8_t*)0x7fff001fece5 = t405;
    *(uint8_t*)0x7fff001fece4 = t406;
    *(uint8_t*)0x7fff001fece3 = t407;
    *(uint8_t*)0x7fff001fece2 = t408;
    *(uint8_t*)0x7fff001fece1 = t409;
    *(uint64_t*)0x7fff001fece0 = v18294;

    // 0x1404e2162: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v18276;

    // 0x1404e2169: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x4;
    *(uint8_t*)0x7fff001fec9e = 0xa6;
    *(uint8_t*)0x7fff001fec9d = 0x5;
    *(uint8_t*)0x7fff001fec9c = 0xe1;
    *(uint8_t*)0x7fff001fec9b = 0xde;
    *(uint8_t*)0x7fff001fec9a = 0xe9;
    *(uint8_t*)0x7fff001fec99 = 0x29;
    *(uint64_t*)0x7fff001fec98 = v18387;

    // 0x1404e2170: mov eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t410;

    // 0x1404e2181: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v18419;

    // 0x1404e21c2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t411;
    *(uint8_t*)0x7fff001fee1e = t412;
    *(uint8_t*)0x7fff001fee1d = t413;
    *(uint8_t*)0x7fff001fee1c = t414;
    *(uint8_t*)0x7fff001fee1b = t415;
    *(uint8_t*)0x7fff001fee1a = t416;
    *(uint8_t*)0x7fff001fee19 = t417;
    *(uint64_t*)0x7fff001fee18 = v18523;

    // 0x1404e2202: and r8d, 0x126ea9
    *(bytes<0>*)<sym> = t418;

    // 0x1404e2209: cmp rdi, rcx
    *(bytes<0>*)<sym> = t419;

    // 0x1404e220c: adc esi, 0
    *(bytes<0>*)<sym> = t420;

    // 0x1404e2212: cmp rdi, rdx
    *(bytes<0>*)<sym> = t421;

    // 0x1404e2215: sbb esi, r8d
    *(bytes<0>*)<sym> = t422;

    // 0x1404e2218: add esi, 0x293754
    *(bytes<0>*)<sym> = t423;

    // 0x1404e2303: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e230c: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e234e: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e2364: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e237a: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e23ac: mov qword ptr [rbp - 0x148], r15
    *(uint64_t*)0x7fff001fece8 = v19127;

    // 0x1404e23ba: mov qword ptr [r8], r15
    *(uint8_t*)0x7fff001fee47 = 0x9f;
    *(uint8_t*)0x7fff001fee46 = 0xa7;
    *(uint8_t*)0x7fff001fee45 = 0x6;
    *(uint8_t*)0x7fff001fee44 = 0x94;
    *(uint8_t*)0x7fff001fee43 = 0xef;
    *(uint8_t*)0x7fff001fee42 = 0x9a;
    *(uint8_t*)0x7fff001fee41 = 0xf8;
    *(uint64_t*)0x7fff001fee40 = v19127;

    // 0x1404e23c4: mov qword ptr [r8 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t424;
    *(uint8_t*)0x7fff001fee4e = t425;
    *(uint8_t*)0x7fff001fee4d = t426;
    *(uint8_t*)0x7fff001fee4c = t427;
    *(uint8_t*)0x7fff001fee4b = t428;
    *(uint8_t*)0x7fff001fee4a = t429;
    *(uint8_t*)0x7fff001fee49 = t430;
    *(uint64_t*)0x7fff001fee48 = v19155;

    // 0x1404e2427: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t431;
    *(uint8_t*)0x7fff001fee76 = t432;
    *(uint8_t*)0x7fff001fee75 = t433;
    *(uint8_t*)0x7fff001fee74 = t434;
    *(uint8_t*)0x7fff001fee73 = t435;
    *(uint8_t*)0x7fff001fee72 = t436;
    *(uint8_t*)0x7fff001fee71 = t437;
    *(uint64_t*)0x7fff001fee70 = v19297;

    // 0x1404e2454: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v19336;

    // 0x1404e247e: mov qword ptr [r8 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t438;
    *(uint8_t*)0x7fff001feece = t439;
    *(uint8_t*)0x7fff001feecd = t440;
    *(uint8_t*)0x7fff001feecc = t441;
    *(uint8_t*)0x7fff001feecb = t442;
    *(uint8_t*)0x7fff001feeca = t443;
    *(uint8_t*)0x7fff001feec9 = t444;
    *(uint64_t*)0x7fff001feec8 = v19389;

    // 0x1404e257d: cmp r9, r14
    *(bytes<0>*)<sym> = 0xffffffffed97141e;

    // 0x1404e258b: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t445;
    *(uint8_t*)0x7fff001fef2e = t446;
    *(uint8_t*)0x7fff001fef2d = t447;
    *(uint8_t*)0x7fff001fef2c = t448;
    *(uint8_t*)0x7fff001fef2b = t449;
    *(uint8_t*)0x7fff001fef2a = t450;
    *(uint8_t*)0x7fff001fef29 = t451;
    *(uint64_t*)0x7fff001fef28 = v19497;

    // 0x1404e2592: cmp r14, r8
    *(bytes<0>*)<sym> = 0x140;

    // 0x1404e2606: mov qword ptr [r9 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v19858;

    // 0x1404e2622: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v19881;

    // 0x1404e263a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19898;

    // 0x1404e2686: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v19952;

    // 0x1404e26a0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v19985;

    // 0x1404e26c7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t452;
    *(uint8_t*)0x7fff001fed6e = t453;
    *(uint8_t*)0x7fff001fed6d = t454;
    *(uint8_t*)0x7fff001fed6c = t455;
    *(uint8_t*)0x7fff001fed6b = t456;
    *(uint8_t*)0x7fff001fed6a = t457;
    *(uint8_t*)0x7fff001fed69 = t458;
    *(uint64_t*)0x7fff001fed68 = v20014;

    // 0x1404e270c: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v20071;

    // 0x1404e272f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v20096;

    // 0x1404e2792: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t459;
    *(uint8_t*)0x7fff001fed36 = t460;
    *(uint8_t*)0x7fff001fed35 = t461;
    *(uint8_t*)0x7fff001fed34 = t462;
    *(uint8_t*)0x7fff001fed33 = t463;
    *(uint8_t*)0x7fff001fed32 = t464;
    *(uint8_t*)0x7fff001fed31 = t465;
    *(uint64_t*)0x7fff001fed30 = v20186;

    // 0x1404e2816: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t466;
    *(uint8_t*)0x7fff001fee1e = t467;
    *(uint8_t*)0x7fff001fee1d = t468;
    *(uint8_t*)0x7fff001fee1c = t469;
    *(uint8_t*)0x7fff001fee1b = t470;
    *(uint8_t*)0x7fff001fee1a = t471;
    *(uint8_t*)0x7fff001fee19 = t472;
    *(uint64_t*)0x7fff001fee18 = v20331;

    // 0x1404e2822: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20352;

    // 0x1404e283a: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v20385;

    // 0x1404e284c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t473;
    *(uint8_t*)0x7fff001fedee = t474;
    *(uint8_t*)0x7fff001feded = t475;
    *(uint8_t*)0x7fff001fedec = t476;
    *(uint8_t*)0x7fff001fedeb = t477;
    *(uint8_t*)0x7fff001fedea = t478;
    *(uint8_t*)0x7fff001fede9 = t479;
    *(uint64_t*)0x7fff001fede8 = v20404;

    // 0x1404e2880: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v20471;

    // 0x1404e28ea: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v20590;

    // 0x1404e28f9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v20607;

    // 0x1404e2934: mov qword ptr [r8 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v20677;

    // 0x1404e2961: mov qword ptr [r8 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v20732;

    // 0x1404e296c: mov qword ptr [r8 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t480;
    *(uint8_t*)0x7fff001fef9e = t481;
    *(uint8_t*)0x7fff001fef9d = t482;
    *(uint8_t*)0x7fff001fef9c = t483;
    *(uint8_t*)0x7fff001fef9b = t484;
    *(uint8_t*)0x7fff001fef9a = t485;
    *(uint8_t*)0x7fff001fef99 = t486;
    *(uint64_t*)0x7fff001fef98 = v20751;

    // 0x1404e2989: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t487;
    *(uint8_t*)0x7fff001fefb6 = t488;
    *(uint8_t*)0x7fff001fefb5 = t489;
    *(uint8_t*)0x7fff001fefb4 = t490;
    *(uint8_t*)0x7fff001fefb3 = t491;
    *(uint8_t*)0x7fff001fefb2 = t492;
    *(uint8_t*)0x7fff001fefb1 = t493;
    *(uint64_t*)0x7fff001fefb0 = v20794;

    // 0x1404e29ae: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x57;
    *(uint8_t*)0x7fff001fefde = 0x3a;
    *(uint8_t*)0x7fff001fefdd = 0xcf;
    *(uint8_t*)0x7fff001fefdc = 0x4f;
    *(uint8_t*)0x7fff001fefdb = 0x39;
    *(uint8_t*)0x7fff001fefda = 0x28;
    *(uint8_t*)0x7fff001fefd9 = 0x2c;
    *(uint64_t*)0x7fff001fefd8 = v20841;

    // 0x1404e29bf: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x72;
    *(uint8_t*)0x7fff001fefe6 = 0xbb;
    *(uint8_t*)0x7fff001fefe5 = 0x81;
    *(uint8_t*)0x7fff001fefe4 = 0x16;
    *(uint8_t*)0x7fff001fefe3 = 0xcb;
    *(uint8_t*)0x7fff001fefe2 = 0xae;
    *(uint8_t*)0x7fff001fefe1 = 0xf4;
    *(uint64_t*)0x7fff001fefe0 = v20860;

    // 0x1404e29d0: mov qword ptr [r8 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xc2;
    *(uint8_t*)0x7fff001fefee = 0xd1;
    *(uint8_t*)0x7fff001fefed = 0xd6;
    *(uint8_t*)0x7fff001fefec = 0x67;
    *(uint8_t*)0x7fff001fefeb = 0xf7;
    *(uint8_t*)0x7fff001fefea = 0xa2;
    *(uint8_t*)0x7fff001fefe9 = 0x9f;
    *(uint64_t*)0x7fff001fefe8 = v20873;

    // 0x1404e29eb: mov qword ptr [r8 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x43;
    *(uint8_t*)0x7fff001feff6 = 0x1e;
    *(uint8_t*)0x7fff001feff5 = 0x5d;
    *(uint8_t*)0x7fff001feff4 = 0x3b;
    *(uint8_t*)0x7fff001feff3 = 0x59;
    *(uint8_t*)0x7fff001feff2 = 0x8;
    *(uint8_t*)0x7fff001feff1 = 0xe9;
    *(uint64_t*)0x7fff001feff0 = v20896;

    // 0x142844330: push rbp
    *(uint8_t*)0x7fff001fee37 = t494;
    *(uint8_t*)0x7fff001fee36 = t495;
    *(uint8_t*)0x7fff001fee35 = t496;
    *(uint8_t*)0x7fff001fee34 = t497;
    *(uint8_t*)0x7fff001fee33 = t498;
    *(uint8_t*)0x7fff001fee32 = t499;
    *(uint8_t*)0x7fff001fee31 = t500;
    *(uint64_t*)0x7fff001fee30 = v20997;

    // 0x14284433f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x9f;
    *(uint8_t*)0x7fff001fedfe = 0xa7;
    *(uint8_t*)0x7fff001fedfd = 0x6;
    *(uint8_t*)0x7fff001fedfc = 0x94;
    *(uint8_t*)0x7fff001fedfb = 0xef;
    *(uint8_t*)0x7fff001fedfa = 0x9a;
    *(uint8_t*)0x7fff001fedf9 = 0xf8;
    *(uint64_t*)0x7fff001fedf8 = v21024;

    // 0x142844348: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t501;
    *(uint8_t*)0x7fff001fee06 = t502;
    *(uint8_t*)0x7fff001fee05 = t503;
    *(uint8_t*)0x7fff001fee04 = t504;
    *(uint8_t*)0x7fff001fee03 = t505;
    *(uint8_t*)0x7fff001fee02 = t506;
    *(uint8_t*)0x7fff001fee01 = t507;
    *(uint64_t*)0x7fff001fee00 = v21037;

    // 0x142844351: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v21050;

    // 0x14284437f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4a8e3d91a0efe47;

    // 0x142844382: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142844393: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4a8e3d91a0efe48;

    // 0x1428443bc: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t508;
    *(uint8_t*)0x7fff001fed6e = t509;
    *(uint8_t*)0x7fff001fed6d = t510;
    *(uint8_t*)0x7fff001fed6c = t511;
    *(uint8_t*)0x7fff001fed6b = t512;
    *(uint8_t*)0x7fff001fed6a = t513;
    *(uint8_t*)0x7fff001fed69 = t514;
    *(uint64_t*)0x7fff001fed68 = v21139;

    // 0x1428443d5: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t515;
    *(uint8_t*)0x7fff001fecbe = t516;
    *(uint8_t*)0x7fff001fecbd = t517;
    *(uint8_t*)0x7fff001fecbc = t518;
    *(uint8_t*)0x7fff001fecbb = t519;
    *(uint8_t*)0x7fff001fecba = t520;
    *(uint8_t*)0x7fff001fecb9 = t521;
    *(uint64_t*)0x7fff001fecb8 = v21172;

    // 0x1428443e4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v21185;

    // 0x1428443f3: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v21198;

    // 0x142844402: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t522;
    *(uint8_t*)0x7fff001fecb6 = t523;
    *(uint8_t*)0x7fff001fecb5 = t524;
    *(uint8_t*)0x7fff001fecb4 = t525;
    *(uint8_t*)0x7fff001fecb3 = t526;
    *(uint8_t*)0x7fff001fecb2 = t527;
    *(uint8_t*)0x7fff001fecb1 = t528;
    *(uint64_t*)0x7fff001fecb0 = v21211;

    // 0x142844411: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t529;
    *(uint8_t*)0x7fff001fecae = t530;
    *(uint8_t*)0x7fff001fecad = t531;
    *(uint8_t*)0x7fff001fecac = t532;
    *(uint8_t*)0x7fff001fecab = t533;
    *(uint8_t*)0x7fff001fecaa = t534;
    *(uint8_t*)0x7fff001feca9 = t535;
    *(uint64_t*)0x7fff001feca8 = v21224;

    // 0x142844420: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t536;
    *(uint8_t*)0x7fff001fecc6 = t537;
    *(uint8_t*)0x7fff001fecc5 = t538;
    *(uint8_t*)0x7fff001fecc4 = t539;
    *(uint8_t*)0x7fff001fecc3 = t540;
    *(uint8_t*)0x7fff001fecc2 = t541;
    *(uint8_t*)0x7fff001fecc1 = t542;
    *(uint64_t*)0x7fff001fecc0 = v21237;

    // 0x14284442f: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t543;
    *(uint8_t*)0x7fff001fed26 = t544;
    *(uint8_t*)0x7fff001fed25 = t545;
    *(uint8_t*)0x7fff001fed24 = t546;
    *(uint8_t*)0x7fff001fed23 = t547;
    *(uint8_t*)0x7fff001fed22 = t548;
    *(uint8_t*)0x7fff001fed21 = t549;
    *(uint64_t*)0x7fff001fed20 = v21250;

    // 0x14284443e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t550;
    *(uint8_t*)0x7fff001fed56 = t551;
    *(uint8_t*)0x7fff001fed55 = t552;
    *(uint8_t*)0x7fff001fed54 = t553;
    *(uint8_t*)0x7fff001fed53 = t554;
    *(uint8_t*)0x7fff001fed52 = t555;
    *(uint8_t*)0x7fff001fed51 = t556;
    *(uint64_t*)0x7fff001fed50 = v21263;

    // 0x14284444d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t557;
    *(uint8_t*)0x7fff001fedde = t558;
    *(uint8_t*)0x7fff001feddd = t559;
    *(uint8_t*)0x7fff001feddc = t560;
    *(uint8_t*)0x7fff001feddb = t561;
    *(uint8_t*)0x7fff001fedda = t562;
    *(uint8_t*)0x7fff001fedd9 = t563;
    *(uint64_t*)0x7fff001fedd8 = v21276;

    // 0x14284445b: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed4f = t529;
    *(uint8_t*)0x7fff001fed4e = t530;
    *(uint8_t*)0x7fff001fed4d = t531;
    *(uint8_t*)0x7fff001fed4c = t532;
    *(uint8_t*)0x7fff001fed4b = t533;
    *(uint8_t*)0x7fff001fed4a = t534;
    *(uint8_t*)0x7fff001fed49 = t535;
    *(uint64_t*)0x7fff001fed48 = v21224;

    // 0x142844493: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fed4f = t508;
    *(uint8_t*)0x7fff001fed4e = t509;
    *(uint8_t*)0x7fff001fed4d = t510;
    *(uint8_t*)0x7fff001fed4c = t511;
    *(uint8_t*)0x7fff001fed4b = t512;
    *(uint8_t*)0x7fff001fed4a = t513;
    *(uint8_t*)0x7fff001fed49 = t514;
    *(uint64_t*)0x7fff001fed48 = v21139;

    // 0x1428444cb: mov qword ptr [rdx + rax], r11
    *(uint8_t*)0x7fff001fed4f = t522;
    *(uint8_t*)0x7fff001fed4e = t523;
    *(uint8_t*)0x7fff001fed4d = t524;
    *(uint8_t*)0x7fff001fed4c = t525;
    *(uint8_t*)0x7fff001fed4b = t526;
    *(uint8_t*)0x7fff001fed4a = t527;
    *(uint8_t*)0x7fff001fed49 = t528;
    *(uint64_t*)0x7fff001fed48 = v21211;

    // 0x142844503: mov qword ptr [rdx + rax], r14
    *(uint64_t*)0x7fff001fed48 = v21050;

    // 0x14284453b: mov qword ptr [rdx + rax], rbx
    *(uint8_t*)0x7fff001fed4f = t515;
    *(uint8_t*)0x7fff001fed4e = t516;
    *(uint8_t*)0x7fff001fed4d = t517;
    *(uint8_t*)0x7fff001fed4c = t518;
    *(uint8_t*)0x7fff001fed4b = t519;
    *(uint8_t*)0x7fff001fed4a = t520;
    *(uint8_t*)0x7fff001fed49 = t521;
    *(uint64_t*)0x7fff001fed48 = v21172;

    // 0x142844573: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001fed4f = t550;
    *(uint8_t*)0x7fff001fed4e = t551;
    *(uint8_t*)0x7fff001fed4d = t552;
    *(uint8_t*)0x7fff001fed4c = t553;
    *(uint8_t*)0x7fff001fed4b = t554;
    *(uint8_t*)0x7fff001fed4a = t555;
    *(uint8_t*)0x7fff001fed49 = t556;
    *(uint64_t*)0x7fff001fed48 = v21263;

    // 0x1428445ab: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x7fff001fed4f = t536;
    *(uint8_t*)0x7fff001fed4e = t537;
    *(uint8_t*)0x7fff001fed4d = t538;
    *(uint8_t*)0x7fff001fed4c = t539;
    *(uint8_t*)0x7fff001fed4b = t540;
    *(uint8_t*)0x7fff001fed4a = t541;
    *(uint8_t*)0x7fff001fed49 = t542;
    *(uint64_t*)0x7fff001fed48 = v21237;

    // 0x1428445ea: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed4f = t564;
    *(uint8_t*)0x7fff001fed4e = t565;
    *(uint8_t*)0x7fff001fed4d = t566;
    *(uint8_t*)0x7fff001fed4c = t567;
    *(uint8_t*)0x7fff001fed4b = t568;
    *(uint8_t*)0x7fff001fed4a = t569;
    *(uint8_t*)0x7fff001fed49 = t570;
    *(uint64_t*)0x7fff001fed48 = v21725;

    // 0x142844622: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xe4;
    *(uint8_t*)0x7fff001fecde = 0xc4;
    *(uint8_t*)0x7fff001fecdd = 0xc9;
    *(uint8_t*)0x7fff001fecdc = 0x1b;
    *(uint8_t*)0x7fff001fecdb = 0xa1;
    *(uint8_t*)0x7fff001fecda = 0x5c;
    *(uint8_t*)0x7fff001fecd9 = 0xf8;
    *(uint64_t*)0x7fff001fecd8 = v21768;

    // 0x14284462c: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xde;
    *(uint8_t*)0x7fff001fecd6 = 0x9;
    *(uint8_t*)0x7fff001fecd5 = 0x89;
    *(uint8_t*)0x7fff001fecd4 = 0x45;
    *(uint8_t*)0x7fff001fecd3 = 0x1f;
    *(uint8_t*)0x7fff001fecd2 = 0xed;
    *(uint8_t*)0x7fff001fecd1 = 0xa4;
    *(uint64_t*)0x7fff001fecd0 = v21787;

    // 0x142844647: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x1b;
    *(uint8_t*)0x7fff001fed2e = 0x3b;
    *(uint8_t*)0x7fff001fed2d = 0xb6;
    *(uint8_t*)0x7fff001fed2c = 0xe3;
    *(uint8_t*)0x7fff001fed2b = 0x5e;
    *(uint8_t*)0x7fff001fed2a = 0xc2;
    *(uint8_t*)0x7fff001fed29 = 0xf7;
    *(uint64_t*)0x7fff001fed28 = v21820;

    // 0x14284464e: mov qword ptr [rax + rdi], rdx
    *(uint64_t*)0x7fff001fed48 = v21749;

    // 0x14284468a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v21901;

    // 0x1428446c8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe0bed88a5df45ab3;

    // 0x1428446cf: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21977;

    // 0x1428446e2: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe0bed88a5df45ab4;

    // 0x142844719: cmp r13, rax
    *(bytes<0>*)<sym> = 0x652bb30fe71b53e2;

    // 0x142844746: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v22117;

    // 0x1428447b7: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v22007;

    // 0x1428447c5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22264;

    // 0x1428447fc: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x2d;
    *(uint8_t*)0x7fff001fede6 = 0x1a;
    *(uint8_t*)0x7fff001fede5 = 0xe;
    *(uint8_t*)0x7fff001fede4 = 0x33;
    *(uint8_t*)0x7fff001fede3 = 0x62;
    *(uint8_t*)0x7fff001fede2 = 0x7b;
    *(uint8_t*)0x7fff001fede1 = 0xdf;
    *(uint64_t*)0x7fff001fede0 = v22335;

    // 0x14284482d: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xf6;
    *(uint8_t*)0x7fff001fedee = 0xf6;
    *(uint8_t*)0x7fff001feded = 0x34;
    *(uint8_t*)0x7fff001fedec = 0x85;
    *(uint8_t*)0x7fff001fedeb = 0x5d;
    *(uint8_t*)0x7fff001fedea = 0x41;
    *(uint8_t*)0x7fff001fede9 = 0xd3;
    *(uint64_t*)0x7fff001fede8 = v22397;

    // 0x14284485b: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xea;
    *(uint8_t*)0x7fff001fedf6 = 0x2b;
    *(uint8_t*)0x7fff001fedf5 = 0x90;
    *(uint8_t*)0x7fff001fedf4 = 0x4d;
    *(uint8_t*)0x7fff001fedf3 = 0xdd;
    *(uint8_t*)0x7fff001fedf2 = 0x75;
    *(uint8_t*)0x7fff001fedf1 = 0xfe;
    *(uint64_t*)0x7fff001fedf0 = v22457;

    // 0x142844889: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xa4;
    *(uint8_t*)0x7fff001fed8e = 0x1e;
    *(uint8_t*)0x7fff001fed8d = 0x55;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0x96;
    *(uint8_t*)0x7fff001fed8a = 0x39;
    *(uint8_t*)0x7fff001fed89 = 0x65;
    *(uint64_t*)0x7fff001fed88 = v22517;

    // 0x1428448ba: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xdf;
    *(uint8_t*)0x7fff001fed96 = 0xf7;
    *(uint8_t*)0x7fff001fed95 = 0xd8;
    *(uint8_t*)0x7fff001fed94 = 0xa5;
    *(uint8_t*)0x7fff001fed93 = 0xbb;
    *(uint8_t*)0x7fff001fed92 = 0x55;
    *(uint8_t*)0x7fff001fed91 = 0x82;
    *(uint64_t*)0x7fff001fed90 = v22577;

    // 0x1428448eb: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xa4;
    *(uint8_t*)0x7fff001feda6 = 0xdd;
    *(uint8_t*)0x7fff001feda5 = 0xe8;
    *(uint8_t*)0x7fff001feda4 = 0x1a;
    *(uint8_t*)0x7fff001feda3 = 0x3e;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0x8a;
    *(uint64_t*)0x7fff001feda0 = v22637;

    // 0x142844916: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v22395;

    // 0x142844923: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xbf;
    *(uint8_t*)0x7fff001fedb6 = 0x53;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0x30;
    *(uint8_t*)0x7fff001fedb3 = 0x5d;
    *(uint8_t*)0x7fff001fedb2 = 0xe1;
    *(uint8_t*)0x7fff001fedb1 = 0x81;
    *(uint64_t*)0x7fff001fedb0 = v22708;

    // 0x142844971: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22067;

    // 0x14284497c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x15;
    *(uint8_t*)0x7fff001fedc6 = 0x59;
    *(uint8_t*)0x7fff001fedc5 = 0xc;
    *(uint8_t*)0x7fff001fedc4 = 0x70;
    *(uint8_t*)0x7fff001fedc3 = 0xc5;
    *(uint8_t*)0x7fff001fedc2 = 0xca;
    *(uint8_t*)0x7fff001fedc1 = 0x5f;
    *(uint64_t*)0x7fff001fedc0 = v22826;

    // 0x1428449aa: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v22876;

    // 0x1428449c5: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v20987;

    // 0x1428449fb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x64;
    *(uint8_t*)0x7fff001fedae = 0xe6;
    *(uint8_t*)0x7fff001fedad = 0x2;
    *(uint8_t*)0x7fff001fedac = 0x4b;
    *(uint8_t*)0x7fff001fedab = 0x3f;
    *(uint8_t*)0x7fff001fedaa = 0xa;
    *(uint8_t*)0x7fff001feda9 = 0x37;
    *(uint64_t*)0x7fff001feda8 = v22967;

    // 0x142844ac8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23203;

    // 0x142844b10: mov qword ptr [rcx + rsi], r14
    *(uint8_t*)0x7fff001fed4f = 0x1b;
    *(uint8_t*)0x7fff001fed4e = 0x3b;
    *(uint8_t*)0x7fff001fed4d = 0xb6;
    *(uint8_t*)0x7fff001fed4c = 0xe3;
    *(uint8_t*)0x7fff001fed4b = 0x5e;
    *(uint8_t*)0x7fff001fed4a = 0xc2;
    *(uint8_t*)0x7fff001fed49 = 0xf7;
    *(uint64_t*)0x7fff001fed48 = v23276;

    // 0x142844b2a: cmp r12, rax
    *(bytes<0>*)<sym> = t571;

    // 0x142844b5f: and r10d, r11d
    *(bytes<0>*)<sym> = t572;

    // 0x142844b65: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t573;
    *(uint8_t*)0x7fff001fed36 = t574;
    *(uint8_t*)0x7fff001fed35 = t575;
    *(uint8_t*)0x7fff001fed34 = t576;
    *(uint8_t*)0x7fff001fed33 = t577;
    *(uint8_t*)0x7fff001fed32 = t578;
    *(uint8_t*)0x7fff001fed31 = t579;
    *(uint64_t*)0x7fff001fed30 = v23373;

    // 0x142844c44: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v23635;

    // 0x142844c57: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t580;
    *(uint8_t*)0x7fff001fee2e = t580;

    // 0x142844c5b: and eax, r15d
    *(bytes<0>*)<sym> = t581;

    // 0x142844c61: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t582;
    *(uint8_t*)0x7fff001fedbe = t583;
    *(uint8_t*)0x7fff001fedbd = t584;
    *(uint8_t*)0x7fff001fedbc = t585;
    *(uint8_t*)0x7fff001fedbb = t586;
    *(uint8_t*)0x7fff001fedba = t587;
    *(uint8_t*)0x7fff001fedb9 = t588;
    *(uint64_t*)0x7fff001fedb8 = v23668;

    // 0x142844c94: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t589;
    *(uint8_t*)0x7fff001fed9e = t590;
    *(uint8_t*)0x7fff001fed9d = t591;
    *(uint8_t*)0x7fff001fed9c = t592;
    *(uint8_t*)0x7fff001fed9b = t593;
    *(uint8_t*)0x7fff001fed9a = t594;
    *(uint8_t*)0x7fff001fed99 = t595;
    *(uint64_t*)0x7fff001fed98 = v23739;

    // 0x142844d88: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v24017;

    // 0x142844dd4: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v24085;

    // 0x142844def: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbb9212d32a62f016;

    // 0x142844e04: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v24139;

    // 0x142844e1d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v24156;

    // 0x142844e36: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v24173;

    // 0x142844e52: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v24190;
```
