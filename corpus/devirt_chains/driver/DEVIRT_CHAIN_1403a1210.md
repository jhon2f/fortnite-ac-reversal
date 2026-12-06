# Devirtualized pseudocode — chain driver_1403a1210

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a1210` |
| seed | `0xf209cf86a24f5631` |
| insns_emulated | `3896` |
| expected_insns | `1448` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2586c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1383 |
| raw mem_writes | 6224 |
| stmts after lifting | 2989 |
| constant-only writes before fold | 1857 |
| constant-only writes after fold  | 1857 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 1235 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2586e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3323 ^ v2403)
    t3 = (v3718 + v2055)
    t4 = (v6491 - v6483)
    t5 = (v6493 + v6425)
    t6 = (v6509 - v6483)
    t7 = (v6501 - v6523)
    t8 = (v6535 + v6527)
    t9 = (v6483 + v6523)
   t10 = (v6511 - v6523)
   t11 = (v6622 - v6624)
   t12 = (v6686 + v6624)
   t13 = zext<?>(v6713)
   t14 = zext<?>(v6721)
   t15 = zext<?>(v6736)
   t16 = zext<?>(v6739)
   t17 = zext<?>(v6747)
   t18 = (v6762 >> 0x1b)
   t19 = zext<?>(v6771)
   t20 = zext<?>(v6774)
   t21 = zext<?>(v6791)
   t22 = zext<?>(v6794)
   t23 = concat(0x0, (((~(v6828) & ~(v6832)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v6846)
   t25 = zext<?>(v6862)
   t26 = zext<?>(v6871)
   t27 = (v6863 << 0x1b)
   t28 = (v6711 >> 0x36)
   t29 = zext<?>(v6909)
   t30 = concat(0x0, (((~(v6991) & ~(v6995)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v7040)
   t32 = zext<?>(v7049)
   t33 = concat(0x0, ((v7070 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v7074)
   t35 = zext<?>(v7082)
   t36 = zext<?>(v7090)
   t37 = zext<?>(v7099)
   t38 = zext<?>(v7116)
   t39 = (v7125 & v6886)
   t40 = (v7117 << 0x36)
   t41 = (v7127 | v7134)
   t42 = (v7148 - v7141)
   t43 = (v7158 + v7141)
   t44 = (v7438 + v3722)
   t45 = (v8029 ^ v2403)
   t46 = (v8649 - v9313)
   t47 = -(v9353)
   t48 = (v9353 + v9377)
   t49 = (v9381 - v9377)
   t50 = (v9441 - v9443)
   t51 = (v9462 + v9443)
   t52 = (v9499 & v9497)
   t53 = (v9487 & v9497)
   t54 = (v9515 >> 0x24)
   t55 = zext<?>(v9533)
   t56 = zext<?>(v9549)
   t57 = zext<?>(v9573)
   t58 = (v9574 << 0x24)
   t59 = (v9476 - v9600)
   t60 = (v9696 * v9600)
   t61 = (v9600 - v9702)
   t62 = (v9698 - v9702)
   t63 = (v9702 + v9712)
   t64 = (v9716 - v9712)
   t65 = (v9918 - v9916)
   t66 = -(v9916)
   t67 = (v9958 + v9942)
   t68 = (v10369 * v10367)
   t69 = (v10375 >> 0x20)
   t70 = (v10384 >> 0x3c)
   t71 = (v10377 >> (zext<64>(extract<7:0>(v10386)) & 0x3f))
   t72 = (v10393 ^ v10371)
   t73 = (v10402 * v10367)
   t74 = (v10409 ^ v10363)
   t75 = (v10365 << 0x30)
   t76 = (v10420 | v10259)
   t77 = (v10434 * v10413)
   t78 = -(v10436)
   t79 = (v10452 * v10413)
   t80 = (v10458 ^ v10363)
   t81 = (v10460 ^ v10454)
   t82 = (v10474 * v10413)
   t83 = (v10480 - v10476)
   t84 = extract<63:56>(v2048)
   t85 = extract<55:48>(v2048)
   t86 = extract<47:40>(v2048)
   t87 = extract<39:32>(v2048)
   t88 = extract<31:24>(v2048)
   t89 = extract<23:16>(v2048)
   t90 = extract<15:8>(v2048)
   t91 = extract<63:56>(v2050)
   t92 = extract<55:48>(v2050)
   t93 = extract<47:40>(v2050)
   t94 = extract<39:32>(v2050)
   t95 = extract<31:24>(v2050)
   t96 = extract<23:16>(v2050)
   t97 = extract<15:8>(v2050)
   t98 = extract<63:56>(v2054)
   t99 = extract<55:48>(v2054)
  t100 = extract<47:40>(v2054)
  t101 = extract<39:32>(v2054)
  t102 = extract<31:24>(v2054)
  t103 = extract<23:16>(v2054)
  t104 = extract<15:8>(v2054)
  t105 = extract<63:56>(v2058)
  t106 = extract<55:48>(v2058)
  t107 = extract<47:40>(v2058)
  t108 = extract<39:32>(v2058)
  t109 = extract<31:24>(v2058)
  t110 = extract<23:16>(v2058)
  t111 = extract<15:8>(v2058)
  t112 = extract<63:56>(v2056)
  t113 = extract<55:48>(v2056)
  t114 = extract<47:40>(v2056)
  t115 = extract<39:32>(v2056)
  t116 = extract<31:24>(v2056)
  t117 = extract<23:16>(v2056)
  t118 = extract<15:8>(v2056)
  t119 = extract<63:56>(v2051)
  t120 = extract<55:48>(v2051)
  t121 = extract<47:40>(v2051)
  t122 = extract<39:32>(v2051)
  t123 = extract<31:24>(v2051)
  t124 = extract<23:16>(v2051)
  t125 = extract<15:8>(v2051)
  t126 = extract<63:56>(v2053)
  t127 = extract<55:48>(v2053)
  t128 = extract<47:40>(v2053)
  t129 = extract<39:32>(v2053)
  t130 = extract<31:24>(v2053)
  t131 = extract<23:16>(v2053)
  t132 = extract<15:8>(v2053)
  t133 = extract<63:56>(v2055)
  t134 = extract<55:48>(v2055)
  t135 = extract<47:40>(v2055)
  t136 = extract<39:32>(v2055)
  t137 = extract<31:24>(v2055)
  t138 = extract<23:16>(v2055)
  t139 = extract<15:8>(v2055)
  t140 = extract<63:56>(v2057)
  t141 = extract<55:48>(v2057)
  t142 = extract<47:40>(v2057)
  t143 = extract<39:32>(v2057)
  t144 = extract<31:24>(v2057)
  t145 = extract<23:16>(v2057)
  t146 = extract<15:8>(v2057)
  t147 = extract<63:56>(v2403)
  t148 = extract<55:48>(v2403)
  t149 = extract<47:40>(v2403)
  t150 = extract<39:32>(v2403)
  t151 = extract<31:24>(v2403)
  t152 = extract<23:16>(v2403)
  t153 = extract<15:8>(v2403)
  t154 = extract<63:56>(v2059)
  t155 = extract<55:48>(v2059)
  t156 = extract<47:40>(v2059)
  t157 = extract<39:32>(v2059)
  t158 = extract<31:24>(v2059)
  t159 = extract<23:16>(v2059)
  t160 = extract<15:8>(v2059)
  t161 = extract<63:56>(v2049)
  t162 = extract<55:48>(v2049)
  t163 = extract<47:40>(v2049)
  t164 = extract<39:32>(v2049)
  t165 = extract<31:24>(v2049)
  t166 = extract<23:16>(v2049)
  t167 = extract<15:8>(v2049)
  t168 = extract<63:56>(v3698)
  t169 = extract<55:48>(v3698)
  t170 = extract<47:40>(v3698)
  t171 = extract<39:32>(v3698)
  t172 = extract<31:24>(v3698)
  t173 = extract<23:16>(v3698)
  t174 = extract<15:8>(v3698)
  t175 = extract<63:56>(v3722)
  t176 = extract<55:48>(v3722)
  t177 = extract<47:40>(v3722)
  t178 = extract<39:32>(v3722)
  t179 = extract<31:24>(v3722)
  t180 = extract<23:16>(v3722)
  t181 = extract<15:8>(v3722)
  t182 = extract<63:56>(v3741)
  t183 = extract<55:48>(v3741)
  t184 = extract<47:40>(v3741)
  t185 = extract<39:32>(v3741)
  t186 = extract<31:24>(v3741)
  t187 = extract<23:16>(v3741)
  t188 = extract<15:8>(v3741)
  t189 = extract<63:56>(v4671)
  t190 = extract<55:48>(v4671)
  t191 = extract<47:40>(v4671)
  t192 = extract<39:32>(v4671)
  t193 = extract<31:24>(v4671)
  t194 = extract<23:16>(v4671)
  t195 = extract<15:8>(v4671)
  t196 = extract<63:56>(v4684)
  t197 = extract<55:48>(v4684)
  t198 = extract<47:40>(v4684)
  t199 = extract<39:32>(v4684)
  t200 = extract<31:24>(v4684)
  t201 = extract<23:16>(v4684)
  t202 = extract<15:8>(v4684)
  t203 = extract<63:56>(v4697)
  t204 = extract<55:48>(v4697)
  t205 = extract<47:40>(v4697)
  t206 = extract<39:32>(v4697)
  t207 = extract<31:24>(v4697)
  t208 = extract<23:16>(v4697)
  t209 = extract<15:8>(v4697)
  t210 = extract<63:56>(v4710)
  t211 = extract<55:48>(v4710)
  t212 = extract<47:40>(v4710)
  t213 = extract<39:32>(v4710)
  t214 = extract<31:24>(v4710)
  t215 = extract<23:16>(v4710)
  t216 = extract<15:8>(v4710)
  t217 = extract<63:56>(v4723)
  t218 = extract<55:48>(v4723)
  t219 = extract<47:40>(v4723)
  t220 = extract<39:32>(v4723)
  t221 = extract<31:24>(v4723)
  t222 = extract<23:16>(v4723)
  t223 = extract<15:8>(v4723)
  t224 = extract<63:56>(v4736)
  t225 = extract<55:48>(v4736)
  t226 = extract<47:40>(v4736)
  t227 = extract<39:32>(v4736)
  t228 = extract<31:24>(v4736)
  t229 = extract<23:16>(v4736)
  t230 = extract<15:8>(v4736)
  t231 = extract<63:56>(v6603)
  t232 = extract<55:48>(v6603)
  t233 = extract<47:40>(v6603)
  t234 = extract<39:32>(v6603)
  t235 = extract<31:24>(v6603)
  t236 = extract<23:16>(v6603)
  t237 = extract<15:8>(v6603)
  t238 = extract<63:56>(v6690)
  t239 = extract<55:48>(v6690)
  t240 = extract<47:40>(v6690)
  t241 = extract<39:32>(v6690)
  t242 = extract<31:24>(v6690)
  t243 = extract<23:16>(v6690)
  t244 = extract<15:8>(v6690)
  t245 = extract<31:0>(v6711)
  t246 = (v6736 & 0x7ffffff)
  t247 = (v6721 & 0x7ffffff)
  t248 = extract<31:0>(v6764)
  t249 = (v6771 & 0x7ffffff)
  t250 = -(v6747)
  t251 = (v6791 & 0x7ffffff)
  t252 = -(extract<31:0>(v6834))
  t253 = (0x7ffffff & v6862)
  t254 = extract<31:0>(v6900)
  t255 = (v6871 - v6846)
  t256 = extract<63:56>(v7012)
  t257 = extract<55:48>(v7012)
  t258 = extract<47:40>(v7012)
  t259 = extract<39:32>(v7012)
  t260 = extract<31:24>(v7012)
  t261 = extract<23:16>(v7012)
  t262 = extract<15:8>(v7012)
  t263 = extract<63:56>(v7025)
  t264 = extract<55:48>(v7025)
  t265 = extract<47:40>(v7025)
  t266 = extract<39:32>(v7025)
  t267 = extract<31:24>(v7025)
  t268 = extract<23:16>(v7025)
  t269 = extract<15:8>(v7025)
  t270 = (v6794 + extract<31:0>(v6834))
  t271 = -(v7040)
  t272 = (v7049 & 0x7ffffff)
  t273 = (extract<31:0>(v7072) & extract<31:0>(v6834))
  t274 = (v7074 | extract<31:0>(v7038))
  t275 = (v7082 + v6909)
  t276 = (v7099 - v7090)
  t277 = extract<63:56>(v7162)
  t278 = extract<55:48>(v7162)
  t279 = extract<47:40>(v7162)
  t280 = extract<39:32>(v7162)
  t281 = extract<31:24>(v7162)
  t282 = extract<23:16>(v7162)
  t283 = extract<15:8>(v7162)
  t284 = extract<63:56>(v7522)
  t285 = extract<55:48>(v7522)
  t286 = extract<47:40>(v7522)
  t287 = extract<39:32>(v7522)
  t288 = extract<31:24>(v7522)
  t289 = extract<23:16>(v7522)
  t290 = extract<15:8>(v7522)
  t291 = extract<63:56>(v7551)
  t292 = extract<55:48>(v7551)
  t293 = extract<47:40>(v7551)
  t294 = extract<39:32>(v7551)
  t295 = extract<31:24>(v7551)
  t296 = extract<23:16>(v7551)
  t297 = extract<15:8>(v7551)
  t298 = extract<63:56>(v7887)
  t299 = extract<55:48>(v7887)
  t300 = extract<47:40>(v7887)
  t301 = extract<39:32>(v7887)
  t302 = extract<31:24>(v7887)
  t303 = extract<23:16>(v7887)
  t304 = extract<15:8>(v7887)
  t305 = extract<63:56>(v8476)
  t306 = extract<55:48>(v8476)
  t307 = extract<47:40>(v8476)
  t308 = extract<39:32>(v8476)
  t309 = extract<31:24>(v8476)
  t310 = extract<23:16>(v8476)
  t311 = extract<15:8>(v8476)
  t312 = extract<63:56>(v8651)
  t313 = extract<55:48>(v8651)
  t314 = extract<47:40>(v8651)
  t315 = extract<39:32>(v8651)
  t316 = extract<31:24>(v8651)
  t317 = extract<23:16>(v8651)
  t318 = extract<15:8>(v8651)
  t319 = extract<63:56>(v8664)
  t320 = extract<55:48>(v8664)
  t321 = extract<47:40>(v8664)
  t322 = extract<39:32>(v8664)
  t323 = extract<31:24>(v8664)
  t324 = extract<23:16>(v8664)
  t325 = extract<15:8>(v8664)
  t326 = extract<63:56>(v8677)
  t327 = extract<55:48>(v8677)
  t328 = extract<47:40>(v8677)
  t329 = extract<39:32>(v8677)
  t330 = extract<31:24>(v8677)
  t331 = extract<23:16>(v8677)
  t332 = extract<15:8>(v8677)
  t333 = extract<63:56>(v8690)
  t334 = extract<55:48>(v8690)
  t335 = extract<47:40>(v8690)
  t336 = extract<39:32>(v8690)
  t337 = extract<31:24>(v8690)
  t338 = extract<23:16>(v8690)
  t339 = extract<15:8>(v8690)
  t340 = extract<63:56>(v8716)
  t341 = extract<55:48>(v8716)
  t342 = extract<47:40>(v8716)
  t343 = extract<39:32>(v8716)
  t344 = extract<31:24>(v8716)
  t345 = extract<23:16>(v8716)
  t346 = extract<15:8>(v8716)
  t347 = extract<63:56>(v8729)
  t348 = extract<55:48>(v8729)
  t349 = extract<47:40>(v8729)
  t350 = extract<39:32>(v8729)
  t351 = extract<31:24>(v8729)
  t352 = extract<23:16>(v8729)
  t353 = extract<15:8>(v8729)
  t354 = extract<63:56>(v8742)
  t355 = extract<55:48>(v8742)
  t356 = extract<47:40>(v8742)
  t357 = extract<39:32>(v8742)
  t358 = extract<31:24>(v8742)
  t359 = extract<23:16>(v8742)
  t360 = extract<15:8>(v8742)
  t361 = extract<63:56>(v9409)
  t362 = extract<55:48>(v9409)
  t363 = extract<47:40>(v9409)
  t364 = extract<39:32>(v9409)
  t365 = extract<31:24>(v9409)
  t366 = extract<23:16>(v9409)
  t367 = extract<15:8>(v9409)
  t368 = extract<31:0>(v9517)
  t369 = (v9508 - v9501)
  t370 = (extract<31:0>(v9517) + zext<?>(v9543))
  t371 = (v9549 - (v9533 + zext<?>(v9567)))
  t372 = extract<63:56>(v9466)
  t373 = extract<55:48>(v9466)
  t374 = extract<47:40>(v9466)
  t375 = extract<39:32>(v9466)
  t376 = extract<31:24>(v9466)
  t377 = extract<23:16>(v9466)
  t378 = extract<15:8>(v9466)
  t379 = extract<63:56>(v9646)
  t380 = extract<55:48>(v9646)
  t381 = extract<47:40>(v9646)
  t382 = extract<39:32>(v9646)
  t383 = extract<31:24>(v9646)
  t384 = extract<23:16>(v9646)
  t385 = extract<15:8>(v9646)
  t386 = extract<63:56>(v9744)
  t387 = extract<55:48>(v9744)
  t388 = extract<47:40>(v9744)
  t389 = extract<39:32>(v9744)
  t390 = extract<31:24>(v9744)
  t391 = extract<23:16>(v9744)
  t392 = extract<15:8>(v9744)
  t393 = extract<63:56>(v9897)
  t394 = extract<55:48>(v9897)
  t395 = extract<47:40>(v9897)
  t396 = extract<39:32>(v9897)
  t397 = extract<31:24>(v9897)
  t398 = extract<23:16>(v9897)
  t399 = extract<15:8>(v9897)
  t400 = extract<63:56>(v9962)
  t401 = extract<55:48>(v9962)
  t402 = extract<47:40>(v9962)
  t403 = extract<39:32>(v9962)
  t404 = extract<31:24>(v9962)
  t405 = extract<23:16>(v9962)
  t406 = extract<15:8>(v9962)
  t407 = extract<63:56>(v10241)
  t408 = extract<55:48>(v10241)
  t409 = extract<47:40>(v10241)
  t410 = extract<39:32>(v10241)
  t411 = extract<31:24>(v10241)
  t412 = extract<23:16>(v10241)
  t413 = extract<15:8>(v10241)
  t414 = extract<63:56>(v10249)
  t415 = extract<55:48>(v10249)
  t416 = extract<47:40>(v10249)
  t417 = extract<39:32>(v10249)
  t418 = extract<31:24>(v10249)
  t419 = extract<23:16>(v10249)
  t420 = extract<15:8>(v10249)
  t421 = extract<63:56>(v10281)
  t422 = extract<55:48>(v10281)
  t423 = extract<47:40>(v10281)
  t424 = extract<39:32>(v10281)
  t425 = extract<31:24>(v10281)
  t426 = extract<23:16>(v10281)
  t427 = extract<15:8>(v10281)
  t428 = extract<63:56>(v10279)
  t429 = extract<55:48>(v10279)
  t430 = extract<47:40>(v10279)
  t431 = extract<39:32>(v10279)
  t432 = extract<31:24>(v10279)
  t433 = extract<23:16>(v10279)
  t434 = extract<15:8>(v10279)
  t435 = extract<7:0>(v10427)
  t436 = (0x2 * extract<7:0>(v10427))
  t437 = (0x3 * extract<7:0>(v10427))
  t438 = (0x4 * extract<7:0>(v10427))
  t439 = (0x5 * extract<7:0>(v10427))
  t440 = (0x6 * extract<7:0>(v10427))
  t441 = (0x7 * extract<7:0>(v10427))
  t442 = (0x8 * extract<7:0>(v10427))
  t443 = (0x9 * extract<7:0>(v10427))
  t444 = (0xa * extract<7:0>(v10427))
  t445 = (0xb * extract<7:0>(v10427))
  t446 = (0xc * extract<7:0>(v10427))
  t447 = (0xd * extract<7:0>(v10427))
  t448 = (0xe * extract<7:0>(v10427))
  t449 = (0xf * extract<7:0>(v10427))
  t450 = (0x10 * extract<7:0>(v10427))
  t451 = (0x11 * extract<7:0>(v10427))
  t452 = (0x12 * extract<7:0>(v10427))
  t453 = (0x13 * extract<7:0>(v10427))
  t454 = (0x14 * extract<7:0>(v10427))
  t455 = (0x15 * extract<7:0>(v10427))
  t456 = (0x16 * extract<7:0>(v10427))
  t457 = (0x17 * extract<7:0>(v10427))
  t458 = (0x18 * extract<7:0>(v10427))
  t459 = (0x19 * extract<7:0>(v10427))
  t460 = (0x1a * extract<7:0>(v10427))
  t461 = (0x1b * extract<7:0>(v10427))
  t462 = (0x1c * extract<7:0>(v10427))
  t463 = (0x1d * extract<7:0>(v10427))
  t464 = (0x1e * extract<7:0>(v10427))
  t465 = (0x1f * extract<7:0>(v10427))
  t466 = (0x20 * extract<7:0>(v10427))
  t467 = (0x21 * extract<7:0>(v10427))
  t468 = (0x22 * extract<7:0>(v10427))
  t469 = (0x23 * extract<7:0>(v10427))
  t470 = (0x24 * extract<7:0>(v10427))
  t471 = (0x25 * extract<7:0>(v10427))
  t472 = (0x26 * extract<7:0>(v10427))
  t473 = (0x27 * extract<7:0>(v10427))
  t474 = (0x28 * extract<7:0>(v10427))
  t475 = (0x29 * extract<7:0>(v10427))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420f823c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142744531: mov rbp, rsp
    rbp = v2770;

    // 0x14274453b: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142744547: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14274454f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14274458f: mov rax, rcx
    rax = v2865;

    // 0x1427445a0: mov rcx, r14
    rcx = v2882;

    // 0x1427445b3: imul rdx, rax
    rdx = v2902;

    // 0x1427445e4: mov rax, rsi
    rax = v2970;

    // 0x1427445f5: mov rdi, r10
    rdi = v2805;

    // 0x1427445f8: xor rdi, rsi
    rdi = v2985;

    // 0x1427445ff: mov rcx, rdi
    rcx = v2996;

    // 0x142744606: mov r8, rdi
    r8 = v2996;

    // 0x142744617: mov r9, r8
    r9 = v3032;

    // 0x142744624: mov r8, r10
    r8 = v2805;

    // 0x142744627: xor r8, rdi
    r8 = v3038;

    // 0x14274462e: mov rcx, r8
    rcx = v3049;

    // 0x142744635: mov rsi, r8
    rsi = v3049;

    // 0x142744649: mov r11, r9
    r11 = v3036;

    // 0x142744656: mov r8, r10
    r8 = v2805;

    // 0x142744659: xor r8, rdi
    r8 = v3098;

    // 0x142744660: mov rcx, r8
    rcx = v3109;

    // 0x142744667: mov r9, r8
    r9 = v3109;

    // 0x14274469c: sete bl
    rbx = t1;

    // 0x1427446ad: mov rdi, r10
    rdi = v2805;

    // 0x1427446b0: xor rdi, rsi
    rdi = v3194;

    // 0x1427446b7: mov rcx, rdi
    rcx = v3216;

    // 0x1427446be: mov r8, rdi
    r8 = v3216;

    // 0x1427446cf: and bl, al
    rbx = t1;

    // 0x14274470f: mov rbx, rsi
    rbx = v3315;

    // 0x142744720: mov r8, r13
    r8 = v3325;

    // 0x142744723: xor r8, rsi
    r8 = v3327;

    // 0x14274472a: mov rcx, r8
    rcx = v3338;

    // 0x142744731: mov rdi, r8
    rdi = v3338;

    // 0x142744745: mov r10, r13
    r10 = v3325;

    // 0x142744748: xor r10, r9
    r10 = v3367;

    // 0x14274474f: mov rcx, r10
    rcx = v3378;

    // 0x142744756: mov r11, r10
    r11 = v3378;

    // 0x14274477e: mov r10, rcx
    r10 = v3438;

    // 0x142744795: or rcx, rax
    rcx = v3471;

    // 0x1427447a2: imul rdx, rcx
    rdx = v3485;

    // 0x1427447b3: mov r11, rcx
    r11 = v3493;

    // 0x1427447d3: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3522;

    // 0x1427447f0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14274480f: mov r9, r13
    r9 = v3325;

    // 0x142744812: xor r9, r8
    r9 = v3590;

    // 0x142744819: mov rcx, r9
    rcx = v3601;

    // 0x142744820: mov r14, r9
    r14 = v3601;

    // 0x142744848: mov r8, r13
    r8 = v3325;

    // 0x14274484b: xor r8, rdi
    r8 = v3651;

    // 0x142744852: mov rcx, r8
    rcx = v3662;

    // 0x142744859: mov r9, r8
    r9 = v3662;

    // 0x142744866: xor rbx, qword ptr [r12 + 0x150]
    rbx = t2;

    // 0x142744880: add rcx, qword ptr [r12 + 0x100]
    rcx = t3;

    // 0x14274488f: imul r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x1427448d6: mov r9, r13
    r9 = v3325;

    // 0x1427448dd: xor r9, rdi
    r9 = v3805;

    // 0x1427448e4: mov rcx, r9
    rcx = v3827;

    // 0x1427448eb: mov r10, r9
    r10 = v3827;

    // 0x14274491f: or rcx, r8
    rcx = v3785;

    // 0x142744930: xor r13, r8
    r13 = v3930;

    // 0x142744937: mov rcx, r13
    rcx = v3939;

    // 0x14274493e: mov r10, r13
    r10 = v3939;

    // 0x142744977: mov rdi, rcx
    rdi = v4020;

    // 0x14274498e: imul rsi, rdi
    rsi = v3632;

    // 0x142744995: mov r8, qword ptr [rbp - 0x10]
    r8 = v2865;

    // 0x142744999: imul rcx, r8
    rcx = v4062;

    // 0x1427449e7: sub rdx, rdi
    rdx = v4149;

    // 0x1427449fd: add r11, rdi
    r11 = v4183;

    // 0x142744a05: add r11, rsi
    r11 = v4191;

    // 0x142744a44: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2805;

    // 0x142744a48: mov rcx, rdi
    rcx = v4280;

    // 0x142744a59: mov rax, rcx
    rax = v4284;

    // 0x142744a5f: mov rbx, rax
    rbx = v4295;

    // 0x142744a67: imul r12, r8
    r12 = v4272;

    // 0x142744a85: mov r11, rdx
    r11 = v4330;

    // 0x142744a88: mov rcx, rax
    rcx = v4329;

    // 0x142744a8b: add rcx, rbx
    rcx = v4300;

    // 0x142744abc: mov rsi, rcx
    rsi = v4338;

    // 0x142744ac9: mov rdi, rcx
    rdi = v4338;

    // 0x142744afc: mov rax, rcx
    rax = v4338;

    // 0x142744b39: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x142744b40: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142744b4a: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x142744b52: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142744b5a: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142744b68: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142744b76: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x142744b84: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142744b9c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2922;

    // 0x142744bca: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x142744bf5: add rax, rcx
    rax = v4851;

    // 0x142744c02: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2807;

    // 0x142744c23: mov rdi, r14
    rdi = v4753;

    // 0x142744c26: xor rdi, rsi
    rdi = v4900;

    // 0x142744c2d: mov rcx, rdi
    rcx = v4911;

    // 0x142744c34: mov r13, rdi
    r13 = v4911;

    // 0x142744c4b: mov r10, rcx
    r10 = v4942;

    // 0x142744c5f: mov rsi, r14
    rsi = v4753;

    // 0x142744c62: xor rsi, rdx
    rsi = v4963;

    // 0x142744c69: mov rcx, rsi
    rcx = v4974;

    // 0x142744c70: mov rdi, rsi
    rdi = v4974;

    // 0x142744c7d: mov r9, rdi
    r9 = v5003;

    // 0x142744c8a: mov r8, r14
    r8 = v4753;

    // 0x142744c8d: xor r8, rdi
    r8 = v5012;

    // 0x142744c94: mov rcx, r8
    rcx = v5023;

    // 0x142744c9b: mov rsi, r8
    rsi = v5023;

    // 0x142744cbd: mov rdi, r14
    rdi = v4753;

    // 0x142744cc0: xor rdi, rdx
    rdi = v5074;

    // 0x142744cc7: mov rcx, rdi
    rcx = v5085;

    // 0x142744cce: mov r8, rdi
    r8 = v5085;

    // 0x142744d3a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3542;

    // 0x142744d53: mov rdi, r14
    rdi = v4753;

    // 0x142744d56: xor rdi, rsi
    rdi = v5247;

    // 0x142744d5d: mov rcx, rdi
    rcx = v5258;

    // 0x142744d64: mov r8, rdi
    r8 = v5258;

    // 0x142744d78: mov r9, qword ptr [rbp - 0x48]
    r9 = v4203;

    // 0x142744d9c: mov r8, rcx
    r8 = v5337;

    // 0x142744da9: mov r9, qword ptr [rbp - 0x70]
    r9 = v2805;

    // 0x142744dad: mov rdi, r9
    rdi = v5343;

    // 0x142744db0: xor rdi, rax
    rdi = v5341;

    // 0x142744db7: mov rcx, rdi
    rcx = v5354;

    // 0x142744dbe: mov rsi, rdi
    rsi = v5354;

    // 0x142744dc5: shr rsi, cl
    rsi = v5369;

    // 0x142744dcb: mov r11, r8
    r11 = v5383;

    // 0x142744de3: mov r8, r9
    r8 = v5343;

    // 0x142744de6: mov rbx, r9
    rbx = v5343;

    // 0x142744de9: xor r8, rdi
    r8 = v5414;

    // 0x142744df0: mov rcx, r8
    rcx = v5427;

    // 0x142744df7: mov rax, r8
    rax = v5427;

    // 0x142744e22: xor r9, r8
    r9 = v5483;

    // 0x142744e29: mov rcx, r9
    rcx = v5492;

    // 0x142744e30: mov rsi, r9
    rsi = v5492;

    // 0x142744e4e: mov r9, rbx
    r9 = v5418;

    // 0x142744e51: xor r9, r8
    r9 = v5539;

    // 0x142744e58: mov rcx, r9
    rcx = v5550;

    // 0x142744e5f: mov r10, r9
    r10 = v5550;

    // 0x142744ea1: mov rax, qword ptr [rbp - 0x10]
    rax = v2865;

    // 0x142744ea8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4020;

    // 0x142744ebc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3325;

    // 0x142744ec0: xor rdi, rax
    rdi = v5666;

    // 0x142744ec7: mov rcx, rdi
    rcx = v5677;

    // 0x142744ece: mov r8, rdi
    r8 = v5677;

    // 0x142744ef1: sub rax, rdx
    rax = v5735;

    // 0x142744ef4: imul rax, r13
    rax = v5737;

    // 0x142744ef8: add rax, rdx
    rax = v5745;

    // 0x142744efb: mov rcx, r8
    rcx = v5717;

    // 0x142744f0e: imul r9, rsi
    r9 = v5769;

    // 0x142744f1c: mov rsi, rbx
    rsi = v5418;

    // 0x142744f1f: xor rsi, rdx
    rsi = v5781;

    // 0x142744f26: mov rcx, rsi
    rcx = v5792;

    // 0x142744f2d: mov r10, rsi
    r10 = v5792;

    // 0x142744f4b: mov rdx, rbx
    rdx = v5418;

    // 0x142744f4e: xor rdx, rax
    rdx = v5840;

    // 0x142744f55: mov rcx, rdx
    rcx = v5851;

    // 0x142744f5c: mov rsi, rdx
    rsi = v5851;

    // 0x142744f87: mov rsi, rbx
    rsi = v5418;

    // 0x142744f8a: xor rsi, rax
    rsi = v5907;

    // 0x142744f91: mov rcx, rsi
    rcx = v5918;

    // 0x142744f98: mov rdi, rsi
    rdi = v5918;

    // 0x142744fbc: mov r11, qword ptr [rbp - 0x38]
    r11 = v4093;

    // 0x142744fe8: mov rdi, rbx
    rdi = v5418;

    // 0x142744feb: xor rdi, rsi
    rdi = v6019;

    // 0x142744ff2: mov rcx, rdi
    rcx = v6030;

    // 0x142744ff9: mov r8, rdi
    r8 = v6030;

    // 0x14274500d: mov rdi, r11
    rdi = v6070;

    // 0x142745031: mov rsi, rbx
    rsi = v5418;

    // 0x142745034: xor rsi, rdx
    rsi = v6105;

    // 0x14274503b: mov rcx, rsi
    rcx = v6116;

    // 0x142745042: mov r11, rsi
    r11 = v6116;

    // 0x142745061: mov rdx, r11
    rdx = v6165;

    // 0x142745067: sub rdx, rax
    rdx = v6185;

    // 0x142745074: xor rbx, rdi
    rbx = v6201;

    // 0x14274507b: mov rcx, rbx
    rcx = v6210;

    // 0x142745082: mov rsi, rbx
    rsi = v6210;

    // 0x1427450b0: add rdx, r9
    rdx = v5821;

    // 0x1427450b6: sub rsi, rax
    rsi = v6292;

    // 0x1427450b9: sub rsi, rcx
    rsi = v6300;

    // 0x1427450bc: mov rax, qword ptr [rbp - 0x18]
    rax = v2970;

    // 0x1427450d7: mov r9, rcx
    r9 = v6325;

    // 0x1427450de: sub rsi, rax
    rsi = v6308;

    // 0x1427450f5: add rdx, rax
    rdx = v6372;

    // 0x142745105: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3286;

    // 0x142745110: add rax, rcx
    rax = v6390;

    // 0x14274512d: mov rdx, r14
    rdx = v4753;

    // 0x142745133: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3698;

    // 0x142745137: sub rsi, rdx
    rsi = v6458;

    // 0x142745141: imul rsi, r13
    rsi = v6460;

    // 0x142745145: add rsi, rdx
    rsi = v6479;

    // 0x142745148: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x14274514c: sub rcx, rsi
    rcx = t4;

    // 0x14274514f: add rcx, rax
    rcx = t5;

    // 0x142745152: mov r8, qword ptr [rbp - 0x78]
    r8 = v4671;

    // 0x142745156: sub r8, rsi
    r8 = t6;

    // 0x142745159: mov rax, r8
    rax = v6511;

    // 0x14274515c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5648;

    // 0x142745160: imul rax, rbx
    rax = v6519;

    // 0x142745164: sub rcx, rax
    rcx = t7;

    // 0x142745171: add rdx, rcx
    rdx = t8;

    // 0x142745174: add rsi, rax
    rsi = t9;

    // 0x142745177: sub r8, rax
    r8 = t10;

    // 0x14274517a: mov r11, qword ptr [rbp - 0x20]
    r11 = v5978;

    // 0x142745182: add rsi, rdx
    rsi = v6545;

    // 0x142745185: sub r8, rdx
    r8 = v6553;

    // 0x142745188: or r15, r9
    r15 = v6341;

    // 0x14274518b: mov rax, r15
    rax = v6583;

    // 0x14274518e: or rax, rdi
    rax = v6398;

    // 0x142745195: add r8, rsi
    r8 = v6567;

    // 0x14274519c: mov rax, qword ptr [rbp - 0x80]
    rax = v4684;

    // 0x1427451a0: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4723;

    // 0x1427451a7: sub rax, rdx
    rax = t11;

    // 0x1427451aa: or r15, r11
    r15 = v6561;

    // 0x1427451b1: mov rsi, rdi
    rsi = v6398;

    // 0x1427451b4: or rsi, r13
    rsi = v5639;

    // 0x1427451b7: or rsi, rbx
    rsi = v6654;

    // 0x1427451ba: or rsi, r15
    rsi = v6661;

    // 0x1427451c1: imul rax, rsi
    rax = v6626;

    // 0x1427451c5: add rax, rdx
    rax = t12;

    // 0x1427451cf: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4697;

    // 0x1427451d6: or eax, r10d
    rax = t13;

    // 0x1427451d9: lea r9d, [r14 + r10]
    r9 = t14;

    // 0x1427451dd: mov ecx, r9d
    rcx = t14;

    // 0x1427451e9: mov esi, r10d
    rsi = t15;

    // 0x1427451ec: and esi, r15d
    rsi = t16;

    // 0x1427451ef: and ecx, r15d
    rcx = t17;

    // 0x1427451f5: mov rbx, r10
    rbx = v6711;

    // 0x1427451f8: shr rbx, 0x1b
    rbx = t18;

    // 0x1427451fc: mov r8d, ebx
    r8 = t19;

    // 0x1427451ff: and r8d, r15d
    r8 = t20;

    // 0x142745202: mov rdi, r14
    rdi = v4753;

    // 0x142745209: lea eax, [rdi + rbx]
    rax = t21;

    // 0x14274520c: or ebx, edi
    rbx = t22;

    // 0x14274521b: seta r12b
    r12 = t23;

    // 0x14274521f: add eax, edx
    rax = t21;

    // 0x142745221: mov ecx, eax
    rcx = t21;

    // 0x142745223: and ecx, r15d
    rcx = t24;

    // 0x142745228: sub eax, r12d
    rax = t25;

    // 0x14274522b: and r15d, eax
    r15 = t26;

    // 0x14274522e: shl rax, 0x1b
    rax = t27;

    // 0x142745232: or r9, rax
    r9 = v6879;

    // 0x142745239: shr r10, 0x36
    r10 = t28;

    // 0x142745240: or esi, r10d
    rsi = t29;

    // 0x142745252: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5150;

    // 0x14274527c: mov r13, qword ptr [rbp - 0x90]
    r13 = v2673;

    // 0x142745283: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6404;

    // 0x14274528b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6603;

    // 0x142745293: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6690;

    // 0x14274529b: seta al
    rax = t30;

    // 0x14274529e: add ebx, r12d
    rbx = t31;

    // 0x1427452a1: neg ebx
    rbx = t32;

    // 0x1427452ab: sete cl
    rcx = t33;

    // 0x1427452ae: and ecx, r12d
    rcx = t34;

    // 0x1427452b1: or ecx, eax
    rcx = t35;

    // 0x1427452b3: add ecx, esi
    rcx = t36;

    // 0x1427452b5: add r14d, r10d
    r14 = t37;

    // 0x1427452b8: add r14d, r8d
    r14 = t37;

    // 0x1427452bb: sub r14d, ecx
    r14 = t38;

    // 0x1427452c8: and rax, r9
    rax = t39;

    // 0x1427452cb: shl r14, 0x36
    r14 = t40;

    // 0x1427452cf: or rax, r14
    rax = t41;

    // 0x1427452d2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4710;

    // 0x1427452d9: sub rcx, rax
    rcx = t42;

    // 0x1427452dc: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7150;

    // 0x1427452e1: add rcx, rax
    rcx = t43;

    // 0x1427452f9: mov r8, qword ptr [rbp - 0x70]
    r8 = v2805;

    // 0x14274530b: mov r11, qword ptr [rbp - 0x48]
    r11 = v5383;

    // 0x14274531d: add rbx, r15
    rbx = v7199;

    // 0x142745320: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5639;

    // 0x142745327: imul rbx, rsi
    rbx = v7201;

    // 0x142745339: mov rdx, rsi
    rdx = v7215;

    // 0x142745340: add rdx, rdi
    rdx = v7187;

    // 0x142745355: add rax, rsi
    rax = v7235;

    // 0x142745358: mov r10, qword ptr [rbp - 0x28]
    r10 = v5648;

    // 0x142745360: add rdx, rax
    rdx = v7255;

    // 0x142745363: sub rsi, rax
    rsi = v7235;

    // 0x14274536e: add rax, qword ptr [rbp - 0xe0]
    rax = v4795;

    // 0x142745387: add rax, rsi
    rax = v7281;

    // 0x14274538a: add rcx, rsi
    rcx = v7267;

    // 0x14274538d: add rdi, rsi
    rdi = v7267;

    // 0x142745390: mov r12, qword ptr [rbp - 0x20]
    r12 = v5978;

    // 0x142745398: add rdx, rax
    rdx = v7325;

    // 0x14274539b: sub rcx, rax
    rcx = v7307;

    // 0x14274539e: sub rdi, rax
    rdi = v7315;

    // 0x1427453a1: mov rax, rcx
    rax = v7337;

    // 0x1427453a4: mov r8, qword ptr [rbp - 0x38]
    r8 = v6147;

    // 0x1427453ac: add rdx, rax
    rdx = v7357;

    // 0x1427453af: sub rdi, rax
    rdi = v7345;

    // 0x1427453b2: sub rcx, rax
    rcx = v7337;

    // 0x1427453b5: mov r14, qword ptr [rbp - 0x68]
    r14 = v6325;

    // 0x1427453bd: add rdx, rdi
    rdx = v7387;

    // 0x1427453c0: sub rcx, rdi
    rcx = v7377;

    // 0x1427453c3: mov r9, qword ptr [rbp - 0x98]
    r9 = v3286;

    // 0x1427453ce: add rcx, rdx
    rcx = v7391;

    // 0x1427453f4: add rcx, qword ptr [rbp - 0x110]
    rcx = t44;

    // 0x1427453fb: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3792;

    // 0x142745402: or rdx, qword ptr [rbp - 0x120]
    rdx = v2835;

    // 0x142745409: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3901;

    // 0x142745410: or rsi, rdx
    rsi = v7450;

    // 0x142745413: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4003;

    // 0x14274541a: or rdx, rsi
    rdx = v7459;

    // 0x14274541d: or rdx, r9
    rdx = v7407;

    // 0x142745420: or rdx, qword ptr [rbp - 0x60]
    rdx = v6634;

    // 0x142745435: add rcx, rdx
    rcx = v7489;

    // 0x14274543f: mov rax, qword ptr [rbp - 0x118]
    rax = v3741;

    // 0x14274544d: mov rax, qword ptr [rbp - 0xe8]
    rax = v4736;

    // 0x142745454: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5232;

    // 0x142745458: sub rax, rcx
    rax = v7535;

    // 0x14274545b: imul rax, qword ptr [rbp - 0x10]
    rax = v7539;

    // 0x142745460: add rax, rcx
    rax = v7547;

    // 0x14274546a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5186;

    // 0x142745471: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5717;

    // 0x142745485: imul rax, r10
    rax = v7584;

    // 0x14274548c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6165;

    // 0x1427454a4: add rcx, rax
    rcx = v7596;

    // 0x1427454cc: add rdx, rax
    rdx = v7656;

    // 0x1427454f4: imul rcx, r10
    rcx = v7703;

    // 0x14274550c: sub r15, rdx
    r15 = v7715;

    // 0x142745520: sub r15, rsi
    r15 = v7737;

    // 0x142745534: sub r15, rdi
    r15 = v7759;

    // 0x142745548: add rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x142745552: add rax, rdx
    rax = v7819;

    // 0x142745555: add rax, rsi
    rax = v7827;

    // 0x142745558: add rax, rdi
    rax = v7835;

    // 0x14274555b: add rax, r8
    rax = v7843;

    // 0x14274556f: mov r12, r13
    r12 = v6997;

    // 0x142745579: pop rbp
    rbp = v2057;

    // 0x140232148: mov rbp, rsp
    rbp = v7892;

    // 0x140232152: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140232161: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140232169: mov rdx, qword ptr [r12 + 0x198]
    rdx = v7668;

    // 0x1402321a3: mov rax, rdx
    rax = v7929;

    // 0x1402321ad: mov rdx, rsi
    rdx = v7927;

    // 0x1402321b0: mov rdi, rsi
    rdi = v7927;

    // 0x14023222e: imul rdx, r13
    rdx = v8092;

    // 0x140232256: mov r11, rax
    r11 = v7973;

    // 0x14023227d: imul rsi, r13
    rsi = v8172;

    // 0x140232288: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7413;

    // 0x14023229a: mov rdi, rdx
    rdi = v8221;

    // 0x14023229d: xor rdi, r9
    rdi = v8223;

    // 0x1402322a4: mov rcx, rdi
    rcx = v8234;

    // 0x1402322ab: mov rsi, rdi
    rsi = v8234;

    // 0x1402322bf: mov rax, rdx
    rax = v8221;

    // 0x1402322c2: xor rax, r8
    rax = v8263;

    // 0x1402322c9: mov rcx, rax
    rcx = v8274;

    // 0x1402322d0: mov r14, rax
    r14 = v8274;

    // 0x1402322e8: mov rax, r14
    rax = v8321;

    // 0x1402322f5: mov r14, rdx
    r14 = v8221;

    // 0x1402322f8: mov r8, rdx
    r8 = v8221;

    // 0x1402322fb: xor r8, rdi
    r8 = v8327;

    // 0x140232302: mov rcx, r8
    rcx = v8340;

    // 0x140232309: mov rdx, r8
    rdx = v8340;

    // 0x140232327: mov r8, r14
    r8 = v8329;

    // 0x14023232a: mov rdi, r14
    rdi = v8329;

    // 0x140232334: xor r8, r9
    r8 = v8387;

    // 0x14023233b: mov rcx, r8
    rcx = v8411;

    // 0x140232342: mov r14, r8
    r14 = v8411;

    // 0x140232370: xor rbx, qword ptr [r12 + 0x150]
    rbx = t45;

    // 0x140232383: imul r10, r13
    r10 = v8010;

    // 0x140232387: imul r15, r13
    r15 = v8056;

    // 0x140232395: mov r9, r12
    r9 = v7877;

    // 0x1402323b7: xor rdi, r8
    rdi = v8559;

    // 0x1402323be: mov rcx, rdi
    rcx = v8568;

    // 0x1402323c5: mov r13, rdi
    r13 = v8568;

    // 0x1402323ea: mov rax, qword ptr [r9]
    rax = v6999;

    // 0x1402323f1: mov r8, qword ptr [r9 + 8]
    r8 = v7012;

    // 0x1402323f5: mov rax, qword ptr [r9 + 0x30]
    rax = v7025;

    // 0x1402323fd: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x140232405: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x140232410: mov rax, qword ptr [r9 + 0xe8]
    rax = v7162;

    // 0x14023241e: mov rax, qword ptr [r9 + 0x100]
    rax = v7503;

    // 0x14023242c: mov rax, qword ptr [r9 + 0x120]
    rax = v7522;

    // 0x14023243a: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x140232445: mov rax, qword ptr [r9 + 0x170]
    rax = v7551;

    // 0x14023246c: mov r10, rcx
    r10 = v8765;

    // 0x14023247d: mov rsi, rdi
    rsi = v8759;

    // 0x140232480: xor rsi, rdx
    rsi = v8785;

    // 0x140232487: mov rcx, rsi
    rcx = v8796;

    // 0x14023248e: mov r13, rsi
    r13 = v8796;

    // 0x1402324a2: mov r14, rdi
    r14 = v8759;

    // 0x1402324a5: xor r14, rbx
    r14 = v8825;

    // 0x1402324ac: mov rcx, r14
    rcx = v8836;

    // 0x1402324b3: mov r15, r14
    r15 = v8836;

    // 0x1402324cf: mov r10, qword ptr [rbp - 0x30]
    r10 = v7962;

    // 0x1402324e3: sub rdx, r12
    rdx = v8902;

    // 0x1402324ed: imul rdx, rax
    rdx = v8904;

    // 0x140232514: mov r15, rdi
    r15 = v8759;

    // 0x140232517: mov rbx, rdi
    rbx = v8759;

    // 0x14023251a: xor rbx, r11
    rbx = v8962;

    // 0x140232521: mov rcx, rbx
    rcx = v8975;

    // 0x140232528: mov r14, rbx
    r14 = v8975;

    // 0x14023253c: mov rax, qword ptr [rbp - 0x18]
    rax = v8112;

    // 0x140232540: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8202;

    // 0x140232577: mov r10, r15
    r10 = v8964;

    // 0x14023257e: xor r10, rbx
    r10 = v9074;

    // 0x140232585: mov rcx, r10
    rcx = v9096;

    // 0x14023258c: mov r14, r10
    r14 = v9096;

    // 0x1402325c6: xor r15, r14
    r15 = v9173;

    // 0x1402325cd: mov rcx, r15
    rcx = v9182;

    // 0x1402325d4: mov r10, r15
    r10 = v9182;

    // 0x1402325ea: mov rcx, r10
    rcx = v9229;

    // 0x1402325ed: sub rcx, r12
    rcx = v9236;

    // 0x140232600: add r12, qword ptr [rbp - 0x40]
    r12 = v8636;

    // 0x140232618: add rax, rsi
    rax = v9282;

    // 0x14023261f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8664;

    // 0x140232623: sub r8, rsi
    r8 = t46;

    // 0x140232626: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7973;

    // 0x140232630: mov rdx, r9
    rdx = v8757;

    // 0x14023263b: add r8, rsi
    r8 = v9313;

    // 0x14023264c: sub rdx, r8
    rdx = t47;

    // 0x14023264f: mov r11, qword ptr [rbp - 0x48]
    r11 = v8912;

    // 0x140232653: imul rdx, r11
    rdx = v9367;

    // 0x140232657: sub rcx, r8
    rcx = t47;

    // 0x14023265a: add r8, rdx
    r8 = t48;

    // 0x14023265d: sub rcx, rdx
    rcx = t49;

    // 0x140232664: add rcx, r8
    rcx = v9389;

    // 0x140232667: mov r12, qword ptr [rbp - 0x58]
    r12 = v8531;

    // 0x140232674: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8729;

    // 0x140232678: mov rax, qword ptr [rbp - 0x68]
    rax = v8651;

    // 0x14023267c: sub rcx, rax
    rcx = t50;

    // 0x14023267f: mov r13, rbx
    r13 = v9211;

    // 0x140232682: or r13, r11
    r13 = v9375;

    // 0x140232685: imul rcx, r13
    rcx = v9445;

    // 0x140232689: add rcx, rax
    rcx = t51;

    // 0x14023268c: mov rsi, r9
    rsi = v8757;

    // 0x14023268f: mov rax, qword ptr [rbp - 0x70]
    rax = v8677;

    // 0x140232693: or rsi, rax
    rsi = v9476;

    // 0x140232696: lea rdx, [r9 + rax]
    rdx = v9476;

    // 0x14023269a: mov rdi, rdx
    rdi = v9485;

    // 0x1402326aa: mov r8, rax
    r8 = v9476;

    // 0x1402326ad: and r8, rsi
    r8 = t52;

    // 0x1402326b0: and rdi, rsi
    rdi = t53;

    // 0x1402326b3: mov r14, rax
    r14 = v9476;

    // 0x1402326b6: shr r14, 0x24
    r14 = t54;

    // 0x1402326c1: or r15d, r14d
    r15 = t55;

    // 0x1402326c7: adc r9d, r14d
    r9 = t56;

    // 0x1402326d0: sbb r9d, r15d
    r9 = t57;

    // 0x1402326d8: shl r9, 0x24
    r9 = t58;

    // 0x1402326dc: or r9, rdx
    r9 = v9593;

    // 0x1402326df: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7973;

    // 0x1402326e8: sub rax, r9
    rax = t59;

    // 0x1402326f1: or rdx, rbx
    rdx = v9211;

    // 0x1402326f8: add rdx, r9
    rdx = v9600;

    // 0x14023270d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7914;

    // 0x14023271c: add rdx, rsi
    rdx = v9667;

    // 0x140232731: imul rdx, r9
    rdx = t60;

    // 0x140232735: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8690;

    // 0x14023273c: sub r9, rsi
    r9 = t61;

    // 0x14023273f: imul r9, r11
    r9 = v9704;

    // 0x140232743: sub rdx, rsi
    rdx = t62;

    // 0x140232746: add rsi, r9
    rsi = t63;

    // 0x140232749: sub rdx, r9
    rdx = t64;

    // 0x140232750: add rdx, rsi
    rdx = v9724;

    // 0x140232765: mov r14, qword ptr [rbp - 0x90]
    r14 = v8329;

    // 0x140232774: add rax, r14
    rax = v9765;

    // 0x140232789: mov r15, qword ptr [rbp - 0x38]
    r15 = v8765;

    // 0x14023279b: add rax, rdx
    rax = v9802;

    // 0x14023279e: imul rax, r11
    rax = v9804;

    // 0x1402327a2: mov rsi, r11
    rsi = v9375;

    // 0x1402327a5: mov r11, qword ptr [rbp - 0x98]
    r11 = v8703;

    // 0x1402327be: add rdi, r11
    rdi = v9818;

    // 0x1402327dd: add r11, r8
    r11 = v9840;

    // 0x1402327e4: add r11, rdi
    r11 = v9830;

    // 0x1402327f2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8716;

    // 0x1402327f9: sub rdi, rsi
    rdi = v9883;

    // 0x1402327fc: imul rdi, r13
    rdi = v9885;

    // 0x140232800: add rdi, rsi
    rdi = v9893;

    // 0x14023280b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8476;

    // 0x140232812: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8742;

    // 0x140232819: sub r11, rsi
    r11 = t65;

    // 0x140232820: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8964;

    // 0x140232824: sub rdi, rsi
    rdi = t66;

    // 0x140232827: add rsi, r11
    rsi = v9916;

    // 0x14023282a: sub rdi, r11
    rdi = v9934;

    // 0x14023282d: imul rdi, r13
    rdi = v9950;

    // 0x140232831: add rdi, rsi
    rdi = t67;

    // 0x140232846: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8636;

    // 0x1402328df: add rcx, qword ptr [rbp - 0xc8]
    rcx = v7927;

    // 0x1402328e9: add rcx, rsi
    rcx = v10169;

    // 0x140232904: pop rbp
    rbp = v7887;

    // 0x140464527: mov rsp, r12
    rsp = v9417;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9409;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9466;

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
    rsi = v9646;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9744;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9775;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9862;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9897;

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
    rdx = v9962;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10235;

    // 0x14014ff7b: mov rax, rcx
    rax = v10229;

    // 0x14014ff88: mov r10, rsi
    r10 = v10363;

    // 0x14014ff8b: imul r10, r8
    r10 = t68;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10371;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t69;

    // 0x14014ff96: mov rcx, r10
    rcx = v10371;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t70;

    // 0x14014ff9d: shr rbx, cl
    rbx = t71;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10285;

    // 0x14014ffa3: xor rbx, r10
    rbx = t72;

    // 0x14014ffa6: imul rbx, r8
    rbx = t73;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t74;

    // 0x14014ffad: shl rax, 0x30
    rax = t75;

    // 0x14014ffb1: or rax, r9
    rax = t76;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t77;

    // 0x14014ffc9: neg rcx
    rcx = t78;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t79;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t80;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t81;

    // 0x14014fff8: imul rdx, rbx
    rdx = t82;

    // 0x140150003: sub r9, rdx
    r9 = t83;

    // 0x140150006: mov rdx, rax
    rdx = v10427;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t84;
    *(uint8_t*)0x7fff001fee4e = t85;
    *(uint8_t*)0x7fff001fee4d = t86;
    *(uint8_t*)0x7fff001fee4c = t87;
    *(uint8_t*)0x7fff001fee4b = t88;
    *(uint8_t*)0x7fff001fee4a = t89;
    *(uint8_t*)0x7fff001fee49 = t90;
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
    *(uint8_t*)0x7fff001fee77 = t91;
    *(uint8_t*)0x7fff001fee76 = t92;
    *(uint8_t*)0x7fff001fee75 = t93;
    *(uint8_t*)0x7fff001fee74 = t94;
    *(uint8_t*)0x7fff001fee73 = t95;
    *(uint8_t*)0x7fff001fee72 = t96;
    *(uint8_t*)0x7fff001fee71 = t97;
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
    *(uint8_t*)0x7fff001fee97 = t98;
    *(uint8_t*)0x7fff001fee96 = t99;
    *(uint8_t*)0x7fff001fee95 = t100;
    *(uint8_t*)0x7fff001fee94 = t101;
    *(uint8_t*)0x7fff001fee93 = t102;
    *(uint8_t*)0x7fff001fee92 = t103;
    *(uint8_t*)0x7fff001fee91 = t104;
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
    *(uint8_t*)0x7fff001feecf = t105;
    *(uint8_t*)0x7fff001feece = t106;
    *(uint8_t*)0x7fff001feecd = t107;
    *(uint8_t*)0x7fff001feecc = t108;
    *(uint8_t*)0x7fff001feecb = t109;
    *(uint8_t*)0x7fff001feeca = t110;
    *(uint8_t*)0x7fff001feec9 = t111;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t112;
    *(uint8_t*)0x7fff001fee26 = t113;
    *(uint8_t*)0x7fff001fee25 = t114;
    *(uint8_t*)0x7fff001fee24 = t115;
    *(uint8_t*)0x7fff001fee23 = t116;
    *(uint8_t*)0x7fff001fee22 = t117;
    *(uint8_t*)0x7fff001fee21 = t118;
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
    *(uint8_t*)0x7fff001fef2f = t119;
    *(uint8_t*)0x7fff001fef2e = t120;
    *(uint8_t*)0x7fff001fef2d = t121;
    *(uint8_t*)0x7fff001fef2c = t122;
    *(uint8_t*)0x7fff001fef2b = t123;
    *(uint8_t*)0x7fff001fef2a = t124;
    *(uint8_t*)0x7fff001fef29 = t125;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t126;
    *(uint8_t*)0x7fff001fef3e = t127;
    *(uint8_t*)0x7fff001fef3d = t128;
    *(uint8_t*)0x7fff001fef3c = t129;
    *(uint8_t*)0x7fff001fef3b = t130;
    *(uint8_t*)0x7fff001fef3a = t131;
    *(uint8_t*)0x7fff001fef39 = t132;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t133;
    *(uint8_t*)0x7fff001fef46 = t134;
    *(uint8_t*)0x7fff001fef45 = t135;
    *(uint8_t*)0x7fff001fef44 = t136;
    *(uint8_t*)0x7fff001fef43 = t137;
    *(uint8_t*)0x7fff001fef42 = t138;
    *(uint8_t*)0x7fff001fef41 = t139;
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
    *(uint8_t*)0x7fff001fef67 = t140;
    *(uint8_t*)0x7fff001fef66 = t141;
    *(uint8_t*)0x7fff001fef65 = t142;
    *(uint8_t*)0x7fff001fef64 = t143;
    *(uint8_t*)0x7fff001fef63 = t144;
    *(uint8_t*)0x7fff001fef62 = t145;
    *(uint8_t*)0x7fff001fef61 = t146;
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
    *(uint8_t*)0x7fff001fef97 = t147;
    *(uint8_t*)0x7fff001fef96 = t148;
    *(uint8_t*)0x7fff001fef95 = t149;
    *(uint8_t*)0x7fff001fef94 = t150;
    *(uint8_t*)0x7fff001fef93 = t151;
    *(uint8_t*)0x7fff001fef92 = t152;
    *(uint8_t*)0x7fff001fef91 = t153;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t154;
    *(uint8_t*)0x7fff001fef9e = t155;
    *(uint8_t*)0x7fff001fef9d = t156;
    *(uint8_t*)0x7fff001fef9c = t157;
    *(uint8_t*)0x7fff001fef9b = t158;
    *(uint8_t*)0x7fff001fef9a = t159;
    *(uint8_t*)0x7fff001fef99 = t160;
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
    *(uint8_t*)0x7fff001fefb7 = t161;
    *(uint8_t*)0x7fff001fefb6 = t162;
    *(uint8_t*)0x7fff001fefb5 = t163;
    *(uint8_t*)0x7fff001fefb4 = t164;
    *(uint8_t*)0x7fff001fefb3 = t165;
    *(uint8_t*)0x7fff001fefb2 = t166;
    *(uint8_t*)0x7fff001fefb1 = t167;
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

    // 0x1403a1227: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420f824d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420f825e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142744530: push rbp
    *(uint8_t*)0x7fff001fee37 = t140;
    *(uint8_t*)0x7fff001fee36 = t141;
    *(uint8_t*)0x7fff001fee35 = t142;
    *(uint8_t*)0x7fff001fee34 = t143;
    *(uint8_t*)0x7fff001fee33 = t144;
    *(uint8_t*)0x7fff001fee32 = t145;
    *(uint8_t*)0x7fff001fee31 = t146;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142744543: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x142744570: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1c7a2a330e45a03d;

    // 0x142744576: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2835;

    // 0x142744589: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1c7a2a330e45a03e;

    // 0x142744592: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x1427445bd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2922;

    // 0x1427445cb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x73ac76c0c1e86e33;

    // 0x1427445dd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x73ac76c0c1e86e34;

    // 0x1427445e7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2970;

    // 0x142744688: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3096;

    // 0x1427446a9: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1427446de: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x971b8532ebf635ac;

    // 0x1427446ee: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3286;

    // 0x142744781: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xd7;
    *(uint8_t*)0x7fff001fed2e = 0x56;
    *(uint8_t*)0x7fff001fed2d = 0xd5;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc5;
    *(uint8_t*)0x7fff001fed2a = 0x5;
    *(uint8_t*)0x7fff001fed29 = 0x42;
    *(uint64_t*)0x7fff001fed28 = v3438;

    // 0x1427447df: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3542;

    // 0x14274486e: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t168;
    *(uint8_t*)0x7fff001fedd6 = t169;
    *(uint8_t*)0x7fff001fedd5 = t170;
    *(uint8_t*)0x7fff001fedd4 = t171;
    *(uint8_t*)0x7fff001fedd3 = t172;
    *(uint8_t*)0x7fff001fedd2 = t173;
    *(uint8_t*)0x7fff001fedd1 = t174;
    *(uint64_t*)0x7fff001fedd0 = v3698;

    // 0x142744888: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t175;
    *(uint8_t*)0x7fff001fed26 = t176;
    *(uint8_t*)0x7fff001fed25 = t177;
    *(uint8_t*)0x7fff001fed24 = t178;
    *(uint8_t*)0x7fff001fed23 = t179;
    *(uint8_t*)0x7fff001fed22 = t180;
    *(uint8_t*)0x7fff001fed21 = t181;
    *(uint64_t*)0x7fff001fed20 = v3722;

    // 0x142744898: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t182;
    *(uint8_t*)0x7fff001fed1e = t183;
    *(uint8_t*)0x7fff001fed1d = t184;
    *(uint8_t*)0x7fff001fed1c = t185;
    *(uint8_t*)0x7fff001fed1b = t186;
    *(uint8_t*)0x7fff001fed1a = t187;
    *(uint8_t*)0x7fff001fed19 = t188;
    *(uint64_t*)0x7fff001fed18 = v3741;

    // 0x1427448c5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3792;

    // 0x1427448d9: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3325;

    // 0x1427448ff: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3647;

    // 0x142744916: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3901;

    // 0x14274495f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744966: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4003;

    // 0x14274497a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4020;

    // 0x1427449aa: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfb069716af22d15a;

    // 0x1427449e0: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4093;

    // 0x142744a08: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4203;

    // 0x142744a16: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x142744a30: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x142744ad9: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744ae0: cmp eax, edx
    *(bytes<0>*)<sym> = 0x155308;

    // 0x142744b1a: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744b26: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744b36: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x68c944;

    // 0x142744b43: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4658;

    // 0x142744b4e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t189;
    *(uint8_t*)0x7fff001fedbe = t190;
    *(uint8_t*)0x7fff001fedbd = t191;
    *(uint8_t*)0x7fff001fedbc = t192;
    *(uint8_t*)0x7fff001fedbb = t193;
    *(uint8_t*)0x7fff001fedba = t194;
    *(uint8_t*)0x7fff001fedb9 = t195;
    *(uint64_t*)0x7fff001fedb8 = v4671;

    // 0x142744b56: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t196;
    *(uint8_t*)0x7fff001fedb6 = t197;
    *(uint8_t*)0x7fff001fedb5 = t198;
    *(uint8_t*)0x7fff001fedb4 = t199;
    *(uint8_t*)0x7fff001fedb3 = t200;
    *(uint8_t*)0x7fff001fedb2 = t201;
    *(uint8_t*)0x7fff001fedb1 = t202;
    *(uint64_t*)0x7fff001fedb0 = v4684;

    // 0x142744b61: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t203;
    *(uint8_t*)0x7fff001fed6e = t204;
    *(uint8_t*)0x7fff001fed6d = t205;
    *(uint8_t*)0x7fff001fed6c = t206;
    *(uint8_t*)0x7fff001fed6b = t207;
    *(uint8_t*)0x7fff001fed6a = t208;
    *(uint8_t*)0x7fff001fed69 = t209;
    *(uint64_t*)0x7fff001fed68 = v4697;

    // 0x142744b6f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t210;
    *(uint8_t*)0x7fff001fed66 = t211;
    *(uint8_t*)0x7fff001fed65 = t212;
    *(uint8_t*)0x7fff001fed64 = t213;
    *(uint8_t*)0x7fff001fed63 = t214;
    *(uint8_t*)0x7fff001fed62 = t215;
    *(uint8_t*)0x7fff001fed61 = t216;
    *(uint64_t*)0x7fff001fed60 = v4710;

    // 0x142744b7d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t217;
    *(uint8_t*)0x7fff001fed76 = t218;
    *(uint8_t*)0x7fff001fed75 = t219;
    *(uint8_t*)0x7fff001fed74 = t220;
    *(uint8_t*)0x7fff001fed73 = t221;
    *(uint8_t*)0x7fff001fed72 = t222;
    *(uint8_t*)0x7fff001fed71 = t223;
    *(uint64_t*)0x7fff001fed70 = v4723;

    // 0x142744b8b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t224;
    *(uint8_t*)0x7fff001fed4e = t225;
    *(uint8_t*)0x7fff001fed4d = t226;
    *(uint8_t*)0x7fff001fed4c = t227;
    *(uint8_t*)0x7fff001fed4b = t228;
    *(uint8_t*)0x7fff001fed4a = t229;
    *(uint8_t*)0x7fff001fed49 = t230;
    *(uint64_t*)0x7fff001fed48 = v4736;

    // 0x142744bc3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xea;
    *(uint8_t*)0x7fff001fed56 = 0x23;
    *(uint8_t*)0x7fff001fed55 = 0x34;
    *(uint8_t*)0x7fff001fed54 = 0x64;
    *(uint8_t*)0x7fff001fed53 = 0xa2;
    *(uint8_t*)0x7fff001fed52 = 0x15;
    *(uint8_t*)0x7fff001fed51 = 0x53;
    *(uint64_t*)0x7fff001fed50 = v4795;

    // 0x142744d01: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v5150;

    // 0x142744d17: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xa5;
    *(uint8_t*)0x7fff001fed5e = 0x7f;
    *(uint8_t*)0x7fff001fed5d = 0x8d;
    *(uint8_t*)0x7fff001fed5c = 0x7c;
    *(uint8_t*)0x7fff001fed5b = 0x59;
    *(uint8_t*)0x7fff001fed5a = 0xaa;
    *(uint8_t*)0x7fff001fed59 = 0x8;
    *(uint64_t*)0x7fff001fed58 = v5186;

    // 0x142744d42: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5232;

    // 0x142744d7c: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x5;
    *(uint8_t*)0x7fff001fed09 = 0xd7;
    *(uint64_t*)0x7fff001fed08 = v4863;

    // 0x142744d96: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb142148e4f47d59c;

    // 0x142744dce: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5383;

    // 0x142744eae: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5648;

    // 0x142744ee3: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v5717;

    // 0x142744fc3: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5978;

    // 0x142745020: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xefd0e53250cce2e0;

    // 0x14274505d: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v6165;

    // 0x1427450a4: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6147;

    // 0x1427450da: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6325;

    // 0x142745113: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6404;

    // 0x14274513a: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v5639;

    // 0x142745198: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t231;
    *(uint8_t*)0x7fff001fedbe = t232;
    *(uint8_t*)0x7fff001fedbd = t233;
    *(uint8_t*)0x7fff001fedbc = t234;
    *(uint8_t*)0x7fff001fedbb = t235;
    *(uint8_t*)0x7fff001fedba = t236;
    *(uint8_t*)0x7fff001fedb9 = t237;
    *(uint64_t*)0x7fff001fedb8 = v6603;

    // 0x1427451ad: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v6634;

    // 0x1427451bd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6668;

    // 0x1427451c8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t238;
    *(uint8_t*)0x7fff001fedb6 = t239;
    *(uint8_t*)0x7fff001fedb5 = t240;
    *(uint8_t*)0x7fff001fedb4 = t241;
    *(uint8_t*)0x7fff001fedb3 = t242;
    *(uint8_t*)0x7fff001fedb2 = t243;
    *(uint8_t*)0x7fff001fedb1 = t244;
    *(uint64_t*)0x7fff001fedb0 = v6690;

    // 0x1427451d6: or eax, r10d
    *(bytes<0>*)<sym> = t245;

    // 0x1427451d9: lea r9d, [r14 + r10]
    *(bytes<0>*)<sym> = t245;

    // 0x1427451e9: mov esi, r10d
    *(bytes<0>*)<sym> = t245;

    // 0x1427451ec: and esi, r15d
    *(bytes<0>*)<sym> = t246;

    // 0x1427451ef: and ecx, r15d
    *(bytes<0>*)<sym> = t247;

    // 0x1427451fc: mov r8d, ebx
    *(bytes<0>*)<sym> = t248;

    // 0x1427451ff: and r8d, r15d
    *(bytes<0>*)<sym> = t249;

    // 0x142745209: lea eax, [rdi + rbx]
    *(bytes<0>*)<sym> = t248;

    // 0x14274520c: or ebx, edi
    *(bytes<0>*)<sym> = t248;

    // 0x142745210: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142745218: cmp r9d, ecx
    *(bytes<0>*)<sym> = t250;

    // 0x142745223: and ecx, r15d
    *(bytes<0>*)<sym> = t251;

    // 0x142745228: sub eax, r12d
    *(bytes<0>*)<sym> = t252;

    // 0x14274522b: and r15d, eax
    *(bytes<0>*)<sym> = t253;

    // 0x142745240: or esi, r10d
    *(bytes<0>*)<sym> = t254;

    // 0x142745245: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142745267: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142745279: cmp r15d, ecx
    *(bytes<0>*)<sym> = t255;

    // 0x142745287: mov qword ptr [r13], rcx
    *(uint64_t*)0x7fff001fee40 = v6999;

    // 0x14274528f: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
    *(uint64_t*)0x7fff001fee48 = v7012;

    // 0x142745297: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t263;
    *(uint8_t*)0x7fff001fee76 = t264;
    *(uint8_t*)0x7fff001fee75 = t265;
    *(uint8_t*)0x7fff001fee74 = t266;
    *(uint8_t*)0x7fff001fee73 = t267;
    *(uint8_t*)0x7fff001fee72 = t268;
    *(uint8_t*)0x7fff001fee71 = t269;
    *(uint64_t*)0x7fff001fee70 = v7025;

    // 0x14274529e: add ebx, r12d
    *(bytes<0>*)<sym> = t270;

    // 0x1427452a1: neg ebx
    *(bytes<0>*)<sym> = t271;

    // 0x1427452a5: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t272;

    // 0x1427452ae: and ecx, r12d
    *(bytes<0>*)<sym> = t273;

    // 0x1427452b1: or ecx, eax
    *(bytes<0>*)<sym> = t274;

    // 0x1427452b3: add ecx, esi
    *(bytes<0>*)<sym> = t275;

    // 0x1427452b5: add r14d, r10d
    *(bytes<0>*)<sym> = t254;

    // 0x1427452bb: sub r14d, ecx
    *(bytes<0>*)<sym> = t276;

    // 0x1427452e4: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t277;
    *(uint8_t*)0x7fff001fef2e = t278;
    *(uint8_t*)0x7fff001fef2d = t279;
    *(uint8_t*)0x7fff001fef2c = t280;
    *(uint8_t*)0x7fff001fef2b = t281;
    *(uint8_t*)0x7fff001fef2a = t282;
    *(uint8_t*)0x7fff001fef29 = t283;
    *(uint64_t*)0x7fff001fef28 = v7162;

    // 0x1427453d1: mov qword ptr [r13 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7413;

    // 0x142745438: mov qword ptr [r13 + 0x100], rcx
    *(uint64_t*)0x7fff001fef40 = v7503;

    // 0x142745446: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
    *(uint64_t*)0x7fff001fef60 = v7522;

    // 0x142745463: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t291;
    *(uint8_t*)0x7fff001fefb6 = t292;
    *(uint8_t*)0x7fff001fefb5 = t293;
    *(uint8_t*)0x7fff001fefb4 = t294;
    *(uint8_t*)0x7fff001fefb3 = t295;
    *(uint8_t*)0x7fff001fefb2 = t296;
    *(uint8_t*)0x7fff001fefb1 = t297;
    *(uint64_t*)0x7fff001fefb0 = v7551;

    // 0x1427454cf: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7668;

    // 0x140232147: push rbp
    *(uint8_t*)0x7fff001fee37 = t298;
    *(uint8_t*)0x7fff001fee36 = t299;
    *(uint8_t*)0x7fff001fee35 = t300;
    *(uint8_t*)0x7fff001fee34 = t301;
    *(uint8_t*)0x7fff001fee33 = t302;
    *(uint8_t*)0x7fff001fee32 = t303;
    *(uint8_t*)0x7fff001fee31 = t304;
    *(uint64_t*)0x7fff001fee30 = v7887;

    // 0x14023215a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v7914;

    // 0x14023217b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17550629bccce561;

    // 0x14023217e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14023218f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17550629bccce562;

    // 0x1402321b3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v7927;

    // 0x140232238: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xa9;
    *(uint8_t*)0x7fff001fee1e = 0xc;
    *(uint8_t*)0x7fff001fee1d = 0x6d;
    *(uint8_t*)0x7fff001fee1c = 0xf1;
    *(uint64_t*)0x7fff001fee18 = v8112;

    // 0x140232259: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0x89;
    *(uint8_t*)0x7fff001fee0d = 0xa3;
    *(uint8_t*)0x7fff001fee0c = 0x6c;
    *(uint8_t*)0x7fff001fee0b = 0x79;
    *(uint8_t*)0x7fff001fee0a = 0x12;
    *(uint8_t*)0x7fff001fee09 = 0x44;
    *(uint64_t*)0x7fff001fee08 = v7973;

    // 0x140232284: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint64_t*)0x7fff001fee20 = v8202;

    // 0x14023232d: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8329;

    // 0x140232378: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t305;
    *(uint8_t*)0x7fff001fed7e = t306;
    *(uint8_t*)0x7fff001fed7d = t307;
    *(uint8_t*)0x7fff001fed7c = t308;
    *(uint8_t*)0x7fff001fed7b = t309;
    *(uint8_t*)0x7fff001fed7a = t310;
    *(uint8_t*)0x7fff001fed79 = t311;
    *(uint64_t*)0x7fff001fed78 = v8476;

    // 0x14023237f: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7962;

    // 0x14023238e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x30;
    *(uint8_t*)0x7fff001fed76 = 0x6c;
    *(uint8_t*)0x7fff001fed75 = 0x2a;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x98;
    *(uint8_t*)0x7fff001fed72 = 0xcd;
    *(uint8_t*)0x7fff001fed71 = 0xad;
    *(uint64_t*)0x7fff001fed70 = v8513;

    // 0x1402323e3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcd7a25865c533982;

    // 0x1402323e6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v8531;

    // 0x1402323ed: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x61;
    *(uint8_t*)0x7fff001fedf6 = 0x17;
    *(uint8_t*)0x7fff001fedf5 = 0x59;
    *(uint8_t*)0x7fff001fedf4 = 0xbd;
    *(uint8_t*)0x7fff001fedf3 = 0x80;
    *(uint8_t*)0x7fff001fedf2 = 0xe5;
    *(uint8_t*)0x7fff001fedf1 = 0x3a;
    *(uint64_t*)0x7fff001fedf0 = v8636;

    // 0x1402323f9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t312;
    *(uint8_t*)0x7fff001fedce = t313;
    *(uint8_t*)0x7fff001fedcd = t314;
    *(uint8_t*)0x7fff001fedcc = t315;
    *(uint8_t*)0x7fff001fedcb = t316;
    *(uint8_t*)0x7fff001fedca = t317;
    *(uint8_t*)0x7fff001fedc9 = t318;
    *(uint64_t*)0x7fff001fedc8 = v8651;

    // 0x140232401: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t319;
    *(uint8_t*)0x7fff001fede6 = t320;
    *(uint8_t*)0x7fff001fede5 = t321;
    *(uint8_t*)0x7fff001fede4 = t322;
    *(uint8_t*)0x7fff001fede3 = t323;
    *(uint8_t*)0x7fff001fede2 = t324;
    *(uint8_t*)0x7fff001fede1 = t325;
    *(uint64_t*)0x7fff001fede0 = v8664;

    // 0x14023240c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t326;
    *(uint8_t*)0x7fff001fedc6 = t327;
    *(uint8_t*)0x7fff001fedc5 = t328;
    *(uint8_t*)0x7fff001fedc4 = t329;
    *(uint8_t*)0x7fff001fedc3 = t330;
    *(uint8_t*)0x7fff001fedc2 = t331;
    *(uint8_t*)0x7fff001fedc1 = t332;
    *(uint64_t*)0x7fff001fedc0 = v8677;

    // 0x140232417: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t333;
    *(uint8_t*)0x7fff001fedae = t334;
    *(uint8_t*)0x7fff001fedad = t335;
    *(uint8_t*)0x7fff001fedac = t336;
    *(uint8_t*)0x7fff001fedab = t337;
    *(uint8_t*)0x7fff001fedaa = t338;
    *(uint8_t*)0x7fff001feda9 = t339;
    *(uint64_t*)0x7fff001feda8 = v8690;

    // 0x140232425: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8703;

    // 0x140232433: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t340;
    *(uint8_t*)0x7fff001fed96 = t341;
    *(uint8_t*)0x7fff001fed95 = t342;
    *(uint8_t*)0x7fff001fed94 = t343;
    *(uint8_t*)0x7fff001fed93 = t344;
    *(uint8_t*)0x7fff001fed92 = t345;
    *(uint8_t*)0x7fff001fed91 = t346;
    *(uint64_t*)0x7fff001fed90 = v8716;

    // 0x140232441: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t347;
    *(uint8_t*)0x7fff001fedd6 = t348;
    *(uint8_t*)0x7fff001fedd5 = t349;
    *(uint8_t*)0x7fff001fedd4 = t350;
    *(uint8_t*)0x7fff001fedd3 = t351;
    *(uint8_t*)0x7fff001fedd2 = t352;
    *(uint8_t*)0x7fff001fedd1 = t353;
    *(uint64_t*)0x7fff001fedd0 = v8729;

    // 0x14023244c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t354;
    *(uint8_t*)0x7fff001fed8e = t355;
    *(uint8_t*)0x7fff001fed8d = t356;
    *(uint8_t*)0x7fff001fed8c = t357;
    *(uint8_t*)0x7fff001fed8b = t358;
    *(uint8_t*)0x7fff001fed8a = t359;
    *(uint8_t*)0x7fff001fed89 = t360;
    *(uint64_t*)0x7fff001fed88 = v8742;

    // 0x14023246f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8765;

    // 0x1402324e9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8912;

    // 0x140232500: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1a27353f7ffea84;

    // 0x140232507: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140232544: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9008;

    // 0x140232563: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf7d47991f1e1c4d;

    // 0x14023256a: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14023257a: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8964;

    // 0x1402325aa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x339b61d3fd8a344e;

    // 0x1402325b5: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14023261b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x13;
    *(uint8_t*)0x7fff001fedbe = 0x38;
    *(uint8_t*)0x7fff001fedbd = 0x3;
    *(uint8_t*)0x7fff001fedbc = 0x54;
    *(uint8_t*)0x7fff001fedbb = 0x6c;
    *(uint8_t*)0x7fff001fedba = 0x2e;
    *(uint8_t*)0x7fff001fedb9 = 0x4a;
    *(uint64_t*)0x7fff001fedb8 = v9294;

    // 0x14023266b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x13;
    *(uint8_t*)0x7fff001fee46 = 0x38;
    *(uint8_t*)0x7fff001fee45 = 0x3;
    *(uint8_t*)0x7fff001fee44 = 0x54;
    *(uint8_t*)0x7fff001fee43 = 0x6c;
    *(uint8_t*)0x7fff001fee42 = 0x2e;
    *(uint8_t*)0x7fff001fee41 = 0x4a;
    *(uint64_t*)0x7fff001fee40 = v9294;

    // 0x14023266f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
    *(uint64_t*)0x7fff001fee48 = v9409;

    // 0x1402326c1: or r15d, r14d
    *(bytes<0>*)<sym> = t368;

    // 0x1402326c4: cmp rdi, r8
    *(bytes<0>*)<sym> = t369;

    // 0x1402326c7: adc r9d, r14d
    *(bytes<0>*)<sym> = t370;

    // 0x1402326cd: cmp rdi, rdx
    *(bytes<0>*)<sym> = v9508;

    // 0x1402326d0: sbb r9d, r15d
    *(bytes<0>*)<sym> = t371;

    // 0x1402326d3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
    *(uint64_t*)0x7fff001fee70 = v9466;

    // 0x1402326fb: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t379;
    *(uint8_t*)0x7fff001feece = t380;
    *(uint8_t*)0x7fff001feecd = t381;
    *(uint8_t*)0x7fff001feecc = t382;
    *(uint8_t*)0x7fff001feecb = t383;
    *(uint8_t*)0x7fff001feeca = t384;
    *(uint8_t*)0x7fff001feec9 = t385;
    *(uint64_t*)0x7fff001feec8 = v9646;

    // 0x14023271f: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9677;

    // 0x140232753: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t386;
    *(uint8_t*)0x7fff001fef2e = t387;
    *(uint8_t*)0x7fff001fef2d = t388;
    *(uint8_t*)0x7fff001fef2c = t389;
    *(uint8_t*)0x7fff001fef2b = t390;
    *(uint8_t*)0x7fff001fef2a = t391;
    *(uint8_t*)0x7fff001fef29 = t392;
    *(uint64_t*)0x7fff001fef28 = v9744;

    // 0x140232777: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9775;

    // 0x1402327e7: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v9862;

    // 0x140232803: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t393;
    *(uint8_t*)0x7fff001fef66 = t394;
    *(uint8_t*)0x7fff001fef65 = t395;
    *(uint8_t*)0x7fff001fef64 = t396;
    *(uint8_t*)0x7fff001fef63 = t397;
    *(uint8_t*)0x7fff001fef62 = t398;
    *(uint8_t*)0x7fff001fef61 = t399;
    *(uint64_t*)0x7fff001fef60 = v9897;

    // 0x140232834: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
    *(uint64_t*)0x7fff001fefb0 = v9962;

    // 0x140232872: mov dword ptr [r12 + 0x198], esi
    *(uint32_t*)0x7fff001fefd8 = 0xa6714ecc;

    // 0x14023288b: mov dword ptr [r12 + 0x19c], esi
    *(uint32_t*)0x7fff001fefdc = 0x2f1bd2e3;

    // 0x14023289d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10091;

    // 0x1402328b5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10114;

    // 0x14046452a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x14046452f;

    // 0x140464537: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x14046453b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t407;
    *(uint8_t*)0x7fff001feff6 = t408;
    *(uint8_t*)0x7fff001feff5 = t409;
    *(uint8_t*)0x7fff001feff4 = t410;
    *(uint8_t*)0x7fff001feff3 = t411;
    *(uint8_t*)0x7fff001feff2 = t412;
    *(uint8_t*)0x7fff001feff1 = t413;
    *(uint64_t*)0x7fff001feff0 = v10241;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t414;
    *(uint8_t*)0x7fff001fefee = t415;
    *(uint8_t*)0x7fff001fefed = t416;
    *(uint8_t*)0x7fff001fefec = t417;
    *(uint8_t*)0x7fff001fefeb = t418;
    *(uint8_t*)0x7fff001fefea = t419;
    *(uint8_t*)0x7fff001fefe9 = t420;
    *(uint64_t*)0x7fff001fefe8 = v10249;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t421;
    *(uint8_t*)0x7fff001fefe6 = t422;
    *(uint8_t*)0x7fff001fefe5 = t423;
    *(uint8_t*)0x7fff001fefe4 = t424;
    *(uint8_t*)0x7fff001fefe3 = t425;
    *(uint8_t*)0x7fff001fefe2 = t426;
    *(uint8_t*)0x7fff001fefe1 = t427;
    *(uint64_t*)0x7fff001fefe0 = v10281;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t428;
    *(uint8_t*)0x7fff001fefde = t429;
    *(uint8_t*)0x7fff001fefdd = t430;
    *(uint8_t*)0x7fff001fefdc = t431;
    *(uint8_t*)0x7fff001fefdb = t432;
    *(uint8_t*)0x7fff001fefda = t433;
    *(uint8_t*)0x7fff001fefd9 = t434;
    *(uint64_t*)0x7fff001fefd8 = v10279;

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
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;
```
