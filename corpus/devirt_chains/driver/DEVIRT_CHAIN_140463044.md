# Devirtualized pseudocode — chain driver_140463044

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140463044` |
| seed | `0xa6ece2a55290ea1a` |
| insns_emulated | `4000` |
| expected_insns | `1270` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14061da17` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3410 |
| raw mem_writes | 4784 |
| stmts after lifting | 8194 |
| constant-only writes before fold | 5353 |
| constant-only writes after fold  | 5353 |
| byte-stores coalesced | 520 |
| stmts killed by DCE | 4507 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x2775985d0a814a8
   rcx = 0x46edfb6
   rdx = 0x355b450c
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fed00
   rip = 0x14061da19
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2792)
    t2 = (v2802 - v2944)
    t3 = (v3157 + v3165)
    t4 = (v3194 - v3190)
    t5 = (v3167 - v3190)
    t6 = (v2792 + v3214)
    t7 = (v3233 + v3190)
    t8 = (v4976 - v4897)
    t9 = (v4986 + v4978)
   t10 = (v5000 - v4996)
   t11 = (v4996 + v4897)
   t12 = (v5090 - v5086)
   t13 = (v5086 + v4897)
   t14 = (v5176 + v4978)
   t15 = (v5191 + v5183)
   t16 = (v4897 + v5201)
   t17 = (v4944 - v5201)
   t18 = (v7493 - v7495)
   t19 = (v7524 - v7495)
   t20 = (v7526 - v7509)
   t21 = (v7542 + v7509)
   t22 = (v7513 - v7548)
   t23 = (v7548 + v7495)
   t24 = -(v7548)
   t25 = (v7654 - v7652)
   t26 = (v7652 + v7666)
   t27 = (v7678 - v7670)
   t28 = (v7666 + v7688)
   t29 = (v7656 - v7703)
   t30 = (v7719 - v7670)
   t31 = (v7721 - v7688)
   t32 = (v7688 + v7670)
   t33 = -(v7495)
   t34 = -(v7949)
   t35 = -(v8602)
   t36 = -(v8637)
   t37 = -(v8672)
   t38 = -(v8709)
   t39 = (v8742 - v8672)
   t40 = (v8709 - v8672)
   t41 = (v8779 - v8766)
   t42 = (v8672 + v8766)
   t43 = (v8744 - v8766)
   t44 = (v8799 + v8795)
   t45 = (v8815 - v8795)
   t46 = zext<?>(v10026)
   t47 = zext<?>(v10103)
   t48 = zext<?>(v10180)
   t49 = zext<?>(v10333)
   t50 = zext<?>(v10562)
   t51 = zext<?>(v10601)
   t52 = zext<?>(v10678)
   t53 = zext<?>(v10793)
   t54 = zext<?>(v10832)
   t55 = zext<?>(v10871)
   t56 = zext<?>(v11372)
   t57 = (v13015 - v13011)
   t58 = (v13441 - v13011)
   t59 = (v13818 - v13665)
   t60 = (v13831 + v13852)
   t61 = (v13874 - v13665)
   t62 = (v13811 + v13665)
   t63 = (v13910 - v13902)
   t64 = (v13925 + v13807)
   t65 = (v13954 - v13898)
   t66 = (v13970 + v13962)
   t67 = (v13980 + v13898)
   t68 = (v13988 + v13996)
   t69 = (v14085 - v14087)
   t70 = (v14089 + v13941)
   t71 = (v14130 + v14138)
   t72 = (v14154 & v14156)
   t73 = (v14199 + v14152)
   t74 = (v14206 & v14156)
   t75 = (v14226 >> 0x26)
   t76 = zext<?>(v14265)
   t77 = (v14152 + v14199)
   t78 = (v14461 + 0xa)
   t79 = (v14463 & v14471)
   t80 = zext<?>(v14490)
   t81 = (v14491 << 0x26)
   t82 = (v14499 | v14473)
   t83 = (v14515 - v14506)
   t84 = (v14529 - v14506)
   t85 = (v15796 - v15789)
   t86 = (v15806 + v15798)
   t87 = (v15827 - v15831)
   t88 = (v15833 + v15818)
   t89 = (v15841 - v15789)
   t90 = (v15873 + v15865)
   t91 = (v15943 - v15935)
   t92 = (v15951 + v15939)
   t93 = (v15789 + v15831)
   t94 = (v15977 + v15935)
   t95 = (v15985 + v15993)
   t96 = (v16022 + v16024)
   t97 = (v16026 + 0x8)
   t98 = (v16028 & v16036)
   t99 = zext<?>(v16059)
  t100 = (v16060 << 0x26)
  t101 = (v16068 | v16038)
  t102 = (v16082 - v16075)
  t103 = (v16104 + v15967)
  t104 = (v16111 - v16092)
  t105 = (v16150 + v16142)
  t106 = (v16168 + v16176)
  t107 = (v16160 - v16176)
  t108 = (v16119 - v16196)
  t109 = (v16217 + v16198)
  t110 = (v16219 + v16227)
  t111 = (v16239 + v16188)
  t112 = (v16260 + 0x10)
  t113 = (v16262 & v16270)
  t114 = zext<?>(v16289)
  t115 = (v16290 << 0x26)
  t116 = (v16298 | v16272)
  t117 = (v16312 - v16305)
  t118 = (v16330 - v16305)
  t119 = (v16699 - v16649)
  t120 = (v16717 - v16713)
  t121 = (v16731 + v16719)
  t122 = (v16713 + v16649)
  t123 = (v16846 + v16701)
  t124 = (v16861 + v16853)
  t125 = (v16871 + v16881)
  t126 = (v16651 - v16881)
  t127 = (v16907 + v16729)
  t128 = (v16922 + v16914)
  t129 = (v16932 + v16897)
  t130 = (v18558 & v18554)
  t131 = (v18560 + v18560)
  t132 = (v18556 + v18554)
  t133 = (v18575 - v18567)
  t134 = (v18577 & v18587)
  t135 = (v18596 >> 0x26)
  t136 = (v18556 >> 0x25)
  t137 = zext<?>(v18612)
  t138 = (v18579 & v18587)
  t139 = concat(0x0, (((~(v18636) & ~(v18640)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v18644)
  t141 = zext<?>(v18660)
  t142 = zext<?>(v18669)
  t143 = zext<?>(v18678)
  t144 = (v18679 << 0x26)
  t145 = (v18687 | v18620)
  t146 = (v18732 - v18694)
  t147 = (v18748 - v18694)
  t148 = (v18750 - v18744)
  t149 = (v18734 - v18744)
  t150 = (v18744 + v18694)
  t151 = (v18774 + v18784)
  t152 = (v18766 - v18784)
  t153 = (v18826 + v18788)
  t154 = (v18871 - v18853)
  t155 = (v18873 - v18865)
  t156 = -(v18905)
  t157 = (v18925 + v18909)
  t158 = concat(extract<63:8>(v18929), 0x0)
  t159 = concat(extract<63:8>(v18905), 0x1)
  t160 = (v18869 - v18694)
  t161 = (v19161 + v18694)
  t162 = (v19564 - v19566)
  t163 = (v19578 + v19566)
  t164 = (v19694 + v13011)
  t165 = (v19740 + v13532)
  t166 = (v19750 + v19611)
  t167 = (v19771 & v19762)
  t168 = (v19780 + v19704)
  t169 = (v19782 & v19762)
  t170 = concat(0x0, (((~(v19827) & ~(v19831)) == 1) ? 0x1 : 0x0))
  t171 = (0x18 + (v19780 + v19704))
  t172 = zext<?>(v19949)
  t173 = zext<?>(v19969)
  t174 = (v19843 & v19762)
  t175 = zext<?>(v19993)
  t176 = (v19994 << 0x26)
  t177 = (v20002 | v19978)
  t178 = (v20016 - v20009)
  t179 = (v20057 - v20036)
  t180 = (v20072 + v20064)
  t181 = (v20028 - v20086)
  t182 = (v20215 - v20222)
  t183 = (v20222 + v20082)
  t184 = (v20224 - v20082)
  t185 = (v20232 + v20209)
  t186 = (v20234 - v20209)
  t187 = (v20258 + v20250)
  t188 = (v20270 + v20242)
  t189 = (v20295 + v20297)
  t190 = (v20297 - v20307)
  t191 = (v20317 + v20307)
  t192 = (v20299 - v20342)
  t193 = -(v20354)
  t194 = (v20386 + v20374)
  t195 = (v20686 - v20671)
  t196 = (v20864 ^ v20862)
  t197 = (v20866 * v20862)
  t198 = (v20877 >> 0x3c)
  t199 = (v20886 >> 0x20)
  t200 = (v20888 >> (zext<64>(extract<7:0>(v20879)) & 0x3f))
  t201 = (v20904 ^ v20902)
  t202 = (v20906 * v20902)
  t203 = (v20917 >> 0x3c)
  t204 = (v20926 >> 0x20)
  t205 = (v20928 >> (zext<64>(extract<7:0>(v20919)) & 0x3f))
  t206 = (v20895 ^ v20873)
  t207 = (v20942 * v20862)
  t208 = (v20935 ^ v20913)
  t209 = (v20953 * v20902)
  t210 = (v20949 ^ v20960)
  t211 = (v20971 + v20964)
  t212 = (v20983 ^ v20981)
  t213 = (v20985 * v20981)
  t214 = (v20996 >> 0x3c)
  t215 = (v21005 >> 0x20)
  t216 = (v21007 >> (zext<64>(extract<7:0>(v20998)) & 0x3f))
  t217 = (v21014 ^ v20992)
  t218 = (v21021 * v20981)
  t219 = (v21028 ^ v20960)
  t220 = (v21039 ^ v21032)
  t221 = (v21050 ^ v21048)
  t222 = (v21052 * v21048)
  t223 = (v21063 >> 0x3c)
  t224 = (v21072 >> 0x20)
  t225 = (v21074 >> (zext<64>(extract<7:0>(v21065)) & 0x3f))
  t226 = (v21081 ^ v21059)
  t227 = (v21088 * v21048)
  t228 = (v21095 ^ v20960)
  t229 = (v21106 ^ v21099)
  t230 = (v21108 | v21041)
  t231 = concat(0x0, ((v21127 == 1) ? 0x1 : 0x0))
  t232 = (v21133 ^ v21131)
  t233 = (v21135 * v21131)
  t234 = (v21146 >> 0x3c)
  t235 = (v21155 >> 0x20)
  t236 = (v21157 >> (zext<64>(extract<7:0>(v21148)) & 0x3f))
  t237 = (v21164 ^ v21142)
  t238 = (v21171 * v21131)
  t239 = (v21178 ^ v20960)
  t240 = concat(0x0, ((v21204 == 1) ? 0x1 : 0x0))
  t241 = (v21210 ^ v21208)
  t242 = (v21212 * v21208)
  t243 = (v21223 >> 0x3c)
  t244 = (v21232 >> 0x20)
  t245 = (v21234 >> (zext<64>(extract<7:0>(v21225)) & 0x3f))
  t246 = zext<?>(v21248)
  t247 = (v21249 * v20973)
  t248 = (v21241 ^ v21219)
  t249 = (v21280 ^ v21278)
  t250 = (v21284 * v21278)
  t251 = (v21295 >> 0x3c)
  t252 = (v21304 >> 0x20)
  t253 = (v21306 >> (zext<64>(extract<7:0>(v21297)) & 0x3f))
  t254 = (v21313 ^ v21291)
  t255 = (v21320 * v21278)
  t256 = (v21271 * v21208)
  t257 = (v21327 ^ v21331)
  t258 = (v21346 ^ v21344)
  t259 = (v21359 * v21344)
  t260 = (v21370 >> 0x3c)
  t261 = (v21379 >> 0x20)
  t262 = (v21381 >> (zext<64>(extract<7:0>(v21372)) & 0x3f))
  t263 = (v21395 ^ v21335)
  t264 = (v21388 ^ v21366)
  t265 = (v21404 * v21344)
  t266 = (v21411 ^ v21342)
  t267 = (v21437 ^ v21435)
  t268 = (v21439 * v21435)
  t269 = (v21450 >> 0x3c)
  t270 = (v21459 >> 0x20)
  t271 = (v21461 >> (zext<64>(extract<7:0>(v21452)) & 0x3f))
  t272 = (v21475 ^ v21415)
  t273 = (v21468 ^ v21446)
  t274 = (v21484 * v21435)
  t275 = (v21491 ^ v21422)
  t276 = (v21502 ^ v21495)
  t277 = (v21513 ^ v21208)
  t278 = (v21517 * v21208)
  t279 = (v21528 >> 0x3c)
  t280 = (v21537 >> 0x20)
  t281 = (v21539 >> (zext<64>(extract<7:0>(v21530)) & 0x3f))
  t282 = (v21546 ^ v21524)
  t283 = (v21562 ^ v21560)
  t284 = (v21564 * v21560)
  t285 = (v21575 >> 0x3c)
  t286 = (v21584 >> 0x20)
  t287 = (v21586 >> (zext<64>(extract<7:0>(v21577)) & 0x3f))
  t288 = (v21553 * v21208)
  t289 = (v21593 ^ v21571)
  t290 = (v21604 * v21560)
  t291 = (v21600 ^ v21611)
  t292 = (v21635 ^ v21622)
  t293 = (v21637 * v21622)
  t294 = (v21648 >> 0x3c)
  t295 = (v21657 >> 0x20)
  t296 = (v21659 >> (zext<64>(extract<7:0>(v21650)) & 0x3f))
  t297 = (v21673 ^ v21615)
  t298 = (v21666 ^ v21644)
  t299 = (v21682 * v21622)
  t300 = (v21689 ^ v21611)
  t301 = (v21711 ^ v21693)
  t302 = (v21713 | v21675)
  t303 = (v21729 ^ v21727)
  t304 = (v21731 * v21727)
  t305 = (v21742 >> 0x3c)
  t306 = (v21751 >> 0x20)
  t307 = (v21753 >> (zext<64>(extract<7:0>(v21744)) & 0x3f))
  t308 = (v21760 ^ v21738)
  t309 = (v21767 * v21727)
  t310 = (v21774 ^ v21611)
  t311 = (v21785 ^ v21778)
  t312 = (v21794 + v21256)
  t313 = (v21787 | v21720)
  t314 = concat(0x0, ((v21848 == 1) ? 0x1 : 0x0))
  t315 = (v21477 | v21397)
  t316 = (v21854 | v21504)
  t317 = concat(0x0, ((v21922 == 1) ? 0x1 : 0x0))
  t318 = concat(0x0, ((v21922 == 0) ? 0x1 : 0x0))
  t319 = concat(0x0, (((v21922 == 0) ? 0x1 : 0x0) & 0x54))
  t320 = zext<?>(v21954)
  t321 = (v21986 * v21968)
  t322 = (v21992 + v21988)
  t323 = (v22002 * v19886)
  t324 = (v22307 - v22298)
  t325 = (v22309 + v22317)
  t326 = (v22344 + v22195)
  t327 = (v22346 + v22298)
  t328 = (v22362 - v22195)
  t329 = (v22305 - v22882)
  t330 = (v22882 + v20671)
  t331 = (v22999 - v22298)
  t332 = (v23001 + v23009)
  t333 = (v22319 - v23019)
  t334 = (v23019 + v22354)
  t335 = (v23160 + v20688)
  t336 = (v23697 + v20671)
  t337 = (v23699 + v23151)
  t338 = (v22364 + v23160)
  t339 = (v23689 - v23717)
  t340 = (v23717 + v23707)
  t341 = (v23707 - v23885)
  t342 = (v23895 + v23885)
  t343 = (v23903 - v23895)
  t344 = extract<63:56>(v2048)
  t345 = extract<55:48>(v2048)
  t346 = extract<47:40>(v2048)
  t347 = extract<39:32>(v2048)
  t348 = extract<31:24>(v2048)
  t349 = extract<23:16>(v2048)
  t350 = extract<15:8>(v2048)
  t351 = extract<63:56>(v2050)
  t352 = extract<55:48>(v2050)
  t353 = extract<47:40>(v2050)
  t354 = extract<39:32>(v2050)
  t355 = extract<31:24>(v2050)
  t356 = extract<23:16>(v2050)
  t357 = extract<15:8>(v2050)
  t358 = extract<63:56>(v2054)
  t359 = extract<55:48>(v2054)
  t360 = extract<47:40>(v2054)
  t361 = extract<39:32>(v2054)
  t362 = extract<31:24>(v2054)
  t363 = extract<23:16>(v2054)
  t364 = extract<15:8>(v2054)
  t365 = extract<63:56>(v2058)
  t366 = extract<55:48>(v2058)
  t367 = extract<47:40>(v2058)
  t368 = extract<39:32>(v2058)
  t369 = extract<31:24>(v2058)
  t370 = extract<23:16>(v2058)
  t371 = extract<15:8>(v2058)
  t372 = extract<63:56>(v2056)
  t373 = extract<55:48>(v2056)
  t374 = extract<47:40>(v2056)
  t375 = extract<39:32>(v2056)
  t376 = extract<31:24>(v2056)
  t377 = extract<23:16>(v2056)
  t378 = extract<15:8>(v2056)
  t379 = extract<63:56>(v2051)
  t380 = extract<55:48>(v2051)
  t381 = extract<47:40>(v2051)
  t382 = extract<39:32>(v2051)
  t383 = extract<31:24>(v2051)
  t384 = extract<23:16>(v2051)
  t385 = extract<15:8>(v2051)
  t386 = extract<63:56>(v2053)
  t387 = extract<55:48>(v2053)
  t388 = extract<47:40>(v2053)
  t389 = extract<39:32>(v2053)
  t390 = extract<31:24>(v2053)
  t391 = extract<23:16>(v2053)
  t392 = extract<15:8>(v2053)
  t393 = extract<63:56>(v2055)
  t394 = extract<55:48>(v2055)
  t395 = extract<47:40>(v2055)
  t396 = extract<39:32>(v2055)
  t397 = extract<31:24>(v2055)
  t398 = extract<23:16>(v2055)
  t399 = extract<15:8>(v2055)
  t400 = extract<63:56>(v2057)
  t401 = extract<55:48>(v2057)
  t402 = extract<47:40>(v2057)
  t403 = extract<39:32>(v2057)
  t404 = extract<31:24>(v2057)
  t405 = extract<23:16>(v2057)
  t406 = extract<15:8>(v2057)
  t407 = extract<63:56>(v2403)
  t408 = extract<55:48>(v2403)
  t409 = extract<47:40>(v2403)
  t410 = extract<39:32>(v2403)
  t411 = extract<31:24>(v2403)
  t412 = extract<23:16>(v2403)
  t413 = extract<15:8>(v2403)
  t414 = extract<63:56>(v2059)
  t415 = extract<55:48>(v2059)
  t416 = extract<47:40>(v2059)
  t417 = extract<39:32>(v2059)
  t418 = extract<31:24>(v2059)
  t419 = extract<23:16>(v2059)
  t420 = extract<15:8>(v2059)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<63:56>(v2997)
  t429 = extract<55:48>(v2997)
  t430 = extract<47:40>(v2997)
  t431 = extract<39:32>(v2997)
  t432 = extract<31:24>(v2997)
  t433 = extract<23:16>(v2997)
  t434 = extract<15:8>(v2997)
  t435 = extract<63:56>(v3010)
  t436 = extract<55:48>(v3010)
  t437 = extract<47:40>(v3010)
  t438 = extract<39:32>(v3010)
  t439 = extract<31:24>(v3010)
  t440 = extract<23:16>(v3010)
  t441 = extract<15:8>(v3010)
  t442 = extract<63:56>(v3025)
  t443 = extract<55:48>(v3025)
  t444 = extract<47:40>(v3025)
  t445 = extract<39:32>(v3025)
  t446 = extract<31:24>(v3025)
  t447 = extract<23:16>(v3025)
  t448 = extract<15:8>(v3025)
  t449 = extract<63:56>(v3038)
  t450 = extract<55:48>(v3038)
  t451 = extract<47:40>(v3038)
  t452 = extract<39:32>(v3038)
  t453 = extract<31:24>(v3038)
  t454 = extract<23:16>(v3038)
  t455 = extract<15:8>(v3038)
  t456 = extract<63:56>(v3090)
  t457 = extract<55:48>(v3090)
  t458 = extract<47:40>(v3090)
  t459 = extract<39:32>(v3090)
  t460 = extract<31:24>(v3090)
  t461 = extract<23:16>(v3090)
  t462 = extract<15:8>(v3090)
  t463 = extract<63:56>(v3103)
  t464 = extract<55:48>(v3103)
  t465 = extract<47:40>(v3103)
  t466 = extract<39:32>(v3103)
  t467 = extract<31:24>(v3103)
  t468 = extract<23:16>(v3103)
  t469 = extract<15:8>(v3103)
  t470 = extract<63:56>(v3116)
  t471 = extract<55:48>(v3116)
  t472 = extract<47:40>(v3116)
  t473 = extract<39:32>(v3116)
  t474 = extract<31:24>(v3116)
  t475 = extract<23:16>(v3116)
  t476 = extract<15:8>(v3116)
  t477 = extract<63:56>(v3129)
  t478 = extract<55:48>(v3129)
  t479 = extract<47:40>(v3129)
  t480 = extract<39:32>(v3129)
  t481 = extract<31:24>(v3129)
  t482 = extract<23:16>(v3129)
  t483 = extract<15:8>(v3129)
  t484 = extract<63:56>(v3142)
  t485 = extract<55:48>(v3142)
  t486 = extract<47:40>(v3142)
  t487 = extract<39:32>(v3142)
  t488 = extract<31:24>(v3142)
  t489 = extract<23:16>(v3142)
  t490 = extract<15:8>(v3142)
  t491 = extract<63:56>(v7633)
  t492 = extract<55:48>(v7633)
  t493 = extract<47:40>(v7633)
  t494 = extract<39:32>(v7633)
  t495 = extract<31:24>(v7633)
  t496 = extract<23:16>(v7633)
  t497 = extract<15:8>(v7633)
  t498 = extract<63:56>(v7930)
  t499 = extract<55:48>(v7930)
  t500 = extract<47:40>(v7930)
  t501 = extract<39:32>(v7930)
  t502 = extract<31:24>(v7930)
  t503 = extract<23:16>(v7930)
  t504 = extract<15:8>(v7930)
  t505 = extract<63:56>(v7965)
  t506 = extract<55:48>(v7965)
  t507 = extract<47:40>(v7965)
  t508 = extract<39:32>(v7965)
  t509 = extract<31:24>(v7965)
  t510 = extract<23:16>(v7965)
  t511 = extract<15:8>(v7965)
  t512 = extract<63:56>(v8346)
  t513 = extract<55:48>(v8346)
  t514 = extract<47:40>(v8346)
  t515 = extract<39:32>(v8346)
  t516 = extract<31:24>(v8346)
  t517 = extract<23:16>(v8346)
  t518 = extract<15:8>(v8346)
  t519 = extract<63:56>(v7771)
  t520 = extract<55:48>(v7771)
  t521 = extract<47:40>(v7771)
  t522 = extract<39:32>(v7771)
  t523 = extract<31:24>(v7771)
  t524 = extract<23:16>(v7771)
  t525 = extract<15:8>(v7771)
  t526 = extract<63:56>(v8381)
  t527 = extract<55:48>(v8381)
  t528 = extract<47:40>(v8381)
  t529 = extract<39:32>(v8381)
  t530 = extract<31:24>(v8381)
  t531 = extract<23:16>(v8381)
  t532 = extract<15:8>(v8381)
  t533 = extract<63:56>(v8394)
  t534 = extract<55:48>(v8394)
  t535 = extract<47:40>(v8394)
  t536 = extract<39:32>(v8394)
  t537 = extract<31:24>(v8394)
  t538 = extract<23:16>(v8394)
  t539 = extract<15:8>(v8394)
  t540 = extract<63:56>(v8618)
  t541 = extract<55:48>(v8618)
  t542 = extract<47:40>(v8618)
  t543 = extract<39:32>(v8618)
  t544 = extract<31:24>(v8618)
  t545 = extract<23:16>(v8618)
  t546 = extract<15:8>(v8618)
  t547 = extract<63:56>(v8653)
  t548 = extract<55:48>(v8653)
  t549 = extract<47:40>(v8653)
  t550 = extract<39:32>(v8653)
  t551 = extract<31:24>(v8653)
  t552 = extract<23:16>(v8653)
  t553 = extract<15:8>(v8653)
  t554 = extract<63:56>(v8688)
  t555 = extract<55:48>(v8688)
  t556 = extract<47:40>(v8688)
  t557 = extract<39:32>(v8688)
  t558 = extract<31:24>(v8688)
  t559 = extract<23:16>(v8688)
  t560 = extract<15:8>(v8688)
  t561 = extract<63:56>(v8723)
  t562 = extract<55:48>(v8723)
  t563 = extract<47:40>(v8723)
  t564 = extract<39:32>(v8723)
  t565 = extract<31:24>(v8723)
  t566 = extract<23:16>(v8723)
  t567 = extract<15:8>(v8723)
  t568 = extract<63:56>(v8837)
  t569 = extract<55:48>(v8837)
  t570 = extract<47:40>(v8837)
  t571 = extract<39:32>(v8837)
  t572 = extract<31:24>(v8837)
  t573 = extract<23:16>(v8837)
  t574 = extract<15:8>(v8837)
  t575 = extract<63:56>(v9246)
  t576 = extract<55:48>(v9246)
  t577 = extract<47:40>(v9246)
  t578 = extract<39:32>(v9246)
  t579 = extract<31:24>(v9246)
  t580 = extract<23:16>(v9246)
  t581 = extract<15:8>(v9246)
  t582 = extract<63:56>(v9252)
  t583 = extract<55:48>(v9252)
  t584 = extract<47:40>(v9252)
  t585 = extract<39:32>(v9252)
  t586 = extract<31:24>(v9252)
  t587 = extract<23:16>(v9252)
  t588 = extract<15:8>(v9252)
  t589 = extract<63:56>(v9258)
  t590 = extract<55:48>(v9258)
  t591 = extract<47:40>(v9258)
  t592 = extract<39:32>(v9258)
  t593 = extract<31:24>(v9258)
  t594 = extract<23:16>(v9258)
  t595 = extract<15:8>(v9258)
  t596 = extract<63:56>(v9266)
  t597 = extract<55:48>(v9266)
  t598 = extract<47:40>(v9266)
  t599 = extract<39:32>(v9266)
  t600 = extract<31:24>(v9266)
  t601 = extract<23:16>(v9266)
  t602 = extract<15:8>(v9266)
  t603 = extract<63:56>(v9296)
  t604 = extract<55:48>(v9296)
  t605 = extract<47:40>(v9296)
  t606 = extract<39:32>(v9296)
  t607 = extract<31:24>(v9296)
  t608 = extract<23:16>(v9296)
  t609 = extract<15:8>(v9296)
  t610 = extract<63:56>(v9276)
  t611 = extract<55:48>(v9276)
  t612 = extract<47:40>(v9276)
  t613 = extract<39:32>(v9276)
  t614 = extract<31:24>(v9276)
  t615 = extract<23:16>(v9276)
  t616 = extract<15:8>(v9276)
  t617 = extract<63:56>(v9280)
  t618 = extract<55:48>(v9280)
  t619 = extract<47:40>(v9280)
  t620 = extract<39:32>(v9280)
  t621 = extract<31:24>(v9280)
  t622 = extract<23:16>(v9280)
  t623 = extract<15:8>(v9280)
  t624 = extract<63:56>(v9282)
  t625 = extract<55:48>(v9282)
  t626 = extract<47:40>(v9282)
  t627 = extract<39:32>(v9282)
  t628 = extract<31:24>(v9282)
  t629 = extract<23:16>(v9282)
  t630 = extract<15:8>(v9282)
  t631 = extract<63:56>(v9288)
  t632 = extract<55:48>(v9288)
  t633 = extract<47:40>(v9288)
  t634 = extract<39:32>(v9288)
  t635 = extract<31:24>(v9288)
  t636 = extract<23:16>(v9288)
  t637 = extract<15:8>(v9288)
  t638 = extract<63:56>(v9668)
  t639 = extract<55:48>(v9668)
  t640 = extract<47:40>(v9668)
  t641 = extract<39:32>(v9668)
  t642 = extract<31:24>(v9668)
  t643 = extract<23:16>(v9668)
  t644 = extract<15:8>(v9668)
  t645 = extract<63:56>(v9298)
  t646 = extract<55:48>(v9298)
  t647 = extract<47:40>(v9298)
  t648 = extract<39:32>(v9298)
  t649 = extract<31:24>(v9298)
  t650 = extract<23:16>(v9298)
  t651 = extract<15:8>(v9298)
  t652 = extract<63:56>(v9302)
  t653 = extract<55:48>(v9302)
  t654 = extract<47:40>(v9302)
  t655 = extract<39:32>(v9302)
  t656 = extract<31:24>(v9302)
  t657 = extract<23:16>(v9302)
  t658 = extract<15:8>(v9302)
  t659 = concat(v9359, v9360, v9361, v9362, v9363, v9364, v9365, v9366, v9340, v9341, v9342, v9343, v9344, v9345, v9346, v9347)
  t660 = concat(v9389, v9390, v9391, v9392, v9393, v9394, v9395, v9396, v9370, v9371, v9372, v9373, v9374, v9375, v9376, v9377)
  t661 = concat(v9430, v9431, v9432, v9433, v9434, v9435, v9436, v9437, v9419, v9420, v9421, v9422, v9423, v9424, v9425, v9426)
  t662 = concat(v9536, v9537, v9538, v9539, v9540, v9541, v9542, v9543, v9498, v9499, v9500, v9501, v9502, v9503, v9504, v9505)
  t663 = concat(v9726, v9727, v9728, v9729, v9730, v9731, v9732, v9733, v9715, v9716, v9717, v9718, v9719, v9720, v9721, v9722)
  t664 = concat(v9748, v9749, v9750, v9751, v9752, v9753, v9754, v9755, v9737, v9738, v9739, v9740, v9741, v9742, v9743, v9744)
  t665 = concat(v9789, v9790, v9791, v9792, v9793, v9794, v9795, v9796, v9770, v9771, v9772, v9773, v9774, v9775, v9776, v9777)
  t666 = concat(v9849, v9850, v9851, v9852, v9853, v9854, v9855, v9856, v9830, v9831, v9832, v9833, v9834, v9835, v9836, v9837)
  t667 = concat(v9879, v9880, v9881, v9882, v9883, v9884, v9885, v9886, v9860, v9861, v9862, v9863, v9864, v9865, v9866, v9867)
  t668 = concat(v9890, v9891, v9892, v9893, v9894, v9895, v9896, v9897, v9871, v9872, v9873, v9874, v9875, v9876, v9877, v9878)
  t669 = extract<63:56>(v11009)
  t670 = extract<55:48>(v11009)
  t671 = extract<47:40>(v11009)
  t672 = extract<39:32>(v11009)
  t673 = extract<31:24>(v11009)
  t674 = extract<23:16>(v11009)
  t675 = extract<15:8>(v11009)
  t676 = extract<63:56>(v11300)
  t677 = extract<55:48>(v11300)
  t678 = extract<47:40>(v11300)
  t679 = extract<39:32>(v11300)
  t680 = extract<31:24>(v11300)
  t681 = extract<23:16>(v11300)
  t682 = extract<15:8>(v11300)
  t683 = concat(v11314, v11315, v11316, v11317, v11318, v11319, v11320, v11321, v11303, v11304, v11305, v11306, v11307, v11308, v11309, v11310)
  t684 = extract<63:56>(v12173)
  t685 = extract<55:48>(v12173)
  t686 = extract<47:40>(v12173)
  t687 = extract<39:32>(v12173)
  t688 = extract<31:24>(v12173)
  t689 = extract<23:16>(v12173)
  t690 = extract<15:8>(v12173)
  t691 = extract<63:56>(v12211)
  t692 = extract<55:48>(v12211)
  t693 = extract<47:40>(v12211)
  t694 = extract<39:32>(v12211)
  t695 = extract<31:24>(v12211)
  t696 = extract<23:16>(v12211)
  t697 = extract<15:8>(v12211)
  t698 = extract<63:56>(v12223)
  t699 = extract<55:48>(v12223)
  t700 = extract<47:40>(v12223)
  t701 = extract<39:32>(v12223)
  t702 = extract<31:24>(v12223)
  t703 = extract<23:16>(v12223)
  t704 = extract<15:8>(v12223)
  t705 = extract<63:56>(v12231)
  t706 = extract<55:48>(v12231)
  t707 = extract<47:40>(v12231)
  t708 = extract<39:32>(v12231)
  t709 = extract<31:24>(v12231)
  t710 = extract<23:16>(v12231)
  t711 = extract<15:8>(v12231)
  t712 = extract<63:56>(v12261)
  t713 = extract<55:48>(v12261)
  t714 = extract<47:40>(v12261)
  t715 = extract<39:32>(v12261)
  t716 = extract<31:24>(v12261)
  t717 = extract<23:16>(v12261)
  t718 = extract<15:8>(v12261)
  t719 = extract<63:56>(v12245)
  t720 = extract<55:48>(v12245)
  t721 = extract<47:40>(v12245)
  t722 = extract<39:32>(v12245)
  t723 = extract<31:24>(v12245)
  t724 = extract<23:16>(v12245)
  t725 = extract<15:8>(v12245)
  t726 = extract<63:56>(v12247)
  t727 = extract<55:48>(v12247)
  t728 = extract<47:40>(v12247)
  t729 = extract<39:32>(v12247)
  t730 = extract<31:24>(v12247)
  t731 = extract<23:16>(v12247)
  t732 = extract<15:8>(v12247)
  t733 = extract<63:56>(v12253)
  t734 = extract<55:48>(v12253)
  t735 = extract<47:40>(v12253)
  t736 = extract<39:32>(v12253)
  t737 = extract<31:24>(v12253)
  t738 = extract<23:16>(v12253)
  t739 = extract<15:8>(v12253)
  t740 = extract<63:56>(v12622)
  t741 = extract<55:48>(v12622)
  t742 = extract<47:40>(v12622)
  t743 = extract<39:32>(v12622)
  t744 = extract<31:24>(v12622)
  t745 = extract<23:16>(v12622)
  t746 = extract<15:8>(v12622)
  t747 = extract<63:56>(v12263)
  t748 = extract<55:48>(v12263)
  t749 = extract<47:40>(v12263)
  t750 = extract<39:32>(v12263)
  t751 = extract<31:24>(v12263)
  t752 = extract<23:16>(v12263)
  t753 = extract<15:8>(v12263)
  t754 = extract<63:56>(v13011)
  t755 = extract<55:48>(v13011)
  t756 = extract<47:40>(v13011)
  t757 = extract<39:32>(v13011)
  t758 = extract<31:24>(v13011)
  t759 = extract<23:16>(v13011)
  t760 = extract<15:8>(v13011)
  t761 = extract<63:56>(v13585)
  t762 = extract<55:48>(v13585)
  t763 = extract<47:40>(v13585)
  t764 = extract<39:32>(v13585)
  t765 = extract<31:24>(v13585)
  t766 = extract<23:16>(v13585)
  t767 = extract<15:8>(v13585)
  t768 = extract<63:56>(v13613)
  t769 = extract<55:48>(v13613)
  t770 = extract<47:40>(v13613)
  t771 = extract<39:32>(v13613)
  t772 = extract<31:24>(v13613)
  t773 = extract<23:16>(v13613)
  t774 = extract<15:8>(v13613)
  t775 = extract<63:56>(v13639)
  t776 = extract<55:48>(v13639)
  t777 = extract<47:40>(v13639)
  t778 = extract<39:32>(v13639)
  t779 = extract<31:24>(v13639)
  t780 = extract<23:16>(v13639)
  t781 = extract<15:8>(v13639)
  t782 = extract<63:56>(v13652)
  t783 = extract<55:48>(v13652)
  t784 = extract<47:40>(v13652)
  t785 = extract<39:32>(v13652)
  t786 = extract<31:24>(v13652)
  t787 = extract<23:16>(v13652)
  t788 = extract<15:8>(v13652)
  t789 = extract<63:56>(v13667)
  t790 = extract<55:48>(v13667)
  t791 = extract<47:40>(v13667)
  t792 = extract<39:32>(v13667)
  t793 = extract<31:24>(v13667)
  t794 = extract<23:16>(v13667)
  t795 = extract<15:8>(v13667)
  t796 = extract<63:56>(v13665)
  t797 = extract<55:48>(v13665)
  t798 = extract<47:40>(v13665)
  t799 = extract<39:32>(v13665)
  t800 = extract<31:24>(v13665)
  t801 = extract<23:16>(v13665)
  t802 = extract<15:8>(v13665)
  t803 = extract<63:56>(v13831)
  t804 = extract<55:48>(v13831)
  t805 = extract<47:40>(v13831)
  t806 = extract<39:32>(v13831)
  t807 = extract<31:24>(v13831)
  t808 = extract<23:16>(v13831)
  t809 = extract<15:8>(v13831)
  t810 = extract<63:56>(v14158)
  t811 = extract<55:48>(v14158)
  t812 = extract<47:40>(v14158)
  t813 = extract<39:32>(v14158)
  t814 = extract<31:24>(v14158)
  t815 = extract<23:16>(v14158)
  t816 = extract<15:8>(v14158)
  t817 = extract<63:56>(v14208)
  t818 = extract<55:48>(v14208)
  t819 = extract<47:40>(v14208)
  t820 = extract<39:32>(v14208)
  t821 = extract<31:24>(v14208)
  t822 = extract<23:16>(v14208)
  t823 = extract<15:8>(v14208)
  t824 = extract<63:56>(v14228)
  t825 = extract<55:48>(v14228)
  t826 = extract<47:40>(v14228)
  t827 = extract<39:32>(v14228)
  t828 = extract<31:24>(v14228)
  t829 = extract<23:16>(v14228)
  t830 = extract<15:8>(v14228)
  t831 = (v14208 - v14199)
  t832 = (extract<31:0>(v14228) + zext<?>(v14248))
  t833 = extract<63:56>(v14266)
  t834 = extract<55:48>(v14266)
  t835 = extract<47:40>(v14266)
  t836 = extract<39:32>(v14266)
  t837 = extract<31:24>(v14265)
  t838 = extract<23:16>(v14265)
  t839 = extract<15:8>(v14265)
  t840 = (v14473 - 0xa)
  t841 = ((0x5fff + v14265) + zext<?>(v14482))
  t842 = extract<63:56>(v14539)
  t843 = extract<55:48>(v14539)
  t844 = extract<47:40>(v14539)
  t845 = extract<39:32>(v14539)
  t846 = extract<31:24>(v14539)
  t847 = extract<23:16>(v14539)
  t848 = extract<15:8>(v14539)
  t849 = (v16038 - v14208)
  t850 = ((0x5fff + v14265) + zext<?>(v16047))
  t851 = extract<63:56>(v16092)
  t852 = extract<55:48>(v16092)
  t853 = extract<47:40>(v16092)
  t854 = extract<39:32>(v16092)
  t855 = extract<31:24>(v16092)
  t856 = extract<23:16>(v16092)
  t857 = extract<15:8>(v16092)
  t858 = extract<63:56>(v16198)
  t859 = extract<55:48>(v16198)
  t860 = extract<47:40>(v16198)
  t861 = extract<39:32>(v16198)
  t862 = extract<31:24>(v16198)
  t863 = extract<23:16>(v16198)
  t864 = extract<15:8>(v16198)
  t865 = (v16272 - 0x10)
  t866 = ((v14265 + 0x5fff) + zext<?>(v16281))
  t867 = (extract<31:0>(v18605) & 0x3e14d80)
  t868 = (v18620 - v18589)
  t869 = (extract<31:0>(v18642) | v18612)
  t870 = (v18589 - v18554)
  t871 = (extract<31:0>(v18598) + zext<?>(v18654))
  t872 = (v18660 - v18644)
  t873 = (v18669 + 0x3f0a6c0)
  t874 = extract<63:56>(v18832)
  t875 = extract<55:48>(v18832)
  t876 = extract<47:40>(v18832)
  t877 = extract<39:32>(v18832)
  t878 = extract<31:24>(v18832)
  t879 = extract<23:16>(v18832)
  t880 = extract<15:8>(v18832)
  t881 = extract<63:56>(v18929)
  t882 = extract<55:48>(v18929)
  t883 = extract<47:40>(v18929)
  t884 = extract<39:32>(v18929)
  t885 = extract<31:24>(v18929)
  t886 = extract<23:16>(v18929)
  t887 = extract<15:8>(v18929)
  t888 = extract<63:56>(v19582)
  t889 = extract<55:48>(v19582)
  t890 = extract<47:40>(v19582)
  t891 = extract<39:32>(v19582)
  t892 = extract<31:24>(v19582)
  t893 = extract<23:16>(v19582)
  t894 = extract<15:8>(v19582)
  t895 = (v19780 - v19784)
  t896 = (v19773 - v14158)
  t897 = extract<63:56>(v19860)
  t898 = extract<55:48>(v19860)
  t899 = extract<47:40>(v19860)
  t900 = extract<39:32>(v19860)
  t901 = extract<31:24>(v19860)
  t902 = extract<23:16>(v19860)
  t903 = extract<15:8>(v19860)
  t904 = extract<63:56>(v19873)
  t905 = extract<55:48>(v19873)
  t906 = extract<47:40>(v19873)
  t907 = extract<39:32>(v19873)
  t908 = extract<31:24>(v19873)
  t909 = extract<23:16>(v19873)
  t910 = extract<15:8>(v19873)
  t911 = extract<63:56>(v19165)
  t912 = extract<55:48>(v19165)
  t913 = extract<47:40>(v19165)
  t914 = extract<39:32>(v19165)
  t915 = extract<31:24>(v19165)
  t916 = extract<23:16>(v19165)
  t917 = extract<15:8>(v19165)
  t918 = extract<63:56>(v19934)
  t919 = extract<55:48>(v19934)
  t920 = extract<47:40>(v19934)
  t921 = extract<39:32>(v19934)
  t922 = extract<31:24>(v19934)
  t923 = extract<23:16>(v19934)
  t924 = extract<15:8>(v19934)
  t925 = ((0x5fff + extract<31:0>(v14228)) + zext<?>(v19837))
  t926 = extract<63:56>(v19754)
  t927 = extract<55:48>(v19754)
  t928 = extract<47:40>(v19754)
  t929 = extract<39:32>(v19754)
  t930 = extract<31:24>(v19754)
  t931 = extract<23:16>(v19754)
  t932 = extract<15:8>(v19754)
  t933 = (v19949 + 0xdff)
  t934 = (v19978 - 0x18)
  t935 = ((v19969 + extract<31:0>(v19833)) + zext<?>(v19987))
  t936 = extract<63:56>(v20036)
  t937 = extract<55:48>(v20036)
  t938 = extract<47:40>(v20036)
  t939 = extract<39:32>(v20036)
  t940 = extract<31:24>(v20036)
  t941 = extract<23:16>(v20036)
  t942 = extract<15:8>(v20036)
  t943 = extract<63:56>(v20274)
  t944 = extract<55:48>(v20274)
  t945 = extract<47:40>(v20274)
  t946 = extract<39:32>(v20274)
  t947 = extract<31:24>(v20274)
  t948 = extract<23:16>(v20274)
  t949 = extract<15:8>(v20274)
  t950 = extract<63:56>(v20321)
  t951 = extract<55:48>(v20321)
  t952 = extract<47:40>(v20321)
  t953 = extract<39:32>(v20321)
  t954 = extract<31:24>(v20321)
  t955 = extract<23:16>(v20321)
  t956 = extract<15:8>(v20321)
  t957 = extract<63:56>(v20394)
  t958 = extract<55:48>(v20394)
  t959 = extract<47:40>(v20394)
  t960 = extract<39:32>(v20394)
  t961 = extract<31:24>(v20394)
  t962 = extract<23:16>(v20394)
  t963 = extract<15:8>(v20394)
  t964 = extract<63:56>(v20642)
  t965 = extract<55:48>(v20642)
  t966 = extract<47:40>(v20642)
  t967 = extract<39:32>(v20642)
  t968 = extract<31:24>(v20642)
  t969 = extract<23:16>(v20642)
  t970 = extract<15:8>(v20642)
  t971 = extract<63:56>(v20671)
  t972 = extract<55:48>(v20671)
  t973 = extract<47:40>(v20671)
  t974 = extract<39:32>(v20671)
  t975 = extract<31:24>(v20671)
  t976 = extract<23:16>(v20671)
  t977 = extract<15:8>(v20671)
  t978 = extract<63:56>(v20688)
  t979 = extract<55:48>(v20688)
  t980 = extract<47:40>(v20688)
  t981 = extract<39:32>(v20688)
  t982 = extract<31:24>(v20688)
  t983 = extract<23:16>(v20688)
  t984 = extract<15:8>(v20688)
  t985 = extract<63:56>(v20817)
  t986 = extract<55:48>(v20817)
  t987 = extract<47:40>(v20817)
  t988 = extract<39:32>(v20817)
  t989 = extract<31:24>(v20817)
  t990 = extract<23:16>(v20817)
  t991 = extract<15:8>(v20817)
  t992 = (v21182 - v21189)
  t993 = (extract<31:0>(v21206) & extract<31:0>(v21129))
  t994 = extract<63:56>(v21256)
  t995 = extract<55:48>(v21256)
  t996 = extract<47:40>(v21256)
  t997 = extract<39:32>(v21256)
  t998 = extract<31:24>(v21256)
  t999 = extract<23:16>(v21256)
  t1000 = extract<15:8>(v21256)
  t1001 = extract<63:56>(v21282)
  t1002 = extract<55:48>(v21282)
  t1003 = extract<47:40>(v21282)
  t1004 = extract<39:32>(v21282)
  t1005 = extract<31:24>(v21282)
  t1006 = extract<23:16>(v21282)
  t1007 = extract<15:8>(v21282)
  t1008 = extract<63:56>(v21342)
  t1009 = extract<55:48>(v21342)
  t1010 = extract<47:40>(v21342)
  t1011 = extract<39:32>(v21342)
  t1012 = extract<31:24>(v21342)
  t1013 = extract<23:16>(v21342)
  t1014 = extract<15:8>(v21342)
  t1015 = extract<63:56>(v21515)
  t1016 = extract<55:48>(v21515)
  t1017 = extract<47:40>(v21515)
  t1018 = extract<39:32>(v21515)
  t1019 = extract<31:24>(v21515)
  t1020 = extract<23:16>(v21515)
  t1021 = extract<15:8>(v21515)
  t1022 = extract<63:56>(v21611)
  t1023 = extract<55:48>(v21611)
  t1024 = extract<47:40>(v21611)
  t1025 = extract<39:32>(v21611)
  t1026 = extract<31:24>(v21611)
  t1027 = extract<23:16>(v21611)
  t1028 = extract<15:8>(v21611)
  t1029 = extract<63:56>(v21796)
  t1030 = extract<55:48>(v21796)
  t1031 = extract<47:40>(v21796)
  t1032 = extract<39:32>(v21796)
  t1033 = extract<31:24>(v21796)
  t1034 = extract<23:16>(v21796)
  t1035 = extract<15:8>(v21796)
  t1036 = (((v21922 == 0) ? 0x1 : 0x0) & 0x54)
  t1037 = zext<?>(v21953)
  t1038 = extract<63:56>(v21955)
  t1039 = extract<55:48>(v21955)
  t1040 = extract<47:40>(v21955)
  t1041 = extract<39:32>(v21955)
  t1042 = extract<31:24>(v21954)
  t1043 = extract<23:16>(v21954)
  t1044 = extract<15:8>(v21954)
  t1045 = extract<63:56>(v21968)
  t1046 = extract<55:48>(v21968)
  t1047 = extract<47:40>(v21968)
  t1048 = extract<39:32>(v21968)
  t1049 = extract<63:56>(v22089)
  t1050 = extract<55:48>(v22089)
  t1051 = extract<47:40>(v22089)
  t1052 = extract<39:32>(v22089)
  t1053 = extract<31:24>(v22089)
  t1054 = extract<23:16>(v22089)
  t1055 = extract<15:8>(v22089)
  t1056 = extract<63:56>(v22104)
  t1057 = extract<55:48>(v22104)
  t1058 = extract<47:40>(v22104)
  t1059 = extract<39:32>(v22104)
  t1060 = extract<31:24>(v22104)
  t1061 = extract<23:16>(v22104)
  t1062 = extract<15:8>(v22104)
  t1063 = extract<63:56>(v22117)
  t1064 = extract<55:48>(v22117)
  t1065 = extract<47:40>(v22117)
  t1066 = extract<39:32>(v22117)
  t1067 = extract<31:24>(v22117)
  t1068 = extract<23:16>(v22117)
  t1069 = extract<15:8>(v22117)
  t1070 = extract<63:56>(v22169)
  t1071 = extract<55:48>(v22169)
  t1072 = extract<47:40>(v22169)
  t1073 = extract<39:32>(v22169)
  t1074 = extract<31:24>(v22169)
  t1075 = extract<23:16>(v22169)
  t1076 = extract<15:8>(v22169)
  t1077 = extract<63:56>(v22182)
  t1078 = extract<55:48>(v22182)
  t1079 = extract<47:40>(v22182)
  t1080 = extract<39:32>(v22182)
  t1081 = extract<31:24>(v22182)
  t1082 = extract<23:16>(v22182)
  t1083 = extract<15:8>(v22182)
  t1084 = extract<63:56>(v22364)
  t1085 = extract<55:48>(v22364)
  t1086 = extract<47:40>(v22364)
  t1087 = extract<39:32>(v22364)
  t1088 = extract<31:24>(v22364)
  t1089 = extract<23:16>(v22364)
  t1090 = extract<15:8>(v22364)
  t1091 = extract<63:56>((v22364 + v23160))
  t1092 = extract<55:48>((v22364 + v23160))
  t1093 = extract<47:40>((v22364 + v23160))
  t1094 = extract<39:32>((v22364 + v23160))
  t1095 = extract<31:24>((v22364 + v23160))
  t1096 = extract<23:16>((v22364 + v23160))
  t1097 = extract<15:8>((v22364 + v23160))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140045505: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14217e86a: mov rbp, rsp
    rbp = v2770;

    // 0x14217e874: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x14217e87c: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14217e888: mov rcx, rdx
    rcx = v2796;

    // 0x14217e88b: mov r13, rdx
    r13 = v2796;

    // 0x14217e88e: sub rcx, r11
    rcx = t1;

    // 0x14217e8cc: mov r9, rsi
    r9 = v2860;

    // 0x14217e8f4: mov rax, rdi
    rax = v2794;

    // 0x14217e8fd: mov r10, r9
    r10 = v2862;

    // 0x14217e900: or rdx, r14
    rdx = v2915;

    // 0x14217e931: mov r8, rdx
    r8 = v2924;

    // 0x14217e934: imul r8, rcx
    r8 = v2802;

    // 0x14217e938: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x14217e943: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x14217e94f: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x14217e960: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x14217e96c: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x14217e97b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14217e987: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14217e996: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14217e9a5: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x14217e9b4: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14217e9c3: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14217e9d2: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14217e9e1: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14217e9f4: sub rcx, rdi
    rcx = t2;

    // 0x14217ea01: add rcx, rax
    rcx = t3;

    // 0x14217ea04: mov r9, rcx
    r9 = v3167;

    // 0x14217ea07: mov r15, r10
    r15 = v2922;

    // 0x14217ea0e: imul r9, r10
    r9 = v3175;

    // 0x14217ea12: mov r10, rsi
    r10 = v2970;

    // 0x14217ea15: sub r10, r9
    r10 = t4;

    // 0x14217ea18: sub rcx, r9
    rcx = t5;

    // 0x14217ea2c: add r11, rax
    r11 = t6;

    // 0x14217ea2f: add r11, r9
    r11 = t7;

    // 0x14217ea32: mov rax, qword ptr [rbp - 0x30]
    rax = v2881;

    // 0x14217ea3a: sub rcx, r10
    rcx = v3204;

    // 0x14217ea3d: add r11, r10
    r11 = v3241;

    // 0x14217ea40: mov r9, r13
    r9 = v2800;

    // 0x14217ea46: imul rdx, r9
    rdx = v3273;

    // 0x14217ea72: mov rcx, r9
    rcx = v3325;

    // 0x14217ea75: imul rcx, r15
    rcx = v3333;

    // 0x14217ea7f: mov rdx, qword ptr [rbp - 8]
    rdx = v3214;

    // 0x14217ea8d: sub r9, rsi
    r9 = v3347;

    // 0x14217ea90: add rcx, rsi
    rcx = v3365;

    // 0x14217eabc: mov r12, rax
    r12 = v3419;

    // 0x14217eac3: mov rdx, r12
    rdx = v3434;

    // 0x14217eaf2: mov r14, r10
    r14 = v3285;

    // 0x14217eafc: mov r11, r8
    r11 = v3155;

    // 0x14217eb09: mov r9, rsi
    r9 = v3501;

    // 0x14217eb20: mov r8, rsi
    r8 = v3562;

    // 0x14217eb7c: or r14, r8
    r14 = v3724;

    // 0x14217eba1: or r14, r11
    r14 = v3773;

    // 0x14217ebae: mov rdi, r14
    rdi = v3789;

    // 0x14217ebb1: xor rdi, r9
    rdi = v3796;

    // 0x14217ebb8: mov rcx, rdi
    rcx = v3807;

    // 0x14217ebbf: mov rax, rdi
    rax = v3807;

    // 0x14217ebd3: mov r15, r14
    r15 = v3789;

    // 0x14217ebd6: xor r15, rsi
    r15 = v3836;

    // 0x14217ebdd: mov rcx, r15
    rcx = v3847;

    // 0x14217ebe4: mov rdx, r15
    rdx = v3847;

    // 0x14217ebff: mov r9, rdx
    r9 = v3894;

    // 0x14217ec19: mov rsi, r14
    rsi = v3789;

    // 0x14217ec1c: xor rsi, rax
    rsi = v3916;

    // 0x14217ec23: mov rcx, rsi
    rcx = v3927;

    // 0x14217ec2a: mov rdi, rsi
    rdi = v3927;

    // 0x14217ec51: or rcx, rdx
    rcx = v3909;

    // 0x14217ec61: mov rsi, r14
    rsi = v3789;

    // 0x14217ec64: xor rsi, rdx
    rsi = v4010;

    // 0x14217ec6b: mov rcx, rsi
    rcx = v4021;

    // 0x14217ec72: mov rdi, rsi
    rdi = v4021;

    // 0x14217eca1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3454;

    // 0x14217eca5: imul rdx, rcx
    rdx = v4100;

    // 0x14217ecb7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2911;

    // 0x14217ecbe: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3401;

    // 0x14217ecf3: imul rsi, qword ptr [rbp - 0x18]
    rsi = v4142;

    // 0x14217ed06: or rbx, r8
    rbx = v3724;

    // 0x14217ed16: or rbx, r11
    rbx = v3773;

    // 0x14217ed23: mov r8, rbx
    r8 = v4228;

    // 0x14217ed26: xor r8, rdx
    r8 = v4235;

    // 0x14217ed2d: mov rcx, r8
    rcx = v4246;

    // 0x14217ed34: mov r10, r8
    r10 = v4246;

    // 0x14217ed45: mov r11, r10
    r11 = v4282;

    // 0x14217ed52: mov r8, rbx
    r8 = v4228;

    // 0x14217ed55: xor r8, rdx
    r8 = v4288;

    // 0x14217ed5c: mov rcx, r8
    rcx = v4299;

    // 0x14217ed63: mov r10, r8
    r10 = v4299;

    // 0x14217ed77: mov r15, r11
    r15 = v4286;

    // 0x14217ed91: mov r10, rbx
    r10 = v4228;

    // 0x14217ed9b: xor r10, rdx
    r10 = v4357;

    // 0x14217eda2: mov rcx, r10
    rcx = v4379;

    // 0x14217eda9: mov r11, r10
    r11 = v4379;

    // 0x14217edd0: or rcx, r8
    rcx = v4350;

    // 0x14217ede0: xor rbx, r8
    rbx = v4462;

    // 0x14217ede7: mov rcx, rbx
    rcx = v4471;

    // 0x14217edee: mov r11, rbx
    r11 = v4471;

    // 0x14217ee1d: imul rdi, rcx
    rdi = v4169;

    // 0x14217ee41: mov r8, qword ptr [rbp - 0x50]
    r8 = v3051;

    // 0x14217ee45: mov rdx, r8
    rdx = v4590;

    // 0x14217ee5d: mov r11, qword ptr [rbp - 0x48]
    r11 = v2911;

    // 0x14217ee67: mov rax, qword ptr [rbp - 0x30]
    rax = v2881;

    // 0x14217ee72: sub rdx, rcx
    rdx = v4642;

    // 0x14217ee82: mov r12, qword ptr [rbp - 0x28]
    r12 = v3401;

    // 0x14217ee89: mov r10, r8
    r10 = v4590;

    // 0x14217ee93: add r12, rcx
    r12 = v4688;

    // 0x14217ee96: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2827;

    // 0x14217ee9e: add r12, rdi
    r12 = v4696;

    // 0x14217eecb: mov r15, qword ptr [rbp - 0x18]
    r15 = v2922;

    // 0x14217eecf: imul rcx, r15
    rcx = v4746;

    // 0x14217ef07: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3064;

    // 0x14217ef0e: sub rdx, rsi
    rdx = v4808;

    // 0x14217ef24: add rcx, rsi
    rcx = v4844;

    // 0x14217ef38: add rdx, rdi
    rdx = v4862;

    // 0x14217ef49: mov rdx, r10
    rdx = v4678;

    // 0x14217ef73: mov r10, qword ptr [rbp - 0x20]
    r10 = v4082;

    // 0x14217ef77: imul rsi, r10
    rsi = v4926;

    // 0x14217ef7f: mov rcx, r12
    rcx = v4940;

    // 0x14217ef85: mov rdi, rcx
    rdi = v4944;

    // 0x14217ef8e: imul rdi, r15
    rdi = v4954;

    // 0x14217ef96: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3116;

    // 0x14217ef9d: sub rsi, rbx
    rsi = t8;

    // 0x14217efa0: mov rax, qword ptr [rbp - 8]
    rax = v3214;

    // 0x14217efa4: add rax, rsi
    rax = t9;

    // 0x14217efa7: imul rax, r10
    rax = v4988;

    // 0x14217efab: mov r8, rcx
    r8 = v4944;

    // 0x14217efae: sub r8, rax
    r8 = t10;

    // 0x14217efb1: add rax, rbx
    rax = t11;

    // 0x14217efb4: imul r8, r15
    r8 = v5002;

    // 0x14217efda: mov rax, r10
    rax = v4934;

    // 0x14217efdd: imul r8, r10
    r8 = v5046;

    // 0x14217efe1: mov rdi, rcx
    rdi = v4944;

    // 0x14217efea: imul rdi, r15
    rdi = v5062;

    // 0x14217eff2: mov r8, r10
    r8 = v4934;

    // 0x14217eff5: imul r8, rsi
    r8 = v4978;

    // 0x14217eff9: mov r10, rcx
    r10 = v4944;

    // 0x14217effc: sub r10, r8
    r10 = t12;

    // 0x14217efff: add r8, rbx
    r8 = t13;

    // 0x14217f002: imul r10, r15
    r10 = v5092;

    // 0x14217f027: imul rdx, rax
    rdx = v5138;

    // 0x14217f02b: mov rdi, rcx
    rdi = v4944;

    // 0x14217f034: imul rdi, r15
    rdi = v5152;

    // 0x14217f048: add rdi, rsi
    rdi = t14;

    // 0x14217f055: add rsi, rdi
    rsi = t15;

    // 0x14217f058: imul rsi, rax
    rsi = v5193;

    // 0x14217f05c: add rbx, rsi
    rbx = t16;

    // 0x14217f05f: sub rcx, rsi
    rcx = t17;

    // 0x14217f062: imul rcx, r15
    rcx = v5213;

    // 0x14217f105: mov r8, rdi
    r8 = v5335;

    // 0x14217f13c: mov r10, rdi
    r10 = v5375;

    // 0x14217f15c: mov r12, r8
    r12 = v5444;

    // 0x14217f170: xor r14, rdi
    r14 = v5473;

    // 0x14217f177: mov rcx, r14
    rcx = v5482;

    // 0x14217f17e: mov r8, r14
    r8 = v5482;

    // 0x14217f1a8: mov rax, qword ptr [rbp - 0xc8]
    rax = v3285;

    // 0x14217f1af: mov r9, rax
    r9 = v5561;

    // 0x14217f1b2: xor r9, r8
    r9 = v5559;

    // 0x14217f1b9: mov rcx, r9
    rcx = v5572;

    // 0x14217f1c0: mov rdi, r9
    rdi = v5572;

    // 0x14217f1d4: mov r11, rax
    r11 = v5561;

    // 0x14217f1d7: mov r14, rax
    r14 = v5561;

    // 0x14217f1da: xor r11, r10
    r11 = v5601;

    // 0x14217f1e1: mov rcx, r11
    rcx = v5614;

    // 0x14217f1e8: mov rax, r11
    rax = v5614;

    // 0x14217f21a: mov r9, r14
    r9 = v5605;

    // 0x14217f21d: xor r9, rdi
    r9 = v5681;

    // 0x14217f224: mov rcx, r9
    rcx = v5692;

    // 0x14217f22b: mov r10, r9
    r10 = v5692;

    // 0x14217f256: mov r10, r14
    r10 = v5605;

    // 0x14217f259: xor r10, r9
    r10 = v5748;

    // 0x14217f260: mov rcx, r10
    rcx = v5759;

    // 0x14217f267: mov r11, r10
    r11 = v5759;

    // 0x14217f28b: mov r8, qword ptr [rbp - 0x38]
    r8 = v2827;

    // 0x14217f2c6: mov rsi, rax
    rsi = v5828;

    // 0x14217f2e2: mov r12, qword ptr [rbp - 0x48]
    r12 = v2911;

    // 0x14217f309: add rdx, rax
    rdx = v5936;

    // 0x14217f313: mov rax, qword ptr [rbp - 8]
    rax = v5454;

    // 0x14217f31f: mov rax, qword ptr [rbp - 0x10]
    rax = v5511;

    // 0x14217f344: mov r14, rdx
    r14 = v6036;

    // 0x14217f355: mov r8, qword ptr [rbp - 0x98]
    r8 = v3077;

    // 0x14217f35c: mov rdx, r8
    rdx = v6058;

    // 0x14217f35f: xor rdx, rdi
    rdx = v6056;

    // 0x14217f366: mov rcx, rdx
    rcx = v6069;

    // 0x14217f36d: mov rsi, rdx
    rsi = v6069;

    // 0x14217f384: mov r10, r8
    r10 = v6058;

    // 0x14217f387: xor r10, r9
    r10 = v6105;

    // 0x14217f38e: mov rcx, r10
    rcx = v6116;

    // 0x14217f395: mov rdx, r10
    rdx = v6116;

    // 0x14217f3b7: mov r9, r8
    r9 = v6058;

    // 0x14217f3ba: xor r9, rdi
    r9 = v6167;

    // 0x14217f3c1: mov rcx, r9
    rcx = v6178;

    // 0x14217f3c8: mov r10, r9
    r10 = v6178;

    // 0x14217f3df: mov rbx, rcx
    rbx = v6209;

    // 0x14217f407: imul rax, r14
    rax = v6012;

    // 0x14217f40e: mov r15, r12
    r15 = v5906;

    // 0x14217f411: mov r12, qword ptr [rbp - 0x18]
    r12 = v2922;

    // 0x14217f429: imul rsi, rcx
    rsi = v6297;

    // 0x14217f42d: mov rcx, rbx
    rcx = v6216;

    // 0x14217f440: mov r9, r8
    r9 = v6058;

    // 0x14217f443: mov r14, r8
    r14 = v6058;

    // 0x14217f446: xor r9, rdi
    r9 = v6320;

    // 0x14217f44d: mov rcx, r9
    rcx = v6333;

    // 0x14217f454: mov r10, r9
    r10 = v6333;

    // 0x14217f465: mov r8, r12
    r8 = v6275;

    // 0x14217f491: mov r8, rdi
    r8 = v6415;

    // 0x14217f4a2: mov r9, r14
    r9 = v6324;

    // 0x14217f4a5: xor r9, rdi
    r9 = v6435;

    // 0x14217f4ac: mov rcx, r9
    rcx = v6446;

    // 0x14217f4b3: mov r10, r9
    r10 = v6446;

    // 0x14217f4de: add r13, rsi
    r13 = v6493;

    // 0x14217f4eb: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3155;

    // 0x14217f4f2: mov rsi, r8
    rsi = v6533;

    // 0x14217f4f5: xor rsi, rdx
    rsi = v6531;

    // 0x14217f4fc: mov rcx, rsi
    rcx = v6544;

    // 0x14217f503: mov rax, rsi
    rax = v6544;

    // 0x14217f517: mov r9, r8
    r9 = v6533;

    // 0x14217f51a: xor r9, rdi
    r9 = v6573;

    // 0x14217f521: mov rcx, r9
    rcx = v6584;

    // 0x14217f528: mov r10, r9
    r10 = v6584;

    // 0x14217f55a: mov rdi, r8
    rdi = v6533;

    // 0x14217f55d: xor rdi, rsi
    rdi = v6651;

    // 0x14217f564: mov rcx, rdi
    rcx = v6662;

    // 0x14217f56b: mov r9, rdi
    r9 = v6662;

    // 0x14217f596: mov r9, r8
    r9 = v6533;

    // 0x14217f599: xor r9, rdi
    r9 = v6718;

    // 0x14217f5a0: mov rcx, r9
    rcx = v6729;

    // 0x14217f5a7: mov r10, r9
    r10 = v6729;

    // 0x14217f5cb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2881;

    // 0x14217f5ff: mov r8, rax
    r8 = v6848;

    // 0x14217f610: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4228;

    // 0x14217f617: xor rdx, rax
    rdx = v6868;

    // 0x14217f61e: mov rcx, rdx
    rcx = v6879;

    // 0x14217f625: mov rsi, rdx
    rsi = v6879;

    // 0x14217f641: mov rcx, rsi
    rcx = v6919;

    // 0x14217f647: sub rcx, r14
    rcx = v6939;

    // 0x14217f661: mov rax, r11
    rax = v5830;

    // 0x14217f664: mov r9, r11
    r9 = v5830;

    // 0x14217f667: xor r9, rdi
    r9 = v6965;

    // 0x14217f66e: mov rcx, r9
    rcx = v6978;

    // 0x14217f675: mov rsi, r9
    rsi = v6978;

    // 0x14217f689: mov rbx, rax
    rbx = v6967;

    // 0x14217f68c: xor rbx, r11
    rbx = v7007;

    // 0x14217f693: mov rcx, rbx
    rcx = v7018;

    // 0x14217f69a: mov rdx, rbx
    rdx = v7018;

    // 0x14217f6cc: mov rdi, rax
    rdi = v6967;

    // 0x14217f6cf: xor rdi, rsi
    rdi = v7085;

    // 0x14217f6d6: mov rcx, rdi
    rcx = v7096;

    // 0x14217f6dd: mov r9, rdi
    r9 = v7096;

    // 0x14217f702: mov r12, r15
    r12 = v6273;

    // 0x14217f708: mov r8, qword ptr [rbp - 0x38]
    r8 = v2827;

    // 0x14217f713: add rsi, r13
    rsi = v6523;

    // 0x14217f73f: mov rbx, rax
    rbx = v6967;

    // 0x14217f749: xor rax, r8
    rax = v7211;

    // 0x14217f750: mov rcx, rax
    rcx = v7233;

    // 0x14217f757: mov r15, rax
    r15 = v7233;

    // 0x14217f77d: mov r15, rcx
    r15 = v7297;

    // 0x14217f78a: mov rax, rbx
    rax = v7213;

    // 0x14217f78d: xor rax, r8
    rax = v7301;

    // 0x14217f794: mov rcx, rax
    rcx = v7312;

    // 0x14217f79b: mov rbx, rax
    rbx = v7312;

    // 0x14217f7bd: sub rbx, r14
    rbx = v7379;

    // 0x14217f7c0: sub rbx, r10
    rbx = v7387;

    // 0x14217f7c3: sub rbx, rdi
    rbx = v7395;

    // 0x14217f7da: add rsi, rdi
    rsi = v7421;

    // 0x14217f7ee: mov rdi, r15
    rdi = v7343;

    // 0x14217f7f5: add rax, rcx
    rax = v7439;

    // 0x14217f80a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2997;

    // 0x14217f811: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3025;

    // 0x14217f818: sub r15, rsi
    r15 = t18;

    // 0x14217f81b: mov r8, qword ptr [rbp - 0x20]
    r8 = v6036;

    // 0x14217f81f: mov rcx, r8
    rcx = v7505;

    // 0x14217f822: imul rcx, r15
    rcx = v7497;

    // 0x14217f826: mov r14, r15
    r14 = v7497;

    // 0x14217f829: mov r10, qword ptr [rbp - 0x18]
    r10 = v6415;

    // 0x14217f82d: or r10, qword ptr [rbp - 0x60]
    r10 = v6277;

    // 0x14217f831: mov rdx, rax
    rdx = v7485;

    // 0x14217f834: sub rdx, rsi
    rdx = t19;

    // 0x14217f837: sub rdx, rcx
    rdx = t20;

    // 0x14217f83a: imul rdx, r10
    rdx = v7534;

    // 0x14217f83e: mov r11, r10
    r11 = v7517;

    // 0x14217f841: add rdx, rcx
    rdx = t21;

    // 0x14217f844: sub r14, rdx
    r14 = t22;

    // 0x14217f847: lea rcx, [rdx + rsi]
    rcx = t23;

    // 0x14217f84b: neg rdx
    rdx = t24;

    // 0x14217f84e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6813;

    // 0x14217f859: add rcx, rdx
    rcx = v7564;

    // 0x14217f85c: sub r14, rdx
    r14 = v7556;

    // 0x14217f85f: or r9, rdi
    r9 = v7451;

    // 0x14217f862: mov r10, qword ptr [rbp - 0x58]
    r10 = v6848;

    // 0x14217f866: mov rdx, r10
    rdx = v7603;

    // 0x14217f869: or rdx, r9
    rdx = v7596;

    // 0x14217f86c: mov r15, r9
    r15 = v7596;

    // 0x14217f873: mov r9, rdx
    r9 = v7607;

    // 0x14217f87a: add r14, rcx
    r14 = v7580;

    // 0x14217f884: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3129;

    // 0x14217f88b: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3010;

    // 0x14217f892: sub rdi, rdx
    rdi = t25;

    // 0x14217f895: mov rcx, r8
    rcx = v7505;

    // 0x14217f898: imul rcx, rdi
    rcx = v7656;

    // 0x14217f89c: add rdx, rcx
    rdx = t26;

    // 0x14217f89f: mov r14, rsi
    r14 = v7495;

    // 0x14217f8a2: sub r14, rdx
    r14 = t27;

    // 0x14217f8a5: imul r14, r11
    r14 = v7680;

    // 0x14217f8b0: add rcx, r14
    rcx = t28;

    // 0x14217f8b3: sub rdi, rcx
    rdi = t29;

    // 0x14217f8b6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3116;

    // 0x14217f8bd: sub rcx, rdx
    rcx = t30;

    // 0x14217f8c0: sub rcx, r14
    rcx = t31;

    // 0x14217f8c3: add r14, rdx
    r14 = t32;

    // 0x14217f8c6: mov r8, rbx
    r8 = v7574;

    // 0x14217f8cd: sub rdi, rcx
    rdi = v7711;

    // 0x14217f8d0: add r14, rcx
    r14 = v7737;

    // 0x14217f8d7: add r14, rdi
    r14 = v7759;

    // 0x14217f8da: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5936;

    // 0x14217f8e8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6391;

    // 0x14217f91a: or r12, r10
    r12 = v7603;

    // 0x14217f921: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5957;

    // 0x14217f928: sub rcx, r12
    rcx = v7856;

    // 0x14217f92b: add r12, rax
    r12 = v7485;

    // 0x14217f939: add r12, rcx
    r12 = v7866;

    // 0x14217f940: mov rax, qword ptr [rbp - 0x130]
    rax = v5889;

    // 0x14217f952: mov rax, qword ptr [rbp - 8]
    rax = v5978;

    // 0x14217f95a: sub rax, rsi
    rax = t33;

    // 0x14217f961: add rax, rsi
    rax = v7495;

    // 0x14217f968: mov rax, qword ptr [rbp - 0x168]
    rax = v3038;

    // 0x14217f96f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5870;

    // 0x14217f973: sub rcx, rax
    rcx = t34;

    // 0x14217f97a: add rcx, rax
    rcx = v7949;

    // 0x14217f981: mov rax, qword ptr [rbp - 0x40]
    rax = v4594;

    // 0x14217f989: add rax, qword ptr [rbp - 0x50]
    rax = v3051;

    // 0x14217f991: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3155;

    // 0x14217f998: mov rax, r13
    rax = v8009;

    // 0x14217f99b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3285;

    // 0x14217f9a2: add rax, rdi
    rax = v8013;

    // 0x14217f9a5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3501;

    // 0x14217f9ac: mov rdx, rax
    rdx = v8015;

    // 0x14217f9af: sub rdx, rsi
    rdx = v8025;

    // 0x14217f9b2: sub rdx, rsi
    rdx = v8027;

    // 0x14217f9d4: or r10, rcx
    r10 = v8085;

    // 0x14217f9e9: mov r15, qword ptr [rbp - 0x160]
    r15 = v3562;

    // 0x14217f9f3: mov r9, qword ptr [rbp - 0x98]
    r9 = v3077;

    // 0x14217f9fa: sub r9, r10
    r9 = v8128;

    // 0x14217f9fd: mov r8, qword ptr [rbp - 0x20]
    r8 = v6036;

    // 0x14217fa1b: mov rax, rsi
    rax = v8023;

    // 0x14217fa3a: mov rax, rdx
    rax = v8239;

    // 0x14217fa41: or r15, rax
    r15 = v8249;

    // 0x14217fa5c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5995;

    // 0x14217fa68: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2673;

    // 0x14217fa6f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7464;

    // 0x14217fa76: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7633;

    // 0x14217fa89: mov rsi, qword ptr [rbp - 8]
    rsi = v7930;

    // 0x14217fa91: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7965;

    // 0x14217fa9c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7990;

    // 0x14217faa7: mov r12, rdx
    r12 = v8331;

    // 0x14217fad0: add r10, r8
    r10 = v8147;

    // 0x14217fad3: sub rdi, r10
    rdi = v8465;

    // 0x14217fad6: add rdi, rax
    rdi = v8472;

    // 0x14217fad9: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6813;

    // 0x14217fae4: add r8, rdi
    r8 = v8505;

    // 0x14217fae7: sub r9, r8
    r9 = v8130;

    // 0x14217fafc: sub rax, r10
    rax = v8527;

    // 0x14217faff: sub rax, rdi
    rax = v8531;

    // 0x14217fb02: add rdi, r10
    rdi = v8479;

    // 0x14217fb05: mov r10, qword ptr [rbp - 0x58]
    r10 = v6848;

    // 0x14217fb0d: sub rax, r9
    rax = v8539;

    // 0x14217fb10: add rdi, r9
    rdi = v8557;

    // 0x14217fb13: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v7614;

    // 0x14217fb1e: add rdi, rax
    rdi = v8579;

    // 0x14217fb29: mov rax, qword ptr [rbp - 0x178]
    rax = v3090;

    // 0x14217fb30: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7901;

    // 0x14217fb37: sub rcx, rax
    rcx = t35;

    // 0x14217fb3e: add rcx, rax
    rcx = v8602;

    // 0x14217fb49: mov rax, qword ptr [rbp - 0x180]
    rax = v3103;

    // 0x14217fb50: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5836;

    // 0x14217fb57: sub rcx, rax
    rcx = t36;

    // 0x14217fb5e: add rcx, rax
    rcx = v8637;

    // 0x14217fb69: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3116;

    // 0x14217fb70: mov rax, qword ptr [rbp - 0x100]
    rax = v6967;

    // 0x14217fb77: sub rax, rsi
    rax = t37;

    // 0x14217fb7e: add rax, rsi
    rax = v8672;

    // 0x14217fb89: mov rax, qword ptr [rbp - 0x140]
    rax = v5853;

    // 0x14217fb90: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3129;

    // 0x14217fb97: sub rax, r9
    rax = t38;

    // 0x14217fb9e: add rax, r9
    rax = v8709;

    // 0x14217fba9: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3142;

    // 0x14217fbb0: sub rdi, rsi
    rdi = t39;

    // 0x14217fbbd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6036;

    // 0x14217fbc1: imul rax, rdx
    rax = v8752;

    // 0x14217fbcf: imul rcx, rdx
    rcx = v8760;

    // 0x14217fbd3: imul rdx, rdi
    rdx = v8744;

    // 0x14217fbd7: mov r8, qword ptr [rbp - 0xf8]
    r8 = v7546;

    // 0x14217fbde: or r8, r14
    r8 = v8770;

    // 0x14217fbe1: sub r9, rsi
    r9 = t40;

    // 0x14217fbe4: sub r9, rdx
    r9 = t41;

    // 0x14217fbe7: imul r9, r8
    r9 = v8787;

    // 0x14217fbeb: add rsi, rdx
    rsi = t42;

    // 0x14217fbee: sub rdi, rdx
    rdi = t43;

    // 0x14217fbf1: mov rdx, rdi
    rdx = v8807;

    // 0x14217fbf4: add rsi, r9
    rsi = t44;

    // 0x14217fbf7: sub rdx, r9
    rdx = t45;

    // 0x14217fbff: add rdx, rsi
    rdx = v8817;

    // 0x14217fc0a: mov r8, qword ptr [rbp - 0x68]
    r8 = v5541;

    // 0x14217fc0e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6919;

    // 0x14217fc25: mov r9, r10
    r9 = v8555;

    // 0x14217fc2f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2984;

    // 0x14217fc36: sub r11, rdx
    r11 = v8884;

    // 0x14217fc4c: add r8, rdx
    r8 = v8920;

    // 0x14217fc60: add rdx, rsi
    rdx = v8938;

    // 0x14217fca1: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3064;

    // 0x14217fcb8: add rsi, rdx
    rsi = v9025;

    // 0x14217fcd0: imul rdx, qword ptr [rbp - 0x60]
    rdx = v9054;

    // 0x14217fcea: sub rcx, rsi
    rcx = v9066;

    // 0x14217fcfe: sub rcx, rdi
    rcx = v9088;

    // 0x14217fd12: sub rcx, r8
    rcx = v9110;

    // 0x14217fd2c: add rax, rsi
    rax = v9162;

    // 0x14217fd2f: add rax, rdi
    rax = v9170;

    // 0x14217fd32: add rax, r8
    rax = v9178;

    // 0x14217fd35: add rax, r9
    rax = v9186;

    // 0x14217fd50: pop rbp
    rbp = v2057;

    // 0x1404237b5: mov rsp, r12
    rsp = v8420;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8346;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7771;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7889;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8381;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8394;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8583;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8618;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8653;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8688;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8723;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8837;

    // 0x14038d2f8: pop rax
    rax = v9278;

    // 0x14038d313: pop rax
    rax = v9546;

    // 0x14038d3d5: pop rbx
    rbx = v9296;

    // 0x14038d3d6: pop rax
    rax = v9593;

    // 0x140247acb: mov rax, qword ptr [r12 + 0xb8]
    rax = v9655;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9971;

    // 0x14038efcd: mov rsp, r12
    rsp = v9938;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t46;
    zmm0 = t47;
    zmm0 = t48;
    zmm0 = t49;
    zmm0 = t50;
    zmm0 = t51;
    zmm0 = t52;
    zmm0 = t53;
    zmm0 = t54;
    zmm0 = t55;

    // 0x14038f004: mov r12, rsp
    r12 = v10011;

    // 0x140166106: mov rdx, qword ptr [r12 + 0x148]
    rdx = v9668;

    // 0x1403e1035: mov rbp, qword ptr [r12 + 0x190]
    rbp = v11076;

    // 0x142a07de4: mov rcx, qword ptr [r12 + 0x190]
    rcx = v11100;

    // 0x1404389e7: mov rbp, qword ptr [r12 + 0x190]
    rbp = v11141;

    // 0x1404389f7: mov cr8, rax
    cr8 = v11165;

    // 0x14150d3c3: mov rcx, qword ptr [r12]
    rcx = v9246;

    // 0x14150d3cf: mov rdx, qword ptr [r12 + 0x168]
    rdx = v9302;

    // 0x14043ebe4: mov rbp, qword ptr [r12 + 0x190]
    rbp = v11247;

    // 0x14043ebec: mov rax, qword ptr [r12 + 0x168]
    rax = v11171;

    // 0x14043ebf4: mov cr8, rax
    cr8 = v11271;

    // 0x14176afb5: mov rax, qword ptr [r12]
    rax = v9246;

    // 0x14176afb9: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v11046;

    // 0x14176afc9: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v11022;

    // 0x14176afdc: mov rax, qword ptr [rcx + 0x28]
    rax = v11009;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v11324;

    // 0x14038d534: mov rsp, r12
    rsp = v10986;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t56;
    zmm0 = t54;
    zmm0 = t53;
    zmm0 = t52;
    zmm0 = t51;
    zmm0 = t49;
    zmm0 = t48;
    zmm0 = t46;

    // 0x14038d56b: mov r12, rsp
    r12 = v12145;

    // 0x141fb8fa2: mov rax, qword ptr [r12 + 0x190]
    rax = v11300;

    // 0x14043f6e8: mov rsp, r12
    rsp = v12154;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v9246;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9258;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v9266;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9280;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9282;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9288;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v12173;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v9298;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v12243;

    // 0x14038d0c9: pop rax
    rax = v12500;

    // 0x14038d18b: pop rbx
    rbx = v12261;

    // 0x14038d18c: pop rax
    rax = v12547;

    // 0x142b4a0c2: mov rax, qword ptr [r12]
    rax = v12896;

    // 0x14107e65b: mov rbp, rsp
    rbp = v12989;

    // 0x14107e665: mov r9, qword ptr [r12 + 0x50]
    r9 = v12223;

    // 0x14107e66a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v12625;

    // 0x14107e679: sub rax, r9
    rax = t57;

    // 0x14107e686: mov rdi, rcx
    rdi = v13013;

    // 0x14107e689: mov r10, rcx
    r10 = v13013;

    // 0x14107e693: mov rcx, rdi
    rcx = v13038;

    // 0x14107e69a: mov rdx, rdi
    rdx = v13038;

    // 0x14107e6b1: mov r8, r10
    r8 = v13029;

    // 0x14107e6bb: mov rcx, r8
    rcx = v13085;

    // 0x14107e6c2: mov r11, r8
    r11 = v13085;

    // 0x14107e6c9: shr r11, cl
    r11 = v13100;

    // 0x14107e6fa: mov rdi, r10
    rdi = v13029;

    // 0x14107e70b: mov rcx, rdi
    rcx = v13187;

    // 0x14107e712: mov r8, rdi
    r8 = v13187;

    // 0x14107e755: mov rdi, r10
    rdi = v13029;

    // 0x14107e75f: mov rcx, rdi
    rcx = v13301;

    // 0x14107e766: mov r8, rdi
    r8 = v13301;

    // 0x14107e789: mov r14, qword ptr [r12 + 0x198]
    r14 = v12950;

    // 0x14107e7d4: mov rcx, rdx
    rcx = v13437;

    // 0x14107e7e2: sub rdx, r9
    rdx = t58;

    // 0x14107e7e5: sub rdx, rax
    rdx = v13454;

    // 0x14107e7e8: lea rsi, [rax + r9]
    rsi = v13011;

    // 0x14107e7ec: imul rdx, rcx
    rdx = v13462;

    // 0x14107e7f0: mov r13, rcx
    r13 = v13439;

    // 0x14107e804: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v12534;

    // 0x14107e82e: mov rax, qword ptr [r12 + 0x170]
    rax = v12267;

    // 0x14107e836: add rax, rcx
    rax = v13532;

    // 0x14107e840: mov rax, qword ptr [r12]
    rax = v12929;

    // 0x14107e84b: mov rax, qword ptr [r12 + 8]
    rax = v12211;

    // 0x14107e857: mov rax, qword ptr [r12 + 0x30]
    rax = v12217;

    // 0x14107e863: mov r10, qword ptr [r12 + 0x48]
    r10 = v12221;

    // 0x14107e868: mov rax, qword ptr [r12 + 0x88]
    rax = v12231;

    // 0x14107e877: mov rax, qword ptr [r12 + 0xc0]
    rax = v12609;

    // 0x14107e886: mov rax, qword ptr [r12 + 0xf8]
    rax = v12245;

    // 0x14107e895: mov rax, qword ptr [r12 + 0x100]
    rax = v12247;

    // 0x14107e8a4: mov r9, qword ptr [r12 + 0x150]
    r9 = v12622;

    // 0x14107e8ac: mov rax, qword ptr [r12 + 0x158]
    rax = v12263;

    // 0x14107e8bb: mov rax, qword ptr [rdx + rsi]
    rax = v3051;

    // 0x14107e8bf: mov r8, rax
    r8 = v13680;

    // 0x14107e924: mov r15, rdx
    r15 = v13800;

    // 0x14107e942: sub rdi, r9
    rdi = t59;

    // 0x14107e956: add rdi, rsi
    rdi = t60;

    // 0x14107e964: sub rsi, r9
    rsi = t61;

    // 0x14107e967: sub rsi, rdi
    rsi = v13882;

    // 0x14107e96a: imul rsi, r13
    rsi = v13890;

    // 0x14107e96e: add rdx, r9
    rdx = t62;

    // 0x14107e971: mov r8, r10
    r8 = v13611;

    // 0x14107e974: mov r13, r10
    r13 = v13611;

    // 0x14107e97e: sub r8, rdx
    r8 = t63;

    // 0x14107e981: add r8, r15
    r8 = t64;

    // 0x14107e984: mov r14, r15
    r14 = v13807;

    // 0x14107e98e: sub r8, rdi
    r8 = v13933;

    // 0x14107e991: sub r8, rsi
    r8 = t65;

    // 0x14107e99e: add r9, r8
    r9 = t66;

    // 0x14107e9a1: add rdx, rdi
    rdx = v13902;

    // 0x14107e9a4: add rdx, rsi
    rdx = t67;

    // 0x14107e9a7: imul r9, r11
    r9 = v13972;

    // 0x14107e9ab: add rdx, r9
    rdx = t68;

    // 0x14107e9b3: mov rsi, rax
    rsi = v13680;

    // 0x14107e9cc: mov rsi, r9
    rsi = v14046;

    // 0x14107e9d6: mov rcx, rsi
    rcx = v14057;

    // 0x14107e9ed: mov rsi, qword ptr [rbp - 0x128]
    rsi = v13652;

    // 0x14107e9f8: sub rsi, r8
    rsi = t69;

    // 0x14107e9fb: mov rax, r11
    rax = v13774;

    // 0x14107ea02: mov rdi, r11
    rdi = v13774;

    // 0x14107ea05: imul rdi, rsi
    rdi = v14089;

    // 0x14107ea09: mov r11, r13
    r11 = v13912;

    // 0x14107ea0f: imul r11, rax
    r11 = v14118;

    // 0x14107ea13: add rsi, r14
    rsi = t70;

    // 0x14107ea20: add rsi, r14
    rsi = t71;

    // 0x14107ea23: imul rsi, rax
    rsi = v14140;

    // 0x14107ea27: mov r8, qword ptr [rbp - 0x98]
    r8 = v13011;

    // 0x14107ea2e: mov r13, r8
    r13 = v14152;

    // 0x14107ea3b: and r13, r14
    r13 = t72;

    // 0x14107ea58: lea rax, [r15 + r8]
    rax = t73;

    // 0x14107ea5c: and rax, r14
    rax = t74;

    // 0x14107ea66: mov r14, r8
    r14 = v14152;

    // 0x14107ea69: shr r14, 0x26
    r14 = t75;

    // 0x14107ea7e: adc r14d, 0
    r14 = t76;

    // 0x14107ea8d: mov rax, qword ptr [rbp - 0x48]
    rax = v13684;

    // 0x14107ea9c: mov r9, rcx
    r9 = v14176;

    // 0x14107eac4: mov rsi, rax
    rsi = v14347;

    // 0x14107eafa: mov rdx, rcx
    rdx = v14440;

    // 0x14107eb01: lea rax, [r8 + r15]
    rax = t77;

    // 0x14107eb05: add rax, 0xa
    rax = t78;

    // 0x14107eb13: and rax, rcx
    rax = t79;

    // 0x14107eb1c: adc ecx, r14d
    rcx = t80;

    // 0x14107eb1f: shl rcx, 0x26
    rcx = t81;

    // 0x14107eb23: or rcx, rax
    rcx = t82;

    // 0x14107eb2d: mov rax, rdx
    rax = v14513;

    // 0x14107eb30: sub rax, rcx
    rax = t83;

    // 0x14107eb38: mov r9, rsi
    r9 = v14366;

    // 0x14107eb3b: sub r9, rcx
    r9 = t84;

    // 0x14107eb3e: add rcx, rax
    rcx = v14506;

    // 0x14107eb45: sub r9, rax
    r9 = v14531;

    // 0x14107eb5a: mov rax, rdx
    rax = v14513;

    // 0x14107eb7f: mov r13, rdi
    r13 = v14349;

    // 0x14107eb9e: imul r9, qword ptr [rbp - 0x38]
    r9 = v14558;

    // 0x14107ebfa: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14370;

    // 0x14107ebfe: mov rdi, qword ptr [rbp - 0x58]
    rdi = v14539;

    // 0x14107ec83: mov rdi, qword ptr [rbp - 0x10]
    rdi = v14370;

    // 0x14107ec89: mov rdx, qword ptr [rbp - 0x68]
    rdx = v14353;

    // 0x14107ec92: mov rsi, rdx
    rsi = v15068;

    // 0x14107ec9e: mov r11, rdi
    r11 = v15064;

    // 0x14107ecae: or rbx, rax
    rbx = v15124;

    // 0x14107eceb: mov r9, r8
    r9 = v15232;

    // 0x14107ecf2: or r10, r9
    r10 = v15242;

    // 0x14107ed2c: mov rsi, r10
    rsi = v15249;

    // 0x14107ed32: or rsi, rax
    rsi = v15332;

    // 0x14107ed3f: mov rdx, rsi
    rdx = v15350;

    // 0x14107ed42: mov r8, rsi
    r8 = v15350;

    // 0x14107ed45: xor rdx, rax
    rdx = v15357;

    // 0x14107ed4c: mov rcx, rdx
    rcx = v15370;

    // 0x14107ed53: mov rsi, rdx
    rsi = v15370;

    // 0x14107ed64: mov rdi, rsi
    rdi = v15406;

    // 0x14107ed71: mov rdx, r8
    rdx = v15361;

    // 0x14107ed74: mov r9, r8
    r9 = v15361;

    // 0x14107ed77: xor rdx, rax
    rdx = v15412;

    // 0x14107ed7e: mov rcx, rdx
    rcx = v15425;

    // 0x14107ed85: mov rsi, rdx
    rsi = v15425;

    // 0x14107ed99: mov r8, rdi
    r8 = v15410;

    // 0x14107edb3: mov rsi, r9
    rsi = v15416;

    // 0x14107edbd: xor rsi, rax
    rsi = v15483;

    // 0x14107edc4: mov rcx, rsi
    rcx = v15505;

    // 0x14107edcb: mov rdi, rsi
    rdi = v15505;

    // 0x14107edf2: or rcx, rdx
    rcx = v15476;

    // 0x14107ee02: mov rsi, r9
    rsi = v15416;

    // 0x14107ee05: xor rsi, rdx
    rsi = v15588;

    // 0x14107ee0c: mov rcx, rsi
    rcx = v15599;

    // 0x14107ee13: mov rdi, rsi
    rdi = v15599;

    // 0x14107ee3e: mov rdx, rcx
    rdx = v15660;

    // 0x14107ee41: mov r9, qword ptr [rbp - 0x40]
    r9 = v13498;

    // 0x14107ee45: mov rax, r9
    rax = v15669;

    // 0x14107ee56: mov rcx, qword ptr [rbp - 0x60]
    rcx = v14568;

    // 0x14107ee6a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v14617;

    // 0x14107ee71: imul rcx, rdx
    rcx = v15714;

    // 0x14107ee75: mov r11, rdx
    r11 = v15667;

    // 0x14107ee89: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13365;

    // 0x14107eea4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v13774;

    // 0x14107eea8: imul rax, rbx
    rax = v15733;

    // 0x14107eebd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13831;

    // 0x14107eec1: sub rcx, rax
    rcx = t85;

    // 0x14107eece: add rdx, rcx
    rdx = t86;

    // 0x14107eede: mov rcx, rdi
    rcx = v15743;

    // 0x14107eee1: mov r8, r9
    r8 = v15669;

    // 0x14107eee4: mov r10, r9
    r10 = v15669;

    // 0x14107eee7: mov r14, qword ptr [rbp - 0xa0]
    r14 = v13665;

    // 0x14107eeee: sub r8, r14
    r8 = t87;

    // 0x14107eef1: add r8, rsi
    r8 = t88;

    // 0x14107eef4: mov r13, qword ptr [rbp - 0x28]
    r13 = v13384;

    // 0x14107eef8: mov rsi, r13
    rsi = v15849;

    // 0x14107eeff: sub r8, rax
    r8 = t89;

    // 0x14107ef02: sub r8, rsi
    r8 = v15857;

    // 0x14107ef0f: add rdi, r8
    rdi = t90;

    // 0x14107ef1f: mov rcx, r10
    rcx = v15829;

    // 0x14107ef40: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13439;

    // 0x14107ef44: imul rdi, rcx
    rdi = v15875;

    // 0x14107ef48: imul r10, r11
    r10 = v15925;

    // 0x14107ef4c: sub rdx, rsi
    rdx = v15808;

    // 0x14107ef4f: sub rdx, rdi
    rdx = t91;

    // 0x14107ef52: add rdx, r10
    rdx = t92;

    // 0x14107ef55: mov r9, r14
    r9 = v15831;

    // 0x14107ef58: add rax, r14
    rax = t93;

    // 0x14107ef5b: add rax, rsi
    rax = v15969;

    // 0x14107ef5e: add rax, rdi
    rax = t94;

    // 0x14107ef61: imul rdx, rbx
    rdx = v15959;

    // 0x14107ef65: mov r11, rbx
    r11 = v15770;

    // 0x14107ef68: add rax, rdx
    rax = t95;

    // 0x14107ef7e: mov r10, qword ptr [rbp - 0x98]
    r10 = v13011;

    // 0x14107ef85: mov r14, qword ptr [rbp - 0x118]
    r14 = v14199;

    // 0x14107ef8c: lea rax, [r10 + r14]
    rax = t96;

    // 0x14107ef90: add rax, 8
    rax = t97;

    // 0x14107ef9e: and rax, rdx
    rax = t98;

    // 0x14107efa8: mov rbx, qword ptr [rbp - 0x48]
    rbx = v14440;

    // 0x14107efae: mov r8, qword ptr [rbp - 0xc0]
    r8 = v14266;

    // 0x14107efb5: adc edx, r8d
    rdx = t99;

    // 0x14107efb8: shl rdx, 0x26
    rdx = t100;

    // 0x14107efbc: or rdx, rax
    rdx = t101;

    // 0x14107efbf: mov rax, r12
    rax = v15894;

    // 0x14107efc2: sub rax, rdx
    rax = t102;

    // 0x14107efc5: mov rdi, rdx
    rdi = v16075;

    // 0x14107efc8: mov rdx, rax
    rdx = v16084;

    // 0x14107efd9: mov r12, qword ptr [rbp - 0x20]
    r12 = v13365;

    // 0x14107efe0: add rsi, r9
    rsi = t103;

    // 0x14107efe3: mov r13, r9
    r13 = v15967;

    // 0x14107efe6: sub rsi, rdi
    rsi = t104;

    // 0x14107efe9: mov r9, rdi
    r9 = v16092;

    // 0x14107eff3: sub rsi, rdx
    rsi = v16121;

    // 0x14107f000: add rdi, rsi
    rdi = t105;

    // 0x14107f003: sub rax, rdx
    rax = v16084;

    // 0x14107f006: add rdx, r9
    rdx = v16129;

    // 0x14107f009: imul rdi, rcx
    rdi = v16152;

    // 0x14107f00d: add rdx, rdi
    rdx = t106;

    // 0x14107f010: sub rax, rdi
    rax = t107;

    // 0x14107f01a: sub r13, r9
    r13 = t108;

    // 0x14107f024: mov rsi, qword ptr [rbp - 0x90]
    rsi = v13807;

    // 0x14107f02b: add rsi, r13
    rsi = t109;

    // 0x14107f038: add rsi, rdi
    rsi = t110;

    // 0x14107f03b: mov r13, qword ptr [rbp - 0x10]
    r13 = v15667;

    // 0x14107f03f: imul rsi, r13
    rsi = v16229;

    // 0x14107f043: add rsi, rax
    rsi = t111;

    // 0x14107f046: imul rsi, r11
    rsi = v16243;

    // 0x14107f04f: lea rax, [r10 + r14]
    rax = t96;

    // 0x14107f053: add rax, 0x10
    rax = t112;

    // 0x14107f061: and rax, rdi
    rax = t113;

    // 0x14107f068: mov rsi, r8
    rsi = v16057;

    // 0x14107f06b: adc esi, ebx
    rsi = t114;

    // 0x14107f06d: shl rsi, 0x26
    rsi = t115;

    // 0x14107f071: or rsi, rax
    rsi = t116;

    // 0x14107f074: mov rax, r9
    rax = v16196;

    // 0x14107f077: sub rax, rsi
    rax = t117;

    // 0x14107f07a: mov r8, qword ptr [rbp - 0x28]
    r8 = v13384;

    // 0x14107f086: mov rdx, r14
    rdx = v16328;

    // 0x14107f089: sub rdx, rsi
    rdx = t118;

    // 0x14107f08c: add rsi, rax
    rsi = v16305;

    // 0x14107f08f: sub rdx, rax
    rdx = v16332;

    // 0x14107f092: mov rbx, rcx
    rbx = v15933;

    // 0x14107f095: imul rdx, rcx
    rdx = v16348;

    // 0x14107f0a4: mov r10, rax
    r10 = v16362;

    // 0x14107f0e7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14588;

    // 0x14107f0f5: mov r10, r14
    r10 = v16328;

    // 0x14107f0f8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13498;

    // 0x14107f0ff: sub rdx, rcx
    rdx = v16497;

    // 0x14107f105: add rax, rcx
    rax = v16513;

    // 0x14107f108: mov rdi, rbx
    rdi = v16356;

    // 0x14107f10b: imul rdx, rbx
    rdx = v16505;

    // 0x14107f14e: mov r11, r12
    r11 = v16102;

    // 0x14107f151: mov r14, qword ptr [rbp - 0xb8]
    r14 = v15675;

    // 0x14107f175: mov r8, qword ptr [rbp - 0x60]
    r8 = v15896;

    // 0x14107f189: imul rax, rbx
    rax = v16606;

    // 0x14107f18d: mov rbx, r9
    rbx = v16196;

    // 0x14107f190: mov rcx, r10
    rcx = v16493;

    // 0x14107f196: mov rdx, rbx
    rdx = v16651;

    // 0x14107f19c: mov r12, r13
    r12 = v16237;

    // 0x14107f19f: imul rsi, r13
    rsi = v16635;

    // 0x14107f1a9: mov r10, qword ptr [rbp - 0x18]
    r10 = v13774;

    // 0x14107f1ad: imul rsi, r10
    rsi = v16675;

    // 0x14107f1b4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v13665;

    // 0x14107f1bb: sub rdx, rcx
    rdx = t119;

    // 0x14107f1be: mov rsi, rdi
    rsi = v16529;

    // 0x14107f1c1: mov r13, rdi
    r13 = v16529;

    // 0x14107f1c4: imul rsi, rdx
    rsi = v16701;

    // 0x14107f1c8: mov rdi, rbx
    rdi = v16651;

    // 0x14107f1cb: sub rdi, rsi
    rdi = t120;

    // 0x14107f1ce: mov r9, r12
    r9 = v16669;

    // 0x14107f1d1: mov r15, qword ptr [rbp - 0xb0]
    r15 = v16198;

    // 0x14107f1d8: imul r9, r15
    r9 = v16729;

    // 0x14107f1dc: add r9, rdi
    r9 = t121;

    // 0x14107f1df: add rsi, rcx
    rsi = t122;

    // 0x14107f1e2: imul r9, r10
    r9 = v16735;

    // 0x14107f224: imul rax, r13
    rax = v16781;

    // 0x14107f228: mov rcx, rbx
    rcx = v16651;

    // 0x14107f22e: mov r8, r12
    r8 = v16669;

    // 0x14107f231: imul rsi, r12
    rsi = v16808;

    // 0x14107f245: add rcx, rdx
    rcx = t123;

    // 0x14107f252: add rdx, rcx
    rdx = t124;

    // 0x14107f25c: imul rdx, r13
    rdx = v16863;

    // 0x14107f260: mov r12, r13
    r12 = v16711;

    // 0x14107f263: add rcx, rdx
    rcx = t125;

    // 0x14107f266: mov r14, rcx
    r14 = v16887;

    // 0x14107f269: sub rbx, rdx
    rbx = t126;

    // 0x14107f279: add rcx, r15
    rcx = t127;

    // 0x14107f286: add r10, rcx
    r10 = t128;

    // 0x14107f289: imul r10, r8
    r10 = v16924;

    // 0x14107f28d: add r10, rbx
    r10 = t129;

    // 0x14107f29a: mov r15, qword ptr [rbp - 0x30]
    r15 = v16009;

    // 0x14107f29e: mov r8, r15
    r8 = v16946;

    // 0x14107f2a1: xor r8, rdi
    r8 = v16944;

    // 0x14107f2a8: mov rcx, r8
    rcx = v16957;

    // 0x14107f2af: mov rdx, r8
    rdx = v16957;

    // 0x14107f2c6: mov r9, r15
    r9 = v16946;

    // 0x14107f2c9: xor r9, r8
    r9 = v16993;

    // 0x14107f2d0: mov rcx, r9
    rcx = v17004;

    // 0x14107f2d7: mov r11, r9
    r11 = v17004;

    // 0x14107f2f6: mov r8, r15
    r8 = v16946;

    // 0x14107f2f9: xor r8, rdi
    r8 = v17048;

    // 0x14107f300: mov rcx, r8
    rcx = v17059;

    // 0x14107f307: mov rbx, r8
    rbx = v17059;

    // 0x14107f332: mov r8, r15
    r8 = v16946;

    // 0x14107f335: xor r8, rdi
    r8 = v17115;

    // 0x14107f33c: mov rcx, r8
    rcx = v17126;

    // 0x14107f343: mov rbx, r8
    rbx = v17126;

    // 0x14107f364: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13774;

    // 0x14107f368: imul rsi, rdi
    rsi = v16836;

    // 0x14107f36c: imul r10, rdi
    r10 = v16936;

    // 0x14107f39a: mov r11, r15
    r11 = v16946;

    // 0x14107f39d: xor r11, r9
    r11 = v17236;

    // 0x14107f3a4: mov rcx, r11
    rcx = v17247;

    // 0x14107f3ab: mov rbx, r11
    rbx = v17247;

    // 0x14107f3e1: mov rsi, qword ptr [rbp - 0x100]
    rsi = v13029;

    // 0x14107f3ef: mov rcx, rsi
    rcx = v17326;

    // 0x14107f3f6: mov r11, rsi
    r11 = v17326;

    // 0x14107f41e: mov rcx, r11
    rcx = v17388;

    // 0x14107f421: sub rcx, r8
    rcx = v17410;

    // 0x14107f436: add r11, r8
    r11 = v17406;

    // 0x14107f443: mov rdi, rax
    rdi = v17311;

    // 0x14107f446: xor rdi, rsi
    rdi = v17442;

    // 0x14107f44d: mov rcx, rdi
    rcx = v17453;

    // 0x14107f454: mov rdx, rdi
    rdx = v17453;

    // 0x14107f468: mov r10, rax
    r10 = v17311;

    // 0x14107f46b: xor r10, r8
    r10 = v17482;

    // 0x14107f472: mov rcx, r10
    rcx = v17493;

    // 0x14107f479: mov rbx, r10
    rbx = v17493;

    // 0x14107f4a1: mov r9, rcx
    r9 = v17553;

    // 0x14107f4b5: mov rdi, rax
    rdi = v17311;

    // 0x14107f4b8: xor rdi, rsi
    rdi = v17573;

    // 0x14107f4bf: mov rcx, rdi
    rcx = v17584;

    // 0x14107f4c6: mov r8, rdi
    r8 = v17584;

    // 0x14107f4cd: shr r8, cl
    r8 = v17599;

    // 0x14107f4ee: mov r13, qword ptr [rbp - 0x20]
    r13 = v13365;

    // 0x14107f4f5: mov r10, r12
    r10 = v16885;

    // 0x14107f509: sub r15, r11
    r15 = v17675;

    // 0x14107f50c: imul r15, rcx
    r15 = v17677;

    // 0x14107f510: mov rcx, r9
    rcx = v17560;

    // 0x14107f523: mov rdi, rax
    rdi = v17311;

    // 0x14107f526: xor rdi, rsi
    rdi = v17700;

    // 0x14107f52d: mov rcx, rdi
    rcx = v17711;

    // 0x14107f534: mov r8, rdi
    r8 = v17711;

    // 0x14107f545: mov rcx, r12
    rcx = v16885;

    // 0x14107f575: xor rax, rdi
    rax = v17798;

    // 0x14107f57c: mov rcx, rax
    rcx = v17807;

    // 0x14107f583: mov r8, rax
    r8 = v17807;

    // 0x14107f59e: sub r8, r11
    r8 = v17865;

    // 0x14107f5bb: mov r10, qword ptr [rbp - 0x68]
    r10 = v14353;

    // 0x14107f5bf: mov rsi, r10
    rsi = v17900;

    // 0x14107f5c2: xor rsi, rax
    rsi = v17898;

    // 0x14107f5c9: mov rcx, rsi
    rcx = v17911;

    // 0x14107f5d0: mov rdx, rsi
    rdx = v17911;

    // 0x14107f5e4: mov rbx, r10
    rbx = v17900;

    // 0x14107f5e7: xor rbx, r8
    rbx = v17940;

    // 0x14107f5ee: mov rcx, rbx
    rcx = v17951;

    // 0x14107f5f5: mov r14, rbx
    r14 = v17951;

    // 0x14107f61d: mov rbx, rax
    rbx = v18011;

    // 0x14107f631: mov rsi, r10
    rsi = v17900;

    // 0x14107f634: xor rsi, rax
    rsi = v18031;

    // 0x14107f63b: mov rcx, rsi
    rcx = v18042;

    // 0x14107f642: mov r8, rsi
    r8 = v18042;

    // 0x14107f663: mov r8, rax
    r8 = v18091;

    // 0x14107f674: mov r13, qword ptr [rbp - 0x18]
    r13 = v13774;

    // 0x14107f67b: lea rsi, [r11 + r15]
    rsi = v17685;

    // 0x14107f67f: add rsi, r9
    rsi = v18126;

    // 0x14107f696: imul rdi, rax
    rdi = v18138;

    // 0x14107f69a: mov rcx, rbx
    rcx = v18018;

    // 0x14107f6ad: mov rax, r10
    rax = v17900;

    // 0x14107f6b0: xor rax, r8
    rax = v18174;

    // 0x14107f6b7: mov rcx, rax
    rcx = v18185;

    // 0x14107f6be: mov r14, rax
    r14 = v18185;

    // 0x14107f6f1: xor r10, r8
    r10 = v18257;

    // 0x14107f6f8: mov rcx, r10
    rcx = v18266;

    // 0x14107f6ff: mov r14, r10
    r14 = v18266;

    // 0x14107f70e: mov rbx, rax
    rbx = v18297;

    // 0x14107f71b: sub r14, r11
    r14 = v18317;

    // 0x14107f721: sub r14, r9
    r14 = v18332;

    // 0x14107f731: mov rdx, qword ptr [rbp - 0x160]
    rdx = v15416;

    // 0x14107f738: xor rdx, rax
    rdx = v18356;

    // 0x14107f73f: mov rcx, rdx
    rcx = v18367;

    // 0x14107f746: mov r8, rdx
    r8 = v18367;

    // 0x14107f75d: mov r9, qword ptr [rbp - 0x10]
    r9 = v15667;

    // 0x14107f77e: mov rax, r8
    rax = v18426;

    // 0x14107f787: sub rax, rcx
    rax = v18469;

    // 0x14107f7a1: add rsi, rcx
    rsi = v18503;

    // 0x14107f7b1: imul rdx, r9
    rdx = v18487;

    // 0x14107f7b5: mov r11, r9
    r11 = v18408;

    // 0x14107f7c9: mov r9, qword ptr [rbp - 0x88]
    r9 = v13613;

    // 0x14107f7d0: mov rdx, r9
    rdx = v18556;

    // 0x14107f7d3: and rdx, rcx
    rdx = t130;

    // 0x14107f7d6: add rdx, rdx
    rdx = t131;

    // 0x14107f7d9: lea rax, [r9 + rcx]
    rax = t132;

    // 0x14107f7dd: mov rsi, rax
    rsi = v18575;

    // 0x14107f7e0: sub rax, rdx
    rax = t133;

    // 0x14107f7ed: and rsi, rdi
    rsi = t134;

    // 0x14107f7f0: mov rdx, r9
    rdx = v18556;

    // 0x14107f7f3: shr rdx, 0x26
    rdx = t135;

    // 0x14107f7f7: shr r9, 0x25
    r9 = t136;

    // 0x14107f7fb: and r9d, 0x3e14d80
    r9 = t137;

    // 0x14107f802: and rax, rdi
    rax = t138;

    // 0x14107f80a: seta dil
    rdi = t139;

    // 0x14107f80e: or edi, r9d
    rdi = t140;

    // 0x14107f814: adc edx, 0
    rdx = t141;

    // 0x14107f817: sub edx, edi
    rdx = t142;

    // 0x14107f819: add edx, 0x3f0a6c0
    rdx = t143;

    // 0x14107f81f: shl rdx, 0x26
    rdx = t144;

    // 0x14107f823: or rdx, rax
    rdx = t145;

    // 0x14107f826: mov r13, qword ptr [rbp - 0x70]
    r13 = v17836;

    // 0x14107f82a: mov r8, qword ptr [rbp - 0x80]
    r8 = v17657;

    // 0x14107f82e: or r13, r8
    r13 = v18703;

    // 0x14107f838: mov r9, qword ptr [rbp - 0x28]
    r9 = v13384;

    // 0x14107f83c: or r13, r9
    r13 = v18705;

    // 0x14107f83f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13585;

    // 0x14107f846: sub rcx, rdx
    rcx = t146;

    // 0x14107f849: mov rax, r13
    rax = v18725;

    // 0x14107f84c: imul rax, rcx
    rax = v18734;

    // 0x14107f850: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v13665;

    // 0x14107f857: sub rsi, rdx
    rsi = t147;

    // 0x14107f85a: sub rsi, rax
    rsi = t148;

    // 0x14107f85d: sub rcx, rax
    rcx = t149;

    // 0x14107f860: add rax, rdx
    rax = t150;

    // 0x14107f863: mov r10, qword ptr [rbp - 0x38]
    r10 = v18146;

    // 0x14107f867: imul rsi, r10
    rsi = v18758;

    // 0x14107f86b: add rax, rsi
    rax = t151;

    // 0x14107f86e: sub rcx, rsi
    rcx = t152;

    // 0x14107f871: mov rsi, r11
    rsi = v18533;

    // 0x14107f874: mov r14, r11
    r14 = v18533;

    // 0x14107f87b: or rsi, rbx
    rsi = v18804;

    // 0x14107f87e: imul rcx, rsi
    rcx = v18796;

    // 0x14107f882: mov r11, rsi
    r11 = v18819;

    // 0x14107f885: add rcx, rax
    rcx = t153;

    // 0x14107f88f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v13598;

    // 0x14107f896: mov r15, qword ptr [rbp - 0x100]
    r15 = v13029;

    // 0x14107f8a0: mov rax, r13
    rax = v18725;

    // 0x14107f8a3: imul rax, rcx
    rax = v18855;

    // 0x14107f8a7: mov rbx, qword ptr [rbp - 0x98]
    rbx = v13011;

    // 0x14107f8ae: mov rsi, rbx
    rsi = v18869;

    // 0x14107f8b1: sub rsi, r15
    rsi = t154;

    // 0x14107f8b4: sub rsi, rax
    rsi = t155;

    // 0x14107f8bd: imul rsi, r10
    rsi = v18881;

    // 0x14107f8c1: add rax, rsi
    rax = v18905;

    // 0x14107f8c4: sub rcx, rsi
    rcx = t156;

    // 0x14107f8c7: imul rcx, r11
    rcx = v18917;

    // 0x14107f8cb: add rcx, rax
    rcx = t157;

    // 0x14107f8dc: mov rax, qword ptr [rbp - 0x20]
    rax = v13365;

    // 0x14107f8e2: mov cl, byte ptr [rbp - 1]
    rcx = t158;

    // 0x14107f8f4: setne sil
    rsi = t159;

    // 0x14107f8f8: or sil, cl
    rsi = t159;

    // 0x14107f901: mov rax, qword ptr [rbp - 0x150]
    rax = v17776;

    // 0x14107f931: mov rcx, qword ptr [rbp - 0x188]
    rcx = v13611;

    // 0x14107f93c: imul rsi, rax
    rsi = v19047;

    // 0x14107f94a: mov rcx, qword ptr [rbp - 0x190]
    rcx = v13367;

    // 0x14107f955: mov rax, qword ptr [rbp - 0xe0]
    rax = v13261;

    // 0x14107f95f: sub rbx, rdx
    rbx = t160;

    // 0x14107f962: mov rdi, r8
    rdi = v18703;

    // 0x14107f968: or rax, rdi
    rax = v19085;

    // 0x14107f96b: or rdi, r9
    rdi = v19102;

    // 0x14107f975: mov rsi, qword ptr [rbp - 0x70]
    rsi = v17836;

    // 0x14107f979: or rdi, rsi
    rdi = v19134;

    // 0x14107f980: imul rbx, rdi
    rbx = v19092;

    // 0x14107f984: add rbx, rdx
    rbx = t161;

    // 0x14107f98a: or rax, rsi
    rax = v19173;

    // 0x14107f98d: mov rdx, rax
    rdx = v19180;

    // 0x14107f99a: imul rax, rdx
    rax = v19189;

    // 0x14107f9ab: imul rdx, qword ptr [rbp - 0x40]
    rdx = v13498;

    // 0x14107f9bc: mov r11, qword ptr [rbp - 0x168]
    r11 = v14351;

    // 0x14107f9d3: mov rdi, qword ptr [rbp - 0x180]
    rdi = v14666;

    // 0x14107f9ea: mov rsi, qword ptr [rbp - 0x90]
    rsi = v16362;

    // 0x14107f9f8: add rdx, rsi
    rdx = v19257;

    // 0x14107f9fb: mov rsi, r15
    rsi = v18853;

    // 0x14107fa01: mov r8, qword ptr [rbp - 0x88]
    r8 = v18705;

    // 0x14107fa08: imul r8, rsi
    r8 = v19281;

    // 0x14107fa0c: mov rcx, qword ptr [rbp - 0x170]
    rcx = v14638;

    // 0x14107fa1a: mov rax, qword ptr [rbp - 0x178]
    rax = v14640;

    // 0x14107fa34: mov r9, rdi
    r9 = v19244;

    // 0x14107fa3f: mov r15, rcx
    r15 = v19297;

    // 0x14107fa4a: mov rdi, rax
    rdi = v19313;

    // 0x14107fa50: mov rax, rcx
    rax = v19380;

    // 0x14107fa57: or r9, rax
    r9 = v19390;

    // 0x14107fa9a: add r9, rax
    r9 = v19498;

    // 0x14107faa7: imul r9, qword ptr [rbp - 0x38]
    r9 = v19516;

    // 0x14107fab2: imul rsi, qword ptr [rbp - 0x68]
    rsi = v19544;

    // 0x14107fab7: add rsi, rax
    rsi = v19552;

    // 0x14107faba: mov rax, qword ptr [rbp - 0x108]
    rax = v13639;

    // 0x14107fac1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v16092;

    // 0x14107fac8: sub rax, rcx
    rax = t162;

    // 0x14107facb: mov r11, qword ptr [rbp - 0x78]
    r11 = v19143;

    // 0x14107facf: imul rax, r11
    rax = v19568;

    // 0x14107fad3: add rax, rcx
    rax = t163;

    // 0x14107faee: mov r14, rax
    r14 = v19603;

    // 0x14107faf5: mov rdi, qword ptr [rbp - 0x90]
    rdi = v16362;

    // 0x14107fafc: mov rcx, rdi
    rcx = v19624;

    // 0x14107fb20: mov r8, rcx
    r8 = v19677;

    // 0x14107fb2a: mov r10, r8
    r10 = v19694;

    // 0x14107fb2d: add r8, qword ptr [rbp - 0x98]
    r8 = t164;

    // 0x14107fb3c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v16377;

    // 0x14107fb4b: mov rdi, qword ptr [rbp - 0x128]
    rdi = v13652;

    // 0x14107fb52: add rdi, qword ptr [rbp - 0x130]
    rdi = t165;

    // 0x14107fb59: imul rdi, r11
    rdi = v19742;

    // 0x14107fb5d: add rdi, r14
    rdi = t166;

    // 0x14107fb6d: mov rdx, r8
    rdx = v19704;

    // 0x14107fb70: and rdx, r11
    rdx = t167;

    // 0x14107fb73: mov r12, qword ptr [rbp - 0x118]
    r12 = v14199;

    // 0x14107fb7a: lea r14, [r12 + r8]
    r14 = t168;

    // 0x14107fb7e: and r14, r11
    r14 = t169;

    // 0x14107fb97: seta al
    rax = t170;

    // 0x14107fba1: lea rcx, [r12 + r8 + 0x18]
    rcx = t171;

    // 0x14107fba6: mov r12, qword ptr [rbp - 0x120]
    r12 = v12892;

    // 0x14107fbad: mov rdx, qword ptr [rbp - 0x18]
    rdx = v18535;

    // 0x14107fbb5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v18832;

    // 0x14107fbc1: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v18929;

    // 0x14107fbcd: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v19055;

    // 0x14107fbde: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v19205;

    // 0x14107fbf5: mov rdx, qword ptr [rbp - 0x108]
    rdx = v19582;

    // 0x14107fc04: mov rdx, qword ptr [rbp - 0x48]
    rdx = v14440;

    // 0x14107fc08: adc edx, dword ptr [rbp - 0x198]
    rdx = t172;

    // 0x14107fc16: add edx, r15d
    rdx = t173;

    // 0x14107fc19: and rcx, r11
    rcx = t174;

    // 0x14107fc20: adc edx, eax
    rdx = t175;

    // 0x14107fc22: shl rdx, 0x26
    rdx = t176;

    // 0x14107fc26: or rdx, rcx
    rdx = t177;

    // 0x14107fc29: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v13665;

    // 0x14107fc30: sub rcx, rdx
    rcx = t178;

    // 0x14107fc33: mov rax, rcx
    rax = v20018;

    // 0x14107fc36: mov r15, rcx
    r15 = v20018;

    // 0x14107fc39: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13384;

    // 0x14107fc41: add rdx, rax
    rdx = v20009;

    // 0x14107fc56: sub rcx, rdx
    rcx = t179;

    // 0x14107fc63: add rdx, rcx
    rdx = t180;

    // 0x14107fc66: imul rdx, qword ptr [rbp - 0x88]
    rdx = v20074;

    // 0x14107fc6e: add rax, rdx
    rax = v20082;

    // 0x14107fc71: sub r15, rax
    r15 = t181;

    // 0x14107fc8d: add r10, rsi
    r10 = v20108;

    // 0x14107fc94: sub rsi, r10
    rsi = v20104;

    // 0x14107fca1: lea rbx, [rsi + rax]
    rbx = v20130;

    // 0x14107fca5: mov r12, qword ptr [rbp - 0x80]
    r12 = v17657;

    // 0x14107fca9: imul rbx, r12
    rbx = v20132;

    // 0x14107fcc3: sub rsi, r11
    rsi = v20140;

    // 0x14107fcd3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v18146;

    // 0x14107fcd7: imul r8, rdi
    r8 = v20166;

    // 0x14107fce1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v18304;

    // 0x14107fcec: or rcx, rdi
    rcx = v20174;

    // 0x14107fcef: imul r15, rcx
    r15 = v20094;

    // 0x14107fd01: mov rax, qword ptr [rbp - 0x48]
    rax = v20036;

    // 0x14107fd05: sub rcx, rax
    rcx = t182;

    // 0x14107fd08: lea r14, [rax + rdx]
    r14 = t183;

    // 0x14107fd0c: sub rcx, rdx
    rcx = t184;

    // 0x14107fd0f: add r14, r15
    r14 = t185;

    // 0x14107fd12: sub rcx, r15
    rcx = t186;

    // 0x14107fd1f: add rdx, rcx
    rdx = t187;

    // 0x14107fd22: mov r15, qword ptr [rbp - 0x10]
    r15 = v18533;

    // 0x14107fd26: imul rdx, r15
    rdx = v20260;

    // 0x14107fd2a: add rdx, r14
    rdx = t188;

    // 0x14107fd2d: mov r14, qword ptr [rbp - 0x120]
    r14 = v12892;

    // 0x14107fd3b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v13532;

    // 0x14107fd42: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v13667;

    // 0x14107fd49: add rcx, rdx
    rcx = t189;

    // 0x14107fd4c: mov rax, qword ptr [rbp - 0x100]
    rax = v13029;

    // 0x14107fd53: sub rdx, rax
    rdx = t190;

    // 0x14107fd56: imul rdx, qword ptr [rbp - 0x78]
    rdx = v20309;

    // 0x14107fd5b: add rdx, rax
    rdx = t191;

    // 0x14107fd65: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v13553;

    // 0x14107fd6c: imul r13, rdx
    r13 = v20340;

    // 0x14107fd70: sub rcx, r13
    rcx = t192;

    // 0x14107fd73: imul rcx, rdi
    rcx = v20346;

    // 0x14107fd7a: sub rdx, rcx
    rdx = t193;

    // 0x14107fd7d: imul rdx, qword ptr [rbp - 0x68]
    rdx = v20366;

    // 0x14107fd86: add r13, rcx
    r13 = v20354;

    // 0x14107fd89: add r13, rdx
    r13 = t194;

    // 0x14107fd93: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v17192;

    // 0x14107fd9a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v17388;

    // 0x14107fdb3: add rcx, rdx
    rcx = v20413;

    // 0x14107fdc3: imul rdx, r12
    rdx = v20449;

    // 0x14107fdca: mov rdi, qword ptr [rbp - 0x58]
    rdi = v18426;

    // 0x14107fdf6: add rdi, rcx
    rdi = v20499;

    // 0x14107fe0f: sub rsi, r9
    rsi = v20180;

    // 0x14107fe1f: imul rsi, r15
    rsi = v20546;

    // 0x14107fe23: add rcx, qword ptr [rbp - 0xe8]
    rcx = v13626;

    // 0x14107fe2a: add rcx, r10
    rcx = v20558;

    // 0x14107fe30: add rcx, r11
    rcx = v20574;

    // 0x14107fe36: add rcx, r9
    rcx = v20590;

    // 0x14107fe4d: mov r12, r14
    r12 = v20282;

    // 0x14107fe57: pop rbp
    rbp = v12253;

    // 0x14061ce33: mov rbp, rsp
    rbp = v20647;

    // 0x14061ce36: sub rsp, 0x130
    rsp = 0x7fff001fed00;

    // 0x14061ce3d: mov r11, qword ptr [r12 + 0x88]
    r11 = v12231;

    // 0x14061ce45: mov rcx, qword ptr [r12 + 0x150]
    rcx = v20274;

    // 0x14061ce51: mov r13, qword ptr [r12 + 0x198]
    r13 = v20511;

    // 0x14061ce60: sub rax, rcx
    rax = t195;

    // 0x14061ce63: mov rdi, rax
    rdi = v20688;

    // 0x14061cec2: mov rcx, rax
    rcx = v20802;

    // 0x14061cec5: imul rcx, rdi
    rcx = v20696;

    // 0x14061ceed: mov r8, r11
    r8 = v20669;

    // 0x14061cef0: xor r8, rdi
    r8 = t196;

    // 0x14061cef3: imul r8, rdi
    r8 = t197;

    // 0x14061cef7: mov rcx, r8
    rcx = v20873;

    // 0x14061cefa: shr rcx, 0x3c
    rcx = t198;

    // 0x14061cefe: mov rsi, r8
    rsi = v20873;

    // 0x14061cf01: shr rsi, 0x20
    rsi = t199;

    // 0x14061cf05: shr rsi, cl
    rsi = t200;

    // 0x14061cf12: mov r10, r11
    r10 = v20669;

    // 0x14061cf15: xor r10, r9
    r10 = t201;

    // 0x14061cf18: imul r10, r9
    r10 = t202;

    // 0x14061cf1c: mov rcx, r10
    rcx = v20913;

    // 0x14061cf1f: shr rcx, 0x3c
    rcx = t203;

    // 0x14061cf23: mov rdx, r10
    rdx = v20913;

    // 0x14061cf26: shr rdx, 0x20
    rdx = t204;

    // 0x14061cf2a: shr rdx, cl
    rdx = t205;

    // 0x14061cf2d: xor rsi, r8
    rsi = t206;

    // 0x14061cf30: imul rsi, rdi
    rsi = t207;

    // 0x14061cf34: xor rdx, r10
    rdx = t208;

    // 0x14061cf37: imul rdx, r9
    rdx = t209;

    // 0x14061cf3b: xor rsi, rdx
    rsi = t210;

    // 0x14061cf48: add rdi, rsi
    rdi = t211;

    // 0x14061cf55: mov r8, r11
    r8 = v20669;

    // 0x14061cf58: xor r8, rsi
    r8 = t212;

    // 0x14061cf5b: imul r8, rsi
    r8 = t213;

    // 0x14061cf5f: mov rcx, r8
    rcx = v20992;

    // 0x14061cf62: shr rcx, 0x3c
    rcx = t214;

    // 0x14061cf66: mov r9, r8
    r9 = v20992;

    // 0x14061cf69: shr r9, 0x20
    r9 = t215;

    // 0x14061cf6d: shr r9, cl
    r9 = t216;

    // 0x14061cf70: xor r9, r8
    r9 = t217;

    // 0x14061cf73: imul r9, rsi
    r9 = t218;

    // 0x14061cf77: xor r9, rdx
    r9 = t219;

    // 0x14061cf84: xor r8, r9
    r8 = t220;

    // 0x14061cf91: mov r9, r11
    r9 = v20669;

    // 0x14061cf94: xor r9, rsi
    r9 = t221;

    // 0x14061cf97: imul r9, rsi
    r9 = t222;

    // 0x14061cf9b: mov rcx, r9
    rcx = v21059;

    // 0x14061cf9e: shr rcx, 0x3c
    rcx = t223;

    // 0x14061cfa2: mov r10, r9
    r10 = v21059;

    // 0x14061cfa5: shr r10, 0x20
    r10 = t224;

    // 0x14061cfa9: shr r10, cl
    r10 = t225;

    // 0x14061cfac: xor r10, r9
    r10 = t226;

    // 0x14061cfaf: imul r10, rsi
    r10 = t227;

    // 0x14061cfb3: xor r10, rdx
    r10 = t228;

    // 0x14061cfc0: xor rcx, r10
    rcx = t229;

    // 0x14061cfc5: or rcx, r8
    rcx = t230;

    // 0x14061cfc8: sete sil
    rsi = t231;

    // 0x14061cfd6: mov r9, r11
    r9 = v20669;

    // 0x14061cfd9: xor r9, r8
    r9 = t232;

    // 0x14061cfdc: imul r9, r8
    r9 = t233;

    // 0x14061cfe0: mov rcx, r9
    rcx = v21142;

    // 0x14061cfe3: shr rcx, 0x3c
    rcx = t234;

    // 0x14061cfe7: mov r10, r9
    r10 = v21142;

    // 0x14061cfea: shr r10, 0x20
    r10 = t235;

    // 0x14061cfee: shr r10, cl
    r10 = t236;

    // 0x14061cff1: xor r10, r9
    r10 = t237;

    // 0x14061cff4: imul r10, r8
    r10 = t238;

    // 0x14061cff8: xor r10, rdx
    r10 = t239;

    // 0x14061d00b: sete r14b
    r14 = t240;

    // 0x14061d019: mov rdx, r11
    rdx = v20669;

    // 0x14061d01c: xor rdx, r9
    rdx = t241;

    // 0x14061d01f: imul rdx, r9
    rdx = t242;

    // 0x14061d023: mov rcx, rdx
    rcx = v21219;

    // 0x14061d026: shr rcx, 0x3c
    rcx = t243;

    // 0x14061d02a: mov r10, rdx
    r10 = v21219;

    // 0x14061d02d: shr r10, 0x20
    r10 = t244;

    // 0x14061d031: shr r10, cl
    r10 = t245;

    // 0x14061d034: and r14d, esi
    r14 = t246;

    // 0x14061d037: imul r14, rdi
    r14 = t247;

    // 0x14061d03f: xor r10, rdx
    r10 = t248;

    // 0x14061d04c: mov rdi, r11
    rdi = v20669;

    // 0x14061d04f: mov rax, r11
    rax = v20669;

    // 0x14061d052: xor rdi, rdx
    rdi = t249;

    // 0x14061d055: imul rdi, rdx
    rdi = t250;

    // 0x14061d059: mov rcx, rdi
    rcx = v21291;

    // 0x14061d05c: shr rcx, 0x3c
    rcx = t251;

    // 0x14061d060: mov rsi, rdi
    rsi = v21291;

    // 0x14061d063: shr rsi, 0x20
    rsi = t252;

    // 0x14061d067: shr rsi, cl
    rsi = t253;

    // 0x14061d06a: xor rsi, rdi
    rsi = t254;

    // 0x14061d06d: imul rsi, rdx
    rsi = t255;

    // 0x14061d071: imul r10, r9
    r10 = t256;

    // 0x14061d075: xor rsi, r10
    rsi = t257;

    // 0x14061d078: mov r11, r10
    r11 = v21331;

    // 0x14061d085: mov r10, rax
    r10 = v21282;

    // 0x14061d08f: xor r10, r8
    r10 = t258;

    // 0x14061d092: imul r10, r8
    r10 = t259;

    // 0x14061d096: mov rcx, r10
    rcx = v21366;

    // 0x14061d099: shr rcx, 0x3c
    rcx = t260;

    // 0x14061d09d: mov rdx, r10
    rdx = v21366;

    // 0x14061d0a0: shr rdx, 0x20
    rdx = t261;

    // 0x14061d0a4: shr rdx, cl
    rdx = t262;

    // 0x14061d0b1: xor rdi, rsi
    rdi = t263;

    // 0x14061d0b4: xor rdx, r10
    rdx = t264;

    // 0x14061d0b7: imul rdx, r8
    rdx = t265;

    // 0x14061d0bb: xor rdx, r11
    rdx = t266;

    // 0x14061d0be: mov rbx, r11
    rbx = v21342;

    // 0x14061d0cf: mov r10, rax
    r10 = v21282;

    // 0x14061d0d2: xor r10, rsi
    r10 = t267;

    // 0x14061d0d5: imul r10, rsi
    r10 = t268;

    // 0x14061d0d9: mov rcx, r10
    rcx = v21446;

    // 0x14061d0dc: shr rcx, 0x3c
    rcx = t269;

    // 0x14061d0e0: mov r11, r10
    r11 = v21446;

    // 0x14061d0e3: shr r11, 0x20
    r11 = t270;

    // 0x14061d0e7: shr r11, cl
    r11 = t271;

    // 0x14061d0f4: xor r8, rdx
    r8 = t272;

    // 0x14061d0f7: xor r11, r10
    r11 = t273;

    // 0x14061d0fa: imul r11, rsi
    r11 = t274;

    // 0x14061d0fe: xor r11, rbx
    r11 = t275;

    // 0x14061d10b: xor r10, r11
    r10 = t276;

    // 0x14061d10e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v19165;

    // 0x14061d113: mov rsi, rcx
    rsi = v21511;

    // 0x14061d116: mov rbx, rcx
    rbx = v21511;

    // 0x14061d119: xor rsi, r9
    rsi = t277;

    // 0x14061d11c: imul rsi, r9
    rsi = t278;

    // 0x14061d120: mov rcx, rsi
    rcx = v21524;

    // 0x14061d123: shr rcx, 0x3c
    rcx = t279;

    // 0x14061d127: mov rdx, rsi
    rdx = v21524;

    // 0x14061d12a: shr rdx, 0x20
    rdx = t280;

    // 0x14061d12e: shr rdx, cl
    rdx = t281;

    // 0x14061d131: xor rdx, rsi
    rdx = t282;

    // 0x14061d13e: mov r11, rbx
    r11 = v21515;

    // 0x14061d141: xor r11, rsi
    r11 = t283;

    // 0x14061d144: imul r11, rsi
    r11 = t284;

    // 0x14061d148: mov rcx, r11
    rcx = v21571;

    // 0x14061d14b: shr rcx, 0x3c
    rcx = t285;

    // 0x14061d14f: mov rax, r11
    rax = v21571;

    // 0x14061d152: shr rax, 0x20
    rax = t286;

    // 0x14061d156: shr rax, cl
    rax = t287;

    // 0x14061d159: imul rdx, r9
    rdx = t288;

    // 0x14061d15d: xor rax, r11
    rax = t289;

    // 0x14061d160: imul rax, rsi
    rax = t290;

    // 0x14061d164: xor rdx, rax
    rdx = t291;

    // 0x14061d178: mov r9, rbx
    r9 = v21515;

    // 0x14061d17b: xor r9, rsi
    r9 = t292;

    // 0x14061d17e: imul r9, rsi
    r9 = t293;

    // 0x14061d182: mov rcx, r9
    rcx = v21644;

    // 0x14061d185: shr rcx, 0x3c
    rcx = t294;

    // 0x14061d189: mov r11, r9
    r11 = v21644;

    // 0x14061d18c: shr r11, 0x20
    r11 = t295;

    // 0x14061d190: shr r11, cl
    r11 = t296;

    // 0x14061d19d: xor rcx, rdx
    rcx = t297;

    // 0x14061d1a0: xor r11, r9
    r11 = t298;

    // 0x14061d1a3: imul r11, rsi
    r11 = t299;

    // 0x14061d1a7: xor r11, rax
    r11 = t300;

    // 0x14061d1bb: xor rdx, r11
    rdx = t301;

    // 0x14061d1be: or rdx, rcx
    rdx = t302;

    // 0x14061d1cb: mov r9, rbx
    r9 = v21515;

    // 0x14061d1ce: xor r9, rsi
    r9 = t303;

    // 0x14061d1d1: imul r9, rsi
    r9 = t304;

    // 0x14061d1d5: mov rcx, r9
    rcx = v21738;

    // 0x14061d1d8: shr rcx, 0x3c
    rcx = t305;

    // 0x14061d1dc: mov r11, r9
    r11 = v21738;

    // 0x14061d1df: shr r11, 0x20
    r11 = t306;

    // 0x14061d1e3: shr r11, cl
    r11 = t307;

    // 0x14061d1e6: xor r11, r9
    r11 = t308;

    // 0x14061d1e9: imul r11, rsi
    r11 = t309;

    // 0x14061d1ed: xor r11, rax
    r11 = t310;

    // 0x14061d1fa: xor rcx, r11
    rcx = t311;

    // 0x14061d1fd: mov rsi, qword ptr [r12]
    rsi = v19847;

    // 0x14061d201: add rsi, r14
    rsi = t312;

    // 0x14061d217: mov rsi, qword ptr [rbp - 0x20]
    rsi = v20849;

    // 0x14061d220: mov r14, r13
    r14 = v20684;

    // 0x14061d223: or rcx, rdx
    rcx = t313;

    // 0x14061d22b: sete cl
    rcx = t314;

    // 0x14061d22e: or r8, rdi
    r8 = t315;

    // 0x14061d244: or rcx, rax
    rcx = v21879;

    // 0x14061d253: or r8, r10
    r8 = t316;

    // 0x14061d256: sete al
    rax = t317;

    // 0x14061d260: setne bl
    rbx = t318;

    // 0x14061d263: or bl, sil
    rbx = t318;

    // 0x14061d266: and bl, dl
    rbx = t319;

    // 0x14061d268: movzx edx, bl
    rdx = t320;

    // 0x14061d272: or rdx, rcx
    rdx = v21955;

    // 0x14061d286: imul rcx, rdx
    rcx = t321;

    // 0x14061d294: add rdx, rcx
    rdx = t322;

    // 0x14061d297: mov r9, rdx
    r9 = v21994;

    // 0x14061d2a7: mov r15, qword ptr [r12 + 0xa8]
    r15 = v19910;

    // 0x14061d2b9: mov rdx, rdi
    rdx = v22017;

    // 0x14061d2d0: mov r10, qword ptr [rbp - 0x18]
    r10 = v20802;

    // 0x14061d2d4: imul rsi, r10
    rsi = v22048;

    // 0x14061d2e2: imul r9, qword ptr [r12 + 0x48]
    r9 = t323;

    // 0x14061d2ef: mov rax, qword ptr [r12 + 8]
    rax = v19860;

    // 0x14061d2fb: mov rax, qword ptr [r12 + 0x30]
    rax = v19873;

    // 0x14061d307: mov rax, qword ptr [r12 + 0xc0]
    rax = v12609;

    // 0x14061d313: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v12241;

    // 0x14061d322: mov rax, qword ptr [r12 + 0xf0]
    rax = v19556;

    // 0x14061d331: mov rax, qword ptr [r12 + 0x158]
    rax = v20321;

    // 0x14061d340: mov rdx, qword ptr [r12 + 0x170]
    rdx = v20394;

    // 0x14061d34f: mov r13, qword ptr [rbp - 0x50]
    r13 = v20671;

    // 0x14061d353: mov rax, qword ptr [rbp - 0x10]
    rax = v20817;

    // 0x14061d372: mov rsi, r14
    rsi = v21841;

    // 0x14061d37c: mov rax, rdi
    rax = v22017;

    // 0x14061d38f: imul rdx, r10
    rdx = v22239;

    // 0x14061d3b9: mov r8, qword ptr [rbp - 0x38]
    r8 = v20688;

    // 0x14061d3bd: mov r9, r8
    r9 = v22305;

    // 0x14061d3c0: sub r9, rdi
    r9 = t324;

    // 0x14061d3cd: add r9, rdx
    r9 = t325;

    // 0x14061d3d7: mov r12, r9
    r12 = v22319;

    // 0x14061d3da: imul r12, r10
    r12 = v22338;

    // 0x14061d3e8: add r10, r13
    r10 = t326;

    // 0x14061d3eb: add r10, rdi
    r10 = t327;

    // 0x14061d3f2: sub rsi, r13
    rsi = t328;

    // 0x14061d451: or r11, rcx
    r11 = v22471;

    // 0x14061d478: or r11, rax
    r11 = v22563;

    // 0x14061d485: mov r14, r11
    r14 = v22579;

    // 0x14061d488: xor r14, rbx
    r14 = v22586;

    // 0x14061d48f: mov rcx, r14
    rcx = v22597;

    // 0x14061d496: mov rax, r14
    rax = v22597;

    // 0x14061d4b1: mov r15, r11
    r15 = v22579;

    // 0x14061d4b4: xor r15, r14
    r15 = v22637;

    // 0x14061d4bb: mov rcx, r15
    rcx = v22648;

    // 0x14061d4c2: mov rbx, r15
    rbx = v22648;

    // 0x14061d4ed: mov r15, r11
    r15 = v22579;

    // 0x14061d4f0: xor r15, rax
    r15 = v22704;

    // 0x14061d4f7: mov rcx, r15
    rcx = v22715;

    // 0x14061d4fe: mov r12, r15
    r12 = v22715;

    // 0x14061d505: shr r12, cl
    r12 = v22730;

    // 0x14061d521: or rcx, r14
    rcx = v22697;

    // 0x14061d531: xor r11, r14
    r11 = v22787;

    // 0x14061d538: mov rcx, r11
    rcx = v22796;

    // 0x14061d53f: mov r15, r11
    r15 = v22796;

    // 0x14061d56a: mov rax, r11
    rax = v22862;

    // 0x14061d571: imul rax, rsi
    rax = v22364;

    // 0x14061d575: sub r8, rax
    r8 = t329;

    // 0x14061d578: add rax, qword ptr [rbp - 0x50]
    rax = t330;

    // 0x14061d57c: mov r12, qword ptr [rbp - 0x18]
    r12 = v20802;

    // 0x14061d580: imul r8, r12
    r8 = v22886;

    // 0x14061d592: mov r13, qword ptr [rbp - 0x28]
    r13 = v21841;

    // 0x14061d59d: mov r8, qword ptr [rbp - 0x78]
    r8 = v22013;

    // 0x14061d5b5: imul r15, r11
    r15 = v22943;

    // 0x14061d5b9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v22017;

    // 0x14061d5c9: imul r14, r12
    r14 = v22959;

    // 0x14061d5de: mov rbx, rsi
    rbx = v22364;

    // 0x14061d5e1: sub rbx, rdi
    rbx = t331;

    // 0x14061d5ee: add rbx, rsi
    rbx = t332;

    // 0x14061d5f1: imul rbx, r11
    rbx = v23011;

    // 0x14061d5f5: sub r9, rbx
    r9 = t333;

    // 0x14061d5f8: add rbx, r10
    rbx = t334;

    // 0x14061d61b: imul rax, r11
    rax = v23058;

    // 0x14061d628: mov rdx, r12
    rdx = v22902;

    // 0x14061d62b: imul rsi, r12
    rsi = v23078;

    // 0x14061d645: imul r9, rdx
    r9 = v23023;

    // 0x14061d66f: and r13d, edx
    r13 = 0x0;

    // 0x14061d672: and r12d, edx
    r12 = 0x0;

    // 0x14061d6c5: or r9, rcx
    r9 = v23284;

    // 0x14061d6ea: or r9, rcx
    r9 = v23385;

    // 0x14061d6f7: mov r10, r9
    r10 = v23392;

    // 0x14061d6fa: xor r10, r8
    r10 = v23399;

    // 0x14061d701: mov rcx, r10
    rcx = v23410;

    // 0x14061d708: mov rsi, r10
    rsi = v23410;

    // 0x14061d723: mov rbx, r9
    rbx = v23392;

    // 0x14061d726: xor rbx, r10
    rbx = v23450;

    // 0x14061d72d: mov rcx, rbx
    rcx = v23461;

    // 0x14061d734: mov r8, rbx
    r8 = v23461;

    // 0x14061d752: mov rbx, r9
    rbx = v23392;

    // 0x14061d755: xor rbx, r10
    rbx = v23508;

    // 0x14061d75c: mov rcx, rbx
    rcx = v23519;

    // 0x14061d763: mov r14, rbx
    r14 = v23519;

    // 0x14061d793: or r10, rcx
    r10 = v23550;

    // 0x14061d7a4: xor r9, r10
    r9 = v23600;

    // 0x14061d7ab: mov rcx, r9
    rcx = v23609;

    // 0x14061d7b2: mov rbx, r9
    rbx = v23609;

    // 0x14061d7dd: add rdi, qword ptr [rbp - 0x38]
    rdi = t335;

    // 0x14061d7eb: add rsi, qword ptr [rbp - 0x50]
    rsi = t336;

    // 0x14061d7ef: add rsi, rax
    rsi = t337;

    // 0x14061d7f2: mov r14, qword ptr [rbp - 0x10]
    r14 = t338;

    // 0x14061d7f6: imul r14, rcx
    r14 = v23715;

    // 0x14061d7fa: sub rdi, r14
    rdi = t339;

    // 0x14061d7fd: mov r15, qword ptr [rbp - 0x18]
    r15 = v20802;

    // 0x14061d801: imul rdi, r15
    rdi = v23721;

    // 0x14061d805: add r14, rsi
    r14 = t340;

    // 0x14061d85c: sub rsi, rdx
    rsi = t341;

    // 0x14061d85f: imul rsi, rcx
    rsi = v23887;

    // 0x14061d86a: mov rax, r10
    rax = v23899;

    // 0x14061d870: lea rcx, [rsi + rdx]
    rcx = t342;

    // 0x14061d874: sub rax, rsi
    rax = t343;

    // 0x14061d877: imul rax, r15
    rax = v23913;

    // 0x14061d8d6: mov r11, qword ptr [rbp - 0x28]
    r11 = v21841;

    // 0x14061d8ee: mov rsi, r10
    rsi = v23899;

    // 0x14061d8f1: mov rax, r10
    rax = v23899;

    // 0x14061d8f4: mov r9, qword ptr [rbp - 0x70]
    r9 = v22130;

    // 0x14061d8fb: mov rcx, rax
    rcx = v24106;

    // 0x14061d90e: mov r10, qword ptr [rbp - 0x20]
    r10 = v20849;

    // 0x14061d922: add rdi, rdx
    rdi = v24151;

    // 0x14061d949: add r8, rdx
    r8 = v24198;

    // 0x14061d959: mov rcx, qword ptr [rbp - 0x78]
    rcx = v22013;

    // 0x14061d980: imul rdx, qword ptr [rbp - 0x48]
    rdx = v24243;

    // 0x14061d99c: mov rbx, rcx
    rbx = v24301;

    // 0x14061d99f: mov r9, qword ptr [rbp - 0x90]
    r9 = v22156;

    // 0x14061d9a6: mov rcx, r9
    rcx = v24311;

    // 0x14061d9b7: mov rax, rcx
    rax = v24315;

    // 0x14061d9bd: mov rsi, rax
    rsi = v24326;

    // 0x14061d9c8: imul rbx, r10
    rbx = 0x0;

    // 0x14061d9f7: xor r9, r11
    r9 = 0x4fdba5271c34deae;

    // 0x14061d9fa: add rax, rsi
    rax = 0x2775985d0a814a8;

    // 0x14061d9fd: adc edx, ecx
    rdx = 0x355b450c;

    // 0x14061d9ff: mov ecx, 0x46edfb6
    rcx = 0x46edfb6;

    // 0x14061da0e: mov r15d, 0x3fffffff
    r15 = 0x3fffffff;

    // 0x14061da14: and r14d, r15d
    r14 = 0x1516f45e;

    // 0x14061da17: neg esi
    rsi = 0xffafd6c0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t358;
    *(uint8_t*)0x7fff001fee96 = t359;
    *(uint8_t*)0x7fff001fee95 = t360;
    *(uint8_t*)0x7fff001fee94 = t361;
    *(uint8_t*)0x7fff001fee93 = t362;
    *(uint8_t*)0x7fff001fee92 = t363;
    *(uint8_t*)0x7fff001fee91 = t364;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t365;
    *(uint8_t*)0x7fff001feece = t366;
    *(uint8_t*)0x7fff001feecd = t367;
    *(uint8_t*)0x7fff001feecc = t368;
    *(uint8_t*)0x7fff001feecb = t369;
    *(uint8_t*)0x7fff001feeca = t370;
    *(uint8_t*)0x7fff001feec9 = t371;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t379;
    *(uint8_t*)0x7fff001fef2e = t380;
    *(uint8_t*)0x7fff001fef2d = t381;
    *(uint8_t*)0x7fff001fef2c = t382;
    *(uint8_t*)0x7fff001fef2b = t383;
    *(uint8_t*)0x7fff001fef2a = t384;
    *(uint8_t*)0x7fff001fef29 = t385;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t386;
    *(uint8_t*)0x7fff001fef3e = t387;
    *(uint8_t*)0x7fff001fef3d = t388;
    *(uint8_t*)0x7fff001fef3c = t389;
    *(uint8_t*)0x7fff001fef3b = t390;
    *(uint8_t*)0x7fff001fef3a = t391;
    *(uint8_t*)0x7fff001fef39 = t392;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t393;
    *(uint8_t*)0x7fff001fef46 = t394;
    *(uint8_t*)0x7fff001fef45 = t395;
    *(uint8_t*)0x7fff001fef44 = t396;
    *(uint8_t*)0x7fff001fef43 = t397;
    *(uint8_t*)0x7fff001fef42 = t398;
    *(uint8_t*)0x7fff001fef41 = t399;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t407;
    *(uint8_t*)0x7fff001fef96 = t408;
    *(uint8_t*)0x7fff001fef95 = t409;
    *(uint8_t*)0x7fff001fef94 = t410;
    *(uint8_t*)0x7fff001fef93 = t411;
    *(uint8_t*)0x7fff001fef92 = t412;
    *(uint8_t*)0x7fff001fef91 = t413;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t414;
    *(uint8_t*)0x7fff001fef9e = t415;
    *(uint8_t*)0x7fff001fef9d = t416;
    *(uint8_t*)0x7fff001fef9c = t417;
    *(uint8_t*)0x7fff001fef9b = t418;
    *(uint8_t*)0x7fff001fef9a = t419;
    *(uint8_t*)0x7fff001fef99 = t420;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t421;
    *(uint8_t*)0x7fff001fefb6 = t422;
    *(uint8_t*)0x7fff001fefb5 = t423;
    *(uint8_t*)0x7fff001fefb4 = t424;
    *(uint8_t*)0x7fff001fefb3 = t425;
    *(uint8_t*)0x7fff001fefb2 = t426;
    *(uint8_t*)0x7fff001fefb1 = t427;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14046305b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140045516: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140045527: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14217e869: push rbp
    *(uint8_t*)0x7fff001fee37 = t400;
    *(uint8_t*)0x7fff001fee36 = t401;
    *(uint8_t*)0x7fff001fee35 = t402;
    *(uint8_t*)0x7fff001fee34 = t403;
    *(uint8_t*)0x7fff001fee33 = t404;
    *(uint8_t*)0x7fff001fee32 = t405;
    *(uint8_t*)0x7fff001fee31 = t406;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14217e89e: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x70bdfbab3f8b4348;

    // 0x14217e8af: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x708eb4460a92ff3;

    // 0x14217e8c5: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x708eb4460a92ff4;

    // 0x14217e8db: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xa9a2010174b1d504;

    // 0x14217e8e1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2881;

    // 0x14217e8f1: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xa9a2010174b1d503;

    // 0x14217e90d: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2911;

    // 0x14217e93c: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v2984;

    // 0x14217e948: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t428;
    *(uint8_t*)0x7fff001fed96 = t429;
    *(uint8_t*)0x7fff001fed95 = t430;
    *(uint8_t*)0x7fff001fed94 = t431;
    *(uint8_t*)0x7fff001fed93 = t432;
    *(uint8_t*)0x7fff001fed92 = t433;
    *(uint8_t*)0x7fff001fed91 = t434;
    *(uint64_t*)0x7fff001fed90 = v2997;

    // 0x14217e954: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t435;
    *(uint8_t*)0x7fff001fecde = t436;
    *(uint8_t*)0x7fff001fecdd = t437;
    *(uint8_t*)0x7fff001fecdc = t438;
    *(uint8_t*)0x7fff001fecdb = t439;
    *(uint8_t*)0x7fff001fecda = t440;
    *(uint8_t*)0x7fff001fecd9 = t441;
    *(uint64_t*)0x7fff001fecd8 = v3010;

    // 0x14217e965: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t442;
    *(uint8_t*)0x7fff001fecee = t443;
    *(uint8_t*)0x7fff001feced = t444;
    *(uint8_t*)0x7fff001fecec = t445;
    *(uint8_t*)0x7fff001feceb = t446;
    *(uint8_t*)0x7fff001fecea = t447;
    *(uint8_t*)0x7fff001fece9 = t448;
    *(uint64_t*)0x7fff001fece8 = v3025;

    // 0x14217e974: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t449;
    *(uint8_t*)0x7fff001fecce = t450;
    *(uint8_t*)0x7fff001feccd = t451;
    *(uint8_t*)0x7fff001feccc = t452;
    *(uint8_t*)0x7fff001feccb = t453;
    *(uint8_t*)0x7fff001fecca = t454;
    *(uint8_t*)0x7fff001fecc9 = t455;
    *(uint64_t*)0x7fff001fecc8 = v3038;

    // 0x14217e983: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3051;

    // 0x14217e98f: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v3064;

    // 0x14217e99e: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3077;

    // 0x14217e9ad: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t456;
    *(uint8_t*)0x7fff001fecbe = t457;
    *(uint8_t*)0x7fff001fecbd = t458;
    *(uint8_t*)0x7fff001fecbc = t459;
    *(uint8_t*)0x7fff001fecbb = t460;
    *(uint8_t*)0x7fff001fecba = t461;
    *(uint8_t*)0x7fff001fecb9 = t462;
    *(uint64_t*)0x7fff001fecb8 = v3090;

    // 0x14217e9bc: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t463;
    *(uint8_t*)0x7fff001fecb6 = t464;
    *(uint8_t*)0x7fff001fecb5 = t465;
    *(uint8_t*)0x7fff001fecb4 = t466;
    *(uint8_t*)0x7fff001fecb3 = t467;
    *(uint8_t*)0x7fff001fecb2 = t468;
    *(uint8_t*)0x7fff001fecb1 = t469;
    *(uint64_t*)0x7fff001fecb0 = v3103;

    // 0x14217e9cb: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t470;
    *(uint8_t*)0x7fff001fed86 = t471;
    *(uint8_t*)0x7fff001fed85 = t472;
    *(uint8_t*)0x7fff001fed84 = t473;
    *(uint8_t*)0x7fff001fed83 = t474;
    *(uint8_t*)0x7fff001fed82 = t475;
    *(uint8_t*)0x7fff001fed81 = t476;
    *(uint64_t*)0x7fff001fed80 = v3116;

    // 0x14217e9da: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t477;
    *(uint8_t*)0x7fff001fed56 = t478;
    *(uint8_t*)0x7fff001fed55 = t479;
    *(uint8_t*)0x7fff001fed54 = t480;
    *(uint8_t*)0x7fff001fed53 = t481;
    *(uint8_t*)0x7fff001fed52 = t482;
    *(uint8_t*)0x7fff001fed51 = t483;
    *(uint64_t*)0x7fff001fed50 = v3129;

    // 0x14217e9e9: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t484;
    *(uint8_t*)0x7fff001fecae = t485;
    *(uint8_t*)0x7fff001fecad = t486;
    *(uint8_t*)0x7fff001fecac = t487;
    *(uint8_t*)0x7fff001fecab = t488;
    *(uint8_t*)0x7fff001fecaa = t489;
    *(uint8_t*)0x7fff001feca9 = t490;
    *(uint64_t*)0x7fff001feca8 = v3142;

    // 0x14217ea0a: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2922;

    // 0x14217ea28: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3214;

    // 0x14217ea4e: mov qword ptr [rbp - 0x150], rbx
    *(uint64_t*)0x7fff001fece0 = v3023;

    // 0x14217ea55: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2827;

    // 0x14217eaaa: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3401;

    // 0x14217eab5: mov qword ptr [rbp - 0x170], r12
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x14217ead6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3454;

    // 0x14217eaf5: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3285;

    // 0x14217eaff: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3155;

    // 0x14217eb0c: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3501;

    // 0x14217eb16: mov dword ptr [rbp - 0xb4], edi
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x14217eb23: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v3562;

    // 0x14217eb34: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14217eb4a: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217eb4d: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14217eb53: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217eb81: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217eb86: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217ec3e: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3905;

    // 0x14217ec90: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217ec9d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4082;

    // 0x14217eca9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4102;

    // 0x14217ecf8: cmp r10d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217ed94: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v4228;

    // 0x14217edba: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4346;

    // 0x14217ee0c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217ee19: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4532;

    // 0x14217ee4c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4594;

    // 0x14217ef45: mov qword ptr [rcx + r12], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0xdc;
    *(uint64_t*)0x7fff001ff008 = v4874;

    // 0x14217efb8: mov word ptr [r8 + rax], di
    *(uint16_t*)0x7fff001fedc0 = 0x0;

    // 0x14217f006: mov dword ptr [r10 + r8], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14217f162: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5454;

    // 0x14217f18b: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5511;

    // 0x14217f19a: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5541;

    // 0x14217f2a3: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v5836;

    // 0x14217f2b3: mov qword ptr [rbp - 0x140], r9
    *(uint64_t*)0x7fff001fecf0 = v5853;

    // 0x14217f2c2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5870;

    // 0x14217f2d1: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v5889;

    // 0x14217f2ed: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v5915;

    // 0x14217f2fe: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v5936;

    // 0x14217f30c: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v5957;

    // 0x14217f31b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5978;

    // 0x14217f327: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5995;

    // 0x14217f347: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6036;

    // 0x14217f3e2: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v6209;

    // 0x14217f400: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v6249;

    // 0x14217f418: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6277;

    // 0x14217f47b: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v6391;

    // 0x14217f494: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6415;

    // 0x14217f5e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6813;

    // 0x14217f602: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6848;

    // 0x14217f63a: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v6919;

    // 0x14217f742: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v6967;

    // 0x14217f777: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe7fcf7755c5caac3;

    // 0x14217f7b6: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v7361;

    // 0x14217f7f1: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v7343;

    // 0x14217f7f8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7464;

    // 0x14217f876: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7607;

    // 0x14217f87d: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t491;
    *(uint8_t*)0x7fff001fed96 = t492;
    *(uint8_t*)0x7fff001fed95 = t493;
    *(uint8_t*)0x7fff001fed94 = t494;
    *(uint8_t*)0x7fff001fed93 = t495;
    *(uint8_t*)0x7fff001fed92 = t496;
    *(uint8_t*)0x7fff001fed91 = t497;
    *(uint64_t*)0x7fff001fed90 = v7633;

    // 0x14217f8a9: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v7546;

    // 0x14217f92e: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v7614;

    // 0x14217f94b: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7901;

    // 0x14217f964: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t498;
    *(uint8_t*)0x7fff001fee2e = t499;
    *(uint8_t*)0x7fff001fee2d = t500;
    *(uint8_t*)0x7fff001fee2c = t501;
    *(uint8_t*)0x7fff001fee2b = t502;
    *(uint8_t*)0x7fff001fee2a = t503;
    *(uint8_t*)0x7fff001fee29 = t504;
    *(uint64_t*)0x7fff001fee28 = v7930;

    // 0x14217f97d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t505;
    *(uint8_t*)0x7fff001fee0e = t506;
    *(uint8_t*)0x7fff001fee0d = t507;
    *(uint8_t*)0x7fff001fee0c = t508;
    *(uint8_t*)0x7fff001fee0b = t509;
    *(uint8_t*)0x7fff001fee0a = t510;
    *(uint8_t*)0x7fff001fee09 = t511;
    *(uint64_t*)0x7fff001fee08 = v7965;

    // 0x14217f98d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7990;

    // 0x14217f9b7: cmp rdi, rax
    *(bytes<0>*)<sym> = v8013;

    // 0x14217f9bd: cmp rax, rdx
    *(bytes<0>*)<sym> = v8015;

    // 0x14217fa12: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa23: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa2b: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8216;

    // 0x14217fa46: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa4e: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa5a: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa73: mov qword ptr [rdx], rsi
    *(uint64_t*)0x7fff001fee40 = v8333;

    // 0x14217fa7d: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
    *(uint64_t*)0x7fff001fee48 = v8346;

    // 0x14217fa81: mov qword ptr [rdx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t519;
    *(uint8_t*)0x7fff001fee76 = t520;
    *(uint8_t*)0x7fff001fee75 = t521;
    *(uint8_t*)0x7fff001fee74 = t522;
    *(uint8_t*)0x7fff001fee73 = t523;
    *(uint8_t*)0x7fff001fee72 = t524;
    *(uint8_t*)0x7fff001fee71 = t525;
    *(uint64_t*)0x7fff001fee70 = v7771;

    // 0x14217fa85: mov qword ptr [rdx + 0x48], r12
    *(uint64_t*)0x7fff001fee88 = v7889;

    // 0x14217fa8d: mov qword ptr [rdx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t526;
    *(uint8_t*)0x7fff001fee96 = t527;
    *(uint8_t*)0x7fff001fee95 = t528;
    *(uint8_t*)0x7fff001fee94 = t529;
    *(uint8_t*)0x7fff001fee93 = t530;
    *(uint8_t*)0x7fff001fee92 = t531;
    *(uint8_t*)0x7fff001fee91 = t532;
    *(uint64_t*)0x7fff001fee90 = v8381;

    // 0x14217fa95: mov qword ptr [rdx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t533;
    *(uint8_t*)0x7fff001feece = t534;
    *(uint8_t*)0x7fff001feecd = t535;
    *(uint8_t*)0x7fff001feecc = t536;
    *(uint8_t*)0x7fff001feecb = t537;
    *(uint8_t*)0x7fff001feeca = t538;
    *(uint8_t*)0x7fff001feec9 = t539;
    *(uint64_t*)0x7fff001feec8 = v8394;

    // 0x14217faa0: mov qword ptr [rdx + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v8407;

    // 0x14217faaf: cmp dword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fb21: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v8583;

    // 0x14217fb41: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t540;
    *(uint8_t*)0x7fff001fef3e = t541;
    *(uint8_t*)0x7fff001fef3d = t542;
    *(uint8_t*)0x7fff001fef3c = t543;
    *(uint8_t*)0x7fff001fef3b = t544;
    *(uint8_t*)0x7fff001fef3a = t545;
    *(uint8_t*)0x7fff001fef39 = t546;
    *(uint64_t*)0x7fff001fef38 = v8618;

    // 0x14217fb61: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t547;
    *(uint8_t*)0x7fff001fef66 = t548;
    *(uint8_t*)0x7fff001fef65 = t549;
    *(uint8_t*)0x7fff001fef64 = t550;
    *(uint8_t*)0x7fff001fef63 = t551;
    *(uint8_t*)0x7fff001fef62 = t552;
    *(uint8_t*)0x7fff001fef61 = t553;
    *(uint64_t*)0x7fff001fef60 = v8653;

    // 0x14217fb81: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t554;
    *(uint8_t*)0x7fff001fef96 = t555;
    *(uint8_t*)0x7fff001fef95 = t556;
    *(uint8_t*)0x7fff001fef94 = t557;
    *(uint8_t*)0x7fff001fef93 = t558;
    *(uint8_t*)0x7fff001fef92 = t559;
    *(uint8_t*)0x7fff001fef91 = t560;
    *(uint64_t*)0x7fff001fef90 = v8688;

    // 0x14217fba1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t561;
    *(uint8_t*)0x7fff001fef9e = t562;
    *(uint8_t*)0x7fff001fef9d = t563;
    *(uint8_t*)0x7fff001fef9c = t564;
    *(uint8_t*)0x7fff001fef9b = t565;
    *(uint8_t*)0x7fff001fef9a = t566;
    *(uint8_t*)0x7fff001fef99 = t567;
    *(uint64_t*)0x7fff001fef98 = v8723;

    // 0x14217fc02: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t568;
    *(uint8_t*)0x7fff001fefb6 = t569;
    *(uint8_t*)0x7fff001fefb5 = t570;
    *(uint8_t*)0x7fff001fefb4 = t571;
    *(uint8_t*)0x7fff001fefb3 = t572;
    *(uint8_t*)0x7fff001fefb2 = t573;
    *(uint8_t*)0x7fff001fefb1 = t574;
    *(uint64_t*)0x7fff001fefb0 = v8837;

    // 0x14217fc63: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8950;

    // 0x14217fc86: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x8d;
    *(uint8_t*)0x7fff001fefe6 = 0x24;
    *(uint8_t*)0x7fff001fefe5 = 0x3e;
    *(uint8_t*)0x7fff001fefe4 = 0xe8;
    *(uint8_t*)0x7fff001fefe3 = 0x6f;
    *(uint8_t*)0x7fff001fefe2 = 0xa4;
    *(uint8_t*)0x7fff001fefe1 = 0xe6;
    *(uint64_t*)0x7fff001fefe0 = v8980;

    // 0x14217fcbb: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v9033;

    // 0x1404237c5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1404237c9;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t575;
    *(uint8_t*)0x7fff001fee3e = t576;
    *(uint8_t*)0x7fff001fee3d = t577;
    *(uint8_t*)0x7fff001fee3c = t578;
    *(uint8_t*)0x7fff001fee3b = t579;
    *(uint8_t*)0x7fff001fee3a = t580;
    *(uint8_t*)0x7fff001fee39 = t581;
    *(uint64_t*)0x7fff001fee38 = v9246;

    // 0x14038d2b5: movups xmmword ptr [rsp + 0x10], xmm2
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t582;
    *(uint8_t*)0x7fff001fee66 = t583;
    *(uint8_t*)0x7fff001fee65 = t584;
    *(uint8_t*)0x7fff001fee64 = t585;
    *(uint8_t*)0x7fff001fee63 = t586;
    *(uint8_t*)0x7fff001fee62 = t587;
    *(uint8_t*)0x7fff001fee61 = t588;
    *(uint64_t*)0x7fff001fee60 = v9252;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v9256;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t589;
    *(uint8_t*)0x7fff001fee86 = t590;
    *(uint8_t*)0x7fff001fee85 = t591;
    *(uint8_t*)0x7fff001fee84 = t592;
    *(uint8_t*)0x7fff001fee83 = t593;
    *(uint8_t*)0x7fff001fee82 = t594;
    *(uint8_t*)0x7fff001fee81 = t595;
    *(uint64_t*)0x7fff001fee80 = v9258;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t596;
    *(uint8_t*)0x7fff001feebe = t597;
    *(uint8_t*)0x7fff001feebd = t598;
    *(uint8_t*)0x7fff001feebc = t599;
    *(uint8_t*)0x7fff001feebb = t600;
    *(uint8_t*)0x7fff001feeba = t601;
    *(uint8_t*)0x7fff001feeb9 = t602;
    *(uint64_t*)0x7fff001feeb8 = v9266;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v9278;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9532;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9546;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9580;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9593;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t603;
    *(uint8_t*)0x7fff001fee1e = t604;
    *(uint8_t*)0x7fff001fee1d = t605;
    *(uint8_t*)0x7fff001fee1c = t606;
    *(uint8_t*)0x7fff001fee1b = t607;
    *(uint8_t*)0x7fff001fee1a = t608;
    *(uint8_t*)0x7fff001fee19 = t609;
    *(uint64_t*)0x7fff001fee18 = v9296;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9655;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t610;
    *(uint8_t*)0x7fff001fef1e = t611;
    *(uint8_t*)0x7fff001fef1d = t612;
    *(uint8_t*)0x7fff001fef1c = t613;
    *(uint8_t*)0x7fff001fef1b = t614;
    *(uint8_t*)0x7fff001fef1a = t615;
    *(uint8_t*)0x7fff001fef19 = t616;
    *(uint64_t*)0x7fff001fef18 = v9276;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9671;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t617;
    *(uint8_t*)0x7fff001fef2e = t618;
    *(uint8_t*)0x7fff001fef2d = t619;
    *(uint8_t*)0x7fff001fef2c = t620;
    *(uint8_t*)0x7fff001fef2b = t621;
    *(uint8_t*)0x7fff001fef2a = t622;
    *(uint8_t*)0x7fff001fef29 = t623;
    *(uint64_t*)0x7fff001fef28 = v9280;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t624;
    *(uint8_t*)0x7fff001fef36 = t625;
    *(uint8_t*)0x7fff001fef35 = t626;
    *(uint8_t*)0x7fff001fef34 = t627;
    *(uint8_t*)0x7fff001fef33 = t628;
    *(uint8_t*)0x7fff001fef32 = t629;
    *(uint8_t*)0x7fff001fef31 = t630;
    *(uint64_t*)0x7fff001fef30 = v9282;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v9284;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t631;
    *(uint8_t*)0x7fff001fef56 = t632;
    *(uint8_t*)0x7fff001fef55 = t633;
    *(uint8_t*)0x7fff001fef54 = t634;
    *(uint8_t*)0x7fff001fef53 = t635;
    *(uint8_t*)0x7fff001fef52 = t636;
    *(uint8_t*)0x7fff001fef51 = t637;
    *(uint64_t*)0x7fff001fef50 = v9288;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v9290;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t638;
    *(uint8_t*)0x7fff001fef86 = t639;
    *(uint8_t*)0x7fff001fef85 = t640;
    *(uint8_t*)0x7fff001fef84 = t641;
    *(uint8_t*)0x7fff001fef83 = t642;
    *(uint8_t*)0x7fff001fef82 = t643;
    *(uint8_t*)0x7fff001fef81 = t644;
    *(uint64_t*)0x7fff001fef80 = v9668;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t645;
    *(uint8_t*)0x7fff001fef8e = t646;
    *(uint8_t*)0x7fff001fef8d = t647;
    *(uint8_t*)0x7fff001fef8c = t648;
    *(uint8_t*)0x7fff001fef8b = t649;
    *(uint8_t*)0x7fff001fef8a = t650;
    *(uint8_t*)0x7fff001fef89 = t651;
    *(uint64_t*)0x7fff001fef88 = v9298;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t652;
    *(uint8_t*)0x7fff001fefa6 = t653;
    *(uint8_t*)0x7fff001fefa5 = t654;
    *(uint8_t*)0x7fff001fefa4 = t655;
    *(uint8_t*)0x7fff001fefa3 = t656;
    *(uint8_t*)0x7fff001fefa2 = t657;
    *(uint8_t*)0x7fff001fefa1 = t658;
    *(uint64_t*)0x7fff001fefa0 = v9302;

    // 0x140247ad3: mov qword ptr [r12 + 0x190], 0xffffffffffffffd0
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffffd0;

    // 0x140247ae6: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9971;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9993;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t659;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v9359;
    *(uint8_t*)0x7fff001fee16 = v9360;
    *(uint8_t*)0x7fff001fee15 = v9361;
    *(uint8_t*)0x7fff001fee14 = v9362;
    *(uint8_t*)0x7fff001fee13 = v9363;
    *(uint8_t*)0x7fff001fee12 = v9364;
    *(uint8_t*)0x7fff001fee11 = v9365;
    *(uint8_t*)0x7fff001fee0f = v9340;
    *(uint8_t*)0x7fff001fee0e = v9341;
    *(uint8_t*)0x7fff001fee0d = v9342;
    *(uint8_t*)0x7fff001fee0c = v9343;
    *(uint8_t*)0x7fff001fee0b = v9344;
    *(uint8_t*)0x7fff001fee0a = v9345;
    *(uint8_t*)0x7fff001fee09 = v9346;
    *(uint128_t*)0x7fff001fee08 = v10026;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t660;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v9389;
    *(uint8_t*)0x7fff001fee36 = v9390;
    *(uint8_t*)0x7fff001fee35 = v9391;
    *(uint8_t*)0x7fff001fee34 = v9392;
    *(uint8_t*)0x7fff001fee33 = v9393;
    *(uint8_t*)0x7fff001fee32 = v9394;
    *(uint8_t*)0x7fff001fee31 = v9395;
    *(uint8_t*)0x7fff001fee2f = v9370;
    *(uint8_t*)0x7fff001fee2e = v9371;
    *(uint8_t*)0x7fff001fee2d = v9372;
    *(uint8_t*)0x7fff001fee2c = v9373;
    *(uint8_t*)0x7fff001fee2b = v9374;
    *(uint8_t*)0x7fff001fee2a = v9375;
    *(uint8_t*)0x7fff001fee29 = v9376;
    *(uint128_t*)0x7fff001fee28 = v10103;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t661;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = v9430;
    *(uint8_t*)0x7fff001fee56 = v9431;
    *(uint8_t*)0x7fff001fee55 = v9432;
    *(uint8_t*)0x7fff001fee54 = v9433;
    *(uint8_t*)0x7fff001fee53 = v9434;
    *(uint8_t*)0x7fff001fee52 = v9435;
    *(uint8_t*)0x7fff001fee51 = v9436;
    *(uint8_t*)0x7fff001fee4f = v9419;
    *(uint8_t*)0x7fff001fee4e = v9420;
    *(uint8_t*)0x7fff001fee4d = v9421;
    *(uint8_t*)0x7fff001fee4c = v9422;
    *(uint8_t*)0x7fff001fee4b = v9423;
    *(uint8_t*)0x7fff001fee4a = v9424;
    *(uint8_t*)0x7fff001fee49 = v9425;
    *(uint128_t*)0x7fff001fee48 = v10180;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t662;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = v9536;
    *(uint8_t*)0x7fff001fee96 = v9537;
    *(uint8_t*)0x7fff001fee95 = v9538;
    *(uint8_t*)0x7fff001fee94 = v9539;
    *(uint8_t*)0x7fff001fee93 = v9540;
    *(uint8_t*)0x7fff001fee92 = v9541;
    *(uint8_t*)0x7fff001fee91 = v9542;
    *(uint8_t*)0x7fff001fee8f = v9498;
    *(uint8_t*)0x7fff001fee8e = v9499;
    *(uint8_t*)0x7fff001fee8d = v9500;
    *(uint8_t*)0x7fff001fee8c = v9501;
    *(uint8_t*)0x7fff001fee8b = v9502;
    *(uint8_t*)0x7fff001fee8a = v9503;
    *(uint8_t*)0x7fff001fee89 = v9504;
    *(uint128_t*)0x7fff001fee88 = v10333;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t663;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v9726;
    *(uint8_t*)0x7fff001feef6 = v9727;
    *(uint8_t*)0x7fff001feef5 = v9728;
    *(uint8_t*)0x7fff001feef4 = v9729;
    *(uint8_t*)0x7fff001feef3 = v9730;
    *(uint8_t*)0x7fff001feef2 = v9731;
    *(uint8_t*)0x7fff001feef1 = v9732;
    *(uint8_t*)0x7fff001feeef = v9715;
    *(uint8_t*)0x7fff001feeee = v9716;
    *(uint8_t*)0x7fff001feeed = v9717;
    *(uint8_t*)0x7fff001feeec = v9718;
    *(uint8_t*)0x7fff001feeeb = v9719;
    *(uint8_t*)0x7fff001feeea = v9720;
    *(uint8_t*)0x7fff001feee9 = v9721;
    *(uint128_t*)0x7fff001feee8 = v10562;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t664;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = v9748;
    *(uint8_t*)0x7fff001fef06 = v9749;
    *(uint8_t*)0x7fff001fef05 = v9750;
    *(uint8_t*)0x7fff001fef04 = v9751;
    *(uint8_t*)0x7fff001fef03 = v9752;
    *(uint8_t*)0x7fff001fef02 = v9753;
    *(uint8_t*)0x7fff001fef01 = v9754;
    *(uint8_t*)0x7fff001feeff = v9737;
    *(uint8_t*)0x7fff001feefe = v9738;
    *(uint8_t*)0x7fff001feefd = v9739;
    *(uint8_t*)0x7fff001feefc = v9740;
    *(uint8_t*)0x7fff001feefb = v9741;
    *(uint8_t*)0x7fff001feefa = v9742;
    *(uint8_t*)0x7fff001feef9 = v9743;
    *(uint128_t*)0x7fff001feef8 = v10601;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t665;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef27 = v9789;
    *(uint8_t*)0x7fff001fef26 = v9790;
    *(uint8_t*)0x7fff001fef25 = v9791;
    *(uint8_t*)0x7fff001fef24 = v9792;
    *(uint8_t*)0x7fff001fef23 = v9793;
    *(uint8_t*)0x7fff001fef22 = v9794;
    *(uint8_t*)0x7fff001fef21 = v9795;
    *(uint8_t*)0x7fff001fef1f = v9770;
    *(uint8_t*)0x7fff001fef1e = v9771;
    *(uint8_t*)0x7fff001fef1d = v9772;
    *(uint8_t*)0x7fff001fef1c = v9773;
    *(uint8_t*)0x7fff001fef1b = v9774;
    *(uint8_t*)0x7fff001fef1a = v9775;
    *(uint8_t*)0x7fff001fef19 = v9776;
    *(uint128_t*)0x7fff001fef18 = v10678;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t666;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef57 = v9849;
    *(uint8_t*)0x7fff001fef56 = v9850;
    *(uint8_t*)0x7fff001fef55 = v9851;
    *(uint8_t*)0x7fff001fef54 = v9852;
    *(uint8_t*)0x7fff001fef53 = v9853;
    *(uint8_t*)0x7fff001fef52 = v9854;
    *(uint8_t*)0x7fff001fef51 = v9855;
    *(uint8_t*)0x7fff001fef4f = v9830;
    *(uint8_t*)0x7fff001fef4e = v9831;
    *(uint8_t*)0x7fff001fef4d = v9832;
    *(uint8_t*)0x7fff001fef4c = v9833;
    *(uint8_t*)0x7fff001fef4b = v9834;
    *(uint8_t*)0x7fff001fef4a = v9835;
    *(uint8_t*)0x7fff001fef49 = v9836;
    *(uint128_t*)0x7fff001fef48 = v10793;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t667;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef67 = v9879;
    *(uint8_t*)0x7fff001fef66 = v9880;
    *(uint8_t*)0x7fff001fef65 = v9881;
    *(uint8_t*)0x7fff001fef64 = v9882;
    *(uint8_t*)0x7fff001fef63 = v9883;
    *(uint8_t*)0x7fff001fef62 = v9884;
    *(uint8_t*)0x7fff001fef61 = v9885;
    *(uint8_t*)0x7fff001fef5f = v9860;
    *(uint8_t*)0x7fff001fef5e = v9861;
    *(uint8_t*)0x7fff001fef5d = v9862;
    *(uint8_t*)0x7fff001fef5c = v9863;
    *(uint8_t*)0x7fff001fef5b = v9864;
    *(uint8_t*)0x7fff001fef5a = v9865;
    *(uint8_t*)0x7fff001fef59 = v9866;
    *(uint128_t*)0x7fff001fef58 = v10832;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t668;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef77 = v9890;
    *(uint8_t*)0x7fff001fef76 = v9891;
    *(uint8_t*)0x7fff001fef75 = v9892;
    *(uint8_t*)0x7fff001fef74 = v9893;
    *(uint8_t*)0x7fff001fef73 = v9894;
    *(uint8_t*)0x7fff001fef72 = v9895;
    *(uint8_t*)0x7fff001fef71 = v9896;
    *(uint8_t*)0x7fff001fef6f = v9871;
    *(uint8_t*)0x7fff001fef6e = v9872;
    *(uint8_t*)0x7fff001fef6d = v9873;
    *(uint8_t*)0x7fff001fef6c = v9874;
    *(uint8_t*)0x7fff001fef6b = v9875;
    *(uint8_t*)0x7fff001fef6a = v9876;
    *(uint8_t*)0x7fff001fef69 = v9877;
    *(uint128_t*)0x7fff001fef68 = v10871;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;
    *(bytes<0>*)<sym> = 0x0;

    // 0x14016610e: mov qword ptr [rax - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t669;
    *(uint8_t*)0x7fff001feff6 = t670;
    *(uint8_t*)0x7fff001feff5 = t671;
    *(uint8_t*)0x7fff001feff4 = t672;
    *(uint8_t*)0x7fff001feff3 = t673;
    *(uint8_t*)0x7fff001feff2 = t674;
    *(uint8_t*)0x7fff001feff1 = t675;
    *(uint64_t*)0x7fff001feff0 = v11009;

    // 0x14016611e: mov qword ptr [rcx + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v11022;

    // 0x140166129: mov qword ptr [r12 + 0xa0], rax
    *(uint64_t*)0x7fff001feea8 = v11046;

    // 0x140166131: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001feef0 = v11022;

    // 0x140166140: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef98 = v11076;

    // 0x1403e1041: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef98 = v11100;

    // 0x142a07dec: mov qword ptr [r12 + 0x28], rcx
    *(uint64_t*)0x7fff001fee30 = v11117;

    // 0x142a07e04: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fef98 = v11141;

    // 0x14150d3e8: mov byte ptr [rcx], dil
    *(uint8_t*)0x7fff001ff039 = 0x0;

    // 0x14150d3f0: mov byte ptr [rcx + 1], dil
    *(uint8_t*)0x7fff001ff03a = 0x0;

    // 0x14150d3f4: mov byte ptr [rcx + 2], bh
    *(uint8_t*)0x7fff001ff03b = 0x0;

    // 0x14150d3f7: mov byte ptr [rcx + 3], bl
    *(uint8_t*)0x7fff001ff03c = 0x0;

    // 0x14150d3fa: mov byte ptr [rcx + 4], dh
    *(uint8_t*)0x7fff001ff03d = 0x0;

    // 0x14150d3fd: mov byte ptr [rcx + 5], dl
    *(uint8_t*)0x7fff001ff03e = 0x0;

    // 0x14150d400: mov qword ptr [r12 + 0xe0], rdi
    *(uint64_t*)0x7fff001feee8 = v11198;

    // 0x14150d408: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fef70 = v11171;

    // 0x14150d417: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fef98 = v11247;

    // 0x14176afd1: mov byte ptr [rax + 6], 0x22
    *(uint8_t*)0x7fff001ff03f = 0x22;

    // 0x14176afd5: mov qword ptr [rsi], 0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = 0x0;

    // 0x14176afe0: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fef9f = t676;
    *(uint8_t*)0x7fff001fef9e = t677;
    *(uint8_t*)0x7fff001fef9d = t678;
    *(uint8_t*)0x7fff001fef9c = t679;
    *(uint8_t*)0x7fff001fef9b = t680;
    *(uint8_t*)0x7fff001fef9a = t681;
    *(uint8_t*)0x7fff001fef99 = t682;
    *(uint64_t*)0x7fff001fef98 = v11300;

    // 0x14176afe8: mov qword ptr [r12 + 0x198], 0x30
    *(uint64_t*)0x7fff001fefa0 = 0x30;

    // 0x14176affb: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefa8 = v11324;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v11346;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t683;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v11314;
    *(uint8_t*)0x7fff001fefd6 = v11315;
    *(uint8_t*)0x7fff001fefd5 = v11316;
    *(uint8_t*)0x7fff001fefd4 = v11317;
    *(uint8_t*)0x7fff001fefd3 = v11318;
    *(uint8_t*)0x7fff001fefd2 = v11319;
    *(uint8_t*)0x7fff001fefd1 = v11320;
    *(uint8_t*)0x7fff001fefcf = v11303;
    *(uint8_t*)0x7fff001fefce = v11304;
    *(uint8_t*)0x7fff001fefcd = v11305;
    *(uint8_t*)0x7fff001fefcc = v11306;
    *(uint8_t*)0x7fff001fefcb = v11307;
    *(uint8_t*)0x7fff001fefca = v11308;
    *(uint8_t*)0x7fff001fefc9 = v11309;
    *(uint128_t*)0x7fff001fefc8 = v11372;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = v9879;
    *(uint8_t*)0x7fff001fef96 = v9880;
    *(uint8_t*)0x7fff001fef95 = v9881;
    *(uint8_t*)0x7fff001fef94 = v9882;
    *(uint8_t*)0x7fff001fef93 = v9883;
    *(uint8_t*)0x7fff001fef92 = v9884;
    *(uint8_t*)0x7fff001fef91 = v9885;
    *(uint8_t*)0x7fff001fef8f = v9860;
    *(uint8_t*)0x7fff001fef8e = v9861;
    *(uint8_t*)0x7fff001fef8d = v9862;
    *(uint8_t*)0x7fff001fef8c = v9863;
    *(uint8_t*)0x7fff001fef8b = v9864;
    *(uint8_t*)0x7fff001fef8a = v9865;
    *(uint8_t*)0x7fff001fef89 = v9866;
    *(uint128_t*)0x7fff001fef88 = v10832;
    *(uint8_t*)0x7fff001fef87 = v9849;
    *(uint8_t*)0x7fff001fef86 = v9850;
    *(uint8_t*)0x7fff001fef85 = v9851;
    *(uint8_t*)0x7fff001fef84 = v9852;
    *(uint8_t*)0x7fff001fef83 = v9853;
    *(uint8_t*)0x7fff001fef82 = v9854;
    *(uint8_t*)0x7fff001fef81 = v9855;
    *(uint8_t*)0x7fff001fef7f = v9830;
    *(uint8_t*)0x7fff001fef7e = v9831;
    *(uint8_t*)0x7fff001fef7d = v9832;
    *(uint8_t*)0x7fff001fef7c = v9833;
    *(uint8_t*)0x7fff001fef7b = v9834;
    *(uint8_t*)0x7fff001fef7a = v9835;
    *(uint8_t*)0x7fff001fef79 = v9836;
    *(uint128_t*)0x7fff001fef78 = v10793;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = v9789;
    *(uint8_t*)0x7fff001fef56 = v9790;
    *(uint8_t*)0x7fff001fef55 = v9791;
    *(uint8_t*)0x7fff001fef54 = v9792;
    *(uint8_t*)0x7fff001fef53 = v9793;
    *(uint8_t*)0x7fff001fef52 = v9794;
    *(uint8_t*)0x7fff001fef51 = v9795;
    *(uint8_t*)0x7fff001fef4f = v9770;
    *(uint8_t*)0x7fff001fef4e = v9771;
    *(uint8_t*)0x7fff001fef4d = v9772;
    *(uint8_t*)0x7fff001fef4c = v9773;
    *(uint8_t*)0x7fff001fef4b = v9774;
    *(uint8_t*)0x7fff001fef4a = v9775;
    *(uint8_t*)0x7fff001fef49 = v9776;
    *(uint128_t*)0x7fff001fef48 = v10678;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = v9748;
    *(uint8_t*)0x7fff001fef36 = v9749;
    *(uint8_t*)0x7fff001fef35 = v9750;
    *(uint8_t*)0x7fff001fef34 = v9751;
    *(uint8_t*)0x7fff001fef33 = v9752;
    *(uint8_t*)0x7fff001fef32 = v9753;
    *(uint8_t*)0x7fff001fef31 = v9754;
    *(uint8_t*)0x7fff001fef2f = v9737;
    *(uint8_t*)0x7fff001fef2e = v9738;
    *(uint8_t*)0x7fff001fef2d = v9739;
    *(uint8_t*)0x7fff001fef2c = v9740;
    *(uint8_t*)0x7fff001fef2b = v9741;
    *(uint8_t*)0x7fff001fef2a = v9742;
    *(uint8_t*)0x7fff001fef29 = v9743;
    *(uint128_t*)0x7fff001fef28 = v10601;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x140003dc30000000000000000;
    *(uint128_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = v9536;
    *(uint8_t*)0x7fff001feec6 = v9537;
    *(uint8_t*)0x7fff001feec5 = v9538;
    *(uint8_t*)0x7fff001feec4 = v9539;
    *(uint8_t*)0x7fff001feec3 = v9540;
    *(uint8_t*)0x7fff001feec2 = v9541;
    *(uint8_t*)0x7fff001feec1 = v9542;
    *(uint8_t*)0x7fff001feebf = v9498;
    *(uint8_t*)0x7fff001feebe = v9499;
    *(uint8_t*)0x7fff001feebd = v9500;
    *(uint8_t*)0x7fff001feebc = v9501;
    *(uint8_t*)0x7fff001feebb = v9502;
    *(uint8_t*)0x7fff001feeba = v9503;
    *(uint8_t*)0x7fff001feeb9 = v9504;
    *(uint128_t*)0x7fff001feeb8 = v10333;
    *(uint128_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = v9430;
    *(uint8_t*)0x7fff001fee86 = v9431;
    *(uint8_t*)0x7fff001fee85 = v9432;
    *(uint8_t*)0x7fff001fee84 = v9433;
    *(uint8_t*)0x7fff001fee83 = v9434;
    *(uint8_t*)0x7fff001fee82 = v9435;
    *(uint8_t*)0x7fff001fee81 = v9436;
    *(uint8_t*)0x7fff001fee7f = v9419;
    *(uint8_t*)0x7fff001fee7e = v9420;
    *(uint8_t*)0x7fff001fee7d = v9421;
    *(uint8_t*)0x7fff001fee7c = v9422;
    *(uint8_t*)0x7fff001fee7b = v9423;
    *(uint8_t*)0x7fff001fee7a = v9424;
    *(uint8_t*)0x7fff001fee79 = v9425;
    *(uint128_t*)0x7fff001fee78 = v10180;
    *(uint128_t*)0x7fff001fee68 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;
    *(uint8_t*)0x7fff001fee47 = v9359;
    *(uint8_t*)0x7fff001fee46 = v9360;
    *(uint8_t*)0x7fff001fee45 = v9361;
    *(uint8_t*)0x7fff001fee44 = v9362;
    *(uint8_t*)0x7fff001fee43 = v9363;
    *(uint8_t*)0x7fff001fee42 = v9364;
    *(uint8_t*)0x7fff001fee41 = v9365;
    *(uint8_t*)0x7fff001fee3f = v9340;
    *(uint8_t*)0x7fff001fee3e = v9341;
    *(uint8_t*)0x7fff001fee3d = v9342;
    *(uint8_t*)0x7fff001fee3c = v9343;
    *(uint8_t*)0x7fff001fee3b = v9344;
    *(uint8_t*)0x7fff001fee3a = v9345;
    *(uint8_t*)0x7fff001fee39 = v9346;
    *(uint128_t*)0x7fff001fee38 = v10026;

    // 0x141fb8faa: mov qword ptr [r12 + 0x148], rax
    *(uint8_t*)0x7fff001fef87 = t684;
    *(uint8_t*)0x7fff001fef86 = t685;
    *(uint8_t*)0x7fff001fef85 = t686;
    *(uint8_t*)0x7fff001fef84 = t687;
    *(uint8_t*)0x7fff001fef83 = t688;
    *(uint8_t*)0x7fff001fef82 = t689;
    *(uint8_t*)0x7fff001fef81 = t690;
    *(uint64_t*)0x7fff001fef80 = v12173;

    // 0x1404237d1: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1404237d6;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t691;
    *(uint8_t*)0x7fff001fee4e = t692;
    *(uint8_t*)0x7fff001fee4d = t693;
    *(uint8_t*)0x7fff001fee4c = t694;
    *(uint8_t*)0x7fff001fee4b = t695;
    *(uint8_t*)0x7fff001fee4a = t696;
    *(uint8_t*)0x7fff001fee49 = t697;
    *(uint64_t*)0x7fff001fee48 = v12211;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fee70 = v12217;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = v12221;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t698;
    *(uint8_t*)0x7fff001fee96 = t699;
    *(uint8_t*)0x7fff001fee95 = t700;
    *(uint8_t*)0x7fff001fee94 = t701;
    *(uint8_t*)0x7fff001fee93 = t702;
    *(uint8_t*)0x7fff001fee92 = t703;
    *(uint8_t*)0x7fff001fee91 = t704;
    *(uint64_t*)0x7fff001fee90 = v12223;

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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t705;
    *(uint8_t*)0x7fff001feece = t706;
    *(uint8_t*)0x7fff001feecd = t707;
    *(uint8_t*)0x7fff001feecc = t708;
    *(uint8_t*)0x7fff001feecb = t709;
    *(uint8_t*)0x7fff001feeca = t710;
    *(uint8_t*)0x7fff001feec9 = t711;
    *(uint64_t*)0x7fff001feec8 = v12231;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v12243;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v12486;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v12500;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v12534;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xef;
    *(uint64_t*)0x7fff001fee28 = v12547;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t712;
    *(uint8_t*)0x7fff001fee26 = t713;
    *(uint8_t*)0x7fff001fee25 = t714;
    *(uint8_t*)0x7fff001fee24 = t715;
    *(uint8_t*)0x7fff001fee23 = t716;
    *(uint8_t*)0x7fff001fee22 = t717;
    *(uint8_t*)0x7fff001fee21 = t718;
    *(uint64_t*)0x7fff001fee20 = v12261;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v12609;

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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12241;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v12625;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t719;
    *(uint8_t*)0x7fff001fef3e = t720;
    *(uint8_t*)0x7fff001fef3d = t721;
    *(uint8_t*)0x7fff001fef3c = t722;
    *(uint8_t*)0x7fff001fef3b = t723;
    *(uint8_t*)0x7fff001fef3a = t724;
    *(uint8_t*)0x7fff001fef39 = t725;
    *(uint64_t*)0x7fff001fef38 = v12245;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t726;
    *(uint8_t*)0x7fff001fef46 = t727;
    *(uint8_t*)0x7fff001fef45 = t728;
    *(uint8_t*)0x7fff001fef44 = t729;
    *(uint8_t*)0x7fff001fef43 = t730;
    *(uint8_t*)0x7fff001fef42 = t731;
    *(uint8_t*)0x7fff001fef41 = t732;
    *(uint64_t*)0x7fff001fef40 = v12247;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v12249;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t733;
    *(uint8_t*)0x7fff001fef66 = t734;
    *(uint8_t*)0x7fff001fef65 = t735;
    *(uint8_t*)0x7fff001fef64 = t736;
    *(uint8_t*)0x7fff001fef63 = t737;
    *(uint8_t*)0x7fff001fef62 = t738;
    *(uint8_t*)0x7fff001fef61 = t739;
    *(uint64_t*)0x7fff001fef60 = v12253;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12255;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t740;
    *(uint8_t*)0x7fff001fef96 = t741;
    *(uint8_t*)0x7fff001fef95 = t742;
    *(uint8_t*)0x7fff001fef94 = t743;
    *(uint8_t*)0x7fff001fef93 = t744;
    *(uint8_t*)0x7fff001fef92 = t745;
    *(uint8_t*)0x7fff001fef91 = t746;
    *(uint64_t*)0x7fff001fef90 = v12622;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t747;
    *(uint8_t*)0x7fff001fef9e = t748;
    *(uint8_t*)0x7fff001fef9d = t749;
    *(uint8_t*)0x7fff001fef9c = t750;
    *(uint8_t*)0x7fff001fef9b = t751;
    *(uint8_t*)0x7fff001fef9a = t752;
    *(uint8_t*)0x7fff001fef99 = t753;
    *(uint64_t*)0x7fff001fef98 = v12263;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v12267;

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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404237e0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v12896;

    // 0x142b4a0d3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v12929;

    // 0x142b4a0e4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12950;

    // 0x14107e65a: push rbp
    *(uint8_t*)0x7fff001fee37 = t733;
    *(uint8_t*)0x7fff001fee36 = t734;
    *(uint8_t*)0x7fff001fee35 = t735;
    *(uint8_t*)0x7fff001fee34 = t736;
    *(uint8_t*)0x7fff001fee33 = t737;
    *(uint8_t*)0x7fff001fee32 = t738;
    *(uint8_t*)0x7fff001fee31 = t739;
    *(uint64_t*)0x7fff001fee30 = v12253;

    // 0x14107e6ec: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v13152;

    // 0x14107e6fd: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v13029;

    // 0x14107e726: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v13125;

    // 0x14107e73c: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v13261;

    // 0x14107e786: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7c6dcb2e31454fda;

    // 0x14107e795: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v13367;

    // 0x14107e7aa: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v13384;

    // 0x14107e7b8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc6f2dc5ca79ae90b;

    // 0x14107e7ce: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc6f2dc5ca79ae90c;

    // 0x14107e7db: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t754;
    *(uint8_t*)0x7fff001fed9e = t755;
    *(uint8_t*)0x7fff001fed9d = t756;
    *(uint8_t*)0x7fff001fed9c = t757;
    *(uint8_t*)0x7fff001fed9b = t758;
    *(uint8_t*)0x7fff001fed9a = t759;
    *(uint8_t*)0x7fff001fed99 = t760;
    *(uint64_t*)0x7fff001fed98 = v13011;

    // 0x14107e7f3: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v13439;

    // 0x14107e80c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13498;

    // 0x14107e813: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xc8;
    *(uint8_t*)0x7fff001fec8e = 0x61;
    *(uint8_t*)0x7fff001fec8d = 0x4b;
    *(uint8_t*)0x7fff001fec8c = 0xa0;
    *(uint8_t*)0x7fff001fec8b = 0x29;
    *(uint8_t*)0x7fff001fec8a = 0x8c;
    *(uint8_t*)0x7fff001fec89 = 0x57;
    *(uint64_t*)0x7fff001fec88 = v13511;

    // 0x14107e827: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v13532;

    // 0x14107e839: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x54;
    *(uint8_t*)0x7fff001fec7e = 0xc1;
    *(uint8_t*)0x7fff001fec7d = 0xa4;
    *(uint8_t*)0x7fff001fec7c = 0x88;
    *(uint8_t*)0x7fff001fec7b = 0x4;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0x58;
    *(uint64_t*)0x7fff001fec78 = v13553;

    // 0x14107e844: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x22;
    *(uint8_t*)0x7fff001fecfe = 0xb4;
    *(uint8_t*)0x7fff001fecfd = 0xed;
    *(uint8_t*)0x7fff001fecfc = 0x80;
    *(uint8_t*)0x7fff001fecfb = 0x4d;
    *(uint8_t*)0x7fff001fecfa = 0x90;
    *(uint8_t*)0x7fff001fecf9 = 0x77;
    *(uint64_t*)0x7fff001fecf8 = v13572;

    // 0x14107e850: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t761;
    *(uint8_t*)0x7fff001fed46 = t762;
    *(uint8_t*)0x7fff001fed45 = t763;
    *(uint8_t*)0x7fff001fed44 = t764;
    *(uint8_t*)0x7fff001fed43 = t765;
    *(uint8_t*)0x7fff001fed42 = t766;
    *(uint8_t*)0x7fff001fed41 = t767;
    *(uint64_t*)0x7fff001fed40 = v13585;

    // 0x14107e85c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v13598;

    // 0x14107e870: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t768;
    *(uint8_t*)0x7fff001fedae = t769;
    *(uint8_t*)0x7fff001fedad = t770;
    *(uint8_t*)0x7fff001fedac = t771;
    *(uint8_t*)0x7fff001fedab = t772;
    *(uint8_t*)0x7fff001fedaa = t773;
    *(uint8_t*)0x7fff001feda9 = t774;
    *(uint64_t*)0x7fff001feda8 = v13613;

    // 0x14107e87f: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v13626;

    // 0x14107e88e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t775;
    *(uint8_t*)0x7fff001fed2e = t776;
    *(uint8_t*)0x7fff001fed2d = t777;
    *(uint8_t*)0x7fff001fed2c = t778;
    *(uint8_t*)0x7fff001fed2b = t779;
    *(uint8_t*)0x7fff001fed2a = t780;
    *(uint8_t*)0x7fff001fed29 = t781;
    *(uint64_t*)0x7fff001fed28 = v13639;

    // 0x14107e89d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t782;
    *(uint8_t*)0x7fff001fed0e = t783;
    *(uint8_t*)0x7fff001fed0d = t784;
    *(uint8_t*)0x7fff001fed0c = t785;
    *(uint8_t*)0x7fff001fed0b = t786;
    *(uint8_t*)0x7fff001fed0a = t787;
    *(uint8_t*)0x7fff001fed09 = t788;
    *(uint64_t*)0x7fff001fed08 = v13652;

    // 0x14107e8b4: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t789;
    *(uint8_t*)0x7fff001fec86 = t790;
    *(uint8_t*)0x7fff001fec85 = t791;
    *(uint8_t*)0x7fff001fec84 = t792;
    *(uint8_t*)0x7fff001fec83 = t793;
    *(uint8_t*)0x7fff001fec82 = t794;
    *(uint8_t*)0x7fff001fec81 = t795;
    *(uint64_t*)0x7fff001fec80 = v13667;

    // 0x14107e8c6: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v13684;

    // 0x14107e8db: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x3f001ff000;

    // 0x14107e8f4: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x78cc77068ec89a29;

    // 0x14107e908: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x78cc77068ec89a2a;

    // 0x14107e90f: mov qword ptr [rdx + rsi], r8
    *(uint64_t*)0x7fff001fede0 = v13736;

    // 0x14107e91d: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v13365;

    // 0x14107e93b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t796;
    *(uint8_t*)0x7fff001fed96 = t797;
    *(uint8_t*)0x7fff001fed95 = t798;
    *(uint8_t*)0x7fff001fed94 = t799;
    *(uint8_t*)0x7fff001fed93 = t800;
    *(uint8_t*)0x7fff001fed92 = t801;
    *(uint8_t*)0x7fff001fed91 = t802;
    *(uint64_t*)0x7fff001fed90 = v13665;

    // 0x14107e945: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t803;
    *(uint8_t*)0x7fff001fee06 = t804;
    *(uint8_t*)0x7fff001fee05 = t805;
    *(uint8_t*)0x7fff001fee04 = t806;
    *(uint8_t*)0x7fff001fee03 = t807;
    *(uint8_t*)0x7fff001fee02 = t808;
    *(uint8_t*)0x7fff001fee01 = t809;
    *(uint64_t*)0x7fff001fee00 = v13831;

    // 0x14107e977: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint64_t*)0x7fff001feca8 = v13611;

    // 0x14107e987: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v13807;

    // 0x14107e9bd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v14019;

    // 0x14107e9fe: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v13774;

    // 0x14107ea3e: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = t810;
    *(uint8_t*)0x7fff001fec96 = t811;
    *(uint8_t*)0x7fff001fec95 = t812;
    *(uint8_t*)0x7fff001fec94 = t813;
    *(uint8_t*)0x7fff001fec93 = t814;
    *(uint8_t*)0x7fff001fec92 = t815;
    *(uint8_t*)0x7fff001fec91 = t816;
    *(uint64_t*)0x7fff001fec90 = v14158;

    // 0x14107ea5f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t817;
    *(uint8_t*)0x7fff001fed66 = t818;
    *(uint8_t*)0x7fff001fed65 = t819;
    *(uint8_t*)0x7fff001fed64 = t820;
    *(uint8_t*)0x7fff001fed63 = t821;
    *(uint8_t*)0x7fff001fed62 = t822;
    *(uint8_t*)0x7fff001fed61 = t823;
    *(uint64_t*)0x7fff001fed60 = v14208;

    // 0x14107ea6d: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = t824;
    *(uint8_t*)0x7fff001fec9e = t825;
    *(uint8_t*)0x7fff001fec9d = t826;
    *(uint8_t*)0x7fff001fec9c = t827;
    *(uint8_t*)0x7fff001fec9b = t828;
    *(uint8_t*)0x7fff001fec9a = t829;
    *(uint8_t*)0x7fff001fec99 = t830;
    *(uint64_t*)0x7fff001fec98 = v14228;

    // 0x14107ea74: cmp rax, r15
    *(bytes<0>*)<sym> = t831;

    // 0x14107ea77: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v12892;

    // 0x14107ea7e: adc r14d, 0
    *(bytes<0>*)<sym> = t832;

    // 0x14107ea82: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t833;
    *(uint8_t*)0x7fff001fed76 = t834;
    *(uint8_t*)0x7fff001fed75 = t835;
    *(uint8_t*)0x7fff001fed74 = t836;
    *(uint8_t*)0x7fff001fed73 = t837;
    *(uint8_t*)0x7fff001fed72 = t838;
    *(uint8_t*)0x7fff001fed71 = t839;
    *(uint64_t*)0x7fff001fed70 = v14266;

    // 0x14107eaa8: cmp rcx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x3d00480000;

    // 0x14107eac0: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v14353;

    // 0x14107ead5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v14370;

    // 0x14107eae1: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v14199;

    // 0x14107eae8: cmp r15, r10
    *(bytes<0>*)<sym> = 0x1005800000;

    // 0x14107eafd: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v14440;

    // 0x14107eb16: cmp rax, 0xa
    *(bytes<0>*)<sym> = t840;

    // 0x14107eb1c: adc ecx, r14d
    *(bytes<0>*)<sym> = t841;

    // 0x14107eb41: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t842;
    *(uint8_t*)0x7fff001fedde = t843;
    *(uint8_t*)0x7fff001feddd = t844;
    *(uint8_t*)0x7fff001feddc = t845;
    *(uint8_t*)0x7fff001feddb = t846;
    *(uint8_t*)0x7fff001fedda = t847;
    *(uint8_t*)0x7fff001fedd9 = t848;
    *(uint64_t*)0x7fff001fedd8 = v14539;

    // 0x14107eb56: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14568;

    // 0x14107eb61: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v14588;

    // 0x14107eb75: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v14617;

    // 0x14107eb89: mov dword ptr [rbp - 0x10c], edx
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x14107eb97: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14666;

    // 0x14107ebba: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v14638;

    // 0x14107ebc8: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14351;

    // 0x14107ebde: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v14640;

    // 0x14107ebea: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ebf3: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ec02: mov word ptr [r9 + rdi], dx
    *(uint16_t*)0x7fff001fede0 = 0x0;

    // 0x14107ec31: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ec3c: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ec4d: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ec5a: test eax, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ecbc: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107eccf: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ecf5: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ecfc: test di, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ed08: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ed0f: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107edb6: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v15416;

    // 0x14107eddf: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v15472;

    // 0x14107ee31: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ee4f: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v15675;

    // 0x14107ee78: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v15667;

    // 0x14107eeac: mov qword ptr [rax + r8], rsi
    *(uint64_t*)0x7fff001fed88 = v15762;

    // 0x14107ef2c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v15896;

    // 0x14107ef7a: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v16009;

    // 0x14107efa1: cmp rax, qword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t849;

    // 0x14107efb5: adc edx, r8d
    *(bytes<0>*)<sym> = t850;

    // 0x14107efec: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t851;
    *(uint8_t*)0x7fff001fed6e = t852;
    *(uint8_t*)0x7fff001fed6d = t853;
    *(uint8_t*)0x7fff001fed6c = t854;
    *(uint8_t*)0x7fff001fed6b = t855;
    *(uint8_t*)0x7fff001fed6a = t856;
    *(uint8_t*)0x7fff001fed69 = t857;
    *(uint64_t*)0x7fff001fed68 = v16092;

    // 0x14107f01d: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t858;
    *(uint8_t*)0x7fff001fed86 = t859;
    *(uint8_t*)0x7fff001fed85 = t860;
    *(uint8_t*)0x7fff001fed84 = t861;
    *(uint8_t*)0x7fff001fed83 = t862;
    *(uint8_t*)0x7fff001fed82 = t863;
    *(uint8_t*)0x7fff001fed81 = t864;
    *(uint64_t*)0x7fff001fed80 = v16198;

    // 0x14107f04a: mov word ptr [rsi + rdx], r15w
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint16_t*)0x4 = 0x0;

    // 0x14107f064: cmp rax, 0x10
    *(bytes<0>*)<sym> = t865;

    // 0x14107f06b: adc esi, ebx
    *(bytes<0>*)<sym> = t866;

    // 0x14107f09d: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v16362;

    // 0x14107f0ab: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x1;
    *(uint64_t*)0x7fff001fed60 = v16377;

    // 0x14107f0b8: cmp rax, 1
    *(bytes<0>*)<sym> = 0x3f001f0000;

    // 0x14107f0c9: mov qword ptr [rdx + rsi], rdi
    *(uint64_t*)0x7fff001fede0 = v16434;

    // 0x14107f13d: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fede0 = v16562;

    // 0x14107f1e6: mov dword ptr [r9 + rsi], eax
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x14107f373: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xda;
    *(uint8_t*)0x7fff001fed76 = 0x7f;
    *(uint8_t*)0x7fff001fed75 = 0xbf;
    *(uint8_t*)0x7fff001fed74 = 0x28;
    *(uint8_t*)0x7fff001fed73 = 0xe8;
    *(uint8_t*)0x7fff001fed72 = 0xc8;
    *(uint8_t*)0x7fff001fed71 = 0x62;
    *(uint64_t*)0x7fff001fed70 = v17192;

    // 0x14107f3cc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb385f6b1f577589c;

    // 0x14107f400: mov byte ptr [r10 + r14], al
    *(uint8_t*)0x6 = 0x0;

    // 0x14107f407: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v17359;

    // 0x14107f416: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v17388;

    // 0x14107f4a4: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v17553;

    // 0x14107f4e7: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x40;
    *(uint8_t*)0x7fff001fecde = 0x6a;
    *(uint8_t*)0x7fff001fecdd = 0xb4;
    *(uint8_t*)0x7fff001fecdc = 0xe;
    *(uint8_t*)0x7fff001fecdb = 0xe9;
    *(uint8_t*)0x7fff001fecda = 0x67;
    *(uint8_t*)0x7fff001fecd9 = 0x71;
    *(uint64_t*)0x7fff001fecd8 = v17633;

    // 0x14107f4fb: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v17657;

    // 0x14107f55d: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x11;
    *(uint8_t*)0x7fff001fece6 = 0xad;
    *(uint8_t*)0x7fff001fece5 = 0x79;
    *(uint8_t*)0x7fff001fece4 = 0x1c;
    *(uint8_t*)0x7fff001fece3 = 0xda;
    *(uint8_t*)0x7fff001fece2 = 0xd6;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v17776;

    // 0x14107f590: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v17836;

    // 0x14107f620: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x98;
    *(uint8_t*)0x7fff001fecf5 = 0x15;
    *(uint8_t*)0x7fff001fecf4 = 0xda;
    *(uint8_t*)0x7fff001fecf3 = 0x75;
    *(uint8_t*)0x7fff001fecf2 = 0x2b;
    *(uint8_t*)0x7fff001fecf1 = 0xad;
    *(uint64_t*)0x7fff001fecf0 = v18011;

    // 0x14107f666: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x22;
    *(uint8_t*)0x7fff001fecee = 0x83;
    *(uint8_t*)0x7fff001feced = 0xb9;
    *(uint8_t*)0x7fff001fecec = 0x7d;
    *(uint8_t*)0x7fff001feceb = 0xdf;
    *(uint8_t*)0x7fff001fecea = 0x6d;
    *(uint8_t*)0x7fff001fece9 = 0xa5;
    *(uint64_t*)0x7fff001fece8 = v18091;

    // 0x14107f692: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v18146;

    // 0x14107f76f: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v18426;

    // 0x14107f777: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v18304;

    // 0x14107f7bb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18535;

    // 0x14107f7fb: and r9d, 0x3e14d80
    *(bytes<0>*)<sym> = t867;

    // 0x14107f807: cmp rax, rsi
    *(bytes<0>*)<sym> = t868;

    // 0x14107f80e: or edi, r9d
    *(bytes<0>*)<sym> = t869;

    // 0x14107f811: cmp rsi, rcx
    *(bytes<0>*)<sym> = t870;

    // 0x14107f814: adc edx, 0
    *(bytes<0>*)<sym> = t871;

    // 0x14107f817: sub edx, edi
    *(bytes<0>*)<sym> = t872;

    // 0x14107f819: add edx, 0x3f0a6c0
    *(bytes<0>*)<sym> = t873;

    // 0x14107f831: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v18705;

    // 0x14107f877: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v18533;

    // 0x14107f888: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t874;
    *(uint8_t*)0x7fff001fed46 = t875;
    *(uint8_t*)0x7fff001fed45 = t876;
    *(uint8_t*)0x7fff001fed44 = t877;
    *(uint8_t*)0x7fff001fed43 = t878;
    *(uint8_t*)0x7fff001fed42 = t879;
    *(uint8_t*)0x7fff001fed41 = t880;
    *(uint64_t*)0x7fff001fed40 = v18832;

    // 0x14107f8ce: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t881;
    *(uint8_t*)0x7fff001fed3e = t882;
    *(uint8_t*)0x7fff001fed3d = t883;
    *(uint8_t*)0x7fff001fed3c = t884;
    *(uint8_t*)0x7fff001fed3b = t885;
    *(uint8_t*)0x7fff001fed3a = t886;
    *(uint8_t*)0x7fff001fed39 = t887;
    *(uint64_t*)0x7fff001fed38 = v18929;

    // 0x14107f943: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v19055;

    // 0x14107f96e: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18830;

    // 0x14107f97c: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v19143;

    // 0x14107f9b0: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v19205;

    // 0x14107fa27: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107fa31: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107fa5a: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107fa6d: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107fad6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t888;
    *(uint8_t*)0x7fff001fed2e = t889;
    *(uint8_t*)0x7fff001fed2d = t890;
    *(uint8_t*)0x7fff001fed2c = t891;
    *(uint8_t*)0x7fff001fed2b = t892;
    *(uint8_t*)0x7fff001fed2a = t893;
    *(uint8_t*)0x7fff001fed29 = t894;
    *(uint64_t*)0x7fff001fed28 = v19582;

    // 0x14107faf1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xab;
    *(uint8_t*)0x7fff001fedf6 = 0x3e;
    *(uint8_t*)0x7fff001fedf5 = 0x5b;
    *(uint8_t*)0x7fff001fedf4 = 0x77;
    *(uint8_t*)0x7fff001fedf3 = 0xfb;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0xa7;
    *(uint64_t*)0x7fff001fedf0 = v19603;

    // 0x14107fb8c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3900a80000;

    // 0x14107fb94: cmp r12, r14
    *(bytes<0>*)<sym> = t895;

    // 0x14107fb9a: cmp rdx, qword ptr [rbp - 0x1a0]
    *(bytes<0>*)<sym> = t896;

    // 0x14107fbb1: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x6;
    *(uint8_t*)0x7fff001fee46 = 0x53;
    *(uint8_t*)0x7fff001fee45 = 0xca;
    *(uint8_t*)0x7fff001fee44 = 0x7;
    *(uint8_t*)0x7fff001fee43 = 0xdd;
    *(uint8_t*)0x7fff001fee42 = 0x9;
    *(uint8_t*)0x7fff001fee41 = 0x8a;
    *(uint64_t*)0x7fff001fee40 = v19847;

    // 0x14107fbbc: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t897;
    *(uint8_t*)0x7fff001fee4e = t898;
    *(uint8_t*)0x7fff001fee4d = t899;
    *(uint8_t*)0x7fff001fee4c = t900;
    *(uint8_t*)0x7fff001fee4b = t901;
    *(uint8_t*)0x7fff001fee4a = t902;
    *(uint8_t*)0x7fff001fee49 = t903;
    *(uint64_t*)0x7fff001fee48 = v19860;

    // 0x14107fbc8: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t904;
    *(uint8_t*)0x7fff001fee76 = t905;
    *(uint8_t*)0x7fff001fee75 = t906;
    *(uint8_t*)0x7fff001fee74 = t907;
    *(uint8_t*)0x7fff001fee73 = t908;
    *(uint8_t*)0x7fff001fee72 = t909;
    *(uint8_t*)0x7fff001fee71 = t910;
    *(uint64_t*)0x7fff001fee70 = v19873;

    // 0x14107fbd4: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x4;
    *(uint8_t*)0x7fff001fee8e = 0x5a;
    *(uint8_t*)0x7fff001fee8d = 0x7;
    *(uint8_t*)0x7fff001fee8c = 0xf1;
    *(uint8_t*)0x7fff001fee8b = 0xd8;
    *(uint8_t*)0x7fff001fee8a = 0xe5;
    *(uint8_t*)0x7fff001fee89 = 0xee;
    *(uint64_t*)0x7fff001fee88 = v19886;

    // 0x14107fbd9: mov qword ptr [r12 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t911;
    *(uint8_t*)0x7fff001fee96 = t912;
    *(uint8_t*)0x7fff001fee95 = t913;
    *(uint8_t*)0x7fff001fee94 = t914;
    *(uint8_t*)0x7fff001fee93 = t915;
    *(uint8_t*)0x7fff001fee92 = t916;
    *(uint8_t*)0x7fff001fee91 = t917;
    *(uint64_t*)0x7fff001fee90 = v19165;

    // 0x14107fbe5: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v19910;

    // 0x14107fbed: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xef;
    *(uint64_t*)0x7fff001fef30 = v19556;

    // 0x14107fbfc: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t918;
    *(uint8_t*)0x7fff001fef3e = t919;
    *(uint8_t*)0x7fff001fef3d = t920;
    *(uint8_t*)0x7fff001fef3c = t921;
    *(uint8_t*)0x7fff001fef3b = t922;
    *(uint8_t*)0x7fff001fef3a = t923;
    *(uint8_t*)0x7fff001fef39 = t924;
    *(uint64_t*)0x7fff001fef38 = v19934;

    // 0x14107fc08: adc edx, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t925;

    // 0x14107fc0e: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t926;
    *(uint8_t*)0x7fff001fef46 = t927;
    *(uint8_t*)0x7fff001fef45 = t928;
    *(uint8_t*)0x7fff001fef44 = t929;
    *(uint8_t*)0x7fff001fef43 = t930;
    *(uint8_t*)0x7fff001fef42 = t931;
    *(uint8_t*)0x7fff001fef41 = t932;
    *(uint64_t*)0x7fff001fef40 = v19754;

    // 0x14107fc16: add edx, r15d
    *(bytes<0>*)<sym> = t933;

    // 0x14107fc1c: cmp rcx, 0x18
    *(bytes<0>*)<sym> = t934;

    // 0x14107fc20: adc edx, eax
    *(bytes<0>*)<sym> = t935;

    // 0x14107fc44: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t936;
    *(uint8_t*)0x7fff001fedee = t937;
    *(uint8_t*)0x7fff001feded = t938;
    *(uint8_t*)0x7fff001fedec = t939;
    *(uint8_t*)0x7fff001fedeb = t940;
    *(uint8_t*)0x7fff001fedea = t941;
    *(uint8_t*)0x7fff001fede9 = t942;
    *(uint64_t*)0x7fff001fede8 = v20036;

    // 0x14107fd34: mov qword ptr [r14 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t943;
    *(uint8_t*)0x7fff001fef96 = t944;
    *(uint8_t*)0x7fff001fef95 = t945;
    *(uint8_t*)0x7fff001fef94 = t946;
    *(uint8_t*)0x7fff001fef93 = t947;
    *(uint8_t*)0x7fff001fef92 = t948;
    *(uint8_t*)0x7fff001fef91 = t949;
    *(uint64_t*)0x7fff001fef90 = v20274;

    // 0x14107fd5e: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t950;
    *(uint8_t*)0x7fff001fef9e = t951;
    *(uint8_t*)0x7fff001fef9d = t952;
    *(uint8_t*)0x7fff001fef9c = t953;
    *(uint8_t*)0x7fff001fef9b = t954;
    *(uint8_t*)0x7fff001fef9a = t955;
    *(uint8_t*)0x7fff001fef99 = t956;
    *(uint64_t*)0x7fff001fef98 = v20321;

    // 0x14107fd8c: mov qword ptr [r14 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t957;
    *(uint8_t*)0x7fff001fefb6 = t958;
    *(uint8_t*)0x7fff001fefb5 = t959;
    *(uint8_t*)0x7fff001fefb4 = t960;
    *(uint8_t*)0x7fff001fefb3 = t961;
    *(uint8_t*)0x7fff001fefb2 = t962;
    *(uint8_t*)0x7fff001fefb1 = t963;
    *(uint64_t*)0x7fff001fefb0 = v20394;

    // 0x14107fdf9: mov qword ptr [r14 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x8e;
    *(uint8_t*)0x7fff001fefde = 0x51;
    *(uint8_t*)0x7fff001fefdd = 0xfb;
    *(uint8_t*)0x7fff001fefdc = 0xe2;
    *(uint8_t*)0x7fff001fefdb = 0x5e;
    *(uint8_t*)0x7fff001fefda = 0x68;
    *(uint8_t*)0x7fff001fefd9 = 0x1d;
    *(uint64_t*)0x7fff001fefd8 = v20511;

    // 0x14061ce32: push rbp
    *(uint8_t*)0x7fff001fee37 = t964;
    *(uint8_t*)0x7fff001fee36 = t965;
    *(uint8_t*)0x7fff001fee35 = t966;
    *(uint8_t*)0x7fff001fee34 = t967;
    *(uint8_t*)0x7fff001fee33 = t968;
    *(uint8_t*)0x7fff001fee32 = t969;
    *(uint8_t*)0x7fff001fee31 = t970;
    *(uint64_t*)0x7fff001fee30 = v20642;

    // 0x14061ce4d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t971;
    *(uint8_t*)0x7fff001fede6 = t972;
    *(uint8_t*)0x7fff001fede5 = t973;
    *(uint8_t*)0x7fff001fede4 = t974;
    *(uint8_t*)0x7fff001fede3 = t975;
    *(uint8_t*)0x7fff001fede2 = t976;
    *(uint8_t*)0x7fff001fede1 = t977;
    *(uint64_t*)0x7fff001fede0 = v20671;

    // 0x14061ce66: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t978;
    *(uint8_t*)0x7fff001fedfe = t979;
    *(uint8_t*)0x7fff001fedfd = t980;
    *(uint8_t*)0x7fff001fedfc = t981;
    *(uint8_t*)0x7fff001fedfb = t982;
    *(uint8_t*)0x7fff001fedfa = t983;
    *(uint8_t*)0x7fff001fedf9 = t984;
    *(uint64_t*)0x7fff001fedf8 = v20688;

    // 0x14061ce74: cmp r13, rax
    *(bytes<0>*)<sym> = 0x11dec7f961d9c05b;

    // 0x14061ce87: cmp r13, rax
    *(bytes<0>*)<sym> = 0x11dec7f961d9c05c;

    // 0x14061ce8d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20740;

    // 0x14061ce9d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2421ececd4694f58;

    // 0x14061cea3: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x14061ceb0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2421ececd4694f57;

    // 0x14061ceb6: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14061cebe: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20802;

    // 0x14061cec9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t985;
    *(uint8_t*)0x7fff001fee26 = t986;
    *(uint8_t*)0x7fff001fee25 = t987;
    *(uint8_t*)0x7fff001fee24 = t988;
    *(uint8_t*)0x7fff001fee23 = t989;
    *(uint8_t*)0x7fff001fee22 = t990;
    *(uint8_t*)0x7fff001fee21 = t991;
    *(uint64_t*)0x7fff001fee20 = v20817;

    // 0x14061ced9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xae0e88ca4639010e;

    // 0x14061cedf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20849;

    // 0x14061d008: cmp r10, rcx
    *(bytes<0>*)<sym> = t992;

    // 0x14061d034: and r14d, esi
    *(bytes<0>*)<sym> = t993;

    // 0x14061d03b: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t994;
    *(uint8_t*)0x7fff001fedb6 = t995;
    *(uint8_t*)0x7fff001fedb5 = t996;
    *(uint8_t*)0x7fff001fedb4 = t997;
    *(uint8_t*)0x7fff001fedb3 = t998;
    *(uint8_t*)0x7fff001fedb2 = t999;
    *(uint8_t*)0x7fff001fedb1 = t1000;
    *(uint64_t*)0x7fff001fedb0 = v21256;

    // 0x14061d088: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t1001;
    *(uint8_t*)0x7fff001fed9e = t1002;
    *(uint8_t*)0x7fff001fed9d = t1003;
    *(uint8_t*)0x7fff001fed9c = t1004;
    *(uint8_t*)0x7fff001fed9b = t1005;
    *(uint8_t*)0x7fff001fed9a = t1006;
    *(uint8_t*)0x7fff001fed99 = t1007;
    *(uint64_t*)0x7fff001fed98 = v21282;

    // 0x14061d0c1: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t1008;
    *(uint8_t*)0x7fff001fedd6 = t1009;
    *(uint8_t*)0x7fff001fedd5 = t1010;
    *(uint8_t*)0x7fff001fedd4 = t1011;
    *(uint8_t*)0x7fff001fedd3 = t1012;
    *(uint8_t*)0x7fff001fedd2 = t1013;
    *(uint8_t*)0x7fff001fedd1 = t1014;
    *(uint64_t*)0x7fff001fedd0 = v21342;

    // 0x14061d171: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t1015;
    *(uint8_t*)0x7fff001fed36 = t1016;
    *(uint8_t*)0x7fff001fed35 = t1017;
    *(uint8_t*)0x7fff001fed34 = t1018;
    *(uint8_t*)0x7fff001fed33 = t1019;
    *(uint8_t*)0x7fff001fed32 = t1020;
    *(uint8_t*)0x7fff001fed31 = t1021;
    *(uint64_t*)0x7fff001fed30 = v21515;

    // 0x14061d1aa: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t1022;
    *(uint8_t*)0x7fff001fed3e = t1023;
    *(uint8_t*)0x7fff001fed3d = t1024;
    *(uint8_t*)0x7fff001fed3c = t1025;
    *(uint8_t*)0x7fff001fed3b = t1026;
    *(uint8_t*)0x7fff001fed3a = t1027;
    *(uint8_t*)0x7fff001fed39 = t1028;
    *(uint64_t*)0x7fff001fed38 = v21611;

    // 0x14061d204: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t1029;
    *(uint8_t*)0x7fff001fed86 = t1030;
    *(uint8_t*)0x7fff001fed85 = t1031;
    *(uint8_t*)0x7fff001fed84 = t1032;
    *(uint8_t*)0x7fff001fed83 = t1033;
    *(uint8_t*)0x7fff001fed82 = t1034;
    *(uint8_t*)0x7fff001fed81 = t1035;
    *(uint64_t*)0x7fff001fed80 = v21796;

    // 0x14061d214: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x54;

    // 0x14061d233: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21861;

    // 0x14061d23d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21879;

    // 0x14061d259: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21924;

    // 0x14061d268: movzx edx, bl
    *(bytes<0>*)<sym> = t1036;
    *(bytes<0>*)<sym> = t1037;

    // 0x14061d26b: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t1038;
    *(uint8_t*)0x7fff001fed16 = t1039;
    *(uint8_t*)0x7fff001fed15 = t1040;
    *(uint8_t*)0x7fff001fed14 = t1041;
    *(uint8_t*)0x7fff001fed13 = t1042;
    *(uint8_t*)0x7fff001fed12 = t1043;
    *(uint8_t*)0x7fff001fed11 = t1044;
    *(uint64_t*)0x7fff001fed10 = v21955;

    // 0x14061d275: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t1045;
    *(uint8_t*)0x7fff001fed26 = t1046;
    *(uint8_t*)0x7fff001fed25 = t1047;
    *(uint8_t*)0x7fff001fed24 = t1048;
    *(uint8_t*)0x7fff001fed23 = t1042;
    *(uint8_t*)0x7fff001fed22 = t1043;
    *(uint8_t*)0x7fff001fed21 = t1044;
    *(uint64_t*)0x7fff001fed20 = v21968;

    // 0x14061d2bc: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v22017;

    // 0x14061d2db: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v22013;

    // 0x14061d2e8: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t1049;
    *(uint8_t*)0x7fff001fed1e = t1050;
    *(uint8_t*)0x7fff001fed1d = t1051;
    *(uint8_t*)0x7fff001fed1c = t1052;
    *(uint8_t*)0x7fff001fed1b = t1053;
    *(uint8_t*)0x7fff001fed1a = t1054;
    *(uint8_t*)0x7fff001fed19 = t1055;
    *(uint64_t*)0x7fff001fed18 = v22089;

    // 0x14061d2f4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t1056;
    *(uint8_t*)0x7fff001fed56 = t1057;
    *(uint8_t*)0x7fff001fed55 = t1058;
    *(uint8_t*)0x7fff001fed54 = t1059;
    *(uint8_t*)0x7fff001fed53 = t1060;
    *(uint8_t*)0x7fff001fed52 = t1061;
    *(uint8_t*)0x7fff001fed51 = t1062;
    *(uint64_t*)0x7fff001fed50 = v22104;

    // 0x14061d300: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1063;
    *(uint8_t*)0x7fff001fed2e = t1064;
    *(uint8_t*)0x7fff001fed2d = t1065;
    *(uint8_t*)0x7fff001fed2c = t1066;
    *(uint8_t*)0x7fff001fed2b = t1067;
    *(uint8_t*)0x7fff001fed2a = t1068;
    *(uint8_t*)0x7fff001fed29 = t1069;
    *(uint64_t*)0x7fff001fed28 = v22117;

    // 0x14061d30f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v22130;

    // 0x14061d31b: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v22143;

    // 0x14061d32a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xef;
    *(uint64_t*)0x7fff001feda0 = v22156;

    // 0x14061d339: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t1070;
    *(uint8_t*)0x7fff001fed4e = t1071;
    *(uint8_t*)0x7fff001fed4d = t1072;
    *(uint8_t*)0x7fff001fed4c = t1073;
    *(uint8_t*)0x7fff001fed4b = t1074;
    *(uint8_t*)0x7fff001fed4a = t1075;
    *(uint8_t*)0x7fff001fed49 = t1076;
    *(uint64_t*)0x7fff001fed48 = v22169;

    // 0x14061d348: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t1077;
    *(uint8_t*)0x7fff001fed06 = t1078;
    *(uint8_t*)0x7fff001fed05 = t1079;
    *(uint8_t*)0x7fff001fed04 = t1080;
    *(uint8_t*)0x7fff001fed03 = t1081;
    *(uint8_t*)0x7fff001fed02 = t1082;
    *(uint8_t*)0x7fff001fed01 = t1083;
    *(uint64_t*)0x7fff001fed00 = v22182;

    // 0x14061d375: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x8e;
    *(uint8_t*)0x7fff001fee0e = 0x51;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xe2;
    *(uint8_t*)0x7fff001fee0b = 0x5e;
    *(uint8_t*)0x7fff001fee0a = 0x68;
    *(uint8_t*)0x7fff001fee09 = 0x1d;
    *(uint64_t*)0x7fff001fee08 = v21841;

    // 0x14061d3d0: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v20632;

    // 0x14061d410: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d418: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d458: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d45e: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d560: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d56d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t1084;
    *(uint8_t*)0x7fff001fee26 = t1085;
    *(uint8_t*)0x7fff001fee25 = t1086;
    *(uint8_t*)0x7fff001fee24 = t1087;
    *(uint8_t*)0x7fff001fee23 = t1088;
    *(uint8_t*)0x7fff001fee22 = t1089;
    *(uint8_t*)0x7fff001fee21 = t1090;
    *(uint64_t*)0x7fff001fee20 = v22364;

    // 0x14061d663: add qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t1091;
    *(uint8_t*)0x7fff001fee26 = t1092;
    *(uint8_t*)0x7fff001fee25 = t1093;
    *(uint8_t*)0x7fff001fee24 = t1094;
    *(uint8_t*)0x7fff001fee23 = t1095;
    *(uint8_t*)0x7fff001fee22 = t1096;
    *(uint8_t*)0x7fff001fee21 = t1097;
    *(uint64_t*)0x7fff001fee20 = t338;

    // 0x14061d682: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d68a: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d6ca: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d6d0: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d7d2: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d840: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14061d845: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d8b2: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x2;

    // 0x14061d8b8: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d8e7: cmp r11, rax
    *(bytes<0>*)<sym> = 0xae0e88ca4639010d;

    // 0x14061d988: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v24272;

    // 0x14061d9cc: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v24345;
```
