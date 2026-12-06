# Devirtualized pseudocode — chain driver_1403bc261

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bc261` |
| seed | `0x91cb22fb78e1e16f` |
| insns_emulated | `3182` |
| expected_insns | `1184` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140437148` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2792 |
| raw mem_writes | 3080 |
| stmts after lifting | 5872 |
| constant-only writes before fold | 3899 |
| constant-only writes after fold  | 3899 |
| byte-stores coalesced | 300 |
| stmts killed by DCE | 2575 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff2d0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2805)
    t2 = (v3060 - v2805)
    t3 = (v3067 + v3051)
    t4 = (v2805 + v2865)
    t5 = (v3075 - v2865)
    t6 = (v2811 - v2865)
    t7 = (v6427 ^ v6423)
    t8 = (v6429 * v6423)
    t9 = (v6440 >> 0x3c)
   t10 = (v6449 >> 0x20)
   t11 = (v6451 >> (zext<64>(extract<7:0>(v6442)) & 0x3f))
   t12 = (v6458 ^ v6436)
   t13 = (v6475 * v6423)
   t14 = (v6488 ^ v6486)
   t15 = (v6492 * v6486)
   t16 = (v6503 >> 0x3c)
   t17 = (v6512 >> 0x20)
   t18 = (v6514 >> (zext<64>(extract<7:0>(v6505)) & 0x3f))
   t19 = (v6521 ^ v6499)
   t20 = (v6528 * v6486)
   t21 = (v6535 ^ v6482)
   t22 = (v6546 ^ v6539)
   t23 = (v6557 ^ v6555)
   t24 = (v6559 * v6555)
   t25 = (v6570 >> 0x3c)
   t26 = (v6579 >> 0x20)
   t27 = (v6581 >> (zext<64>(extract<7:0>(v6572)) & 0x3f))
   t28 = (v6588 ^ v6566)
   t29 = (v6595 * v6555)
   t30 = (v6602 ^ v6482)
   t31 = (v6613 ^ v6606)
   t32 = (v6615 | v6548)
   t33 = concat(extract<63:8>(v6548), ((v6688 == 1) ? 0x1 : 0x0))
   t34 = concat(extract<63:8>(v6548), 0x0)
   t35 = (v6703 ^ v6699)
   t36 = (v6705 * v6699)
   t37 = (v6716 >> 0x3c)
   t38 = (v6725 >> 0x20)
   t39 = (v6727 >> (zext<64>(extract<7:0>(v6718)) & 0x3f))
   t40 = (v6734 ^ v6712)
   t41 = (v6741 * v6699)
   t42 = (v6748 ^ v6482)
   t43 = concat(0x0, ((v6774 == 1) ? 0x1 : 0x0))
   t44 = (v6789 ^ v6787)
   t45 = (v6791 * v6787)
   t46 = (v6802 >> 0x3c)
   t47 = (v6811 >> 0x20)
   t48 = (v6813 >> (zext<64>(extract<7:0>(v6804)) & 0x3f))
   t49 = (v6820 ^ v6798)
   t50 = (v6827 * v6787)
   t51 = (v6834 ^ v6482)
   t52 = (v6845 - v5990)
   t53 = (v6879 + v6871)
   t54 = (v7052 - v7056)
   t55 = (v7066 + v7058)
   t56 = (v7076 & v7078)
   t57 = (v7080 + v7080)
   t58 = (v7095 + v7078)
   t59 = (v7097 - v7087)
   t60 = (v7121 & v7119)
   t61 = (v7105 & v7119)
   t62 = (v7137 >> 0x23)
   t63 = (v7078 >> 0x22)
   t64 = zext<?>(v7153)
   t65 = zext<?>(v7169)
   t66 = (v7107 & v7119)
   t67 = zext<?>(v7193)
   t68 = zext<?>(v7202)
   t69 = (v7203 << 0x23)
   t70 = (v7211 | v7178)
   t71 = (v7225 - v7056)
   t72 = (v7229 - v7115)
   t73 = (v7245 + v7115)
   t74 = (v7227 + v7249)
   t75 = -(v7249)
   t76 = (v7326 + v7265)
   t77 = (v7346 * v7342)
   t78 = (v7342 * v7352)
   t79 = (v7354 + v7340)
   t80 = (v7366 * v7340)
   t81 = (v7340 * v7352)
   t82 = (v7368 + v7348)
   t83 = (v7372 + v7348)
   t84 = concat(extract<63:8>(v7434), 0x1)
   t85 = concat(extract<63:8>(v7348), 0x1)
   t86 = (v7606 - v7218)
   t87 = -(v7218)
   t88 = (v7218 + v7616)
   t89 = (v7622 - v7616)
   t90 = (v7608 - v7616)
   t91 = (v6838 - v8316)
   t92 = (v8398 + v8390)
   t93 = (v8752 - v8748)
   t94 = (v9003 - v8748)
   t95 = (v8748 + v8808)
   t96 = (v9018 - v8808)
   t97 = (v9026 + v9042)
   t98 = (v8754 - v8808)
   t99 = (v9084 - v9042)
  t100 = (v12370 ^ v12366)
  t101 = (v12372 * v12366)
  t102 = (v12383 >> 0x3c)
  t103 = (v12392 >> 0x20)
  t104 = (v12394 >> (zext<64>(extract<7:0>(v12385)) & 0x3f))
  t105 = (v12401 ^ v12379)
  t106 = (v12418 * v12366)
  t107 = (v12431 ^ v12429)
  t108 = (v12435 * v12429)
  t109 = (v12446 >> 0x3c)
  t110 = (v12455 >> 0x20)
  t111 = (v12457 >> (zext<64>(extract<7:0>(v12448)) & 0x3f))
  t112 = (v12464 ^ v12442)
  t113 = (v12471 * v12429)
  t114 = (v12478 ^ v12425)
  t115 = (v12489 ^ v12482)
  t116 = (v12500 ^ v12498)
  t117 = (v12502 * v12498)
  t118 = (v12513 >> 0x3c)
  t119 = (v12522 >> 0x20)
  t120 = (v12524 >> (zext<64>(extract<7:0>(v12515)) & 0x3f))
  t121 = (v12531 ^ v12509)
  t122 = (v12538 * v12498)
  t123 = (v12545 ^ v12425)
  t124 = (v12556 ^ v12549)
  t125 = (v12558 | v12491)
  t126 = concat(extract<63:8>(v12491), ((v12631 == 1) ? 0x1 : 0x0))
  t127 = concat(extract<63:8>(v12491), 0x0)
  t128 = (v12646 ^ v12642)
  t129 = (v12648 * v12642)
  t130 = (v12659 >> 0x3c)
  t131 = (v12668 >> 0x20)
  t132 = (v12670 >> (zext<64>(extract<7:0>(v12661)) & 0x3f))
  t133 = (v12677 ^ v12655)
  t134 = (v12684 * v12642)
  t135 = (v12691 ^ v12425)
  t136 = concat(0x0, ((v12717 == 1) ? 0x1 : 0x0))
  t137 = (v12732 ^ v12730)
  t138 = (v12734 * v12730)
  t139 = (v12745 >> 0x3c)
  t140 = (v12754 >> 0x20)
  t141 = (v12756 >> (zext<64>(extract<7:0>(v12747)) & 0x3f))
  t142 = (v12763 ^ v12741)
  t143 = (v12770 * v12730)
  t144 = (v12777 ^ v12425)
  t145 = (v12788 - v11933)
  t146 = (v12790 - v12144)
  t147 = (v12822 + v12814)
  t148 = (v12995 - v12999)
  t149 = (v13009 + v13001)
  t150 = (v13019 & v13021)
  t151 = (v13023 + v13023)
  t152 = (v13038 + v13021)
  t153 = (v13040 - v13030)
  t154 = (v13064 & v13062)
  t155 = (v13048 & v13062)
  t156 = (v13080 >> 0x23)
  t157 = (v13021 >> 0x22)
  t158 = zext<?>(v13096)
  t159 = zext<?>(v13112)
  t160 = (v13050 & v13062)
  t161 = zext<?>(v13136)
  t162 = zext<?>(v13145)
  t163 = (v13146 << 0x23)
  t164 = (v13154 | v13121)
  t165 = (v13168 - v12999)
  t166 = (v13172 - v13058)
  t167 = (v13188 + v13058)
  t168 = (v13170 + v13192)
  t169 = -(v13192)
  t170 = (v13269 + v13208)
  t171 = (v13289 * v13285)
  t172 = (v13285 * v13295)
  t173 = (v13297 + v13283)
  t174 = (v13309 * v13283)
  t175 = (v13283 * v13295)
  t176 = (v13311 + v13291)
  t177 = (v13315 + v13291)
  t178 = (v13301 + v13342)
  t179 = (v13327 - v13342)
  t180 = concat(extract<63:8>(v13377), 0x0)
  t181 = concat(extract<63:8>(v13291), 0x1)
  t182 = concat(extract<63:8>(v13291), 0x0)
  t183 = (v13549 - v13161)
  t184 = -(v13161)
  t185 = (v13161 + v13559)
  t186 = (v13565 - v13559)
  t187 = (v13551 - v13559)
  t188 = (v13573 + v13599)
  t189 = (v13589 - v13599)
  t190 = (v12781 - v14259)
  t191 = (v14261 - v14299)
  t192 = (v14341 + v14333)
  t193 = zext<?>(v14951)
  t194 = zext<?>(v15012)
  t195 = zext<?>(v15193)
  t196 = zext<?>(v15344)
  t197 = zext<?>(v15435)
  t198 = zext<?>(v16288)
  t199 = zext<?>(v16291)
  t200 = zext<?>(v16299)
  t201 = zext<?>(v16302)
  t202 = (v16310 >> 0x18)
  t203 = zext<?>(v16319)
  t204 = zext<?>(v16322)
  t205 = zext<?>(v16338)
  t206 = (v16339 << 0x18)
  t207 = (v16303 | v16349)
  t208 = zext<?>(v16363)
  t209 = (v16371 >> 0x30)
  t210 = concat(extract<63:16>(v16373), (extract<15:0>(v16373) + zext<?>(v16382)))
  t211 = zext<?>(v16397)
  t212 = (v16398 << 0x30)
  t213 = (v16356 & v16407)
  t214 = (v16409 - v15674)
  t215 = (v16416 + v16400)
  t216 = zext<?>(v17551)
  t217 = zext<?>(v17556)
  t218 = zext<?>(v17566)
  t219 = zext<?>(v17569)
  t220 = zext<?>(v17577)
  t221 = zext<?>(v17586)
  t222 = zext<?>(v17595)
  t223 = zext<?>(v17603)
  t224 = zext<?>(v17612)
  t225 = zext<?>(v17621)
  t226 = zext<?>(v17630)
  t227 = (v17638 >> 0x18)
  t228 = zext<?>(v17647)
  t229 = zext<?>(v17650)
  t230 = (v17660 >> 0x17)
  t231 = zext<?>(v17669)
  t232 = concat(0x0, (((~(v17686) & ~(v17690)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v17702)
  t234 = zext<?>(v17713)
  t235 = zext<?>(v17722)
  t236 = (v17723 << 0x18)
  t237 = (v17631 | v17733)
  t238 = zext<?>(v17747)
  t239 = (v17755 >> 0x30)
  t240 = (v17764 >> 0x2f)
  t241 = zext<?>(v17773)
  t242 = zext<?>(v17781)
  t243 = concat(0x0, (((~(v17798) & ~(v17802)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v17830)
  t245 = concat(0x0, ((v17836 == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v17840)
  t247 = zext<?>(v17848)
  t248 = zext<?>(v17856)
  t249 = concat(extract<63:16>(v17757), (extract<15:0>(v17757) + zext<?>(v17867)))
  t250 = zext<?>(v17881)
  t251 = zext<?>(v17890)
  t252 = (v17891 << 0x30)
  t253 = (v17740 & v17906)
  t254 = (v17908 | v17899)
  t255 = (v17960 - v17915)
  t256 = (v17970 + v17915)
  t257 = (v17993 * v17549)
  t258 = -(v17549)
  t259 = (v18032 + v17549)
  t260 = (v18141 - v18090)
  t261 = (v18153 + v18090)
  t262 = -(v18952)
  t263 = (v18962 + v18952)
  t264 = extract<63:56>(v2048)
  t265 = extract<55:48>(v2048)
  t266 = extract<47:40>(v2048)
  t267 = extract<39:32>(v2048)
  t268 = extract<31:24>(v2048)
  t269 = extract<23:16>(v2048)
  t270 = extract<15:8>(v2048)
  t271 = extract<63:56>(v2050)
  t272 = extract<55:48>(v2050)
  t273 = extract<47:40>(v2050)
  t274 = extract<39:32>(v2050)
  t275 = extract<31:24>(v2050)
  t276 = extract<23:16>(v2050)
  t277 = extract<15:8>(v2050)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2056)
  t293 = extract<55:48>(v2056)
  t294 = extract<47:40>(v2056)
  t295 = extract<39:32>(v2056)
  t296 = extract<31:24>(v2056)
  t297 = extract<23:16>(v2056)
  t298 = extract<15:8>(v2056)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2055)
  t314 = extract<55:48>(v2055)
  t315 = extract<47:40>(v2055)
  t316 = extract<39:32>(v2055)
  t317 = extract<31:24>(v2055)
  t318 = extract<23:16>(v2055)
  t319 = extract<15:8>(v2055)
  t320 = extract<63:56>(v2057)
  t321 = extract<55:48>(v2057)
  t322 = extract<47:40>(v2057)
  t323 = extract<39:32>(v2057)
  t324 = extract<31:24>(v2057)
  t325 = extract<23:16>(v2057)
  t326 = extract<15:8>(v2057)
  t327 = extract<63:56>(v2403)
  t328 = extract<55:48>(v2403)
  t329 = extract<47:40>(v2403)
  t330 = extract<39:32>(v2403)
  t331 = extract<31:24>(v2403)
  t332 = extract<23:16>(v2403)
  t333 = extract<15:8>(v2403)
  t334 = extract<63:56>(v2059)
  t335 = extract<55:48>(v2059)
  t336 = extract<47:40>(v2059)
  t337 = extract<39:32>(v2059)
  t338 = extract<31:24>(v2059)
  t339 = extract<23:16>(v2059)
  t340 = extract<15:8>(v2059)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<63:56>(v3237)
  t349 = extract<55:48>(v3237)
  t350 = extract<47:40>(v3237)
  t351 = extract<39:32>(v3237)
  t352 = extract<31:24>(v3237)
  t353 = extract<23:16>(v3237)
  t354 = extract<15:8>(v3237)
  t355 = extract<63:56>(v3250)
  t356 = extract<55:48>(v3250)
  t357 = extract<47:40>(v3250)
  t358 = extract<39:32>(v3250)
  t359 = extract<31:24>(v3250)
  t360 = extract<23:16>(v3250)
  t361 = extract<15:8>(v3250)
  t362 = extract<63:56>(v3276)
  t363 = extract<55:48>(v3276)
  t364 = extract<47:40>(v3276)
  t365 = extract<39:32>(v3276)
  t366 = extract<31:24>(v3276)
  t367 = extract<23:16>(v3276)
  t368 = extract<15:8>(v3276)
  t369 = extract<63:56>(v3289)
  t370 = extract<55:48>(v3289)
  t371 = extract<47:40>(v3289)
  t372 = extract<39:32>(v3289)
  t373 = extract<31:24>(v3289)
  t374 = extract<23:16>(v3289)
  t375 = extract<15:8>(v3289)
  t376 = extract<63:56>(v3315)
  t377 = extract<55:48>(v3315)
  t378 = extract<47:40>(v3315)
  t379 = extract<39:32>(v3315)
  t380 = extract<31:24>(v3315)
  t381 = extract<23:16>(v3315)
  t382 = extract<15:8>(v3315)
  t383 = extract<63:56>(v3328)
  t384 = extract<55:48>(v3328)
  t385 = extract<47:40>(v3328)
  t386 = extract<39:32>(v3328)
  t387 = extract<31:24>(v3328)
  t388 = extract<23:16>(v3328)
  t389 = extract<15:8>(v3328)
  t390 = extract<63:56>(v3341)
  t391 = extract<55:48>(v3341)
  t392 = extract<47:40>(v3341)
  t393 = extract<39:32>(v3341)
  t394 = extract<31:24>(v3341)
  t395 = extract<23:16>(v3341)
  t396 = extract<15:8>(v3341)
  t397 = extract<63:56>(v3354)
  t398 = extract<55:48>(v3354)
  t399 = extract<47:40>(v3354)
  t400 = extract<39:32>(v3354)
  t401 = extract<31:24>(v3354)
  t402 = extract<23:16>(v3354)
  t403 = extract<15:8>(v3354)
  t404 = extract<63:56>(v3367)
  t405 = extract<55:48>(v3367)
  t406 = extract<47:40>(v3367)
  t407 = extract<39:32>(v3367)
  t408 = extract<31:24>(v3367)
  t409 = extract<23:16>(v3367)
  t410 = extract<15:8>(v3367)
  t411 = (v6752 - v6759)
  t412 = (extract<31:0>(v7146) & 0x1468da3d)
  t413 = (v7130 - v7123)
  t414 = (extract<31:0>(v7139) + zext<?>(v7163))
  t415 = (v7130 - v7178)
  t416 = (v7169 - (v7153 + zext<?>(v7187)))
  t417 = (v7193 + 0xa346d1e)
  t418 = extract<63:56>(v7434)
  t419 = extract<55:48>(v7434)
  t420 = extract<47:40>(v7434)
  t421 = extract<39:32>(v7434)
  t422 = extract<31:24>(v7434)
  t423 = extract<23:16>(v7434)
  t424 = extract<15:8>(v7434)
  t425 = extract<63:56>(v7560)
  t426 = extract<55:48>(v7560)
  t427 = extract<47:40>(v7560)
  t428 = extract<39:32>(v7560)
  t429 = extract<31:24>(v7560)
  t430 = extract<23:16>(v7560)
  t431 = extract<15:8>(v7560)
  t432 = extract<63:56>(v7682)
  t433 = extract<55:48>(v7682)
  t434 = extract<47:40>(v7682)
  t435 = extract<39:32>(v7682)
  t436 = extract<31:24>(v7682)
  t437 = extract<23:16>(v7682)
  t438 = extract<15:8>(v7682)
  t439 = extract<63:56>(v7330)
  t440 = extract<55:48>(v7330)
  t441 = extract<47:40>(v7330)
  t442 = extract<39:32>(v7330)
  t443 = extract<31:24>(v7330)
  t444 = extract<23:16>(v7330)
  t445 = extract<15:8>(v7330)
  t446 = extract<63:56>(v8096)
  t447 = extract<55:48>(v8096)
  t448 = extract<47:40>(v8096)
  t449 = extract<39:32>(v8096)
  t450 = extract<31:24>(v8096)
  t451 = extract<23:16>(v8096)
  t452 = extract<15:8>(v8096)
  t453 = extract<63:56>(v8122)
  t454 = extract<55:48>(v8122)
  t455 = extract<47:40>(v8122)
  t456 = extract<39:32>(v8122)
  t457 = extract<31:24>(v8122)
  t458 = extract<23:16>(v8122)
  t459 = extract<15:8>(v8122)
  t460 = extract<63:56>(v8135)
  t461 = extract<55:48>(v8135)
  t462 = extract<47:40>(v8135)
  t463 = extract<39:32>(v8135)
  t464 = extract<31:24>(v8135)
  t465 = extract<23:16>(v8135)
  t466 = extract<15:8>(v8135)
  t467 = extract<63:56>(v7965)
  t468 = extract<55:48>(v7965)
  t469 = extract<47:40>(v7965)
  t470 = extract<39:32>(v7965)
  t471 = extract<31:24>(v7965)
  t472 = extract<23:16>(v7965)
  t473 = extract<15:8>(v7965)
  t474 = extract<63:56>(v7989)
  t475 = extract<55:48>(v7989)
  t476 = extract<47:40>(v7989)
  t477 = extract<39:32>(v7989)
  t478 = extract<31:24>(v7989)
  t479 = extract<23:16>(v7989)
  t480 = extract<15:8>(v7989)
  t481 = extract<63:56>(v8013)
  t482 = extract<55:48>(v8013)
  t483 = extract<47:40>(v8013)
  t484 = extract<39:32>(v8013)
  t485 = extract<31:24>(v8013)
  t486 = extract<23:16>(v8013)
  t487 = extract<15:8>(v8013)
  t488 = extract<63:56>(v8037)
  t489 = extract<55:48>(v8037)
  t490 = extract<47:40>(v8037)
  t491 = extract<39:32>(v8037)
  t492 = extract<31:24>(v8037)
  t493 = extract<23:16>(v8037)
  t494 = extract<15:8>(v8037)
  t495 = extract<63:56>(v8708)
  t496 = extract<55:48>(v8708)
  t497 = extract<47:40>(v8708)
  t498 = extract<39:32>(v8708)
  t499 = extract<31:24>(v8708)
  t500 = extract<23:16>(v8708)
  t501 = extract<15:8>(v8708)
  t502 = extract<63:56>(v9180)
  t503 = extract<55:48>(v9180)
  t504 = extract<47:40>(v9180)
  t505 = extract<39:32>(v9180)
  t506 = extract<31:24>(v9180)
  t507 = extract<23:16>(v9180)
  t508 = extract<15:8>(v9180)
  t509 = extract<63:56>(v9193)
  t510 = extract<55:48>(v9193)
  t511 = extract<47:40>(v9193)
  t512 = extract<39:32>(v9193)
  t513 = extract<31:24>(v9193)
  t514 = extract<23:16>(v9193)
  t515 = extract<15:8>(v9193)
  t516 = extract<63:56>(v9219)
  t517 = extract<55:48>(v9219)
  t518 = extract<47:40>(v9219)
  t519 = extract<39:32>(v9219)
  t520 = extract<31:24>(v9219)
  t521 = extract<23:16>(v9219)
  t522 = extract<15:8>(v9219)
  t523 = extract<63:56>(v9232)
  t524 = extract<55:48>(v9232)
  t525 = extract<47:40>(v9232)
  t526 = extract<39:32>(v9232)
  t527 = extract<31:24>(v9232)
  t528 = extract<23:16>(v9232)
  t529 = extract<15:8>(v9232)
  t530 = extract<63:56>(v9258)
  t531 = extract<55:48>(v9258)
  t532 = extract<47:40>(v9258)
  t533 = extract<39:32>(v9258)
  t534 = extract<31:24>(v9258)
  t535 = extract<23:16>(v9258)
  t536 = extract<15:8>(v9258)
  t537 = extract<63:56>(v9271)
  t538 = extract<55:48>(v9271)
  t539 = extract<47:40>(v9271)
  t540 = extract<39:32>(v9271)
  t541 = extract<31:24>(v9271)
  t542 = extract<23:16>(v9271)
  t543 = extract<15:8>(v9271)
  t544 = extract<63:56>(v9284)
  t545 = extract<55:48>(v9284)
  t546 = extract<47:40>(v9284)
  t547 = extract<39:32>(v9284)
  t548 = extract<31:24>(v9284)
  t549 = extract<23:16>(v9284)
  t550 = extract<15:8>(v9284)
  t551 = extract<63:56>(v9297)
  t552 = extract<55:48>(v9297)
  t553 = extract<47:40>(v9297)
  t554 = extract<39:32>(v9297)
  t555 = extract<31:24>(v9297)
  t556 = extract<23:16>(v9297)
  t557 = extract<15:8>(v9297)
  t558 = (v12695 - v12702)
  t559 = (extract<31:0>(v13089) & 0x1468da3d)
  t560 = (v13073 - v13066)
  t561 = (extract<31:0>(v13082) + zext<?>(v13106))
  t562 = (v13073 - v13121)
  t563 = (v13112 - (v13096 + zext<?>(v13130)))
  t564 = (v13136 + 0xa346d1e)
  t565 = extract<63:56>(v13377)
  t566 = extract<55:48>(v13377)
  t567 = extract<47:40>(v13377)
  t568 = extract<39:32>(v13377)
  t569 = extract<31:24>(v13377)
  t570 = extract<23:16>(v13377)
  t571 = extract<15:8>(v13377)
  t572 = extract<63:56>(v13625)
  t573 = extract<55:48>(v13625)
  t574 = extract<47:40>(v13625)
  t575 = extract<39:32>(v13625)
  t576 = extract<31:24>(v13625)
  t577 = extract<23:16>(v13625)
  t578 = extract<15:8>(v13625)
  t579 = extract<63:56>(v13273)
  t580 = extract<55:48>(v13273)
  t581 = extract<47:40>(v13273)
  t582 = extract<39:32>(v13273)
  t583 = extract<31:24>(v13273)
  t584 = extract<23:16>(v13273)
  t585 = extract<15:8>(v13273)
  t586 = extract<63:56>(v14039)
  t587 = extract<55:48>(v14039)
  t588 = extract<47:40>(v14039)
  t589 = extract<39:32>(v14039)
  t590 = extract<31:24>(v14039)
  t591 = extract<23:16>(v14039)
  t592 = extract<15:8>(v14039)
  t593 = extract<63:56>(v14078)
  t594 = extract<55:48>(v14078)
  t595 = extract<47:40>(v14078)
  t596 = extract<39:32>(v14078)
  t597 = extract<31:24>(v14078)
  t598 = extract<23:16>(v14078)
  t599 = extract<15:8>(v14078)
  t600 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t601 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t602 = concat(v14081, v14082, v14083, v14084, v14085, v14086, v14087, v14088, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t603 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v14042, v14043, v14044, v14045, v14046, v14047, v14048, v14049)
  t604 = concat(v14029, v14030, v14031, v14032, v14033, v14034, v14035, v14036, v14018, v14019, v14020, v14021, v14022, v14023, v14024, v14025)
  t605 = extract<63:56>(v14651)
  t606 = extract<55:48>(v14651)
  t607 = extract<47:40>(v14651)
  t608 = extract<39:32>(v14651)
  t609 = extract<31:24>(v14651)
  t610 = extract<23:16>(v14651)
  t611 = extract<15:8>(v14651)
  t612 = extract<63:56>(v15585)
  t613 = extract<55:48>(v15585)
  t614 = extract<47:40>(v15585)
  t615 = extract<39:32>(v15585)
  t616 = extract<31:24>(v15585)
  t617 = extract<23:16>(v15585)
  t618 = extract<15:8>(v15585)
  t619 = extract<63:56>(v15598)
  t620 = extract<55:48>(v15598)
  t621 = extract<47:40>(v15598)
  t622 = extract<39:32>(v15598)
  t623 = extract<31:24>(v15598)
  t624 = extract<23:16>(v15598)
  t625 = extract<15:8>(v15598)
  t626 = extract<63:56>(v15741)
  t627 = extract<55:48>(v15741)
  t628 = extract<47:40>(v15741)
  t629 = extract<39:32>(v15741)
  t630 = extract<31:24>(v15741)
  t631 = extract<23:16>(v15741)
  t632 = extract<15:8>(v15741)
  t633 = extract<63:56>(v15782)
  t634 = extract<55:48>(v15782)
  t635 = extract<47:40>(v15782)
  t636 = extract<39:32>(v15782)
  t637 = extract<31:24>(v15782)
  t638 = extract<23:16>(v15782)
  t639 = extract<15:8>(v15782)
  t640 = extract<31:0>(v16286)
  t641 = (v16288 & 0xffffff)
  t642 = extract<31:0>((0x28 + v16286))
  t643 = (v16299 & 0xffffff)
  t644 = extract<31:0>(v16312)
  t645 = (v16319 & 0xffffff)
  t646 = (v16302 - v16291)
  t647 = (extract<31:0>(v16312) + zext<?>(v16332))
  t648 = (v16338 & 0xffffff)
  t649 = (v16363 - v16322)
  t650 = (extract<15:0>(v16373) + zext<?>(v16382))
  t651 = zext<?>(v16396)
  t652 = extract<31:0>(v17549)
  t653 = (v17551 & 0xffffff)
  t654 = (v17566 & 0x260af8)
  t655 = (v17569 + v17569)
  t656 = (0x260af8 + extract<31:0>(v17549))
  t657 = (v17586 & 0xffffff)
  t658 = -(v17577)
  t659 = (v17603 + extract<31:0>(v17549))
  t660 = (v17612 + 0x260af8)
  t661 = (v17621 & 0xffffff)
  t662 = extract<31:0>(v17640)
  t663 = (v17647 & 0xffffff)
  t664 = (extract<31:0>(v17662) & 0x10c6ac)
  t665 = (v17630 - v17595)
  t666 = (v17595 - v17556)
  t667 = ((extract<31:0>(v17640) + 0xff886356) + zext<?>(v17696))
  t668 = (v17702 - v17669)
  t669 = (v17713 - extract<31:0>(v17692))
  t670 = (v17722 & 0xffffff)
  t671 = (extract<31:0>(v17766) & 0x1a0df)
  t672 = (v17702 & 0xffffff)
  t673 = (v17747 - v17781)
  t674 = (v17669 | extract<31:0>(v17692))
  t675 = (extract<31:0>(v17838) & extract<31:0>(v17692))
  t676 = (v17840 | extract<31:0>(v17804))
  t677 = (v17848 + v17773)
  t678 = (v17781 - v17650)
  t679 = (extract<31:0>(v17873) - v17856)
  t680 = (v17881 + 0x506f)
  t681 = extract<63:56>(v17974)
  t682 = extract<55:48>(v17974)
  t683 = extract<47:40>(v17974)
  t684 = extract<39:32>(v17974)
  t685 = extract<31:24>(v17974)
  t686 = extract<23:16>(v17974)
  t687 = extract<15:8>(v17974)
  t688 = extract<63:56>(v18003)
  t689 = extract<55:48>(v18003)
  t690 = extract<47:40>(v18003)
  t691 = extract<39:32>(v18003)
  t692 = extract<31:24>(v18003)
  t693 = extract<23:16>(v18003)
  t694 = extract<15:8>(v18003)
  t695 = extract<63:56>(v18036)
  t696 = extract<55:48>(v18036)
  t697 = extract<47:40>(v18036)
  t698 = extract<39:32>(v18036)
  t699 = extract<31:24>(v18036)
  t700 = extract<23:16>(v18036)
  t701 = extract<15:8>(v18036)
  t702 = extract<63:56>(v18157)
  t703 = extract<55:48>(v18157)
  t704 = extract<47:40>(v18157)
  t705 = extract<39:32>(v18157)
  t706 = extract<31:24>(v18157)
  t707 = extract<23:16>(v18157)
  t708 = extract<15:8>(v18157)
  t709 = extract<63:56>(v18707)
  t710 = extract<55:48>(v18707)
  t711 = extract<47:40>(v18707)
  t712 = extract<39:32>(v18707)
  t713 = extract<31:24>(v18707)
  t714 = extract<23:16>(v18707)
  t715 = extract<15:8>(v18707)
  t716 = extract<63:56>(v18720)
  t717 = extract<55:48>(v18720)
  t718 = extract<47:40>(v18720)
  t719 = extract<39:32>(v18720)
  t720 = extract<31:24>(v18720)
  t721 = extract<23:16>(v18720)
  t722 = extract<15:8>(v18720)
  t723 = extract<63:56>(v18733)
  t724 = extract<55:48>(v18733)
  t725 = extract<47:40>(v18733)
  t726 = extract<39:32>(v18733)
  t727 = extract<31:24>(v18733)
  t728 = extract<23:16>(v18733)
  t729 = extract<15:8>(v18733)
  t730 = extract<63:56>(v18759)
  t731 = extract<55:48>(v18759)
  t732 = extract<47:40>(v18759)
  t733 = extract<39:32>(v18759)
  t734 = extract<31:24>(v18759)
  t735 = extract<23:16>(v18759)
  t736 = extract<15:8>(v18759)
  t737 = extract<63:56>(v18966)
  t738 = extract<55:48>(v18966)
  t739 = extract<47:40>(v18966)
  t740 = extract<39:32>(v18966)
  t741 = extract<31:24>(v18966)
  t742 = extract<23:16>(v18966)
  t743 = extract<15:8>(v18966)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023fdc3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fe2633: mov rbp, rsp
    rbp = v2770;

    // 0x141fe263d: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141fe2649: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141fe2651: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141fe265d: sub rax, rcx
    rax = t1;

    // 0x141fe2688: mov rdx, rsi
    rdx = v2850;

    // 0x141fe268b: imul rdx, rax
    rdx = v2811;

    // 0x141fe26b4: mov r15, r8
    r15 = v2900;

    // 0x141fe26e1: mov r14, rdi
    r14 = v2919;

    // 0x141fe26e4: mov r10, rdi
    r10 = v2919;

    // 0x141fe270c: mov r13, r10
    r13 = v2954;

    // 0x141fe2732: sub rsi, rcx
    rsi = t2;

    // 0x141fe2735: add rsi, rdi
    rsi = t3;

    // 0x141fe2738: add rcx, rdx
    rcx = t4;

    // 0x141fe273b: sub rsi, rdx
    rsi = t5;

    // 0x141fe2742: add rcx, rsi
    rcx = v3083;

    // 0x141fe275d: sub rax, rdx
    rax = t6;

    // 0x141fe2760: sub rax, rsi
    rax = v3141;

    // 0x141fe2770: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141fe277f: sub rdx, rdi
    rdx = v3159;

    // 0x141fe279b: add rsi, rdi
    rsi = v3166;

    // 0x141fe279e: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141fe27a9: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141fe27b5: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141fe27ca: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141fe27d6: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141fe27e2: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141fe27f1: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141fe2800: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141fe280f: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141fe281e: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141fe282d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141fe2864: mov rsi, r13
    rsi = v3024;

    // 0x141fe2890: mov rcx, rdi
    rcx = v3508;

    // 0x141fe2899: imul rcx, rax
    rcx = v3512;

    // 0x141fe289d: mov r11, rax
    r11 = v3520;

    // 0x141fe28ad: mov r15, r10
    r15 = v2954;

    // 0x141fe28bf: mov rdx, rax
    rdx = v3569;

    // 0x141fe28d6: mov r10, rsi
    r10 = v3451;

    // 0x141fe28f3: imul rdi, r11
    rdi = v3638;

    // 0x141fe28f7: mov rsi, r11
    rsi = v3526;

    // 0x141fe293a: mov rax, r8
    rax = v3758;

    // 0x141fe2940: imul rax, rsi
    rax = v3762;

    // 0x141fe298a: imul r8, rsi
    r8 = v3878;

    // 0x141fe299a: mov rdi, r15
    rdi = v3543;

    // 0x141fe29b0: mov rdx, rax
    rdx = v3931;

    // 0x141fe29c7: mov rdx, r10
    rdx = v3611;

    // 0x141fe29f0: imul r15, rsi
    r15 = v4013;

    // 0x141fe29f4: mov r10, rdi
    r10 = v3903;

    // 0x141fe2a46: imul r12, rsi
    r12 = v4161;

    // 0x141fe2a60: mov rcx, rsi
    rcx = v4201;

    // 0x141fe2a93: mov rdx, r10
    rdx = v4268;

    // 0x141fe2a99: imul rdx, qword ptr [rbp - 0x80]
    rdx = v4272;

    // 0x141fe2aac: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2792;

    // 0x141fe2ac3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3903;

    // 0x141fe2ad1: imul rcx, qword ptr [rbp - 0x28]
    rcx = v4313;

    // 0x141fe2aee: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3481;

    // 0x141fe2af2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3522;

    // 0x141fe2af6: mov rsi, qword ptr [rbx + rsi]
    rsi = v3216;

    // 0x141fe2afe: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3646;

    // 0x141fe2b02: mov rsi, qword ptr [rsi + r13]
    rsi = v3216;

    // 0x141fe2b0d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3770;

    // 0x141fe2b14: mov rsi, qword ptr [rsi + r11]
    rsi = v3216;

    // 0x141fe2b1f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3886;

    // 0x141fe2b26: mov rsi, qword ptr [rsi + r9]
    rsi = v3216;

    // 0x141fe2b31: mov rsi, qword ptr [r15 + r8]
    rsi = v3216;

    // 0x141fe2b3c: mov rsi, qword ptr [r12 + rdi]
    rsi = v3216;

    // 0x141fe2b47: mov rax, qword ptr [rdx + rax]
    rax = v3216;

    // 0x141fe2b52: mov rax, qword ptr [rbp - 0x38]
    rax = v3611;

    // 0x141fe2b79: mov r12, qword ptr [rbp - 0x30]
    r12 = v2900;

    // 0x141fe2b81: add r10, rcx
    r10 = v4325;

    // 0x141fe2ba2: mov r13, qword ptr [rbp - 0x68]
    r13 = v2807;

    // 0x141fe2bb0: mov r15, qword ptr [rbp - 0x40]
    r15 = v2792;

    // 0x141fe2bd1: mov r8, rdi
    r8 = v4572;

    // 0x141fe2bd4: xor r8, rsi
    r8 = v4615;

    // 0x141fe2bdb: mov rcx, r8
    rcx = v4626;

    // 0x141fe2be2: mov r14, r8
    r14 = v4626;

    // 0x141fe2bf9: mov r10, rdi
    r10 = v4572;

    // 0x141fe2bfc: xor r10, r9
    r10 = v4662;

    // 0x141fe2c03: mov rcx, r10
    rcx = v4673;

    // 0x141fe2c0a: mov r8, r10
    r8 = v4673;

    // 0x141fe2c2c: mov r9, rdi
    r9 = v4572;

    // 0x141fe2c33: xor r9, rsi
    r9 = v4724;

    // 0x141fe2c3a: mov rcx, r9
    rcx = v4746;

    // 0x141fe2c41: mov r10, r9
    r10 = v4746;

    // 0x141fe2c7e: or r8, rcx
    r8 = v4777;

    // 0x141fe2c92: mov r9, rdi
    r9 = v4572;

    // 0x141fe2c95: xor r9, r8
    r9 = v4847;

    // 0x141fe2c9c: mov rcx, r9
    rcx = v4858;

    // 0x141fe2ca3: mov r10, r9
    r10 = v4858;

    // 0x141fe2cd5: mov rdi, rcx
    rdi = v4929;

    // 0x141fe2cec: imul rdx, rdi
    rdx = v4607;

    // 0x141fe2cf3: mov r8, qword ptr [rbp - 0x28]
    r8 = v2850;

    // 0x141fe2cf7: imul rcx, r8
    rcx = v4971;

    // 0x141fe2d08: mov rdi, rax
    rdi = v5003;

    // 0x141fe2d22: add rsi, rax
    rsi = v5031;

    // 0x141fe2d32: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3302;

    // 0x141fe2d39: mov r11, qword ptr [rbp - 0x70]
    r11 = v3263;

    // 0x141fe2d50: imul rax, r8
    rax = v5082;

    // 0x141fe2d54: mov r12, r8
    r12 = v4979;

    // 0x141fe2d72: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3166;

    // 0x141fe2d79: mov rsi, rdx
    rsi = v5119;

    // 0x141fe2d7c: xor rsi, rax
    rsi = v5117;

    // 0x141fe2d83: mov rcx, rsi
    rcx = v5130;

    // 0x141fe2d8a: mov r10, rsi
    r10 = v5130;

    // 0x141fe2d9e: mov r9, rdx
    r9 = v5119;

    // 0x141fe2da1: mov rdi, rdx
    rdi = v5119;

    // 0x141fe2da4: xor r9, r8
    r9 = v5159;

    // 0x141fe2dab: mov rcx, r9
    rcx = v5172;

    // 0x141fe2db2: mov rdx, r9
    rdx = v5172;

    // 0x141fe2dd4: mov r8, rdi
    r8 = v5163;

    // 0x141fe2dd7: xor r8, rsi
    r8 = v5223;

    // 0x141fe2dde: mov rcx, r8
    rcx = v5234;

    // 0x141fe2de5: mov rax, r8
    rax = v5234;

    // 0x141fe2e03: mov r8, rdi
    r8 = v5163;

    // 0x141fe2e06: mov rbx, rdi
    rbx = v5163;

    // 0x141fe2e09: xor r8, rsi
    r8 = v5281;

    // 0x141fe2e10: mov rcx, r8
    rcx = v5294;

    // 0x141fe2e17: mov r9, r8
    r9 = v5294;

    // 0x141fe2e5e: or r8, rcx
    r8 = v5325;

    // 0x141fe2e6f: mov r9, rbx
    r9 = v5285;

    // 0x141fe2e72: xor r9, r8
    r9 = v5403;

    // 0x141fe2e79: mov rcx, r9
    rcx = v5414;

    // 0x141fe2e80: mov r10, r9
    r10 = v5414;

    // 0x141fe2eb2: mov rax, r11
    rax = v5062;

    // 0x141fe2eb5: mov r9, r11
    r9 = v5062;

    // 0x141fe2ebf: mov rcx, r9
    rcx = v5500;

    // 0x141fe2ec6: mov rsi, r9
    rsi = v5500;

    // 0x141fe2ee1: mov rcx, r11
    rcx = v5538;

    // 0x141fe2ee8: mov rbx, r11
    rbx = v5538;

    // 0x141fe2f1a: mov r10, rax
    r10 = v5489;

    // 0x141fe2f24: mov rcx, r10
    rcx = v5616;

    // 0x141fe2f2b: mov r11, r10
    r11 = v5616;

    // 0x141fe2f65: mov rcx, rax
    rcx = v5697;

    // 0x141fe2f6c: mov r10, rax
    r10 = v5697;

    // 0x141fe2f99: mov r8, rcx
    r8 = v5765;

    // 0x141fe2faa: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4572;

    // 0x141fe2fae: xor rsi, rdx
    rsi = v5785;

    // 0x141fe2fb5: mov rcx, rsi
    rcx = v5796;

    // 0x141fe2fbc: mov r9, rsi
    r9 = v5796;

    // 0x141fe2fd0: mov rdx, r9
    rdx = v5836;

    // 0x141fe2fda: mov r9, qword ptr [rbp - 0x10]
    r9 = v4929;

    // 0x141fe2fe8: imul rdi, r8
    rdi = v5379;

    // 0x141fe3003: imul rsi, rcx
    rsi = v5891;

    // 0x141fe300a: mov rax, rdx
    rax = v5843;

    // 0x141fe3027: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4385;

    // 0x141fe302b: mov r8, rdi
    r8 = v5946;

    // 0x141fe302e: xor r8, rax
    r8 = v5944;

    // 0x141fe3035: mov rcx, r8
    rcx = v5957;

    // 0x141fe303c: mov rdx, r8
    rdx = v5957;

    // 0x141fe3046: imul r10, r9
    r10 = v5936;

    // 0x141fe305e: mov r8, rdi
    r8 = v5946;

    // 0x141fe3061: xor r8, rsi
    r8 = v6009;

    // 0x141fe3068: mov rcx, r8
    rcx = v6020;

    // 0x141fe306f: mov rax, r8
    rax = v6020;

    // 0x141fe308d: mov r8, rdi
    r8 = v5946;

    // 0x141fe3090: xor r8, rsi
    r8 = v6067;

    // 0x141fe3097: mov rcx, r8
    rcx = v6078;

    // 0x141fe309e: mov r9, r8
    r9 = v6078;

    // 0x141fe30b5: mov rdx, rcx
    rdx = v6109;

    // 0x141fe30e0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2900;

    // 0x141fe30ff: mov rcx, rdx
    rcx = v6116;

    // 0x141fe3115: mov r8, rdi
    r8 = v5946;

    // 0x141fe3118: mov rbx, rdi
    rbx = v5946;

    // 0x141fe311b: xor r8, rsi
    r8 = v6223;

    // 0x141fe3122: mov rcx, r8
    rcx = v6236;

    // 0x141fe3129: mov r11, r8
    r11 = v6236;

    // 0x141fe3156: mov rdi, rcx
    rdi = v6310;

    // 0x141fe3163: mov r8, rbx
    r8 = v6227;

    // 0x141fe3166: xor r8, rsi
    r8 = v6314;

    // 0x141fe316d: mov rcx, r8
    rcx = v6325;

    // 0x141fe3174: mov r11, r8
    r11 = v6325;

    // 0x141fe3183: mov r15, rdi
    r15 = v6356;

    // 0x141fe319b: mov rdx, r11
    rdx = v6387;

    // 0x141fe31a1: sub rdx, r9
    rdx = v6407;

    // 0x141fe31ae: mov rax, qword ptr [rbp - 0xc0]
    rax = v3354;

    // 0x141fe31b5: mov r8, rax
    r8 = v6425;

    // 0x141fe31b8: xor r8, rsi
    r8 = t7;

    // 0x141fe31bb: imul r8, rsi
    r8 = t8;

    // 0x141fe31bf: mov rcx, r8
    rcx = v6436;

    // 0x141fe31c2: shr rcx, 0x3c
    rcx = t9;

    // 0x141fe31c6: mov rdi, r8
    rdi = v6436;

    // 0x141fe31c9: shr rdi, 0x20
    rdi = t10;

    // 0x141fe31cd: shr rdi, cl
    rdi = t11;

    // 0x141fe31dd: xor rdi, r8
    rdi = t12;

    // 0x141fe31e0: imul rdi, rsi
    rdi = t13;

    // 0x141fe31ee: mov rsi, rax
    rsi = v6425;

    // 0x141fe31f1: mov r12, rax
    r12 = v6425;

    // 0x141fe31f4: xor rsi, rdx
    rsi = t14;

    // 0x141fe31f7: imul rsi, rdx
    rsi = t15;

    // 0x141fe31fb: mov rcx, rsi
    rcx = v6499;

    // 0x141fe31fe: shr rcx, 0x3c
    rcx = t16;

    // 0x141fe3202: mov r8, rsi
    r8 = v6499;

    // 0x141fe3205: shr r8, 0x20
    r8 = t17;

    // 0x141fe3209: shr r8, cl
    r8 = t18;

    // 0x141fe320c: xor r8, rsi
    r8 = t19;

    // 0x141fe320f: imul r8, rdx
    r8 = t20;

    // 0x141fe3213: xor r8, rdi
    r8 = t21;

    // 0x141fe3220: xor rsi, r8
    rsi = t22;

    // 0x141fe322d: mov r8, rax
    r8 = v6425;

    // 0x141fe3230: xor r8, rdx
    r8 = t23;

    // 0x141fe3233: imul r8, rdx
    r8 = t24;

    // 0x141fe3237: mov rcx, r8
    rcx = v6566;

    // 0x141fe323a: shr rcx, 0x3c
    rcx = t25;

    // 0x141fe323e: mov rbx, r8
    rbx = v6566;

    // 0x141fe3241: shr rbx, 0x20
    rbx = t26;

    // 0x141fe3245: shr rbx, cl
    rbx = t27;

    // 0x141fe3248: xor rbx, r8
    rbx = t28;

    // 0x141fe324b: imul rbx, rdx
    rbx = t29;

    // 0x141fe324f: xor rbx, rdi
    rbx = t30;

    // 0x141fe325c: xor rcx, rbx
    rcx = t31;

    // 0x141fe3263: mov rax, r13
    rax = v4576;

    // 0x141fe326d: mov rax, qword ptr [rbp - 0x60]
    rax = v3139;

    // 0x141fe3278: add r14, r10
    r14 = v5990;

    // 0x141fe3294: or rcx, rsi
    rcx = t32;

    // 0x141fe3297: sete sil
    rsi = t33;

    // 0x141fe329b: and sil, al
    rsi = t34;

    // 0x141fe32a8: mov rbx, r12
    rbx = v6490;

    // 0x141fe32ab: mov rdx, r12
    rdx = v6490;

    // 0x141fe32ae: xor rdx, r15
    rdx = t35;

    // 0x141fe32b1: imul rdx, r15
    rdx = t36;

    // 0x141fe32b5: mov rcx, rdx
    rcx = v6712;

    // 0x141fe32b8: shr rcx, 0x3c
    rcx = t37;

    // 0x141fe32bc: mov rax, rdx
    rax = v6712;

    // 0x141fe32bf: shr rax, 0x20
    rax = t38;

    // 0x141fe32c3: shr rax, cl
    rax = t39;

    // 0x141fe32c6: xor rax, rdx
    rax = t40;

    // 0x141fe32c9: imul rax, r15
    rax = t41;

    // 0x141fe32cd: xor rax, rdi
    rax = t42;

    // 0x141fe32e0: sete r12b
    r12 = t43;

    // 0x141fe32f5: mov rdx, rbx
    rdx = v6701;

    // 0x141fe32f8: xor rdx, rax
    rdx = t44;

    // 0x141fe32fb: imul rdx, rax
    rdx = t45;

    // 0x141fe32ff: mov rcx, rdx
    rcx = v6798;

    // 0x141fe3302: shr rcx, 0x3c
    rcx = t46;

    // 0x141fe3306: mov rbx, rdx
    rbx = v6798;

    // 0x141fe3309: shr rbx, 0x20
    rbx = t47;

    // 0x141fe330d: shr rbx, cl
    rbx = t48;

    // 0x141fe3310: xor rbx, rdx
    rbx = t49;

    // 0x141fe3313: imul rbx, rax
    rbx = t50;

    // 0x141fe3317: xor rbx, rdi
    rbx = t51;

    // 0x141fe331a: mov rax, rbx
    rax = v6838;

    // 0x141fe331d: sub rax, r10
    rax = t52;

    // 0x141fe3320: sub rax, r9
    rax = v6847;

    // 0x141fe3323: sub rax, r11
    rax = v6855;

    // 0x141fe3326: sub rax, r8
    rax = v6863;

    // 0x141fe3333: add rdx, rax
    rdx = t53;

    // 0x141fe333d: add r14, r8
    r14 = v6889;

    // 0x141fe3340: mov rsi, r14
    rsi = v6897;

    // 0x141fe334d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3166;

    // 0x141fe3354: mov r8, r9
    r8 = v6909;

    // 0x141fe3357: xor r8, rdi
    r8 = v6907;

    // 0x141fe335e: mov rcx, r8
    rcx = v6920;

    // 0x141fe3365: mov rax, r8
    rax = v6920;

    // 0x141fe336c: shr rax, cl
    rax = v6935;

    // 0x141fe3373: add rsi, rdx
    rsi = v6905;

    // 0x141fe338b: mov rdi, r9
    rdi = v6909;

    // 0x141fe338e: xor rdi, rdx
    rdi = v6983;

    // 0x141fe3395: mov rcx, rdi
    rcx = v6994;

    // 0x141fe339c: mov r8, rdi
    r8 = v6994;

    // 0x141fe33cb: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3237;

    // 0x141fe33d2: sub rdx, r14
    rdx = t54;

    // 0x141fe33df: add rcx, rdx
    rcx = t55;

    // 0x141fe33ec: mov r10, qword ptr [rbp - 0x78]
    r10 = v3289;

    // 0x141fe33f0: and rax, r10
    rax = t56;

    // 0x141fe33f3: add rax, rax
    rax = t57;

    // 0x141fe3400: add rdx, r10
    rdx = t58;

    // 0x141fe3403: mov rdi, rdx
    rdi = v7097;

    // 0x141fe3406: sub rdx, rax
    rdx = t59;

    // 0x141fe3409: imul rcx, qword ptr [rbp - 0x38]
    rcx = v7068;

    // 0x141fe3418: mov r9, r10
    r9 = v7078;

    // 0x141fe341b: and r9, r8
    r9 = t60;

    // 0x141fe341e: and rdi, r8
    rdi = t61;

    // 0x141fe3421: mov rax, r10
    rax = v7078;

    // 0x141fe3424: shr rax, 0x23
    rax = t62;

    // 0x141fe3428: shr r10, 0x22
    r10 = t63;

    // 0x141fe342c: and r10d, 0x1468da3d
    r10 = t64;

    // 0x141fe3436: adc eax, 0
    rax = t65;

    // 0x141fe3439: and rdx, r8
    rdx = t66;

    // 0x141fe343f: sbb eax, r10d
    rax = t67;

    // 0x141fe3442: add eax, 0xa346d1e
    rax = t68;

    // 0x141fe3447: shl rax, 0x23
    rax = t69;

    // 0x141fe344b: or rax, rdx
    rax = t70;

    // 0x141fe344e: mov r11, rax
    r11 = v7218;

    // 0x141fe3451: mov rdx, r14
    rdx = v7056;

    // 0x141fe3454: sub r11, r14
    r11 = t71;

    // 0x141fe3457: sub r11, rcx
    r11 = t72;

    // 0x141fe345a: imul r11, qword ptr [rbp - 0x20]
    r11 = v7237;

    // 0x141fe345f: add r11, rcx
    r11 = t73;

    // 0x141fe3462: add rdx, r11
    rdx = t74;

    // 0x141fe3465: mov rcx, rdx
    rcx = v7257;

    // 0x141fe3468: mov r14, qword ptr [rbp - 0x48]
    r14 = v6666;

    // 0x141fe346c: mov r15, r14
    r15 = v7267;

    // 0x141fe346f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6188;

    // 0x141fe3473: or r15, rsi
    r15 = v7271;

    // 0x141fe347d: or r15, r12
    r15 = v6780;

    // 0x141fe3480: mov r10, qword ptr [rbp - 0x30]
    r10 = v6356;

    // 0x141fe3484: or r15, r10
    r15 = v7298;

    // 0x141fe3487: mov rdx, r15
    rdx = v7300;

    // 0x141fe348a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5858;

    // 0x141fe348e: or rdx, rdi
    rdx = v7309;

    // 0x141fe3491: neg r11
    r11 = t75;

    // 0x141fe3494: imul r11, rdx
    r11 = v7318;

    // 0x141fe3498: add r11, rcx
    r11 = t76;

    // 0x141fe349b: mov rdx, rdi
    rdx = v7309;

    // 0x141fe349e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3250;

    // 0x141fe34a5: imul rdx, rcx
    rdx = v7340;

    // 0x141fe34b3: imul rdi, rdx
    rdi = t77;

    // 0x141fe34c1: imul rdx, r8
    rdx = t78;

    // 0x141fe34c5: add rdx, rcx
    rdx = t79;

    // 0x141fe34d2: imul r9, rcx
    r9 = t80;

    // 0x141fe34d6: imul rcx, r8
    rcx = t81;

    // 0x141fe34da: add r9, rdi
    r9 = t82;

    // 0x141fe34dd: add rcx, rdi
    rcx = t83;

    // 0x141fe34e0: or rsi, r10
    rsi = v7298;

    // 0x141fe34e7: mov r10, rsi
    r10 = v7392;

    // 0x141fe34ea: add rdx, r9
    rdx = v7358;

    // 0x141fe34ed: sub rcx, r9
    rcx = v7384;

    // 0x141fe34f0: or r12, r14
    r12 = v7267;

    // 0x141fe34f7: mov r14, r12
    r14 = v7421;

    // 0x141fe34fa: add rcx, rdx
    rcx = v7405;

    // 0x141fe3504: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6292;

    // 0x141fe3512: mov r8, qword ptr [rbp - 0x110]
    r8 = v4443;

    // 0x141fe3519: mov r9, qword ptr [rbp - 0x70]
    r9 = v3263;

    // 0x141fe351d: sub r9, r8
    r9 = v7464;

    // 0x141fe3523: mov cl, byte ptr [rbp - 1]
    rcx = t84;

    // 0x141fe352f: setne dil
    rdi = t85;

    // 0x141fe3533: or dil, cl
    rdi = t85;

    // 0x141fe3536: and dil, dl
    rdi = t85;

    // 0x141fe353d: or r12, r14
    r12 = v7508;

    // 0x141fe3540: mov rdi, r14
    rdi = v7432;

    // 0x141fe3543: mov rcx, r9
    rcx = v7466;

    // 0x141fe3546: imul rcx, r12
    rcx = v7519;

    // 0x141fe354a: add rcx, r8
    rcx = v7521;

    // 0x141fe3551: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3276;

    // 0x141fe3558: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4469;

    // 0x141fe355f: sub rcx, rdx
    rcx = v7544;

    // 0x141fe3562: imul rcx, r12
    rcx = v7548;

    // 0x141fe3566: add rcx, rdx
    rcx = v7556;

    // 0x141fe357e: mov r14, qword ptr [rbp - 0x10]
    r14 = v5858;

    // 0x141fe3582: or rdx, r14
    rdx = v7597;

    // 0x141fe3585: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3289;

    // 0x141fe3589: sub rcx, rax
    rcx = t86;

    // 0x141fe358c: imul rdx, rcx
    rdx = v7608;

    // 0x141fe3590: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4430;

    // 0x141fe3597: sub rsi, rax
    rsi = t87;

    // 0x141fe359a: add rax, rdx
    rax = t88;

    // 0x141fe359d: sub rsi, rdx
    rsi = t89;

    // 0x141fe35a0: sub rcx, rdx
    rcx = t90;

    // 0x141fe35a3: mov r8, r10
    r8 = v7403;

    // 0x141fe35aa: add rax, rsi
    rax = v7630;

    // 0x141fe35ad: sub rcx, rsi
    rcx = v7646;

    // 0x141fe35b0: mov rsi, rdi
    rsi = v7517;

    // 0x141fe35b7: add rcx, rax
    rcx = v7660;

    // 0x141fe35be: mov rax, r14
    rax = v7597;

    // 0x141fe35c1: mov r9, r14
    r9 = v7597;

    // 0x141fe35c4: mov r10, qword ptr [rbp - 0x40]
    r10 = v2792;

    // 0x141fe35c8: imul rax, r10
    rax = v7705;

    // 0x141fe3607: mov r14, r8
    r14 = v7654;

    // 0x141fe360e: add rax, rcx
    rax = v7723;

    // 0x141fe3611: sub r10, rcx
    r10 = v7749;

    // 0x141fe361f: add r10, rax
    r10 = v7774;

    // 0x141fe3634: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3166;

    // 0x141fe363b: sub rax, rcx
    rax = v7826;

    // 0x141fe364b: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7845;

    // 0x141fe366c: lea r8, [rdx + rcx]
    r8 = v7853;

    // 0x141fe3676: mov rdx, r9
    rdx = v7703;

    // 0x141fe3679: imul rdx, rax
    rdx = v7871;

    // 0x141fe368a: add r8, rdi
    r8 = v7917;

    // 0x141fe368d: sub rax, rdi
    rax = v7909;

    // 0x141fe3694: add rax, r8
    rax = v7921;

    // 0x141fe3697: mov r14, qword ptr [rbp - 0x138]
    r14 = v3315;

    // 0x141fe369e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4456;

    // 0x141fe36a5: sub r14, rcx
    r14 = v7949;

    // 0x141fe36a8: imul r14, r12
    r14 = v7953;

    // 0x141fe36ac: add r14, rcx
    r14 = v7961;

    // 0x141fe36af: mov r10, qword ptr [rbp - 0x140]
    r10 = v3328;

    // 0x141fe36b6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4400;

    // 0x141fe36bd: sub r10, rcx
    r10 = v7973;

    // 0x141fe36c0: imul r10, r12
    r10 = v7977;

    // 0x141fe36c4: add r10, rcx
    r10 = v7985;

    // 0x141fe36c7: mov r9, qword ptr [rbp - 0x148]
    r9 = v3341;

    // 0x141fe36ce: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4385;

    // 0x141fe36d2: sub r9, rcx
    r9 = v7997;

    // 0x141fe36d5: imul r9, r12
    r9 = v8001;

    // 0x141fe36d9: add r9, rcx
    r9 = v8009;

    // 0x141fe36dc: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3354;

    // 0x141fe36e3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4415;

    // 0x141fe36ea: sub r8, rcx
    r8 = v8021;

    // 0x141fe36ed: imul r8, r12
    r8 = v8025;

    // 0x141fe36f1: add r8, rcx
    r8 = v8033;

    // 0x141fe36f4: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3367;

    // 0x141fe36fb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4572;

    // 0x141fe36ff: sub rdi, rsi
    rdi = v8045;

    // 0x141fe3702: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4907;

    // 0x141fe3709: or rdx, qword ptr [rbp - 0x80]
    rdx = v4827;

    // 0x141fe3717: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6953;

    // 0x141fe3723: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2673;

    // 0x141fe3731: mov r11, qword ptr [rbp - 0xb0]
    r11 = v7434;

    // 0x141fe373c: mov r11, qword ptr [rbp - 0x70]
    r11 = v7525;

    // 0x141fe3744: mov r11, qword ptr [rbp - 0xb8]
    r11 = v7560;

    // 0x141fe374f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7682;

    // 0x141fe375a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7805;

    // 0x141fe3795: or rax, r15
    rax = v7300;

    // 0x141fe379c: add rax, rsi
    rax = v8047;

    // 0x141fe37b7: mov r9, qword ptr [rbp - 0x38]
    r9 = v5765;

    // 0x141fe37bb: imul rax, r9
    rax = v8266;

    // 0x141fe37bf: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5836;

    // 0x141fe37e0: add rdi, rsi
    rdi = v8300;

    // 0x141fe37e3: mov r15, qword ptr [rbp - 0x10]
    r15 = v5858;

    // 0x141fe37e7: imul rcx, r15
    rcx = v8292;

    // 0x141fe37ef: sub rbx, r8
    rbx = t91;

    // 0x141fe37f5: mov r10, r8
    r10 = v8326;

    // 0x141fe37f8: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3224;

    // 0x141fe3805: mov r14, qword ptr [rbp - 0x28]
    r14 = v7654;

    // 0x141fe380d: sub r8, rdi
    r8 = v8326;

    // 0x141fe3822: sub rbx, rdi
    rbx = v8318;

    // 0x141fe3825: sub rbx, r10
    rbx = v8382;

    // 0x141fe3832: add r8, rbx
    r8 = t92;

    // 0x141fe3843: add rax, rdi
    rax = v8420;

    // 0x141fe3846: add rax, r10
    rax = v8428;

    // 0x141fe3856: add rcx, r8
    rcx = v8446;

    // 0x141fe3898: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3302;

    // 0x141fe38af: add rcx, rax
    rcx = v8529;

    // 0x141fe38c3: imul rax, r9
    rax = v8556;

    // 0x141fe38d1: imul rcx, r9
    rcx = v8562;

    // 0x141fe38e2: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8570;

    // 0x141fe38f8: imul rdi, r15
    rdi = v8592;

    // 0x141fe3910: sub rcx, r8
    rcx = v8598;

    // 0x141fe3927: add rax, r8
    rax = v8656;

    // 0x141fe392a: add rax, rcx
    rax = v8664;

    // 0x141fe393d: mov r12, rdx
    r12 = v8072;

    // 0x141fe3947: pop rbp
    rbp = v2057;

    // 0x141fe2633: mov rbp, rsp
    rbp = v8713;

    // 0x141fe263d: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v8148;

    // 0x141fe2649: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141fe2651: mov r11, qword ptr [r12 + 0x198]
    r11 = v8454;

    // 0x141fe265d: sub rax, rcx
    rax = t93;

    // 0x141fe2688: mov rdx, rsi
    rdx = v8793;

    // 0x141fe268b: imul rdx, rax
    rdx = v8754;

    // 0x141fe26b4: mov r15, r8
    r15 = v8843;

    // 0x141fe26e1: mov r14, rdi
    r14 = v8862;

    // 0x141fe26e4: mov r10, rdi
    r10 = v8862;

    // 0x141fe270c: mov r13, r10
    r13 = v8897;

    // 0x141fe2732: sub rsi, rcx
    rsi = t94;

    // 0x141fe2735: add rsi, rdi
    rsi = v9010;

    // 0x141fe2738: add rcx, rdx
    rcx = t95;

    // 0x141fe273b: sub rsi, rdx
    rsi = t96;

    // 0x141fe273e: imul rsi, r15
    rsi = v9034;

    // 0x141fe2742: add rcx, rsi
    rcx = t97;

    // 0x141fe275d: sub rax, rdx
    rax = t98;

    // 0x141fe2760: sub rax, rsi
    rax = t99;

    // 0x141fe2770: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v7941;

    // 0x141fe277f: sub rdx, rdi
    rdx = v9102;

    // 0x141fe279b: add rsi, rdi
    rsi = v9109;

    // 0x141fe279e: mov rdx, qword ptr [r12]
    rdx = v8070;

    // 0x141fe27a9: mov rdx, qword ptr [r12 + 8]
    rdx = v7330;

    // 0x141fe27b5: mov rdx, qword ptr [r12 + 0x30]
    rdx = v8096;

    // 0x141fe27c1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v8109;

    // 0x141fe27ca: mov rdx, qword ptr [r12 + 0x50]
    rdx = v8122;

    // 0x141fe27d6: mov rdx, qword ptr [r12 + 0x88]
    rdx = v8135;

    // 0x141fe27e2: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141fe27f1: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v7965;

    // 0x141fe2800: mov rdx, qword ptr [r12 + 0x120]
    rdx = v7989;

    // 0x141fe280f: mov rdx, qword ptr [r12 + 0x150]
    rdx = v8013;

    // 0x141fe281e: mov rdx, qword ptr [r12 + 0x158]
    rdx = v8037;

    // 0x141fe282d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8245;

    // 0x141fe2864: mov rsi, r13
    rsi = v8967;

    // 0x141fe287f: or rdx, rax
    rdx = v9417;

    // 0x141fe2890: mov rcx, rdi
    rcx = v9451;

    // 0x141fe289d: mov r11, rax
    r11 = v9463;

    // 0x141fe28ad: mov r15, r10
    r15 = v8897;

    // 0x141fe28bf: mov rdx, rax
    rdx = v9512;

    // 0x141fe28d6: mov r10, rsi
    r10 = v9394;

    // 0x141fe28ed: or r13, rax
    r13 = v9567;

    // 0x141fe28f7: mov rsi, r11
    rsi = v9469;

    // 0x141fe2933: or r11, rax
    r11 = v9687;

    // 0x141fe293a: mov rax, r8
    rax = v9701;

    // 0x141fe2984: or r9, rax
    r9 = v9807;

    // 0x141fe299a: mov rdi, r15
    rdi = v9486;

    // 0x141fe29b0: mov rdx, rax
    rdx = v9874;

    // 0x141fe29c7: mov rdx, r10
    rdx = v9554;

    // 0x141fe29e2: or r8, rax
    r8 = v9940;

    // 0x141fe29f4: mov r10, rdi
    r10 = v9846;

    // 0x141fe2a35: or rdi, rax
    rdi = v10077;

    // 0x141fe2a60: mov rcx, rsi
    rcx = v10144;

    // 0x141fe2a8c: or rax, rcx
    rax = v10197;

    // 0x141fe2a93: mov rdx, r10
    rdx = v10211;

    // 0x141fe2aac: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8735;

    // 0x141fe2ac3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9846;

    // 0x141fe2ad1: imul rcx, qword ptr [rbp - 0x28]
    rcx = v10256;

    // 0x141fe2aee: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9424;

    // 0x141fe2af2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9465;

    // 0x141fe2afe: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9589;

    // 0x141fe2b0d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9713;

    // 0x141fe2b1f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9829;

    // 0x141fe2b52: mov rax, qword ptr [rbp - 0x38]
    rax = v9554;

    // 0x141fe2b73: add r10, rax
    r10 = v10455;

    // 0x141fe2b79: mov r12, qword ptr [rbp - 0x30]
    r12 = v8843;

    // 0x141fe2b7d: imul r10, r12
    r10 = v10471;

    // 0x141fe2ba2: mov r13, qword ptr [rbp - 0x68]
    r13 = v8750;

    // 0x141fe2bb0: mov r15, qword ptr [rbp - 0x40]
    r15 = v8735;

    // 0x141fe2bd1: mov r8, rdi
    r8 = v10515;

    // 0x141fe2bd4: xor r8, rsi
    r8 = v10558;

    // 0x141fe2bdb: mov rcx, r8
    rcx = v10569;

    // 0x141fe2be2: mov r14, r8
    r14 = v10569;

    // 0x141fe2bf9: mov r10, rdi
    r10 = v10515;

    // 0x141fe2bfc: xor r10, r9
    r10 = v10605;

    // 0x141fe2c03: mov rcx, r10
    rcx = v10616;

    // 0x141fe2c0a: mov r8, r10
    r8 = v10616;

    // 0x141fe2c2c: mov r9, rdi
    r9 = v10515;

    // 0x141fe2c33: xor r9, rsi
    r9 = v10667;

    // 0x141fe2c3a: mov rcx, r9
    rcx = v10689;

    // 0x141fe2c41: mov r10, r9
    r10 = v10689;

    // 0x141fe2c7e: or r8, rcx
    r8 = v10720;

    // 0x141fe2c92: mov r9, rdi
    r9 = v10515;

    // 0x141fe2c95: xor r9, r8
    r9 = v10790;

    // 0x141fe2c9c: mov rcx, r9
    rcx = v10801;

    // 0x141fe2ca3: mov r10, r9
    r10 = v10801;

    // 0x141fe2cd5: mov rdi, rcx
    rdi = v10872;

    // 0x141fe2cec: imul rdx, rdi
    rdx = v10550;

    // 0x141fe2cf3: mov r8, qword ptr [rbp - 0x28]
    r8 = v8793;

    // 0x141fe2cf7: imul rcx, r8
    rcx = v10914;

    // 0x141fe2d08: mov rdi, rax
    rdi = v10946;

    // 0x141fe2d1e: imul rax, r12
    rax = v10958;

    // 0x141fe2d32: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9245;

    // 0x141fe2d39: mov r11, qword ptr [rbp - 0x70]
    r11 = v9206;

    // 0x141fe2d50: imul rax, r8
    rax = v11025;

    // 0x141fe2d54: mov r12, r8
    r12 = v10922;

    // 0x141fe2d72: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9109;

    // 0x141fe2d79: mov rsi, rdx
    rsi = v11062;

    // 0x141fe2d7c: xor rsi, rax
    rsi = v11060;

    // 0x141fe2d83: mov rcx, rsi
    rcx = v11073;

    // 0x141fe2d8a: mov r10, rsi
    r10 = v11073;

    // 0x141fe2d9e: mov r9, rdx
    r9 = v11062;

    // 0x141fe2da1: mov rdi, rdx
    rdi = v11062;

    // 0x141fe2da4: xor r9, r8
    r9 = v11102;

    // 0x141fe2dab: mov rcx, r9
    rcx = v11115;

    // 0x141fe2db2: mov rdx, r9
    rdx = v11115;

    // 0x141fe2dd4: mov r8, rdi
    r8 = v11106;

    // 0x141fe2dd7: xor r8, rsi
    r8 = v11166;

    // 0x141fe2dde: mov rcx, r8
    rcx = v11177;

    // 0x141fe2de5: mov rax, r8
    rax = v11177;

    // 0x141fe2e03: mov r8, rdi
    r8 = v11106;

    // 0x141fe2e06: mov rbx, rdi
    rbx = v11106;

    // 0x141fe2e09: xor r8, rsi
    r8 = v11224;

    // 0x141fe2e10: mov rcx, r8
    rcx = v11237;

    // 0x141fe2e17: mov r9, r8
    r9 = v11237;

    // 0x141fe2e5e: or r8, rcx
    r8 = v11268;

    // 0x141fe2e6f: mov r9, rbx
    r9 = v11228;

    // 0x141fe2e72: xor r9, r8
    r9 = v11346;

    // 0x141fe2e79: mov rcx, r9
    rcx = v11357;

    // 0x141fe2e80: mov r10, r9
    r10 = v11357;

    // 0x141fe2eb2: mov rax, r11
    rax = v11005;

    // 0x141fe2eb5: mov r9, r11
    r9 = v11005;

    // 0x141fe2ebf: mov rcx, r9
    rcx = v11443;

    // 0x141fe2ec6: mov rsi, r9
    rsi = v11443;

    // 0x141fe2ee1: mov rcx, r11
    rcx = v11481;

    // 0x141fe2ee8: mov rbx, r11
    rbx = v11481;

    // 0x141fe2f1a: mov r10, rax
    r10 = v11432;

    // 0x141fe2f24: mov rcx, r10
    rcx = v11559;

    // 0x141fe2f2b: mov r11, r10
    r11 = v11559;

    // 0x141fe2f65: mov rcx, rax
    rcx = v11640;

    // 0x141fe2f6c: mov r10, rax
    r10 = v11640;

    // 0x141fe2f99: mov r8, rcx
    r8 = v11708;

    // 0x141fe2faa: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10515;

    // 0x141fe2fae: xor rsi, rdx
    rsi = v11728;

    // 0x141fe2fb5: mov rcx, rsi
    rcx = v11739;

    // 0x141fe2fbc: mov r9, rsi
    r9 = v11739;

    // 0x141fe2fd0: mov rdx, r9
    rdx = v11779;

    // 0x141fe2fda: mov r9, qword ptr [rbp - 0x10]
    r9 = v10872;

    // 0x141fe2fe8: imul rdi, r8
    rdi = v11322;

    // 0x141fe3003: imul rsi, rcx
    rsi = v11834;

    // 0x141fe300a: mov rax, rdx
    rax = v11786;

    // 0x141fe3027: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10328;

    // 0x141fe302b: mov r8, rdi
    r8 = v11889;

    // 0x141fe302e: xor r8, rax
    r8 = v11887;

    // 0x141fe3035: mov rcx, r8
    rcx = v11900;

    // 0x141fe303c: mov rdx, r8
    rdx = v11900;

    // 0x141fe3046: imul r10, r9
    r10 = v11879;

    // 0x141fe305e: mov r8, rdi
    r8 = v11889;

    // 0x141fe3061: xor r8, rsi
    r8 = v11952;

    // 0x141fe3068: mov rcx, r8
    rcx = v11963;

    // 0x141fe306f: mov rax, r8
    rax = v11963;

    // 0x141fe308d: mov r8, rdi
    r8 = v11889;

    // 0x141fe3090: xor r8, rsi
    r8 = v12010;

    // 0x141fe3097: mov rcx, r8
    rcx = v12021;

    // 0x141fe309e: mov r9, r8
    r9 = v12021;

    // 0x141fe30b5: mov rdx, rcx
    rdx = v12052;

    // 0x141fe30e0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8843;

    // 0x141fe30fb: imul r9, rcx
    r9 = v12123;

    // 0x141fe30ff: mov rcx, rdx
    rcx = v12059;

    // 0x141fe3115: mov r8, rdi
    r8 = v11889;

    // 0x141fe3118: mov rbx, rdi
    rbx = v11889;

    // 0x141fe311b: xor r8, rsi
    r8 = v12166;

    // 0x141fe3122: mov rcx, r8
    rcx = v12179;

    // 0x141fe3129: mov r11, r8
    r11 = v12179;

    // 0x141fe3156: mov rdi, rcx
    rdi = v12253;

    // 0x141fe3163: mov r8, rbx
    r8 = v12170;

    // 0x141fe3166: xor r8, rsi
    r8 = v12257;

    // 0x141fe316d: mov rcx, r8
    rcx = v12268;

    // 0x141fe3174: mov r11, r8
    r11 = v12268;

    // 0x141fe3183: mov r15, rdi
    r15 = v12299;

    // 0x141fe319b: mov rdx, r11
    rdx = v12330;

    // 0x141fe31ae: mov rax, qword ptr [rbp - 0xc0]
    rax = v9297;

    // 0x141fe31b5: mov r8, rax
    r8 = v12368;

    // 0x141fe31b8: xor r8, rsi
    r8 = t100;

    // 0x141fe31bb: imul r8, rsi
    r8 = t101;

    // 0x141fe31bf: mov rcx, r8
    rcx = v12379;

    // 0x141fe31c2: shr rcx, 0x3c
    rcx = t102;

    // 0x141fe31c6: mov rdi, r8
    rdi = v12379;

    // 0x141fe31c9: shr rdi, 0x20
    rdi = t103;

    // 0x141fe31cd: shr rdi, cl
    rdi = t104;

    // 0x141fe31dd: xor rdi, r8
    rdi = t105;

    // 0x141fe31e0: imul rdi, rsi
    rdi = t106;

    // 0x141fe31ee: mov rsi, rax
    rsi = v12368;

    // 0x141fe31f1: mov r12, rax
    r12 = v12368;

    // 0x141fe31f4: xor rsi, rdx
    rsi = t107;

    // 0x141fe31f7: imul rsi, rdx
    rsi = t108;

    // 0x141fe31fb: mov rcx, rsi
    rcx = v12442;

    // 0x141fe31fe: shr rcx, 0x3c
    rcx = t109;

    // 0x141fe3202: mov r8, rsi
    r8 = v12442;

    // 0x141fe3205: shr r8, 0x20
    r8 = t110;

    // 0x141fe3209: shr r8, cl
    r8 = t111;

    // 0x141fe320c: xor r8, rsi
    r8 = t112;

    // 0x141fe320f: imul r8, rdx
    r8 = t113;

    // 0x141fe3213: xor r8, rdi
    r8 = t114;

    // 0x141fe3220: xor rsi, r8
    rsi = t115;

    // 0x141fe322d: mov r8, rax
    r8 = v12368;

    // 0x141fe3230: xor r8, rdx
    r8 = t116;

    // 0x141fe3233: imul r8, rdx
    r8 = t117;

    // 0x141fe3237: mov rcx, r8
    rcx = v12509;

    // 0x141fe323a: shr rcx, 0x3c
    rcx = t118;

    // 0x141fe323e: mov rbx, r8
    rbx = v12509;

    // 0x141fe3241: shr rbx, 0x20
    rbx = t119;

    // 0x141fe3245: shr rbx, cl
    rbx = t120;

    // 0x141fe3248: xor rbx, r8
    rbx = t121;

    // 0x141fe324b: imul rbx, rdx
    rbx = t122;

    // 0x141fe324f: xor rbx, rdi
    rbx = t123;

    // 0x141fe325c: xor rcx, rbx
    rcx = t124;

    // 0x141fe3263: mov rax, r13
    rax = v10519;

    // 0x141fe326d: mov rax, qword ptr [rbp - 0x60]
    rax = v9082;

    // 0x141fe3274: lea r14, [r9 + r11]
    r14 = v12144;

    // 0x141fe3294: or rcx, rsi
    rcx = t125;

    // 0x141fe3297: sete sil
    rsi = t126;

    // 0x141fe329b: and sil, al
    rsi = t127;

    // 0x141fe32a8: mov rbx, r12
    rbx = v12433;

    // 0x141fe32ab: mov rdx, r12
    rdx = v12433;

    // 0x141fe32ae: xor rdx, r15
    rdx = t128;

    // 0x141fe32b1: imul rdx, r15
    rdx = t129;

    // 0x141fe32b5: mov rcx, rdx
    rcx = v12655;

    // 0x141fe32b8: shr rcx, 0x3c
    rcx = t130;

    // 0x141fe32bc: mov rax, rdx
    rax = v12655;

    // 0x141fe32bf: shr rax, 0x20
    rax = t131;

    // 0x141fe32c3: shr rax, cl
    rax = t132;

    // 0x141fe32c6: xor rax, rdx
    rax = t133;

    // 0x141fe32c9: imul rax, r15
    rax = t134;

    // 0x141fe32cd: xor rax, rdi
    rax = t135;

    // 0x141fe32e0: sete r12b
    r12 = t136;

    // 0x141fe32f5: mov rdx, rbx
    rdx = v12644;

    // 0x141fe32f8: xor rdx, rax
    rdx = t137;

    // 0x141fe32fb: imul rdx, rax
    rdx = t138;

    // 0x141fe32ff: mov rcx, rdx
    rcx = v12741;

    // 0x141fe3302: shr rcx, 0x3c
    rcx = t139;

    // 0x141fe3306: mov rbx, rdx
    rbx = v12741;

    // 0x141fe3309: shr rbx, 0x20
    rbx = t140;

    // 0x141fe330d: shr rbx, cl
    rbx = t141;

    // 0x141fe3310: xor rbx, rdx
    rbx = t142;

    // 0x141fe3313: imul rbx, rax
    rbx = t143;

    // 0x141fe3317: xor rbx, rdi
    rbx = t144;

    // 0x141fe331a: mov rax, rbx
    rax = v12781;

    // 0x141fe331d: sub rax, r10
    rax = t145;

    // 0x141fe3320: sub rax, r9
    rax = t146;

    // 0x141fe3323: sub rax, r11
    rax = v12798;

    // 0x141fe3326: sub rax, r8
    rax = v12806;

    // 0x141fe3333: add rdx, rax
    rdx = t147;

    // 0x141fe333d: add r14, r8
    r14 = v12832;

    // 0x141fe3340: mov rsi, r14
    rsi = v12840;

    // 0x141fe334d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v9109;

    // 0x141fe3354: mov r8, r9
    r8 = v12852;

    // 0x141fe3357: xor r8, rdi
    r8 = v12850;

    // 0x141fe335e: mov rcx, r8
    rcx = v12863;

    // 0x141fe3365: mov rax, r8
    rax = v12863;

    // 0x141fe336c: shr rax, cl
    rax = v12878;

    // 0x141fe3373: add rsi, rdx
    rsi = v12848;

    // 0x141fe338b: mov rdi, r9
    rdi = v12852;

    // 0x141fe338e: xor rdi, rdx
    rdi = v12926;

    // 0x141fe3395: mov rcx, rdi
    rcx = v12937;

    // 0x141fe339c: mov r8, rdi
    r8 = v12937;

    // 0x141fe33cb: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9180;

    // 0x141fe33d2: sub rdx, r14
    rdx = t148;

    // 0x141fe33df: add rcx, rdx
    rcx = t149;

    // 0x141fe33ec: mov r10, qword ptr [rbp - 0x78]
    r10 = v9232;

    // 0x141fe33f0: and rax, r10
    rax = t150;

    // 0x141fe33f3: add rax, rax
    rax = t151;

    // 0x141fe3400: add rdx, r10
    rdx = t152;

    // 0x141fe3403: mov rdi, rdx
    rdi = v13040;

    // 0x141fe3406: sub rdx, rax
    rdx = t153;

    // 0x141fe3409: imul rcx, qword ptr [rbp - 0x38]
    rcx = v13011;

    // 0x141fe3418: mov r9, r10
    r9 = v13021;

    // 0x141fe341b: and r9, r8
    r9 = t154;

    // 0x141fe341e: and rdi, r8
    rdi = t155;

    // 0x141fe3421: mov rax, r10
    rax = v13021;

    // 0x141fe3424: shr rax, 0x23
    rax = t156;

    // 0x141fe3428: shr r10, 0x22
    r10 = t157;

    // 0x141fe342c: and r10d, 0x1468da3d
    r10 = t158;

    // 0x141fe3436: adc eax, 0
    rax = t159;

    // 0x141fe3439: and rdx, r8
    rdx = t160;

    // 0x141fe343f: sbb eax, r10d
    rax = t161;

    // 0x141fe3442: add eax, 0xa346d1e
    rax = t162;

    // 0x141fe3447: shl rax, 0x23
    rax = t163;

    // 0x141fe344b: or rax, rdx
    rax = t164;

    // 0x141fe344e: mov r11, rax
    r11 = v13161;

    // 0x141fe3451: mov rdx, r14
    rdx = v12999;

    // 0x141fe3454: sub r11, r14
    r11 = t165;

    // 0x141fe3457: sub r11, rcx
    r11 = t166;

    // 0x141fe345a: imul r11, qword ptr [rbp - 0x20]
    r11 = v13180;

    // 0x141fe345f: add r11, rcx
    r11 = t167;

    // 0x141fe3462: add rdx, r11
    rdx = t168;

    // 0x141fe3465: mov rcx, rdx
    rcx = v13200;

    // 0x141fe3468: mov r14, qword ptr [rbp - 0x48]
    r14 = v12609;

    // 0x141fe346c: mov r15, r14
    r15 = v13210;

    // 0x141fe346f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12131;

    // 0x141fe3473: or r15, rsi
    r15 = v13214;

    // 0x141fe347d: or r15, r12
    r15 = v13216;

    // 0x141fe3480: mov r10, qword ptr [rbp - 0x30]
    r10 = v12299;

    // 0x141fe3484: or r15, r10
    r15 = v13234;

    // 0x141fe3487: mov rdx, r15
    rdx = v13243;

    // 0x141fe348a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11801;

    // 0x141fe3491: neg r11
    r11 = t169;

    // 0x141fe3494: imul r11, rdx
    r11 = v13261;

    // 0x141fe3498: add r11, rcx
    r11 = t170;

    // 0x141fe349b: mov rdx, rdi
    rdx = v13252;

    // 0x141fe349e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9193;

    // 0x141fe34a5: imul rdx, rcx
    rdx = v13283;

    // 0x141fe34b3: imul rdi, rdx
    rdi = t171;

    // 0x141fe34c1: imul rdx, r8
    rdx = t172;

    // 0x141fe34c5: add rdx, rcx
    rdx = t173;

    // 0x141fe34d2: imul r9, rcx
    r9 = t174;

    // 0x141fe34d6: imul rcx, r8
    rcx = t175;

    // 0x141fe34da: add r9, rdi
    r9 = t176;

    // 0x141fe34dd: add rcx, rdi
    rcx = t177;

    // 0x141fe34e0: or rsi, r10
    rsi = v13214;

    // 0x141fe34e3: imul r9, rsi
    r9 = v13319;

    // 0x141fe34e7: mov r10, rsi
    r10 = v13335;

    // 0x141fe34ea: add rdx, r9
    rdx = t178;

    // 0x141fe34ed: sub rcx, r9
    rcx = t179;

    // 0x141fe34f0: or r12, r14
    r12 = v13210;

    // 0x141fe34f7: mov r14, r12
    r14 = v13364;

    // 0x141fe34fa: add rcx, rdx
    rcx = v13348;

    // 0x141fe3504: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v12235;

    // 0x141fe3512: mov r8, qword ptr [rbp - 0x110]
    r8 = v10386;

    // 0x141fe3519: mov r9, qword ptr [rbp - 0x70]
    r9 = v9206;

    // 0x141fe351d: sub r9, r8
    r9 = v13407;

    // 0x141fe3523: mov cl, byte ptr [rbp - 1]
    rcx = t180;

    // 0x141fe352f: setne dil
    rdi = t181;

    // 0x141fe3533: or dil, cl
    rdi = t181;

    // 0x141fe3536: and dil, dl
    rdi = t182;

    // 0x141fe353d: or r12, r14
    r12 = v13375;

    // 0x141fe3540: mov rdi, r14
    rdi = v13375;

    // 0x141fe3543: mov rcx, r9
    rcx = v13409;

    // 0x141fe354a: add rcx, r8
    rcx = v13405;

    // 0x141fe3551: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9219;

    // 0x141fe3558: mov rdx, qword ptr [rbp - 0x118]
    rdx = v10412;

    // 0x141fe355f: sub rcx, rdx
    rcx = v13487;

    // 0x141fe3566: add rcx, rdx
    rcx = v13489;

    // 0x141fe357e: mov r14, qword ptr [rbp - 0x10]
    r14 = v11801;

    // 0x141fe3582: or rdx, r14
    rdx = v13540;

    // 0x141fe3585: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9232;

    // 0x141fe3589: sub rcx, rax
    rcx = t183;

    // 0x141fe358c: imul rdx, rcx
    rdx = v13551;

    // 0x141fe3590: mov rsi, qword ptr [rbp - 0x128]
    rsi = v10373;

    // 0x141fe3597: sub rsi, rax
    rsi = t184;

    // 0x141fe359a: add rax, rdx
    rax = t185;

    // 0x141fe359d: sub rsi, rdx
    rsi = t186;

    // 0x141fe35a0: sub rcx, rdx
    rcx = t187;

    // 0x141fe35a3: mov r8, r10
    r8 = v13346;

    // 0x141fe35a6: imul rsi, r10
    rsi = v13581;

    // 0x141fe35aa: add rax, rsi
    rax = t188;

    // 0x141fe35ad: sub rcx, rsi
    rcx = t189;

    // 0x141fe35b0: mov rsi, rdi
    rsi = v13460;

    // 0x141fe35b7: add rcx, rax
    rcx = v13603;

    // 0x141fe35be: mov rax, r14
    rax = v13540;

    // 0x141fe35c1: mov r9, r14
    r9 = v13540;

    // 0x141fe35c4: mov r10, qword ptr [rbp - 0x40]
    r10 = v8735;

    // 0x141fe35c8: imul rax, r10
    rax = v13648;

    // 0x141fe3603: imul rcx, r8
    rcx = v13684;

    // 0x141fe3607: mov r14, r8
    r14 = v13597;

    // 0x141fe361f: add r10, rax
    r10 = v13717;

    // 0x141fe3634: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9109;

    // 0x141fe363b: sub rax, rcx
    rax = v13769;

    // 0x141fe364b: imul rdx, qword ptr [rbp - 0x20]
    rdx = v13788;

    // 0x141fe366c: lea r8, [rdx + rcx]
    r8 = v13796;

    // 0x141fe3676: mov rdx, r9
    rdx = v13646;

    // 0x141fe3679: imul rdx, rax
    rdx = v13814;

    // 0x141fe368a: add r8, rdi
    r8 = v13860;

    // 0x141fe368d: sub rax, rdi
    rax = v13852;

    // 0x141fe3694: add rax, r8
    rax = v13864;

    // 0x141fe3697: mov r14, qword ptr [rbp - 0x138]
    r14 = v9258;

    // 0x141fe369e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10399;

    // 0x141fe36a5: sub r14, rcx
    r14 = v13892;

    // 0x141fe36ac: add r14, rcx
    r14 = v13894;

    // 0x141fe36af: mov r10, qword ptr [rbp - 0x140]
    r10 = v9271;

    // 0x141fe36b6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10343;

    // 0x141fe36bd: sub r10, rcx
    r10 = v13916;

    // 0x141fe36c4: add r10, rcx
    r10 = v13918;

    // 0x141fe36c7: mov r9, qword ptr [rbp - 0x148]
    r9 = v9284;

    // 0x141fe36ce: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10328;

    // 0x141fe36d2: sub r9, rcx
    r9 = v13940;

    // 0x141fe36d9: add r9, rcx
    r9 = v13942;

    // 0x141fe36dc: mov r8, qword ptr [rbp - 0xc0]
    r8 = v9297;

    // 0x141fe36e3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10358;

    // 0x141fe36ea: sub r8, rcx
    r8 = v13964;

    // 0x141fe36f1: add r8, rcx
    r8 = v13966;

    // 0x141fe36f4: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9310;

    // 0x141fe36fb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10515;

    // 0x141fe36ff: sub rdi, rsi
    rdi = v13988;

    // 0x141fe3702: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10850;

    // 0x141fe3709: or rdx, qword ptr [rbp - 0x80]
    rdx = v10770;

    // 0x141fe3717: mov rdx, qword ptr [rbp - 0x60]
    rdx = v12896;

    // 0x141fe3723: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8698;

    // 0x141fe3731: mov r11, qword ptr [rbp - 0xb0]
    r11 = v13377;

    // 0x141fe373c: mov r11, qword ptr [rbp - 0x70]
    r11 = v13468;

    // 0x141fe3744: mov r11, qword ptr [rbp - 0xb8]
    r11 = v13503;

    // 0x141fe374f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v13625;

    // 0x141fe375a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13748;

    // 0x141fe3795: or rax, r15
    rax = v13243;

    // 0x141fe379c: add rax, rsi
    rax = v13990;

    // 0x141fe37b7: mov r9, qword ptr [rbp - 0x38]
    r9 = v11708;

    // 0x141fe37bb: imul rax, r9
    rax = v14209;

    // 0x141fe37bf: mov rdi, qword ptr [rbp - 0x100]
    rdi = v11779;

    // 0x141fe37e0: add rdi, rsi
    rdi = v14243;

    // 0x141fe37e3: mov r15, qword ptr [rbp - 0x10]
    r15 = v11801;

    // 0x141fe37e7: imul rcx, r15
    rcx = v14235;

    // 0x141fe37ef: sub rbx, r8
    rbx = t190;

    // 0x141fe37f5: mov r10, r8
    r10 = v14269;

    // 0x141fe37f8: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9167;

    // 0x141fe3805: mov r14, qword ptr [rbp - 0x28]
    r14 = v13597;

    // 0x141fe3809: imul rdi, r14
    rdi = v14289;

    // 0x141fe3822: sub rbx, rdi
    rbx = t191;

    // 0x141fe3825: sub rbx, r10
    rbx = v14325;

    // 0x141fe3832: add r8, rbx
    r8 = t192;

    // 0x141fe3846: add rax, r10
    rax = v14371;

    // 0x141fe3856: add rcx, r8
    rcx = v14351;

    // 0x141fe3898: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9245;

    // 0x141fe38af: add rcx, rax
    rcx = v14472;

    // 0x141fe38c3: imul rax, r9
    rax = v14499;

    // 0x141fe38d1: imul rcx, r9
    rcx = v14505;

    // 0x141fe38e2: imul rsi, qword ptr [rbp - 0x20]
    rsi = v14513;

    // 0x141fe38f8: imul rdi, r15
    rdi = v14535;

    // 0x141fe390c: imul r8, r14
    r8 = v14551;

    // 0x141fe392a: add rax, rcx
    rax = v14607;

    // 0x141fe393d: mov r12, rdx
    r12 = v14015;

    // 0x141fe3947: pop rbp
    rbp = v8708;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14427;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14480;

    // 0x14038d65a: mov rsp, r12
    rsp = v14641;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;

    // 0x14038d691: mov r12, rsp
    r12 = v15458;

    // 0x14019cae6: mov rbp, rsp
    rbp = v15550;

    // 0x14019caf0: mov rax, qword ptr [r12]
    rax = v15490;

    // 0x14019caf8: mov rax, qword ptr [r12 + 8]
    rax = v13273;

    // 0x14019cb01: mov rax, qword ptr [r12 + 0x30]
    rax = v14039;

    // 0x14019cb22: mov rcx, r12
    rcx = v15467;

    // 0x14019cb25: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v15511;

    // 0x14019cb76: mov rax, rcx
    rax = v15637;

    // 0x14019cb8f: mov rsi, qword ptr [rcx + 0x88]
    rsi = v14078;

    // 0x14019cbba: mov r13, qword ptr [rax + 0x100]
    r13 = v2055;

    // 0x14019cce6: mov rax, qword ptr [rbp - 8]
    rax = v15795;

    // 0x14019cd60: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15754;

    // 0x14019cd7b: mov r13, qword ptr [rbp - 0x58]
    r13 = v15624;

    // 0x14019cd8c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v15585;

    // 0x14019cd90: mov eax, esi
    rax = t198;

    // 0x14019cd92: and eax, r9d
    rax = t199;

    // 0x14019cd95: lea ecx, [rsi + 0x28]
    rcx = t200;

    // 0x14019cd98: and ecx, r9d
    rcx = t201;

    // 0x14019cd9b: mov rdx, rsi
    rdx = v16286;

    // 0x14019cd9e: shr rdx, 0x18
    rdx = t202;

    // 0x14019cda2: mov edi, edx
    rdi = t203;

    // 0x14019cda4: and edi, r9d
    rdi = t204;

    // 0x14019cda9: adc edx, 0
    rdx = t205;

    // 0x14019cdac: mov eax, edx
    rax = t205;

    // 0x14019cdae: shl rdx, 0x18
    rdx = t206;

    // 0x14019cdb2: or rcx, rdx
    rcx = t207;

    // 0x14019cdb5: and eax, r9d
    rax = t208;

    // 0x14019cdb8: mov rdx, rsi
    rdx = v16286;

    // 0x14019cdbb: shr rdx, 0x30
    rdx = t209;

    // 0x14019cdc1: adc dx, 0
    rdx = t210;

    // 0x14019cdc5: movzx eax, dx
    rax = t211;

    // 0x14019cdc8: shl rax, 0x30
    rax = t212;

    // 0x14019cdd6: and rcx, rdx
    rcx = t213;

    // 0x14019cdd9: sub rcx, rbx
    rcx = t214;

    // 0x14019cddc: add rcx, rax
    rcx = t215;

    // 0x14019cdf0: mov rdi, rax
    rdi = v16436;

    // 0x14019cdf3: mov rsi, rax
    rsi = v16436;

    // 0x14019cdfd: mov rcx, rdi
    rcx = v16451;

    // 0x14019ce04: mov r15, rdi
    r15 = v16451;

    // 0x14019ce18: mov r9, rsi
    r9 = v16442;

    // 0x14019ce22: mov rcx, r9
    rcx = v16491;

    // 0x14019ce29: mov r14, r9
    r14 = v16491;

    // 0x14019ce5f: mov rdx, rsi
    rdx = v16442;

    // 0x14019ce69: mov rcx, rdx
    rcx = v16580;

    // 0x14019ce70: mov rdi, rdx
    rdi = v16580;

    // 0x14019cec2: mov r9, rsi
    r9 = v16442;

    // 0x14019cecc: mov rcx, r9
    rcx = v16693;

    // 0x14019ced3: mov r14, r9
    r14 = v16693;

    // 0x14019cefe: mov rsi, rax
    rsi = v16754;

    // 0x14019cf24: mov rdx, rdi
    rdx = v16765;

    // 0x14019cf2a: add rdx, rax
    rdx = v16794;

    // 0x14019cf31: mov rax, qword ptr [rdx + rbx]
    rax = v16265;

    // 0x14019cf43: add rdx, r10
    rdx = v15676;

    // 0x14019cf7e: lea r9, [r10 + rax]
    r9 = v15676;

    // 0x14019cf94: add r10, rcx
    r10 = v15676;

    // 0x14019cfb5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v15847;

    // 0x14019cfb9: mov r13, rdx
    r13 = v16946;

    // 0x14019cfbc: xor r13, r8
    r13 = v16944;

    // 0x14019cfc3: mov rcx, r13
    rcx = v16957;

    // 0x14019cfca: mov rdi, r13
    rdi = v16957;

    // 0x14019cffa: mov r13, rdx
    r13 = v16946;

    // 0x14019cffd: mov rbx, rdx
    rbx = v16946;

    // 0x14019d000: xor r13, r8
    r13 = v17026;

    // 0x14019d007: mov rcx, r13
    rcx = v17039;

    // 0x14019d00e: mov rax, r13
    rax = v17039;

    // 0x14019d02c: xor rdx, rsi
    rdx = v17086;

    // 0x14019d033: mov rcx, rdx
    rcx = v17095;

    // 0x14019d03a: mov r13, rdx
    r13 = v17095;

    // 0x14019d041: shr r13, cl
    r13 = v17110;

    // 0x14019d065: mov rdx, rbx
    rdx = v17030;

    // 0x14019d068: xor rdx, rax
    rdx = v17152;

    // 0x14019d06f: mov rcx, rdx
    rcx = v17163;

    // 0x14019d076: mov rsi, rdx
    rsi = v17163;

    // 0x14019d0c4: mov rdx, rbx
    rdx = v17030;

    // 0x14019d0c7: xor rdx, rax
    rdx = v17263;

    // 0x14019d0ce: mov rcx, rdx
    rcx = v17274;

    // 0x14019d0d5: mov rsi, rdx
    rsi = v17274;

    // 0x14019d111: mov rsi, rax
    rsi = v17366;

    // 0x14019d122: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16442;

    // 0x14019d12d: mov rcx, rdx
    rcx = v17397;

    // 0x14019d134: mov r8, rdx
    r8 = v17397;

    // 0x14019d13e: mov r9, qword ptr [rbp - 8]
    r9 = v16761;

    // 0x14019d14f: mov rcx, r8
    rcx = v17446;

    // 0x14019d163: sub rax, rdi
    rax = v17466;

    // 0x14019d16a: add rax, rdi
    rax = v17360;

    // 0x14019d16d: sub rcx, rax
    rcx = v17453;

    // 0x14019d17d: add rax, qword ptr [rbp - 0x68]
    rax = v15572;

    // 0x14019d192: mov r11, r9
    r11 = v17428;

    // 0x14019d195: add rcx, rdx
    rcx = v17516;

    // 0x14019d19c: mov rbx, qword ptr [rbp - 0x98]
    rbx = v15598;

    // 0x14019d1a3: mov r14d, ebx
    r14 = t216;

    // 0x14019d1ab: and r14d, edx
    r14 = t217;

    // 0x14019d1b3: mov eax, ebx
    rax = t218;

    // 0x14019d1b5: and eax, esi
    rax = t219;

    // 0x14019d1b7: add eax, eax
    rax = t220;

    // 0x14019d1b9: add esi, ebx
    rsi = t221;

    // 0x14019d1bb: and esi, edx
    rsi = t222;

    // 0x14019d1bd: neg eax
    rax = t223;

    // 0x14019d1bf: add eax, ebx
    rax = t224;

    // 0x14019d1c1: add eax, 0x260af8
    rax = t225;

    // 0x14019d1c6: and eax, edx
    rax = t226;

    // 0x14019d1c8: mov rcx, rbx
    rcx = v17549;

    // 0x14019d1cb: shr rcx, 0x18
    rcx = t227;

    // 0x14019d1cf: mov edi, ecx
    rdi = t228;

    // 0x14019d1d1: and edi, edx
    rdi = t229;

    // 0x14019d1d9: mov r8, rbx
    r8 = v17549;

    // 0x14019d1dc: shr r8, 0x17
    r8 = t230;

    // 0x14019d1e0: and r8d, 0x10c6ac
    r8 = t231;

    // 0x14019d1ec: seta r9b
    r9 = t232;

    // 0x14019d1f3: adc ecx, 0xff886356
    rcx = t233;

    // 0x14019d1f9: mov edx, ecx
    rdx = t233;

    // 0x14019d1fb: sub edx, r8d
    rdx = t234;

    // 0x14019d1fe: sub edx, r9d
    rdx = t235;

    // 0x14019d201: mov esi, edx
    rsi = t235;

    // 0x14019d203: shl rdx, 0x18
    rdx = t236;

    // 0x14019d207: or rax, rdx
    rax = t237;

    // 0x14019d20a: and esi, r10d
    rsi = t238;

    // 0x14019d20d: mov r14, rbx
    r14 = v17549;

    // 0x14019d210: shr r14, 0x30
    r14 = t239;

    // 0x14019d214: mov rdx, rbx
    rdx = v17549;

    // 0x14019d217: shr rdx, 0x2f
    rdx = t240;

    // 0x14019d21b: and edx, 0x1a0df
    rdx = t241;

    // 0x14019d221: and ecx, r10d
    rcx = t242;

    // 0x14019d229: seta r10b
    r10 = t243;

    // 0x14019d231: mov r15, qword ptr [rbp - 0x18]
    r15 = v16996;

    // 0x14019d235: mov r13, qword ptr [rbp - 0x78]
    r13 = v17232;

    // 0x14019d240: or r8d, r9d
    r8 = t244;

    // 0x14019d243: sete sil
    rsi = t245;

    // 0x14019d247: and esi, r9d
    rsi = t246;

    // 0x14019d24a: or esi, r10d
    rsi = t247;

    // 0x14019d24d: add esi, edx
    rsi = t248;

    // 0x14019d251: adc r14w, 0
    r14 = t249;

    // 0x14019d256: sub r14d, esi
    r14 = t250;

    // 0x14019d259: add r14d, 0x506f
    r14 = t251;

    // 0x14019d260: shl r14, 0x30
    r14 = t252;

    // 0x14019d26e: and rax, rcx
    rax = t253;

    // 0x14019d271: or rax, r14
    rax = t254;

    // 0x14019d288: or r15, r11
    r15 = v17935;

    // 0x14019d28b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15585;

    // 0x14019d28f: sub rdx, rax
    rdx = t255;

    // 0x14019d292: imul rdx, r15
    rdx = v17962;

    // 0x14019d296: add rdx, rax
    rdx = t256;

    // 0x14019d2a7: imul rax, rbx
    rax = t257;

    // 0x14019d2af: add rax, rbx
    rax = v17549;

    // 0x14019d2b6: mov rax, qword ptr [rbp - 0x30]
    rax = v15611;

    // 0x14019d2ba: sub rax, rbx
    rax = t258;

    // 0x14019d2bd: imul rax, r15
    rax = v18024;

    // 0x14019d2c1: add rax, rbx
    rax = t259;

    // 0x14019d2c8: mov rax, qword ptr [rbp - 0x28]
    rax = v16647;

    // 0x14019d2cc: add rax, qword ptr [rbp - 0xa0]
    rax = v18055;

    // 0x14019d2d3: imul rax, r15
    rax = v18057;

    // 0x14019d2ec: mov rdi, qword ptr [rbp - 0x10]
    rdi = v16442;

    // 0x14019d2f0: mov rsi, rdi
    rsi = v18090;

    // 0x14019d2fa: mov rcx, rsi
    rcx = v18101;

    // 0x14019d301: mov rax, rsi
    rax = v18101;

    // 0x14019d312: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15741;

    // 0x14019d316: mov rsi, rdi
    rsi = v18090;

    // 0x14019d319: sub rcx, rdi
    rcx = t260;

    // 0x14019d31c: imul rcx, r15
    rcx = v18145;

    // 0x14019d320: add rcx, rdi
    rcx = t261;

    // 0x14019d338: mov rcx, rsi
    rcx = v18185;

    // 0x14019d33f: mov r9, rsi
    r9 = v18185;

    // 0x14019d378: mov rbx, qword ptr [rbp - 0x58]
    rbx = v15624;

    // 0x14019d381: mov r10, rbx
    r10 = v18262;

    // 0x14019d388: mov r11, rcx
    r11 = v18243;

    // 0x14019d3b7: mov r14, rbx
    r14 = v18262;

    // 0x14019d40c: mov r11, rbx
    r11 = v18262;

    // 0x14019d420: mov rax, qword ptr [rbp - 0xa8]
    rax = v15767;

    // 0x14019d427: sub r13, rax
    r13 = v18489;

    // 0x14019d42f: add r13, rax
    r13 = v18507;

    // 0x14019d454: add rdx, rbx
    rdx = v18262;

    // 0x14019d46c: mov rax, rcx
    rax = v18540;

    // 0x14019d49b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v15637;

    // 0x14019d4a2: mov rbx, qword ptr [rbp - 0x80]
    rbx = v17530;

    // 0x14019d4a9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v17974;

    // 0x14019d4b1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v18003;

    // 0x14019d4b9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v18036;

    // 0x14019d4c1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v18069;

    // 0x14019d4c9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v18157;

    // 0x14019d513: sub rax, r13
    rax = v18848;

    // 0x14019d516: mov r8, qword ptr [rbp - 8]
    r8 = v17528;

    // 0x14019d51e: add rax, r13
    rax = v18521;

    // 0x14019d528: mov rax, qword ptr [rbp - 0x60]
    rax = v15847;

    // 0x14019d52c: sub r11, rax
    r11 = v18479;

    // 0x14019d52f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v17366;

    // 0x14019d537: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v15782;

    // 0x14019d53e: sub rcx, rax
    rcx = v18901;

    // 0x14019d541: add rax, r11
    rax = v18897;

    // 0x14019d544: sub rcx, r11
    rcx = v18903;

    // 0x14019d54b: add rcx, rax
    rcx = v18911;

    // 0x14019d555: mov rax, qword ptr [rbp - 0xb0]
    rax = v15808;

    // 0x14019d55c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v15585;

    // 0x14019d560: sub rax, rcx
    rax = t262;

    // 0x14019d563: imul rax, r15
    rax = v18954;

    // 0x14019d567: add rax, rcx
    rax = t263;

    // 0x14019d571: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v15834;

    // 0x14019d578: mov rax, qword ptr [rbp - 0xc0]
    rax = v15821;

    // 0x14019d57f: sub rax, rdx
    rax = v18987;

    // 0x14019d586: add rax, rdx
    rax = v18985;

    // 0x14019d5d0: mov rax, rdx
    rax = v18985;

    // 0x14019d5d6: imul rax, r15
    rax = v19091;

    // 0x14019d62d: add rcx, rdx
    rcx = v19171;

    // 0x14019d634: add rax, qword ptr [rbp - 0x38]
    rax = v15754;

    // 0x14019d638: add rax, rcx
    rax = v19185;

    // 0x14019d64b: mov r12, rsi
    r12 = v18692;

    // 0x14019d655: pop rbp
    rbp = v14651;

    // 0x140437138: mov rsp, r12
    rsp = v19219;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18707;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v18720;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v18733;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v18746;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v18759;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18866;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18931;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v18966;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v19001;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19103;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140437148: ret
    rsp = 0x7fff001ff2d0;

    // 0x1403bc269: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x1403bc26e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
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
    *(uint8_t*)0x7fff001fee77 = t271;
    *(uint8_t*)0x7fff001fee76 = t272;
    *(uint8_t*)0x7fff001fee75 = t273;
    *(uint8_t*)0x7fff001fee74 = t274;
    *(uint8_t*)0x7fff001fee73 = t275;
    *(uint8_t*)0x7fff001fee72 = t276;
    *(uint8_t*)0x7fff001fee71 = t277;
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
    *(uint8_t*)0x7fff001fee97 = t278;
    *(uint8_t*)0x7fff001fee96 = t279;
    *(uint8_t*)0x7fff001fee95 = t280;
    *(uint8_t*)0x7fff001fee94 = t281;
    *(uint8_t*)0x7fff001fee93 = t282;
    *(uint8_t*)0x7fff001fee92 = t283;
    *(uint8_t*)0x7fff001fee91 = t284;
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
    *(uint8_t*)0x7fff001feecf = t285;
    *(uint8_t*)0x7fff001feece = t286;
    *(uint8_t*)0x7fff001feecd = t287;
    *(uint8_t*)0x7fff001feecc = t288;
    *(uint8_t*)0x7fff001feecb = t289;
    *(uint8_t*)0x7fff001feeca = t290;
    *(uint8_t*)0x7fff001feec9 = t291;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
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
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t313;
    *(uint8_t*)0x7fff001fef46 = t314;
    *(uint8_t*)0x7fff001fef45 = t315;
    *(uint8_t*)0x7fff001fef44 = t316;
    *(uint8_t*)0x7fff001fef43 = t317;
    *(uint8_t*)0x7fff001fef42 = t318;
    *(uint8_t*)0x7fff001fef41 = t319;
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
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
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
    *(uint8_t*)0x7fff001fef97 = t327;
    *(uint8_t*)0x7fff001fef96 = t328;
    *(uint8_t*)0x7fff001fef95 = t329;
    *(uint8_t*)0x7fff001fef94 = t330;
    *(uint8_t*)0x7fff001fef93 = t331;
    *(uint8_t*)0x7fff001fef92 = t332;
    *(uint8_t*)0x7fff001fef91 = t333;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t334;
    *(uint8_t*)0x7fff001fef9e = t335;
    *(uint8_t*)0x7fff001fef9d = t336;
    *(uint8_t*)0x7fff001fef9c = t337;
    *(uint8_t*)0x7fff001fef9b = t338;
    *(uint8_t*)0x7fff001fef9a = t339;
    *(uint8_t*)0x7fff001fef99 = t340;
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
    *(uint8_t*)0x7fff001fefb7 = t341;
    *(uint8_t*)0x7fff001fefb6 = t342;
    *(uint8_t*)0x7fff001fefb5 = t343;
    *(uint8_t*)0x7fff001fefb4 = t344;
    *(uint8_t*)0x7fff001fefb3 = t345;
    *(uint8_t*)0x7fff001fefb2 = t346;
    *(uint8_t*)0x7fff001fefb1 = t347;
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

    // 0x1403bc278: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023fdd4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023fde5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fe2632: push rbp
    *(uint8_t*)0x7fff001fee37 = t320;
    *(uint8_t*)0x7fff001fee36 = t321;
    *(uint8_t*)0x7fff001fee35 = t322;
    *(uint8_t*)0x7fff001fee34 = t323;
    *(uint8_t*)0x7fff001fee33 = t324;
    *(uint8_t*)0x7fff001fee32 = t325;
    *(uint8_t*)0x7fff001fee31 = t326;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fe2645: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x141fe266a: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x24457e69e0e83f4d;

    // 0x141fe267d: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x24457e69e0e83f4e;

    // 0x141fe2684: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2850;

    // 0x141fe2699: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xfd6e7d491730db5d;

    // 0x141fe26ad: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xfd6e7d491730db5e;

    // 0x141fe26b7: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2900;

    // 0x141fe26f6: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x78;

    // 0x141fe2713: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2752: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x141fe2756: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xb1880f77865f63f4;

    // 0x141fe2778: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3166;

    // 0x141fe2793: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3139;

    // 0x141fe27a2: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3224;

    // 0x141fe27ae: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t348;
    *(uint8_t*)0x7fff001fed96 = t349;
    *(uint8_t*)0x7fff001fed95 = t350;
    *(uint8_t*)0x7fff001fed94 = t351;
    *(uint8_t*)0x7fff001fed93 = t352;
    *(uint8_t*)0x7fff001fed92 = t353;
    *(uint8_t*)0x7fff001fed91 = t354;
    *(uint64_t*)0x7fff001fed90 = v3237;

    // 0x141fe27ba: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t355;
    *(uint8_t*)0x7fff001fed86 = t356;
    *(uint8_t*)0x7fff001fed85 = t357;
    *(uint8_t*)0x7fff001fed84 = t358;
    *(uint8_t*)0x7fff001fed83 = t359;
    *(uint8_t*)0x7fff001fed82 = t360;
    *(uint8_t*)0x7fff001fed81 = t361;
    *(uint64_t*)0x7fff001fed80 = v3250;

    // 0x141fe27c6: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3263;

    // 0x141fe27cf: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t362;
    *(uint8_t*)0x7fff001fed7e = t363;
    *(uint8_t*)0x7fff001fed7d = t364;
    *(uint8_t*)0x7fff001fed7c = t365;
    *(uint8_t*)0x7fff001fed7b = t366;
    *(uint8_t*)0x7fff001fed7a = t367;
    *(uint8_t*)0x7fff001fed79 = t368;
    *(uint64_t*)0x7fff001fed78 = v3276;

    // 0x141fe27de: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t369;
    *(uint8_t*)0x7fff001fedbe = t370;
    *(uint8_t*)0x7fff001fedbd = t371;
    *(uint8_t*)0x7fff001fedbc = t372;
    *(uint8_t*)0x7fff001fedbb = t373;
    *(uint8_t*)0x7fff001fedba = t374;
    *(uint8_t*)0x7fff001fedb9 = t375;
    *(uint64_t*)0x7fff001fedb8 = v3289;

    // 0x141fe27ea: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3302;

    // 0x141fe27f9: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t376;
    *(uint8_t*)0x7fff001fecfe = t377;
    *(uint8_t*)0x7fff001fecfd = t378;
    *(uint8_t*)0x7fff001fecfc = t379;
    *(uint8_t*)0x7fff001fecfb = t380;
    *(uint8_t*)0x7fff001fecfa = t381;
    *(uint8_t*)0x7fff001fecf9 = t382;
    *(uint64_t*)0x7fff001fecf8 = v3315;

    // 0x141fe2808: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t383;
    *(uint8_t*)0x7fff001fecf6 = t384;
    *(uint8_t*)0x7fff001fecf5 = t385;
    *(uint8_t*)0x7fff001fecf4 = t386;
    *(uint8_t*)0x7fff001fecf3 = t387;
    *(uint8_t*)0x7fff001fecf2 = t388;
    *(uint8_t*)0x7fff001fecf1 = t389;
    *(uint64_t*)0x7fff001fecf0 = v3328;

    // 0x141fe2817: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t390;
    *(uint8_t*)0x7fff001fecee = t391;
    *(uint8_t*)0x7fff001feced = t392;
    *(uint8_t*)0x7fff001fecec = t393;
    *(uint8_t*)0x7fff001feceb = t394;
    *(uint8_t*)0x7fff001fecea = t395;
    *(uint8_t*)0x7fff001fece9 = t396;
    *(uint64_t*)0x7fff001fece8 = v3341;

    // 0x141fe2826: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t397;
    *(uint8_t*)0x7fff001fed76 = t398;
    *(uint8_t*)0x7fff001fed75 = t399;
    *(uint8_t*)0x7fff001fed74 = t400;
    *(uint8_t*)0x7fff001fed73 = t401;
    *(uint8_t*)0x7fff001fed72 = t402;
    *(uint8_t*)0x7fff001fed71 = t403;
    *(uint64_t*)0x7fff001fed70 = v3354;

    // 0x141fe2835: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t404;
    *(uint8_t*)0x7fff001fece6 = t405;
    *(uint8_t*)0x7fff001fece5 = t406;
    *(uint8_t*)0x7fff001fece4 = t407;
    *(uint8_t*)0x7fff001fece3 = t408;
    *(uint8_t*)0x7fff001fece2 = t409;
    *(uint8_t*)0x7fff001fece1 = t410;
    *(uint64_t*)0x7fff001fece0 = v3367;

    // 0x141fe283c: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fee18 = v3216;

    // 0x141fe284d: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x288;

    // 0x141fe2861: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2882: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3481;

    // 0x141fe28a0: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3522;

    // 0x141fe28b5: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xe47d000;

    // 0x141fe28c9: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1212d5c6;

    // 0x141fe28fa: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3646;

    // 0x141fe290b: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x298;

    // 0x141fe2922: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2944: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3770;

    // 0x141fe2955: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x2a0;

    // 0x141fe2969: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe298e: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3886;

    // 0x141fe29a6: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xe47d000;

    // 0x141fe29ba: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1212d5c6;

    // 0x141fe29ca: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3611;

    // 0x141fe29ec: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3650;

    // 0x141fe29f7: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3903;

    // 0x141fe2a06: cmp edi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x2b0;

    // 0x141fe2a1a: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2a38: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141fe2a57: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xe47d000;

    // 0x141fe2a6a: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1212d5c6;

    // 0x141fe2ad9: cmp r10d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x2c0;

    // 0x141fe2aeb: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2afa: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4385;

    // 0x141fe2b06: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4400;

    // 0x141fe2b18: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4415;

    // 0x141fe2b2a: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v4430;

    // 0x141fe2b35: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v4443;

    // 0x141fe2b40: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4456;

    // 0x141fe2b4b: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4469;

    // 0x141fe2c2f: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4572;

    // 0x141fe2c81: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4827;

    // 0x141fe2cc4: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4907;

    // 0x141fe2cd8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4929;

    // 0x141fe2d64: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x1b;
    *(uint8_t*)0x7fff001fecd9 = 0xd;
    *(uint64_t*)0x7fff001fecd8 = v5096;

    // 0x141fe2e48: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v5359;

    // 0x141fe2ea0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2f8a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1acfdc45600ec482;

    // 0x141fe2f9c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5765;

    // 0x141fe2fd3: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v5836;

    // 0x141fe2fe1: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5858;

    // 0x141fe2fff: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5899;

    // 0x141fe30b8: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v6109;

    // 0x141fe30d6: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v6149;

    // 0x141fe30f7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6188;

    // 0x141fe314c: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v6292;

    // 0x141fe3186: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6356;

    // 0x141fe3194: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v6387;

    // 0x141fe328c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6666;

    // 0x141fe32dd: cmp rax, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x141fe3376: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6953;

    // 0x141fe342c: and r10d, 0x1468da3d
    *(bytes<0>*)<sym> = t412;

    // 0x141fe3433: cmp rdi, r9
    *(bytes<0>*)<sym> = t413;

    // 0x141fe3436: adc eax, 0
    *(bytes<0>*)<sym> = t414;

    // 0x141fe343c: cmp rdi, rdx
    *(bytes<0>*)<sym> = t415;

    // 0x141fe343f: sbb eax, r10d
    *(bytes<0>*)<sym> = t416;

    // 0x141fe3442: add eax, 0xa346d1e
    *(bytes<0>*)<sym> = t417;

    // 0x141fe3476: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v6780;

    // 0x141fe34fd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t418;
    *(uint8_t*)0x7fff001fed86 = t419;
    *(uint8_t*)0x7fff001fed85 = t420;
    *(uint8_t*)0x7fff001fed84 = t421;
    *(uint8_t*)0x7fff001fed83 = t422;
    *(uint8_t*)0x7fff001fed82 = t423;
    *(uint8_t*)0x7fff001fed81 = t424;
    *(uint64_t*)0x7fff001fed80 = v7434;

    // 0x141fe354d: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7525;

    // 0x141fe3569: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t425;
    *(uint8_t*)0x7fff001fed7e = t426;
    *(uint8_t*)0x7fff001fed7d = t427;
    *(uint8_t*)0x7fff001fed7c = t428;
    *(uint8_t*)0x7fff001fed7b = t429;
    *(uint8_t*)0x7fff001fed7a = t430;
    *(uint8_t*)0x7fff001fed79 = t431;
    *(uint64_t*)0x7fff001fed78 = v7560;

    // 0x141fe35ba: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t432;
    *(uint8_t*)0x7fff001fedbe = t433;
    *(uint8_t*)0x7fff001fedbd = t434;
    *(uint8_t*)0x7fff001fedbc = t435;
    *(uint8_t*)0x7fff001fedbb = t436;
    *(uint8_t*)0x7fff001fedba = t437;
    *(uint8_t*)0x7fff001fedb9 = t438;
    *(uint64_t*)0x7fff001fedb8 = v7682;

    // 0x141fe360a: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7654;

    // 0x141fe3618: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7676;

    // 0x141fe3622: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v7805;

    // 0x141fe372a: mov qword ptr [rdx], r12
    *(uint64_t*)0x7fff001fee40 = v8070;

    // 0x141fe372d: mov qword ptr [rdx + 8], r11
    *(uint8_t*)0x7fff001fee4f = t439;
    *(uint8_t*)0x7fff001fee4e = t440;
    *(uint8_t*)0x7fff001fee4d = t441;
    *(uint8_t*)0x7fff001fee4c = t442;
    *(uint8_t*)0x7fff001fee4b = t443;
    *(uint8_t*)0x7fff001fee4a = t444;
    *(uint8_t*)0x7fff001fee49 = t445;
    *(uint64_t*)0x7fff001fee48 = v7330;

    // 0x141fe3738: mov qword ptr [rdx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t446;
    *(uint8_t*)0x7fff001fee76 = t447;
    *(uint8_t*)0x7fff001fee75 = t448;
    *(uint8_t*)0x7fff001fee74 = t449;
    *(uint8_t*)0x7fff001fee73 = t450;
    *(uint8_t*)0x7fff001fee72 = t451;
    *(uint8_t*)0x7fff001fee71 = t452;
    *(uint64_t*)0x7fff001fee70 = v8096;

    // 0x141fe3740: mov qword ptr [rdx + 0x48], r11
    *(uint64_t*)0x7fff001fee88 = v8109;

    // 0x141fe374b: mov qword ptr [rdx + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t453;
    *(uint8_t*)0x7fff001fee96 = t454;
    *(uint8_t*)0x7fff001fee95 = t455;
    *(uint8_t*)0x7fff001fee94 = t456;
    *(uint8_t*)0x7fff001fee93 = t457;
    *(uint8_t*)0x7fff001fee92 = t458;
    *(uint8_t*)0x7fff001fee91 = t459;
    *(uint64_t*)0x7fff001fee90 = v8122;

    // 0x141fe3753: mov qword ptr [rdx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t460;
    *(uint8_t*)0x7fff001feece = t461;
    *(uint8_t*)0x7fff001feecd = t462;
    *(uint8_t*)0x7fff001feecc = t463;
    *(uint8_t*)0x7fff001feecb = t464;
    *(uint8_t*)0x7fff001feeca = t465;
    *(uint8_t*)0x7fff001feec9 = t466;
    *(uint64_t*)0x7fff001feec8 = v8135;

    // 0x141fe375e: mov qword ptr [rdx + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v8148;

    // 0x141fe3765: mov qword ptr [rdx + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7941;

    // 0x141fe376c: mov qword ptr [rdx + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t467;
    *(uint8_t*)0x7fff001fef3e = t468;
    *(uint8_t*)0x7fff001fef3d = t469;
    *(uint8_t*)0x7fff001fef3c = t470;
    *(uint8_t*)0x7fff001fef3b = t471;
    *(uint8_t*)0x7fff001fef3a = t472;
    *(uint8_t*)0x7fff001fef39 = t473;
    *(uint64_t*)0x7fff001fef38 = v7965;

    // 0x141fe3773: mov qword ptr [rdx + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t474;
    *(uint8_t*)0x7fff001fef66 = t475;
    *(uint8_t*)0x7fff001fef65 = t476;
    *(uint8_t*)0x7fff001fef64 = t477;
    *(uint8_t*)0x7fff001fef63 = t478;
    *(uint8_t*)0x7fff001fef62 = t479;
    *(uint8_t*)0x7fff001fef61 = t480;
    *(uint64_t*)0x7fff001fef60 = v7989;

    // 0x141fe377a: mov qword ptr [rdx + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t481;
    *(uint8_t*)0x7fff001fef96 = t482;
    *(uint8_t*)0x7fff001fef95 = t483;
    *(uint8_t*)0x7fff001fef94 = t484;
    *(uint8_t*)0x7fff001fef93 = t485;
    *(uint8_t*)0x7fff001fef92 = t486;
    *(uint8_t*)0x7fff001fef91 = t487;
    *(uint64_t*)0x7fff001fef90 = v8013;

    // 0x141fe3781: mov qword ptr [rdx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t488;
    *(uint8_t*)0x7fff001fef9e = t489;
    *(uint8_t*)0x7fff001fef9d = t490;
    *(uint8_t*)0x7fff001fef9c = t491;
    *(uint8_t*)0x7fff001fef9b = t492;
    *(uint8_t*)0x7fff001fef9a = t493;
    *(uint8_t*)0x7fff001fef99 = t494;
    *(uint64_t*)0x7fff001fef98 = v8037;

    // 0x141fe379f: mov qword ptr [rdx + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8245;

    // 0x141fe3859: mov qword ptr [rdx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8454;

    // 0x141fe387b: mov qword ptr [rdx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8484;

    // 0x141fe38b2: mov qword ptr [rdx + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8537;

    // 0x141fe2632: push rbp
    *(uint8_t*)0x7fff001fee37 = t495;
    *(uint8_t*)0x7fff001fee36 = t496;
    *(uint8_t*)0x7fff001fee35 = t497;
    *(uint8_t*)0x7fff001fee34 = t498;
    *(uint8_t*)0x7fff001fee33 = t499;
    *(uint8_t*)0x7fff001fee32 = t500;
    *(uint8_t*)0x7fff001fee31 = t501;
    *(uint64_t*)0x7fff001fee30 = v8708;

    // 0x141fe2645: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v8735;

    // 0x141fe266a: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x5d7949af0e74e153;

    // 0x141fe266d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141fe267d: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x5d7949af0e74e154;

    // 0x141fe2684: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8793;

    // 0x141fe2699: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x36a2488e44bd7d63;

    // 0x141fe269c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141fe26ad: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x36a2488e44bd7d64;

    // 0x141fe26b7: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8843;

    // 0x141fe26d9: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x1ff000;

    // 0x141fe26f3: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x3fff8;

    // 0x141fe26f6: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x78;

    // 0x141fe2713: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2752: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xc6;
    *(uint8_t*)0x7fff001fedce = 0x75;
    *(uint8_t*)0x7fff001fedcd = 0x1d;
    *(uint8_t*)0x7fff001fedcc = 0xf7;
    *(uint8_t*)0x7fff001fedcb = 0x52;
    *(uint8_t*)0x7fff001fedca = 0xd2;
    *(uint8_t*)0x7fff001fedc9 = 0xb8;
    *(uint64_t*)0x7fff001fedc8 = v8750;

    // 0x141fe2756: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xeabbdabcb3ec05fa;

    // 0x141fe2778: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9109;

    // 0x141fe2793: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v9082;

    // 0x141fe27a2: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xbb;
    *(uint8_t*)0x7fff001fed6e = 0x1a;
    *(uint8_t*)0x7fff001fed6d = 0x75;
    *(uint8_t*)0x7fff001fed6c = 0x32;
    *(uint8_t*)0x7fff001fed6b = 0x68;
    *(uint8_t*)0x7fff001fed6a = 0x8a;
    *(uint8_t*)0x7fff001fed69 = 0xb5;
    *(uint64_t*)0x7fff001fed68 = v9167;

    // 0x141fe27ae: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t502;
    *(uint8_t*)0x7fff001fed96 = t503;
    *(uint8_t*)0x7fff001fed95 = t504;
    *(uint8_t*)0x7fff001fed94 = t505;
    *(uint8_t*)0x7fff001fed93 = t506;
    *(uint8_t*)0x7fff001fed92 = t507;
    *(uint8_t*)0x7fff001fed91 = t508;
    *(uint64_t*)0x7fff001fed90 = v9180;

    // 0x141fe27ba: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t509;
    *(uint8_t*)0x7fff001fed86 = t510;
    *(uint8_t*)0x7fff001fed85 = t511;
    *(uint8_t*)0x7fff001fed84 = t512;
    *(uint8_t*)0x7fff001fed83 = t513;
    *(uint8_t*)0x7fff001fed82 = t514;
    *(uint8_t*)0x7fff001fed81 = t515;
    *(uint64_t*)0x7fff001fed80 = v9193;

    // 0x141fe27c6: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v9206;

    // 0x141fe27cf: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t516;
    *(uint8_t*)0x7fff001fed7e = t517;
    *(uint8_t*)0x7fff001fed7d = t518;
    *(uint8_t*)0x7fff001fed7c = t519;
    *(uint8_t*)0x7fff001fed7b = t520;
    *(uint8_t*)0x7fff001fed7a = t521;
    *(uint8_t*)0x7fff001fed79 = t522;
    *(uint64_t*)0x7fff001fed78 = v9219;

    // 0x141fe27de: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t523;
    *(uint8_t*)0x7fff001fedbe = t524;
    *(uint8_t*)0x7fff001fedbd = t525;
    *(uint8_t*)0x7fff001fedbc = t526;
    *(uint8_t*)0x7fff001fedbb = t527;
    *(uint8_t*)0x7fff001fedba = t528;
    *(uint8_t*)0x7fff001fedb9 = t529;
    *(uint64_t*)0x7fff001fedb8 = v9232;

    // 0x141fe27ea: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v9245;

    // 0x141fe27f9: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t530;
    *(uint8_t*)0x7fff001fecfe = t531;
    *(uint8_t*)0x7fff001fecfd = t532;
    *(uint8_t*)0x7fff001fecfc = t533;
    *(uint8_t*)0x7fff001fecfb = t534;
    *(uint8_t*)0x7fff001fecfa = t535;
    *(uint8_t*)0x7fff001fecf9 = t536;
    *(uint64_t*)0x7fff001fecf8 = v9258;

    // 0x141fe2808: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t537;
    *(uint8_t*)0x7fff001fecf6 = t538;
    *(uint8_t*)0x7fff001fecf5 = t539;
    *(uint8_t*)0x7fff001fecf4 = t540;
    *(uint8_t*)0x7fff001fecf3 = t541;
    *(uint8_t*)0x7fff001fecf2 = t542;
    *(uint8_t*)0x7fff001fecf1 = t543;
    *(uint64_t*)0x7fff001fecf0 = v9271;

    // 0x141fe2817: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t544;
    *(uint8_t*)0x7fff001fecee = t545;
    *(uint8_t*)0x7fff001feced = t546;
    *(uint8_t*)0x7fff001fecec = t547;
    *(uint8_t*)0x7fff001feceb = t548;
    *(uint8_t*)0x7fff001fecea = t549;
    *(uint8_t*)0x7fff001fece9 = t550;
    *(uint64_t*)0x7fff001fece8 = v9284;

    // 0x141fe2826: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t551;
    *(uint8_t*)0x7fff001fed76 = t552;
    *(uint8_t*)0x7fff001fed75 = t553;
    *(uint8_t*)0x7fff001fed74 = t554;
    *(uint8_t*)0x7fff001fed73 = t555;
    *(uint8_t*)0x7fff001fed72 = t556;
    *(uint8_t*)0x7fff001fed71 = t557;
    *(uint64_t*)0x7fff001fed70 = v9297;

    // 0x141fe2835: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9310;

    // 0x141fe283c: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001ff078 = v9159;

    // 0x141fe284d: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x288;

    // 0x141fe2861: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2882: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v9424;

    // 0x141fe28a0: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9465;

    // 0x141fe28b5: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141fe28c9: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x141fe28fa: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v9589;

    // 0x141fe290b: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x298;

    // 0x141fe2922: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2944: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v9713;

    // 0x141fe2955: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x2a0;

    // 0x141fe2969: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe298e: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v9829;

    // 0x141fe29a6: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141fe29ba: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x141fe29ca: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v9554;

    // 0x141fe29ec: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v9593;

    // 0x141fe29f7: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v9846;

    // 0x141fe2a06: cmp edi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x2b0;

    // 0x141fe2a1a: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2a38: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v8698;

    // 0x141fe2a57: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141fe2a6a: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x141fe2ad9: cmp r10d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x2c0;

    // 0x141fe2aeb: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2afa: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10328;

    // 0x141fe2b06: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10343;

    // 0x141fe2b18: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10358;

    // 0x141fe2b2a: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10373;

    // 0x141fe2b35: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10386;

    // 0x141fe2b40: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10399;

    // 0x141fe2b4b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10412;

    // 0x141fe2c2f: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10515;

    // 0x141fe2c81: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10770;

    // 0x141fe2cc4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10850;

    // 0x141fe2cd8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10872;

    // 0x141fe2d64: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fee1f = 0xc8;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xce;
    *(uint8_t*)0x7fff001fee1c = 0xbe;
    *(uint8_t*)0x7fff001fee1b = 0xae;
    *(uint8_t*)0x7fff001fee1a = 0x8e;
    *(uint8_t*)0x7fff001fee19 = 0x5f;
    *(uint64_t*)0x7fff001fee18 = v11039;

    // 0x141fe2e48: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x98;
    *(uint8_t*)0x7fff001fed2e = 0xed;
    *(uint8_t*)0x7fff001fed2d = 0x3;
    *(uint8_t*)0x7fff001fed2c = 0x70;
    *(uint8_t*)0x7fff001fed2b = 0x93;
    *(uint8_t*)0x7fff001fed2a = 0x66;
    *(uint8_t*)0x7fff001fed29 = 0x60;
    *(uint64_t*)0x7fff001fed28 = v11302;

    // 0x141fe2ea0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fe2f8a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1acfdc45600ec482;

    // 0x141fe2f9c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11708;

    // 0x141fe2fd3: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xb6;
    *(uint8_t*)0x7fff001fed36 = 0xb2;
    *(uint8_t*)0x7fff001fed35 = 0x9f;
    *(uint8_t*)0x7fff001fed34 = 0x8;
    *(uint8_t*)0x7fff001fed33 = 0x2;
    *(uint8_t*)0x7fff001fed32 = 0x8c;
    *(uint8_t*)0x7fff001fed31 = 0x76;
    *(uint64_t*)0x7fff001fed30 = v11779;

    // 0x141fe2fe1: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11801;

    // 0x141fe2fff: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11842;

    // 0x141fe30b8: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x4d;
    *(uint8_t*)0x7fff001fed46 = 0x22;
    *(uint8_t*)0x7fff001fed45 = 0xa2;
    *(uint8_t*)0x7fff001fed44 = 0x88;
    *(uint8_t*)0x7fff001fed43 = 0xc5;
    *(uint8_t*)0x7fff001fed42 = 0xaf;
    *(uint8_t*)0x7fff001fed41 = 0xfb;
    *(uint64_t*)0x7fff001fed40 = v12052;

    // 0x141fe30d6: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x5c;
    *(uint8_t*)0x7fff001fed4e = 0xd7;
    *(uint8_t*)0x7fff001fed4d = 0xa1;
    *(uint8_t*)0x7fff001fed4c = 0x7c;
    *(uint8_t*)0x7fff001fed4b = 0xc8;
    *(uint8_t*)0x7fff001fed4a = 0xcd;
    *(uint8_t*)0x7fff001fed49 = 0x9b;
    *(uint64_t*)0x7fff001fed48 = v12092;

    // 0x141fe30f7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12131;

    // 0x141fe314c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x94;
    *(uint8_t*)0x7fff001fed56 = 0x6f;
    *(uint8_t*)0x7fff001fed55 = 0x1e;
    *(uint8_t*)0x7fff001fed54 = 0x2f;
    *(uint8_t*)0x7fff001fed53 = 0x2e;
    *(uint8_t*)0x7fff001fed52 = 0xbc;
    *(uint8_t*)0x7fff001fed51 = 0xf6;
    *(uint64_t*)0x7fff001fed50 = v12235;

    // 0x141fe3186: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12299;

    // 0x141fe3194: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x4a;
    *(uint8_t*)0x7fff001fed3e = 0x89;
    *(uint8_t*)0x7fff001fed3d = 0x8a;
    *(uint8_t*)0x7fff001fed3c = 0x3a;
    *(uint8_t*)0x7fff001fed3b = 0xfb;
    *(uint8_t*)0x7fff001fed3a = 0x8a;
    *(uint8_t*)0x7fff001fed39 = 0xf;
    *(uint64_t*)0x7fff001fed38 = v12330;

    // 0x141fe328c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12609;

    // 0x141fe32dd: cmp rax, rcx
    *(bytes<0>*)<sym> = t558;

    // 0x141fe3376: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x14;
    *(uint8_t*)0x7fff001fedd6 = 0x31;
    *(uint8_t*)0x7fff001fedd5 = 0x5d;
    *(uint8_t*)0x7fff001fedd4 = 0x67;
    *(uint8_t*)0x7fff001fedd3 = 0xdc;
    *(uint8_t*)0x7fff001fedd2 = 0xd3;
    *(uint8_t*)0x7fff001fedd1 = 0x8d;
    *(uint64_t*)0x7fff001fedd0 = v12896;

    // 0x141fe342c: and r10d, 0x1468da3d
    *(bytes<0>*)<sym> = t559;

    // 0x141fe3433: cmp rdi, r9
    *(bytes<0>*)<sym> = t560;

    // 0x141fe3436: adc eax, 0
    *(bytes<0>*)<sym> = t561;

    // 0x141fe343c: cmp rdi, rdx
    *(bytes<0>*)<sym> = t562;

    // 0x141fe343f: sbb eax, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x141fe3442: add eax, 0xa346d1e
    *(bytes<0>*)<sym> = t564;

    // 0x141fe3476: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12723;

    // 0x141fe34fd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t565;
    *(uint8_t*)0x7fff001fed86 = t566;
    *(uint8_t*)0x7fff001fed85 = t567;
    *(uint8_t*)0x7fff001fed84 = t568;
    *(uint8_t*)0x7fff001fed83 = t569;
    *(uint8_t*)0x7fff001fed82 = t570;
    *(uint8_t*)0x7fff001fed81 = t571;
    *(uint64_t*)0x7fff001fed80 = v13377;

    // 0x141fe354d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13468;

    // 0x141fe3569: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13503;

    // 0x141fe35ba: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t572;
    *(uint8_t*)0x7fff001fedbe = t573;
    *(uint8_t*)0x7fff001fedbd = t574;
    *(uint8_t*)0x7fff001fedbc = t575;
    *(uint8_t*)0x7fff001fedbb = t576;
    *(uint8_t*)0x7fff001fedba = t577;
    *(uint8_t*)0x7fff001fedb9 = t578;
    *(uint64_t*)0x7fff001fedb8 = v13625;

    // 0x141fe360a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13597;

    // 0x141fe3618: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13619;

    // 0x141fe3622: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v13748;

    // 0x141fe372a: mov qword ptr [rdx], r12
    *(uint8_t*)0x7fff001fee47 = 0x32;
    *(uint8_t*)0x7fff001fee46 = 0xe5;
    *(uint8_t*)0x7fff001fee45 = 0x24;
    *(uint8_t*)0x7fff001fee44 = 0x6e;
    *(uint8_t*)0x7fff001fee43 = 0x11;
    *(uint8_t*)0x7fff001fee42 = 0x3;
    *(uint8_t*)0x7fff001fee41 = 0x42;
    *(uint64_t*)0x7fff001fee40 = v14013;

    // 0x141fe372d: mov qword ptr [rdx + 8], r11
    *(uint8_t*)0x7fff001fee4f = t579;
    *(uint8_t*)0x7fff001fee4e = t580;
    *(uint8_t*)0x7fff001fee4d = t581;
    *(uint8_t*)0x7fff001fee4c = t582;
    *(uint8_t*)0x7fff001fee4b = t583;
    *(uint8_t*)0x7fff001fee4a = t584;
    *(uint8_t*)0x7fff001fee49 = t585;
    *(uint64_t*)0x7fff001fee48 = v13273;

    // 0x141fe3738: mov qword ptr [rdx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t586;
    *(uint8_t*)0x7fff001fee76 = t587;
    *(uint8_t*)0x7fff001fee75 = t588;
    *(uint8_t*)0x7fff001fee74 = t589;
    *(uint8_t*)0x7fff001fee73 = t590;
    *(uint8_t*)0x7fff001fee72 = t591;
    *(uint8_t*)0x7fff001fee71 = t592;
    *(uint64_t*)0x7fff001fee70 = v14039;

    // 0x141fe3740: mov qword ptr [rdx + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v14052;

    // 0x141fe374b: mov qword ptr [rdx + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v14065;

    // 0x141fe3753: mov qword ptr [rdx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t593;
    *(uint8_t*)0x7fff001feece = t594;
    *(uint8_t*)0x7fff001feecd = t595;
    *(uint8_t*)0x7fff001feecc = t596;
    *(uint8_t*)0x7fff001feecb = t597;
    *(uint8_t*)0x7fff001feeca = t598;
    *(uint8_t*)0x7fff001feec9 = t599;
    *(uint64_t*)0x7fff001feec8 = v14078;

    // 0x141fe375e: mov qword ptr [rdx + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v14091;

    // 0x141fe3765: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13884;

    // 0x141fe376c: mov qword ptr [rdx + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v13908;

    // 0x141fe3773: mov qword ptr [rdx + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v13932;

    // 0x141fe377a: mov qword ptr [rdx + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v13956;

    // 0x141fe3781: mov qword ptr [rdx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v13980;

    // 0x141fe379f: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14188;

    // 0x141fe3859: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v14397;

    // 0x141fe387b: mov qword ptr [rdx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x2;
    *(uint64_t*)0x7fff001fefe0 = v14427;

    // 0x141fe38b2: mov qword ptr [rdx + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0xd1;
    *(uint64_t*)0x7fff001fefe8 = v14480;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v14655;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint8_t*)0x7fff001ff240 = 0x0;
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint128_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t600;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff217 = v2494;
    *(uint8_t*)0x7fff001ff216 = v2495;
    *(uint8_t*)0x7fff001ff215 = v2496;
    *(uint8_t*)0x7fff001ff214 = v2497;
    *(uint8_t*)0x7fff001ff213 = v2498;
    *(uint8_t*)0x7fff001ff212 = v2499;
    *(uint8_t*)0x7fff001ff211 = v2500;
    *(uint8_t*)0x7fff001ff210 = v2501;
    *(uint8_t*)0x7fff001ff20f = v2483;
    *(uint8_t*)0x7fff001ff20e = v2484;
    *(uint8_t*)0x7fff001ff20d = v2485;
    *(uint8_t*)0x7fff001ff20c = v2486;
    *(uint8_t*)0x7fff001ff20b = v2487;
    *(uint8_t*)0x7fff001ff20a = v2488;
    *(uint8_t*)0x7fff001ff209 = v2489;
    *(uint128_t*)0x7fff001ff208 = v14951;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t601;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1f7 = v2450;
    *(uint8_t*)0x7fff001ff1f6 = v2451;
    *(uint8_t*)0x7fff001ff1f5 = v2452;
    *(uint8_t*)0x7fff001ff1f4 = v2453;
    *(uint8_t*)0x7fff001ff1f3 = v2454;
    *(uint8_t*)0x7fff001ff1f2 = v2455;
    *(uint8_t*)0x7fff001ff1f1 = v2456;
    *(uint8_t*)0x7fff001ff1f0 = v2457;
    *(uint8_t*)0x7fff001ff1ef = v2431;
    *(uint8_t*)0x7fff001ff1ee = v2432;
    *(uint8_t*)0x7fff001ff1ed = v2433;
    *(uint8_t*)0x7fff001ff1ec = v2434;
    *(uint8_t*)0x7fff001ff1eb = v2435;
    *(uint8_t*)0x7fff001ff1ea = v2436;
    *(uint8_t*)0x7fff001ff1e9 = v2437;
    *(uint128_t*)0x7fff001ff1e8 = v15012;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x1;
    *(uint8_t*)0x7fff001ff1cb = 0x40;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x3d;
    *(uint128_t*)0x7fff001ff1c8 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t602;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff197 = v14081;
    *(uint8_t*)0x7fff001ff196 = v14082;
    *(uint8_t*)0x7fff001ff195 = v14083;
    *(uint8_t*)0x7fff001ff194 = v14084;
    *(uint8_t*)0x7fff001ff193 = v14085;
    *(uint8_t*)0x7fff001ff192 = v14086;
    *(uint8_t*)0x7fff001ff191 = v14087;
    *(uint8_t*)0x7fff001ff18f = v2214;
    *(uint8_t*)0x7fff001ff18e = v2215;
    *(uint8_t*)0x7fff001ff18d = v2216;
    *(uint8_t*)0x7fff001ff18c = v2217;
    *(uint8_t*)0x7fff001ff18b = v2218;
    *(uint8_t*)0x7fff001ff18a = v2219;
    *(uint8_t*)0x7fff001ff189 = v2220;
    *(uint128_t*)0x7fff001ff188 = v15193;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t603;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff147 = v2143;
    *(uint8_t*)0x7fff001ff146 = v2144;
    *(uint8_t*)0x7fff001ff145 = v2145;
    *(uint8_t*)0x7fff001ff144 = v2146;
    *(uint8_t*)0x7fff001ff143 = v2147;
    *(uint8_t*)0x7fff001ff142 = v2148;
    *(uint8_t*)0x7fff001ff141 = v2149;
    *(uint8_t*)0x7fff001ff140 = v2150;
    *(uint8_t*)0x7fff001ff13f = v14042;
    *(uint8_t*)0x7fff001ff13e = v14043;
    *(uint8_t*)0x7fff001ff13d = v14044;
    *(uint8_t*)0x7fff001ff13c = v14045;
    *(uint8_t*)0x7fff001ff13b = v14046;
    *(uint8_t*)0x7fff001ff13a = v14047;
    *(uint8_t*)0x7fff001ff139 = v14048;
    *(uint128_t*)0x7fff001ff138 = v15344;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t604;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v14029;
    *(uint8_t*)0x7fff001ff116 = v14030;
    *(uint8_t*)0x7fff001ff115 = v14031;
    *(uint8_t*)0x7fff001ff114 = v14032;
    *(uint8_t*)0x7fff001ff113 = v14033;
    *(uint8_t*)0x7fff001ff112 = v14034;
    *(uint8_t*)0x7fff001ff111 = v14035;
    *(uint8_t*)0x7fff001ff10f = v14018;
    *(uint8_t*)0x7fff001ff10e = v14019;
    *(uint8_t*)0x7fff001ff10d = v14020;
    *(uint8_t*)0x7fff001ff10c = v14021;
    *(uint8_t*)0x7fff001ff10b = v14022;
    *(uint8_t*)0x7fff001ff10a = v14023;
    *(uint8_t*)0x7fff001ff109 = v14024;
    *(uint128_t*)0x7fff001ff108 = v15435;

    // 0x1415b9f8d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff108 = v15490;

    // 0x1415b9f9e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff2af = 0x5e;
    *(uint8_t*)0x7fff001ff2ae = 0xa7;
    *(uint8_t*)0x7fff001ff2ad = 0xa3;
    *(uint8_t*)0x7fff001ff2ac = 0xe7;
    *(uint8_t*)0x7fff001ff2ab = 0x8c;
    *(uint8_t*)0x7fff001ff2aa = 0xb8;
    *(uint8_t*)0x7fff001ff2a9 = 0x46;
    *(uint64_t*)0x7fff001ff2a8 = v15511;

    // 0x14019cae5: push rbp
    *(uint8_t*)0x7fff001ff0f7 = t605;
    *(uint8_t*)0x7fff001ff0f6 = t606;
    *(uint8_t*)0x7fff001ff0f5 = t607;
    *(uint8_t*)0x7fff001ff0f4 = t608;
    *(uint8_t*)0x7fff001ff0f3 = t609;
    *(uint8_t*)0x7fff001ff0f2 = t610;
    *(uint8_t*)0x7fff001ff0f1 = t611;
    *(uint64_t*)0x7fff001ff0f0 = v14651;

    // 0x14019caf4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001ff08f = 0x33;
    *(uint8_t*)0x7fff001ff08e = 0x8c;
    *(uint8_t*)0x7fff001ff08d = 0x3c;
    *(uint8_t*)0x7fff001ff08c = 0xa;
    *(uint8_t*)0x7fff001ff08b = 0xb7;
    *(uint8_t*)0x7fff001ff08a = 0xa4;
    *(uint8_t*)0x7fff001ff089 = 0xd6;
    *(uint64_t*)0x7fff001ff088 = v15572;

    // 0x14019cafd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001ff0af = t612;
    *(uint8_t*)0x7fff001ff0ae = t613;
    *(uint8_t*)0x7fff001ff0ad = t614;
    *(uint8_t*)0x7fff001ff0ac = t615;
    *(uint8_t*)0x7fff001ff0ab = t616;
    *(uint8_t*)0x7fff001ff0aa = t617;
    *(uint8_t*)0x7fff001ff0a9 = t618;
    *(uint64_t*)0x7fff001ff0a8 = v15585;

    // 0x14019cb06: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001ff05f = t619;
    *(uint8_t*)0x7fff001ff05e = t620;
    *(uint8_t*)0x7fff001ff05d = t621;
    *(uint8_t*)0x7fff001ff05c = t622;
    *(uint8_t*)0x7fff001ff05b = t623;
    *(uint8_t*)0x7fff001ff05a = t624;
    *(uint8_t*)0x7fff001ff059 = t625;
    *(uint64_t*)0x7fff001ff058 = v15598;

    // 0x14019cb12: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001ff0c0 = v15611;

    // 0x14019cb1e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x7f;
    *(uint8_t*)0x7fff001ff09c = 0xff;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x1f;
    *(uint8_t*)0x7fff001ff099 = 0xf0;
    *(uint64_t*)0x7fff001ff098 = v15624;

    // 0x14019cb37: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc54e6ee05179afb5;

    // 0x14019cb4b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc54e6ee05179afb6;

    // 0x14019cb79: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x7f;
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x1f;
    *(uint8_t*)0x7fff001ff039 = 0xf1;
    *(uint64_t*)0x7fff001ff038 = v15637;

    // 0x14019cb84: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v15724;

    // 0x14019cb96: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001ff0b7 = t626;
    *(uint8_t*)0x7fff001ff0b6 = t627;
    *(uint8_t*)0x7fff001ff0b5 = t628;
    *(uint8_t*)0x7fff001ff0b4 = t629;
    *(uint8_t*)0x7fff001ff0b3 = t630;
    *(uint8_t*)0x7fff001ff0b2 = t631;
    *(uint8_t*)0x7fff001ff0b1 = t632;
    *(uint64_t*)0x7fff001ff0b0 = v15741;

    // 0x14019cba1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x1;
    *(uint8_t*)0x7fff001ff0bb = 0x40;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x3d;
    *(uint64_t*)0x7fff001ff0b8 = v15754;

    // 0x14019cbac: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v15767;

    // 0x14019cbc1: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001ff02f = t633;
    *(uint8_t*)0x7fff001ff02e = t634;
    *(uint8_t*)0x7fff001ff02d = t635;
    *(uint8_t*)0x7fff001ff02c = t636;
    *(uint8_t*)0x7fff001ff02b = t637;
    *(uint8_t*)0x7fff001ff02a = t638;
    *(uint8_t*)0x7fff001ff029 = t639;
    *(uint64_t*)0x7fff001ff028 = v15782;

    // 0x14019cbcf: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001ff0e8 = v15795;

    // 0x14019cbda: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v15808;

    // 0x14019cbe8: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v15821;

    // 0x14019cbf6: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v15834;

    // 0x14019cc04: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint64_t*)0x7fff001ff090 = v15847;

    // 0x14019cc08: mov qword ptr [rdi + rbx], r13
    *(uint8_t*)0x7fff001ff087 = t633;
    *(uint8_t*)0x7fff001ff086 = t634;
    *(uint8_t*)0x7fff001ff085 = t635;
    *(uint8_t*)0x7fff001ff084 = t636;
    *(uint8_t*)0x7fff001ff083 = t637;
    *(uint8_t*)0x7fff001ff082 = t638;
    *(uint8_t*)0x7fff001ff081 = t639;
    *(uint64_t*)0x7fff001ff080 = v15782;

    // 0x14019cc2d: mov qword ptr [rdi + rbx], rdx
    *(uint64_t*)0x7fff001ff080 = v15724;

    // 0x14019cc52: mov qword ptr [rdi + rbx], rcx
    *(uint64_t*)0x7fff001ff080 = v15780;

    // 0x14019cc77: mov qword ptr [rdx + rbx], r9
    *(uint64_t*)0x7fff001ff080 = v15611;

    // 0x14019cc9c: mov qword ptr [rdx + rbx], rsi
    *(uint8_t*)0x7fff001ff087 = t626;
    *(uint8_t*)0x7fff001ff086 = t627;
    *(uint8_t*)0x7fff001ff085 = t628;
    *(uint8_t*)0x7fff001ff084 = t629;
    *(uint8_t*)0x7fff001ff083 = t630;
    *(uint8_t*)0x7fff001ff082 = t631;
    *(uint8_t*)0x7fff001ff081 = t632;
    *(uint64_t*)0x7fff001ff080 = v15741;

    // 0x14019ccc1: mov qword ptr [rdx + rbx], r8
    *(uint64_t*)0x7fff001ff080 = v15821;

    // 0x14019ccea: mov qword ptr [rdx + rbx], rax
    *(uint64_t*)0x7fff001ff080 = v16112;

    // 0x14019cd0f: mov qword ptr [rcx + rbx], r15
    *(uint64_t*)0x7fff001ff080 = v15808;

    // 0x14019cd4f: mov qword ptr [rax + rbx], rdx
    *(uint64_t*)0x7fff001ff080 = v16197;

    // 0x14019cd82: mov qword ptr [rax + rbx], rcx
    *(uint64_t*)0x7fff001ff080 = v16265;

    // 0x14019cd90: mov eax, esi
    *(bytes<0>*)<sym> = t640;

    // 0x14019cd92: and eax, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x14019cd95: lea ecx, [rsi + 0x28]
    *(bytes<0>*)<sym> = t642;

    // 0x14019cd98: and ecx, r9d
    *(bytes<0>*)<sym> = t643;

    // 0x14019cda2: mov edi, edx
    *(bytes<0>*)<sym> = t644;

    // 0x14019cda4: and edi, r9d
    *(bytes<0>*)<sym> = t645;

    // 0x14019cda7: cmp ecx, eax
    *(bytes<0>*)<sym> = t646;

    // 0x14019cda9: adc edx, 0
    *(bytes<0>*)<sym> = t647;

    // 0x14019cdb5: and eax, r9d
    *(bytes<0>*)<sym> = t648;

    // 0x14019cdbf: cmp eax, edi
    *(bytes<0>*)<sym> = t649;

    // 0x14019cdc5: movzx eax, dx
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x14019ce5b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001ff0e0 = v16442;

    // 0x14019ceab: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001ff0c8 = v16647;

    // 0x14019cef1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x704ed612065b12c6;

    // 0x14019cf0e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001ff06f = 0x8a;
    *(uint8_t*)0x7fff001ff06e = 0x9d;
    *(uint8_t*)0x7fff001ff06d = 0x77;
    *(uint8_t*)0x7fff001ff06c = 0xc8;
    *(uint8_t*)0x7fff001ff06b = 0x2;
    *(uint8_t*)0x7fff001ff06a = 0x52;
    *(uint8_t*)0x7fff001ff069 = 0x20;
    *(uint64_t*)0x7fff001ff068 = v16765;

    // 0x14019cf51: mov qword ptr [rdx + rbx], rax
    *(uint64_t*)0x7fff001ff080 = v16814;

    // 0x14019cf76: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001ff0e8 = v16761;

    // 0x14019cfe5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001ff0d8 = v16996;

    // 0x14019d0ac: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v17232;

    // 0x14019d0e3: mov qword ptr [r9 + rcx], r14
    *(uint64_t*)0x7fff001ff080 = v16872;

    // 0x14019d0fd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe0f4efe2ef8aaf6a;

    // 0x14019d114: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v17366;

    // 0x14019d152: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001ff067 = 0x29;
    *(uint8_t*)0x7fff001ff066 = 0x7d;
    *(uint8_t*)0x7fff001ff065 = 0x99;
    *(uint8_t*)0x7fff001ff064 = 0xee;
    *(uint8_t*)0x7fff001ff063 = 0xab;
    *(uint8_t*)0x7fff001ff062 = 0xd9;
    *(uint8_t*)0x7fff001ff061 = 0x45;
    *(uint64_t*)0x7fff001ff060 = v17446;

    // 0x14019d198: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001ff077 = 0x8a;
    *(uint8_t*)0x7fff001ff076 = 0x1d;
    *(uint8_t*)0x7fff001ff075 = 0xb0;
    *(uint8_t*)0x7fff001ff074 = 0xf0;
    *(uint8_t*)0x7fff001ff073 = 0x4f;
    *(uint8_t*)0x7fff001ff072 = 0xee;
    *(uint8_t*)0x7fff001ff071 = 0xd5;
    *(uint64_t*)0x7fff001ff070 = v17530;

    // 0x14019d1a3: mov r14d, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x14019d1ab: and r14d, edx
    *(bytes<0>*)<sym> = t653;

    // 0x14019d1b3: mov eax, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x14019d1b5: and eax, esi
    *(bytes<0>*)<sym> = t654;

    // 0x14019d1b7: add eax, eax
    *(bytes<0>*)<sym> = t655;

    // 0x14019d1b9: add esi, ebx
    *(bytes<0>*)<sym> = t656;

    // 0x14019d1bb: and esi, edx
    *(bytes<0>*)<sym> = t657;

    // 0x14019d1bd: neg eax
    *(bytes<0>*)<sym> = t658;

    // 0x14019d1bf: add eax, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x14019d1c1: add eax, 0x260af8
    *(bytes<0>*)<sym> = t660;

    // 0x14019d1c6: and eax, edx
    *(bytes<0>*)<sym> = t661;

    // 0x14019d1cf: mov edi, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x14019d1d1: and edi, edx
    *(bytes<0>*)<sym> = t663;

    // 0x14019d1e0: and r8d, 0x10c6ac
    *(bytes<0>*)<sym> = t664;

    // 0x14019d1ea: cmp eax, esi
    *(bytes<0>*)<sym> = t665;

    // 0x14019d1f0: cmp esi, r14d
    *(bytes<0>*)<sym> = t666;

    // 0x14019d1f3: adc ecx, 0xff886356
    *(bytes<0>*)<sym> = t667;

    // 0x14019d1fb: sub edx, r8d
    *(bytes<0>*)<sym> = t668;

    // 0x14019d1fe: sub edx, r9d
    *(bytes<0>*)<sym> = t669;

    // 0x14019d20a: and esi, r10d
    *(bytes<0>*)<sym> = t670;

    // 0x14019d21b: and edx, 0x1a0df
    *(bytes<0>*)<sym> = t671;

    // 0x14019d221: and ecx, r10d
    *(bytes<0>*)<sym> = t672;

    // 0x14019d227: cmp esi, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x14019d239: mov qword ptr [r13 + rsi], r15
    *(uint8_t*)0x7fff001ff087 = 0x88;
    *(uint8_t*)0x7fff001ff086 = 0xa2;
    *(uint8_t*)0x7fff001ff085 = 0x7f;
    *(uint8_t*)0x7fff001ff084 = 0xc9;
    *(uint8_t*)0x7fff001ff083 = 0xb8;
    *(uint8_t*)0x7fff001ff082 = 0xb6;
    *(uint8_t*)0x7fff001ff081 = 0x68;
    *(uint64_t*)0x7fff001ff080 = v17808;

    // 0x14019d240: or r8d, r9d
    *(bytes<0>*)<sym> = t674;

    // 0x14019d247: and esi, r9d
    *(bytes<0>*)<sym> = t675;

    // 0x14019d24a: or esi, r10d
    *(bytes<0>*)<sym> = t676;

    // 0x14019d24d: add esi, edx
    *(bytes<0>*)<sym> = t677;

    // 0x14019d24f: cmp ecx, edi
    *(bytes<0>*)<sym> = t678;

    // 0x14019d256: sub r14d, esi
    *(bytes<0>*)<sym> = t679;

    // 0x14019d259: add r14d, 0x506f
    *(bytes<0>*)<sym> = t680;

    // 0x14019d284: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v17528;

    // 0x14019d299: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001ff0d7 = t681;
    *(uint8_t*)0x7fff001ff0d6 = t682;
    *(uint8_t*)0x7fff001ff0d5 = t683;
    *(uint8_t*)0x7fff001ff0d4 = t684;
    *(uint8_t*)0x7fff001ff0d3 = t685;
    *(uint8_t*)0x7fff001ff0d2 = t686;
    *(uint8_t*)0x7fff001ff0d1 = t687;
    *(uint64_t*)0x7fff001ff0d0 = v17974;

    // 0x14019d2b2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001ff0df = t688;
    *(uint8_t*)0x7fff001ff0de = t689;
    *(uint8_t*)0x7fff001ff0dd = t690;
    *(uint8_t*)0x7fff001ff0dc = t691;
    *(uint8_t*)0x7fff001ff0db = t692;
    *(uint8_t*)0x7fff001ff0da = t693;
    *(uint8_t*)0x7fff001ff0d9 = t694;
    *(uint64_t*)0x7fff001ff0d8 = v18003;

    // 0x14019d2c4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001ff0c7 = t695;
    *(uint8_t*)0x7fff001ff0c6 = t696;
    *(uint8_t*)0x7fff001ff0c5 = t697;
    *(uint8_t*)0x7fff001ff0c4 = t698;
    *(uint8_t*)0x7fff001ff0c3 = t699;
    *(uint8_t*)0x7fff001ff0c2 = t700;
    *(uint8_t*)0x7fff001ff0c1 = t701;
    *(uint64_t*)0x7fff001ff0c0 = v18036;

    // 0x14019d2de: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v18069;

    // 0x14019d323: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001ff0b7 = t702;
    *(uint8_t*)0x7fff001ff0b6 = t703;
    *(uint8_t*)0x7fff001ff0b5 = t704;
    *(uint8_t*)0x7fff001ff0b4 = t705;
    *(uint8_t*)0x7fff001ff0b3 = t706;
    *(uint8_t*)0x7fff001ff0b2 = t707;
    *(uint8_t*)0x7fff001ff0b1 = t708;
    *(uint64_t*)0x7fff001ff0b0 = v18157;

    // 0x14019d39c: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x14019d3c8: cmp edi, edx
    *(bytes<0>*)<sym> = 0xff800100;

    // 0x14019d3d0: test r13d, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x14019d41c: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v18489;

    // 0x14019d47a: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x14019d499: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x800100;

    // 0x14019d4a6: mov qword ptr [rsi], rbx
    *(uint8_t*)0x7fff001ff10f = 0x8a;
    *(uint8_t*)0x7fff001ff10e = 0x1d;
    *(uint8_t*)0x7fff001ff10d = 0xb0;
    *(uint8_t*)0x7fff001ff10c = 0xf0;
    *(uint8_t*)0x7fff001ff10b = 0x4f;
    *(uint8_t*)0x7fff001ff10a = 0xee;
    *(uint8_t*)0x7fff001ff109 = 0xd5;
    *(uint64_t*)0x7fff001ff108 = v18694;

    // 0x14019d4ad: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001ff117 = t709;
    *(uint8_t*)0x7fff001ff116 = t710;
    *(uint8_t*)0x7fff001ff115 = t711;
    *(uint8_t*)0x7fff001ff114 = t712;
    *(uint8_t*)0x7fff001ff113 = t713;
    *(uint8_t*)0x7fff001ff112 = t714;
    *(uint8_t*)0x7fff001ff111 = t715;
    *(uint64_t*)0x7fff001ff110 = v18707;

    // 0x14019d4b5: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001ff13f = t716;
    *(uint8_t*)0x7fff001ff13e = t717;
    *(uint8_t*)0x7fff001ff13d = t718;
    *(uint8_t*)0x7fff001ff13c = t719;
    *(uint8_t*)0x7fff001ff13b = t720;
    *(uint8_t*)0x7fff001ff13a = t721;
    *(uint8_t*)0x7fff001ff139 = t722;
    *(uint64_t*)0x7fff001ff138 = v18720;

    // 0x14019d4bd: mov qword ptr [rsi + 0x48], rdi
    *(uint8_t*)0x7fff001ff157 = t723;
    *(uint8_t*)0x7fff001ff156 = t724;
    *(uint8_t*)0x7fff001ff155 = t725;
    *(uint8_t*)0x7fff001ff154 = t726;
    *(uint8_t*)0x7fff001ff153 = t727;
    *(uint8_t*)0x7fff001ff152 = t728;
    *(uint8_t*)0x7fff001ff151 = t729;
    *(uint64_t*)0x7fff001ff150 = v18733;

    // 0x14019d4c5: mov qword ptr [rsi + 0x50], rdi
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint64_t*)0x7fff001ff158 = v18746;

    // 0x14019d4cd: mov qword ptr [rsi + 0x88], rdi
    *(uint8_t*)0x7fff001ff197 = t730;
    *(uint8_t*)0x7fff001ff196 = t731;
    *(uint8_t*)0x7fff001ff195 = t732;
    *(uint8_t*)0x7fff001ff194 = t733;
    *(uint8_t*)0x7fff001ff193 = t734;
    *(uint8_t*)0x7fff001ff192 = t735;
    *(uint8_t*)0x7fff001ff191 = t736;
    *(uint64_t*)0x7fff001ff190 = v18759;

    // 0x14019d4d4: mov qword ptr [rsi + 0xa8], rdx
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x7f;
    *(uint8_t*)0x7fff001ff1b4 = 0xff;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x1f;
    *(uint8_t*)0x7fff001ff1b1 = 0xf0;
    *(uint64_t*)0x7fff001ff1b0 = v18560;

    // 0x14019d4e0: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x14019d521: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint64_t*)0x7fff001ff1f8 = v18866;

    // 0x14019d54e: mov qword ptr [rsi + 0x100], rcx
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint64_t*)0x7fff001ff208 = v18931;

    // 0x14019d56a: mov qword ptr [rsi + 0x150], rax
    *(uint8_t*)0x7fff001ff25f = t737;
    *(uint8_t*)0x7fff001ff25e = t738;
    *(uint8_t*)0x7fff001ff25d = t739;
    *(uint8_t*)0x7fff001ff25c = t740;
    *(uint8_t*)0x7fff001ff25b = t741;
    *(uint8_t*)0x7fff001ff25a = t742;
    *(uint8_t*)0x7fff001ff259 = t743;
    *(uint64_t*)0x7fff001ff258 = v18966;

    // 0x14019d589: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint64_t*)0x7fff001ff260 = v19001;

    // 0x14019d5dd: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint64_t*)0x7fff001ff278 = v19103;

    // 0x14019d5f9: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001ff2a7 = 0xbd;
    *(uint8_t*)0x7fff001ff2a6 = 0x4b;
    *(uint8_t*)0x7fff001ff2a5 = 0xb9;
    *(uint8_t*)0x7fff001ff2a4 = 0x1f;
    *(uint8_t*)0x7fff001ff2a3 = 0x32;
    *(uint8_t*)0x7fff001ff2a2 = 0x6d;
    *(uint8_t*)0x7fff001ff2a1 = 0xf;
    *(uint64_t*)0x7fff001ff2a0 = v19132;

    // 0x14043713b: call 0x14038d18e
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x1;
    *(uint8_t*)0x7fff001ff103 = 0x40;
    *(uint8_t*)0x7fff001ff102 = 0x43;
    *(uint8_t*)0x7fff001ff101 = 0x71;
    *(uint64_t*)0x7fff001ff100 = 0x140437140;
```
