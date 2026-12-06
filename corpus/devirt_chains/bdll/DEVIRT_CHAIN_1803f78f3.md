# Devirtualized pseudocode — chain bdll_1803f78f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f78f3` |
| seed | `0xbdea1b401a0d158e` |
| insns_emulated | `4000` |
| expected_insns | `5696` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1811b1efc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3713 |
| raw mem_writes | 2063 |
| stmts after lifting | 5776 |
| constant-only writes before fold | 4238 |
| constant-only writes after fold  | 4238 |
| byte-stores coalesced | 210 |
| stmts killed by DCE | 2882 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0xb850eddf50b4ca9d
   rcx = 0x5ecbfbb3
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fea30
   rip = 0x1811b1efe
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x1)
    t2 = (v2985 ^ v2983)
    t3 = (v2987 * v2983)
    t4 = (v3015 >> 0x38)
    t5 = (v3026 >> 0x20)
    t6 = zext<?>(v3035)
    t7 = (v3028 >> (zext<64>(extract<7:0>(v3019)) & 0x3f))
    t8 = (v3047 ^ v3045)
    t9 = (v3049 * v3045)
   t10 = (v3060 >> 0x38)
   t11 = (v3038 ^ v2994)
   t12 = (v3071 * v2983)
   t13 = (v3084 >> 0x20)
   t14 = zext<?>(v3093)
   t15 = (v3086 >> (zext<64>(extract<7:0>(v3064)) & 0x3f))
   t16 = (v3096 ^ v3056)
   t17 = (v3103 * v3045)
   t18 = (v3110 ^ v3082)
   t19 = concat(0x0, ((v3136 == 1) ? 0x1 : 0x0))
   t20 = (v3155 ^ v3153)
   t21 = (v3168 * v3153)
   t22 = (v3179 >> 0x38)
   t23 = (v3194 >> 0x20)
   t24 = zext<?>(v3203)
   t25 = (v3196 >> (zext<64>(extract<7:0>(v3187)) & 0x3f))
   t26 = (v3206 ^ v3175)
   t27 = (v3213 * v3153)
   t28 = zext<?>(v3224)
   t29 = (v3220 ^ v3082)
   t30 = concat(0x0, ((v3267 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3271)
   t32 = (v3283 ^ v3281)
   t33 = (v3285 * v3281)
   t34 = (v3296 >> 0x38)
   t35 = (v3307 >> 0x20)
   t36 = zext<?>(v3316)
   t37 = (v3309 >> (zext<64>(extract<7:0>(v3300)) & 0x3f))
   t38 = (v3319 ^ v3292)
   t39 = (v3326 * v3281)
   t40 = (v3333 ^ v3082)
   t41 = concat(0x0, ((v3352 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3367)
   t43 = concat(extract<63:8>(v2055), 0x77)
   t44 = (v9966 * v3669)
   t45 = (v9974 + v3656)
   t46 = (v9988 ^ v9986)
   t47 = (v9990 * v9986)
   t48 = (v10020 >> 0x2c)
   t49 = (v10031 >> 0x20)
   t50 = zext<?>(v10040)
   t51 = (v10033 >> (zext<64>(extract<7:0>(v10024)) & 0x3f))
   t52 = (v10052 ^ v10050)
   t53 = (v10054 * v10050)
   t54 = (v10065 >> 0x2c)
   t55 = (v10100 >> 0x20)
   t56 = zext<?>(v10109)
   t57 = (v10102 >> (zext<64>(extract<7:0>(v10069)) & 0x3f))
   t58 = (v10043 ^ v9997)
   t59 = (v10144 * v10151)
   t60 = (v10112 ^ v10061)
   t61 = (v10157 * v10050)
   t62 = (v10153 ^ v10164)
   t63 = concat(0x0, ((v10210 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v10214)
   t65 = (v10226 ^ v10224)
   t66 = (v10228 * v10224)
   t67 = (v10239 >> 0x2c)
   t68 = (v10250 >> 0x20)
   t69 = zext<?>(v10259)
   t70 = (v10252 >> (zext<64>(extract<7:0>(v10243)) & 0x3f))
   t71 = (v10262 ^ v10235)
   t72 = (v10269 * v10224)
   t73 = zext<?>(v10282)
   t74 = (v10276 ^ v10164)
   t75 = concat(0x0, ((v10312 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v10316)
   t77 = (v10328 ^ v10326)
   t78 = (v10330 * v10326)
   t79 = (v10341 >> 0x2c)
   t80 = (v10352 >> 0x20)
   t81 = zext<?>(v10361)
   t82 = (v10354 >> (zext<64>(extract<7:0>(v10345)) & 0x3f))
   t83 = (v10364 ^ v10337)
   t84 = (v10371 * v10326)
   t85 = (v10378 ^ v10164)
   t86 = concat(0x0, ((v10397 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v10412)
   t88 = (v9978 ^ v10422)
   t89 = (v10424 * v10422)
   t90 = (v10435 >> 0x2c)
   t91 = zext<?>(v10446)
   t92 = (v10465 >> 0x20)
   t93 = zext<?>(v10474)
   t94 = (v10467 >> (zext<64>(extract<7:0>(v10439)) & 0x3f))
   t95 = (v10477 ^ v10431)
   t96 = (v10484 * v10422)
   t97 = (v10491 ^ v10164)
   t98 = (v10495 - v10513)
   t99 = (v10529 + v10521)
  t100 = (v10531 * v10447)
  t101 = (v10584 ^ v10580)
  t102 = (v10586 * v10580)
  t103 = (v10616 >> 0x3c)
  t104 = (v10627 >> 0x20)
  t105 = zext<?>(v10636)
  t106 = (v10629 >> (zext<64>(extract<7:0>(v10620)) & 0x3f))
  t107 = (v10648 ^ v10646)
  t108 = (v10650 * v10646)
  t109 = (v10661 >> 0x3c)
  t110 = (v10672 >> 0x20)
  t111 = zext<?>(v10681)
  t112 = (v10674 >> (zext<64>(extract<7:0>(v10665)) & 0x3f))
  t113 = (v10539 + v10513)
  t114 = (v10639 ^ v10593)
  t115 = (v10717 * v10580)
  t116 = (v10684 ^ v10657)
  t117 = (v10735 - v10709)
  t118 = (v10728 * v10646)
  t119 = (v10751 ^ v10724)
  t120 = concat(0x0, ((v10777 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v10781)
  t122 = (v10793 ^ v10791)
  t123 = (v10795 * v10791)
  t124 = (v10806 >> 0x3c)
  t125 = (v10817 >> 0x20)
  t126 = zext<?>(v10826)
  t127 = (v10819 >> (zext<64>(extract<7:0>(v10810)) & 0x3f))
  t128 = (v10829 ^ v10802)
  t129 = (v10836 * v10791)
  t130 = zext<?>(v10849)
  t131 = (v10843 ^ v10724)
  t132 = concat(0x0, ((v10879 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v10883)
  t134 = (v10895 ^ v10893)
  t135 = (v10897 * v10893)
  t136 = (v10908 >> 0x3c)
  t137 = (v10919 >> 0x20)
  t138 = zext<?>(v10928)
  t139 = (v10921 >> (zext<64>(extract<7:0>(v10912)) & 0x3f))
  t140 = (v10931 ^ v10904)
  t141 = (v10938 * v10893)
  t142 = (v10945 ^ v10724)
  t143 = concat(0x0, ((v10971 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v10975)
  t145 = (v10582 ^ v10985)
  t146 = (v10987 * v10985)
  t147 = (v10998 >> 0x3c)
  t148 = (v11009 >> 0x20)
  t149 = zext<?>(v11020)
  t150 = (v11013 >> (zext<64>(extract<7:0>(v11002)) & 0x3f))
  t151 = zext<?>(v11032)
  t152 = zext<?>(v11040)
  t153 = (v11023 ^ v11011)
  t154 = (v11050 * v10985)
  t155 = (v11057 ^ v10724)
  t156 = (v11079 - v10709)
  t157 = (v11081 - v10745)
  t158 = (v11101 ^ v11097)
  t159 = (v11103 * v11097)
  t160 = concat(extract<63:8>(v11021), 0xf8)
  t161 = (v11114 >> 0x38)
  t162 = (v11125 + v11089)
  t163 = (v11135 >> 0x20)
  t164 = zext<?>(v11144)
  t165 = (v11137 >> (zext<64>(extract<7:0>(v11118)) & 0x3f))
  t166 = (v11147 ^ v11110)
  t167 = (v11154 * v11097)
  t168 = (v11161 ^ v3082)
  t169 = (v11127 * v11048)
  t170 = (v10745 + v11183)
  t171 = (v11189 + v10709)
  t172 = (v11199 - v10709)
  t173 = (v11201 - v10745)
  t174 = (v11209 - v11183)
  t175 = (v11254 - v11191)
  t176 = (v11278 + v11270)
  t177 = (v11191 + v3574)
  t178 = (v11296 + v11310)
  t179 = concat(extract<63:8>(v11048), 0x0)
  t180 = concat(extract<63:8>(v11048), 0x76)
  t181 = (v11373 * v11099)
  t182 = (v11375 - v11381)
  t183 = zext<?>(v11428)
  t184 = zext<?>(v11436)
  t185 = zext<?>(v11444)
  t186 = (v11445 * v11398)
  t187 = (v11377 - v11381)
  t188 = (v11381 + v11452)
  t189 = (v11456 - v11452)
  t190 = (v11398 - v11452)
  t191 = (v11540 * v11542)
  t192 = (v11548 + v11533)
  t193 = (v11542 - v11550)
  t194 = (v11552 + v11560)
  t195 = (v11419 * v11562)
  t196 = (v11544 + v11570)
  t197 = (v11570 - v11578)
  t198 = (v11582 - v11548)
  t199 = (v11613 - v11578)
  t200 = (v11578 + v11609)
  t201 = (v11621 - v11609)
  t202 = (v11562 - v11629)
  t203 = (v11629 + v11550)
  t204 = (v11661 * v11187)
  t205 = (v11637 - v11674)
  t206 = (v11645 - v11674)
  t207 = (v11653 + v11674)
  t208 = (v11733 + v11725)
  t209 = (v11785 * v11548)
  t210 = (v11768 + v11548)
  t211 = (v11799 | v11187)
  t212 = (v11806 | v11417)
  t213 = (v11813 * v11777)
  t214 = (v11777 - v11820)
  t215 = (v11791 + v11820)
  t216 = (v11787 + v11824)
  t217 = (v11917 + v11860)
  t218 = extract<63:56>(v2059)
  t219 = extract<55:48>(v2059)
  t220 = extract<47:40>(v2059)
  t221 = extract<39:32>(v2059)
  t222 = extract<31:24>(v2059)
  t223 = extract<23:16>(v2059)
  t224 = extract<15:8>(v2059)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2056)
  t233 = extract<55:48>(v2056)
  t234 = extract<47:40>(v2056)
  t235 = extract<39:32>(v2056)
  t236 = extract<31:24>(v2056)
  t237 = extract<23:16>(v2056)
  t238 = extract<15:8>(v2056)
  t239 = extract<63:56>(v2048)
  t240 = extract<55:48>(v2048)
  t241 = extract<47:40>(v2048)
  t242 = extract<39:32>(v2048)
  t243 = extract<31:24>(v2048)
  t244 = extract<23:16>(v2048)
  t245 = extract<15:8>(v2048)
  t246 = extract<63:56>(v2049)
  t247 = extract<55:48>(v2049)
  t248 = extract<47:40>(v2049)
  t249 = extract<39:32>(v2049)
  t250 = extract<31:24>(v2049)
  t251 = extract<23:16>(v2049)
  t252 = extract<15:8>(v2049)
  t253 = extract<63:56>(v2055)
  t254 = extract<55:48>(v2055)
  t255 = extract<47:40>(v2055)
  t256 = extract<39:32>(v2055)
  t257 = extract<31:24>(v2055)
  t258 = extract<23:16>(v2055)
  t259 = extract<15:8>(v2055)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2051)
  t268 = extract<55:48>(v2051)
  t269 = extract<47:40>(v2051)
  t270 = extract<39:32>(v2051)
  t271 = extract<31:24>(v2051)
  t272 = extract<23:16>(v2051)
  t273 = extract<15:8>(v2051)
  t274 = extract<63:56>(v2247)
  t275 = extract<55:48>(v2247)
  t276 = extract<47:40>(v2247)
  t277 = extract<39:32>(v2247)
  t278 = extract<31:24>(v2247)
  t279 = extract<23:16>(v2247)
  t280 = extract<15:8>(v2247)
  t281 = extract<63:56>(v2058)
  t282 = extract<55:48>(v2058)
  t283 = extract<47:40>(v2058)
  t284 = extract<39:32>(v2058)
  t285 = extract<31:24>(v2058)
  t286 = extract<23:16>(v2058)
  t287 = extract<15:8>(v2058)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2057)
  t296 = extract<55:48>(v2057)
  t297 = extract<47:40>(v2057)
  t298 = extract<39:32>(v2057)
  t299 = extract<31:24>(v2057)
  t300 = extract<23:16>(v2057)
  t301 = extract<15:8>(v2057)
  t302 = extract<31:0>(v3019)
  t303 = extract<31:0>(v3064)
  t304 = (v3114 - v3121)
  t305 = extract<63:56>(v2799)
  t306 = extract<55:48>(v2799)
  t307 = extract<47:40>(v2799)
  t308 = extract<39:32>(v2799)
  t309 = extract<31:24>(v2799)
  t310 = extract<23:16>(v2799)
  t311 = extract<15:8>(v2799)
  t312 = extract<31:0>(v3187)
  t313 = extract<31:0>(v3140)
  t314 = extract<63:56>(v3082)
  t315 = extract<55:48>(v3082)
  t316 = extract<47:40>(v3082)
  t317 = extract<39:32>(v3082)
  t318 = extract<31:24>(v3082)
  t319 = extract<23:16>(v3082)
  t320 = extract<15:8>(v3082)
  t321 = (v3234 - v3252)
  t322 = extract<31:0>(v3269)
  t323 = ((v3267 == 1) ? 0x1 : 0x0)
  t324 = extract<31:0>(v3300)
  t325 = (v3337 - v3344)
  t326 = ((v3352 == 1) ? 0x1 : 0x0)
  t327 = extract<31:0>(v3356)
  t328 = (v3271 & extract<31:0>(v3356))
  t329 = extract<63:56>(v3512)
  t330 = extract<55:48>(v3512)
  t331 = extract<47:40>(v3512)
  t332 = extract<39:32>(v3512)
  t333 = extract<31:24>(v3512)
  t334 = extract<23:16>(v3512)
  t335 = extract<15:8>(v3512)
  t336 = extract<63:56>(v3542)
  t337 = extract<55:48>(v3542)
  t338 = extract<47:40>(v3542)
  t339 = extract<39:32>(v3542)
  t340 = extract<31:24>(v3542)
  t341 = extract<23:16>(v3542)
  t342 = extract<15:8>(v3542)
  t343 = extract<63:56>(v3587)
  t344 = extract<55:48>(v3587)
  t345 = extract<47:40>(v3587)
  t346 = extract<39:32>(v3587)
  t347 = extract<31:24>(v3587)
  t348 = extract<23:16>(v3587)
  t349 = extract<15:8>(v3587)
  t350 = extract<63:56>(v3617)
  t351 = extract<55:48>(v3617)
  t352 = extract<47:40>(v3617)
  t353 = extract<39:32>(v3617)
  t354 = extract<31:24>(v3617)
  t355 = extract<23:16>(v3617)
  t356 = extract<15:8>(v3617)
  t357 = extract<63:56>(v3656)
  t358 = extract<55:48>(v3656)
  t359 = extract<47:40>(v3656)
  t360 = extract<39:32>(v3656)
  t361 = extract<31:24>(v3656)
  t362 = extract<23:16>(v3656)
  t363 = extract<15:8>(v3656)
  t364 = extract<63:56>(v3669)
  t365 = extract<55:48>(v3669)
  t366 = extract<47:40>(v3669)
  t367 = extract<39:32>(v3669)
  t368 = extract<31:24>(v3669)
  t369 = extract<23:16>(v3669)
  t370 = extract<15:8>(v3669)
  t371 = extract<31:0>(v10024)
  t372 = extract<31:0>(v10069)
  t373 = (v10188 - v10195)
  t374 = extract<31:0>(v10212)
  t375 = ((v10210 == 1) ? 0x1 : 0x0)
  t376 = extract<31:0>(v10243)
  t377 = (v10214 & 0x1)
  t378 = (v10290 - v10297)
  t379 = extract<31:0>(v10314)
  t380 = extract<31:0>(v10345)
  t381 = (v10382 - v10389)
  t382 = extract<31:0>(v10401)
  t383 = (v10316 & extract<31:0>(v10401))
  t384 = (v10412 & v10282)
  t385 = extract<63:56>(v10447)
  t386 = extract<55:48>(v10447)
  t387 = extract<47:40>(v10447)
  t388 = extract<39:32>(v10447)
  t389 = extract<31:24>(v10446)
  t390 = extract<23:16>(v10446)
  t391 = extract<15:8>(v10446)
  t392 = extract<31:0>(v10439)
  t393 = extract<63:56>(v10495)
  t394 = extract<55:48>(v10495)
  t395 = extract<47:40>(v10495)
  t396 = extract<39:32>(v10495)
  t397 = extract<31:24>(v10495)
  t398 = extract<23:16>(v10495)
  t399 = extract<15:8>(v10495)
  t400 = extract<31:0>(v10620)
  t401 = extract<31:0>(v10665)
  t402 = (v10755 - v10762)
  t403 = extract<31:0>(v10779)
  t404 = ((v10777 == 1) ? 0x1 : 0x0)
  t405 = extract<31:0>(v10810)
  t406 = (v10781 & 0x1)
  t407 = (v10857 - v10864)
  t408 = extract<31:0>(v10881)
  t409 = ((v10879 == 1) ? 0x1 : 0x0)
  t410 = extract<31:0>(v10912)
  t411 = (v10949 - v10956)
  t412 = extract<31:0>(v10973)
  t413 = ((v10971 == 1) ? 0x1 : 0x0)
  t414 = extract<31:0>(v11002)
  t415 = (v10883 & v10975)
  t416 = (v11032 & v10849)
  t417 = extract<63:56>(v11061)
  t418 = extract<55:48>(v11061)
  t419 = extract<47:40>(v11061)
  t420 = extract<39:32>(v11061)
  t421 = extract<31:24>(v11061)
  t422 = extract<23:16>(v11061)
  t423 = extract<15:8>(v11061)
  t424 = extract<31:0>(v11118)
  t425 = extract<63:56>(v11165)
  t426 = extract<55:48>(v11165)
  t427 = extract<47:40>(v11165)
  t428 = extract<39:32>(v11165)
  t429 = extract<31:24>(v11165)
  t430 = extract<23:16>(v11165)
  t431 = extract<15:8>(v11165)
  t432 = extract<63:56>(v11320)
  t433 = extract<55:48>(v11320)
  t434 = extract<47:40>(v11320)
  t435 = extract<39:32>(v11320)
  t436 = extract<31:24>(v11320)
  t437 = extract<23:16>(v11320)
  t438 = extract<15:8>(v11320)
  t439 = extract<63:56>(v11383)
  t440 = extract<55:48>(v11383)
  t441 = extract<47:40>(v11383)
  t442 = extract<39:32>(v11383)
  t443 = extract<31:24>(v11383)
  t444 = extract<23:16>(v11383)
  t445 = extract<15:8>(v11383)
  t446 = (0x76 & v10446)
  t447 = (v11428 & 0x1)
  t448 = (v11436 | v11040)
  t449 = extract<63:56>(v11512)
  t450 = extract<55:48>(v11512)
  t451 = extract<47:40>(v11512)
  t452 = extract<39:32>(v11512)
  t453 = extract<31:24>(v11512)
  t454 = extract<23:16>(v11512)
  t455 = extract<15:8>(v11512)
  t456 = extract<63:56>(v11187)
  t457 = extract<55:48>(v11187)
  t458 = extract<47:40>(v11187)
  t459 = extract<39:32>(v11187)
  t460 = extract<31:24>(v11040)
  t461 = extract<23:16>(v11040)
  t462 = extract<15:8>(v11040)
  t463 = extract<63:56>(v11747)
  t464 = extract<55:48>(v11747)
  t465 = extract<47:40>(v11747)
  t466 = extract<39:32>(v11747)
  t467 = extract<31:24>(v11747)
  t468 = extract<23:16>(v11747)
  t469 = extract<15:8>(v11747)
  t470 = extract<63:56>(v11949)
  t471 = extract<55:48>(v11949)
  t472 = extract<47:40>(v11949)
  t473 = extract<39:32>(v11949)
  t474 = extract<31:24>(v11949)
  t475 = extract<23:16>(v11949)
  t476 = extract<15:8>(v11949)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18126f580: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811ae286: mov rbp, rsp
    rbp = v2777;

    // 0x1811ae289: sub rsp, 0x400
    rsp = 0x7fff001fea30;

    // 0x1811ae290: mov r13, qword ptr [r12 + 0x78]
    r13 = v2048;

    // 0x1811ae295: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1811ae29d: mov rsi, qword ptr [r12 + 0x19c]
    rsi = v2738;

    // 0x1811ae2d8: mov r8, rcx
    r8 = v2845;

    // 0x1811ae304: imul rcx, r8
    rcx = v2902;

    // 0x1811ae318: mov rdx, rsi
    rdx = v2803;

    // 0x1811ae322: setb r15b
    r15 = t1;

    // 0x1811ae34b: mov r9, r13
    r9 = v2799;

    // 0x1811ae34e: xor r9, rsi
    r9 = t2;

    // 0x1811ae351: imul r9, rsi
    r9 = t3;

    // 0x1811ae35d: mov rax, r9
    rax = v2994;

    // 0x1811ae362: shr rax, cl
    rax = t4;

    // 0x1811ae365: mov r8, r9
    r8 = v2994;

    // 0x1811ae368: shr r8, 0x20
    r8 = t5;

    // 0x1811ae36c: mov ecx, eax
    rcx = t6;

    // 0x1811ae36e: shr r8, cl
    r8 = t7;

    // 0x1811ae37b: mov r11, r13
    r11 = v2799;

    // 0x1811ae37e: xor r11, r10
    r11 = t8;

    // 0x1811ae381: imul r11, r10
    r11 = t9;

    // 0x1811ae385: mov rax, r11
    rax = v3056;

    // 0x1811ae38a: shr rax, cl
    rax = t10;

    // 0x1811ae38d: xor r8, r9
    r8 = t11;

    // 0x1811ae390: imul r8, rsi
    r8 = t12;

    // 0x1811ae394: mov rdx, r8
    rdx = v3078;

    // 0x1811ae397: mov r8, r11
    r8 = v3056;

    // 0x1811ae39a: shr r8, 0x20
    r8 = t13;

    // 0x1811ae39e: mov ecx, eax
    rcx = t14;

    // 0x1811ae3a0: shr r8, cl
    r8 = t15;

    // 0x1811ae3a3: xor r8, r11
    r8 = t16;

    // 0x1811ae3a6: imul r8, r10
    r8 = t17;

    // 0x1811ae3aa: xor r8, rdx
    r8 = t18;

    // 0x1811ae3bc: sete cl
    rcx = t19;

    // 0x1811ae3bf: mov r11, rcx
    r11 = v3138;

    // 0x1811ae3d3: mov r9, r13
    r9 = v2799;

    // 0x1811ae3dd: xor r9, r8
    r9 = t20;

    // 0x1811ae3e0: imul r9, r8
    r9 = t21;

    // 0x1811ae3e4: mov rax, r9
    rax = v3175;

    // 0x1811ae3ef: shr rax, cl
    rax = t22;

    // 0x1811ae3f2: mov r10, r9
    r10 = v3175;

    // 0x1811ae3f5: shr r10, 0x20
    r10 = t23;

    // 0x1811ae3f9: mov ecx, eax
    rcx = t24;

    // 0x1811ae3fb: shr r10, cl
    r10 = t25;

    // 0x1811ae3fe: xor r10, r9
    r10 = t26;

    // 0x1811ae401: imul r10, r8
    r10 = t27;

    // 0x1811ae405: mov r8d, r11d
    r8 = t28;

    // 0x1811ae40b: xor r10, rdx
    r10 = t29;

    // 0x1811ae424: sete cl
    rcx = t30;

    // 0x1811ae427: mov r14d, ecx
    r14 = t31;

    // 0x1811ae43a: mov r10, r13
    r10 = v2799;

    // 0x1811ae43d: xor r10, r9
    r10 = t32;

    // 0x1811ae440: imul r10, r9
    r10 = t33;

    // 0x1811ae444: mov rax, r10
    rax = v3292;

    // 0x1811ae449: shr rax, cl
    rax = t34;

    // 0x1811ae44c: mov r11, r10
    r11 = v3292;

    // 0x1811ae44f: shr r11, 0x20
    r11 = t35;

    // 0x1811ae453: mov ecx, eax
    rcx = t36;

    // 0x1811ae455: shr r11, cl
    r11 = t37;

    // 0x1811ae458: xor r11, r10
    r11 = t38;

    // 0x1811ae45b: imul r11, r9
    r11 = t39;

    // 0x1811ae45f: xor r11, rdx
    r11 = t40;

    // 0x1811ae474: sete cl
    rcx = t41;

    // 0x1811ae47d: mov eax, r14d
    rax = t31;

    // 0x1811ae480: and eax, ecx
    rax = t42;

    // 0x1811ae48c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2803;

    // 0x1811ae49b: or r15b, cl
    r15 = t43;

    // 0x1811ae4a5: or rdx, rax
    rdx = v3417;

    // 0x1811ae4b9: imul rax, rdx
    rax = v3442;

    // 0x1811ae4ca: mov r8, rcx
    r8 = v3450;

    // 0x1811ae4d7: imul rax, rdx
    rax = v3460;

    // 0x1811ae4e8: mov r9, rcx
    r9 = v3468;

    // 0x1811ae4f5: imul rax, rdx
    rax = v3478;

    // 0x1811ae506: mov r10, rcx
    r10 = v3486;

    // 0x1811ae513: imul rax, rdx
    rax = v3496;

    // 0x1811ae524: imul r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x1811ae541: imul r10, qword ptr [r12 + 0xc8]
    r10 = v2051;

    // 0x1811ae56a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1811ae575: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1811ae58b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1811ae597: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1811ae5be: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1811ae5ca: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1811ae5f4: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1811ae648: mov r9, rsi
    r9 = v3393;

    // 0x1811ae64e: mov r11, qword ptr [rbp - 0x48]
    r11 = v2873;

    // 0x1811ae652: mov rcx, r11
    rcx = v3792;

    // 0x1811ae665: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2845;

    // 0x1811ae66c: imul rdi, r15
    rdi = v3806;

    // 0x1811ae670: mov r8, qword ptr [rbp - 0x10]
    r8 = v2801;

    // 0x1811ae6a3: mov rcx, r11
    rcx = v3792;

    // 0x1811ae6b6: imul rdi, r15
    rdi = v3885;

    // 0x1811ae6d1: mov rdi, rdx
    rdi = v3602;

    // 0x1811ae6df: mov rax, rdx
    rax = v3602;

    // 0x1811ae703: mov rcx, r14
    rcx = v3600;

    // 0x1811ae72c: mov rcx, rdx
    rcx = v3602;

    // 0x1811ae73e: or rax, rcx
    rax = v4097;

    // 0x1811ae741: mov rcx, r14
    rcx = v3600;

    // 0x1811ae760: or rax, rcx
    rax = v4131;

    // 0x1811ae763: mov rcx, rdx
    rcx = v3602;

    // 0x1811ae782: or rax, rcx
    rax = v4174;

    // 0x1811ae785: mov r13, r14
    r13 = v3600;

    // 0x1811ae78c: mov rdx, r13
    rdx = v4199;

    // 0x1811ae79a: or rdx, rax
    rdx = v4190;

    // 0x1811ae7a7: mov rax, r9
    rax = v3783;

    // 0x1811ae7ba: mov r9, rdx
    r9 = v4226;

    // 0x1811ae7c4: xor r9, rbx
    r9 = v4252;

    // 0x1811ae7d5: mov rax, r9
    rax = v4274;

    // 0x1811ae7f2: mov r11, r9
    r11 = v4274;

    // 0x1811ae7fe: imul r10, r15
    r10 = v4312;

    // 0x1811ae80f: xor rdx, r10
    rdx = v4358;

    // 0x1811ae816: mov rax, rdx
    rax = v4367;

    // 0x1811ae828: movdqu xmm0, xmmword ptr [rcx + r8]
    zmm0 = 0xc9f654dd;

    // 0x1811ae82e: xor r11, r9
    r11 = v4274;

    // 0x1811ae831: mov rdi, rdx
    rdi = v4367;

    // 0x1811ae841: mov r9, r11
    r9 = v4411;

    // 0x1811ae852: mov r10, rdi
    r10 = v4435;

    // 0x1811ae855: mov rax, r14
    rax = v3600;

    // 0x1811ae863: mov r8, r14
    r8 = v3600;

    // 0x1811ae88c: mov rax, r14
    rax = v3600;

    // 0x1811ae8c4: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x1811ae8c9: mov r15, qword ptr [rbp - 0x18]
    r15 = v3643;

    // 0x1811ae8cd: mov rdx, r15
    rdx = v4610;

    // 0x1811ae8d9: mov rax, r11
    rax = v4621;

    // 0x1811ae8e7: mov rdx, rsi
    rdx = v4642;

    // 0x1811ae8ea: mov rdi, rsi
    rdi = v4642;

    // 0x1811ae8f8: or r8, rdx
    r8 = v4659;

    // 0x1811ae914: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2803;

    // 0x1811ae92d: mov rdx, r15
    rdx = v4610;

    // 0x1811ae934: mov rsi, r11
    rsi = v4621;

    // 0x1811ae945: mov r9, rbx
    r9 = v4711;

    // 0x1811ae982: or r8, rax
    r8 = v4872;

    // 0x1811ae985: mov r13, qword ptr [rbp - 0x70]
    r13 = v3602;

    // 0x1811ae98f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3915;

    // 0x1811ae99d: mov rcx, rsi
    rcx = v4925;

    // 0x1811ae9b1: or r8, rcx
    r8 = v4929;

    // 0x1811ae9f5: mov r10, qword ptr [rbp - 0x30]
    r10 = v3630;

    // 0x1811aea49: mov r9, qword ptr [rbp - 0x18]
    r9 = v3643;

    // 0x1811aea9e: mov rsi, r10
    rsi = v5069;

    // 0x1811aeaa5: mov rax, r15
    rax = v5103;

    // 0x1811aeab5: mov rsi, rdi
    rsi = v5340;

    // 0x1811aeab8: mov r11, rdi
    r11 = v5340;

    // 0x1811aead3: or r8, rsi
    r8 = v5366;

    // 0x1811aeadd: mov rsi, r10
    rsi = v5069;

    // 0x1811aeae4: mov r13, r15
    r13 = v5103;

    // 0x1811aeb1f: or r8, rax
    r8 = v5487;

    // 0x1811aeb2c: mov r13, r8
    r13 = v5494;

    // 0x1811aeb36: mov rax, r13
    rax = v5512;

    // 0x1811aeb41: mov rdi, r13
    rdi = v5512;

    // 0x1811aeb4d: xor rdi, r13
    rdi = v5512;

    // 0x1811aeb50: mov r11, rdi
    r11 = v5547;

    // 0x1811aeb5d: mov rdi, r8
    rdi = v5494;

    // 0x1811aeb67: mov rax, rdi
    rax = v5567;

    // 0x1811aeb73: mov rsi, rdi
    rsi = v5567;

    // 0x1811aeb8d: mov rcx, r9
    rcx = v5187;

    // 0x1811aeba3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4621;

    // 0x1811aeba7: mov rcx, rdx
    rcx = v5659;

    // 0x1811aebc0: mov rsi, rdx
    rsi = v5659;

    // 0x1811aec07: mov rcx, r9
    rcx = v5187;

    // 0x1811aec0e: mov r13, rdx
    r13 = v5659;

    // 0x1811aecb3: mov rax, qword ptr [rbp - 0x30]
    rax = v3630;

    // 0x1811aed13: mov r14, qword ptr [rbp - 0x70]
    r14 = v3602;

    // 0x1811aed1d: mov r12, qword ptr [rbp - 0x78]
    r12 = v3915;

    // 0x1811aed2c: mov rcx, rdi
    rcx = v6312;

    // 0x1811aed2f: mov r11, rdi
    r11 = v6312;

    // 0x1811aed44: mov rcx, r14
    rcx = v6282;

    // 0x1811aed83: mov r11, qword ptr [rbp - 0x18]
    r11 = v3643;

    // 0x1811aed8f: mov rax, rcx
    rax = v6469;

    // 0x1811aed92: mov rbx, rcx
    rbx = v6469;

    // 0x1811aedad: or rsi, rax
    rsi = v6495;

    // 0x1811aedb9: mov r15, r11
    r15 = v6457;

    // 0x1811aedf7: or rsi, rax
    rsi = v6615;

    // 0x1811aee00: mov r11, r12
    r11 = v6293;

    // 0x1811aee66: mov rcx, rdi
    rcx = v6769;

    // 0x1811aee81: or rsi, rcx
    rsi = v6793;

    // 0x1811aeec9: or rsi, rax
    rsi = v6909;

    // 0x1811aeed6: mov rdi, rsi
    rdi = v6916;

    // 0x1811aeee0: mov rax, rdi
    rax = v6934;

    // 0x1811aeeeb: mov r9, rdi
    r9 = v6934;

    // 0x1811aeefa: mov rdi, r9
    rdi = v6969;

    // 0x1811aef07: mov r15, rsi
    r15 = v6916;

    // 0x1811aef11: mov rax, r15
    rax = v6989;

    // 0x1811aef21: mov rdx, r15
    rdx = v6989;

    // 0x1811aef2d: xor rdx, r15
    rdx = v6989;

    // 0x1811aef30: mov r10, qword ptr [rbp - 0x30]
    r10 = v3630;

    // 0x1811aef50: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5103;

    // 0x1811aef7a: mov rdx, r10
    rdx = v7044;

    // 0x1811aef86: mov rbx, r12
    rbx = v7089;

    // 0x1811aefad: mov r15, r12
    r15 = v7089;

    // 0x1811af05b: mov r9, rcx
    r9 = v7526;

    // 0x1811af0b7: mov r11, qword ptr [rbp - 0x18]
    r11 = v3643;

    // 0x1811af0bb: mov rcx, r11
    rcx = v7687;

    // 0x1811af0c7: mov r13, qword ptr [rbp - 0x68]
    r13 = v4621;

    // 0x1811af0cb: mov r9, r13
    r9 = v7704;

    // 0x1811af0e4: or rdx, rcx
    rdx = v7680;

    // 0x1811af0f7: mov r14, r13
    r14 = v7704;

    // 0x1811af11f: or rdx, rax
    rdx = v7811;

    // 0x1811af122: mov rcx, r10
    rcx = v7044;

    // 0x1811af129: mov rax, r12
    rax = v7089;

    // 0x1811af136: mov rcx, r9
    rcx = v7871;

    // 0x1811af139: mov rbx, r9
    rbx = v7871;

    // 0x1811af154: or rdx, rcx
    rdx = v7897;

    // 0x1811af157: mov rdi, r11
    rdi = v7687;

    // 0x1811af15a: mov r14, r11
    r14 = v7687;

    // 0x1811af161: mov rcx, r13
    rcx = v7704;

    // 0x1811af16a: mov r15, r11
    r15 = v7687;

    // 0x1811af178: mov r9, r12
    r9 = v7089;

    // 0x1811af1b8: or rdx, rax
    rdx = v8025;

    // 0x1811af1c5: mov r11, r12
    r11 = v7089;

    // 0x1811af1eb: or rdx, r9
    rdx = v8111;

    // 0x1811af228: or rdx, rax
    rdx = v8184;

    // 0x1811af235: mov r9, r10
    r9 = v8228;

    // 0x1811af250: or rdx, r9
    rdx = v8252;

    // 0x1811af288: or rdx, rax
    rdx = v8335;

    // 0x1811af295: mov r11, rdx
    r11 = v8362;

    // 0x1811af29f: mov rax, r11
    rax = v8380;

    // 0x1811af2aa: mov r13, r11
    r13 = v8380;

    // 0x1811af2c0: mov r15, rdx
    r15 = v8362;

    // 0x1811af2ca: mov rax, r15
    rax = v8426;

    // 0x1811af2d2: xor r13, r11
    r13 = v8380;

    // 0x1811af2d9: mov r10, r15
    r10 = v8426;

    // 0x1811af308: mov r14, r10
    r14 = v8516;

    // 0x1811af315: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4226;

    // 0x1811af31c: mov r10, r9
    r10 = v8524;

    // 0x1811af31f: xor r10, rdi
    r10 = v8522;

    // 0x1811af326: mov rax, r10
    rax = v8535;

    // 0x1811af33c: mov r11, r10
    r11 = v8535;

    // 0x1811af348: xor r11, r10
    r11 = v8535;

    // 0x1811af360: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4411;

    // 0x1811af399: mov r10, r9
    r10 = v8524;

    // 0x1811af39c: xor r10, rdi
    r10 = v8676;

    // 0x1811af3a3: mov rax, r10
    rax = v8687;

    // 0x1811af3ab: mov r11, r10
    r11 = v8687;

    // 0x1811af3f0: mov rcx, r9
    rcx = v8524;

    // 0x1811af3f3: xor rcx, rdi
    rcx = v8786;

    // 0x1811af3fa: mov rax, rcx
    rax = v8797;

    // 0x1811af3fd: mov r9, rcx
    r9 = v8797;

    // 0x1811af405: mov r11, r9
    r11 = v8803;

    // 0x1811af411: xor r11, r9
    r11 = v8803;

    // 0x1811af450: mov r11, r8
    r11 = v5494;

    // 0x1811af45a: mov rax, r11
    rax = v8916;

    // 0x1811af462: mov r14, r11
    r14 = v8916;

    // 0x1811af46e: xor r14, r11
    r14 = v8916;

    // 0x1811af47c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5611;

    // 0x1811af4b8: mov r11, r8
    r11 = v5494;

    // 0x1811af4c2: mov rax, r11
    rax = v9037;

    // 0x1811af4ca: mov r14, r11
    r14 = v9037;

    // 0x1811af519: mov rax, r8
    rax = v9152;

    // 0x1811af521: mov r11, r8
    r11 = v9152;

    // 0x1811af569: mov r11, rsi
    r11 = v6916;

    // 0x1811af573: mov rax, r11
    rax = v9260;

    // 0x1811af57b: mov r14, r11
    r14 = v9260;

    // 0x1811af597: mov r15, qword ptr [rbp - 0x40]
    r15 = v7004;

    // 0x1811af5d1: mov r10, rsi
    r10 = v6916;

    // 0x1811af5db: mov rax, r10
    rax = v9388;

    // 0x1811af5e3: mov r11, r10
    r11 = v9388;

    // 0x1811af633: mov rax, rsi
    rax = v9503;

    // 0x1811af63b: mov r8, rsi
    r8 = v9503;

    // 0x1811af647: xor r8, rsi
    r8 = v9503;

    // 0x1811af683: mov r10, rdx
    r10 = v8362;

    // 0x1811af68d: mov rax, r10
    rax = v9613;

    // 0x1811af695: mov r11, r10
    r11 = v9613;

    // 0x1811af6a9: xor r11, r10
    r11 = v9613;

    // 0x1811af6e5: mov rdi, rdx
    rdi = v8362;

    // 0x1811af6ef: mov rax, rdi
    rax = v9739;

    // 0x1811af6f7: mov r8, rdi
    r8 = v9739;

    // 0x1811af746: mov rax, rdx
    rax = v9847;

    // 0x1811af74e: mov r8, rdx
    r8 = v9847;

    // 0x1811af75a: xor r8, rdx
    r8 = v9847;

    // 0x1811af79b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2803;

    // 0x1811af7af: imul rdx, qword ptr [rbp - 0x58]
    rdx = t44;

    // 0x1811af7b4: add rdx, qword ptr [rbp - 0x50]
    rdx = t45;

    // 0x1811af7c2: mov r14, rdx
    r14 = v9978;

    // 0x1811af7c5: xor r14, rax
    r14 = t46;

    // 0x1811af7c8: imul r14, rax
    r14 = t47;

    // 0x1811af7ce: mov r10, rcx
    r10 = v9955;

    // 0x1811af7d5: mov rdi, r14
    rdi = v9997;

    // 0x1811af7da: shr rdi, cl
    rdi = t48;

    // 0x1811af7dd: mov r11, r14
    r11 = v9997;

    // 0x1811af7e0: shr r11, 0x20
    r11 = t49;

    // 0x1811af7e4: mov ecx, edi
    rcx = t50;

    // 0x1811af7e6: shr r11, cl
    r11 = t51;

    // 0x1811af7f3: mov r12, rdx
    r12 = v9978;

    // 0x1811af7f6: xor r12, r8
    r12 = t52;

    // 0x1811af7f9: imul r12, r8
    r12 = t53;

    // 0x1811af7fd: mov rdi, r12
    rdi = v10061;

    // 0x1811af802: shr rdi, cl
    rdi = t54;

    // 0x1811af805: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2845;

    // 0x1811af81c: mov r10, r12
    r10 = v10061;

    // 0x1811af81f: shr r10, 0x20
    r10 = t55;

    // 0x1811af823: mov ecx, edi
    rcx = t56;

    // 0x1811af825: shr r10, cl
    r10 = t57;

    // 0x1811af835: xor r11, r14
    r11 = t58;

    // 0x1811af842: imul r11, rcx
    r11 = t59;

    // 0x1811af846: xor r10, r12
    r10 = t60;

    // 0x1811af849: imul r10, r8
    r10 = t61;

    // 0x1811af84d: mov r15, qword ptr [rbp - 0x18]
    r15 = v8600;

    // 0x1811af85f: sub r12, r15
    r12 = v10174;

    // 0x1811af862: imul r12, rbx
    r12 = v10176;

    // 0x1811af866: xor r11, r10
    r11 = t62;

    // 0x1811af878: sete sil
    rsi = t63;

    // 0x1811af87c: mov ebx, esi
    rbx = t64;

    // 0x1811af88b: mov r8, rdx
    r8 = v9978;

    // 0x1811af88e: xor r8, rsi
    r8 = t65;

    // 0x1811af891: imul r8, rsi
    r8 = t66;

    // 0x1811af895: mov rdi, r8
    rdi = v10235;

    // 0x1811af89a: shr rdi, cl
    rdi = t67;

    // 0x1811af89d: mov r11, r8
    r11 = v10235;

    // 0x1811af8a0: shr r11, 0x20
    r11 = t68;

    // 0x1811af8a4: mov ecx, edi
    rcx = t69;

    // 0x1811af8a6: shr r11, cl
    r11 = t70;

    // 0x1811af8a9: xor r11, r8
    r11 = t71;

    // 0x1811af8ac: imul r11, rsi
    r11 = t72;

    // 0x1811af8b0: mov esi, ebx
    rsi = t64;

    // 0x1811af8b2: and esi, r9d
    rsi = t73;

    // 0x1811af8b5: xor r11, r10
    r11 = t74;

    // 0x1811af8c7: sete dil
    rdi = t75;

    // 0x1811af8cb: mov ebx, edi
    rbx = t76;

    // 0x1811af8da: mov r11, rdx
    r11 = v9978;

    // 0x1811af8dd: xor r11, r8
    r11 = t77;

    // 0x1811af8e0: imul r11, r8
    r11 = t78;

    // 0x1811af8e4: mov rdi, r11
    rdi = v10337;

    // 0x1811af8e9: shr rdi, cl
    rdi = t79;

    // 0x1811af8ec: mov r14, r11
    r14 = v10337;

    // 0x1811af8ef: shr r14, 0x20
    r14 = t80;

    // 0x1811af8f3: mov ecx, edi
    rcx = t81;

    // 0x1811af8f5: shr r14, cl
    r14 = t82;

    // 0x1811af8f8: xor r14, r11
    r14 = t83;

    // 0x1811af8fb: imul r14, r8
    r14 = t84;

    // 0x1811af8ff: xor r14, r10
    r14 = t85;

    // 0x1811af914: sete dil
    rdi = t86;

    // 0x1811af91b: mov ecx, ebx
    rcx = t76;

    // 0x1811af91d: and ecx, edi
    rcx = t87;

    // 0x1811af91f: mov r11, rcx
    r11 = v10413;

    // 0x1811af92c: xor rdx, r8
    rdx = t88;

    // 0x1811af92f: imul rdx, r8
    rdx = t89;

    // 0x1811af933: mov rdi, rdx
    rdi = v10431;

    // 0x1811af938: shr rdi, cl
    rdi = t90;

    // 0x1811af93b: and r11d, esi
    r11 = t91;

    // 0x1811af942: mov rax, rdx
    rax = v10431;

    // 0x1811af945: shr rax, 0x20
    rax = t92;

    // 0x1811af949: mov ecx, edi
    rcx = t93;

    // 0x1811af94b: shr rax, cl
    rax = t94;

    // 0x1811af94e: xor rax, rdx
    rax = t95;

    // 0x1811af951: imul rax, r8
    rax = t96;

    // 0x1811af955: xor rax, r10
    rax = t97;

    // 0x1811af95f: add r12, r15
    r12 = v10184;

    // 0x1811af962: sub rax, r12
    rax = t98;

    // 0x1811af96f: add rsi, rax
    rsi = t99;

    // 0x1811af972: imul rsi, r11
    rsi = t100;

    // 0x1811af980: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2803;

    // 0x1811af9a9: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3669;

    // 0x1811af9ad: mov r11, rbx
    r11 = v10582;

    // 0x1811af9b0: xor r11, r8
    r11 = t101;

    // 0x1811af9b3: imul r11, r8
    r11 = t102;

    // 0x1811af9b9: mov r9, rdi
    r9 = v10545;

    // 0x1811af9c0: mov rdi, r11
    rdi = v10593;

    // 0x1811af9c5: shr rdi, cl
    rdi = t103;

    // 0x1811af9c8: mov r10, r11
    r10 = v10593;

    // 0x1811af9cb: shr r10, 0x20
    r10 = t104;

    // 0x1811af9cf: mov ecx, edi
    rcx = t105;

    // 0x1811af9d1: shr r10, cl
    r10 = t106;

    // 0x1811af9de: mov r14, rbx
    r14 = v10582;

    // 0x1811af9e1: xor r14, r13
    r14 = t107;

    // 0x1811af9e4: imul r14, r13
    r14 = t108;

    // 0x1811af9e8: mov rdi, r14
    rdi = v10657;

    // 0x1811af9ed: shr rdi, cl
    rdi = t109;

    // 0x1811af9f0: mov r15, r14
    r15 = v10657;

    // 0x1811af9f3: shr r15, 0x20
    r15 = t110;

    // 0x1811af9f7: mov ecx, edi
    rcx = t111;

    // 0x1811af9f9: shr r15, cl
    r15 = t112;

    // 0x1811afa07: add rsi, r12
    rsi = t113;

    // 0x1811afa0a: xor r10, r11
    r10 = t114;

    // 0x1811afa0d: imul r10, r8
    r10 = t115;

    // 0x1811afa11: xor r15, r14
    r15 = t116;

    // 0x1811afa1e: sub r8, rsi
    r8 = t117;

    // 0x1811afa21: imul r8, rcx
    r8 = v10737;

    // 0x1811afa25: mov r12, rcx
    r12 = v10707;

    // 0x1811afa28: imul r15, r13
    r15 = t118;

    // 0x1811afa2c: xor r15, r10
    r15 = t119;

    // 0x1811afa3e: sete dil
    rdi = t120;

    // 0x1811afa42: mov r15d, edi
    r15 = t121;

    // 0x1811afa55: mov r11, rbx
    r11 = v10582;

    // 0x1811afa58: xor r11, r9
    r11 = t122;

    // 0x1811afa5b: imul r11, r9
    r11 = t123;

    // 0x1811afa5f: mov rdi, r11
    rdi = v10802;

    // 0x1811afa64: shr rdi, cl
    rdi = t124;

    // 0x1811afa67: mov r14, r11
    r14 = v10802;

    // 0x1811afa6a: shr r14, 0x20
    r14 = t125;

    // 0x1811afa6e: mov ecx, edi
    rcx = t126;

    // 0x1811afa70: shr r14, cl
    r14 = t127;

    // 0x1811afa73: xor r14, r11
    r14 = t128;

    // 0x1811afa76: imul r14, r9
    r14 = t129;

    // 0x1811afa7a: mov r9d, r15d
    r9 = t121;

    // 0x1811afa7d: and r9d, edx
    r9 = t130;

    // 0x1811afa80: xor r14, r10
    r14 = t131;

    // 0x1811afa92: sete dil
    rdi = t132;

    // 0x1811afa96: mov r13d, edi
    r13 = t133;

    // 0x1811afaa9: mov r14, rbx
    r14 = v10582;

    // 0x1811afaac: xor r14, r11
    r14 = t134;

    // 0x1811afaaf: imul r14, r11
    r14 = t135;

    // 0x1811afab3: mov rdi, r14
    rdi = v10904;

    // 0x1811afab8: shr rdi, cl
    rdi = t136;

    // 0x1811afabb: mov r15, r14
    r15 = v10904;

    // 0x1811afabe: shr r15, 0x20
    r15 = t137;

    // 0x1811afac2: mov ecx, edi
    rcx = t138;

    // 0x1811afac4: shr r15, cl
    r15 = t139;

    // 0x1811afac7: xor r15, r14
    r15 = t140;

    // 0x1811afaca: imul r15, r11
    r15 = t141;

    // 0x1811aface: xor r15, r10
    r15 = t142;

    // 0x1811afae0: sete dil
    rdi = t143;

    // 0x1811afae4: mov r11d, edi
    r11 = t144;

    // 0x1811afaf7: xor rbx, rdx
    rbx = t145;

    // 0x1811afafa: imul rbx, rdx
    rbx = t146;

    // 0x1811afafe: mov rdi, rbx
    rdi = v10994;

    // 0x1811afb03: shr rdi, cl
    rdi = t147;

    // 0x1811afb06: mov r15, rbx
    r15 = v10994;

    // 0x1811afb09: mov r14, rbx
    r14 = v10994;

    // 0x1811afb0c: shr r15, 0x20
    r15 = t148;

    // 0x1811afb10: mov ecx, edi
    rcx = t149;

    // 0x1811afb12: shr r15, cl
    r15 = t150;

    // 0x1811afb15: mov eax, r13d
    rax = t133;

    // 0x1811afb18: and eax, r11d
    rax = t151;

    // 0x1811afb1b: and eax, r9d
    rax = t152;

    // 0x1811afb1e: mov rbx, rax
    rbx = v11041;

    // 0x1811afb21: xor r15, r14
    r15 = t153;

    // 0x1811afb24: imul r15, rdx
    r15 = t154;

    // 0x1811afb28: xor r15, r10
    r15 = t155;

    // 0x1811afb32: mov rdi, r15
    rdi = v11061;

    // 0x1811afb35: sub rdi, rsi
    rdi = t156;

    // 0x1811afb38: sub rdi, r8
    rdi = t157;

    // 0x1811afb45: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2799;

    // 0x1811afb4c: mov r10, rdx
    r10 = v11099;

    // 0x1811afb4f: xor r10, r9
    r10 = t158;

    // 0x1811afb52: imul r10, r9
    r10 = t159;

    // 0x1811afb56: mov rax, r10
    rax = v11110;

    // 0x1811afb59: mov cl, byte ptr [rbp - 0x1a0]
    rcx = t160;

    // 0x1811afb5f: shr rax, cl
    rax = t161;

    // 0x1811afb6c: add r11, rdi
    r11 = t162;

    // 0x1811afb6f: mov r15, r10
    r15 = v11110;

    // 0x1811afb72: shr r15, 0x20
    r15 = t163;

    // 0x1811afb76: mov ecx, eax
    rcx = t164;

    // 0x1811afb78: shr r15, cl
    r15 = t165;

    // 0x1811afb7b: xor r15, r10
    r15 = t166;

    // 0x1811afb7e: imul r15, r9
    r15 = t167;

    // 0x1811afb82: xor r15, qword ptr [rbp - 0xb0]
    r15 = t168;

    // 0x1811afb90: imul r11, rbx
    r11 = t169;

    // 0x1811afb94: mov r14, rbx
    r14 = v11048;

    // 0x1811afb97: lea rdi, [r8 + r11]
    rdi = t170;

    // 0x1811afb9b: add rdi, rsi
    rdi = t171;

    // 0x1811afb9e: mov rax, r15
    rax = v11165;

    // 0x1811afba1: sub rax, rsi
    rax = t172;

    // 0x1811afba4: sub rax, r8
    rax = t173;

    // 0x1811afba7: sub rax, r11
    rax = t174;

    // 0x1811afbaa: mov r15, qword ptr [rbp - 0x28]
    r15 = v2803;

    // 0x1811afbd0: sub rcx, rdi
    rcx = t175;

    // 0x1811afbd7: mov r10, rsi
    r10 = v11247;

    // 0x1811afbda: sub rax, rcx
    rax = v11217;

    // 0x1811afbe7: add rsi, rax
    rsi = t176;

    // 0x1811afbea: add rdi, qword ptr [rbp - 0x2a8]
    rdi = t177;

    // 0x1811afbf1: add rdi, rcx
    rdi = v11288;

    // 0x1811afbf4: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v3375;

    // 0x1811afc09: add rdi, rax
    rdi = t178;

    // 0x1811afc0c: add rdi, rsi
    rdi = v11312;

    // 0x1811afc1d: imul rax, qword ptr [rbp - 0x2b8]
    rax = v11339;

    // 0x1811afc38: mov bl, byte ptr [rbp - 1]
    rbx = t179;

    // 0x1811afc3b: or bl, al
    rbx = t180;

    // 0x1811afc4d: mov r9, rdx
    r9 = v11099;

    // 0x1811afc50: imul rsi, rdx
    rsi = t181;

    // 0x1811afc54: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3587;

    // 0x1811afc5b: imul rcx, rdi
    rcx = v11381;

    // 0x1811afc66: sub r9, rdi
    r9 = t182;

    // 0x1811afc6f: mov rcx, rax
    rcx = v11408;

    // 0x1811afc72: mov r13, qword ptr [rbp - 0x18]
    r13 = v10447;

    // 0x1811afc76: or rcx, r13
    rcx = v11417;

    // 0x1811afc7c: and edx, ecx
    rdx = t183;

    // 0x1811afc7e: and edx, 1
    rdx = t184;

    // 0x1811afc81: or edx, r14d
    rdx = t185;

    // 0x1811afc84: imul rdx, r9
    rdx = t186;

    // 0x1811afc88: sub rsi, rdi
    rsi = t187;

    // 0x1811afc8b: add rdi, rdx
    rdi = t188;

    // 0x1811afc8e: sub rsi, rdx
    rsi = t189;

    // 0x1811afc91: sub r9, rdx
    r9 = t190;

    // 0x1811afc98: add rdi, rsi
    rdi = v11464;

    // 0x1811afc9b: sub r9, rsi
    r9 = v11480;

    // 0x1811afca2: add r9, rdi
    r9 = v11492;

    // 0x1811afcc3: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3617;

    // 0x1811afcca: imul rsi, rdx
    rsi = t191;

    // 0x1811afcce: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3656;

    // 0x1811afcd2: lea r8, [rbx + rdi]
    r8 = t192;

    // 0x1811afcd6: sub rdx, r8
    rdx = t193;

    // 0x1811afce3: add rdx, r9
    rdx = t194;

    // 0x1811afce9: imul rcx, rdx
    rcx = t195;

    // 0x1811afced: add rsi, r9
    rsi = t196;

    // 0x1811afcf0: sub r9, rcx
    r9 = t197;

    // 0x1811afcfa: imul r9, r12
    r9 = v11590;

    // 0x1811afcfe: sub rsi, rbx
    rsi = t198;

    // 0x1811afd01: sub rsi, rcx
    rsi = t199;

    // 0x1811afd04: add rcx, r9
    rcx = t200;

    // 0x1811afd07: sub rsi, r9
    rsi = t201;

    // 0x1811afd0a: sub rdx, rcx
    rdx = t202;

    // 0x1811afd0d: add rcx, r8
    rcx = t203;

    // 0x1811afd10: mov rdi, rdx
    rdi = v11645;

    // 0x1811afd1a: imul rdi, r14
    rdi = t204;

    // 0x1811afd1e: sub rsi, rdi
    rsi = t205;

    // 0x1811afd21: sub rdx, rdi
    rdx = t206;

    // 0x1811afd24: add rcx, rdi
    rcx = t207;

    // 0x1811afd32: sub rdx, rsi
    rdx = v11686;

    // 0x1811afd35: add rcx, rsi
    rcx = v11694;

    // 0x1811afd42: add rsi, rcx
    rsi = t208;

    // 0x1811afd49: add rsi, rdx
    rsi = v11735;

    // 0x1811afd77: imul rcx, rbx
    rcx = t209;

    // 0x1811afd7b: add rdx, rbx
    rdx = t210;

    // 0x1811afd7e: or rax, r12
    rax = v10749;

    // 0x1811afd81: or rax, r14
    rax = t211;

    // 0x1811afd84: or rax, r13
    rax = t212;

    // 0x1811afd87: imul rax, rsi
    rax = t213;

    // 0x1811afd8b: sub rsi, rax
    rsi = t214;

    // 0x1811afd8e: add rdx, rax
    rdx = t215;

    // 0x1811afd91: add rcx, rsi
    rcx = t216;

    // 0x1811afd98: sub rsi, rcx
    rsi = v11824;

    // 0x1811afd9b: add rdx, rcx
    rdx = v11832;

    // 0x1811afd9e: mov rax, qword ptr [rbp - 0x2b0]
    rax = v6719;

    // 0x1811afdbb: mov r8, rax
    r8 = v11885;

    // 0x1811afdbe: mov r10, rax
    r10 = v11885;

    // 0x1811afdc8: mov rax, r8
    rax = v11900;

    // 0x1811afddf: add r9, rdx
    r9 = t217;

    // 0x1811afde2: mov rdx, r8
    rdx = v11900;

    // 0x1811afdf2: add r9, rsi
    r9 = v11919;

    // 0x1811afe09: mov r8, r10
    r8 = v11891;

    // 0x1811afe13: mov rax, r8
    rax = v11986;

    // 0x1811afe20: mov rdi, r8
    rdi = v11986;

    // 0x1811afe40: mov r9, r10
    r9 = v11891;

    // 0x1811afe51: mov rax, r9
    rax = v12063;

    // 0x1811afe67: mov rdi, r9
    rdi = v12063;

    // 0x1811afe73: xor rdi, r9
    rdi = v12063;

    // 0x1811afe87: mov r9, r10
    r9 = v11891;

    // 0x1811afe91: mov rax, r9
    rax = v12134;

    // 0x1811afeaa: mov rsi, r9
    rsi = v12134;

    // 0x1811afeb6: xor rsi, r9
    rsi = v12134;

    // 0x1811afeec: mov r9, rsi
    r9 = v12236;

    // 0x1811afef6: mov rax, r9
    rax = v12249;

    // 0x1811afeff: mov rdi, r9
    rdi = v12249;

    // 0x1811aff18: mov r10, rsi
    r10 = v12236;

    // 0x1811aff22: mov rax, r10
    rax = v12300;

    // 0x1811aff2f: mov r8, r10
    r8 = v12300;

    // 0x1811aff38: shr r8, cl
    r8 = v12321;

    // 0x1811aff4f: mov r10, rsi
    r10 = v12236;

    // 0x1811aff59: mov rax, r10
    rax = v12366;

    // 0x1811aff6f: mov r14, r10
    r14 = v12366;

    // 0x1811aff7b: xor r14, r10
    r14 = v12366;

    // 0x1811affa3: mov rax, rsi
    rax = v12444;

    // 0x1811affaf: mov r10, rsi
    r10 = v12444;

    // 0x1811affb8: shr r10, cl
    r10 = v12468;

    // 0x1811affdd: mov rax, qword ptr [rbp - 0x2c0]
    rax = v5033;

    // 0x1811afffa: mov r10, rax
    r10 = v12552;

    // 0x1811afffd: mov r14, rax
    r14 = v12552;

    // 0x1811b0007: mov rax, r10
    rax = v12567;

    // 0x1811b0010: mov rsi, r10
    rsi = v12567;

    // 0x1811b0026: mov r11, r14
    r11 = v12558;

    // 0x1811b0030: mov rax, r11
    rax = v12611;

    // 0x1811b0041: mov rdx, r11
    rdx = v12611;

    // 0x1811b004d: xor rsi, r10
    rsi = v12567;

    // 0x1811b0068: mov r8, r14
    r8 = v12558;

    // 0x1811b0072: mov rax, r8
    rax = v12701;

    // 0x1811b0082: mov r9, r8
    r9 = v12701;

    // 0x1811b009b: xor r9, r8
    r9 = v12701;

    // 0x1811b00bc: mov r8, r14
    r8 = v12558;

    // 0x1811b00c6: mov rax, r8
    rax = v12792;

    // 0x1811b00d2: mov r9, r8
    r9 = v12792;

    // 0x1811b00de: xor r9, r8
    r9 = v12792;

    // 0x1811b00fe: mov rax, qword ptr [rbp - 0x230]
    rax = v6421;

    // 0x1811b0118: mov r9, rdx
    r9 = v12892;

    // 0x1811b0122: mov rax, r9
    rax = v12905;

    // 0x1811b0132: mov rsi, r9
    rsi = v12905;

    // 0x1811b0143: xor rsi, r9
    rsi = v12905;

    // 0x1811b0150: mov r9, rdx
    r9 = v12892;

    // 0x1811b015a: mov rax, r9
    rax = v12980;

    // 0x1811b0167: mov r8, r9
    r8 = v12980;

    // 0x1811b0187: mov r9, rdx
    r9 = v12892;

    // 0x1811b0191: mov rax, r9
    rax = v13046;

    // 0x1811b01a7: mov r8, r9
    r8 = v13046;

    // 0x1811b01db: mov rax, rdx
    rax = v13124;

    // 0x1811b01e7: mov r9, rdx
    r9 = v13124;

    // 0x1811b021d: mov rdx, qword ptr [rbp - 0x270]
    rdx = v3961;

    // 0x1811b0237: mov r8, rdx
    r8 = v13227;

    // 0x1811b023a: xor r8, rdi
    r8 = v13234;

    // 0x1811b0241: mov rax, r8
    rax = v13245;

    // 0x1811b024c: mov rsi, r8
    rsi = v13245;

    // 0x1811b0262: mov r10, rdx
    r10 = v13227;

    // 0x1811b0265: xor r10, r9
    r10 = v13286;

    // 0x1811b026c: mov rax, r10
    rax = v13297;

    // 0x1811b0275: xor rsi, r8
    rsi = v13245;

    // 0x1811b027c: mov r8, r10
    r8 = v13297;

    // 0x1811b0285: shr r8, cl
    r8 = v13325;

    // 0x1811b029c: mov r10, rdx
    r10 = v13227;

    // 0x1811b029f: xor r10, r9
    r10 = v13359;

    // 0x1811b02a6: mov rax, r10
    rax = v13370;

    // 0x1811b02bc: mov r8, r10
    r8 = v13370;

    // 0x1811b02c8: xor r8, r10
    r8 = v13370;

    // 0x1811b02dc: xor rdx, r9
    rdx = v13430;

    // 0x1811b02e3: mov rax, rdx
    rax = v13439;

    // 0x1811b02fc: mov rdi, rdx
    rdi = v13439;

    // 0x1811b032a: mov rdx, qword ptr [rbp - 0x278]
    rdx = v4079;

    // 0x1811b0344: mov r9, rdx
    r9 = v13541;

    // 0x1811b0347: xor r9, r8
    r9 = v13550;

    // 0x1811b034e: mov rax, r9
    rax = v13561;

    // 0x1811b035b: mov rdi, r9
    rdi = v13561;

    // 0x1811b0371: mov r11, rdx
    r11 = v13541;

    // 0x1811b0374: xor r11, r10
    r11 = v13601;

    // 0x1811b037b: mov rax, r11
    rax = v13612;

    // 0x1811b0384: or rbx, rsi
    rbx = v13576;

    // 0x1811b0387: xor rdi, r9
    rdi = v13561;

    // 0x1811b038a: mov rsi, r11
    rsi = v13612;

    // 0x1811b03ab: mov r11, rdx
    r11 = v13541;

    // 0x1811b03ae: xor r11, r10
    r11 = v13674;

    // 0x1811b03b5: mov rax, r11
    rax = v13685;

    // 0x1811b03c1: mov r9, r11
    r9 = v13685;

    // 0x1811b03ee: xor rdx, rdi
    rdx = v13752;

    // 0x1811b03f5: mov rax, rdx
    rax = v13761;

    // 0x1811b040b: mov r9, rdx
    r9 = v13761;

    // 0x1811b043c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3930;

    // 0x1811b0450: mov r9, r14
    r9 = v13863;

    // 0x1811b0453: xor r9, rdi
    r9 = v13870;

    // 0x1811b045a: mov rax, r9
    rax = v13881;

    // 0x1811b0467: mov rdx, r9
    rdx = v13881;

    // 0x1811b047d: mov r11, r14
    r11 = v13863;

    // 0x1811b0480: xor r11, r8
    r11 = v13921;

    // 0x1811b0487: mov rax, r11
    rax = v13932;

    // 0x1811b049d: or rbx, rsi
    rbx = v13896;

    // 0x1811b04a0: mov r10, r11
    r10 = v13932;

    // 0x1811b04b3: xor r10, r11
    r10 = v13932;

    // 0x1811b04c0: mov r11, r14
    r11 = v13863;

    // 0x1811b04c3: xor r11, r9
    r11 = v13999;

    // 0x1811b04ca: mov rax, r11
    rax = v14010;

    // 0x1811b04da: mov rsi, r11
    rsi = v14010;

    // 0x1811b0504: mov r10, r14
    r10 = v13863;

    // 0x1811b0507: xor r10, r8
    r10 = v14074;

    // 0x1811b050e: mov rax, r10
    rax = v14085;

    // 0x1811b051a: mov r9, r10
    r9 = v14085;

    // 0x1811b0536: xor r9, r10
    r9 = v14085;

    // 0x1811b0561: mov r11, qword ptr [rbp - 0x218]
    r11 = v4156;

    // 0x1811b0568: mov r9, r11
    r9 = v14194;

    // 0x1811b056b: xor r9, rdi
    r9 = v14192;

    // 0x1811b0572: mov rax, r9
    rax = v14205;

    // 0x1811b057f: mov rsi, r9
    rsi = v14205;

    // 0x1811b0595: mov r10, r11
    r10 = v14194;

    // 0x1811b0598: xor r10, r8
    r10 = v14245;

    // 0x1811b059f: mov rax, r10
    rax = v14256;

    // 0x1811b05b5: or rbx, rdx
    rbx = v14220;

    // 0x1811b05b8: mov r14, rbx
    r14 = v14280;

    // 0x1811b05bb: mov rdx, r10
    rdx = v14256;

    // 0x1811b05c7: xor rsi, r9
    rsi = v14205;

    // 0x1811b05ce: xor rdx, r10
    rdx = v14256;

    // 0x1811b05db: mov r9, r11
    r9 = v14194;

    // 0x1811b05de: xor r9, rdi
    r9 = v14325;

    // 0x1811b05e5: mov rax, r9
    rax = v14336;

    // 0x1811b05f5: mov r8, r9
    r8 = v14336;

    // 0x1811b060e: xor r8, r9
    r8 = v14336;

    // 0x1811b062f: mov r8, r11
    r8 = v14194;

    // 0x1811b0632: xor r8, rsi
    r8 = v14416;

    // 0x1811b0639: mov rax, r8
    rax = v14427;

    // 0x1811b0645: mov r9, r8
    r9 = v14427;

    // 0x1811b0651: xor r9, r8
    r9 = v14427;

    // 0x1811b0677: mov rdx, qword ptr [rbp - 0x280]
    rdx = v3600;

    // 0x1811b0690: mov r9, rdx
    r9 = v14529;

    // 0x1811b0693: xor r9, r8
    r9 = v14536;

    // 0x1811b069a: mov rax, r9
    rax = v14547;

    // 0x1811b06b0: mov rdi, r9
    rdi = v14547;

    // 0x1811b06c6: mov r11, rdx
    r11 = v14529;

    // 0x1811b06c9: xor r11, r10
    r11 = v14589;

    // 0x1811b06d0: mov rax, r11
    rax = v14600;

    // 0x1811b06d9: or r14, rsi
    r14 = v14518;

    // 0x1811b06e3: xor rdi, r9
    rdi = v14547;

    // 0x1811b06e6: mov rsi, r11
    rsi = v14600;

    // 0x1811b0707: mov r11, rdx
    r11 = v14529;

    // 0x1811b070a: xor r11, r10
    r11 = v14673;

    // 0x1811b0711: mov rax, r11
    rax = v14684;

    // 0x1811b071d: mov r9, r11
    r9 = v14684;

    // 0x1811b0736: xor r9, r11
    r9 = v14684;

    // 0x1811b074a: xor rdx, rdi
    rdx = v14751;

    // 0x1811b0751: mov rax, rdx
    rax = v14760;

    // 0x1811b0767: mov r9, rdx
    r9 = v14760;

    // 0x1811b0797: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4011;

    // 0x1811b07b1: mov r8, rdx
    r8 = v14854;

    // 0x1811b07b4: xor r8, rdi
    r8 = v14863;

    // 0x1811b07bb: mov rax, r8
    rax = v14874;

    // 0x1811b07c4: mov rsi, r8
    rsi = v14874;

    // 0x1811b07da: mov r10, rdx
    r10 = v14854;

    // 0x1811b07dd: xor r10, r9
    r10 = v14907;

    // 0x1811b07e4: mov rax, r10
    rax = v14918;

    // 0x1811b07ed: xor rsi, r8
    rsi = v14874;

    // 0x1811b07f4: mov r8, r10
    r8 = v14918;

    // 0x1811b0800: xor r8, r10
    r8 = v14918;

    // 0x1811b0814: mov r10, rdx
    r10 = v14854;

    // 0x1811b0817: xor r10, r9
    r10 = v14980;

    // 0x1811b081e: mov rax, r10
    rax = v14991;

    // 0x1811b0834: mov r8, r10
    r8 = v14991;

    // 0x1811b0840: xor r8, r10
    r8 = v14991;

    // 0x1811b0854: xor rdx, r9
    rdx = v15051;

    // 0x1811b085b: mov rax, rdx
    rax = v15060;

    // 0x1811b0874: mov rdi, rdx
    rdi = v15060;

    // 0x1811b08a3: mov rdx, qword ptr [rbp - 0x288]
    rdx = v4113;

    // 0x1811b08b7: mov r9, rdx
    r9 = v15162;

    // 0x1811b08ba: xor r9, r8
    r9 = v15169;

    // 0x1811b08c1: mov rax, r9
    rax = v15180;

    // 0x1811b08cf: mov rsi, r9
    rsi = v15180;

    // 0x1811b08f3: mov rdi, rdx
    rdi = v15162;

    // 0x1811b08f6: xor rdi, r9
    rdi = v15251;

    // 0x1811b08fd: mov rax, rdi
    rax = v15262;

    // 0x1811b090a: mov r8, rdi
    r8 = v15262;

    // 0x1811b0916: xor r8, rdi
    r8 = v15262;

    // 0x1811b092a: mov r9, rdx
    r9 = v15162;

    // 0x1811b092d: xor r9, rdi
    r9 = v15317;

    // 0x1811b0934: mov rax, r9
    rax = v15328;

    // 0x1811b094a: mov r11, r9
    r11 = v15328;

    // 0x1811b0977: xor rdx, rdi
    rdx = v15397;

    // 0x1811b097e: mov rax, rdx
    rax = v15406;

    // 0x1811b098a: mov r9, rdx
    r9 = v15406;

    // 0x1811b0996: xor r9, rdx
    r9 = v15406;

    // 0x1811b09b5: mov r14, rcx
    r14 = v15487;

    // 0x1811b09d5: mov r9, rdx
    r9 = v15519;

    // 0x1811b09df: mov rax, r9
    rax = v15532;

    // 0x1811b09e8: mov rsi, r9
    rsi = v15532;

    // 0x1811b09fe: mov r11, rdx
    r11 = v15519;

    // 0x1811b0a08: mov rax, r11
    rax = v15576;

    // 0x1811b0a18: mov r9, r11
    r9 = v15576;

    // 0x1811b0a24: xor r9, r11
    r9 = v15576;

    // 0x1811b0a38: mov r11, rdx
    r11 = v15519;

    // 0x1811b0a42: mov rax, r11
    rax = v15649;

    // 0x1811b0a58: mov r9, r11
    r9 = v15649;

    // 0x1811b0a64: xor r9, r11
    r9 = v15649;

    // 0x1811b0a7f: mov rax, rdx
    rax = v15718;

    // 0x1811b0a98: mov r8, rdx
    r8 = v15718;

    // 0x1811b0aa4: xor r8, rdx
    r8 = v15718;

    // 0x1811b0ace: or r14, r15
    r14 = v15803;

    // 0x1811b0ae1: mov rdi, qword ptr [rbp - 0x210]
    rdi = v7304;

    // 0x1811b0ae8: mov rsi, rdi
    rsi = v15839;

    // 0x1811b0af2: mov rax, rsi
    rax = v15850;

    // 0x1811b0afe: mov r8, rsi
    r8 = v15850;

    // 0x1811b0b14: mov r11, rdi
    r11 = v15839;

    // 0x1811b0b17: mov r12, rdi
    r12 = v15839;

    // 0x1811b0b21: mov rax, r11
    rax = v15898;

    // 0x1811b0b2d: xor r8, rsi
    r8 = v15850;

    // 0x1811b0b30: mov rsi, r11
    rsi = v15898;

    // 0x1811b0b40: xor rsi, r11
    rsi = v15898;

    // 0x1811b0b51: mov r15, r12
    r15 = v15889;

    // 0x1811b0b5b: mov rax, r15
    rax = v15966;

    // 0x1811b0b66: mov r9, r15
    r9 = v15966;

    // 0x1811b0b7f: xor r9, r15
    r9 = v15966;

    // 0x1811b0b90: mov r11, r12
    r11 = v15889;

    // 0x1811b0b9a: mov rax, r11
    rax = v16037;

    // 0x1811b0ba5: mov r15, r11
    r15 = v16037;

    // 0x1811b0bc1: xor r15, r11
    r15 = v16037;

    // 0x1811b0be4: mov rax, qword ptr [rbp - 0x240]
    rax = v5276;

    // 0x1811b0c01: mov r15, rsi
    r15 = v16161;

    // 0x1811b0c0b: mov rax, r15
    rax = v16174;

    // 0x1811b0c13: mov r8, r15
    r8 = v16174;

    // 0x1811b0c29: mov r13, rsi
    r13 = v16161;

    // 0x1811b0c33: mov rax, r13
    rax = v16218;

    // 0x1811b0c45: mov rdx, r13
    rdx = v16218;

    // 0x1811b0c65: mov r13, rsi
    r13 = v16161;

    // 0x1811b0c6f: mov rax, r13
    rax = v16297;

    // 0x1811b0c7e: mov r10, r13
    r10 = v16297;

    // 0x1811b0c97: xor r10, r13
    r10 = v16297;

    // 0x1811b0caf: mov rax, rsi
    rax = v16370;

    // 0x1811b0cba: mov r15, rsi
    r15 = v16370;

    // 0x1811b0cd6: xor r15, rsi
    r15 = v16370;

    // 0x1811b0d1b: mov r8, rax
    r8 = v16502;

    // 0x1811b0d1e: mov r9, rax
    r9 = v16502;

    // 0x1811b0d28: mov rax, r8
    rax = v16517;

    // 0x1811b0d32: mov rdx, r8
    rdx = v16517;

    // 0x1811b0d48: mov r11, r9
    r11 = v16508;

    // 0x1811b0d52: mov rax, r11
    rax = v16569;

    // 0x1811b0d61: mov r8, r11
    r8 = v16569;

    // 0x1811b0d6d: xor r8, r11
    r8 = v16569;

    // 0x1811b0d81: mov r11, r9
    r11 = v16508;

    // 0x1811b0d92: mov rax, r11
    rax = v16653;

    // 0x1811b0da7: mov r8, r11
    r8 = v16653;

    // 0x1811b0dc7: mov r11, r9
    r11 = v16508;

    // 0x1811b0dd1: mov rax, r11
    rax = v16724;

    // 0x1811b0de6: mov r8, r11
    r8 = v16724;

    // 0x1811b0df5: xor r8, r11
    r8 = v16724;

    // 0x1811b0e15: mov rax, qword ptr [rbp - 0x248]
    rax = v5465;

    // 0x1811b0e3c: mov r11, rdx
    r11 = v16849;

    // 0x1811b0e3f: xor r11, r10
    r11 = v16851;

    // 0x1811b0e46: mov rax, r11
    rax = v16862;

    // 0x1811b0e50: mov r8, r11
    r8 = v16862;

    // 0x1811b0e66: mov r12, rdx
    r12 = v16849;

    // 0x1811b0e69: xor r12, r15
    r12 = v16903;

    // 0x1811b0e70: mov rax, r12
    rax = v16914;

    // 0x1811b0e78: xor r8, r11
    r8 = v16862;

    // 0x1811b0e7f: mov rsi, r12
    rsi = v16914;

    // 0x1811b0e9f: mov r15, rdx
    r15 = v16849;

    // 0x1811b0ea2: xor r15, r11
    r15 = v16976;

    // 0x1811b0ea9: mov rax, r15
    rax = v16987;

    // 0x1811b0ebe: mov r8, r15
    r8 = v16987;

    // 0x1811b0eca: xor r8, r15
    r8 = v16987;

    // 0x1811b0ede: xor rdx, r11
    rdx = v17047;

    // 0x1811b0ee5: mov rax, rdx
    rax = v17056;

    // 0x1811b0efd: mov r8, rdx
    r8 = v17056;

    // 0x1811b0f45: mov r11, rdx
    r11 = v17165;

    // 0x1811b0f48: xor r11, r10
    r11 = v17167;

    // 0x1811b0f4f: mov rax, r11
    rax = v17178;

    // 0x1811b0f59: mov r8, r11
    r8 = v17178;

    // 0x1811b0f69: or rbx, rsi
    rbx = v17219;

    // 0x1811b0f79: mov r15, rdx
    r15 = v17165;

    // 0x1811b0f7c: xor r15, r11
    r15 = v17240;

    // 0x1811b0f83: mov rax, r15
    rax = v17251;

    // 0x1811b0f8f: mov rsi, r15
    rsi = v17251;

    // 0x1811b0f9b: xor rsi, r15
    rsi = v17251;

    // 0x1811b0faf: mov r11, rdx
    r11 = v17165;

    // 0x1811b0fb2: xor r11, r10
    r11 = v17306;

    // 0x1811b0fb9: mov rax, r11
    rax = v17317;

    // 0x1811b0fce: mov r12, r11
    r12 = v17317;

    // 0x1811b0ffb: xor rdx, r10
    rdx = v17386;

    // 0x1811b1002: mov rax, rdx
    rax = v17395;

    // 0x1811b100d: mov r11, rdx
    r11 = v17395;

    // 0x1811b1019: xor r11, rdx
    r11 = v17395;

    // 0x1811b1039: mov rax, qword ptr [rbp - 0x228]
    rax = v8191;

    // 0x1811b1056: mov r11, rdx
    r11 = v17495;

    // 0x1811b1059: xor r11, r10
    r11 = v17497;

    // 0x1811b1060: mov rax, r11
    rax = v17508;

    // 0x1811b106e: mov r8, r11
    r8 = v17508;

    // 0x1811b1087: or rbx, rsi
    rbx = v17531;

    // 0x1811b1097: mov r15, rdx
    r15 = v17495;

    // 0x1811b109a: xor r15, r11
    r15 = v17579;

    // 0x1811b10a1: mov rax, r15
    rax = v17590;

    // 0x1811b10ad: mov rsi, r15
    rsi = v17590;

    // 0x1811b10b9: xor rsi, r15
    rsi = v17590;

    // 0x1811b10cd: mov r11, rdx
    r11 = v17495;

    // 0x1811b10d0: xor r11, r10
    r11 = v17645;

    // 0x1811b10d7: mov rax, r11
    rax = v17656;

    // 0x1811b10ec: mov r12, r11
    r12 = v17656;

    // 0x1811b10f8: xor r12, r11
    r12 = v17656;

    // 0x1811b1119: xor rdx, r10
    rdx = v17725;

    // 0x1811b1120: mov rax, rdx
    rax = v17734;

    // 0x1811b112b: mov r11, rdx
    r11 = v17734;

    // 0x1811b1157: mov rax, qword ptr [rbp - 0x238]
    rax = v8032;

    // 0x1811b1174: mov r11, rdx
    r11 = v17834;

    // 0x1811b1177: xor r11, r10
    r11 = v17836;

    // 0x1811b117e: mov rax, r11
    rax = v17847;

    // 0x1811b118c: mov r8, r11
    r8 = v17847;

    // 0x1811b11a5: or rbx, rsi
    rbx = v17870;

    // 0x1811b11b5: mov r15, rdx
    r15 = v17834;

    // 0x1811b11b8: xor r15, r11
    r15 = v17918;

    // 0x1811b11bf: mov rax, r15
    rax = v17929;

    // 0x1811b11cb: mov rsi, r15
    rsi = v17929;

    // 0x1811b11eb: mov r11, rdx
    r11 = v17834;

    // 0x1811b11ee: xor r11, r10
    r11 = v17984;

    // 0x1811b11f5: mov rax, r11
    rax = v17995;

    // 0x1811b120a: mov r12, r11
    r12 = v17995;

    // 0x1811b1216: xor r12, r11
    r12 = v17995;

    // 0x1811b1237: xor rdx, r10
    rdx = v18064;

    // 0x1811b123e: mov rax, rdx
    rax = v18073;

    // 0x1811b1249: mov r11, rdx
    r11 = v18073;

    // 0x1811b1275: mov rax, qword ptr [rbp - 0x260]
    rax = v6593;

    // 0x1811b1292: mov r11, rdx
    r11 = v18173;

    // 0x1811b1295: xor r11, r10
    r11 = v18175;

    // 0x1811b129c: mov rax, r11
    rax = v18186;

    // 0x1811b12aa: mov r8, r11
    r8 = v18186;

    // 0x1811b12c3: or rbx, rsi
    rbx = v18209;

    // 0x1811b12c6: xor r8, r11
    r8 = v18186;

    // 0x1811b12d3: mov r15, rdx
    r15 = v18173;

    // 0x1811b12d6: xor r15, r11
    r15 = v18257;

    // 0x1811b12dd: mov rax, r15
    rax = v18268;

    // 0x1811b12e9: mov rsi, r15
    rsi = v18268;

    // 0x1811b12f5: xor rsi, r15
    rsi = v18268;

    // 0x1811b1309: mov r11, rdx
    r11 = v18173;

    // 0x1811b130c: xor r11, r10
    r11 = v18323;

    // 0x1811b1313: mov rax, r11
    rax = v18334;

    // 0x1811b1328: mov r12, r11
    r12 = v18334;

    // 0x1811b1334: xor r12, r11
    r12 = v18334;

    // 0x1811b1355: xor rdx, r10
    rdx = v18403;

    // 0x1811b135c: mov rax, rdx
    rax = v18412;

    // 0x1811b1367: mov r11, rdx
    r11 = v18412;

    // 0x1811b13af: mov r12, rdx
    r12 = v18512;

    // 0x1811b13b2: xor r12, r10
    r12 = v18514;

    // 0x1811b13b9: mov rax, r12
    rax = v18525;

    // 0x1811b13c1: mov r8, r12
    r8 = v18525;

    // 0x1811b13d7: mov r13, rdx
    r13 = v18512;

    // 0x1811b13da: xor r13, r11
    r13 = v18558;

    // 0x1811b13e1: mov rax, r13
    rax = v18569;

    // 0x1811b13e9: mov r15, r13
    r15 = v18569;

    // 0x1811b13fc: xor r15, r13
    r15 = v18569;

    // 0x1811b1409: mov r13, rdx
    r13 = v18512;

    // 0x1811b140c: xor r13, r12
    r13 = v18620;

    // 0x1811b1413: mov rax, r13
    rax = v18631;

    // 0x1811b1422: mov r10, r13
    r10 = v18631;

    // 0x1811b143b: xor r10, r13
    r10 = v18631;

    // 0x1811b144c: xor rdx, r15
    rdx = v18695;

    // 0x1811b1453: mov rax, rdx
    rax = v18704;

    // 0x1811b145e: mov r12, rdx
    r12 = v18704;

    // 0x1811b147a: xor r12, rdx
    r12 = v18704;

    // 0x1811b149d: mov rax, qword ptr [rbp - 0xd0]
    rax = v6887;

    // 0x1811b14ba: mov r15, rdx
    r15 = v18828;

    // 0x1811b14bd: xor r15, r9
    r15 = v18830;

    // 0x1811b14c4: mov rax, r15
    rax = v18841;

    // 0x1811b14cf: mov r11, r15
    r11 = v18841;

    // 0x1811b14e5: mov r13, rdx
    r13 = v18828;

    // 0x1811b14e8: xor r13, r12
    r13 = v18882;

    // 0x1811b14ef: mov rax, r13
    rax = v18893;

    // 0x1811b1502: mov r8, r13
    r8 = v18893;

    // 0x1811b1511: xor r11, r15
    r11 = v18841;

    // 0x1811b1514: xor r8, r13
    r8 = v18893;

    // 0x1811b152c: mov r15, rdx
    r15 = v18828;

    // 0x1811b152f: xor r15, r10
    r15 = v18978;

    // 0x1811b1536: mov rax, r15
    rax = v18989;

    // 0x1811b154b: mov r11, r15
    r11 = v18989;

    // 0x1811b1557: xor r11, r15
    r11 = v18989;

    // 0x1811b1578: xor rdx, r11
    rdx = v19058;

    // 0x1811b157f: mov rax, rdx
    rax = v19067;

    // 0x1811b158a: mov r15, rdx
    r15 = v19067;

    // 0x1811b1596: xor r15, rdx
    r15 = v19067;

    // 0x1811b15b7: mov rax, r13
    rax = v19148;

    // 0x1811b15c5: or rsi, rax
    rsi = v19152;

    // 0x1811b15cd: mov rcx, rsi
    rcx = v19168;

    // 0x1811b15e1: mov rdx, rbx
    rdx = v18243;

    // 0x1811b15e4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v14615;

    // 0x1811b15eb: add rdx, rcx
    rdx = v19210;

    // 0x1811b15ee: mov r9, rdx
    r9 = v19212;

    // 0x1811b15f8: mov rdx, rsi
    rdx = v19168;

    // 0x1811b15fe: or rsi, r14
    rsi = v15821;

    // 0x1811b1601: mov r8, rdx
    r8 = v19235;

    // 0x1811b160e: or rbx, rcx
    rbx = v19210;

    // 0x1811b1611: mov rcx, r9
    rcx = v19220;

    // 0x1811b1614: sub rcx, rbx
    rcx = v19277;

    // 0x1811b161e: sbb rdx, rsi
    rdx = v19235;

    // 0x1811b1628: mov rsi, qword ptr [rbp - 0x290]
    rsi = v4524;

    // 0x1811b1642: mov r8, rsi
    r8 = v19321;

    // 0x1811b1645: xor r8, rdx
    r8 = v19328;

    // 0x1811b164c: mov rax, r8
    rax = v19339;

    // 0x1811b164f: mov r9d, edi
    r9 = 0xe;

    // 0x1811b1657: mov r11, r8
    r11 = v19339;

    // 0x1811b166d: mov r14, rsi
    r14 = v19321;

    // 0x1811b1670: xor r14, r10
    r14 = v19374;

    // 0x1811b1677: mov rax, r14
    rax = v19385;

    // 0x1811b167f: xor r11, r8
    r11 = v19339;

    // 0x1811b1686: mov rdx, r14
    rdx = v19385;

    // 0x1811b1692: xor rdx, r14
    rdx = v19385;

    // 0x1811b16a6: mov r14, rsi
    r14 = v19321;

    // 0x1811b16a9: xor r14, r10
    r14 = v19447;

    // 0x1811b16b0: mov rax, r14
    rax = v19458;

    // 0x1811b16c5: mov r11, r14
    r11 = v19458;

    // 0x1811b16d1: xor r11, r14
    r11 = v19458;

    // 0x1811b16e5: xor rsi, r10
    rsi = v19518;

    // 0x1811b16ec: mov rax, rsi
    rax = v19527;

    // 0x1811b1704: mov r8, rsi
    r8 = v19527;

    // 0x1811b1727: mov rcx, qword ptr [rbp - 0x50]
    rcx = v15487;

    // 0x1811b1739: mov rdi, qword ptr [rbp - 0x168]
    rdi = v4443;

    // 0x1811b174d: mov r14, rdi
    r14 = v19633;

    // 0x1811b1750: xor r14, r11
    r14 = v19640;

    // 0x1811b1757: mov rax, r14
    rax = v19651;

    // 0x1811b1760: mov rsi, r14
    rsi = v19651;

    // 0x1811b177e: mov rax, rdi
    rax = v19633;

    // 0x1811b1781: xor rax, r10
    rax = v19693;

    // 0x1811b1788: mov r15, rax
    r15 = v19704;

    // 0x1811b1799: mov r8, rax
    r8 = v19704;

    // 0x1811b17a6: xor rsi, r14
    rsi = v19651;

    // 0x1811b17ba: mov r14, rdi
    r14 = v19633;

    // 0x1811b17bd: xor r14, r11
    r14 = v19772;

    // 0x1811b17c4: mov rax, r14
    rax = v19783;

    // 0x1811b17d4: mov rdx, r14
    rdx = v19783;

    // 0x1811b17fe: xor rdi, r8
    rdi = v19847;

    // 0x1811b1805: mov rax, rdi
    rax = v19856;

    // 0x1811b1811: mov r11, rdi
    r11 = v19856;

    // 0x1811b182d: xor r11, rdi
    r11 = v19856;

    // 0x1811b186b: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4675;

    // 0x1811b1872: mov r8, rdi
    r8 = v19990;

    // 0x1811b1875: xor r8, rsi
    r8 = v19988;

    // 0x1811b187c: mov rax, r8
    rax = v20001;

    // 0x1811b1888: mov rdx, r8
    rdx = v20001;

    // 0x1811b189e: mov r11, rdi
    r11 = v19990;

    // 0x1811b18a1: xor r11, r10
    r11 = v20042;

    // 0x1811b18a8: mov rax, r11
    rax = v20053;

    // 0x1811b18b8: mov r8, r11
    r8 = v20053;

    // 0x1811b18d8: mov r11, rdi
    r11 = v19990;

    // 0x1811b18db: xor r11, r10
    r11 = v20115;

    // 0x1811b18e2: mov rax, r11
    rax = v20126;

    // 0x1811b18f8: mov r8, r11
    r8 = v20126;

    // 0x1811b1904: xor r8, r11
    r8 = v20126;

    // 0x1811b1918: mov rcx, rdi
    rcx = v19990;

    // 0x1811b191b: xor rcx, r10
    rcx = v20186;

    // 0x1811b1922: mov rax, rcx
    rax = v20197;

    // 0x1811b1925: mov rdi, rcx
    rdi = v20197;

    // 0x1811b193e: mov rsi, rdi
    rsi = v20203;

    // 0x1811b1972: mov rsi, qword ptr [rbp - 0x2a0]
    rsi = v4474;

    // 0x1811b198b: mov r10, rsi
    r10 = v20314;

    // 0x1811b198e: xor r10, r14
    r10 = v20321;

    // 0x1811b1995: mov rax, r10
    rax = v20332;

    // 0x1811b199e: mov r11, r10
    r11 = v20332;

    // 0x1811b19aa: mov ebx, 0x7fffff
    rbx = 0x7fffff;

    // 0x1811b19bc: mov r15, rsi
    r15 = v20314;

    // 0x1811b19bf: xor r15, r8
    r15 = v20374;

    // 0x1811b19c6: mov rax, r15
    rax = v20385;

    // 0x1811b19d7: mov rdx, r15
    rdx = v20385;

    // 0x1811b19f7: mov r15, rsi
    r15 = v20314;

    // 0x1811b19fa: xor r15, r14
    r15 = v20453;

    // 0x1811b1a01: mov rax, r15
    rax = v20464;

    // 0x1811b1a11: mov r8, r15
    r8 = v20464;

    // 0x1811b1a2a: xor r8, r15
    r8 = v20464;

    // 0x1811b1a3b: xor rsi, r11
    rsi = v20528;

    // 0x1811b1a42: mov rax, rsi
    rax = v20537;

    // 0x1811b1a4e: mov r14, rsi
    r14 = v20537;

    // 0x1811b1a6a: xor r14, rsi
    r14 = v20537;

    // 0x1811b1a92: mov r10, rdx
    r10 = v20653;

    // 0x1811b1aa6: mov r15, qword ptr [rbp - 0x220]
    r15 = v4565;

    // 0x1811b1aad: mov r11, r15
    r11 = v20670;

    // 0x1811b1ab0: xor r11, rdx
    r11 = v20668;

    // 0x1811b1ab7: mov rax, r11
    rax = v20681;

    // 0x1811b1ac0: mov rsi, r11
    rsi = v20681;

    // 0x1811b1ac9: shr rsi, cl
    rsi = v20698;

    // 0x1811b1add: mov r14, r15
    r14 = v20670;

    // 0x1811b1ae0: xor r14, r8
    r14 = v20729;

    // 0x1811b1ae7: mov rax, r14
    rax = v20740;

    // 0x1811b1af8: or r12, r10
    r12 = v20722;

    // 0x1811b1afb: mov r10, r14
    r10 = v20740;

    // 0x1811b1b0e: xor r10, r14
    r10 = v20740;

    // 0x1811b1b1b: mov r14, r15
    r14 = v20670;

    // 0x1811b1b1e: xor r14, r11
    r14 = v20807;

    // 0x1811b1b25: mov rax, r14
    rax = v20818;

    // 0x1811b1b35: mov rdx, r14
    rdx = v20818;

    // 0x1811b1b55: mov r10, r15
    r10 = v20670;

    // 0x1811b1b62: xor r10, rdi
    r10 = v20884;

    // 0x1811b1b69: mov rax, r10
    rax = v20893;

    // 0x1811b1b75: mov r11, r10
    r11 = v20893;

    // 0x1811b1bb0: mov r10, rdx
    r10 = v20990;

    // 0x1811b1bd9: mov r11, rsi
    r11 = v21030;

    // 0x1811b1bdc: xor r11, r8
    r11 = v21032;

    // 0x1811b1be3: mov rax, r11
    rax = v21043;

    // 0x1811b1bf0: mov rdx, r11
    rdx = v21043;

    // 0x1811b1c09: or r12, r10
    r12 = v21058;

    // 0x1811b1c19: mov r11, rsi
    r11 = v21030;

    // 0x1811b1c1c: xor r11, r10
    r11 = v21106;

    // 0x1811b1c23: mov rax, r11
    rax = v21117;

    // 0x1811b1c30: mov r14, r11
    r14 = v21117;

    // 0x1811b1c3c: xor r14, r11
    r14 = v21117;

    // 0x1811b1c50: mov r15, rsi
    r15 = v21030;

    // 0x1811b1c53: xor r15, r11
    r15 = v21172;

    // 0x1811b1c56: imul r15, r11
    r15 = 0x5e0837e5f99557b1;

    // 0x1811b1c5a: mov rax, r15
    rax = v21183;

    // 0x1811b1c70: mov r10, r15
    r10 = v21183;

    // 0x1811b1c8d: xor rsi, rdi
    rsi = v21236;

    // 0x1811b1c94: mov rax, rsi
    rax = v21245;

    // 0x1811b1ca0: mov r11, rsi
    r11 = v21245;

    // 0x1811b1cde: mov rax, qword ptr [rbp - 0x298]
    rax = v4859;

    // 0x1811b1cf8: mov r10, rsi
    r10 = v21369;

    // 0x1811b1cfb: xor r10, r8
    r10 = v21371;

    // 0x1811b1d02: mov rax, r10
    rax = v21382;

    // 0x1811b1d13: mov r11, r10
    r11 = v21382;

    // 0x1811b1d25: xor r11, r10
    r11 = v21382;

    // 0x1811b1d32: mov r14, rsi
    r14 = v21369;

    // 0x1811b1d35: xor r14, r10
    r14 = v21446;

    // 0x1811b1d3c: mov rax, r14
    rax = v21457;

    // 0x1811b1d49: mov rdx, r14
    rdx = v21457;

    // 0x1811b1d55: xor rdx, r14
    rdx = v21457;

    // 0x1811b1d69: mov r10, rsi
    r10 = v21369;

    // 0x1811b1d6c: xor r10, r8
    r10 = v21512;

    // 0x1811b1d73: mov rax, r10
    rax = v21523;

    // 0x1811b1d89: mov r11, r10
    r11 = v21523;

    // 0x1811b1db6: xor rsi, r10
    rsi = v21592;

    // 0x1811b1dbd: mov rax, rsi
    rax = v21601;

    // 0x1811b1dc9: mov r11, rsi
    r11 = v21601;

    // 0x1811b1e00: mov rdi, qword ptr [rbp - 0x2e8]
    rdi = v5916;

    // 0x1811b1e07: mov r8, rdi
    r8 = v21686;

    // 0x1811b1e0a: xor r8, rdx
    r8 = v21684;

    // 0x1811b1e11: mov rax, r8
    rax = v21697;

    // 0x1811b1e22: mov rsi, r8
    rsi = v21697;

    // 0x1811b1e32: sub r13d, r10d
    r13 = 0x0;

    // 0x1811b1e35: xor rsi, r8
    rsi = v21697;

    // 0x1811b1e42: mov r10, rdi
    r10 = v21686;

    // 0x1811b1e45: xor r10, r8
    r10 = v21761;

    // 0x1811b1e4c: mov rax, r10
    rax = v21772;

    // 0x1811b1e59: mov rdx, r10
    rdx = v21772;

    // 0x1811b1e65: xor rdx, r10
    rdx = v21772;

    // 0x1811b1e79: mov r10, rdi
    r10 = v21686;

    // 0x1811b1e7c: xor r10, r8
    r10 = v21827;

    // 0x1811b1e83: mov rax, r10
    rax = v21838;

    // 0x1811b1e96: xor r11, rsi
    r11 = 0xd3f5841311e2182c;

    // 0x1811b1e99: mov r14, r10
    r14 = v21838;

    // 0x1811b1ea5: xor r14, r10
    r14 = v21838;

    // 0x1811b1eac: xor r14, rdx
    r14 = 0x176d63d4efe4c9fc;

    // 0x1811b1ebc: movabs r8, 0x135d36db37274647
    r8 = 0x135d36db37274647;

    // 0x1811b1ec6: xor rdi, r8
    rdi = v21907;

    // 0x1811b1ec9: imul rdi, r8
    rdi = 0x945017b2feece7b1;

    // 0x1811b1ecd: mov rax, rdi
    rax = v21916;

    // 0x1811b1ed6: or rsi, r11
    rsi = 0xfbf7e65795fbffff;

    // 0x1811b1ed9: mov r10, rdi
    r10 = v21916;

    // 0x1811b1ee0: mov ecx, eax
    rcx = 0x5ecbfbb3;

    // 0x1811b1ee5: xor r10, rdi
    r10 = v21916;

    // 0x1811b1eec: xor r10, rdx
    r10 = 0xffe1b4d45849c818;

    // 0x1811b1ef9: xor rax, r10
    rax = 0xb850eddf50b4ca9d;

    // 0x1811b1efc: xor edx, edx
    rdx = 0x0;

    // 0x1803f78fb: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1803f7900;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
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
    *(uint8_t*)0x7fff001fee7f = t225;
    *(uint8_t*)0x7fff001fee7e = t226;
    *(uint8_t*)0x7fff001fee7d = t227;
    *(uint8_t*)0x7fff001fee7c = t228;
    *(uint8_t*)0x7fff001fee7b = t229;
    *(uint8_t*)0x7fff001fee7a = t230;
    *(uint8_t*)0x7fff001fee79 = t231;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t232;
    *(uint8_t*)0x7fff001fee26 = t233;
    *(uint8_t*)0x7fff001fee25 = t234;
    *(uint8_t*)0x7fff001fee24 = t235;
    *(uint8_t*)0x7fff001fee23 = t236;
    *(uint8_t*)0x7fff001fee22 = t237;
    *(uint8_t*)0x7fff001fee21 = t238;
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
    *(uint8_t*)0x7fff001feebf = t239;
    *(uint8_t*)0x7fff001feebe = t240;
    *(uint8_t*)0x7fff001feebd = t241;
    *(uint8_t*)0x7fff001feebc = t242;
    *(uint8_t*)0x7fff001feebb = t243;
    *(uint8_t*)0x7fff001feeba = t244;
    *(uint8_t*)0x7fff001feeb9 = t245;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t246;
    *(uint8_t*)0x7fff001feec6 = t247;
    *(uint8_t*)0x7fff001feec5 = t248;
    *(uint8_t*)0x7fff001feec4 = t249;
    *(uint8_t*)0x7fff001feec3 = t250;
    *(uint8_t*)0x7fff001feec2 = t251;
    *(uint8_t*)0x7fff001feec1 = t252;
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
    *(uint8_t*)0x7fff001feee7 = t253;
    *(uint8_t*)0x7fff001feee6 = t254;
    *(uint8_t*)0x7fff001feee5 = t255;
    *(uint8_t*)0x7fff001feee4 = t256;
    *(uint8_t*)0x7fff001feee3 = t257;
    *(uint8_t*)0x7fff001feee2 = t258;
    *(uint8_t*)0x7fff001feee1 = t259;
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
    *(uint8_t*)0x7fff001feeff = t260;
    *(uint8_t*)0x7fff001feefe = t261;
    *(uint8_t*)0x7fff001feefd = t262;
    *(uint8_t*)0x7fff001feefc = t263;
    *(uint8_t*)0x7fff001feefb = t264;
    *(uint8_t*)0x7fff001feefa = t265;
    *(uint8_t*)0x7fff001feef9 = t266;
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
    *(uint8_t*)0x7fff001fef0f = t267;
    *(uint8_t*)0x7fff001fef0e = t268;
    *(uint8_t*)0x7fff001fef0d = t269;
    *(uint8_t*)0x7fff001fef0c = t270;
    *(uint8_t*)0x7fff001fef0b = t271;
    *(uint8_t*)0x7fff001fef0a = t272;
    *(uint8_t*)0x7fff001fef09 = t273;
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
    *(uint8_t*)0x7fff001fef37 = t274;
    *(uint8_t*)0x7fff001fef36 = t275;
    *(uint8_t*)0x7fff001fef35 = t276;
    *(uint8_t*)0x7fff001fef34 = t277;
    *(uint8_t*)0x7fff001fef33 = t278;
    *(uint8_t*)0x7fff001fef32 = t279;
    *(uint8_t*)0x7fff001fef31 = t280;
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
    *(uint8_t*)0x7fff001fef67 = t281;
    *(uint8_t*)0x7fff001fef66 = t282;
    *(uint8_t*)0x7fff001fef65 = t283;
    *(uint8_t*)0x7fff001fef64 = t284;
    *(uint8_t*)0x7fff001fef63 = t285;
    *(uint8_t*)0x7fff001fef62 = t286;
    *(uint8_t*)0x7fff001fef61 = t287;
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
    *(uint8_t*)0x7fff001fef7f = t288;
    *(uint8_t*)0x7fff001fef7e = t289;
    *(uint8_t*)0x7fff001fef7d = t290;
    *(uint8_t*)0x7fff001fef7c = t291;
    *(uint8_t*)0x7fff001fef7b = t292;
    *(uint8_t*)0x7fff001fef7a = t293;
    *(uint8_t*)0x7fff001fef79 = t294;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t295;
    *(uint8_t*)0x7fff001fefbe = t296;
    *(uint8_t*)0x7fff001fefbd = t297;
    *(uint8_t*)0x7fff001fefbc = t298;
    *(uint8_t*)0x7fff001fefbb = t299;
    *(uint8_t*)0x7fff001fefba = t300;
    *(uint8_t*)0x7fff001fefb9 = t301;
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

    // 0x1803f790a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18126f591: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x7f;
    *(uint8_t*)0x7fff001fee46 = 0x6d;
    *(uint8_t*)0x7fff001fee45 = 0x78;
    *(uint8_t*)0x7fff001fee44 = 0xf;
    *(uint8_t*)0x7fff001fee43 = 0xb6;
    *(uint8_t*)0x7fff001fee42 = 0xcc;
    *(uint8_t*)0x7fff001fee41 = 0x30;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18126f595: mov dword ptr [r12 + 0x198], 0x96ec59a2
    *(uint8_t*)0x7fff001fefdb = 0x96;
    *(uint8_t*)0x7fff001fefda = 0xec;
    *(uint8_t*)0x7fff001fefd9 = 0x59;
    *(uint8_t*)0x7fff001fefd8 = 0xa2;
    *(uint32_t*)0x7fff001fefd8 = 0x96ec59a2;

    // 0x18126f5ae: mov qword ptr [r12 + 0x19c], rdx
    *(uint8_t*)0x7fff001fefe3 = 0x53;
    *(uint8_t*)0x7fff001fefe2 = 0x42;
    *(uint8_t*)0x7fff001fefe1 = 0x2d;
    *(uint8_t*)0x7fff001fefe0 = 0x2a;
    *(uint8_t*)0x7fff001fefdf = 0x62;
    *(uint8_t*)0x7fff001fefde = 0x5;
    *(uint8_t*)0x7fff001fefdd = 0x2f;
    *(uint64_t*)0x7fff001fefdc = v2738;

    // 0x1811ae285: push rbp
    *(uint8_t*)0x7fff001fee37 = t295;
    *(uint8_t*)0x7fff001fee36 = t296;
    *(uint8_t*)0x7fff001fee35 = t297;
    *(uint8_t*)0x7fff001fee34 = t298;
    *(uint8_t*)0x7fff001fee33 = t299;
    *(uint8_t*)0x7fff001fee32 = t300;
    *(uint8_t*)0x7fff001fee31 = t301;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811ae2bc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf04c909dcd857fb;

    // 0x1811ae2d2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf04c909dcd857fc;

    // 0x1811ae2db: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2845;

    // 0x1811ae2e9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2801;

    // 0x1811ae2f0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xfa;
    *(uint64_t*)0x7fff001fede8 = v2873;

    // 0x1811ae31b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x53;
    *(uint8_t*)0x7fff001fee0e = 0x42;
    *(uint8_t*)0x7fff001fee0d = 0x2d;
    *(uint8_t*)0x7fff001fee0c = 0x2a;
    *(uint8_t*)0x7fff001fee0b = 0x62;
    *(uint8_t*)0x7fff001fee0a = 0x5;
    *(uint8_t*)0x7fff001fee09 = 0x2f;
    *(uint64_t*)0x7fff001fee08 = v2803;

    // 0x1811ae31f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7353a82b62d8d9b1;

    // 0x1811ae332: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7353a82b62d8d9b2;

    // 0x1811ae33b: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1811ae36c: mov ecx, eax
    *(bytes<0>*)<sym> = t302;

    // 0x1811ae39e: mov ecx, eax
    *(bytes<0>*)<sym> = t303;

    // 0x1811ae3b9: cmp r8, rax
    *(bytes<0>*)<sym> = t304;

    // 0x1811ae3c2: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3138;

    // 0x1811ae3d6: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = t305;
    *(uint8_t*)0x7fff001fecf6 = t306;
    *(uint8_t*)0x7fff001fecf5 = t307;
    *(uint8_t*)0x7fff001fecf4 = t308;
    *(uint8_t*)0x7fff001fecf3 = t309;
    *(uint8_t*)0x7fff001fecf2 = t310;
    *(uint8_t*)0x7fff001fecf1 = t311;
    *(uint64_t*)0x7fff001fecf0 = v2799;

    // 0x1811ae3f9: mov ecx, eax
    *(bytes<0>*)<sym> = t312;

    // 0x1811ae405: mov r8d, r11d
    *(bytes<0>*)<sym> = t313;

    // 0x1811ae40e: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t314;
    *(uint8_t*)0x7fff001fed86 = t315;
    *(uint8_t*)0x7fff001fed85 = t316;
    *(uint8_t*)0x7fff001fed84 = t317;
    *(uint8_t*)0x7fff001fed83 = t318;
    *(uint8_t*)0x7fff001fed82 = t319;
    *(uint8_t*)0x7fff001fed81 = t320;
    *(uint64_t*)0x7fff001fed80 = v3082;

    // 0x1811ae421: cmp r10, rax
    *(bytes<0>*)<sym> = t321;

    // 0x1811ae427: mov r14d, ecx
    *(bytes<0>*)<sym> = t322;

    // 0x1811ae42a: mov dword ptr [rbp - 0x1c4], ecx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = t323;
    *(uint32_t*)0x7fff001fec6c = t322;

    // 0x1811ae453: mov ecx, eax
    *(bytes<0>*)<sym> = t324;

    // 0x1811ae46c: cmp r11, rax
    *(bytes<0>*)<sym> = t325;

    // 0x1811ae477: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = t326;
    *(uint32_t*)0x7fff001fec98 = t327;

    // 0x1811ae480: and eax, ecx
    *(bytes<0>*)<sym> = t328;

    // 0x1811ae485: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3375;

    // 0x1811ae4a8: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v3424;

    // 0x1811ae52a: mov qword ptr [rbp - 0x3a8], r8
    *(uint8_t*)0x7fff001fea8f = t329;
    *(uint8_t*)0x7fff001fea8e = t330;
    *(uint8_t*)0x7fff001fea8d = t331;
    *(uint8_t*)0x7fff001fea8c = t332;
    *(uint8_t*)0x7fff001fea8b = t333;
    *(uint8_t*)0x7fff001fea8a = t334;
    *(uint8_t*)0x7fff001fea89 = t335;
    *(uint64_t*)0x7fff001fea88 = v3512;

    // 0x1811ae53a: mov qword ptr [rbp - 0x3b0], r9
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v3527;

    // 0x1811ae54a: mov qword ptr [rbp - 0x3b8], r10
    *(uint8_t*)0x7fff001fea7f = t336;
    *(uint8_t*)0x7fff001fea7e = t337;
    *(uint8_t*)0x7fff001fea7d = t338;
    *(uint8_t*)0x7fff001fea7c = t339;
    *(uint8_t*)0x7fff001fea7b = t340;
    *(uint8_t*)0x7fff001fea7a = t341;
    *(uint8_t*)0x7fff001fea79 = t342;
    *(uint64_t*)0x7fff001fea78 = v3542;

    // 0x1811ae563: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v3559;

    // 0x1811ae56e: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x7f;
    *(uint8_t*)0x7fff001feb8e = 0x6d;
    *(uint8_t*)0x7fff001feb8d = 0x78;
    *(uint8_t*)0x7fff001feb8c = 0xf;
    *(uint8_t*)0x7fff001feb8b = 0xb6;
    *(uint8_t*)0x7fff001feb8a = 0xcc;
    *(uint8_t*)0x7fff001feb89 = 0x30;
    *(uint64_t*)0x7fff001feb88 = v3574;

    // 0x1811ae57a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t343;
    *(uint8_t*)0x7fff001fecbe = t344;
    *(uint8_t*)0x7fff001fecbd = t345;
    *(uint8_t*)0x7fff001fecbc = t346;
    *(uint8_t*)0x7fff001fecbb = t347;
    *(uint8_t*)0x7fff001fecba = t348;
    *(uint8_t*)0x7fff001fecb9 = t349;
    *(uint64_t*)0x7fff001fecb8 = v3587;

    // 0x1811ae590: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x1;
    *(uint8_t*)0x7fff001fea4b = 0x7f;
    *(uint8_t*)0x7fff001fea4a = 0xff;
    *(uint8_t*)0x7fff001fea49 = 0xb6;
    *(uint64_t*)0x7fff001fea48 = v3604;

    // 0x1811ae59f: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t350;
    *(uint8_t*)0x7fff001fecb6 = t351;
    *(uint8_t*)0x7fff001fecb5 = t352;
    *(uint8_t*)0x7fff001fecb4 = t353;
    *(uint8_t*)0x7fff001fecb3 = t354;
    *(uint8_t*)0x7fff001fecb2 = t355;
    *(uint8_t*)0x7fff001fecb1 = t356;
    *(uint64_t*)0x7fff001fecb0 = v3617;

    // 0x1811ae5ae: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3630;

    // 0x1811ae5ba: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3643;

    // 0x1811ae5c6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t357;
    *(uint8_t*)0x7fff001fede6 = t358;
    *(uint8_t*)0x7fff001fede5 = t359;
    *(uint8_t*)0x7fff001fede4 = t360;
    *(uint8_t*)0x7fff001fede3 = t361;
    *(uint8_t*)0x7fff001fede2 = t362;
    *(uint8_t*)0x7fff001fede1 = t363;
    *(uint64_t*)0x7fff001fede0 = v3656;

    // 0x1811ae5d2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t364;
    *(uint8_t*)0x7fff001fedde = t365;
    *(uint8_t*)0x7fff001feddd = t366;
    *(uint8_t*)0x7fff001feddc = t367;
    *(uint8_t*)0x7fff001feddb = t368;
    *(uint8_t*)0x7fff001fedda = t369;
    *(uint8_t*)0x7fff001fedd9 = t370;
    *(uint64_t*)0x7fff001fedd8 = v3669;

    // 0x1811ae5de: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v3682;

    // 0x1811ae5ed: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3695;

    // 0x1811ae5fc: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v3708;

    // 0x1811ae60b: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v3721;

    // 0x1811ae61a: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v3734;

    // 0x1811ae629: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x96;
    *(uint8_t*)0x7fff001fea6a = 0xec;
    *(uint8_t*)0x7fff001fea69 = 0x59;
    *(uint64_t*)0x7fff001fea68 = v3747;

    // 0x1811ae63a: movups xmmword ptr [rax + rdi], xmm0
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint8_t*)0x7fff001fea38 = 0x0;
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint128_t*)0x7fff001fea30 = 0x0;

    // 0x1811ae693: mov dword ptr [rdi + rax], ecx
    *(uint8_t*)0x7fff001fea33 = 0xc9;
    *(uint8_t*)0x7fff001fea32 = 0xf6;
    *(uint8_t*)0x7fff001fea31 = 0x54;
    *(uint32_t*)0x7fff001fea30 = 0xc9f654dd;

    // 0x1811ae6cd: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3915;

    // 0x1811ae6d8: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3930;

    // 0x1811ae6e2: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3602;

    // 0x1811ae6ea: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v3961;

    // 0x1811ae6fb: mov dword ptr [rbp - 0x1e8], edi
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1811ae70a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4011;

    // 0x1811ae733: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v4079;

    // 0x1811ae748: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v4113;

    // 0x1811ae76a: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4156;

    // 0x1811ae78f: mov qword ptr [rbp - 0x398], r13
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v4199;

    // 0x1811ae7bd: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4226;

    // 0x1811ae844: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v4411;

    // 0x1811ae85c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4443;

    // 0x1811ae866: mov qword ptr [rbp - 0x280], r14
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3600;

    // 0x1811ae871: mov qword ptr [rbp - 0x2a0], r8
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v4474;

    // 0x1811ae883: mov dword ptr [rbp - 0x208], eax
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x1811ae893: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v4524;

    // 0x1811ae8ac: mov qword ptr [rbp - 0x220], r14
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4565;

    // 0x1811ae8ed: mov qword ptr [rbp - 0x390], rsi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v4642;

    // 0x1811ae903: mov qword ptr [rbp - 0x170], r13
    *(uint64_t*)0x7fff001fecc0 = v4675;

    // 0x1811ae90d: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4693;

    // 0x1811ae93b: mov qword ptr [rbp - 0x3a0], r12
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x7f;
    *(uint8_t*)0x7fff001fea94 = 0xff;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x1f;
    *(uint8_t*)0x7fff001fea91 = 0xee;
    *(uint64_t*)0x7fff001fea90 = v2673;

    // 0x1811ae959: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1811ae95c: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ae961: cmp r12b, al
    *(bytes<0>*)<sym> = 0xe;

    // 0x1811ae96a: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v4859;

    // 0x1811ae9c5: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v4983;

    // 0x1811ae9cc: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ae9d2: cmp r12b, al
    *(bytes<0>*)<sym> = 0x4;

    // 0x1811ae9da: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v5033;

    // 0x1811aea21: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v5122;

    // 0x1811aea3c: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4621;

    // 0x1811aea5f: mov dword ptr [rbp - 0x128], edi
    *(uint32_t*)0x7fff001fed08 = 0xc916;

    // 0x1811aea6b: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1811aea7a: cmp dil, cl
    *(bytes<0>*)<sym> = 0x16;

    // 0x1811aea83: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v5276;

    // 0x1811aeabb: mov qword ptr [rbp - 0x338], rdi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v5340;

    // 0x1811aeaf7: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811aeafd: cmp r12b, al
    *(bytes<0>*)<sym> = 0xe;

    // 0x1811aeb07: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v5465;

    // 0x1811aeb86: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v5611;

    // 0x1811aeb9c: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v5641;

    // 0x1811aebb6: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v5679;

    // 0x1811aebca: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811aebd0: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1811aec00: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v5811;

    // 0x1811aec18: mov dword ptr [rbp - 0x1bc], ebx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x1811aec1e: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811aec24: cmp r12b, dil
    *(bytes<0>*)<sym> = 0xe;

    // 0x1811aec2d: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1811aec36: mov dword ptr [rbp - 0x204], ecx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x1811aec40: mov qword ptr [rbp - 0x2e8], rsi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v5916;

    // 0x1811aec66: mov dword ptr [rbp - 0x1d0], edi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1811aec90: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811aec95: cmp r12b, al
    *(bytes<0>*)<sym> = 0xe;

    // 0x1811aeca1: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1811aecc4: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v5103;

    // 0x1811aecec: mov dword ptr [rbp - 0x118], ebx
    *(uint32_t*)0x7fff001fed18 = 0x9;

    // 0x1811aecf9: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811aed01: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x6;

    // 0x1811aed32: mov qword ptr [rbp - 0x310], rdi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v6312;

    // 0x1811aed57: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x17;

    // 0x1811aed5a: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811aed5f: cmp r10b, al
    *(bytes<0>*)<sym> = 0xf7;

    // 0x1811aed68: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v6421;

    // 0x1811aed95: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v6469;

    // 0x1811aedcd: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811aedd2: cmp r10b, al
    *(bytes<0>*)<sym> = 0xe;

    // 0x1811aeddf: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v6593;

    // 0x1811aee27: mov dword ptr [rbp - 0x1b4], ebx
    *(uint8_t*)0x7fff001fec7f = 0x2b;
    *(uint8_t*)0x7fff001fec7e = 0xfb;
    *(uint8_t*)0x7fff001fec7d = 0x54;
    *(uint8_t*)0x7fff001fec7c = 0x1d;
    *(uint32_t*)0x7fff001fec7c = 0x2bfb541d;

    // 0x1811aee36: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811aee3e: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v6719;

    // 0x1811aee69: mov qword ptr [rbp - 0x350], rdi
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v6769;

    // 0x1811aeea0: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811aeea5: cmp r10b, dl
    *(bytes<0>*)<sym> = 0xe;

    // 0x1811aeeb1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6887;

    // 0x1811aef1d: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xee;
    *(uint8_t*)0x7fff001fedf6 = 0xc;
    *(uint8_t*)0x7fff001fedf5 = 0x6b;
    *(uint8_t*)0x7fff001fedf4 = 0xf7;
    *(uint64_t*)0x7fff001fedf0 = v7004;

    // 0x1811aef4c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xb9;
    *(uint8_t*)0x7fff001fedfe = 0xd0;
    *(uint8_t*)0x7fff001fedfd = 0xa4;
    *(uint8_t*)0x7fff001fedfc = 0x71;
    *(uint64_t*)0x7fff001fedf8 = v7071;

    // 0x1811aef70: cmp al, dl
    *(bytes<0>*)<sym> = 0x14;

    // 0x1811aef9b: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v7213;

    // 0x1811aefa6: mov qword ptr [rbp - 0x308], r9
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v7231;

    // 0x1811aefb7: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811aefbf: mov dword ptr [rbp - 0x100], eax
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1811aefc8: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1811aefd1: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v7304;

    // 0x1811aeffd: mov qword ptr [rbp - 0x2f8], r9
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v7363;

    // 0x1811af026: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xc;

    // 0x1811af029: cmp cl, r15b
    *(bytes<0>*)<sym> = 0xc;

    // 0x1811af034: cmp dil, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x1811af045: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x4e;
    *(uint32_t*)0x7fff001fedac = 0x4e;

    // 0x1811af05e: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v7526;

    // 0x1811af098: cmp bl, al
    *(bytes<0>*)<sym> = 0x3;

    // 0x1811af09e: cmp dil, cl
    *(bytes<0>*)<sym> = 0xb;

    // 0x1811af0af: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x5a;
    *(uint32_t*)0x7fff001fedb0 = 0x5a;

    // 0x1811af0d9: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v7723;

    // 0x1811af0f0: mov qword ptr [rbp - 0x2d8], r9
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v7759;

    // 0x1811af101: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811af117: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7818;

    // 0x1811af13c: mov qword ptr [rbp - 0x318], r9
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v7871;

    // 0x1811af190: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811af196: cmp byte ptr [rbp - 0x10], al
    *(bytes<0>*)<sym> = 0xe;

    // 0x1811af1ad: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v8032;

    // 0x1811af1d3: mov qword ptr [rbp - 0x300], r9
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v8089;

    // 0x1811af1f9: mov qword ptr [rbp - 0x2c8], r11
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v8134;

    // 0x1811af207: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811af21d: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8191;

    // 0x1811af238: mov qword ptr [rbp - 0x368], r10
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v8228;

    // 0x1811af260: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1811af263: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811af269: cmp byte ptr [rbp - 0x10], cl
    *(bytes<0>*)<sym> = 0xe;

    // 0x1811af280: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8342;

    // 0x1811af335: mov qword ptr [rbp - 0x380], r14
    *(uint8_t*)0x7fff001feab7 = 0x88;
    *(uint8_t*)0x7fff001feab6 = 0xef;
    *(uint8_t*)0x7fff001feab5 = 0x8d;
    *(uint8_t*)0x7fff001feab4 = 0x2d;
    *(uint8_t*)0x7fff001feab3 = 0xa6;
    *(uint8_t*)0x7fff001feab2 = 0x75;
    *(uint8_t*)0x7fff001feab1 = 0xe6;
    *(uint64_t*)0x7fff001feab0 = v8550;

    // 0x1811af35c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8600;

    // 0x1811af378: cmp r11, rax
    *(bytes<0>*)<sym> = 0xad200d254989291d;

    // 0x1811af37f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8652;

    // 0x1811af389: mov dword ptr [rbp - 0x1fc], ecx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x1811af3cf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5d04e1e9669f9845;

    // 0x1811af3d6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8762;

    // 0x1811af3e0: mov dword ptr [rbp - 0x200], ecx
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x1811af42c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xced199aed2031efd;

    // 0x1811af433: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8881;

    // 0x1811af440: mov dword ptr [rbp - 0x1f8], ecx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x1811af494: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51c04f6b73a35935;

    // 0x1811af49b: mov qword ptr [rbp - 0x2e0], rdi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v9002;

    // 0x1811af4a8: mov dword ptr [rbp - 0x1f4], ecx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x1811af4f1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x92094643d87f411;

    // 0x1811af4f8: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9119;

    // 0x1811af502: mov dword ptr [rbp - 0x1f0], ecx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x1811af546: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdedba15147b1a6b7;

    // 0x1811af54d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9227;

    // 0x1811af558: mov dword ptr [rbp - 0x1ec], r8d
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x1811af5ad: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5202a3f01282dea2;

    // 0x1811af5b4: mov qword ptr [rbp - 0x2d0], r8
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v9353;

    // 0x1811af5c1: mov dword ptr [rbp - 0x1e4], ecx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x1811af60b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x72fc5d3bd6f100d4;

    // 0x1811af612: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9470;

    // 0x1811af61c: mov dword ptr [rbp - 0x1dc], ecx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x1811af65f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x17db185cc66f2c7c;

    // 0x1811af666: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9578;

    // 0x1811af673: mov dword ptr [rbp - 0x1e0], ecx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1811af6c1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x776373041863d84e;

    // 0x1811af6c8: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9704;

    // 0x1811af6d5: mov dword ptr [rbp - 0x1d4], ecx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1811af71b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x573725a715f5ecbd;

    // 0x1811af722: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9814;

    // 0x1811af72f: mov dword ptr [rbp - 0x1d8], ecx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1811af779: cmp r8, rax
    *(bytes<0>*)<sym> = 0x191baf61abe2006a;

    // 0x1811af77f: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v9931;

    // 0x1811af78a: mov dword ptr [rbp - 0x1cc], r15d
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x1811af7e4: mov ecx, edi
    *(bytes<0>*)<sym> = t371;

    // 0x1811af815: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10087;

    // 0x1811af823: mov ecx, edi
    *(bytes<0>*)<sym> = t372;

    // 0x1811af82e: mov qword ptr [rbp - 0x360], r13
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v10126;

    // 0x1811af875: cmp r11, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x1811af87c: mov ebx, esi
    *(bytes<0>*)<sym> = t374;

    // 0x1811af87e: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = t375;
    *(uint32_t*)0x7fff001fee14 = t374;

    // 0x1811af8a4: mov ecx, edi
    *(bytes<0>*)<sym> = t376;

    // 0x1811af8b2: and esi, r9d
    *(bytes<0>*)<sym> = t377;

    // 0x1811af8c4: cmp r11, rcx
    *(bytes<0>*)<sym> = t378;

    // 0x1811af8cb: mov ebx, edi
    *(bytes<0>*)<sym> = t379;

    // 0x1811af8cd: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t379;

    // 0x1811af8f3: mov ecx, edi
    *(bytes<0>*)<sym> = t380;

    // 0x1811af90c: cmp r14, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x1811af918: mov dword ptr [rbp - 0x38], edi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t382;

    // 0x1811af91d: and ecx, edi
    *(bytes<0>*)<sym> = t383;

    // 0x1811af93b: and r11d, esi
    *(bytes<0>*)<sym> = t384;

    // 0x1811af93e: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t385;
    *(uint8_t*)0x7fff001fee1e = t386;
    *(uint8_t*)0x7fff001fee1d = t387;
    *(uint8_t*)0x7fff001fee1c = t388;
    *(uint8_t*)0x7fff001fee1b = t389;
    *(uint8_t*)0x7fff001fee1a = t390;
    *(uint8_t*)0x7fff001fee19 = t391;
    *(uint64_t*)0x7fff001fee18 = v10447;

    // 0x1811af949: mov ecx, edi
    *(bytes<0>*)<sym> = t392;

    // 0x1811af958: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = t393;
    *(uint8_t*)0x7fff001feade = t394;
    *(uint8_t*)0x7fff001feadd = t395;
    *(uint8_t*)0x7fff001feadc = t396;
    *(uint8_t*)0x7fff001feadb = t397;
    *(uint8_t*)0x7fff001feada = t398;
    *(uint8_t*)0x7fff001fead9 = t399;
    *(uint64_t*)0x7fff001fead8 = v10495;

    // 0x1811af984: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbd9eaf325e0770b;

    // 0x1811af987: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1811af997: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbd9eaf325e0770c;

    // 0x1811af9cf: mov ecx, edi
    *(bytes<0>*)<sym> = t400;

    // 0x1811af9f7: mov ecx, edi
    *(bytes<0>*)<sym> = t401;

    // 0x1811afa01: mov dword ptr [rbp - 0x7c], edx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x1811afa3b: cmp r15, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x1811afa42: mov r15d, edi
    *(bytes<0>*)<sym> = t403;

    // 0x1811afa45: mov dword ptr [rbp - 0x90], edi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t404;
    *(uint32_t*)0x7fff001feda0 = t403;

    // 0x1811afa6e: mov ecx, edi
    *(bytes<0>*)<sym> = t405;

    // 0x1811afa7d: and r9d, edx
    *(bytes<0>*)<sym> = t406;

    // 0x1811afa8f: cmp r14, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x1811afa96: mov r13d, edi
    *(bytes<0>*)<sym> = t408;

    // 0x1811afa99: mov dword ptr [rbp - 0x88], edi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = t409;
    *(uint32_t*)0x7fff001feda8 = t408;

    // 0x1811afac2: mov ecx, edi
    *(bytes<0>*)<sym> = t410;

    // 0x1811afadd: cmp r15, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x1811afae4: mov r11d, edi
    *(bytes<0>*)<sym> = t412;

    // 0x1811afae7: mov dword ptr [rbp - 0x8c], edi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t413;
    *(uint32_t*)0x7fff001feda4 = t412;

    // 0x1811afb10: mov ecx, edi
    *(bytes<0>*)<sym> = t414;

    // 0x1811afb18: and eax, r11d
    *(bytes<0>*)<sym> = t415;

    // 0x1811afb1b: and eax, r9d
    *(bytes<0>*)<sym> = t416;

    // 0x1811afb2b: mov qword ptr [rbp - 0x340], r15
    *(uint8_t*)0x7fff001feaf7 = t417;
    *(uint8_t*)0x7fff001feaf6 = t418;
    *(uint8_t*)0x7fff001feaf5 = t419;
    *(uint8_t*)0x7fff001feaf4 = t420;
    *(uint8_t*)0x7fff001feaf3 = t421;
    *(uint8_t*)0x7fff001feaf2 = t422;
    *(uint8_t*)0x7fff001feaf1 = t423;
    *(uint64_t*)0x7fff001feaf0 = v11061;

    // 0x1811afb76: mov ecx, eax
    *(bytes<0>*)<sym> = t424;

    // 0x1811afb89: mov qword ptr [rbp - 0x1a0], r15
    *(uint8_t*)0x7fff001fec97 = t425;
    *(uint8_t*)0x7fff001fec96 = t426;
    *(uint8_t*)0x7fff001fec95 = t427;
    *(uint8_t*)0x7fff001fec94 = t428;
    *(uint8_t*)0x7fff001fec93 = t429;
    *(uint8_t*)0x7fff001fec92 = t430;
    *(uint8_t*)0x7fff001fec91 = t431;
    *(uint64_t*)0x7fff001fec90 = v11165;

    // 0x1811afbb7: mov dword ptr [rbp - 0x1c8], ecx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1811afc0f: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t432;
    *(uint8_t*)0x7fff001fedde = t433;
    *(uint8_t*)0x7fff001feddd = t434;
    *(uint8_t*)0x7fff001feddc = t435;
    *(uint8_t*)0x7fff001feddb = t436;
    *(uint8_t*)0x7fff001fedda = t437;
    *(uint8_t*)0x7fff001fedd9 = t438;
    *(uint64_t*)0x7fff001fedd8 = v11320;

    // 0x1811afc5f: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t439;
    *(uint8_t*)0x7fff001feca6 = t440;
    *(uint8_t*)0x7fff001feca5 = t441;
    *(uint8_t*)0x7fff001feca4 = t442;
    *(uint8_t*)0x7fff001feca3 = t443;
    *(uint8_t*)0x7fff001feca2 = t444;
    *(uint8_t*)0x7fff001feca1 = t445;
    *(uint64_t*)0x7fff001feca0 = v11383;

    // 0x1811afc7c: and edx, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x1811afc7e: and edx, 1
    *(bytes<0>*)<sym> = t447;

    // 0x1811afc81: or edx, r14d
    *(bytes<0>*)<sym> = t448;

    // 0x1811afca5: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t449;
    *(uint8_t*)0x7fff001fecae = t450;
    *(uint8_t*)0x7fff001fecad = t451;
    *(uint8_t*)0x7fff001fecac = t452;
    *(uint8_t*)0x7fff001fecab = t453;
    *(uint8_t*)0x7fff001fecaa = t454;
    *(uint8_t*)0x7fff001feca9 = t455;
    *(uint64_t*)0x7fff001feca8 = v11512;

    // 0x1811afcf3: mov qword ptr [rbp - 0x250], r12
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10749;

    // 0x1811afd13: mov qword ptr [rbp - 0x258], r14
    *(uint8_t*)0x7fff001febdf = t456;
    *(uint8_t*)0x7fff001febde = t457;
    *(uint8_t*)0x7fff001febdd = t458;
    *(uint8_t*)0x7fff001febdc = t459;
    *(uint8_t*)0x7fff001febdb = t460;
    *(uint8_t*)0x7fff001febda = t461;
    *(uint8_t*)0x7fff001febd9 = t462;
    *(uint64_t*)0x7fff001febd8 = v11187;

    // 0x1811afd27: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11268;

    // 0x1811afd4c: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t463;
    *(uint8_t*)0x7fff001fecb6 = t464;
    *(uint8_t*)0x7fff001fecb5 = t465;
    *(uint8_t*)0x7fff001fecb4 = t466;
    *(uint8_t*)0x7fff001fecb3 = t467;
    *(uint8_t*)0x7fff001fecb2 = t468;
    *(uint8_t*)0x7fff001fecb1 = t469;
    *(uint64_t*)0x7fff001fecb0 = v11747;

    // 0x1811afdf5: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t470;
    *(uint8_t*)0x7fff001fecbe = t471;
    *(uint8_t*)0x7fff001fecbd = t472;
    *(uint8_t*)0x7fff001fecbc = t473;
    *(uint8_t*)0x7fff001fecbb = t474;
    *(uint8_t*)0x7fff001fecba = t475;
    *(uint8_t*)0x7fff001fecb9 = t476;
    *(uint64_t*)0x7fff001fecb8 = v11949;

    // 0x1811afe43: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11891;

    // 0x1811b0061: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12558;

    // 0x1811b06dc: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14615;

    // 0x1811b09b8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15487;

    // 0x1811b0ac7: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v15803;

    // 0x1811b0d84: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v16508;

    // 0x1811b15d3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v19179;

    // 0x1811b15da: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v18243;

    // 0x1811b15f1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v19212;

    // 0x1811b1607: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v19252;

    // 0x1811b1617: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v19279;

    // 0x1811b1621: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v19298;

    // 0x1811b1846: mov dword ptr [rbp - 0x168], ebx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1811b1963: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v20275;

    // 0x1811b1a83: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v20620;

    // 0x1811b1a95: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v20653;

    // 0x1811b1bb3: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20990;
```
