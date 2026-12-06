# Devirtualized pseudocode — chain driver_1403f84cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f84cb` |
| seed | `0x7d23bf66e7f09eb5` |
| insns_emulated | `4000` |
| expected_insns | `1897` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b35e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1753 |
| raw mem_writes | 5498 |
| stmts after lifting | 3249 |
| constant-only writes before fold | 2169 |
| constant-only writes after fold  | 2169 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 1440 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.85 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x1403352d0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b360
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = concat(extract<63:8>(v2403), 0x0)
    t3 = zext<?>(v5408)
    t4 = zext<?>(v5411)
    t5 = (v5419 >> 0x19)
    t6 = concat(0x0, (((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0))
    t7 = zext<?>(v5467)
    t8 = zext<?>(v5476)
    t9 = (v5477 << 0x19)
   t10 = (v5412 | v5481)
   t11 = zext<?>(v5497)
   t12 = (v5505 >> 0x32)
   t13 = concat(0x0, (((~(v5523) & ~(v5527)) == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, ((v5649 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v5653)
   t16 = zext<?>(v5661)
   t17 = zext<?>(v5669)
   t18 = (v5670 << 0x32)
   t19 = (v5488 & v5685)
   t20 = (v5687 | v5678)
   t21 = (v5724 - v5694)
   t22 = zext<?>(v6715)
   t23 = zext<?>(v6720)
   t24 = (v6728 >> 0x19)
   t25 = concat(0x0, ((v6748 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v6756)
   t27 = (v6765 << 0x19)
   t28 = (v6721 | v6767)
   t29 = (v6781 >> 0x32)
   t30 = concat(0x0, ((v6802 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v6806)
   t32 = zext<?>(v6814)
   t33 = (v6815 << 0x32)
   t34 = (v6774 & v6830)
   t35 = (v6832 - v6839)
   t36 = (v6841 + v6823)
   t37 = (v7696 - v7666)
   t38 = (v7666 + v6839)
   t39 = (v8582 ^ v8578)
   t40 = (v8584 * v8578)
   t41 = (v8595 >> 0x3c)
   t42 = (v8604 >> 0x20)
   t43 = (v8606 >> (zext<64>(extract<7:0>(v8597)) & 0x3f))
   t44 = (v8613 ^ v8591)
   t45 = (v8629 ^ v8627)
   t46 = (v8633 * v8627)
   t47 = (v8644 >> 0x3c)
   t48 = (v8653 >> 0x20)
   t49 = (v8655 >> (zext<64>(extract<7:0>(v8646)) & 0x3f))
   t50 = (v8620 * v8578)
   t51 = (v8662 ^ v8640)
   t52 = (v8673 * v8627)
   t53 = (v8688 ^ v8686)
   t54 = (v8690 * v8686)
   t55 = (v8701 >> 0x3c)
   t56 = (v8710 >> 0x20)
   t57 = (v8712 >> (zext<64>(extract<7:0>(v8703)) & 0x3f))
   t58 = (v8719 ^ v8697)
   t59 = (v8726 * v8686)
   t60 = (v8733 ^ v8669)
   t61 = (v8744 ^ v8737)
   t62 = (v8755 ^ v8753)
   t63 = (v8757 * v8753)
   t64 = (v8768 >> 0x3c)
   t65 = (v8777 >> 0x20)
   t66 = (v8779 >> (zext<64>(extract<7:0>(v8770)) & 0x3f))
   t67 = (v8786 ^ v8764)
   t68 = (v8793 * v8753)
   t69 = (v8800 ^ v8669)
   t70 = (v8811 ^ v8804)
   t71 = (v8684 ^ v8669)
   t72 = (v8838 + v8820)
   t73 = (v8813 | v8746)
   t74 = concat(0x0, ((v8860 == 1) ? 0x1 : 0x0))
   t75 = (v8866 ^ v8864)
   t76 = (v8868 * v8864)
   t77 = (v8879 >> 0x3c)
   t78 = (v8888 >> 0x20)
   t79 = (v8890 >> (zext<64>(extract<7:0>(v8881)) & 0x3f))
   t80 = (v8897 ^ v8875)
   t81 = (v8904 * v8864)
   t82 = (v8911 ^ v8669)
   t83 = concat(0x0, ((v8937 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v8989)
   t85 = (v8840 * v8997)
   t86 = (v9185 - v9181)
   t87 = (v9187 + 0x165d1)
   t88 = (v9205 + v9181)
   t89 = (v9415 - v9407)
   t90 = (v9476 + v9428)
   t91 = (v9536 - v9528)
   t92 = (v9580 + v9549)
   t93 = (v9628 - v9626)
   t94 = (v9638 + v9630)
   t95 = (v9889 - v9859)
   t96 = (v9859 + v5529)
   t97 = (v9899 + v9907)
   t98 = (v10119 - v9528)
   t99 = (v10137 - v9907)
  t100 = (v10153 + v10145)
  t101 = (v10211 + v10207)
  t102 = (v10207 - v10397)
  t103 = (v10594 + v10598)
  t104 = (v10614 + v10598)
  t105 = (v10644 + v10636)
  t106 = (v10672 + v10201)
  t107 = -(v10692)
  t108 = (v10682 + v10692)
  t109 = (v10749 * v8990)
  t110 = (v10763 - v10757)
  t111 = (v10777 + v10757)
  t112 = (v10791 + v10781)
  t113 = (v10805 - v10781)
  t114 = (v10743 - v10781)
  t115 = (v10837 + v10831)
  t116 = (v10873 + v10817)
  t117 = (v10817 + v10891)
  t118 = (v10893 + v10817)
  t119 = (v10943 + v10967)
  t120 = (v10959 - v10967)
  t121 = (v11013 + v11017)
  t122 = (v11013 - v11021)
  t123 = (v11025 + v11029)
  t124 = (v11019 - v11021)
  t125 = (v11065 * v11017)
  t126 = (v11067 + v11029)
  t127 = (v11021 + v11007)
  t128 = (v11087 - v11103)
  t129 = (v11095 + v11103)
  t130 = (v11147 * v8990)
  t131 = (v11157 - v11161)
  t132 = (v11163 + v11145)
  t133 = (v11149 + v11179)
  t134 = -(v11183)
  t135 = (v11185 + v11145)
  t136 = (v11185 + v11213)
  t137 = (v11213 - v11193)
  t138 = (v11245 + v11237)
  t139 = (v11237 + v8560)
  t140 = (v11229 - v11149)
  t141 = (v11279 - v11179)
  t142 = (v11179 + v11161)
  t143 = (v11347 - v11365)
  t144 = (v11355 + v11365)
  t145 = (v11385 + v11377)
  t146 = (v11418 - v11420)
  t147 = zext<?>(v11457)
  t148 = zext<?>(v11481)
  t149 = (v11503 + v11420)
  t150 = (v11769 * v11455)
  t151 = (v11755 - v11777)
  t152 = (v11777 + v11791)
  t153 = (v11763 - v11795)
  t154 = (v11781 - v11819)
  t155 = (v11743 + v11795)
  t156 = -(v11795)
  t157 = (v11875 + v11749)
  t158 = (v11883 + v11749)
  t159 = (v11945 + v11969)
  t160 = (v11961 - v11969)
  t161 = (v12016 * v12018)
  t162 = (v12047 * v12049)
  t163 = (v12084 - v12088)
  t164 = (v12100 + v12088)
  t165 = (v12106 - v12110)
  t166 = (v12124 - v12110)
  t167 = (v12162 - v12110)
  t168 = (v12210 * v12088)
  t169 = (v12212 - v12202)
  t170 = -(v12202)
  t171 = (v12194 + v12232)
  t172 = (v12216 - v12232)
  t173 = (v12277 + v8820)
  t174 = (v12279 * v12287)
  t175 = (v12293 - v12289)
  t176 = (v12303 + v12289)
  t177 = (v12317 - v12309)
  t178 = (v12327 + v12319)
  t179 = (v12341 - v12309)
  t180 = (v12361 + v12359)
  t181 = (v12375 - v12309)
  t182 = (v12403 + v12401)
  t183 = (v12417 - v12309)
  t184 = (v12453 + v12451)
  t185 = (v12309 + v5529)
  t186 = (v12495 + v12487)
  t187 = (v12307 | v12287)
  t188 = (v12530 * v12539)
  t189 = (v12541 + v12545)
  t190 = (v12537 * v12553)
  t191 = (v12553 + v12559)
  t192 = (v12579 + v12545)
  t193 = (v12601 + v12593)
  t194 = (v12593 - v12611)
  t195 = (v12615 + v12545)
  t196 = (v12555 + v5568)
  t197 = (v12659 + v12611)
  t198 = (v12683 + v12675)
  t199 = (v12685 + v10167)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<31:0>((v5406 + v5380))
  t285 = (v5408 & 0x1ffffff)
  t286 = extract<63:56>(v5406)
  t287 = extract<55:48>(v5406)
  t288 = extract<47:40>(v5406)
  t289 = extract<39:32>(v5406)
  t290 = extract<31:24>(v5406)
  t291 = extract<23:16>(v5406)
  t292 = extract<15:8>(v5406)
  t293 = (0x14e1400 - v5411)
  t294 = (extract<31:0>(v5434) + extract<31:0>(v5465))
  t295 = extract<31:0>((v5468 + v5443))
  t296 = (v5476 & 0x1ffffff)
  t297 = (0x47 - v5497)
  t298 = extract<63:56>(v5542)
  t299 = extract<55:48>(v5542)
  t300 = extract<47:40>(v5542)
  t301 = extract<39:32>(v5542)
  t302 = extract<31:24>(v5542)
  t303 = extract<23:16>(v5542)
  t304 = extract<15:8>(v5542)
  t305 = extract<63:56>(v5555)
  t306 = extract<55:48>(v5555)
  t307 = extract<47:40>(v5555)
  t308 = extract<39:32>(v5555)
  t309 = extract<31:24>(v5555)
  t310 = extract<23:16>(v5555)
  t311 = extract<15:8>(v5555)
  t312 = extract<63:56>(v5581)
  t313 = extract<55:48>(v5581)
  t314 = extract<47:40>(v5581)
  t315 = extract<39:32>(v5581)
  t316 = extract<31:24>(v5581)
  t317 = extract<23:16>(v5581)
  t318 = extract<15:8>(v5581)
  t319 = extract<63:56>(v5594)
  t320 = extract<55:48>(v5594)
  t321 = extract<47:40>(v5594)
  t322 = extract<39:32>(v5594)
  t323 = extract<31:24>(v5594)
  t324 = extract<23:16>(v5594)
  t325 = extract<15:8>(v5594)
  t326 = extract<63:56>(v5607)
  t327 = extract<55:48>(v5607)
  t328 = extract<47:40>(v5607)
  t329 = extract<39:32>(v5607)
  t330 = extract<31:24>(v5607)
  t331 = extract<23:16>(v5607)
  t332 = extract<15:8>(v5607)
  t333 = (v5467 & 0x1ffffff)
  t334 = (extract<31:0>(v5651) & extract<31:0>(v5465))
  t335 = (v5653 | extract<31:0>(v5635))
  t336 = (v5661 + extract<31:0>(v5507))
  t337 = extract<31:0>((0xc + v6713))
  t338 = (v6715 & 0x1ffffff)
  t339 = (v6720 - 0xc)
  t340 = (extract<31:0>(v6732) + extract<31:0>(v6754))
  t341 = (v6756 & 0x1ffffff)
  t342 = (extract<31:0>(v6804) & extract<31:0>(v6754))
  t343 = (v6806 + extract<31:0>(v6783))
  t344 = extract<63:56>(v7708)
  t345 = extract<55:48>(v7708)
  t346 = extract<47:40>(v7708)
  t347 = extract<39:32>(v7708)
  t348 = extract<31:24>(v7708)
  t349 = extract<23:16>(v7708)
  t350 = extract<15:8>(v7708)
  t351 = extract<63:56>(v7883)
  t352 = extract<55:48>(v7883)
  t353 = extract<47:40>(v7883)
  t354 = extract<39:32>(v7883)
  t355 = extract<31:24>(v7883)
  t356 = extract<23:16>(v7883)
  t357 = extract<15:8>(v7883)
  t358 = extract<63:56>(v8820)
  t359 = extract<55:48>(v8820)
  t360 = extract<47:40>(v8820)
  t361 = extract<39:32>(v8820)
  t362 = extract<31:24>(v8820)
  t363 = extract<23:16>(v8820)
  t364 = extract<15:8>(v8820)
  t365 = (v8915 - v8922)
  t366 = (extract<31:0>(v8947) & extract<31:0>(v8862))
  t367 = extract<63:56>(v8990)
  t368 = extract<55:48>(v8990)
  t369 = extract<47:40>(v8990)
  t370 = extract<39:32>(v8990)
  t371 = extract<31:24>(v8989)
  t372 = extract<23:16>(v8989)
  t373 = extract<15:8>(v8989)
  t374 = extract<63:56>(v10167)
  t375 = extract<55:48>(v10167)
  t376 = extract<47:40>(v10167)
  t377 = extract<39:32>(v10167)
  t378 = extract<31:24>(v10167)
  t379 = extract<23:16>(v10167)
  t380 = extract<15:8>(v10167)
  t381 = extract<63:56>(v10720)
  t382 = extract<55:48>(v10720)
  t383 = extract<47:40>(v10720)
  t384 = extract<39:32>(v10720)
  t385 = extract<31:24>(v10720)
  t386 = extract<23:16>(v10720)
  t387 = extract<15:8>(v10720)
  t388 = (0x1 & v8989)
  t389 = (0x1 & v11457)
  t390 = extract<63:56>(v11636)
  t391 = extract<55:48>(v11636)
  t392 = extract<47:40>(v11636)
  t393 = extract<39:32>(v11636)
  t394 = extract<31:24>(v11636)
  t395 = extract<23:16>(v11636)
  t396 = extract<15:8>(v11636)
  t397 = extract<63:56>(v11649)
  t398 = extract<55:48>(v11649)
  t399 = extract<47:40>(v11649)
  t400 = extract<39:32>(v11649)
  t401 = extract<31:24>(v11649)
  t402 = extract<23:16>(v11649)
  t403 = extract<15:8>(v11649)
  t404 = extract<63:56>(v10993)
  t405 = extract<55:48>(v10993)
  t406 = extract<47:40>(v10993)
  t407 = extract<39:32>(v10993)
  t408 = extract<31:24>(v10993)
  t409 = extract<23:16>(v10993)
  t410 = extract<15:8>(v10993)
  t411 = extract<63:56>(v11129)
  t412 = extract<55:48>(v11129)
  t413 = extract<47:40>(v11129)
  t414 = extract<39:32>(v11129)
  t415 = extract<31:24>(v11129)
  t416 = extract<23:16>(v11129)
  t417 = extract<15:8>(v11129)
  t418 = extract<63:56>(v11401)
  t419 = extract<55:48>(v11401)
  t420 = extract<47:40>(v11401)
  t421 = extract<39:32>(v11401)
  t422 = extract<31:24>(v11401)
  t423 = extract<23:16>(v11401)
  t424 = extract<15:8>(v11401)
  t425 = extract<63:56>(v11507)
  t426 = extract<55:48>(v11507)
  t427 = extract<47:40>(v11507)
  t428 = extract<39:32>(v11507)
  t429 = extract<31:24>(v11507)
  t430 = extract<23:16>(v11507)
  t431 = extract<15:8>(v11507)
  t432 = extract<63:56>(v11995)
  t433 = extract<55:48>(v11995)
  t434 = extract<47:40>(v11995)
  t435 = extract<39:32>(v11995)
  t436 = extract<31:24>(v11995)
  t437 = extract<23:16>(v11995)
  t438 = extract<15:8>(v11995)
  t439 = extract<63:56>(v12028)
  t440 = extract<55:48>(v12028)
  t441 = extract<47:40>(v12028)
  t442 = extract<39:32>(v12028)
  t443 = extract<31:24>(v12028)
  t444 = extract<23:16>(v12028)
  t445 = extract<15:8>(v12028)
  t446 = extract<63:56>(v12059)
  t447 = extract<55:48>(v12059)
  t448 = extract<47:40>(v12059)
  t449 = extract<39:32>(v12059)
  t450 = extract<31:24>(v12059)
  t451 = extract<23:16>(v12059)
  t452 = extract<15:8>(v12059)
  t453 = extract<63:56>(v12258)
  t454 = extract<55:48>(v12258)
  t455 = extract<47:40>(v12258)
  t456 = extract<39:32>(v12258)
  t457 = extract<31:24>(v12258)
  t458 = extract<23:16>(v12258)
  t459 = extract<15:8>(v12258)
  t460 = extract<63:56>(v12511)
  t461 = extract<55:48>(v12511)
  t462 = extract<47:40>(v12511)
  t463 = extract<39:32>(v12511)
  t464 = extract<31:24>(v12511)
  t465 = extract<23:16>(v12511)
  t466 = extract<15:8>(v12511)
  t467 = extract<7:0>(v12761)
  t468 = (0x2 * extract<7:0>(v12761))
  t469 = (0x3 * extract<7:0>(v12761))
  t470 = (0x4 * extract<7:0>(v12761))
  t471 = (0x5 * extract<7:0>(v12761))
  t472 = (0x6 * extract<7:0>(v12761))
  t473 = (0x7 * extract<7:0>(v12761))
  t474 = (0x8 * extract<7:0>(v12761))
  t475 = (0x9 * extract<7:0>(v12761))
  t476 = (0xa * extract<7:0>(v12761))
  t477 = (0xb * extract<7:0>(v12761))
  t478 = (0xc * extract<7:0>(v12761))
  t479 = (0xd * extract<7:0>(v12761))
  t480 = (0xe * extract<7:0>(v12761))
  t481 = (0xf * extract<7:0>(v12761))
  t482 = (0x10 * extract<7:0>(v12761))
  t483 = (0x11 * extract<7:0>(v12761))
  t484 = (0x12 * extract<7:0>(v12761))
  t485 = (0x13 * extract<7:0>(v12761))
  t486 = (0x14 * extract<7:0>(v12761))
  t487 = (0x15 * extract<7:0>(v12761))
  t488 = (0x16 * extract<7:0>(v12761))
  t489 = (0x17 * extract<7:0>(v12761))
  t490 = (0x18 * extract<7:0>(v12761))
  t491 = (0x19 * extract<7:0>(v12761))
  t492 = (0x1a * extract<7:0>(v12761))
  t493 = (0x1b * extract<7:0>(v12761))
  t494 = (0x1c * extract<7:0>(v12761))
  t495 = (0x1d * extract<7:0>(v12761))
  t496 = (0x1e * extract<7:0>(v12761))
  t497 = (0x1f * extract<7:0>(v12761))
  t498 = (0x20 * extract<7:0>(v12761))
  t499 = (0x21 * extract<7:0>(v12761))
  t500 = (0x22 * extract<7:0>(v12761))
  t501 = (0x23 * extract<7:0>(v12761))
  t502 = (0x24 * extract<7:0>(v12761))
  t503 = (0x25 * extract<7:0>(v12761))
  t504 = (0x26 * extract<7:0>(v12761))
  t505 = (0x27 * extract<7:0>(v12761))
  t506 = (0x28 * extract<7:0>(v12761))
  t507 = (0x29 * extract<7:0>(v12761))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427755be: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b10f29: mov rbp, rsp
    rbp = v2770;

    // 0x141b10f50: mov rax, r14
    rax = v2807;

    // 0x141b10f76: seta bl
    rbx = t1;

    // 0x141b10f79: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141b10faa: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141b10fd4: imul rdi, r8
    rdi = v2983;

    // 0x141b11022: seta bl
    rbx = t2;

    // 0x141b11025: or bl, dl
    rbx = t2;

    // 0x141b11041: mov rsi, r14
    rsi = v2807;

    // 0x141b1115d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2807;

    // 0x141b11176: mov rsi, qword ptr [rbp - 8]
    rsi = v3246;

    // 0x141b111ed: mov r8, qword ptr [rbp - 0x50]
    r8 = v3573;

    // 0x141b11547: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2673;

    // 0x141b1154e: mov rsi, qword ptr [r13 + 0xf0]
    rsi = v2406;

    // 0x141b11567: add rdx, qword ptr [rbp - 0x40]
    rdx = v2954;

    // 0x141b115a6: mov r12, qword ptr [rbp - 0x38]
    r12 = v2926;

    // 0x141b115aa: imul rax, r12
    rax = v5303;

    // 0x141b115d8: mov rdi, qword ptr [r13 + 0x100]
    rdi = v2055;

    // 0x141b115df: lea r10d, [rdi + r9]
    r10 = t3;

    // 0x141b115e3: and r10d, ecx
    r10 = t4;

    // 0x141b115e6: mov rdx, rdi
    rdx = v5406;

    // 0x141b115e9: mov r11, rdi
    r11 = v5406;

    // 0x141b115f3: shr rdx, 0x19
    rdx = t5;

    // 0x141b11602: seta cl
    rcx = t6;

    // 0x141b11605: add edx, ecx
    rdx = t7;

    // 0x141b11607: lea esi, [rdx + rdi]
    rsi = t8;

    // 0x141b1160a: mov ebx, esi
    rbx = t8;

    // 0x141b1160c: shl rsi, 0x19
    rsi = t9;

    // 0x141b11610: or r10, rsi
    r10 = t10;

    // 0x141b11618: and ebx, esi
    rbx = t11;

    // 0x141b1161a: mov rsi, r11
    rsi = v5421;

    // 0x141b1161d: shr rsi, 0x32
    rsi = t12;

    // 0x141b11626: mov r9, qword ptr [r13]
    r9 = v2710;

    // 0x141b11631: mov r9, qword ptr [r13 + 8]
    r9 = v2048;

    // 0x141b1163c: mov r9, qword ptr [r13 + 0x88]
    r9 = v2058;

    // 0x141b1164a: mov r9, qword ptr [r13 + 0xc0]
    r9 = v2390;

    // 0x141b11658: mov r9, qword ptr [r13 + 0x120]
    r9 = v2057;

    // 0x141b11666: mov r9, qword ptr [r13 + 0x150]
    r9 = v2403;

    // 0x141b11674: mov r9, qword ptr [r13 + 0x158]
    r9 = v2059;

    // 0x141b1168c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3003;

    // 0x141b11694: lea rdi, [r15 + r14]
    rdi = v5321;

    // 0x141b1169d: seta r11b
    r11 = t13;

    // 0x141b116a9: sete al
    rax = t14;

    // 0x141b116ac: and eax, ecx
    rax = t15;

    // 0x141b116ae: or eax, r11d
    rax = t16;

    // 0x141b116b1: add eax, esi
    rax = t17;

    // 0x141b116b3: shl rax, 0x32
    rax = t18;

    // 0x141b116c1: and r10, rcx
    r10 = t19;

    // 0x141b116c4: or r10, rax
    r10 = t20;

    // 0x141b116c7: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5380;

    // 0x141b116e2: sub r9, r10
    r9 = t21;

    // 0x141b116e5: imul r9, r12
    r9 = v5726;

    // 0x141b11719: mov r12, r14
    r12 = v5633;

    // 0x141b117cc: mov r9, qword ptr [rbp - 0x58]
    r9 = v3003;

    // 0x141b1186e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2887;

    // 0x141b11875: mov r9, qword ptr [rbp - 0x40]
    r9 = v2954;

    // 0x141b11879: mov rax, r9
    rax = v6409;

    // 0x141b1188c: mov r14, qword ptr [rbp - 0x38]
    r14 = v2926;

    // 0x141b11890: imul rcx, r14
    rcx = v6423;

    // 0x141b11894: mov r11, qword ptr [rbp - 0x10]
    r11 = v2939;

    // 0x141b118f0: mov rdi, rdx
    rdi = v6557;

    // 0x141b1193a: imul rax, r14
    rax = v6667;

    // 0x141b1194b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5594;

    // 0x141b11952: lea r12d, [rcx + 0xc]
    r12 = t22;

    // 0x141b1195b: and r12d, eax
    r12 = t23;

    // 0x141b1195e: mov rax, rcx
    rax = v6713;

    // 0x141b11961: mov rdi, rcx
    rdi = v6713;

    // 0x141b11964: shr rax, 0x19
    rax = t24;

    // 0x141b1196e: setb cl
    rcx = t25;

    // 0x141b11971: add eax, ecx
    rax = t26;

    // 0x141b11973: mov rsi, rax
    rsi = v6757;

    // 0x141b11976: shl rsi, 0x19
    rsi = t27;

    // 0x141b1197a: or r12, rsi
    r12 = t28;

    // 0x141b1197d: mov rsi, rdi
    rsi = v6730;

    // 0x141b11980: shr rsi, 0x32
    rsi = t29;

    // 0x141b1198b: sete dil
    rdi = t30;

    // 0x141b1198f: and edi, ecx
    rdi = t31;

    // 0x141b11991: add edi, esi
    rdi = t32;

    // 0x141b11993: shl rdi, 0x32
    rdi = t33;

    // 0x141b119a1: and r12, rax
    r12 = t34;

    // 0x141b119ab: sub r12, r14
    r12 = t35;

    // 0x141b119ae: add r12, rdi
    r12 = t36;

    // 0x141b119bb: mov r9, qword ptr [rbp - 0x50]
    r9 = v5344;

    // 0x141b119bf: mov rsi, r9
    rsi = v6859;

    // 0x141b119c2: xor rsi, rax
    rsi = v6857;

    // 0x141b119c9: mov rcx, rsi
    rcx = v6870;

    // 0x141b119d0: mov rbx, rsi
    rbx = v6870;

    // 0x141b119e4: mov r8, r9
    r8 = v6859;

    // 0x141b119e7: mov r10, r9
    r10 = v6859;

    // 0x141b119ea: xor r8, rdi
    r8 = v6899;

    // 0x141b119f1: mov rcx, r8
    rcx = v6912;

    // 0x141b119f8: mov r9, r8
    r9 = v6912;

    // 0x141b11a20: mov r8, rax
    r8 = v6972;

    // 0x141b11a34: mov rsi, r10
    rsi = v6903;

    // 0x141b11a37: xor rsi, rax
    rsi = v6992;

    // 0x141b11a3e: mov rcx, rsi
    rcx = v7003;

    // 0x141b11a45: mov rdi, rsi
    rdi = v7003;

    // 0x141b11a83: mov rdi, r10
    rdi = v6903;

    // 0x141b11a86: xor rdi, rsi
    rdi = v7097;

    // 0x141b11a8d: mov rcx, rdi
    rcx = v7108;

    // 0x141b11a94: mov r8, rdi
    r8 = v7108;

    // 0x141b11acd: mov r8, r15
    r8 = v6468;

    // 0x141b11ad7: mov rcx, r8
    rcx = v7195;

    // 0x141b11ade: mov rdi, r8
    rdi = v7195;

    // 0x141b11b00: mov r8, r15
    r8 = v6468;

    // 0x141b11b0a: mov rcx, r8
    rcx = v7264;

    // 0x141b11b11: mov rax, r8
    rax = v7264;

    // 0x141b11b3c: mov r9, r15
    r9 = v6468;

    // 0x141b11b46: mov rcx, r9
    rcx = v7331;

    // 0x141b11b4d: mov rdi, r9
    rdi = v7331;

    // 0x141b11b6b: mov r9, r15
    r9 = v6468;

    // 0x141b11b7c: mov rcx, r9
    rcx = v7400;

    // 0x141b11b83: mov r10, r9
    r10 = v7400;

    // 0x141b11bce: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6501;

    // 0x141b11c0c: or rax, r11
    rax = v7646;

    // 0x141b11c0f: imul r12, rax
    r12 = v6849;

    // 0x141b11c13: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5321;

    // 0x141b11c1a: imul rdx, rax
    rdx = v7672;

    // 0x141b11c25: mov rax, rcx
    rax = v7684;

    // 0x141b11c2b: mov rsi, rax
    rsi = v7688;

    // 0x141b11c2e: sub rsi, r12
    rsi = t37;

    // 0x141b11c31: mov r10, rsi
    r10 = v7698;

    // 0x141b11c34: add r12, r14
    r12 = t38;

    // 0x141b11c48: mov r9, rax
    r9 = v7746;

    // 0x141b11c59: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2939;

    // 0x141b11c70: mov rsi, rax
    rsi = v7785;

    // 0x141b11c78: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5266;

    // 0x141b11c7c: mov r8, rdx
    r8 = v7797;

    // 0x141b11c90: mov rax, r11
    rax = v7822;

    // 0x141b11c9e: mov r12, rdi
    r12 = v7835;

    // 0x141b11cb0: add r12, rcx
    r12 = v7848;

    // 0x141b11cb3: mov r15, r12
    r15 = v7863;

    // 0x141b11cb6: add r12, rax
    r12 = v7828;

    // 0x141b11cb9: mov rax, qword ptr [rbp - 0x38]
    rax = v2926;

    // 0x141b11cbd: imul r10, rax
    r10 = v7706;

    // 0x141b11cc5: imul r9, rax
    r9 = v7754;

    // 0x141b11ccd: imul rsi, rax
    rsi = v7793;

    // 0x141b11d13: mov rcx, rsi
    rcx = v7937;

    // 0x141b11d61: mov rax, qword ptr [rbp - 0x30]
    rax = v5266;

    // 0x141b11d80: mov r8, rsi
    r8 = v7937;

    // 0x141b11e37: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6630;

    // 0x141b11e45: mov r8, qword ptr [rbp - 0x48]
    r8 = v6447;

    // 0x141b11e58: btr r11, 0x3f
    r11 = v8419;

    // 0x141b11e5d: or r11, rax
    r11 = v8558;

    // 0x141b11e71: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5406;

    // 0x141b11e78: mov rsi, r8
    rsi = v8580;

    // 0x141b11e7b: xor rsi, rax
    rsi = t39;

    // 0x141b11e7e: imul rsi, rax
    rsi = t40;

    // 0x141b11e82: mov rcx, rsi
    rcx = v8591;

    // 0x141b11e85: shr rcx, 0x3c
    rcx = t41;

    // 0x141b11e89: mov rdx, rsi
    rdx = v8591;

    // 0x141b11e8c: shr rdx, 0x20
    rdx = t42;

    // 0x141b11e90: shr rdx, cl
    rdx = t43;

    // 0x141b11e93: xor rdx, rsi
    rdx = t44;

    // 0x141b11ea0: mov rdi, r8
    rdi = v8580;

    // 0x141b11ea3: mov r10, r8
    r10 = v8580;

    // 0x141b11ea6: xor rdi, rsi
    rdi = t45;

    // 0x141b11ea9: imul rdi, rsi
    rdi = t46;

    // 0x141b11ead: mov rcx, rdi
    rcx = v8640;

    // 0x141b11eb0: shr rcx, 0x3c
    rcx = t47;

    // 0x141b11eb4: mov r8, rdi
    r8 = v8640;

    // 0x141b11eb7: shr r8, 0x20
    r8 = t48;

    // 0x141b11ebb: shr r8, cl
    r8 = t49;

    // 0x141b11ebe: imul rdx, rax
    rdx = t50;

    // 0x141b11ec2: xor r8, rdi
    r8 = t51;

    // 0x141b11ec5: imul r8, rsi
    r8 = t52;

    // 0x141b11ec9: mov r9, r8
    r9 = v8680;

    // 0x141b11ed6: mov rsi, r10
    rsi = v8631;

    // 0x141b11ed9: xor rsi, rax
    rsi = t53;

    // 0x141b11edc: imul rsi, rax
    rsi = t54;

    // 0x141b11ee0: mov rcx, rsi
    rcx = v8697;

    // 0x141b11ee3: shr rcx, 0x3c
    rcx = t55;

    // 0x141b11ee7: mov r8, rsi
    r8 = v8697;

    // 0x141b11eea: shr r8, 0x20
    r8 = t56;

    // 0x141b11eee: shr r8, cl
    r8 = t57;

    // 0x141b11ef1: xor r8, rsi
    r8 = t58;

    // 0x141b11ef4: imul r8, rax
    r8 = t59;

    // 0x141b11ef8: xor r8, rdx
    r8 = t60;

    // 0x141b11f05: xor rdi, r8
    rdi = t61;

    // 0x141b11f12: mov rsi, r10
    rsi = v8631;

    // 0x141b11f15: xor rsi, rax
    rsi = t62;

    // 0x141b11f18: imul rsi, rax
    rsi = t63;

    // 0x141b11f1c: mov rcx, rsi
    rcx = v8764;

    // 0x141b11f1f: shr rcx, 0x3c
    rcx = t64;

    // 0x141b11f23: mov r8, rsi
    r8 = v8764;

    // 0x141b11f26: shr r8, 0x20
    r8 = t65;

    // 0x141b11f2a: shr r8, cl
    r8 = t66;

    // 0x141b11f2d: xor r8, rsi
    r8 = t67;

    // 0x141b11f30: imul r8, rax
    r8 = t68;

    // 0x141b11f34: xor r8, rdx
    r8 = t69;

    // 0x141b11f41: xor rcx, r8
    rcx = t70;

    // 0x141b11f44: xor r9, rdx
    r9 = t71;

    // 0x141b11f58: add rax, r9
    rax = t72;

    // 0x141b11f5d: or rcx, rdi
    rcx = t73;

    // 0x141b11f60: sete sil
    rsi = t74;

    // 0x141b11f6e: mov r8, r10
    r8 = v8631;

    // 0x141b11f71: xor r8, rdi
    r8 = t75;

    // 0x141b11f74: imul r8, rdi
    r8 = t76;

    // 0x141b11f78: mov rcx, r8
    rcx = v8875;

    // 0x141b11f7b: shr rcx, 0x3c
    rcx = t77;

    // 0x141b11f7f: mov r9, r8
    r9 = v8875;

    // 0x141b11f82: shr r9, 0x20
    r9 = t78;

    // 0x141b11f86: shr r9, cl
    r9 = t79;

    // 0x141b11f89: xor r9, r8
    r9 = t80;

    // 0x141b11f8c: imul r9, rdi
    r9 = t81;

    // 0x141b11f90: xor r9, rdx
    r9 = t82;

    // 0x141b11fac: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6687;

    // 0x141b11fb4: sete dl
    rdx = t83;

    // 0x141b11fb7: mov r9, rdx
    r9 = v8945;

    // 0x141b11fc4: mov r8, r11
    r8 = v8943;

    // 0x141b11fce: mov rcx, r8
    rcx = v8960;

    // 0x141b11fd5: mov rdx, r8
    rdx = v8960;

    // 0x141b11fdf: and r9d, esi
    r9 = t84;

    // 0x141b11fe2: mov r10, r9
    r10 = v8990;

    // 0x141b11ffa: mov r8, r11
    r8 = v8943;

    // 0x141b12004: mov rcx, r8
    rcx = v9032;

    // 0x141b1200b: mov rsi, r8
    rsi = v9032;

    // 0x141b12029: mov r8, r11
    r8 = v8943;

    // 0x141b1202c: mov rbx, r11
    rbx = v8943;

    // 0x141b12036: mov rcx, r8
    rcx = v9092;

    // 0x141b1203d: mov r9, r8
    r9 = v9092;

    // 0x141b12054: mov r14, rcx
    r14 = v9123;

    // 0x141b1207c: imul rax, r10
    rax = t85;

    // 0x141b1208a: sub rdi, rax
    rdi = t86;

    // 0x141b1208d: add rdi, 0x165d1
    rdi = t87;

    // 0x141b12094: mov r11, qword ptr [rbp - 0x40]
    r11 = v7646;

    // 0x141b12098: imul rdi, r11
    rdi = v9195;

    // 0x141b120af: mov r9, rbx
    r9 = v9083;

    // 0x141b120b2: mov r14, rbx
    r14 = v9083;

    // 0x141b120c3: mov rcx, r9
    rcx = v9249;

    // 0x141b120ca: mov r10, r9
    r10 = v9249;

    // 0x141b120d4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7708;

    // 0x141b120d8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7883;

    // 0x141b1210b: mov r9, r14
    r9 = v9229;

    // 0x141b12115: mov rcx, r9
    rcx = v9342;

    // 0x141b1211c: mov r10, r9
    r10 = v9342;

    // 0x141b12126: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7727;

    // 0x141b1212d: mov r14, qword ptr [rbp - 0x80]
    r14 = v7898;

    // 0x141b12142: add rdi, rax
    rdi = t88;

    // 0x141b12145: mov rax, r10
    rax = v9400;

    // 0x141b1214c: sub rax, rdi
    rax = t89;

    // 0x141b12159: mov r8, qword ptr [rbp - 0x50]
    r8 = v5344;

    // 0x141b1215d: xor r8, rdx
    r8 = v9436;

    // 0x141b12164: mov rcx, r8
    rcx = v9447;

    // 0x141b1216b: mov r9, r8
    r9 = v9447;

    // 0x141b1217f: add rsi, rax
    rsi = t90;

    // 0x141b1219b: add rsi, rdi
    rsi = v9407;

    // 0x141b1219e: mov rax, r9
    rax = v9497;

    // 0x141b121a8: sub rax, rsi
    rax = t91;

    // 0x141b121ab: mov r13, qword ptr [rbp - 0x60]
    r13 = v2887;

    // 0x141b121c8: add rcx, rax
    rcx = t92;

    // 0x141b121cb: mov r11, qword ptr [rbp - 0x58]
    r11 = v7224;

    // 0x141b121e1: lea rdx, [rsi + rcx]
    rdx = v9528;

    // 0x141b121e5: mov rax, r9
    rax = v9607;

    // 0x141b121e8: sub rax, rdx
    rax = t93;

    // 0x141b121f5: add r8, rax
    r8 = t94;

    // 0x141b12202: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5266;

    // 0x141b12206: mov r10, rdi
    r10 = v9650;

    // 0x141b12209: xor r10, r9
    r10 = v9648;

    // 0x141b12210: mov rcx, r10
    rcx = v9661;

    // 0x141b12217: mov rax, r10
    rax = v9661;

    // 0x141b1222b: mov r14, rdi
    r14 = v9650;

    // 0x141b1222e: xor r14, rbx
    r14 = v9690;

    // 0x141b12235: mov rcx, r14
    rcx = v9701;

    // 0x141b1223c: mov r15, r14
    r15 = v9701;

    // 0x141b1226e: mov r15, rdi
    r15 = v9650;

    // 0x141b12271: mov rbx, rdi
    rbx = v9650;

    // 0x141b12274: xor rbx, r10
    rbx = v9768;

    // 0x141b1227b: mov rcx, rbx
    rcx = v9781;

    // 0x141b12282: mov r14, rbx
    r14 = v9781;

    // 0x141b122ae: add rdx, r8
    rdx = v9626;

    // 0x141b122b4: mov r12, qword ptr [rbp - 0x38]
    r12 = v2926;

    // 0x141b122c9: sub rbx, rdx
    rbx = t95;

    // 0x141b122cc: add rdx, qword ptr [rbp - 0xd8]
    rdx = t96;

    // 0x141b122d3: imul rbx, rdi
    rbx = v9891;

    // 0x141b122d7: add rdx, rbx
    rdx = t97;

    // 0x141b122eb: mov r14, r15
    r14 = v9770;

    // 0x141b122ee: mov rdi, r15
    rdi = v9770;

    // 0x141b122f1: xor r14, r10
    r14 = v9928;

    // 0x141b122f8: mov rcx, r14
    rcx = v9941;

    // 0x141b122ff: mov r15, r14
    r15 = v9941;

    // 0x141b12309: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8560;

    // 0x141b12317: mov r13, qword ptr [rbp - 0x70]
    r13 = v7913;

    // 0x141b12327: mov r10, r12
    r10 = v9869;

    // 0x141b1234e: mov r10, r9
    r10 = v10030;

    // 0x141b1235f: mov r15, rdi
    r15 = v9932;

    // 0x141b12362: xor r15, r14
    r15 = v10050;

    // 0x141b12369: mov rcx, r15
    rcx = v10061;

    // 0x141b12370: mov r9, r15
    r9 = v10061;

    // 0x141b1238b: mov rax, r9
    rax = v10101;

    // 0x141b1238e: sub rax, rsi
    rax = t98;

    // 0x141b12391: sub rax, qword ptr [rbp - 0xf0]
    rax = v10121;

    // 0x141b12398: sub rax, r8
    rax = v10129;

    // 0x141b1239b: sub rax, rbx
    rax = t99;

    // 0x141b123a8: add rcx, rax
    rcx = t100;

    // 0x141b123af: add rcx, rdx
    rcx = v9911;

    // 0x141b123b6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9311;

    // 0x141b123cb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6630;

    // 0x141b123cf: mov rdx, rcx
    rdx = v10197;

    // 0x141b123e4: mov r10, qword ptr [rbp - 0x90]
    r10 = v5542;

    // 0x141b123eb: add r10, rsi
    r10 = t101;

    // 0x141b123fe: or rcx, qword ptr [rbp - 0x58]
    rcx = v10246;

    // 0x141b12402: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7646;

    // 0x141b12416: or r12, rcx
    r12 = v10248;

    // 0x141b12423: mov r9, qword ptr [rbp - 0x50]
    r9 = v5344;

    // 0x141b12427: mov r8, r9
    r8 = v10288;

    // 0x141b1242a: xor r8, rdi
    r8 = v10286;

    // 0x141b12431: mov rcx, r8
    rcx = v10299;

    // 0x141b12438: mov rbx, r8
    rbx = v10299;

    // 0x141b12453: xor r9, r8
    r9 = v10339;

    // 0x141b1245a: mov rcx, r9
    rcx = v10348;

    // 0x141b12461: mov rbx, r9
    rbx = v10348;

    // 0x141b12475: mov rcx, r12
    rcx = v10279;

    // 0x141b12478: imul rcx, r10
    rcx = v10213;

    // 0x141b12483: mov rdi, qword ptr [rbp - 0x118]
    rdi = v6468;

    // 0x141b124bb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v6501;

    // 0x141b12519: sub rsi, rcx
    rsi = t102;

    // 0x141b1251c: add rax, rsi
    rax = t103;

    // 0x141b12526: add rdi, rsi
    rdi = t104;

    // 0x141b12529: mov r13, qword ptr [rbp - 0x48]
    r13 = v9837;

    // 0x141b12531: sub rdi, rax
    rdi = v10622;

    // 0x141b1253e: add rsi, rdi
    rsi = t105;

    // 0x141b12541: mov r8, r10
    r8 = v10213;

    // 0x141b12547: sub r8, rax
    r8 = v10656;

    // 0x141b1254a: mov rdi, rcx
    rdi = v10397;

    // 0x141b1254d: add rdi, rdx
    rdi = t106;

    // 0x141b12550: add rdi, rax
    rdi = v10674;

    // 0x141b12553: mov rcx, qword ptr [rbp - 8]
    rcx = v9871;

    // 0x141b12557: imul rsi, rcx
    rsi = v10646;

    // 0x141b1255b: mov rax, r8
    rax = v10664;

    // 0x141b1255e: sub rax, rsi
    rax = t107;

    // 0x141b12561: add rdi, rsi
    rdi = t108;

    // 0x141b12564: mov r9, qword ptr [rbp - 0x38]
    r9 = v10030;

    // 0x141b1256c: add rdi, rax
    rdi = v10706;

    // 0x141b1257d: mov r8, qword ptr [rbp - 0x28]
    r8 = v6630;

    // 0x141b12585: mov rax, qword ptr [rbp - 0xc0]
    rax = v5380;

    // 0x141b1258f: imul rax, qword ptr [rbp - 0x10]
    rax = t109;

    // 0x141b125a2: sub rdi, rax
    rdi = t110;

    // 0x141b125a5: mov r15, qword ptr [rbp - 0x40]
    r15 = v7646;

    // 0x141b125a9: imul rdi, r15
    rdi = v10767;

    // 0x141b125ad: add rdi, rax
    rdi = t111;

    // 0x141b125be: add rax, rdi
    rax = t112;

    // 0x141b125cf: sub rsi, rdi
    rsi = t113;

    // 0x141b125d2: sub rdx, rdi
    rdx = t114;

    // 0x141b125e8: mov r8, rdx
    r8 = v10817;

    // 0x141b125eb: sub r8, rsi
    r8 = v10835;

    // 0x141b125ee: add r8, rdi
    r8 = t115;

    // 0x141b125fa: add rax, rdi
    rax = v10795;

    // 0x141b1260b: sub rbx, rdi
    rbx = v10869;

    // 0x141b1260e: add rbx, rdx
    rbx = t116;

    // 0x141b1261b: mov r10, qword ptr [rbp - 0x160]
    r10 = v5365;

    // 0x141b12626: lea r14, [rdx + r10]
    r14 = t117;

    // 0x141b1262a: add rdi, rdx
    rdi = t118;

    // 0x141b1262d: sub r14, rsi
    r14 = v10897;

    // 0x141b12630: sub rdi, rsi
    rdi = v10899;

    // 0x141b12633: sub r14, r8
    r14 = v10907;

    // 0x141b12636: sub rdi, r8
    rdi = v10915;

    // 0x141b1263d: add rax, rbx
    rax = v10859;

    // 0x141b12640: sub r14, rbx
    r14 = v10923;

    // 0x141b12643: sub rdi, rbx
    rdi = v10931;

    // 0x141b12646: imul r14, rcx
    r14 = v10951;

    // 0x141b1264a: add rax, r14
    rax = t119;

    // 0x141b1264d: sub rdi, r14
    rdi = t120;

    // 0x141b12650: mov r14, r9
    r14 = v10714;

    // 0x141b12657: add rdi, rax
    rdi = v10971;

    // 0x141b12664: mov r9, qword ptr [rbp - 0x28]
    r9 = v6630;

    // 0x141b12668: mov rsi, r9
    rsi = v11003;

    // 0x141b1267d: mov r10, qword ptr [rbp - 0x158]
    r10 = v5555;

    // 0x141b12684: lea rdx, [r8 + r10]
    rdx = t121;

    // 0x141b12688: imul r12, rdx
    r12 = v11019;

    // 0x141b12690: sub r8, r12
    r8 = t122;

    // 0x141b12693: add rax, r8
    rax = t123;

    // 0x141b1269a: sub rdx, r12
    rdx = t124;

    // 0x141b1269d: sub rdx, rax
    rdx = v11049;

    // 0x141b126aa: imul rbx, r10
    rbx = t125;

    // 0x141b126ae: add rbx, r8
    rbx = t126;

    // 0x141b126b1: add r12, rsi
    r12 = t127;

    // 0x141b126b4: sub rbx, rax
    rbx = v11071;

    // 0x141b126b7: add r12, rax
    r12 = v11079;

    // 0x141b126ba: imul rdx, rcx
    rdx = v11057;

    // 0x141b126be: sub rbx, rdx
    rbx = t128;

    // 0x141b126c1: add r12, rdx
    r12 = t129;

    // 0x141b126c8: mov rcx, r14
    rcx = v10987;

    // 0x141b126cb: add r12, rbx
    r12 = v11115;

    // 0x141b126d8: mov r13, qword ptr [rbp - 0x30]
    r13 = v5266;

    // 0x141b126ea: lea r8, [rsi + rbx]
    r8 = v11145;

    // 0x141b126ee: imul r8, qword ptr [rbp - 0x10]
    r8 = t130;

    // 0x141b126fd: mov rax, r9
    rax = v11003;

    // 0x141b12704: lea r10, [r8 + r13]
    r10 = v11149;

    // 0x141b12708: sub rax, r10
    rax = t131;

    // 0x141b1270b: add rax, rbx
    rax = t132;

    // 0x141b1270e: imul rax, r15
    rax = v11171;

    // 0x141b12712: lea r15, [r8 + rax]
    r15 = t133;

    // 0x141b12716: sub rsi, r15
    rsi = t134;

    // 0x141b12719: add r15, r13
    r15 = v11183;

    // 0x141b1272a: lea r13, [rsi + rbx]
    r13 = t135;

    // 0x141b12733: sub rbx, r13
    rbx = v11145;

    // 0x141b12736: add rsi, rbx
    rsi = t136;

    // 0x141b12739: add r14, rbx
    r14 = v11213;

    // 0x141b1273c: sub rbx, r15
    rbx = t137;

    // 0x141b12743: add rdx, rbx
    rdx = t138;

    // 0x141b12746: add rbx, qword ptr [rbp - 0xb0]
    rbx = t139;

    // 0x141b1274d: sub r14, r8
    r14 = t140;

    // 0x141b12750: mov r9, qword ptr [rbp - 0x58]
    r9 = v7224;

    // 0x141b12758: sub r14, rdx
    r14 = v11265;

    // 0x141b1275b: sub r14, rax
    r14 = t141;

    // 0x141b1275e: add rax, r10
    rax = t142;

    // 0x141b12761: add rax, r13
    rax = v11295;

    // 0x141b12764: sub rsi, rdx
    rsi = v11221;

    // 0x141b12767: sub rbx, rdx
    rbx = v11257;

    // 0x141b1276a: add rax, rdx
    rax = v11303;

    // 0x141b12772: sub rbx, rsi
    rbx = v11319;

    // 0x141b12775: sub r14, rsi
    r14 = v11287;

    // 0x141b12778: add rax, rsi
    rax = v11327;

    // 0x141b1277b: mov r13, qword ptr [rbp - 8]
    r13 = v9871;

    // 0x141b1277f: imul rbx, r13
    rbx = v11339;

    // 0x141b12783: sub r14, rbx
    r14 = t143;

    // 0x141b12786: add rax, rbx
    rax = t144;

    // 0x141b12793: add rdx, rax
    rdx = t145;

    // 0x141b12796: mov rsi, rcx
    rsi = v11127;

    // 0x141b1279d: add rdx, r14
    rdx = v11387;

    // 0x141b127a0: mov rax, qword ptr [rbp - 0x128]
    rax = v7164;

    // 0x141b127ae: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5406;

    // 0x141b127b5: mov r14, qword ptr [rbp - 0x110]
    r14 = v9083;

    // 0x141b127bc: sub r10, r14
    r10 = t146;

    // 0x141b127bf: or rsi, r13
    rsi = v11363;

    // 0x141b127cb: mov r8, rax
    r8 = v11444;

    // 0x141b127d1: mov r15, qword ptr [rbp - 0x10]
    r15 = v8990;

    // 0x141b127d5: and ebx, r15d
    rbx = t147;

    // 0x141b127e1: and eax, ebx
    rax = t148;

    // 0x141b127e9: or rax, rsi
    rax = v11430;

    // 0x141b127ec: imul rax, r10
    rax = v11422;

    // 0x141b127f0: add rax, r14
    rax = t149;

    // 0x141b12800: mov r14, qword ptr [rbp - 0x148]
    r14 = v6188;

    // 0x141b1280a: mov r10, qword ptr [rbp - 0x140]
    r10 = v6147;

    // 0x141b1282e: mov rbx, r8
    rbx = v11579;

    // 0x141b12845: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2673;

    // 0x141b1284c: mov r8, qword ptr [rbp - 0x70]
    r8 = v10167;

    // 0x141b12853: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10720;

    // 0x141b12882: mov rsi, r14
    rsi = v11596;

    // 0x141b1288f: or rsi, rax
    rsi = v11718;

    // 0x141b128bc: mov rdi, rsi
    rdi = v11734;

    // 0x141b128cd: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2807;

    // 0x141b128d4: add r14, rcx
    r14 = v11749;

    // 0x141b128d7: imul r14, r15
    r14 = t150;

    // 0x141b128db: sub rdx, r14
    rdx = t151;

    // 0x141b128de: mov r8, qword ptr [rbp - 0x40]
    r8 = v7646;

    // 0x141b128e2: imul r8, rdx
    r8 = v11781;

    // 0x141b128e6: add r14, r8
    r14 = t152;

    // 0x141b128e9: sub rsi, r14
    rsi = t153;

    // 0x141b128ec: mov rdi, rsi
    rdi = v11803;

    // 0x141b128ef: mov r15, qword ptr [rbp - 0x20]
    r15 = v9506;

    // 0x141b128f7: add r8, rdi
    r8 = v11791;

    // 0x141b128fa: sub rdx, r8
    rdx = t154;

    // 0x141b128fd: add rax, r14
    rax = t155;

    // 0x141b12900: mov r12, r9
    r12 = v11273;

    // 0x141b1290b: add rax, r8
    rax = v11835;

    // 0x141b1290e: sub rsi, r8
    rsi = v11803;

    // 0x141b1291b: mov rbx, qword ptr [rbp - 0x178]
    rbx = v2792;

    // 0x141b12926: sub rbx, r14
    rbx = t156;

    // 0x141b12929: sub r8, r14
    r8 = t156;

    // 0x141b1292c: add rbx, rcx
    rbx = t157;

    // 0x141b1292f: add r8, rcx
    r8 = t158;

    // 0x141b12932: sub rbx, rdi
    rbx = v11891;

    // 0x141b12935: sub r8, rdi
    r8 = v11899;

    // 0x141b12938: sub rbx, rdx
    rbx = v11907;

    // 0x141b1293b: sub r8, rdx
    r8 = v11915;

    // 0x141b1293e: mov r9, qword ptr [rbp - 0x48]
    r9 = v9837;

    // 0x141b12946: add rax, rsi
    rax = v11851;

    // 0x141b12949: sub rbx, rsi
    rbx = v11923;

    // 0x141b1294c: sub r8, rsi
    r8 = v11931;

    // 0x141b1294f: imul rbx, r13
    rbx = v11953;

    // 0x141b12953: add rax, rbx
    rax = t159;

    // 0x141b12956: sub r8, rbx
    r8 = t160;

    // 0x141b12959: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10030;

    // 0x141b12961: add r8, rax
    r8 = v11973;

    // 0x141b12964: mov r13, r10
    r13 = v11634;

    // 0x141b12978: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5581;

    // 0x141b1297f: imul rax, rcx
    rax = t161;

    // 0x141b12987: add rax, rcx
    rax = v12018;

    // 0x141b1299b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5594;

    // 0x141b129a2: imul rax, rcx
    rax = t162;

    // 0x141b129aa: add rax, rcx
    rax = v12049;

    // 0x141b129be: mov r10, qword ptr [rbp - 0x28]
    r10 = v6630;

    // 0x141b129c2: mov rcx, r10
    rcx = v12080;

    // 0x141b129c9: mov r8, qword ptr [rbp - 0x170]
    r8 = v5607;

    // 0x141b129d0: sub rcx, r8
    rcx = t163;

    // 0x141b129d3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7646;

    // 0x141b129d7: imul rcx, rbx
    rcx = v12090;

    // 0x141b129e9: lea rsi, [rcx + r8]
    rsi = t164;

    // 0x141b129ed: sub r10, rsi
    r10 = t165;

    // 0x141b129f8: sub rax, rsi
    rax = t166;

    // 0x141b129fb: sub rax, r10
    rax = v12128;

    // 0x141b129fe: mov r14, r12
    r14 = v11843;

    // 0x141b12a05: add rax, r10
    rax = v12120;

    // 0x141b12a0c: sub r11, rax
    r11 = v12158;

    // 0x141b12a0f: sub r11, rsi
    r11 = t167;

    // 0x141b12a12: lea rdx, [rax + rsi]
    rdx = v12110;

    // 0x141b12a16: add rax, rcx
    rax = v12100;

    // 0x141b12a19: mov r10, r9
    r10 = v11939;

    // 0x141b12a20: add rdx, r11
    rdx = v12178;

    // 0x141b12a23: add rax, r11
    rax = v12180;

    // 0x141b12a30: imul rcx, r8
    rcx = t168;

    // 0x141b12a34: sub rcx, rax
    rcx = t169;

    // 0x141b12a37: neg rax
    rax = t170;

    // 0x141b12a3a: imul rax, qword ptr [rbp - 8]
    rax = v12224;

    // 0x141b12a3f: add rdx, rax
    rdx = t171;

    // 0x141b12a42: sub rcx, rax
    rcx = t172;

    // 0x141b12a45: mov r8, qword ptr [rbp - 0x38]
    r8 = v10030;

    // 0x141b12a4d: add rcx, rdx
    rcx = v12236;

    // 0x141b12a61: add rcx, qword ptr [rbp - 0x120]
    rcx = t173;

    // 0x141b12a68: mov r12, qword ptr [rbp - 0x10]
    r12 = v8990;

    // 0x141b12a6c: imul rcx, r12
    rcx = t174;

    // 0x141b12a7a: sub rax, rcx
    rax = t175;

    // 0x141b12a7d: imul rax, rbx
    rax = v12295;

    // 0x141b12a81: mov r9, rbx
    r9 = v12098;

    // 0x141b12a84: add rax, rcx
    rax = t176;

    // 0x141b12a87: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9400;

    // 0x141b12a8b: sub rdx, rax
    rdx = t177;

    // 0x141b12a98: add rcx, rdx
    rcx = t178;

    // 0x141b12a9f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9497;

    // 0x141b12aa6: sub rdx, rax
    rdx = t179;

    // 0x141b12aa9: sub rdx, rcx
    rdx = v12343;

    // 0x141b12aac: mov rsi, rdx
    rsi = v12351;

    // 0x141b12ab9: add rdx, rsi
    rdx = t180;

    // 0x141b12ac0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9607;

    // 0x141b12ac4: sub rsi, rax
    rsi = t181;

    // 0x141b12ac7: sub rsi, rcx
    rsi = v12377;

    // 0x141b12aca: sub rsi, rdx
    rsi = v12385;

    // 0x141b12acd: mov rdi, rsi
    rdi = v12393;

    // 0x141b12ada: add rsi, rdi
    rsi = t182;

    // 0x141b12ae1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v10101;

    // 0x141b12ae8: sub rdi, rax
    rdi = t183;

    // 0x141b12aeb: sub rdi, rcx
    rdi = v12419;

    // 0x141b12aee: sub rdi, rdx
    rdi = v12427;

    // 0x141b12af1: sub rdi, rsi
    rdi = v12435;

    // 0x141b12af4: mov r11, rdi
    r11 = v12443;

    // 0x141b12b01: add rdi, r11
    rdi = t184;

    // 0x141b12b04: add rax, qword ptr [rbp - 0xd8]
    rax = t185;

    // 0x141b12b0b: add rax, rcx
    rax = v12463;

    // 0x141b12b0e: add rax, rdx
    rax = v12471;

    // 0x141b12b11: add rax, rsi
    rax = v12479;

    // 0x141b12b1e: add rcx, rax
    rcx = t186;

    // 0x141b12b21: mov rbx, r8
    rbx = v12252;

    // 0x141b12b28: add rcx, rdi
    rcx = v12497;

    // 0x141b12b32: or r9, r12
    r9 = t187;

    // 0x141b12b35: mov rax, r9
    rax = v12530;

    // 0x141b12b42: imul r9, rcx
    r9 = t188;

    // 0x141b12b50: lea rcx, [r9 + rsi]
    rcx = t189;

    // 0x141b12b62: imul rax, rdx
    rax = t190;

    // 0x141b12b66: sub r9, rcx
    r9 = v12541;

    // 0x141b12b69: add rdx, r9
    rdx = t191;

    // 0x141b12b70: sub r9, rdx
    r9 = v12559;

    // 0x141b12b73: lea rdi, [r9 + rsi]
    rdi = t192;

    // 0x141b12b7b: sub r9, rdi
    r9 = v12579;

    // 0x141b12b88: add r8, r9
    r8 = t193;

    // 0x141b12b8b: imul r8, qword ptr [rbp - 8]
    r8 = v12603;

    // 0x141b12b90: sub r9, r8
    r9 = t194;

    // 0x141b12b93: add r9, rsi
    r9 = t195;

    // 0x141b12b9a: add rax, qword ptr [rbp - 0xe0]
    rax = t196;

    // 0x141b12ba1: add rax, rcx
    rax = v12635;

    // 0x141b12ba4: add rax, rdx
    rax = v12643;

    // 0x141b12ba7: add rax, rdi
    rax = v12651;

    // 0x141b12baa: add rax, r8
    rax = t197;

    // 0x141b12bad: add rax, r9
    rax = v12667;

    // 0x141b12bba: add rcx, rax
    rcx = t198;

    // 0x141b12bbd: add rcx, qword ptr [rbp - 0x70]
    rcx = t199;

    // 0x141b12bc1: mov r12, r13
    r12 = v12003;

    // 0x141b12bcb: pop rbp
    rbp = v2057;

    // 0x140494511: mov rsp, r12
    rsp = v12701;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11649;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10993;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11129;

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
    rax = v11401;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11507;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11995;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12028;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12059;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12258;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140494521: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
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
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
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

    // 0x1403f84e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427755cf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427755e0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b10f28: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b10f3b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2792;

    // 0x141b10f57: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2813;

    // 0x141b10f66: cmp cl, 7
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141b10f6c: cmp dl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b10f74: cmp dl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b10f81: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2887;

    // 0x141b10f9f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x98714846f3713ca;

    // 0x141b10fa6: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2926;

    // 0x141b10fb2: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2939;

    // 0x141b10fc0: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2954;

    // 0x141b10fde: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3003;

    // 0x141b11006: test sil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b1100e: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b11017: cmp bl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x141b1101f: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141b11044: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2807;

    // 0x141b11062: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3246;

    // 0x141b11072: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1107c: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b110da: mov dword ptr [rbp - 0x18], r8d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x141b110e0: mov dword ptr [rbp - 0x48], ebx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141b1111d: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x141b11130: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3573;

    // 0x141b1113f: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11145: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1116f: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1117d: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1118d: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11199: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b111db: cmp r12w, r13w
    *(bytes<0>*)<sym> = 0x717;

    // 0x141b1121e: cmp cx, di
    *(bytes<0>*)<sym> = 0x3936;

    // 0x141b1123a: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = 0x3;

    // 0x141b11246: cmp bx, di
    *(bytes<0>*)<sym> = 0xf8e9;

    // 0x141b1127c: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141b11288: mov dword ptr [rbp - 0x30], r8d
    *(uint32_t*)0x7fff001fee00 = 0x4ea7;

    // 0x141b1128f: cmp r8w, di
    *(bytes<0>*)<sym> = 0xfde0;

    // 0x141b1129c: mov dword ptr [rbp - 0x28], r10d
    *(uint32_t*)0x7fff001fee08 = 0x1cea7;

    // 0x141b11309: mov dword ptr [rbp - 8], r12d
    *(uint32_t*)0x7fff001fee28 = 0x2535;

    // 0x141b1131a: cmp bx, dx
    *(bytes<0>*)<sym> = 0xc6ca;

    // 0x141b11321: cmp dword ptr [rbp - 0x20], 0x46ca
    *(bytes<0>*)<sym> = 0xffffb936;

    // 0x141b11334: cmp ax, dx
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x141b1133a: test cx, cx
    *(bytes<0>*)<sym> = 0x4;

    // 0x141b11367: cmp di, si
    *(bytes<0>*)<sym> = 0x3935;

    // 0x141b1136d: cmp di, r12w
    *(bytes<0>*)<sym> = 0x3000;

    // 0x141b1139b: cmp cx, word ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0xa;

    // 0x141b113b0: cmp cx, dx
    *(bytes<0>*)<sym> = 0x4;

    // 0x141b11456: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x41c000;

    // 0x141b11464: cmp r13w, word ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1146d: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11488: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0xff89c000;

    // 0x141b114a1: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x8e9f;

    // 0x141b114c2: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xbf8a;

    // 0x141b114e8: cmp di, si
    *(bytes<0>*)<sym> = 0x3800;

    // 0x141b11522: cmp si, dx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b11563: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5266;

    // 0x141b1158c: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5321;

    // 0x141b115a2: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5344;

    // 0x141b115b2: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v5365;

    // 0x141b115c7: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x67;
    *(uint8_t*)0x7fff001fed76 = 0xf4;
    *(uint8_t*)0x7fff001fed75 = 0x9e;
    *(uint8_t*)0x7fff001fed74 = 0xf2;
    *(uint8_t*)0x7fff001fed73 = 0x8f;
    *(uint8_t*)0x7fff001fed72 = 0x4e;
    *(uint8_t*)0x7fff001fed71 = 0x14;
    *(uint64_t*)0x7fff001fed70 = v5380;

    // 0x141b115df: lea r10d, [rdi + r9]
    *(bytes<0>*)<sym> = t284;

    // 0x141b115e3: and r10d, ecx
    *(bytes<0>*)<sym> = t285;

    // 0x141b115ec: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t286;
    *(uint8_t*)0x7fff001fed8e = t287;
    *(uint8_t*)0x7fff001fed8d = t288;
    *(uint8_t*)0x7fff001fed8c = t289;
    *(uint8_t*)0x7fff001fed8b = t290;
    *(uint8_t*)0x7fff001fed8a = t291;
    *(uint8_t*)0x7fff001fed89 = t292;
    *(uint64_t*)0x7fff001fed88 = v5406;

    // 0x141b115ff: cmp esi, r10d
    *(bytes<0>*)<sym> = t293;

    // 0x141b11605: add edx, ecx
    *(bytes<0>*)<sym> = t294;

    // 0x141b11607: lea esi, [rdx + rdi]
    *(bytes<0>*)<sym> = t295;

    // 0x141b11618: and ebx, esi
    *(bytes<0>*)<sym> = t296;

    // 0x141b11624: cmp edi, ebx
    *(bytes<0>*)<sym> = t297;

    // 0x141b1162a: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x2;
    *(uint8_t*)0x7fff001fed5e = 0x36;
    *(uint8_t*)0x7fff001fed5d = 0x61;
    *(uint8_t*)0x7fff001fed5c = 0x9a;
    *(uint8_t*)0x7fff001fed5b = 0xd5;
    *(uint8_t*)0x7fff001fed5a = 0xd7;
    *(uint8_t*)0x7fff001fed59 = 0x8;
    *(uint64_t*)0x7fff001fed58 = v5529;

    // 0x141b11635: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t298;
    *(uint8_t*)0x7fff001feda6 = t299;
    *(uint8_t*)0x7fff001feda5 = t300;
    *(uint8_t*)0x7fff001feda4 = t301;
    *(uint8_t*)0x7fff001feda3 = t302;
    *(uint8_t*)0x7fff001feda2 = t303;
    *(uint8_t*)0x7fff001feda1 = t304;
    *(uint64_t*)0x7fff001feda0 = v5542;

    // 0x141b11643: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t305;
    *(uint8_t*)0x7fff001fecde = t306;
    *(uint8_t*)0x7fff001fecdd = t307;
    *(uint8_t*)0x7fff001fecdc = t308;
    *(uint8_t*)0x7fff001fecdb = t309;
    *(uint8_t*)0x7fff001fecda = t310;
    *(uint8_t*)0x7fff001fecd9 = t311;
    *(uint64_t*)0x7fff001fecd8 = v5555;

    // 0x141b11651: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v5568;

    // 0x141b1165f: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t312;
    *(uint8_t*)0x7fff001fecce = t313;
    *(uint8_t*)0x7fff001feccd = t314;
    *(uint8_t*)0x7fff001feccc = t315;
    *(uint8_t*)0x7fff001feccb = t316;
    *(uint8_t*)0x7fff001fecca = t317;
    *(uint8_t*)0x7fff001fecc9 = t318;
    *(uint64_t*)0x7fff001fecc8 = v5581;

    // 0x141b1166d: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t319;
    *(uint8_t*)0x7fff001fed6e = t320;
    *(uint8_t*)0x7fff001fed6d = t321;
    *(uint8_t*)0x7fff001fed6c = t322;
    *(uint8_t*)0x7fff001fed6b = t323;
    *(uint8_t*)0x7fff001fed6a = t324;
    *(uint8_t*)0x7fff001fed69 = t325;
    *(uint64_t*)0x7fff001fed68 = v5594;

    // 0x141b1167b: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t326;
    *(uint8_t*)0x7fff001fecc6 = t327;
    *(uint8_t*)0x7fff001fecc5 = t328;
    *(uint8_t*)0x7fff001fecc4 = t329;
    *(uint8_t*)0x7fff001fecc3 = t330;
    *(uint8_t*)0x7fff001fecc2 = t331;
    *(uint8_t*)0x7fff001fecc1 = t332;
    *(uint64_t*)0x7fff001fecc0 = v5607;

    // 0x141b116a3: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t333;

    // 0x141b116ac: and eax, ecx
    *(bytes<0>*)<sym> = t334;

    // 0x141b116ae: or eax, r11d
    *(bytes<0>*)<sym> = t335;

    // 0x141b116b1: add eax, esi
    *(bytes<0>*)<sym> = t336;

    // 0x141b116fb: cmp dl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11702: cmp dl, sil
    *(bytes<0>*)<sym> = 0x3;

    // 0x141b11748: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x3;

    // 0x141b11753: cmp r11b, r13b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141b11780: cmp r14b, r13b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141b1178a: test dil, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x141b11798: cmp al, r13b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141b117a4: test sil, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b117e1: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5826;

    // 0x141b117f1: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0xe;
    *(uint8_t*)0x7fff001fed92 = 0x70;
    *(uint8_t*)0x7fff001fed91 = 0xc8;
    *(uint8_t*)0x7fff001fed90 = 0xdd;
    *(uint32_t*)0x7fff001fed90 = 0xe70c8dd;

    // 0x141b117fb: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0xe;
    *(uint8_t*)0x7fff001fecea = 0x70;
    *(uint8_t*)0x7fff001fece9 = 0xc8;
    *(uint64_t*)0x7fff001fece8 = v6188;

    // 0x141b11813: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0xe;
    *(uint8_t*)0x7fff001fecf2 = 0x70;
    *(uint8_t*)0x7fff001fecf1 = 0xc8;
    *(uint64_t*)0x7fff001fecf0 = v6147;

    // 0x141b11821: cmp dx, cx
    *(bytes<0>*)<sym> = 0xdd;

    // 0x141b1182c: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11842: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11849: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1189e: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6447;

    // 0x141b118bd: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x48;
    *(uint8_t*)0x7fff001fedc8 = 0xdd;
    *(uint32_t*)0x7fff001fedc8 = 0x48dd;

    // 0x141b118cc: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x1c;
    *(uint64_t*)0x7fff001fed78 = v6501;

    // 0x141b118df: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b118fc: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141b118ff: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11903: mov dword ptr [rbp - 0x9c], r13d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x1c;
    *(uint8_t*)0x7fff001fed94 = 0xe1;
    *(uint32_t*)0x7fff001fed94 = 0x1ce1;

    // 0x141b11919: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0xe;
    *(uint8_t*)0x7fff001fee0a = 0x70;
    *(uint8_t*)0x7fff001fee09 = 0xc8;
    *(uint64_t*)0x7fff001fee08 = v6630;

    // 0x141b11944: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6687;

    // 0x141b11952: lea r12d, [rcx + 0xc]
    *(bytes<0>*)<sym> = t337;

    // 0x141b1195b: and r12d, eax
    *(bytes<0>*)<sym> = t338;

    // 0x141b1196a: cmp r12d, 0xc
    *(bytes<0>*)<sym> = t339;

    // 0x141b11971: add eax, ecx
    *(bytes<0>*)<sym> = t340;

    // 0x141b11986: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t341;

    // 0x141b1198f: and edi, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x141b11991: add edi, esi
    *(bytes<0>*)<sym> = t343;

    // 0x141b11a23: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x37;
    *(uint8_t*)0x7fff001fed06 = 0x19;
    *(uint8_t*)0x7fff001fed05 = 0x6b;
    *(uint8_t*)0x7fff001fed04 = 0x80;
    *(uint8_t*)0x7fff001fed03 = 0x6b;
    *(uint8_t*)0x7fff001fed02 = 0xe1;
    *(uint8_t*)0x7fff001fed01 = 0xe3;
    *(uint64_t*)0x7fff001fed00 = v6972;

    // 0x141b11a56: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v6948;

    // 0x141b11a6a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xa6;
    *(uint8_t*)0x7fff001fecfe = 0xcd;
    *(uint8_t*)0x7fff001fecfd = 0xd8;
    *(uint8_t*)0x7fff001fecfc = 0xc4;
    *(uint8_t*)0x7fff001fecfb = 0x9c;
    *(uint8_t*)0x7fff001fecfa = 0xe6;
    *(uint8_t*)0x7fff001fecf9 = 0xab;
    *(uint64_t*)0x7fff001fecf8 = v7063;

    // 0x141b11ab8: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xa;
    *(uint8_t*)0x7fff001fed0e = 0x84;
    *(uint8_t*)0x7fff001fed0d = 0x6c;
    *(uint8_t*)0x7fff001fed0c = 0x64;
    *(uint8_t*)0x7fff001fed0b = 0x4a;
    *(uint8_t*)0x7fff001fed0a = 0x96;
    *(uint8_t*)0x7fff001fed09 = 0xdf;
    *(uint64_t*)0x7fff001fed08 = v7164;

    // 0x141b11aeb: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7224;

    // 0x141b11b6e: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xe;
    *(uint8_t*)0x7fff001fed1a = 0x70;
    *(uint8_t*)0x7fff001fed19 = 0xc8;
    *(uint64_t*)0x7fff001fed18 = v6468;

    // 0x141b11bc7: cmp word ptr [rbp - 0x68], si
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x141b11bdb: cmp r13w, si
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b11c08: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7646;

    // 0x141b11c37: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t344;
    *(uint8_t*)0x7fff001fee1e = t345;
    *(uint8_t*)0x7fff001fee1d = t346;
    *(uint8_t*)0x7fff001fee1c = t347;
    *(uint8_t*)0x7fff001fee1b = t348;
    *(uint8_t*)0x7fff001fee1a = t349;
    *(uint8_t*)0x7fff001fee19 = t350;
    *(uint64_t*)0x7fff001fee18 = v7708;

    // 0x141b11c3e: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v7727;

    // 0x141b11cac: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7848;

    // 0x141b11cc1: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t351;
    *(uint8_t*)0x7fff001fedbe = t352;
    *(uint8_t*)0x7fff001fedbd = t353;
    *(uint8_t*)0x7fff001fedbc = t354;
    *(uint8_t*)0x7fff001fedbb = t355;
    *(uint8_t*)0x7fff001fedba = t356;
    *(uint8_t*)0x7fff001fedb9 = t357;
    *(uint64_t*)0x7fff001fedb8 = v7883;

    // 0x141b11cc9: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v7898;

    // 0x141b11cd1: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v7913;

    // 0x141b11d2e: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11d35: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x7a36c;

    // 0x141b11d89: cmp qword ptr [rbp - 0x10], r15
    *(bytes<0>*)<sym> = v7848;

    // 0x141b11d90: cmp rsi, r15
    *(bytes<0>*)<sym> = v7937;

    // 0x141b11da3: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x684b1;

    // 0x141b11dc0: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11dce: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11e11: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xffeba97e;

    // 0x141b11e24: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11e31: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b11e60: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x51;
    *(uint8_t*)0x7fff001fed86 = 0x5a;
    *(uint8_t*)0x7fff001fed85 = 0x8;
    *(uint8_t*)0x7fff001fed84 = 0xd0;
    *(uint8_t*)0x7fff001fed83 = 0x96;
    *(uint8_t*)0x7fff001fed82 = 0x27;
    *(uint8_t*)0x7fff001fed81 = 0xa3;
    *(uint64_t*)0x7fff001fed80 = v8560;

    // 0x141b11f47: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t358;
    *(uint8_t*)0x7fff001fed16 = t359;
    *(uint8_t*)0x7fff001fed15 = t360;
    *(uint8_t*)0x7fff001fed14 = t361;
    *(uint8_t*)0x7fff001fed13 = t362;
    *(uint8_t*)0x7fff001fed12 = t363;
    *(uint8_t*)0x7fff001fed11 = t364;
    *(uint64_t*)0x7fff001fed10 = v8820;

    // 0x141b11f9f: cmp r9, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x141b11fdf: and r9d, esi
    *(bytes<0>*)<sym> = t366;

    // 0x141b11fe5: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t367;
    *(uint8_t*)0x7fff001fee26 = t368;
    *(uint8_t*)0x7fff001fee25 = t369;
    *(uint8_t*)0x7fff001fee24 = t370;
    *(uint8_t*)0x7fff001fee23 = t371;
    *(uint8_t*)0x7fff001fee22 = t372;
    *(uint8_t*)0x7fff001fee21 = t373;
    *(uint64_t*)0x7fff001fee20 = v8990;

    // 0x141b12057: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xa8;
    *(uint8_t*)0x7fff001fed3e = 0xbe;
    *(uint8_t*)0x7fff001fed3d = 0xbc;
    *(uint8_t*)0x7fff001fed3c = 0xa1;
    *(uint8_t*)0x7fff001fed3b = 0x8d;
    *(uint8_t*)0x7fff001fed3a = 0xac;
    *(uint8_t*)0x7fff001fed39 = 0x94;
    *(uint64_t*)0x7fff001fed38 = v9123;

    // 0x141b12075: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x5b;
    *(uint8_t*)0x7fff001fed36 = 0x5e;
    *(uint8_t*)0x7fff001fed35 = 0x8c;
    *(uint8_t*)0x7fff001fed34 = 0x14;
    *(uint8_t*)0x7fff001fed33 = 0xd6;
    *(uint8_t*)0x7fff001fed32 = 0xf2;
    *(uint8_t*)0x7fff001fed31 = 0xb5;
    *(uint64_t*)0x7fff001fed30 = v9163;

    // 0x141b120b5: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0xe;
    *(uint8_t*)0x7fff001fed22 = 0x70;
    *(uint8_t*)0x7fff001fed21 = 0xc8;
    *(uint64_t*)0x7fff001fed20 = v9083;

    // 0x141b120f9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9311;

    // 0x141b12131: mov dword ptr [r14 + rcx], ebx
    *(uint8_t*)0x7fff001fed9b = 0xe;
    *(uint8_t*)0x7fff001fed9a = 0x70;
    *(uint8_t*)0x7fff001fed99 = 0xc8;
    *(uint8_t*)0x7fff001fed98 = 0xde;
    *(uint32_t*)0x7fff001fed98 = 0xe70c8de;

    // 0x141b12148: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x15;
    *(uint8_t*)0x7fff001fedbe = 0xa5;
    *(uint8_t*)0x7fff001fedbd = 0x26;
    *(uint8_t*)0x7fff001fedbc = 0x79;
    *(uint8_t*)0x7fff001fedbb = 0x8;
    *(uint8_t*)0x7fff001fedba = 0x13;
    *(uint8_t*)0x7fff001fedb9 = 0xf4;
    *(uint64_t*)0x7fff001fedb8 = v9400;

    // 0x141b12193: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9506;

    // 0x141b121a1: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x6b;
    *(uint8_t*)0x7fff001fedae = 0x92;
    *(uint8_t*)0x7fff001fedad = 0xe2;
    *(uint8_t*)0x7fff001fedac = 0xe1;
    *(uint8_t*)0x7fff001fedab = 0xde;
    *(uint8_t*)0x7fff001fedaa = 0x6c;
    *(uint8_t*)0x7fff001feda9 = 0xd7;
    *(uint64_t*)0x7fff001feda8 = v9497;

    // 0x141b121d3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9592;

    // 0x141b121dd: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xa7;
    *(uint8_t*)0x7fff001fedb6 = 0xda;
    *(uint8_t*)0x7fff001fedb5 = 0xef;
    *(uint8_t*)0x7fff001fedb4 = 0xea;
    *(uint8_t*)0x7fff001fedb3 = 0x79;
    *(uint8_t*)0x7fff001fedb2 = 0x3;
    *(uint8_t*)0x7fff001fedb1 = 0x2a;
    *(uint64_t*)0x7fff001fedb0 = v9607;

    // 0x141b122a6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9837;

    // 0x141b122bb: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9871;

    // 0x141b1231b: mov qword ptr [r13 + r11], rcx
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v9970;

    // 0x141b1233a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x42dfd69eab5b3d86;

    // 0x141b12351: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10030;

    // 0x141b12384: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xa7;
    *(uint8_t*)0x7fff001fed2e = 0xa2;
    *(uint8_t*)0x7fff001fed2d = 0xb2;
    *(uint8_t*)0x7fff001fed2c = 0x95;
    *(uint8_t*)0x7fff001fed2b = 0x8a;
    *(uint8_t*)0x7fff001fed2a = 0xc2;
    *(uint8_t*)0x7fff001fed29 = 0x36;
    *(uint64_t*)0x7fff001fed28 = v10101;

    // 0x141b123b2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t374;
    *(uint8_t*)0x7fff001fedc6 = t375;
    *(uint8_t*)0x7fff001fedc5 = t376;
    *(uint8_t*)0x7fff001fedc4 = t377;
    *(uint8_t*)0x7fff001fedc3 = t378;
    *(uint8_t*)0x7fff001fedc2 = t379;
    *(uint8_t*)0x7fff001fedc1 = t380;
    *(uint64_t*)0x7fff001fedc0 = v10167;

    // 0x141b123f7: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xfe;
    *(uint8_t*)0x7fff001fee1c = 0xfd;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xfe;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v10228;

    // 0x141b1240f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10266;

    // 0x141b124b0: cmp word ptr [rbp - 0x68], r14w
    *(bytes<0>*)<sym> = 0x4800;

    // 0x141b124d6: cmp word ptr [rbp - 0x9c], r15w
    *(bytes<0>*)<sym> = 0xde83;

    // 0x141b124e2: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x217d;

    // 0x141b1256f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t381;
    *(uint8_t*)0x7fff001fedd6 = t382;
    *(uint8_t*)0x7fff001fedd5 = t383;
    *(uint8_t*)0x7fff001fedd4 = t384;
    *(uint8_t*)0x7fff001fedd3 = t385;
    *(uint8_t*)0x7fff001fedd2 = t386;
    *(uint8_t*)0x7fff001fedd1 = t387;
    *(uint64_t*)0x7fff001fedd0 = v10720;

    // 0x141b127d5: and ebx, r15d
    *(bytes<0>*)<sym> = t388;

    // 0x141b127e1: and eax, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x141b12817: cmp dword ptr [rbp - 0x150], ebx
    *(bytes<0>*)<sym> = 0xff8f3800;

    // 0x141b12824: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1283a: test r10d, r10d
    *(bytes<0>*)<sym> = 0x7;

    // 0x141b12842: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b12850: mov qword ptr [r10], r8
    *(uint8_t*)0x7fff001fee47 = t390;
    *(uint8_t*)0x7fff001fee46 = t391;
    *(uint8_t*)0x7fff001fee45 = t392;
    *(uint8_t*)0x7fff001fee44 = t393;
    *(uint8_t*)0x7fff001fee43 = t394;
    *(uint8_t*)0x7fff001fee42 = t395;
    *(uint8_t*)0x7fff001fee41 = t396;
    *(uint64_t*)0x7fff001fee40 = v11636;

    // 0x141b12857: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
    *(uint64_t*)0x7fff001fee48 = v11649;

    // 0x141b1285b: mov qword ptr [r10 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t404;
    *(uint8_t*)0x7fff001fee8e = t405;
    *(uint8_t*)0x7fff001fee8d = t406;
    *(uint8_t*)0x7fff001fee8c = t407;
    *(uint8_t*)0x7fff001fee8b = t408;
    *(uint8_t*)0x7fff001fee8a = t409;
    *(uint8_t*)0x7fff001fee89 = t410;
    *(uint64_t*)0x7fff001fee88 = v10993;

    // 0x141b1285f: mov qword ptr [r10 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t411;
    *(uint8_t*)0x7fff001feece = t412;
    *(uint8_t*)0x7fff001feecd = t413;
    *(uint8_t*)0x7fff001feecc = t414;
    *(uint8_t*)0x7fff001feecb = t415;
    *(uint8_t*)0x7fff001feeca = t416;
    *(uint8_t*)0x7fff001feec9 = t417;
    *(uint64_t*)0x7fff001feec8 = v11129;

    // 0x141b12866: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t418;
    *(uint8_t*)0x7fff001fef36 = t419;
    *(uint8_t*)0x7fff001fef35 = t420;
    *(uint8_t*)0x7fff001fef34 = t421;
    *(uint8_t*)0x7fff001fef33 = t422;
    *(uint8_t*)0x7fff001fef32 = t423;
    *(uint8_t*)0x7fff001fef31 = t424;
    *(uint64_t*)0x7fff001fef30 = v11401;

    // 0x141b1286d: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t425;
    *(uint8_t*)0x7fff001fef46 = t426;
    *(uint8_t*)0x7fff001fef45 = t427;
    *(uint8_t*)0x7fff001fef44 = t428;
    *(uint8_t*)0x7fff001fef43 = t429;
    *(uint8_t*)0x7fff001fef42 = t430;
    *(uint8_t*)0x7fff001fef41 = t431;
    *(uint64_t*)0x7fff001fef40 = v11507;

    // 0x141b12967: mov qword ptr [r10 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = t432;
    *(uint8_t*)0x7fff001fef4e = t433;
    *(uint8_t*)0x7fff001fef4d = t434;
    *(uint8_t*)0x7fff001fef4c = t435;
    *(uint8_t*)0x7fff001fef4b = t436;
    *(uint8_t*)0x7fff001fef4a = t437;
    *(uint8_t*)0x7fff001fef49 = t438;
    *(uint64_t*)0x7fff001fef48 = v11995;

    // 0x141b1298a: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t439;
    *(uint8_t*)0x7fff001fef66 = t440;
    *(uint8_t*)0x7fff001fef65 = t441;
    *(uint8_t*)0x7fff001fef64 = t442;
    *(uint8_t*)0x7fff001fef63 = t443;
    *(uint8_t*)0x7fff001fef62 = t444;
    *(uint8_t*)0x7fff001fef61 = t445;
    *(uint64_t*)0x7fff001fef60 = v12028;

    // 0x141b129ad: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t446;
    *(uint8_t*)0x7fff001fef96 = t447;
    *(uint8_t*)0x7fff001fef95 = t448;
    *(uint8_t*)0x7fff001fef94 = t449;
    *(uint8_t*)0x7fff001fef93 = t450;
    *(uint8_t*)0x7fff001fef92 = t451;
    *(uint8_t*)0x7fff001fef91 = t452;
    *(uint64_t*)0x7fff001fef90 = v12059;

    // 0x141b12a50: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t453;
    *(uint8_t*)0x7fff001fef9e = t454;
    *(uint8_t*)0x7fff001fef9d = t455;
    *(uint8_t*)0x7fff001fef9c = t456;
    *(uint8_t*)0x7fff001fef9b = t457;
    *(uint8_t*)0x7fff001fef9a = t458;
    *(uint8_t*)0x7fff001fef99 = t459;
    *(uint64_t*)0x7fff001fef98 = v12258;

    // 0x141b12b2b: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t460;
    *(uint8_t*)0x7fff001fefde = t461;
    *(uint8_t*)0x7fff001fefdd = t462;
    *(uint8_t*)0x7fff001fefdc = t463;
    *(uint8_t*)0x7fff001fefdb = t464;
    *(uint8_t*)0x7fff001fefda = t465;
    *(uint8_t*)0x7fff001fefd9 = t466;
    *(uint64_t*)0x7fff001fefd8 = v12511;

    // 0x140494514: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x140494519;

    // 0x140494521: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x140494525;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t467;
    *(uint8_t*)0x515a08d09627a36c = t467;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t468;
    *(uint8_t*)0x515a08d09627a36c = t468;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t469;
    *(uint8_t*)0x515a08d09627a36c = t469;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t470;
    *(uint8_t*)0x515a08d09627a36c = t470;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t471;
    *(uint8_t*)0x515a08d09627a36c = t471;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t472;
    *(uint8_t*)0x515a08d09627a36c = t472;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t473;
    *(uint8_t*)0x515a08d09627a36c = t473;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t474;
    *(uint8_t*)0x515a08d09627a36c = t474;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t475;
    *(uint8_t*)0x515a08d09627a36c = t475;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t476;
    *(uint8_t*)0x515a08d09627a36c = t476;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t477;
    *(uint8_t*)0x515a08d09627a36c = t477;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t478;
    *(uint8_t*)0x515a08d09627a36c = t478;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t479;
    *(uint8_t*)0x515a08d09627a36c = t479;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t480;
    *(uint8_t*)0x515a08d09627a36c = t480;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t481;
    *(uint8_t*)0x515a08d09627a36c = t481;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t482;
    *(uint8_t*)0x515a08d09627a36c = t482;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t483;
    *(uint8_t*)0x515a08d09627a36c = t483;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t484;
    *(uint8_t*)0x515a08d09627a36c = t484;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t485;
    *(uint8_t*)0x515a08d09627a36c = t485;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t486;
    *(uint8_t*)0x515a08d09627a36c = t486;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t487;
    *(uint8_t*)0x515a08d09627a36c = t487;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t488;
    *(uint8_t*)0x515a08d09627a36c = t488;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t489;
    *(uint8_t*)0x515a08d09627a36c = t489;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t490;
    *(uint8_t*)0x515a08d09627a36c = t490;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t491;
    *(uint8_t*)0x515a08d09627a36c = t491;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t492;
    *(uint8_t*)0x515a08d09627a36c = t492;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t493;
    *(uint8_t*)0x515a08d09627a36c = t493;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t494;
    *(uint8_t*)0x515a08d09627a36c = t494;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t495;
    *(uint8_t*)0x515a08d09627a36c = t495;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t496;
    *(uint8_t*)0x515a08d09627a36c = t496;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t497;
    *(uint8_t*)0x515a08d09627a36c = t497;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t498;
    *(uint8_t*)0x515a08d09627a36c = t498;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t499;
    *(uint8_t*)0x515a08d09627a36c = t499;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t500;
    *(uint8_t*)0x515a08d09627a36c = t500;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t501;
    *(uint8_t*)0x515a08d09627a36c = t501;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t502;
    *(uint8_t*)0x515a08d09627a36c = t502;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t503;
    *(uint8_t*)0x515a08d09627a36c = t503;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t504;
    *(uint8_t*)0x515a08d09627a36c = t504;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t505;
    *(uint8_t*)0x515a08d09627a36c = t505;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t506;
    *(uint8_t*)0x515a08d09627a36c = t506;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t507;
    *(uint8_t*)0x515a08d09627a36c = t507;
```
