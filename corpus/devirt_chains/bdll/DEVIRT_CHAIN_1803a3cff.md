# Devirtualized pseudocode — chain bdll_1803a3cff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a3cff` |
| seed | `0xee84b323f6460d25` |
| insns_emulated | `4444` |
| expected_insns | `3445` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x11e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1903 |
| raw mem_writes | 6585 |
| stmts after lifting | 3986 |
| constant-only writes before fold | 2494 |
| constant-only writes after fold  | 2494 |
| byte-stores coalesced | 196 |
| stmts killed by DCE | 1702 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x11e8
```

## CSE common sub-expressions

```
    t1 = (v3679 ^ v3552)
    t2 = (v3813 ^ v3552)
    t3 = (v4011 ^ v3552)
    t4 = (v3552 - v4030)
    t5 = (v5044 ^ v5082)
    t6 = (v5091 - v5084)
    t7 = (v5329 ^ v5082)
    t8 = (v5346 - v5339)
    t9 = (v5361 + v5353)
   t10 = (v5392 - v5371)
   t11 = (v5408 + v5400)
   t12 = (v5371 + v5339)
   t13 = (v5426 + v5418)
   t14 = (v6471 - v6469)
   t15 = (v6473 + v6462)
   t16 = (v6489 + v6481)
   t17 = (v6544 + v6160)
   t18 = (v6578 - v6564)
   t19 = (v6586 + v6594)
   t20 = (v6612 + v6564)
   t21 = (v9818 - v9820)
   t22 = (v10340 ^ v10338)
   t23 = (v10342 * v10338)
   t24 = (v10353 >> 0x3c)
   t25 = (v10362 >> 0x20)
   t26 = (v10364 >> (zext<64>(extract<7:0>(v10355)) & 0x3f))
   t27 = (v10380 ^ v10378)
   t28 = (v10382 * v10378)
   t29 = (v10393 >> 0x3c)
   t30 = (v10402 >> 0x20)
   t31 = (v10404 >> (zext<64>(extract<7:0>(v10395)) & 0x3f))
   t32 = (v10371 ^ v10349)
   t33 = (v10418 * v10338)
   t34 = (v10411 ^ v10389)
   t35 = (v10429 * v10378)
   t36 = (v10425 ^ v10436)
   t37 = (v10447 ^ v10440)
   t38 = (v10458 ^ v10456)
   t39 = (v10460 * v10456)
   t40 = (v10471 >> 0x3c)
   t41 = (v10480 >> 0x20)
   t42 = (v10482 >> (zext<64>(extract<7:0>(v10473)) & 0x3f))
   t43 = (v10489 ^ v10467)
   t44 = (v10496 * v10456)
   t45 = (v10503 ^ v10436)
   t46 = (v10514 ^ v10507)
   t47 = (v10516 | v10449)
   t48 = concat(0x0, ((v10543 == 1) ? 0x1 : 0x0))
   t49 = (v10549 ^ v10547)
   t50 = (v10551 * v10547)
   t51 = (v10562 >> 0x3c)
   t52 = (v10571 >> 0x20)
   t53 = (v10573 >> (zext<64>(extract<7:0>(v10564)) & 0x3f))
   t54 = (v10580 ^ v10558)
   t55 = (v10587 * v10547)
   t56 = (v10594 ^ v10436)
   t57 = concat(0x0, ((v10613 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v10619)
   t59 = zext<?>(v10759)
   t60 = zext<?>(v10762)
   t61 = zext<?>(v10770)
   t62 = zext<?>(v10779)
   t63 = zext<?>(v10782)
   t64 = zext<?>(v10790)
   t65 = zext<?>(v10799)
   t66 = zext<?>(v10808)
   t67 = zext<?>(v10817)
   t68 = (v10825 >> 0x18)
   t69 = (v10834 >> 0x17)
   t70 = zext<?>(v10843)
   t71 = concat(0x0, ((v10860 == 1) ? 0x1 : 0x0))
   t72 = concat(0x0, (((~(v10877) & ~(v10881)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v10885)
   t74 = zext<?>(v10888)
   t75 = zext<?>(v10899)
   t76 = zext<?>(v10908)
   t77 = (v10909 << 0x18)
   t78 = (v10818 | v10919)
   t79 = zext<?>(v10933)
   t80 = zext<?>(v10938)
   t81 = zext<?>(v10946)
   t82 = (v10954 >> 0x30)
   t83 = (v10757 >> 0x2f)
   t84 = zext<?>(v10970)
   t85 = concat(0x0, ((v10987 == 1) ? 0x1 : 0x0))
   t86 = concat(0x0, ((v11007 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v11011)
   t88 = zext<?>(v11019)
   t89 = zext<?>(v11034)
   t90 = concat(0x0, ((v11040 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v11044)
   t92 = concat(0x0, (((~(v11061) & ~(v11065)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v11069)
   t94 = zext<?>(v11077)
   t95 = zext<?>(v11086)
   t96 = zext<?>(v11095)
   t97 = zext<?>(v11104)
   t98 = (v11105 << 0x30)
   t99 = (v10926 & v11120)
  t100 = (v11122 | v11113)
  t101 = (v11136 - v11129)
  t102 = (v11168 - v11129)
  t103 = (v11129 + v11164)
  t104 = -(v11178)
  t105 = (v11170 - v11192)
  t106 = (v11196 - v11164)
  t107 = (v11164 + v11192)
  t108 = (v11138 - v11212)
  t109 = (v11192 + v11178)
  t110 = (v11474 * v11493)
  t111 = (v11455 - v11495)
  t112 = (v11516 + v11506)
  t113 = (v11506 - v11526)
  t114 = (v11538 + v11530)
  t115 = (v11518 - v11526)
  t116 = (v11514 + v11403)
  t117 = (v11556 + v11526)
  t118 = (v11835 - v11713)
  t119 = (v11837 - v11831)
  t120 = (v11853 + v11845)
  t121 = (v11805 - v11919)
  t122 = (v11931 + v11923)
  t123 = (v11911 - v11919)
  t124 = concat(extract<63:8>(v11960), 0x1)
  t125 = (v12237 * v10627)
  t126 = (v12260 - v12245)
  t127 = (v12278 - v12339)
  t128 = zext<?>(v12505)
  t129 = zext<?>(v12512)
  t130 = zext<?>(v12515)
  t131 = zext<?>(v12523)
  t132 = zext<?>(v12534)
  t133 = zext<?>(v12587)
  t134 = zext<?>(v12595)
  t135 = zext<?>(v12603)
  t136 = (v12503 >> 0x18)
  t137 = (v12618 >> 0x18)
  t138 = concat(0x0, (((~(v12636) & ~(v12640)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v12657)
  t140 = concat(0x0, (((~(v12676) & ~(v12680)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v12691)
  t142 = zext<?>(v12700)
  t143 = zext<?>(v12716)
  t144 = concat(0x0, (((~(v12736) & ~(v12740)) == 1) ? 0x1 : 0x0))
  t145 = (v12891 >> 0x17)
  t146 = zext<?>(v12902)
  t147 = zext<?>(v12912)
  t148 = zext<?>(v12915)
  t149 = zext<?>(v12923)
  t150 = zext<?>(v12936)
  t151 = (v12945 << 0x18)
  t152 = (v12604 | v12955)
  t153 = zext<?>(v12980)
  t154 = zext<?>(v12988)
  t155 = (v12996 >> 0x30)
  t156 = (v13016 >> 0x30)
  t157 = zext<?>(v13032)
  t158 = zext<?>(v13035)
  t159 = concat(0x0, ((v13056 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v13060)
  t161 = zext<?>(v13076)
  t162 = concat(0x0, (((~(v13093) & ~(v13097)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v13101)
  t164 = concat(0x0, ((v13121 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v13125)
  t166 = concat(0x0, (((~(v13142) & ~(v13146)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v13150)
  t168 = zext<?>(v13158)
  t169 = zext<?>(v13167)
  t170 = zext<?>(v13175)
  t171 = zext<?>(v13178)
  t172 = (v13181 >> 0x2f)
  t173 = zext<?>(v13190)
  t174 = concat(0x0, (((~(v13207) & ~(v13211)) == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, ((v13385 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v13389)
  t177 = zext<?>(v13397)
  t178 = zext<?>(v13405)
  t179 = zext<?>(v13414)
  t180 = zext<?>(v13423)
  t181 = zext<?>(v13432)
  t182 = zext<?>(v13441)
  t183 = (v12962 & v13450)
  t184 = (v13442 << 0x30)
  t185 = (v13452 + v13466)
  t186 = (v13478 + v13459)
  t187 = (v13498 + v13466)
  t188 = (v13486 - v13510)
  t189 = (v13526 - v13510)
  t190 = (v13534 - v13522)
  t191 = (v13550 + v13542)
  t192 = (v13562 - v13522)
  t193 = (v13580 + v12245)
  t194 = (v13588 + v13510)
  t195 = (v13604 + v13522)
  t196 = (v13671 - v13669)
  t197 = extract<63:56>(v2059)
  t198 = extract<55:48>(v2059)
  t199 = extract<47:40>(v2059)
  t200 = extract<39:32>(v2059)
  t201 = extract<31:24>(v2059)
  t202 = extract<23:16>(v2059)
  t203 = extract<15:8>(v2059)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2056)
  t212 = extract<55:48>(v2056)
  t213 = extract<47:40>(v2056)
  t214 = extract<39:32>(v2056)
  t215 = extract<31:24>(v2056)
  t216 = extract<23:16>(v2056)
  t217 = extract<15:8>(v2056)
  t218 = extract<63:56>(v2048)
  t219 = extract<55:48>(v2048)
  t220 = extract<47:40>(v2048)
  t221 = extract<39:32>(v2048)
  t222 = extract<31:24>(v2048)
  t223 = extract<23:16>(v2048)
  t224 = extract<15:8>(v2048)
  t225 = extract<63:56>(v2049)
  t226 = extract<55:48>(v2049)
  t227 = extract<47:40>(v2049)
  t228 = extract<39:32>(v2049)
  t229 = extract<31:24>(v2049)
  t230 = extract<23:16>(v2049)
  t231 = extract<15:8>(v2049)
  t232 = extract<63:56>(v2055)
  t233 = extract<55:48>(v2055)
  t234 = extract<47:40>(v2055)
  t235 = extract<39:32>(v2055)
  t236 = extract<31:24>(v2055)
  t237 = extract<23:16>(v2055)
  t238 = extract<15:8>(v2055)
  t239 = extract<63:56>(v2054)
  t240 = extract<55:48>(v2054)
  t241 = extract<47:40>(v2054)
  t242 = extract<39:32>(v2054)
  t243 = extract<31:24>(v2054)
  t244 = extract<23:16>(v2054)
  t245 = extract<15:8>(v2054)
  t246 = extract<63:56>(v2051)
  t247 = extract<55:48>(v2051)
  t248 = extract<47:40>(v2051)
  t249 = extract<39:32>(v2051)
  t250 = extract<31:24>(v2051)
  t251 = extract<23:16>(v2051)
  t252 = extract<15:8>(v2051)
  t253 = extract<63:56>(v2247)
  t254 = extract<55:48>(v2247)
  t255 = extract<47:40>(v2247)
  t256 = extract<39:32>(v2247)
  t257 = extract<31:24>(v2247)
  t258 = extract<23:16>(v2247)
  t259 = extract<15:8>(v2247)
  t260 = extract<63:56>(v2058)
  t261 = extract<55:48>(v2058)
  t262 = extract<47:40>(v2058)
  t263 = extract<39:32>(v2058)
  t264 = extract<31:24>(v2058)
  t265 = extract<23:16>(v2058)
  t266 = extract<15:8>(v2058)
  t267 = extract<63:56>(v2053)
  t268 = extract<55:48>(v2053)
  t269 = extract<47:40>(v2053)
  t270 = extract<39:32>(v2053)
  t271 = extract<31:24>(v2053)
  t272 = extract<23:16>(v2053)
  t273 = extract<15:8>(v2053)
  t274 = extract<63:56>(v2057)
  t275 = extract<55:48>(v2057)
  t276 = extract<47:40>(v2057)
  t277 = extract<39:32>(v2057)
  t278 = extract<31:24>(v2057)
  t279 = extract<23:16>(v2057)
  t280 = extract<15:8>(v2057)
  t281 = extract<63:56>(v3383)
  t282 = extract<55:48>(v3383)
  t283 = extract<47:40>(v3383)
  t284 = extract<39:32>(v3383)
  t285 = extract<31:24>(v3383)
  t286 = extract<23:16>(v3383)
  t287 = extract<15:8>(v3383)
  t288 = extract<63:56>(v3396)
  t289 = extract<55:48>(v3396)
  t290 = extract<47:40>(v3396)
  t291 = extract<39:32>(v3396)
  t292 = extract<31:24>(v3396)
  t293 = extract<23:16>(v3396)
  t294 = extract<15:8>(v3396)
  t295 = extract<63:56>(v3422)
  t296 = extract<55:48>(v3422)
  t297 = extract<47:40>(v3422)
  t298 = extract<39:32>(v3422)
  t299 = extract<31:24>(v3422)
  t300 = extract<23:16>(v3422)
  t301 = extract<15:8>(v3422)
  t302 = extract<63:56>(v3435)
  t303 = extract<55:48>(v3435)
  t304 = extract<47:40>(v3435)
  t305 = extract<39:32>(v3435)
  t306 = extract<31:24>(v3435)
  t307 = extract<23:16>(v3435)
  t308 = extract<15:8>(v3435)
  t309 = extract<63:56>(v3448)
  t310 = extract<55:48>(v3448)
  t311 = extract<47:40>(v3448)
  t312 = extract<39:32>(v3448)
  t313 = extract<31:24>(v3448)
  t314 = extract<23:16>(v3448)
  t315 = extract<15:8>(v3448)
  t316 = extract<63:56>(v3461)
  t317 = extract<55:48>(v3461)
  t318 = extract<47:40>(v3461)
  t319 = extract<39:32>(v3461)
  t320 = extract<31:24>(v3461)
  t321 = extract<23:16>(v3461)
  t322 = extract<15:8>(v3461)
  t323 = extract<63:56>(v3474)
  t324 = extract<55:48>(v3474)
  t325 = extract<47:40>(v3474)
  t326 = extract<39:32>(v3474)
  t327 = extract<31:24>(v3474)
  t328 = extract<23:16>(v3474)
  t329 = extract<15:8>(v3474)
  t330 = extract<63:56>(v3500)
  t331 = extract<55:48>(v3500)
  t332 = extract<47:40>(v3500)
  t333 = extract<39:32>(v3500)
  t334 = extract<31:24>(v3500)
  t335 = extract<23:16>(v3500)
  t336 = extract<15:8>(v3500)
  t337 = extract<63:56>(v3513)
  t338 = extract<55:48>(v3513)
  t339 = extract<47:40>(v3513)
  t340 = extract<39:32>(v3513)
  t341 = extract<31:24>(v3513)
  t342 = extract<23:16>(v3513)
  t343 = extract<15:8>(v3513)
  t344 = extract<63:56>(v3554)
  t345 = extract<55:48>(v3554)
  t346 = extract<47:40>(v3554)
  t347 = extract<39:32>(v3554)
  t348 = extract<31:24>(v3554)
  t349 = extract<23:16>(v3554)
  t350 = extract<15:8>(v3554)
  t351 = extract<63:56>(v3687)
  t352 = extract<55:48>(v3687)
  t353 = extract<47:40>(v3687)
  t354 = extract<39:32>(v3687)
  t355 = extract<31:24>(v3687)
  t356 = extract<23:16>(v3687)
  t357 = extract<15:8>(v3687)
  t358 = extract<63:56>(v3821)
  t359 = extract<55:48>(v3821)
  t360 = extract<47:40>(v3821)
  t361 = extract<39:32>(v3821)
  t362 = extract<31:24>(v3821)
  t363 = extract<23:16>(v3821)
  t364 = extract<15:8>(v3821)
  t365 = extract<63:56>(v3552)
  t366 = extract<55:48>(v3552)
  t367 = extract<47:40>(v3552)
  t368 = extract<39:32>(v3552)
  t369 = extract<31:24>(v3552)
  t370 = extract<23:16>(v3552)
  t371 = extract<15:8>(v3552)
  t372 = extract<63:56>(v4051)
  t373 = extract<55:48>(v4051)
  t374 = extract<47:40>(v4051)
  t375 = extract<39:32>(v4051)
  t376 = extract<31:24>(v4051)
  t377 = extract<23:16>(v4051)
  t378 = extract<15:8>(v4051)
  t379 = extract<63:56>(v5105)
  t380 = extract<55:48>(v5105)
  t381 = extract<47:40>(v5105)
  t382 = extract<39:32>(v5105)
  t383 = extract<31:24>(v5105)
  t384 = extract<23:16>(v5105)
  t385 = extract<15:8>(v5105)
  t386 = extract<63:56>(v5440)
  t387 = extract<55:48>(v5440)
  t388 = extract<47:40>(v5440)
  t389 = extract<39:32>(v5440)
  t390 = extract<31:24>(v5440)
  t391 = extract<23:16>(v5440)
  t392 = extract<15:8>(v5440)
  t393 = extract<63:56>(v9852)
  t394 = extract<55:48>(v9852)
  t395 = extract<47:40>(v9852)
  t396 = extract<39:32>(v9852)
  t397 = extract<31:24>(v9852)
  t398 = extract<23:16>(v9852)
  t399 = extract<15:8>(v9852)
  t400 = (v10598 - v10605)
  t401 = (extract<31:0>(v10617) & extract<31:0>(v10545))
  t402 = extract<63:56>(v10627)
  t403 = extract<55:48>(v10627)
  t404 = extract<47:40>(v10627)
  t405 = extract<39:32>(v10627)
  t406 = extract<31:24>(v10619)
  t407 = extract<23:16>(v10619)
  t408 = extract<15:8>(v10619)
  t409 = extract<63:56>(v10736)
  t410 = extract<55:48>(v10736)
  t411 = extract<47:40>(v10736)
  t412 = extract<39:32>(v10736)
  t413 = extract<31:24>(v10736)
  t414 = extract<23:16>(v10736)
  t415 = extract<15:8>(v10736)
  t416 = extract<31:0>(v10757)
  t417 = (v10759 & 0x50cc34)
  t418 = (v10762 + v10762)
  t419 = extract<31:0>((v10757 + v10755))
  t420 = (v10779 & 0xffffff)
  t421 = -(v10770)
  t422 = (v10790 + extract<31:0>(v10757))
  t423 = (v10799 + 0x50cc34)
  t424 = (v10808 & 0xffffff)
  t425 = (extract<31:0>(v10836) & 0x26371c)
  t426 = (v10782 - 0x50cc34)
  t427 = (v10817 - v10782)
  t428 = extract<31:0>((v10866 + v10827))
  t429 = (v10885 + 0xff931b8e)
  t430 = (v10888 - v10843)
  t431 = (v10899 - extract<31:0>(v10883))
  t432 = (v10888 & 0xffffff)
  t433 = (v10908 & 0xffffff)
  t434 = (extract<31:0>(v10963) & 0x94b)
  t435 = (v10938 - 0x931b8e)
  t436 = (v10933 & 0xffffff)
  t437 = (extract<31:0>(v11009) & extract<31:0>(v10866))
  t438 = (v11011 | extract<31:0>(v10993))
  t439 = (v10843 | extract<31:0>(v10883))
  t440 = (extract<31:0>(v11042) & extract<31:0>(v10883))
  t441 = (v10946 - v10938)
  t442 = (extract<31:0>(v11067) | v11044)
  t443 = (v11069 + v10970)
  t444 = (v11019 + extract<31:0>(v10956))
  t445 = (v11086 - v11077)
  t446 = (v11095 + 0xffff84a5)
  t447 = extract<63:56>(v11273)
  t448 = extract<55:48>(v11273)
  t449 = extract<47:40>(v11273)
  t450 = extract<39:32>(v11273)
  t451 = extract<31:24>(v11273)
  t452 = extract<23:16>(v11273)
  t453 = extract<15:8>(v11273)
  t454 = extract<63:56>(v11631)
  t455 = extract<55:48>(v11631)
  t456 = extract<47:40>(v11631)
  t457 = extract<39:32>(v11631)
  t458 = extract<31:24>(v11631)
  t459 = extract<23:16>(v11631)
  t460 = extract<15:8>(v11631)
  t461 = extract<63:56>(v11692)
  t462 = extract<55:48>(v11692)
  t463 = extract<47:40>(v11692)
  t464 = extract<39:32>(v11692)
  t465 = extract<31:24>(v11692)
  t466 = extract<23:16>(v11692)
  t467 = extract<15:8>(v11692)
  t468 = extract<63:56>(v11892)
  t469 = extract<55:48>(v11892)
  t470 = extract<47:40>(v11892)
  t471 = extract<39:32>(v11892)
  t472 = extract<31:24>(v11892)
  t473 = extract<23:16>(v11892)
  t474 = extract<15:8>(v11892)
  t475 = extract<63:56>(v11941)
  t476 = extract<55:48>(v11941)
  t477 = extract<47:40>(v11941)
  t478 = extract<39:32>(v11941)
  t479 = extract<31:24>(v11941)
  t480 = extract<23:16>(v11941)
  t481 = extract<15:8>(v11941)
  t482 = extract<63:56>(v11960)
  t483 = extract<55:48>(v11960)
  t484 = extract<47:40>(v11960)
  t485 = extract<39:32>(v11960)
  t486 = extract<31:24>(v11960)
  t487 = extract<23:16>(v11960)
  t488 = extract<15:8>(v11960)
  t489 = extract<63:56>(v12019)
  t490 = extract<55:48>(v12019)
  t491 = extract<47:40>(v12019)
  t492 = extract<39:32>(v12019)
  t493 = extract<31:24>(v12019)
  t494 = extract<23:16>(v12019)
  t495 = extract<15:8>(v12019)
  t496 = extract<63:56>(v12245)
  t497 = extract<55:48>(v12245)
  t498 = extract<47:40>(v12245)
  t499 = extract<39:32>(v12245)
  t500 = extract<31:24>(v12245)
  t501 = extract<23:16>(v12245)
  t502 = extract<15:8>(v12245)
  t503 = extract<63:56>(v12297)
  t504 = extract<55:48>(v12297)
  t505 = extract<47:40>(v12297)
  t506 = extract<39:32>(v12297)
  t507 = extract<31:24>(v12297)
  t508 = extract<23:16>(v12297)
  t509 = extract<15:8>(v12297)
  t510 = extract<63:56>(v12324)
  t511 = extract<55:48>(v12324)
  t512 = extract<47:40>(v12324)
  t513 = extract<39:32>(v12324)
  t514 = extract<31:24>(v12324)
  t515 = extract<23:16>(v12324)
  t516 = extract<15:8>(v12324)
  t517 = extract<63:56>(v12347)
  t518 = extract<55:48>(v12347)
  t519 = extract<47:40>(v12347)
  t520 = extract<39:32>(v12347)
  t521 = extract<31:24>(v12347)
  t522 = extract<23:16>(v12347)
  t523 = extract<15:8>(v12347)
  t524 = extract<31:0>(v12503)
  t525 = extract<31:0>((v12506 + v12510))
  t526 = (v12505 & extract<31:0>(v12510))
  t527 = (v12515 + v12515)
  t528 = (v12512 - v12523)
  t529 = (v12505 & 0xffffff)
  t530 = (v12512 & 0xffffff)
  t531 = (v12534 & 0xffffff)
  t532 = (v12587 - v12595)
  t533 = extract<63:56>(v12588)
  t534 = extract<55:48>(v12588)
  t535 = extract<47:40>(v12588)
  t536 = extract<39:32>(v12588)
  t537 = extract<31:24>(v12587)
  t538 = extract<23:16>(v12587)
  t539 = extract<15:8>(v12587)
  t540 = extract<31:0>(v12655)
  t541 = -(v12587)
  t542 = extract<31:0>(v12682)
  t543 = (extract<31:0>(v12611) + extract<31:0>(v12682))
  t544 = extract<31:0>((v12620 + v12692))
  t545 = extract<63:56>(v12692)
  t546 = extract<55:48>(v12692)
  t547 = extract<47:40>(v12692)
  t548 = extract<39:32>(v12692)
  t549 = extract<31:24>(v12691)
  t550 = extract<23:16>(v12691)
  t551 = extract<15:8>(v12691)
  t552 = (v12700 + v12657)
  t553 = (v12603 - v12595)
  t554 = extract<31:0>(v12742)
  t555 = (v12587 >> 0x17)
  t556 = extract<31:0>((v12903 + (v12910 * 0x2)))
  t557 = (v12912 & extract<31:0>(v12893))
  t558 = (v12915 + extract<31:0>(v12742))
  t559 = (v12716 - v12923)
  t560 = (v12691 & 0xffffff)
  t561 = (v12936 & 0xffffff)
  t562 = extract<63:56>(v12998)
  t563 = extract<55:48>(v12998)
  t564 = extract<47:40>(v12998)
  t565 = extract<39:32>(v12998)
  t566 = extract<31:24>(v12998)
  t567 = extract<23:16>(v12998)
  t568 = extract<15:8>(v12998)
  t569 = (extract<31:0>(v12620) + v13032)
  t570 = (v13035 & 0xffffff)
  t571 = (extract<31:0>(v13058) & v13032)
  t572 = (v12716 & 0xffffff)
  t573 = (v12980 - v13076)
  t574 = (extract<31:0>(v13099) | v13060)
  t575 = (extract<31:0>(v13123) & extract<31:0>(v12682))
  t576 = -(v12980)
  t577 = (extract<31:0>(v13148) | v13125)
  t578 = extract<31:0>(v13018)
  t579 = (v12980 >> 0x17)
  t580 = extract<31:0>((v13159 + v13151))
  t581 = extract<31:0>((v13168 + (v13176 * 0x2)))
  t582 = (v13178 & extract<31:0>(v13183))
  t583 = (v12988 - v13076)
  t584 = extract<63:56>(v13228)
  t585 = extract<55:48>(v13228)
  t586 = extract<47:40>(v13228)
  t587 = extract<39:32>(v13228)
  t588 = extract<31:24>(v13228)
  t589 = extract<23:16>(v13228)
  t590 = extract<15:8>(v13228)
  t591 = extract<63:56>(v13241)
  t592 = extract<55:48>(v13241)
  t593 = extract<47:40>(v13241)
  t594 = extract<39:32>(v13241)
  t595 = extract<31:24>(v13241)
  t596 = extract<23:16>(v13241)
  t597 = extract<15:8>(v13241)
  t598 = extract<63:56>(v13254)
  t599 = extract<55:48>(v13254)
  t600 = extract<47:40>(v13254)
  t601 = extract<39:32>(v13254)
  t602 = extract<31:24>(v13254)
  t603 = extract<23:16>(v13254)
  t604 = extract<15:8>(v13254)
  t605 = extract<63:56>(v13267)
  t606 = extract<55:48>(v13267)
  t607 = extract<47:40>(v13267)
  t608 = extract<39:32>(v13267)
  t609 = extract<31:24>(v13267)
  t610 = extract<23:16>(v13267)
  t611 = extract<15:8>(v13267)
  t612 = extract<63:56>(v13280)
  t613 = extract<55:48>(v13280)
  t614 = extract<47:40>(v13280)
  t615 = extract<39:32>(v13280)
  t616 = extract<31:24>(v13280)
  t617 = extract<23:16>(v13280)
  t618 = extract<15:8>(v13280)
  t619 = extract<63:56>(v13293)
  t620 = extract<55:48>(v13293)
  t621 = extract<47:40>(v13293)
  t622 = extract<39:32>(v13293)
  t623 = extract<31:24>(v13293)
  t624 = extract<23:16>(v13293)
  t625 = extract<15:8>(v13293)
  t626 = extract<63:56>(v13306)
  t627 = extract<55:48>(v13306)
  t628 = extract<47:40>(v13306)
  t629 = extract<39:32>(v13306)
  t630 = extract<31:24>(v13306)
  t631 = extract<23:16>(v13306)
  t632 = extract<15:8>(v13306)
  t633 = extract<63:56>(v13319)
  t634 = extract<55:48>(v13319)
  t635 = extract<47:40>(v13319)
  t636 = extract<39:32>(v13319)
  t637 = extract<31:24>(v13319)
  t638 = extract<23:16>(v13319)
  t639 = extract<15:8>(v13319)
  t640 = extract<63:56>(v13332)
  t641 = extract<55:48>(v13332)
  t642 = extract<47:40>(v13332)
  t643 = extract<39:32>(v13332)
  t644 = extract<31:24>(v13332)
  t645 = extract<23:16>(v13332)
  t646 = extract<15:8>(v13332)
  t647 = (v12923 & 0xffffff)
  t648 = (extract<31:0>(v13387) & extract<31:0>(v12742))
  t649 = (v13389 | extract<31:0>(v13371))
  t650 = (v13397 + v13190)
  t651 = (v13158 + extract<31:0>(v12998))
  t652 = (v13414 + v13150)
  t653 = (v13423 + v13101)
  t654 = (v13432 - v13405)
  t655 = extract<63:56>(v13650)
  t656 = extract<55:48>(v13650)
  t657 = extract<47:40>(v13650)
  t658 = extract<39:32>(v13650)
  t659 = extract<31:24>(v13650)
  t660 = extract<23:16>(v13650)
  t661 = extract<15:8>(v13650)
  t662 = extract<63:56>(v13685)
  t663 = extract<55:48>(v13685)
  t664 = extract<47:40>(v13685)
  t665 = extract<39:32>(v13685)
  t666 = extract<31:24>(v13685)
  t667 = extract<23:16>(v13685)
  t668 = extract<15:8>(v13685)
  t669 = extract<7:0>(v14110)
  t670 = (0x2 * extract<7:0>(v14110))
  t671 = (0x3 * extract<7:0>(v14110))
  t672 = (0x4 * extract<7:0>(v14110))
  t673 = (0x5 * extract<7:0>(v14110))
  t674 = (0x6 * extract<7:0>(v14110))
  t675 = (0x7 * extract<7:0>(v14110))
  t676 = (0x8 * extract<7:0>(v14110))
  t677 = (0x9 * extract<7:0>(v14110))
  t678 = (0xa * extract<7:0>(v14110))
  t679 = (0xb * extract<7:0>(v14110))
  t680 = (0xc * extract<7:0>(v14110))
  t681 = (0xd * extract<7:0>(v14110))
  t682 = (0xe * extract<7:0>(v14110))
  t683 = (0xf * extract<7:0>(v14110))
  t684 = (0x10 * extract<7:0>(v14110))
  t685 = (0x11 * extract<7:0>(v14110))
  t686 = (0x12 * extract<7:0>(v14110))
  t687 = (0x13 * extract<7:0>(v14110))
  t688 = (0x14 * extract<7:0>(v14110))
  t689 = (0x15 * extract<7:0>(v14110))
  t690 = (0x16 * extract<7:0>(v14110))
  t691 = (0x17 * extract<7:0>(v14110))
  t692 = (0x18 * extract<7:0>(v14110))
  t693 = (0x19 * extract<7:0>(v14110))
  t694 = (0x1a * extract<7:0>(v14110))
  t695 = (0x1b * extract<7:0>(v14110))
  t696 = (0x1c * extract<7:0>(v14110))
  t697 = (0x1d * extract<7:0>(v14110))
  t698 = (0x1e * extract<7:0>(v14110))
  t699 = (0x1f * extract<7:0>(v14110))
  t700 = (0x20 * extract<7:0>(v14110))
  t701 = (0x21 * extract<7:0>(v14110))
  t702 = (0x22 * extract<7:0>(v14110))
  t703 = (0x23 * extract<7:0>(v14110))
  t704 = (0x24 * extract<7:0>(v14110))
  t705 = (0x25 * extract<7:0>(v14110))
  t706 = (0x26 * extract<7:0>(v14110))
  t707 = (0x27 * extract<7:0>(v14110))
  t708 = (0x28 * extract<7:0>(v14110))
  t709 = (0x29 * extract<7:0>(v14110))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180eaaef7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180dd7ec8: mov rbp, rsp
    rbp = v2770;

    // 0x180dd7ed2: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180dd7eda: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180dd7ee2: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180dd7f12: mov rbx, rdx
    rbx = v2845;

    // 0x180dd7f3c: mov rdx, rsi
    rdx = v2794;

    // 0x180dd7f3f: mov r8, rsi
    r8 = v2794;

    // 0x180dd7f42: xor rdx, rax
    rdx = v2890;

    // 0x180dd7f49: mov rcx, rdx
    rcx = v2903;

    // 0x180dd7f50: mov rsi, rdx
    rsi = v2903;

    // 0x180dd7f78: mov rdx, r8
    rdx = v2894;

    // 0x180dd7f7b: mov r10, r8
    r10 = v2894;

    // 0x180dd7f7e: xor rdx, rax
    rdx = v2952;

    // 0x180dd7f85: mov rcx, rdx
    rcx = v2965;

    // 0x180dd7f8c: mov r8, rdx
    r8 = v2965;

    // 0x180dd7fa3: mov rdx, rcx
    rdx = v3003;

    // 0x180dd7fba: mov r14, r8
    r14 = v3013;

    // 0x180dd7fe0: mov r9, r10
    r9 = v2956;

    // 0x180dd7fe3: mov r15, r10
    r15 = v2956;

    // 0x180dd7fe6: xor r9, rsi
    r9 = v3065;

    // 0x180dd7fed: mov rcx, r9
    rcx = v3078;

    // 0x180dd7ff4: mov r10, r9
    r10 = v3078;

    // 0x180dd802b: or rcx, r8
    rcx = v3045;

    // 0x180dd803c: mov r9, r15
    r9 = v3069;

    // 0x180dd8046: xor r9, r8
    r9 = v3181;

    // 0x180dd804d: mov rcx, r9
    rcx = v3203;

    // 0x180dd8054: mov r10, r9
    r10 = v3203;

    // 0x180dd8090: mov r9, rdx
    r9 = v3011;

    // 0x180dd8097: imul rcx, r8
    rcx = v3293;

    // 0x180dd809b: mov r10, r8
    r10 = v3284;

    // 0x180dd80a5: mov rdx, r8
    rdx = v3301;

    // 0x180dd80a8: mov rsi, r8
    rsi = v3301;

    // 0x180dd80ba: mov rcx, rbx
    rcx = v2847;

    // 0x180dd80bd: mov r14, qword ptr [rbp - 0x28]
    r14 = v2877;

    // 0x180dd80c1: or rcx, r14
    rcx = v3349;

    // 0x180dd80c8: add rdi, rax
    rdi = v3339;

    // 0x180dd80cb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180dd80d6: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180dd80e2: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180dd80ee: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180dd80fa: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180dd8106: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180dd8115: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180dd8124: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180dd8130: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180dd814e: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180dd815d: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180dd818a: mov rbx, qword ptr [r12 + 0x178]
    rbx = v2057;

    // 0x180dd8192: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180dd81c9: mov rax, r9
    rax = v3291;

    // 0x180dd81cf: imul r9, r10
    r9 = v3601;

    // 0x180dd81e7: add rdi, r8
    rdi = v3648;

    // 0x180dd8204: xor r9, rbx
    r9 = t1;

    // 0x180dd8233: mov r15, rax
    r15 = v3599;

    // 0x180dd8236: imul r9, r10
    r9 = v3726;

    // 0x180dd823a: mov rax, r10
    rax = v3299;

    // 0x180dd8255: add rdi, r8
    rdi = v3786;

    // 0x180dd8272: xor r8, rbx
    r8 = t2;

    // 0x180dd8290: mov r8, r13
    r8 = v2796;

    // 0x180dd8299: mov rdx, r11
    rdx = v3852;

    // 0x180dd82b6: mov r9, r15
    r9 = v3728;

    // 0x180dd82e1: imul r11, rax
    r11 = v3912;

    // 0x180dd82e8: imul r10, qword ptr [rbp - 0x38]
    r10 = v3953;

    // 0x180dd832e: xor r9, rbx
    r9 = t3;

    // 0x180dd8331: sub rbx, r9
    rbx = t4;

    // 0x180dd8334: mov rsi, r14
    rsi = v3349;

    // 0x180dd833b: add rbx, r9
    rbx = v4030;

    // 0x180dd834b: mov r14, r15
    r14 = v3728;

    // 0x180dd837b: mov r15, r9
    r15 = v4105;

    // 0x180dd837e: xor r15, r14
    r15 = v4107;

    // 0x180dd8385: mov rcx, r15
    rcx = v4118;

    // 0x180dd838c: mov rdx, r15
    rdx = v4118;

    // 0x180dd83a7: mov rax, r9
    rax = v4105;

    // 0x180dd83aa: xor rax, r12
    rax = v4158;

    // 0x180dd83b1: mov rcx, rax
    rcx = v4169;

    // 0x180dd83b8: mov r13, rax
    r13 = v4169;

    // 0x180dd83bf: shr r13, cl
    r13 = v4184;

    // 0x180dd843c: mov r14, r9
    r14 = v4105;

    // 0x180dd843f: xor r14, rax
    r14 = v4327;

    // 0x180dd8446: mov rcx, r14
    rcx = v4349;

    // 0x180dd844d: mov r15, r14
    r15 = v4349;

    // 0x180dd8490: xor r9, rax
    r9 = v4446;

    // 0x180dd8497: mov rcx, r9
    rcx = v4455;

    // 0x180dd849e: mov r11, r9
    r11 = v4455;

    // 0x180dd84d0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3868;

    // 0x180dd84e6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4080;

    // 0x180dd84ea: imul rcx, rsi
    rcx = v4568;

    // 0x180dd84f1: mov r15, qword ptr [rbp - 0x28]
    r15 = v2877;

    // 0x180dd8541: mov r12, qword ptr [rbp - 0x20]
    r12 = v3728;

    // 0x180dd8545: mov rcx, r12
    rcx = v4658;

    // 0x180dd8568: imul rdi, rsi
    rdi = v4672;

    // 0x180dd8586: mov rcx, r12
    rcx = v4658;

    // 0x180dd85a9: imul rdi, rsi
    rdi = v4754;

    // 0x180dd85c7: mov rcx, r12
    rcx = v4658;

    // 0x180dd85ea: imul rdi, rsi
    rdi = v4836;

    // 0x180dd8608: mov rcx, r12
    rcx = v4658;

    // 0x180dd862b: mov r10, qword ptr [rbp - 0x40]
    r10 = v3299;

    // 0x180dd862f: imul rdi, r10
    rdi = v4918;

    // 0x180dd8643: mov rdi, r12
    rdi = v4658;

    // 0x180dd8659: mov r14, qword ptr [rbp - 0x38]
    r14 = v2815;

    // 0x180dd865d: imul rcx, r14
    rcx = v4950;

    // 0x180dd8671: imul r9, rsi
    r9 = v4979;

    // 0x180dd8682: mov rbx, r8
    rbx = v3850;

    // 0x180dd86b6: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3552;

    // 0x180dd86bd: xor r8, rdx
    r8 = t5;

    // 0x180dd86c0: mov rax, r9
    rax = v5063;

    // 0x180dd86c3: sub rax, r8
    rax = t6;

    // 0x180dd86ca: add rax, r8
    rax = v5084;

    // 0x180dd86d4: mov r11, r15
    r11 = v4582;

    // 0x180dd86e8: mov rcx, r12
    rcx = v4658;

    // 0x180dd8718: imul r8, r10
    r8 = v5159;

    // 0x180dd872c: mov r8, r12
    r8 = v4658;

    // 0x180dd873f: imul rdi, r14
    rdi = v5198;

    // 0x180dd8756: imul r9, rsi
    r9 = v5227;

    // 0x180dd8764: mov r15, qword ptr [rbp - 0x80]
    r15 = v2792;

    // 0x180dd8772: add rcx, r8
    rcx = v5298;

    // 0x180dd879c: xor rdi, rdx
    rdi = t7;

    // 0x180dd879f: sub rdi, rax
    rdi = t8;

    // 0x180dd87ac: add r8, rdi
    r8 = t9;

    // 0x180dd87af: imul r8, r14
    r8 = v5363;

    // 0x180dd87ca: sub rdi, r8
    rdi = t10;

    // 0x180dd87d7: add r9, rdi
    r9 = t11;

    // 0x180dd87da: add r8, rax
    r8 = t12;

    // 0x180dd87e7: add rax, r8
    rax = t13;

    // 0x180dd87ee: add rax, r9
    rax = v5428;

    // 0x180dd880c: mov rcx, r12
    rcx = v4658;

    // 0x180dd883c: imul r8, r10
    r8 = v5482;

    // 0x180dd8850: mov r8, r12
    r8 = v4658;

    // 0x180dd8863: imul rdi, r14
    rdi = v5521;

    // 0x180dd887a: imul r9, rsi
    r9 = v5550;

    // 0x180dd888b: add rcx, r8
    rcx = v5608;

    // 0x180dd88a8: mov r10, rbx
    r10 = v5033;

    // 0x180dd88bb: imul r8, r14
    r8 = v5658;

    // 0x180dd88bf: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3487;

    // 0x180dd88ed: add rax, r9
    rax = v5708;

    // 0x180dd890b: mov r9, qword ptr [rbp - 8]
    r9 = v3307;

    // 0x180dd890f: mov rcx, r9
    rcx = v5750;

    // 0x180dd8922: imul rdi, r14
    rdi = v5764;

    // 0x180dd8956: mov rcx, r9
    rcx = v5750;

    // 0x180dd8969: imul rdi, r14
    rdi = v5837;

    // 0x180dd898b: mov r9, r14
    r9 = v5867;

    // 0x180dd8995: mov rcx, r9
    rcx = v5880;

    // 0x180dd899c: mov rdi, r9
    rdi = v5880;

    // 0x180dd89a3: shr rdi, cl
    rdi = v5895;

    // 0x180dd89b0: mov r10, r14
    r10 = v5867;

    // 0x180dd89ba: mov rcx, r10
    rcx = v5920;

    // 0x180dd89c1: mov r11, r10
    r11 = v5920;

    // 0x180dd89f3: mov r9, r14
    r9 = v5867;

    // 0x180dd89fd: mov rcx, r9
    rcx = v5998;

    // 0x180dd8a04: mov r10, r9
    r10 = v5998;

    // 0x180dd8a2f: mov r10, r14
    r10 = v5867;

    // 0x180dd8a39: mov rcx, r10
    rcx = v6065;

    // 0x180dd8a40: mov r11, r10
    r11 = v6065;

    // 0x180dd8a6e: mov rdi, rbx
    rdi = v5033;

    // 0x180dd8a91: mov rdx, r14
    rdx = v5867;

    // 0x180dd8a9c: mov r15, r14
    r15 = v5867;

    // 0x180dd8b23: mov r9, r14
    r9 = v5867;

    // 0x180dd8b47: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3461;

    // 0x180dd8b4b: sub rsi, r11
    rsi = t14;

    // 0x180dd8b4e: add rsi, rax
    rsi = t15;

    // 0x180dd8b5b: add r8, rsi
    r8 = t16;

    // 0x180dd8b77: imul r8, qword ptr [rbp - 0x40]
    r8 = v6491;

    // 0x180dd8b7c: add r8, r12
    r8 = t17;

    // 0x180dd8b7f: sub r8, rax
    r8 = v6548;

    // 0x180dd8b82: imul r8, qword ptr [rbp - 0x38]
    r8 = v6556;

    // 0x180dd8b87: mov rsi, qword ptr [rbp - 8]
    rsi = v3307;

    // 0x180dd8b8b: sub rsi, rax
    rsi = v6568;

    // 0x180dd8b91: sub rsi, r8
    rsi = t18;

    // 0x180dd8b9e: add rsi, rdx
    rsi = t19;

    // 0x180dd8ba5: add rcx, rax
    rcx = v6604;

    // 0x180dd8ba8: add rcx, r8
    rcx = t20;

    // 0x180dd8bb0: add rcx, rsi
    rcx = v6620;

    // 0x180dd8bd7: mov rdx, rax
    rdx = v6642;

    // 0x180dd8bda: mov r8, rax
    r8 = v6642;

    // 0x180dd8c0b: mov rdx, r8
    rdx = v6675;

    // 0x180dd8c69: mov rax, qword ptr [rbp - 0x10]
    rax = v6230;

    // 0x180dd8c70: mov rsi, rax
    rsi = v6938;

    // 0x180dd8c7e: mov rax, r11
    rax = v6469;

    // 0x180dd8ca2: mov rdi, r14
    rdi = v7007;

    // 0x180dd8d33: mov rbx, rax
    rbx = v7266;

    // 0x180dd8db7: mov rax, qword ptr [rbp - 8]
    rax = v6873;

    // 0x180dd8e44: mov r14, qword ptr [rbp - 8]
    r14 = v7477;

    // 0x180dd8e6d: mov r14, qword ptr [rbp - 0x18]
    r14 = v6179;

    // 0x180dd8ead: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6891;

    // 0x180dd8eb4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7046;

    // 0x180dd8ec4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6230;

    // 0x180dd8ecb: mov rax, qword ptr [rbp - 0x70]
    rax = v6938;

    // 0x180dd8ed2: mov r8, qword ptr [rbp - 0x88]
    r8 = v7007;

    // 0x180dd8edd: mov r9, rax
    r9 = v7904;

    // 0x180dd8f39: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6210;

    // 0x180dd8f43: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v7425;

    // 0x180dd8f79: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7367;

    // 0x180dd8fa5: mov r8, r15
    r8 = v8217;

    // 0x180dd8faf: mov rcx, r8
    rcx = v8235;

    // 0x180dd8fb6: mov rsi, r8
    rsi = v8235;

    // 0x180dd8fca: mov r10, r15
    r10 = v8217;

    // 0x180dd8fd4: mov rcx, r10
    rcx = v8275;

    // 0x180dd8fdb: mov rdx, r10
    rdx = v8275;

    // 0x180dd900d: mov r8, r15
    r8 = v8217;

    // 0x180dd9017: mov rcx, r8
    rcx = v8353;

    // 0x180dd901e: mov r9, r8
    r9 = v8353;

    // 0x180dd9053: mov rcx, r15
    rcx = v8425;

    // 0x180dd905a: mov r8, r15
    r8 = v8425;

    // 0x180dd9081: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2792;

    // 0x180dd9099: mov r8, qword ptr [rbp - 0x98]
    r8 = v5033;

    // 0x180dd90c5: mov r11, qword ptr [rbp - 0x48]
    r11 = v6527;

    // 0x180dd90c9: or rax, r11
    rax = v8567;

    // 0x180dd90cc: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6978;

    // 0x180dd90d7: mov r15, qword ptr [rbp - 0x40]
    r15 = v3299;

    // 0x180dd90db: imul rdx, r15
    rdx = v8523;

    // 0x180dd90e2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6831;

    // 0x180dd90e6: add rcx, rax
    rcx = v8596;

    // 0x180dd90e9: sub rdx, rax
    rdx = v8588;

    // 0x180dd90ec: mov r12, qword ptr [rbp - 0x38]
    r12 = v2815;

    // 0x180dd90f0: imul rdx, r12
    rdx = v8606;

    // 0x180dd90fe: mov rbx, rcx
    rbx = v8598;

    // 0x180dd910b: mov r10, qword ptr [rbp - 0x20]
    r10 = v6642;

    // 0x180dd910f: mov rdi, r10
    rdi = v8634;

    // 0x180dd9112: xor rdi, rax
    rdi = v8632;

    // 0x180dd9119: mov rcx, rdi
    rcx = v8645;

    // 0x180dd9120: mov r9, rdi
    r9 = v8645;

    // 0x180dd9145: mov rdi, r10
    rdi = v8634;

    // 0x180dd9148: xor rdi, rdx
    rdi = v8712;

    // 0x180dd914f: mov rcx, rdi
    rcx = v8723;

    // 0x180dd9156: mov rax, rdi
    rax = v8723;

    // 0x180dd919a: mov r8, r11
    r8 = v8567;

    // 0x180dd91ab: add rcx, r8
    rcx = v8822;

    // 0x180dd91ae: imul rcx, rsi
    rcx = v8824;

    // 0x180dd91b2: mov r13, rcx
    r13 = v8832;

    // 0x180dd91d8: mov rsi, r10
    rsi = v8634;

    // 0x180dd91db: xor r10, r9
    r10 = v8875;

    // 0x180dd91e2: mov rcx, r10
    rcx = v8886;

    // 0x180dd91e9: mov r11, r10
    r11 = v8886;

    // 0x180dd921e: mov r11, rsi
    r11 = v8877;

    // 0x180dd9221: xor r11, r10
    r11 = v8959;

    // 0x180dd9228: mov rcx, r11
    rcx = v8970;

    // 0x180dd922f: mov r14, r11
    r14 = v8970;

    // 0x180dd926c: mov r10, rsi
    r10 = v8877;

    // 0x180dd926f: xor r10, r9
    r10 = v9056;

    // 0x180dd9276: mov rcx, r10
    rcx = v9067;

    // 0x180dd927d: mov r11, r10
    r11 = v9067;

    // 0x180dd92a7: mov rsi, r15
    rsi = v9140;

    // 0x180dd92b8: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3069;

    // 0x180dd92bf: mov r9, r13
    r9 = v9162;

    // 0x180dd92c2: xor r9, rax
    r9 = v9160;

    // 0x180dd92c9: mov rcx, r9
    rcx = v9173;

    // 0x180dd92d0: mov r11, r9
    r11 = v9173;

    // 0x180dd92ff: mov rbx, r13
    rbx = v9162;

    // 0x180dd9302: xor rbx, r11
    rbx = v9230;

    // 0x180dd9309: mov rcx, rbx
    rcx = v9241;

    // 0x180dd9310: mov rax, rbx
    rax = v9241;

    // 0x180dd9324: mov r15, r13
    r15 = v9162;

    // 0x180dd9327: xor r15, r14
    r15 = v9270;

    // 0x180dd932e: mov rcx, r15
    rcx = v9281;

    // 0x180dd9335: mov r12, r15
    r12 = v9281;

    // 0x180dd9351: sub r8, r10
    r8 = v9114;

    // 0x180dd9357: imul r9, rsi
    r9 = v9344;

    // 0x180dd9380: mov rbx, r13
    rbx = v9162;

    // 0x180dd9383: xor rbx, r11
    rbx = v9379;

    // 0x180dd938a: mov rcx, rbx
    rcx = v9390;

    // 0x180dd9391: mov r14, rbx
    r14 = v9390;

    // 0x180dd93c7: mov rbx, r13
    rbx = v9162;

    // 0x180dd93ca: xor rbx, r11
    rbx = v9453;

    // 0x180dd93d1: mov rcx, rbx
    rcx = v9464;

    // 0x180dd93d8: mov r14, rbx
    r14 = v9464;

    // 0x180dd93ff: mov rax, qword ptr [rbp - 0x30]
    rax = v8674;

    // 0x180dd9403: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8763;

    // 0x180dd9413: mov r11, r8
    r11 = v9336;

    // 0x180dd9423: mov rax, qword ptr [rbp - 0x1e8]
    rax = v4105;

    // 0x180dd942a: xor rax, r14
    rax = v9552;

    // 0x180dd9431: mov rcx, rax
    rcx = v9563;

    // 0x180dd9438: mov rsi, rax
    rsi = v9563;

    // 0x180dd943b: mov r15, rax
    r15 = v9563;

    // 0x180dd946a: mov r11, qword ptr [rbp - 0x28]
    r11 = v2877;

    // 0x180dd9475: mov rbx, rcx
    rbx = v9644;

    // 0x180dd947e: sub r8, rax
    r8 = v9665;

    // 0x180dd948e: add rdx, qword ptr [rbp - 0x1a0]
    rdx = v3370;

    // 0x180dd9499: add rdx, r10
    rdx = v9699;

    // 0x180dd949f: add rdx, rax
    rdx = v9715;

    // 0x180dd94af: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4561;

    // 0x180dd94bd: add rsi, rcx
    rsi = v9733;

    // 0x180dd94c7: mov rcx, rbx
    rcx = v9655;

    // 0x180dd94ca: mov r12, rbx
    r12 = v9655;

    // 0x180dd94d1: or rcx, qword ptr [rbp - 0xb0]
    rcx = v2845;

    // 0x180dd94d8: or rcx, qword ptr [rbp - 0x100]
    rcx = v3152;

    // 0x180dd94df: or rcx, qword ptr [rbp - 0x108]
    rcx = v3052;

    // 0x180dd94e6: or rcx, qword ptr [rbp - 0xf8]
    rcx = v3267;

    // 0x180dd94ed: mov r14, qword ptr [rbp - 0x1f8]
    r14 = v3383;

    // 0x180dd94f4: mov rsi, r14
    rsi = v9816;

    // 0x180dd94f7: mov rax, qword ptr [rbp - 0xc0]
    rax = v3513;

    // 0x180dd94fe: sub rsi, rax
    rsi = t21;

    // 0x180dd9501: or rcx, r15
    rcx = v9743;

    // 0x180dd950c: add rsi, rax
    rsi = v9820;

    // 0x180dd9537: mov r10, rdi
    r10 = v9534;

    // 0x180dd955e: mov r9, r8
    r9 = v9984;

    // 0x180dd9565: or rdx, r9
    rdx = v9994;

    // 0x180dd95a8: or rdx, r8
    rdx = v10099;

    // 0x180dd95ab: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6642;

    // 0x180dd95dc: mov r8, rcx
    r8 = v10209;

    // 0x180dd95e3: or rdi, r8
    rdi = v10219;

    // 0x180dd961a: or rdi, rcx
    rdi = v10317;

    // 0x180dd9627: mov r10, r14
    r10 = v9816;

    // 0x180dd962a: xor r10, r9
    r10 = t22;

    // 0x180dd962d: imul r10, r9
    r10 = t23;

    // 0x180dd9631: mov rcx, r10
    rcx = v10349;

    // 0x180dd9634: shr rcx, 0x3c
    rcx = t24;

    // 0x180dd9638: mov rax, r10
    rax = v10349;

    // 0x180dd963b: shr rax, 0x20
    rax = t25;

    // 0x180dd963f: shr rax, cl
    rax = t26;

    // 0x180dd964c: mov rbx, r14
    rbx = v9816;

    // 0x180dd964f: xor rbx, r11
    rbx = t27;

    // 0x180dd9652: imul rbx, r11
    rbx = t28;

    // 0x180dd9656: mov rcx, rbx
    rcx = v10389;

    // 0x180dd9659: shr rcx, 0x3c
    rcx = t29;

    // 0x180dd965d: mov r8, rbx
    r8 = v10389;

    // 0x180dd9660: shr r8, 0x20
    r8 = t30;

    // 0x180dd9664: shr r8, cl
    r8 = t31;

    // 0x180dd9667: xor rax, r10
    rax = t32;

    // 0x180dd966a: imul rax, r9
    rax = t33;

    // 0x180dd966e: xor r8, rbx
    r8 = t34;

    // 0x180dd9671: imul r8, r11
    r8 = t35;

    // 0x180dd9675: xor rax, r8
    rax = t36;

    // 0x180dd9682: xor r9, rax
    r9 = t37;

    // 0x180dd968f: mov r10, r14
    r10 = v9816;

    // 0x180dd9692: xor r10, rax
    r10 = t38;

    // 0x180dd9695: imul r10, rax
    r10 = t39;

    // 0x180dd9699: mov rcx, r10
    rcx = v10467;

    // 0x180dd969c: shr rcx, 0x3c
    rcx = t40;

    // 0x180dd96a0: mov r11, r10
    r11 = v10467;

    // 0x180dd96a3: shr r11, 0x20
    r11 = t41;

    // 0x180dd96a7: shr r11, cl
    r11 = t42;

    // 0x180dd96aa: xor r11, r10
    r11 = t43;

    // 0x180dd96ad: imul r11, rax
    r11 = t44;

    // 0x180dd96b1: xor r11, r8
    r11 = t45;

    // 0x180dd96be: xor rcx, r11
    rcx = t46;

    // 0x180dd96c1: sub rdi, rdx
    rdi = v10331;

    // 0x180dd96c6: or rcx, r9
    rcx = t47;

    // 0x180dd96c9: sete al
    rax = t48;

    // 0x180dd96d6: mov r11, r14
    r11 = v9816;

    // 0x180dd96d9: xor r11, r9
    r11 = t49;

    // 0x180dd96dc: imul r11, r9
    r11 = t50;

    // 0x180dd96e0: mov rcx, r11
    rcx = v10558;

    // 0x180dd96e3: shr rcx, 0x3c
    rcx = t51;

    // 0x180dd96e7: mov r10, r11
    r10 = v10558;

    // 0x180dd96ea: shr r10, 0x20
    r10 = t52;

    // 0x180dd96ee: shr r10, cl
    r10 = t53;

    // 0x180dd96f1: xor r10, r11
    r10 = t54;

    // 0x180dd96f4: imul r10, r9
    r10 = t55;

    // 0x180dd96f8: xor r10, r8
    r10 = t56;

    // 0x180dd970d: sete cl
    rcx = t57;

    // 0x180dd9710: and ecx, eax
    rcx = t58;

    // 0x180dd9712: or rcx, qword ptr [rbp - 0xd8]
    rcx = v10620;

    // 0x180dd9721: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3396;

    // 0x180dd9728: sub rcx, rdx
    rcx = v10649;

    // 0x180dd972f: sub rcx, rdi
    rcx = v10651;

    // 0x180dd9732: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9038;

    // 0x180dd9736: or rdi, qword ptr [rbp - 0x40]
    rdi = v9140;

    // 0x180dd9745: mov rsi, r12
    rsi = v9775;

    // 0x180dd9748: or rsi, r15
    rsi = v9743;

    // 0x180dd9752: mov r8, r15
    r8 = v9743;

    // 0x180dd9755: or rsi, qword ptr [rbp - 0x48]
    rsi = v6527;

    // 0x180dd9759: or rsi, rdi
    rsi = v10689;

    // 0x180dd975c: imul rcx, rsi
    rcx = v10661;

    // 0x180dd9760: add rcx, rax
    rcx = v10732;

    // 0x180dd976f: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3552;

    // 0x180dd9776: mov r9d, ecx
    r9 = t59;

    // 0x180dd9779: and r9d, eax
    r9 = t60;

    // 0x180dd977c: add r9d, r9d
    r9 = t61;

    // 0x180dd977f: lea r14d, [rcx + rax]
    r14 = t62;

    // 0x180dd9783: and r14d, r13d
    r14 = t63;

    // 0x180dd9786: neg r9d
    r9 = t64;

    // 0x180dd9789: add r9d, ecx
    r9 = t65;

    // 0x180dd978c: add r9d, 0x50cc34
    r9 = t66;

    // 0x180dd9793: and r9d, r13d
    r9 = t67;

    // 0x180dd9796: mov r12, rcx
    r12 = v10757;

    // 0x180dd9799: shr r12, 0x18
    r12 = t68;

    // 0x180dd979d: mov r10, rcx
    r10 = v10757;

    // 0x180dd97a0: shr r10, 0x17
    r10 = t69;

    // 0x180dd97a4: and r10d, 0x26371c
    r10 = t70;

    // 0x180dd97b1: setb r11b
    r11 = t71;

    // 0x180dd97ba: seta bl
    rbx = t72;

    // 0x180dd97bd: lea eax, [r11 + r12]
    rax = t73;

    // 0x180dd97c1: add eax, 0xff931b8e
    rax = t74;

    // 0x180dd97c6: mov r14d, eax
    r14 = t74;

    // 0x180dd97c9: sub eax, r10d
    rax = t75;

    // 0x180dd97cc: sub eax, ebx
    rax = t76;

    // 0x180dd97ce: mov r15d, eax
    r15 = t76;

    // 0x180dd97d1: shl rax, 0x18
    rax = t77;

    // 0x180dd97d5: or r9, rax
    r9 = t78;

    // 0x180dd97d8: lea edx, [r11 + r12]
    rdx = t79;

    // 0x180dd97e1: and r14d, eax
    r14 = t80;

    // 0x180dd97e4: and r15d, eax
    r15 = t81;

    // 0x180dd97e7: mov r12, rcx
    r12 = v10757;

    // 0x180dd97ea: shr r12, 0x30
    r12 = t82;

    // 0x180dd97ee: shr rcx, 0x2f
    rcx = t83;

    // 0x180dd97f2: and ecx, 0x94b
    rcx = t84;

    // 0x180dd9801: setb al
    rax = t85;

    // 0x180dd980d: sete r13b
    r13 = t86;

    // 0x180dd9811: and r13d, r11d
    r13 = t87;

    // 0x180dd9814: or r13d, eax
    r13 = t88;

    // 0x180dd9819: or r10d, ebx
    r10 = t89;

    // 0x180dd981c: sete al
    rax = t90;

    // 0x180dd981f: and eax, ebx
    rax = t91;

    // 0x180dd9826: seta dl
    rdx = t92;

    // 0x180dd9829: or edx, eax
    rdx = t93;

    // 0x180dd982b: add edx, ecx
    rdx = t94;

    // 0x180dd982d: add r13d, r12d
    r13 = t95;

    // 0x180dd9830: sub r13d, edx
    r13 = t96;

    // 0x180dd9833: add r13d, 0xffff84a5
    r13 = t97;

    // 0x180dd983a: shl r13, 0x30
    r13 = t98;

    // 0x180dd9848: and r9, rbx
    r9 = t99;

    // 0x180dd984b: or r9, r13
    r9 = t100;

    // 0x180dd984e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3422;

    // 0x180dd9855: sub rdx, r9
    rdx = t101;

    // 0x180dd9858: mov rax, qword ptr [rbp - 8]
    rax = v8796;

    // 0x180dd985c: mov r11, qword ptr [rbp - 0x48]
    r11 = v6527;

    // 0x180dd9860: or rax, r11
    rax = v11146;

    // 0x180dd9863: or rax, qword ptr [rbp - 0x18]
    rax = v11150;

    // 0x180dd9867: imul rax, rdx
    rax = v11138;

    // 0x180dd986b: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v5063;

    // 0x180dd9872: sub r10, r9
    r10 = t102;

    // 0x180dd9875: lea rcx, [r9 + rax]
    rcx = t103;

    // 0x180dd9879: mov r14, qword ptr [rbp - 0xd0]
    r14 = v9534;

    // 0x180dd9880: mov r15, r14
    r15 = v11180;

    // 0x180dd9883: sub r15, rcx
    r15 = t104;

    // 0x180dd9886: imul r15, qword ptr [rbp - 0x40]
    r15 = v11184;

    // 0x180dd988b: sub r10, r15
    r10 = t105;

    // 0x180dd988e: sub r10, rax
    r10 = t106;

    // 0x180dd9891: add rax, r15
    rax = t107;

    // 0x180dd9894: sub rdx, rax
    rdx = t108;

    // 0x180dd9897: add r15, rcx
    r15 = t109;

    // 0x180dd989a: mov r9, qword ptr [rbp - 0x38]
    r9 = v9655;

    // 0x180dd98a2: sub rdx, r10
    rdx = v11220;

    // 0x180dd98a5: add r15, r10
    r15 = v11228;

    // 0x180dd98b3: add r15, rdx
    r15 = v11250;

    // 0x180dd98bd: mov rax, qword ptr [rbp - 0x70]
    rax = v7904;

    // 0x180dd98c1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7007;

    // 0x180dd98e1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7963;

    // 0x180dd98e7: mov rcx, rdx
    rcx = v11334;

    // 0x180dd990b: mov rax, qword ptr [rbp - 0x58]
    rax = v8038;

    // 0x180dd9913: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7981;

    // 0x180dd9927: mov rax, qword ptr [rbp - 0xe8]
    rax = v8134;

    // 0x180dd9935: mov rax, r15
    rax = v11403;

    // 0x180dd9946: mov r10, qword ptr [rbp - 0x30]
    r10 = v10627;

    // 0x180dd994a: imul rcx, r10
    rcx = t110;

    // 0x180dd994e: or rdi, r11
    rdi = v10689;

    // 0x180dd9951: sub rax, rcx
    rax = t111;

    // 0x180dd9954: mov r11, rcx
    r11 = v11495;

    // 0x180dd9957: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3435;

    // 0x180dd995e: add rdx, rax
    rdx = t112;

    // 0x180dd9961: imul rdi, rdx
    rdi = v11518;

    // 0x180dd9965: sub rax, rdi
    rax = t113;

    // 0x180dd9972: add rcx, rax
    rcx = t114;

    // 0x180dd9975: sub rdx, rdi
    rdx = t115;

    // 0x180dd9978: add r11, r15
    r11 = t116;

    // 0x180dd997b: add r11, rdi
    r11 = t117;

    // 0x180dd9982: sub rdx, rcx
    rdx = v11548;

    // 0x180dd9985: add r11, rcx
    r11 = v11564;

    // 0x180dd9988: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5033;

    // 0x180dd999a: mov rax, qword ptr [rbp - 0x20]
    rax = v6642;

    // 0x180dd99a5: add r11, rdx
    r11 = v11584;

    // 0x180dd99ac: sub rax, r14
    rax = v11620;

    // 0x180dd99b3: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3474;

    // 0x180dd99ba: sub rdx, r14
    rdx = v11662;

    // 0x180dd99bd: sub rdx, rax
    rdx = v11664;

    // 0x180dd99c0: imul rdx, rsi
    rdx = v11672;

    // 0x180dd99c4: add rdx, rax
    rdx = v11680;

    // 0x180dd99c7: add rdx, r14
    rdx = v11684;

    // 0x180dd99de: mov rax, rdi
    rax = v11592;

    // 0x180dd99f0: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2845;

    // 0x180dd9a01: mov r8, qword ptr [rbp - 0x100]
    r8 = v10671;

    // 0x180dd9a08: mov rcx, r8
    rcx = v11751;

    // 0x180dd9a0b: or rcx, r11
    rcx = v11753;

    // 0x180dd9a0e: mov rbx, rcx
    rbx = v11755;

    // 0x180dd9a11: mov rax, qword ptr [rbp - 0xf8]
    rax = v10698;

    // 0x180dd9a18: or rbx, rax
    rbx = v11762;

    // 0x180dd9a1b: mov r15, qword ptr [rbp - 0x130]
    r15 = v4242;

    // 0x180dd9a22: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3448;

    // 0x180dd9a29: lea r14, [r15 + rdx]
    r14 = v11775;

    // 0x180dd9a2d: imul r14, rbx
    r14 = v11777;

    // 0x180dd9a31: imul rbx, qword ptr [rbp - 0xa8]
    rbx = v3554;

    // 0x180dd9a52: mov r9, qword ptr [rbp - 0x138]
    r9 = v4222;

    // 0x180dd9a6f: imul r10, qword ptr [rbp - 8]
    r10 = v11823;

    // 0x180dd9a74: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3500;

    // 0x180dd9a7b: sub rsi, r12
    rsi = t118;

    // 0x180dd9a7e: sub rsi, r10
    rsi = t119;

    // 0x180dd9a8b: add r9, rsi
    r9 = t120;

    // 0x180dd9a8e: or rax, r8
    rax = v11751;

    // 0x180dd9a91: imul rax, r9
    rax = v11855;

    // 0x180dd9aa5: add rsi, rax
    rsi = v11870;

    // 0x180dd9aac: add r15, qword ptr [rbp - 0xc0]
    r15 = v3513;

    // 0x180dd9ab3: imul rcx, r15
    rcx = v11911;

    // 0x180dd9ab7: sub rdx, rcx
    rdx = t121;

    // 0x180dd9ac4: add rsi, rdx
    rsi = t122;

    // 0x180dd9ac7: add r14, rdi
    r14 = v11779;

    // 0x180dd9ad1: add rbx, rdi
    rbx = v11783;

    // 0x180dd9adb: sub r15, rcx
    r15 = t123;

    // 0x180dd9ade: add rcx, rdi
    rcx = v11919;

    // 0x180dd9ae6: sub r15, rsi
    r15 = v11979;

    // 0x180dd9ae9: add rcx, rsi
    rcx = v11987;

    // 0x180dd9af4: add rcx, r15
    rcx = v12007;

    // 0x180dd9afe: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3539;

    // 0x180dd9b12: mov r8, qword ptr [rbp - 0x158]
    r8 = v3526;

    // 0x180dd9b2c: mov r9, qword ptr [rbp - 0x118]
    r9 = v4528;

    // 0x180dd9b40: mov r10, qword ptr [rbp - 0x28]
    r10 = v2877;

    // 0x180dd9b4a: mov bl, byte ptr [rbp - 0xe0]
    rbx = t124;

    // 0x180dd9b50: or bl, byte ptr [rbp - 0x4c]
    rbx = t124;

    // 0x180dd9b53: or bl, byte ptr [rbp - 0xf0]
    rbx = t124;

    // 0x180dd9b5f: or r11, qword ptr [rbp - 0x40]
    r11 = v9140;

    // 0x180dd9b63: or r11, rdi
    r11 = v12130;

    // 0x180dd9b66: or r11, r9
    r11 = v12137;

    // 0x180dd9b69: or r11, qword ptr [rbp - 0x18]
    r11 = v12144;

    // 0x180dd9b71: mov rax, r11
    rax = v12151;

    // 0x180dd9b77: add rdx, r8
    rdx = v12158;

    // 0x180dd9b7a: add rax, r13
    rax = v11724;

    // 0x180dd9b7d: adc rdx, rsi
    rdx = v12048;

    // 0x180dd9ba5: mov rax, qword ptr [rbp - 0x160]
    rax = v5867;

    // 0x180dd9bb0: imul rax, qword ptr [rbp - 0x30]
    rax = t125;

    // 0x180dd9bbc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11455;

    // 0x180dd9bc0: sub rsi, rax
    rsi = t126;

    // 0x180dd9bcd: mov rax, qword ptr [rbp - 0xa0]
    rax = v3069;

    // 0x180dd9bd8: lea rcx, [rsi + rax]
    rcx = v12262;

    // 0x180dd9bdc: mov rax, qword ptr [rbp - 0x48]
    rax = v6527;

    // 0x180dd9beb: sub rsi, rax
    rsi = v12262;

    // 0x180dd9bf2: add rdx, rsi
    rdx = v12297;

    // 0x180dd9bf5: imul rdx, qword ptr [rbp - 8]
    rdx = v12316;

    // 0x180dd9bfe: add rax, rdx
    rax = v12324;

    // 0x180dd9c01: sub rcx, rax
    rcx = t127;

    // 0x180dd9c0d: mov r12, qword ptr [rbp - 0x180]
    r12 = v3487;

    // 0x180dd9c14: mov rcx, r12
    rcx = v12368;

    // 0x180dd9c21: mov r11, qword ptr [rbp - 0x20]
    r11 = v6642;

    // 0x180dd9c25: mov rsi, r11
    rsi = v12390;

    // 0x180dd9c39: mov rdx, rsi
    rdx = v12394;

    // 0x180dd9c43: mov rax, rsi
    rax = v12394;

    // 0x180dd9c55: mov r14, rdx
    r14 = v12459;

    // 0x180dd9c5c: add r14, rax
    r14 = v12444;

    // 0x180dd9c5f: mov r10, r11
    r10 = v12422;

    // 0x180dd9c66: mov r15, r10
    r15 = v12482;

    // 0x180dd9c6d: add r15, r14
    r15 = v12472;

    // 0x180dd9c70: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3448;

    // 0x180dd9c77: lea r9d, [r15 + r13]
    r9 = t128;

    // 0x180dd9c7b: mov ebx, r9d
    rbx = t128;

    // 0x180dd9c7e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3513;

    // 0x180dd9c85: lea esi, [r9 + r8]
    rsi = t129;

    // 0x180dd9c89: and r9d, r8d
    r9 = t130;

    // 0x180dd9c8c: add r9d, r9d
    r9 = t131;

    // 0x180dd9c8f: mov ecx, esi
    rcx = t129;

    // 0x180dd9c91: sub esi, r9d
    rsi = t132;

    // 0x180dd9c94: mov rax, qword ptr [rbp - 0x28]
    rax = v12347;

    // 0x180dd9cc0: and ebx, r15d
    rbx = t133;

    // 0x180dd9cc3: and ecx, r15d
    rcx = t134;

    // 0x180dd9cc6: and esi, r15d
    rsi = t135;

    // 0x180dd9cc9: shr r13, 0x18
    r13 = t136;

    // 0x180dd9ccd: mov r15, r8
    r15 = v12510;

    // 0x180dd9cd0: shr r15, 0x18
    r15 = t137;

    // 0x180dd9cd8: mov r8, rbx
    r8 = v12588;

    // 0x180dd9ce2: seta dil
    rdi = t138;

    // 0x180dd9ce6: mov ebx, edi
    rbx = t139;

    // 0x180dd9cf3: seta dil
    rdi = t140;

    // 0x180dd9cfd: add r13d, edi
    r13 = t141;

    // 0x180dd9d00: lea eax, [r15 + r13]
    rax = t142;

    // 0x180dd9d04: mov rdi, r13
    rdi = v12692;

    // 0x180dd9d0e: add eax, ebx
    rax = t143;

    // 0x180dd9d10: mov ebx, eax
    rbx = t143;

    // 0x180dd9d17: seta r13b
    r13 = t144;

    // 0x180dd9d26: mov rax, qword ptr [rbp - 0x20]
    rax = v6642;

    // 0x180dd9d2e: mov r11, qword ptr [rbp - 0x128]
    r11 = v12372;

    // 0x180dd9d39: mov rax, qword ptr [rbp - 0x180]
    rax = v3487;

    // 0x180dd9d4b: mov r8, rax
    r8 = v12779;

    // 0x180dd9d4e: mov rcx, r9
    rcx = v12569;

    // 0x180dd9d81: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3513;

    // 0x180dd9d88: mov rdx, r12
    rdx = v12889;

    // 0x180dd9d8b: shr rdx, 0x17
    rdx = t145;

    // 0x180dd9d8f: mov r8, qword ptr [rbp - 0x120]
    r8 = v12588;

    // 0x180dd9d96: shr r8d, 0x17
    r8 = t146;

    // 0x180dd9d9a: lea r9d, [rcx + rdi]
    r9 = t141;

    // 0x180dd9d9e: lea edi, [r8 + r9*2]
    rdi = t147;

    // 0x180dd9da2: and edi, edx
    rdi = t148;

    // 0x180dd9da4: add edi, r13d
    rdi = t149;

    // 0x180dd9da7: mov r11d, ebx
    r11 = t143;

    // 0x180dd9daa: mov edx, ebx
    rdx = t143;

    // 0x180dd9dac: sub edx, edi
    rdx = t150;

    // 0x180dd9dae: add edx, ecx
    rdx = t150;

    // 0x180dd9db0: mov r13d, edx
    r13 = t150;

    // 0x180dd9db3: shl rdx, 0x18
    rdx = t151;

    // 0x180dd9db7: or rsi, rdx
    rsi = t152;

    // 0x180dd9dc3: and r9d, ebx
    r9 = t153;

    // 0x180dd9dc6: and r13d, ebx
    r13 = t154;

    // 0x180dd9dc9: mov r8, r12
    r8 = v12889;

    // 0x180dd9dcc: shr r8, 0x30
    r8 = t155;

    // 0x180dd9dd4: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3448;

    // 0x180dd9ddb: shr r14, 0x30
    r14 = t156;

    // 0x180dd9de2: mov r8d, dword ptr [rbp - 0x140]
    r8 = t157;

    // 0x180dd9de9: add r15d, r8d
    r15 = t158;

    // 0x180dd9df6: sete r10b
    r10 = t159;

    // 0x180dd9dfa: and r10d, r8d
    r10 = t160;

    // 0x180dd9dfd: add ecx, r11d
    rcx = t143;

    // 0x180dd9e00: and ecx, ebx
    rcx = t161;

    // 0x180dd9e08: seta r8b
    r8 = t162;

    // 0x180dd9e0c: or r8d, r10d
    r8 = t163;

    // 0x180dd9e1c: sete r15b
    r15 = t164;

    // 0x180dd9e20: and r15d, dword ptr [rbp - 0x150]
    r15 = t165;

    // 0x180dd9e2d: seta r10b
    r10 = t166;

    // 0x180dd9e31: or r10d, r15d
    r10 = t167;

    // 0x180dd9e34: add eax, r14d
    rax = t168;

    // 0x180dd9e37: shr r9d, 0x17
    r9 = t169;

    // 0x180dd9e3b: lea edx, [rax + r10]
    rdx = t170;

    // 0x180dd9e3f: lea edx, [r9 + rdx*2]
    rdx = t171;

    // 0x180dd9e43: mov r9, r12
    r9 = v12889;

    // 0x180dd9e46: shr r9, 0x2f
    r9 = t172;

    // 0x180dd9e4a: and edx, r9d
    rdx = t173;

    // 0x180dd9e53: mov r12, qword ptr [rbp - 0x200]
    r12 = v2673;

    // 0x180dd9e5a: mov r14, qword ptr [rbp - 0x90]
    r14 = v9754;

    // 0x180dd9e65: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9852;

    // 0x180dd9e71: mov rcx, qword ptr [rbp - 0x170]
    rcx = v10736;

    // 0x180dd9e7d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v11273;

    // 0x180dd9e89: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11631;

    // 0x180dd9e95: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11941;

    // 0x180dd9ea4: mov rcx, qword ptr [rbp - 0x178]
    rcx = v11692;

    // 0x180dd9eb3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11960;

    // 0x180dd9ec2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11892;

    // 0x180dd9ece: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12019;

    // 0x180dd9edd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12216;

    // 0x180dd9ee9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12195;

    // 0x180dd9ef8: seta r9b
    r9 = t174;

    // 0x180dd9f04: sete cl
    rcx = t175;

    // 0x180dd9f07: and ecx, dword ptr [rbp - 0x148]
    rcx = t176;

    // 0x180dd9f0d: or ecx, r9d
    rcx = t177;

    // 0x180dd9f10: add ecx, edx
    rcx = t178;

    // 0x180dd9f12: add eax, dword ptr [rbp - 0x20]
    rax = t179;

    // 0x180dd9f15: add eax, r10d
    rax = t180;

    // 0x180dd9f18: add eax, r8d
    rax = t181;

    // 0x180dd9f1b: sub eax, ecx
    rax = t182;

    // 0x180dd9f27: and rsi, rcx
    rsi = t183;

    // 0x180dd9f2a: shl rax, 0x30
    rax = t184;

    // 0x180dd9f2e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12297;

    // 0x180dd9f32: add rsi, rcx
    rsi = t185;

    // 0x180dd9f35: mov r10, qword ptr [rbp - 0xa0]
    r10 = v12545;

    // 0x180dd9f3c: sub rsi, r10
    rsi = v13468;

    // 0x180dd9f3f: add rsi, rax
    rsi = t186;

    // 0x180dd9f4c: mov r8, qword ptr [rbp - 0x198]
    r8 = v3409;

    // 0x180dd9f57: add rax, rcx
    rax = t187;

    // 0x180dd9f5a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12324;

    // 0x180dd9f5e: sub rsi, rdx
    rsi = t188;

    // 0x180dd9f61: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9140;

    // 0x180dd9f65: imul rsi, rdi
    rsi = v13512;

    // 0x180dd9f69: sub rax, r10
    rax = v13502;

    // 0x180dd9f6c: sub rax, rdx
    rax = t189;

    // 0x180dd9f6f: sub rax, rsi
    rax = t190;

    // 0x180dd9f7c: add rcx, rax
    rcx = t191;

    // 0x180dd9f7f: mov r9, qword ptr [rbp - 0x28]
    r9 = v12347;

    // 0x180dd9f83: sub r9, r10
    r9 = v13560;

    // 0x180dd9f86: sub r9, rsi
    r9 = t192;

    // 0x180dd9f89: mov r11, qword ptr [rbp - 0x158]
    r11 = v12282;

    // 0x180dd9f90: add r11, qword ptr [rbp - 0x70]
    r11 = v11403;

    // 0x180dd9f94: add r11, qword ptr [rbp - 0x160]
    r11 = t193;

    // 0x180dd9f9b: add r11, rdx
    r11 = t194;

    // 0x180dd9f9e: add r11, r10
    r11 = v13596;

    // 0x180dd9fa1: add r11, rsi
    r11 = t195;

    // 0x180dd9fa4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v9655;

    // 0x180dd9fac: mov rax, r9
    rax = v13570;

    // 0x180dd9faf: sub rax, rcx
    rax = v13626;

    // 0x180dd9fb2: add r11, rcx
    r11 = v13612;

    // 0x180dd9fb5: mov r15, qword ptr [rbp - 0xb8]
    r15 = v10716;

    // 0x180dd9fc0: add r11, rax
    r11 = v13636;

    // 0x180dd9fcb: mov rax, qword ptr [rbp - 0xc8]
    rax = v3448;

    // 0x180dd9fd2: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3552;

    // 0x180dd9fd9: sub rcx, rax
    rcx = t196;

    // 0x180dd9fe1: add rcx, rax
    rcx = v13669;

    // 0x180dd9ff6: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3370;

    // 0x180dda000: mov r11, qword ptr [rbp - 8]
    r11 = v8796;

    // 0x180dda004: imul rax, r11
    rax = v13708;

    // 0x180dda019: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9615;

    // 0x180dda020: sub rdx, rcx
    rdx = v13738;

    // 0x180dda023: mov r9, rdx
    r9 = v13746;

    // 0x180dda036: add rax, rcx
    rax = v13766;

    // 0x180dda04a: add rcx, rdx
    rcx = v13784;

    // 0x180dda07c: mov r9, qword ptr [rbp - 0x48]
    r9 = v6527;

    // 0x180dda09c: add rax, r9
    rax = v13860;

    // 0x180dda09f: imul rax, r11
    rax = v13862;

    // 0x180dda0b8: sub r9, rcx
    r9 = v13874;

    // 0x180dda0c8: imul rdx, rdi
    rdx = v13906;

    // 0x180dda0e0: sub r9, rsi
    r9 = v13918;

    // 0x180dda0f4: mov r9, r10
    r9 = v13850;

    // 0x180dda0f7: add r9, r8
    r9 = v13496;

    // 0x180dda0fd: add r9, rcx
    r9 = v13972;

    // 0x180dda103: add r9, rsi
    r9 = v13988;

    // 0x180dda106: add r9, rdi
    r9 = v13996;

    // 0x180dda120: pop rbp
    rbp = v2057;

    // 0x1803cbc5d: mov rsp, r12
    rsp = v13213;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13228;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13241;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13254;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13267;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13280;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13293;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13306;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13319;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13332;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13650;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13685;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803cbc6d: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee7f = t204;
    *(uint8_t*)0x7fff001fee7e = t205;
    *(uint8_t*)0x7fff001fee7d = t206;
    *(uint8_t*)0x7fff001fee7c = t207;
    *(uint8_t*)0x7fff001fee7b = t208;
    *(uint8_t*)0x7fff001fee7a = t209;
    *(uint8_t*)0x7fff001fee79 = t210;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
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
    *(uint8_t*)0x7fff001feebf = t218;
    *(uint8_t*)0x7fff001feebe = t219;
    *(uint8_t*)0x7fff001feebd = t220;
    *(uint8_t*)0x7fff001feebc = t221;
    *(uint8_t*)0x7fff001feebb = t222;
    *(uint8_t*)0x7fff001feeba = t223;
    *(uint8_t*)0x7fff001feeb9 = t224;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t225;
    *(uint8_t*)0x7fff001feec6 = t226;
    *(uint8_t*)0x7fff001feec5 = t227;
    *(uint8_t*)0x7fff001feec4 = t228;
    *(uint8_t*)0x7fff001feec3 = t229;
    *(uint8_t*)0x7fff001feec2 = t230;
    *(uint8_t*)0x7fff001feec1 = t231;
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
    *(uint8_t*)0x7fff001feee7 = t232;
    *(uint8_t*)0x7fff001feee6 = t233;
    *(uint8_t*)0x7fff001feee5 = t234;
    *(uint8_t*)0x7fff001feee4 = t235;
    *(uint8_t*)0x7fff001feee3 = t236;
    *(uint8_t*)0x7fff001feee2 = t237;
    *(uint8_t*)0x7fff001feee1 = t238;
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
    *(uint8_t*)0x7fff001feeff = t239;
    *(uint8_t*)0x7fff001feefe = t240;
    *(uint8_t*)0x7fff001feefd = t241;
    *(uint8_t*)0x7fff001feefc = t242;
    *(uint8_t*)0x7fff001feefb = t243;
    *(uint8_t*)0x7fff001feefa = t244;
    *(uint8_t*)0x7fff001feef9 = t245;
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
    *(uint8_t*)0x7fff001fef0f = t246;
    *(uint8_t*)0x7fff001fef0e = t247;
    *(uint8_t*)0x7fff001fef0d = t248;
    *(uint8_t*)0x7fff001fef0c = t249;
    *(uint8_t*)0x7fff001fef0b = t250;
    *(uint8_t*)0x7fff001fef0a = t251;
    *(uint8_t*)0x7fff001fef09 = t252;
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
    *(uint8_t*)0x7fff001fef37 = t253;
    *(uint8_t*)0x7fff001fef36 = t254;
    *(uint8_t*)0x7fff001fef35 = t255;
    *(uint8_t*)0x7fff001fef34 = t256;
    *(uint8_t*)0x7fff001fef33 = t257;
    *(uint8_t*)0x7fff001fef32 = t258;
    *(uint8_t*)0x7fff001fef31 = t259;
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
    *(uint8_t*)0x7fff001fef67 = t260;
    *(uint8_t*)0x7fff001fef66 = t261;
    *(uint8_t*)0x7fff001fef65 = t262;
    *(uint8_t*)0x7fff001fef64 = t263;
    *(uint8_t*)0x7fff001fef63 = t264;
    *(uint8_t*)0x7fff001fef62 = t265;
    *(uint8_t*)0x7fff001fef61 = t266;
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
    *(uint8_t*)0x7fff001fef7f = t267;
    *(uint8_t*)0x7fff001fef7e = t268;
    *(uint8_t*)0x7fff001fef7d = t269;
    *(uint8_t*)0x7fff001fef7c = t270;
    *(uint8_t*)0x7fff001fef7b = t271;
    *(uint8_t*)0x7fff001fef7a = t272;
    *(uint8_t*)0x7fff001fef79 = t273;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t274;
    *(uint8_t*)0x7fff001fefbe = t275;
    *(uint8_t*)0x7fff001fefbd = t276;
    *(uint8_t*)0x7fff001fefbc = t277;
    *(uint8_t*)0x7fff001fefbb = t278;
    *(uint8_t*)0x7fff001fefba = t279;
    *(uint8_t*)0x7fff001fefb9 = t280;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803a3d16: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180eaaf08: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180eaaf19: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180dd7ec7: push rbp
    *(uint8_t*)0x7fff001fee37 = t274;
    *(uint8_t*)0x7fff001fee36 = t275;
    *(uint8_t*)0x7fff001fee35 = t276;
    *(uint8_t*)0x7fff001fee34 = t277;
    *(uint8_t*)0x7fff001fee33 = t278;
    *(uint8_t*)0x7fff001fee32 = t279;
    *(uint8_t*)0x7fff001fee31 = t280;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180dd7ef6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1ccf510b0efceea8;

    // 0x180dd7efc: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2815;

    // 0x180dd7f0c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1ccf510b0efceea7;

    // 0x180dd7f15: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2845;

    // 0x180dd7f28: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf5763df471d4e57c;

    // 0x180dd7f2e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2877;

    // 0x180dd7fcf: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3052;

    // 0x180dd8008: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x2b;
    *(uint8_t*)0x7fff001fed46 = 0x84;
    *(uint8_t*)0x7fff001fed45 = 0xb2;
    *(uint8_t*)0x7fff001fed44 = 0xa5;
    *(uint8_t*)0x7fff001fed43 = 0x33;
    *(uint8_t*)0x7fff001fed42 = 0x5c;
    *(uint8_t*)0x7fff001fed41 = 0x51;
    *(uint64_t*)0x7fff001fed40 = v3034;

    // 0x180dd8022: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v3152;

    // 0x180dd803f: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v3069;

    // 0x180dd8075: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd807c: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v3267;

    // 0x180dd80cf: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x25;
    *(uint8_t*)0x7fff001fec96 = 0x59;
    *(uint8_t*)0x7fff001fec95 = 0x36;
    *(uint8_t*)0x7fff001fec94 = 0xb7;
    *(uint8_t*)0x7fff001fec93 = 0x7;
    *(uint8_t*)0x7fff001fec92 = 0x6e;
    *(uint8_t*)0x7fff001fec91 = 0xbd;
    *(uint64_t*)0x7fff001fec90 = v3370;

    // 0x180dd80db: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t281;
    *(uint8_t*)0x7fff001fec3e = t282;
    *(uint8_t*)0x7fff001fec3d = t283;
    *(uint8_t*)0x7fff001fec3c = t284;
    *(uint8_t*)0x7fff001fec3b = t285;
    *(uint8_t*)0x7fff001fec3a = t286;
    *(uint8_t*)0x7fff001fec39 = t287;
    *(uint64_t*)0x7fff001fec38 = v3383;

    // 0x180dd80e7: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t288;
    *(uint8_t*)0x7fff001fecc6 = t289;
    *(uint8_t*)0x7fff001fecc5 = t290;
    *(uint8_t*)0x7fff001fecc4 = t291;
    *(uint8_t*)0x7fff001fecc3 = t292;
    *(uint8_t*)0x7fff001fecc2 = t293;
    *(uint8_t*)0x7fff001fecc1 = t294;
    *(uint64_t*)0x7fff001fecc0 = v3396;

    // 0x180dd80f3: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v3409;

    // 0x180dd80ff: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t295;
    *(uint8_t*)0x7fff001fed26 = t296;
    *(uint8_t*)0x7fff001fed25 = t297;
    *(uint8_t*)0x7fff001fed24 = t298;
    *(uint8_t*)0x7fff001fed23 = t299;
    *(uint8_t*)0x7fff001fed22 = t300;
    *(uint8_t*)0x7fff001fed21 = t301;
    *(uint64_t*)0x7fff001fed20 = v3422;

    // 0x180dd810e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t302;
    *(uint8_t*)0x7fff001fecf6 = t303;
    *(uint8_t*)0x7fff001fecf5 = t304;
    *(uint8_t*)0x7fff001fecf4 = t305;
    *(uint8_t*)0x7fff001fecf3 = t306;
    *(uint8_t*)0x7fff001fecf2 = t307;
    *(uint8_t*)0x7fff001fecf1 = t308;
    *(uint64_t*)0x7fff001fecf0 = v3435;

    // 0x180dd811d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t309;
    *(uint8_t*)0x7fff001fed6e = t310;
    *(uint8_t*)0x7fff001fed6d = t311;
    *(uint8_t*)0x7fff001fed6c = t312;
    *(uint8_t*)0x7fff001fed6b = t313;
    *(uint8_t*)0x7fff001fed6a = t314;
    *(uint8_t*)0x7fff001fed69 = t315;
    *(uint64_t*)0x7fff001fed68 = v3448;

    // 0x180dd812c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t316;
    *(uint8_t*)0x7fff001fedee = t317;
    *(uint8_t*)0x7fff001feded = t318;
    *(uint8_t*)0x7fff001fedec = t319;
    *(uint8_t*)0x7fff001fedeb = t320;
    *(uint8_t*)0x7fff001fedea = t321;
    *(uint8_t*)0x7fff001fede9 = t322;
    *(uint64_t*)0x7fff001fede8 = v3461;

    // 0x180dd8138: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t323;
    *(uint8_t*)0x7fff001fecbe = t324;
    *(uint8_t*)0x7fff001fecbd = t325;
    *(uint8_t*)0x7fff001fecbc = t326;
    *(uint8_t*)0x7fff001fecbb = t327;
    *(uint8_t*)0x7fff001fecba = t328;
    *(uint8_t*)0x7fff001fecb9 = t329;
    *(uint64_t*)0x7fff001fecb8 = v3474;

    // 0x180dd8147: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v3487;

    // 0x180dd8156: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t330;
    *(uint8_t*)0x7fff001fecee = t331;
    *(uint8_t*)0x7fff001feced = t332;
    *(uint8_t*)0x7fff001fecec = t333;
    *(uint8_t*)0x7fff001feceb = t334;
    *(uint8_t*)0x7fff001fecea = t335;
    *(uint8_t*)0x7fff001fece9 = t336;
    *(uint64_t*)0x7fff001fece8 = v3500;

    // 0x180dd8165: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t337;
    *(uint8_t*)0x7fff001fed76 = t338;
    *(uint8_t*)0x7fff001fed75 = t339;
    *(uint8_t*)0x7fff001fed74 = t340;
    *(uint8_t*)0x7fff001fed73 = t341;
    *(uint8_t*)0x7fff001fed72 = t342;
    *(uint8_t*)0x7fff001fed71 = t343;
    *(uint64_t*)0x7fff001fed70 = v3513;

    // 0x180dd8174: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3526;

    // 0x180dd8183: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3539;

    // 0x180dd819a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t344;
    *(uint8_t*)0x7fff001fed8e = t345;
    *(uint8_t*)0x7fff001fed8d = t346;
    *(uint8_t*)0x7fff001fed8c = t347;
    *(uint8_t*)0x7fff001fed8b = t348;
    *(uint8_t*)0x7fff001fed8a = t349;
    *(uint8_t*)0x7fff001fed89 = t350;
    *(uint64_t*)0x7fff001fed88 = v3554;

    // 0x180dd81ab: mov qword ptr [r8 + rdi], r15
    *(uint64_t*)0x7fff001fec20 = v3069;

    // 0x180dd81d3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3307;

    // 0x180dd8211: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fec27 = t351;
    *(uint8_t*)0x7fff001fec26 = t352;
    *(uint8_t*)0x7fff001fec25 = t353;
    *(uint8_t*)0x7fff001fec24 = t354;
    *(uint8_t*)0x7fff001fec23 = t355;
    *(uint8_t*)0x7fff001fec22 = t356;
    *(uint8_t*)0x7fff001fec21 = t357;
    *(uint64_t*)0x7fff001fec20 = v3687;

    // 0x180dd823d: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3299;

    // 0x180dd824b: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180dd827f: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001fec27 = t358;
    *(uint8_t*)0x7fff001fec26 = t359;
    *(uint8_t*)0x7fff001fec25 = t360;
    *(uint8_t*)0x7fff001fec24 = t361;
    *(uint8_t*)0x7fff001fec23 = t362;
    *(uint8_t*)0x7fff001fec22 = t363;
    *(uint8_t*)0x7fff001fec21 = t364;
    *(uint64_t*)0x7fff001fec20 = v3821;

    // 0x180dd82b9: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3728;

    // 0x180dd82cd: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3868;

    // 0x180dd8327: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t365;
    *(uint8_t*)0x7fff001fecce = t366;
    *(uint8_t*)0x7fff001feccd = t367;
    *(uint8_t*)0x7fff001feccc = t368;
    *(uint8_t*)0x7fff001feccb = t369;
    *(uint8_t*)0x7fff001fecca = t370;
    *(uint8_t*)0x7fff001fecc9 = t371;
    *(uint64_t*)0x7fff001fecc8 = v3552;

    // 0x180dd835e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4080;

    // 0x180dd8396: mov qword ptr [rbp - 0x200], r12
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xee;
    *(uint64_t*)0x7fff001fec30 = v2673;

    // 0x180dd83dd: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4222;

    // 0x180dd83f1: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v4242;

    // 0x180dd83f8: add qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t344;
    *(uint8_t*)0x7fff001fed8e = t345;
    *(uint8_t*)0x7fff001fed8d = t346;
    *(uint8_t*)0x7fff001fed8c = t347;
    *(uint8_t*)0x7fff001fed8b = t348;
    *(uint8_t*)0x7fff001fed8a = t349;
    *(uint8_t*)0x7fff001fed89 = t350;
    *(uint64_t*)0x7fff001fed88 = v3554;

    // 0x180dd841c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8425: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x1;

    // 0x180dd8435: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4105;

    // 0x180dd8457: mov qword ptr [r11 + r10], rbx
    *(uint8_t*)0x7fff001fec27 = t372;
    *(uint8_t*)0x7fff001fec26 = t373;
    *(uint8_t*)0x7fff001fec25 = t374;
    *(uint8_t*)0x7fff001fec24 = t375;
    *(uint8_t*)0x7fff001fec23 = t376;
    *(uint8_t*)0x7fff001fec22 = t377;
    *(uint8_t*)0x7fff001fec21 = t378;
    *(uint64_t*)0x7fff001fec20 = v4051;

    // 0x180dd8462: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0xbb;
    *(uint8_t*)0x7fff001fec56 = 0x26;
    *(uint8_t*)0x7fff001fec55 = 0x48;
    *(uint8_t*)0x7fff001fec54 = 0x96;
    *(uint8_t*)0x7fff001fec53 = 0x9a;
    *(uint8_t*)0x7fff001fec52 = 0xca;
    *(uint8_t*)0x7fff001fec51 = 0x53;
    *(uint64_t*)0x7fff001fec50 = v4205;

    // 0x180dd8478: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8480: mov dword ptr [rbp - 0x128], ecx
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x180dd84c3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd84c9: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4528;

    // 0x180dd85f5: movdqu xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x60;
    *(uint8_t*)0x7fff001fec86 = 0x45;
    *(uint8_t*)0x7fff001fec85 = 0xc4;
    *(uint8_t*)0x7fff001fec84 = 0x8;
    *(uint8_t*)0x7fff001fec83 = 0x71;
    *(uint8_t*)0x7fff001fec82 = 0x32;
    *(uint128_t*)0x7fff001fec80 = 0x6045c40871328f10;

    // 0x180dd86af: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0xdf;
    *(uint8_t*)0x7fff001fec46 = 0xbc;
    *(uint8_t*)0x7fff001fec45 = 0x3b;
    *(uint8_t*)0x7fff001fec44 = 0xf5;
    *(uint8_t*)0x7fff001fec43 = 0x71;
    *(uint8_t*)0x7fff001fec42 = 0x4d;
    *(uint8_t*)0x7fff001fec41 = 0x6f;
    *(uint64_t*)0x7fff001fec40 = v5063;

    // 0x180dd86d7: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fec27 = t379;
    *(uint8_t*)0x7fff001fec26 = t380;
    *(uint8_t*)0x7fff001fec25 = t381;
    *(uint8_t*)0x7fff001fec24 = t382;
    *(uint8_t*)0x7fff001fec23 = t383;
    *(uint8_t*)0x7fff001fec22 = t384;
    *(uint8_t*)0x7fff001fec21 = t385;
    *(uint64_t*)0x7fff001fec20 = v5105;

    // 0x180dd875a: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4561;

    // 0x180dd87fb: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fec27 = t386;
    *(uint8_t*)0x7fff001fec26 = t387;
    *(uint8_t*)0x7fff001fec25 = t388;
    *(uint8_t*)0x7fff001fec24 = t389;
    *(uint8_t*)0x7fff001fec23 = t390;
    *(uint8_t*)0x7fff001fec22 = t391;
    *(uint8_t*)0x7fff001fec21 = t392;
    *(uint64_t*)0x7fff001fec20 = v5440;

    // 0x180dd88fa: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x1;
    *(uint64_t*)0x7fff001fec20 = v5720;

    // 0x180dd8945: mov word ptr [rdi + rax], cx
    *(uint8_t*)0x7fff001fec81 = 0x89;
    *(uint16_t*)0x7fff001fec80 = 0x895c;

    // 0x180dd8a71: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v5033;

    // 0x180dd8a98: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6179;

    // 0x180dd8aae: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v6210;

    // 0x180dd8aba: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6230;

    // 0x180dd8ad4: test eax, eax
    *(bytes<0>*)<sym> = 0xcd76a4;

    // 0x180dd8ae7: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180dd8af9: test r11d, r11d
    *(bytes<0>*)<sym> = 0x3bf78e;

    // 0x180dd8b0c: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8b6f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6527;

    // 0x180dd8bcc: mov dword ptr [rbp - 0x190], edx
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x180dd8bdd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6642;

    // 0x180dd8be7: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6688;

    // 0x180dd8bf7: cmp esi, edi
    *(bytes<0>*)<sym> = 0xff000008;

    // 0x180dd8c12: cmp eax, esi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x180dd8c34: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6831;

    // 0x180dd8c3d: mov qword ptr [rbp - 0x160], r14
    *(uint64_t*)0x7fff001fecd0 = v5867;

    // 0x180dd8c4f: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v6873;

    // 0x180dd8c57: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v6891;

    // 0x180dd8c73: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6938;

    // 0x180dd8c84: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xec;
    *(uint64_t*)0x7fff001fed50 = v6978;

    // 0x180dd8ca5: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v7007;

    // 0x180dd8cbb: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v7046;

    // 0x180dd8cc8: mov dword ptr [rbp - 0x60], r9d
    *(uint32_t*)0x7fff001fedd0 = 0x86ff1e;

    // 0x180dd8ce3: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x7078f000;

    // 0x180dd8cf9: mov dword ptr [rbp - 0x188], r9d
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x9;
    *(uint8_t*)0x7fff001feca8 = 0x5b;
    *(uint32_t*)0x7fff001feca8 = 0x95b;

    // 0x180dd8d03: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x12;
    *(uint32_t*)0x7fff001fede4 = 0x12b8;

    // 0x180dd8d18: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x650000;

    // 0x180dd8d1e: mov dword ptr [rbp - 0x90], edi
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x180dd8d2d: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0xff95c000;

    // 0x180dd8d3a: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0xc8;
    *(uint8_t*)0x7fff001fec69 = 0x33;
    *(uint64_t*)0x7fff001fec68 = v7270;

    // 0x180dd8d45: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x27;
    *(uint8_t*)0x7fff001fec7a = 0xcd;
    *(uint8_t*)0x7fff001fec79 = 0x80;
    *(uint64_t*)0x7fff001fec78 = v7110;

    // 0x180dd8d6f: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7268;

    // 0x180dd8d79: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v7367;

    // 0x180dd8d89: mov dword ptr [rbp - 0x18c], edx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x77;
    *(uint8_t*)0x7fff001feca5 = 0xef;
    *(uint8_t*)0x7fff001feca4 = 0x1d;
    *(uint32_t*)0x7fff001feca4 = 0x77ef1d;

    // 0x180dd8d98: cmp esi, r15d
    *(bytes<0>*)<sym> = 0xffe;

    // 0x180dd8da5: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v7425;

    // 0x180dd8dbe: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7477;

    // 0x180dd8dcc: shr dword ptr [rbp - 0x68], 0xc
    *(uint32_t*)0x7fff001fedc8 = 0xc3e;

    // 0x180dd8dd6: mov dword ptr [rbp - 0x184], eax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0xfe;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0x1e;
    *(uint32_t*)0x7fff001fecac = 0xfeff1e;

    // 0x180dd8df9: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x328000;

    // 0x180dd8e0d: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xff95c000;

    // 0x180dd8e37: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xffcd76a5;

    // 0x180dd8e8c: cmp ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x780000;

    // 0x180dd8e92: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0xff78f000;

    // 0x180dd8e9e: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180dd8ea4: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8ee0: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7904;

    // 0x180dd8ef6: cmp esi, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = 0x650000;

    // 0x180dd8f07: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v7981;

    // 0x180dd8f0d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7963;

    // 0x180dd8f1a: cmp r9d, 2
    *(bytes<0>*)<sym> = 0x6512b8;

    // 0x180dd8f26: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v8038;

    // 0x180dd8f2c: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x8810e2;

    // 0x180dd8f53: cmp dword ptr [rbp - 0x50], eax
    *(bytes<0>*)<sym> = 0xff780000;

    // 0x180dd8f59: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8f5d: mov dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0xc0;
    *(uint8_t*)0x7fff001fede0 = 0x8b;
    *(uint32_t*)0x7fff001fede0 = 0xc08b;

    // 0x180dd8f62: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0xc0;
    *(uint64_t*)0x7fff001fed48 = v8134;

    // 0x180dd90be: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8554;

    // 0x180dd912d: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v8674;

    // 0x180dd916c: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v8763;

    // 0x180dd918c: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8796;

    // 0x180dd91b5: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8832;

    // 0x180dd91c8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x58ac35b929e00b81;

    // 0x180dd920d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5eb59f7155f796e9;

    // 0x180dd924d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x90c9900d0cb847f2;

    // 0x180dd925e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9038;

    // 0x180dd92aa: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9140;

    // 0x180dd9368: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa35dfcfefd0a963c;

    // 0x180dd93af: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4f0ea3650423ec8d;

    // 0x180dd93fc: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdfbd73b7dd099d06;

    // 0x180dd940f: mov byte ptr [rbp - 0x4c], r12b
    *(uint8_t*)0x7fff001fede4 = 0x1;

    // 0x180dd9460: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x58;
    *(uint8_t*)0x7fff001fedce = 0x40;
    *(uint8_t*)0x7fff001fedcd = 0xcc;
    *(uint8_t*)0x7fff001fedcc = 0x9f;
    *(uint8_t*)0x7fff001fedcb = 0xf8;
    *(uint8_t*)0x7fff001fedca = 0x99;
    *(uint8_t*)0x7fff001fedc9 = 0x16;
    *(uint64_t*)0x7fff001fedc8 = v9615;

    // 0x180dd94c0: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x78;
    *(uint8_t*)0x7fff001feda6 = 0x82;
    *(uint8_t*)0x7fff001feda5 = 0x90;
    *(uint8_t*)0x7fff001feda4 = 0x6;
    *(uint8_t*)0x7fff001feda3 = 0xb1;
    *(uint8_t*)0x7fff001feda2 = 0x29;
    *(uint8_t*)0x7fff001feda1 = 0x7e;
    *(uint64_t*)0x7fff001feda0 = v9754;

    // 0x180dd94cd: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9655;

    // 0x180dd9504: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9830;

    // 0x180dd950f: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t393;
    *(uint8_t*)0x7fff001fed2e = t394;
    *(uint8_t*)0x7fff001fed2d = t395;
    *(uint8_t*)0x7fff001fed2c = t396;
    *(uint8_t*)0x7fff001fed2b = t397;
    *(uint8_t*)0x7fff001fed2a = t398;
    *(uint8_t*)0x7fff001fed29 = t399;
    *(uint64_t*)0x7fff001fed28 = v9852;

    // 0x180dd953a: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9534;

    // 0x180dd954b: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dd9553: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dd9573: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd958d: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd95c8: cmp dword ptr [rbp - 0x190], ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dd95d3: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dd95f4: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd960a: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd9705: cmp r10, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x180dd9710: and ecx, eax
    *(bytes<0>*)<sym> = t401;

    // 0x180dd9719: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t402;
    *(uint8_t*)0x7fff001fee06 = t403;
    *(uint8_t*)0x7fff001fee05 = t404;
    *(uint8_t*)0x7fff001fee04 = t405;
    *(uint8_t*)0x7fff001fee03 = t406;
    *(uint8_t*)0x7fff001fee02 = t407;
    *(uint8_t*)0x7fff001fee01 = t408;
    *(uint64_t*)0x7fff001fee00 = v10627;

    // 0x180dd973a: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10671;

    // 0x180dd974b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10698;

    // 0x180dd9763: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t409;
    *(uint8_t*)0x7fff001fecc6 = t410;
    *(uint8_t*)0x7fff001fecc5 = t411;
    *(uint8_t*)0x7fff001fecc4 = t412;
    *(uint8_t*)0x7fff001fecc3 = t413;
    *(uint8_t*)0x7fff001fecc2 = t414;
    *(uint8_t*)0x7fff001fecc1 = t415;
    *(uint64_t*)0x7fff001fecc0 = v10736;

    // 0x180dd9776: mov r9d, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x180dd9779: and r9d, eax
    *(bytes<0>*)<sym> = t417;

    // 0x180dd977c: add r9d, r9d
    *(bytes<0>*)<sym> = t418;

    // 0x180dd977f: lea r14d, [rcx + rax]
    *(bytes<0>*)<sym> = t419;

    // 0x180dd9783: and r14d, r13d
    *(bytes<0>*)<sym> = t420;

    // 0x180dd9786: neg r9d
    *(bytes<0>*)<sym> = t421;

    // 0x180dd9789: add r9d, ecx
    *(bytes<0>*)<sym> = t422;

    // 0x180dd978c: add r9d, 0x50cc34
    *(bytes<0>*)<sym> = t423;

    // 0x180dd9793: and r9d, r13d
    *(bytes<0>*)<sym> = t424;

    // 0x180dd97a4: and r10d, 0x26371c
    *(bytes<0>*)<sym> = t425;

    // 0x180dd97ae: cmp r14d, eax
    *(bytes<0>*)<sym> = t426;

    // 0x180dd97b7: cmp r9d, r14d
    *(bytes<0>*)<sym> = t427;

    // 0x180dd97bd: lea eax, [r11 + r12]
    *(bytes<0>*)<sym> = t428;

    // 0x180dd97c1: add eax, 0xff931b8e
    *(bytes<0>*)<sym> = t429;

    // 0x180dd97c9: sub eax, r10d
    *(bytes<0>*)<sym> = t430;

    // 0x180dd97cc: sub eax, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x180dd97d8: lea edx, [r11 + r12]
    *(bytes<0>*)<sym> = t428;

    // 0x180dd97e1: and r14d, eax
    *(bytes<0>*)<sym> = t432;

    // 0x180dd97e4: and r15d, eax
    *(bytes<0>*)<sym> = t433;

    // 0x180dd97f2: and ecx, 0x94b
    *(bytes<0>*)<sym> = t434;

    // 0x180dd97fa: cmp r14d, 0x931b8e
    *(bytes<0>*)<sym> = t435;

    // 0x180dd9807: test edx, 0xffffff
    *(bytes<0>*)<sym> = t436;

    // 0x180dd9811: and r13d, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x180dd9814: or r13d, eax
    *(bytes<0>*)<sym> = t438;

    // 0x180dd9819: or r10d, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x180dd981f: and eax, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x180dd9823: cmp r15d, r14d
    *(bytes<0>*)<sym> = t441;

    // 0x180dd9829: or edx, eax
    *(bytes<0>*)<sym> = t442;

    // 0x180dd982b: add edx, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x180dd982d: add r13d, r12d
    *(bytes<0>*)<sym> = t444;

    // 0x180dd9830: sub r13d, edx
    *(bytes<0>*)<sym> = t445;

    // 0x180dd9833: add r13d, 0xffff84a5
    *(bytes<0>*)<sym> = t446;

    // 0x180dd98a8: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10716;

    // 0x180dd98b6: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t447;
    *(uint8_t*)0x7fff001fed26 = t448;
    *(uint8_t*)0x7fff001fed25 = t449;
    *(uint8_t*)0x7fff001fed24 = t450;
    *(uint8_t*)0x7fff001fed23 = t451;
    *(uint8_t*)0x7fff001fed22 = t452;
    *(uint8_t*)0x7fff001fed21 = t453;
    *(uint64_t*)0x7fff001fed20 = v11273;

    // 0x180dd98da: cmp r15d, 0x29
    *(bytes<0>*)<sym> = 0x6512b8;

    // 0x180dd98f3: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x8810e2;

    // 0x180dd993b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11455;

    // 0x180dd9942: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xc0;
    *(uint8_t*)0x7fff001fedc6 = 0x8b;
    *(uint8_t*)0x7fff001fedc5 = 0x88;
    *(uint8_t*)0x7fff001fedc4 = 0x10;
    *(uint8_t*)0x7fff001fedc3 = 0xe2;
    *(uint8_t*)0x7fff001fedc2 = 0x65;
    *(uint8_t*)0x7fff001fedc1 = 0x12;
    *(uint64_t*)0x7fff001fedc0 = v11403;

    // 0x180dd99a8: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t454;
    *(uint8_t*)0x7fff001fedbe = t455;
    *(uint8_t*)0x7fff001fedbd = t456;
    *(uint8_t*)0x7fff001fedbc = t457;
    *(uint8_t*)0x7fff001fedbb = t458;
    *(uint8_t*)0x7fff001fedba = t459;
    *(uint8_t*)0x7fff001fedb9 = t460;
    *(uint64_t*)0x7fff001fedb8 = v11631;

    // 0x180dd99ca: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t461;
    *(uint8_t*)0x7fff001fecbe = t462;
    *(uint8_t*)0x7fff001fecbd = t463;
    *(uint8_t*)0x7fff001fecbc = t464;
    *(uint8_t*)0x7fff001fecbb = t465;
    *(uint8_t*)0x7fff001fecba = t466;
    *(uint8_t*)0x7fff001fecb9 = t467;
    *(uint64_t*)0x7fff001fecb8 = v11692;

    // 0x180dd9aa8: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t468;
    *(uint8_t*)0x7fff001fedb6 = t469;
    *(uint8_t*)0x7fff001fedb5 = t470;
    *(uint8_t*)0x7fff001fedb4 = t471;
    *(uint8_t*)0x7fff001fedb3 = t472;
    *(uint8_t*)0x7fff001fedb2 = t473;
    *(uint8_t*)0x7fff001fedb1 = t474;
    *(uint64_t*)0x7fff001fedb0 = v11892;

    // 0x180dd9aca: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t475;
    *(uint8_t*)0x7fff001fed86 = t476;
    *(uint8_t*)0x7fff001fed85 = t477;
    *(uint8_t*)0x7fff001fed84 = t478;
    *(uint8_t*)0x7fff001fed83 = t479;
    *(uint8_t*)0x7fff001fed82 = t480;
    *(uint8_t*)0x7fff001fed81 = t481;
    *(uint64_t*)0x7fff001fed80 = v11941;

    // 0x180dd9ad4: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t482;
    *(uint8_t*)0x7fff001fedae = t483;
    *(uint8_t*)0x7fff001fedad = t484;
    *(uint8_t*)0x7fff001fedac = t485;
    *(uint8_t*)0x7fff001fedab = t486;
    *(uint8_t*)0x7fff001fedaa = t487;
    *(uint8_t*)0x7fff001feda9 = t488;
    *(uint64_t*)0x7fff001feda8 = v11960;

    // 0x180dd9af7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t489;
    *(uint8_t*)0x7fff001fed8e = t490;
    *(uint8_t*)0x7fff001fed8d = t491;
    *(uint8_t*)0x7fff001fed8c = t492;
    *(uint8_t*)0x7fff001fed8b = t493;
    *(uint8_t*)0x7fff001fed8a = t494;
    *(uint8_t*)0x7fff001fed89 = t495;
    *(uint64_t*)0x7fff001fed88 = v12019;

    // 0x180dd9b8d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12195;

    // 0x180dd9ba1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12216;

    // 0x180dd9bb5: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t496;
    *(uint8_t*)0x7fff001fecd6 = t497;
    *(uint8_t*)0x7fff001fecd5 = t498;
    *(uint8_t*)0x7fff001fecd4 = t499;
    *(uint8_t*)0x7fff001fecd3 = t500;
    *(uint8_t*)0x7fff001fecd2 = t501;
    *(uint8_t*)0x7fff001fecd1 = t502;
    *(uint64_t*)0x7fff001fecd0 = v12245;

    // 0x180dd9be4: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12282;

    // 0x180dd9bee: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t503;
    *(uint8_t*)0x7fff001fee26 = t504;
    *(uint8_t*)0x7fff001fee25 = t505;
    *(uint8_t*)0x7fff001fee24 = t506;
    *(uint8_t*)0x7fff001fee23 = t507;
    *(uint8_t*)0x7fff001fee22 = t508;
    *(uint8_t*)0x7fff001fee21 = t509;
    *(uint64_t*)0x7fff001fee20 = v12297;

    // 0x180dd9bfa: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t510;
    *(uint8_t*)0x7fff001fee06 = t511;
    *(uint8_t*)0x7fff001fee05 = t512;
    *(uint8_t*)0x7fff001fee04 = t513;
    *(uint8_t*)0x7fff001fee03 = t514;
    *(uint8_t*)0x7fff001fee02 = t515;
    *(uint8_t*)0x7fff001fee01 = t516;
    *(uint64_t*)0x7fff001fee00 = v12324;

    // 0x180dd9c04: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t517;
    *(uint8_t*)0x7fff001fee0e = t518;
    *(uint8_t*)0x7fff001fee0d = t519;
    *(uint8_t*)0x7fff001fee0c = t520;
    *(uint8_t*)0x7fff001fee0b = t521;
    *(uint8_t*)0x7fff001fee0a = t522;
    *(uint8_t*)0x7fff001fee09 = t523;
    *(uint64_t*)0x7fff001fee08 = v12347;

    // 0x180dd9c1a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v12372;

    // 0x180dd9c3c: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12394;

    // 0x180dd9c4a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12444;

    // 0x180dd9c77: lea r9d, [r15 + r13]
    *(bytes<0>*)<sym> = t524;

    // 0x180dd9c85: lea esi, [r9 + r8]
    *(bytes<0>*)<sym> = t525;

    // 0x180dd9c89: and r9d, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x180dd9c8c: add r9d, r9d
    *(bytes<0>*)<sym> = t527;

    // 0x180dd9c91: sub esi, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x180dd9c9d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12545;

    // 0x180dd9cc0: and ebx, r15d
    *(bytes<0>*)<sym> = t529;

    // 0x180dd9cc3: and ecx, r15d
    *(bytes<0>*)<sym> = t530;

    // 0x180dd9cc6: and esi, r15d
    *(bytes<0>*)<sym> = t531;

    // 0x180dd9cd6: cmp ebx, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x180dd9cdb: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t533;
    *(uint8_t*)0x7fff001fed16 = t534;
    *(uint8_t*)0x7fff001fed15 = t535;
    *(uint8_t*)0x7fff001fed14 = t536;
    *(uint8_t*)0x7fff001fed13 = t537;
    *(uint8_t*)0x7fff001fed12 = t538;
    *(uint8_t*)0x7fff001fed11 = t539;
    *(uint64_t*)0x7fff001fed10 = v12588;

    // 0x180dd9ce6: mov ebx, edi
    *(bytes<0>*)<sym> = t540;

    // 0x180dd9ce8: mov dword ptr [rbp - 0x140], edi
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = t540;

    // 0x180dd9cf0: cmp eax, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x180dd9cf7: mov dword ptr [rbp - 0x150], edi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = t542;

    // 0x180dd9cfd: add r13d, edi
    *(bytes<0>*)<sym> = t543;

    // 0x180dd9d00: lea eax, [r15 + r13]
    *(bytes<0>*)<sym> = t544;

    // 0x180dd9d07: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t545;
    *(uint8_t*)0x7fff001fed1e = t546;
    *(uint8_t*)0x7fff001fed1d = t547;
    *(uint8_t*)0x7fff001fed1c = t548;
    *(uint8_t*)0x7fff001fed1b = t549;
    *(uint8_t*)0x7fff001fed1a = t550;
    *(uint8_t*)0x7fff001fed19 = t551;
    *(uint64_t*)0x7fff001fed18 = v12692;

    // 0x180dd9d0e: add eax, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x180dd9d15: cmp esi, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x180dd9d1b: mov dword ptr [rbp - 0x148], r13d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = t554;

    // 0x180dd9d5f: cmp qword ptr [rbp - 0x138], r14
    *(bytes<0>*)<sym> = v12444;

    // 0x180dd9d75: cmp r9, r14
    *(bytes<0>*)<sym> = v12569;

    // 0x180dd9d96: shr r8d, 0x17
    *(bytes<0>*)<sym> = t555;

    // 0x180dd9d9e: lea edi, [r8 + r9*2]
    *(bytes<0>*)<sym> = t556;

    // 0x180dd9da2: and edi, edx
    *(bytes<0>*)<sym> = t557;

    // 0x180dd9da4: add edi, r13d
    *(bytes<0>*)<sym> = t558;

    // 0x180dd9dac: sub edx, edi
    *(bytes<0>*)<sym> = t559;

    // 0x180dd9dc3: and r9d, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x180dd9dc6: and r13d, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x180dd9dd0: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t562;
    *(uint8_t*)0x7fff001fee16 = t563;
    *(uint8_t*)0x7fff001fee15 = t564;
    *(uint8_t*)0x7fff001fee14 = t565;
    *(uint8_t*)0x7fff001fee13 = t566;
    *(uint8_t*)0x7fff001fee12 = t567;
    *(uint8_t*)0x7fff001fee11 = t568;
    *(uint64_t*)0x7fff001fee10 = v12998;

    // 0x180dd9de2: mov r8d, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t540;

    // 0x180dd9de9: add r15d, r8d
    *(bytes<0>*)<sym> = t569;

    // 0x180dd9def: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t570;

    // 0x180dd9dfa: and r10d, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x180dd9e00: and ecx, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x180dd9e05: cmp r9d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x180dd9e0c: or r8d, r10d
    *(bytes<0>*)<sym> = t574;

    // 0x180dd9e12: test dword ptr [rbp - 0x118], 0xffffff
    *(bytes<0>*)<sym> = t560;

    // 0x180dd9e20: and r15d, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t575;

    // 0x180dd9e2a: cmp edx, r9d
    *(bytes<0>*)<sym> = t576;

    // 0x180dd9e31: or r10d, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x180dd9e34: add eax, r14d
    *(bytes<0>*)<sym> = t578;

    // 0x180dd9e37: shr r9d, 0x17
    *(bytes<0>*)<sym> = t579;

    // 0x180dd9e3b: lea edx, [rax + r10]
    *(bytes<0>*)<sym> = t580;

    // 0x180dd9e3f: lea edx, [r9 + rdx*2]
    *(bytes<0>*)<sym> = t581;

    // 0x180dd9e4a: and edx, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x180dd9e50: cmp r13d, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x180dd9e61: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x78;
    *(uint8_t*)0x7fff001fee46 = 0x82;
    *(uint8_t*)0x7fff001fee45 = 0x90;
    *(uint8_t*)0x7fff001fee44 = 0x6;
    *(uint8_t*)0x7fff001fee43 = 0xb1;
    *(uint8_t*)0x7fff001fee42 = 0x29;
    *(uint8_t*)0x7fff001fee41 = 0x7e;
    *(uint64_t*)0x7fff001fee40 = v13215;

    // 0x180dd9e6c: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t584;
    *(uint8_t*)0x7fff001fee4e = t585;
    *(uint8_t*)0x7fff001fee4d = t586;
    *(uint8_t*)0x7fff001fee4c = t587;
    *(uint8_t*)0x7fff001fee4b = t588;
    *(uint8_t*)0x7fff001fee4a = t589;
    *(uint8_t*)0x7fff001fee49 = t590;
    *(uint64_t*)0x7fff001fee48 = v13228;

    // 0x180dd9e78: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t591;
    *(uint8_t*)0x7fff001fee7e = t592;
    *(uint8_t*)0x7fff001fee7d = t593;
    *(uint8_t*)0x7fff001fee7c = t594;
    *(uint8_t*)0x7fff001fee7b = t595;
    *(uint8_t*)0x7fff001fee7a = t596;
    *(uint8_t*)0x7fff001fee79 = t597;
    *(uint64_t*)0x7fff001fee78 = v13241;

    // 0x180dd9e84: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t598;
    *(uint8_t*)0x7fff001feebe = t599;
    *(uint8_t*)0x7fff001feebd = t600;
    *(uint8_t*)0x7fff001feebc = t601;
    *(uint8_t*)0x7fff001feebb = t602;
    *(uint8_t*)0x7fff001feeba = t603;
    *(uint8_t*)0x7fff001feeb9 = t604;
    *(uint64_t*)0x7fff001feeb8 = v13254;

    // 0x180dd9e8d: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t605;
    *(uint8_t*)0x7fff001feec6 = t606;
    *(uint8_t*)0x7fff001feec5 = t607;
    *(uint8_t*)0x7fff001feec4 = t608;
    *(uint8_t*)0x7fff001feec3 = t609;
    *(uint8_t*)0x7fff001feec2 = t610;
    *(uint8_t*)0x7fff001feec1 = t611;
    *(uint64_t*)0x7fff001feec0 = v13267;

    // 0x180dd9e9c: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t612;
    *(uint8_t*)0x7fff001feee6 = t613;
    *(uint8_t*)0x7fff001feee5 = t614;
    *(uint8_t*)0x7fff001feee4 = t615;
    *(uint8_t*)0x7fff001feee3 = t616;
    *(uint8_t*)0x7fff001feee2 = t617;
    *(uint8_t*)0x7fff001feee1 = t618;
    *(uint64_t*)0x7fff001feee0 = v13280;

    // 0x180dd9eab: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t619;
    *(uint8_t*)0x7fff001fef0e = t620;
    *(uint8_t*)0x7fff001fef0d = t621;
    *(uint8_t*)0x7fff001fef0c = t622;
    *(uint8_t*)0x7fff001fef0b = t623;
    *(uint8_t*)0x7fff001fef0a = t624;
    *(uint8_t*)0x7fff001fef09 = t625;
    *(uint64_t*)0x7fff001fef08 = v13293;

    // 0x180dd9eba: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t626;
    *(uint8_t*)0x7fff001fef36 = t627;
    *(uint8_t*)0x7fff001fef35 = t628;
    *(uint8_t*)0x7fff001fef34 = t629;
    *(uint8_t*)0x7fff001fef33 = t630;
    *(uint8_t*)0x7fff001fef32 = t631;
    *(uint8_t*)0x7fff001fef31 = t632;
    *(uint64_t*)0x7fff001fef30 = v13306;

    // 0x180dd9ec6: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t633;
    *(uint8_t*)0x7fff001fef66 = t634;
    *(uint8_t*)0x7fff001fef65 = t635;
    *(uint8_t*)0x7fff001fef64 = t636;
    *(uint8_t*)0x7fff001fef63 = t637;
    *(uint8_t*)0x7fff001fef62 = t638;
    *(uint8_t*)0x7fff001fef61 = t639;
    *(uint64_t*)0x7fff001fef60 = v13319;

    // 0x180dd9ed5: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t640;
    *(uint8_t*)0x7fff001fef7e = t641;
    *(uint8_t*)0x7fff001fef7d = t642;
    *(uint8_t*)0x7fff001fef7c = t643;
    *(uint8_t*)0x7fff001fef7b = t644;
    *(uint8_t*)0x7fff001fef7a = t645;
    *(uint8_t*)0x7fff001fef79 = t646;
    *(uint64_t*)0x7fff001fef78 = v13332;

    // 0x180dd9ee1: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v13345;

    // 0x180dd9ef0: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v13358;

    // 0x180dd9efe: test edi, 0xffffff
    *(bytes<0>*)<sym> = t647;

    // 0x180dd9f07: and ecx, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t648;

    // 0x180dd9f0d: or ecx, r9d
    *(bytes<0>*)<sym> = t649;

    // 0x180dd9f10: add ecx, edx
    *(bytes<0>*)<sym> = t650;

    // 0x180dd9f12: add eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t651;

    // 0x180dd9f15: add eax, r10d
    *(bytes<0>*)<sym> = t652;

    // 0x180dd9f18: add eax, r8d
    *(bytes<0>*)<sym> = t653;

    // 0x180dd9f1b: sub eax, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x180dd9fc3: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t655;
    *(uint8_t*)0x7fff001fefb6 = t656;
    *(uint8_t*)0x7fff001fefb5 = t657;
    *(uint8_t*)0x7fff001fefb4 = t658;
    *(uint8_t*)0x7fff001fefb3 = t659;
    *(uint8_t*)0x7fff001fefb2 = t660;
    *(uint8_t*)0x7fff001fefb1 = t661;
    *(uint64_t*)0x7fff001fefb0 = v13650;

    // 0x180dd9fe4: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t662;
    *(uint8_t*)0x7fff001fefbe = t663;
    *(uint8_t*)0x7fff001fefbd = t664;
    *(uint8_t*)0x7fff001fefbc = t665;
    *(uint8_t*)0x7fff001fefbb = t666;
    *(uint8_t*)0x7fff001fefba = t667;
    *(uint8_t*)0x7fff001fefb9 = t668;
    *(uint64_t*)0x7fff001fefb8 = v13685;

    // 0x180dda04d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x44;
    *(uint8_t*)0x7fff001fefde = 0x99;
    *(uint8_t*)0x7fff001fefdd = 0xd3;
    *(uint8_t*)0x7fff001fefdc = 0x28;
    *(uint8_t*)0x7fff001fefdb = 0x6c;
    *(uint8_t*)0x7fff001fefda = 0xf8;
    *(uint8_t*)0x7fff001fefd9 = 0x37;
    *(uint64_t*)0x7fff001fefd8 = v13796;

    // 0x180dda062: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xb3;
    *(uint8_t*)0x7fff001fefe6 = 0x32;
    *(uint8_t*)0x7fff001fefe5 = 0xd;
    *(uint8_t*)0x7fff001fefe4 = 0x87;
    *(uint8_t*)0x7fff001fefe3 = 0xe4;
    *(uint8_t*)0x7fff001fefe2 = 0x2d;
    *(uint8_t*)0x7fff001fefe1 = 0x94;
    *(uint64_t*)0x7fff001fefe0 = v13817;

    // 0x1803cbc60: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x1803cbc65;

    // 0x1803cbc6d: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xbc;
    *(uint64_t*)0x7fff001feff8 = 0x1803cbc6f;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;
```
