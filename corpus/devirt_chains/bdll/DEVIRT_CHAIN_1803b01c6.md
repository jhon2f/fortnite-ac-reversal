# Devirtualized pseudocode — chain bdll_1803b01c6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b01c6` |
| seed | `0x540d2511957fc9c4` |
| insns_emulated | `5770` |
| expected_insns | `1481` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd5ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3005 |
| raw mem_writes | 7513 |
| stmts after lifting | 5766 |
| constant-only writes before fold | 3825 |
| constant-only writes after fold  | 3825 |
| byte-stores coalesced | 300 |
| stmts killed by DCE | 2940 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd5bc
```

## CSE common sub-expressions

```
    t1 = (v4448 - v4681)
    t2 = (v4721 - v4717)
    t3 = (v4731 - v4729)
    t4 = (v4747 + v4739)
    t5 = (v8612 - v8614)
    t6 = (v8605 - v8657)
    t7 = (v8616 - v8687)
    t8 = (v8722 - v8657)
    t9 = (v8729 - v8683)
   t10 = (v8737 - v8714)
   t11 = (v8753 + v8745)
   t12 = (v8683 + v8657)
   t13 = (v8695 - v8714)
   t14 = (v8763 + v8714)
   t15 = (v8883 - v8876)
   t16 = (v8885 + v8893)
   t17 = (v8895 - v8948)
   t18 = (v9022 - v8977)
   t19 = (v9030 + v8893)
   t20 = (v8956 - v8977)
   t21 = (v9046 + v8977)
   t22 = (v9092 + v9084)
   t23 = -(v9131)
   t24 = (v9171 + v9131)
   t25 = (v14806 & v14808)
   t26 = (0x10 + v14804)
   t27 = (v14817 & v14808)
   t28 = (v14826 >> 0x2a)
   t29 = zext<?>(v14854)
   t30 = (v14855 << 0x2a)
   t31 = (v14863 | v14819)
   t32 = (v14888 - v14728)
   t33 = (v14909 - zext<?>(v14892))
   t34 = (v14911 - zext<?>(v14932))
   t35 = (v14784 + v14950)
   t36 = (v14946 + zext<?>(v14956))
   t37 = -(v14950)
   t38 = -((v14946 + zext<?>(v15030)))
   t39 = (v14962 + zext<?>(v15054))
   t40 = concat(extract<63:8>(v15071), 0x6e)
   t41 = zext<?>(v15239)
   t42 = zext<?>(v15322)
   t43 = zext<?>(v15380)
   t44 = zext<?>(v15525)
   t45 = zext<?>(v15631)
   t46 = concat(extract<63:8>(v15071), 0xb2)
   t47 = zext<?>(v15753)
   t48 = zext<?>(v15809)
   t49 = zext<?>(v15985)
   t50 = zext<?>(v16095)
   t51 = zext<?>(v16205)
   t52 = (v16314 ^ v16310)
   t53 = (v16316 * v16310)
   t54 = (v16327 >> 0x3c)
   t55 = (v16355 >> 0x20)
   t56 = zext<?>(v16366)
   t57 = (v16359 >> (zext<64>(extract<7:0>(v16329)) & 0x3f))
   t58 = (v16369 ^ v16323)
   t59 = (v16388 * v16310)
   t60 = (v16401 ^ v16399)
   t61 = (v16403 * v16399)
   t62 = (v16414 >> 0x3c)
   t63 = (v16423 >> 0x20)
   t64 = zext<?>(v16434)
   t65 = (v16427 >> (zext<64>(extract<7:0>(v16416)) & 0x3f))
   t66 = (v16437 ^ v16410)
   t67 = (v16444 * v16399)
   t68 = (v16451 ^ v16395)
   t69 = (v16462 ^ v16455)
   t70 = (v16486 ^ v16484)
   t71 = (v16488 * v16484)
   t72 = (v16499 >> 0x3c)
   t73 = (v16508 >> 0x20)
   t74 = zext<?>(v16519)
   t75 = (v16512 >> (zext<64>(extract<7:0>(v16501)) & 0x3f))
   t76 = (v16522 ^ v16495)
   t77 = (v16529 * v16484)
   t78 = (v16536 ^ v16395)
   t79 = (v16547 ^ v16540)
   t80 = (v16605 | v16549)
   t81 = concat(0x0, ((v16612 == 1) ? 0x1 : 0x0))
   t82 = (v16618 ^ v16616)
   t83 = (v16622 * v16616)
   t84 = (v16633 >> 0x3c)
   t85 = (v16642 >> 0x20)
   t86 = zext<?>(v16653)
   t87 = (v16646 >> (zext<64>(extract<7:0>(v16635)) & 0x3f))
   t88 = (v16656 ^ v16629)
   t89 = (v16680 * v16616)
   t90 = concat(0x0, (((v16612 == 1) ? 0x1 : 0x0) & 0x1))
   t91 = (v16687 ^ v16395)
   t92 = (v16705 ^ v16698)
   t93 = concat(0x0, ((v16719 == 1) ? 0x1 : 0x0))
   t94 = (v16738 ^ v16736)
   t95 = (v16740 * v16736)
   t96 = (v16751 >> 0x3c)
   t97 = (v16760 >> 0x20)
   t98 = zext<?>(v16771)
   t99 = (v16764 >> (zext<64>(extract<7:0>(v16753)) & 0x3f))
  t100 = zext<?>(v16782)
  t101 = zext<?>(v16785)
  t102 = (v16774 ^ v16747)
  t103 = (v16804 * v16736)
  t104 = (v16811 ^ v16395)
  t105 = (v16815 - v16380)
  t106 = (v16822 - v16601)
  t107 = (v16862 + v16854)
  t108 = (v16864 * v16786)
  t109 = (v16841 + v16986)
  t110 = (v17001 + v16380)
  t111 = (v17011 - v17003)
  t112 = (v17363 - v16986)
  t113 = (v17387 + v17379)
  t114 = (v17003 + v15090)
  t115 = (v17413 + v17405)
  t116 = (v17457 | v16464)
  t117 = (v17468 - v17466)
  t118 = (v17459 | v16549)
  t119 = concat(extract<63:8>(v17487), ((v17492 == 0) ? 0x1 : 0x0))
  t120 = concat(0x0, ((v17492 == 0) ? 0x1 : 0x0))
  t121 = zext<?>(v17599)
  t122 = zext<?>(v17602)
  t123 = (v17610 * v17470)
  t124 = (v17617 + v17466)
  t125 = (v17640 - v17633)
  t126 = (v17650 + v17642)
  t127 = (v17652 - v17705)
  t128 = (v17774 - v17770)
  t129 = (v17782 * v17790)
  t130 = (v17829 - v17792)
  t131 = (v17845 + v17837)
  t132 = (v17871 + v17792)
  t133 = (v17887 + v17879)
  t134 = (v17958 - v17960)
  t135 = (v17977 * v17962)
  t136 = (v17984 + v17960)
  t137 = zext<?>(v18217)
  t138 = zext<?>(v18262)
  t139 = zext<?>(v18302)
  t140 = (v18367 + zext<?>(v18361))
  t141 = (v18369 - zext<?>(v18379))
  t142 = (v18286 + v18419)
  t143 = (v18404 + zext<?>(v18425))
  t144 = -(v18419)
  t145 = -((v18404 + zext<?>(v18456)))
  t146 = (v18454 + v18222)
  t147 = ((v18462 + v18243) + zext<?>(v18483))
  t148 = (v18489 * v18510)
  t149 = (v18481 * v18510)
  t150 = (v18423 + v18516)
  t151 = ((v18431 + v18512) + zext<?>(v18522))
  t152 = -((v18404 + zext<?>(v18624)))
  t153 = (v18622 - v18516)
  t154 = (v18630 - (v18512 + zext<?>(v18640)))
  t155 = (v18528 + zext<?>(v18664))
  t156 = (v18762 | v18769)
  t157 = (v18752 * v18771)
  t158 = -(v18778)
  t159 = (v18812 + v18778)
  t160 = -(zext<?>(v18921))
  t161 = (v18929 - zext<?>(v18957))
  t162 = (v18973 + zext<?>(v18983))
  t163 = -(v18977)
  t164 = -((v18973 + zext<?>(v19010)))
  t165 = (v19018 + zext<?>(v19030))
  t166 = (v19038 * v18769)
  t167 = (v19028 * v18769)
  t168 = (v18981 + v19050)
  t169 = ((v18989 + v19046) + zext<?>(v19056))
  t170 = (v19008 - v19050)
  t171 = (v19018 - (v19046 + zext<?>(v19072)))
  t172 = (v19062 + zext<?>(v19096))
  t173 = (v19302 * v18769)
  t174 = (v19292 - v19310)
  t175 = (v19322 + v19314)
  t176 = (v19344 + v19336)
  t177 = (v19382 + v19310)
  t178 = (v19414 + v19406)
  t179 = (v19416 + v17438)
  t180 = zext<?>(v19506)
  t181 = zext<?>(v19517)
  t182 = (v19624 * v19622)
  t183 = (v19630 >> 0x20)
  t184 = (v19639 >> 0x3c)
  t185 = (v19632 >> (zext<64>(extract<7:0>(v19641)) & 0x3f))
  t186 = (v19648 ^ v19626)
  t187 = (v19655 * v19622)
  t188 = (v19662 ^ v19620)
  t189 = (v19673 * v19666)
  t190 = -(v19675)
  t191 = (v19691 * v19666)
  t192 = -(v19693)
  t193 = (v19709 * v19666)
  t194 = -(v19711)
  t195 = (v19727 * v19666)
  t196 = -(v19729)
  t197 = (v19745 * v19666)
  t198 = (v19751 ^ v19620)
  t199 = (v19753 ^ v19747)
  t200 = (v19767 * v19666)
  t201 = (v19773 - v19769)
  t202 = extract<63:56>(v2059)
  t203 = extract<55:48>(v2059)
  t204 = extract<47:40>(v2059)
  t205 = extract<39:32>(v2059)
  t206 = extract<31:24>(v2059)
  t207 = extract<23:16>(v2059)
  t208 = extract<15:8>(v2059)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2247)
  t259 = extract<55:48>(v2247)
  t260 = extract<47:40>(v2247)
  t261 = extract<39:32>(v2247)
  t262 = extract<31:24>(v2247)
  t263 = extract<23:16>(v2247)
  t264 = extract<15:8>(v2247)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v4370)
  t287 = extract<55:48>(v4370)
  t288 = extract<47:40>(v4370)
  t289 = extract<39:32>(v4370)
  t290 = extract<31:24>(v4370)
  t291 = extract<23:16>(v4370)
  t292 = extract<15:8>(v4370)
  t293 = extract<63:56>(v4383)
  t294 = extract<55:48>(v4383)
  t295 = extract<47:40>(v4383)
  t296 = extract<39:32>(v4383)
  t297 = extract<31:24>(v4383)
  t298 = extract<23:16>(v4383)
  t299 = extract<15:8>(v4383)
  t300 = extract<63:56>(v4396)
  t301 = extract<55:48>(v4396)
  t302 = extract<47:40>(v4396)
  t303 = extract<39:32>(v4396)
  t304 = extract<31:24>(v4396)
  t305 = extract<23:16>(v4396)
  t306 = extract<15:8>(v4396)
  t307 = extract<63:56>(v4409)
  t308 = extract<55:48>(v4409)
  t309 = extract<47:40>(v4409)
  t310 = extract<39:32>(v4409)
  t311 = extract<31:24>(v4409)
  t312 = extract<23:16>(v4409)
  t313 = extract<15:8>(v4409)
  t314 = extract<63:56>(v4448)
  t315 = extract<55:48>(v4448)
  t316 = extract<47:40>(v4448)
  t317 = extract<39:32>(v4448)
  t318 = extract<31:24>(v4448)
  t319 = extract<23:16>(v4448)
  t320 = extract<15:8>(v4448)
  t321 = extract<63:56>(v8842)
  t322 = extract<55:48>(v8842)
  t323 = extract<47:40>(v8842)
  t324 = extract<39:32>(v8842)
  t325 = extract<31:24>(v8842)
  t326 = extract<23:16>(v8842)
  t327 = extract<15:8>(v8842)
  t328 = extract<63:56>(v9106)
  t329 = extract<55:48>(v9106)
  t330 = extract<47:40>(v9106)
  t331 = extract<39:32>(v9106)
  t332 = extract<31:24>(v9106)
  t333 = extract<23:16>(v9106)
  t334 = extract<15:8>(v9106)
  t335 = extract<63:56>(v9175)
  t336 = extract<55:48>(v9175)
  t337 = extract<47:40>(v9175)
  t338 = extract<39:32>(v9175)
  t339 = extract<31:24>(v9175)
  t340 = extract<23:16>(v9175)
  t341 = extract<15:8>(v9175)
  t342 = extract<63:56>(v10232)
  t343 = extract<55:48>(v10232)
  t344 = extract<47:40>(v10232)
  t345 = extract<39:32>(v10232)
  t346 = extract<31:24>(v10232)
  t347 = extract<23:16>(v10232)
  t348 = extract<15:8>(v10232)
  t349 = extract<63:56>(v14804)
  t350 = extract<55:48>(v14804)
  t351 = extract<47:40>(v14804)
  t352 = extract<39:32>(v14804)
  t353 = extract<31:24>(v14804)
  t354 = extract<23:16>(v14804)
  t355 = extract<15:8>(v14804)
  t356 = (v14819 - v14810)
  t357 = (extract<31:0>(v14839) + zext<?>(v14848))
  t358 = extract<63:56>(v14870)
  t359 = extract<55:48>(v14870)
  t360 = extract<47:40>(v14870)
  t361 = extract<39:32>(v14870)
  t362 = extract<31:24>(v14870)
  t363 = extract<23:16>(v14870)
  t364 = extract<15:8>(v14870)
  t365 = extract<63:56>(v14890)
  t366 = extract<55:48>(v14890)
  t367 = extract<47:40>(v14890)
  t368 = extract<39:32>(v14890)
  t369 = extract<31:24>(v14890)
  t370 = extract<23:16>(v14890)
  t371 = extract<15:8>(v14890)
  t372 = extract<63:56>(v14911)
  t373 = extract<55:48>(v14911)
  t374 = extract<47:40>(v14911)
  t375 = extract<39:32>(v14911)
  t376 = extract<31:24>(v14911)
  t377 = extract<23:16>(v14911)
  t378 = extract<15:8>(v14911)
  t379 = extract<63:56>(v15052)
  t380 = extract<55:48>(v15052)
  t381 = extract<47:40>(v15052)
  t382 = extract<39:32>(v15052)
  t383 = extract<31:24>(v15052)
  t384 = extract<23:16>(v15052)
  t385 = extract<15:8>(v15052)
  t386 = extract<63:56>(v15071)
  t387 = extract<55:48>(v15071)
  t388 = extract<47:40>(v15071)
  t389 = extract<39:32>(v15071)
  t390 = extract<31:24>(v15071)
  t391 = extract<23:16>(v15071)
  t392 = extract<15:8>(v15071)
  t393 = extract<63:56>(v15103)
  t394 = extract<55:48>(v15103)
  t395 = extract<47:40>(v15103)
  t396 = extract<39:32>(v15103)
  t397 = extract<31:24>(v15103)
  t398 = extract<23:16>(v15103)
  t399 = extract<15:8>(v15103)
  t400 = extract<63:56>(v15116)
  t401 = extract<55:48>(v15116)
  t402 = extract<47:40>(v15116)
  t403 = extract<39:32>(v15116)
  t404 = extract<31:24>(v15116)
  t405 = extract<23:16>(v15116)
  t406 = extract<15:8>(v15116)
  t407 = extract<63:56>(v15129)
  t408 = extract<55:48>(v15129)
  t409 = extract<47:40>(v15129)
  t410 = extract<39:32>(v15129)
  t411 = extract<31:24>(v15129)
  t412 = extract<23:16>(v15129)
  t413 = extract<15:8>(v15129)
  t414 = extract<63:56>(v15168)
  t415 = extract<55:48>(v15168)
  t416 = extract<47:40>(v15168)
  t417 = extract<39:32>(v15168)
  t418 = extract<31:24>(v15168)
  t419 = extract<23:16>(v15168)
  t420 = extract<15:8>(v15168)
  t421 = extract<31:0>(v15237)
  t422 = extract<31:0>(v15751)
  t423 = extract<31:0>(v16329)
  t424 = extract<31:0>(v16416)
  t425 = extract<63:56>(v16464)
  t426 = extract<55:48>(v16464)
  t427 = extract<47:40>(v16464)
  t428 = extract<39:32>(v16464)
  t429 = extract<31:24>(v16464)
  t430 = extract<23:16>(v16464)
  t431 = extract<15:8>(v16464)
  t432 = extract<31:0>(v16501)
  t433 = extract<63:56>(v16549)
  t434 = extract<55:48>(v16549)
  t435 = extract<47:40>(v16549)
  t436 = extract<39:32>(v16549)
  t437 = extract<31:24>(v16549)
  t438 = extract<23:16>(v16549)
  t439 = extract<15:8>(v16549)
  t440 = extract<31:0>(v16635)
  t441 = extract<63:56>(v16714)
  t442 = extract<55:48>(v16714)
  t443 = extract<47:40>(v16714)
  t444 = extract<39:32>(v16714)
  t445 = extract<31:24>(v16714)
  t446 = extract<23:16>(v16714)
  t447 = extract<15:8>(v16714)
  t448 = extract<31:0>(v16753)
  t449 = (((v16612 == 1) ? 0x1 : 0x0) & 0x1)
  t450 = zext<?>(v16781)
  t451 = (extract<31:0>(v16734) & v16782)
  t452 = extract<63:56>(v16786)
  t453 = extract<55:48>(v16786)
  t454 = extract<47:40>(v16786)
  t455 = extract<39:32>(v16786)
  t456 = extract<31:24>(v16785)
  t457 = extract<23:16>(v16785)
  t458 = extract<15:8>(v16785)
  t459 = extract<63:56>(v17438)
  t460 = extract<55:48>(v17438)
  t461 = extract<47:40>(v17438)
  t462 = extract<39:32>(v17438)
  t463 = extract<31:24>(v17438)
  t464 = extract<23:16>(v17438)
  t465 = extract<15:8>(v17438)
  t466 = ((v17492 == 0) ? 0x1 : 0x0)
  t467 = zext<?>(v17598)
  t468 = (v17599 & 0x1)
  t469 = extract<63:56>(v17912)
  t470 = extract<55:48>(v17912)
  t471 = extract<47:40>(v17912)
  t472 = extract<39:32>(v17912)
  t473 = extract<31:24>(v17912)
  t474 = extract<23:16>(v17912)
  t475 = extract<15:8>(v17912)
  t476 = concat(0x0, v15071)
  t477 = concat(0x0, v15052)
  t478 = concat(v15071, v15052)
  t479 = extract<7:0>(v15071)
  t480 = extract<63:56>(v18404)
  t481 = extract<55:48>(v18404)
  t482 = extract<47:40>(v18404)
  t483 = extract<39:32>(v18404)
  t484 = extract<31:24>(v18404)
  t485 = extract<23:16>(v18404)
  t486 = extract<15:8>(v18404)
  t487 = extract<63:56>(v18441)
  t488 = extract<55:48>(v18441)
  t489 = extract<47:40>(v18441)
  t490 = extract<39:32>(v18441)
  t491 = extract<31:24>(v18441)
  t492 = extract<23:16>(v18441)
  t493 = extract<15:8>(v18441)
  t494 = extract<63:56>(v17621)
  t495 = extract<55:48>(v17621)
  t496 = extract<47:40>(v17621)
  t497 = extract<39:32>(v17621)
  t498 = extract<31:24>(v17621)
  t499 = extract<23:16>(v17621)
  t500 = extract<15:8>(v17621)
  t501 = extract<63:56>(v18497)
  t502 = extract<55:48>(v18497)
  t503 = extract<47:40>(v18497)
  t504 = extract<39:32>(v18497)
  t505 = extract<31:24>(v18497)
  t506 = extract<23:16>(v18497)
  t507 = extract<15:8>(v18497)
  t508 = extract<63:56>(v17988)
  t509 = extract<55:48>(v17988)
  t510 = extract<47:40>(v17988)
  t511 = extract<39:32>(v17988)
  t512 = extract<31:24>(v17988)
  t513 = extract<23:16>(v17988)
  t514 = extract<15:8>(v17988)
  t515 = extract<63:56>(v18670)
  t516 = extract<55:48>(v18670)
  t517 = extract<47:40>(v18670)
  t518 = extract<39:32>(v18670)
  t519 = extract<31:24>(v18670)
  t520 = extract<23:16>(v18670)
  t521 = extract<15:8>(v18670)
  t522 = extract<63:56>(v18662)
  t523 = extract<55:48>(v18662)
  t524 = extract<47:40>(v18662)
  t525 = extract<39:32>(v18662)
  t526 = extract<31:24>(v18662)
  t527 = extract<23:16>(v18662)
  t528 = extract<15:8>(v18662)
  t529 = extract<63:56>(v18828)
  t530 = extract<55:48>(v18828)
  t531 = extract<47:40>(v18828)
  t532 = extract<39:32>(v18828)
  t533 = extract<31:24>(v18828)
  t534 = extract<23:16>(v18828)
  t535 = extract<15:8>(v18828)
  t536 = extract<63:56>(v19102)
  t537 = extract<55:48>(v19102)
  t538 = extract<47:40>(v19102)
  t539 = extract<39:32>(v19102)
  t540 = extract<31:24>(v19102)
  t541 = extract<23:16>(v19102)
  t542 = extract<15:8>(v19102)
  t543 = extract<63:56>(v19094)
  t544 = extract<55:48>(v19094)
  t545 = extract<47:40>(v19094)
  t546 = extract<39:32>(v19094)
  t547 = extract<31:24>(v19094)
  t548 = extract<23:16>(v19094)
  t549 = extract<15:8>(v19094)
  t550 = concat(v18679, v18680, v18681, v18682, v18683, v18684, v18685, v18686, v18690, v18691, v18692, v18693, v18694, v18695, v18696, v18697)
  t551 = concat(v19111, v19112, v19113, v19114, v19115, v19116, v19117, v19118, v19122, v19123, v19124, v19125, v19126, v19127, v19128, v19129)
  t552 = extract<63:56>(v19480)
  t553 = extract<55:48>(v19480)
  t554 = extract<47:40>(v19480)
  t555 = extract<39:32>(v19480)
  t556 = extract<31:24>(v19480)
  t557 = extract<23:16>(v19480)
  t558 = extract<15:8>(v19480)
  t559 = extract<63:56>(v19484)
  t560 = extract<55:48>(v19484)
  t561 = extract<47:40>(v19484)
  t562 = extract<39:32>(v19484)
  t563 = extract<31:24>(v19484)
  t564 = extract<23:16>(v19484)
  t565 = extract<15:8>(v19484)
  t566 = extract<63:56>(v19500)
  t567 = extract<55:48>(v19500)
  t568 = extract<47:40>(v19500)
  t569 = extract<39:32>(v19500)
  t570 = extract<31:24>(v19500)
  t571 = extract<23:16>(v19500)
  t572 = extract<15:8>(v19500)
  t573 = extract<63:56>(v19458)
  t574 = extract<55:48>(v19458)
  t575 = extract<47:40>(v19458)
  t576 = extract<39:32>(v19458)
  t577 = extract<31:24>(v19458)
  t578 = extract<23:16>(v19458)
  t579 = extract<15:8>(v19458)
  t580 = extract<63:56>(v19492)
  t581 = extract<55:48>(v19492)
  t582 = extract<47:40>(v19492)
  t583 = extract<39:32>(v19492)
  t584 = extract<31:24>(v19492)
  t585 = extract<23:16>(v19492)
  t586 = extract<15:8>(v19492)
  t587 = extract<7:0>(v19769)
  t588 = (0x2 * extract<7:0>(v19769))
  t589 = (0x3 * extract<7:0>(v19769))
  t590 = (0x4 * extract<7:0>(v19769))
  t591 = (0x5 * extract<7:0>(v19769))
  t592 = (0x6 * extract<7:0>(v19769))
  t593 = (0x7 * extract<7:0>(v19769))
  t594 = (0x8 * extract<7:0>(v19769))
  t595 = (0x9 * extract<7:0>(v19769))
  t596 = (0xa * extract<7:0>(v19769))
  t597 = (0xb * extract<7:0>(v19769))
  t598 = (0xc * extract<7:0>(v19769))
  t599 = (0xd * extract<7:0>(v19769))
  t600 = (0xe * extract<7:0>(v19769))
  t601 = (0xf * extract<7:0>(v19769))
  t602 = (0x10 * extract<7:0>(v19769))
  t603 = (0x11 * extract<7:0>(v19769))
  t604 = (0x12 * extract<7:0>(v19769))
  t605 = (0x13 * extract<7:0>(v19769))
  t606 = (0x14 * extract<7:0>(v19769))
  t607 = (0x15 * extract<7:0>(v19769))
  t608 = (0x16 * extract<7:0>(v19769))
  t609 = (0x17 * extract<7:0>(v19769))
  t610 = (0x18 * extract<7:0>(v19769))
  t611 = (0x19 * extract<7:0>(v19769))
  t612 = (0x1a * extract<7:0>(v19769))
  t613 = (0x1b * extract<7:0>(v19769))
  t614 = (0x1c * extract<7:0>(v19769))
  t615 = (0x1d * extract<7:0>(v19769))
  t616 = (0x1e * extract<7:0>(v19769))
  t617 = (0x1f * extract<7:0>(v19769))
  t618 = (0x20 * extract<7:0>(v19769))
  t619 = (0x21 * extract<7:0>(v19769))
  t620 = (0x22 * extract<7:0>(v19769))
  t621 = (0x23 * extract<7:0>(v19769))
  t622 = (0x24 * extract<7:0>(v19769))
  t623 = (0x25 * extract<7:0>(v19769))
  t624 = (0x26 * extract<7:0>(v19769))
  t625 = (0x27 * extract<7:0>(v19769))
  t626 = (0x28 * extract<7:0>(v19769))
  t627 = (0x29 * extract<7:0>(v19769))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a590c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c667ba: mov rbp, rsp
    rbp = v2770;

    // 0x180c667c4: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180c667e8: mov rcx, r8
    rcx = v2792;

    // 0x180c6680e: or rdi, rax
    rdi = v2827;

    // 0x180c66811: mov rax, r8
    rax = v2792;

    // 0x180c6683e: mov r10, r8
    r10 = v2792;

    // 0x180c66841: xor r10, r9
    r10 = v2967;

    // 0x180c66848: mov rax, r10
    rax = v2978;

    // 0x180c6684f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180c66862: mov rsi, r10
    rsi = v2978;

    // 0x180c66870: or rdi, rdx
    rdi = v2960;

    // 0x180c6687d: mov rbx, r8
    rbx = v2792;

    // 0x180c66880: xor rbx, r11
    rbx = v3037;

    // 0x180c66887: mov rax, rbx
    rax = v3048;

    // 0x180c6688e: mov rdx, rbx
    rdx = v3048;

    // 0x180c668b7: mov r10, r8
    r10 = v2792;

    // 0x180c668ba: xor r10, r9
    r10 = v3110;

    // 0x180c668c1: mov rax, r10
    rax = v3121;

    // 0x180c668c8: mov r11, r10
    r11 = v3121;

    // 0x180c66917: mov r10, r8
    r10 = v2792;

    // 0x180c6691a: xor r10, r9
    r10 = v3220;

    // 0x180c66921: mov rax, r10
    rax = v3231;

    // 0x180c66928: mov r11, r10
    r11 = v3231;

    // 0x180c6695f: add r12, rdi
    r12 = v3030;

    // 0x180c66998: mov rcx, r8
    rcx = v2792;

    // 0x180c669a6: mov rdx, r14
    rdx = v3392;

    // 0x180c669ac: mov r11, r8
    r11 = v2792;

    // 0x180c669c8: mov r9, r8
    r9 = v2792;

    // 0x180c669cb: xor r9, rdi
    r9 = v3439;

    // 0x180c669d2: mov rax, r9
    rax = v3450;

    // 0x180c669e3: mov rsi, r9
    rsi = v3450;

    // 0x180c669f5: or r11, rdx
    r11 = v3396;

    // 0x180c66a09: mov rdi, r8
    rdi = v2792;

    // 0x180c66a0c: xor rdi, rdx
    rdi = v3524;

    // 0x180c66a13: mov rax, rdi
    rax = v3535;

    // 0x180c66a1a: mov r9, rdi
    r9 = v3535;

    // 0x180c66a49: mov r9, r8
    r9 = v2792;

    // 0x180c66a4c: xor r9, rdi
    r9 = v3595;

    // 0x180c66a53: mov rax, r9
    rax = v3606;

    // 0x180c66a5a: mov r10, r9
    r10 = v3606;

    // 0x180c66a79: mov rbx, rsi
    rbx = v3520;

    // 0x180c66a99: or rax, rdx
    rax = v3588;

    // 0x180c66ab1: mov r9, r8
    r9 = v2792;

    // 0x180c66ab4: xor r9, rdx
    r9 = v3718;

    // 0x180c66abb: mov rax, r9
    rax = v3729;

    // 0x180c66ac2: mov r10, r9
    r10 = v3729;

    // 0x180c66afb: imul rdi, r10
    rdi = v3685;

    // 0x180c66b03: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3318;

    // 0x180c66b0a: add r11, rdi
    r11 = v3810;

    // 0x180c66b11: imul r11, r12
    r11 = v3835;

    // 0x180c66b4d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x180c66b66: sub rax, r8
    rax = v3951;

    // 0x180c66b70: mov rcx, qword ptr [rbp - 8]
    rcx = v3296;

    // 0x180c66b7f: imul r10, rax
    r10 = v3953;

    // 0x180c66b83: sub r10, rcx
    r10 = v3989;

    // 0x180c66b86: imul r10, r12
    r10 = v3993;

    // 0x180c66b8e: add rax, r10
    rax = v4001;

    // 0x180c66b98: mov rbx, r8
    rbx = v2792;

    // 0x180c66b9b: mov rsi, r8
    rsi = v2792;

    // 0x180c66bc7: mov rax, r8
    rax = v2792;

    // 0x180c66bca: xor rax, r9
    rax = v4073;

    // 0x180c66bd1: mov rdx, rax
    rdx = v4084;

    // 0x180c66be1: mov r8, rdi
    r8 = v3930;

    // 0x180c66be4: mov r12, rax
    r12 = v4084;

    // 0x180c66bf5: or rbx, r14
    rbx = v4050;

    // 0x180c66c09: mov r9, rsi
    r9 = v4028;

    // 0x180c66c0c: xor r9, rdx
    r9 = v4161;

    // 0x180c66c13: mov rax, r9
    rax = v4172;

    // 0x180c66c1a: mov r14, r9
    r14 = v4172;

    // 0x180c66c39: mov r13, rsi
    r13 = v4028;

    // 0x180c66c3c: sub rbx, rsi
    rbx = v4143;

    // 0x180c66c60: mov rax, rsi
    rax = v4028;

    // 0x180c66c6a: xor rax, rcx
    rax = v4273;

    // 0x180c66c71: mov rsi, rax
    rsi = v4295;

    // 0x180c66c78: mov rdx, rax
    rdx = v4295;

    // 0x180c66c8f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3318;

    // 0x180c66c96: mov rsi, qword ptr [r8]
    rsi = v2710;

    // 0x180c66ca0: mov rsi, qword ptr [r8 + 0x50]
    rsi = v2234;

    // 0x180c66ca8: mov rsi, qword ptr [r8 + 0x78]
    rsi = v2048;

    // 0x180c66cb3: mov rsi, qword ptr [r8 + 0x80]
    rsi = v2049;

    // 0x180c66cc1: mov rsi, qword ptr [r8 + 0xb8]
    rsi = v2054;

    // 0x180c66ccf: mov rsi, qword ptr [r8 + 0x120]
    rsi = v2058;

    // 0x180c66cf9: mov rsi, qword ptr [r8 + 0x178]
    rsi = v2057;

    // 0x180c66d31: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4212;

    // 0x180c66d57: xor r13, rdx
    r13 = v4530;

    // 0x180c66d5e: mov rax, r13
    rax = v4539;

    // 0x180c66d65: mov r15, r13
    r15 = v4539;

    // 0x180c66db3: add r9, rbx
    r9 = v4239;

    // 0x180c66db6: sub r9, qword ptr [rbp - 0xe8]
    r9 = v4653;

    // 0x180c66dca: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2991;

    // 0x180c66dee: mov r13, qword ptr [rbp - 0x50]
    r13 = v3368;

    // 0x180c66df2: imul rdx, r13
    rdx = v4707;

    // 0x180c66df6: sub rsi, rax
    rsi = t1;

    // 0x180c66df9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4357;

    // 0x180c66dfd: sub rsi, rdx
    rsi = t2;

    // 0x180c66e00: sub rsi, rdi
    rsi = t3;

    // 0x180c66e0d: add rcx, rsi
    rcx = t4;

    // 0x180c66e23: mov rax, qword ptr [rbp - 0x48]
    rax = v3875;

    // 0x180c66e2b: add rdx, rcx
    rdx = v4775;

    // 0x180c66e32: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4028;

    // 0x180c66e47: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2836;

    // 0x180c66e59: or rax, rcx
    rax = v4807;

    // 0x180c66e61: mov r14, qword ptr [rbp - 0x28]
    r14 = v2915;

    // 0x180c66e6b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4007;

    // 0x180c66e8a: or rax, rcx
    rax = v4901;

    // 0x180c66e91: mov rcx, rdx
    rcx = v4915;

    // 0x180c66e97: mov r11, qword ptr [rbp - 8]
    r11 = v3296;

    // 0x180c66e9f: add rcx, rax
    rcx = v4908;

    // 0x180c66eb7: mov r9, qword ptr [rbp - 0x40]
    r9 = v3405;

    // 0x180c66ec5: or rsi, rax
    rsi = v4945;

    // 0x180c66ec8: mov rax, rdx
    rax = v4915;

    // 0x180c66ece: mov r15, qword ptr [rbp - 0x58]
    r15 = v3803;

    // 0x180c66ed2: imul rax, r15
    rax = v4988;

    // 0x180c66ed9: add rsi, rax
    rsi = v4998;

    // 0x180c66edc: imul rsi, r13
    rsi = v5010;

    // 0x180c66ef0: mov r10, qword ptr [rbp - 0x20]
    r10 = v2991;

    // 0x180c66f05: mov rdi, r13
    rdi = v4715;

    // 0x180c66f0b: mov r12, qword ptr [rbp - 0x48]
    r12 = v3875;

    // 0x180c66f18: mov r13, r8
    r13 = v4801;

    // 0x180c66f31: mov rsi, rdx
    rsi = v5139;

    // 0x180c66f38: or rcx, rsi
    rcx = v5115;

    // 0x180c66f5d: or rcx, rax
    rcx = v5192;

    // 0x180c66f64: mov rax, rsi
    rax = v5206;

    // 0x180c66f6e: mov r8, r11
    r8 = v4927;

    // 0x180c66f71: add rax, rcx
    rax = v5199;

    // 0x180c66f89: mov r11, r9
    r11 = v4960;

    // 0x180c66f96: or rdx, rcx
    rdx = v5236;

    // 0x180c66f99: mov rcx, rsi
    rcx = v5206;

    // 0x180c66f9f: imul rcx, r15
    rcx = v5279;

    // 0x180c66fa3: mov r9, r15
    r9 = v4996;

    // 0x180c66fa9: add rdx, rcx
    rdx = v5287;

    // 0x180c66fac: imul rdx, rdi
    rdx = v5301;

    // 0x180c66fcc: mov r15, r10
    r15 = v5048;

    // 0x180c67008: or rdx, rax
    rdx = v5410;

    // 0x180c67029: or rdx, rax
    rdx = v5487;

    // 0x180c67030: mov rax, r10
    rax = v5501;

    // 0x180c67036: mov rsi, rdx
    rsi = v5494;

    // 0x180c67063: or rdx, rcx
    rdx = v5534;

    // 0x180c67066: mov rcx, r10
    rcx = v5501;

    // 0x180c6706f: imul rcx, r9
    rcx = v5575;

    // 0x180c67073: mov r11, r9
    r11 = v5291;

    // 0x180c67076: add rcx, rdx
    rcx = v5591;

    // 0x180c67079: sub rcx, rax
    rcx = v5597;

    // 0x180c6707c: mov rdx, r13
    rdx = v5109;

    // 0x180c67090: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3953;

    // 0x180c6709f: add r8, rdx
    r8 = v5626;

    // 0x180c670a2: sub r8, rax
    r8 = v5651;

    // 0x180c670a5: add rax, rsi
    rax = v5513;

    // 0x180c670a8: mov rbx, rdi
    rbx = v5081;

    // 0x180c670ab: imul rcx, rdi
    rcx = v5605;

    // 0x180c670e6: imul rsi, rdi
    rsi = v5736;

    // 0x180c67129: add rdx, rdi
    rdx = v5812;

    // 0x180c67130: mov r10, r12
    r10 = v5091;

    // 0x180c6714a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2836;

    // 0x180c67153: mov rdx, rsi
    rdx = v5879;

    // 0x180c6715a: or rcx, rdx
    rcx = v5853;

    // 0x180c6717f: or rcx, rax
    rcx = v5929;

    // 0x180c67186: mov rax, rsi
    rax = v5952;

    // 0x180c67191: add rax, rcx
    rax = v5945;

    // 0x180c671a9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3405;

    // 0x180c671b6: or rdx, rcx
    rdx = v5980;

    // 0x180c671b9: mov rcx, rsi
    rcx = v5952;

    // 0x180c671bc: mov r12, rsi
    r12 = v5952;

    // 0x180c671c2: imul rcx, r9
    rcx = v6025;

    // 0x180c671c9: add rdx, rcx
    rdx = v6033;

    // 0x180c671cc: mov r14, rbx
    r14 = v5675;

    // 0x180c671cf: imul rdx, rbx
    rdx = v6045;

    // 0x180c671da: mov rcx, rbx
    rcx = v6059;

    // 0x180c671f2: mov r9, r15
    r9 = v5350;

    // 0x180c6721e: mov r15, qword ptr [rbp - 0x60]
    r15 = v3374;

    // 0x180c67227: mov r14, rdi
    r14 = v5995;

    // 0x180c67231: or rcx, rax
    rcx = v6154;

    // 0x180c67234: mov rdi, r12
    rdi = v6023;

    // 0x180c6723a: imul rdi, r11
    rdi = v6199;

    // 0x180c67247: mov rax, rbx
    rax = v6059;

    // 0x180c67293: mov r11, r14
    r11 = v6173;

    // 0x180c672a4: or rdx, r9
    rdx = v6293;

    // 0x180c672ab: mov rdi, rcx
    rdi = v6353;

    // 0x180c672b1: mov r10, qword ptr [rbp - 0x58]
    r10 = v3803;

    // 0x180c672b5: imul rdi, r10
    rdi = v6357;

    // 0x180c672c4: mov r9, r14
    r9 = v6382;

    // 0x180c672e2: mov r15, r11
    r15 = v6310;

    // 0x180c672ec: or rdi, r9
    rdi = v6419;

    // 0x180c672f2: imul rcx, r10
    rcx = v6460;

    // 0x180c672f6: mov r12, r10
    r12 = v6365;

    // 0x180c67303: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3932;

    // 0x180c67313: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3368;

    // 0x180c67317: imul rdi, rcx
    rdi = v6494;

    // 0x180c67329: add rdi, r10
    rdi = v6524;

    // 0x180c67348: mov rsi, r8
    rsi = v6273;

    // 0x180c6734b: mov r11, qword ptr [rbp - 0x90]
    r11 = v5513;

    // 0x180c67358: imul rbx, rcx
    rbx = v6584;

    // 0x180c6735c: imul rsi, rcx
    rsi = v6576;

    // 0x180c67374: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6320;

    // 0x180c6739a: or r15, rax
    r15 = v6663;

    // 0x180c673a8: imul rax, r12
    rax = v6713;

    // 0x180c673c3: mov r11, r13
    r11 = v5109;

    // 0x180c673c6: xor r11, r9
    r11 = v6752;

    // 0x180c673cd: mov rax, r11
    rax = v6763;

    // 0x180c673d4: mov r10, r11
    r10 = v6763;

    // 0x180c673fc: mov r12, r13
    r12 = v5109;

    // 0x180c673ff: mov r15, r13
    r15 = v5109;

    // 0x180c67402: xor r12, rbx
    r12 = v6813;

    // 0x180c67409: mov rax, r12
    rax = v6826;

    // 0x180c67410: mov rsi, r12
    rsi = v6826;

    // 0x180c67436: mov r11, r13
    r11 = v5109;

    // 0x180c67439: xor r11, r9
    r11 = v6881;

    // 0x180c67440: mov rax, r11
    rax = v6892;

    // 0x180c67447: mov r12, r11
    r12 = v6892;

    // 0x180c67476: mov r11, r13
    r11 = v5109;

    // 0x180c67479: xor r11, r9
    r11 = v6952;

    // 0x180c67480: mov rax, r11
    rax = v6963;

    // 0x180c67487: mov r12, r11
    r12 = v6963;

    // 0x180c674ac: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2991;

    // 0x180c674ed: mov r12, r13
    r12 = v5109;

    // 0x180c674f0: xor r12, rbx
    r12 = v7091;

    // 0x180c674f7: mov rax, r12
    rax = v7102;

    // 0x180c674fe: mov r13, r12
    r13 = v7102;

    // 0x180c6750c: mov rax, qword ptr [rbp - 8]
    rax = v6367;

    // 0x180c67513: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6402;

    // 0x180c67544: mov rsi, r15
    rsi = v6817;

    // 0x180c67547: xor rsi, rdx
    rsi = v7203;

    // 0x180c6754e: mov rax, rsi
    rax = v7214;

    // 0x180c67555: mov r8, rsi
    r8 = v7214;

    // 0x180c6757d: mov rsi, r8
    rsi = v7278;

    // 0x180c6758b: mov rax, qword ptr [rbp - 0x20]
    rax = v2991;

    // 0x180c6758f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3368;

    // 0x180c675a4: sub rdx, r9
    rdx = v7324;

    // 0x180c675a7: imul rdx, rax
    rdx = v7326;

    // 0x180c675ab: add rdx, r9
    rdx = v7334;

    // 0x180c675bb: mov r10, r15
    r10 = v6817;

    // 0x180c675be: xor r15, r11
    r15 = v7354;

    // 0x180c675c5: mov rax, r15
    rax = v7365;

    // 0x180c675cc: mov r9, r15
    r9 = v7365;

    // 0x180c675f7: mov r15, r10
    r15 = v7356;

    // 0x180c675fa: xor r15, r11
    r15 = v7419;

    // 0x180c67601: mov rax, r15
    rax = v7430;

    // 0x180c67608: mov rsi, r15
    rsi = v7430;

    // 0x180c6761c: mov rax, qword ptr [rbp - 0x58]
    rax = v3803;

    // 0x180c67627: imul r14, rax
    r14 = v7400;

    // 0x180c67650: mov r11, r10
    r11 = v7356;

    // 0x180c67653: xor r11, r9
    r11 = v7533;

    // 0x180c6765a: mov rax, r11
    rax = v7544;

    // 0x180c67661: mov r15, r11
    r15 = v7544;

    // 0x180c67690: mov r8, rcx
    r8 = v7621;

    // 0x180c676a4: mov r15, r10
    r15 = v7356;

    // 0x180c676a7: xor r15, r11
    r15 = v7636;

    // 0x180c676ae: mov rax, r15
    rax = v7647;

    // 0x180c676b5: mov r12, r15
    r12 = v7647;

    // 0x180c676ef: mov r8, rax
    r8 = v7728;

    // 0x180c67700: mov r15, r10
    r15 = v7356;

    // 0x180c67703: xor r15, r11
    r15 = v7748;

    // 0x180c6770a: mov rax, r15
    rax = v7759;

    // 0x180c67711: mov r9, r15
    r9 = v7759;

    // 0x180c6773f: mov rsi, r10
    rsi = v7356;

    // 0x180c67742: xor rsi, rdx
    rsi = v7837;

    // 0x180c67749: mov rax, rsi
    rax = v7848;

    // 0x180c67750: mov r12, rsi
    r12 = v7848;

    // 0x180c67783: mov rsi, r10
    rsi = v7356;

    // 0x180c67786: xor rsi, rdx
    rsi = v7904;

    // 0x180c6778d: mov rax, rsi
    rax = v7915;

    // 0x180c67794: mov r9, rsi
    r9 = v7915;

    // 0x180c6779f: shr r9, cl
    r9 = v7932;

    // 0x180c677ad: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3875;

    // 0x180c677b6: lea r8, [r14 + r13]
    r8 = v7810;

    // 0x180c6780d: mov rsi, r10
    rsi = v7356;

    // 0x180c67810: mov rax, r10
    rax = v7356;

    // 0x180c67813: xor rax, r9
    rax = v8042;

    // 0x180c6781a: mov r10, rax
    r10 = v8055;

    // 0x180c67821: mov r11, rax
    r11 = v8055;

    // 0x180c6782d: shr r11, cl
    r11 = v8072;

    // 0x180c6785a: mov rdi, rcx
    rdi = v8144;

    // 0x180c6786e: mov r10, rsi
    r10 = v8044;

    // 0x180c67871: xor r10, r9
    r10 = v8159;

    // 0x180c67878: mov rax, r10
    rax = v8170;

    // 0x180c6787f: mov r11, r10
    r11 = v8170;

    // 0x180c6788d: mov rax, qword ptr [rbp - 0x28]
    rax = v6693;

    // 0x180c67891: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6721;

    // 0x180c6789b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6798;

    // 0x180c678e0: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4028;

    // 0x180c678e7: mov rax, r14
    rax = v8288;

    // 0x180c678ea: xor rax, rsi
    rax = v8286;

    // 0x180c678f1: mov r11, rax
    r11 = v8299;

    // 0x180c678f8: mov rdi, rax
    rdi = v8299;

    // 0x180c6791b: mov rax, rdi
    rax = v8345;

    // 0x180c6791e: mov r15, qword ptr [rbp - 0x138]
    r15 = v7810;

    // 0x180c67928: sub rax, r13
    rax = v8367;

    // 0x180c6792b: sub rax, rbx
    rax = v8375;

    // 0x180c67945: mov rax, r14
    rax = v8288;

    // 0x180c67948: xor rax, rdi
    rax = v8401;

    // 0x180c6794f: mov rsi, rax
    rsi = v8412;

    // 0x180c67956: mov r12, rax
    r12 = v8412;

    // 0x180c6796e: mov rax, r12
    rax = v8456;

    // 0x180c67974: sub rax, r13
    rax = v8465;

    // 0x180c67982: mov r15, rcx
    r15 = v8483;

    // 0x180c67989: sub rax, rbx
    rax = v8473;

    // 0x180c6798c: sub rax, r11
    rax = v8507;

    // 0x180c679a3: add r8, rbx
    r8 = v8533;

    // 0x180c679a6: add r8, r11
    r8 = v8541;

    // 0x180c679b6: mov r13, qword ptr [rbp - 0x98]
    r13 = v4631;

    // 0x180c679c5: add rsi, rcx
    rsi = v8559;

    // 0x180c679c8: mov r11, rsi
    r11 = v8580;

    // 0x180c679e3: mov r8, qword ptr [rbp - 0x170]
    r8 = v4370;

    // 0x180c679ea: mov r9, qword ptr [rbp - 0x168]
    r9 = v4409;

    // 0x180c679f1: sub r8, r9
    r8 = t5;

    // 0x180c679f4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7249;

    // 0x180c679f8: mov rcx, rbx
    rcx = v8624;

    // 0x180c67a03: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3405;

    // 0x180c67a0e: add r9, rcx
    r9 = v8614;

    // 0x180c67a11: sub rax, r9
    rax = t6;

    // 0x180c67a14: add rax, rdx
    rax = v8665;

    // 0x180c67a17: mov r14, qword ptr [rbp - 8]
    r14 = v7306;

    // 0x180c67a1b: imul rax, r14
    rax = v8673;

    // 0x180c67a1f: add rcx, rax
    rcx = v8683;

    // 0x180c67a22: sub r8, rcx
    r8 = t7;

    // 0x180c67a25: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7476;

    // 0x180c67a29: or rcx, qword ptr [rbp - 0x60]
    rcx = v8703;

    // 0x180c67a2d: mov rdx, r8
    rdx = v8695;

    // 0x180c67a30: imul rdx, rcx
    rdx = v8712;

    // 0x180c67a3e: mov r10, qword ptr [rbp - 0x20]
    r10 = v2991;

    // 0x180c67a45: sub rsi, r9
    rsi = t8;

    // 0x180c67a48: sub rsi, rax
    rsi = t9;

    // 0x180c67a4b: sub rsi, rdx
    rsi = t10;

    // 0x180c67a58: add rdi, rsi
    rdi = t11;

    // 0x180c67a5b: add rax, r9
    rax = t12;

    // 0x180c67a5e: sub r8, rdx
    r8 = t13;

    // 0x180c67a61: add rax, rdx
    rax = t14;

    // 0x180c67a64: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7986;

    // 0x180c67a6c: sub r8, rdi
    r8 = v8771;

    // 0x180c67a6f: add rax, rdi
    rax = v8779;

    // 0x180c67a79: or r15, r13
    r15 = v8569;

    // 0x180c67a84: add rax, r8
    rax = v8801;

    // 0x180c67a87: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x180c67aa2: mov r11, qword ptr [rbp - 0x178]
    r11 = v4383;

    // 0x180c67aa9: sub r11, rax
    r11 = t15;

    // 0x180c67ab6: add r11, r15
    r11 = t16;

    // 0x180c67ab9: mov rdi, rbx
    rdi = v8624;

    // 0x180c67acd: add rax, rdi
    rax = v8876;

    // 0x180c67ae0: imul rdx, r14
    rdx = v8936;

    // 0x180c67ae4: add rdi, rdx
    rdi = v8944;

    // 0x180c67ae7: sub r11, rdi
    r11 = t17;

    // 0x180c67af4: mov r8, qword ptr [rbp - 0x158]
    r8 = v5519;

    // 0x180c67afe: mov r9, r11
    r9 = v8956;

    // 0x180c67b01: imul r9, rcx
    r9 = v8975;

    // 0x180c67b09: mov rdi, qword ptr [rbp - 0x198]
    rdi = v4030;

    // 0x180c67b1a: add r8, rdi
    r8 = v9006;

    // 0x180c67b20: sub r8, r9
    r8 = t18;

    // 0x180c67b23: add r8, r15
    r8 = t19;

    // 0x180c67b29: sub r11, r9
    r11 = t20;

    // 0x180c67b2c: add rdx, r9
    rdx = t21;

    // 0x180c67b2f: mov rdi, rsi
    rdi = v8787;

    // 0x180c67b36: sub r11, r8
    r11 = v9054;

    // 0x180c67b39: add rdx, r8
    rdx = v9062;

    // 0x180c67b46: add rax, rdx
    rax = t22;

    // 0x180c67b4e: add rax, r11
    rax = v9094;

    // 0x180c67b51: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2673;

    // 0x180c67b5f: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4028;

    // 0x180c67b66: mov rax, r11
    rax = v9127;

    // 0x180c67b69: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4396;

    // 0x180c67b70: sub rax, rsi
    rax = t23;

    // 0x180c67b73: mov rdx, rdi
    rdx = v9070;

    // 0x180c67b76: or rdx, r14
    rdx = v8681;

    // 0x180c67b79: or rdx, r13
    rdx = v9143;

    // 0x180c67b7f: or rdx, qword ptr [rbp - 0x68]
    rdx = v9157;

    // 0x180c67b83: imul rdx, rax
    rdx = v9133;

    // 0x180c67b87: add rdx, rsi
    rdx = t24;

    // 0x180c67b91: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4435;

    // 0x180c67b98: mov r8, qword ptr [rbp - 0x90]
    r8 = v5513;

    // 0x180c67ba2: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4422;

    // 0x180c67bac: mov r13, r11
    r13 = v9127;

    // 0x180c67baf: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4616;

    // 0x180c67bb6: mov rax, qword ptr [rbp - 0x48]
    rax = v3875;

    // 0x180c67bdf: mov rax, qword ptr [rbp - 0x148]
    rax = v7621;

    // 0x180c67be9: mov r11, qword ptr [rbp - 0x50]
    r11 = v3368;

    // 0x180c67bf8: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v8144;

    // 0x180c67c05: or rbx, rax
    rbx = v9297;

    // 0x180c67c08: mov rdx, r10
    rdx = v9236;

    // 0x180c67c24: mov r9, qword ptr [rbp - 0x18]
    r9 = v7249;

    // 0x180c67c28: or rdx, r9
    rdx = v9329;

    // 0x180c67c2b: or rdx, r15
    rdx = v9374;

    // 0x180c67c2e: mov rax, rbx
    rax = v9320;

    // 0x180c67c31: or rax, r11
    rax = v9354;

    // 0x180c67c37: imul rsi, rax
    rsi = v9208;

    // 0x180c67c3b: mul rdi
    rax = v9198;

    // 0x180c67c3e: mov r15, rax
    r15 = v9408;

    // 0x180c67c41: add rdx, rsi
    rdx = v9404;

    // 0x180c67c44: mov r10, r8
    r10 = v9196;

    // 0x180c67c4d: mov rdi, r9
    rdi = v9372;

    // 0x180c67c50: mov r11, r9
    r11 = v9372;

    // 0x180c67c53: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5626;

    // 0x180c67c5e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4357;

    // 0x180c67c65: mov r8, qword ptr [rbp - 0x160]
    r8 = v5708;

    // 0x180c67c6f: sub r8, rdi
    r8 = v9463;

    // 0x180c67c72: mov r9, r8
    r9 = v9471;

    // 0x180c67c82: imul r8, qword ptr [rbp - 8]
    r8 = v9483;

    // 0x180c67c87: lea r9, [rdi + r8]
    r9 = v9491;

    // 0x180c67c98: sub rsi, rdi
    rsi = v9513;

    // 0x180c67c9e: imul rcx, r14
    rcx = v9505;

    // 0x180c67cb2: mov r8, r10
    r8 = v9497;

    // 0x180c67cc0: add r8, rdi
    r8 = v9577;

    // 0x180c67cc3: sub r14, rdi
    r14 = v9569;

    // 0x180c67ccb: add r14, r8
    r14 = v9581;

    // 0x180c67cce: mov rsi, r13
    rsi = v9216;

    // 0x180c67cd1: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v4463;

    // 0x180c67cd8: sub r8, r13
    r8 = v9611;

    // 0x180c67cdb: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v4450;

    // 0x180c67ce2: sbb r13, 0
    r13 = v9621;

    // 0x180c67ce6: mov r9, r11
    r9 = v9443;

    // 0x180c67cf1: mov rcx, r11
    rcx = v9637;

    // 0x180c67cf4: add rcx, rsi
    rcx = v9609;

    // 0x180c67cf7: mov rdi, rsi
    rdi = v9609;

    // 0x180c67cfa: mov rsi, r9
    rsi = v9633;

    // 0x180c67d01: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x180c67d0f: mov rax, qword ptr [rbp - 0xc0]
    rax = v6273;

    // 0x180c67d16: sub rax, rdi
    rax = v9676;

    // 0x180c67d19: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6281;

    // 0x180c67d20: sbb rdx, 0
    rdx = v9686;

    // 0x180c67d2b: sub rax, r11
    rax = v9678;

    // 0x180c67d2e: sbb rdx, r9
    rdx = v9688;

    // 0x180c67d38: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9329;

    // 0x180c67d44: add rcx, rax
    rcx = v9740;

    // 0x180c67d47: mov rdi, rax
    rdi = v9740;

    // 0x180c67d4d: or rbx, qword ptr [rbp - 0xf8]
    rbx = v9259;

    // 0x180c67d54: or rbx, qword ptr [rbp - 0x50]
    rbx = v9354;

    // 0x180c67d58: sub r8, r11
    r8 = v9613;

    // 0x180c67d5b: mov rax, r13
    rax = v9623;

    // 0x180c67d5e: sbb rax, r9
    rax = v9784;

    // 0x180c67d61: sub r8, rdi
    r8 = v9776;

    // 0x180c67d64: sbb rax, rdx
    rax = v9786;

    // 0x180c67d6b: mov rdi, rax
    rdi = v9810;

    // 0x180c67d6e: mov rax, r8
    rax = v9794;

    // 0x180c67d74: add rdx, rdi
    rdx = v9814;

    // 0x180c67d77: add rax, rcx
    rax = v9744;

    // 0x180c67d8b: mov rbx, r10
    rbx = v9663;

    // 0x180c67d8e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7047;

    // 0x180c67d95: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7278;

    // 0x180c67dac: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7476;

    // 0x180c67db0: imul rax, rdi
    rax = v9885;

    // 0x180c67db7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8345;

    // 0x180c67dce: mov r10, qword ptr [rbp - 0x68]
    r10 = v8483;

    // 0x180c67dd9: sub r12, rcx
    r12 = v9933;

    // 0x180c67df0: add rax, rcx
    rax = v9959;

    // 0x180c67e00: mov r11, qword ptr [rbp - 0x98]
    r11 = v8569;

    // 0x180c67e0b: add rcx, rdx
    rcx = v9977;

    // 0x180c67e1f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7249;

    // 0x180c67e3f: add rcx, rdx
    rcx = v10024;

    // 0x180c67e42: imul rcx, qword ptr [rbp - 8]
    rcx = v10026;

    // 0x180c67e57: imul rsi, rdi
    rsi = v10048;

    // 0x180c67e70: sub rdx, rdi
    rdx = v10060;

    // 0x180c67e85: sub rdx, r8
    rdx = v10082;

    // 0x180c67e99: sub rdx, r9
    rdx = v10104;

    // 0x180c67ead: add rax, qword ptr [rbp - 0x30]
    rax = v4357;

    // 0x180c67eb7: add rax, rdi
    rax = v10164;

    // 0x180c67eba: add rax, r8
    rax = v10172;

    // 0x180c67ebd: add rax, r9
    rax = v10180;

    // 0x180c67ec0: add rax, r10
    rax = v10188;

    // 0x180c67ed7: mov r12, rbx
    r12 = v9869;

    // 0x180c67ee1: pop rbp
    rbp = v2057;

    // 0x180b8fdfd: mov rbp, rsp
    rbp = v10237;

    // 0x180b8fe07: mov rsi, qword ptr [r12 + 0x170]
    rsi = v9601;

    // 0x180b8fe2e: mov rcx, rsi
    rcx = v10259;

    // 0x180b8fe55: or rdx, rax
    rdx = v10296;

    // 0x180b8fe58: mov rax, rsi
    rax = v10259;

    // 0x180b8fe88: mov r10, rsi
    r10 = v10259;

    // 0x180b8fe8b: xor r10, r9
    r10 = v10436;

    // 0x180b8fe92: mov rax, r10
    rax = v10447;

    // 0x180b8fe99: mov r12, qword ptr [r12 + 0x198]
    r12 = v9991;

    // 0x180b8feac: mov r8, r10
    r8 = v10447;

    // 0x180b8feb9: or rdx, r11
    rdx = v10429;

    // 0x180b8fec6: mov r14, rsi
    r14 = v10259;

    // 0x180b8fec9: xor r14, rbx
    r14 = v10506;

    // 0x180b8fed0: mov rax, r14
    rax = v10517;

    // 0x180b8fed7: mov r11, r14
    r11 = v10517;

    // 0x180b8feff: mov r10, rsi
    r10 = v10259;

    // 0x180b8ff02: xor r10, r9
    r10 = v10579;

    // 0x180b8ff09: mov rax, r10
    rax = v10590;

    // 0x180b8ff10: mov rbx, r10
    rbx = v10590;

    // 0x180b8ff64: mov r11, rsi
    r11 = v10259;

    // 0x180b8ff67: xor r11, r10
    r11 = v10689;

    // 0x180b8ff6e: mov rax, r11
    rax = v10700;

    // 0x180b8ff75: mov r14, r11
    r14 = v10700;

    // 0x180b8ffab: add r13, rdx
    r13 = v10499;

    // 0x180b8ffcf: mov r9, r12
    r9 = v10460;

    // 0x180b8ffec: mov rax, rsi
    rax = v10259;

    // 0x180b8fff5: mov rdx, rax
    rdx = v10868;

    // 0x180b90010: mov r10, rcx
    r10 = v10921;

    // 0x180b90017: or r15, r10
    r15 = v10859;

    // 0x180b9001a: mov rdx, rsi
    rdx = v10259;

    // 0x180b90046: or r15, rax
    r15 = v10994;

    // 0x180b90053: mov r10, rsi
    r10 = v10259;

    // 0x180b90056: xor r10, rbx
    r10 = v11008;

    // 0x180b9005d: mov rax, r10
    rax = v11019;

    // 0x180b9006d: mov r11, r10
    r11 = v11019;

    // 0x180b90087: mov r12, rsi
    r12 = v10259;

    // 0x180b9008a: xor r12, r14
    r12 = v11076;

    // 0x180b90091: mov rax, r12
    rax = v11087;

    // 0x180b90098: mov r10, r12
    r10 = v11087;

    // 0x180b900bd: mov r14, rsi
    r14 = v10259;

    // 0x180b900c0: xor r14, rbx
    r14 = v11142;

    // 0x180b900c7: mov rax, r14
    rax = v11153;

    // 0x180b900ce: mov r12, r14
    r12 = v11153;

    // 0x180b900eb: xor r12, r14
    r12 = v11153;

    // 0x180b90114: mov r14, rsi
    r14 = v10259;

    // 0x180b90117: xor r14, r11
    r14 = v11242;

    // 0x180b9011e: mov rax, r14
    rax = v11253;

    // 0x180b90125: mov r12, r14
    r12 = v11253;

    // 0x180b90168: add r15, rax
    r15 = v11346;

    // 0x180b901a8: sub r11, r15
    r11 = v11432;

    // 0x180b901ab: imul r11, rcx
    r11 = v11440;

    // 0x180b901af: lea rax, [r15 + r13]
    rax = v10787;

    // 0x180b901cc: mov rdx, r9
    rdx = v10826;

    // 0x180b901e4: mov r9, rsi
    r9 = v10259;

    // 0x180b901e7: mov rcx, rsi
    rcx = v10259;

    // 0x180b901fb: mov rdi, rsi
    rdi = v10259;

    // 0x180b90216: mov r12, rsi
    r12 = v10259;

    // 0x180b90219: xor r12, r14
    r12 = v11585;

    // 0x180b90220: mov rax, r12
    rax = v11596;

    // 0x180b90231: mov rbx, r12
    rbx = v11596;

    // 0x180b90236: shr rbx, cl
    rbx = v11626;

    // 0x180b90242: or rdi, r10
    rdi = v11542;

    // 0x180b90256: mov r12, r9
    r12 = v11518;

    // 0x180b90259: xor r12, r10
    r12 = v11671;

    // 0x180b90260: mov rax, r12
    rax = v11682;

    // 0x180b90267: mov r14, r12
    r14 = v11682;

    // 0x180b9026c: shr r14, cl
    r14 = v11695;

    // 0x180b90295: mov rax, r9
    rax = v11518;

    // 0x180b90298: xor rax, r10
    rax = v11742;

    // 0x180b9029f: mov rdx, rax
    rdx = v11753;

    // 0x180b902a6: mov r14, rax
    r14 = v11753;

    // 0x180b902b2: shr r14, cl
    r14 = v11766;

    // 0x180b902ef: mov rax, r9
    rax = v11518;

    // 0x180b902f2: xor rax, r8
    rax = v11843;

    // 0x180b902f9: mov rdx, rax
    rdx = v11854;

    // 0x180b90300: mov r12, rax
    r12 = v11854;

    // 0x180b90305: shr r12, cl
    r12 = v11867;

    // 0x180b90336: mov r8, rax
    r8 = v11919;

    // 0x180b9033d: add rdi, r10
    rdi = v11934;

    // 0x180b90340: sub rdi, r15
    rdi = v11951;

    // 0x180b90346: mov r10, rdi
    r10 = v11967;

    // 0x180b90353: mov r13, qword ptr [rbp - 0x40]
    r13 = v10826;

    // 0x180b90377: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10828;

    // 0x180b9037b: imul rsi, rdx
    rsi = v12007;

    // 0x180b90382: mov r14, rsi
    r14 = v12021;

    // 0x180b90393: sub rdi, r9
    rdi = v12042;

    // 0x180b90396: mov r15, qword ptr [rbp - 0x20]
    r15 = v10765;

    // 0x180b9039a: mov rax, r15
    rax = v12052;

    // 0x180b903a1: mov r12, qword ptr [rbp - 0x10]
    r12 = v11318;

    // 0x180b903a5: mov rcx, r12
    rcx = v12060;

    // 0x180b903ac: sub rcx, rax
    rcx = v12064;

    // 0x180b903b3: mov rsi, rdx
    rsi = v12015;

    // 0x180b903b6: add rcx, rax
    rcx = v12056;

    // 0x180b903c0: sub rax, rcx
    rax = v12090;

    // 0x180b903c7: sub rdi, rcx
    rdi = v12100;

    // 0x180b903ca: mov r8, r9
    r8 = v11518;

    // 0x180b903cd: add rcx, r9
    rcx = v11518;

    // 0x180b903d0: sub rax, r9
    rax = v12092;

    // 0x180b903d3: mov r11, qword ptr [rbp - 0x48]
    r11 = v11417;

    // 0x180b903d7: imul rax, r11
    rax = v12122;

    // 0x180b903db: add rcx, rax
    rcx = v12132;

    // 0x180b903e8: mov rbx, rdi
    rbx = v12155;

    // 0x180b90415: imul rdx, rsi
    rdx = v12193;

    // 0x180b90439: mov r9, qword ptr [rbp - 0x188]
    r9 = v10222;

    // 0x180b90440: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x180b9045e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11503;

    // 0x180b90466: add rcx, rdi
    rcx = v12273;

    // 0x180b9047b: mov rax, qword ptr [r9 + 0xc0]
    rax = v2398;

    // 0x180b904af: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10305;

    // 0x180b904b5: mov rdi, rdx
    rdi = v12389;

    // 0x180b904bc: or r9, rdi
    r9 = v12363;

    // 0x180b904cd: mov r14, qword ptr [rbp - 0x58]
    r14 = v10384;

    // 0x180b904e5: or r9, rdi
    r9 = v12455;

    // 0x180b904ef: mov rcx, r10
    rcx = v12469;

    // 0x180b904f9: add rcx, r9
    rcx = v12462;

    // 0x180b9050b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10868;

    // 0x180b90511: mov r9, rdi
    r9 = v12521;

    // 0x180b90518: or rax, r9
    rax = v12495;

    // 0x180b9053d: or rax, rdx
    rax = v12580;

    // 0x180b90540: mov rdi, r10
    rdi = v12469;

    // 0x180b90543: mov rdx, r10
    rdx = v12469;

    // 0x180b90550: add rax, rdx
    rax = v12606;

    // 0x180b90553: mov rbx, rsi
    rbx = v12080;

    // 0x180b90564: sub r10, rax
    r10 = v12634;

    // 0x180b90567: imul r10, r11
    r10 = v12642;

    // 0x180b9056b: lea rdx, [rcx + rax]
    rdx = v12485;

    // 0x180b9058e: mov r9, qword ptr [rbp - 0x78]
    r9 = v11551;

    // 0x180b9059a: or r9, rdx
    r9 = v12679;

    // 0x180b9059d: mov rdx, rdi
    rdx = v12594;

    // 0x180b905a0: mov r11, rdi
    r11 = v12594;

    // 0x180b905ae: add r9, rdx
    r9 = v12738;

    // 0x180b905b1: sub r9, rax
    r9 = v12742;

    // 0x180b905b7: mov rsi, r9
    rsi = v12758;

    // 0x180b905ba: mov r12, r13
    r12 = v11979;

    // 0x180b905d6: mov r9, rbx
    r9 = v12626;

    // 0x180b905e2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11503;

    // 0x180b905ff: mov r13, r8
    r13 = v12112;

    // 0x180b90613: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10305;

    // 0x180b90622: or r10, rcx
    r10 = v12902;

    // 0x180b90631: mov r8, r14
    r8 = v12436;

    // 0x180b9064f: or r10, rcx
    r10 = v12987;

    // 0x180b90659: mov rdx, r11
    rdx = v12720;

    // 0x180b9065f: mov r11, qword ptr [rbp - 0x20]
    r11 = v10765;

    // 0x180b90678: sub rcx, rdx
    rcx = v13041;

    // 0x180b9067b: imul rcx, r9
    rcx = v13049;

    // 0x180b906b2: or r10, rcx
    r10 = v13100;

    // 0x180b906cb: or r10, rcx
    r10 = v13175;

    // 0x180b906d5: mov rcx, r14
    rcx = v13189;

    // 0x180b906df: add rcx, r10
    rcx = v13182;

    // 0x180b906ef: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10868;

    // 0x180b906fc: or rax, rdx
    rax = v13215;

    // 0x180b90707: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10941;

    // 0x180b90722: or rax, rdx
    rax = v13292;

    // 0x180b90725: mov rdx, r14
    rdx = v13189;

    // 0x180b90733: add rax, rdx
    rax = v13320;

    // 0x180b90736: imul rax, r9
    rax = v13328;

    // 0x180b90741: mov rdx, r8
    rdx = v13340;

    // 0x180b9074a: imul rdx, qword ptr [rbp - 0x48]
    rdx = v13352;

    // 0x180b90772: mov r10, qword ptr [rbp - 0x78]
    r10 = v11551;

    // 0x180b9077e: or r10, rdi
    r10 = v13389;

    // 0x180b90781: mov rdi, r14
    rdi = v13189;

    // 0x180b9078f: add r10, rdi
    r10 = v13438;

    // 0x180b907b5: mov r11, r9
    r11 = v12825;

    // 0x180b907ce: mov rax, qword ptr [rbp - 0x70]
    rax = v11503;

    // 0x180b907ed: mov rdi, r13
    rdi = v12896;

    // 0x180b90800: mov r9, qword ptr [rbp - 0x38]
    r9 = v10305;

    // 0x180b90810: or rdx, rax
    rdx = v13606;

    // 0x180b90818: mov r14, qword ptr [rbp - 0x58]
    r14 = v10384;

    // 0x180b90837: or rdx, rax
    rdx = v13687;

    // 0x180b90851: mov r13, qword ptr [rbp - 0x1b8]
    r13 = v12242;

    // 0x180b9086c: mov rax, r10
    rax = v13741;

    // 0x180b90876: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10765;

    // 0x180b90881: sub r8, rax
    r8 = v13770;

    // 0x180b90884: add rax, rdx
    rax = v13694;

    // 0x180b9088e: imul r8, r11
    r8 = v13778;

    // 0x180b90892: mov r12, r11
    r12 = v13512;

    // 0x180b908a0: mov r15, rdi
    r15 = v13598;

    // 0x180b908bd: mov rcx, r9
    rcx = v13863;

    // 0x180b908c4: or rdx, rcx
    rdx = v13839;

    // 0x180b908e9: or rdx, rcx
    rdx = v13920;

    // 0x180b908ec: mov rax, r10
    rax = v13741;

    // 0x180b908f6: add rax, rdx
    rax = v13934;

    // 0x180b90908: mov r11, qword ptr [rbp - 0x30]
    r11 = v10868;

    // 0x180b90910: mov rdi, rdx
    rdi = v13991;

    // 0x180b90917: or rbx, rdi
    rbx = v13965;

    // 0x180b90925: mov r14, qword ptr [rbp - 0x28]
    r14 = v10941;

    // 0x180b90940: or rbx, rcx
    rbx = v14046;

    // 0x180b9094a: mov rdx, r10
    rdx = v13741;

    // 0x180b90955: mov rcx, rbx
    rcx = v14053;

    // 0x180b9095b: add rcx, rdx
    rcx = v14087;

    // 0x180b9095e: imul rcx, r12
    rcx = v14095;

    // 0x180b9096f: mov r9, qword ptr [rbp - 0x48]
    r9 = v11417;

    // 0x180b90973: imul rdx, r9
    rdx = v14117;

    // 0x180b9099d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v11551;

    // 0x180b909a8: or rbx, rdi
    rbx = v14156;

    // 0x180b909af: mov rdi, r10
    rdi = v13741;

    // 0x180b909bd: add rbx, rdi
    rbx = v14220;

    // 0x180b909d0: mov r15, qword ptr [rbp - 0x40]
    r15 = v10826;

    // 0x180b909f4: imul rdx, r12
    rdx = v14282;

    // 0x180b90a2b: mov r13, qword ptr [rbp - 0x70]
    r13 = v11503;

    // 0x180b90a33: add rcx, rdi
    rcx = v14347;

    // 0x180b90a5c: mov rcx, r11
    rcx = v14421;

    // 0x180b90a63: or r8, rcx
    r8 = v14382;

    // 0x180b90a89: or r8, rax
    r8 = v14471;

    // 0x180b90ab2: sub rcx, r10
    rcx = v14539;

    // 0x180b90ab8: imul rcx, rax
    rcx = v14547;

    // 0x180b90b01: mov rcx, qword ptr [rbp - 0x168]
    rcx = v12021;

    // 0x180b90b28: imul rdx, r9
    rdx = v14644;

    // 0x180b90b2c: mov r14, r9
    r14 = v14125;

    // 0x180b90b4a: mov r9, r13
    r9 = v14355;

    // 0x180b90b4d: add rdx, rcx
    rdx = v14693;

    // 0x180b90b57: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v14053;

    // 0x180b90b5e: mov r11, qword ptr [rbp - 0x60]
    r11 = v13694;

    // 0x180b90b6c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v13598;

    // 0x180b90b73: mov rdx, r10
    rdx = v14749;

    // 0x180b90b76: sbb rdx, r10
    rdx = v14751;

    // 0x180b90b80: mov rax, qword ptr [rbp - 0x68]
    rax = v10828;

    // 0x180b90b8c: mov rax, rdi
    rax = v14778;

    // 0x180b90b8f: add rax, r11
    rax = v14728;

    // 0x180b90b92: mov rcx, rdx
    rcx = v14774;

    // 0x180b90b98: mov r8, qword ptr [rbp - 0x188]
    r8 = v10222;

    // 0x180b90b9f: mov r15, qword ptr [r8 + 0xb8]
    r15 = v9175;

    // 0x180b90ba6: mov rbx, r15
    rbx = v14804;

    // 0x180b90bb3: and rbx, rsi
    rbx = t25;

    // 0x180b90bb6: lea r13, [r15 + 0x10]
    r13 = t26;

    // 0x180b90bba: and r13, rsi
    r13 = t27;

    // 0x180b90bbd: mov rsi, r15
    rsi = v14804;

    // 0x180b90bc7: shr rsi, 0x2a
    rsi = t28;

    // 0x180b90bce: adc esi, 0
    rsi = t29;

    // 0x180b90bd1: shl rsi, 0x2a
    rsi = t30;

    // 0x180b90bd5: or rsi, r13
    rsi = t31;

    // 0x180b90bdf: mov rbx, rsi
    rbx = v14870;

    // 0x180b90be2: sub rbx, r11
    rbx = t32;

    // 0x180b90bec: mov r13, r15
    r13 = v14804;

    // 0x180b90bef: sbb r13, r10
    r13 = t33;

    // 0x180b90bf6: sub rbx, rdi
    rbx = v14890;

    // 0x180b90bf9: sbb r13, rdx
    r13 = t34;

    // 0x180b90bfc: imul r13, r14
    r13 = v14938;

    // 0x180b90c00: imul rbx, r14
    rbx = v14930;

    // 0x180b90c04: add rax, rbx
    rax = t35;

    // 0x180b90c07: adc rcx, r13
    rcx = t36;

    // 0x180b90c0a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v14188;

    // 0x180b90c18: mov r15, r10
    r15 = v14749;

    // 0x180b90c1b: sbb r15, r10
    r15 = v14991;

    // 0x180b90c25: sub rsi, rdi
    rsi = v14972;

    // 0x180b90c28: sbb r15, rdx
    r15 = v14993;

    // 0x180b90c2b: sub rsi, rbx
    rsi = t37;

    // 0x180b90c2e: sbb r15, r13
    r15 = t38;

    // 0x180b90c39: add rsi, rax
    rsi = v14954;

    // 0x180b90c43: adc r15, rcx
    r15 = t39;

    // 0x180b90c4d: mov rax, qword ptr [r8]
    rax = v8588;

    // 0x180b90c57: mov rax, qword ptr [r8 + 0x78]
    rax = v8842;

    // 0x180b90c62: mov rax, qword ptr [r8 + 0x80]
    rax = v9106;

    // 0x180b90c70: mov rax, qword ptr [r8 + 0x120]
    rax = v2058;

    // 0x180b90c7e: mov rax, qword ptr [r8 + 0x148]
    rax = v9433;

    // 0x180b90c89: mov rax, qword ptr [r8 + 0x140]
    rax = v9425;

    // 0x180b90c94: mov rax, qword ptr [r8 + 0x178]
    rax = v2057;

    // 0x180b90c9b: mov rdx, qword ptr [r8 + 0x188]
    rdx = v9839;

    // 0x180b90ca9: mov rdx, qword ptr [r8 + 0x180]
    rdx = v9831;

    // 0x180b90cb7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11454;

    // 0x180b90cbe: mov rdx, qword ptr [rbp - 0x108]
    rdx = v12306;

    // 0x180b90cd3: mov rbx, r10
    rbx = v14749;

    // 0x180b90cd6: xor rbx, rdx
    rbx = v15211;

    // 0x180b90cdd: mov rax, rbx
    rax = v15222;

    // 0x180b90ce4: mov rdi, rbx
    rdi = v15222;

    // 0x180b90ce7: mov r15b, byte ptr [rbp - 0x88]
    r15 = t40;

    // 0x180b90cee: mov ecx, r15d
    rcx = t41;

    // 0x180b90cf9: mov rax, qword ptr [rbp - 0x170]
    rax = v12136;

    // 0x180b90d00: mov rcx, qword ptr [rbp - 0x140]
    rcx = v12287;

    // 0x180b90d07: mov rsi, qword ptr [rbp - 0x110]
    rsi = v12342;

    // 0x180b90d12: mov rax, qword ptr [rbp - 0xf0]
    rax = v12656;

    // 0x180b90d1c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v12867;

    // 0x180b90d37: mov rsi, r10
    rsi = v14749;

    // 0x180b90d3a: xor rsi, rdx
    rsi = v15296;

    // 0x180b90d41: mov rax, rsi
    rax = v15307;

    // 0x180b90d48: mov r9, rsi
    r9 = v15307;

    // 0x180b90d4b: mov ecx, r15d
    rcx = t42;

    // 0x180b90d5d: mov r11, r9
    r11 = v15348;

    // 0x180b90d6a: mov rsi, r10
    rsi = v14749;

    // 0x180b90d6d: xor rsi, rdx
    rsi = v15354;

    // 0x180b90d74: mov rax, rsi
    rax = v15365;

    // 0x180b90d7b: mov r9, rsi
    r9 = v15365;

    // 0x180b90d7e: mov ecx, r15d
    rcx = t43;

    // 0x180b90d86: shr r9, cl
    r9 = v15383;

    // 0x180b90dbb: mov rax, qword ptr [rbp - 0xe0]
    rax = v13024;

    // 0x180b90dc2: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v12994;

    // 0x180b90dc9: lea rsi, [rax + rsi]
    rsi = v15471;

    // 0x180b90dd9: mov r8, rcx
    r8 = v15484;

    // 0x180b90dea: mov r11, r10
    r11 = v14749;

    // 0x180b90ded: xor r11, r9
    r11 = v15499;

    // 0x180b90df4: mov rax, r11
    rax = v15510;

    // 0x180b90dfb: mov rbx, r11
    rbx = v15510;

    // 0x180b90dfe: mov ecx, r15d
    rcx = t44;

    // 0x180b90e09: mov rax, qword ptr [rbp - 0xe8]
    rax = v13057;

    // 0x180b90e48: mov r9, r10
    r9 = v14749;

    // 0x180b90e4b: xor r9, rsi
    r9 = v15605;

    // 0x180b90e52: mov rax, r9
    rax = v15616;

    // 0x180b90e59: mov r11, r9
    r11 = v15616;

    // 0x180b90e5c: mov ecx, r15d
    rcx = t45;

    // 0x180b90e85: mov rax, qword ptr [rbp - 0xd0]
    rax = v13583;

    // 0x180b90e8c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v13539;

    // 0x180b90eba: mov r13, r10
    r13 = v14749;

    // 0x180b90ebd: xor r10, r9
    r10 = v15725;

    // 0x180b90ec4: mov rax, r10
    rax = v15736;

    // 0x180b90ecb: mov rsi, r10
    rsi = v15736;

    // 0x180b90ece: mov r15b, byte ptr [rbp - 0x80]
    r15 = t46;

    // 0x180b90ed2: mov ecx, r15d
    rcx = t47;

    // 0x180b90edd: xor rsi, r10
    rsi = v15736;

    // 0x180b90eee: mov r10, r13
    r10 = v15727;

    // 0x180b90ef1: xor r10, r9
    r10 = v15783;

    // 0x180b90ef8: mov rax, r10
    rax = v15794;

    // 0x180b90eff: mov r11, r10
    r11 = v15794;

    // 0x180b90f02: mov ecx, r15d
    rcx = t48;

    // 0x180b90f0d: xor r11, r10
    r11 = v15794;

    // 0x180b90f22: mov rax, qword ptr [rbp - 0x40]
    rax = v10826;

    // 0x180b90f3b: sub r9, rdx
    r9 = v15878;

    // 0x180b90f40: mov rbx, qword ptr [rbp - 0x68]
    rbx = v10828;

    // 0x180b90f4a: imul r9, rcx
    r9 = v15880;

    // 0x180b90f7d: mov r11, r13
    r11 = v15727;

    // 0x180b90f80: xor r11, r10
    r11 = v15959;

    // 0x180b90f87: mov rax, r11
    rax = v15970;

    // 0x180b90f8e: mov r14, r11
    r14 = v15970;

    // 0x180b90f91: mov ecx, r15d
    rcx = t49;

    // 0x180b90fd2: mov r11, r13
    r11 = v15727;

    // 0x180b90fd5: mov r8, r13
    r8 = v15727;

    // 0x180b90fd8: xor r11, r10
    r11 = v16067;

    // 0x180b90fdf: mov rax, r11
    rax = v16080;

    // 0x180b90fe6: mov r14, r11
    r14 = v16080;

    // 0x180b90fe9: mov ecx, r15d
    rcx = t50;

    // 0x180b90ff4: mov rax, qword ptr [rbp - 0x100]
    rax = v13366;

    // 0x180b90ffb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v13560;

    // 0x180b9103b: xor r8, rdi
    r8 = v16181;

    // 0x180b91042: mov rax, r8
    rax = v16190;

    // 0x180b91049: mov r10, r8
    r10 = v16190;

    // 0x180b9104c: mov ecx, r15d
    rcx = t51;

    // 0x180b9105f: mov rbx, rax
    rbx = v16233;

    // 0x180b91077: add r9, rdx
    r9 = v15910;

    // 0x180b9107a: mov rax, r10
    rax = v16264;

    // 0x180b91097: mov r11, qword ptr [rbp - 0x90]
    r11 = v14804;

    // 0x180b9109e: mov r10, r11
    r10 = v16312;

    // 0x180b910a1: xor r10, r8
    r10 = t52;

    // 0x180b910a4: imul r10, r8
    r10 = t53;

    // 0x180b910a8: mov rsi, r10
    rsi = v16323;

    // 0x180b910ab: shr rsi, 0x3c
    rsi = t54;

    // 0x180b910af: mov r14, qword ptr [rbp - 0x40]
    r14 = v10826;

    // 0x180b910ba: mov rdx, r10
    rdx = v16323;

    // 0x180b910bf: shr rdx, cl
    rdx = t55;

    // 0x180b910c2: mov ecx, esi
    rcx = t56;

    // 0x180b910c4: shr rdx, cl
    rdx = t57;

    // 0x180b910cb: add r13, r9
    r13 = v16282;

    // 0x180b910ce: xor rdx, r10
    rdx = t58;

    // 0x180b910d1: imul rdx, r8
    rdx = t59;

    // 0x180b910df: mov r9, r11
    r9 = v16312;

    // 0x180b910e2: xor r9, r8
    r9 = t60;

    // 0x180b910e5: imul r9, r8
    r9 = t61;

    // 0x180b910e9: mov rsi, r9
    rsi = v16410;

    // 0x180b910ec: shr rsi, 0x3c
    rsi = t62;

    // 0x180b910f0: mov r10, r9
    r10 = v16410;

    // 0x180b910f5: shr r10, cl
    r10 = t63;

    // 0x180b910f8: mov ecx, esi
    rcx = t64;

    // 0x180b910fa: shr r10, cl
    r10 = t65;

    // 0x180b910fd: xor r10, r9
    r10 = t66;

    // 0x180b91100: imul r10, r8
    r10 = t67;

    // 0x180b91104: xor r10, rdx
    r10 = t68;

    // 0x180b91111: xor rcx, r10
    rcx = t69;

    // 0x180b91114: mov rdi, rcx
    rdi = v16464;

    // 0x180b91128: mov r9, r11
    r9 = v16312;

    // 0x180b9112b: xor r9, r8
    r9 = t70;

    // 0x180b9112e: imul r9, r8
    r9 = t71;

    // 0x180b91132: mov rsi, r9
    rsi = v16495;

    // 0x180b91135: shr rsi, 0x3c
    rsi = t72;

    // 0x180b91139: mov r10, r9
    r10 = v16495;

    // 0x180b9113e: shr r10, cl
    r10 = t73;

    // 0x180b91141: mov ecx, esi
    rcx = t74;

    // 0x180b91143: shr r10, cl
    r10 = t75;

    // 0x180b91146: xor r10, r9
    r10 = t76;

    // 0x180b91149: imul r10, r8
    r10 = t77;

    // 0x180b9114d: xor r10, rdx
    r10 = t78;

    // 0x180b9115a: xor rsi, r10
    rsi = t79;

    // 0x180b91167: mov r14, qword ptr [rbp - 0x48]
    r14 = v11417;

    // 0x180b91185: imul r8, rcx
    r8 = v16580;

    // 0x180b91189: mov rcx, rdi
    rcx = v16471;

    // 0x180b9118c: or rcx, rsi
    rcx = t80;

    // 0x180b9118f: sete bl
    rbx = t81;

    // 0x180b9119c: mov r10, r11
    r10 = v16312;

    // 0x180b9119f: mov r12, r11
    r12 = v16312;

    // 0x180b911a2: xor r10, r9
    r10 = t82;

    // 0x180b911a5: imul r10, r9
    r10 = t83;

    // 0x180b911a9: mov rsi, r10
    rsi = v16629;

    // 0x180b911ac: shr rsi, 0x3c
    rsi = t84;

    // 0x180b911b0: mov r11, r10
    r11 = v16629;

    // 0x180b911b5: shr r11, cl
    r11 = t85;

    // 0x180b911b8: mov ecx, esi
    rcx = t86;

    // 0x180b911ba: shr r11, cl
    r11 = t87;

    // 0x180b911bd: mov rcx, qword ptr [rbp - 0x128]
    rcx = v13722;

    // 0x180b911c4: mov rsi, qword ptr [rbp - 0x120]
    rsi = v13786;

    // 0x180b911cb: mov r15, qword ptr [rbp - 0x118]
    r15 = v13805;

    // 0x180b911d6: xor r11, r10
    r11 = t88;

    // 0x180b911d9: imul r11, r9
    r11 = t89;

    // 0x180b911dd: and bl, r14b
    rbx = t90;

    // 0x180b911e0: xor r11, rdx
    r11 = t91;

    // 0x180b911ef: xor rsi, r11
    rsi = t92;

    // 0x180b911f9: sete cl
    rcx = t93;

    // 0x180b911fc: mov r9, rcx
    r9 = v16732;

    // 0x180b91209: mov r11, r12
    r11 = v16620;

    // 0x180b9120c: xor r11, r10
    r11 = t94;

    // 0x180b9120f: imul r11, r10
    r11 = t95;

    // 0x180b91213: mov rsi, r11
    rsi = v16747;

    // 0x180b91216: shr rsi, 0x3c
    rsi = t96;

    // 0x180b9121a: mov r12, r11
    r12 = v16747;

    // 0x180b9121f: shr r12, cl
    r12 = t97;

    // 0x180b91222: mov ecx, esi
    rcx = t98;

    // 0x180b91224: shr r12, cl
    r12 = t99;

    // 0x180b91227: movzx eax, bl
    rax = t100;

    // 0x180b9122a: and r9d, eax
    r9 = t101;

    // 0x180b91231: xor r12, r11
    r12 = t102;

    // 0x180b91234: imul r12, r10
    r12 = t103;

    // 0x180b91238: xor r12, rdx
    r12 = t104;

    // 0x180b9123b: sub r12, r13
    r12 = t105;

    // 0x180b91245: mov r15, r8
    r15 = v16601;

    // 0x180b9124f: sub r12, r8
    r12 = t106;

    // 0x180b9125c: add r8, r12
    r8 = t107;

    // 0x180b91269: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13598;

    // 0x180b91270: mov r11, rsi
    r11 = v16874;

    // 0x180b91273: xor r11, r10
    r11 = v16872;

    // 0x180b9127a: mov rax, r11
    rax = v16885;

    // 0x180b91281: mov rdx, r11
    rdx = v16885;

    // 0x180b9128e: shr rdx, cl
    rdx = v16898;

    // 0x180b912a3: mov rbx, rsi
    rbx = v16874;

    // 0x180b912a6: xor rbx, r11
    rbx = v16927;

    // 0x180b912ad: mov rax, rbx
    rax = v16938;

    // 0x180b912b4: mov r12, rbx
    r12 = v16938;

    // 0x180b912ba: shr r12, cl
    r12 = v16951;

    // 0x180b912cd: imul r8, r9
    r8 = t108;

    // 0x180b912d1: mov rax, qword ptr [rbp - 0x40]
    rax = v10826;

    // 0x180b912d5: mov r9, qword ptr [rbp - 0x70]
    r9 = v11503;

    // 0x180b912dc: lea r11, [r15 + r8]
    r11 = t109;

    // 0x180b912e0: add r11, r13
    r11 = t110;

    // 0x180b912ed: sub r13, r11
    r13 = t111;

    // 0x180b91326: mov rbx, rsi
    rbx = v16874;

    // 0x180b91329: xor rbx, r10
    rbx = v17073;

    // 0x180b91330: mov rax, rbx
    rax = v17084;

    // 0x180b91337: mov r12, rbx
    r12 = v17084;

    // 0x180b9133d: shr r12, cl
    r12 = v17097;

    // 0x180b91378: mov rax, rsi
    rax = v16874;

    // 0x180b9137b: xor rax, r10
    rax = v17170;

    // 0x180b91382: mov r9, rax
    r9 = v17181;

    // 0x180b91389: mov r12, rax
    r12 = v17181;

    // 0x180b9138f: shr r12, cl
    r12 = v17194;

    // 0x180b91398: mov rcx, qword ptr [rbp - 0x160]
    rcx = v14133;

    // 0x180b9139f: mov r9, qword ptr [rbp - 0x138]
    r9 = v14361;

    // 0x180b913a6: mov r15, qword ptr [rbp - 0x130]
    r15 = v14389;

    // 0x180b913e0: xor rsi, r9
    rsi = v17277;

    // 0x180b913e7: mov rax, rsi
    rax = v17286;

    // 0x180b913ee: mov r12, rsi
    r12 = v17286;

    // 0x180b913f4: shr r12, cl
    r12 = v17299;

    // 0x180b91403: mov rcx, rax
    rcx = v17328;

    // 0x180b9141e: sub r12, r8
    r12 = t112;

    // 0x180b91421: sub r12, r13
    r12 = v17371;

    // 0x180b9142e: add rax, r12
    rax = t113;

    // 0x180b91431: add r11, qword ptr [rbp - 0xa8]
    r11 = t114;

    // 0x180b91438: add r11, r13
    r11 = v17397;

    // 0x180b91445: add rdx, r11
    rdx = t115;

    // 0x180b91453: add rdx, rax
    rdx = v17415;

    // 0x180b9145d: mov rax, qword ptr [rbp - 0x118]
    rax = v16714;

    // 0x180b91464: or rax, qword ptr [rbp - 0x1d0]
    rax = t116;

    // 0x180b9146b: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v15103;

    // 0x180b91472: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v15129;

    // 0x180b91479: sub rdi, rsi
    rdi = t117;

    // 0x180b9147c: or rcx, qword ptr [rbp - 0xa0]
    rcx = v17021;

    // 0x180b91483: mov r15, rcx
    r15 = v17478;

    // 0x180b91486: or rax, qword ptr [rbp - 0xc0]
    rax = t118;

    // 0x180b9148d: setne al
    rax = t119;

    // 0x180b91499: mov r9, qword ptr [rbp - 0x10]
    r9 = v15892;

    // 0x180b914aa: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v16038;

    // 0x180b914b8: mov r14, qword ptr [rbp - 0x240]
    r14 = v11387;

    // 0x180b914c2: or cl, al
    rcx = t120;

    // 0x180b914cb: mov rax, qword ptr [rbp - 0x158]
    rax = v14487;

    // 0x180b914d2: mov rdx, qword ptr [rbp - 0x150]
    rdx = v14513;

    // 0x180b914d9: lea rax, [rdx + rax]
    rax = v17552;

    // 0x180b914f7: mov r10, qword ptr [rbp - 0x88]
    r10 = v16588;

    // 0x180b91501: movzx r11d, cl
    r11 = t121;

    // 0x180b91505: and r11d, eax
    r11 = t122;

    // 0x180b91508: or r11, r15
    r11 = v17603;

    // 0x180b9150b: imul r11, rdi
    r11 = t123;

    // 0x180b9150f: add r11, rsi
    r11 = t124;

    // 0x180b9151c: mov r12, qword ptr [rbp - 0x40]
    r12 = v10826;

    // 0x180b91523: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v15116;

    // 0x180b9152a: sub rsi, rcx
    rsi = t125;

    // 0x180b91537: add rax, rsi
    rax = t126;

    // 0x180b9153a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15841;

    // 0x180b9154f: add rcx, rdi
    rcx = v17633;

    // 0x180b91562: imul rsi, r9
    rsi = v17693;

    // 0x180b91566: add rdi, rsi
    rdi = v17701;

    // 0x180b91569: sub rax, rdi
    rax = t127;

    // 0x180b9156c: mov rdi, rax
    rdi = v17713;

    // 0x180b91587: sub r9, rdi
    r9 = v17744;

    // 0x180b91597: imul r8, r10
    r8 = v17762;

    // 0x180b9159b: sub rax, rdi
    rax = v17713;

    // 0x180b9159e: sub rax, r8
    rax = t128;

    // 0x180b915a1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v16786;

    // 0x180b915a5: imul rax, rdx
    rax = t129;

    // 0x180b915bc: sub r9, rdi
    r9 = v17813;

    // 0x180b915c2: sub r9, rax
    r9 = t130;

    // 0x180b915cf: add rbx, r9
    rbx = t131;

    // 0x180b915d5: add rsi, rdi
    rsi = v17855;

    // 0x180b915db: add rsi, rax
    rsi = t132;

    // 0x180b915e8: add rax, rsi
    rax = t133;

    // 0x180b915f6: add rax, rbx
    rax = v17889;

    // 0x180b91613: or r9, r14
    r9 = v17534;

    // 0x180b91616: mov rax, qword ptr [rbp - 0x90]
    rax = v14804;

    // 0x180b9161d: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v14870;

    // 0x180b91624: sub rax, rcx
    rax = t134;

    // 0x180b91627: or r9, r15
    r9 = v17485;

    // 0x180b9162a: or r9, rdx
    r9 = v17790;

    // 0x180b9162d: imul r9, rax
    r9 = t135;

    // 0x180b91631: add r9, rcx
    r9 = t136;

    // 0x180b91643: mov rdi, qword ptr [rbp - 0x18]
    rdi = v15484;

    // 0x180b9164d: mov rax, qword ptr [rbp - 0x60]
    rax = v13694;

    // 0x180b91651: mov r10, qword ptr [rbp - 0x28]
    r10 = v15155;

    // 0x180b91658: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v13598;

    // 0x180b9165f: mov r8, qword ptr [rbp - 0x30]
    r8 = v15142;

    // 0x180b9166e: mov rsi, rdi
    rsi = v18009;

    // 0x180b91679: mov r14, rdi
    r14 = v18059;

    // 0x180b9167c: add r14, rax
    r14 = v18027;

    // 0x180b9167f: mov r13, rsi
    r13 = v18055;

    // 0x180b91685: mov rdx, rdi
    rdx = v18059;

    // 0x180b91690: sbb rcx, rsi
    rcx = v18093;

    // 0x180b91693: mov rax, qword ptr [rbp - 0x208]
    rax = v14730;

    // 0x180b9169a: sub rax, rdi
    rax = v18103;

    // 0x180b9169d: mov rdi, qword ptr [rbp - 0x210]
    rdi = v14753;

    // 0x180b916a4: sbb rdi, rsi
    rdi = v18113;

    // 0x180b916aa: mov rsi, qword ptr [rbp - 0x10]
    rsi = v15892;

    // 0x180b916b6: add r14, rax
    r14 = v18065;

    // 0x180b916b9: mov rsi, rax
    rsi = v18131;

    // 0x180b916bf: mov rax, qword ptr [rbp - 0x238]
    rax = v14557;

    // 0x180b916c6: mov rbx, qword ptr [rbp - 0x150]
    rbx = v17556;

    // 0x180b916e6: sub rdx, rsi
    rdx = v18085;

    // 0x180b916e9: sbb rcx, rdi
    rcx = v18095;

    // 0x180b916ec: movsd xmm0, qword ptr [rbp - 0x1f8]
    zmm0 = t137;

    // 0x180b916f4: mov rax, r10
    rax = v18031;

    // 0x180b916f7: add rax, rdx
    rax = v18220;

    // 0x180b916fe: mov r10, r8
    r10 = v18043;

    // 0x180b91701: adc r10, rcx
    r10 = v18241;

    // 0x180b91708: movsd xmm1, qword ptr [rbp - 0x200]
    zmm1 = t138;

    // 0x180b91718: mov r8, rax
    r8 = v18222;

    // 0x180b9171f: add r14, r8
    r14 = v18135;

    // 0x180b91725: movlhps xmm1, xmm0
    zmm1 = t139;

    // 0x180b91728: mov rbx, qword ptr [rbp - 0x48]
    rbx = v11417;

    // 0x180b9172f: mov rdi, r8
    rdi = v18282;

    // 0x180b9173a: sbb rsi, r10
    rsi = v18324;

    // 0x180b91747: mov rax, qword ptr [rbp - 0x228]
    rax = v14707;

    // 0x180b91753: mov r12, qword ptr [rbp - 0x218]
    r12 = v14890;

    // 0x180b9175a: add r12, rdx
    r12 = v18357;

    // 0x180b9175d: mov r15, qword ptr [rbp - 0x38]
    r15 = v14911;

    // 0x180b91761: adc r15, rcx
    r15 = t140;

    // 0x180b91764: sub r12, r8
    r12 = v18359;

    // 0x180b91767: sbb r15, r10
    r15 = t141;

    // 0x180b9176e: imul r15, rbx
    r15 = v18385;

    // 0x180b91776: imul r12, rbx
    r12 = v18377;

    // 0x180b9177a: add r14, r12
    r14 = t142;

    // 0x180b9177d: adc r13, r15
    r13 = t143;

    // 0x180b91780: mov rax, qword ptr [rbp - 0x188]
    rax = v10222;

    // 0x180b91787: mov rbx, qword ptr [rbp - 0x98]
    rbx = v17438;

    // 0x180b91791: sub rdi, r12
    rdi = t144;

    // 0x180b91794: sbb rsi, r15
    rsi = t145;

    // 0x180b9179b: add rdi, qword ptr [rbp - 0x28]
    rdi = t146;

    // 0x180b9179f: adc rsi, qword ptr [rbp - 0x30]
    rsi = t147;

    // 0x180b917a3: mov r11, qword ptr [rbp - 0x148]
    r11 = v17912;

    // 0x180b917b1: mov r11, qword ptr [rbp - 0x80]
    r11 = v16786;

    // 0x180b917b5: imul rsi, r11
    rsi = t148;

    // 0x180b917b9: imul rdi, r11
    rdi = t149;

    // 0x180b917bd: add r14, rdi
    r14 = t150;

    // 0x180b917c0: adc r13, rsi
    r13 = t151;

    // 0x180b917c3: mov r11, qword ptr [rbp - 0x70]
    r11 = v11503;

    // 0x180b917ec: add rdx, qword ptr [rbp - 0x168]
    rdx = v14972;

    // 0x180b91801: sub rdx, r8
    rdx = v18579;

    // 0x180b91804: sbb rcx, r10
    rcx = v18587;

    // 0x180b91807: sub rdx, r12
    rdx = t144;

    // 0x180b9180a: sbb rcx, qword ptr [rbp - 0x38]
    rcx = t152;

    // 0x180b9180e: sub rdx, rdi
    rdx = t153;

    // 0x180b91811: sbb rcx, rsi
    rcx = t154;

    // 0x180b9181c: add rdx, r14
    rdx = v18520;

    // 0x180b9181f: adc rcx, r13
    rcx = t155;

    // 0x180b91830: mov r12, rax
    r12 = v18439;

    // 0x180b91833: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13598;

    // 0x180b9183a: mov rax, rsi
    rax = v18702;

    // 0x180b9183d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13694;

    // 0x180b91844: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15841;

    // 0x180b9184c: add rdx, rcx
    rdx = v18706;

    // 0x180b9184f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v14053;

    // 0x180b9185e: add rcx, r14
    rcx = v18740;

    // 0x180b91861: sub rax, rcx
    rax = v18708;

    // 0x180b91864: mov rcx, qword ptr [rbp - 0x58]
    rcx = v16233;

    // 0x180b91868: or rcx, qword ptr [rbp - 0x88]
    rcx = v16588;

    // 0x180b9186f: mov r10, qword ptr [rbp - 0x80]
    r10 = v16786;

    // 0x180b91873: or rcx, r10
    rcx = t156;

    // 0x180b91876: imul rax, rcx
    rax = t157;

    // 0x180b9187a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v14188;

    // 0x180b91881: sub rcx, r14
    rcx = v18784;

    // 0x180b91884: sub rcx, rax
    rcx = t158;

    // 0x180b9188f: add r14, rdx
    r14 = v18722;

    // 0x180b91892: add r14, rax
    r14 = t159;

    // 0x180b91895: add r14, rcx
    r14 = v18820;

    // 0x180b91898: mov r9, qword ptr [rbp - 0x178]
    r9 = v15183;

    // 0x180b9189f: mov rcx, rsi
    rcx = v18702;

    // 0x180b918a2: sub r9, rsi
    r9 = v18836;

    // 0x180b918ab: mov r13, qword ptr [rbp - 0x180]
    r13 = v15170;

    // 0x180b918b2: sbb r13, r11
    r13 = v18850;

    // 0x180b918b5: mov rax, qword ptr [rbp - 0x158]
    rax = v17931;

    // 0x180b918c8: mov rdi, rsi
    rdi = v18878;

    // 0x180b918d3: mov rax, rsi
    rax = v18891;

    // 0x180b918d6: add rax, rcx
    rax = v18838;

    // 0x180b918d9: mov rdx, rcx
    rdx = v18838;

    // 0x180b918dc: mov rcx, rdi
    rcx = v18887;

    // 0x180b918e2: mov rbx, qword ptr [rbp - 0x90]
    rbx = v14804;

    // 0x180b918e9: sub rbx, rdx
    rbx = v18917;

    // 0x180b918f2: sbb r8, r8
    r8 = t160;

    // 0x180b918f5: mov rdx, rsi
    rdx = v18891;

    // 0x180b918fb: sbb r11, rdi
    r11 = v18848;

    // 0x180b918fe: sub rbx, rsi
    rbx = v18919;

    // 0x180b91901: sbb r8, rdi
    r8 = t161;

    // 0x180b91904: mov rsi, qword ptr [rbp - 0x48]
    rsi = v18307;

    // 0x180b91908: imul r8, rsi
    r8 = v18963;

    // 0x180b9190c: imul rbx, rsi
    rbx = v18955;

    // 0x180b91910: add rax, rbx
    rax = v18977;

    // 0x180b91913: adc rcx, r8
    rcx = t162;

    // 0x180b9191e: sub rdx, rbx
    rdx = t163;

    // 0x180b91921: mov rsi, r11
    rsi = v18947;

    // 0x180b91924: sbb rsi, r8
    rsi = t164;

    // 0x180b91927: mov r8, r9
    r8 = v18840;

    // 0x180b9192a: add r8, rdx
    r8 = v19008;

    // 0x180b9192d: mov rdi, r13
    rdi = v18852;

    // 0x180b91930: adc rdi, rsi
    rdi = t165;

    // 0x180b91933: imul rdi, r10
    rdi = t166;

    // 0x180b91937: imul r8, r10
    r8 = t167;

    // 0x180b9193b: add rax, r8
    rax = t168;

    // 0x180b9193e: adc rcx, rdi
    rcx = t169;

    // 0x180b91941: sub rdx, r8
    rdx = t170;

    // 0x180b91944: sbb rsi, rdi
    rsi = t171;

    // 0x180b9194f: add rdx, rax
    rdx = v19054;

    // 0x180b91952: adc rsi, rcx
    rsi = t172;

    // 0x180b91965: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v15090;

    // 0x180b9196c: mov rcx, qword ptr [rbp - 0x170]
    rcx = v15410;

    // 0x180b91983: mov rsi, rcx
    rsi = v19136;

    // 0x180b91993: mov rdi, qword ptr [rbp - 0x58]
    rdi = v16233;

    // 0x180b9199b: add rcx, rax
    rcx = v19158;

    // 0x180b919cc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15841;

    // 0x180b919ec: add rcx, rdx
    rcx = v19234;

    // 0x180b919ef: imul rcx, qword ptr [rbp - 0x10]
    rcx = v19236;

    // 0x180b91a08: sub rdx, rsi
    rdx = v19248;

    // 0x180b91a18: imul rdi, qword ptr [rbp - 0x88]
    rdi = v19280;

    // 0x180b91a30: imul r8, r10
    r8 = t173;

    // 0x180b91a34: sub rdx, r8
    rdx = t174;

    // 0x180b91a41: add r9, rdx
    r9 = t175;

    // 0x180b91a4c: sub rdx, r9
    rdx = v19314;

    // 0x180b91a59: add r10, rdx
    r10 = t176;

    // 0x180b91a64: add rax, qword ptr [rbp - 0x1b8]
    rax = v12242;

    // 0x180b91a6e: add rax, rsi
    rax = v19366;

    // 0x180b91a74: add rax, r8
    rax = t177;

    // 0x180b91a77: add rax, r9
    rax = v19390;

    // 0x180b91a7a: add rax, r10
    rax = v19398;

    // 0x180b91a87: add rcx, rax
    rcx = t178;

    // 0x180b91a8a: add rcx, qword ptr [rbp - 0x98]
    rcx = t179;

    // 0x180b91a98: pop rbp
    rbp = v10232;

    // 0x1804037c2: mov rsp, r12
    rsp = v18700;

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
    rcx = v17621;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18497;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v17988;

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
    zmm1 = t180;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v18828;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t181;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v19474;

    // 0x180185aa0: mov rbx, rcx
    rbx = v19472;

    // 0x180185aad: mov rdx, rcx
    rdx = v19472;

    // 0x180185ab0: imul rdx, rax
    rdx = t182;

    // 0x180185ab4: mov r15, rdx
    r15 = v19626;

    // 0x180185ab7: shr r15, 0x20
    r15 = t183;

    // 0x180185abb: mov rcx, rdx
    rcx = v19626;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t184;

    // 0x180185ac2: shr r15, cl
    r15 = t185;

    // 0x180185ac5: xor r15, rdx
    r15 = t186;

    // 0x180185ac8: imul r15, rax
    r15 = t187;

    // 0x180185acc: xor r15, rbx
    r15 = t188;

    // 0x180185ad9: imul rax, r15
    rax = t189;

    // 0x180185ae4: neg rax
    rax = t190;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t191;

    // 0x180185b00: neg rax
    rax = t192;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t193;

    // 0x180185b1c: neg rax
    rax = t194;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t195;

    // 0x180185b38: neg rax
    rax = t196;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t197;

    // 0x180185b57: xor r8, rbx
    r8 = t198;

    // 0x180185b5a: xor r8, rax
    r8 = t199;

    // 0x180185b67: imul rax, r15
    rax = t200;

    // 0x180185b72: sub r9, rax
    r9 = t201;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee7f = t209;
    *(uint8_t*)0x7fff001fee7e = t210;
    *(uint8_t*)0x7fff001fee7d = t211;
    *(uint8_t*)0x7fff001fee7c = t212;
    *(uint8_t*)0x7fff001fee7b = t213;
    *(uint8_t*)0x7fff001fee7a = t214;
    *(uint8_t*)0x7fff001fee79 = t215;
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
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001feebf = t223;
    *(uint8_t*)0x7fff001feebe = t224;
    *(uint8_t*)0x7fff001feebd = t225;
    *(uint8_t*)0x7fff001feebc = t226;
    *(uint8_t*)0x7fff001feebb = t227;
    *(uint8_t*)0x7fff001feeba = t228;
    *(uint8_t*)0x7fff001feeb9 = t229;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t230;
    *(uint8_t*)0x7fff001feec6 = t231;
    *(uint8_t*)0x7fff001feec5 = t232;
    *(uint8_t*)0x7fff001feec4 = t233;
    *(uint8_t*)0x7fff001feec3 = t234;
    *(uint8_t*)0x7fff001feec2 = t235;
    *(uint8_t*)0x7fff001feec1 = t236;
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
    *(uint8_t*)0x7fff001feee7 = t237;
    *(uint8_t*)0x7fff001feee6 = t238;
    *(uint8_t*)0x7fff001feee5 = t239;
    *(uint8_t*)0x7fff001feee4 = t240;
    *(uint8_t*)0x7fff001feee3 = t241;
    *(uint8_t*)0x7fff001feee2 = t242;
    *(uint8_t*)0x7fff001feee1 = t243;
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
    *(uint8_t*)0x7fff001feeff = t244;
    *(uint8_t*)0x7fff001feefe = t245;
    *(uint8_t*)0x7fff001feefd = t246;
    *(uint8_t*)0x7fff001feefc = t247;
    *(uint8_t*)0x7fff001feefb = t248;
    *(uint8_t*)0x7fff001feefa = t249;
    *(uint8_t*)0x7fff001feef9 = t250;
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
    *(uint8_t*)0x7fff001fef0f = t251;
    *(uint8_t*)0x7fff001fef0e = t252;
    *(uint8_t*)0x7fff001fef0d = t253;
    *(uint8_t*)0x7fff001fef0c = t254;
    *(uint8_t*)0x7fff001fef0b = t255;
    *(uint8_t*)0x7fff001fef0a = t256;
    *(uint8_t*)0x7fff001fef09 = t257;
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
    *(uint8_t*)0x7fff001fef37 = t258;
    *(uint8_t*)0x7fff001fef36 = t259;
    *(uint8_t*)0x7fff001fef35 = t260;
    *(uint8_t*)0x7fff001fef34 = t261;
    *(uint8_t*)0x7fff001fef33 = t262;
    *(uint8_t*)0x7fff001fef32 = t263;
    *(uint8_t*)0x7fff001fef31 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef7f = t272;
    *(uint8_t*)0x7fff001fef7e = t273;
    *(uint8_t*)0x7fff001fef7d = t274;
    *(uint8_t*)0x7fff001fef7c = t275;
    *(uint8_t*)0x7fff001fef7b = t276;
    *(uint8_t*)0x7fff001fef7a = t277;
    *(uint8_t*)0x7fff001fef79 = t278;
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
    *(uint8_t*)0x7fff001fefbf = t279;
    *(uint8_t*)0x7fff001fefbe = t280;
    *(uint8_t*)0x7fff001fefbd = t281;
    *(uint8_t*)0x7fff001fefbc = t282;
    *(uint8_t*)0x7fff001fefbb = t283;
    *(uint8_t*)0x7fff001fefba = t284;
    *(uint8_t*)0x7fff001fefb9 = t285;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b01dd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a591d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a592e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c667b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c667cc: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180c667df: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180c667ef: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2836;

    // 0x180c667fc: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180c667ff: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180c66818: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2915;

    // 0x180c6681c: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6694a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x31af7b8acdd480c5;

    // 0x180c66957: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3296;

    // 0x180c66962: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3318;

    // 0x180c66970: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5d75dcba56312b07;

    // 0x180c66987: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5d75dcba56312b08;

    // 0x180c6699e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3374;

    // 0x180c669b3: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3405;

    // 0x180c669b7: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3396;

    // 0x180c66a7c: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3520;

    // 0x180c66aa1: mov dword ptr [rbp - 0x10c], ecx
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x180c66ae4: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66aff: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3803;

    // 0x180c66b0d: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3368;

    // 0x180c66b21: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfbec4d7eaff5990a;

    // 0x180c66b27: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3875;

    // 0x180c66b49: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2991;

    // 0x180c66b5b: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3932;

    // 0x180c66b69: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3953;

    // 0x180c66b78: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3974;

    // 0x180c66b91: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4007;

    // 0x180c66ba2: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4030;

    // 0x180c66bb6: cmp r14, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66c2e: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4212;

    // 0x180c66c4f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1d5a0df591a00b3a;

    // 0x180c66c63: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4028;

    // 0x180c66c99: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v4344;

    // 0x180c66ca4: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4357;

    // 0x180c66cac: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t286;
    *(uint8_t*)0x7fff001fecc6 = t287;
    *(uint8_t*)0x7fff001fecc5 = t288;
    *(uint8_t*)0x7fff001fecc4 = t289;
    *(uint8_t*)0x7fff001fecc3 = t290;
    *(uint8_t*)0x7fff001fecc2 = t291;
    *(uint8_t*)0x7fff001fecc1 = t292;
    *(uint64_t*)0x7fff001fecc0 = v4370;

    // 0x180c66cba: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t293;
    *(uint8_t*)0x7fff001fecbe = t294;
    *(uint8_t*)0x7fff001fecbd = t295;
    *(uint8_t*)0x7fff001fecbc = t296;
    *(uint8_t*)0x7fff001fecbb = t297;
    *(uint8_t*)0x7fff001fecba = t298;
    *(uint8_t*)0x7fff001fecb9 = t299;
    *(uint64_t*)0x7fff001fecb8 = v4383;

    // 0x180c66cc8: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t300;
    *(uint8_t*)0x7fff001fecb6 = t301;
    *(uint8_t*)0x7fff001fecb5 = t302;
    *(uint8_t*)0x7fff001fecb4 = t303;
    *(uint8_t*)0x7fff001fecb3 = t304;
    *(uint8_t*)0x7fff001fecb2 = t305;
    *(uint8_t*)0x7fff001fecb1 = t306;
    *(uint64_t*)0x7fff001fecb0 = v4396;

    // 0x180c66cd6: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t307;
    *(uint8_t*)0x7fff001fecce = t308;
    *(uint8_t*)0x7fff001feccd = t309;
    *(uint8_t*)0x7fff001feccc = t310;
    *(uint8_t*)0x7fff001feccb = t311;
    *(uint8_t*)0x7fff001fecca = t312;
    *(uint8_t*)0x7fff001fecc9 = t313;
    *(uint64_t*)0x7fff001fecc8 = v4409;

    // 0x180c66ce4: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4422;

    // 0x180c66cf2: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v4435;

    // 0x180c66d07: mov qword ptr [rbp - 0x1a8], r11
    *(uint64_t*)0x7fff001fec88 = v4450;

    // 0x180c66d15: mov qword ptr [rbp - 0x1a0], r11
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4463;

    // 0x180c66d1c: mov qword ptr [r15 + rcx], rsi
    *(uint8_t*)0x7fff001fedb7 = t314;
    *(uint8_t*)0x7fff001fedb6 = t315;
    *(uint8_t*)0x7fff001fedb5 = t316;
    *(uint8_t*)0x7fff001fedb4 = t317;
    *(uint8_t*)0x7fff001fedb3 = t318;
    *(uint8_t*)0x7fff001fedb2 = t319;
    *(uint8_t*)0x7fff001fedb1 = t320;
    *(uint64_t*)0x7fff001fedb0 = v4448;

    // 0x180c66d44: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xea1fc9affa517352;

    // 0x180c66d76: mov dword ptr [rbp - 0x104], r8d
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180c66d91: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa336ac9e94d1cd2;

    // 0x180c66d9c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4616;

    // 0x180c66da8: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4631;

    // 0x180c66e44: cmp eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x18;

    // 0x180c66e5e: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66e72: mov qword ptr [r9 + rsi], rdx
    *(uint64_t*)0x7fff001fedb0 = v4789;

    // 0x180c66eb3: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66f28: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66f3b: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66f85: cmp rcx, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = v5236;

    // 0x180c66ffa: cmp edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180c6700d: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67041: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v5519;

    // 0x180c67055: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6707f: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5513;

    // 0x180c67089: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5626;

    // 0x180c670cf: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v5708;

    // 0x180c670f7: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v5750;

    // 0x180c67133: mov qword ptr [r8 + rax], rdx
    *(uint64_t*)0x7fff001fedb0 = v5824;

    // 0x180c67144: cmp ecx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6715d: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c671a5: cmp rcx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67213: mov word ptr [rcx + rax], dx
    *(uint16_t*)0x7fff001fedb0 = 0x1;

    // 0x180c67222: cmp rax, r15
    *(bytes<0>*)<sym> = v6154;

    // 0x180c67257: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6238;

    // 0x180c6728c: cmp r9, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6729c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6320;

    // 0x180c672b9: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6367;

    // 0x180c672d1: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6402;

    // 0x180c672dc: cmp r9, r15
    *(bytes<0>*)<sym> = v6419;

    // 0x180c6732c: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v6273;

    // 0x180c67338: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v6281;

    // 0x180c67363: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v6600;

    // 0x180c6736d: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v6619;

    // 0x180c6738e: cmp rax, 0x58
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6739d: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6693;

    // 0x180c673ac: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v6721;

    // 0x180c673eb: mov qword ptr [rbp - 0x140], r14
    *(uint64_t*)0x7fff001fecf0 = v6798;

    // 0x180c674bc: mov dword ptr [rbp - 0xfc], ecx
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x180c674c5: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v7047;

    // 0x180c67533: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9d5c153a08fffb94;

    // 0x180c6756b: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7249;

    // 0x180c67580: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v7278;

    // 0x180c67596: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7306;

    // 0x180c67623: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7476;

    // 0x180c6763a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6756767a8c5aa2c2;

    // 0x180c67643: mov dword ptr [rbp - 0x34], ecx
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x180c6768a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1682ce3636ce21c2;

    // 0x180c67693: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v7621;

    // 0x180c676d6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xad40bbd1a4b1fb3c;

    // 0x180c676f2: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7728;

    // 0x180c6772e: mov qword ptr [rbp - 0x138], r14
    *(uint64_t*)0x7fff001fecf8 = v7810;

    // 0x180c677ca: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7986;

    // 0x180c677e2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x636dfcbc8b3c89a1;

    // 0x180c677fc: mov dword ptr [rbp - 0xa8], r14d
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180c6783a: movups xmmword ptr [rcx + rdi], xmm0
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x180c67854: cmp r11, rax
    *(bytes<0>*)<sym> = 0xddf87eaa753589b3;

    // 0x180c6785d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8144;

    // 0x180c678a8: mov dword ptr [rcx + rax], esi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180c678cb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdf7748d45d606e28;

    // 0x180c678d2: mov dword ptr [rbp - 0x28], r10d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180c67914: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v8345;

    // 0x180c67985: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8483;

    // 0x180c679cb: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v8580;

    // 0x180c679ff: cmp rax, 0x60
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67a72: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v8569;

    // 0x180c67a7c: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v8820;

    // 0x180c67a8e: mov qword ptr [rdx], r11
    *(uint64_t*)0x7fff001fee40 = v8588;

    // 0x180c67a91: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t321;
    *(uint8_t*)0x7fff001feebe = t322;
    *(uint8_t*)0x7fff001feebd = t323;
    *(uint8_t*)0x7fff001feebc = t324;
    *(uint8_t*)0x7fff001feebb = t325;
    *(uint8_t*)0x7fff001feeba = t326;
    *(uint8_t*)0x7fff001feeb9 = t327;
    *(uint64_t*)0x7fff001feeb8 = v8842;

    // 0x180c67b05: cmp r8, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67b58: mov qword ptr [r8 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t328;
    *(uint8_t*)0x7fff001feec6 = t329;
    *(uint8_t*)0x7fff001feec5 = t330;
    *(uint8_t*)0x7fff001feec4 = t331;
    *(uint8_t*)0x7fff001feec3 = t332;
    *(uint8_t*)0x7fff001feec2 = t333;
    *(uint8_t*)0x7fff001feec1 = t334;
    *(uint64_t*)0x7fff001feec0 = v9106;

    // 0x180c67b8a: mov qword ptr [r8 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t335;
    *(uint8_t*)0x7fff001feefe = t336;
    *(uint8_t*)0x7fff001feefd = t337;
    *(uint8_t*)0x7fff001feefc = t338;
    *(uint8_t*)0x7fff001feefb = t339;
    *(uint8_t*)0x7fff001feefa = t340;
    *(uint8_t*)0x7fff001feef9 = t341;
    *(uint64_t*)0x7fff001feef8 = v9175;

    // 0x180c67bd8: mov qword ptr [rbp - 0xf8], r15
    *(uint64_t*)0x7fff001fed38 = v9259;

    // 0x180c67c0e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9329;

    // 0x180c67c20: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v9354;

    // 0x180c67d08: mov qword ptr [r10 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v9433;

    // 0x180c67d24: mov qword ptr [r10 + 0x140], r15
    *(uint64_t*)0x7fff001fef80 = v9425;

    // 0x180c67d31: mov qword ptr [r10 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v9601;

    // 0x180c67d7d: mov qword ptr [r10 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9839;

    // 0x180c67d84: mov qword ptr [r10 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9831;

    // 0x180c67e0e: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9991;

    // 0x180b8fdfc: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v10232;

    // 0x180b8fe0f: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v10222;

    // 0x180b8fe22: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180b8fe35: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v10305;

    // 0x180b8fe3f: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180b8fe45: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x8;

    // 0x180b8fe5f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10384;

    // 0x180b8fe63: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8ff96: cmp r14, rax
    *(bytes<0>*)<sym> = 0x60747ff49188c81a;

    // 0x180b8ffa3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10765;

    // 0x180b8ffb8: cmp r12, rax
    *(bytes<0>*)<sym> = 0x64f92d0a5cac5719;

    // 0x180b8ffbb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180b8ffcc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x64f92d0a5cac571a;

    // 0x180b8ffd6: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v10828;

    // 0x180b8ffe3: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x180b8fff8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10868;

    // 0x180b8fffe: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180b90006: cmp r15d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90021: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10941;

    // 0x180b90025: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90146: cmp r12, rax
    *(bytes<0>*)<sym> = 0xee3abbec1ce7685b;

    // 0x180b90153: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11318;

    // 0x180b9017b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x24f05385d5561c17;

    // 0x180b90181: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11387;

    // 0x180b90194: cmp r9, rax
    *(bytes<0>*)<sym> = 0x24f05385d5561c18;

    // 0x180b9019a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v11417;

    // 0x180b901b6: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v11454;

    // 0x180b901c9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdc35496d6d471674;

    // 0x180b901cf: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xae;
    *(uint8_t*)0x7fff001fedf6 = 0xe0;
    *(uint8_t*)0x7fff001fedf5 = 0xb4;
    *(uint8_t*)0x7fff001fedf4 = 0x2b;
    *(uint8_t*)0x7fff001fedf3 = 0xda;
    *(uint8_t*)0x7fff001fedf2 = 0xa6;
    *(uint8_t*)0x7fff001fedf1 = 0x87;
    *(uint64_t*)0x7fff001fedf0 = v10826;

    // 0x180b901d6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11503;

    // 0x180b901ed: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v11522;

    // 0x180b90202: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v11551;

    // 0x180b90206: cmp r10, rcx
    *(bytes<0>*)<sym> = v11542;

    // 0x180b90321: cmp r12, rax
    *(bytes<0>*)<sym> = 0x91b68aaabdbdbe20;

    // 0x180b90339: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11919;

    // 0x180b90385: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v12021;

    // 0x180b903de: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v12136;

    // 0x180b90444: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x7f;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xb6;
    *(uint64_t*)0x7fff001fec78 = v12242;

    // 0x180b90469: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v12287;

    // 0x180b90474: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12306;

    // 0x180b90485: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v12323;

    // 0x180b90490: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12342;

    // 0x180b904a8: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b904c1: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90505: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9051b: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90572: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v12656;

    // 0x180b9058a: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b905ee: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v12867;

    // 0x180b90610: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180b9062e: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90652: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12994;

    // 0x180b90667: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13024;

    // 0x180b9067f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xec;
    *(uint64_t*)0x7fff001fed48 = v13057;

    // 0x180b906a4: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x28;

    // 0x180b906b7: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b906e9: cmp eax, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180b90701: cmp edi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90756: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v13366;

    // 0x180b9076e: cmp rdi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b907c7: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v13539;

    // 0x180b907d6: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v13560;

    // 0x180b907e6: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v13583;

    // 0x180b907fd: cmp edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180b90815: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9085e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x80;
    *(uint8_t*)0x7fff001fed0e = 0x86;
    *(uint8_t*)0x7fff001fed0d = 0xe0;
    *(uint8_t*)0x7fff001fed0c = 0x55;
    *(uint64_t*)0x7fff001fed08 = v13722;

    // 0x180b9086f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13694;

    // 0x180b90887: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13786;

    // 0x180b90895: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v13805;

    // 0x180b908a3: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13598;

    // 0x180b908b4: cmp edx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b908c9: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90902: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9091a: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90943: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v14053;

    // 0x180b9097e: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v14133;

    // 0x180b90996: cmp rdi, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v14156;

    // 0x180b909ab: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14188;

    // 0x180b90a36: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xe7;
    *(uint8_t*)0x7fff001fecfe = 0xd0;
    *(uint8_t*)0x7fff001fecfd = 0xbe;
    *(uint8_t*)0x7fff001fecfc = 0x3;
    *(uint64_t*)0x7fff001fecf8 = v14361;

    // 0x180b90a49: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v14389;

    // 0x180b90a52: cmp r8d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90a66: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90a8f: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v14487;

    // 0x180b90a9b: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v14513;

    // 0x180b90abc: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x7f;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x1f;
    *(uint8_t*)0x7fff001febf9 = 0xec;
    *(uint64_t*)0x7fff001febf8 = v14557;

    // 0x180b90add: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v14583;

    // 0x180b90aed: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v14604;

    // 0x180b90b50: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x69;
    *(uint8_t*)0x7fff001fec0e = 0xce;
    *(uint8_t*)0x7fff001fec0d = 0x3;
    *(uint8_t*)0x7fff001fec0c = 0xe4;
    *(uint8_t*)0x7fff001fec0b = 0xdc;
    *(uint8_t*)0x7fff001fec0a = 0x6e;
    *(uint8_t*)0x7fff001fec09 = 0x48;
    *(uint64_t*)0x7fff001fec08 = v14707;

    // 0x180b90b65: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v14730;

    // 0x180b90b79: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v14753;

    // 0x180b90bc0: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t349;
    *(uint8_t*)0x7fff001feda6 = t350;
    *(uint8_t*)0x7fff001feda5 = t351;
    *(uint8_t*)0x7fff001feda4 = t352;
    *(uint8_t*)0x7fff001feda3 = t353;
    *(uint8_t*)0x7fff001feda2 = t354;
    *(uint8_t*)0x7fff001feda1 = t355;
    *(uint64_t*)0x7fff001feda0 = v14804;

    // 0x180b90bcb: cmp r13, rbx
    *(bytes<0>*)<sym> = t356;

    // 0x180b90bce: adc esi, 0
    *(bytes<0>*)<sym> = t357;

    // 0x180b90bd8: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t358;
    *(uint8_t*)0x7fff001fec46 = t359;
    *(uint8_t*)0x7fff001fec45 = t360;
    *(uint8_t*)0x7fff001fec44 = t361;
    *(uint8_t*)0x7fff001fec43 = t362;
    *(uint8_t*)0x7fff001fec42 = t363;
    *(uint8_t*)0x7fff001fec41 = t364;
    *(uint64_t*)0x7fff001fec40 = v14870;

    // 0x180b90be5: mov qword ptr [rbp - 0x218], rbx
    *(uint8_t*)0x7fff001fec1f = t365;
    *(uint8_t*)0x7fff001fec1e = t366;
    *(uint8_t*)0x7fff001fec1d = t367;
    *(uint8_t*)0x7fff001fec1c = t368;
    *(uint8_t*)0x7fff001fec1b = t369;
    *(uint8_t*)0x7fff001fec1a = t370;
    *(uint8_t*)0x7fff001fec19 = t371;
    *(uint64_t*)0x7fff001fec18 = v14890;

    // 0x180b90bf2: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t372;
    *(uint8_t*)0x7fff001fedfe = t373;
    *(uint8_t*)0x7fff001fedfd = t374;
    *(uint8_t*)0x7fff001fedfc = t375;
    *(uint8_t*)0x7fff001fedfb = t376;
    *(uint8_t*)0x7fff001fedfa = t377;
    *(uint8_t*)0x7fff001fedf9 = t378;
    *(uint64_t*)0x7fff001fedf8 = v14911;

    // 0x180b90c11: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14972;

    // 0x180b90c1e: mov qword ptr [rbp - 0x230], r15
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v14993;

    // 0x180b90c3c: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = t379;
    *(uint8_t*)0x7fff001fec36 = t380;
    *(uint8_t*)0x7fff001fec35 = t381;
    *(uint8_t*)0x7fff001fec34 = t382;
    *(uint8_t*)0x7fff001fec33 = t383;
    *(uint8_t*)0x7fff001fec32 = t384;
    *(uint8_t*)0x7fff001fec31 = t385;
    *(uint64_t*)0x7fff001fec30 = v15052;

    // 0x180b90c46: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fec3f = t386;
    *(uint8_t*)0x7fff001fec3e = t387;
    *(uint8_t*)0x7fff001fec3d = t388;
    *(uint8_t*)0x7fff001fec3c = t389;
    *(uint8_t*)0x7fff001fec3b = t390;
    *(uint8_t*)0x7fff001fec3a = t391;
    *(uint8_t*)0x7fff001fec39 = t392;
    *(uint64_t*)0x7fff001fec38 = v15071;

    // 0x180b90c50: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x55;
    *(uint8_t*)0x7fff001fed8e = 0xba;
    *(uint8_t*)0x7fff001fed8d = 0xd9;
    *(uint8_t*)0x7fff001fed8c = 0x3e;
    *(uint8_t*)0x7fff001fed8b = 0xbb;
    *(uint8_t*)0x7fff001fed8a = 0x61;
    *(uint8_t*)0x7fff001fed89 = 0x7a;
    *(uint64_t*)0x7fff001fed88 = v15090;

    // 0x180b90c5b: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t393;
    *(uint8_t*)0x7fff001fec56 = t394;
    *(uint8_t*)0x7fff001fec55 = t395;
    *(uint8_t*)0x7fff001fec54 = t396;
    *(uint8_t*)0x7fff001fec53 = t397;
    *(uint8_t*)0x7fff001fec52 = t398;
    *(uint8_t*)0x7fff001fec51 = t399;
    *(uint64_t*)0x7fff001fec50 = v15103;

    // 0x180b90c69: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t400;
    *(uint8_t*)0x7fff001fec4e = t401;
    *(uint8_t*)0x7fff001fec4d = t402;
    *(uint8_t*)0x7fff001fec4c = t403;
    *(uint8_t*)0x7fff001fec4b = t404;
    *(uint8_t*)0x7fff001fec4a = t405;
    *(uint8_t*)0x7fff001fec49 = t406;
    *(uint64_t*)0x7fff001fec48 = v15116;

    // 0x180b90c77: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t407;
    *(uint8_t*)0x7fff001fec5e = t408;
    *(uint8_t*)0x7fff001fec5d = t409;
    *(uint8_t*)0x7fff001fec5c = t410;
    *(uint8_t*)0x7fff001fec5b = t411;
    *(uint8_t*)0x7fff001fec5a = t412;
    *(uint8_t*)0x7fff001fec59 = t413;
    *(uint64_t*)0x7fff001fec58 = v15129;

    // 0x180b90c85: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15142;

    // 0x180b90c90: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v15155;

    // 0x180b90ca2: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v15170;

    // 0x180b90cb0: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v15183;

    // 0x180b90cc5: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fec87 = t414;
    *(uint8_t*)0x7fff001fec86 = t415;
    *(uint8_t*)0x7fff001fec85 = t416;
    *(uint8_t*)0x7fff001fec84 = t417;
    *(uint8_t*)0x7fff001fec83 = t418;
    *(uint8_t*)0x7fff001fec82 = t419;
    *(uint8_t*)0x7fff001fec81 = t420;
    *(uint64_t*)0x7fff001fec80 = v15168;

    // 0x180b90cee: mov ecx, r15d
    *(bytes<0>*)<sym> = t421;

    // 0x180b90d0e: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fec80 = v15260;

    // 0x180b90d4b: mov ecx, r15d
    *(bytes<0>*)<sym> = t421;

    // 0x180b90d7e: mov ecx, r15d
    *(bytes<0>*)<sym> = t421;

    // 0x180b90d93: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x9b;
    *(uint8_t*)0x7fff001fecc6 = 0x2f;
    *(uint8_t*)0x7fff001fecc5 = 0x8a;
    *(uint8_t*)0x7fff001fecc4 = 0xbb;
    *(uint8_t*)0x7fff001fecc3 = 0x33;
    *(uint8_t*)0x7fff001fecc2 = 0x18;
    *(uint8_t*)0x7fff001fecc1 = 0x65;
    *(uint64_t*)0x7fff001fecc0 = v15410;

    // 0x180b90db8: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa02c876fd276158e;

    // 0x180b90dd0: mov dword ptr [rbp - 0xe0], ebx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x180b90ddc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v15484;

    // 0x180b90dfe: mov ecx, r15d
    *(bytes<0>*)<sym> = t421;

    // 0x180b90e2c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x18c56559ee525584;

    // 0x180b90e32: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x180b90e5c: mov ecx, r15d
    *(bytes<0>*)<sym> = t421;

    // 0x180b90e82: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf7e66077299f6ff6;

    // 0x180b90e9e: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x180b90eaa: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180b90ed2: mov ecx, r15d
    *(bytes<0>*)<sym> = t422;

    // 0x180b90f02: mov ecx, r15d
    *(bytes<0>*)<sym> = t422;

    // 0x180b90f1a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15841;

    // 0x180b90f46: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15892;

    // 0x180b90f60: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x70;
    *(uint8_t*)0x7fff001fed66 = 0x3a;
    *(uint8_t*)0x7fff001fed65 = 0x88;
    *(uint8_t*)0x7fff001fed64 = 0x9;
    *(uint8_t*)0x7fff001fed63 = 0x63;
    *(uint8_t*)0x7fff001fed62 = 0x6e;
    *(uint8_t*)0x7fff001fed61 = 0xa6;
    *(uint64_t*)0x7fff001fed60 = v15930;

    // 0x180b90f6d: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180b90f91: mov ecx, r15d
    *(bytes<0>*)<sym> = t422;

    // 0x180b90fb8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x53;
    *(uint8_t*)0x7fff001fed6e = 0xc3;
    *(uint8_t*)0x7fff001fed6d = 0x75;
    *(uint8_t*)0x7fff001fed6c = 0xde;
    *(uint8_t*)0x7fff001fed6b = 0xb7;
    *(uint8_t*)0x7fff001fed6a = 0x3b;
    *(uint8_t*)0x7fff001fed69 = 0x70;
    *(uint64_t*)0x7fff001fed68 = v16038;

    // 0x180b90fc5: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x180b90fe9: mov ecx, r15d
    *(bytes<0>*)<sym> = t422;

    // 0x180b91002: mov dword ptr [rcx + rax], edi
    *(uint32_t*)0x7fff001fec80 = 0x3b58af49;

    // 0x180b9101e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x7d;
    *(uint8_t*)0x7fff001fed3e = 0xee;
    *(uint8_t*)0x7fff001fed3d = 0xed;
    *(uint8_t*)0x7fff001fed3c = 0x2a;
    *(uint8_t*)0x7fff001fed3b = 0x32;
    *(uint8_t*)0x7fff001fed3a = 0xad;
    *(uint8_t*)0x7fff001fed39 = 0x30;
    *(uint64_t*)0x7fff001fed38 = v16152;

    // 0x180b9102b: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180b9104c: mov ecx, r15d
    *(bytes<0>*)<sym> = t422;

    // 0x180b91062: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v16233;

    // 0x180b91070: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x86;
    *(uint8_t*)0x7fff001fecf6 = 0x64;
    *(uint8_t*)0x7fff001fecf5 = 0xc0;
    *(uint8_t*)0x7fff001fecf4 = 0x4c;
    *(uint8_t*)0x7fff001fecf3 = 0x53;
    *(uint8_t*)0x7fff001fecf2 = 0x4b;
    *(uint8_t*)0x7fff001fecf1 = 0x59;
    *(uint64_t*)0x7fff001fecf0 = v16264;

    // 0x180b910c2: mov ecx, esi
    *(bytes<0>*)<sym> = t423;

    // 0x180b910f8: mov ecx, esi
    *(bytes<0>*)<sym> = t424;

    // 0x180b91117: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t425;
    *(uint8_t*)0x7fff001fec66 = t426;
    *(uint8_t*)0x7fff001fec65 = t427;
    *(uint8_t*)0x7fff001fec64 = t428;
    *(uint8_t*)0x7fff001fec63 = t429;
    *(uint8_t*)0x7fff001fec62 = t430;
    *(uint8_t*)0x7fff001fec61 = t431;
    *(uint64_t*)0x7fff001fec60 = v16464;

    // 0x180b91141: mov ecx, esi
    *(bytes<0>*)<sym> = t432;

    // 0x180b9115d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t433;
    *(uint8_t*)0x7fff001fed76 = t434;
    *(uint8_t*)0x7fff001fed75 = t435;
    *(uint8_t*)0x7fff001fed74 = t436;
    *(uint8_t*)0x7fff001fed73 = t437;
    *(uint8_t*)0x7fff001fed72 = t438;
    *(uint8_t*)0x7fff001fed71 = t439;
    *(uint64_t*)0x7fff001fed70 = v16549;

    // 0x180b9117e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16588;

    // 0x180b911b8: mov ecx, esi
    *(bytes<0>*)<sym> = t440;

    // 0x180b911d2: mov qword ptr [r15 + rsi], rcx
    *(uint64_t*)0x7fff001fec80 = v16663;

    // 0x180b911f2: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t441;
    *(uint8_t*)0x7fff001fed1e = t442;
    *(uint8_t*)0x7fff001fed1d = t443;
    *(uint8_t*)0x7fff001fed1c = t444;
    *(uint8_t*)0x7fff001fed1b = t445;
    *(uint8_t*)0x7fff001fed1a = t446;
    *(uint8_t*)0x7fff001fed19 = t447;
    *(uint64_t*)0x7fff001fed18 = v16714;

    // 0x180b91222: mov ecx, esi
    *(bytes<0>*)<sym> = t448;

    // 0x180b91227: movzx eax, bl
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x180b9122a: and r9d, eax
    *(bytes<0>*)<sym> = t451;

    // 0x180b9122d: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t452;
    *(uint8_t*)0x7fff001fedb6 = t453;
    *(uint8_t*)0x7fff001fedb5 = t454;
    *(uint8_t*)0x7fff001fedb4 = t455;
    *(uint8_t*)0x7fff001fedb3 = t456;
    *(uint8_t*)0x7fff001fedb2 = t457;
    *(uint8_t*)0x7fff001fedb1 = t458;
    *(uint64_t*)0x7fff001fedb0 = v16786;

    // 0x180b9123e: mov qword ptr [rbp - 0x1c0], r13
    *(uint8_t*)0x7fff001fec77 = 0x84;
    *(uint8_t*)0x7fff001fec76 = 0xef;
    *(uint8_t*)0x7fff001fec75 = 0xca;
    *(uint8_t*)0x7fff001fec74 = 0xa3;
    *(uint8_t*)0x7fff001fec73 = 0x8c;
    *(uint8_t*)0x7fff001fec72 = 0x4;
    *(uint8_t*)0x7fff001fec71 = 0x5e;
    *(uint64_t*)0x7fff001fec70 = v16380;

    // 0x180b91248: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0xd5;
    *(uint8_t*)0x7fff001fec6e = 0x1d;
    *(uint8_t*)0x7fff001fec6d = 0xb7;
    *(uint8_t*)0x7fff001fec6c = 0xc4;
    *(uint8_t*)0x7fff001fec6b = 0x7e;
    *(uint8_t*)0x7fff001fec6a = 0x65;
    *(uint8_t*)0x7fff001fec69 = 0x9c;
    *(uint64_t*)0x7fff001fec68 = v16601;

    // 0x180b912f3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17021;

    // 0x180b9130d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa8b3c102005efec9;

    // 0x180b91316: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x180b91361: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd56e53dfa0277e36;

    // 0x180b91368: mov dword ptr [rbp - 0x120], edi
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180b913ad: mov qword ptr [r15 + rcx], r9
    *(uint64_t*)0x7fff001fec80 = v17216;

    // 0x180b913c7: cmp r12, rax
    *(bytes<0>*)<sym> = 0x137f20686c2b200b;

    // 0x180b913d0: mov dword ptr [rbp - 0x138], ecx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x180b91448: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v17335;

    // 0x180b91456: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t459;
    *(uint8_t*)0x7fff001fed9e = t460;
    *(uint8_t*)0x7fff001fed9d = t461;
    *(uint8_t*)0x7fff001fed9c = t462;
    *(uint8_t*)0x7fff001fed9b = t463;
    *(uint8_t*)0x7fff001fed9a = t464;
    *(uint8_t*)0x7fff001fed99 = t465;
    *(uint64_t*)0x7fff001fed98 = v17438;

    // 0x180b914dd: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v17556;

    // 0x180b91501: movzx r11d, cl
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x180b91505: and r11d, eax
    *(bytes<0>*)<sym> = t468;

    // 0x180b915eb: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17485;

    // 0x180b915f9: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t469;
    *(uint8_t*)0x7fff001fecee = t470;
    *(uint8_t*)0x7fff001feced = t471;
    *(uint8_t*)0x7fff001fecec = t472;
    *(uint8_t*)0x7fff001feceb = t473;
    *(uint8_t*)0x7fff001fecea = t474;
    *(uint8_t*)0x7fff001fece9 = t475;
    *(uint64_t*)0x7fff001fece8 = v17912;

    // 0x180b91608: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17931;

    // 0x180b91649: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18009;

    // 0x180b916cd: movups xmmword ptr [rax + rbx], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x18;
    *(uint8_t*)0x7fff001fec86 = 0x2c;
    *(uint8_t*)0x7fff001fec85 = 0x69;
    *(uint8_t*)0x7fff001fec84 = 0xfe;
    *(uint8_t*)0x7fff001fec83 = 0x2c;
    *(uint8_t*)0x7fff001fec82 = 0xa6;
    *(uint8_t*)0x7fff001fec81 = 0x8c;
    *(uint128_t*)0x7fff001fec80 = 0x182c69fe2ca68cce;

    // 0x180b916ec: movsd xmm0, qword ptr [rbp - 0x1f8]
    *(bytes<0>*)<sym> = t476;

    // 0x180b916fa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xff;
    *(uint64_t*)0x7fff001fee08 = v18222;

    // 0x180b91704: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v18243;

    // 0x180b91708: movsd xmm1, qword ptr [rbp - 0x200]
    *(bytes<0>*)<sym> = t477;

    // 0x180b91710: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18194;

    // 0x180b91725: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t478;

    // 0x180b9174e: movups xmmword ptr [r12 + rax], xmm1
    *(uint8_t*)0x7fff001ff24f = t386;
    *(uint8_t*)0x7fff001ff24e = t387;
    *(uint8_t*)0x7fff001ff24d = t388;
    *(uint8_t*)0x7fff001ff24c = t389;
    *(uint8_t*)0x7fff001ff24b = t390;
    *(uint8_t*)0x7fff001ff24a = t391;
    *(uint8_t*)0x7fff001ff249 = t392;
    *(uint8_t*)0x7fff001ff248 = t479;
    *(uint8_t*)0x7fff001ff247 = t379;
    *(uint8_t*)0x7fff001ff246 = t380;
    *(uint8_t*)0x7fff001ff245 = t381;
    *(uint8_t*)0x7fff001ff244 = t382;
    *(uint8_t*)0x7fff001ff243 = t383;
    *(uint8_t*)0x7fff001ff242 = t384;
    *(uint8_t*)0x7fff001ff241 = t385;
    *(uint128_t*)0x7fff001ff240 = v18302;

    // 0x180b9176a: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18307;

    // 0x180b91772: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t480;
    *(uint8_t*)0x7fff001fedfe = t481;
    *(uint8_t*)0x7fff001fedfd = t482;
    *(uint8_t*)0x7fff001fedfc = t483;
    *(uint8_t*)0x7fff001fedfb = t484;
    *(uint8_t*)0x7fff001fedfa = t485;
    *(uint8_t*)0x7fff001fedf9 = t486;
    *(uint64_t*)0x7fff001fedf8 = v18404;

    // 0x180b9178e: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t487;
    *(uint8_t*)0x7fff001fee46 = t488;
    *(uint8_t*)0x7fff001fee45 = t489;
    *(uint8_t*)0x7fff001fee44 = t490;
    *(uint8_t*)0x7fff001fee43 = t491;
    *(uint8_t*)0x7fff001fee42 = t492;
    *(uint8_t*)0x7fff001fee41 = t493;
    *(uint64_t*)0x7fff001fee40 = v18441;

    // 0x180b91797: mov qword ptr [rax + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t494;
    *(uint8_t*)0x7fff001feebe = t495;
    *(uint8_t*)0x7fff001feebd = t496;
    *(uint8_t*)0x7fff001feebc = t497;
    *(uint8_t*)0x7fff001feebb = t498;
    *(uint8_t*)0x7fff001feeba = t499;
    *(uint8_t*)0x7fff001feeb9 = t500;
    *(uint64_t*)0x7fff001feeb8 = v17621;

    // 0x180b917aa: mov qword ptr [rax + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t501;
    *(uint8_t*)0x7fff001feec6 = t502;
    *(uint8_t*)0x7fff001feec5 = t503;
    *(uint8_t*)0x7fff001feec4 = t504;
    *(uint8_t*)0x7fff001feec3 = t505;
    *(uint8_t*)0x7fff001feec2 = t506;
    *(uint8_t*)0x7fff001feec1 = t507;
    *(uint64_t*)0x7fff001feec0 = v18497;

    // 0x180b917fa: mov qword ptr [rax + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t508;
    *(uint8_t*)0x7fff001feefe = t509;
    *(uint8_t*)0x7fff001feefd = t510;
    *(uint8_t*)0x7fff001feefc = t511;
    *(uint8_t*)0x7fff001feefb = t512;
    *(uint8_t*)0x7fff001feefa = t513;
    *(uint8_t*)0x7fff001feef9 = t514;
    *(uint64_t*)0x7fff001feef8 = v17988;

    // 0x180b91822: mov qword ptr [rax + 0x148], rcx
    *(uint8_t*)0x7fff001fef8f = t515;
    *(uint8_t*)0x7fff001fef8e = t516;
    *(uint8_t*)0x7fff001fef8d = t517;
    *(uint8_t*)0x7fff001fef8c = t518;
    *(uint8_t*)0x7fff001fef8b = t519;
    *(uint8_t*)0x7fff001fef8a = t520;
    *(uint8_t*)0x7fff001fef89 = t521;
    *(uint64_t*)0x7fff001fef88 = v18670;

    // 0x180b91829: mov qword ptr [rax + 0x140], rdx
    *(uint8_t*)0x7fff001fef87 = t522;
    *(uint8_t*)0x7fff001fef86 = t523;
    *(uint8_t*)0x7fff001fef85 = t524;
    *(uint8_t*)0x7fff001fef84 = t525;
    *(uint8_t*)0x7fff001fef83 = t526;
    *(uint8_t*)0x7fff001fef82 = t527;
    *(uint8_t*)0x7fff001fef81 = t528;
    *(uint64_t*)0x7fff001fef80 = v18662;

    // 0x180b91916: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t529;
    *(uint8_t*)0x7fff001fefb6 = t530;
    *(uint8_t*)0x7fff001fefb5 = t531;
    *(uint8_t*)0x7fff001fefb4 = t532;
    *(uint8_t*)0x7fff001fefb3 = t533;
    *(uint8_t*)0x7fff001fefb2 = t534;
    *(uint8_t*)0x7fff001fefb1 = t535;
    *(uint64_t*)0x7fff001fefb0 = v18828;

    // 0x180b91955: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = t536;
    *(uint8_t*)0x7fff001fefce = t537;
    *(uint8_t*)0x7fff001fefcd = t538;
    *(uint8_t*)0x7fff001fefcc = t539;
    *(uint8_t*)0x7fff001fefcb = t540;
    *(uint8_t*)0x7fff001fefca = t541;
    *(uint8_t*)0x7fff001fefc9 = t542;
    *(uint64_t*)0x7fff001fefc8 = v19102;

    // 0x180b9195d: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t543;
    *(uint8_t*)0x7fff001fefc6 = t544;
    *(uint8_t*)0x7fff001fefc5 = t545;
    *(uint8_t*)0x7fff001fefc4 = t546;
    *(uint8_t*)0x7fff001fefc3 = t547;
    *(uint8_t*)0x7fff001fefc2 = t548;
    *(uint8_t*)0x7fff001fefc1 = t549;
    *(uint64_t*)0x7fff001fefc0 = v19094;

    // 0x180b9199e: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v19172;

    // 0x180b919ba: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v19201;

    // 0x1804037c5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1804037ca;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t550;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t551;

    // 0x1804037d2: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1804037d7;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t552;
    *(uint8_t*)0x7fff001feff6 = t553;
    *(uint8_t*)0x7fff001feff5 = t554;
    *(uint8_t*)0x7fff001feff4 = t555;
    *(uint8_t*)0x7fff001feff3 = t556;
    *(uint8_t*)0x7fff001feff2 = t557;
    *(uint8_t*)0x7fff001feff1 = t558;
    *(uint64_t*)0x7fff001feff0 = v19480;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t559;
    *(uint8_t*)0x7fff001fefee = t560;
    *(uint8_t*)0x7fff001fefed = t561;
    *(uint8_t*)0x7fff001fefec = t562;
    *(uint8_t*)0x7fff001fefeb = t563;
    *(uint8_t*)0x7fff001fefea = t564;
    *(uint8_t*)0x7fff001fefe9 = t565;
    *(uint64_t*)0x7fff001fefe8 = v19484;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v19494;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v19500;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t573;
    *(uint8_t*)0x7fff001fefd6 = t574;
    *(uint8_t*)0x7fff001fefd5 = t575;
    *(uint8_t*)0x7fff001fefd4 = t576;
    *(uint8_t*)0x7fff001fefd3 = t577;
    *(uint8_t*)0x7fff001fefd2 = t578;
    *(uint8_t*)0x7fff001fefd1 = t579;
    *(uint64_t*)0x7fff001fefd0 = v19458;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t580;
    *(uint8_t*)0x7fff001fefce = t581;
    *(uint8_t*)0x7fff001fefcd = t582;
    *(uint8_t*)0x7fff001fefcc = t583;
    *(uint8_t*)0x7fff001fefcb = t584;
    *(uint8_t*)0x7fff001fefca = t585;
    *(uint8_t*)0x7fff001fefc9 = t586;
    *(uint64_t*)0x7fff001fefc8 = v19492;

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
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;
```
